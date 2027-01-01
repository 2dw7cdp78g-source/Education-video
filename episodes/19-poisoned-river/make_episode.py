"""Episode 19: THE POISONED RIVER (How Mines in Myanmar Are Linked to Arsenic in Thailand's Rivers). Builds episode.json for
the long documentary (16:9, about 13-14 minutes), its thumbnails (A, B, C) and the 8-slide Instagram carousel.

What happens when mining for the minerals the world needs is linked to arsenic in the water flowing toward your home? The
taps turned off in Mae Sai (Nov 2026), the three rivers from Shan State (the Kok, the Sai, the Ruak), the two kinds of mine,
the measurements river by river, the human cost, the conflict economy, then the reveal (late-2026 arsenic fingerprints
matched more of the extra arsenic to gold or sulphide-ore mining than to rare earths, in both rivers, as area estimates),
Thailand's own place in the chain, and who is responsible: what is measured, what is suspected, what nobody knows yet.

Narration and Burmese: lines.py (owner approved 1 Jan 2027; fact-check PASS). Visuals: story.py (VISUALS.md). Photos:
images/o_*.jpg, made by prep_photos.py from the owner's screenshots; every photo is labelled "Example image" on screen;
the five with people are used only face-blurred (o_<key>_fb.jpg). Drawings and schematic maps: art/ (draw_art.py,
labelled "Illustration"). Relief: map/ (pipeline/relief.py at zoom 10, 97.8-101.0°E, 18.4-21.6°N).

Build with:  python3 pipeline/build.py episodes/19-poisoned-river          (add --fast for a quick preview)
SAMPLE=a-b builds only scenes a..b (1-based, inclusive) for a style check.
The Shorts are built from episodes/shorts-14-poisoned-river.
"""
import json
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from story import SCENES, STILLS, IMG, ART, MAP, NOT_ON_SCREEN, NEVER, WARN  # noqa: E402

if WARN:   # story.py's robustness warnings (Production reads them and re-times by hand if needed)
    print("story.py warnings:\n  " + "\n  ".join(WARN))

S = json.loads(json.dumps(SCENES))
if os.environ.get("SAMPLE"):
    a, b = (int(x) for x in os.environ["SAMPLE"].split("-"))
    S = S[a - 1:b]

# ---- spoken forms the voice needs (on-screen and subtitle text unchanged); SCRIPT-DRAFT "Pronunciation" table. Kept here,
# not in pipeline/channel.json, so other episodes that say "Mekong" or "Shan" are not re-voiced. Order matters: "Mae Sai"
# before "Sai", the "Chiang" names before anything shorter.
SAY = {r"\bMae Sai\b": "May Sigh", r"\bTachileik\b": "Tah-chee-layk", r"\bChiang Mai\b": "Chyang My",
       r"\bChiang Rai\b": "Chyang Rye", r"\bChiang Saen\b": "Chyang Sen", r"\bSai\b": "Sigh", r"\bRuak\b": "Roo-ak",
       r"\bMekong\b": "May-kong", r"\bShan\b": "Shahn", r"\bWa\b": "Wah", r"\bGuilin\b": "Gway-lin",
       r"\bMongabay\b": "Mon-ga-bay", r"\bRBS\b": "R B S"}


def say_fix(line):
    s = line.get("say", line["en"])
    t = s
    for a_, b_ in SAY.items():
        t = re.sub(a_, b_, t)
    if t != s:
        line["say"] = t


def check_files(obj, where="scenes"):
    """Every photo, drawing and map must exist (no placeholders); the originals with faces and the two refused photos are
    never used; no open credit; no email address."""
    bad = []

    def walk(o):
        if isinstance(o, dict):
            for v in o.values():
                walk(v)
        elif isinstance(o, list):
            for v in o:
                walk(v)
        elif isinstance(o, str) and (o.startswith(IMG) or o.startswith(ART) or o == MAP):
            if not os.path.exists(o):
                bad.append(o)
            if any(o.endswith(f"/o_{k}.jpg") for k in NOT_ON_SCREEN):
                raise SystemExit(f"{where}: {o} must never be on screen (faces: use the _fb derivative; VISUALS §7)")
            if any(f"/o_{k}" in o or o.endswith(f"/{k}.png") for k in NEVER):
                raise SystemExit(f"{where}: {o} is refused by the owner (stock-like or wrong place; VISUALS §7)")
    walk(obj)
    if bad:
        raise SystemExit(f"{where}: missing files:\n  " + "\n  ".join(sorted(set(bad))))
    js = json.dumps(obj, ensure_ascii=False)
    if "[owner to" in js or "<agency>" in js or "<Thai site" in js:
        raise SystemExit(f"{where}: a credit is still a placeholder")
    if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", js):
        raise SystemExit(f"{where}: an email address is in the scene data (no personal details on screen)")
    # the Kachin photo appears in one scene only, never with the Kok or Sai map (owner, 31 Dec 2026)
    if where == "scenes":
        hits = [sc for sc in obj if "o_mine_valley_kachin" in json.dumps(sc)]
        if len(hits) > 1 or any(sc.get("type") == "terrain" or "sai_schematic" in json.dumps(sc) for sc in hits):
            raise SystemExit(f"{where}: mine_valley_kachin must appear once, away from the Kok / Sai maps")


