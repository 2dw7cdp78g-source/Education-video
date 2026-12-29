"""Episode 17: THE LOST CIVILIZATION OF MYANMAR (the Pyu city-states). Builds episode.json for the long documentary
(16:9, about 12 minutes), its thumbnails (A, B, C) and the 8-slide Instagram carousel.

How did an ancient civilization flourish in Myanmar, connect with the wider Asian world, and turn into something new?
Three World Heritage cities (Halin, Beikthano, Sri Ksetra), a network rather than an empire, water and brick, Buddhism
and Pali in gold, musicians at the Tang court in 802, the reveal (Sri Ksetra's walls enclosed more than ten times the
walled city of Bagan; "the largest city before Angkor?", attributed), the Nanzhao raid of 832, and the Myazedi stone.

Narration and Burmese: lines.py (owner approved; script-stage fact-check PASS). Visuals: story.py (VISUALS.md).
Photos: images/o_*.jpg (the owner's crops, FACTCHECK §4a captions, owner's credit lines). Drawings: art/ (RBS; made by
draw_art.py; drawings of the past are labelled "Illustration" on screen). No Commons files are used (owner decision:
the licence pass G4 is skipped; every Commons slot uses its fallback).

Build with:  python3 pipeline/build.py episodes/17-pyu-cities          (add --fast for a quick preview)
SAMPLE=a-b builds only scenes a..b (1-based, inclusive) for a style check.
The Shorts are built from episodes/shorts-12-pyu-cities.
"""
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from story import SCENES, STILLS, IMG, ART, NOT_ON_SCREEN  # noqa: E402

S = json.loads(json.dumps(SCENES))
if os.environ.get("SAMPLE"):
    a, b = (int(x) for x in os.environ["SAMPLE"].split("-"))
    S = S[a - 1:b]

# ---- spoken forms the voice needs (the on-screen and subtitle text is unchanged); checked with Kokoro's phonemiser
SAY = {r"\bPyu\b": "Pew", r"\bSri Ksetra\b": "Shree Kuh-shay-truh", r"\bHalin\b": "Hah-lin", r"\bKyansittha\b": "Chan-sit-tha",
       r"\bAnawrahta\b": "Ah-naw-rah-tah", r"\bNanzhao\b": "Nan-jow", r"\bChang'an\b": "Chahng-ahn", r"\bBagan\b": "Ba-gahn",
       r"\bKhmer\b": "Kuh-mair", r"\bTheravada\b": "Terra-vah-da", r"\bRBS\b": "R B S"}


def say_fix(line):
    s = line.get("say", line["en"])
    t = s
    for a_, b_ in SAY.items():
        t = re.sub(a_, b_, t)
    if t != s:
        line["say"] = t


def check_files(obj, where="scenes"):
    """Every photo and drawing must exist (no placeholders), and the photos that must never be shown are not used."""
    bad = []

    def walk(o):
        if isinstance(o, dict):
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
        elif isinstance(o, str) and (o.startswith(IMG) or o.startswith(ART)):
            if not os.path.exists(o):
                bad.append(o)
            if any(f"o_{k}." in o for k in NOT_ON_SCREEN):
                raise SystemExit(f"{where}: {o} must never be on screen (FACTCHECK §4a, owner)")
    walk(obj)
    if bad:
        raise SystemExit(f"{where}: missing files:\n  " + "\n  ".join(sorted(set(bad))))
    if "[owner to supply]" in json.dumps(obj, ensure_ascii=False):
        raise SystemExit(f"{where}: a credit still says [owner to supply]")


for sc in S:
    for ln in sc["lines"]:
        say_fix(ln)
check_files(S)
check_files(STILLS, "stills")

