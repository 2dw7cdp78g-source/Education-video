"""Shorts pack 11: THE GOLDEN TRIANGLE, three vertical YouTube Shorts (1080x1920). Builds episode.json.

Companion to Episode 16 (episodes/16-golden-triangle): photos, art, narration (lines.SHORT_LINES, fact-checked as
SH1-SH3 in FACTCHECK.md) and the visual plan (VISUALS.md section 10.2) live there.

  short-golden-name      "Why Is It Called the Golden Triangle?"            (any time)
  short-cold-war         "How the Cold War Changed Myanmar's Borderlands"   (any time; stops before 1963)
  short-three-countries  "Three Countries, One Complicated Border"          (post after the documentary)

Build with:  python3 pipeline/build.py episodes/shorts-11-golden-triangle --only shorts
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
EP = HERE.parent / "16-golden-triangle"
sys.path.insert(0, str(EP))
from lines import SHORT_LINES, SHORT_TITLES  # noqa: E402
from story import (ART, BANGKOK, CN, GENGMA, GREY, IMG, KENGTUNG, KMT, LA, MM, MONGHSAT, OPIUM, RIVER, STATE, TACHILEIK,  # noqa: E402
                   TAIPEI, TH, TRIPOINT, US, YUNNAN_IN, CAP, QUOTE, big, cr, mk, ov, ph, rt, story, terrain, tl, value)
from photos import MISSING, say_fix, swap  # noqa: E402


def N(key, **kw):
    """A Shorts line from lines.SHORT_LINES, with its hand-broken Burmese."""
    en, say, my = SHORT_LINES[key]
    d = {"en": en, "my": " ".join(my.replace("|", " ").split()), "my_split": my}
    if say:
        d["say"] = say
    d.update(kw)
    return d


TRI_SRC = "Tourism Authority of Thailand · Sen 1991 · Map: RBS"


def tripoint(line, hook_chip=True):
    """Map T, vertical: Southeast Asia down to the tripoint, the Mekong traced, the three names on their banks."""
    return terrain([[100.3, 18.0, 0.32, 0, 0], [100.08, 20.35, 0.95, 38, 0]],
                   [line], cam_t=[0, "@meet"], dim=.3, dim_others=False, states={"Shan": MM}, draw_at="@Myanmar",
                   rivers=[{"name": "Mekong", "at": "@Myanmar", "width": 7}],
                   countries={"Laos": LA, "Thailand": TH}, countries_at="@Myanmar", country_opacity=.18, label_scale=1.5,
                   labels=[tl((99.6, 20.9), "Myanmar", "@Myanmar", kind="town", k=.9),
                           tl((100.75, 20.85), "Laos", "@Laos", kind="town", k=.9),
                           tl((99.9, 19.85), "Thailand", "@Thailand", kind="town", k=.9)],
                   overlays=[ov("chip", "Southeast Asia", "@Southeast Asia", y=250, size=40)] if hook_chip else [])


def ending(text, small, key):
    return story([big(text, small=small, size=80)], [N(key, pause=0.3)])


# ---------------------------------------------------------------- Short 1: Why is it called the Golden Triangle?
S1 = [
    {"type": "view", "bg": {"src": IMG + "c_pano.jpg", "size": "auto 100%", "pan": ["10% 50%", "60% 50%"]},
     "caption": CAP("pano", "Sop Ruak, Thailand · 30 Dec 2014"),
     "lines": [N("S1-1")]},
    tripoint(N("S1-2", evidence="ESTABLISHED", source=TRI_SRC)),
    {"type": "view", "bg": {"src": IMG + "c_ciamap.jpg", "size": "auto 220%", "pos": "77% 55%", "kb": "in"},
     "caption": CAP("ciamap", "Opium areas and routes"),
     "overlays": [ov("text", "Opium, for *decades*", 0.2, pos="title", size=84)],
     "lines": [N("S1-3", evidence="ESTABLISHED", source="UNODC · Lintner 2000")]},
    story([big("Paid in *gold*?", kick="The popular answer", size=130)],
          [N("S1-4", evidence="DISPUTED", source="a popular explanation")]),
    story([{"quote": "…for bars of pure gold, hence the area's *nickname*",
            "who": "Bertil Lintner, journalist · The Golden Triangle Opium Trade (2000), p.11"}],
          [N("S1-5", evidence="ATTRIBUTED", source="Lintner 2000, p.11")], qsize=QUOTE),
    story([{"img": IMG + "c_green.jpg", "years": "‘Golden Triangle’ comes into use", "title": "July *1971*",
            "ref": "Marshall Green, senior US diplomat for East Asia · " + cr("green")}],
          [N("S1-6", evidence="ESTABLISHED", source="Lintner, GIJN, 2022")], img_h=350),   # 128×175 original: at most 2×
    {"type": "map", "focus": [93, 16, 106, 27], "labels": False,
     "country_hl": {"Laos": LA, "Thailand": TH, "China": "#2a3038"},
     "heading": "Not grown in China", "caption": "the area the name described · schematic",
     "routes": [rt((97.8, 21.8), (102.0, 21.0), "gold", bend=0, at="@pointing out", arrow=False, travel=False),
                rt((102.0, 21.0), (100.0, 18.6), "gold", bend=0, at="@pointing out+0.6", arrow=False, travel=False),
                rt((100.0, 18.6), (97.8, 21.8), "gold", bend=0, at="@pointing out+1.2", arrow=False, travel=False)],
     "lines": [N("S1-7", evidence="ATTRIBUTED", source="Lintner, GIJN, 2022")]},
    {"type": "versus", "vs": False, "topic": "The same author, *twice*", "at": [0.2, "@corrected"], "card_h": 640,
     "head_colors": [GREY, GREY],
     "left": {"head": "2000 · Bertil Lintner", "text": "‘…hence the area's *nickname*’", "text_size": 50},
     "right": {"head": "2022 · the same author", "text": "‘that was *not* how and why the area got its name’", "text_size": 50},
     "lines": [N("S1-8", evidence="DISPUTED", source="Lintner 2000, p.11 · Lintner, GIJN, 2022")]},
    {"type": "view", "bg": {"src": IMG + "c_ciamap.jpg", "size": "auto 220%", "pos": "77% 55%", "kb": "in", "dim": .45},
     "title": "A Cold War *name*", "caption": CAP("ciamap", "Opium areas and routes"),
     "lines": [N("S1-9", evidence="OPINION", source="our reading of Lintner 2000 and 2022")]},
    ending("Which place name surprised *you*?", "Full story on RBS", "S1-10"),
]

# ---------------------------------------------------------------- Short 2: How the Cold War changed Myanmar's borderlands
S2 = [
    {"type": "world", "focus": [88, 8, 128, 42], "zoom": 1.0, "highlight": {"China": CN, "Taiwan": KMT, "Myanmar": MM},
     "hex": True,
     "arcs": [{"from": list(TAIPEI), "to": list(BANGKOK), "color": US, "at": 0.4},
              {"from": list(BANGKOK), "to": list(MONGHSAT), "color": US, "at": 1.4}],
     "lines": [N("S2-1")]},
    {"type": "map", "focus": [97, 19, 102.6, 24.5], "highlight": {"Shan": MM}, "labels": ["Shan"],
     "country_hl": {"Thailand": TH, "Laos": LA, "China": CN}, "rivers": ["Mekong"],
     "markers": [mk(KENGTUNG, "Kengtung", at="@crossed"), mk(TACHILEIK, "Tachileik", KMT, at="@Shan State")],
     "routes": [rt(YUNNAN_IN, KENGTUNG, KMT, bend=.15, at="@crossed", arrow=True),
                rt(KENGTUNG, TACHILEIK, KMT, bend=.15, at="@Shan State", arrow=True)],
     "overlays": [ov("chip", "around the start of 1950", 0.3, y=250, size=36),
                  ov("chip", "Shan State · eastern Myanmar", "@Shan State", y=320, size=36),
                  ov("chip", "Southeast Asia", "@Southeast Asia", y=390, size=36),
                  ov("note", "directions only, not exact routes", 0.6, y=1480, size=28)],
     "lines": [N("S2-2", evidence="ESTABLISHED", source="Lintner 2000, p.7 · Young 1970")]},
    {"type": "map", "focus": [96.5, 13, 104, 23], "highlight": {"Shan": MM}, "labels": False,
     "country_hl": {"Thailand": TH, "Laos": LA},
     "markers": [mk(BANGKOK, "Bangkok"), mk(MONGHSAT, "Mong Hsat", KMT, dx=-1)],
     "routes": [rt(BANGKOK, MONGHSAT, US, bend=.12, at="@flew in", dash=True)],
     "overlays": [ov("img", "", "@flew in+1", src=ART + "parachute.svg", x=760, y=420, w=200, frame=False),
                  ov("chip", "a secret airlift, from 1951", 0.3, y=250, size=36),
                  ov("chip", "Korean War, 1950–53", "@Korean War", y=320, size=36)],
     "lines": [N("S2-3", evidence="ESTABLISHED", source="Kaufman, The China Quarterly 166, 2001 · P.D. Scott")]},
    {"type": "stick", "theme": "doodle", "title": "Paid in *opium*", "sky": "paper", "paper": True, "reconstruction": "illustration",
     "items": [{"k": "hill", "x": 760, "y": 1110, "s": 1.1, "at": 0, "z": 1}, {"k": "hill", "x": 260, "y": 1110, "s": .9, "at": 0, "z": 1, "c": "#cfe3b3"},
               {"k": "man", "pose": "stand", "x": 420, "y": 1110, "at": 0.2, "c": KMT, "acc": ["cap", "pack"], "s": .8},
               {"k": "sign", "text": "tax", "x": 540, "y": 1110, "at": "@taxed opium", "fs": 40},
               {"k": "mule", "x": -300, "y": 1110, "to": [200, 1110], "dur": 2.5, "at": "@taxed opium", "s": .7},
               *[{"k": "poppy", "x": x, "y": 1110, "at": f"@several-fold+{i * .25:.2f}", "s": .8, "z": 2}
                 for i, x in enumerate([700, 850, 1000])],
               {"k": "chip", "text": "several-fold · estimates differ", "x": 540, "y": 760, "at": "@several-fold", "c": "#ffffff"}],
     "overlays": [ov("tag", "", "@several-fold", tag="DISPUTED", x=400, y=560, size=28)],
     "lines": [N("S2-4", evidence="ATTRIBUTED", source="McCoy 1972 · Lintner 2000")]},
    story([{"quote": "In these mountains, the only money is *opium*.", "small": "“…to buy guns you must have money.”",
            "who": "Gen. Duan Xiwen, KMT 5th Army, to the Weekend Telegraph (London), 10 Mar 1967"}],
          [N("S2-5", evidence="ESTABLISHED (quote verified)", source="Weekend Telegraph, 10 Mar 1967, via Lintner 2000 and McCoy 1972")],
          qsize=QUOTE),
    {"type": "bars", "kicker": "UN General Assembly · 23 April 1953", "title": "*59* – 0 – 1",
     "bars": [{"label": "In favour", "value": 59, "display": "59", "color": STATE, "at": "@fifty-nine"},
              {"label": "Against", "value": 0, "display": "0", "color": STATE, "at": "@to nothing"},
              {"label": "Abstained", "value": 1, "display": "1", "color": STATE, "at": "@to nothing+0.6"}],
     "overlays": [ov("note", "foreign forces: disarmed and interned, or leave", "@disarmed", y=1480, size=30)],
     "lines": [N("S2-6", evidence="ESTABLISHED", source="UN Digital Library, record 669592 (vote of 23 Apr 1953)")]},
    {"type": "world", "focus": [92, 8, 126, 34], "zoom": 1.0, "highlight": {"Taiwan": KMT}, "hex": True,
     "arcs": [{"from": list(MONGHSAT), "to": list(TAIPEI), "color": KMT, "at": "@flown out"}],
     "markers": [{"lon": TAIPEI[0], "lat": TAIPEI[1], "label": "Taiwan", "color": KMT, "at": "@flown out+1"},
                 {"lon": MONGHSAT[0], "lat": MONGHSAT[1], "label": "thousands stayed", "color": KMT, "dx": 18, "at": "@thousands more"}],
     "lines": [N("S2-7", evidence="ESTABLISHED", source="FRUS 1952–54 · Lintner 2000")]},
    story([big("A *foreign* army", small="Alfred McCoy and other historians", size=120)],
          [N("S2-8", evidence="ATTRIBUTED", source="McCoy 1972 · Lintner 2000")]),
    ending("Criminals, or the *Cold War*?", "Full story on RBS", "S2-9"),
]

# ---------------------------------------------------------------- Short 3: Three countries, one complicated border
S3 = [
    {"type": "view", "bg": {"src": IMG + "c_pano.jpg", "size": "auto 100%", "pan": ["15% 50%", "55% 50%"]},
     "caption": CAP("pano", "Sop Ruak, Thailand · 30 Dec 2014"),
     "lines": [N("S3-1")]},
    tripoint(N("S3-2", evidence="ESTABLISHED", source=TRI_SRC)),
    {"type": "stick", "theme": "doodle", "title": "Thailand", "sky": "paper", "paper": True, "reconstruction": "illustration",
     "items": [{"k": "hill", "x": 760, "y": 1110, "s": 1.1, "at": 0, "z": 1}, {"k": "hill", "x": 300, "y": 1110, "s": .9, "at": 0, "z": 1, "c": "#cfe3b3"},
               *[{"k": "poppy", "x": x, "y": 1110, "at": 0.2 + i * .2, "out": "@crop-replacement", "s": .7, "z": 2}
                 for i, x in enumerate([300, 540, 780])],
               *[{"k": "tree", "x": x, "y": 1110, "at": f"@crop-replacement+{i * .25:.2f}", "s": .42, "z": 3}
                 for i, x in enumerate([180, 360, 540, 720, 900])],
               {"k": "chip", "text": "coffee", "x": 330, "y": 860, "at": "@crop-replacement+0.4", "c": "#ffffff"},
               {"k": "chip", "text": "tea", "x": 750, "y": 860, "at": "@crop-replacement+0.8", "c": "#ffffff"}],
     "overlays": [
                  ov("chip", "1958: opium smoking banned", "@nineteen fifty-eight", y=520, size=36),
                  ov("chip", "very little poppy today (UN surveys)", "@surveys", y=590, size=36)],
     "lines": [N("S3-3", evidence="ESTABLISHED", source="UNODC surveys · Thai proclamation, 9 Dec 1958")]},
    {"type": "world", "focus": [92, 6, 116, 28], "zoom": 1.0, "hex": True,
     "highlight": {"Vietnam": "#5e5a7d", "Cambodia": "#5e5a7d", "Laos": LA}, "title": "Laos", "evidence_top": 840,   # five-line source: keep it clear of the subtitles
     "labels": [{"lon": 106.5, "lat": 14.0, "text": "French Indochina", "size": 34, "at": "@French Indochina"}],
     "overlays": [ov("text", "about *¼*", "@quarter", y=330, size=150, color=OPIUM),
                  ov("note", "of the colony's budget · early 1900s", "@quarter+0.5", y=510, size=34)],
     "lines": [N("S3-4", evidence="ESTABLISHED", source="Bulletin de la Société des Études Indochinoises (budgets, 1902–05)")]},
    {"type": "reel", "first_trans": False, "shots": [
        ph("sez", size="auto 100%", pos="60% 50%", caption=CAP("sez", "Golden Triangle Special Economic Zone, Laos · 2019")),
        ph("kapok", at="@#0+1.5", size="auto 100%", caption=CAP("kapok", "Kapok Star Hotel, Golden Triangle SEZ, Laos · 2024")),
        ph("signs", at="@#0+3", size="auto 100%", caption=CAP("signs", "Street signs, Golden Triangle SEZ, Laos · 2019"))],
     "overlays": [ov("chip", "leased to a Hong Kong-registered company", "@leased", y=250, size=32, w=960, out="@sanctioned"),
                  ov("chip", "2018 · sanctioned by the US Treasury · alleged drug, human and wildlife trafficking", "@sanctioned",
                     y=250, size=32, w=960),
                  ov("chip", "the company rejected the allegations", "@rejected", y=360, size=32, w=960)],
     "lines": [N("S3-5", evidence="ATTRIBUTED", source="US Treasury press release sm0272, 30 Jan 2018 · RFA, 5 Feb 2018")]},
    {"type": "map", "highlight": {"Shan": OPIUM}, "labels": ["Shan"],
     "overlays": [ov("text", "Myanmar", 0.1, y=200, size=84),
                  ov("chip", "fighting spread after the 2021 military takeover", "@fighting", y=320, size=34),
                  ov("chip", "58,100 ha · the most in 20+ years (2026)", "@largest area", y=390, size=34)],
     "lines": [N("S3-6", evidence="ESTIMATE", source="Data: UNODC Myanmar Opium Survey 2026")]},
    {"type": "map", "focus": [97.5, 18.5, 103.5, 24.5], "labels": False, "highlight": {"Shan": MM},
     "country_hl": {"China": CN, "Laos": LA, "Thailand": TH}, "rivers": ["Mekong"],
     "markers": [mk(TRIPOINT, "Golden Triangle", "gold", at=0.3)],
     "overlays": [ov("text", "China · 5 Oct 2011", "@In twenty eleven", y=200, size=76),
                  ov("chip", "13 Chinese sailors killed", "@thirteen", y=320, size=40),
                  ov("chip", "since Dec 2011: joint patrols · China · Laos · Myanmar · Thailand", "@Since then", y=400, size=32, w=960)],
     "lines": [N("S3-7", evidence="ESTABLISHED", source="Reuters · Bangkok Post (Oct–Dec 2011)", music_out=True)]},
    story([big("Can one country *fix* it?", small="Thailand · Laos · Myanmar · China · Full story on RBS", size=96)],
          [N("S3-8", pause=0.3)]),
]


def place_rail(sc):
    """As shorts-10: type, map and card scenes put the evidence rail lower (y 1000); bars put it under the title."""
    if sc["type"] == "bars":
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 350)
        sc.setdefault("rows_top", 520)
    elif sc["type"] == "versus":   # stacked cards fill the middle: the rail goes in one row under the title
        sc.setdefault("evidence_pos", "top")
        sc.setdefault("evidence_top", 410)
        sc.setdefault("card_top", 520)
    elif sc["type"] in ("story", "world", "terrain"):
        sc.setdefault("evidence_top", 1000)


S, OUT = [], []
META = [
    ("short-golden-name", "Named after *gold*?", S1,
     "Why is a drug region called the Golden Triangle? The popular answer is gold. The real story is a Cold War name. "
     "#GoldenTriangle #History #Myanmar"),
    ("short-cold-war", "A *secret* war", S2,
     "In 1950 a defeated Chinese army crossed into Myanmar's hills, supplied in secret by the CIA. What happened next? "
     "#ColdWar #History #Myanmar"),
    ("short-three-countries", "*3* countries · 1 river", S3,
     "Myanmar, Laos and Thailand meet on one river bend. They took very different paths. #GoldenTriangle #Mekong #Myanmar"),
]
for (sid, hook, scenes_, caption), title in zip(META, (SHORT_TITLES[1], SHORT_TITLES[2], SHORT_TITLES[3])):
    idx = []
    for sc in scenes_:
        place_rail(sc)
        idx.append(len(S))
        S.append(sc)
    OUT.append({"id": sid, "title": title, "hook": hook, "scenes": idx, "caption": caption,
                "hashtags": ["#GoldenTriangle", "#Myanmar", "#Documentary", "#ResearchBasedStory"],
                "endcard_title": "The Golden Triangle"})

S = swap(S)
for sc in S:
    for ln in sc["lines"]:
        say_fix(ln)
for o in OUT:
    w = sum(len(ln["en"].split()) for i in o["scenes"] for ln in S[i]["lines"])
    print(f"{o['id']}: {len(o['scenes'])} scenes, {w} words")

ep = {
    "id": "shorts-11-golden-triangle",
    "title": "Shorts pack 11: The Golden Triangle",
    "channel_html": "Research Based Story <b>· RBS</b>",
    "theme": "triangle",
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
    "subtitle_my_pack": 950, "subtitle_my_cross": 0.7,
    "subtitle_scale": 1.25,
    "subtitle_my_scale": 2.3,
    "subtitle_v_margins": [606, 400],
    "subtitle_my_top": 1338,   # as shorts-10: clear of the English line above
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.13,
                 "gap_scale": 0.5, "lead": 0.2,   # 1.13: owner allows Shorts up to 75 s (29 Dec 2026)
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": OUT,
    "sources": ["Every claim and its source: episodes/16-golden-triangle/FACTCHECK.md (SH1-SH3) and RESEARCH.md.",
                "Photos: Wikimedia Commons, each with its author and licence (episodes/16-golden-triangle/images/credits.json)."],
    "upload": {"titles": ["The Golden Triangle: three Shorts"], "description": "Three standalone Shorts. See the Shorts section for each caption.",
               "footer": "Narration: AI voice. Music: original. Photos: Wikimedia Commons, each with its author and licence. Drawings: RBS.",
               "tags": ["Golden Triangle", "Myanmar", "Laos", "Thailand", "Mekong", "opium", "Cold War", "documentary"],
               "hashtags": ["#GoldenTriangle", "#Myanmar", "#Documentary"]},
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
if MISSING:
    print(f"DRAFT: {len(MISSING)} photos missing, placeholders used: {', '.join(sorted(MISSING))}")
