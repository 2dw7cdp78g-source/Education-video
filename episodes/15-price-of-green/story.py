"""Episode 15, THE PRICE OF GREEN: the documentary's scenes (16:9), built from VISUALS.md (Creative Director, 26 Dec 2026).

Narration, spoken forms and Burmese phrases come from lines.py (generated from the fact-checked SCRIPT-DRAFT.md);
nothing here changes a spoken word. This file only decides what is on screen, when, and with which evidence tag.

Timing: "@phrase" in any "at"/"out" key is a cue the build resolves to seconds from the scene start (the phrase's
position in the spoken line); "@#k" is the start of the scene's k-th line (pipeline/build.py, resolve_cues).

Simplified against VISUALS (pipeline gaps not built yet) are listed in SIMPLIFIED below and in the build report.
"""
import json
from pathlib import Path

from lines import LINES

HERE = Path(__file__).resolve().parent
IMG = str(HERE / "images") + "/"
ART = str(HERE / "art") + "/"
MAP = str((HERE.parent / "14-135-races" / "map").resolve())   # the z8 relief of Myanmar built for episode 14

# places (lon, lat) from VISUALS §5 and FACTCHECK D1
HPAKANT, MYITKYINA, MANDALAY = (96.31, 25.61), (97.39, 25.38), (96.08, 21.97)
BHAMO, AVA, MOGAUNG, RUILI = (97.23, 24.27), (95.98, 21.86), (96.93, 25.30), (97.85, 24.02)
HOTAN, BEIJING, HONGKONG = (79.92, 37.11), (116.40, 39.90), (114.17, 22.30)
YUNNAN = (99.2, 24.9)

IVORY, SLATE, GREY, MONEY = "#E9E4D4", "slate", "grey", "money"

_C = json.loads((HERE / "images" / "credits.json").read_text()) if (HERE / "images" / "credits.json").exists() else {}


def cr(k):
    """On-screen credit: 'Photo: Author / Licence (Wikimedia Commons)'."""
    c = _C.get(f"c_{k}", {}).get("short")
    if not c:
        return ""
    if k == "sentinel":
        return "Contains modified Copernicus Sentinel data 2020"
    return f"Photo: {c} (Wikimedia Commons)"


# caption chips (place · date · credit). Chapter 1 names no country (VISUALS finding 4).
def CAP(k, text):
    c = cr(k)
    return f"{text} · {c}" if c and k != "sentinel" else (f"{text} · {c}" if c else text)


SAT = "Sentinel-2 satellite image · 3 Aug 2020"


def L(n, **kw):
    """One narration line from lines.py, with its hand-broken Burmese phrases."""
    en, say, my = LINES[n]
    d = {"en": en, "my": " ".join(my.replace("|", " ").split()), "my_split": my}
    if say:
        d["say"] = say
    d.update(kw)
    return d


def ph(k, **kw):
    d = {"src": IMG + f"c_{k}.jpg"}
    d.update(kw)
    return d


def ov(kind, text="", at=0, **kw):
    d = {"kind": kind, "text": text, "at": at}
    d.update(kw)
    return d


def chapter(n, title, shot, lines, **kw):
    d = {"type": "reel", "kicker": f"Chapter {n}", "title": title, "shrink_at": 1.6, "shots": [shot], "lines": lines,
         "first_trans": False}
    d.update(kw)
    return d


def story(beats, lines, **kw):
    d = {"type": "story", "items": beats, "lines": lines}
    d.update(kw)
    return d


def big(text, **kw):
    d = {"big": text}
    d.update(kw)
    return d


def value(text, **kw):
    d = {"value": text}
    d.update(kw)
    return d


def terrain(cam, lines, **kw):
    d = {"type": "terrain", "map": MAP, "cam": cam, "lines": lines}
    d.update(kw)
    return d


def tl(lon_lat, text, at, kind="big", **kw):
    d = {"lon": lon_lat[0], "lat": lon_lat[1], "text": text, "at": at, "kind": kind}
    d.update(kw)
    return d


QUOTE = 70   # testimony quotes: Fredoka (jade theme), smaller than the Caveat default

