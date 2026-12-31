"""Episode 18: THE RIVER THAT CONNECTS SIX COUNTRIES (Who Controls the Mekong?). Builds episode.json for the long
documentary (16:9, about 14 minutes), its thumbnails (A, B, C) and the 8-slide Instagram carousel.

Can six countries share one river when they have six different interests? China's upstream dams and the timing of water,
Laos's hydropower exports, Cambodia's backwards-flowing river and its fish, Vietnam's sinking delta and the blue river of
2019, then Myanmar's small corner of the basin and the reveal (July 2026: a Laos-Myanmar deal to study a border dam that,
according to analysts, would be larger than any other dam built or now planned on the Mekong downstream of China), the
1995 rules that bind only four of the six, and the blame fight over the 2019 drought.

Narration and Burmese: lines.py (owner approved; script-stage fact-check PASS, re-check 2 PASS). Visuals: story.py
(VISUALS.md). Photos: images/o_*.jpg (the owner's crops; FACTCHECK §4b captions; "Photo via <site>" or "Photographer
unknown"). Faces: o_fish_trader_boat only as the face-blurred o_fish_trader_boat_fb.jpg, o_delta_cracked_field only as
o_delta_cracked_field_crop.jpg (G7). Drawings: art/ (RBS; made by draw_art.py; labelled "Illustration" on screen).
Commons files are used only where downloaded and logged in images/credits.json (story.have()); the NASA pair could not be
fetched, so the blue river is a labelled illustration that carries both image dates (G11).

Build with:  python3 pipeline/build.py episodes/18-mekong          (add --fast for a quick preview)
SAMPLE=a-b builds only scenes a..b (1-based, inclusive) for a style check.
The Shorts are built from episodes/shorts-13-mekong.
"""
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from story import SCENES, STILLS, IMG, ART, NOT_ON_SCREEN, WARN  # noqa: E402

if WARN:   # story.py's robustness warnings (VISUALS: Production reads them and re-times by hand if needed)
    print("story.py warnings:\n  " + "\n  ".join(WARN))

S = json.loads(json.dumps(SCENES))
if os.environ.get("SAMPLE"):
    a, b = (int(x) for x in os.environ["SAMPLE"].split("-"))
    S = S[a - 1:b]

# ---- spoken forms the voice needs (on-screen and subtitle text unchanged); SCRIPT-DRAFT "Pronunciation" table. Kept here,
# not in pipeline/channel.json, so other episodes that say "Mekong" or "Shan" are not re-voiced.
SAY = {r"\bMekong\b": "May-kong", r"\bLancang\b": "Lahn-tsahng", r"\bYunnan\b": "Yoon-nahn", r"\bXiaowan\b": "Shyow-wahn",
       r"\bNuozhadu\b": "Nwaw-jah-doo", r"\bAalto\b": "Ahl-toh", r"\bXayaburi\b": "Sai-yah-boo-ree", r"\bNong Khai\b": "Nong Kai",
       r"\bTonle Sap\b": "Ton-lay Sahp", r"\bHun Manet\b": "Hoon Mah-net", r"\bBến Tre\b": "Ben Cheh", r"\bShan\b": "Shahn",
       r"\bSai\b": "Sigh", r"\bEyler\b": "Eye-ler", r"\bEl Niño\b": "El Neen-yo", r"\bRBS\b": "R B S"}


def say_fix(line):
    s = line.get("say", line["en"])
    t = s
    for a_, b_ in SAY.items():
        t = re.sub(a_, b_, t)
    if t != s:
        line["say"] = t


def check_files(obj, where="scenes"):
    """Every photo and drawing must exist (no placeholders); the originals with faces are never used; no open credit."""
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
            if any(o.endswith(f"/o_{k}.jpg") for k in NOT_ON_SCREEN):
                raise SystemExit(f"{where}: {o} must never be on screen (faces; VISUALS §1, G7)")
    walk(obj)
    if bad:
        raise SystemExit(f"{where}: missing files:\n  " + "\n  ".join(sorted(set(bad))))
    js = json.dumps(obj, ensure_ascii=False)
    if "[owner to" in js:
        raise SystemExit(f"{where}: a credit still says [owner to supply] (G18)")
    if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", js):
        raise SystemExit(f"{where}: an email address is in the scene data (no personal details on screen)")


