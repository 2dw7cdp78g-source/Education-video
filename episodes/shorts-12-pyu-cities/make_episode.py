"""Shorts pack 12: THE LOST CIVILIZATION OF MYANMAR (the Pyu city-states), three vertical Shorts (1080x1920).
Builds episode.json.

Companion to Episode 17 (episodes/17-pyu-cities): photos, drawings, narration (lines.SHORT_LINES, fact-checked with the
script) and the visual plan (VISUALS.md §10.2) live there; the scenes are story.SHORT1-3.

  short-orchestra        "The Orchestra That Crossed Asia"        (any time)
  short-four-languages   "The Stone That Speaks Four Languages"   (any time)
  short-before-angkor    "The City Before Angkor"                 (post after the documentary: it gives away the reveal)

Build with:  python3 pipeline/build.py episodes/shorts-12-pyu-cities --only shorts
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent / "17-pyu-cities"
sys.path.insert(0, str(EP))
from lines import SHORT_TITLES  # noqa: E402
from story import SHORTS  # noqa: E402
import make_episode as EP17  # noqa: E402  (spoken forms and the file check; also rewrites the documentary's episode.json)


def place_rail(sc):
    """As shorts-11: bars put the rail under the title; story, world and terrain scenes put it lower (y 1000)."""
    if sc["type"] == "bars":
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 350)
        sc.setdefault("rows_top", 520)
    elif sc["type"] == "versus":   # stacked cards fill the middle: the rail goes in one row under the title
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 410)
        sc.setdefault("card_top", 520)
    elif sc["type"] == "view":     # the Sri Ksetra diagram fills the middle: the rail goes in one row under the title
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 360)
        sc.setdefault("evidence_src_w", 880)   # the long diagram credit in two lines, clear of the title and the plan
    elif sc["type"] in ("story", "world", "terrain"):
        sc.setdefault("evidence_top", 1000)


CAPTIONS = {
    "short-orchestra": "In 802, 35 musicians from a city in today's Myanmar reached the capital of Tang China. "
                       "#History #Myanmar #Music",
    "short-four-languages": "One stone, four languages, and the key to a language nobody speaks today. #History #Myanmar #Language",
    "short-before-angkor": "Long before Angkor, a walled city of brick stood in today's Myanmar. How big was it? "
                           "#History #Archaeology #Myanmar",
}

S, OUT = [], []
for k, sh in enumerate(SHORTS, 1):
    scenes = json.loads(json.dumps(sh["scenes"]))
    first = scenes[0]
    first["cut_in"] = True           # the first line is spoken at once; the hook header is on screen from frame 0
    # the Shorts header already shows the hook from frame 0: drop the same words as a first-scene overlay (no duplicate)
    # (reel scenes do not draw the header, so there the hook overlay stays, on screen from frame 0)
    if first["type"] != "reel":
        first["overlays"] = [o for o in first.get("overlays", []) if not (o.get("kind") == "text" and o.get("text") == sh["hook"])]
    for o in first.get("overlays", []):
        if o.get("at") == 0:
            o["at"] = -0.6
    idx = []
    for sc in scenes:
        place_rail(sc)
        if sc["type"] != "stick":   # the hook header on a dark pill (stick scenes already ink it for their paper)
            sc["hook_pill"] = True
        idx.append(len(S))
        S.append(sc)
    OUT.append({"id": sh["id"], "title": SHORT_TITLES[k], "hook": sh["hook"], "scenes": idx, "caption": CAPTIONS[sh["id"]],
                "hashtags": ["#Pyu", "#Myanmar", "#History", "#ResearchBasedStory"],
                "endcard_title": "The Lost Civilization of Myanmar"})

for sc in S:
    for ln in sc["lines"]:
        EP17.say_fix(ln)
EP17.check_files(S, "shorts")
for o in OUT:
    w = sum(len(ln["en"].split()) for i in o["scenes"] for ln in S[i]["lines"])
    print(f"{o['id']}: {len(o['scenes'])} scenes, {w} words")

ep = {
    "id": "shorts-12-pyu-cities",
    "title": "Shorts pack 12: The Lost Civilization of Myanmar",
    "channel_html": "Research Based Story <b>· RBS</b>",
    "theme": "pyu",
    "evidence_style": "rail",
    "author_intro": False,
    "standard_outro": False,
    "short_endcard_kicker": "Full story on RBS",
    "short_cta": "Full documentary on YouTube",
    "short_endcard_len": 2.0,
    "music": {"style": "orchestral", "level_lufs": -29},
    "subtitle_pop": True,
    "subtitle_my_bold": True,
    "subtitle_my_pop": False,     # Burmese still: no pop, no zoom
    "subtitle_my_box": False,     # no black box: dark outline around the letters
    "subtitle_chunk": 22,
    "subtitle_en_chunk": 30,
    "subtitle_my_min": 2.0, "subtitle_my_cap": 50, "subtitle_my_latin_scale": 0.64,
    "subtitle_my_pack": 950, "subtitle_my_cross": 0.7,
    "subtitle_scale": 1.25,
    "subtitle_my_scale": 2.3,
    "subtitle_v_margins": [606, 400],
    "subtitle_my_top": 1338,   # as shorts-11: clear of the English line above
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.13,
                 "gap_scale": 0.5, "lead": 0.2,   # 1.13 is the ceiling (owner); Shorts up to 75 s
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": OUT,
    "sources": ["Every claim and its source: episodes/17-pyu-cities/FACTCHECK.md and RESEARCH.md."],
    "upload": {"titles": ["The Lost Civilization of Myanmar: three Shorts"],
               "description": "Three standalone Shorts. See the Shorts section for each caption.",
               "footer": "Narration: AI voice. Music: original. Photos: the owner's, captioned on screen. Maps and drawings: RBS.",
               "tags": ["Pyu", "Myanmar", "Sri Ksetra", "Bagan", "Angkor", "history", "archaeology", "documentary"],
               "hashtags": ["#Pyu", "#Myanmar", "#History"]},
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
