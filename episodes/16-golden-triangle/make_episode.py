"""Episode 16: THE GOLDEN TRIANGLE. Builds episode.json for the long documentary (16:9, about 12 minutes).

Who built one of the world's most notorious drug-producing regions? Colonial opium monopolies, a defeated Chinese
Nationalist army supplied in secret by the United States, the name's Cold War origin, Burma's 1963 decision to let its
own militias move opium on government roads (the reveal), the 1989 ceasefires, methamphetamine, the 2020s figures and
the casino zone; and why it matters to the world.

Narration and Burmese: lines.py (generated from the fact-checked SCRIPT-DRAFT.md). Visuals: story.py (from VISUALS.md).
Photos: images/ (Wikimedia Commons, credits.json). Drawings: art/ (RBS illustrations, labelled on screen).

Photos not yet in images/ are replaced by a labelled grey placeholder (output/16-golden-triangle/_placeholders/), so a
draft can be built before the licensed files arrive. A build with placeholders is a DRAFT: make_episode prints the list.

Build with:  python3 pipeline/build.py episodes/16-golden-triangle          (add --fast for a quick preview)
SAMPLE=a-b builds only scenes a..b (1-based, inclusive) for a style check.
"""
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from story import SCENES, IMG  # noqa: E402
from photos import MISSING, say_fix, swap  # noqa: E402

S = json.loads(json.dumps(SCENES))
if os.environ.get("SAMPLE"):
    a, b = (int(x) for x in os.environ["SAMPLE"].split("-"))
    S = S[a - 1:b]

IMGS = str(HERE / "images") + "/"
cf = HERE / "images" / "credits.json"
C = json.loads(cf.read_text()) if cf.exists() else {}

S = swap(S)

for sc in S:
    for ln in sc["lines"]:
        say_fix(ln)

ep = {
    "id": "16-golden-triangle",
    "title": "The Golden Triangle: who really built it?",
    "channel_html": "Research Based Story <b>· RBS</b>",
    "theme": "triangle",
    "evidence_style": "rail",
    "author_intro": False,
    "standard_outro": False,
    "music": {"style": "default", "level_lufs": -30},
    "burn_english_long": True,
    "subtitle_pop": True,
    "subtitle_my_bold": True,
    "subtitle_my_pop": False,     # Burmese still: no pop, no zoom
    "subtitle_my_box": False,     # no black box: dark outline around the letters
    "subtitle_chunk": 30,
    "subtitle_en_chunk": 30,
    "subtitle_my_min": 2.0, "subtitle_my_cross": 0.7, "subtitle_my_pack": 1600, "subtitle_my_latin_scale": 0.64,
    "subtitle_scale": 1.2,
    "subtitle_my_scale": 1.6,
    "long_length": [600, 780],    # owner: 10-13 min (target about 11:40-12:00)
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.13,
                 "gap_scale": 0.85, "lead": 0.3,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": [],
}

if (HERE / "package.py").exists():   # thumbnails, carousel, sources and upload text (kept apart from the narration)
    import package as PK  # noqa: E402
    ep.update(PK.package(HERE, IMGS, C, swap))

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(ln["en"].split()) for s in S for ln in s["lines"])
print(f"{len(S)} scenes, {sum(len(s['lines']) for s in S)} lines, {words} words (about {words / 150:.1f} min of speech)")
if MISSING:
    print(f"DRAFT: {len(MISSING)} photos missing, placeholders used: {', '.join(sorted(MISSING))}")
