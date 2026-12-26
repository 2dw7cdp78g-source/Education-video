"""Episode 15: THE PRICE OF GREEN. Builds episode.json for the long documentary (16:9, about 13 minutes).

Why is jade so valuable; how Myanmar became the source of the world's finest jadeite; Hpakant and its landscape; the
Chinese market and the sanctions gap; the jade pickers and the 2020 Wai Khar collapse; who really benefits (the
reveal: official revenue was under 2% of Global Witness's estimate); and why it matters to the world.

Narration and Burmese: lines.py (generated from the fact-checked SCRIPT-DRAFT.md). Visuals: story.py (from VISUALS.md).
Photos: images/ (Wikimedia Commons, credits.json). Drawings: art/ (RBS illustrations, labelled on screen).

Build with:  python3 pipeline/build.py episodes/15-price-of-green          (add --fast for a quick preview)
SAMPLE=a-b builds only scenes a..b (1-based, inclusive) for a style check.
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from story import SCENES  # noqa: E402

S = json.loads(json.dumps(SCENES))
if os.environ.get("SAMPLE"):
    a, b = (int(x) for x in os.environ["SAMPLE"].split("-"))
    S = S[a - 1:b]

cf = HERE / "images" / "credits.json"
C = json.loads(cf.read_text()) if cf.exists() else {}

ep = {
    "id": "15-price-of-green",
    "title": "The Price of Green: who really benefits from the world's finest jade?",
    "channel_html": "Research Based Story <b>· RBS</b>",
    "theme": "jade",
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
    "long_length": [780, 815],    # target 13:00-13:35
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.0,
                 "gap_scale": 0.85, "lead": 0.3,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": [],
    "sources": [
        "Global Witness, Jade: Myanmar's \"Big State Secret\" (October 2015).",
        "Global Witness, Jade and Conflict (June 2021).",
        "UN Independent International Fact-Finding Mission on Myanmar, The economic interests of the Myanmar military, A/HRC/42/CRP.3 (5 August 2019).",
        "Myanmar EITI, report for FY2014/15 (via the Natural Resource Governance Institute); EITI Board decisions, 2021 and 29 February 2024.",
        "Lin et al., ISPRS Journal of Photogrammetry and Remote Sensing 177 (2021), on the 2 July 2020 Wai Khar landslide.",
        "Silver, Nature (news), 29 June 2021: \"Deadly Myanmar mine disaster caused by poor planning, say data sleuths\".",
        "Dai Yingcong, Modern Asian Studies (2004), on the Qing-Burma war of 1765-1769.",
        "Hansard, House of Commons, 23 August 1887 (Open Parliament Licence v3.0).",
        "GIA (Gemological Institute of America), on jadeite and nephrite; Royal Collection Trust; R. Hughes, Lotus Gemology.",
        "Reuters, AP, AFP, BBC, The Irrawaddy, Xinhua, China Daily, NPR, TIME, International Crisis Group (dates on screen).",
        "US Public Laws 108-61 and 110-286; Executive Order 13742; US Treasury, UK OFSI and Council of the EU sanctions notices (2021).",
        "Full claim-by-claim fact check: episodes/15-price-of-green/FACTCHECK.md in the project files.",
        "Photos: Wikimedia Commons, each with its author and licence; satellite image: contains modified Copernicus Sentinel data 2020.",
    ],
    "upload": {
        "titles": [
            "The Price of Green: Who Really Benefits from the World's Finest Jade?",
            "Why China's Luxury Market Depends on Myanmar's Jade",
        ],
        "description": ("A single jadeite necklace sold for US$27.4 million. Most of the world's finest jadeite comes from one mining "
                        "area in northern Myanmar. We follow the stone from an emperor's court to the mines of Hpakant and the "
                        "livestream screens where it sells today, and ask one question: who really benefits?\n\n"
                        "On screen, every claim carries its evidence label (ESTABLISHED, DISPUTED, ESTIMATE, OPINION, ATTRIBUTED) "
                        "and its source. Drawings are labelled 'Illustration'. No AI-generated images are used.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": "Narration: AI voice. Music: original. Photos: Wikimedia Commons, each with its author and licence. Drawings: RBS.",
        "tags": ["jade", "jadeite", "Myanmar", "Burma", "Hpakant", "Kachin", "China", "resource curse", "Global Witness",
                 "documentary", "gemstones", "sanctions", "mining", "Wai Khar landslide", "EITI"],
        "hashtags": ["#Jade", "#Myanmar", "#Documentary", "#ResourceCurse", "#ResearchBasedStory"],
    },
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(l["en"].split()) for s in S for l in s["lines"])
print(f"{len(S)} scenes, {sum(len(s['lines']) for s in S)} lines, {words} words (about {words / 150:.1f} min of speech)")
