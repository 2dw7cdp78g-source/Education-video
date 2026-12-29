"""Episode 17, THE LOST CIVILIZATION OF MYANMAR (the Pyu city-states): the documentary's scenes (16:9), the three Shorts
(9:16) and the stills, built from VISUALS.md (Creative Director, 29 Dec 2026).

Narration, spoken forms and Burmese phrases come from lines.py (generated from SCRIPT-DRAFT.md: owner approved, script-stage
fact-check PASS); nothing here changes a spoken word. This file only decides what is on screen, when, and with which
evidence tag.

Timing: "@phrase" in any "at"/"out" key is a cue the build resolves to seconds from the scene start (the phrase's
position in the spoken line, `say` first, else the English; case-insensitive); "@#k" is the start of the scene's k-th line,
counted from 0 (pipeline/build.py, resolve_cues).

Episode settings (make_episode.py, Production): theme "pyu" (VISUALS G1; "triangle" until it exists), evidence_style
"rail", author_intro False, standard_outro False, the Burmese subtitle settings of episode 16.

Photos:
- the owner's crops: images/o_<key>.jpg (FACTCHECK §4a captions, word for word, in OCAP). 1170 px wide (the four collage
  crops 581 px): always contained with a blurred fill at about 1:1 (collage crops at most 2x), never full-bleed.
- Wikimedia Commons files: NOT licence-checked (FACTCHECK §4b, HTTP 429). Each one is used only when its key is in
  LICENSED (empty today); until then the scene uses its fallback (VISUALS §7.2).
Drawings: art/ (RBS illustrations and diagrams; VISUALS §8 and G-list). Not yet drawn: the build shows empty frames.

Built and simplified against VISUALS §11: see SIMPLIFIED at the end.
"""
import json
from pathlib import Path

from lines import LINES, SHORT_LINES

HERE = Path(__file__).resolve().parent
IMG = str(HERE / "images") + "/"
ART = str(HERE / "art") + "/"
MAP = str((HERE.parent / "14-135-races" / "map").resolve())   # the z8 relief of episode 14 (89.5–103°E, 8.6–29.2°N)

# ---------------------------------------------------------------- places (lon, lat), VISUALS §5.1
# Approximate, from standard gazetteers; Fact-checking confirms before the render.
SRIKSETRA, PYAY, BEIKTHANO, HALIN = (95.29, 18.80), (95.22, 18.82), (95.38, 20.00), (95.80, 22.47)
BAGAN, DALI, ZHEDONG, CHANGAN = (94.86, 21.17), (100.23, 25.61), (102.71, 25.04), (108.94, 34.26)
OCEO, ANGKOR, DVARAVATI, ANDHRA = (105.15, 10.25), (103.87, 13.41), (100.06, 13.82), (80.0, 16.5)
SRILANKA, MANIPUR = (80.40, 8.31), (93.94, 24.82)
COIN_TH, COIN_KH = (99.93, 14.37), (104.98, 10.99)       # rising-sun coin find areas (approximate, country level)
ANDAMAN = (95.6, 14.4)                                    # sea label
DRYZONE = (95.45, 21.0)                                   # centre of the "approximate" dry-zone halo
PYU3 = [HALIN, BEIKTHANO, SRIKSETRA]                      # north to south

# ---------------------------------------------------------------- colours, VISUALS §2.2 (fixed meaning for the whole film)
PYU = "#E3B04B"       # accent: the Pyu cities (always dots) and the highlighted word
WATER = "#6FC3DF"     # tanks, canals, moats, the Irrawaddy
BRICK = "#C8643B"     # walls and brick
FIELD = "#9DBF6A"     # fields and farmland
INDIA = "#E58FB0"     # India and the ideas that came from it
CHINA = "#8FA3D9"     # Tang China, Chang'an
NANZHAO = "#F08A3C"   # Nanzhao (the raiding kingdom)
BAGANC = "#B9A3E8"    # Bagan, the later kingdom
ANGKORC = "#5FB3A1"   # Angkor and the Khmer empire
OTHER = "#A7B3BF"     # other early centres (Óc Eo, Dvāravatī, Sri Lanka)
GREY = "#8C98A4"      # modern reference points (Pyay), "today's borders", unknown
RED = "#E5484D"       # "no" marks only (the crossed-out empire)
MM = "#C9A66B"        # Myanmar on the world and locator maps (sand)

# ---------------------------------------------------------------- the owner's crops (FACTCHECK §4a, exact captions)
OCAP = {
    "collage_br": "Bawbawgyi stupa, Sri Ksetra. About 46 m high; Pyu period",
    "collage_tl": "A great Pyu-period stupa at Sri Ksetra (probably Payama or Payagyi)",
    "behance_stupa": "A great Pyu-period stupa at Sri Ksetra (probably Payama or Payagyi)",
    "small_stupa": "Early brick shrine at Sri Ksetra, probably the Bebe temple",
    "monastery_model": "Museum display: the monastic complex at Oeintaung, Beikthano",
    "stones_shed": "Standing stones under a shelter, probably at Halin",
    "heritage_stone": "World Heritage marker, Sri Ksetra",
    "brick_curve": "Excavated brick walls (site unconfirmed)",
    "brick_field": "Excavated brick foundations (site unconfirmed)",
    "brick_rows": "Excavated brick foundations (site unconfirmed)",
    "brick_circle": "Excavated brick foundations (site unconfirmed)",
    "excavation": "An archaeological trench exposing an old brick wall (site unconfirmed)",
    "ruins_dry": "Terraced brick monument (site unconfirmed)",
    "terrace_steps": "Terraced brick monument (site unconfirmed)",
}
# Photographer credits (owner decision, 29 Dec 2026): stones_shed by Thiha the Traveller (watermark kept); behance_stupa
# via Behance; excavation via the Myanmar Ministry of Information; every other owner photo: photographer unknown.
OCREDIT = {"stones_shed": "Photo: Thiha the Traveller", "behance_stupa": "Photo via Behance",
           "excavation": "Photo via Myanmar Ministry of Information"}
OCREDIT_DEFAULT = "Photographer unknown"
NOT_ON_SCREEN = {"collage_tr", "collage_bl", "tripadvisor_stupas", "stargardt_maps"}   # never used (FACTCHECK §4a, owner)

# background-size for a contained owner crop at about 1:1 (16:9): 780 px high -> 74%; 878 -> 82%; 584 -> 56%;
# the 581x386 collage crops -> 66% (1.85x; with a 1.06 push, under 2x); the 1170x2532 marker -> 240% (a 1:1 crop window)
OSIZE = {"collage_br": "auto 66%", "collage_tl": "auto 66%", "behance_stupa": "auto 56%", "brick_curve": "auto 82%",
         "excavation": "auto 82%", "heritage_stone": "auto 240%"}
OSIZE_V = {"collage_br": "100% auto", "collage_tl": "100% auto", "heritage_stone": "auto 130%"}   # 9:16

# ---------------------------------------------------------------- Wikimedia Commons (needs licence check, VISUALS §7.2)
LICENSED = set()    # add a key only after the licence is re-read on its Commons page and logged in images/credits.json
COMMONS = {
    "rubbing_pyu": ("Rubbing of Pyu inscription on Myazedi pillar A.jpg", "unknown (Pyu corpus)", "CC BY 4.0"),
    "pond": ("20160810 Sri Ksetra 9216.jpg", "Jakub Hałun", "CC BY-SA 4.0"),
    "coins": ("Pyu silver coins displaying in the musium of Beikthano.jpg", "Yarzaryeni", "CC0"),
    "urn_suriya": ("Burial urn of King Suriya Vikrama.jpg", "Ninjastrikers", "CC BY-SA 4.0"),
    "urn_hari": ("Burial urn of King Hari Vikrama.jpg", "Ninjastrikers", "CC BY-SA 4.0"),
    "rahatha_gate": ("Rahatha Gate.jpg", "Ninjastrikers", "CC BY-SA 4.0"),
    "kg2": ("Pyu kg2.png", "Udimu", "CC BY-SA 3.0"),
    "vishnu": ("Statue of Vishnu and Lakshmi.jpg", "Es7864", "CC BY-SA 4.0"),
    "relief": ("Stone bas-relief of stupa.jpg", "Es7864", "CC BY-SA 4.0"),
    "goldplates": ("TipitakaGoldPlates.jpg", "British Library", "public domain"),
    "alphabet": ("Pyu Alphabets.jpg", "Ninjastrikers", "CC BY-SA 4.0"),
    "bronze": ("Myanmar, bodhisattva maitreya seduto, periodo pyu, vii secolo, forse da sri ksetra.jpg", "Sailko", "CC BY 3.0"),
    "hanlin": ("HanLin.jpg", "Ko Ko Chit Chit", "CC BY-SA 4.0"),
    "myazedi": ("Myazedi pillar A.jpg", "James Miles", "CC BY 4.0"),
    "face_burmese": ("Myazedi-Inscription-Burmese.JPG", "Hybernator", "public domain"),
    "face_pali": ("Myazedi-Inscription-Pali.JPG", "Hybernator", "public domain"),
    "face_mon": ("Myazedi-Inscription-Mon.JPG", "Hybernator", "public domain"),
    "face_pyu": ("Myazedi-Inscription-Pyu.JPG", "Hybernator", "public domain"),
}
_C = json.loads((HERE / "images" / "credits.json").read_text()) if (HERE / "images" / "credits.json").exists() else {}


def ocap(k):
    """Owner crop caption chip: the exact FACTCHECK caption, then the photographer credit when the owner has supplied it."""
    c = OCREDIT.get(k) or _C.get(f"o_{k}", {}).get("short") or OCREDIT_DEFAULT
    return f"{OCAP[k]} · {c}"


def ocredit(k):
    return OCREDIT.get(k) or OCREDIT_DEFAULT


def ccap(k, text):
    """Commons caption chip: text · Photo: Author / Licence (Wikimedia Commons)."""
    name, author, lic = COMMONS[k]
    who = "British Library (public domain)" if lic == "public domain" and "Library" in author else f"{author} / {lic}"
    return f"{text} · {'' if 'Library' in who else 'Photo: '}{who} (Wikimedia Commons)"


def ok(k):
    return k in LICENSED


def L(n, **kw):
    """One documentary narration line from lines.py, with its hand-broken Burmese phrases."""
    en, say, my = LINES[n]
    d = {"en": en, "my": " ".join(my.replace("|", " ").split()), "my_split": my}
    if say:
        d["say"] = say
    d.update(kw)
    return d


def N(key, **kw):
    """One Shorts line from lines.SHORT_LINES."""
    en, say, my = SHORT_LINES[key]
    d = {"en": en, "my": " ".join(my.replace("|", " ").split()), "my_split": my}
    if say:
        d["say"] = say
    d.update(kw)
    return d


def own(k, v=False, **kw):
    """A reel shot of one owner crop: contained at about 1:1 over a blurred fill, a slow push, the exact caption."""
    d = {"src": IMG + f"o_{k}.jpg", "fit": True, "size": (OSIZE_V if v else OSIZE).get(k, "100% auto" if v else "auto 74%"),
         "pos": "50% 45%", "zoom": [1.0, 1.04], "caption": ocap(k)}
    d.update(kw)
    return d


def com(k, text, **kw):
    """A reel shot of one Commons file (only when licensed)."""
    d = {"src": IMG + f"c_{k}.jpg", "fit": True, "zoom": [1.0, 1.05], "caption": ccap(k, text)}
    d.update(kw)
    return d


def art(name, **kw):
    """A reel shot of an RBS drawing (art/<name>.svg)."""
    d = {"src": ART + f"{name}.svg", "fit": True, "zoom": [1.0, 1.03]}
    d.update(kw)
    return d


def reel(shots, lines, **kw):
    d = {"type": "reel", "first_trans": False, "shots": shots, "lines": lines}
    d.update(kw)
    return d


def ov(kind, text="", at=0, **kw):
    d = {"kind": kind, "text": text, "at": at}
    d.update(kw)
    return d


def img(name, at, x, y, w, frame=False, **kw):
    """A bare RBS drawing or diagram layer (art/<name>.svg) placed in px."""
    d = {"kind": "img", "src": ART + f"{name}.svg", "at": at, "x": x, "y": y, "w": w, "frame": frame}
    d.update(kw)
    return d


def chapter(n, title, shot, lines, **kw):
    d = {"type": "reel", "kicker": f"Chapter {n}", "title": title, "shrink_at": 1.6, "shots": [shot], "lines": lines,
         "first_trans": False}
    d.update(kw)
    return d


