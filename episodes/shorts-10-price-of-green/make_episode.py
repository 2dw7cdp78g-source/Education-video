"""Shorts pack 10: THE PRICE OF GREEN, three vertical YouTube Shorts (1080x1920). Builds episode.json.

Companion to Episode 15 (episodes/15-price-of-green): photos, art, narration (lines.py) and the fact check live there.
The cut list is SCRIPT-DRAFT.md "YouTube Shorts: cut list" and VISUALS.md section 10.1. Documentary lines are reused
word for word; the new hook, bridge, context and ending lines (with their Burmese) are the ones written in the cut list.

  short-newcomer-jade     "The newcomer jade"            (culture; no war content)
  short-satellites-saw    "What the satellites saw"      (dignity rules: no music under the casualty lines, Sentinel
                                                          image, maps and type only, no victims)
  short-number-nobody     "The number nobody agrees on"  (release after the documentary: it uses the reveal)

Tightened for length (cut list scenes left out): Short 1 drops 16 and 2; Short 3 drops 47, 80 and 90.
Build with:  python3 pipeline/build.py episodes/shorts-10-price-of-green --only shorts
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
EP = HERE.parent / "15-price-of-green"
sys.path.insert(0, str(EP))
from story import (ART, BEIJING, HOTAN, HPAKANT, IMG, IVORY, MAP, MONEY, MYITKYINA, SAT, SLATE, CAP, L, big,  # noqa: E402
                   cr, ov, ph, story, terrain, tl, value)


def N(en, my, say=None, **kw):
    """A new Shorts line (cut list), with its hand-broken Burmese."""
    d = {"en": en, "my": " ".join(my.replace("|", " ").split()), "my_split": my}
    if say:
        d["say"] = say
    d.update(kw)
    return d


CONTEXT = ("Myanmar is a country in Southeast Asia, between India, China and Thailand.",
           "မြန်မာဟာ အိန္ဒိယ၊ | တရုတ်နဲ့ ထိုင်းကြားက | အရှေ့တောင်အာရှ နိုင်ငံ တစ်ခုပါ။")
MAPSRC = "Map: RBS · elevation: AWS Terrain Tiles"


def locator():
    """The locator line over a vertical terrain zoom (VISUALS 10.1: every Short)."""
    return terrain([[96.4, 19.2, 0.5, 0, 0], [96.4, 19.4, 0.56, 8, 0]],
                   [N(*CONTEXT, evidence="ESTABLISHED", source=MAPSRC)],
                   labels=[tl((95.9, 21.0), "Myanmar", "@Myanmar", k=.9),
                           tl((93.0, 24.6), "India", "@India", kind="town", k=1.6),
                           tl((99.9, 24.2), "China", "@China", kind="town", k=1.6),
                           tl((99.6, 18.6), "Thailand", "@Thailand", kind="town", k=1.6)],
                   overlays=[ov("chip", "Southeast Asia", "@Southeast Asia", y=250, size=40)])


WORLD_DOTS = {"type": "world", "focus": [-142, -20, 168, 62], "zoom": 1.0,
              "highlight": {"Myanmar": "gold"}, "stagger": 0,
              "markers": [{"lon": -89.6, "lat": 15.0, "label": "Guatemala", "color": "white", "at": "@a few places"},
                          {"lon": -120.75, "lat": 36.4, "label": "California", "color": "white", "at": "@a few places+0.4"},
                          {"lon": 137.86, "lat": 37.04, "label": "Japan", "color": "white", "dx": -24, "at": "@Japan"},
                          {"lon": 96.3, "lat": 25.6, "label": "northern Myanmar", "color": "gold", "r": 20, "dx": -24,
                           "at": "@northern Myanmar"}],
              "evidence_pos": "top", "evidence_top": 262,   # the map fills the middle band: the rail goes above it
              "overlays": [ov("note", "dots show regions, not mine sites", "@Japan", y=640, size=28)],
              "lines": [L("20", evidence="ESTABLISHED", source="GIA · redrawn by RBS")]}


def ending(text, small, en, my, say=None):
    return story([big(text, small=small, size=74)], [N(en, my, say=say, pause=0.3)])


# ---------------------------------------------------------------- Short 1: The newcomer jade
S1 = [
    {"type": "view", "bg": {"src": IMG + "c_vase.jpg", "size": "auto 100%", "pos": "50% 50%", "kb": "in"},
     "caption": CAP("vase", "Jadeite vase · China, 1700s · British Museum"),
     "overlays": [ov("text", "China's favourite *green* jade", 0.2, pos="mid", size=84)],
     "lines": [N("China's favourite green jade is a newcomer.",
                 "တရုတ်ရဲ့ အကြိုက်ဆုံး | အစိမ်းရောင် ကျောက်စိမ်းဟာ | ရောက်လာတာ | မကြာသေးတဲ့ ကျောက်ပါ။")]},
    {"type": "reel", "first_trans": False, "shots": [
        {"pair": [ph("nephrite", pos="50% 45%"), ph("rough", pos="40% 40%")], "labels": ["NEPHRITE", "JADEITE"],
         "caption": "Nephrite, Hotan Museum · " + cr("nephrite") + " | Rough jadeite · " + cr("rough")}],
     "overlays": [ov("chip", "“Jade” is two different stones", 0.2, y=250, size=36)],
     "lines": [L("10", evidence="ESTABLISHED", source="GIA, Jade")]},
    story([{"img": IMG + "c_cabochon_sq.jpg", "years": "Jade no. 2", "title": "*Jadeite*",
            "ref": "Polished jadeite · Burke Museum, Seattle · " + cr("cabochon")}],
          [L("11", evidence="ESTABLISHED", source="GIA · Sotheby's Hong Kong, 2014")], img_h=300,
          overlays=[ov("chip", "rarer · harder", "@rarer", y=186, size=34, out="@record-breaking"),
                    ov("chip", "record necklace: US$27.4m, 2014", "@record-breaking", y=186, size=34)]),
    {"type": "world", "focus": [72, 6, 124, 46], "zoom": 1.0,
     "highlight": {"China": "#3d5148", "Myanmar": "#59625e"},
     "markers": [{"lon": HOTAN[0], "lat": HOTAN[1], "label": "Khotan (Hotan)", "color": IVORY, "at": "@far west"},
                 {"lon": BEIJING[0], "lat": BEIJING[1], "label": "Beijing", "color": IVORY, "dx": -18, "at": "@carried"},
                 {"lon": 96.0, "lat": 21.5, "label": "?", "color": "#8C98A4", "r": 16, "dx": -26, "at": "@neighbouring kingdom"}],
     "arcs": [{"from": list(HOTAN), "to": list(BEIJING), "color": IVORY, "at": "@carried"},
              {"from": list(HPAKANT), "to": list(BEIJING), "color": "gold", "at": "@brighter green"}],
     "labels": [{"lon": 97, "lat": 43.5, "text": "white nephrite", "color": IVORY, "size": 34, "at": "@carried+0.8"},
                {"lon": 106, "lat": 18.5, "text": "green jadeite · 1700s", "color": "#34C38F", "size": 34, "at": "@brighter green+1"}],
     "lines": [L("13", evidence="ESTABLISHED", source="Royal Collection Trust · R. Hughes"),
               L("14", evidence="ESTABLISHED")]},
    {"type": "view", "bg": {"src": IMG + "c_kingfisher.jpg", "size": "auto 100%", "pos": "18% 50%", "kb": "in"},
     "kicker": "fei cui", "title": "翡翠 = *kingfisher*",
     "caption": CAP("kingfisher", "Common kingfisher · Japan, 2019"),
     "overlays": [ov("note", "named after the bird's green-blue feathers", "@after the bird", y=420, size=36)],
     "lines": [L("15", evidence="ESTABLISHED", source="Chinese dictionary meaning · GIA")]},
    {"type": "bars", "title": "A *newcomer* in China", "scale": "broken", "break_at": 1000,
     "bars": [{"label": "Nephrite in China", "value": 5000, "display": "thousands of years", "color": IVORY, "at": "@deeply Chinese"},
              {"label": "Green jadeite in China", "value": 275, "display": "about 250–300 years", "color": "gold",
               "at": "@two hundred and fifty"}],
     "lines": [L("17", evidence="ESTABLISHED", source="Royal Collection Trust · Lotus Gemology (R. Hughes)")]},
    json.loads(json.dumps(WORLD_DOTS)),
    locator(),
    {"type": "view", "bg": {"src": IMG + "c_cabbage.jpg", "size": "auto 100%", "pos": "50% 50%", "kb": "in"},
     "caption": "Jadeite Cabbage · Qing dynasty · National Palace Museum, Taipei (OGDL-Taiwan 1.0)",
     "lines": [N("A stone from a neighbouring kingdom became a symbol of Chinese luxury.",
                 "အိမ်နီးချင်း ဘုရင့်နိုင်ငံက | ကျောက်တစ်မျိုးဟာ | တရုတ် ဇိမ်ခံမှုရဲ့ | သင်္ကေတ ဖြစ်လာခဲ့ပါတယ်။")]},
    ending("Which “traditional” things in *your* culture came from somewhere else?", "Full story on RBS",
           "Which 'traditional' things in your culture actually came from somewhere else? Full story on RBS.",
           "သင့် ယဉ်ကျေးမှုထဲက | ရိုးရာလို့ ထင်ရတဲ့ ဘယ်အရာတွေက | တကယ်တော့ | တခြားနေရာက လာတာလဲ။ | ဇာတ်လမ်း အပြည့်အစုံကို | RBS မှာ ကြည့်ပါ။",
           say="Which traditional things in your culture actually came from somewhere else? Full story on R B S."),
]

# ---------------------------------------------------------------- Short 2: What the satellites saw
S2 = [
    {"type": "view", "bg": {"src": IMG + "c_sentinel.jpg", "size": "auto 130%", "pos": "98% 78%", "kb": "in"},
     "caption": f"{SAT} · Contains modified Copernicus Sentinel data 2020",
     "lines": [N("Heavy rain was blamed for a mine collapse that killed at least 170 people. A satellite study told a different story.",
                 "အနည်းဆုံး လူ ၁၇၀ သေဆုံးခဲ့တဲ့ | မိုင်း ပြိုကျမှုအတွက် | မိုးသည်းထန်မှုကို | အပြစ်ပုံခဲ့ကြပါတယ်။ | "
                 "ဂြိုဟ်တု လေ့လာမှု တစ်ခုကတော့ | တခြား ဇာတ်လမ်းကို | ပြောပြပါတယ်။",
                 say="Heavy rain was blamed for a mine collapse that killed at least one hundred and seventy people. "
                     "A satellite study told a different story.",
                 evidence="ESTABLISHED", source="Lin et al. 2021 · AFP · AP", music_out=True)]},
    terrain([[96.4, 19.2, 0.5, 0, 0], [96.31, 24.3, 1.3, 25, 0]],
            [N("It happened near Hpakant, a jade-mining town in northern Myanmar, in Southeast Asia.",
               "ဒါဟာ အရှေ့တောင်အာရှ၊ | မြန်မာနိုင်ငံ မြောက်ပိုင်းက | ကျောက်စိမ်း မိုင်းမြို့ ဖားကန့် အနီးမှာ | ဖြစ်ခဲ့တာပါ။",
               evidence="ESTABLISHED", source=MAPSRC)],
            states={"Kachin": "gold"}, dim_others=False,
            labels=[tl((95.6, 22.4), "Myanmar", 0.3, k=.9, out="@northern Myanmar+1.2"),
                    tl((101.2, 26.8), "China", 0.6, kind="town", k=1.4),
                    tl(HPAKANT, "Hpakant", "@Hpakant", k=.6),
                    tl(MYITKYINA, "Myitkyina", "@jade-mining", kind="town", k=.6)]),
    {"type": "reel", "first_trans": False, "shots": [
        ph("mine1", size="auto 100%", pos="45% 50%", zoom=[1.12, 1.0], caption=CAP("mine1", "Jade mining, Kachin State, 2018"))],
     "overlays": [ov("text", "The *unwashed*", 0.3, pos="title", size=96),
                  ov("chip", "what independent jade pickers are called locally", "@known locally", y=360, size=32)],
     "lines": [L("59", evidence="ESTABLISHED", source="AFP 2020 · Pulitzer Center")]},
    story([value("2 July 2020", color="white", calm=True)], [L("63", evidence="ESTABLISHED", music_out=True, pause=0.6)]),
    {"type": "view", "bg": {"src": IMG + "c_sentinel.jpg", "size": "auto 200%", "pos": "40.8% 93.5%", "kb": "none"},
     "caption": f"{SAT} · Contains modified Copernicus Sentinel data 2020",
     "evidence_top": 990,   # below the satellite image's own "landslide area" label
     "overlays": [ov("chip", "Wai Khar, Hpakant, Myanmar", 0.4, y=250, size=32),
                  ov("ring", "", "@collapsed into", x=262, y=580, r=95)],
     "lines": [L("64", evidence="ESTABLISHED", source="Lin et al. 2021", music_out=True)]},
    story([big("Heavy rain, and a *warning*", small="1 July: authorities warned against mining there. Early reports blamed the rain.",
               size=86)],
          [L("66", evidence="ESTABLISHED", source="BBC · Red Cross · Reuters", music_out=True)]),
    story([big("Rain that year: *normal* or lighter than usual", kick="Peer-reviewed satellite study", size=84)],
          [L("67", evidence="ESTABLISHED", source="Lin et al., ISPRS Journal 177 (2021), peer-reviewed")]),
    story([{"img": ART + "slope.svg", "title": "Why the slope *failed*", "years": "2020"}],
          [L("68", evidence="ESTABLISHED", source="Lin et al. 2021")], reconstruction="illustration", img_h=380),
    {"type": "headlines", "start": 0.6,
     "items": [{"outlet": "Nature (news)", "date": "29 June 2021",
                "text": "Deadly Myanmar mine disaster caused by poor planning, say data sleuths"}],
     "lines": [L("69", evidence="ESTABLISHED", source="Silver, Nature (news), 29 June 2021")]},
    ending("When a disaster comes from how a mine is run, who should *answer* for it?", "Full story on RBS",
           "When a disaster comes from how a mine is run, who should answer for it? Full story on RBS.",
           "ဘေးအန္တရာယ် တစ်ခုက | မိုင်း လည်ပတ်ပုံကြောင့် ဖြစ်လာရင် | ဘယ်သူ တာဝန်ယူသင့်သလဲ။ | ဇာတ်လမ်း အပြည့်အစုံကို | RBS မှာ ကြည့်ပါ။",
           say="When a disaster comes from how a mine is run, who should answer for it? Full story on R B S."),
]

# ---------------------------------------------------------------- Short 3: The number nobody agrees on
S3 = [
    {"type": "view", "bg": {"src": IMG + "c_hksamples.jpg", "size": "auto 100%", "pos": "50% 50%", "kb": "in"},
     "caption": CAP("hksamples", "Jade samples, Hong Kong · Dec 2018"),
     "overlays": [ov("text", "How much is a country's jade *worth*?", 0.2, pos="mid", size=80)],
     "lines": [N("How much is a country's jade worth? Nobody agrees.",
                 "နိုင်ငံ တစ်ခုရဲ့ ကျောက်စိမ်းက | ဘယ်လောက် တန်ဖိုးရှိလဲ။ | ဘယ်သူမှ သဘောမတူကြပါဘူး။")]},
    json.loads(json.dumps(WORLD_DOTS)),
    locator(),
    {"type": "bars", "title": "What is the jade *worth*?", "size": 76, "unit": "US$",
     "bars": [{"label": "Official auction sales, 2014", "value": 3.5e9, "display": "≈ US$3.5bn", "tag": "ESTABLISHED (official)",
               "color": MONEY, "at": "@three and a half"},
              {"label": "Harvard Ash Center estimate, 2011", "value": 8e9, "display": "≈ US$8bn", "tag": "ESTIMATE",
               "color": MONEY, "at": "@eight billion"},
              {"label": "Global Witness estimate, 2014", "value": 31e9, "display": "up to US$31bn", "tag": "DISPUTED",
               "color": MONEY, "at": "@thirty-one"}],
     "lines": [L("75", source="First MEITI report · Global Witness 2015, p.101 (official emporium data)"),
               L("76", source="Harvard Ash Center estimate (2011), as reported by Reuters, Oct 2013"),
               L("77", source="Global Witness 2015, p.6 · GDP: IMF, FY2014/15"),
               L("78", source="Global Witness 2015, p.26 · David Dapice (Harvard Ash Center) via AP, Oct 2015")]},
    story([value("≈ US$389 million", color=MONEY, label="government revenue from jade and gems, FY2014/15",
                 small="MEITI says the figure may be overstated")],
          [L("81", evidence="ESTABLISHED (official)", source="Myanmar EITI report FY2014/15 (via NRGI)")]),
    {"type": "bars", "title": "Under *2%*", "unit": "US$",
     "bars": [{"label": "Global Witness estimate, 2014", "value": 31e9, "display": "up to US$31bn", "tag": "DISPUTED", "color": MONEY, "at": 0.3},
              {"label": "State revenue, FY2014/15", "value": 389e6, "display": "≈ US$389m", "tag": "ESTABLISHED (official)",
               "color": MONEY, "at": 0.9}],
     "callout": {"text": "under 2%", "tag": "DISPUTED", "note": "depends on Global Witness's US$31bn estimate", "bar": 1,
                 "at": "@under two"},
     "lines": [L("82", source="MEITI FY2014/15 via NRGI · Global Witness 2015", pause=0.8, music_out=True)]},
    ending("Who should benefit *first*?", "The state? The people on the land? The miners? · Full story on RBS",
           "Who should benefit first from a country's natural wealth: the state, the people on the land, or the miners? Full story on RBS.",
           "နိုင်ငံ တစ်ခုရဲ့ သဘာဝ ကြွယ်ဝမှုကနေ | နိုင်ငံတော်၊ မြေပေါ်က လူတွေ၊ | ဒါမှမဟုတ် မိုင်းလုပ်သားတွေထဲက | ဘယ်သူ အရင် | "
           "အကျိုးခံစားသင့်သလဲ။ | ဇာတ်လမ်း အပြည့်အစုံကို | RBS မှာ ကြည့်ပါ။",
           say="Who should benefit first from a country's natural wealth: the state, the people on the land, or the miners? "
               "Full story on R B S."),
]



def place_rail(sc):
    """Photo scenes keep the left column at y 740 (their caption chip owns y 1138). Type, map and card scenes put it
    lower (y 1000), under their centred content. Bar charts put it in one row under the title and move the rows down."""
    if sc["type"] == "bars":
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 350)
        sc.setdefault("rows_top", 520)
    elif sc["type"] in ("story", "world", "terrain", "headlines"):
        sc.setdefault("evidence_top", 1000)


S, OUT = [], []
META = [
    ("short-newcomer-jade", "A *newcomer*?", S1,
     "China's favourite green jade is a newcomer. Where did it come from? #Jade #China #Myanmar #History"),
    ("short-satellites-saw", "What the *satellites* saw", S2,
     "Rain was blamed for the 2020 Hpakant jade-mine collapse. A satellite study found otherwise. #Myanmar #Jade #Science"),
    ("short-number-nobody", "Worth *how much*?", S3,
     "How much is Myanmar's jade worth? US$3.5bn, US$8bn or US$31bn? And how much reached the state? #Jade #Myanmar #Economics"),
]
for sid, hook, scenes_, caption in META:
    idx = []
    for sc in scenes_:
        place_rail(sc)
        idx.append(len(S))
        S.append(sc)
    OUT.append({"id": sid, "hook": hook, "scenes": idx, "caption": caption,
                "hashtags": ["#Jade", "#Myanmar", "#Documentary", "#ResearchBasedStory"],
                "endcard_title": "The Price of Green"})
    w = sum(len(l["en"].split()) for sc in scenes_ for l in sc["lines"])
    print(f"{sid}: {len(scenes_)} scenes, {w} words")

ep = {
    "id": "shorts-10-price-of-green",
    "title": "Shorts pack 10: The Price of Green",
    "channel_html": "Research Based Story <b>· RBS</b>",
    "theme": "jade",
    "evidence_style": "rail",
    "author_intro": False,
    "standard_outro": False,
    "short_endcard_kicker": "Full story on RBS",
    "short_cta": "Full documentary on YouTube",
    "short_endcard_len": 2.0,
    "music": {"style": "default", "level_lufs": -29},
    "subtitle_pop": True,
    "subtitle_my_bold": True,
    "subtitle_my_pop": False,     # Burmese still: no pop, no zoom
    "subtitle_my_box": False,     # no black box: dark outline around the letters
    "subtitle_chunk": 22,
    "subtitle_en_chunk": 30,
    "subtitle_my_min": 2.0, "subtitle_my_cap": 50, "subtitle_my_latin_scale": 0.64,
    "subtitle_my_pack": 950, "subtitle_my_cross": 0.7,   # whole phrases packed into at most 2 lines, about 2 s each
    "subtitle_scale": 1.25,
    "subtitle_my_scale": 2.3,
    "subtitle_v_margins": [606, 400],
    "subtitle_my_top": 1338,
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.12,
                 "gap_scale": 0.7, "lead": 0.2,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": OUT,
    "sources": ["Every claim and its source: episodes/15-price-of-green/FACTCHECK.md and RESEARCH.md.",
                "Photos: Wikimedia Commons, each with its author and licence (episodes/15-price-of-green/images/credits.json); "
                "satellite image: contains modified Copernicus Sentinel data 2020."],
    "upload": {"titles": ["The Price of Green: three Shorts"], "description": "Three standalone Shorts. See the Shorts section for each caption.",
               "footer": "Narration: AI voice. Music: original. Photos: Wikimedia Commons, each with its author and licence. Drawings: RBS.",
               "tags": ["jade", "jadeite", "Myanmar", "Hpakant", "China", "Global Witness", "documentary"],
               "hashtags": ["#Jade", "#Myanmar", "#Documentary"]},
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
