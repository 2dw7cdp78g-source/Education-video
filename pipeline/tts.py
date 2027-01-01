"""AI narration with Kokoro (open-source, Apache-2.0: free for commercial use, runs locally)."""
import subprocess
import urllib.request
from pathlib import Path

import numpy as np
import soundfile as sf

MODELS = Path(__file__).resolve().parent / "models"
URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
FILES = ["kokoro-v1.0.onnx", "voices-v1.0.bin"]

VOICES = {  # friendly name -> (kokoro id, language)
    "michael": ("am_michael", "en-us"), "george": ("bm_george", "en-gb"),
    "emma": ("bf_emma", "en-gb"), "heart": ("af_heart", "en-us"),
}


def _model():
    MODELS.mkdir(exist_ok=True)
    for f in FILES:
        if not (MODELS / f).exists():
            print(f"Downloading voice model {f} ...")
            urllib.request.urlretrieve(URL + f, MODELS / f)
    from kokoro_onnx import Kokoro
    return Kokoro(str(MODELS / FILES[0]), str(MODELS / FILES[1]))


def narrate(lines, scene_of, chapter_scenes, cfg, out_wav):
    """Speak every line; return [(start, end)] per line and total length.

    Pauses: 0.45 s between sentences, 0.9 s between scenes, 1.3 s before a new part.
    """
    voice, lang = VOICES.get(cfg.get("voice", "george"), (cfg.get("voice"), cfg.get("lang", "en-us")))
    speed = cfg.get("speed", 0.95)
    k = _model()
    if cfg.get("blend"):  # mix several voices' style vectors, e.g. {"am_michael": .6, "am_onyx": .4}
        voice = sum(w * k.get_voice_style(v) for v, w in cfg["blend"].items())
        lang = cfg.get("lang", lang)
    lead = cfg.get("lead", 0.6)
    sr, chunks, times, t = 24000, [], [], lead
    segs = []   # per line: where the voice is actually speaking, as (start, end) seconds from the line's start
    chunks.append(np.zeros(int(sr * lead), dtype=np.float32))
    for i, l in enumerate(lines):
        if l.get("clip"):   # a recorded human clip (e.g. the narrator reading names) instead of the AI voice
            audio = load_clip(l["clip"], l.get("clip_range"), sr)
        else:
            audio, sr = k.create(l.get("say", l["en"]), voice=voice, speed=speed, lang=lang)
            audio = np.asarray(audio, dtype=np.float32)
        # trim leading/trailing near-silence so pauses are consistent
        idx = np.where(np.abs(audio) > 0.01)[0]
        if len(idx):
            audio = audio[max(0, idx[0] - int(0.03 * sr)): idx[-1] + int(0.08 * sr)]
        if l.get("max_pause"):   # ep19 Shorts (opt-in, per line): shorten long silences inside the line, never the words
            audio = cap_pauses(audio, sr, float(l["max_pause"]))
        d = len(audio) / sr
        segs.append(speech_segments(audio, sr))
        if i + 1 < len(lines):
            nxt = scene_of[i + 1]
            gap = 1.3 if (nxt != scene_of[i] and nxt in chapter_scenes) else 0.9 if nxt != scene_of[i] else 0.45
            if l.get("pause"):
                gap += l["pause"]
        else:
            gap = 1.2
        gap *= cfg.get("gap_scale", 1.0)
        times.append([t, t + d])
        chunks += [audio, np.zeros(int(sr * gap), dtype=np.float32)]
        t += d + gap
        print(f"  voice {i + 1}/{len(lines)}", end="\r", flush=True)
    print()
    raw = Path(out_wav).with_suffix(".raw.wav")
    sf.write(raw, np.concatenate(chunks), sr)
    fx = cfg.get("fx", "")  # optional colouring, e.g. a softer, warmer, slightly roomy voice
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af", (fx + "," if fx else "") + "loudnorm=I=-14:TP=-1.5:LRA=11",
                    "-ar", "48000", "-ac", "2", str(out_wav)], check=True)
    raw.unlink()
    # subtitles: each line runs until the next line starts (no flicker during short pauses)
    for i in range(len(times) - 1):
        times[i][1] = times[i + 1][0]
    # speech segments relative to each line's (possibly stretched) subtitle start
    rel = [[(a + t0 - times[i][0], b + t0 - times[i][0]) for a, b in segs[i]] for i, t0 in enumerate(x[0] for x in times)]
    times[0][0] = 0.0
    rel[0] = [(a + lead, b + lead) for a, b in segs[0]]
    return [tuple(x) for x in times], t, rel


def load_clip(path, rng=None, sr=24000):
    """A recording as mono float audio at sr: cut to rng=(start, end) seconds if given, cleaned (rumble, hiss) and
    brought to about the AI voice's loudness."""
    cmd = ["ffmpeg", "-v", "error"]
    if rng:
        cmd += ["-ss", f"{rng[0]:.3f}", "-to", f"{rng[1]:.3f}"]
    cmd += ["-i", str(path), "-af", "highpass=f=80,afftdn=nf=-25,loudnorm=I=-17:TP=-2:LRA=9", "-ar", str(sr), "-ac", "1", "-f", "f32le", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32).copy()


def cap_pauses(audio, sr, max_pause):
    """Shorten every silence inside one spoken line to at most max_pause seconds (half kept on each side, 10 ms fades at
    the joins). Only the quiet stretches between speech segments are cut; the speech itself is untouched."""
    segs = speech_segments(audio, sr)
    if len(segs) < 2:
        return audio
    out, pos, f = [], 0, int(0.01 * sr)
    for (a0, b0), (a1, b1) in zip(segs, segs[1:]):
        gap = a1 - b0
        if gap <= max_pause:
            continue
        keep = max_pause / 2
        cut0, cut1 = int((b0 + keep) * sr), int((a1 - keep) * sr)
        piece = audio[pos:cut0].copy()
        if len(piece) > f:
            piece[-f:] *= np.linspace(1, 0, f, dtype=np.float32)
        out.append(piece)
        pos = cut1
        nxt = audio[pos:pos + f].copy()
        if len(nxt) == f:
            audio = audio.copy()
            audio[pos:pos + f] = nxt * np.linspace(0, 1, f, dtype=np.float32)
    out.append(audio[pos:])
    return np.concatenate(out).astype(np.float32)


def speech_segments(audio, sr, frame=0.02, quiet=0.012, min_pause=0.12):
    """Split one spoken line into the stretches where the voice is talking; pauses of min_pause seconds or more split it."""
    n = int(sr * frame)
    k = len(audio) // n
    if k == 0:
        return [(0.0, len(audio) / sr)]
    rms = np.sqrt(np.mean(audio[:k * n].reshape(k, n) ** 2, axis=1))
    loud = rms > quiet
    out, start, last = [], None, None
    for i, v in enumerate(loud):
        if v:
            if start is None:
                start = i
            elif (i - last - 1) * frame >= min_pause:
                out.append((start * frame, (last + 1) * frame)); start = i
            last = i
    if start is not None:
        out.append((start * frame, (last + 1) * frame))
    return out or [(0.0, len(audio) / sr)]