def story(beats, lines, **kw):
    d = {"type": "story", "items": beats, "lines": lines}
    if len(beats) > 1 and len(lines) > 1:
        d["reveal"] = True     # without it the last beat shows from the start (scenes.scene_story, state is None)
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


def quote(text, who, **kw):
    d = {"quote": text, "who": who}
    d.update(kw)
    return d


def terrain(cam, lines, **kw):
    d = {"type": "terrain", "map": MAP, "cam": cam, "lines": lines, "tilt_safe_out": True}
    d.update(kw)
    return d


def tl(p, text, at, kind="big", **kw):
    d = {"lon": p[0], "lat": p[1], "text": text, "at": at, "kind": kind}
    d.update(kw)
    return d


def mk(p, name="", color=PYU, **kw):
    """Flat-map marker (a dot; never an area for the Pyu)."""
    d = {"lon": p[0], "lat": p[1], "name": name, "color": color}
    d.update(kw)
    return d


def rt(a, b, color, **kw):
    """Flat-map route (cue-timed when it has "at")."""
    d = {"from": list(a), "to": list(b), "color": color}
    d.update(kw)
    return d


def wm(p, label, color, at=0.3, **kw):
    """World-map marker (hex colours need "hex": True on the scene)."""
    d = {"lon": p[0], "lat": p[1], "label": label, "color": color, "at": at}
    d.update(kw)
    return d


def arc(a, b, color, at, **kw):
    d = {"from": list(a), "to": list(b), "color": color, "at": at}
    d.update(kw)
    return d


def pyu_dots(at=0, names=False, color=PYU, **kw):
    """The three World Heritage cities as dots (owner's rule: dots, never a shaded kingdom), north to south."""
    n = ["Halin", "Beikthano", "Sri Ksetra"] if names else ["", "", ""]
    return [mk(p, nm, color, at=at, **kw) for p, nm in zip(PYU3, n)]


QUOTE = 70                      # quotes: Fredoka testimony size (as episode 16)
ILL = {"reconstruction": "illustration"}
DRY = {"center": list(DRYZONE), "r_km": 170, "color": "#D9B26F", "label": "dry zone (approx.)"}

# The Sri Ksetra site diagram (VISUALS §5, map S): an original RBS diagram, layers of one viewBox (art/sk_*.svg), all
# placed in the same box. 16:9 box right of the text column; 9:16 box in the action zone.
SK = {"x": 1070, "y": 220, "w": 560}       # top 200: under a 4-line source rail; right edge 1640: clear of the 802 chip;
                                           # bottom 780: clear of the subtitles
SKV = {"x": 240, "y": 520, "w": 600}       # 9:16 action zone y 520-1120
SKV_CMP = {"x": 30, "y": 600, "w": 500}    # 9:16 comparison (S3-8): circle left, squares right, same scale
SK_SRC = "Phases after Stargardt & Amable, University of Cambridge · diagram: RBS (simplified, not their figure)"


def sk(layer, at, box=None, **kw):
    b = box or SK
    return img(f"sk_{layer}", at, b["x"], b["y"], b["w"], **kw)