for sc in S:
    for ln in sc["lines"]:
        say_fix(ln)
check_files(S)
check_files(STILLS, "stills")

SOURCES = [   # as in RESEARCH.md
    "Thai Pollution Control Department (PCD): river and sediment test rounds, Apr 2025 – Aug 2026 (via The Nation, Bangkok "
    "Post, Khaosod, Mongabay, AFP).",
    "Thai government (Mae Sai taps, Nov 2026; 33 suspected sites, Dec 2026), via Reuters, AFP, Al Jazeera, The Nation, The Star.",
    "Thai Ministry of Public Health (urine screening, 19 Nov 2026); Thai Department of Fisheries (23 Nov 2026); Thai Department "
    "of Groundwater Resources (Nov 2026).",
    "Mekong River Commission: border sampling (3 June 2025, via Laotian Times); 2026 statement on evidence of a link.",
    "World Health Organization: arsenic fact sheet (guideline 0.01 mg/L; 140 million people in 70+ countries).",
    "Thai government-commissioned arsenic-fingerprint research, Nov 2026 (Tanapon Phenrat, TSRI), via The Nation and Thai "
    "Examiner; Naresuan University first estimate, 2025, via SBS and The Diplomat.",
    "Reuters (June 2025: leaching pools, UWSA protection; 29 Dec 2026: control, Guilin); Shan Human Rights Foundation (Oct 2025).",
    "Mongabay (2025–26: Kachin, drafts of the Terms of Reference, 50+ Thai importers, chemicals); Global Witness (2024); "
    "Yale e360 (Oct 2024); USGS (sulphide ores).",
    "Trail Smelter award, 11 March 1941 (UN Reports of International Arbitral Awards, vol. III); Stockholm Declaration, 1972, "
    "Principle 21; UN-Water (transboundary waters).",
    "Full claim-by-claim fact check: episodes/19-poisoned-river/FACTCHECK.md in the project files.",
]

ep = {
    "id": "19-poisoned-river",
    "title": "The Poisoned River: How Mines in Myanmar Are Linked to Arsenic in Thailand's Rivers",
    "channel_html": "Research Based Story <b>· RBS</b>",
    "theme": "arsenic",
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
        "titles": ["The Poisoned River: Who Is Responsible When Arsenic Crosses a Border?",
                   "The Poisoned River: How Mines in Myanmar Are Linked to Arsenic in Thailand's Rivers"],
        "description": ("In November 2026, the taps were turned off in 14 villages in Mae Sai, on Thailand's border with Myanmar. "
                        "Where is the arsenic coming from, and who is responsible when it crosses a border?\n\n"
                        "On screen, every claim carries its evidence label (MEASURED, ATTRIBUTED, UNCERTAIN, ESTABLISHED, "
                        "DISPUTED, ESTIMATE, OPINION) and its source. Drawings and maps are labelled. No AI-generated images.\n\n"
                        "Some photos are examples only and may not show the exact places described.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": ("Photo credits: the owner's photographs, each captioned on screen and labelled 'Example image' (photo via detik, "
                   "Thai PBS, Shan Herald Agency for News · Google imagery, fm91, the Thai Department of Water Resources, SCMP, "
                   "AsiaNews; other photographers unknown); faces blurred.\n"
                   "Narration: AI voice. Music: original. Maps, diagrams and drawings: RBS."),
        "tags": ["arsenic", "Mae Sai", "Kok River", "Sai River", "Mekong", "rare earth mining", "gold mining", "Shan State",
                 "Myanmar", "Thailand", "transboundary pollution", "Southeast Asia", "documentary"],
        "hashtags": ["#Arsenic", "#Mekong", "#Myanmar", "#Thailand", "#ResearchBasedStory"],
    },
}
ep.update(STILLS)

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(ln["en"].split()) for s in S for ln in s["lines"])
print(f"{len(S)} scenes, {sum(len(s['lines']) for s in S)} lines, {words} words (about {words / 150:.1f} min of speech)")