SCENES = [
    # ---------------------------------------------------------------- Cold open: the global question
    {"type": "view", "bg": {"src": IMG + "c_vase.jpg", "fit": True}, "title": "The price of *green*",
     "size": 96, "caption": CAP("vase", "Jadeite vase · China, 1700s · British Museum"),
     "lines": [L("1")], "chapter_label": "The global question"},
    {"type": "reel", "shots": [
        ph("hkpreview", pos="50% 8%", zoom=[1.04, 1.12], caption=CAP("hkpreview", "Christie's auction preview, Hong Kong, Nov 2018 (not the 2014 sale)")),
        ph("hksamples", at="@Hong Kong", caption=CAP("hksamples", "Jade samples, Hong Kong · Dec 2018"))],
     "first_trans": False,
     "overlays": [ov("chip", "Hong Kong, China", "@Hong Kong", pos="right", out="@twenty-seven"),
                  ov("text", "US$27.4 million", "@twenty-seven", pos="center", size=150, color=MONEY),
                  ov("note", "a jadeite necklace · Sotheby's Hong Kong · April 2014", "@twenty-seven+0.6", y=520, size=34)],
     "lines": [L("2", evidence="ESTABLISHED", source="Sotheby's Hong Kong, Apr 2014 · Guinness World Records")]},
    {"type": "reel", "first_trans": False, "shots": [
        ph("companymine", zoom=[1.16, 1.0], caption=CAP("companymine", "2018")),
        ph("companymine", at="@search for", size="190%", pos="40% 62%", zoom=[1.0, 1.08], caption=CAP("companymine", "2018"))],
     "lines": [L("3")]},
    {"type": "reel", "first_trans": False, "shots": [
        ph("mine2", pos="50% 0%", size="140%", zoom=[1.1, 1.0], caption=CAP("mine2", "Jade mining, Kachin State, 2018"))],
     "lines": [L("4", evidence="ESTABLISHED", source="Reuters 2020 · IGC 2019")]},
    {"type": "view", "bg": {"src": IMG + "c_sentinel.jpg", "size": "230%", "pos": "96% 42%"},
     "caption": f"{SAT} · Contains modified Copernicus Sentinel data 2020",
     "lines": [L("5", evidence="ESTABLISHED")]},
    story([big("Who really *benefits?*", size=110)], [L("6", pause=1.0, music_out=True)]),

    # ---------------------------------------------------------------- Promise
    {"type": "reel", "first_trans": True, "shots": [
        ph("vase", fit=True, label="1700s", sub="an emperor's court"),
        ph("companymine", at="@mining town", size="160%", pos="40% 50%", label="2018", sub="a mining town"),
        {"src": ART + "phone_live.svg", "at": "@phone screens", "fit": True, "label": "today", "sub": "livestream shopping",
         "reconstruction": "illustration"}],
     "lines": [L("7")]},
    story([value("US$ ???", color=MONEY, label="one number")],
          [L("8")], overlays=[ov("chip", "COMING UP", "@official records", x=64, y=680),
                              ov("chip", "experts disagree", "@experts still argue", x=310, y=680)]),

    # ---------------------------------------------------------------- Chapter 1: A stone worth millions
    chapter(1, "A stone worth *millions*",
            ph("boulders", zoom=[1.0, 1.1], label="two stones", sub="both called jade",
               caption=CAP("boulders", "Jade boulders, nephrite and jadeite · British Museum")),
            [L("9", evidence="ESTABLISHED", source="GIA, Jade")], chapter_label="A stone worth millions"),
    story([big("*Nephrite*", kick="Jade no. 1", small="the jade of ancient China", size=130)],
          [L("10", evidence="ESTABLISHED")]),
    story([{"img": IMG + "c_cabochon_sq.jpg", "years": "Jade no. 2", "title": "*Jadeite*",
             "ref": "Polished jadeite · Burke Museum, Seattle · " + cr("cabochon")}],
          [L("11", evidence="ESTABLISHED", source="GIA")], img_h=470,
          overlays=[ov("chip", "rarer · harder", "@rarer", x=680, y=660, size=34),
                    ov("chip", "the stone of the record necklace", "@record-breaking", x=965, y=662, size=30)]),
    {"type": "view", "bg": {"src": IMG + "c_hkpreview.jpg", "size": "150%", "pos": "45% 12%", "kb": "in"},
     "kicker": "imperial jade", "title": "Traces of *chromium*", "value": "Cr",
     "caption": CAP("hkpreview", "Jadeite brush washer, Qing dynasty · Christie's preview, Hong Kong, 2018"),
     "lines": [L("12", evidence="ESTABLISHED", source="GIA buyer's guide")]},
    {"type": "world", "focus": [70, 8, 140, 46], "zoom": 1.04,
     "highlight": {"China": "#3d5148", "Myanmar": "#59625e"},
     "markers": [{"lon": HOTAN[0], "lat": HOTAN[1], "label": "Khotan (today Hotan)", "color": IVORY, "at": "@far west"},
                 {"lon": BEIJING[0], "lat": BEIJING[1], "label": "Qing capital (Beijing)", "color": IVORY, "dx": -18, "at": "@carried"},
                 {"lon": 96.0, "lat": 21.5, "label": "?", "color": "#8C98A4", "r": 16, "dx": -26, "at": "@neighbouring kingdom"}],
     "arcs": [{"from": list(HOTAN), "to": list(BEIJING), "color": IVORY, "at": "@carried"},
              {"from": list(HPAKANT), "to": list(BEIJING), "color": "gold", "at": "@brighter green"}],
     "labels": [{"lon": 98, "lat": 41.5, "text": "white nephrite · thousands of years", "color": IVORY, "size": 30, "at": "@carried+0.8"},
                {"lon": 107, "lat": 26.5, "text": "green jadeite · from the 1700s", "color": "#34C38F", "size": 30, "at": "@brighter green+1"}],
     "lines": [L("13", evidence="ESTABLISHED", source="Royal Collection Trust · R. Hughes"), L("14", evidence="ESTABLISHED")]},
    story([{"glyph": "翡翠", "font": "WenQuanYi Zen Hei", "label": "fei cui = kingfisher", "gsize": 300, "wmul": 2.1}],
          [L("15", evidence="ESTABLISHED", source="Chinese dictionary meaning · GIA")],
          overlays=[ov("note", "the bird's green-blue feathers", "@after the bird", x=120, y=650, size=36)]),
    {"type": "reel", "first_trans": True, "shots": [
        ph("vase", fit=True, caption=CAP("vase", "Jadeite vase · China, 1700s (Qing dynasty) · British Museum")),
        ph("cabbage", fit=True, at="@a fashion", caption="Jadeite Cabbage · Qing dynasty · National Palace Museum, Taipei (OGDL-Taiwan 1.0)")],
     "overlays": [ov("text", "China's last *imperial* dynasty", "@imperial dynasty", pos="title", size=72)],
     "lines": [L("16", evidence="ESTABLISHED", source="British Museum · Royal Collection Trust")]},
    {"type": "bars", "title": "A *newcomer* in China", "scale": "broken", "break_at": 1000,
     "bars": [{"label": "Nephrite in China", "value": 5000, "display": "thousands of years", "color": IVORY, "at": "@deeply Chinese"},
              {"label": "Green jadeite in China", "value": 275, "display": "about 250–300 years", "color": "gold",
               "at": "@two hundred and fifty"}],
     "lines": [L("17", evidence="ESTABLISHED", source="Royal Collection Trust · Lotus Gemology (R. Hughes)")]},
    {"type": "reel", "first_trans": False, "shots": [
        ph("boulders", label="RARITY", size="150%", pos="60% 50%", caption=CAP("boulders", "Jade boulders · British Museum")),
        ph("hkpreview", at="@colour", label="COLOUR", size="170%", pos="45% 12%",
           caption=CAP("hkpreview", "Christie's auction preview, Hong Kong, Nov 2018")),
        ph("cixi", at="@royal prestige", fit=True, label="PRESTIGE",
           caption=CAP("cixi", "Empress Dowager Cixi (ruled China in the late 1800s) · Summer Palace, Beijing, c. 1903–05"))],
     "overlays": [ov("text", "US$27.4m", "@millions", x=64, y=470, size=96, color=MONEY)],
     "lines": [L("18")]},
    {"type": "world", "focus": [70, 8, 140, 46], "zoom": 1.06,
     "highlight": {"China": "#3d5148", "Myanmar": "#59625e"},
     "markers": [{"lon": 96.0, "lat": 21.5, "label": "?", "color": "#8C98A4", "r": 18, "dx": -28}],
     "arcs": [{"from": list(HPAKANT), "to": list(BEIJING), "color": "gold", "at": 0}],
     "overlays": [ov("text", "Where does it come *from*?", "@where does", pos="title", size=80)],
     "lines": [L("19")]},

    # ---------------------------------------------------------------- Chapter 2: Where the green comes from
    {"type": "world", "focus": [-170, -50, 190, 72], "zoom": 1.05, "kicker": "Chapter 2", "title": "Where the *green* comes from",
     "highlight": {"Myanmar": "gold"}, "stagger": 0,
     "markers": [{"lon": -89.6, "lat": 15.0, "label": "Guatemala", "color": "white", "at": "@a few places"},
                 {"lon": -120.75, "lat": 36.4, "label": "California", "color": "white", "at": "@a few places+0.4"},
                 {"lon": 137.86, "lat": 37.04, "label": "Japan", "color": "white", "at": "@Japan"},
                 {"lon": 96.3, "lat": 25.6, "label": "northern Myanmar", "color": "gold", "r": 20, "dx": -24, "at": "@northern Myanmar"}],
     "labels": [{"lon": 95, "lat": 61, "text": "Russia", "color": "#c9d3cd", "size": 30, "at": "@a few places+0.8"}],
     "overlays": [ov("note", "dots show regions, not mine sites", "@Japan", x=64, y=640, size=26)],
     "lines": [L("20", evidence="ESTABLISHED", source="GIA · redrawn by RBS")], "chapter_label": "Where the green comes from"},
    terrain([[98.5, 19.0, 0.2, 0, 0], [98.0, 19.5, 0.215, 8, 0], [97.4, 25.4, 0.5, 38, 0], [96.31, 25.61, 1.05, 46, 0]],
            [L("21", evidence="ESTABLISHED"), L("22", evidence="ESTABLISHED", source="Map: RBS · elevation: AWS Terrain Tiles"),
             L("23", evidence="ESTABLISHED", source="Coordinates: FACTCHECK D1")],
            cam_t=[0, "@#1", "@#1+5.2", "@#2+2.4"], states={"Kachin": "gold"}, draw_at="@northernmost", dim_others=False,
            labels=[tl((95.6, 23.4), "Myanmar (Burma)", "@Myanmar", k=.8, out="@#1+0.4"),
                    tl((92.6, 24.6), "India", "@India", kind="town", k=1.4, out="@#2+1.0"),
                    tl((101.2, 26.6), "China", "@China", kind="town", k=1.4),
                    tl((101.0, 16.2), "Thailand", "@Thailand", kind="town", k=1.4),
                    tl((97.6, 26.6), "Kachin State", "@Kachin State", k=.8),
                    tl(HPAKANT, "Hpakant", "@#2+1.6", k=.6),
                    tl(MYITKYINA, "Myitkyina", "@#2+2.2", kind="town", k=.6)],
            overlays=[ov("chip", "home to the Kachin, a group of related peoples", "@group of related", pos="low", out="@#2"),
                      ov("chip", "≈ 400 km to Mandalay, straight line", "@heart of", x=64, y=600),
                      ov("img", "", "@mining town", src=IMG + "c_hpakanttown.jpg", x=64, y=110, w=560, h=330, pos="center 62%"),
                      ov("caption", CAP("hpakanttown", "Hpakant · 13 Jan 2018"), "@mining town", x=64, y=480)]),
    {"type": "stick", "theme": "doodle", "title": "A *legend*", "reconstruction": "illustration", "sky": "dusk",
     "items": [{"k": "hill", "x": 1380, "y": 700, "s": 1.3, "at": 0, "z": 1}, {"k": "hill", "x": 520, "y": 700, "s": 1.0, "at": 0, "z": 1, "c": "#cfe3b3"},
               {"k": "text", "text": "a legend, written down in 1888", "x": 960, "y": 400, "at": "@eighteen eighty-eight", "fs": 58},
               {"k": "man", "pose": "walk", "x": 260, "y": 700, "to": [860, 700], "dur": 3.0, "at": "@trader from China", "c": "#3b7de0", "s": .9},
               {"k": "mule", "x": 60, "y": 700, "to": [620, 700], "dur": 3.0, "at": "@trader from China", "s": .9, "out": "@balance the load"},
               {"k": "mule", "x": 620, "y": 700, "at": "@balance the load", "in": "none", "s": .9, "stone": True},
               {"k": "stone", "x": 1000, "y": 700, "at": 0, "s": .8, "out": "@balance the load"}],
     "lines": [L("24", evidence="LEGEND", source="Recorded by a British consular official, 1888 · via R. Hughes")]},
    story([big("China went to war *for jade*", kick="A claim", small="Source: a gem dealer's book")],
          [L("25", evidence="DISPUTED (unsupported)")],
          overlays=[ov("note", "no evidence (historians)", "@went to war", x=680, y=530, size=34)]),
    {"type": "map", "focus": [94, 20.5, 101.5, 26.8], "kicker": "1765–1769", "heading": "The Qing–Burma war",
     "caption": "about control of the border states", "labels": False,
     "markers": [{"lon": BHAMO[0], "lat": BHAMO[1], "name": "Bhamo", "color": "white"},
                 {"lon": AVA[0], "lat": AVA[1], "name": "Ava, royal capital", "color": "white"}],
     "routes": [{"from": [100.8, 25.4], "to": list(BHAMO), "color": "red", "bend": .2},
                {"from": [100.6, 23.6], "to": [97.6, 22.6], "color": "red", "bend": .2}],
     "overlays": [ov("note", "directions only, not exact routes", 0.6, x=110, y=560, size=26)],
     "lines": [L("26", evidence="ESTABLISHED", source="Dai Yingcong, Modern Asian Studies, 2004")]},
    {"type": "map", "focus": [95.4, 23.6, 99.3, 26.4], "kicker": "For centuries", "heading": "The jade road",
     "caption": "Hpakant → Mogaung → Bhamo → Yunnan", "labels": False,
     "markers": [{"lon": HPAKANT[0], "lat": HPAKANT[1], "name": "Hpakant", "color": "gold"},
                 {"lon": MOGAUNG[0], "lat": MOGAUNG[1], "name": "Mogaung · jade taxed here", "color": "white"},
                 {"lon": BHAMO[0], "lat": BHAMO[1], "name": "Bhamo", "color": "white"},
                 {"lon": YUNNAN[0], "lat": YUNNAN[1], "name": "Yunnan, China", "color": "white", "dx": -1}],
     "routes": [{"from": list(HPAKANT), "to": list(MOGAUNG), "color": MONEY, "bend": .15},
                {"from": list(MOGAUNG), "to": list(BHAMO), "color": MONEY, "bend": .15, "delay": .8},
                {"from": list(BHAMO), "to": list(YUNNAN), "color": MONEY, "bend": .15, "delay": 1.6}],
     "lines": [L("27", evidence="ESTABLISHED", source="Hansard, 23 Aug 1887 · Chang 2004")]},
    {"type": "stick", "theme": "doodle", "title": "Over the *mountains*", "reconstruction": "illustration", "sky": "paper",
     "items": [{"k": "hill", "x": 1500, "y": 700, "s": 1.3, "at": 0, "z": 1}, {"k": "hill", "x": 700, "y": 700, "s": 1.1, "at": 0, "z": 1, "c": "#cfe3b3"},
               {"k": "man", "pose": "walk", "x": 160, "y": 700, "to": [760, 700], "dur": 4.0, "at": 0.2, "c": "#3b7de0", "s": .8},
               {"k": "mule", "x": 0, "y": 700, "to": [600, 700], "dur": 4.0, "at": 0.2, "s": .8, "stone": True},
               {"k": "mule", "x": -200, "y": 700, "to": [400, 700], "dur": 4.0, "at": 0.4, "s": .8, "stone": True},
               {"k": "mule", "x": -400, "y": 700, "to": [200, 700], "dur": 4.0, "at": 0.6, "s": .8, "stone": True},
               {"k": "man", "pose": "walk", "x": -560, "y": 700, "to": [40, 700], "dur": 4.0, "at": 0.6, "c": "#ef4b5a", "s": .8}],
     "lines": [L("28", evidence="RECONSTRUCTION")]},
    story([big("Britain takes over the *jade quarries*", kick="House of Commons · 23 August 1887",
               small="Summary of the Hansard record (vol. 319, cols 1520–1)",
               ref="Contains Parliamentary information licensed under the Open Parliament Licence v3.0")],
          [L("29", evidence="ESTABLISHED", source="Hansard, House of Commons, 23 Aug 1887")]),
    {"type": "timeline", "kicker": "From empire to army rule", "heading": "The trade goes underground",
     "items": [{"date": "1885", "text": "Britain conquers upper Burma and takes the jade quarries"},
               {"date": "1962", "text": "the army takes power; gem mining is nationalised"},
               {"date": "after", "text": "much of the trade goes underground"}],
     "lines": [L("30", evidence="ESTABLISHED", source="W-MGE · Griffith Asia Institute")]},
    story([big("Sold at *state auctions*", kick="Since the mid-1960s", size=110)],
          [L("31", evidence="ESTABLISHED", source="Myanmar state media · Oxford Business Group 2014")]),
    story([big("Global *Witness*", small="a British research and campaign group that investigates natural-resource corruption",
               ref="_Jade: Myanmar's 'Big State Secret'_, October 2015")], [L("32")]),
    {"type": "reel", "first_trans": True, "shots": [
        ph("boulders", zoom=[1.0, 1.1], caption=CAP("boulders", "Jade boulders, cut open · British Museum"))],
     "overlays": [ov("text", "up to US$2.89 million per kg", "@two point nine", pos="center", size=104, color=MONEY),
                  ov("note", "some jade, at the government's 2014 sale", "@two point nine+0.6", y=470, size=34)],
     "lines": [L("33", evidence="ESTIMATE (single source)", source="Global Witness 2015, p.26 · single source")]},
    terrain([[96.6, 24.6, 0.45, 28, 0], [96.31, 25.61, 0.9, 46, 0]], [L("34")],
            labels=[tl(HPAKANT, "Hpakant", 0.4, k=.7)], title="What has demand done to the *land*?"),

    # ---------------------------------------------------------------- Chapter 3: The mountains that disappear
    chapter(3, "The mountains that *disappear*", ph("companymine", size="170%", pos="30% 30%", zoom=[1.0, 1.08]),
            [L("35")], chapter_label="The mountains that disappear"),
    {"type": "map", "focus": [94.6, 23.4, 99.2, 28.6], "highlight": {"Kachin": "gold"}, "labels": ["Kachin"],
     "kicker": "Since 1961", "heading": "Kachin Independence Army (KIA)",
     "caption": "formed 5 Feb 1961 · has fought Myanmar's military on and off",
     "markers": [{"lon": HPAKANT[0], "lat": HPAKANT[1], "name": "Hpakant", "color": "white"}],
     "lines": [L("36", evidence="ESTABLISHED", source="UCDP · Kachinland News")]},
    story([big("Jade: its main source of *money*", kick="Kachin Independence Army", hl=MONEY)],
          [L("37", evidence="ESTABLISHED", source="Global Witness 2015, p.14 · The Irrawaddy, 2022")]),
    {"type": "map", "focus": [94.6, 23.4, 99.2, 28.6], "highlight": {"Kachin": "#2b5a48"}, "labels": False,
     "kicker": "1994", "heading": "A ceasefire", "caption": "24 February 1994",
     "markers": [{"lon": HPAKANT[0], "lat": HPAKANT[1], "name": "jade mines", "color": "gold"}],
     "routes": [{"from": [95.6, 23.6], "to": [96.2, 25.4], "color": SLATE, "bend": .1}],
     "overlays": [ov("note", "schematic", 0.5, x=110, y=480, size=26),
                  ov("tag", "A key reason? Global Witness's assessment", "@believes", tag="OPINION", x=110, y=560)],
     "lines": [L("38", evidence="ESTABLISHED (ceasefire)", source="UCDP · Global Witness 2015, p.87")]},
    {"type": "reel", "first_trans": True, "shots": [
        ph("companymine", zoom=[1.12, 1.0], caption=CAP("companymine", "Company jade mine, Hpakant · 13 Jan 2018")),
        ph("companymine", at="@companies", size="180%", pos="70% 40%", caption=CAP("companymine", "Company jade mine, Hpakant · 13 Jan 2018"))],
     "overlays": [ov("text", "Concessions to *companies*", "@mining concessions", pos="title", size=72),
                  ov("chip", "many linked to the military", "@linked to the military", x=64, y=560)],
     "lines": [L("39", evidence="ESTABLISHED", source="Global Witness 2015, p.87 · Crisis Group")]},
    {"type": "reel", "first_trans": True, "shots": [
        ph("companymine", size="210%", pos="22% 55%", zoom=[1.08, 1.0], caption=CAP("companymine", "Company jade mine, Hpakant · 13 Jan 2018")),
        ph("mine4", at="@waste", size="250%", pos="0% 45%", zoom=[1.08, 1.0], caption=CAP("mine4", "Jade mining, Kachin State, 2018"))],
     "overlays": [ov("chip", "unstable mountains of rubble and mud", "@unstable", x=64, y=560)],
     "lines": [L("40", evidence="ESTABLISHED", source="NPR 2020 · Lin et al. 2021")]},
    story([{"quote": "Now jade mountains *disappear* in just a few days.", "who": "a jade businessman (anonymous), to Global Witness, 2015"}],
          [L("41", evidence="ESTABLISHED (quote verified)", source="Global Witness 2015, p.6 · verbatim")],
          bg={"src": IMG + "c_companymine.jpg", "dim": .72}, qsize=QUOTE),
    {"type": "view", "bg": {"src": IMG + "c_sentinel.jpg", "size": "215%", "pos": "100% 72%"},
     "caption": f"{SAT} · Contains modified Copernicus Sentinel data 2020 · no like-for-like comparison implied",
     "overlays": [ov("chip", "craters", "@craters", x=1100, y=260), ov("chip", "polluted lakes", "@polluted lakes", x=700, y=430),
                  ov("chip", "forest cut", "@forests", x=1350, y=520)],
     "lines": [L("42", evidence="ESTABLISHED", source="Lin et al. 2021 · NPR 2020")]},
    {"type": "map", "focus": [95.2, 24.6, 97.6, 26.6], "labels": False, "kicker": "21 November 2015", "heading": "A waste heap collapses",
     "markers": [{"lon": HPAKANT[0], "lat": HPAKANT[1], "name": "Hpakant", "color": "red"}],
     "overlays": [ov("text", "more than 100 killed", "@more than", x=110, y=480, size=72, color="white"),
                  ov("text", "many more missing", "@missing", x=110, y=580, size=56, color="#c9d3cd")],
     "lines": [L("43", evidence="ESTABLISHED", source="AP · Reuters · Al Jazeera, Nov 2015", music_out=True),
               L("44", evidence="ESTABLISHED", music_out=True, pause=1.0)]},
    {"type": "map", "focus": [94.0, 22.6, 100.2, 27.4], "labels": False, "kicker": "Follow the stone", "heading": "To its buyers",
     "markers": [{"lon": HPAKANT[0], "lat": HPAKANT[1], "name": "Hpakant", "color": "gold"}],
     "routes": [{"from": list(HPAKANT), "to": [98.6, 24.6], "color": "gold", "bend": .2}],
     "overlays": [ov("chip", "China", "@buyers", x=1500, y=420, size=40)],
     "lines": [L("45")]},

    # ---------------------------------------------------------------- Chapter 4: The market across the border
    chapter(4, "The market across the *border*", ph("hkpreview", pos="50% 6%", size="140%", zoom=[1.0, 1.1],
                                                    caption=CAP("hkpreview", "Christie's auction preview, Hong Kong, Nov 2018")),
            [L("46", evidence="ESTABLISHED", source="Egreteau 2011 · Global Witness 2015")], chapter_label="The market across the border"),
    story([value("US$12.3bn", color=MONEY, kick="China's customs records", label="jade and other gems imported from Myanmar, 2014")],
          [L("47", evidence="ESTABLISHED (official)", source="Chinese customs data, via Global Witness 2015")]),
    story([{"dots": [[9, "gold", "from Myanmar"], [1, "grey", "elsewhere"]], "title": "9 in *10*", "cols": 10, "all_pop": True}],
          [L("48", evidence="ATTRIBUTED", source="China Daily, 2016 and 2019 (Chinese state media)")]),
    terrain([[97.3, 23.2, 0.55, 30, 0], [97.85, 24.02, 0.95, 44, 0]],
            [L("49", evidence="ATTRIBUTED", source="Xinhua, 17 Jan 2020, citing the market's manager")],
            labels=[tl(RUILI, "Ruili, China", "@Ruili", k=.7)],
            overlays=[ov("note", "on the Myanmar border", "@Ruili+0.8", x=64, y=200, size=34),
                      ov("img", "", "@one jade market", src=ART + "phone_live.svg", x=1160, y=150, w=640, h=400),
                      ov("text", "¥1.6 billion", "@one point six", x=64, y=300, size=130, color=MONEY),
                      ov("note", "one market's reported livestream sales, 2018", "@one point six+0.6", x=64, y=450, size=32)],
            reconstruction="illustration"),
    {"type": "stick", "theme": "doodle", "title": "Very different *roles*", "reconstruction": "illustration", "sky": "paper",
     "items": [{"k": "man", "pose": "stand", "x": 300, "y": 700, "at": "@shoppers", "c": "#8a8f98", "s": .85},
               {"k": "chip", "text": "shoppers", "x": 300, "y": 360, "at": "@shoppers", "c": "#ffffff"},
               {"k": "man", "pose": "stand", "x": 720, "y": 700, "at": "@traders", "c": "#8a8f98", "s": .85},
               {"k": "chip", "text": "traders", "x": 720, "y": 360, "at": "@traders", "c": "#ffffff"},
               {"k": "house", "x": 1140, "y": 700, "at": "@companies", "c": "#8a8f98", "s": .9},
               {"k": "chip", "text": "companies", "x": 1140, "y": 360, "at": "@companies", "c": "#ffffff"},
               {"k": "capitol", "x": 1580, "y": 700, "at": "@Chinese state", "s": .9},
               {"k": "chip", "text": "the state", "x": 1580, "y": 360, "at": "@Chinese state", "c": "#ffffff"}],
     "lines": [L("50")]},
    story([big("US sanctions on *Burmese jade*", size=80)], [L("51", evidence="ESTABLISHED", source="Pub. L. 108-61 · Pub. L. 110-286 · EO 13742 · HRW 2008")],
          overlays=[ov("chip", "2003 · Burmese Freedom and Democracy Act: import ban", "@two thousand three", x=120, y=585, size=32),
                    ov("chip", "29 July 2008 · JADE Act: closes the route through other countries", "@two thousand eight", x=120, y=650, size=32),
                    ov("chip", "7 Oct 2016 · ban lifted (Executive Order 13742) · lifted, not repealed", "@lifted", x=120, y=715, size=32)],
          right=200),
    {"type": "map", "labels": False, "kicker": "1 February 2021", "heading": "The military seizes power",
     "caption": "from the elected government",
     "lines": [L("52", evidence="ESTABLISHED")]},
    {"type": "timeline", "kicker": "Within months", "heading": "Sanctions on Myanma Gems Enterprise",
     "items": [{"date": "8 Apr 2021", "text": "United States"}, {"date": "17 May 2021", "text": "United Kingdom"},
               {"date": "21 Jun 2021", "text": "European Union"}],
     "lines": [L("53", evidence="ESTABLISHED", source="US Treasury · UK OFSI · Council of the EU")]},
    {"type": "world", "focus": [-125, 0, 150, 66], "zoom": 1.04, "title": "China never *joined*",
     "highlight": {**{n: SLATE for n in ["United States of America", "United Kingdom", "Austria", "Belgium", "Bulgaria", "Croatia",
                                         "Cyprus", "Czechia", "Denmark", "Estonia", "Finland", "France", "Germany", "Greece",
                                         "Hungary", "Ireland", "Italy", "Latvia", "Lithuania", "Luxembourg", "Netherlands",
                                         "Poland", "Portugal", "Romania", "Slovakia", "Slovenia", "Spain", "Sweden"]},
                   "China": "#4a5a52", "Myanmar": "gold"}, "stagger": 0,
     "arcs": [{"from": [96.3, 22.0], "to": [108, 33], "color": "gold", "at": "@China"}],
     "labels": [{"lon": 104, "lat": 37, "text": "China", "size": 40, "at": "@China"},
                {"lon": -100, "lat": 41, "text": "sanctions", "color": "#c9d3cd", "size": 30, "at": 0.4},
                {"lon": 12, "lat": 50, "text": "sanctions", "color": "#c9d3cd", "size": 30, "at": 0.6}],
     "lines": [L("54", evidence="ESTABLISHED (fact)", source="Analysts: Egreteau 2011 (East-West Center)")]},
    {"type": "bars", "title": "Two sets of *official* figures", "kicker": "Jade by weight, 2014",
     "bars": [{"label": "China's recorded imports", "value": 5.4e6, "display": "5.4 million kg", "color": SLATE, "at": "@recorded jade imports"},
              {"label": "Myanmar's declared production", "value": 16.7e6, "display": "16.7 million kg", "color": SLATE, "at": "@said it had mined"}],
     "overlays": [ov("note", "5.4 ÷ 16.7 = 32%", "@said it had mined+1.4", x=1180, y=640, size=30),
                  ov("chip", "stored?", "@storage", x=700, y=640, size=32),
                  ov("chip", "smuggled? industry insiders: 50–80%", "@smuggled", x=880, y=640, size=32)],
     "lines": [L("55"), L("56", evidence="ESTIMATE (attributed)", source="Global Witness 2015, p.102"),
               L("57", evidence="DISPUTED", source="Global Witness 2015, p.24 · industry sources")]},
    story([big("Who really *benefits?*", kick="How much is it worth?", size=110)], [L("58")]),

    # ---------------------------------------------------------------- Chapter 5: The unwashed
    chapter(5, "The *unwashed*", ph("mine1", size="150%", pos="center 22%", zoom=[1.14, 1.0],
                                   caption=CAP("mine1", "Jade mining, Kachin State, 2018")),
            [L("59", evidence="ESTABLISHED", source="AFP 2020 · Pulitzer Center")], chapter_label="The unwashed",
            overlays=[ov("chip", "what independent jade pickers are called locally", "@known locally", x=64, y=560)]),
    {"type": "bars", "title": "How many *hand-pickers*?",
     "bars": [{"label": "Government estimate", "value": 400000, "display": "up to 400,000", "color": SLATE, "at": "@four hundred thousand"},
              {"label": "Journalists' estimates", "value": 300000, "display": "≈ 300,000", "color": "#8f9cb0", "at": "@three hundred thousand"}],
     "lines": [L("60", evidence="ESTIMATE (range)", source="Ministry estimate via IGC 2019 · TIME 2017 · AFP")]},
    {"type": "map", "labels": False, "kicker": "From across the country", "heading": "Most are migrants",
     "markers": [{"lon": HPAKANT[0], "lat": HPAKANT[1], "name": "Hpakant", "color": "gold"}],
     "routes": [{"from": list(p), "to": list(HPAKANT), "color": IVORY, "bend": .12, "delay": i * .3} for i, p in
                enumerate([MANDALAY, (95.6, 22.6), (94.9, 20.2), (96.5, 17.6), (95.2, 16.8), (93.4, 20.0)])],
     "overlays": [ov("note", "schematic: not counted flows", 0.8, x=110, y=560, size=26)],
     "lines": [L("61", evidence="ESTABLISHED", source="Reuters · RFA · AFP")]},
    story([big("Heroin and methamphetamine use: *widespread* in the camps", small="many reports say", size=84)],
          [L("62", evidence="ESTABLISHED (pattern)", source="Global Witness 2015 · BBC 2019 · NBC News · VOA")]),
    story([value("2 July 2020", color="white", calm=True)], [L("63", evidence="ESTABLISHED", music_out=True, pause=1.0)]),
    {"type": "view", "bg": {"src": IMG + "c_sentinel.jpg", "size": "194%", "pos": "41% 83%", "kb": "none"},
     "caption": f"{SAT} · the first cloud-free view after the 2 July collapse · Contains modified Copernicus Sentinel data 2020",
     "overlays": [ov("chip", "Hpakant, Kachin State, Myanmar", 0.4, x=64, y=96, size=30),
                  ov("ring", "", "@collapsed into", x=902, y=292, r=90)],
     "lines": [L("64", evidence="ESTABLISHED", source="Lin et al. 2021", music_out=True)]},
    story([value("At least 170", color="white", calm=True, label="people killed")],
          [L("65", evidence="ESTABLISHED", source="Lin et al. 2021 · AFP · AP", music_out=True)],
          overlays=[ov("tag", "some estimates: up to 200", "@were killed", tag="DISPUTED", x=120, y=560, size=26),
                    ov("note", "most were independent jade pickers", "@independent jade", x=120, y=630, size=36)]),
    story([big("Heavy rain, and a *warning*", small="1 July: authorities warned against mining there", size=90)],
          [L("66", evidence="ESTABLISHED", source="BBC · Red Cross · Reuters", music_out=True)],
          overlays=[ov("chip", "Early reports blamed the rain", "@Early reports", x=120, y=620, size=34)]),
    story([big("Rain that year: *normal* or lighter than usual", kick="Peer-reviewed satellite study", size=86)],
          [L("67", evidence="ESTABLISHED", source="Lin et al., ISPRS Journal of Photogrammetry and Remote Sensing 177, 2021")]),
    story([{"img": ART + "slope.svg", "title": "Why the slope *failed*", "years": "2020"}],
          [L("68", evidence="ESTABLISHED", source="Lin et al. 2021")], reconstruction="illustration", img_h=470),
    {"type": "headlines", "start": 0.6,
     "items": [{"outlet": "Nature (news)", "date": "29 June 2021",
                "text": "Deadly Myanmar mine disaster caused by poor planning, say data sleuths"}],
     "lines": [L("69", evidence="ESTABLISHED", source="Silver, Nature (news), 29 June 2021")]},
    story([{"quote": "…because of their greed", "who": "the minister leading the government inquiry, 2020",
            "small": "Reported remark, translated (English as published by The Irrawaddy and the BBC)"}],
          [L("70", evidence="ATTRIBUTED (statement)", source="The Irrawaddy · BBC, 2020")], qsize=64,
          overlays=[ov("note", "a remark that angered miners", "@angered", x=120, y=650, size=34)]),
    story([big("Aung San Suu Kyi, then leader of the elected government, blamed *unemployment*", size=74)],
          [L("71", evidence="ATTRIBUTED (statement)", source="AP, 4 Jul 2020")]),
    story([big("Compensation only if a body was found", size=86)],
          [L("72", evidence="ATTRIBUTED", source="BBC, 4 Aug 2020")]),
    story([big("Who really *benefits?*", size=110)], [L("73")]),

    # ---------------------------------------------------------------- Chapter 6: Who really benefits?
    {"type": "bars", "kicker": "Chapter 6 · Who really benefits?", "title": "How much is the jade *worth*?", "unit": "US$",
     "bars": [{"label": "Official auction sales, 2014", "value": 3.5e9, "display": "≈ US$3.5bn", "tag": "ESTABLISHED (official)",
               "color": MONEY, "at": "@three and a half"},
              {"label": "Harvard Ash Center estimate, 2011", "value": 8e9, "display": "≈ US$8bn", "tag": "ESTIMATE",
               "color": MONEY, "at": "@eight billion"},
              {"label": "Global Witness estimate, 2014", "value": 31e9, "display": "up to US$31bn", "tag": "DISPUTED",
               "color": MONEY, "at": "@thirty-one"}],
     "overlays": [ov("note", "≈ 48% of official GDP: a comparison, not a share of the economy", "@almost half", x=120, y=650, size=28,
                     out="@#4"),
                  ov("note", "“All of these estimates are just that – estimates” · Global Witness 2015, p.26", "@only estimates",
                     x=120, y=650, size=28, out="@possible though"),
                  ov("note", "“possible though not certain” · David Dapice, Harvard Ash Center, via AP, Oct 2015", "@possible though",
                     x=120, y=650, size=28)],
     "lines": [L("74"), L("75", source="First MEITI report · Global Witness 2015, p.101 (official emporium data)"),
               L("76", source="Harvard Ash Center estimate (2011), as reported by Reuters, Oct 2013"),
               L("77", source="Global Witness 2015, p.6 · GDP: IMF, FY2014/15"),
               L("78", source="Global Witness 2015, p.26 · David Dapice (Harvard Ash Center) via AP, Oct 2015")],
     "chapter_label": "Who really benefits?"},
    {"type": "text", "heading": "A real dilemma", "kicker": "Competing views",
     "body": "Hundreds of thousands make a living from jade. Any ban or sanction risks hurting the poorest first.",
     "art": {"name": "scales", "mode": "side"},
     "overlays": [ov("chip", "livelihoods", "@make a living", x=1180, y=760 - 120, size=32),
                  ov("chip", "safety and fairness", "@hurting the poorest", x=1500, y=640, size=32)],
     "lines": [L("79", evidence="OPINION (competing views)")]},
    story([value("US$ ???", color=MONEY, label="from Myanmar's own records"),
           value("≈ US$389 million", color=MONEY, label="government revenue from jade and gems, FY2014/15",
                 small="MEITI says the figure may be overstated")],
          [L("80"), L("81", evidence="ESTABLISHED (official)", source="Myanmar EITI report FY2014/15 (via NRGI)")]),
    {"type": "bars", "title": "Under *2%*", "unit": "US$",
     "bars": [{"label": "Global Witness estimate, 2014", "value": 31e9, "display": "up to US$31bn", "tag": "DISPUTED", "color": MONEY, "at": 0.3},
              {"label": "Government revenue, FY2014/15", "value": 389e6, "display": "≈ US$389m", "tag": "ESTABLISHED (official)",
               "color": MONEY, "at": 0.9}],
     "callout": {"text": "under 2%", "tag": "DISPUTED", "note": "depends on Global Witness's US$31bn estimate", "bar": 1,
                 "at": "@under two"},
     "lines": [L("82", source="MEITI FY2014/15 via NRGI · Global Witness 2015", pause=2.0, music_out=True)]},
    story([{"dots": [[147, "gold", "health clinics for a year"]], "title": "The most expensive kilo = *147 clinics*", "cols": 21}],
          [L("83", evidence="ESTIMATE (attributed)", source="Global Witness 2015, p.27 · clinic cost: Physicians for Human Rights")]),
    story([big("Where did the *rest* go?", size=110)], [L("84")]),
    story([{"quote": "numerous licenses for jade and ruby mining in Kachin and Shan States",
            "who": "UN Independent International Fact-Finding Mission on Myanmar · A/HRC/42/CRP.3 · 5 Aug 2019"}],
          [L("85", evidence="ESTABLISHED", source="UN Fact-Finding Mission, The economic interests of the Myanmar military, 2019")], qsize=64),
    story([big("The biggest *permit holder*", small="one of the military's own companies")],
          [L("86", evidence="ATTRIBUTED (single investigation)", source="Global Witness, Jade and Conflict, 2021")]),
    story([big("Companies linked to military leaders' families and other powerful figures", size=70)],
          [L("87", evidence="ATTRIBUTED (allegation)", source="Global Witness 2015")],
          overlays=[ov("text", "hundreds of millions of dollars in jade sales", "@hundreds of millions", x=120, y=630, size=54, color=MONEY),
                    ov("note", "at the 2014 auction", "@2014 auction", x=120, y=705, size=32)]),
    story([big("The warring sides *share* jade profits", small="military-linked companies · armed groups' taxes")],
          [L("88", evidence="ATTRIBUTED", source="Global Witness 2021 · International Crisis Group")]),
    story([big("But not *equally*", small="the state's gem company and military-owned companies: stakes in most of the large jade mines")],
          [L("89", evidence="ATTRIBUTED", source="Global Witness 2015, p.27 · UN Fact-Finding Mission 2019")]),
    story([{"quote": "The tree is in our garden, but we are not allowed to eat the *fruit*.", "who": "a jade businessman, to Global Witness (2015, p.74)"}],
          [L("90", evidence="ATTRIBUTED (quote verified)", source="Global Witness 2015, p.74")],
          bg={"src": IMG + "c_hpakanttown.jpg", "dim": .72}, qsize=QUOTE),
    terrain([[96.31, 25.3, 0.6, 50, -8], [96.31, 25.61, 0.85, 52, 6]], [L("91", evidence="ATTRIBUTED (announcement)", source="The Irrawaddy, 5 Apr 2022")],
            labels=[tl(HPAKANT, "Hpakant", 0.4, k=.7)],
            overlays=[ov("text", "31 Mar 2022", "@In 2022", x=64, y=120, size=84),
                      ov("chip", "military government (then called the State Administration Council)", "@military government", x=64, y=250, size=30),
                      ov("chip", "announced: halt to jade mining · reason given: safety, environment", "@announced", x=64, y=320, size=30)]),
    story([{"quote": "…will only hurt the *people*", "who": "KIA spokesman, The Irrawaddy, 5 Apr 2022",
            "small": "As reported in English by The Irrawaddy, 5 Apr 2022"}],
          [L("92", evidence="ATTRIBUTED", source="The Irrawaddy, 5 Apr 2022")], qsize=QUOTE,
          overlays=[ov("note", "the order was aimed at its funding", 0.4, x=120, y=200, size=36)]),
    terrain([[96.31, 25.4, 0.7, 48, 0], [96.31, 25.61, 0.8, 50, 0]],
            [L("93", evidence="ESTABLISHED (2024)", source="The Irrawaddy · DMG · Crisis Group, 2024–26")],
            labels=[tl(HPAKANT, "Hpakant", 0.4, k=.7)],
            overlays=[ov("chip", "2024: the KIA and its allies capture positions and mines", "@captured", x=64, y=140, size=32),
                      ov("tag", "as of Dec 2026: control split and contested", "@As of December", tag="DISPUTED", x=64, y=220, size=28),
                      ov("note", "no front lines drawn", "@As of December+0.5", x=64, y=300, size=24)]),
    story([big("2025–26: elections held by the military", size=78)],
          [L("93a", evidence="ESTABLISHED (elections held; presidency)",
             source="UN Special Rapporteur Tom Andrews · UN High Commissioner Volker Türk · Human Rights Watch, Oct–Nov 2025")],
          overlays=[ov("tag", "warned beforehand: could not be free or fair", "@human rights officials", tag="ATTRIBUTED", x=120, y=600, size=28),
                    ov("chip", "April 2026 · Min Aung Hlaing, the former coup leader, becomes president", "@became president", x=120, y=665, size=32)]),
    story([value("≈ US$389 million", color=MONEY, label="the official figure came from the EITI process", vsize=150)],
          [L("94", evidence="ESTABLISHED", source="EITI Board decision, 2021")],
          overlays=[ov("chip", "EITI · the Extractive Industries Transparency Initiative · asks countries to publish what they earn from mining",
                       "@an international scheme", x=120, y=560, size=28, w=1300),
                    ov("stamp", "suspended · 2021", "@suspended", x=1280, y=250, size=60)]),
    story([value("29 Feb 2024", color="white")], [L("95", evidence="ESTABLISHED", source="EITI, 29 Feb 2024")],
          overlays=[ov("stamp", "delisted", "@removed", x=1200, y=260, size=72)]),

    # ---------------------------------------------------------------- Chapter 7: Why it matters to the world
    {"type": "world", "focus": [-170, -50, 190, 72], "zoom": 1.06, "kicker": "Chapter 7", "title": "Why it *matters*",
     "markers": [{"lon": 96.3, "lat": 21.5, "label": "Myanmar", "color": "gold", "r": 12, "dx": -20}],
     "lines": [L("96")], "chapter_label": "Why it matters"},
    story([big("the *resource curse*", kick="In our view", size=120)],
          [L("97", evidence="OPINION", source="term used by Global Witness 2015, p.95")]),
    {"type": "flow", "kicker": "A pattern", "heading": "Who pays the price?",
     "items": [{"title": "the hills", "text": "where the stone is dug (Hpakant)"}, {"title": "the border", "text": "where it crosses"},
               {"title": "the showroom", "text": "where it sells"}],
     "overlays": [ov("chip", "the money flows away from the hills", "@pay the price", x=640, y=640, size=34)],
     "lines": [L("98", evidence="OPINION")]},
    {"type": "reel", "first_trans": True, "shots": [
        ph("hkpreview", pos="50% 6%", size="140%", label="auction houses", sub="Hong Kong", caption=CAP("hkpreview", "Christie's auction preview, Hong Kong, Nov 2018")),
        ph("companymine", at="@heavy machines", size="230%", pos="65% 70%", label="heavy machines", sub="international manufacturers",
           caption=CAP("companymine", "Company jade mine, Hpakant · 13 Jan 2018")),
        ph("hksamples", at="@Western sanctions", label="Western sanctions", sub="US · UK · EU",
           caption=CAP("hksamples", "Jade samples, Hong Kong · Dec 2018")),
        {"src": ART + "phone_live.svg", "at": "@livestream", "fit": True, "label": "livestream shoppers", "reconstruction": "illustration"}],
     "lines": [L("99", evidence="ESTABLISHED", source="Swedwatch 2020, via Reuters (machines)")]},
    story([big("Myanmar's “big state *secret*”", kick="Global Witness report, 2015", small="a jade businessman's words, to Global Witness", size=96)],
          [L("100", evidence="ATTRIBUTED", source="Global Witness, Jade: Myanmar's 'Big State Secret', 2015")],
          overlays=[ov("tag", "who was paid along the way?", "@When so much jade", tag="OPINION", x=120, y=705, size=28)]),
    {"type": "view", "bg": {"src": IMG + "c_companymine.jpg", "kb": "in", "size": "130%", "pos": "50% 40%"},
     "title": "The real price of *green*", "size": 88,
     "caption": CAP("companymine", "Company jade mine, Hpakant · 13 Jan 2018"),
     "overlays": [ov("note", "…is paid in the hills where the stone is dug", "@paid in the hills", x=64, y=260, size=44)],
     "lines": [L("101", evidence="OPINION")]},

    # ---------------------------------------------------------------- Ending
    {"type": "reel", "first_trans": True, "shots": [
        ph("vase", fit=True, caption=CAP("vase", "Jadeite vase · China, 1700s · British Museum")),
        ph("companymine", at="@the question", zoom=[1.0, 1.1], caption=CAP("companymine", "Company jade mine, Hpakant · 13 Jan 2018"))],
     "lines": [L("102")], "chapter_label": "Your turn"},
    story([big("Who should benefit *first?*", size=96)], [L("103")],
          overlays=[ov("chip", "the state", "@The state", x=120, y=600, size=32),
                    ov("chip", "the people who live on the land", "@people who live", x=120, y=655, size=32),
                    ov("chip", "the miners who dig it", "@miners who dig", x=120, y=710, size=32)]),
    {"type": "endcard", "kicker": "Next on Research Based Story", "title": "The secret mineral behind the AI revolution",
     "cta": "Tell us in the comments", "lines": [L("104")]},
]

