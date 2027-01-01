"""Shaded-relief basemap of Myanmar from real elevation data, for the tilted 3D map scene (scene_terrain).

Elevation: Terrarium tiles from the AWS Terrain Tiles open dataset (s3.amazonaws.com/elevation-tiles-prod), built from
SRTM and other public sources. Rivers and lakes: Natural Earth 1:10m (public domain).

Usage: python3 relief.py OUT_DIR [zoom] [W,S,E,N]
(ep19, opt-in: the optional bbox builds a detailed relief of a smaller area, e.g. 97.8,18.4,101.0,21.6 at zoom 10;
without it the default Myanmar bbox is used exactly as before.)
Writes OUT_DIR/relief.jpg (Web Mercator, zoom-level pixels) and OUT_DIR/relief.json (bbox in pixels + zoom), plus
OUT_DIR/rivers.json (river polylines in the same pixel space).
"""
import io
import json
import math
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

HERE = Path(__file__).resolve().parent
CACHE = HERE / "cache"
BBOX = (89.5, 8.6, 103.0, 29.2)   # lon W, lat S, lon E, lat N: Myanmar plus a margin of its neighbours
UA = {"User-Agent": "EduVideoPipeline/1.1 (non-commercial educational video research)"}


def px(lon, lat, z):
    """Global Web Mercator pixel coordinates at zoom z (256-px tiles)."""
    n = 256 * 2 ** z
    r = math.radians(lat)
    return (lon + 180) / 360 * n, (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * n


def fetch(url, dst):
    if dst.exists():
        return dst.read_bytes()
    dst.parent.mkdir(parents=True, exist_ok=True)
    for a in range(4):
        try:
            d = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()
            dst.write_bytes(d)
            return d
        except Exception as e:  # network hiccup: retry with a pause
            print("retry", url, e, flush=True)
            time.sleep(3 + a * 3)
    raise SystemExit(f"could not download {url}")


def elevation(z):
    W, S, E, N = BBOX
    x0, y0 = px(W, N, z)
    x1, y1 = px(E, S, z)
    tx0, ty0, tx1, ty1 = int(x0 // 256), int(y0 // 256), int(x1 // 256), int(y1 // 256)
    big = np.zeros(((ty1 - ty0 + 1) * 256, (tx1 - tx0 + 1) * 256), np.float32)
    for tx in range(tx0, tx1 + 1):
        for ty in range(ty0, ty1 + 1):
            d = fetch(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{tx}/{ty}.png", CACHE / f"dem{z}" / f"{tx}_{ty}.png")
            a = np.asarray(Image.open(io.BytesIO(d)).convert("RGB")).astype(np.float32)
            big[(ty - ty0) * 256:(ty - ty0 + 1) * 256, (tx - tx0) * 256:(tx - tx0 + 1) * 256] = a[..., 0] * 256 + a[..., 1] + a[..., 2] / 256 - 32768
    ox, oy = tx0 * 256, ty0 * 256
    cx0, cy0, cx1, cy1 = int(x0 - ox), int(y0 - oy), int(x1 - ox), int(y1 - oy)
    return big[cy0:cy1, cx0:cx1], (int(x0), int(y0))


def hillshade(dem, cell, az, alt):
    gy, gx = np.gradient(dem, cell)
    slope = np.arctan(np.hypot(gx, gy) * 1.0)
    aspect = np.arctan2(-gx, gy)
    a, b = math.radians(az), math.radians(alt)
    return np.clip(np.sin(b) * np.cos(slope) + np.cos(b) * np.sin(slope) * np.cos(a - aspect), 0, 1)


# hypsometric tint stops: metres -> colour (lush lowland green, dry plains, hills, high mountains, snow)
STOPS = [(0, (64, 120, 72)), (60, (92, 140, 78)), (250, (150, 160, 92)), (600, (178, 160, 104)), (1200, (150, 118, 84)),
         (2200, (128, 100, 84)), (3500, (170, 160, 156)), (4800, (246, 246, 250))]


def tint(dem):
    out = np.zeros(dem.shape + (3,), np.float32)
    h = np.clip(dem, 0, None)
    for c in range(3):
        out[..., c] = np.interp(h, [s[0] for s in STOPS], [s[1][c] for s in STOPS])
    return out


def rivers(z, origin, size):
    """Natural Earth rivers and lake centrelines inside the bbox, in local pixels, with their scale rank."""
    import shapefile  # pyshp
    zp = fetch("https://naturalearth.s3.amazonaws.com/10m_physical/ne_10m_rivers_lake_centerlines.zip", CACHE / "ne_rivers.zip")
    zf = zipfile.ZipFile(io.BytesIO(zp))
    r = shapefile.Reader(shp=io.BytesIO(zf.read("ne_10m_rivers_lake_centerlines.shp")),
                         dbf=io.BytesIO(zf.read("ne_10m_rivers_lake_centerlines.dbf")))
    names = [f[0] for f in r.fields[1:]]
    W, S, E, N = BBOX
    out = []
    for sr in r.iterShapeRecords():
        rec = dict(zip(names, sr.record))
        bx = sr.shape.bbox
        if bx[2] < W or bx[0] > E or bx[3] < S or bx[1] > N:
            continue
        pts = sr.shape.points
        parts = list(sr.shape.parts) + [len(pts)]
        for i in range(len(parts) - 1):
            line = []
            for lon, lat in pts[parts[i]:parts[i + 1]]:
                x, y = px(lon, lat, z)
                line.append((round(x - origin[0], 1), round(y - origin[1], 1)))
            out.append({"name": rec.get("name") or "", "rank": rec.get("scalerank", 10), "pts": line})
    return out


CONTEXT = (72.0, -6.0, 118.0, 38.0)   # the wider region under the detailed map, so a tilted camera never sees an edge


def render(dem, z, lat_mid):
    """Hypsometric tint + multi-directional hillshade, sea in deep blue."""
    cell = 40075016.7 * math.cos(math.radians(lat_mid)) / (256 * 2 ** z)
    sea = dem <= 0.5
    d = np.where(sea, 0, dem)
    ex = 2.2  # vertical exaggeration so hills read at video size
    hs = (0.55 * hillshade(d * ex, cell, 315, 40) + 0.25 * hillshade(d * ex, cell, 270, 50) + 0.20 * hillshade(d * ex, cell, 0, 55))
    img = np.clip(tint(d) * (0.35 + 0.85 * hs[..., None]), 0, 255)
    sea_c = np.array([22, 52, 82], np.float32)
    land = Image.fromarray((~sea * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(10 * 2 ** (z - 8) if z >= 8 else 3))
    glow = np.asarray(land).astype(np.float32)[..., None] / 255
    img = np.where(sea[..., None], sea_c + glow * np.array([30, 48, 54]), img)
    return Image.fromarray(img.astype(np.uint8))


def build(out_dir, z=8):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    global BBOX
    keep = BBOX
    BBOX = CONTEXT
    cdem, corigin = elevation(5)
    BBOX = keep
    render(cdem, 5, 20).save(out_dir / "context.jpg", quality=88)
    dem, origin = elevation(z)
    im = render(dem, z, (BBOX[1] + BBOX[3]) / 2)
    # rivers drawn into the basemap (main rivers wider)
    try:
        rv = rivers(z, origin, im.size)
    except ImportError:   # ep19: pyshp not installed here; scenes draw their rivers from pipeline/data instead
        print("pyshp missing: no Natural Earth rivers in the basemap")
        rv = []
    dr = ImageDraw.Draw(im)
    for r in rv:
        w = 5 if r["rank"] <= 3 else 3 if r["rank"] <= 6 else 2
        dr.line(r["pts"], fill=(70, 130, 180), width=w, joint="curve")
    im.save(out_dir / "relief.jpg", quality=90)
    meta = {"zoom": z, "origin": origin, "size": im.size, "bbox": BBOX,
            "context": {"zoom": 5, "origin": corigin, "size": Image.open(out_dir / "context.jpg").size},
            "source": "Elevation: AWS Terrain Tiles (SRTM and others); rivers: Natural Earth"}
    (out_dir / "relief.json").write_text(json.dumps(meta))
    (out_dir / "rivers.json").write_text(json.dumps([r for r in rv if r["rank"] <= 6]))
    print("relief", im.size, "->", out_dir)


if __name__ == "__main__":
    if len(sys.argv) > 3:   # ep19 (opt-in): a custom bbox "W,S,E,N"
        BBOX = tuple(float(x) for x in sys.argv[3].split(","))
    build(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 8)
