"""Find openly licensed photos on Wikimedia Commons, and never reuse a photo from an older video.

"Older video" means every picture in episodes/*/images, rbs/*/ and earlier Studio projects. A photo counts as
used when its Commons file name matches, its bytes match, or it looks the same (a small "difference hash"
catches resized or re-compressed copies of the same photo).
"""
import hashlib
import html
import json
import re
import time
from io import BytesIO
from pathlib import Path

import httpx

from .. import config

API = "https://commons.wikimedia.org/w/api.php"
# Wikimedia asks automated clients to name themselves; this names the tool, not the person using it.
HEADERS = {"User-Agent": "RBS-Studio/1.0 (personal documentary video tool)"}
OK_LICENCES = ("cc0", "public domain", "pd", "cc by", "cc-by", "attribution")
IMAGE_EXT = (".jpg", ".jpeg", ".png", ".webp")


def _norm_title(t):
    t = re.sub(r"^file:", "", (t or "").strip(), flags=re.I)
    return re.sub(r"[\s_]+", " ", t).strip().lower()


def dhash(data):
    """64-bit difference hash of an image (None if Pillow can't read it)."""
    try:
        from PIL import Image
        im = Image.open(BytesIO(data)).convert("L").resize((9, 8))
    except Exception:
        return None
    px = list(im.getdata())
    bits = 0
    for row in range(8):
        for col in range(8):
            bits = (bits << 1) | (px[row * 9 + col] > px[row * 9 + col + 1])
    return bits


def _close(a, b, limit=6):
    return a is not None and b is not None and bin(a ^ b).count("1") <= limit


class UsedPhotos:
    """Everything that appeared in an earlier video. Built once per Studio run (cached on disk by file size+time)."""

    def __init__(self, exclude_project=None):
        self.titles, self.sha, self.hashes = set(), set(), []
        cache_file = config.DATA_DIR / "studio-used-photos.json"
        try:
            cache = json.loads(cache_file.read_text(encoding="utf-8"))
        except Exception:
            cache = {}
        new_cache = {}
        roots = [config.EPISODES_DIR, config.ROOT / "rbs", config.STUDIO_DIR]
        for root in roots:
            if not root.exists():
                continue
            for f in root.rglob("*"):
                if f.suffix.lower() not in IMAGE_EXT or not f.is_file():
                    continue
                if exclude_project and exclude_project in f.parents:
                    continue
                st = f.stat()
                key = f"{f}|{st.st_size}|{int(st.st_mtime)}"
                if key in cache:
                    sha, dh = cache[key]
                else:
                    data = f.read_bytes()
                    sha, dh = hashlib.sha1(data).hexdigest(), dhash(data)
                new_cache[key] = [sha, dh]
                self.sha.add(sha)
                if dh is not None:
                    self.hashes.append(dh)
            for cj in root.rglob("credits.json"):
                if exclude_project and exclude_project in cj.parents:
                    continue
                try:
                    data = json.loads(cj.read_text(encoding="utf-8"))
                except Exception:
                    continue
                for v in (data.values() if isinstance(data, dict) else data):
                    if isinstance(v, dict):
                        for k in ("title", "file", "full", "short"):
                            m = re.search(r"File:([^,|\]\)]+\.(?:jpe?g|png|tiff?|webp))", str(v.get(k, "")), re.I)
                            if m:
                                self.titles.add(_norm_title(m.group(1)))
                            if k == "title" and v.get(k):
                                self.titles.add(_norm_title(v[k]))
        try:
            config.DATA_DIR.mkdir(parents=True, exist_ok=True)
            cache_file.write_text(json.dumps(new_cache), encoding="utf-8")
        except OSError:
            pass

    def taken(self, title=None, data=None):
        if title and _norm_title(title) in self.titles:
            return True
        if data is not None:
            if hashlib.sha1(data).hexdigest() in self.sha:
                return True
            h = dhash(data)
            if any(_close(h, x) for x in self.hashes):
                return True
        return False

    def add(self, title, data):
        self.titles.add(_norm_title(title))
        self.sha.add(hashlib.sha1(data).hexdigest())
        h = dhash(data)
        if h is not None:
            self.hashes.append(h)


