"""Episode 16 helpers shared by the documentary and the Shorts (episodes/shorts-11-golden-triangle): photo placeholders
until the licensed files arrive, and the spoken forms the voice needs."""
import os
import re
from pathlib import Path

from story import IMG

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent

# ---- placeholders for photos that have not arrived yet (never published: the build report lists them)
PH_DIR = ROOT / "output" / "16-golden-triangle" / "_placeholders"
SHAPES = {"pano": (3000, 1000), "ciamap": (2400, 1356), "siammap": (1500, 2057), "patna": (2000, 1618), "scott": (2000, 1225),
          "bridge85": (2000, 1333), "sez": (2400, 1165), "kapok": (1600, 1200), "signs": (1600, 1200), "cap": (1600, 1200),
          "buddha": (1200, 1600), "weights": (1600, 1200), "green": (128, 175)}
MISSING = set()


def placeholder(key):
    from PIL import Image, ImageDraw, ImageFont
    PH_DIR.mkdir(parents=True, exist_ok=True)
    p = PH_DIR / f"c_{key}.jpg"
    if not p.exists():
        w, h = SHAPES.get(key, (1600, 1200))
        im = Image.new("RGB", (w, h), (64, 70, 80))
        d = ImageDraw.Draw(im)
        for x in range(-h, w, max(40, w // 30)):
            d.line([(x, 0), (x + h, h)], fill=(74, 80, 90), width=max(2, w // 300))
        fs = max(10, min(w, h) // 9)
        try:
            f = ImageFont.truetype(str(ROOT / "pipeline" / "fonts" / "Inter-Bold.otf"), fs)
        except OSError:
            f = ImageFont.load_default()
        t = f"PLACEHOLDER\nc_{key}.jpg"
        bb = d.multiline_textbbox((0, 0), t, font=f, align="center")
        d.multiline_text(((w - bb[2]) / 2, (h - bb[3]) / 2), t, font=f, fill=(225, 225, 225), align="center")
        im.save(p, quality=88)
    return str(p)


# ---- privacy: blur faces and plates in the published copy (the original in images/ is untouched).
# Boxes are fractions of the picture (x0, y0, x1, y1), checked by eye on the full-size file.
REDACT = {
    "bridge85": [(0.088, 0.675, 0.122, 0.740),    # woman with the head-cloth, left: face
                 (0.633, 0.789, 0.661, 0.819)],   # motorbike number plate
    "signs": [(0.297, 0.538, 0.326, 0.574),       # pickup driver behind the windscreen
              (0.235, 0.612, 0.263, 0.644)],      # pickup number plate
}
RD_DIR = ROOT / "output" / "16-golden-triangle" / "_redacted"


def redacted(path, key):
    from PIL import Image, ImageDraw, ImageFilter
    src = Path(path)
    RD_DIR.mkdir(parents=True, exist_ok=True)
    out = RD_DIR / src.name
    if not out.exists() or out.stat().st_mtime < src.stat().st_mtime:
        im = Image.open(src).convert("RGB")
        w, h = im.size
        for x0, y0, x1, y1 in REDACT[key]:
            b = (int(x0 * w), int(y0 * h), int(x1 * w), int(y1 * h))
            r = max(4, (b[2] - b[0]) // 5)
            pad = r * 2
            g = (max(0, b[0] - pad), max(0, b[1] - pad), min(w, b[2] + pad), min(h, b[3] + pad))
            blur = im.crop(g).filter(ImageFilter.GaussianBlur(r))
            mask = Image.new("L", blur.size, 0)
            ImageDraw.Draw(mask).ellipse((b[0] - g[0], b[1] - g[1], b[2] - g[0], b[3] - g[1]), fill=255)
            im.paste(blur, g[:2], mask.filter(ImageFilter.GaussianBlur(max(2, r // 2))))
        im.save(out, quality=94)
    return str(out)


def swap(o):
    if isinstance(o, dict):
        return {k: swap(v) for k, v in o.items()}
    if isinstance(o, list):
        return [swap(v) for v in o]
    if isinstance(o, str) and o.startswith(IMG) and not os.path.exists(o):
        key = re.match(r"c_(\w+)\.jpg", o[len(IMG):]).group(1)
        MISSING.add(key)
        return placeholder(key)
    if isinstance(o, str) and o.startswith(IMG):
        m = re.match(r"c_(\w+)\.jpg$", o[len(IMG):])
        if m and m.group(1) in REDACT:
            return redacted(o, m.group(1))
    return o


# ---- spoken forms the voice needs (the on-screen and subtitle text is unchanged)
SAY = {r"\bCIA\b": "C.I.A.", r"\bLintner\b": "Lint-ner", r"\bRBS\b": "R B S"}


def say_fix(line):
    s = line.get("say", line["en"])
    t = s
    for a, b in SAY.items():
        t = re.sub(a, b, t)
    if t != s:
        line["say"] = t