SOURCES = [   # titles as in RESEARCH.md (sources A-C)
    "UNESCO World Heritage List no. 1444, \"Pyu Ancient Cities\", decision 38 COM 8B.28 (22 June 2014), and the State Party "
    "reports; UNESCO Memory of the World Register: the Myazedi inscription (2015).",
    "J. Stargardt et al., \"Early urban archaeology in Southeast Asia: the first evidence for a Pyu habitation site at Sri "
    "Ksetra, Myanmar\", Antiquity (2015); J. Stargardt, G. Amable and B. Devereux, \"Irrigation is forever\" (2012). "
    "The Sri Ksetra phases on screen follow Stargardt & Amable, University of Cambridge (diagram: RBS, simplified, not their figure).",
    "T.O. Pryce et al., \"Late prehistoric and early historic chronology of Myanmar: a four-millennia sequence from Halin\", "
    "Antiquity (2024).",
    "B. Hudson, \"A thousand years before Bagan: radiocarbon dates and Myanmar's ancient Pyu cities\" (2018); Hudson, Nyein Lwin "
    "and Win Maung, \"The origins of Bagan: new dates and old inhabitants\" (2001).",
    "E. Moore, \"Interpreting Pyu material culture: Royal chronologies and finger-marked bricks\" (2004) and Early Landscapes "
    "of Myanmar (2007); M. Aung-Thwin, The Mists of Rāmañña (2005); Aung Thaw, Report on the Excavations at Beikthano (1968).",
    "C. Galloway, \"Ways of seeing a Pyu, Mon and Dvāravatī artistic continuum\" (2010).",
    "Fan Chuo, Man Shu (c. 863), trans. G.H. Luce (1961); New Tang History (1060), ch. 222; D.C. Twitchett and A.H. Christie, "
    "\"A medieval Burmese orchestra\", Asia Major (1959).",
    "J. Stargardt, \"The four oldest surviving Pali texts\" (1995); British Library Or.5340/A-B; C.O. Blagden, \"A preliminary "
    "study of the fourth text of the Myazedi inscriptions\", JRAS (1911); M. Miyake, \"The prehistory of Pyu\" (2021).",
    "T. Frasch, \"Pyu urns, Indian calendars and Myanmar culture\", JRAS (2024).",
    "Full claim-by-claim fact check: episodes/17-pyu-cities/FACTCHECK.md in the project files.",
]

ep = {
    "id": "17-pyu-cities",
    "title": "The Lost Civilization of Myanmar: the ancient cities history almost forgot",
    "channel_html": "Research Based Story <b>· RBS</b>",
    "theme": "pyu",
    "evidence_style": "rail",
    "author_intro": False,
    "standard_outro": False,
    "music": {"style": "orchestral", "level_lufs": -30},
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
    "long_length": [480, 900],    # FORMAT §2: 8-15 min
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.12,
                 "gap_scale": 0.85, "lead": 0.3,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": [],
    "sources": SOURCES,
    "upload": {
        "titles": ["The Lost Civilization of Myanmar: The Ancient Cities That History Almost Forgot",
                   "Before Angkor: The Forgotten Civilization of Southeast Asia"],
        "description": ("Long before Southeast Asia's most famous temples were built, walled cities of brick were already standing "
                        "in what is now Myanmar. Who built them, and were they really lost?\n\n"
                        "On screen, every claim carries its evidence label (ESTABLISHED, DISPUTED, ESTIMATE, OPINION, ATTRIBUTED) "
                        "and its source. Drawings of the past are labelled 'Illustration'. No AI-generated images are used.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": ("Photo credits: the owner's photographs, each captioned on screen; standing stones photo: Thiha the Traveller; "
                   "stupa photo via Behance; excavation photo via the Myanmar Ministry of Information; other photographers unknown.\n"
                   "Narration: AI voice. Music: original. Maps, diagrams and drawings: RBS."),
        "tags": ["Pyu", "Pyu city-states", "Sri Ksetra", "Halin", "Beikthano", "ancient Myanmar", "Burma history",
                 "Southeast Asia history", "before Angkor", "lost civilization", "World Heritage", "archaeology", "documentary"],
        "hashtags": ["#Pyu", "#Myanmar", "#History", "#Archaeology", "#ResearchBasedStory"],
    },
}
ep.update(STILLS)

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(ln["en"].split()) for s in S for ln in s["lines"])
print(f"{len(S)} scenes, {sum(len(s['lines']) for s in S)} lines, {words} words (about {words / 150:.1f} min of speech)")