for sc in S:
    for ln in sc["lines"]:
        say_fix(ln)
check_files(S)
check_files(STILLS, "stills")

SOURCES = [   # as in RESEARCH.md
    "Mekong River Commission: Overview of the Hydrology of the Mekong Basin (2005); Basin Development Strategy (2016); "
    "low-flow study (2021); the 1995 Agreement on the Cooperation for the Sustainable Development of the Mekong River Basin.",
    "UN-Water: transboundary waters (about 60% of the world's fresh water flows through shared basins).",
    "Mekong Dam Monitor (Stimson Center); Stimson Center & IUCN, Engineering the Mekong (2026); B. Eyler, Stimson Center (July 2026).",
    "T. Räsänen et al., \"Observed river discharge changes due to hydropower operations in the Upper Mekong Basin\", "
    "Journal of Hydrology (2017), Aalto University.",
    "P.S.J. Minderhoud et al., Nature Communications (2019) and Environmental Research Letters (2017): delta elevation and "
    "groundwater-pumping subsidence.",
    "G.M. Kondolf et al., Water Resources Research (2014); C. Hackney et al., Nature Sustainability (2020); S. Darby et al., "
    "Nature (2016): sediment, sand mining, tropical storms.",
    "NASA Earth Observatory, \"Mekong turns from brown to blue-green\" (Landsat 8, 27 Jan 2015 and 25 Jan 2020, near Huay Xai; "
    "Lauren Dauphin, using USGS Landsat data); National Geographic (2020). Shown as an RBS illustration, not the images.",
    "Eyes on Earth for the Mekong Water Data Initiative (2020); Ministry of Foreign Affairs of China; Tsinghua University & IWHR (2020).",
    "Published voices (names withheld): Voice of America (2021), NPR (9 Nov 2019, paraphrase), Al Jazeera (22 Apr 2020).",
    "The 2026 deal: KPL (Lao news agency), The Star, The Nation, Bangkok Post, South China Morning Post, Gridwatch (July 2026).",
    "Full claim-by-claim fact check: episodes/18-mekong/FACTCHECK.md in the project files.",
]

ep = {
    "id": "18-mekong",
    "title": "Who Controls the Mekong? The river that connects six countries",
    "channel_html": "Research Based Story <b>· RBS</b>",
    "theme": "mekong",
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
                 "gap_scale": 0.8, "lead": 0.3,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": [],
    "sources": SOURCES,
    "upload": {
        "titles": ["Who Controls the Mekong? The River That Connects Six Countries",
                   "The River That Connects Six Countries: Who Really Controls the Mekong?"],
        "description": ("One river feeds about 65 million people in its lower basin, and six countries share it. Who decides how "
                        "it is used?\n\n"
                        "On screen, every claim carries its evidence label (ESTABLISHED, DISPUTED, ESTIMATE, OPINION, ATTRIBUTED) "
                        "and its source. Drawings and diagrams are labelled 'Illustration'. No AI-generated images are used.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": ("Photo credits: the owner's photographs, each captioned on screen (photo via VOV, rts.ch, VietNamNet, seasia, "
                   "visitsaigon, baovanhoa, Vietnam News, moitruong; other photographers unknown); faces blurred or cropped out.\n"
                   "Narration: AI voice. Music: original. Maps, diagrams and drawings: RBS."),
        "tags": ["Mekong River", "Mekong dams", "who controls the Mekong", "Mekong River Commission", "Tonle Sap",
                 "Mekong Delta", "Xayaburi dam", "China dams Mekong", "Laos hydropower", "Myanmar", "Southeast Asia",
                 "water politics", "documentary"],
        "hashtags": ["#Mekong", "#SoutheastAsia", "#Myanmar", "#Water", "#ResearchBasedStory"],
    },
}
ep.update(STILLS)

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(ln["en"].split()) for s in S for ln in s["lines"])
print(f"{len(S)} scenes, {sum(len(s['lines']) for s in S)} lines, {words} words (about {words / 150:.1f} min of speech)")
