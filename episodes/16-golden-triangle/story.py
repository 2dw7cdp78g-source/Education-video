"""Episode 16, THE GOLDEN TRIANGLE: the documentary's scenes (16:9), built from VISUALS.md (Creative Director, 27 Dec 2026).

Narration, spoken forms and Burmese phrases come from lines.py (generated from the fact-checked SCRIPT-DRAFT.md,
commit 5a7cc88); nothing here changes a spoken word. This file only decides what is on screen, when, and with which
evidence tag.

Timing: "@phrase" in any "at"/"out" key is a cue the build resolves to seconds from the scene start (the phrase's
position in the spoken line); "@#k" is the start of the scene's k-th line, counted from 0 (pipeline/build.py, resolve_cues).

Episode settings (make_episode.py, Production): theme "triangle" (VISUALS G1; "jade" until it exists), evidence_style
"rail", author_intro False, standard_outro False, the Burmese subtitle settings of episode 15.

Simplified against VISUALS (pipeline gaps not built yet) are listed in SIMPLIFIED below.
"""
import json
from pathlib import Path

from lines import LINES

HERE = Path(__file__).resolve().parent
IMG = str(HERE / "images") + "/"
ART = str(HERE / "art") + "/"
MAP = str((HERE.parent / "14-135-races" / "map").resolve())   # the z8 relief built for episode 14 (89.5–103°E, 8.6–29.2°N)

# places (lon, lat), VISUALS §5.1 (approximate; Fact-checking confirms before the render)
TRIPOINT, CHIANGSAEN, TACHILEIK = (100.083, 20.354), (100.08, 20.27), (99.88, 20.45)
KENGTUNG, MONGHSAT, MONGLA = (99.61, 21.29), (99.26, 20.53), (100.09, 21.68)
PANGHSANG, LAUKKAI, NDAK = (99.19, 22.17), (98.75, 23.69), (98.4, 25.9)
LASHIO, TAUNGGYI, GENGMA = (97.75, 22.94), (97.04, 20.78), (99.40, 23.54)
BANGKOK, PATNA, CANTON, HONGKONG = (100.50, 13.75), (85.14, 25.59), (113.26, 23.13), (114.17, 22.30)
TAIPEI, WASHINGTON, BEIJING = (121.56, 25.03), (-77.04, 38.90), (116.40, 39.90)
LONDON, PARIS, HPAKANT = (-0.13, 51.51), (2.35, 48.86), (96.31, 25.61)
YUNNAN_IN = (100.3, 22.6)    # where the 1950 route starts, inside Yunnan (schematic)

# colours, VISUALS §2.2 (hex works in flat maps, terrain, bars and overlays; world arcs and markers take only
# gold / red / teal / blue / white until G4)
OPIUM, METH, KMT, US = "#E8875B", "#C9D3DD", "#5B8DEF", "#F3EFE6"
STATE, ARMED, RIVER, JADE, GREY = "#8E9AAF", "#B3A369", "#8FD8FF", "#34C38F", "#8C98A4"
MM, TH, LA, CN = "#3FB8AF", "#E58FB0", "#A991F2", "#7D8796"
SHAN_DARK = "#2b4f4c"

# Fallback credits until images/credits.json exists (VISUALS §7). Production downloads the files as images/c_<key>.jpg.
CREDITS = {
    "pano": "Douglas Perkins / CC BY 4.0",
    "ciamap": "US CIA, 1989 · Library of Congress (public domain)",
    "siammap": "Encyclopaedia Britannica map, 1890s (public domain)",
    "patna": "lithograph after W.S. Sherwill · Wellcome Collection (public domain)",
    "scott": "J.G. Scott (public domain)",
    "bridge85": "Spielvogel / CC BY-SA 3.0",
    "sez": "Slleong / CC0",
    "signs": "Slleong / CC0",
    "kapok": "Millethills / CC0",
    "cap": "CIA (public domain)",
    "buddha": "Doug youvan / public domain",
    "weights": "Chainwit. / CC BY 4.0",
    "green": "US Government (public domain)",
}
# owner's wording, used in place of credits.json
WORDING = {"patna": "Lithograph after W.S. Sherwill · Wellcome Collection / public domain"}
ARCHIVE = {"ciamap", "siammap", "patna", "scott", "cap", "green"}   # not photos: no "Photo:" prefix

_C = json.loads((HERE / "images" / "credits.json").read_text()) if (HERE / "images" / "credits.json").exists() else {}


def cr(k):
    """On-screen credit: 'Photo: Author / Licence (Wikimedia Commons)'."""
    c = WORDING.get(k) or _C.get(f"c_{k}", {}).get("short") or CREDITS.get(k, "")
    if not c:
        return ""
    return c if k in ARCHIVE else f"Photo: {c} (Wikimedia Commons)"


def CAP(k, text):
    """Caption chip: place · date · credit."""
    c = cr(k)
    return f"{text} · {c}" if c else text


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
    if len(beats) > 1 and len(lines) > 1:
        d["reveal"] = True     # without it the last beat shows from the start (build.reveal_states)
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
    d = {"type": "terrain", "map": MAP, "cam": cam, "lines": lines, "tilt_safe_out": True}
    d.update(kw)
    return d


def tl(lon_lat, text, at, kind="big", **kw):
    d = {"lon": lon_lat[0], "lat": lon_lat[1], "text": text, "at": at, "kind": kind}
    d.update(kw)
    return d


def mk(p, name, color="white", **kw):
    """Flat-map marker."""
    d = {"lon": p[0], "lat": p[1], "name": name, "color": color}
    d.update(kw)
    return d


def rt(a, b, color, **kw):
    """Flat-map route (animated dashes with a travelling dot)."""
    d = {"from": list(a), "to": list(b), "color": color}
    d.update(kw)
    return d


def BOARD_ROWS(r1="@documented", r2="@hard question", r3=None):
    """The evidence board of scenes 41-42 and 46 (G5). A row without a time stays an empty '?' slot."""
    rows = [{"tag": "DOCUMENTED", "text": "Some US allies traded opium · the CIA armed and supplied the KMT and an army in Laos", "at": r1},
            {"tag": "DISPUTED", "text": "Did Americans knowingly help to move it?", "at": r2},
            {"tag": "NO RELIABLE EVIDENCE", "text": "that the CIA ran the drug trade", "at": r3 if r3 is not None else 9999}]
    return rows


QUOTE = 70   # testimony quotes: Fredoka, smaller than the Caveat default
ILL = {"reconstruction": "illustration"}

# The three banks in the panorama (scene 2): pixel positions Production reads off the photo, e.g. [(x, y), ...].
# Empty = no rings (VISUALS scene 2: "if a bank is outside the crop, drop that ring").
PANO_BANKS = []

# Ring of actors for the doodle system map (86, 88, 90): (x, label, builder). The ring layout is G5/G9; this is a row.
ACTOR_X = [190, 435, 680, 925, 1170, 1415, 1660]


def actors(cues, s=.62):
    """The seven builders of scene 86, one per x position. cues: entry time for each (cue strings or seconds)."""
    spec = [("capitol", "colonial states", {}), ("capitol", "Cold War governments", {"c": STATE}),
            ("man", "armies", {"c": KMT, "acc": ["hat"]}), ("man", "militias", {"c": STATE, "acc": ["badge"]}),
            ("man", "traders", {"c": GREY}), ("man", "farmers", {"c": GREY}),
            ("man", "foreign intelligence", {"c": GREY, "acc": ["tie"]})]
    items = [{"k": "hill", "x": 960, "y": 700, "s": 2.4, "at": 0, "z": 0, "c": "#e7dcc5"}]
    for (k, label, extra), x, at in zip(spec, ACTOR_X, cues):
        it = {"k": k, "x": x, "y": 700, "at": at, "s": s}
        if k == "man":
            it["pose"] = "stand"
        it.update(extra)
        items.append(it)
        items.append({"k": "chip", "text": label, "x": x, "y": 430 if len(items) % 4 == 2 else 530, "at": at, "c": "#ffffff", "fs": 26})
    return items


