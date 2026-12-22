"""Episode 14: Myanmar's 135 national races. Builds episode.json.

The eight major races and their 135 groups (photos of traditional dress, a 3D relief map), where the number 135 came
from and why it is disputed, and who was left off the list. The script and Burmese subtitles live in story.py (shared
with the three Shorts in episodes/shorts-08-135-races). Every claim is checked in RESEARCH.md.

Build with:  python3 pipeline/build.py episodes/14-135-races
SAMPLE=1 builds only the first chapters (a style preview).
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from story import CHAPTERS, OUTRO, scene, merge_groups  # noqa: E402

cf = HERE / "images" / "credits.json"
C = json.loads(cf.read_text()) if cf.exists() else {}
IMG = str((HERE / "images").resolve()) + "/"

chapters = CHAPTERS + [("Remember", OUTRO)]
if os.environ.get("SAMPLE"):
    chapters = CHAPTERS[:5]

S = []
for name, slides in chapters:
    slides = [sl for sl in slides if sl.get("only") != "short"]
    scs = merge_groups([scene(sl, "long", IMG, C) for sl in slides], slides)
    scs[0]["chapter_label"] = name
    S += scs

THUMB = {"bg": {"src": "images/c_kac_6.jpg", "pos": "center 30%"}, "kicker": "Myanmar · taingyintha",
         "text": "135 races|Who counts?", "size": 120}

ep = {
    "id": "14-135-races",
    "title": "Myanmar's 135 national races: who made the list, and who was left off",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "short_endcard_title": "Myanmar's 135 national races",
    "theme": "loom",
    "author_intro": False,
    "music": {"style": "pulse", "level_lufs": -25},
    "burn_english_long": True,
    "subtitle_pop": True,
    "subtitle_my_bold": True,
    "subtitle_chunk": 30,
    "subtitle_my_min": 2.0,   # each Burmese phrase stays at least 2 s (Burmese reads slower than the English is spoken)
    "subtitle_en_chunk": 42,
    "subtitle_scale": 1.25,
    "subtitle_my_scale": 1.9,
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.06,
                 "gap_scale": 0.7, "lead": 0.15,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": [],
    "thumbnail": THUMB,
    "sources": [
        "Wikipedia: Ethnicity in Myanmar (https://en.wikipedia.org/wiki/Ethnicity_in_Myanmar); Myanmar nationality law "
        "(https://en.wikipedia.org/wiki/Myanmar_nationality_law); Rohingya people; Rohingya genocide; Burmese Gurkha; Panthays; Burmese Indians.",
        "Burma Citizenship Law 1982 (Refworld): https://www.refworld.org/legal/legislation/natlegbod/1982/49622",
        "International Commission of Jurists, Citizenship law reform brief (2019): "
        "https://www.icj.org/wp-content/uploads/2019/06/Myanmar-Citizenship-law-reform-Advocacy-Analysis-Brief-2019-ENG.pdf",
        "Transnational Institute, Ethnicity without Meaning, Data without Context (2014): "
        "https://www.tni.org/en/publication/ethnicity-without-meaning-data-without-context",
        "Bertil Lintner, A question of race in Myanmar, Asia Times (2017): https://asiatimes.com/2017/06/question-race-myanmar",
        "Gamanii, 135: Counting Races in Burma, Shan Herald (2012), as cited by Wikipedia.",
        "Human Rights Watch, What Burma's census missed (2014): https://www.hrw.org/news/2014/09/04/dispatches-what-burmas-census-missed",
        "UNHCR Bangladesh data portal: https://data.unhcr.org/en/country/bgd",
        "Map: elevation from AWS Terrain Tiles (SRTM and other public sources); rivers from Natural Earth.",
        "Full claim-by-claim fact check with links: RESEARCH.md in the project files.",
        "Photos: Wikimedia Commons, each with its author and licence (images/CREDITS.md).",
    ],
    "upload": {
        "titles": [
            "Myanmar's 135 National Races: Who Made the List, and Who Was Left Off?",
            "135 Races, 8 Families: Myanmar's Ethnic Groups in Traditional Dress",
            "Where Did Myanmar's '135 National Races' Come From?",
        ],
        "description": ("Myanmar officially counts 135 national races (taingyintha) in eight major groups: Kachin, Kayah, Kayin, Chin, Bamar, "
                        "Mon, Rakhine and Shan. Meet them on a 3D map and in their traditional dress, then find out where the number 135 "
                        "came from, why researchers dispute it, and who was left off the list: Gurkhas, Panthay, Pashu, most people of "
                        "Indian and Chinese descent, and the Rohingya.\n\n"
                        "YOUR TURN: which group is your family from? Tell us in the comments.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": "Narration: AI voice. Music: original. Photos: Wikimedia Commons, each with its author and licence. "
                  "Map: AWS Terrain Tiles and Natural Earth.",
        "tags": ["Myanmar", "Burma", "135 ethnic groups", "national races", "taingyintha", "Kachin", "Kayah", "Karen", "Chin", "Bamar",
                 "Mon", "Rakhine", "Shan", "traditional dress", "1982 citizenship law", "Rohingya", "Gurkha", "ethnic groups of Myanmar"],
        "hashtags": ["#Myanmar", "#Burma", "#EthnicGroups", "#TraditionalDress", "#History"],
    },
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(l["en"].split()) for s in S for l in s["lines"])
print(f"{len(S)} scenes, {words} words (about {words / 150 + len(S) * .02:.1f} min)")
