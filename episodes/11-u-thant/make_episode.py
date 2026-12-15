"""Episode 11: U Thant, the peacemaker from Pantanaw. Builds episode.json.

His life (Pantanaw, teacher, U Nu's adviser), ten years as UN Secretary-General (the Cuban Missile Crisis, the Congo, thirty
new member states, UNCTAD, UNDP, UNITAR, Earth Day, the UN University idea), the Nobel Prize he never got, and the
U Thant funeral crisis of December 1974. The script and Burmese subtitles live in story.py (shared with the two Shorts in
episodes/shorts-05-u-thant). Every claim is checked in RESEARCH.md.

Build with:  python3 pipeline/build.py episodes/11-u-thant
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

ep = {
    "id": "11-u-thant",
    "title": "U Thant: the peacemaker from Pantanaw",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "short_endcard_title": "U Thant: the peacemaker from Pantanaw",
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
    "thumbnail": {"faces": [{"photo": "images/c_t1963.jpg", "pos": "center 20%"}], "bg": {"src": "images/c_u2.jpg", "pos": "center 40%"}, "kicker": "U Thant · 1909–1974",
                  "text": "He helped stop|a nuclear war", "size": 112},
    "sources": [
        "Wikipedia: U Thant; U Thant funeral crisis; Cuban Missile Crisis; Bandung Conference; UNCTAD; UNDP; UNITAR; "
        "United Nations University; Earth Day; Japanese Peace Bell; Member states of the United Nations (admission dates).",
        "United Nations: Former Secretaries-General, U Thant. https://www.un.org/sg/en/content/u-thant",
        "Thant Myint-U, The River of Lost Footsteps (2006), on the 1974 funeral crisis.",
        "Full claim-by-claim fact check with links: RESEARCH.md in the project files.",
        "Photos: Wikimedia Commons, each with its author and licence (images/CREDITS.md).",
    ],
    "upload": {
        "titles": [
            "U Thant: The Burmese Teacher Who Helped Stop a Nuclear War",
            "From Pantanaw to the UN: The Life of U Thant (1909–1974)",
            "U Thant: The First Asian UN Secretary-General and His Gift to the World",
        ],
        "description": ("A schoolteacher from a small town in the Irrawaddy Delta became the first Asian Secretary-General of the "
                        "United Nations. In October 1962 he stood between Kennedy and Khrushchev. He welcomed thirty new nations to "
                        "the UN, helped create UNCTAD, UNDP and UNITAR, proposed the UN University and proclaimed Earth Day. "
                        "He never won the Nobel Prize, and when he died in 1974 his own government refused him a state funeral, "
                        "which led to the U Thant crisis.\n\n"
                        "YOUR TURN: what do you know about U Thant? Tell us in the comments.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": "Narration: AI voice. Music: original. Photos: Wikimedia Commons, each with its author and licence.",
        "tags": ["U Thant", "Myanmar", "Burma", "United Nations", "UN Secretary-General", "Cuban Missile Crisis", "Pantanaw",
                 "U Nu", "Bandung Conference", "Dag Hammarskjold", "Earth Day", "U Thant crisis", "1974 Burma",
                 "Myanmar history", "Burmese history", "peacemaker", "Kennedy Khrushchev", "decolonisation"],
        "hashtags": ["#UThant", "#Myanmar", "#UnitedNations", "#History", "#Burma"],
    },
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(l["en"].split()) for s in S for l in s["lines"])
print(f"{len(S)} scenes, {words} words (about {words / 150 + len(S) * .02:.1f} min)")
