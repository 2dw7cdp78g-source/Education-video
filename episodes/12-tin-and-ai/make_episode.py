"""Episode 12: The secret mineral behind the AI revolution. Builds episode.json.

Tin holds every AI server together (solder). At its peak Myanmar was the world's third-largest producer, almost all of it
from one mine in Wa State; the ore goes to smelters in Yunnan and on into the world's electronics. The 2023 Wa halt moved
world prices. Then the cost: Mekong tributaries, and an unlicensed tin rush in Tanintharyi after the 2021 coup (forest
loss, rivers, mines in protected forests, ore routed through Ranong). The script and Burmese subtitles live in story.py
(shared with the two Shorts in episodes/shorts-06-tin-and-ai). Every claim is checked in RESEARCH.md.

Build with:  python3 pipeline/build.py episodes/12-tin-and-ai
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from story import CHAPTERS, OUTRO, scene  # noqa: E402

cf = HERE / "images" / "credits.json"
C = json.loads(cf.read_text()) if cf.exists() else {}
IMG = "images/"

S = []
for name, slides in CHAPTERS + [("Remember", OUTRO)]:
    first = True
    for sl in slides:
        if sl.get("only") == "short":
            continue
        sc = scene(sl, "long", IMG, C)
        if first:
            sc["chapter_label"] = name
            first = False
        S.append(sc)

THUMB = {"bg": {"src": "images/c_tani.jpg", "pos": "center"}, "kicker": "Myanmar · AI",
         "text": "The secret mineral|behind AI", "size": 112}

ep = {
    "id": "12-tin-and-ai",
    "title": "The secret mineral behind the AI revolution",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "short_endcard_title": "The secret mineral behind AI",
    "theme": "punch",
    "author_intro": False,
    "music": {"style": "pulse", "level_lufs": -27},
    "burn_english_long": True,
    "subtitle_pop": True,
    "subtitle_my_bold": True,
    "subtitle_chunk": 30,
    "subtitle_en_chunk": 42,
    "subtitle_scale": 1.25,
    "subtitle_my_scale": 1.9,
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.06,
                 "gap_scale": 0.8, "lead": 0.15,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": [],
    "thumbnail": THUMB,
    "sources": [
        "International Crisis Group, How Critical Minerals Link Myanmar's Civil War to the World (visual investigation, 10 September 2026), "
        "tin chapter: https://www.crisisgroup.org/visual-explainers/critical-minerals-myanmar/tin/",
        "Reuters, For Apple and others, tin supply chain has ties to rebel-held Myanmar mine (29 November 2016).",
        "Mongabay, Lighthouse Reports and Dawei Watch, Thai companies help funnel Myanmar's conflict tin to China despite mounting "
        "environmental costs (December 2026): https://news.mongabay.com/2026/12/thai-companies-help-funnel-myanmars-conflict-tin-to-china-despite-mounting-environmental-costs/",
        "Lighthouse Reports, Forest Fraud: The Conflict Tin Corridor: https://www.lighthousereports.com/investigation/forest-fraud-the-conflict-tin-corridor/",
        "International Energy Agency, Energy and AI (April 2025): https://www.iea.org/reports/energy-and-ai",
        "Fastmarkets, AI hardware demand increases tin's exposure to supply disruption: "
        "https://www.fastmarkets.com/insights/ai-hardware-demand-increases-tins-exposure-to-supply-disruption/",
        "International Tin Association and Mining.com on the 2023 Wa State mining halt; The Nation (Thailand, 2017) on the Heinda mine.",
        "Wikipedia: Tin; Wa State; Tanintharyi National Park.",
        "Full claim-by-claim fact check with links: RESEARCH.md in the project files.",
        "Photos: Wikimedia Commons, each with its author and licence (images/CREDITS.md).",
    ],
    "upload": {
        "titles": [
            "The Secret Mineral Behind the AI Revolution (and Its Hidden Cost in Myanmar)",
            "Your AI Runs on Tin. Here's Where It Comes From",
            "How One Mine in Myanmar Moved the World Tin Price, and What It Costs",
        ],
        "description": ("Every AI server is held together by solder, and solder is mostly tin. At its peak, Myanmar was the world's "
                        "third-largest tin producer, almost all of it from one mine in Wa State run by an armed group. We follow the "
                        "tin from the Wa hills to smelters in Yunnan and into the world's electronics, see how one mine's halt moved "
                        "world prices, and visit Tanintharyi, where an unlicensed tin rush since the 2021 coup is cutting forests and "
                        "fouling rivers.\n\n"
                        "YOUR TURN: did you know your AI depends on tin? Tell us in the comments.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": "Narration: AI voice. Music: original. Photos: Wikimedia Commons, each with its author and licence.",
        "tags": ["tin", "Myanmar", "AI", "data centres", "data centers", "solder", "supply chain", "Wa State", "Man Maw",
                 "Tanintharyi", "conflict minerals", "critical minerals", "environment", "Yunnan Tin", "Ranong", "mining"],
        "hashtags": ["#Myanmar", "#AI", "#Tin", "#CriticalMinerals", "#Environment"],
    },
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(l["en"].split()) for s in S for l in s["lines"])
print(f"{len(S)} scenes, {words} words (about {words / 150 + len(S) * .02:.1f} min)")
