"""Shorts pack 14: THE POISONED RIVER. Three vertical Shorts (1080x1920). Builds episode.json.

Companion to Episode 19 (episodes/19-poisoned-river): photos, drawings, narration (lines.SHORT_LINES, fact-checked with the
script) and the visual plan (VISUALS.md §10.2) live there; the scenes are story.SHORTS.

  short-taps           "Why Were the Taps Turned Off?"                                  (any time)
  short-measured       "Measured, Suspected, Unknown: A Poisoned River"                 (any time)
  short-fingerprints   "Not Only Rare Earths: What the Arsenic Fingerprints Showed"     (post AFTER the documentary: the reveal)

As shorts-13: no separate subscribe end card; the last line plays over the CTA card (story._short_end), held END_HOLD seconds
after the voice ends (build.py "end_hold"). Voice 1.13 (the ceiling); every Short about 70-75 s.

Build with:  python3 pipeline/build.py episodes/shorts-14-poisoned-river --only shorts
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent / "19-poisoned-river"
sys.path.insert(0, str(EP))
from lines import SHORT_TITLES  # noqa: E402
from story import SHORTS, SHORT_END  # noqa: E402
import make_episode as EP19  # noqa: E402  (spoken forms and the file check; also rewrites the documentary's episode.json)

END_HOLD = 1.0


def place_rail(sc):
    """As shorts-13: bars put the rail under the title; story, world and terrain scenes put it lower (y 1000)."""
    if sc["type"] == "bars":
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 350)
        sc.setdefault("rows_top", 520)
    elif sc["type"] == "versus":
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 410)
        sc.setdefault("card_top", 520)
    elif sc["type"] == "view":
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 395)
        sc.setdefault("evidence_src_w", 880)
    elif sc["type"] == "board":
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 400)
    elif sc["type"] in ("story", "world", "terrain"):
        sc.setdefault("evidence_top", 1000)


CAPTIONS = {
    "short-taps": "In November 2026, the taps were turned off in 14 villages on Thailand's border with Myanmar. Why? "
                  "#Arsenic #Thailand #SoutheastAsia",
    "short-measured": "Arsenic in three border rivers: what was measured, what is suspected, what nobody knows yet. "
                      "#Arsenic #Mekong #SoutheastAsia",
    "short-fingerprints": "Early reports blamed rare-earth mines. The latest arsenic fingerprints pointed more to gold. "
                          "#Arsenic #Myanmar #SoutheastAsia",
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
    if sh.get("trim"):   # Production QC (Short 3 was 77.5 s): shorter pauses inside and between lines; every word is kept
        for j, i in enumerate(idx):
            for ln in S[i]["lines"]:
                ln["max_pause"] = sh["trim"]["max_pause"]
                if j < len(idx) - 1:
                    ln["pause"] = ln.get("pause", 0) + sh["trim"]["gap"]
    # the header pill: a short form where the hook is long (it is only the pill; the spoken hook and frame 0 are unchanged)
    o = {"id": sh["id"], "title": SHORT_TITLES[k], "hook": sh.get("pill", sh["hook"]), "scenes": idx, "caption": CAPTIONS[sh["id"]],
         "hashtags": ["#Arsenic", "#Mekong", "#Myanmar", "#Thailand", "#ResearchBasedStory"],
         "endcard_title": sh.get("endcard_title", "The Poisoned River"), "end_hold": END_HOLD}
    if sh.get("after_documentary"):
        o["after_documentary"] = True
    OUT.append(o)

for sc in S:
    for ln in sc["lines"]:
        EP19.say_fix(ln)
EP19.check_files(S, "shorts")
for o in OUT:
    w = sum(len(ln["en"].split()) for i in o["scenes"] for ln in S[i]["lines"])
    print(f"{o['id']}: {len(o['scenes'])} scenes, {w} words")

ep = {
    "id": "shorts-14-poisoned-river",
    "title": "Shorts pack 14: The Poisoned River",
    "channel_html": "Research Based Story <b>· RBS</b>",
    "theme": "arsenic",
    "evidence_style": "rail",
    "author_intro": False,
    "standard_outro": False,
    "short_endcard_kicker": SHORT_END["kicker"],
    "short_cta": SHORT_END["cta"],
    "short_endcard_len": SHORT_END["len"],   # unused while every Short has end_hold (no separate end card)
    "music": {"style": "orchestral", "level_lufs": -29},
    "subtitle_pop": True,
    "subtitle_my_bold": True,
    "subtitle_my_pop": False,
    "subtitle_my_box": False,
    "subtitle_chunk": 22,
    "subtitle_en_chunk": 30,
    "subtitle_my_min": 2.0, "subtitle_my_cap": 50, "subtitle_my_latin_scale": 0.64,
    "subtitle_my_pack": 950, "subtitle_my_cross": 0.7,
    "subtitle_scale": 1.25,
    "subtitle_my_scale": 2.3,
    "subtitle_v_margins": [606, 400],
    "subtitle_my_top": 1338,
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.13,
                 "gap_scale": 0.5, "lead": 0.2,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": OUT,
    "sources": ["Every claim and its source: episodes/19-poisoned-river/FACTCHECK.md and RESEARCH.md."],
    "upload": {"titles": ["The Poisoned River: Three Shorts"],
               "description": "Three standalone Shorts. See the Shorts section for each caption. "
                              "Some photos are examples only and may not show the exact places described.",
               "footer": "Narration: AI voice. Music: original. Photos: the owner's, captioned on screen, faces blurred. Maps and drawings: RBS.",
               "tags": ["arsenic", "Mae Sai", "Mekong", "Myanmar", "Thailand", "Southeast Asia", "rivers", "documentary"],
               "hashtags": ["#Arsenic", "#Mekong", "#Myanmar", "#Thailand"]},
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
