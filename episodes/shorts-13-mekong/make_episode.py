"""Shorts pack 13: WHO CONTROLS THE MEKONG? Three vertical Shorts (1080x1920). Builds episode.json.

Companion to Episode 18 (episodes/18-mekong): photos, drawings, narration (lines.SHORT_LINES, fact-checked with the script)
and the visual plan (VISUALS.md §10.2) live there; the scenes are story.SHORTS.

  short-backwards     "The River That Flows Backwards"               (any time)
  short-blue          "Why Did the Mekong Turn Blue?"                (any time)
  short-four-signed   "Six Countries. Only Four Signed the Rules."   (post after the documentary: it gives away the reveal)

Length (caller decision 2, 30 Dec 2026): every Short is 75.0 s or less in total. There is no separate subscribe end card:
the last line already plays over the CTA card ("Subscribe for more untold stories from Southeast Asia", story._short_end),
and that card is held END_HOLD seconds after the voice ends (build.py "end_hold"). The voice stays at 1.13 (the ceiling).

Build with:  python3 pipeline/build.py episodes/shorts-13-mekong --only shorts
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent / "18-mekong"
sys.path.insert(0, str(EP))
from lines import SHORT_TITLES  # noqa: E402
from story import SHORTS, SHORT_END  # noqa: E402
import make_episode as EP18  # noqa: E402  (spoken forms and the file check; also rewrites the documentary's episode.json)

END_HOLD = 1.0


def place_rail(sc):
    """As shorts-12: bars put the rail under the title; story, world and terrain scenes put it lower (y 1000)."""
    if sc["type"] == "bars":
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 350)
        sc.setdefault("rows_top", 520)
    elif sc["type"] == "versus":   # stacked cards fill the middle: the rail goes in one row under the title
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 410)
        sc.setdefault("card_top", 520)
    elif sc["type"] == "view":
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 395)   # below the view's big title
        sc.setdefault("evidence_src_w", 880)
    elif sc["type"] == "board":    # rows start at y 520: the rail goes in one row between the title and the rows
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 400)
    elif sc["type"] in ("story", "world", "terrain"):
        sc.setdefault("evidence_top", 1000)


CAPTIONS = {
    "short-backwards": "Every year, one river in Cambodia stops and flows the other way. Why does it matter? "
                       "#Mekong #Cambodia #SoutheastAsia",
    "short-blue": "In late 2019, the muddy Mekong turned blue-green. Beautiful, and a warning. #Mekong #Rivers #SoutheastAsia",
    "short-four-signed": "Six countries share the Mekong. Only four signed its rules. #Mekong #Myanmar #SoutheastAsia",
}

S, OUT = [], []
for k, sh in enumerate(SHORTS, 1):
    scenes = json.loads(json.dumps(sh["scenes"]))
    first = scenes[0]
    first["cut_in"] = True           # the first line is spoken at once; the hook is on screen from frame 0
    if first["type"] != "reel":
        first["overlays"] = [o for o in first.get("overlays", []) if not (o.get("kind") == "text" and o.get("text") == sh["hook"])]
    for o in first.get("overlays", []):
        if o.get("at") == 0:
            o["at"] = -0.6
    idx = []
    for sc in scenes:
        place_rail(sc)
        if sc["type"] != "stick":
            sc["hook_pill"] = True
        idx.append(len(S))
        S.append(sc)
    o = {"id": sh["id"], "title": SHORT_TITLES[k], "hook": sh["hook"], "scenes": idx, "caption": CAPTIONS[sh["id"]],
         "hashtags": ["#Mekong", "#SoutheastAsia", "#Myanmar", "#ResearchBasedStory"],
         "endcard_title": sh.get("endcard_title", "Who Controls the Mekong?"), "end_hold": END_HOLD}
    if sh.get("after_documentary"):
        o["after_documentary"] = True
    OUT.append(o)

for sc in S:
    for ln in sc["lines"]:
        EP18.say_fix(ln)
EP18.check_files(S, "shorts")
for o in OUT:
    w = sum(len(ln["en"].split()) for i in o["scenes"] for ln in S[i]["lines"])
    print(f"{o['id']}: {len(o['scenes'])} scenes, {w} words")

ep = {
    "id": "shorts-13-mekong",
    "title": "Shorts pack 13: Who Controls the Mekong?",
    "channel_html": "Research Based Story <b>· RBS</b>",
    "theme": "mekong",
    "evidence_style": "rail",
    "author_intro": False,
    "standard_outro": False,
    "short_endcard_kicker": SHORT_END["kicker"],
    "short_cta": SHORT_END["cta"],
    "short_endcard_len": SHORT_END["len"],   # unused while every Short has end_hold (no separate end card)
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
    "subtitle_my_top": 1338,   # as shorts-11 and -12: clear of the English line above
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.13,
                 "gap_scale": 0.5, "lead": 0.2,   # 1.13 is the ceiling (owner); Shorts up to 75 s
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": OUT,
    "sources": ["Every claim and its source: episodes/18-mekong/FACTCHECK.md and RESEARCH.md."],
    "upload": {"titles": ["Who Controls the Mekong? Three Shorts"],
               "description": "Three standalone Shorts. See the Shorts section for each caption.",
               "footer": "Narration: AI voice. Music: original. Photos: the owner's, captioned on screen. Maps and drawings: RBS.",
               "tags": ["Mekong", "Tonle Sap", "Mekong Delta", "Myanmar", "Laos", "Southeast Asia", "rivers", "documentary"],
               "hashtags": ["#Mekong", "#SoutheastAsia", "#Myanmar"]},
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