SCENES = [
    # ---------------------------------------------------------------- Cold open: the global question (no place named)
    {"type": "view", "bg": {"src": IMG + "c_pano.jpg", "size": "auto 104%", "pan": ["0% 50%", "100% 50%"]},
     "caption": CAP("pano", "30 Dec 2014"),
     "overlays": [ov("text", "Not created by *criminals* alone?", 0, pos="title", size=80, out="@#1"),
                  ov("chip", "war", "@of war", x=64, y=520, out="@#1"),
                  ov("chip", "political instability", "@political instability", x=200, y=520, out="@#1"),
                  ov("chip", "power struggles", "@power struggles", x=560, y=520, out="@#1"),
                  ov("text", "*3* countries · 1 river", "@#1", pos="title", size=84),
                  *[ov("ring", "", f"@three countries+{i * .4:.1f}", x=x, y=y, r=56) for i, (x, y) in enumerate(PANO_BANKS)]],
     "lines": [L("1"), L("2", evidence="ESTABLISHED", source="Tourism Authority of Thailand · Sen 1991 (Police Journal)")],
     "chapter_label": "The global question"},
    {"type": "reel", "first_trans": False, "shots": [
        ph("buddha", fit=True, zoom=[1.0, 1.06], caption=CAP("buddha", "A Buddha statue sheltered by a naga serpent · Nov 2003")),
        ph("weights", at="@museum", zoom=[1.0, 1.08],
           caption=CAP("weights", "Bronze weights, often called ‘opium weights’ · Mekong Basin Civilization Museum, Chiang Rai, 2021"))],
     "overlays": [ov("text", "A museum about a *drug*", "@museum", pos="title", size=72),
                  ov("chip", "Hall of Opium · opened 2003", "@museum+0.6", x=64, y=560)],
     "lines": [L("3", evidence="ESTABLISHED", source="New York Times, 11 Sep 2007 · Mae Fah Luang Foundation")]},
    {"type": "view", "bg": {"src": IMG + "c_sez.jpg", "size": "130%", "pos": "50% 50%", "kb": "in"},
     "title": "Across the *water*", "caption": CAP("sez", "Across the river · 25 Jul 2019"),
     "lines": [L("4")]},
    terrain([[99.2, 20.7, 0.5, 44, 0], [99.4, 21.0, 0.62, 46, 4]], [L("5", evidence="ESTIMATE",
            source="Map: RBS · Data: UNODC Myanmar Opium Survey 2026")],
            states={"Shan": OPIUM}, draw_at="@spreading", dim_others=False,
            overlays=[ov("note", "schematic · not field locations", "@spreading+0.4", x=64, y=640, size=26)]),
    {"type": "view", "bg": {"src": IMG + "c_pano.jpg", "size": "auto 112%", "pos": "100% 50%", "kb": "in", "dim": .45},
     "title": "The Golden *Triangle*", "size": 88,
     "overlays": [ov("chip", "“a drug empire”", "@drug empire", x=64, y=300),
                  ov("note", "what others have called it", "@drug empire+0.4", x=64, y=370, size=30),
                  ov("black", "", "@who actually", fade=.12),
                  ov("text", "Who *built* it?", "@who actually+0.1", pos="center", size=120)],
     "lines": [L("6", pause=1.0, music_out=True)]},

    # ---------------------------------------------------------------- Promise
    {"type": "reel", "first_trans": True, "title": "One crop · four *stops*", "shrink_at": 1.6, "shots": [
        ph("patna", at=0, label="1800s", sub="an empire's trade", caption=CAP("patna", "Opium factory, Patna, India · c. 1850")),
        {"src": ART + "lost_army.svg", "at": "@lost army", "fit": True, "size": "auto 94%", "pos": "50% 100%", "zoom": [1.0, 1.03], "label": "1950s", "sub": "a lost army", **ILL},
        ph("cap", at="@airlift", fit=True, label="a secret airline",
           caption=CAP("cap", "Air America cap, the CIA's airline in Laos, 1960s · CIA Museum")),
        {"src": ART + "decision_card.svg", "at": "@own decisions", "fit": True, "label": "19__", "sub": "a government's decision"}],
     "lines": [L("7")], "chapter_label": "Promise"},
    story([big("The *Golden* Triangle", size=120)], [L("8")],
          overlays=[ov("chip", "why ‘golden’?", "@surprise", x=120, y=600)]),
    story([value("19__ · ???", label="one decision")], [L("9")],
          overlays=[ov("chip", "COMING UP", "@one decision", x=64, y=680)]),

    # ---------------------------------------------------------------- Chapter 1: Three countries, one river
    {"type": "world", "focus": [-170, -50, 190, 72], "zoom": 1.10, "kicker": "Chapter 1", "title": "Three countries, one *river*",
     "highlight": {"Myanmar": MM, "Laos": LA, "Thailand": TH}, "stagger": .25,
     "lines": [L("10")], "chapter_label": "Three countries, one river"},
    terrain([[100.5, 17.0, 0.2, 0, 0], [100.08, 20.35, 0.9, 42, 0], [100.08, 20.35, 0.95, 42, 0],
             [96.5, 19.5, 0.25, 0, 0], [96.5, 19.5, 0.26, 4, 0], [98.6, 21.4, 0.45, 34, 0]],
            [L("11", evidence="ESTABLISHED", source="Tourism Authority of Thailand · Sen 1991"),
             L("12", evidence="ESTABLISHED"),
             L("13", evidence="ESTABLISHED", source="Map: RBS · borders: Natural Earth · elevation: AWS Terrain Tiles")],
            cam_t=[0, "@meet", "@#1-0.3", "@#1+1.6", "@#2", "@#2+4"], dim=.3, dim_others=False,
            states={"Shan": MM}, draw_at="@Shan State",
            rivers=[{"name": "Mekong", "at": "@Mekong", "width": 7}],
            countries={"Laos": LA, "Thailand": TH}, countries_at="@Myanmar, Laos", country_opacity=.18,
            label_scale=1.35,
            labels=[tl(TRIPOINT, "Golden Triangle", "@Golden Triangle", k=.6, out="@Myanmar, Laos"),
                    tl((99.6, 20.9), "Myanmar", "@Myanmar, Laos", kind="town", k=.9, out="@#1"),
                    tl((100.75, 20.85), "Laos", "@Laos and", kind="town", k=.9, out="@#1"),
                    tl((99.9, 19.85), "Thailand", "@Thailand meet", kind="town", k=.9, out="@#1"),
                    tl((100.42, 20.18), "Mekong River", "@Mekong", kind="town", k=.8, color=RIVER, out="@#1"),
                    tl((96.0, 21.0), "Myanmar (Burma)", "@also called", k=.62, out="@#2"),
                    tl((93.0, 24.4), "India", "@India", kind="town", k=1.0, out="@#2+0.6"),
                    tl((100.8, 25.6), "China", "@China and", kind="town", k=1.0, out="@#2+0.6"),
                    tl((101.0, 16.2), "Thailand", "@China and Thailand", kind="town", k=1.0, out="@#2+0.6"),
                    tl((98.2, 21.4), "Shan State", "@Shan State", k=.62),
                    tl((102.0, 20.2), "Laos", "@borders with", kind="town", k=.9)],
            overlays=[ov("chip", "no fixed border · definitions vary", "@mountain borderland", x=64, y=600, out="@#1"),
                      ov("chip", "Southeast Asia", "@Southeast Asia", x=64, y=600, out="@#2"),
                      ov("chip", "Myanmar's largest state", "@largest state", x=64, y=600)]),
    {"type": "reel", "first_trans": False, "shots": [
        ph("ciamap", size="450%", pos="88% 53%", zoom=[1.0, 1.1],
           caption=CAP("ciamap", "‘Major illicit opium cultivation areas and trafficking routes’")),
        {"src": ART + "poppy.svg", "at": "@dried sap", "fit": True, "size": "auto 84%", "pos": "64% 62%",   # clear of the title
         "zoom": [1.0, 1.02], **ILL}],
     "overlays": [ov("text", "Opium · *heroin*", 0, pos="title", size=72),
                  ov("chip", "opium = the dried sap of the poppy", "@dried sap", x=64, y=560),
                  ov("chip", "heroin = a stronger drug made from opium", "@heroin", x=64, y=620)],
     "lines": [L("14", evidence="ESTABLISHED", source="UNODC · Lintner 2000")]},
    story([big("And now *methamphetamine*", small="a cheap synthetic stimulant · sold as pills or crystals", hl=METH, size=100)],
          [L("15", evidence="ATTRIBUTED", source="UNODC (via CNN, 2018) · International Crisis Group, 2019")]),
    story([big("Paid in *gold*?", kick="A popular claim", size=120)],
          [L("16", evidence="DISPUTED", source="a popular explanation, tested in Chapter 4")],
          overlays=[ov("note", "we test this in Chapter 4", "@test that", x=680, y=560, size=36)]),
    {"type": "view", "bg": {"src": IMG + "c_siammap.jpg", "size": "160%", "pos": "50% 40%", "kb": "in"},
     "title": "When opium was *legal*", "caption": CAP("siammap", "Siam and the Shan States"),
     "lines": [L("17", evidence="ESTABLISHED", source="Lintner 2000, p.1 (after McCoy 1972)")]},

    # ---------------------------------------------------------------- Chapter 2: When opium was legal
    chapter(2, "When opium was *legal*",
            ph("patna", zoom=[1.0, 1.12], pos="30% 50%",
               caption=CAP("patna", "Stacking room, the opium factory at Patna, India · c. 1850")),
            [L("18", evidence="ESTABLISHED", source="Lintner 2000, pp.2–3")], chapter_label="When opium was legal",
            overlays=[ov("chip", "British East India Company", "@East India", x=64, y=560)]),
    {"type": "world", "focus": [78, 8, 122, 35], "zoom": 1.04, "highlight": {"India": "#59625e", "China": "#4a5560"},
     "markers": [{"lon": PATNA[0], "lat": PATNA[1], "label": "Patna", "color": "white", "at": 0.3},
                 {"lon": HONGKONG[0], "lat": HONGKONG[1], "label": "Hong Kong", "color": "gold", "dx": -18, "at": "@Hong Kong"}],
     "arcs": [{"from": list(PATNA), "to": list(CANTON), "color": "white", "at": 0.5}],
     "overlays": [ov("chip", "Treaty of Nanjing · 29 Aug 1842 · Hong Kong ceded to Britain", "@forty-two", x=64, y=600)],
     "lines": [L("19", evidence="ESTABLISHED", source="Lintner 2000, pp.2–3 (Treaty of Nanjing, 1842)")]},
    {"type": "world", "focus": [88, -2, 125, 30], "zoom": 1.04, "stagger": .2,
     "highlight": {"Myanmar": "#A98F6A", "Malaysia": "#A98F6A", "Vietnam": "#7F7AA8", "Laos": "#7F7AA8", "Cambodia": "#7F7AA8",
                   "Indonesia": "#6F9A8E", "Thailand": TH},
     "labels": [{"lon": 96.5, "lat": 22.5, "text": "British", "size": 30, "at": "@colonial governments"},
                {"lon": 106.0, "lat": 17.0, "text": "French Indochina", "size": 30, "at": "@colonial governments+0.4"},
                {"lon": 113.0, "lat": 0.5, "text": "Dutch East Indies", "size": 30, "at": "@colonial governments+0.8"},
                {"lon": 100.8, "lat": 15.2, "text": "Siam (a kingdom)", "size": 30, "at": "@and kings"}],
     "stamps": [{"lon": 96.0, "lat": 19.6, "text": "opium monopoly", "at": "@They sold it"},
                {"lon": 106.4, "lat": 14.2, "text": "opium monopoly", "at": "@They sold it+0.3"},
                {"lon": 100.6, "lat": 13.0, "text": "opium franchise", "at": "@They sold it+0.9"}],
     "overlays": [ov("chip", "opium monopolies · licensed franchises", "@They sold it", x=64, y=600),
                  ov("note", "today's borders, shown for orientation", 0.6, x=64, y=670, size=24)],
     "lines": [L("20", evidence="ESTABLISHED", source="Lintner 2000, p.1 (after McCoy 1972)")]},
    {"type": "view", "bg": {"src": IMG + "c_siammap.jpg", "size": "220%", "pos": "45% 70%", "kb": "in"},
     "caption": CAP("siammap", "Siam and the Shan States"),
     "overlays": [ov("chip", "Siam (today Thailand)", "@Siam", x=64, y=200),
                  ov("chip", "early 1850s · a royal opium franchise · run by Chinese tax farmers", "@royal franchise", x=64, y=270)],
     "lines": [L("21", evidence="ESTABLISHED", source="Tarling, Journal of the Siam Society, 1962")]},
    {"type": "world", "focus": [88, -2, 125, 30], "zoom": 1.06,
     "highlight": {"Vietnam": "#5e5a7d", "Cambodia": "#5e5a7d", "Laos": LA},
     "labels": [{"lon": 106.0, "lat": 15.5, "text": "French Indochina", "size": 30, "at": "@French Indochina"},
                {"lon": 102.6, "lat": 20.2, "text": "Laos", "size": 34, "at": "@today's Laos"}],
     "overlays": [ov("text", "about *¼*", "@quarter", x=64, y=200, size=150, color=OPIUM),
                  ov("note", "of the colony's budget · early 1900s", "@quarter+0.5", x=64, y=380, size=34)],
     "lines": [L("22", evidence="ESTABLISHED", source="Bulletin de la Société des Études Indochinoises (budgets, 1902–05)")]},
    {"type": "view", "bg": {"src": IMG + "c_scott.jpg", "fit": True, "kb": "in"},
     "caption": CAP("scott", "Ministers of a trans-Salween Shan chief (saopha) · 1906"),
     "overlays": [ov("chip", "protectorates: local princes kept their titles", "@protectorates", x=64, y=200)],
     "lines": [L("23", evidence="ESTABLISHED", source="Lintner 2000, p.4")]},
    story([value("≈ 30 tons", color=OPIUM, label="of opium a year, before the Second World War",
                 small="one estimate · mainly east of the Salween"),
           big("Then came an *army*", size=120)],
          [L("24", evidence="ESTIMATE", source="Lintner 2000, pp.4–5 (one estimate)"), L("25")]),

    # ---------------------------------------------------------------- Chapter 3: The lost army
    {"type": "world", "focus": [73, 15, 135, 50], "zoom": 1.04, "kicker": "Chapter 3", "title": "The lost *army*",
     "highlight": {"China": CN, "Taiwan": KMT},
     "markers": [{"lon": TAIPEI[0], "lat": TAIPEI[1], "label": "Taiwan", "color": "blue", "dx": 18, "at": "@civil war"}],
     "labels": [{"lon": 101.5, "lat": 24.5, "text": "Yunnan", "size": 30, "at": "@lost the civil war+1"}],
     "overlays": [ov("chip", "Kuomintang (KMT) · China's Nationalist party", "@Nationalist party", x=64, y=560),
                  ov("note", "lost the civil war, 1949", "@civil war", x=64, y=630, size=32)],
     "lines": [L("26", evidence="ESTABLISHED", source="Lintner 2000 · McCoy 1972")], "chapter_label": "The lost army"},
    # Map K, steps 1-2 (VISUALS 27-28, one continuing map; G3 cue-timed routes and markers)
    {"type": "map", "focus": [97, 19, 102.6, 24.5], "highlight": {"Shan": MM}, "labels": ["Shan"],
     "country_hl": {"Thailand": TH, "Laos": LA, "China": CN}, "rivers": ["Mekong"],
     "kicker": "Dec 1949 – July 1950", "heading": "Across the border",
     "markers": [mk(KENGTUNG, "Kengtung", at="@crossed"), mk(TACHILEIK, "Tachileik", KMT, at="@Shan State"),
                 mk(MONGHSAT, "Mong Hsat", KMT, dx=-1, at="@built a base",
                    icon=ART + "runway.svg", icon_w=120, icon_dx=-70, icon_dy=18)],
     "routes": [rt(YUNNAN_IN, KENGTUNG, KMT, bend=.15, at="@crossed", arrow=True, soldiers=True),
                rt(KENGTUNG, TACHILEIK, KMT, bend=.15, at="@Shan State", arrow=True),
                rt((100.3, 20.15), (99.75, 20.55), STATE, bend=.0, at="@drove them", arrow=True, travel=False),
                rt(TACHILEIK, MONGHSAT, KMT, bend=.2, at="@built a base", arrow=True)],
     "overlays": [ov("chip", "Burma: independent since 4 Jan 1948", "@independent", x=110, y=520, size=28, out="@drove them"),
                  ov("chip", "mid-1950: driven out of Tachileik", "@drove them", x=110, y=520, size=28),
                  ov("chip", "July 1950 · Mong Hsat: an old wartime airstrip, rebuilt", "@airstrip", x=110, y=580, size=28),
                  ov("note", "directions only, not exact routes", 0.6, x=110, y=660, size=26)],
     "lines": [L("27", evidence="ESTABLISHED", source="Lintner 2000, p.7 · Young 1970"),
               L("28", evidence="ESTABLISHED", source="Lintner 2000, p.7 · Young 1970")]},
    story([big("Who *supplied* them?", size=120)],
          [L("29", evidence="ESTABLISHED", source="Kaufman, The China Quarterly 166, 2001")]),
    {"type": "map", "focus": [96.5, 13, 104, 23], "highlight": {"Shan": MM}, "labels": False,
     "country_hl": {"Thailand": TH, "Laos": LA},
     "kicker": "From early 1951", "heading": "A secret airlift",
     "caption": "approved by President Truman · run by the CIA · flown in through Thailand",
     "markers": [mk(BANGKOK, "Bangkok"), mk(MONGHSAT, "Mong Hsat", KMT, dx=-1)],
     "routes": [rt(BANGKOK, MONGHSAT, US, bend=.12)],
     "overlays": [ov("img", "", "@flew in", src=ART + "parachute.svg", x=1240, y=170, w=180, frame=False),
                  ov("note", "schematic: supplies came from Taiwan via Thailand", 0.6, x=110, y=640, size=26)],
     "lines": [L("30", evidence="ESTABLISHED", source="Kaufman, The China Quarterly 166, 2001 · P.D. Scott, ‘Operation Paper’")]},
    {"type": "world", "focus": [92, 14, 132, 45], "zoom": 1.04,
     "highlight": {"China": CN, "North Korea": "#d9dee5", "South Korea": "#d9dee5"},
     "arcs": [{"from": [99.0, 21.4], "to": list(GENGMA), "color": "blue", "at": "@harass"},
              {"from": list(GENGMA), "to": [98.7, 21.8], "color": "blue", "at": "@harass+1.4"}],
     "labels": [{"lon": 127.5, "lat": 41.0, "text": "Korean War, 1950–53", "size": 30, "at": "@Korean War"},
                {"lon": 104.5, "lat": 20.0, "text": "driven back each time, 1951–52", "size": 26, "at": "@draw Chinese"}],
     "lines": [L("31", evidence="ESTABLISHED", source="Kaufman 2001 · McCoy 1991")]},
    {"type": "stick", "theme": "doodle", "title": "Paid in *opium*", "sky": "paper", "ground": 704, "paper": True, **ILL,
     "items": [{"k": "hill", "x": 1450, "y": 700, "s": 1.3, "at": 0, "z": 1}, {"k": "hill", "x": 560, "y": 700, "s": 1.0, "at": 0, "z": 1, "c": "#cfe3b3"},
               {"k": "man", "pose": "stand", "x": 1000, "y": 700, "at": 0.2, "c": KMT, "acc": ["hat"], "s": .85},
               {"k": "sign", "text": "tax", "x": 1130, "y": 700, "at": 0.4, "fs": 40},
               {"k": "mule", "x": -200, "y": 700, "to": [700, 700], "dur": 3.0, "at": "@taxed opium", "s": .8},
               {"k": "mule", "x": -400, "y": 700, "to": [500, 700], "dur": 3.0, "at": "@taxed opium+0.3", "s": .8},
               {"k": "man", "pose": "stand", "x": 1420, "y": 700, "at": "@local farmers", "c": GREY, "s": .75},
               {"k": "man", "pose": "stand", "x": 1600, "y": 700, "at": "@local farmers+0.3", "c": GREY, "s": .75, "flip": True},
               *[{"k": "poppy", "x": x, "y": 700, "at": f"@grow more+{i * .25:.2f}", "s": .8, "z": 2}
                 for i, x in enumerate([1300, 1510, 1720])],
               {"k": "chip", "text": "more poppy", "x": 1510, "y": 380, "at": "@grow more", "c": OPIUM},
               {"k": "arrow", "x": 300, "y": 520, "at": "@several-fold", "c": OPIUM},
               {"k": "chip", "text": "several-fold · estimates differ", "x": 420, "y": 330, "at": "@several-fold", "c": "#ffffff"}],
     "overlays": [ov("tag", "", "@estimates differ", tag="DISPUTED", x=110, y=350, size=26)],
     "lines": [L("32", evidence="ATTRIBUTED", source="McCoy 1972 · Lintner 2000")]},
    story([{"quote": "In these mountains, the only money is *opium*.", "small": "“…to buy guns you must have money.”",
            "who": "Gen. Duan Xiwen, KMT 5th Army, to the Weekend Telegraph (London), 10 Mar 1967"}],
          [L("33", evidence="ESTABLISHED (quote verified)", source="Weekend Telegraph, 10 Mar 1967, quoted in Lintner 2000 and McCoy 1972")],
          qsize=QUOTE),
    {"type": "bars", "kicker": "Complaint by the Union of Burma · UN General Assembly", "title": "*59* – 0 – 1",
     "bars": [{"label": "In favour", "value": 59, "display": "59", "color": STATE, "at": "@fifty-nine"},
              {"label": "Against", "value": 0, "display": "0", "color": STATE, "at": "@to nothing"},
              {"label": "Abstained", "value": 1, "display": "1", "color": STATE, "at": "@one abstention"}],
     "callout": {"text": "Republic of China (Taiwan)", "note": "the Nationalists' own government", "bar": 2, "tag": "ESTABLISHED",
                 "at": "@by then"},
     "overlays": [ov("chip", "23 April 1953 · General Assembly vote", "@twenty-third", x=120, y=600, size=30, out="@#1"),
                  ov("note", "foreign forces: disarmed and interned, or leave", "@disarmed", x=120, y=660, size=28, out="@#1"),
                  ov("note", "typeset by RBS from the UN record", 0.6, x=1300, y=700, size=22)],
     "lines": [L("34", evidence="ESTABLISHED", source="UN Digital Library, record 669592 (vote of 23 Apr 1953)"),
               L("35", evidence="ESTABLISHED", source="FRUS 1952–54, vol. XII, doc. 68")]},
    {"type": "world", "focus": [95, 12, 124, 30], "zoom": 1.04, "highlight": {"Taiwan": KMT},
     "arcs": [{"from": list(MONGHSAT), "to": list(TAIPEI), "color": "blue", "at": "@flown out"}],
     "markers": [{"lon": TAIPEI[0], "lat": TAIPEI[1], "label": "Taiwan", "color": "blue", "at": "@flown out+1"},
                 {"lon": MONGHSAT[0], "lat": MONGHSAT[1], "label": "thousands stayed", "color": "blue", "dx": -18,
                  "at": "@thousands more"}],
     "overlays": [ov("note", "flown out via Thailand, 1953–54", "@flown out+0.5", x=64, y=560, size=30),
                  ov("note", "1961: a second airlift out", "@thousands more+1", x=64, y=620, size=28)],
     "lines": [L("36", evidence="ESTABLISHED", source="FRUS 1952–54 · Lintner 2000")]},
    story([big("A *foreign* army", small="the first big expansion of opium here came with a defeated foreign army",
               ref="McCoy, The Politics of Heroin (1972; 2003) · Lintner, The Golden Triangle Opium Trade (2000)", size=120)],
          [L("37", evidence="ATTRIBUTED", source="McCoy 1972 · Lintner 2000")],
          overlays=[ov("note", "opium was already grown in Kokang and the Wa hills", "@opium here", x=120, y=650, size=30)]),
    {"type": "map", "focus": [96.5, 13, 104, 23], "highlight": {"Shan": MM}, "labels": False,
     "country_hl": {"Thailand": TH, "Laos": LA}, "heading": "Supplied in secret",
     "markers": [mk(BANGKOK, "Bangkok"), mk(MONGHSAT, "Mong Hsat", KMT, dx=-1)],
     "routes": [rt(BANGKOK, MONGHSAT, US, bend=.12, delay=0)],
     "lines": [L("38", evidence="ESTABLISHED", source="Kaufman 2001 · P.D. Scott")]},
    {"type": "map", "focus": [96.5, 19.6, 101.4, 23.6], "highlight": {"Shan": MM}, "labels": False,
     "country_hl": {"Thailand": TH, "Laos": LA}, "heading": "Why did it outlast them?",
     "markers": [mk(TACHILEIK, "Thai border")],
     "routes": [rt((98.0, 22.3), TACHILEIK, OPIUM, bend=.15), rt((99.3, 22.0), TACHILEIK, OPIUM, bend=.15),
                rt((97.6, 21.0), TACHILEIK, OPIUM, bend=.1)],
     "overlays": [ov("note", "directions only", 0.6, x=110, y=640, size=26)],
     "lines": [L("39")]},

    # ---------------------------------------------------------------- Chapter 4: A secret war, and a name
    {"type": "map", "focus": [99, 13.5, 108, 23], "labels": False, "country_hl": {"Laos": LA, "Thailand": TH, "Vietnam": "#4a5560"},
     "kicker": "Chapter 4", "heading": "A secret war, and a name", "caption": "Laos, 1960s: the CIA backs an anti-communist army",
     "overlays": [ov("img", "", "@Air America", src=IMG + "c_cap.jpg", x=1100, y=150, w=640, h=430),
                  ov("caption", CAP("cap", "Air America cap · CIA Museum collection"), "@Air America", x=1100, y=600)],
     "lines": [L("40", evidence="ESTABLISHED", source="McCoy 2003 · Leary 1999")], "chapter_label": "A secret war, and a name"},
    {"type": "board", "kicker": "The evidence board", "title": "What is *on the record*?", "rows": BOARD_ROWS(r3=None),
     "lines": [L("41", evidence="ESTABLISHED", source="McCoy 1972 · Kaufman 2001"),
               L("42", evidence="DISPUTED", source="McCoy 2003 · Leary 1999")]},
    {"type": "versus", "vs": False, "topic": "Two historians, two *views*", "at": [0.3, "@#1"],
     "left": {"head": "Alfred McCoy · historian", "quote": True, "text_size": 36,
              "text": "The CIA did not handle heroin, but it did provide its drug lord allies with transport, arms, and political *protection*.",
              "foot": "The Politics of Heroin (2003), p.385"},
     "right": {"head": "William Leary · historian", "text_size": 36,
               "text": "American-owned airlines ‘never *knowingly* transported opium’",
               "foot": "quoting Joseph Westermeyer, a doctor in Laos · Studies in Intelligence, the CIA's journal (1999)"},
     "lines": [L("43", evidence="DISPUTED", source="McCoy 2003, p.385 (one view)"),
               L("44", evidence="DISPUTED", source="Leary, Studies in Intelligence, 1999 (another view)")]},
    story([big("“nothing to *substantiate*”", kick="CIA Inspector General, 1972", small="the agency's own finding about itself", size=100)],
          [L("45", evidence="ATTRIBUTED", source="CIA Reading Room (Inspector General report, 1972)")]),
    {"type": "board", "kicker": "The evidence board", "title": "What is *on the record*?", "rows": BOARD_ROWS(r1=0, r2=0, r3="@no reliable"),
     "focus": [{"row": 0, "at": "@on the record"}],
     "lines": [L("46", evidence="ESTABLISHED", source="McCoy 1972 · Kaufman 2001 · CIA Inspector General 1972")]},
    story([{"img": IMG + "c_green.jpg", "years": "‘Golden Triangle’ comes into use", "title": "July *1971*",
            "ref": "Marshall Green, senior US diplomat for East Asia · " + cr("green")}],
          [L("47", evidence="ESTABLISHED", source="Lintner, GIJN, 2022")], img_h=350,
          overlays=[ov("text", "GOLDEN TRIANGLE", "@came into use", x=1000, y=420, size=64)]),
    {"type": "map", "focus": [93, 16, 106, 27], "labels": False,
     "country_hl": {"Laos": LA, "Thailand": TH, "China": "#2a3038"},
     "heading": "Not grown in China", "caption": "the area the name described · schematic",
     "routes": [rt((97.8, 21.8), (102.0, 21.0), "gold", bend=0, delay=0), rt((102.0, 21.0), (100.0, 18.6), "gold", bend=0, delay=.6),
                rt((100.0, 18.6), (97.8, 21.8), "gold", bend=0, delay=1.2)],
     "lines": [L("48", evidence="ATTRIBUTED", source="Lintner, GIJN, 2022")]},
    story([value("15 July 1971", color="white", label="Nixon announces he will visit China")],
          [L("49", evidence="ESTABLISHED", source="public record, 15 Jul 1971")]),
    {"type": "versus", "vs": False, "topic": "Named after *gold*? · the same author, twice", "at": ["@In two thousand", "@twenty twenty-two"],
     "card_h": 330, "head_colors": [GREY, GREY],
     "left": {"head": "2000 · Bertil Lintner", "text": "‘…hence the area's *nickname*’", "foot": "The Golden Triangle Opium Trade, p.11"},
     "right": {"head": "2022 · the same author", "text": "‘that was *not* how and why the area got its name’", "foot": "GIJN, 2022"},
     "lines": [L("50", evidence="DISPUTED", source="Lintner 2000, p.11 · Lintner, GIJN, 2022")]},
    {"type": "view", "bg": {"src": IMG + "c_ciamap.jpg", "size": "450%", "pos": "88% 53%", "kb": "in"},
     "title": "A Cold War *name*", "caption": CAP("ciamap", "Opium areas and routes"),
     "lines": [L("51", evidence="OPINION", source="our reading of Lintner 2000 and 2022")]},

    # ---------------------------------------------------------------- Chapter 5: A state at war with itself
    {"type": "map", "highlight": {"Shan": MM}, "labels": ["Shan"], "kicker": "Chapter 5", "heading": "A state at war with itself",
     "lines": [L("52")], "chapter_label": "A state at war with itself"},
    {"type": "view", "bg": {"src": IMG + "c_scott.jpg", "fit": True, "kb": "in", "dim": .6}, "value": "1959",
     "caption": CAP("scott", "Ministers of a Shan chief · 1906"),
     "overlays": [ov("chip", "first battles: the army and Shan rebels", "@first battles", x=64, y=330),
                  ov("chip", "the Shan princes give up their powers", "@princes", x=64, y=400)],
     "lines": [L("53", evidence="ESTABLISHED", source="Lintner 2000, p.8")]},
    story([big("2 March 1962 · army *coup*", size=80)], [L("54", evidence="ESTABLISHED", source="Lintner 2000, pp.8–9")],
          overlays=[ov("chip", "the Burmese Way to Socialism", "@Burmese Way", x=120, y=560, size=32),
                    ov("chip", "business nationalised → a black market", "@black market", x=120, y=620, size=32),
                    ov("tag", "‘delivered the economy into the hands of the opium traffickers’ · Chao Tzang Yawnghwe, Shan nationalist leader, 1987",
                       "@black market+1.5", tag="OPINION", x=120, y=690, size=24)]),
    {"type": "map", "focus": [96.5, 20.2, 101.6, 25.8], "highlight": {"Shan": SHAN_DARK}, "labels": False,
     "country_hl": {"China": CN}, "kicker": "From 1968", "heading": "China arms the communists",
     "caption": "the Communist Party of Burma · backed by China from 1968",
     "areas": [{"center": list(LAUKKAI), "r_km": 30, "color": ARMED, "label": "Kokang", "at": "@armed the"},
               {"center": list(PANGHSANG), "r_km": 40, "color": ARMED, "label": "Wa hills", "at": "@armed the+0.4"},
               {"center": list(MONGLA), "r_km": 28, "color": ARMED, "label": "Mong La", "at": "@armed the+0.8"}],
     "overlays": [ov("note", "approximate base area, not a boundary", 0.6, x=110, y=640, size=26)],
     "lines": [L("55", evidence="ESTABLISHED", source="Lintner 2000, pp.10, 15")]},
    story([big("Two famous *names*", size=120)], [L("56")]),
    {"type": "map", "focus": [97.8, 19.5, 102, 22.4], "highlight": {"Shan": MM}, "labels": False,
     "country_hl": {"Laos": LA, "Thailand": TH},
     "kicker": "1967", "heading": "Khun Sa (1934–2007)", "caption": "a Shan opium caravan crosses into Laos",
     "markers": [mk((100.45, 20.9), "Nationalist remnants", KMT, dx=-1)],
     "routes": [rt((98.9, 21.6), (100.6, 20.7), OPIUM, bend=.15)],
     "overlays": [ov("chip", "both sides bombed", "@both sides", x=110, y=520),
                  ov("chip", "a Royal Lao Army general took the opium", "@took the opium", x=110, y=580),
                  ov("note", "schematic · directions only", 0.6, x=110, y=640, size=26)],
     "lines": [L("57", evidence="ESTABLISHED", source="McCoy 1972, pp.322–329 · Gibson 2011, ch.21"),
               L("58", evidence="ESTABLISHED", source="McCoy 1972, pp.322–329 · Gibson 2011, ch.21")]},
    {"type": "versus", "vs": False, "topic": "Arrested, but not for *drugs*", "at": [0.3, "@#1"], "card_h": 400,
     "left": {"head": "Khun Sa (1934–2007)", "sub": "1969 · arrested", "text": "Charge: *treason*", "text_size": 50,
              "strike": {"text": "drug trafficking", "at": "@not drug"}},
     "right": {"head": "Lo Hsing Han (died 2013)", "sub": "1973 · arrested in Thailand · sentenced in Burma",
               "text": "Charge: *insurrection*", "text_size": 50, "strike": {"text": "drugs", "at": "@not for drugs"}},
     "dim_at": "@#2", "question": {"text": "Why *not* drugs?", "at": "@#2+0.2"},
     "lines": [L("59", evidence="ESTABLISHED", source="Lintner 2000, p.12"),
               L("60", evidence="ESTABLISHED", source="Lintner 2000, p.12 · New York Times, 2013"), L("61")]},
    story([value("19__ · ???", label="one decision"),
           value("1963", color="gold", vsize=220, label="Ka Kwe Ye (‘defence’) militias",
                 small="created by Burma's government · summary by RBS, not an original document")],
          [L("62"), L("63", evidence="ESTABLISHED", pause=2.0,
                      source="Lintner 2000, pp.10, 12 · McCoy 1972 · Mannheim Pro-Government Militias Database")],
          overlays=[ov("chip", "may use government roads and towns to move opium", "@government roads", x=1040, y=420, size=32),
                    ov("chip", "in return: fight the rebels", "@fought the rebels", x=1040, y=490, size=32)]),
    {"type": "map", "focus": [96.5, 19.6, 101.4, 24.6], "highlight": {"Shan": SHAN_DARK}, "labels": False,
     "kicker": "1963–1973", "heading": "Opium on government roads",
     "markers": [mk(LASHIO, "Lashio", STATE), mk(TAUNGGYI, "Taunggyi", STATE), mk(KENGTUNG, "Kengtung", STATE),
                 mk(TACHILEIK, "Tachileik", STATE)],
     "routes": [rt(LASHIO, TAUNGGYI, STATE, bend=.08), rt(TAUNGGYI, KENGTUNG, STATE, bend=.08), rt(KENGTUNG, TACHILEIK, STATE, bend=.08)],
     "overlays": [ov("chip", "the government's unofficial permission · the law still banned it", "@unofficial", x=110, y=520, size=30),
                  ov("stamp", "disbanded 1973", "@disbanded", x=1250, y=150, size=56),
                  ov("note", "schematic: not a road map", 0.6, x=110, y=640, size=26)],
     "lines": [L("64", evidence="ESTABLISHED", source="Lintner 2000, pp.10–12")]},
    {"type": "versus", "vs": False, "topic": "Government *commanders*", "at": [0.2, 0.5], "card_h": 330,
     "left": {"head": "Khun Sa (1934–2007)", "text": "Charge: treason · 1969", "text_size": 46},
     "right": {"head": "Lo Hsing Han (died 2013)", "text": "Charge: insurrection · 1973", "text_size": 46},
     "badge": {"text": "commanded a government militia", "at": "@commanded"},
     "overlays": [ov("tag", "For the government, the opium itself was not the problem", "@it seems", tag="OPINION", x=110, y=640, size=28)],
     "lines": [L("65", evidence="ESTABLISHED", source="Lintner 2000, pp.12–13 · Mannheim Pro-Government Militias Database")]},
    {"type": "reel", "first_trans": True, "shots": [
        ph("bridge85", zoom=[1.0, 1.06], caption=CAP("bridge85", "Mae Sai–Tachileik bridge, Thai–Burmese border · 1985")),
        ph("bridge85", at="@grand jury", size="150%", pos="50% 40%", zoom=[1.0, 1.05],
           caption=CAP("bridge85", "Mae Sai–Tachileik bridge, Thai–Burmese border · 1985"))],
     "overlays": [ov("chip", "both later freed", "@later freed", x=64, y=380),
                  ov("chip", "Dec 1989 · US indictment (made public Mar 1990)", "@grand jury", x=64, y=440),
                  ov("chip", "Jan 1996 · surrender", "@surrendered", x=64, y=500),
                  ov("chip", "never sent to the US", "@never sent", x=64, y=560)],
     "lines": [L("66", evidence="ESTABLISHED", source="AP, Mar 1990 · Lintner 2000, p.15")]},
    {"type": "stick", "theme": "doodle", "title": "Not the whole *system*", "sky": "paper", "ground": 704, "paper": True, **ILL,
     "items": [{"k": "house", "x": 260, "y": 700, "at": 0.2, "c": STATE, "s": .9},
               {"k": "man", "pose": "stand", "x": 440, "y": 700, "at": "@merchants", "c": GREY, "s": .7},
               {"k": "sign", "text": "merchants · government-held towns", "x": 330, "y": 420, "at": "@merchants", "fs": 30},
               {"k": "arrow", "x": 640, "y": 560, "at": "@convoys", "c": OPIUM},
               {"k": "man", "pose": "walk", "x": 760, "y": 700, "to": [1240, 700], "dur": 4.0, "at": "@convoys", "c": ARMED,
                "acc": ["hat"], "s": .75},
               {"k": "mule", "x": 600, "y": 700, "to": [1080, 700], "dur": 4.0, "at": "@convoys", "s": .75},
               {"k": "chip", "text": "militia convoys", "x": 960, "y": 380, "at": "@convoys", "c": ARMED},
               {"k": "arrow", "x": 1400, "y": 560, "at": "@market towns", "c": OPIUM},
               {"k": "sign", "text": "Thai border", "x": 1650, "y": 700, "at": "@market towns", "fs": 36}],
     "lines": [L("67", evidence="ATTRIBUTED", source="Lintner 2000, pp.10–11")]},

    # ---------------------------------------------------------------- Chapter 6: Ceasefires and pills
    chapter(6, "Ceasefires and *pills*", ph("ciamap", size="450%", pos="88% 53%", zoom=[1.0, 1.1], caption=CAP("ciamap", "Opium areas and routes")),
            [L("68")], chapter_label="Ceasefires and pills"),
    {"type": "map", "focus": [95.8, 19.2, 101.8, 27.6], "highlight": {"Shan": SHAN_DARK, "Kachin": SHAN_DARK}, "labels": False,
     "country_hl": {"China": CN}, "kicker": "April 1989", "heading": "The communist army splits",
     "caption": "four new armed groups · approximate locations, not boundaries",
     "areas": [{"center": [99.1, 22.9], "r_km": 95, "color": ARMED, "label": "Communist Party of Burma (base area)",
                "at": "@Communist Party", "out": "@mutinied+0.2"}],
     "markers": [mk(PANGHSANG, "UWSA (Wa)", ARMED, at="@mutinied+0.2"), mk(LAUKKAI, "MNDAA (Kokang)", ARMED, dx=-1, at="@mutinied+0.5"),
                 mk(MONGLA, "NDAA (Mong La)", ARMED, dx=-1, at="@mutinied+0.8"), mk(NDAK, "NDA-K (Kachin)", ARMED, dx=-1, at="@mutinied+1.1")],
     "overlays": [ov("chip", "1988 · a nationwide democracy uprising, crushed", "@democracy uprising", x=110, y=520, out="@#1"),
                  ov("chip", "ceasefires with the military government", "@ceasefires", x=110, y=520),
                  ov("tag", "“any *kind* of business” · unofficial permission", "@unofficial", tag="ATTRIBUTED", x=110, y=590, size=30)],
     "lines": [L("69", evidence="ESTABLISHED", source="Lintner 2000, p.16"),
               L("70", evidence="ATTRIBUTED", source="Lintner 2000, pp.16–17 · same pattern: Meehan 2011, Crisis Group 2019")]},
    {"type": "bars", "title": "That meant *opium*", "kicker": "Burma's opium harvest", "unit": "t",
     "bars": [{"label": "1987", "value": 836, "display": "836 t", "tag": "ESTIMATE", "color": OPIUM, "at": 0.3},
              {"label": "1995", "value": 2340, "display": "2,340 t", "tag": "ESTIMATE", "color": OPIUM, "at": 0.7}],
     "lines": [L("71", evidence="ATTRIBUTED", source="US State Department INCSR, via Lintner 2000, p.15")]},
    {"type": "view", "bg": {"src": IMG + "c_ciamap.jpg", "size": "450%", "pos": "88% 53%", "kb": "in", "dim": .45},
     "title": "More than *half*", "value": "> 50%", "caption": CAP("ciamap", "Opium areas and routes"),
     "overlays": [ov("note", "of the world's illicit opium · Southeast Asia, 1990 · most of it in Myanmar", "@more than half", x=64, y=420, size=32)],
     "lines": [L("72", evidence="ESTIMATE", source="UNODC (figures for 1990)")]},
    # no licensed photo of the coffee terraces (owner, Dec 2026): a labelled doodle of poppy giving way to coffee and tea
    {"type": "stick", "theme": "doodle", "title": "A *different* path", "sky": "paper", "ground": 704, "paper": True, **ILL,
     "items": [{"k": "hill", "x": 1450, "y": 700, "s": 1.3, "at": 0, "z": 1}, {"k": "hill", "x": 900, "y": 700, "s": 1.0, "at": 0, "z": 1, "c": "#cfe3b3"},
               *[{"k": "poppy", "x": x, "y": 700, "at": 0.2 + i * .2, "out": "@very little poppy", "s": .7, "z": 2}
                 for i, x in enumerate([1180, 1380, 1580])],
               *[{"k": "tree", "x": x, "y": 700, "at": f"@Crop-replacement+{i * .25:.2f}", "s": .45, "z": 3}
                 for i, x in enumerate([1080, 1250, 1420, 1590, 1760])],
               {"k": "chip", "text": "coffee", "x": 1165, "y": 470, "at": "@Crop-replacement+0.4", "c": "#ffffff"},
               {"k": "chip", "text": "tea", "x": 1505, "y": 470, "at": "@Crop-replacement+0.8", "c": "#ffffff"}],
     "overlays": [ov("chip", "end of 1958: opium smoking banned", "@different path", x=64, y=400),
                  ov("chip", "UN surveys today: very little poppy in Thailand", "@surveys", x=64, y=470),
                  ov("chip", "crop replacement · enforcement · economic growth", "@Crop-replacement", x=64, y=540)],
     "lines": [L("73", evidence="ESTABLISHED", source="UNODC surveys · Thai proclamation, 9 Dec 1958 · Mae Fah Luang Foundation")]},
    {"type": "map", "focus": [97, 18.2, 102, 22.6], "highlight": {"Shan": OPIUM}, "labels": ["Shan"],
     "country_hl": {"Thailand": TH, "Laos": LA}, "heading": "It moved next door",
     "routes": [rt((99.9, 19.3), (98.9, 21.2), OPIUM, bend=.2, delay=.2)],
     "lines": [L("74", evidence="ESTABLISHED", source="UNODC · Crisis Group")]},
    {"type": "bars", "title": "Down to *≈ 5%*", "kicker": "Golden Triangle share of world opium",
     "bars": [{"label": "1998", "value": 33, "display": "about one-third", "tag": "ESTIMATE", "color": OPIUM, "at": 0.3},
              {"label": "2007", "value": 5, "display": "about 5%", "tag": "ESTIMATE", "color": OPIUM, "at": "@about five"}],
     "lines": [L("75", evidence="ESTIMATE", source="UNODC, via Transnational Institute 2008")]},
    story([{"blocks": [{"label": "formal economy", "w": 120, "h": 90, "color": GREY},
                       {"label": "methamphetamine business · Shan State", "w": 400, "h": 280, "color": METH}],
            "title": "Bigger than the *economy*", "kick": "International Crisis Group, 2019", "size": 96, "hl": METH}],
          [L("76", evidence="ATTRIBUTED", source="International Crisis Group, Fire and Ice, 2019 · Lintner 2000")],
          overlays=[ov("note", "meth from the 1990s (Lintner 2000)", "@was rising", x=1150, y=640, size=28)]),
    {"type": "map", "labels": False, "kicker": "1 February 2021", "heading": "The military seizes power",
     "caption": "from the elected government",
     "lines": [L("77", evidence="ESTABLISHED", source="Reuters · AP, Feb 2021")]},
    {"type": "bars", "title": "+33% · nearly *×2*", "kicker": "Myanmar, after the coup",
     "panels": [{"title": "Land under poppy", "at": 0.3, "note": "estimate · hectares",
                 "bars": [{"label": "2021", "value": 30200, "display": "30,200 ha", "color": OPIUM, "at": 0.5},
                          {"label": "2022", "value": 40100, "display": "40,100 ha · +33%", "color": OPIUM, "at": "@by a third"}]},
                {"title": "Estimated opium", "at": "@estimated harvest", "note": "estimate · tonnes",
                 "bars": [{"label": "2021", "value": 423, "display": "423 t", "color": OPIUM, "at": "@estimated harvest"},
                          {"label": "2022", "value": 790, "display": "790 t · nearly ×2", "color": OPIUM, "at": "@nearly doubled"}]}],
     "overlays": [ov("tag", "‘economic, security and governance disruptions’ · Jeremy Douglas, UNODC, Jan 2023", "@disruptions",
                     tag="ATTRIBUTED", x=110, y=700, size=26)],
     "lines": [L("78", evidence="ESTIMATE", source="UNODC Myanmar Opium Survey 2022 (Jan 2023)")]},
    {"type": "bars", "title": "Largest, *2023–2025*", "kicker": "Estimated opium, 2023", "unit": "t",
     "bars": [{"label": "Myanmar", "value": 1080, "display": "1,080 t", "color": OPIUM, "at": 0.3},
              {"label": "Afghanistan", "value": 330, "display": "about 330 t", "color": OPIUM, "at": 0.7}],
     "callout": {"text": "UN ranking: largest producer", "bar": 0, "at": "@largest opium"},
     "lines": [L("79", evidence="ESTABLISHED", source="UNODC World Drug Report 2026 · UNODC Myanmar Opium Survey 2023")]},
    {"type": "map", "highlight": {"Shan": OPIUM}, "labels": ["Shan"], "kicker": "2026", "heading": "A split picture",
     "caption": "Shan State: 89% of Myanmar's poppy area",
     "overlays": [ov("chip", "58,100 ha · the most in more than 20 years", "@largest area", x=110, y=440, size=30),
                  ov("chip", "Land under poppy · Myanmar 58,100 ha · Afghanistan just over 43,000 ha", "@But Afghanistan",
                     x=110, y=510, size=28, w=760),
                  ov("chip", "Estimated opium · Afghanistan ≈ 1,466 t · Myanmar ≈ 980 t", "@rebounded", x=110, y=610, size=28, w=760)],
     "lines": [L("80", evidence="ESTIMATE",
                 source="Data: UNODC Myanmar Opium Survey 2026 · UNODC Afghanistan Opium Survey 2026")]},
    {"type": "bars", "title": "*349* tonnes seized", "kicker": "Methamphetamine seized, East and Southeast Asia", "unit": "t",
     "bars": [{"label": "2021", "value": 171.5, "display": "171.5 t", "color": METH, "at": 0.3},
              {"label": "2024", "value": 236, "display": "236 t", "color": METH, "at": 0.6},
              {"label": "2025", "value": 349, "display": "349 t · a record", "color": METH, "at": "@record"}],
     "callout": {"text": "+48% in a year", "bar": 2, "at": "@up almost"},
     "overlays": [ov("note", "seized, not produced", 0.8, x=120, y=690, size=28)],
     "lines": [L("81", evidence="ESTABLISHED", source="UNODC, Synthetic Drugs in East and Southeast Asia, June 2026")]},
    {"type": "reel", "first_trans": True, "shots": [
        ph("sez", size="150%", pos="60% 50%", zoom=[1.0, 1.06], caption=CAP("sez", "Golden Triangle Special Economic Zone, Laos · 25 Jul 2019")),
        ph("kapok", at="@casino towers", zoom=[1.0, 1.06],
           caption=CAP("kapok", "Kapok Star Hotel, Golden Triangle Special Economic Zone, Laos · 31 Oct 2024")),
        ph("signs", at="@economic zone", zoom=[1.0, 1.06],
           caption=CAP("signs", "Street signs in Lao, Chinese and English · Golden Triangle SEZ · 25 Jul 2019"))],
     "overlays": [ov("chip", "special economic zone: its own rules and low taxes for investors", "@economic zone+0.8", x=64, y=200),
                  ov("chip", "leased by Laos in 2007 · 99 years · to a Hong Kong-registered company", "@ninety-nine", x=64, y=270)],
     "lines": [L("82", evidence="ESTABLISHED", source="Lao government lease, 2007 · Laungaramsri 2017 · Garlick 2024")]},
    story([big("Sanctioned · *rejected*", size=110)],
          [L("83", evidence="ATTRIBUTED", source="US Treasury press release sm0272, 30 Jan 2018 · RFA, 5 Feb 2018")],
          bg={"src": IMG + "c_sez.jpg", "dim": .75},
          overlays=[ov("chip", "30 Jan 2018 · US Treasury sanctions · an official allegation, not a court finding", "@sanctioned",
                       x=120, y=560, size=30, w=820),
                    ov("chip", "The company rejected the allegations (RFA, 5 Feb 2018)", "@rejected", x=980, y=560, size=30, w=820),
                    ov("note", "Since 2011: joint China–Laos–Myanmar–Thailand Mekong patrols", "@rejected+1.5", x=120, y=690, size=24)]),
    {"type": "reel", "first_trans": True, "shots": [
        ph("bridge85", label="1985", caption=CAP("bridge85", "Mae Sai–Tachileik bridge · 1985")),
        ph("ciamap", at="@ended, but", size="450%", pos="88% 53%", label="1989", caption=CAP("ciamap", "Opium areas and routes")),
        ph("sez", at="@adapted", label="2019", caption=CAP("sez", "Golden Triangle SEZ, Laos · 25 Jul 2019"))],
     "overlays": [ov("text", "It *adapted*", "@adapted", pos="title", size=84)],
     "lines": [L("84")]},

    # ---------------------------------------------------------------- Chapter 7: Who built it?
    {"type": "view", "bg": {"src": IMG + "c_pano.jpg", "size": "auto 104%", "pan": ["20% 50%", "40% 50%"]},
     "kicker": "Chapter 7", "title": "Who *built* it?", "caption": CAP("pano", "Sop Ruak, Thailand · 30 Dec 2014"),
     "overlays": [ov("text", "Not one cartel.", "@one cartel", x=64, y=360, size=72),
                  ov("text", "Not one kingpin.", "@kingpin", x=64, y=450, size=72)],
     "lines": [L("85", evidence="ESTABLISHED (pattern)", source="McCoy · Lintner · UNODC · Crisis Group")], "chapter_label": "Who built it?"},
    {"type": "stick", "theme": "doodle", "title": "Many *builders*", "sky": "paper", "ground": 704, "paper": True, **ILL,
     "items": actors(["@colonial states", "@Cold War governments", "@armies", "@militias", "@traders", "@farmers",
                      "@foreign intelligence"]),
     "lines": [L("86", evidence="ESTABLISHED (pattern)", source="McCoy 1972 · Lintner 2000")]},
    {"type": "reel", "first_trans": True, "shots": [
        ph("patna", label="taxed", sub="1800s", caption=CAP("patna", "Opium factory, Patna, India · c. 1850")),
        {"src": ART + "lost_army.svg", "at": "@superpower", "fit": True, "size": "auto 94%", "pos": "50% 100%", "zoom": [1.0, 1.03], "label": "armed", "sub": "1951", **ILL},
        {"src": ART + "decision_card.svg", "at": "@let militias", "fit": True, "label": "allowed", "sub": "1963"}],
     "lines": [L("87", evidence="ESTABLISHED", source="Lintner 2000 · McCoy 1972 · Kaufman 2001")]},
    {"type": "stick", "theme": "doodle", "title": "Who got *paid*?", "sky": "paper", "ground": 704, "paper": True, **ILL,
     "items": [{"k": "man", "pose": "stand", "x": 300, "y": 700, "at": 0.2, "c": ARMED, "acc": ["hat"], "s": .75},
               {"k": "chip", "text": "armed groups", "x": 300, "y": 380, "at": "@armed groups", "c": "#ffffff"},
               {"k": "man", "pose": "stand", "x": 700, "y": 700, "at": 0.4, "c": GREY, "s": .75},
               {"k": "chip", "text": "traders", "x": 700, "y": 380, "at": "@traders", "c": "#ffffff"},
               {"k": "man", "pose": "stand", "x": 1100, "y": 700, "at": 0.6, "c": GREY, "acc": ["tie"], "s": .75},
               {"k": "chip", "text": "financiers", "x": 1100, "y": 380, "at": "@financiers", "c": "#ffffff"},
               *[{"k": "coin", "x": x + dx, "y": 700, "at": f"@profit+{i * .15:.2f}", "s": .5}
                 for i, (x, dx) in enumerate([(300, 110), (300, 160), (700, 110), (700, 160), (1100, 110), (1100, 160)])],
               {"k": "man", "pose": "sad", "x": 1580, "y": 700, "at": "@farmers", "c": GREY, "s": .75},
               {"k": "chip", "text": "farmers", "x": 1580, "y": 380, "at": "@farmers", "c": "#ffffff"},
               {"k": "coin", "x": 1680, "y": 700, "at": "@earned little", "s": .3}],
     "lines": [L("88", evidence="ATTRIBUTED", source="Lintner 2000, pp.4, 10–11")]},
    story([{"quote": "a *poverty* economy", "who": "Jeremy Douglas, UNODC, May 2021 (via VOA)"}],
          [L("89", evidence="ATTRIBUTED", source="VOA, May 2021 · UNODC Myanmar Opium Survey 2026")], qsize=90,
          overlays=[ov("chip", "food", "@for food", x=120, y=640, size=34),
                    ov("chip", "medicine", "@medical", x=320, y=640, size=34),
                    ov("chip", "debt", "@debts", x=600, y=640, size=34),
                    ov("chip", "displacement", "@drove people", x=780, y=640, size=34)]),
    {"type": "stick", "theme": "doodle", "title": "A regional *economy*", "sky": "paper", "ground": 704, "paper": True, **ILL,
     "items": actors([0] * 7, s=.5) + [
         {"k": "text", "text": "“empire”", "x": 960, "y": 320, "at": "@drug empire", "out": "@regional economy", "fs": 80},
         {"k": "text", "text": "= a regional economy", "x": 960, "y": 320, "at": "@regional economy", "fs": 70},
         {"k": "chip", "text": "war · political instability · power struggles", "x": 960, "y": 640, "at": "@seventy years", "c": "#ffffff"}],
     "lines": [L("90", evidence="OPINION")]},
    {"type": "world", "focus": [-170, -50, 190, 72], "zoom": 1.02,
     "markers": [{"lon": TRIPOINT[0], "lat": TRIPOINT[1], "label": "Golden Triangle", "color": "gold", "dx": 18, "at": 0.3}] + [
         {"lon": p[0], "lat": p[1], "label": n, "color": "white", "r": 8, "at": f"@decisions+{i * 1.2:.1f}"}
         for i, (n, p) in enumerate([("Washington", WASHINGTON), ("Beijing", BEIJING), ("Taipei", TAIPEI), ("Bangkok", BANGKOK),
                                      ("London", LONDON), ("Paris", PARIS)])],
     "arcs": [{"from": list(TRIPOINT), "to": list(p), "color": "white", "at": f"@decisions+{i * 1.2:.1f}"}
              for i, p in enumerate([WASHINGTON, BEIJING, TAIPEI, BANGKOK, LONDON, PARIS])],
     "overlays": [ov("note", "capitals whose decisions appear in this film", "@decisions", x=64, y=660, size=26)],
     "lines": [L("91", evidence="OPINION")]},
    {"type": "view", "bg": {"src": IMG + "c_pano.jpg", "size": "auto 104%", "pan": ["45% 50%", "60% 50%"]},
     "title": "An empire without an *emperor*", "size": 96,
     "lines": [L("92", evidence="OPINION", pause=1.0)]},
    story([big("Can it *end*?", size=130)], [L("93")],
          overlays=[ov("chip", "Can a drug economy built by war end while the war goes on?", "@our question", x=120, y=580, size=32),
                    ov("chip", "Tell us in the comments", "@ever end", x=120, y=650, size=32)]),
    {"type": "map", "highlight": {"Kachin": JADE, "Shan": OPIUM}, "labels": ["Kachin", "Shan"], "focus": [88.5, 8.6, 104.5, 31.2],
     "kicker": "Last episode · this episode", "heading": "Jade · opium",
     "markers": [mk(HPAKANT, "Hpakant (jade)", JADE)],
     "overlays": [ov("chip", "jade · Kachin State", "@jade from", x=110, y=460, size=32),
                  ov("chip", "opium · Shan State", "@in Shan State", x=110, y=530, size=32)],
     "lines": [L("94", evidence="ATTRIBUTED", source="Lintner 2000, p.9")]},
    {"type": "endcard", "kicker": "Next on Research Based Story", "title": "The Price of *Green*",
     "cta": "Tell us in the comments", "slots": {"video": "The Price of Green", "playlist": "Myanmar and the World"},
     "tag": {"tag": "OPINION", "text": "Different treasure, same pattern"}, "lines": [L("95")]},
]

