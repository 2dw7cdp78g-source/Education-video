"""Turn a selfie clip of the narrator into a cut-out presenter that lip-syncs to the narration.

    python3 pipeline/presenter.py CLIP.mov NARRATION.wav OUT_DIR a0:b0 [a1:b1 ...]

For each span (seconds in NARRATION.wav) it writes OUT_DIR/presenter_<i>.webm: a VP9 video with alpha, as long as the
span, at 30 fps. The clip is played forward and backward (ping-pong) to cover the length, continuing across spans.

  1. lip sync: Wav2Lip (GAN, 96 px) redraws the lower face to match the narration; only the mouth area is blended back
  2. sharpen: GFPGAN 1.4 redraws the lower face at 512 px (Wav2Lip only draws 96 px, which looks blurry)
  3. background: Robust Video Matting (MobileNetV3) cuts the person out; the bottom edge fades out softly

Models (ONNX, CPU) are fetched from GitHub into pipeline/cache/models on first use:
  wav2lip_gan_96.onnx   github.com/facefusion/facefusion-assets (models-3.0.0)
  gfpgan_1.4.onnx, yoloface_8n.onnx   github.com/facefusion/facefusion-assets (models-3.0.0)
  rvm_mobilenetv3_fp32.onnx   github.com/PeterL1n/RobustVideoMatting (v1.0.0)
"""
import subprocess
import sys
import urllib.request
from pathlib import Path

import cv2
import numpy as np
import onnxruntime as ort

HERE = Path(__file__).parent
MODELS = HERE / "cache" / "models"
URLS = {"gfpgan_1.4.onnx": "https://github.com/facefusion/facefusion-assets/releases/download/models-3.0.0/gfpgan_1.4.onnx",
        "yoloface_8n.onnx": "https://github.com/facefusion/facefusion-assets/releases/download/models-3.0.0/yoloface_8n.onnx",
        "wav2lip_gan_96.onnx": "https://github.com/facefusion/facefusion-assets/releases/download/models-3.0.0/wav2lip_gan_96.onnx",
        "rvm_mobilenetv3_fp32.onnx": "https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_mobilenetv3_fp32.onnx"}
FPS = 30
W, H = 720, 1280


def model(name):
    p = MODELS / name
    if not p.exists():
        MODELS.mkdir(parents=True, exist_ok=True)
        urllib.request.urlretrieve(URLS[name], p)
    return ort.InferenceSession(str(p), providers=["CPUExecutionProvider"])


def read_frames(clip):
    """Decode the clip upright (phone rotation applied), centre-cropped to 9:16 and scaled to W x H, BGR."""
    vf = f"fps={FPS},scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(clip), "-vf", vf, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                         capture_output=True, check=True).stdout
    return list(np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3))