# Bagan's walled city drawn as a square of the same area (about 1.2 km²), to the same scale as the Sri Ksetra circuit
# (VISUALS §9.2). Ten squares in a 5 x 2 block in the text column; 16:9 px.
BAGAN_SQ = [(120 + (i % 5) * 140, 440 + (i // 5) * 140) for i in range(10)]
BAGAN_SQ_V = [(600 + (i % 2) * 120, 560 + (i // 2) * 116) for i in range(10)]    # 9:16: 2 x 5 column right of the circle


def bagan_squares(cue, v=False, step=0.18):
    pos = BAGAN_SQ_V if v else BAGAN_SQ
    # square side = 0.2 x the diagram box width (the same scale as the circle): 116 px in 16:9 (SK), 100 px in 9:16 (SKV_CMP)
    return [img("bagan_square", f"{cue}+{i * step:.2f}", x, y, 100 if v else round(0.2 * SK["w"])) for i, (x, y) in enumerate(pos)]


# The "802" bookmark (scene 22 → scene 86): a small chip under the logo on every scene in between (added below).
BOOKMARK = ov("chip", "802", 0, x=1772, y=176, size=22)

# ================================================================ THE DOCUMENTARY (16:9)
SCENES = [
    # ------------------------------------------------------------ Cold open: the global question (1–5)
    reel([own("collage_br", zoom=[1.0, 1.06], pos="50% 40%")],
         [L("1")],
         overlays=[ov("text", "Long *before* the famous temples?", -0.6, pos="title", size=76)],
         chapter_label="Before Angkor?", cut_in=True),
    reel([own("brick_curve"),
          art("moat_tank", at="@Moats", **ILL),
          own("monastery_model", at="@Monasteries"),
          own("collage_tl", at="@brick towers", zoom=[1.0, 1.05])],
         [L("2", evidence="ESTIMATE", source="Height: c. 46 m (Sri Ksetra site records) · our arithmetic: 10 storeys ≈ 30–35 m")],
         overlays=[img("height_46m", "@taller than", 1380, 140, 360),
                   ov("note", "schematic · our arithmetic", "@taller than+0.3", x=1380, y=640, size=22)]),
    (reel([com("rubbing_pyu", "Rubbing of an old inscription", size="auto 260%", pos="50% 30%", zoom=[1.0, 1.04])],
          [L("3", evidence="ESTABLISHED", source="Blagden 1911 · Miyake 2021")])
     if ok("rubbing_pyu") else
     story([big("A *silent* language", size=120)], [L("3", evidence="ESTABLISHED", source="Blagden 1911 · Miyake 2021")])),
    reel([own("heritage_stone", size="auto 100%", pos="50% 50%", zoom=[1.0, 1.03])],
         [L("4")],
         overlays=[ov("text", "Lost? Or *changed*?", "@really lost", x=64, y=300, size=110)]),
    story([big("Flourish · Connect · *Transform*", size=100)], [L("5")],
          overlays=[ov("chip", "flourish", "@flourish", x=120, y=620, size=34),
                    ov("chip", "connect", "@connect", x=340, y=620, size=34),
                    ov("chip", "transform", "@something new", x=560, y=620, size=34)]),

    # ------------------------------------------------------------ Promise (6–8)
    story([big("What's *ahead*", size=100)], [L("6")], chapter_label="Promise",
          overlays=[img("icon_3dots", "@three of its cities", 980, 300, 220),
                    ov("chip", "3 cities", "@three of its cities", x=1010, y=560, size=34),
                    img("icon_journey", "@follow its musicians", 1250, 300, 260),
                    ov("chip", "1 journey", "@follow its musicians", x=1290, y=560, size=34),
                    img("icon_pillar", "@four languages", 1590, 300, 200),
                    ov("chip", "4 languages", "@four languages", x=1580, y=560, size=34)]),
    story([value("? km²", label="one city, measured against Southeast Asia")], [L("7")],
          overlays=[img("tape", "@measure", 1150, 160, 560)]),
    story([quote("“…the end of their *people*”", "a ninth-century Chinese text, in translation · the full source in Chapter 6")],
          [L("8")], qsize=90),

    # ------------------------------------------------------------ Chapter 1: A Forgotten World (9–23)
    {"type": "world", "focus": [-170, -50, 190, 72], "zoom": 1.12, "kicker": "Chapter 1", "title": "A Forgotten *World*",
     "highlight": {"Myanmar": MM}, "lines": [L("9")], "chapter_label": "A Forgotten World"},
    # Map L (locator), one camera flight: Southeast Asia -> Myanmar -> the Irrawaddy to the sea -> the dry zone
    terrain([[100.0, 17.0, 0.12, 0, 0], [96.0, 19.5, 0.24, 0, 0], [96.0, 19.5, 0.26, 4, 0],
             [95.8, 18.5, 0.30, 8, 0], [95.5, 21.0, 0.42, 30, 0], [95.5, 21.0, 0.44, 32, 0]],
            [L("10", evidence="ESTABLISHED", source="Map: RBS · borders: Natural Earth (today's borders)"),
             L("11", evidence="ESTABLISHED", source="Map: RBS · rivers: Natural Earth · elevation: AWS Terrain Tiles"),
             L("12", evidence="ESTABLISHED", source="UNESCO, Pyu Ancient Cities, 2014 (‘the dry zone’)")],
            cam_t=[0, "@Myanmar, also", "@between India", "@#1", "@#2", "@#2+3"], dim=.25, dim_others=False,
            countries={"India": INDIA, "China": CHINA, "Thailand": GREY, "Laos": GREY, "Bangladesh": GREY},
            countries_at="@between India", country_opacity=.16, label_scale=1.3,
            rivers=[{"name": "Irrawaddy", "at": "@runs the Irrawaddy", "width": 7, "color": WATER}],
            areas=[dict(DRY, at="@dry zone")],
            labels=[tl((96.2, 21.6), "Myanmar (Burma)", "@Myanmar, also", k=.6, out="@#1"),
                    tl((91.5, 24.6), "India", "@between India", kind="town", k=1.0, out="@#1"),
                    tl((100.6, 25.4), "China", "@China and", kind="town", k=1.0, out="@#1"),
                    tl((100.9, 16.2), "Thailand", "@and Thailand", kind="town", k=1.0, out="@#1"),
                    tl((95.6, 23.4), "Irrawaddy River", "@runs the Irrawaddy", kind="town", k=.8, color=WATER, out="@#2"),
                    tl(ANDAMAN, "Andaman Sea", "@Andaman Sea", kind="town", k=.9, color=WATER, out="@#2"),
                    tl((95.4, 21.9), "the dry zone", "@dry zone", k=.55)],
            overlays=[ov("chip", "Southeast Asia · today's borders", "@Southeast Asia", x=64, y=600, out="@#1"),
                      ov("chip", "hot · dry · little rain", "@hot, dry", x=64, y=600),
                      ov("note", "approximate, not a boundary", "@dry zone+0.6", x=64, y=660, size=24)],
            ),   # no chapter mark here: "A Forgotten World" starts 2 s earlier (YouTube chapters need 10 s or more)
    # Map N (the network of dots), flat: 13-15
    {"type": "map", "focus": [92.8, 17.6, 98.6, 23.6], "labels": False, "rivers": ["Irrawaddy"], "river_color": WATER,
     "areas": [dict(DRY, at=0, label=None), {"center": [95.6, 20.6], "r_km": 235, "color": GREY, "label": "one empire?",
                                 "at": "@one empire", "out": "@#2"}]
              + [{"center": list(p), "r_km": 22, "color": FIELD, "at": f"@their farmland+{i * .25:.2f}"} for i, p in enumerate(PYU3)],
     "markers": pyu_dots(at="@the Pyu"),
     "routes": [rt(HALIN, BEIKTHANO, FIELD, bend=.05, at="@network", dash=True, arrow=False, travel=False),
                rt(BEIKTHANO, SRIKSETRA, FIELD, bend=.05, at="@network+0.4", dash=True, arrow=False, travel=False)],
     "overlays": [ov("text", "The *Pyu*", "@the Pyu", x=110, y=200, size=96, out="@#1"),
                  ov("note", "about 2,000 years ago · walled cities", "@two thousand years", x=110, y=330, size=30, out="@#1"),
                  ov("text", "Not *one* empire", "@#1", x=110, y=200, size=96, out="@#2"),
                  ov("stamp", "not one empire", "@not one empire", x=1180, y=420, size=54, out="@#2"),
                  ov("text", "A network of *city-states*", "@#2", x=110, y=200, size=80),
                  ov("note", "each city ruled itself and its farmland", "@ruled themselves", x=110, y=380, size=30),
                  img("greece_inset", "@ancient Greece", 110, 450, 380),
                  ov("note", "ancient Greece: Athens and Sparta · for comparison · not to scale", "@ancient Greece+0.3",
                     x=110, y=690, size=22)],
     "lines": [L("13", evidence="ESTABLISHED", source="Hudson 2018 · UNESCO 2014"),
               L("14", evidence="ESTABLISHED", source="UNESCO 2014 (‘Pyu Kingdoms’, plural) · Aung-Thwin 2005"),
               L("15", evidence="ESTABLISHED", source="Aung-Thwin 2005 · UNESCO 2014 · Map: RBS")]},
    reel([own("heritage_stone", pos="50% 40%", zoom=[1.0, 1.04])],
         [L("16", evidence="ESTABLISHED", source="UNESCO World Heritage Committee, 22 June 2014 (decision 38 COM 8B.28)")],
         overlays=[ov("text", "Myanmar's *first* World Heritage site", "@first World Heritage", x=64, y=160, size=64),
                   ov("chip", "2014 · Halin · Beikthano · Sri Ksetra", "@three of them", x=64, y=300, size=30),
                   ov("chip", "UNESCO: the United Nations' cultural agency", "@cultural agency", x=64, y=360, size=28)]),
    story([quote("“the Pyu Kingdoms … flourished for over *1,000* years between 200 BC and AD 900”",
                 "UNESCO, Pyu Ancient Cities (World Heritage listing, 2014)")],
          [L("17", evidence="ATTRIBUTED", source="UNESCO, Pyu Ancient Cities, 2014")], qsize=QUOTE,
          overlays=[ov("note", "BCE / CE = before / after year 1 (BC / AD)", "@two hundred B.C.E.", x=120, y=680, size=26)]),
    story([big("Working by the early centuries *CE*", size=64)],
          [L("18", evidence="ESTABLISHED", source="Hudson 2018 (radiocarbon) · UNESCO 2014")],
          overlays=[img("tl_dashed", "@Radiocarbon", 120, 590, 520),
                    img("tl_solid", "@already working", 700, 590, 860),
                    ov("chip", "radiocarbon: from the 1st century CE", "@already working", x=780, y=690, size=28),
                    ov("tag", "c. 200 BCE: UNESCO's start date", "@Radiocarbon+0.6", tag="DISPUTED", x=120, y=690, size=24)]),
    # Map R (region), flat: 19-23 (one map; the titles change in the text column)
    {"type": "map", "focus": [90.5, 6.5, 111.5, 26.5], "labels": False, "neighbours": True,
     "country_hl": {"Vietnam": OTHER, "Cambodia": ANGKORC, "Thailand": GREY, "Laos": GREY},
     "country_opacity": .22,
     "markers": pyu_dots(at=0, r=9) + [
         mk(OCEO, "Óc Eo · a port of Funan", OTHER, dx=-1, at="@trading port"),
         mk(ANGKOR, "Angkor", ANGKORC, dx=-1, at="@And Angkor")],
     "overlays": [ov("text", "Not *alone*", "@#0", x=110, y=200, size=90, out="@#1"),
                  ov("chip", "southern Vietnam · active by the 1st–2nd century CE", "@trading port", x=110, y=330, size=28, out="@#1"),
                  ov("text", "Among the *earliest*", "@#1", x=110, y=200, size=90, out="@#2"),
                  ov("note", "not the only ones", "@not the only", x=110, y=320, size=40, out="@#2"),
                  ov("text", "And *Angkor*?", "@#2", x=110, y=200, size=90, out="@#4"),
                  ov("chip", "802 CE · conventional start of the Khmer empire", "@eight hundred and two", x=110, y=330, size=30, out="@#3+1.2"),
                  ov("text", "802", "@Keep that year", x=110, y=380, size=150, color=PYU, out="@#3+1.4"),
                  ov("text", "What were they *like*?", "@#4", x=110, y=200, size=84)],
     "lines": [L("19", evidence="ESTABLISHED", source="Manguin · Yamagata (Toyo Bunko): Óc Eo"),
               L("20", evidence="ESTABLISHED", source="Hudson 2018 · Manguin (Funan)"),
               L("21", evidence="ESTABLISHED", source="Higham · Coedès (the 802 convention)"),
               L("22", evidence=None, source=None),
               L("23")]},

    # ------------------------------------------------------------ Chapter 2: Cities Before Their Time (24–39)
    terrain([[95.6, 20.6, 0.36, 10, 0], [95.8, 22.45, 0.8, 40, 0]], [L("24")], cam_t=[0, "@at Halin"],
            kicker="Chapter 2", title="Cities Before Their *Time*", dim=.25, dim_others=False,
            rivers=[{"name": "Irrawaddy", "at": 0, "width": 6, "color": WATER}],
            labels=[tl(HALIN, "Halin", "@at Halin", k=.7), tl((95.55, 22.9), "Mu valley", "@at Halin+0.4", kind="town", k=.8)],
            chapter_label="Cities Before Their Time"),
    reel([art("salt_spring", **ILL)], [L("25", evidence="ATTRIBUTED", source="Hudson 2005")],
         overlays=[ov("chip", "salty hot springs", "@salty hot springs", x=64, y=200, size=32),
                   ov("chip", "salt → wealth? (archaeologists think)", "@salt helped", x=64, y=270, size=32)]),
    reel([own("excavation")],
         [L("26", evidence="ESTABLISHED", source="Pryce et al., Antiquity, 2024")],
         overlays=[ov("text", "*94* new dates", "@ninety-four", x=64, y=160, size=110),
                   ov("chip", "French archaeological mission · 2017–2020", "@French", x=64, y=320, size=30)]),
    story([value("c. 4,000 years", label="of people at Halin", small="from the Stone Age to about 1,000 years ago")],
          [L("27", evidence="ESTABLISHED", source="Pryce et al., Antiquity, 2024")],
          overlays=[img("tl_halin", "@four thousand", 120, 620, 1100)]),
    reel([own("stones_shed", size="auto 66%", pos="50% 10%", zoom=[1.0, 1.02])],      # watermark kept, clear of the subtitles
         [L("28", evidence="ATTRIBUTED", source="Becker, Myanmar Times, 2014")],
         overlays=[ov("chip", "an older tradition of standing stones (archaeologists)", "@older tradition", x=64, y=200, size=28)]),
    terrain([[95.6, 21.2, 0.5, 30, 0], [95.38, 20.0, 0.8, 40, 0]], [L("29", evidence="ESTABLISHED", source="Aung Thaw 1968")],
            cam_t=[0, "@Beikthano"], dim=.25, dim_others=False,
            rivers=[{"name": "Irrawaddy", "at": 0, "width": 6, "color": WATER}],
            labels=[tl(HALIN, "Halin", 0, kind="town", k=.7), tl(BEIKTHANO, "Beikthano", "@Beikthano", k=.7),
                    tl((95.75, 19.75), "“Vishnu City”", "@Vishnu City", kind="town", k=.8)]),
    reel([own("brick_field"), own("brick_rows", at="@oldest")],
         [L("30", evidence="ATTRIBUTED", source="Aung Thaw 1968 · Moore 2004")],
         overlays=[ov("chip", "first systematic dig: 1959 – early 1960s", "@excavated", x=64, y=200, size=30)]),
    reel([art("hall_urns", **ILL)],
         [L("31", evidence="ESTABLISHED", source="Aung Thaw 1968, via Moore 2004")],
         overlays=[ov("text", "c. 1st–4th century *CE*", "@radiocarbon", x=64, y=160, size=72),
                   ov("note", "simplified plan · urns closed", 0.6, x=64, y=280, size=26)]),
    reel([own("monastery_model")] + ([com("kg2", "Plan of a Beikthano monastery", at="@a plan like")] if ok("kg2") else []),
         [L("32", evidence="ESTABLISHED", source="Moore 2004 (‘resemblance … in the form of the monastic building’)")],
         overlays=[img("india_nagarjunakonda", "@south-east India", 1300, 140, 440, frame=True),
                   ov("caption", "Nagarjunakonda, south-east India · Map: RBS", "@south-east India+0.3", x=1300, y=470)]),
    terrain([[95.5, 19.6, 0.5, 30, 0], [95.29, 18.82, 0.86, 42, 0]],
            [L("33", evidence="ESTABLISHED", source="Moore 2004 (areas) · Aung-Thwin 2005")],
            cam_t=[0, "@Sri Ksetra"], dim=.25, dim_others=False,
            rivers=[{"name": "Irrawaddy", "at": 0, "width": 6, "color": WATER}],
            labels=[tl(BEIKTHANO, "Beikthano", 0, kind="town", k=.7), tl(SRIKSETRA, "Sri Ksetra", "@Sri Ksetra", k=.75),
                    tl((95.12, 18.86), "Pyay (modern town)", "@Sri Ksetra+0.6", kind="town", k=.7, color=GREY)],
            overlays=[ov("chip", "the largest of the three", "@largest", x=64, y=600, size=30)]),
    reel([own("heritage_stone", pos="50% 42%", zoom=[1.0, 1.03])],
         [L("34", evidence="ESTABLISHED", source="Htin Aung 1967 · the site's World Heritage marker")],
         overlays=[ov("text", "Śrī Kṣetra = ‘Field of *Glory*’", "@Field of Glory", x=64, y=160, size=66),
                   ov("chip", "Sanskrit, an ancient language of India", "@ancient language", x=64, y=280, size=30)]),
    {"type": "view",
     "title": "An almost *round* city", "size": 72,
     "overlays": [sk("base", 0), sk("p2_walls", 0.2),
                  img("three_shapes", "@almost round", 110, 420, 560),
                  ov("note", "Halin and Beikthano: roughly rectangular · Sri Ksetra: almost round", "@almost round+0.4",
                     x=110, y=660, size=24)]
                 + ([ov("img", "", "@gates curve", src=IMG + "c_rahatha_gate.jpg", x=110, y=200, w=520, h=300),
                     ov("caption", ccap("rahatha_gate", "A curved gate, Sri Ksetra"), "@gates curve", x=110, y=520)]
                    if ok("rahatha_gate") else [img("gate_inturned", "@gates curve", 1250, 520, 260)]),
     "lines": [L("35", evidence="ESTABLISHED", source="UNESCO nomination (shapes) · Moore 2004 (curved gates) · " + SK_SRC)]},
    reel([own("behance_stupa")],
         [L("36", evidence="ESTABLISHED", source="Moore 2004 · Aung-Thwin 2005")],
         overlays=[ov("text", "*Stupa*", "@great stupas", x=64, y=160, size=96),
                   ov("chip", "a solid Buddhist monument built to hold sacred relics", "@solid Buddhist", x=64, y=290, size=28)]),
    reel([own("collage_br", zoom=[1.0, 1.05])],
         [L("37", evidence="ESTIMATE", source="Moore 2004 · Sri Ksetra site records")],
         overlays=[ov("chip", "c. 46 m", "@forty-six metres", x=64, y=200, size=40),
                   ov("chip", "c. 1,500 years (estimate)", "@by most estimates", x=64, y=280, size=36)]),
    reel([art("sk_plan", zoom=[1.0, 1.25], pos="50% 50%"), own("ruins_dry", at="@inside them")],
         [L("38")]),
    story([value("? km²", label="How big was Sri Ksetra?")], [L("39")],
          overlays=[img("tape", 0.3, 1150, 160, 560, out="@measure it"),
                    ov("chip", "Hold that question", "@Hold that", x=120, y=660, size=34)]),

    # ------------------------------------------------------------ Chapter 3: How Did They Live? (40–54)
    chapter(3, "How Did They *Live*?", art("dry_earth", **ILL), [L("40", evidence="ESTABLISHED", source="UNESCO 2014")],
            chapter_label="How Did They Live?",
            overlays=[ov("chip", "the dry zone: little rain", "@rain is scarce", x=64, y=560, size=30)]),
    story([big("Catch the *rain*", size=110)], [L("41", evidence="ESTABLISHED", source="UNESCO 2014 · Stargardt 2012")],
          overlays=[img("icon_tank", "@tanks", 1000, 300, 200), ov("chip", "tanks", "@tanks", x=1040, y=540, size=32),
                    img("icon_canal", "@canals", 1280, 300, 200), ov("chip", "canals", "@canals", x=1315, y=540, size=32),
                    img("icon_moat", "@moats", 1560, 300, 200), ov("chip", "moats", "@moats", x=1600, y=540, size=32)]),
    # Map S: the Sri Ksetra site diagram grows phase by phase (42-44); an original RBS diagram, credited to the research
    {"type": "view",
     "title": "Sri Ksetra *grows*", "size": 72,
     "overlays": [sk("base", 0), ov("note", "a Cambridge reconstruction, simplified", 0.6, x=64, y=190, size=26),
                  img("phase_strip", "@four phases", 64, 250, 900),
                  ov("chip", "Phase 1 · c. 3rd–1st century BCE", "@#1", x=64, y=420, size=32, out="@#2"),
                  sk("p1", "@small settlement"),
                  ov("note", "settlement · iron working · two tanks", "@iron working", x=64, y=480, size=28, out="@#2"),
                  ov("chip", "Phase 2 · c. 1st–5th century CE", "@#2", x=64, y=420, size=32, out="@later, fields"),
                  sk("p2", "@walls and moats"),
                  ov("note", "walls · moats · gateways · palace · a huge east tank", "@walls and moats", x=64, y=480, size=26,
                     out="@later, fields"),
                  ov("chip", "Phase 3 · c. 6th–8th century CE", "@later, fields", x=64, y=420, size=32),
                  sk("p3", "@later, fields"),
                  ov("note", "fields inside the walls", "@fields inside", x=64, y=480, size=28),
                  ov("note", "no area shown yet", "@walls and moats+1.5", x=64, y=660, size=24)],
     "lines": [L("42", evidence="ATTRIBUTED", source=SK_SRC),
               L("43", evidence="ATTRIBUTED", source=SK_SRC),
               L("44", evidence="ATTRIBUTED", source=SK_SRC)]},
    (reel([com("pond", "A pond at Sri Ksetra, 10 Aug 2016", size="auto 100%", pos="40% 50%")],
          [L("45", evidence="ESTABLISHED", source="UNESCO, Pyu Ancient Cities, 2014")],
          overlays=[ov("chip", "UNESCO, 2014: some ancient canals and tanks still used for farming", "@still in use", x=64, y=200, size=30)])
     if ok("pond") else
     {"type": "view",
      "overlays": [sk("plan", 0), sk("water", "@canals and tanks"),
                   ov("chip", "UNESCO, 2014: some ancient canals and tanks still used for farming", "@still in use", x=64, y=200, size=30),
                   ov("note", "diagram: RBS", 0.6, x=64, y=660, size=24)],
      "lines": [L("45", evidence="ESTABLISHED", source="UNESCO, Pyu Ancient Cities, 2014")]}),
    reel([com("coins", "Pyu silver coins, Beikthano museum, 6 Sep 2019", pos="50% 50%") if ok("coins")
          else art("coin_rising_sun", **ILL)],
         [L("46", evidence="ESTABLISHED", source="UNESCO 2014 · Moore 2004 · Gutman 1978")],
         overlays=[ov("chip", "iron", "@worked iron", x=64, y=200, size=32),
                   ov("chip", "beads of semi-precious stones", "@beads", x=64, y=260, size=32),
                   ov("chip", "silver coins", "@silver coins", x=64, y=320, size=32),
                   ov("ring", "", "@rising sun", x=1180, y=440, r=120)]),
    {"type": "map", "focus": [90.5, 6.5, 111.5, 26.5], "labels": False,
     "country_hl": {"Thailand": OTHER, "Cambodia": OTHER, "Vietnam": OTHER}, "country_opacity": .14,
     "markers": [mk(SRIKSETRA, "Myanmar", "#F3EEE4", at="@Similar coins"),
                 mk(COIN_TH, "Thailand", "#F3EEE4", at="@Similar coins+0.3"),
                 mk(COIN_KH, "Cambodia", "#F3EEE4", dx=-1, at="@Similar coins+0.6"),
                 mk(OCEO, "southern Vietnam", "#F3EEE4", dx=-1, at="@Similar coins+0.9")],
     "kicker": "Rising-sun coins", "heading": "Found across the region",
     "caption": "find areas, approximate · no arrows: who made them first is debated",
     "overlays": [ov("tag", "who made them first", "@still debated", tag="DISPUTED", x=110, y=520, size=28)],
     "lines": [L("47", evidence="DISPUTED", source="Cooler 2002 · Cribb 1981")]},
    reel([art("brick_fingers", **ILL), own("brick_circle", at="@pressed in")],
         [L("48", evidence="ESTABLISHED", source="Moore 2004, pp. 1–3")],
         overlays=[ov("chip", "finger lines, pressed into soft clay", "@fingers", x=64, y=200, size=30)]),
    story([quote("“the immediate and intimate *memory* obtained when the middle fingers are placed in the imprints of a "
                 "finger-marked brick”", "Elizabeth Moore, archaeologist, 2004")],
          [L("49", evidence="ATTRIBUTED", source="Moore 2004, p. 3")], qsize=QUOTE),
    reel([art("white_cloth", **ILL)],
         [L("50", evidence="ATTRIBUTED", source="Fan Chuo, Man Shu, c. 863, trans. G.H. Luce (via Moore 2004)")],
         overlays=[ov("chip", "a Chinese account, in translation", "@Chinese account", x=64, y=200, size=30),
                   ov("note", "Fan Chuo, Man Shu, c. 863 · trans. G.H. Luce", "@Chinese account+0.4", x=64, y=260, size=24)]),
    reel([com("urn_suriya", "Royal stone urn (closed), Sri Ksetra") if ok("urn_suriya") else art("urn_closed", **ILL)],
         [L("51", evidence="ESTABLISHED", source="Stargardt 1990 · Moore 2004")],
         overlays=[ov("chip", "pottery urns", "@urns of pottery", x=64, y=200, size=32),
                   ov("chip", "stone urns, for royalty", "@for royalty", x=64, y=270, size=32)]),
    story([value("464", label="urns in one excavated cemetery at Sri Ksetra", calm=True)],
          [L("52", evidence="ESTABLISHED", source="State Party report to UNESCO (cemetery HMA 53)")],
          overlays=[img("urn_grid", 0.4, 1200, 210, 560, label="illustration", label_at=(0, -56))]),
    reel([com("urn_hari", "Royal stone urn (closed), Sri Ksetra", size="auto 100%") if ok("urn_hari") else art("urn_closed", **ILL)],
         [L("53", evidence="ESTABLISHED", source="Blagden 1917 · Moore 2012")],
         overlays=[ov("chip", "four royal stone urns · found 1911", "@found in", x=64, y=200, size=30),
                   ov("chip", "names such as Hari Vikrama", "@Hari Vikrama", x=64, y=270, size=30)]),
    story([big("Water · Iron · Trade · *Faith*", size=96)], [L("54")],
          overlays=[img("icon_water", "@Water", 120, 590, 150, out="@last of these"),
                    img("icon_iron", "@iron", 360, 590, 150, out="@last of these"),
                    img("icon_trade", "@trade", 600, 590, 150, out="@last of these"),
                    img("icon_faith", "@faith", 840, 590, 150),
                    ov("note", "outlived the cities", "@outlive", x=1020, y=640, size=32)]),

    # ------------------------------------------------------------ Chapter 4: Religion and Civilization (55–68)
    chapter(4, "Religion and *Civilization*", own("collage_tl", zoom=[1.0, 1.05]),
            [L("55", evidence="ESTABLISHED", source="Moore 2004 · Stargardt et al., Antiquity, 2015")],
            chapter_label="Religion and Civilization",
            overlays=[ov("chip", "Buddhism: by c. 4th century CE", "@fourth century", x=64, y=560, size=32)]),
    story([value("before the 5th century CE", vsize=110, label="evidence of Indian religions at Sri Ksetra",
                 small="Cambridge excavations")],
          [L("56", evidence="ATTRIBUTED", source="Stargardt et al., Antiquity, 2015")]),
    story([quote("“first permanent *foothold* in Southeast Asia”", "UNESCO, World Heritage criterion (ii), 2014")],
          [L("57", evidence="ATTRIBUTED", source="UNESCO, Pyu Ancient Cities, 2014")], qsize=90),
    (reel([com("vishnu", "Vishnu and Lakshmi, sandstone, Sri Ksetra", size="auto 70%")],
          [L("58", evidence="ESTABLISHED", source="Aung-Thwin 2005 · site literature")],
          overlays=[ov("text", "Hindu gods *too*", "@Hindu gods", x=64, y=160, size=80)])
     if ok("vishnu") else
     story([big("Hindu gods *too*", small="sculptures of Vishnu found at Sri Ksetra", size=110)],
           [L("58", evidence="ESTABLISHED", source="Aung-Thwin 2005 · site literature")])),
    {"type": "view",
     "title": "A relic chamber", "size": 64,
     "overlays": [sk("plan", 0), sk("khinba", "@relic chamber"),
                  ov("text", "1926–27", "@nineteen twenty-six", x=64, y=260, size=120, color=PYU),
                  ov("note", "the Khin Ba mound · diagram: RBS", "@relic chamber+0.4", x=64, y=420, size=26)]
                 + ([ov("img", "", "@relic chamber+0.6", src=IMG + "c_relief.jpg", x=110, y=460, w=200, h=266),
                     ov("caption", ccap("relief", "Stone relief of a stupa, Khin Ba"), "@relic chamber+0.6", x=330, y=700)]
                    if ok("relief") else []),
     "lines": [L("59", evidence="ESTABLISHED", source="Archaeological Survey of Burma, 1926–27 (via Moore 2004)")]},
    reel([art("reliquary_leaves", **ILL)],
         [L("60", evidence="ESTABLISHED", source="Archaeological Survey of Burma, 1926–27 · Stargardt 1995")],
         overlays=[ov("chip", "a great silver reliquary", "@silver reliquary", x=64, y=200, size=30),
                   ov("chip", "a book of gold leaves · Pali texts", "@gold leaves", x=64, y=270, size=30),
                   ov("note", "simplified drawing, not a record of the objects", 0.6, x=64, y=660, size=22)]),
    story([big("*Pali*", small="the ancient Indian language of the Theravada scriptures, still used in Myanmar", size=140)],
          [L("61", evidence="ESTABLISHED", source="Moore 2004 · Galloway 2010")],
          overlays=[ov("chip", "Theravada = the main form of Buddhism in Myanmar", "@Theravada", x=120, y=660, size=30)]),
    {"type": "versus", "vs": False, "topic": "How old are the *gold leaves*?", "at": [0.3, "@others, later"],
     "card_h": 330, "head_colors": [GREY, GREY],
     "left": {"head": "Some scholars", "text": "*5th–6th* century", "text_size": 56, "foot": "Cambridge symposium, 1995"},
     "right": {"head": "Others", "text": "*later*", "text_size": 56, "foot": "later palaeographic readings"},
     "dim_at": "@Either way", "question": {"text": "Either way: among the oldest surviving *Pali* texts", "at": "@Either way", "halo": True},
     "lines": [L("62", evidence="DISPUTED", source="Stargardt 1995 · others (see description)")]},
    (reel([com("goldplates", "Gold plates with Pali Buddhist verses, Maunggun near Sri Ksetra, 5th–6th century. British Library, Or.5340",
               size="auto 60%")],
          [L("63", evidence="ESTABLISHED", source="British Library, Or.5340/A–B")],
          overlays=[ov("text", "Now in *London*", "@British Library", x=64, y=160, size=80)])
     if ok("goldplates") else
     story([big("Now in *London*", small="gold plates with Pali verses, from Maunggun near Sri Ksetra, 5th–6th century · "
                                         "British Library, Or.5340", size=110)],
           [L("63", evidence="ESTABLISHED", source="British Library, Or.5340/A–B")])),
    story([quote("“Within the city there is absolutely no taking of *life*.”", "Fan Chuo, Man Shu, c. 863 · trans. G.H. Luce")],
          [L("64", evidence="ATTRIBUTED", source="Fan Chuo, Man Shu, c. 863, trans. Luce (via Moore 2004)")], qsize=80),
    {"type": "view",
     "overlays": [sk("plan", 0), ov("tag", "one outsider's picture, in translation", "@one outsider", tag="OPINION", x=64, y=200, size=28),
                  sk("walls_glow", "@thick walls"),
                  ov("text", "Walls *2–5 m* thick", "@thick walls", x=64, y=300, size=80),
                  ov("note", "Pyu walls in general · diagram: RBS", "@thick walls+0.5", x=64, y=420, size=24)],
     "lines": [L("65", evidence="ESTABLISHED", source="Moore 2004, p. 3")]},
    reel([own("small_stupa"), own("collage_tl", at="@solid stupas")],
         [L("66", evidence="ATTRIBUTED", source="Aung-Thwin 2005")],
         overlays=[img("bagan_temple", "@temples of Bagan", 1380, 200, 340, label="illustration", label_at=(0, -56)),
                   ov("note", "a Bagan-style temple, drawn", "@temples of Bagan+0.3", x=1380, y=560, size=22),
                   ov("chip", "forerunners? (historians)", "@forerunners", x=64, y=200, size=32)]),
    {"type": "map", "focus": [92.8, 17.6, 98.6, 23.6], "labels": False, "rivers": ["Irrawaddy"], "river_color": WATER,
     "markers": pyu_dots(at=0, names=True) + [mk(BAGAN, "Bagan", BAGANC, dx=-1, at="@Bagan is")],
     "kicker": "From the 11th century", "heading": "Bagan",
     "caption": "the kingdom famous today for its thousands of temples",
     "lines": [L("67", evidence="ESTABLISHED", source="Aung-Thwin 2005 · Map: RBS")]},
    {"type": "view",
     "title": "How *big*?", "size": 96,
     "overlays": [sk("base", 0), sk("p3", 0), sk("p4", "@water, wealth"),
                  ov("chip", "latest phase · c. 9th century CE", "@water, wealth", x=64, y=300, size=28),
                  img("tape", "@how big", 70, 590, 470),
                  ov("text", "? km²", "@greatest city", x=64, y=380, size=150, color=PYU)],
     "lines": [L("68", pause=1.5, source=SK_SRC)]},

    # ------------------------------------------------------------ Chapter 5: Connections Beyond Myanmar (69–88)
    # 69-72: THE REVEAL on one board: the circuit is measured, Bagan's walled city at the same scale, x10, then the claim
    {"type": "view", "bg": {"src": ART + "compare_base.svg", "kb": "none", "dim": 0.15},
     "kicker": "Chapter 5", "title": "Connections Beyond *Myanmar*", "size": 72,
     "overlays": [sk("circuit", 0.3, out="@#3"), sk("tape", "@measuring", out="@#3"),
                  ov("text", "c. *15–19* km²", "@fifteen", x=64, y=240, size=110, out="@#3"),
                  ov("note", "depending on the survey", "@depending", x=64, y=380, size=30, out="@#3"),
                  img("bagan_square", "@walled city of Bagan", 120, 440, round(0.2 * SK["w"]), out="@ten times"),
                  ov("note", "the walled city of Bagan · same scale", "@walled city of Bagan", x=270, y=470, size=26, out="@ten times"),
                  *[dict(o, out="@#3") for o in bagan_squares("@ten times")],
                  ov("text", "× 10+", "@ten times+1.8", x=840, y=500, size=100, color=PYU, out="@#3"),
                  ov("note", "Bagan's walled city drawn as a square of the same area (≈ 1.2 km²)", "@ten times+2", x=64, y=725, size=20,
                     out="@#3"),
                  ov("black", "", "@#3", fade=.6),
                  ov("text", "The largest city *before Angkor*?", "@#3+0.3", x=120, y=300, size=84),
                  ov("text", "according to the Cambridge archaeologist who led the excavations", "@according to+0.4",
                     x=120, y=430, size=52),
                  ov("note", "J. Stargardt et al., University of Cambridge · Antiquity, 2015", "@according to+1.0",
                     x=120, y=620, size=28)],
     "lines": [L("69", source=SK_SRC),
               L("70", evidence="ESTIMATE", source="Aung Myint 1998 (via Moore 2004) · Cambridge survey (Antiquity, 2015)"),
               L("71", evidence="ESTABLISHED", source="Moore 2004 (Bagan: 104 ha) · Aung-Thwin 2005 (140 ha)"),
               L("72", evidence="ATTRIBUTED", source="J. Stargardt et al., University of Cambridge (Antiquity, 2015)", pause=2.0, bell="end")],
     "chapter_label": "Connections Beyond Myanmar"},
    {"type": "bars", "title": "Far *smaller*", "kicker": "Walled areas of Pyu cities measured so far", "unit": "ha",
     "bars": [{"label": "Sri Ksetra (lowest figure)", "value": 1477, "display": "1,477–1,857 ha", "color": PYU, "at": 0.3},
              {"label": "Halin (highest figure)", "value": 664, "display": "208–664 ha · figures differ", "color": PYU, "at": "@other Pyu"},
              {"label": "Beikthano", "value": 292, "display": "c. 292 ha", "color": PYU, "at": "@other Pyu+0.3"},
              {"label": "Maingmaw", "value": 222, "display": "c. 222 ha", "color": PYU, "at": "@other Pyu+0.6"}],
     "overlays": [ov("chip", "No full ranking of the region's early cities exists", "@No one has ranked", x=110, y=640, size=28),
                  ov("note", "Sri Ksetra at its lowest figure, the others at their highest", "@far smaller", x=120, y=712, size=24)],
     "lines": [L("73", evidence="ESTABLISHED", source="Moore 2004, table (after Aung Myint 1998) · Aung-Thwin 2005 · Myanmar Times 2014")]},
    reel([own("collage_br", zoom=[1.0, 1.05], pos="50% 40%"), own("terrace_steps", at="@already stood")],
         [L("74", evidence="ESTABLISHED", source="Hudson 2018 · Higham")],
         overlays=[ov("text", "Long *before*", "@long before", x=64, y=160, size=110)]),
    # Map T (trade and ideas), world: 75-77
    {"type": "world", "focus": [74, 3, 114, 36], "zoom": 1.0, "hex": True,
     "highlight": {"India": INDIA, "China": CHINA, "Sri Lanka": OTHER, "Myanmar": MM},
     "markers": [wm(SRIKSETRA, "", PYU, 0), wm(BEIKTHANO, "", PYU, 0), wm(HALIN, "", PYU, 0),
                 wm(ANDHRA, "Andhra (India)", INDIA, "@where it stood"),
                 wm(SRILANKA, "Sri Lanka", OTHER, "@where it stood+0.4"),
                 wm(DVARAVATI, "Dvāravatī", OTHER, "@where it stood+0.8"),
                 wm(OCEO, "Óc Eo", OTHER, "@where it stood+1.2"),
                 wm(DALI, "Yunnan", CHINA, "@and China")],
     "arcs": [arc(SRIKSETRA, ANDHRA, INDIA, "@where it stood"), arc(SRIKSETRA, SRILANKA, OTHER, "@where it stood+0.4"),
              arc(SRIKSETRA, DVARAVATI, OTHER, "@where it stood+0.8"), arc(SRIKSETRA, OCEO, OTHER, "@where it stood+1.2"),
              arc(MANIPUR, HALIN, "#F3EEE4", "@overland"), arc(HALIN, DALI, "#F3EEE4", "@overland+0.6"),
              arc(ANDHRA, BEIKTHANO, INDIA, "@Buddhism"), arc(ANDHRA, SRIKSETRA, INDIA, "@writing")],
     "overlays": [ov("note", "links shown by finds and shared forms · directions only", "@where it stood+1.6", x=64, y=735, size=24),
                  ov("text", "An overland *route*", "@#1", x=64, y=160, size=72, out="@#2"),
                  ov("text", "From *India*", "@#2", x=64, y=160, size=72),
                  ov("chip", "Buddhism", "@Buddhism", x=64, y=290, size=30),
                  ov("chip", "Sanskrit · Pali", "@Sanskrit", x=64, y=350, size=30),
                  ov("chip", "new ways of writing", "@writing", x=64, y=410, size=30)],
     "lines": [L("75", evidence="OPINION", source="our reading of Aung-Thwin 2005 · Moore 2004"),
               L("76", evidence="ESTABLISHED", source="Aung-Thwin 2005 · Moore 2004"),
               L("77", evidence="ESTABLISHED", source="Aung-Thwin 2005 · Moore 2004 · Galloway 2010")]},
    (reel([com("alphabet", "Museum chart of Pyu letters, Halin", size="auto 100%")],
          [L("78", evidence="ESTABLISHED", source="Blagden 1911 · Aung-Thwin 2005")],
          overlays=[ov("chip", "royal names: Vikrama · Varman", "@Indian-style names", x=64, y=200, size=32)])
     if ok("alphabet") else
     story([big("A script from *India*", small="descended from Brahmi writing", size=110)],
           [L("78", evidence="ESTABLISHED", source="Blagden 1911 · Aung-Thwin 2005")],
           overlays=[ov("chip", "royal names: Vikrama · Varman", "@Indian-style names", x=120, y=660, size=32)])),
    story([dict(quote("“…would rarely confuse a Pyu, Mon or Dvāravatī image with an *Indian* image”",
                      "Charlotte Galloway, art historian, 2010"),
                **({"img": IMG + "c_bronze.jpg"} if ok("bronze") else {}))],
          [L("79", evidence="ATTRIBUTED", source="Galloway 2010, pp. 72–73")], qsize=QUOTE),
    story([big("China knew the *Pyu*", size=110)],
          [L("80", evidence="ESTABLISHED", source="Galloway 2010 (after Sun Laichen 1997) · Coedès 1968")],
          overlays=[ov("chip", "late 4th century: first Chinese mention", "@late fourth", x=120, y=560, size=32),
                    ov("chip", "Xuanzang (c. 648) · Yijing (c. 675+)", "@two famous", x=120, y=620, size=32),
                    ov("note", "they knew Sri Ksetra by name; neither visited", "@by name", x=120, y=690, size=28)]),
    # Map C (802), world: 81, then 85
    {"type": "world", "focus": [86, 8, 118, 40], "zoom": 1.0, "hex": True,
     "highlight": {"China": CHINA, "Myanmar": MM}, "kicker": "Early 802", "title": "To *Chang'an*",
     "markers": [wm(SRIKSETRA, "", PYU, 0), wm(HALIN, "", PYU, 0), wm(BEIKTHANO, "", PYU, 0),
                 wm(CHANGAN, "Chang'an (today Xi'an)", CHINA, "@Chang'an")],
     "overlays": [ov("chip", "the capital of Tang China", "@Tang dynasty", x=64, y=600, size=30),
                  ov("chip", "802", "@eight hundred and two", x=1772, y=176, size=30, color=PYU)],
     "lines": [L("81", evidence="ESTABLISHED", source="New Tang History (1060), via Twitchett & Christie 1959")]},
    {"type": "stick", "theme": "doodle", "title": "*35* musicians", "sky": "paper", "ground": 704, "paper": True, **ILL,
     "items": [{"k": "hill", "x": 1500, "y": 700, "s": 1.2, "at": 0, "z": 0, "c": "#e7dcc5"}]
              + [{"k": "man", "pose": "walk", "x": 260 + (i % 7) * 120 + (i // 7) * 40, "y": 560 + (i // 7) * 36,
                  "to": [520 + (i % 7) * 120 + (i // 7) * 40, 560 + (i // 7) * 36], "dur": 3.0,
                  "at": f"@thirty-five+{(i % 7) * .08 + (i // 7) * .12:.2f}", "c": PYU, "s": .34, "z": 1 + i // 7}
                 for i in range(35)]
              + [{"k": "chip", "text": "led by a royal envoy", "x": 820, "y": 395, "at": "@royal envoy", "c": "#ffffff"},
                 {"k": "chip", "text": "12 songs · Buddhist themes · an Indian language", "x": 820, "y": 395, "at": "@twelve songs",
                  "c": "#ffffff"}],
     "overlays": [img("harp", "@arched harps", 1380, 180, 360),
                  ov("note", "an arched harp (drawing, not a copy of a Pyu instrument)", "@arched harps+0.4", x=1300, y=600, size=22)],
     "lines": [L("82", evidence="ESTABLISHED", source="New Tang History (1060), via Twitchett & Christie 1959"),
               L("83", evidence="ESTABLISHED", source="New Tang History (1060), via Twitchett & Christie 1959"),
               L("84", evidence="ESTABLISHED", source="New Tang History (1060), via Twitchett & Christie 1959")]},
    {"type": "world", "focus": [86, 8, 118, 40], "zoom": 1.0, "hex": True,
     "highlight": {"China": CHINA, "Myanmar": MM},
     "markers": [wm(SRIKSETRA, "Sri Ksetra", PYU, 0), wm(CHANGAN, "Chang'an", CHINA, 0),
                 wm(DALI, "Nanzhao (Yunnan)", GREY, "@through Nanzhao")],
     "arcs": [arc(SRIKSETRA, CHANGAN, "#F3EEE4", "@straight line"),
              arc(SRIKSETRA, DALI, PYU, "@through Nanzhao"), arc(DALI, CHANGAN, PYU, "@through Nanzhao+1.2")],
     "overlays": [ov("text", "*2,000+* km", "@two thousand kilometres", x=64, y=160, size=96),
                  ov("note", "about 2,200 km in a straight line", "@straight line", x=64, y=290, size=30),
                  ov("tag", "Chinese records say: through Nanzhao", "@Chinese records", tag="ATTRIBUTED", x=64, y=360, size=28),
                  ov("note", "route approximate", "@through Nanzhao+1.6", x=64, y=660, size=24)],
     "lines": [L("85", evidence="ESTABLISHED", source="Map: RBS (distance) · Moore 2004 (via Nanzhao)")]},
    {"type": "versus", "vs": False, "topic": "*802*, twice", "at": [0.3, "@conventionally given"], "card_h": 330,
     "head_colors": [CHINA, ANGKORC],
     "left": {"head": "802 · Chang'an", "text": "Pyu musicians at the *Tang* court", "text_size": 46, "foot": "New Tang History"},
     "right": {"head": "802 · Angkor", "text": "conventional start of the *Khmer* empire", "text_size": 46, "foot": "Higham · Coedès"},
     "dim_at": "@not connected", "question": {"text": "A coincidence of *dates*, not a link", "at": "@not connected+0.3", "halo": True},
     "lines": [L("86", evidence="ESTABLISHED", source="Twitchett & Christie 1959 · Higham"),
               L("87", evidence="OPINION", source="our juxtaposition, not a cause")]},
    {"type": "map", "focus": [92.5, 17.6, 103.5, 27.6], "labels": False, "rivers": ["Irrawaddy"], "river_color": WATER,
     "country_hl": {"China": CHINA}, "country_opacity": .12,
     "markers": pyu_dots(at=0) + [mk(DALI, "Nanzhao", GREY, at=0.3, out="@send raiders"),
                                  mk(DALI, "Nanzhao", NANZHAO, at="@send raiders")],
     "kicker": "Thirty years later", "heading": "A kingdom turns",
     "lines": [L("88", evidence="ESTABLISHED", source="Fan Chuo, Man Shu, c. 863, trans. Luce (via Moore 2004)",
                 music_out=True)]},

    # ------------------------------------------------------------ Chapter 6: What Happened to the Pyu? (89–113)
    terrain([[97.5, 22.5, 0.28, 0, 0], [97.5, 22.5, 0.3, 6, 0], [96.6, 22.8, 0.4, 24, 0]],
            [L("89", evidence="ATTRIBUTED", source="Harvey 1925 · Hall 1960 · Coedès 1968 (Chinese records)"),
             L("90", evidence="ESTABLISHED", source="Fan Chuo, Man Shu, c. 863, trans. Luce (via Moore 2004)", music_out=True),
             L("91", evidence="DISPUTED", source="Luce (Halin) · Wheatley (a southern city), via Moore 2004")],
            cam_t=[0, "@#1", "@#2"], kicker="Chapter 6", title="What Happened to the *Pyu*?", dim=.25, dim_others=False,
            countries={"China": CHINA}, countries_at=0, country_opacity=.12,
            rivers=[{"name": "Irrawaddy", "at": 0, "width": 6, "color": WATER}],
            routes=[{"coords": [list(DALI), [98.0, 24.0], list(HALIN)], "color": NANZHAO, "at": "@raids into", "dash": True},
                    {"coords": [list(DALI), [97.5, 22.0], list(BEIKTHANO)], "color": NANZHAO, "at": "@raids into+0.5", "dash": True},
                    {"coords": [[95.9, 22.7], [98.6, 24.2], list(ZHEDONG)], "color": "#F3EEE4", "at": "@carried off"}],
            labels=[tl(DALI, "Nanzhao", 0.4, kind="town", k=.9, color=NANZHAO),
                    tl(HALIN, "Halin ?", "@Perhaps Halin", k=.6), tl(SRIKSETRA, "Sri Ksetra ?", "@still debated", kind="town", k=.7),
                    tl(BEIKTHANO, "Beikthano", 0.4, kind="town", k=.7)],
            overlays=[ov("chip", "750s–760s · raids begin (Chinese records)", "@raids into", x=64, y=600, out="@#1"),
                      ov("chip", "832 · more than 3,000 people taken", "@#1", x=64, y=600, out="@#2"),
                      ov("tag", "which city?", "@still debated", tag="DISPUTED", x=64, y=600)],
            chapter_label="What Happened to the Pyu?"),
    story([value("c. 863", label="a Chinese official: the captives' descendants still in exile in Yunnan")],
          [L("92", evidence="ATTRIBUTED", source="Fan Chuo, Man Shu, c. 863, trans. Luce (via Moore 2004)")]),
    story([quote("“Such is the end of their *people*.”", "Fan Chuo, Man Shu, c. 863 · trans. G.H. Luce")],
          [L("93", evidence="ATTRIBUTED", source="Fan Chuo, Man Shu, c. 863, trans. Luce (via Moore 2004)"),
           L("94", evidence="ESTABLISHED", source="Moore 2004 · Pryce et al. 2024")], qsize=90,
          overlays=[ov("note", "“their people” = the captives and their descendants", "@For those captives", x=120, y=600, size=34),
                    ov("text", "Not the Pyu *world*", "@not for the Pyu", x=120, y=660, size=60)]),
    {"type": "map", "focus": [92.8, 17.6, 98.6, 23.6], "labels": False, "rivers": ["Irrawaddy"], "river_color": WATER,
     "markers": pyu_dots(at=0, names=True) + [mk(BAGAN, "Bagan", BAGANC, dx=-1, at="@living at Bagan")],
     "kicker": "After 832", "heading": "Still lived in",
     "overlays": [ov("chip", "Halin: lived in long after the raid", "@Halin was still", x=110, y=470, size=28),
                  ov("chip", "Sri Ksetra: later buildings and donations", "@Sri Ksetra too", x=110, y=530, size=28),
                  ov("chip", "Bagan: lived in c. 650–830 (radiocarbon)", "@six hundred and fifty", x=110, y=590, size=28)]
                 + ([ov("img", "", "@Halin was still", src=IMG + "c_hanlin.jpg", x=1150, y=120, w=560, h=380),
                     ov("caption", ccap("hanlin", "Halin, 13 Apr 2018"), "@Halin was still", x=1150, y=520)] if ok("hanlin") else []),
     "lines": [L("95", evidence="ESTABLISHED", source="Pryce et al., Antiquity, 2024 · Moore 2004"),
               L("96", evidence="ATTRIBUTED", source="Elizabeth Moore, 2004"),
               L("97", evidence="ESTABLISHED", source="Hudson, Nyein Lwin & Win Maung 2001")]},
    {"type": "versus", "vs": False, "topic": "When did Burmese speakers *arrive*?", "at": [0.3, "@Others argue"], "card_h": 330,
     "head_colors": [GREY, GREY],
     "left": {"head": "Mainstream view", "text": "moved in during the *9th* century", "text_size": 48, "foot": "G.H. Luce and others"},
     "right": {"head": "Alternative view", "text": "may have been there *earlier*", "text_size": 48, "foot": "Michael Aung-Thwin · Htin Aung"},
     "lines": [L("98", evidence="DISPUTED", source="Luce · Aung-Thwin 2005 · Htin Aung 1967")]},
    {"type": "map", "focus": [92.8, 17.6, 98.6, 23.6], "labels": False, "rivers": ["Irrawaddy"], "river_color": WATER,
     "areas": [{"center": [95.2, 21.0], "r_km": 190, "color": BAGANC, "label": "Bagan's kingdom (approx.)", "at": "@built a kingdom"}]
              + [{"center": list(p), "r_km": 24, "color": FIELD, "at": f"@farmland+{i * .25:.2f}"} for i, p in enumerate(PYU3)],
     "markers": pyu_dots(at=0) + [mk(BAGAN, "Bagan", BAGANC, dx=-1, at=0.2)],
     "kicker": "1044", "heading": "Anawrahta",
     "caption": "a kingdom across the Irrawaddy valley · the Pyu cities stay dots",
     "overlays": [ov("chip", "Pyu farmland and irrigation, reused", "@farmland", x=110, y=520, size=28),
                  ov("chip", "Pyu histories and legends, adopted", "@histories", x=110, y=580, size=28),
                  ov("note", "approximate, not a boundary", "@built a kingdom+0.6", x=110, y=660, size=24)],
     "lines": [L("99", evidence="ESTABLISHED", source="Aung-Thwin 2005 · Map: RBS"),
               L("100", evidence="ATTRIBUTED", source="Harvey 1925 · Aung-Thwin 2005")]},
    story([big("*Tircul*", small="= Pyu (probably their own name)", size=150)],
          [L("101", evidence="ESTABLISHED", source="Kyanzittha's palace inscription, c. 1102 (Blagden & Duroiselle 1921, via Moore 2004)")],
          overlays=[ov("chip", "c. 1102 · a Bagan king's inscription names Pyu dancers", "@inscription", x=120, y=600, size=30),
                    ov("note", "the same inscription also mentions Burmese and Mon dancing", "@Tircul+1", x=120, y=670, size=26)]),
    reel([com("myazedi", "Myazedi pillar A, Bagan, 18 Nov 2016", size="auto 100%") if ok("myazedi") else art("pillar", **ILL)],
         [L("102", evidence="ESTABLISHED", source="Coedès · Myazedi inscription (UNESCO Memory of the World, 2015)", bell="@1113")],
         overlays=[ov("text", "1113", "@eleven thirteen", x=64, y=160, size=150, color=PYU),
                   ov("note", "ME 474 = 1112/13", "@eleven thirteen+0.5", x=64, y=330, size=26),
                   ov("chip", "a stone in four languages", "@four languages", x=64, y=400, size=30)]),
    (reel([com("face_burmese", "Myazedi inscription: Burmese face", size="auto 100%"),
           com("face_pali", "Myazedi inscription: Pali face", at="@Pali", size="auto 100%"),
           com("face_mon", "Myazedi inscription: Mon face", at="@Mon and", size="auto 100%"),
           com("face_pyu", "Myazedi inscription: Pyu face", at="@and Pyu", size="auto 100%", zoom=[1.0, 1.08])],
          [L("103", evidence="ESTABLISHED", source="Myazedi inscription, 1113 (Coedès; Blagden)")],
          overlays=[ov("chip", "Mon: another people of the region, with their own language", "@Mon and", x=64, y=200, size=28)])
     if all(ok(k) for k in ("face_burmese", "face_pali", "face_mon", "face_pyu")) else
     reel([art("pillar_faces", **ILL)],
          [L("103", evidence="ESTABLISHED", source="Myazedi inscription, 1113 (Coedès; Blagden)")],
          overlays=[ov("chip", "Burmese", "@Burmese", x=64, y=200, size=32), ov("chip", "Pali", "@Pali", x=64, y=260, size=32),
                    ov("chip", "Mon", "@Mon and", x=64, y=320, size=32), ov("chip", "Pyu", "@and Pyu", x=64, y=380, size=40, color=PYU),
                    ov("note", "Mon: another people of the region, with their own language", "@Mon and+0.4", x=64, y=660, size=24),
                    ov("chip", "in memory of King Kyansittha", "@Kyansittha", x=64, y=460, size=28)])),
    reel([com("rubbing_pyu", "Rubbing of the Pyu face, Myazedi pillar A", size="auto 260%", pos="50% 30%") if ok("rubbing_pyu")
          else art("pillar", **ILL)],
         [L("104", evidence="ESTABLISHED", source="Forchhammer 1886–87 · Blagden 1911 · Miyake 2021")],
         overlays=[ov("text", "*Pyu*", "@last great Pyu", x=64, y=160, size=130),
                   ov("chip", "found in the 1880s", "@eighteen eighties", x=64, y=330, size=30),
                   ov("chip", "the key to reading Pyu", "@the key", x=64, y=390, size=30),
                   ov("chip", "still only partly understood", "@partly understood", x=64, y=450, size=30)]),
    {"type": "map", "focus": [92.8, 17.6, 98.6, 23.6], "labels": False, "rivers": ["Irrawaddy"], "river_color": WATER,
     "areas": [{"center": [95.2, 21.0], "r_km": 190, "color": BAGANC, "at": 0}],
     "markers": [dict(m, out="@merged") for m in pyu_dots(at=0)] + pyu_dots(at="@merged", color=BAGANC)
                + [mk(BAGAN, "Bagan", BAGANC, dx=-1, at=0)],
     "kicker": "By the 13th century", "heading": "Merged, not vanished",
     "caption": "the dots change colour; they do not disappear",
     "lines": [L("105", evidence="ATTRIBUTED", source="Myint-U 2006 · Galloway 2010 (historians)")]},
    story([big("*Lost*?", size=160)], [L("106")],
          overlays=[ov("text", "Not quite.", "@Not quite", x=120, y=620, size=90)]),
    story([value("22 March 638", label="the start of the calendar Myanmar still uses")],
          [L("107", evidence="ESTABLISHED", source="Luce · Than Tun · Frasch 2024")],
          overlays=[img("calendar_page", "@calendar", 1390, 250, 370, label="illustration", label_at=(0, -56)),
                    ov("tag", "scholars credit the Pyu with starting it", "@scholars credit", tag="ATTRIBUTED", x=120, y=690, size=26)]),
    story([value("ME 1388", label="the Myanmar year, by that count", small="until Myanmar New Year, mid-April 2027")],
          [L("108", evidence="ESTABLISHED", source="Myanmar calendar (638 CE epoch)")]),
    reel([own("collage_br", zoom=[1.0, 1.04], pos="50% 40%")],
         [L("109", evidence="OPINION", source="our reading of the evidence in this film", pause=1.0)],
         overlays=[ov("text", "Absorbed", "@absorbed", x=64, y=160, size=88),
                   ov("text", "Renamed", "@renamed", x=64, y=260, size=88),
                   ov("text", "*Almost* forgotten", "@almost forgotten", x=64, y=360, size=88)]),
    {"type": "world", "focus": [-170, -50, 190, 72], "zoom": 1.02, "hex": True,
     "markers": [wm(SRIKSETRA, "the Pyu", PYU, 0.3)],
     "overlays": [ov("text", "“Lost”?", "@lost", x=64, y=160, size=96),
                  ov("note", "they become part of someone else's story", "@someone else's", x=64, y=290, size=34)],
     "lines": [L("110", evidence="OPINION")]},
    story([big("Lost to *whom*?", size=150)], [L("111", evidence="OPINION")]),
    story([big("Which “lost” civilization changed its *name*?", size=90)], [L("112")],
          overlays=[ov("chip", "Tell us in the comments", "@Tell us", x=120, y=660, size=34)]),
    {"type": "endcard", "kicker": "Watch next on Research Based Story", "title": "No Surnames Since *Bagan*",
     "cta": "The kingdom that inherited the Pyu world", "slots": {"video": "No Surnames Since Bagan", "playlist": "Myanmar's Overlooked History"},
     "lines": [L("113")]},
]

# the 802 bookmark rides on every scene from line 23 to line 85 (VISUALS §4, scene 22); scene 81 lights its own gold "802"
_FIRST, _LAST = "23", "85"
_on = False
for _sc in SCENES:
    _keys = [k for k, (en, _s, _m) in LINES.items() if any(ln["en"] == en for ln in _sc["lines"])]
    if _FIRST in _keys:
        _on = True
    if _on and not any(k in _keys for k in ("81",)):     # 81 lights its own gold "802"
        _sc.setdefault("overlays", []).append(dict(BOOKMARK))
    if _LAST in _keys:
        _on = False


# ================================================================ THE THREE SHORTS (9:16), VISUALS §10.2
def ending(text, small, key):
    return story([big(text, small=small, size=84)], [N(key, pause=0.3)])


SHORT1 = [   # "The Orchestra That Crossed Asia" (any time)
    {"type": "world", "focus": [86, 8, 118, 40], "zoom": 1.0, "hex": True, "highlight": {"China": CHINA, "Myanmar": MM},
     "arcs": [arc(SRIKSETRA, CHANGAN, PYU, 0.2)],
     "markers": [wm(SRIKSETRA, "", PYU, 0), wm(CHANGAN, "", CHINA, 0.9)],
     "overlays": [ov("text", "*35* musicians · 802", 0, pos="title", size=100)],
     "lines": [N("S1-1")]},
    terrain([[100.0, 16.0, 0.12, 0, 0], [95.6, 20.6, 0.34, 20, 0]], [N("S1-2", evidence="ESTABLISHED", source="UNESCO 2014 · Map: RBS")],
            cam_t=[0, "@Myanmar"], dim=.25, dim_others=False, countries={"India": INDIA, "China": CHINA}, countries_at="@India",
            country_opacity=.16, label_scale=1.5,
            labels=[tl((96.0, 22.0), "Myanmar", "@Myanmar", k=.7), tl((91.6, 24.4), "India", "@India", kind="town", k=1.0),
                    tl((100.6, 25.4), "China", "@China", kind="town", k=1.0), tl(SRIKSETRA, "a Pyu city", "@Pyu city", kind="town", k=.8)],
            overlays=[ov("chip", "Southeast Asia", "@Southeast Asia", y=250, size=40)]),
    {"type": "world", "focus": [86, 8, 118, 40], "zoom": 1.0, "hex": True, "highlight": {"China": CHINA, "Myanmar": MM},
     "arcs": [arc(SRIKSETRA, CHANGAN, "#F3EEE4", "@straight line")],
     "markers": [wm(SRIKSETRA, "", PYU, 0), wm(CHANGAN, "Chang'an", CHINA, "@Chang'an")],
     "overlays": [ov("chip", "the capital of Tang China", "@Tang dynasty", y=250, size=36),
                  ov("text", "*2,000+* km", "@two thousand", y=1060, x=300, size=96),
                  ov("note", "in a straight line", "@straight line", y=1170, x=380, size=30)],
     "lines": [N("S1-3", evidence="ESTABLISHED", source="Twitchett & Christie 1959 · Map: RBS")]},
    {"type": "world", "focus": [86, 8, 118, 40], "zoom": 1.0, "hex": True, "highlight": {"China": CHINA, "Myanmar": MM},
     "arcs": [arc(SRIKSETRA, DALI, PYU, "@through Nanzhao"), arc(DALI, CHANGAN, PYU, "@through Nanzhao+1")],
     "markers": [wm(SRIKSETRA, "", PYU, 0), wm(CHANGAN, "Chang'an", CHINA, 0), wm(DALI, "Nanzhao", GREY, "@through Nanzhao")],
     "overlays": [ov("tag", "Chinese records say", "@Chinese records", tag="ATTRIBUTED", x=300, y=250, size=30),
                  ov("note", "route approximate", "@south-west", y=1170, x=380, size=28)],
     "lines": [N("S1-4", evidence="ATTRIBUTED", source="Moore 2004")]},
    {"type": "stick", "theme": "doodle", "title": "*12* songs", "sky": "paper", "paper": True, **ILL,
     "items": [{"k": "man", "pose": "stand", "x": 180 + (i % 6) * 145, "y": 1110 - (i // 6) * 60, "at": 0.15 + i * .05, "c": PYU,
                "s": .42, "z": 1 + i // 6} for i in range(18)]
              + [{"k": "chip", "text": "Buddhist themes · an Indian language", "x": 540, "y": 760, "at": "@Buddhist", "c": "#ffffff"}],
     "lines": [N("S1-5", evidence="ESTABLISHED", source="New Tang History (1060), via Twitchett & Christie 1959")]},
    reel([art("harp", size="60% auto", pos="50% 42%", **ILL)], [N("S1-6", evidence="ESTABLISHED", source="New Tang History, via Twitchett & Christie 1959")],
         overlays=[ov("chip", "arched harps", "@arched harps", y=250, size=40),
                   ov("chip", "a drawing, not a copy of a Pyu instrument", 0.6, y=335, size=28)]),
    reel([own("behance_stupa", v=True), art("bronzes", at="@five small", **ILL)],
         [N("S1-7", evidence="ESTABLISHED", source="Moore 2004, p. 8")],
         overlays=[ov("chip", "5 small bronze figures", "@five small", y=250, size=40),
                   ov("chip", "silhouettes, not the actual figures", "@five small+0.4", y=335, size=28)]),
    story([big("Pyu *or* Mon performers?", small="one scholar's idea (G.H. Luce) · not proven", size=96)],
          [N("S1-8", evidence="OPINION", source="Luce 1960, via Moore 2004")]),
    {"type": "versus", "vs": False, "topic": "*802*, twice", "at": [0.2, "@also the year"], "card_h": 420, "head_colors": [CHINA, ANGKORC],
     "left": {"head": "802 · Chang'an", "text": "Pyu musicians at the *Tang* court", "text_size": 50},
     "right": {"head": "802 · Angkor", "text": "conventional start of the *Khmer* empire", "text_size": 50},
     "lines": [N("S1-9", evidence="ESTABLISHED", source="Higham · Coedès")]},
    story([big("A coincidence of *dates*", small="not a link", size=96)], [N("S1-10", evidence="OPINION")]),
    ending("A song *1,200* years old", "What would you want to hear? · Full story on RBS", "S1-11"),
]

SHORT2 = [   # "The Stone That Speaks Four Languages" (any time)
    reel([com("myazedi", "Myazedi pillar A, Bagan", size="auto 100%") if ok("myazedi") else art("pillar", **ILL)], [N("S2-1")],
         overlays=[ov("text", "1 stone · *4* languages", 0, pos="title", size=100)]),
    terrain([[100.0, 16.0, 0.12, 0, 0], [94.86, 21.17, 0.62, 30, 0]], [N("S2-2", evidence="ESTABLISHED", source="Map: RBS")],
            cam_t=[0, "@Bagan"], dim=.25, dim_others=False, label_scale=1.5,
            rivers=[{"name": "Irrawaddy", "at": 0, "width": 6, "color": WATER}],
            labels=[tl(BAGAN, "Bagan", "@Bagan", k=.7), tl((96.2, 22.4), "Myanmar", "@in Myanmar", kind="town", k=1.0)],
            overlays=[ov("chip", "Southeast Asia", "@Southeast Asia", y=250, size=40),
                      ov("chip", "famous for its thousands of temples", "@thousands", y=320, size=34)]),
    reel([art("pillar_faces", **ILL)], [N("S2-3", evidence="ESTABLISHED", source="Myazedi inscription, 1113")],
         overlays=[ov("text", "1113", "@eleven thirteen", y=250, x=380, size=130, color=PYU),
                   ov("chip", "Burmese", "@Burmese", x=120, y=1060, size=34), ov("chip", "Pali", "@Pali", x=360, y=1060, size=34),
                   ov("chip", "Mon", "@Mon and", x=540, y=1060, size=34), ov("chip", "Pyu", "@and Pyu", x=720, y=1060, size=40, color=PYU)]),
    reel([art("pillar", **ILL)], [N("S2-4", evidence="ESTABLISHED", source="Myazedi inscription, 1113")],
         overlays=[ov("chip", "in memory of King Kyansittha", "@in memory", y=250, size=38)]),
    reel([art("pillar_faces", **ILL)], [N("S2-5", evidence="ESTABLISHED", source="Forchhammer 1886–87 · Blagden 1911")],
         overlays=[ov("chip", "found in the 1880s", "@eighteen eighties", y=250, size=38),
                   ov("chip", "Burmese ✓", "@its Burmese", x=120, y=1060, size=34), ov("chip", "Pali ✓", "@its Pali", x=400, y=1060, size=34),
                   ov("chip", "Pyu ?", "@a mystery", x=650, y=1060, size=40, color=PYU)]),
    {"type": "map", "focus": [92.8, 17.6, 98.6, 23.6], "labels": False, "rivers": ["Irrawaddy"], "river_color": WATER,
     "markers": pyu_dots(at=0.3, names=True),
     "routes": [rt(HALIN, BEIKTHANO, FIELD, bend=.05, at="@network", dash=True, arrow=False, travel=False),
                rt(BEIKTHANO, SRIKSETRA, FIELD, bend=.05, at="@network+0.4", dash=True, arrow=False, travel=False)],
     "heading": "A network of city-states",
     "lines": [N("S2-6", evidence="ESTABLISHED", source="Hudson 2018 · UNESCO 2014")]},
    story([big("A translation *key*", small="from 1911: C.O. Blagden starts reading Pyu", size=100)],
          [N("S2-7", evidence="ESTABLISHED", source="Blagden 1911")]),
    story([big("tå · hni · *ho*", small="1 · 2 · 3, as reconstructed by G.H. Luce", size=120)],
          [N("S2-8", evidence="ATTRIBUTED", source="Luce 1985 (via Miyake)")]),
    story([big("Still only *partly* understood", size=96)], [N("S2-9", evidence="ESTABLISHED", source="Miyake 2021")]),
    story([value("2015", label="UNESCO Memory of the World Register")], [N("S2-10", evidence="ESTABLISHED", source="UNESCO, 2015")]),
    ending("Which language would *you* save?", "Full story on RBS", "S2-11"),
]

SHORT3 = [   # "The City Before Angkor" (post after the documentary: it gives away the reveal)
    reel([own("collage_br", v=True, zoom=[1.0, 1.04])], [N("S3-1")],
         overlays=[ov("text", "Before *Angkor*?", 0, pos="title", size=120)]),
    {"type": "map", "focus": [90.5, 6.5, 111.5, 26.5], "labels": False, "country_hl": {"Cambodia": ANGKORC}, "country_opacity": .2,
     "markers": [mk(ANGKOR, "Angkor", ANGKORC, dx=-1, at="@Angkor")],
     "heading": "802 · conventional start",
     "lines": [N("S3-2", evidence="ESTABLISHED", source="Higham · Coedès")]},
    {"type": "map", "focus": [90.5, 6.5, 111.5, 26.5], "labels": False, "country_hl": {"Cambodia": ANGKORC}, "country_opacity": .2,
     "markers": [mk(ANGKOR, "Angkor", ANGKORC, dx=-1, at=0)] + pyu_dots(at="@the Pyu"),
     "routes": [rt(HALIN, BEIKTHANO, FIELD, bend=.05, at="@network", dash=True, arrow=False, travel=False),
                rt(BEIKTHANO, SRIKSETRA, FIELD, bend=.05, at="@network+0.4", dash=True, arrow=False, travel=False)],
     "heading": "Centuries earlier",
     "overlays": [ov("chip", "Southeast Asia", "@Southeast Asia", y=395, size=40)],
     "lines": [N("S3-3", evidence="ESTABLISHED", source="Hudson 2018 · UNESCO 2014")]},
    terrain([[95.5, 20.5, 0.4, 10, 0], [95.29, 18.82, 0.86, 40, 0]], [N("S3-4", evidence="ESTABLISHED", source="Moore 2004 · Map: RBS")],
            cam_t=[0, "@Sri Ksetra"], dim=.25, dim_others=False, label_scale=1.5,
            rivers=[{"name": "Irrawaddy", "at": "@Irrawaddy", "width": 6, "color": WATER}],
            labels=[tl(SRIKSETRA, "Sri Ksetra", "@Sri Ksetra", k=.7)]),
    {"type": "view",
     "overlays": [sk("base", 0, SKV), sk("p2_walls", 0.2, SKV), img("gate_inturned", "@gates curve", 690, 1000, 260),
                  ov("text", "Almost *round*", "@almost round", y=250, x=260, size=100)],
     "lines": [N("S3-5", evidence="ESTABLISHED", source="UNESCO nomination · Moore 2004 · " + SK_SRC)]},
    {"type": "view",
     "overlays": [sk("base", 0, SKV), sk("p2_walls", 0, SKV), sk("palace", "@palace", SKV), sk("monuments", "@Buddhist monuments", SKV),
                  sk("tanks", "@water tanks", SKV), sk("canals", "@canals", SKV), sk("fields", "@rice fields", SKV),
                  ov("chip", "palace · monuments · tanks · canals · fields", "@Inside", y=250, size=32)],
     "lines": [N("S3-6", evidence="ATTRIBUTED", source=SK_SRC)]},
    {"type": "view", "bg": {"src": ART + "compare_base.svg", "kb": "none", "dim": 0.15},
     "overlays": [sk("circuit", 0, SKV), sk("tape", "@enclosed", SKV),
                  ov("text", "c. *15–19* km²", "@fifteen", y=250, x=170, size=110),
                  ov("note", "depending on the survey", "@depending", y=400, x=330, size=32)],
     "lines": [N("S3-7", evidence="ESTIMATE", source="Aung Myint 1998 (via Moore 2004) · Cambridge survey 2015")]},
    {"type": "view", "bg": {"src": ART + "compare_base.svg", "kb": "none", "dim": 0.15},
     "overlays": [sk("circuit", 0, SKV_CMP), *bagan_squares("@ten times", v=True),
                  ov("text", "× 10+", "@ten times+1.8", y=250, x=380, size=130, color=PYU),
                  ov("note", "Bagan's walled city as a square of the same area · same scale", "@walled city", y=1150, x=60, size=24)],
     "lines": [N("S3-8", evidence="ESTABLISHED", source="Moore 2004 · Aung-Thwin 2005")]},
    story([big("The largest city *before Angkor*?", small="according to the Cambridge archaeologist who led the excavations", size=96)],
          [N("S3-9", evidence="ATTRIBUTED", source="J. Stargardt et al., University of Cambridge (Antiquity, 2015)", pause=0.8)]),
    {"type": "bars", "title": "Far *smaller*", "kicker": "Walled areas measured so far", "unit": "ha", "rows_top": 480,
     "evidence_pos": "top", "evidence_top": 350,
     "bars": [{"label": "Sri Ksetra (lowest)", "value": 1477, "display": "1,477–1,857 ha", "color": PYU, "at": 0.3},
              {"label": "Halin (highest)", "value": 664, "display": "208–664 ha", "color": PYU, "at": "@other Pyu"},
              {"label": "Beikthano", "value": 292, "display": "c. 292 ha", "color": PYU, "at": "@other Pyu+0.3"}],
     "lines": [N("S3-10", evidence="ESTABLISHED", source="Moore 2004, table · Aung-Thwin 2005")]},
    story([big("Centuries before *802*", small="radiocarbon dates", size=100)], [N("S3-11", evidence="ESTABLISHED", source="Hudson 2018")]),
    ending("Remembered, or *forgotten*?", "Full story on RBS", "S3-12"),
]

SHORTS = [
    {"id": "short-orchestra", "title": "The Orchestra That Crossed Asia", "hook": "*35* musicians · 802", "scenes": SHORT1},
    {"id": "short-four-languages", "title": "The Stone That Speaks Four Languages", "hook": "1 stone · *4* languages", "scenes": SHORT2},
    {"id": "short-before-angkor", "title": "The City Before Angkor", "hook": "Before *Angkor*?", "scenes": SHORT3,
     "after_documentary": True},
]

# ================================================================ STILLS (VISUALS §10): one shared design
def _tcred(k):
    """Still credit: the FACTCHECK §4a caption and the owner's credit line."""
    return f"{OCAP[k]} · {ocredit(k)}"


STILLS = {
    # G8: photo_band True shows a low-resolution photo near its native size (at most 1.2x) in a framed band; False keeps
    # the same type over a full-bleed photo (thumbnails A and B: 1.23x and 1.09x, fine).
    "key_art": {"photo": IMG + "o_behance_stupa.jpg", "photo_band": True, "pos": "50% 45%", "kicker": "Research Based Story",
                "title": "Before *Angkor*…", "line": "The ancient cities history almost forgot", "credit": _tcred("behance_stupa")},
    "thumbnail": {"layout": "key_art", "title": "Before|*Angkor*…", "size": 150, "photo": IMG + "o_behance_stupa.jpg",
                  "photo_band": False, "kicker": None, "line": None,
                  "pos": "50% 45%", "credit": _tcred("behance_stupa"), "variants": [
        {"file": "thumbnail-b.jpg", "photo": IMG + "o_small_stupa.jpg", "pos": "50% 40%", "side": "right", "photo_band": False,
         "title": "Who built|*this*?", "size": 140, "credit": _tcred("small_stupa")},
        {"file": "thumbnail-c.jpg", "photo": IMG + "o_collage_br.jpg", "pos": "0% 50%", "bgsize": "102% auto", "photo_band": True,
         "band_max": 1.05,   # 581 px wide: shown at 1.05x; 102% trims the collage seam on its right edge
         "title": "*Lost*, or|renamed?", "size": 118, "credit": _tcred("collage_br")}]},
    "carousel": {"series": "The Lost Civilization of Myanmar", "slides": [
        {"layout": "cover", "title": "Before *Angkor*…", "line": "The ancient cities history almost forgot."},
        {"layout": "map", "title": "Three cities, one *dry plain*", "size": 76,
         "map": {"focus": [92.8, 17.6, 98.6, 23.6], "labels": False, "rivers": ["Irrawaddy"], "river_color": WATER,
                 "areas": [dict(DRY, center=[95.5, 20.62], r_km=228, label=None)],   # stills: wide enough to hold all three
                 "markers": [mk(p, nm) for p, nm in zip(PYU3, ["Halin", "Beikthano", "Sri Ksetra"])]},   # no "at": full opacity in a still
         "caption": "Halin, Beikthano, Sri Ksetra: between India, China and Thailand. Myanmar's first World Heritage site (2014).",
         "evidence": "ESTABLISHED", "source": "UNESCO 2014 · Map: RBS · borders and rivers: Natural Earth"},
        {"layout": "fact", "photo": ART + "network_card.svg", "fit": True, "photo_h": 760,
         "title": "A network, not an *empire*", "size": 76,
         "body": "Each walled city ruled itself and its farmland. UNESCO speaks of “Pyu Kingdoms”, plural, "
                 "from about 200 BCE to 900 CE.",
         "evidence": "ATTRIBUTED", "source": "UNESCO 2014 · Aung-Thwin 2005 · diagram: RBS (schematic)"},
        {"layout": "fact", "photo": ART + "compare_card.svg", "fit": True, "photo_h": 760,
         "title": "The city *before Angkor*", "size": 76,
         "body": "Sri Ksetra's walls enclosed about 15–19 km², more than ten times the walled city of Bagan. "
                 "Its Cambridge excavator calls it Southeast Asia's largest city before Angkor.",
         "evidence": "ESTIMATE (the ‘largest’ claim: attributed)", "source": SK_SRC + " · Moore 2004"},
        {"layout": "fact", "photo": ART + "reliquary_leaves.svg", "fit": True, "photo_h": 560, "reconstruction": "illustration",
         "title": "Scripture in *gold*", "size": 76,
         "body": "Buddhism by about the 4th century CE, with Hindu gods too. Gold leaves with Pali scripture: among the oldest "
                 "surviving Pali texts. Their date is debated.",
         "evidence": "ESTABLISHED (the date: disputed)", "source": "Moore 2004 · Stargardt 1995"},
        {"layout": "timeline", "title": "From walled cities to *Bagan*", "size": 76, "fs": 30, "top": 250, "events": [
            {"date": "1st c. CE", "text": "walled cities working (radiocarbon)"},
            {"date": "638", "text": "Myanmar's calendar begins (credited to the Pyu)"},
            {"date": "802", "text": "*Pyu musicians in Chang'an* · the year Angkor conventionally begins"},
            {"date": "832", "text": "Nanzhao raid"},
            {"date": "1113", "text": "the last great Pyu text"}],
         "evidence": "ESTABLISHED (638: credited to the Pyu)", "source": "Hudson 2018 · Twitchett & Christie 1959 · Frasch 2024"},
        {"layout": "sources", "items": [
            "UNESCO, *Pyu Ancient Cities* (2014)", "J. Stargardt et al., *Antiquity* (2015)", "B. Hudson, in *Bagan and the World* (2018)",
            "T.O. Pryce et al., *Antiquity* (2024)", "E. Moore, *Early Landscapes of Myanmar* (2007)", "C. Galloway (2010)",
            "Fan Chuo, *Man Shu*, trans. G.H. Luce", "D. Twitchett & A. Christie (1959)", "T. Frasch (2024)"],
         "note": "Map credit: phases after Stargardt & Amable, University of Cambridge · diagram: RBS", "fs": 30},
        {"layout": "end", "photo": IMG + "o_heritage_stone.jpg", "pos": "50% 46%", "photo_h": 380, "title": "Lost, or *renamed*?", "size": 64,
         "question": "The Pyu did not vanish. They became part of Bagan's story, and were almost forgotten. "
                     "Which other “lost” civilization changed its name?",
         "actions": ["Save", "Share", "Full documentary on Research Based Story"], "icons": ["save", "share", "watch"],
         "evidence": "OPINION", "credit": _tcred("heritage_stone")}]},
}

SIMPLIFIED = [   # what production built against VISUALS §11, and what it simplified
    "G1 built: theme 'pyu' (scenes.py), plus a soft edge fade on the flat map panel.",
    "G2 built as layered SVG files (art/sk_*.svg) shown as img overlays on a view scene; the layers fade in (no "
    "draw-on of the wall line); the straight P4 east wall ('our reading') is not drawn.",
    "G3 owner crops: contained with a blurred fill (reel 'fit' + 'size'); no slow lateral pan inside the frame.",
    "G4 skipped (caller's decision): every scene that wants a Commons file uses its fallback; nothing downloaded.",
    "G5 the 802 bookmark is a plain chip under the logo; it does not fly from the '802' scene into the corner.",
    "G6 scene 1: the hook is on screen from frame 0 (cut_in); no lateral pan.",
    "G7 built: 'cut_in' opens scene 1 and each Short on a cut, words and voice at once.",
    "G8 built: 'photo_band' (opt-in, with band_max and bgsize) for thumbnail C, the carousel cover and the end slide.",
    "G9 the 35 musicians walk in rows; no instruments in their hands (the harp is a drawing beside them).",
    "G11 built: an 'orchestral' music bed (drone, harp motif, timpani before chapter swells, bells on two lines); no "
    "wind, paper or trowel effects.",
]