SIMPLIFIED = [
    "G2 terrain: the Mekong is traced and Laos/Thailand are tinted; no dashed Golden Triangle outline (the chip says "
    "'no fixed border'); scene 5 keeps a note instead of field areas.",
    "G3 flat maps: routes and markers are cue-timed; the walking soldiers on the 1950 route are not drawn (a blue route "
    "with arrowheads instead).",
    "G5 board: three rows with a re-glow; no rail-specific board colours beyond the evidence tags.",
    "G6 scene 65: the two name cards return with the same badge; no animation between 59-61 and 65 (fade).",
    "G8 scene 80 keeps text chips over the map (panels are used in 78).",
    "G9 the KMT figures in 32 keep the 'hat' accessory (cap/pack are used in the Short); no plane prop (parachute.svg in 30).",
    "G11 one music bed with pauses and music_out; no sections and no sound effects.",
    "G13 paper fold is a cream fade in and out of each doodle scene, not a fold animation.",
    "G15 not built (optional).",
    "Scenes 86/88/90: the builders stand in a row with chips in two rows, not a ring (the ring is carousel slide 5).",
    "Scene 73 (and Short 3): no licensed coffee photo could be fetched, so a labelled doodle shows poppy giving way to coffee and tea (owner's instruction); c_coffee is not credited anywhere.",
    "Scene 3: the Buddha photo is captioned only as 'a Buddha statue sheltered by a naga serpent' because its location could not be confirmed.",
    "Scene 1-2 rings on the three banks dropped: the panorama pans across the whole scene, so fixed rings would drift off the banks, and the banks cannot be told apart reliably in this photo. The 3 countries are named on the terrain map that follows.",
]
