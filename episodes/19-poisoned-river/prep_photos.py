"""Episode 19 photo prep (Creative Director, 1 Jan 2027). Reproducible: python3 episodes/19-poisoned-river/prep_photos.py

- Converts the owner's usable screenshots in images/raw/*.png to images/o_<key>.jpg (same size, quality 90).
  Nothing is cropped: photographers' and map watermarks (the "Google" mark on mine_satellite) stay in the frame.
- People photos get a LIGHT face blur (owner, 1 Jan 2027: "faces are needed to be blurred a little bit"): an
  elliptical, feathered Gaussian blur over each face, strong enough that no one can be identified, soft enough that the
  frame still reads as a photo. Only the derivative o_<key>_fb.jpg is written for those five; the unblurred original
  is never converted, so it cannot reach the screen by mistake (story.NOT_ON_SCREEN lists the keys as a second guard).
- NEVER converted (owner: stock or unsuitable): river_aerial_dusk (stock-style), open_pit_mine (probably a jade mine,
  wrong place). check_files in make_episode.py refuses them too.

Face boxes are (x0, y0, x1, y1) in raw pixels (all raws are 1170 px wide), measured on gridded crops.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
RAW, OUT = HERE / "images" / "raw", HERE / "images"

PLAIN = ["river_town_aerial", "mine_satellite", "confluence_aerial", "riverside_farm", "mine_valley_kachin"]
NEVER = {"river_aerial_dusk", "open_pit_mine"}
FACES = {
    "sampling_boat": [(640, 155, 690, 218), (650, 225, 680, 260), (728, 200, 780, 292), (1070, 230, 1170, 318)],
    "fishers_boat": [(585, 142, 655, 205), (432, 198, 497, 252)],
    "officials_sampling": [(585, 355, 662, 448), (698, 395, 788, 472)],
    "sediment_sampling": [(412, 12, 478, 128), (488, 208, 608, 328)],
    "riverbank_boat": [(142, 242, 228, 318), (342, 422, 415, 488)],
}
PAD = 0.18        # grow each box by 18% so hairlines and ears are covered
FEATHER = 9       # px of soft edge on the mask


def blur_faces(im, boxes):
    im = im.convert("RGB")
    W, H = im.size
    mask = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(mask)
    for x0, y0, x1, y1 in boxes:
        px, py = (x1 - x0) * PAD, (y1 - y0) * PAD
        d.ellipse((max(0, x0 - px), max(0, y0 - py), min(W, x1 + px), min(H, y1 + py)), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(FEATHER))
    side = max(max(x1 - x0, y1 - y0) for x0, y0, x1, y1 in boxes)
    soft = im.filter(ImageFilter.GaussianBlur(max(7, side / 7)))   # light, but no features survive
    return Image.composite(soft, im, mask)


def save(im, path):
    buf = path.with_suffix(".tmp.jpg")
    im.convert("RGB").save(buf, "JPEG", quality=90, optimize=True)
    if path.exists() and path.read_bytes() == buf.read_bytes():
        buf.unlink()
        return False
    buf.replace(path)
    return True


def main():
    for key in PLAIN:
        p = OUT / f"o_{key}.jpg"
        print(("wrote " if save(Image.open(RAW / f"{key}.png"), p) else "same  ") + p.name)
    for key, boxes in FACES.items():
        p = OUT / f"o_{key}_fb.jpg"
        print(("wrote " if save(blur_faces(Image.open(RAW / f"{key}.png"), boxes), p) else "same  ") + p.name)
    for key in NEVER:
        stray = OUT / f"o_{key}.jpg"
        if stray.exists():
            stray.unlink()
            print("removed", stray.name)


if __name__ == "__main__":
    main()