def face_boxes(frames):
    """One face box per frame (x0, y0, x1, y1), smoothed over time. Wav2Lip wants forehead-to-chin, so pad the bottom."""
    cas = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    boxes, last = [], None
    for f in frames:
        g = cv2.cvtColor(f, cv2.COLOR_BGR2GRAY)
        found = cas.detectMultiScale(g, 1.1, 5, minSize=(W // 6, W // 6))
        if len(found):
            x, y, w, h = max(found, key=lambda b: b[2] * b[3])
            last = (x, y, x + w, y + int(h * 1.12))
        boxes.append(last)
    first = next(b for b in boxes if b is not None)
    boxes = [b or first for b in boxes]
    b = np.array(boxes, np.float32)
    k = 7   # moving average, so the pasted mouth does not jitter
    pad = np.pad(b, ((k // 2, k // 2), (0, 0)), mode="edge")
    sm = np.stack([pad[i:i + len(b)] for i in range(k)]).mean(0)
    return [tuple(int(round(v)) for v in r) for r in sm]


def mel(wav):
    """Wav2Lip's mel spectrogram (hparams of the original repo): 16 kHz, n_fft 800, hop 200, 80 mels, 55-7600 Hz, [-4, 4]."""
    import librosa
    y = librosa.effects.preemphasis(wav, coef=0.97)
    S = np.abs(librosa.stft(y=y, n_fft=800, hop_length=200, win_length=800))
    M = librosa.filters.mel(sr=16000, n_fft=800, n_mels=80, fmin=55, fmax=7600)
    S = 20 * np.log10(np.maximum(1e-5, M @ S)) - 20
    return np.clip(8 * ((S + 100) / 100) - 4, -4, 4).astype(np.float32)


def load_audio(path, a, b):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", str(path), "-ac", "1", "-ar", "16000",
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def lipsync(frames, boxes, order, m, sess):
    """(generator) Redraw the lower face of frames[order[i]] for mel window i; blend only the mouth area back."""
    n_mel = m.shape[1]
    for i, fi in enumerate(order):
        f = frames[fi].copy()
        x0, y0, x1, y1 = boxes[fi]
        face = cv2.resize(f[y0:y1, x0:x1], (96, 96), interpolation=cv2.INTER_AREA)
        masked = face.copy()
        masked[48:] = 0
        inp = np.concatenate([masked, face], axis=2).transpose(2, 0, 1)[None].astype(np.float32) / 255.0
        s = min(int(80 * i / FPS), max(0, n_mel - 16))
        chunk = m[:, s:s + 16]
        if chunk.shape[1] < 16:
            chunk = np.pad(chunk, ((0, 0), (0, 16 - chunk.shape[1])), mode="edge")
        pred = sess.run(None, {"source": chunk[None, None], "target": inp})[0][0].transpose(1, 2, 0)
        pred = (np.clip(pred, 0, 1) * 255).astype(np.uint8)
        bw, bh = x1 - x0, y1 - y0
        new = cv2.resize(pred, (bw, bh), interpolation=cv2.INTER_CUBIC)
        # soft mask: an ellipse over mouth and jaw, feathered, so cheeks and eyes stay the real video
        mask = np.zeros((bh, bw), np.float32)
        cv2.ellipse(mask, (bw // 2, int(bh * 0.74)), (int(bw * 0.30), int(bh * 0.21)), 0, 0, 360, 1.0, -1)
        mask = cv2.GaussianBlur(mask, (0, 0), bw * 0.05)[..., None]
        reg = f[y0:y1, x0:x1].astype(np.float32)
        f[y0:y1, x0:x1] = (reg * (1 - mask) + new.astype(np.float32) * mask).astype(np.uint8)
        yield f


FFHQ = np.array([[0.37691676, 0.46864664], [0.62285697, 0.46912813], [0.50123859, 0.61331904],
                 [0.39308822, 0.72541100], [0.61150205, 0.72490465]], np.float32) * 512   # eyes, nose, mouth corners


def landmarks(frames, sess):
    """Five face points per frame (YOLOv8 face), smoothed over time: used to align the face for GFPGAN."""
    s = 640 / max(H, W)
    out = []
    for f in frames:
        img = np.zeros((640, 640, 3), np.float32)
        r = cv2.resize(f, (round(W * s), round(H * s)))
        img[:r.shape[0], :r.shape[1]] = r
        x = ((img[..., ::-1] - 127.5) / 128.0).transpose(2, 0, 1)[None]
        o = sess.run(None, {"input": x})[0][0].T      # 8400 x 20: box(4), score, 5 x (x, y, conf)
        best = o[o[:, 4].argmax()]
        out.append(best[5:].reshape(5, 3)[:, :2] / s)
    kp = np.array(out, np.float32)
    k = 5
    pad = np.pad(kp, ((k // 2, k // 2), (0, 0), (0, 0)), mode="edge")
    return list(np.stack([pad[i:i + len(kp)] for i in range(k)]).mean(0))


def restore(frames, kps, order, sess):
    """(generator) GFPGAN on each lip-synced frame; only the lower face (nose to chin) is blended back."""
    m = np.zeros((512, 512), np.float32)
    cv2.ellipse(m, (256, 372), (150, 118), 0, 0, 360, 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), 22)
    for f, fi in zip(frames, order):
        M = cv2.estimateAffinePartial2D(kps[fi], FFHQ, method=cv2.LMEDS)[0]
        crop = cv2.warpAffine(f, M, (512, 512), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT)
        x = ((crop[..., ::-1].astype(np.float32) / 255 - 0.5) / 0.5).transpose(2, 0, 1)[None]
        y = sess.run(None, {"input": x})[0][0].transpose(1, 2, 0)
        y = (np.clip((y + 1) / 2, 0, 1) * 255)[..., ::-1]
        Mi = cv2.invertAffineTransform(M)
        back = cv2.warpAffine(y.astype(np.float32), Mi, (W, H), flags=cv2.INTER_LINEAR)
        mb = cv2.warpAffine(m, Mi, (W, H), flags=cv2.INTER_LINEAR)[..., None]
        yield (f.astype(np.float32) * (1 - mb) + back * mb).astype(np.uint8)


def matte(frames, sess, ratio=0.4):
    """(generator) Robust Video Matting, frame by frame with its recurrent state; yields RGBA frames."""
    rec = [np.zeros((1, 1, 1, 1), np.float32)] * 4
    dr = np.array([ratio], np.float32)
    fade = np.ones((H, 1), np.float32)
    n = int(H * 0.14)
    fade[H - n:, 0] = np.linspace(1, 0, n) ** 1.5     # soften the cut across the chest
    for f in frames:
        src = cv2.cvtColor(f, cv2.COLOR_BGR2RGB).transpose(2, 0, 1)[None].astype(np.float32) / 255.0
        fgr, pha, *rec = sess.run(None, {"src": src, "r1i": rec[0], "r2i": rec[1], "r3i": rec[2], "r4i": rec[3], "downsample_ratio": dr})
        rgb = (np.clip(fgr[0].transpose(1, 2, 0), 0, 1) * 255).astype(np.uint8)
        a = np.clip(pha[0, 0], 0, 1) * fade
        yield np.dstack([rgb, (a * 255).astype(np.uint8)])


def write_rgba(frames, path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          *(["-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", "26", "-row-mt", "1",
                             "-deadline", "good", "-cpu-used", "4"] if str(path).endswith(".webm") else ["-c:v", "png", "-pix_fmt", "rgba"]),
                          str(path)], stdin=subprocess.PIPE)
    for f in frames:
        p.stdin.write(f.tobytes())
    p.stdin.close()
    if p.wait():
        sys.exit(f"ffmpeg failed writing {path}")


def pingpong(n_src, start, count):
    cyc = list(range(n_src)) + list(range(n_src - 2, 0, -1))
    return [cyc[(start + i) % len(cyc)] for i in range(count)]


def main():
    clip, narr, out_dir, *spans = sys.argv[1:]
    ext = ".webm"   # VP9 with alpha: small, and streamed straight from the models
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    frames = read_frames(clip)
    boxes = face_boxes(frames)
    w2l, rvm, gfp = model("wav2lip_gan_96.onnx"), model("rvm_mobilenetv3_fp32.onnx"), model("gfpgan_1.4.onnx")
    kps = landmarks(frames, model("yoloface_8n.onnx"))
    pos = 0
    for k, sp in enumerate(spans):
        a, b = map(float, sp.split(":"))
        count = round((b - a) * FPS) + 2
        order = pingpong(len(frames), pos, count)
        pos += count
        synced = lipsync(frames, boxes, order, mel(load_audio(narr, a, b)), w2l)
        write_rgba(matte(restore(synced, kps, order, gfp), rvm), out_dir / f"presenter_{k}{ext}")
        print(f"presenter_{k}{ext}: {count} frames ({b - a:.2f} s)", flush=True)


if __name__ == "__main__":
    main()
