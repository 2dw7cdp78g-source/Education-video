"""Shorts pack 05: U Thant, two Shorts. Builds episode.json.

Companion to Episode 11 (episodes/11-u-thant), which holds the photos, story.py (script + Burmese subtitles) and
RESEARCH.md. Short 1: his life story, Pantanaw to the UN. Short 2: his gift to the world (Cuba 1962, new nations,
UN bodies, Earth Day, the Nobel he never got).
Build with:  python3 pipeline/build.py episodes/shorts-05-u-thant --only shorts
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
EP11 = HERE.parent / "11-u-thant"
sys.path.insert(0, str(EP11))
from story import CHAPTERS, SHORTS, scene  # noqa: E402

cf = EP11 / "images" / "credits.json"
C = json.loads(cf.read_text()) if cf.exists() else {}
IMG = "../11-u-thant/images/"

S, OUT = [], []
for sh in SHORTS:
    slides = [sh["intro"]] + [sl for _, ch in CHAPTERS for sl in ch
                              if sh["sh"] in sl.get("sh", "") and sl.get("only") != "long"] + [sh["end"]]
    idx = []
    for sl in slides:
        idx.append(len(S))
        S.append(scene(sl, "short", IMG, C))
    OUT.append({"id": sh["id"], "hook": sh["hook"], "scenes": idx, "caption": sh["caption"],
                "hashtags": sh["hashtags"], "endcard_title": sh["endcard_title"]})
    w = sum(len(sl["en"].split()) for sl in slides)
    print(f"{sh['id']}: {len(slides)} slides, {w} words (about {w * .49:.0f} s)")

ep = {
    "id": "shorts-05-u-thant",
    "title": "Shorts pack 05: U Thant",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "theme": "punch",
    "subtitle_en_chunk": 30,
    "subtitle_chunk": 22,
    "subtitle_my_bold": True,
    "subtitle_pop": True,
    "author_intro": False,
    "short_endcard_kicker": "Follow for more",
    "standard_outro": False,
    "music": {"style": "pulse", "level_lufs": -27},
    "subtitle_scale": 1.3,
    "subtitle_my_scale": 3.0,
    "subtitle_v_margins": [670, 400],
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.06,
                 "gap_scale": 0.8, "lead": 0.15,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": OUT,
    "sources": ["See episodes/11-u-thant/RESEARCH.md for every claim and its source.",
                "Photos: Wikimedia Commons, each with its author and licence (episodes/11-u-thant/images/CREDITS.md)."],
    "upload": {"titles": ["Shorts pack 05: U Thant"], "description": "Two standalone Shorts. See the Shorts section for each caption.",
               "footer": "Narration: AI voice. Music: original. Photos: Wikimedia Commons, each with its author and licence.",
               "tags": [], "hashtags": ["#UThant"]},
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