SIMPLIFIED = [
    "G3 reveal: the 'US$ ???' card and the US$389m figure are two story beats (pop, no cross-dissolve); the money chart "
    "does not rescale live when the US$31bn bar arrives (it is drawn to the 31bn scale from the start); no chart dim or "
    "three arrows in 84 (a text beat instead); no greyed-out reporting line in 94 (a stamp instead).",
    "G4 documents (29, 51, 85, 100) are text cards, clearly labelled as summaries or short verbatim fragments, not typeset pages.",
    "G5 entry types: every scene enters with the standard fade (no hard cut to black, no 'continue' between 21-23 and 34).",
    "G7 border line and the dashed Hpakant-Mandalay line are a text chip; G8 Hpakant inset: the z8 relief of episode 14.",
    "G9 the paper-fold transition is not built; doodle scenes use the doodle theme and fade like other scenes.",
    "G10 icons: dots are circles (48, 83); the slope (68) and phone are RBS drawings labelled 'Illustration'; no bead (100).",
    "G11 music: one bed with drop-outs under the casualty and silence lines; no chapter sections, no sound effects.",
    "G13 converge flow (88) and the proportion blocks (89) are text beats; G14 end card has no empty end-screen frames.",
    "G15 split key art and G16 bundled CJK font: not built for the documentary (翡翠 uses the installed WenQuanYi Zen Hei).",
    "Scene 64: the publisher's 'Hwehka Village' label is cropped out (not confirmed as Wai Khar by Fact-checking).",
]
