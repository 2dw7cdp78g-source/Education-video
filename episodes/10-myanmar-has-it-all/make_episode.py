"""Episode 10: Myanmar has everything. Builds episode.json.

A tourism and culture tour of Myanmar's eight major ethnic homelands, north to south: Kachin, Chin, Shan, the Bamar
regions, Rakhine, Kayah, Kayin and Mon. Places, dress, dance and food. No politics.
The script and Burmese subtitles live in places.py (shared with the eight Shorts in episodes/shorts-04-myanmar-has-everything).
Every claim is checked in RESEARCH.md.

Build with:  python3 pipeline/build.py episodes/10-myanmar-has-it-all
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from places import STATES, make_scenes, _line  # noqa: E402

C = json.loads((HERE / "images" / "credits.json").read_text())
IMG = "images/"
ALL = ["Kachin", "Sagaing", "Chin", "Shan", "Mandalay", "Magway", "Rakhine", "Kayah", "Bago", "Ayeyarwady", "Yangon", "Kayin",
       "Mon", "Tanintharyi"]


def bg(k, dim=.4, pos=None):
    c = C.get(k)
    b = {"src": f"images/{k}.jpg", "dim": dim}
    if c:
        b.update(credit=c["short"] + " (Wikimedia Commons)", credit_full=c["full"])
    if pos:
        b["pos"] = pos
    return b


def one(beat, k, line, dim=.4, pos=None, **kw):
    d = {"type": "story", "reveal": True, "items": [beat], "bg": bg(k, dim, pos), "lines": [line]}
    d.update(kw)
    return d


S = [
    one({"big": "Only the *beauty* of Myanmar"}, "c_shwedagon_n",
        _line("This video only highlights the most beautiful places in Myanmar, to help grow tourism in the future. "
              "All photos used in this video are credited to their rightful owners.",
              "ဒီဗီဒီယိုဟာ အနာဂတ်မှာ ခရီးသွားလုပ်ငန်း ဖွံ့ဖြိုးတိုးတက်စေဖို့ မြန်မာနိုင်ငံရဲ့ အလှပဆုံး နေရာတွေကိုသာ မီးမောင်းထိုးပြထားခြင်း ဖြစ်ပါတယ်။ "
              "ဤဗီဒီယိုတွင် အသုံးပြုထားသော ဓာတ်ပုံများအားလုံးကို မူပိုင်ရှင်များထံ ခရက်ဒစ်ပေးထားပါတယ်။"), .55,
        chapter_label="Intro"),
    one({"big": "Myanmar has *everything*."}, "c_bagan",
        _line("Myanmar has everything: snow-capped mountains, lakes, caves and beaches, and eight major ethnic groups, "
              "each with its own dress, dance and food.",
              "မြန်မာနိုင်ငံမှာ အရာအားလုံး ရှိပါတယ် — နှင်းဖုံး တောင်တန်းတွေ၊ ရေကန်တွေ၊ လိုဏ်ဂူတွေ၊ ကမ်းခြေတွေ နဲ့ "
              "ကိုယ်ပိုင် ဝတ်စုံ၊ အက နဲ့ အစားအစာ ရှိကြတဲ့ တိုင်းရင်းသား အဓိက ရှစ်မျိုး။"), .22),
    one({"state": ALL, "name": "*Myanmar*", "my": "မြန်မာ"}, "c_inle_net",
        _line("Let's travel from the far north to the far south.", "မြောက်ဘက်အစွန်ကနေ တောင်ဘက်အစွန်အထိ ခရီးထွက်ကြရအောင်။"), .62),
]
for st in STATES:
    S += [sc for _, sc in make_scenes(st, "long", IMG, C)]
S += [
    one({"big": "Myanmar has *everything*."}, "c_ubein",
        _line("Snow and sea, caves and kingdoms, dances and noodles. Myanmar has everything.",
              "နှင်းနဲ့ ပင်လယ်၊ လိုဏ်ဂူနဲ့ ရှေးဘုရင့်နိုင်ငံတွေ၊ အကတွေနဲ့ ခေါက်ဆွဲတွေ။ မြန်မာနိုင်ငံမှာ အရာအားလုံး ရှိပါတယ်။"), .25,
        chapter_label="Your turn"),
    one({"big": "Which would *you* visit first?"}, "c_inle_net",
        _line("Which state would you visit first? Tell us in the comments.",
              "ဘယ်ပြည်နယ်ကို အရင်ဆုံး သွားချင်လဲ။ ကွန်မန့်မှာ ပြောပြပေးပါ။"), .3),
]

ep = {
    "id": "10-myanmar-has-it-all",
    "title": "Myanmar has everything",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "short_endcard_title": "Myanmar has everything",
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
    "thumbnail": {"mosaic": True, "headline": "Myanmar has|everything",
                  "tiles": ["images/c_hkakabo.jpg", "images/u_inle_rowers.jpg", "images/c_bagan.jpg", "images/u_rih_lake.jpg",
                            "images/c_goldenrock.jpg", "images/u_kachin_outfit.jpg", "images/c_kyaukkalat.jpg", "images/u_islands.jpg"],
                  "tag": "8 states · 1 country"},
    "sources": [
        "Wikipedia articles on each place, dish and people named in the video (Hkakabo Razi, Indawgyi Lake, Rihli, Inle Lake, "
        "Kekku Pagodas, Pindaya Caves, U Bein Bridge, Shwedagon Pagoda, Mergui Archipelago, Mrauk U, Mont di, Taung Kwe Pagoda, "
        "Kay Htoe Boe, Saddan Cave, Mount Zwegabin, Karen New Year, Kyaiktiyo Pagoda, Win Sein Tawya, Thingyan rice and others).",
        "UNESCO World Heritage List: Bagan (2019), 3,595 monuments. https://whc.unesco.org/en/list/1588",
        "Lonely Planet: Mount Victoria (Nat Ma Taung); Lampi Marine National Park; Cape Bayint Naung.",
        "Full claim-by-claim fact check with links: RESEARCH.md in the project files.",
        "Photos: the channel owner's collection, credited to their rightful owners; Wikimedia Commons photos carry their author and licence (images/CREDITS.md).",
    ],
    "upload": {
        "titles": [
            "Myanmar Has Everything: 8 States, Snow to Sea (Travel & Culture)",
            "Snow, Jade, Beaches and 2,478 Stupas: Why Myanmar Has Everything",
            "Myanmar's 8 Ethnic Homelands: Dress, Dance, Food and Places",
        ],
        "description": ("Snow-capped Himalayan peaks, a heart-shaped lake, fishermen who row with their legs, 2,478 stupas, "
                        "a rock that never falls and the world's largest reclining Buddha. A trip through Myanmar's eight major ethnic "
                        "homelands, north to south: Kachin, Chin, Shan, the Bamar regions, Rakhine, Kayah, Kayin and Mon, with their "
                        "dress, dances and food.\n\n"
                        "This video only highlights the most beautiful places in Myanmar, to help grow tourism in the future. "
                        "All photos used in this video are credited to their rightful owners.\n\n"
                        "YOUR TURN: which state would you visit first? Tell us in the comments.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": "Narration: AI voice. Music: original. Photos are credited to their rightful owners; Commons photos carry their licence.",
        "tags": ["Myanmar", "Burma", "Myanmar travel", "Myanmar tourism", "Kachin", "Chin State", "Shan State", "Inle Lake", "Bagan",
                 "Mandalay", "Yangon", "Shwedagon", "Rakhine", "Ngapali", "Kayah", "Loikaw", "Kayin", "Hpa-An", "Mon State",
                 "Golden Rock", "Myeik Archipelago", "Hkakabo Razi", "Myanmar culture", "Myanmar food", "traditional dress"],
        "hashtags": ["#Myanmar", "#Travel", "#MyanmarHasEverything", "#Culture", "#Burma"],
    },
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(l["en"].split()) for s in S for l in s["lines"])
print(f"{len(S)} scenes, {words} words (about {words / 150 + len(S) * .02:.1f} min)")
