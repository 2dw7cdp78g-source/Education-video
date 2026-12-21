"""Episode 13: Dr. Tun Lwin, Cyclone Nargis and the 2008 referendum. Builds episode.json.

Myanmar's best-known weatherman (born 1948 near Mandalay, 44 years at the Department of Meteorology and Hydrology,
nightly TV forecasts, science books, free Facebook forecasts), his department's warnings before Cyclone Nargis, the
reported order not to "create public panic ahead of the referendum" (Irrawaddy sources), the storm and its toll, the
referendum held eight days later, and his later life. The script and Burmese subtitles live in story.py (shared with the
two Shorts in episodes/shorts-07-tun-lwin). Every claim is checked in RESEARCH.md.

Build with:  python3 pipeline/build.py episodes/13-tun-lwin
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

THUMB = {"bg": {"src": "images/c_palms.jpg", "pos": "center"}, "inset": {"photo": str((HERE / "images" / "c_tl_portrait.jpg").resolve()), "pos": "62% 30%", "w": 470, "h": 560, "top": 120, "right": 70}, "kicker": "Myanmar · Cyclone Nargis 2008",
         "text": "He saw Nargis|coming", "size": 112}

ep = {
    "id": "13-tun-lwin",
    "title": "Dr. Tun Lwin: the weatherman who saw Nargis coming",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "short_endcard_title": "The weatherman who saw Nargis coming",
    "theme": "punch",
    "author_intro": False,
    "music": {"style": "sorrow", "level_lufs": -26},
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
        "Wikipedia: Tun Lwin (https://en.wikipedia.org/wiki/Tun_Lwin); Cyclone Nargis (https://en.wikipedia.org/wiki/Cyclone_Nargis); "
        "2008 Myanmar constitutional referendum (https://en.wikipedia.org/wiki/2008_Myanmar_constitutional_referendum); Constitution of Myanmar.",
        "The Irrawaddy, Myanmar's 'People's Weatherman' Dies (5 November 2019): https://www.irrawaddy.com/news/burma/myanmars-peoples-weatherman-dies.html",
        "The Irrawaddy, A Weatherman's Memoir (review of Nargis and I): https://www.irrawaddy.com/from-the-archive/a-weathermans-memoir-2.html",
        "The Irrawaddy (May 2008), reports citing sources close to the Department of Meteorology and Hydrology on the warning: "
        "https://www2.irrawaddy.com/print_article.php?art_id=14749 and https://www2.irrawaddy.com/opinion_story.php?art_id=11918",
        "Congressional Research Service, Burma and Transition to Democracy: U.S. Foreign Policy (RL34481), on India's 48-hour warning: "
        "https://www.everycrsreport.com/reports/RL34481.html",
        "Jeff Masters, Weather Underground, May 2008: month of the natural disaster (page-15 warning): "
        "https://www.wunderground.com/blog/JeffMasters/may-2008-month-of-the-natural-disaster.html",
        "Human Rights Watch, Burma: Reject Constitutional Referendum (17 May 2008): https://www.hrw.org/news/2008/05/17/burma-reject-constitutional-referendum",
        "Georgia Tech field survey of the Nargis storm surge (2009): https://phys.org/news/2009-07-scientists-myanmar-cyclone.pdf",
        "Full claim-by-claim fact check with links: RESEARCH.md in the project files.",
        "Photos of Dr. Tun Lwin: provided to the channel. Other photos: Wikimedia Commons, each with its author and licence (images/CREDITS.md).",
    ],
    "upload": {
        "titles": [
            "Dr. Tun Lwin: The Weatherman Who Saw Cyclone Nargis Coming",
            "He Warned Myanmar About Nargis. The Generals Wanted a Vote",
            "Cyclone Nargis and the 2008 Referendum: The Story of Myanmar's People's Weatherman",
        ],
        "description": ("In May 2008, Cyclone Nargis struck Myanmar's Irrawaddy Delta and left more than 138,000 people dead or missing. "
                        "Myanmar's best-known weatherman, Dr. Tun Lwin, and his department had been tracking it for days. "
                        "Who was the man millions saw on TV every night, what reportedly happened to his warning, and why did the junta "
                        "hold its constitutional referendum just eight days after the storm?\n\n"
                        "YOUR TURN: do you remember Dr. Tun Lwin's forecasts, or where you were during Nargis? Tell us in the comments.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": "Narration: AI voice. Music: original. Photos: Wikimedia Commons, each with its author and licence.",
        "tags": ["Tun Lwin", "Dr Tun Lwin", "Cyclone Nargis", "Nargis 2008", "Myanmar", "Burma", "meteorologist", "weather",
                 "2008 constitution", "2008 referendum", "Irrawaddy Delta", "early warning", "disaster", "Myanmar history"],
        "hashtags": ["#Myanmar", "#Nargis", "#TunLwin", "#Weather", "#History"],
    },
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(l["en"].split()) for s in S for l in s["lines"])
print(f"{len(S)} scenes, {words} words (about {words / 150 + len(S) * .02:.1f} min)")
