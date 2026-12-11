"""Shorts pack 04: "Myanmar has everything", one Short per state or region, north to south. Builds episode.json.

Companion to Episode 10 (episodes/10-myanmar-has-it-all), which holds the photos, places.py (script + Burmese subtitles)
and RESEARCH.md. Every Short: "Myanmar has everything." -> the state's title card (map + name) -> its places, dress,
dance and food -> "Which would you visit first?". No politics.
Build with:  python3 pipeline/build.py episodes/shorts-04-myanmar-has-everything --only shorts
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
EP10 = HERE.parent / "10-myanmar-has-it-all"
sys.path.insert(0, str(EP10))
from places import STATES, make_scenes  # noqa: E402

C = json.loads((EP10 / "images" / "credits.json").read_text())
IMG = "../10-myanmar-has-it-all/images/"

TAGS = {
    "kachin": ["#Kachin", "#Myitkyina"], "chin": ["#ChinState", "#Chin"], "shan": ["#ShanState", "#InleLake"],
    "bamar": ["#Bagan", "#Yangon"], "rakhine": ["#Rakhine", "#Ngapali"], "kayah": ["#Kayah", "#Loikaw"],
    "kayin": ["#Kayin", "#HpaAn"], "mon": ["#MonState", "#GoldenRock"],
}
CAPTION = {
    "kachin": "Southeast Asia's highest mountain, Myanmar's largest lake, jade, the Manau dance and Shat Jam. Kachin State.",
    "chin": "A heart-shaped lake, 3,053 m Mount Victoria, hand-woven dress and the bamboo dance. Chin State.",
    "shan": "Leg-rowing fishermen, 2,478 stupas at Kakku, the spider cave of Pindaya, fire balloons and Shan noodles. Shan State.",
    "bamar": "Sagaing, Mandalay, Bagan, Pyin Oo Lwin, Bago, Yangon, Pathein and the 800 islands of Myeik. The Bamar regions.",
    "rakhine": "Ngapali Beach, the temples of Mrauk U and Rakhine mont di. Rakhine State.",
    "kayah": "The broken mountain of Taung Kwe, brass neck coils, Kayah red and the Kay Htoe Boe festival. Kayah State.",
    "kayin": "A pagoda on a rock pillar, Saddan Cave, white Karen dress and the Don dance. Kayin State.",
    "mon": "The Golden Rock, the world's largest reclining Buddha and Thingyan rice. Mon State.",
}

NEW, SHORTS = [], []
for n, st in enumerate(STATES, 1):
    names = []
    for part, sc in make_scenes(st, "short", IMG, C):
        NEW.append((f"{st['id']}_{part}", sc))
        names.append(f"{st['id']}_{part}")
    label = st["name"].replace("*", "")
    SHORTS.append({"id": f"short-{n:02d}-{st['id']}", "parts": names, "hook": "Myanmar has *everything*",
                   "endcard_title": f"Myanmar has everything: {label}",
                   "caption": CAPTION[st["id"]] + " Which would you visit first? Photos credited to their rightful owners.",
                   "hashtags": ["#Myanmar", "#Travel", "#MyanmarHasEverything"] + TAGS[st["id"]]})

S = [sc for _, sc in NEW]
IDX = {n: i for i, (n, _) in enumerate(NEW)}

ep = {
    "id": "shorts-04-myanmar-has-everything",
    "title": "Shorts pack 04: Myanmar has everything",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "theme": "punch",
    "subtitle_en_chunk": 30,
    "subtitle_chunk": 22,
    "subtitle_my_bold": True,
    "subtitle_pop": True,
    "author_intro": False,
    "short_endcard_kicker": "Follow for more",
    "standard_outro": False,
    "music": {"style": "pulse", "level_lufs": -27},
    "subtitle_scale": 1.3,
    "subtitle_my_scale": 3.0,
    "subtitle_v_margins": [670, 400],
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.06,
                 "gap_scale": 0.8, "lead": 0.15,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": [{"id": s["id"], "hook": s["hook"], "scenes": [IDX[p] for p in s["parts"]], "caption": s["caption"],
                "hashtags": s["hashtags"], "endcard_title": s["endcard_title"]} for s in SHORTS],
    "sources": ["See episodes/10-myanmar-has-it-all/RESEARCH.md for every claim and its source.",
                "Photos: the channel owner's collection, credited to their rightful owners, and Wikimedia Commons (see images/CREDITS.md)."],
    "upload": {"titles": ["Shorts pack 04: Myanmar has everything"], "description": "Eight standalone Shorts. See the Shorts section for each caption.",
               "footer": "Narration: AI voice. Music: original. Photos are credited to their rightful owners; Commons photos carry their licence.",
               "tags": [], "hashtags": ["#Myanmar"]},
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
for sh in SHORTS:
    w = sum(len(l["en"].split()) for p in sh["parts"] for l in dict(NEW)[p]["lines"])
    print(f"{sh['id']:28} {len(sh['parts']):2} scenes {w:4} words (~{w / 2.6 + len(sh['parts']) * .6:.0f} s)")