def _text(v):
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", v or ""))).strip()
    half = len(t) // 2
    if t and t[:half].strip() == t[half:].strip():  # Commons often repeats the author name in two spans
        t = t[:half].strip()
    return t


def _get(c, params, tries=4):
    for i in range(tries):
        r = c.get(API, params=params)
        if r.status_code == 429 or r.status_code >= 500:
            wait = r.headers.get("retry-after", "")
            time.sleep(min(int(wait), 60) if wait.isdigit() else 5 * (i + 1))
            continue
        r.raise_for_status()
        return r.json()
    raise RuntimeError("Wikimedia Commons is busy; try again in a minute")


def search(c, query, limit=12):
    """Candidate photos for a search, with licence and author."""
    data = _get(c, {"action": "query", "format": "json", "generator": "search", "gsrsearch": f"{query} filetype:bitmap",
                    "gsrnamespace": 6, "gsrlimit": limit, "prop": "imageinfo",
                    "iiprop": "url|size|mime|extmetadata", "iiurlwidth": 1920})
    pages = sorted((data.get("query") or {}).get("pages", {}).values(), key=lambda p: p.get("index", 0))
    out = []
    for p in pages:
        ii = (p.get("imageinfo") or [{}])[0]
        meta = ii.get("extmetadata") or {}
        lic = _text((meta.get("LicenseShortName") or {}).get("value"))
        low = lic.lower()
        if not lic or re.search(r"\b(nc|nd)\b|non-?commercial|no derivatives|fair use", low) \
                or not any(o in low for o in OK_LICENCES):
            continue
        if ii.get("mime") not in ("image/jpeg", "image/png") or ii.get("width", 0) < 1000:
            continue
        artist = _text((meta.get("Artist") or {}).get("value"))[:80] or "Unknown author"
        out.append({"title": p["title"], "url": ii.get("thumburl") or ii.get("url"), "width": ii.get("width"),
                    "height": ii.get("height"), "licence": lic, "artist": artist,
                    "page": ii.get("descriptionurl", ""),
                    "description": _text((meta.get("ImageDescription") or {}).get("value"))[:200]})
    return out


def fetch_photo(queries, dest, used, landscape=True, log=print):
    """Download the first suitable, unused photo for any of the queries to dest (a .jpg path).
    Returns the credit dict, or None."""
    with httpx.Client(headers=HEADERS, timeout=60, follow_redirects=True) as c:
        for q in queries:
            if not q:
                continue
            try:
                found = search(c, q)
            except Exception as e:  # one failed search shouldn't stop the whole video
                log(f"    photo search failed for '{q}': {e}")
                continue
            for cand in found:
                if landscape and cand["width"] < cand["height"] * 1.05:
                    continue
                if used.taken(title=cand["title"]):
                    continue
                try:
                    r = c.get(cand["url"])
                    r.raise_for_status()
                except Exception:
                    continue
                data = r.content
                if used.taken(data=data):
                    log(f"    skipped {cand['title']}: already used in an older video")
                    continue
                dest.parent.mkdir(parents=True, exist_ok=True)
                _save_jpg(data, dest)
                used.add(cand["title"], data)
                name = re.sub(r"^File:", "", cand["title"])
                return {"title": cand["title"], "query": q,
                        "short": f"{cand['artist']}, {cand['licence']}",
                        "full": f"\"{name}\" by {cand['artist']}, {cand['licence']}, via Wikimedia Commons: {cand['page']}"}
                # (Commons asks for author + licence + link; "full" goes in the description)
    return None


def _save_jpg(data, dest):
    try:
        from PIL import Image
        im = Image.open(BytesIO(data)).convert("RGB")
        if im.width > 1920:
            im = im.resize((1920, round(im.height * 1920 / im.width)))
        im.save(dest, "JPEG", quality=88)
    except Exception:
        Path(dest).write_bytes(data)
