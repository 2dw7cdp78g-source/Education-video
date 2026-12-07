"""Re-encode a video into the format Instagram accepts most reliably.

Instagram rejects many exports from phones and editing apps (HEVC, 10-bit colour,
variable frame rate, odd audio). Converting to plain H.264 + AAC first avoids that.
"""
import hashlib
import re
import shutil
import subprocess

from . import config


def ffmpeg_exe():
    """The ffmpeg on PATH, else the copy that comes with the imageio-ffmpeg package."""
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg
        return imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        return None


def has_audio(exe, video):
    probe = subprocess.run([exe, "-hide_banner", "-i", str(video)], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
    return re.search(r"Stream #\d+:\d+.*: Audio:", probe.stderr) is not None


def instagram_safe(video, report=lambda p, m: None):
    """Return a converted copy (cached), or the original if ffmpeg isn't available."""
    exe = ffmpeg_exe()
    if not exe:
        return video
    st = video.stat()
    key = hashlib.sha1(f"{video.resolve()}|{st.st_size}|{st.st_mtime}|v1".encode()).hexdigest()[:16]
    out_dir = config.DATA_DIR / "converted"
    out_dir.mkdir(parents=True, exist_ok=True)
    out = out_dir / f"{key}-instagram.mp4"
    if out.exists() and out.stat().st_size > 0:
        return out

    report(0.03, "Converting the video to Instagram's format")
    cmd = [exe, "-y", "-hide_banner", "-loglevel", "error", "-i", str(video)]
    audio = has_audio(exe, video)
    if not audio:  # Instagram is happier with an audio track, even a silent one
        cmd += ["-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000"]
    cmd += ["-map", "0:v:0", "-map", "0:a:0" if audio else "1:a:0",
            # at most 1080 px wide, even sizes, constant 30 fps, standard colour
            "-vf", "scale='min(1080,iw)':-2:flags=lanczos,fps=30,format=yuv420p",
            "-c:v", "libx264", "-profile:v", "high", "-level", "4.1", "-preset", "veryfast",
            "-crf", "20", "-maxrate", "8M", "-bufsize", "16M", "-g", "60",
            "-c:a", "aac", "-b:a", "128k", "-ar", "48000", "-ac", "2",
            "-shortest", "-movflags", "+faststart", str(out) + ".part.mp4"]
    run = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    part = out.parent / (out.name + ".part.mp4")
    if run.returncode != 0 or not part.exists():
        part.unlink(missing_ok=True)
        tail = (run.stderr or "").strip().splitlines()[-3:]
        from .platforms.base import PublishError
        raise PublishError("Couldn't convert the video for Instagram: " + " ".join(tail))
    part.replace(out)
    return out
