"""Shorts pack 08: Myanmar's 135 national races, three Shorts. Builds episode.json.

Companion to Episode 14 (episodes/14-135-races), which holds the photos, the relief map, story.py (script + Burmese
subtitles) and RESEARCH.md. Short 1: the 135 races in a minute. Short 2: where the number 135 came from.
Short 3: who was left off the list.
Build with:  python3 pipeline/build.py episodes/shorts-08-135-races --only shorts
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
EP = HERE.parent / "14-135-races"
sys.path.insert(0, str(EP))
from story import CHAPTERS, QUICK, SHORTS, scene, merge_groups  # noqa: E402

cf = EP / "images" / "credits.json"
C = json.loads(cf.read_text()) if cf.exists() else {}
IMG = str((EP / "images").resolve()) + "/"

S, OUT = [], []
for sh in SHORTS:
    body = sh.get("body") or [sl for _, ch in CHAPTERS for sl in ch if sh["sh"] in sl.get("sh", "") and sl.get("only") != "long"]
    if sh["sh"] == "1":
        body += QUICK
    slides = [sh["intro"]] + body + [sh["end"]]
    scs = merge_groups([scene(sl, "short", IMG, C) for sl in slides], slides)
    idx = list(range(len(S), len(S) + len(scs)))
    S += scs
    OUT.append({"id": sh["id"], "hook": sh["hook"], "scenes": idx, "caption": sh["caption"],
                "hashtags": sh["hashtags"], "endcard_title": sh["endcard_title"]})
    if sh.get("presenter"):
        OUT[-1]["presenter"] = {**{k: v for k, v in sh["presenter"].items() if k != "clip"},
                                "src": str((HERE / "presenter" / sh["presenter"]["clip"]).resolve())}
        for si in idx:   # make room: subtitles go where each layout has free space, clear of the presenter's head
            sc = S[si]
            if sc.get("type") == "cards":
                sc["compact"] = True
                for l in sc["lines"]:
                    l["sub_v"] = [1470, 1160]   # between the heading and the (compact) cards
            elif sc.get("big"):
                for l in sc["lines"]:
                    l["sub_v"] = [1640, 1330]   # above the big number
        OUT[-1]["altered"] = ("The narrator appears on camera, with the mouth re-animated by AI (lip sync) to match the narration. "
                              "It is the narrator's own face and view, but YouTube asks for the label when a real person's face is altered.")
    w = sum(len(sl["en"].split()) for sl in slides)
    print(f"{sh['id']}: {len(scs)} scenes, {w} words (about {w * .45:.0f} s)")

ep = {
    "id": "shorts-08-135-races",
    "title": "Shorts pack 08: Myanmar's 135 national races",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "theme": "loom",
    "subtitle_en_chunk": 30,
    "subtitle_chunk": 22,
    "subtitle_my_min": 2.0,
    "subtitle_my_cap": 58,
    "subtitle_my_bold": True,
    "subtitle_pop": True,
    "author_intro": False,
    "short_endcard_kicker": "Follow for more",
    "standard_outro": False,
    "music": {"style": "pulse", "level_lufs": -25},
    "subtitle_scale": 1.3,
    "subtitle_my_scale": 2.4,
    "subtitle_v_margins": [670, 400],
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.08,
                 "gap_scale": 0.6, "lead": 0.15,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": OUT,
    "sources": ["See episodes/14-135-races/RESEARCH.md for every claim and its source.",
                "Photos: Wikimedia Commons, each with its author and licence (episodes/14-135-races/images/CREDITS.md).",
                "Map: AWS Terrain Tiles (SRTM) and Natural Earth."],
    "upload": {"titles": ["Shorts pack 08: Myanmar's 135 national races"], "description": "Three standalone Shorts. See the Shorts section for each caption.",
               "footer": "Narration: AI voice. Music: original. Photos: Wikimedia Commons, each with its author and licence.",
               "tags": [], "hashtags": ["#Myanmar", "#Burma"]},
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
