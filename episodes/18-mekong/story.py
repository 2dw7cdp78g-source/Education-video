"""Episode 18, THE RIVER THAT CONNECTS SIX COUNTRIES (Who Controls the Mekong?): the documentary's scenes (16:9), the
three Shorts (9:16) and the stills, built from VISUALS.md (Creative Director, 30 Dec 2026).

Narration, spoken forms and Burmese phrases come from lines.py (generated from SCRIPT-DRAFT.md: final 30 Dec 2026, re-check
2 PASS); nothing here changes a spoken word. This file only decides what is on screen, when, and with which evidence tag.

Robust to script edits (owner direction, 30 Dec 2026, after the YouTube Studio analysis): the cold open, the CTA lines near
the end, the Shorts' first and last lines and the thumbnail texts may still change. So:
- a scene finds its narration by a FINGERPRINT (the opening words of the English line), never by the line number: lines.py
  renumbers every line when one is added, removed or moved (e.g. the CTA added as 106 on 30 Dec 2026);
- the cold open, the closing CTA lines and each Short's first and last lines are assembled from whatever lines.py holds,
  in its order, by keyword rules (COLD_RULES, tail(), short_scenes); a line that no rule knows gets a safe fallback visual
  (a CTA card when it asks to subscribe or comment, else a neutral river shot) and a warning;
- any line no scene claimed is inserted after its predecessor, so every line is used once and in order;
- a "@phrase" cue whose phrase is no longer in its scene's narration becomes a line-start cue, with a warning; "@#k" past
  the scene's last line is clamped. The build never stops on a re-worded line; Production reads the warnings
  (python3 episodes/18-mekong/story.py prints them) and re-times by hand if needed;
- thumbnail C is read from SCRIPT-DRAFT.md's thumbnail table (a 1-3 word option), else THUMB["C"].

Timing: "@phrase" in any "at"/"out" key is a cue the build resolves to seconds from the scene start (the phrase's position in
the spoken line, `say` first, else the English; case-insensitive); "@#k" is the start of the scene's k-th line, from 0.

Episode settings (make_episode.py, Production, VISUALS G14): theme "mekong" (G1; "pyu" until it exists), evidence_style
"rail", author_intro False, standard_outro False, music "orchestral" (episode 17's bed) at about -30 LUFS, the Burmese
subtitle settings of episodes 16-17, ai_voice speed 1.12.

Photos (VISUALS §7):
- the owner's crops images/o_<key>.jpg, 1170 px wide: contained with a blurred fill at about 1:1, never full-bleed; pushes
  of 1.06 at most (1.03 on the two photos with children).
- Faceless rule: o_fish_trader_boat is used ONLY as the face-blurred derivative o_fish_trader_boat_fb.jpg, and
  o_delta_cracked_field ONLY as the crop o_delta_cracked_field_crop.jpg (rows y >= 230, no face). Both originals are in
  NOT_ON_SCREEN. No photo of a person is ever shown with a quote: the three voices are drawn silhouettes labelled Illustration.
- Wikimedia Commons files (licences checked, FACTCHECK §4a): used only when downloaded and logged (have()); else the fallback.
- NASA blue-river pair (fact-check condition 1): the caption always carries both image dates (Landsat 8, 27 Jan 2015 and
  25 Jan 2020, near Huay Xai); "late 2019" is never given as the image date.
Drawings: art/ (RBS illustrations and diagrams, VISUALS §8, G8).
"""
import json
import re
import sys
from pathlib import Path

from lines import LINES, SHORT_LINES

HERE = Path(__file__).resolve().parent
IMG = str(HERE / "images") + "/"
ART = str(HERE / "art") + "/"
MAP = str((HERE.parent / "14-135-races" / "map").resolve())   # z8 relief of episode 14 (89.5-103°E, 8.6-29.2°N); G2: a wide Mekong relief
WARN = []                                                     # robustness warnings (python3 story.py prints them)

# ---------------------------------------------------------------- places (lon, lat), VISUALS §5.2 (approximate; Fact-check confirms)
PLATEAU = (93.5, 31.0)
XIAOWAN, MANWAN, DACHAOSHAN = (100.09, 24.70), (100.45, 24.62), (100.37, 24.03)
NUOZHADU, JINGHONG = (100.42, 22.65), (100.78, 22.00)
TRI_CN, TRI_TH = (101.15, 21.14), (100.08, 20.35)        # China-Myanmar-Laos and Myanmar-Laos-Thailand (Golden Triangle) tripoints
CHIANGRAI, TACHILEIK = (99.83, 19.91), (99.88, 20.43)
XAYABURI, VIENTIANE, NONGKHAI = (101.82, 19.25), (102.60, 17.97), (102.74, 17.88)
SAMBOR, PHNOMPENH, TONLESAP = (105.95, 12.78), (104.92, 11.56), (104.05, 12.85)
BENTRE, KIENGIANG, TIENGIANG, CAMAU, LONGAN = (106.38, 10.24), (105.10, 10.00), (106.20, 10.40), (105.15, 9.18), (106.20, 10.70)
SEA_MOUTH = (106.75, 9.65)
NAYPYITAW = (96.13, 19.76)
# the 12 Lancang dams, north to south (Mekong Dam Monitor; Ganlanba excluded, FACTCHECK C03); the seven northern ones are
# approximate: Fact-check snaps them to the river line before the render (G6)
DAMS12 = [("Wunonglong", (98.93, 27.33)), ("Lidi", (99.02, 27.20)), ("Tuoba", (99.10, 26.80)), ("Huangdeng", (99.12, 26.55)),
          ("Dahuaqiao", (99.17, 26.27)), ("Miaowei", (99.20, 25.85)), ("Gongguoqiao", (99.33, 25.58)), ("Xiaowan", XIAOWAN),
          ("Manwan", MANWAN), ("Dachaoshan", DACHAOSHAN), ("Nuozhadu", NUOZHADU), ("Jinghong", JINGHONG)]
NAMED_DAMS = {"Xiaowan": XIAOWAN, "Manwan": MANWAN, "Nuozhadu": NUOZHADU}
# side rivers from Shan State, drawn approximately (G6: real geometry); always with the note "drawn approximately"
KOK = [[98.95, 20.90], [99.36, 20.06], [99.83, 19.92], [100.08, 20.22]]
RUAK = [[99.60, 20.45], [99.89, 20.43], [100.08, 20.35]]
SAI = [[99.80, 20.60], [99.89, 20.44]]
# the Myanmar-Laos border reach of the Mekong (about 235 km, tripoint to tripoint), approximate polyline (G17)
BORDER = [[101.15, 21.14], [100.85, 21.05], [100.55, 20.85], [100.30, 20.60], [100.08, 20.35]]

# ---------------------------------------------------------------- colours, VISUALS §2.2 (fixed meaning for the whole film; no red)
GOLD = "#E3B04B"      # accent: highlighted words, the 2026 envelope and bookmark
WATER = "#6FC3DF"     # the river, water
SEDI = "#C8955A"      # sediment, mud (ochre)
BLUEG = "#5FD0C8"     # the blue-green river of 2019
FISH = "#7FD3B0"      # fish
POWER = "#F2C94C"     # electricity, megawatts
RAIN = "#9FB8D0"      # rain and climate
SALT = "#F3EEE4"      # salt water
DAMC = "#A7B3BF"      # dams and structures
GREY = "#8C98A4"      # unknown, "study only", not signed
# neutral country tints (never a villain colour)
CN, MM, LA, TH, KH, VN = "#8FA3D9", "#C9A66B", "#B9A3E8", "#E5A0B8", "#5FB3A1", "#A8C66C"
TINTS = {"China": CN, "Myanmar": MM, "Laos": LA, "Thailand": TH, "Cambodia": KH, "Vietnam": VN}

# ---------------------------------------------------------------- the owner's crops (captions: VISUALS §7.1; FACTCHECK §4b)
OCAP = {
    "river_high": "The Mekong at high water",
    "river_low_sandbars": "The same stretch at seasonal low water",
    "china_dam_aerial": "A hydropower dam on the upper Mekong (Lancang), China",
    "dam_laos_aerial": "A hydropower dam on the Mekong in Laos",
    "xayaburi_dam": "Xayaburi dam, Laos",
    "tonlesap_stilts": "Stilt houses on the Tonle Sap at low water",
    "floating_village": "A floating home on the Tonle Sap",
    "fisher_net": "A fisher casting a net",
    "fish_trader_boat_fb": "Carrying fish by longboat · face blurred",
    "delta_sunrise": "A Mekong Delta river at sunrise",
    "delta_rice_harvest": "Rice harvest in the Mekong Delta",
    "delta_islands": "Islands and shrimp ponds at a river mouth, Trà Vinh (now part of Vĩnh Long province)",
    "delta_dry_canal": "A nearly dry canal in the Mekong Delta",
    "delta_cracked_field_crop": "Drought in the Mekong Delta",
}
# Credits (BRIEF: "Photo via <site>" where the screenshot shows one, else "Photographer unknown").
OCREDIT = {"river_low_sandbars": "Photo via VOV", "china_dam_aerial": "Photo via rts.ch", "xayaburi_dam": "Photo via VietNamNet",
           "fisher_net": "Photo via seasia", "delta_sunrise": "Photo via visitsaigon", "delta_rice_harvest": "Photo via baovanhoa",
           "delta_islands": "Photo via Vietnam News", "delta_dry_canal": "Photo via moitruong",
           # G18 (caller decision, 30 Dec 2026): the site name on the screenshot is not legible ("vietnam…"), so the default
           # credit "Photographer unknown" applies (OCREDIT_DEFAULT)
           }
OCREDIT_DEFAULT = "Photographer unknown"
NOT_ON_SCREEN = {"fish_trader_boat", "delta_cracked_field"}    # identifiable faces: only the _fb / _crop derivatives (G7)
# background-size for a contained crop at about 1:1 in 16:9 (height / 1080); 9:16: full width
OSIZE = {"river_high": "auto 72%", "river_low_sandbars": "auto 61%", "china_dam_aerial": "auto 61%", "dam_laos_aerial": "auto 61%",
         "xayaburi_dam": "auto 68%", "tonlesap_stilts": "auto 70%", "floating_village": "auto 72%", "fisher_net": "auto 72%",
         "fish_trader_boat_fb": "auto 72%", "delta_sunrise": "auto 61%", "delta_rice_harvest": "auto 64%",
         "delta_islands": "auto 61%", "delta_dry_canal": "auto 72%", "delta_cracked_field_crop": "auto 54%"}
CHILDREN = {"floating_village", "tonlesap_stilts"}             # wide only, push 1.03 at most, never cropped in

# ---------------------------------------------------------------- Wikimedia Commons and NASA (FACTCHECK §4a: ✅; G11 downloads)
COMMONS = {
    "nuozhadu": ("Nuozhadu Dam, Yunnan, 2024", "CaiDie", "CC BY-SA 4.0"),
    "xayaburi_2011": ("Xayaburi dam site, 2011 (before construction)", "Prince Roy", "CC BY 2.0"),
    "kampong_khleang": ("Kampong Khleang, Tonle Sap, 2023", "Radek Kucharski", "CC BY 2.0"),
    "border_2025": ("The Mekong on the Myanmar–Laos border, 2025", "EmeraldRange", "CC0"),
    "nasa_2015": ("27 January 2015", "Lauren Dauphin, NASA Earth Observatory, using USGS Landsat data", "public domain"),
    "nasa_2020": ("25 January 2020", "Lauren Dauphin, NASA Earth Observatory, using USGS Landsat data", "public domain"),
}
# fact-check condition 1: both image dates, every time the pair is shown
NASA_CAP = ("Landsat 8 images, 27 Jan 2015 and 25 Jan 2020, near Huay Xai, Laos · "
            "Lauren Dauphin, NASA Earth Observatory, using USGS Landsat data")
_C = json.loads((HERE / "images" / "credits.json").read_text()) if (HERE / "images" / "credits.json").exists() else {}


def have(k):
    """A Commons/NASA file is used only when it has been downloaded (python3 -I, G11) and logged in images/credits.json."""
    return (HERE / "images" / f"c_{k}.jpg").exists() and f"c_{k}" in _C


NASA = have("nasa_2015") and have("nasa_2020")


def ocredit(k):
    return OCREDIT.get(k) or _C.get(f"o_{k}", {}).get("short") or OCREDIT_DEFAULT


def ocap(k):
    return f"{OCAP[k]} · {ocredit(k)}"


def ccap(k, text=None):
    t, author, lic = COMMONS[k]
    if lic == "public domain":
        return f"{text or t} · {author}"
    return f"{text or t} · Photo: {author} / {lic} (Wikimedia Commons)"


# ================================================================ robustness layer (see the docstring)
EN2K = {v[0]: k for k, v in LINES.items()}
ORDER = {k: i for i, k in enumerate(LINES)}
USED = set()


def _norm(t):
    return re.sub(r"[^a-z0-9 ]", "", t.lower().replace("’", "'"))


def find(fp, pool=None, used=None):
    """The key of the first unused line whose English starts with fp (else contains it); None if there is none."""
    pool = LINES if pool is None else pool
    used = USED if used is None else used
    f = _norm(fp)
    for mode in ("start", "in"):
        for k, (en, _s, _m) in pool.items():
            if k in used:
                continue
            n = _norm(en)
            if (n.startswith(f) if mode == "start" else f in n):
                return k
    return None


def _line(src, key, kw):
    en, say, my = src[key]
    d = {"en": en, "my": " ".join(my.replace("|", " ").split()), "my_split": my}
    if say:
        d["say"] = say
    d.update(kw)
    return d


def L(fp, **kw):
    """One documentary line found by its fingerprint (opening words). None when the line has gone (the scene drops it)."""
    k = find(fp)
    if k is None:
        WARN.append(f"line not found: {fp!r} (its scene drops it; re-check VISUALS)")
        return None
    USED.add(k)
    return _line(LINES, k, kw)


def LK(k, **kw):
    USED.add(k)
    return _line(LINES, k, kw)


def N(key, **kw):
    return _line(SHORT_LINES, key, kw)


def text_of(line):
    return " ".join(x for x in (line.get("say"), line["en"]) if x).lower()


CUE_KEYS = ("at", "out", "shrink_at", "split_at", "cam_t", "draw_at", "dim_at", "strike_at", "countries_at")


def _fix_cues(sc, tag):
    """Make every cue resolvable against the scene's own lines (mirrors build._cue_time)."""
    lines = sc.get("lines") or []
    texts = [text_of(l) for l in lines]
    n = len(lines)
    count = [0]

    def fix(c):
        if not (isinstance(c, str) and c.startswith("@")):
            return c
        m = re.match(r"^@(.*?)([+-]\d+(?:\.\d+)?)?$", c)
        body, off = m.group(1), m.group(2) or ""
        if body.startswith("#"):
            if int(body[1:]) < n:
                return c
            WARN.append(f"{tag}: cue {c!r} past the scene's last line, clamped")
            return f"@#{n - 1}{off}"
        if any(body.lower() in t for t in texts):
            return c
        count[0] += 1
        WARN.append(f"{tag}: cue phrase {body!r} not in the narration; placed by line start (re-time by hand)")
        return f"@#{min(n - 1, count[0] // 3)}+{0.6 * (count[0] % 3) + 0.4:.1f}"

    def walk(o):
        if isinstance(o, dict):
            for k, v in list(o.items()):
                if k == "lines":
                    continue
                if k in CUE_KEYS and isinstance(v, str):
                    o[k] = fix(v)
                elif k in CUE_KEYS and isinstance(v, list):
                    o[k] = [fix(x) for x in v]
                else:
                    walk(v)
        elif isinstance(o, list):
            for x in o:
                walk(x)
    walk(sc)
    for l in lines:
        if isinstance(l.get("bell"), str) and l["bell"].startswith("@") and l["bell"][1:].split("+")[0].lower() not in text_of(l):
            l["bell"] = "end"


def finish(scenes, src, fallback_fn, tag):
    """Drop missing lines and empty scenes, insert every unclaimed line after its predecessor, check the order, fix cues."""
    e2k = {v[0]: k for k, v in src.items()}
    order = {k: i for i, k in enumerate(src)}
    out = []
    for sc in scenes:
        if sc is None:
            continue
        sc["lines"] = [l for l in sc.get("lines", []) if l]
        if sc["lines"]:
            out.append(sc)
    claimed = {e2k[l["en"]] for sc in out for l in sc["lines"]}
    for k in [k for k in src if k not in claimed]:
        new = fallback_fn(_line(src, k, {}))
        prev = [i for i, sc in enumerate(out) if any(order[e2k[l["en"]]] < order[k] for l in sc["lines"])]
        out.insert(prev[-1] + 1 if prev else 0, new)
        WARN.append(f"{tag}: line {k} ({src[k][0][:48]}…) had no scene; fallback visual inserted")
    seq = [order[e2k[l["en"]]] for sc in out for l in sc["lines"]]
    if seq != sorted(seq):
        WARN.append(f"{tag}: lines out of order on screen; scenes re-sorted by their first line")
        out.sort(key=lambda sc: order[e2k[sc["lines"][0]["en"]]])
    for i, sc in enumerate(out):
        _fix_cues(sc, f"{tag} scene {i + 1}")
    return out


# ================================================================ helpers (as episode 17)
def own(k, v=False, **kw):
    """A reel shot of one owner crop: contained at about 1:1 over a blurred fill, a slow push, the exact caption."""
    assert k not in NOT_ON_SCREEN, k
    d = {"src": IMG + f"o_{k}.jpg", "fit": True, "size": "100% auto" if v else OSIZE.get(k, "auto 72%"),
         "pos": "50% 45%", "zoom": [1.0, 1.05], "caption": ocap(k)}
    d.update(kw)
    if k in CHILDREN:
        d["zoom"] = [d["zoom"][0], min(d["zoom"][1], 1.03)]
    if d.get("caption") is None:
        d.pop("caption")
    return d


def com(k, text=None, **kw):
    d = {"src": IMG + f"c_{k}.jpg", "fit": True, "zoom": [1.0, 1.05], "caption": ccap(k, text)}
    d.update(kw)
    if d.get("caption") is None:
        d.pop("caption")
    return d


def art(name, **kw):
    d = {"src": ART + f"{name}.svg", "fit": True, "zoom": [1.0, 1.04]}
    d.update(kw)
    return d


def pair(a, b, la, lb, **kw):
    """A labelled split of two shots (the twin river: same view, two seasons; never "before/after a dam")."""
    d = {"pair": [a, b], "labels": [la, lb]}
    d.update(kw)
    return d


def twin(la="High water", lb="Seasonal low water", **kw):
    return pair(own("river_high", size="auto 100%", caption=None, credit=ocredit("river_high")),
                own("river_low_sandbars", size="auto 100%", caption=None, credit=ocredit("river_low_sandbars")), la, lb, **kw)


def nasa_pair(v=False, **kw):
    """The NASA pair, always with both image dates (fact-check condition 1)."""
    return pair(com("nasa_2015", size="100% auto" if v else "auto 100%", caption=None),
                com("nasa_2020", size="100% auto" if v else "auto 100%", caption=None),
                "27 Jan 2015", "25 Jan 2020", caption=NASA_CAP, **kw)


def reel(shots, lines, **kw):
    d = {"type": "reel", "first_trans": False, "shots": shots, "lines": lines}
    d.update(kw)
    return d


def ov(kind, text="", at=0, **kw):
    d = {"kind": kind, "text": text, "at": at}
    d.update(kw)
    return d


def img(name, at, x, y, w, frame=False, **kw):
    d = {"kind": "img", "src": ART + f"{name}.svg", "at": at, "x": x, "y": y, "w": w, "frame": frame}
    d.update(kw)
    return d


def chapter(n, title, shot, lines, **kw):
    """Quick chapter card (owner direction): the title shrinks to the corner after 0.8 s while the chapter's first line runs."""
    d = {"type": "reel", "kicker": f"Chapter {n}", "title": title, "shrink_at": 0.8, "shots": [shot], "lines": lines,
         "first_trans": False}
    d.update(kw)
    return d


def chapter_ov(n, title, out=1.6):
    """A quick chapter title on a map scene (terrain): kicker + title, gone after 1.6 s."""
    return [ov("chip", f"Chapter {n}", 0, x=64, y=150, size=28, out=out), ov("text", title, 0, x=64, y=200, size=84, out=out)]


def story(beats, lines, **kw):
    d = {"type": "story", "items": beats, "lines": lines}
    if len(beats) > 1 and len(lines) > 1:
        d["reveal"] = True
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


def mk(p, name="", color=WATER, **kw):
    d = {"lon": p[0], "lat": p[1], "name": name, "color": color}
    d.update(kw)
    return d


def rt(a, b, color, **kw):
    d = {"from": list(a), "to": list(b), "color": color}
    d.update(kw)
    return d


def wm(p, label, color, at=0.3, **kw):
    d = {"lon": p[0], "lat": p[1], "label": label, "color": color, "at": at}
    d.update(kw)
    return d


def stamp(p, text, at, color=WATER, **kw):
    d = {"lon": p[0], "lat": p[1], "text": text, "at": at, "color": color}
    d.update(kw)
    return d


QUOTE = 70
ACCENT = "#B9791F"     # the doodles' highlight: deep amber instead of the doodle theme's red (no red in this film)
ILL = {"reconstruction": "illustration"}
GRAPHIC = "graphic · not a photo"
# G11: the NASA pair could not be fetched (nasa.gov is not reachable here and Commons has no copy), so the blue river is an RBS
# illustration of the colour change, labelled Illustration and captioned with the fact-check wording (both image dates)
RIBBON_CAP = ("Illustration of the colour change in NASA's Landsat 8 images, 27 Jan 2015 and 25 Jan 2020, near Huay Xai, Laos "
              "(Lauren Dauphin, NASA Earth Observatory, using USGS Landsat data) · not a satellite photo")


def ribbons(at, v=False):
    """The brown -> blue-green ribbon pair (Illustration): the same drawn reach, then the blue-green version wipes in."""
    return [art("ribbon_brown", caption=RIBBON_CAP, **ILL), art("ribbon_blue", at=at, cut="wipe", caption=RIBBON_CAP, **ILL)]
MAPSRC = "Map: RBS · borders and rivers: Natural Earth"
BASIN = [88.0, 5.0, 114.0, 34.5]          # the whole river, source to sea (flat map focus)
LOWER = [99.0, 8.3, 109.5, 22.5]          # the lower basin
DELTA = [104.3, 8.4, 107.2, 11.4]
LAKE = [102.6, 10.8, 106.6, 14.2]
NORTH = [96.5, 18.5, 103.5, 24.5]         # the border reach and Shan State


def flat(focus, lines, **kw):
    d = {"type": "map", "focus": focus, "labels": False, "neighbours": True, "rivers": ["Mekong"], "river_color": WATER,
         "country_hl": dict(TINTS), "country_opacity": .22, "lines": lines}
    d.update(kw)
    return d


def voice_card(place, quote_text, who, line, paraphrase=False):
    """A published voice: the words, the outlet, a drawn silhouette labelled Illustration; never a photo of a person."""
    q = quote(quote_text, who, **({"label": "paraphrase"} if paraphrase else {}))
    return story([q], [line], qsize=QUOTE,
                 overlays=[img(f"voice_{place}", 0.2, 1380, 200, 380, label="illustration", label_at=(0, -56)),
                           ov("note", "name withheld · drawn figure, not the person", 0.6, x=1330, y=640, size=22)])


def cta_card(line, v=False):
    """Any line that asks the viewer to act (subscribe, comment)."""
    t = line["en"].lower()
    if "subscrib" in t or "follow" in t:
        return story([big("Untold stories from *Southeast Asia*", size=90 if v else 100)], [line],
                     overlays=[img("icon_bell", 0.2, 440 if v else 1500, 1000 if v else 250, 200),
                               ov("chip", "Subscribe", 0.3, x=120, y=1150 if v else 660, size=44, color=GOLD)])
    if "comment" in t:
        return story([big("Can six countries share *one river*?", size=88 if v else 96)], [line],
                     overlays=[ov("chip", "Tell us in the comments", "@#0+0.8", x=120, y=1150 if v else 660, size=40)])
    return reel([own("river_high", v=v, zoom=[1.0, 1.04])], [line])


def fallback(line, v=False):
    t = line["en"].lower()
    if any(w in t for w in ("subscrib", "comment", "follow")):
        return cta_card(line, v)
    return reel([own("river_high", v=v, zoom=[1.0, 1.04])], [line])


# ================================================================ THE DOCUMENTARY (16:9)
# ------------------------------------------------------------ Cold open (built from lines.py in its order), VISUALS §4.1
# Owner direction: the first 30 s carry the strongest images (the twin river, a dam, the Tonle Sap reversal); a visual change
# every 1-2 s; the 2026 surprise is promised on screen well before 0:60 (the envelope, then the "2026" bookmark chip).
def c_imagine(l):
    return reel([own("river_high", zoom=[1.0, 1.06]),
                 own("fisher_net", at="@fishing grounds"),
                 own("floating_village", at="@your community"),
                 own("china_dam_aerial", at="@decisions made", cut="whip")],
                [l], overlays=[ov("text", "Decided *upstream*?", -0.6, pos="title", size=80)])


def c_twin(l):
    return reel([twin(cut="wipe")], [l],
                overlays=[ov("chip", "the same view · two seasons", 0.3, x=64, y=160, size=30),
                          ov("text", "*Millions* of people", "@millions", x=64, y=230, size=80)])


def c_six(l):
    return story([big("One river · *six* countries", size=104)], [l],
                 overlays=[img("river_line", 0, 120, 640, 1680),
                           *[img("pin_white", f"@Six countries+{i * .18:.2f}", 220 + i * 260, 590, 90) for i in range(6)],
                           ov("chip", "six different needs", "@different needs", x=120, y=200, size=34)])


def c_contrast(l):
    return reel([own("china_dam_aerial", zoom=[1.0, 1.05]),
                 art("tonlesap_reversal", at="@Downstream", **ILL),
                 own("tonlesap_stilts", at="@runs backwards+0.8"),
                 own("delta_islands", at="@delta is sinking", cut="whip")],
                [l], overlays=[ov("chip", "store water", "@store water", x=64, y=160, size=40, out="@Downstream"),
                               ov("text", "Runs *backwards*", "@runs backwards", x=64, y=160, size=90, out="@delta is sinking"),
                               ov("chip", "sinking", "@delta is sinking", x=64, y=160, size=40)])


def c_blue(l):
    sh = [nasa_pair()] if NASA else ribbons("@turned blue")
    return reel(sh, [l], overlays=[ov("text", "Muddy → *blue*", "@turned blue", x=64, y=160, size=90)]
                + ([ov("note", "satellite images", "@turned blue+0.4", x=64, y=290, size=24)] if NASA else []))


def c_signed(l):
    return story([big("Only *4* of 6 signed", size=110)], [l],
                 overlays=[img("river_line", 0, 120, 640, 1680),
                           *[img("pin_white" if i >= 2 else "pin_grey", 0, 220 + i * 260, 590, 90) for i in range(6)],
                           *[img("ring_white", f"@four of+{(i - 2) * .2:.1f}", 205 + i * 260, 572, 120) for i in range(2, 6)],
                           ov("chip", "the rules for sharing it", "@rules", x=120, y=200, size=34)])


def c_title(l):
    return reel([own("xayaburi_dam", zoom=[1.0, 1.06])], [l],
                overlays=[ov("text", "WHO CONTROLS|THE *MEKONG*?", 0, pos="title", size=104)])


def c_surprise(l):
    return story([big("A surprise in *2026*", size=104)], [l],
                 overlays=[img("envelope_sealed", "@surprise", 1300, 220, 420),
                           ov("chip", "from the smallest share of the basin", "@smallest share", x=120, y=600, size=32),
                           ov("chip", "coming up", "@surprise+0.8", x=120, y=670, size=30, color=GOLD)])


COLD_RULES = [   # (all keywords in the English line, builder); the first unused rule wins
    (("imagine",), c_imagine), (("million",), c_twin), (("one river",), c_six),
    (("upstream", "backwards"), c_contrast), (("blue",), c_blue), (("signed",), c_signed),
    (("who", "control"), c_title), (("surprise",), c_surprise), (("2026",), c_surprise)]


def cold_evidence(en):
    if "blue" in en:
        return {"evidence": "ESTABLISHED", "source": "NASA Earth Observatory, 2019 · National Geographic, 2020"}
    if "signed" in en:
        return {"evidence": "ESTABLISHED", "source": "1995 Mekong Agreement (Mekong River Commission)"}
    if "surprise" in en or "2026" in en:
        return {"evidence": "ESTABLISHED", "source": "basin shares: MRC 2005 · the 2026 deal: KPL, The Star, Stimson, July 2026"}
    if "backwards" in en or "sinking" in en:
        return {"evidence": "ESTABLISHED", "source": "Mekong Dam Monitor · MRC 2005 · Minderhoud et al. 2019"}
    return {}


def cold_open():
    stop = find("We will follow the river") or find("follow the river")
    keys = []
    for k in LINES:
        if k == stop:
            break
        keys.append(k)
    out, done = [], set()
    for k in keys:
        en = LINES[k][0].lower()
        b = next((b for kws, b in COLD_RULES if b not in done and all(w in en for w in kws)), None)
        line = LK(k, **cold_evidence(en))
        if b is None:
            out.append(fallback(line))
            WARN.append(f"cold open: line {k} matched no rule; fallback visual")
        else:
            done.add(b)
            out.append(b(line))
    if out:
        out[0]["cut_in"] = True
        out[0]["chapter_label"] = "Six countries, one river"
        if not any(o.get("pos") == "title" for o in out[0].get("overlays", [])):
            out[0].setdefault("overlays", []).append(ov("text", "Who controls *this river*?", -0.6, pos="title", size=80))
    return out


SCENES = cold_open()

# ------------------------------------------------------------ Promise
SCENES += [
    {"type": "stick", "theme": "doodle", "sky": "paper", "ground": 640, "paper": True, "accent": ACCENT, **ILL, "title": "Source to *sea*",
     "items": [{"k": "man", "pose": "stand", "x": 520 + i * 420, "y": 620, "s": .9, "at": a, "c": c, "acc": ["hat"], "faceless": True}
               for i, (c, a) in enumerate(((TH, "@a fisher in Thailand"), (KH, "@a fisher in Cambodia"), (VN, "@rice farmer")))]
              + [{"k": "chip", "text": t, "x": 520 + i * 420, "y": 420, "at": a, "c": "#ffffff"}
                 for i, (t, a) in enumerate((("fisher · Thailand", "@a fisher in Thailand"), ("fisher · Cambodia", "@a fisher in Cambodia"),
                                              ("rice farmer · Vietnam", "@rice farmer")))]
              + [{"k": "chip", "text": "names withheld · words from news reports", "x": 760, "y": 320, "at": "@published news", "c": "#ffffff"}],
     "overlays": [img("doodle_river", 0, 80, 650, 1760),
                  img("icon_fish", "@a fisher in Thailand", 600, 560, 80), img("icon_fish", "@a fisher in Cambodia", 1020, 560, 80),
                  img("icon_rice", "@rice farmer", 1440, 540, 80)],
     "lines": [L("We will follow the river", evidence="ATTRIBUTED", source="Voice of America 2021 · NPR 2019 · Al Jazeera 2020")],
     "chapter_label": "Promise"},
    {"type": "stick", "theme": "doodle", "sky": "paper", "ground": 640, "paper": True, "accent": ACCENT, **ILL, "title": "Who is to *blame*?",
     "items": [{"k": "scales", "x": 960, "y": 630, "s": 1.5, "at": 0.2},
               {"k": "chip", "text": "dams?", "x": 600, "y": 450, "at": "@who is to blame", "c": "#ffffff"},
               {"k": "chip", "text": "rain? climate?", "x": 1320, "y": 450, "at": "@who is to blame+0.4", "c": "#ffffff"}],
     "overlays": [ov("chip", "coming up · the 2026 surprise", "@#0+0.4", x=110, y=660, size=30, color=GOLD),
                  ov("chip", "coming up · why the river turned blue", "@#0+1.6", x=110, y=700, size=28)],
     "lines": [L("And we will weigh the evidence", evidence="DISPUTED", source="MRC 2021 · Stimson Center · Aalto University (Chapter 7)")]},
]

# ------------------------------------------------------------ Chapter 1: The River of Six Nations
SCENES += [
    {"type": "world", "focus": [-170, -50, 190, 72], "zoom": 1.10, "hex": True, "kicker": "Chapter 1", "title": "The River of *Six Nations*",
     "stamps": [stamp((31.0, 22.0), "Nile", "@about sixty"), stamp((22.0, 45.5), "Danube", "@about sixty+0.3"),
                stamp((-60.0, -3.5), "Amazon", "@about sixty+0.6"), stamp((70.0, 28.0), "Indus", "@about sixty+0.9"),
                stamp((88.5, 25.0), "Ganges–Brahmaputra", "@about sixty+1.2"), stamp((104.5, 15.5), "Mekong", "@shared by two", GOLD)],
     "overlays": [ov("text", "≈ *60%*", "@about sixty", x=64, y=600, size=110),
                  ov("note", "of the world's fresh water flows through shared basins", "@fresh water", x=64, y=730, size=26)],
     "lines": [L("According to UN-Water", evidence="ESTIMATE", source="UN-Water (‘60 per cent of the world's freshwater flows’)")],
     "chapter_label": "The River of Six Nations"},
    {"type": "view", "title": "A river *basin*", "size": 80,
     "overlays": [img("basin_diagram", 0.2, 1000, 200, 760, label="illustration", label_at=(0, -56)),
                  ov("note", "all the land that drains into one river", "@all the land", x=110, y=330, size=32),
                  ov("chip", "who decides?", "@who decides", x=110, y=640, size=40, color=GOLD)],
     "lines": [L("A river basin is all the land", evidence="ESTABLISHED")]},
    flat(BASIN, [L("The Mekong is one of the clearest tests", evidence="ESTABLISHED", source=MAPSRC + " · MRC 2005"),
                 L("In China it is called the Lancang", evidence="ESTABLISHED", source=MAPSRC)],
         country_hl={}, markers=[mk(PLATEAU, "Tibetan Plateau", GREY, at="@Tibetan Plateau"),
                                 mk(SEA_MOUTH, "the sea", WATER, at="@sea in Vietnam")],
         overlays=[ov("text", "One river · *six* countries", "@clearest tests", x=110, y=200, size=72, out="@#1"),
                   ov("note", "source: the Tibetan Plateau · mouth: the South China Sea", "@Tibetan Plateau", x=110, y=300, size=26, out="@#1"),
                   ov("text", "Lancang → *Mekong*", "@#1", x=110, y=200, size=80),
                   *[ov("chip", n, f"@{cue}", x=110, y=320 + i * 58, size=30, color=TINTS[n])
                     for i, (n, cue) in enumerate((("China", "called the Lancang"), ("Myanmar", "Myanmar, also"),
                                                   ("Thailand", "and Thailand"), ("Laos", "through Laos"),
                                                   ("Cambodia", "Cambodia"), ("Vietnam", "and Vietnam")))]]),
    {"type": "world", "focus": [60, -12, 150, 45], "zoom": 1.06, "hex": True,
     "highlight": {"Myanmar": MM, "India": GREY, "China": CN, "Thailand": TH},
     "markers": [wm((96.0, 21.0), "Myanmar (Burma)", MM, "@Myanmar is"), wm((79.0, 22.0), "India", GREY, "@between India"),
                 wm((103.0, 34.0), "China", CN, "@China"), wm((101.0, 15.0), "Thailand", TH, "@and Thailand")],
     "overlays": [ov("chip", "Southeast Asia", "@Southeast Asia", x=64, y=600, size=34)],
     "lines": [L("Myanmar is a country in Southeast Asia", evidence="ESTABLISHED", source=MAPSRC)]},
    flat(LOWER, [L("About 65 million people", evidence="ESTIMATE", source="Mekong River Commission (basin strategy 2016; factsheet 2025)"),
                 L("That commission is a body", evidence="ESTABLISHED", source="1995 Mekong Agreement · MRC")],
         country_hl={"Laos": LA, "Thailand": TH, "Cambodia": KH, "Vietnam": VN},
         overlays=[ov("text", "≈ *65 million*", "@#0", x=110, y=200, size=110, out="@#1"),
                   ov("note", "people in the lower basin (MRC)", "@#0+0.6", x=110, y=340, size=30, out="@#1"),
                   ov("chip", "most rely on the river", "@Most of them", x=110, y=400, size=30, out="@#1"),
                   ov("text", "The Mekong River *Commission*", "@#1", x=110, y=200, size=70),
                   ov("chip", "1995 · four lower countries", "@four lower", x=110, y=360, size=32),
                   ov("chip", "share information · consult", "@share information", x=110, y=420, size=32)]),
    reel([twin("Wet season", "Dry season"), art("flood_pulse", at="@called the flood pulse", **ILL)],
         [L("Every year, monsoon rains swell the river", evidence="ESTABLISHED", source="MRC 2005")],
         overlays=[ov("text", "The flood *pulse*", "@flood pulse", x=64, y=160, size=84),
                   img("icon_fish", "@fish,", 64, 560, 90), img("icon_tree", "@forests", 180, 560, 90),
                   img("icon_rice", "@farms", 296, 560, 90)]),
    {"type": "board", "title": "Six *needs*", "kicker": "from the same water",
     "rows": [{"tag": "ESTABLISHED", "text": "China · Laos: electricity (Thailand buys Lao power)", "at": "@China and Laos"},
              {"tag": "ESTABLISHED", "text": "Cambodia: fish", "at": "@Cambodia wants"},
              {"tag": "ESTABLISHED", "text": "Vietnam: fresh water and fertile mud", "at": "@Vietnam needs"}],
     "focus": [{"row": 0, "at": "@Thailand buys"}],
     "lines": [L("Each country wants something different", evidence="ESTABLISHED", source="FPRI 2024 · EGAT · FAO · GSO Vietnam")]},
    {"type": "map", "focus": NORTH, "labels": False, "neighbours": True, "rivers": ["Mekong"], "river_color": WATER,
     "country_hl": {"Myanmar": MM}, "country_opacity": .3, "highlight": {"Shan": MM},
     "overlays": [ov("text", "And *Myanmar*?", "@#0", x=110, y=200, size=96),
                  ov("chip", "small · easy to miss", "@small", x=110, y=340, size=34),
                  ov("chip", "we come back to it", "@come back", x=110, y=410, size=34, color=GOLD)],
     "lines": [L("And Myanmar? Its part of the story is small")]},
]

# ------------------------------------------------------------ Chapter 2: China's Upstream Advantage
SCENES += [
    terrain([[100.0, 23.0, 0.34, 10, 0], [100.2, 24.5, 0.38, 20, 0], [100.2, 24.0, 0.42, 28, 0]],
            [L("At the top of the river", evidence="ESTABLISHED", source=MAPSRC + " · elevation: AWS Terrain Tiles"),
             L("Since the 1990s, China has built 12", evidence="ESTABLISHED", source="Mekong Dam Monitor (Stimson Center), 2022–23")],
            cam_t=[0, "@Yunnan", "@#1+2"], dim=.25, dim_others=False, label_scale=1.3,
            countries={"China": CN, "Myanmar": MM, "Laos": LA}, countries_at="@southwest China", country_opacity=.14,
            rivers=[{"name": "Mekong", "at": "@the Lancang", "width": 7, "color": WATER}],
            areas=[{"center": list(p), "r_km": 7, "color": DAMC, "at": f"@twelve+{i * .15:.2f}"} for i, (_n, p) in enumerate(DAMS12)],
            labels=[tl((100.9, 25.6), "Yunnan province", "@Yunnan", k=.6)]
                   + [tl(p, n, "@Mekong Dam Monitor", kind="town", k=.8, color=DAMC) for n, p in NAMED_DAMS.items()],
            overlays=chapter_ov(2, "China's *Upstream* Advantage")
                     + [ov("text", "*12* large dams", "@#1", x=64, y=600, size=90),
                        ov("note", "dots: all 12, positions approximate · names: three of them", "@Mekong Dam Monitor", x=64, y=720, size=22)],
            chapter_label="China's Upstream Advantage"),
    reel([com("nuozhadu")] if have("nuozhadu") else [own("china_dam_aerial")],
         [L("Two of them, Xiaowan and Nuozhadu", evidence="ESTABLISHED", source="Mekong Dam Monitor (Stimson Center)")],
         overlays=[ov("text", "About *half*", "@about half", x=64, y=160, size=96),
                   ov("chip", "Xiaowan + Nuozhadu", "@Xiaowan", x=64, y=280, size=32),
                   ov("note", "of the usable reservoir storage in the whole basin", "@usable", x=64, y=340, size=26)]),
    story([big("Control over *when*", size=110)], [L("That gives China something", evidence="ESTABLISHED",
                                                    source="Mekong Dam Monitor · Räsänen et al. 2017")],
          overlays=[img("timing_dial", "@when much", 1250, 240, 400, label="illustration", label_at=(0, -56))]),
    {"type": "view", "title": "Water moved between *seasons*", "size": 70,
     "overlays": [img("flow_chart_before", 0.3, 1000, 220, 800, out="@raised the river"),
                  img("flow_chart_after", "@raised the river", 1000, 220, 800),
                  ov("chip", "dry season ↑", "@raised", x=110, y=380, size=34),
                  ov("chip", "wet season ↓", "@cut its wet", x=110, y=440, size=34),
                  ov("text", "Not *less* water", "@do not simply", x=110, y=540, size=60),
                  ov("note", "schematic, after Räsänen et al. 2017", 0.8, x=1000, y=700, size=22)],
     "lines": [L("A study from Finland's Aalto University", evidence="ESTABLISHED", source="Räsänen et al. 2017 (Aalto University)")]},
    story([quote("Store in the wet season, release when the river runs *low*", "China's position, as stated by its foreign ministry")],
          [L("China says that is a benefit", evidence="ATTRIBUTED", source="Ministry of Foreign Affairs of China, 2020")], qsize=QUOTE),
    {"type": "board", "title": "Sharing *data*", "kicker": "what China shares",
     "rows": [{"tag": "ESTABLISHED", "text": "since Oct 2020: water levels all year, 2 stations", "at": "@all year"},
              {"tag": "ATTRIBUTED", "text": "no routine public data on how the biggest dams are run", "at": "@#1+1.2"}],
     "overlays": [ov("chip", "Yunjinghong · Manan (Yunnan)", "@two stations", x=110, y=600, size=30),
                  ov("chip", "Stimson Center & IUCN, 2026", "@Stimson Center", x=110, y=660, size=28)],
     "lines": [L("Sharing water also means sharing data", evidence="ESTABLISHED", source="MRC, 22 Oct 2020 (Yunjinghong, Manan)"),
               L("A 2026 report by the Stimson Center", evidence="ATTRIBUTED", source="Stimson Center & IUCN, 2026")]},
    reel([own("china_dam_aerial", zoom=[1.0, 1.04]), own("dam_laos_aerial", at="@downstream", cut="whip")],
         [L("China holds the most stored water")],
         overlays=[ov("text", "A much *smaller* country", "@much smaller", x=64, y=160, size=70)]),
]

# ------------------------------------------------------------ Chapter 3: Laos, the Battery of Southeast Asia
SCENES += [
    chapter(3, "Laos, the *Battery* of Southeast Asia", own("dam_laos_aerial", zoom=[1.0, 1.05]),
            [L("Laos has no coastline", evidence="ESTABLISHED", source="FPRI 2024 · IHA 2016")],
            chapter_label="Laos, the Battery of Southeast Asia",
            overlays=[ov("chip", "no coastline", "@no coastline", x=64, y=560, size=32),
                      img("icon_battery", "@battery", 64, 620, 120),
                      ov("chip", "most of its power is exported", "@exported", x=200, y=640, size=30)]),
    {"type": "view", "title": "*Hydro*power", "size": 90,
     "overlays": [img("hydro_diagram", 0.2, 1000, 200, 760, label="illustration", label_at=(0, -56)),
                  ov("note", "water turns turbines · turbines make electricity", "@turning turbines", x=110, y=330, size=30)],
     "lines": [L("Hydropower is electricity made", evidence="ESTABLISHED")]},
    reel(([com("xayaburi_2011", zoom=[1.0, 1.04]), own("xayaburi_dam", at="@Xayaburi", cut="wipe")]
          if have("xayaburi_2011") else [own("xayaburi_dam")]),
         [L("In 2019, Laos opened the first dam", evidence="ESTABLISHED", source="RFA, 29 Oct 2019 · Straits Times")],
         overlays=[ov("text", "*First* on the lower main stream", "@first dam", x=64, y=160, size=64),
                   ov("chip", "2019 · Xayaburi", "@Xayaburi", x=64, y=270, size=34)]),
    {"type": "view", "title": "*Run-of-river*", "size": 90,
     "overlays": [img("runofriver_diagram", 0.2, 1000, 200, 760, label="illustration", label_at=(0, -56)),
                  ov("chip", "no whole season stored", "@does not store", x=110, y=330, size=32),
                  img("icon_fish", "@block fish", 110, 420, 90), img("icon_sediment", "@the mud", 220, 420, 90),
                  ov("note", "can still block fish and sediment · a fish pass and flushing are claimed; effects debated",
                     "@block fish", x=110, y=540, size=24)],
     "lines": [L("It is a run-of-river dam", evidence="ESTABLISHED", source="International Rivers · CH. Karnchang")]},
    reel([own("xayaburi_dam", zoom=[1.0, 1.05], pos="50% 50%")],
         [L("Xayaburi can produce", evidence="ESTABLISHED", source="CH. Karnchang · EGAT · Straits Times")],
         overlays=[ov("text", "*1,285* MW", "@produce", x=64, y=160, size=110, color=POWER),
                   ov("chip", "built: a Thai company", "@Thai company", x=64, y=300, size=30),
                   ov("chip", "financed: Thai banks", "@Thai banks", x=64, y=356, size=30),
                   ov("chip", "≈95% of its power → Thailand (EGAT)", "@buys about", x=64, y=412, size=30)]),
    flat([99.5, 13.5, 108.0, 22.5], [L("Who runs the wires", evidence="ESTABLISHED", source="RFA 2021 · The Diplomat 2024")],
         country_hl={"Laos": LA, "China": CN, "Thailand": TH},
         routes=[rt(XAYABURI, VIENTIANE, POWER, at="@high-voltage", dash=True, arrow=False, travel=True),
                 rt(VIENTIANE, (101.5, 15.5), POWER, at="@high-voltage+0.4", dash=True, arrow=True, travel=True)],
         overlays=[ov("text", "Who runs the *wires*?", "@#0", x=110, y=200, size=70),
                   img("pylon", "@wires", 110, 300, 160),
                   ov("chip", "majority-owned by China Southern Power Grid", "@majority-owned", x=110, y=480, size=28),
                   ov("chip", "25-year concession", "@concession", x=110, y=540, size=32),
                   ov("note", "lines schematic", "@high-voltage+1", x=110, y=600, size=22)]),
    flat([99.5, 14.5, 106.5, 21.5], [L("In 2021, a fisher in Nong Khai", evidence="ATTRIBUTED", source="Voice of America, 2021 · name withheld")],
         markers=[mk(NONGKHAI, "Nong Khai", TH, at=0.3)],
         overlays=[ov("text", "“Please don't build any more dams. *Enough* is enough.”", "@Please", x=110, y=200, size=58),
                   ov("note", "a fisher, Nong Khai, northeast Thailand · Voice of America, 2021 · name withheld", "@Please+0.4",
                      x=110, y=520, size=24),
                   img("voice_thai", 0.2, 110, 600, 160, label="illustration", label_at=(0, -40))]),
    reel([own("xayaburi_dam", zoom=[1.0, 1.03]), own("tonlesap_stilts", at="@In Cambodia", cut="whip")],
         [L("For Laos, the dams mean income")],
         overlays=[ov("text", "Something *strange*", "@strange", x=64, y=160, size=80)]),
]

# ------------------------------------------------------------ Chapter 4: Cambodia, the Disappearing Fish?
SCENES += [
    chapter(4, "Cambodia: the Disappearing *Fish*?", art("tonlesap_reversal", **ILL),
            [L("Every year, one river in Cambodia stops", evidence="ESTABLISHED", source="MRC 2005")],
            chapter_label="Cambodia, the Disappearing Fish?",
            overlays=[ov("text", "Flows *backwards*", "@flows backwards", x=64, y=560, size=80)]),
    flat(LAKE, [L("It is the Tonle Sap River", evidence="ESTABLISHED", source="Khmer Times 2018 · UNESCO 2021 · " + MAPSRC),
                L("In the wet season, the swollen Mekong", evidence="ESTABLISHED", source="MRC 2005"),
                L("When the Mekong falls", evidence="ESTABLISHED", source="MRC 2005")],
         country_hl={"Cambodia": KH},
         areas=[{"center": list(TONLESAP), "r_km": 45, "color": WATER, "label": "Tonle Sap (dry season)", "at": "@#0", "out": "@swells"},
                {"center": list(TONLESAP), "r_km": 85, "color": WATER, "label": "wet season · not to scale", "at": "@swells", "out": "@#2+1.5"},
                {"center": list(TONLESAP), "r_km": 45, "color": WATER, "label": None, "at": "@#2+1.5"}],
         markers=[mk(PHNOMPENH, "Phnom Penh", KH, at="@links the Mekong")],
         routes=[rt(PHNOMPENH, TONLESAP, WATER, at="@pushes water", arrow=True, travel=True, bend=.1),
                 rt(TONLESAP, PHNOMPENH, WATER, at="@flow turns", arrow=True, travel=True, bend=-.1)],
         overlays=[ov("text", "The *largest* lake in Southeast Asia", "@largest", x=110, y=200, size=62, out="@#1"),
                   ov("text", "Wet season: *into* the lake", "@#1", x=110, y=200, size=62, out="@#2"),
                   ov("text", "Dry season: *out* again", "@#2", x=110, y=200, size=62),
                   ov("note", "lake and river drawn schematically", 0.6, x=110, y=700, size=22)]),
    reel([own("fisher_net"), own("fish_trader_boat_fb", at="@three-quarters")],
         [L("And here, fish matter", evidence="ESTIMATE", source="2013 survey, via SEAFDEC country profile · IFReDI")],
         overlays=[ov("text", "≈ *3/4*", "@three-quarters", x=64, y=160, size=120, color=FISH),
                   ov("note", "of Cambodians' animal protein: fish and other water animals", "@three-quarters+0.4", x=64, y=310, size=26)]),
    {"type": "board", "title": "The reversal came *late*", "kicker": "Tonle Sap",
     "rows": [{"tag": "ESTABLISHED", "text": "2019 · late", "at": "@In twenty nineteen"},
              {"tag": "ESTABLISHED", "text": "2020 · late again", "at": "@again in"},
              {"tag": "ESTABLISHED", "text": "2020–21 · lowest inflow on record (MRC)", "at": "@#1"}],
     "lines": [L("In 2019, and again in 2020, the reversal came late", evidence="ESTABLISHED", source="Stimson 2019 · Reuters 2020"),
               L("In 2020 and 2021, the flow into the lake", evidence="ESTABLISHED", source="Mekong River Commission")]},
    voice_card("cambodia", "A year earlier: about *10 kg* of fish a day. Now: about a *third* of that.",
               "a fisher on the Tonle Sap · NPR, 9 Nov 2019 · paraphrase · name withheld",
               L("In 2019, a fisher on the Tonle Sap told NPR", evidence="ATTRIBUTED", source="NPR, 9 Nov 2019 (paraphrase)"),
               paraphrase=True),
    {"type": "versus", "vs": False, "topic": "Why?", "at": [0.3, "@Others"], "card_h": 330, "head_colors": [RAIN, DAMC],
     "left": {"head": "River commission", "text": "record-low *rainfall* first", "text_size": 50, "foot": "MRC, 2020"},
     "right": {"head": "Others", "text": "the *dams* upstream", "text_size": 50, "foot": "Stimson · Reuters"},
     "lines": [L("Why? The river commission blamed", evidence="DISPUTED", source="MRC 2020 · Reuters · Stimson")]},
    reel(([com("kampong_khleang"), own("floating_village", at="@sand mining")] if have("kampong_khleang")
          else [own("floating_village"), own("fisher_net", at="@sand mining")]),
         [L("Scientists and conservation groups say", evidence="ESTABLISHED", source="WWF · WCS · Chen et al. 2022 (Ambio)")],
         overlays=[ov("chip", t, f"@{c}", x=64, y=160 + i * 58, size=32) for i, (t, c) in enumerate(
             (("overfishing", "overfishing"), ("dams", "dams,"), ("sand mining", "sand mining"), ("lost forests", "lost forests"),
              ("a changing climate", "changing climate")))]),
    flat(LAKE, [L("In 2020, Cambodia put its own plans", evidence="ESTABLISHED", source="The Diplomat, 1 Dec 2023 · MERFI")],
         country_hl={"Cambodia": KH}, markers=[mk(SAMBOR, "Sambor (planned)", GREY, at="@on hold")],
         overlays=[ov("text", "On hold · *10 years*", "@on hold", x=110, y=200, size=72),
                   ov("chip", "2020 · reaffirmed 2023 by Prime Minister Hun Manet", "@reaffirmed", x=110, y=320, size=28)]),
    {"type": "versus", "vs": False, "topic": "Are the fish *disappearing*?", "at": [0.3, "@Catch figures"], "card_h": 330,
     "head_colors": [GREY, GREY],
     "left": {"head": "Catch figures", "text": "measured in *different* ways", "text_size": 48, "foot": "FiA · FAO (van Zalinge)"},
     "right": {"head": "Causes", "text": "*many*", "text_size": 60, "foot": "see the list"},
     "lines": [L("So are the fish disappearing", evidence="DISPUTED", source="Cambodia Fisheries Administration · van Zalinge (FAO)")]},
]

# ------------------------------------------------------------ Chapter 5: Vietnam's Sinking Delta
SCENES += [
    chapter(5, "Vietnam's Sinking *Delta*", own("delta_sunrise", zoom=[1.0, 1.05]),
            [L("Below Cambodia, in southern Vietnam", evidence="ESTABLISHED", source=MAPSRC)],
            chapter_label="Vietnam's Sinking Delta",
            overlays=[ov("chip", "delta: the flat land a river builds at the sea", "@flat land", x=64, y=560, size=30)]),
    reel([own("delta_rice_harvest")], [L("The Mekong Delta grows about half", evidence="ESTABLISHED", source="Tuoi Tre 2026 · GSO Vietnam")],
         overlays=[ov("text", "≈ *½* of Vietnam's rice", "@half", x=64, y=160, size=80),
                   ov("chip", "≈ 9 in 10 of its rice exports", "@nine in ten", x=64, y=280, size=34)]),
    {"type": "view", "title": "Only *82 cm*", "size": 110,
     "overlays": [img("ruler_82", "@very low", 1150, 160, 520, label="illustration", label_at=(0, -56)),
                  ov("note", "average height of the delta above sea level", "@above sea level", x=110, y=360, size=30)],
     "lines": [L("But it is very low", evidence="ESTABLISHED", source="Minderhoud et al. 2019")]},
    reel([own("delta_islands"), art("sediment_flow", at="@Rivers carry", **ILL)],
         [L("And it needs mud", evidence="ESTABLISHED")],
         overlays=[ov("text", "*Sediment*", "@sediment", x=64, y=160, size=96, color=SEDI),
                   ov("note", "the mud and sand that builds the land", "@mud and sand", x=64, y=280, size=30)]),
    reel([nasa_pair()] if NASA else ribbons("@blue-green"),
         [L("In late 2019, far upstream", evidence="ESTABLISHED", source="NASA Earth Observatory 2019 · National Geographic 2020")],
         overlays=[ov("text", "Brown → *blue-green*", "@blue-green", x=64, y=160, size=80, color=BLUEG),
                   ov("chip", "less sediment", "@much less", x=64, y=280, size=34)]
),
    story([big("Beautiful. A *bad* sign.", size=110)], [L("It looked beautiful", evidence="ATTRIBUTED",
                                                          source="experts quoted by National Geographic 2020 · RFA 2019")]),
    {"type": "versus", "vs": False, "topic": "Why *blue*?", "at": [0.3, "@Others pointed"], "card_h": 330,
     "head_colors": [DAMC, RAIN],
     "left": {"head": "Some", "text": "sediment *trapped* behind dams", "text_size": 46},
     "right": {"head": "Others", "text": "*drought* and low water", "text_size": 46},
     "lines": [L("Some blamed sediment trapped", evidence="DISPUTED", source="Stimson · MRC · NatGeo 2020")]},
    story([quote("The developer denied any *role*.", "Xayaburi Power Company, via RFA and Bangkok Post, 2019–20")],
          [L("The developer of the Xayaburi dam denied", evidence="ATTRIBUTED", source="RFA, 26 Dec 2019 · Bangkok Post")], qsize=QUOTE),
    # the three suspects, one scene each (a change every few seconds), then the summary board
    story([big("Where is the *mud* going?", size=100)], [L("So where is the mud going", evidence="ESTABLISHED")],
          overlays=[img("icon_dam", "@several suspects", 1100, 560, 120), img("icon_sand", "@several suspects+0.3", 1300, 560, 120),
                    img("icon_storm", "@several suspects+0.6", 1500, 560, 120)]),
    reel([own("dam_laos_aerial", zoom=[1.0, 1.05]), art("sediment_trap", at="@Models suggest", **ILL)],
         [L("First, dams trap sediment", evidence="ESTIMATE", source="Kondolf et al. 2014")],
         overlays=[ov("text", "Suspect 1: *dams*", "@#0", x=64, y=160, size=80),
                   ov("chip", "if every planned dam is built: nearly all trapped (models)", "@Models suggest", x=64, y=280, size=28)]),
    reel([art("sand_dredger", **ILL)],
         [L("Second, sand miners", evidence="ESTIMATE", source="Hackney et al. 2020 (Nature Sustainability)")],
         overlays=[ov("text", "Suspect 2: *sand mining*", "@#0", x=64, y=160, size=80),
                   ov("chip", "several times more dug out than arrives (one estimate)", "@several times", x=64, y=280, size=28)]),
    reel([art("storm_tracks", **ILL)],
         [L("Third, the weather", evidence="ATTRIBUTED", source="Darby et al. 2016 (Nature) · disputed by others")],
         overlays=[ov("text", "Suspect 3: *storms*", "@#0", x=64, y=160, size=80),
                   ov("tag", "one study · 1981–2005 · others disagree", "@journal Nature", tag="DISPUTED", x=64, y=280, size=28)]),
    {"type": "board", "title": "No single *villain*", "kicker": "three suspects, all real",
     "rows": [{"tag": "ESTIMATE", "text": "Dams", "at": 0.2}, {"tag": "ESTIMATE", "text": "Sand mining", "at": 0.5},
              {"tag": "DISPUTED", "text": "Storms", "at": 0.8}],
     "lines": [L("Three suspects, all real", evidence="OPINION", source="our summary of the studies above", pause=0.6)]},
    {"type": "view", "title": "Sinking *faster*", "size": 90,
     "overlays": [img("well_cutaway", 0.2, 1050, 180, 640, label="illustration", label_at=(0, -56)),
                  ov("chip", "a fourth problem: the land is sinking", "@#0", x=110, y=330, size=30, out="@#1"),
                  ov("chip", "pumping: ≈1 cm a year on average, over 2.5 cm in places (models)", "@pumping", x=110, y=390, size=26,
                     out="@#1"),
                  ov("chip", "land: ≈1 cm a year", "@#1", x=110, y=330, size=30),
                  ov("chip", "sea: a few mm a year", "@sea is rising", x=110, y=390, size=30),
                  ov("note", "pumping is not the only cause", "@not the only", x=110, y=460, size=28)],
     "lines": [L("And there is a fourth problem", evidence="ESTIMATE", source="Minderhoud et al. 2017; 2019"),
               L("That is faster than the sea is rising", evidence="ESTABLISHED", source="Minderhoud et al. 2019 · IPCC")]},
    flat(DELTA, [L("When the river runs low, seawater", evidence="ESTABLISHED", source="Viet Nam News 2020 · UN Viet Nam 2020 · ACAPS")],
         country_hl={"Vietnam": VN},
         routes=[rt((107.0, 9.2), (106.0, 10.1), SALT, at="@seawater", arrow=True, travel=True, bend=.05),
                 rt((106.8, 9.5), (105.9, 10.4), SALT, at="@seawater+0.4", arrow=True, travel=True, bend=.05)],
         markers=[mk(KIENGIANG, "Kiên Giang", SALT, at="@five delta"), mk(BENTRE, "Bến Tre", SALT, at="@five delta+0.2"),
                  mk(TIENGIANG, "Tiền Giang", SALT, at="@five delta+0.4"), mk(CAMAU, "Cà Mau", SALT, at="@five delta+0.6"),
                  mk(LONGAN, "Long An", SALT, at="@five delta+0.8")],
         overlays=[ov("text", "Salt *inland*", "@#0", x=110, y=200, size=90),
                   ov("chip", "2020 · 5 provinces declare emergencies", "@five delta", x=110, y=330, size=30),
                   ov("chip", "up to ≈110 km inland", "@inland", x=110, y=390, size=34),
                   ov("img", "", "@into the fields", src=IMG + "o_delta_dry_canal.jpg", x=110, y=450, w=360, h=220),
                   ov("img", "", "@declared", src=IMG + "o_delta_cracked_field_crop.jpg", x=490, y=450, w=300, h=220),
                   ov("caption", ocap("delta_dry_canal") + " | " + ocap("delta_cracked_field_crop"), "@into the fields", x=110, y=680),
                   ov("note", "provinces as they were in 2020 · arrows schematic", "@five delta+1", x=110, y=730, size=20)]),
    voice_card("vietnam", "“The river is *dead*.”", "a rice farmer, Bến Tre · Al Jazeera, 22 Apr 2020 · name withheld",
               L("A rice farmer in Bến Tre", evidence="ATTRIBUTED", source="Al Jazeera, 22 Apr 2020")),
    story([big("Upstream · weather · the *delta itself*", size=80)],
          [L("So the delta's troubles come from upstream", evidence="OPINION", source="our summary")],
          overlays=[ov("chip", "now: back upstream", "@back upstream", x=120, y=660, size=34, color=GOLD)]),
]

# ------------------------------------------------------------ Chapter 6: Myanmar's Hidden Corner, and THE REVEAL
_BORDER_ROUTE = {"coords": BORDER, "color": MM, "dash": False}
SCENES += [
    terrain([[100.5, 20.8, 0.30, 10, 0], [100.2, 21.0, 0.50, 28, 0], [100.6, 20.8, 0.56, 32, 0]],
            [L("Remember Myanmar? Its share", evidence="ESTABLISHED", source="MRC 2005 (another table: about 4%)"),
             L("Small, but not unimportant", evidence="ESTABLISHED", source="CIA World Factbook · 2026 reporting · " + MAPSRC)],
            cam_t=[0, "@Shan State", "@#1+1"], dim=.25, dim_others=False, label_scale=1.3,
            countries={"Myanmar": MM, "Laos": LA, "Thailand": TH, "China": CN}, countries_at="@#0+0.4", country_opacity=.16,
            states={"Shan": MM},
            rivers=[{"name": "Mekong", "at": 0, "width": 7, "color": WATER}],
            routes=[dict(_BORDER_ROUTE, at="@two hundred", mask_id=1801)],
            labels=[tl((98.6, 21.4), "Shan State", "@Shan State", k=.6), tl((102.3, 20.4), "Laos", "@#1", kind="town", k=1.0),
                    tl(TRI_TH, "Golden Triangle", "@#1+1.4", kind="town", k=.8)],
            overlays=chapter_ov(6, "Myanmar's Hidden *Corner*")
                     + [ov("text", "≈ *3%*", "@three percent", x=64, y=170, size=110, out="@#1"),
                        ov("text", "≈ *235 km* of border river", "@#1", x=64, y=190, size=72),
                        ov("note", "border reach approximate", "@two hundred+0.6", x=64, y=290, size=22)],
            chapter_label="Myanmar's Hidden Corner"),
    (reel([com("border_2025")], [L("Myanmar is not a member", evidence="ESTABLISHED", source="MRC (dialogue partners since 1996)")],
          overlays=[ov("chip", "not a member", "@not a member", x=64, y=160, size=32),
                    ov("chip", "dialogue partner since 1996, like China", "@like China", x=64, y=220, size=32)])
     if have("border_2025") else
     story([big("Dialogue *partner*", small="invited to talk · not bound by the treaty", size=110)],
           [L("Myanmar is not a member", evidence="ESTABLISHED", source="MRC (dialogue partners since 1996)")],
           overlays=[ov("chip", "not a member", "@not a member", x=120, y=600, size=32),
                     ov("chip", "since 1996, like China", "@like China", x=120, y=660, size=32)])),
    {"type": "map", "focus": [98.3, 19.4, 101.0, 21.4], "labels": False, "neighbours": True, "rivers": ["Mekong"],
     "river_color": WATER, "country_hl": {"Myanmar": MM, "Thailand": TH, "Laos": LA}, "country_opacity": .2,
     "routes": [{"from": KOK[0], "to": KOK[-1], "color": WATER, "at": "@the Kok", "arrow": True, "travel": True, "bend": .12},
                {"from": SAI[0], "to": RUAK[-1], "color": WATER, "at": "@the Sai", "arrow": True, "travel": True, "bend": .05}],
     "markers": [mk(CHIANGRAI, "Chiang Rai", TH, at="@Thai government"), mk(TACHILEIK, "Mae Sai · Tachileik", GREY, at="@the Sai"),
                 mk(TRI_TH, "", GOLD, at="@Mekong itself", icon=ART + "icon_warn.svg", icon_w=70)],
     "overlays": [ov("text", "*Arsenic* above safe limits", "@arsenic", x=110, y=200, size=64),
                  ov("chip", "Kok · Sai · points on the Mekong", "@the Kok", x=110, y=320, size=30),
                  ov("tag", "linked to unregulated mining upstream", "@#1", tag="ATTRIBUTED", x=110, y=390, size=28),
                  ov("note", "side rivers drawn approximately · Thai Pollution Control Department tests", "@#0+0.8", x=110, y=700, size=22)],
     "lines": [L("Myanmar also feeds the Mekong", evidence="ESTABLISHED", source="Thai Pollution Control Department, 2025–26 · Stimson · Mongabay"),
               L("Researchers and reporters link it", evidence="ATTRIBUTED", source="Stimson · Mongabay · NPR")]},
    story([value("1 Feb 2021", label="the military seizes power")],
          [L("Then there is politics", evidence="ESTABLISHED", source="UN · Reuters, 1 Feb 2021")]),
    story([value("April 2026", label="the former coup leader becomes president")],
          [L("In 2025 and 2026, the military held elections", evidence="ESTABLISHED (elections held; presidency)",
             source="UN Special Rapporteur Tom Andrews · UN High Commissioner Volker Türk · Human Rights Watch, Oct–Nov 2025")],
          overlays=[ov("tag", "warned beforehand: could not be free or fair", "@could not be free", tag="ATTRIBUTED", x=120, y=700, size=28)]),
    {"type": "world", "focus": [94, 12, 110, 26], "zoom": 1.04, "hex": True, "highlight": {"Myanmar": MM, "Laos": LA},
     "arcs": [{"from": list(NAYPYITAW), "to": list(VIENTIANE), "color": "#F3EEE4", "at": "@state visit"}],
     "markers": [wm(NAYPYITAW, "Naypyitaw", MM, 0.3), wm(VIENTIANE, "Vientiane", LA, "@to Laos")],
     "overlays": [ov("chip", "July 2026 · state visit", "@July", x=64, y=600, size=34)],
     "lines": [L("In July 2026, he made a state visit", evidence="ESTABLISHED", source="KPL (Lao news agency) · The Star, July 2026")]},
    terrain([[100.6, 20.8, 0.50, 26, 0], [100.6, 20.75, 0.56, 34, 0]],
            [L("During the visit, companies", evidence="ESTABLISHED", source="KPL · The Nation · Stimson Center, July 2026")],
            cam_t=[0, "@#0+3"], dim=.25, dim_others=False, label_scale=1.3,
            countries={"Myanmar": MM, "Laos": LA}, country_opacity=.16,
            rivers=[{"name": "Mekong", "at": 0, "width": 7, "color": WATER}],
            routes=[dict(_BORDER_ROUTE, at="@forms their border", color=GOLD, mask_id=1802)],
            overlays=[ov("chip", "4 July 2026", "@#0+0.4", x=64, y=520, size=32),
                      ov("text", "A deal to *study* a dam", "@study a dam", x=64, y=600, size=76),
                      ov("note", "no site chosen: the whole border reach is marked", "@forms their border+0.6", x=64, y=700, size=22)]),
    {"type": "bars", "title": "*More than twice* Xayaburi", "kicker": "The figure in the deal · an estimate; design not yet set",
     "scale_note": "To scale",
     "bars": [{"label": "Laos–Myanmar study, 2026", "value": 2790, "display": "up to 2,790 MW · STUDY ONLY", "color": "grey",
               "at": "@up to"},
              {"label": "Xayaburi (Laos)", "value": 1285, "display": "1,285 MW · operating since 2019", "color": POWER,
               "at": "@capacity of Xayaburi"}],
     "overlays": [ov("text", "*more than 2×*", "@more than twice", x=600, y=560, size=96),   # (the bars callout's leader line crossed the text)
                  ov("note", "our arithmetic: 2,790 ÷ 1,285 ≈ 2.2", "@more than twice+0.5", x=604, y=690, size=26)],
     "lines": [L("The figure in the deal", evidence="ESTABLISHED", source="KPL · SCMP, July 2026 · Xayaburi: CH. Karnchang")]},
    # THE REVEAL (VISUALS §9.2): the claim, attributed, then five bars grow in the 2.0 s pause; one bell
    {"type": "bars", "kicker": "Mainstream dams outside China · current designs", "scale_note": "To scale",
     "bars": [{"label": "Laos–Myanmar study, 2026", "value": 2790, "display": "up to 2,790 MW · STUDY ONLY", "color": "grey",
               "at": "@downstream of China+1.4"},
              {"label": "Sambor (Cambodia)", "value": 2600, "display": "2,600 MW · on hold to 2030", "color": "slate",
               "at": "@downstream of China+1.65"},
              {"label": "Ban Koum (Laos–Thailand)", "value": 1872, "display": "≈1,872 MW · planned", "color": "slate",
               "at": "@downstream of China+1.9"},
              {"label": "Luang Prabang (Laos)", "value": 1460, "display": "1,460 MW · under construction", "color": "slate",
               "at": "@downstream of China+2.15"},
              {"label": "Xayaburi (Laos)", "value": 1285, "display": "1,285 MW · operating since 2019", "color": POWER,
               "at": "@downstream of China+2.4"}],
     "rows_at": "@downstream of China+1.3",   # the empty tracks stay hidden behind the quote
     "overlays": [
                  ov("text", "according to *analysts*", "@#0", x=110, y=150, size=60, out="@downstream of China+1.4"),
                  ov("text", "Larger than any other dam *built or now planned* on the Mekong downstream of China", "@larger",
                     x=110, y=240, size=60, out="@downstream of China+1.4"),
                  ov("note", "Bangkok Post · South China Morning Post · Brian Eyler, Stimson Center · July 2026", "@larger+0.6",
                     x=110, y=560, size=24, out="@downstream of China+1.4"),
                  ov("note", "Analysts: larger than any other dam built or planned downstream of China", "@downstream of China+1.4",
                     x=110, y=96, size=30),
                  ov("chip", "from the country with ≈3% of the basin", "@#1+0.6", x=1440, y=330, size=28, color=GOLD),
                  img("envelope_open", "@#1", 1500, 120, 220)],
     "lines": [L("According to analysts, it would be larger", evidence="ATTRIBUTED",
                 source="Bangkok Post · SCMP · Brian Eyler, Stimson Center, July 2026", pause=2.0, bell="end"),
               L("So that was 2026's surprise", evidence="ESTABLISHED", source="MRC 2005 (about 3%)")]},
    story([quote("“a total *surprise*”", "Brian Eyler, Stimson Center, July 2026")],
          [L("Brian Eyler of the Stimson Center", evidence="ATTRIBUTED", source="Stimson Center, July 2026")], qsize=90),
    {"type": "board", "title": "Only a *study*", "kicker": "planned: 34 months",
     "rows": [{"tag": "ESTABLISHED", "text": "Site: none yet", "at": "@no site"},
              {"tag": "ESTABLISHED", "text": "Design: none yet", "at": "@no design"},
              {"tag": "ESTABLISHED", "text": "Buyer: none yet", "at": "@no buyer"}],
     "lines": [L("But it is only a study", evidence="ESTABLISHED", source="KPL · Gridwatch, July 2026")]},
    {"type": "versus", "vs": False, "topic": "The *1995* rules", "at": [0.3, "@Myanmar is not bound"], "card_h": 330,
     "head_colors": [LA, MM],
     "left": {"head": "Laos", "text": "*inside* the rules", "text_size": 56, "foot": "signed 1995"},
     "right": {"head": "Myanmar", "text": "*outside*", "text_size": 56, "foot": "dialogue partner"},
     "lines": [L("And Myanmar is not bound by the 1995", evidence="ESTABLISHED", source="1995 Mekong Agreement · MRC")]},
    story([big("“More a political *stunt*”", small="critics quoted by the South China Morning Post, July 2026", size=96)],
          [L("Critics quoted by the Hong Kong", evidence="OPINION", source="critics quoted by SCMP, July 2026")]),
    flat(BASIN, [L("If it were built, Stimson's analysts", evidence="ATTRIBUTED", source="Stimson Center, July 2026")],
         country_hl={"Cambodia": KH, "Vietnam": VN},
         routes=[rt(TRI_TH, TONLESAP, SEDI, at="@trapping sediment", dash=True, travel=True, bend=.08),
                 rt(TRI_TH, SEA_MOUTH, FISH, at="@migrating fish", dash=True, travel=True, bend=.12)],
         markers=[mk(TONLESAP, "Cambodia's lake", KH, at="@Cambodia's lake"), mk(SEA_MOUTH, "Vietnam's delta", VN, at="@Vietnam's delta")],
         overlays=[ov("text", "*If* it were built", "@#0", x=110, y=200, size=80),
                   ov("chip", "sediment", "@trapping sediment", x=110, y=320, size=34, color=SEDI),
                   ov("chip", "migrating fish", "@migrating fish", x=110, y=380, size=34, color=FISH)]),
    flat(NORTH, [L("It raises a question the 1995 rules", evidence="OPINION", source="our reading")],
         country_hl={"Laos": LA, "Myanmar": MM},
         routes=[{"from": BORDER[0], "to": BORDER[-1], "color": GOLD, "at": "@border", "arrow": False, "travel": False, "bend": .05}],
         overlays=[ov("text", "Inside the rules | *outside* them", "@#0", x=110, y=200, size=60),
                   ov("chip", "Laos: inside", "@inside the rules", x=110, y=380, size=32),
                   ov("chip", "Myanmar: outside", "@outside them", x=110, y=440, size=32),
                   ov("note", "a dam on the border between them: the rules were not written for this", "@border", x=110, y=520, size=24)]),
]

# ------------------------------------------------------------ Chapter 7: The Rules and the Blame
SCENES += [
    chapter(7, "The Rules and the *Blame*", art("treaty_doc", **ILL),
            [L("So what are the rules", evidence="ESTABLISHED", source="1995 Mekong Agreement, Article 5")],
            chapter_label="The Rules and the Blame",
            overlays=[ov("text", "“reasonable and *equitable*”", "@reasonable", x=64, y=560, size=64)]),
    story([big("Consult · *no veto*", size=120)], [L("A country planning a dam", evidence="ESTABLISHED", source="1995 Agreement · MRC")],
          overlays=[ov("chip", "consult the others", "@consult", x=120, y=600, size=34),
                    ov("chip", "no permission needed", "@permission", x=120, y=660, size=34)]),
    flat(BASIN, [L("China and Myanmar never signed", evidence="ATTRIBUTED", source="The Nation (MRC) · MRC")],
         country_hl={"Laos": LA, "Thailand": TH, "Cambodia": KH, "Vietnam": VN, "China": GREY, "Myanmar": GREY},
         overlays=[ov("text", "*Never* signed", "@never signed", x=110, y=200, size=90),
                   ov("chip", "China · Myanmar: dialogue partners", "@dialogue partner", x=110, y=320, size=30)]),
    {"type": "world", "focus": [94, 6, 112, 30], "zoom": 1.04, "hex": True, "highlight": dict(TINTS),
     "overlays": [ov("text", "Lancang–Mekong *Cooperation*", "@own forum", x=64, y=160, size=70),
                  ov("chip", "2016 · China + all five downstream", "@all five", x=64, y=280, size=32),
                  ov("chip", "Myanmar included", "@Myanmar included", x=64, y=340, size=32)],
     "lines": [L("In 2016, China launched its own forum", evidence="ESTABLISHED", source="PRC MFA 2016 · CGTN")]},
    {"type": "versus", "vs": False, "topic": "Lancang–Mekong *Cooperation*", "at": [0.3, "@Critics see"], "card_h": 330,
     "head_colors": [CN, GREY],
     "left": {"head": "China", "text": "practical, *results*-oriented", "text_size": 48, "foot": "PRC foreign ministry"},
     "right": {"head": "Critics", "text": "China sets the *agenda*", "text_size": 48, "foot": "The Diplomat 2018 · ISEAS"},
     "lines": [L("China calls it practical", evidence="OPINION", source="PRC MFA · The Diplomat 2018 · ISEAS")]},
    reel([own("river_low_sandbars", zoom=[1.0, 1.05])],
         [L("Both systems faced a hard test", evidence="ESTABLISHED", source="MRC 2019 · Reuters · AFP · Thai PBS")],
         overlays=[ov("text", "*2019*: the lowest levels", "@hard test", x=64, y=160, size=80),
                   ov("chip", "at some stations, on the commission's record", "@some stations", x=64, y=280, size=30),
                   ov("note", "photo: seasonal low water, not dated to 2019", 0.6, x=64, y=340, size=24)]),
    {"type": "versus", "vs": False, "topic": "Who is to *blame* for 2019?", "at": [0.3, "@China rejected"], "card_h": 330,
     "head_colors": [GREY, CN],
     "left": {"head": "US-funded study, 2020", "text": "dams held water *back*", "text_size": 46, "foot": "Eyes on Earth"},
     "right": {"head": "China", "text": "drought · low rain · *El Niño*", "text_size": 46, "foot": "Tsinghua University & IWHR"},
     "lines": [L("In 2020, a study funded through", evidence="DISPUTED", source="Eyes on Earth for the Mekong Water Data Initiative, 2020"),
               L("China rejected the study", evidence="DISPUTED", source="PRC MFA 2020 · Tsinghua University & IWHR 2020")]},
    {"type": "board", "title": "Then the *referees*", "kicker": "low flows, 2019–21",
     "rows": [{"tag": "ATTRIBUTED", "text": "River commission: dams “not the primary driver”", "at": "@primary driver"},
              {"tag": "ATTRIBUTED", "text": "River commission: worsening climate + unusually low rain", "at": "@combination"},
              {"tag": "ATTRIBUTED", "text": "Stimson Center: lack of rain “the core driver”", "at": "@core driver"}],
     "lines": [L("Then the river commission studied", evidence="ATTRIBUTED", source="MRC low-flow study, 2021"),
               L("The Stimson Center, which monitors", evidence="ATTRIBUTED", source="Stimson Center, 2021")]},
    {"type": "stick", "theme": "doodle", "sky": "paper", "ground": 640, "paper": True, "accent": ACCENT, **ILL, "title": "Both can be *true*",
     "items": [{"k": "scales", "x": 960, "y": 630, "s": 1.5, "at": 0.2},
               {"k": "chip", "text": "dams made dry years worse", "x": 760, "y": 340, "at": "@still made", "c": "#ffffff"},
               {"k": "chip", "text": "the rain failed", "x": 520, "y": 470, "at": "@rain failed", "c": "#ffffff"},
               {"k": "chip", "text": "the dams shaped the rest", "x": 1380, "y": 470, "at": "@dams shaped", "c": "#ffffff"}],
     "lines": [L("But researchers who track the dams", evidence="DISPUTED", source="Aalto University · Mekong Dam Monitor"),
               L("So both can be true", evidence="OPINION", source="our reading", pause=0.8)]},
    story([big("Without shared *data*…", size=110)], [L("And the fight over blame", evidence="OPINION", source="our reading")],
          overlays=[ov("chip", "every side tells its own story", "@own story", x=120, y=660, size=34)]),
]

# ------------------------------------------------------------ Chapter 8: Who Controls the Mekong? (then the tail, built from lines.py)
SCENES += [
    chapter(8, "Who Controls the *Mekong*?", own("river_high", zoom=[1.0, 1.05]),
            [L("So, who controls the Mekong")], chapter_label="Who Controls the Mekong?"),
    flat(BASIN, [L("No single country does", evidence="ESTABLISHED", source="Mekong Dam Monitor · Stimson & IUCN 2026"),
                 L("Laos sells the river's power", evidence="ESTABLISHED"),
                 L("And the rules bind only four", evidence="ESTABLISHED", source="1995 Mekong Agreement")],
         overlays=[ov("chip", "China: stored water · information", "@#0", x=110, y=200, size=30, color=CN),
                   ov("chip", "Laos: sells power", "@#1", x=110, y=260, size=30, color=LA),
                   ov("chip", "Thailand: buys it", "@Thailand buys", x=110, y=320, size=30, color=TH),
                   ov("chip", "Cambodia · Vietnam: live with what reaches them", "@live with", x=110, y=380, size=30, color=KH),
                   ov("chip", "rules: 4 of 6 · no veto", "@#2", x=110, y=440, size=30, color=GOLD)]),
    {"type": "stick", "theme": "doodle", "sky": "paper", "ground": 640, "paper": True, "accent": ACCENT, **ILL, "title": "No treaty *signed*",
     "items": [{"k": "man", "pose": "stand", "x": 520 + i * 420, "y": 620, "s": .9, "at": 0.2 + i * .3, "c": c, "acc": ["hat"], "faceless": True}
               for i, c in enumerate((TH, KH, VN))]
              + [{"k": "chip", "text": t, "x": 520 + i * 420, "y": 420, "at": a, "c": "#ffffff"}
                 for i, (t, a) in enumerate((("“enough is enough”", "@enough is enough"), ("catch fallen", "@catch had fallen"),
                                              ("“the river is dead”", "@river is dead")))],
     "overlays": [img("doodle_river", 0, 80, 650, 1760),
                  ov("note", "VOA 2021 · NPR 2019 · Al Jazeera 2020 · names withheld", 0.6, x=110, y=300, size=24)],
     "lines": [L("And the three people we met", evidence="ATTRIBUTED", source="Voice of America 2021 · NPR 2019 · Al Jazeera 2020",
                 pause=1.0)]},
    reel([own("river_high", zoom=[1.0, 1.05]), own("delta_sunrise", at="@everyone downstream")],
         [L("In our view, no one controls", evidence="OPINION", source="our view")],
         overlays=[ov("text", "No one controls it *alone*", "@alone", x=64, y=160, size=76)]),
    {"type": "world", "focus": [-170, -50, 190, 72], "zoom": 1.06, "hex": True,
     "stamps": [stamp((31.0, 22.0), "Nile", 0.3), stamp((22.0, 45.5), "Danube", 0.5), stamp((-60.0, -3.5), "Amazon", 0.7),
                stamp((70.0, 28.0), "Indus", 0.9), stamp((88.5, 25.0), "Ganges–Brahmaputra", 1.1), stamp((104.5, 15.5), "Mekong", 1.3, GOLD)],
     "overlays": [ov("text", "All of *us*", "@all of us", x=64, y=600, size=96)],
     "lines": [L("And with about 60% of the world's", evidence="ESTIMATE", source="UN-Water")]},
]

# ================================================================ THE THREE SHORTS (9:16), VISUALS §10.2
SHORT_END = {"cta": "Subscribe for more untold stories from Southeast Asia", "kicker": "Research Based Story",
             "len": 2.0}       # shorts-13 make_episode: short_cta, short_endcard_kicker, short_endcard_len (G13)
SHORT_TITLE_END = "The River That Flows Backwards"     # the one Short offered on the documentary's end screen


def tail():
    """Every line after the last fixed scene, in lines.py order: the subscribe card, the question card, and the end screen on
    the 'Watch next' line (one long video + one Short, owner direction)."""
    last = max(ORDER[u] for u in USED)
    out = []
    for k in [k for k in LINES if k not in USED and ORDER[k] > last]:
        en = LINES[k][0].lower()
        line = LK(k)
        if "watch next" in en or k == list(LINES)[-1]:
            out.append({"type": "endcard", "kicker": "Watch next on Research Based Story", "title": "The Golden *Triangle*",
                        "cta": "Where Myanmar, Laos and Thailand meet on this river",
                        # G16: a portrait 'short' slot; until it exists the Short's title rides in the second slot
                        "slots": {"video": "The Golden Triangle", "short": SHORT_TITLE_END,
                                  "playlist": "Short · " + SHORT_TITLE_END},
                        "lines": [line]})
        else:
            out.append(cta_card(line))
    return out


def _hook_reel(shots, hook, line, extra=()):
    """A Short's first scene: bold visual and the hook question on frame 0, no fade (cut_in), the hook pill."""
    return reel(shots, [line], cut_in=True, hook_pill=True,
                overlays=[ov("text", hook, -0.6, pos="title", size=104), *extra])


def _short_end(line, title):
    return story([big(title, small="Subscribe for more untold stories from Southeast Asia", size=84)], [line],
                 overlays=[img("icon_bell", "@#0+0.4", 440, 1000, 200)])


def short_scenes(n, hook_fn, beats, end_title):
    """Short n from SHORT_LINES in order: line 1 -> the hook scene, the last line -> the CTA scene, the lines between
    matched to `beats` [(fingerprint, builder)] by their opening words; an unmatched line gets the fallback."""
    keys = [k for k in SHORT_LINES if k.startswith(f"S{n}-")]
    used, out = set(), []
    for i, k in enumerate(keys):
        line = N(k)
        if i == 0:
            out.append(hook_fn(line))
            continue
        if i == len(keys) - 1:
            out.append(_short_end(line, end_title))
            continue
        en = _norm(SHORT_LINES[k][0])
        b = (next(((fp, b) for fp, b in beats if fp not in used and en.startswith(_norm(fp))), None)
             or next(((fp, b) for fp, b in beats if fp not in used and _norm(fp) in en), None))
        if b is None:
            out.append(fallback(line, v=True))
            WARN.append(f"Short {n}: line {k} matched no beat; fallback visual")
        else:
            used.add(b[0])
            out.append(b[1](line))
    return finish(out, {k: SHORT_LINES[k] for k in keys}, lambda l: fallback(l, v=True), f"Short {n}")


def _sv(focus, line, **kw):
    d = {"type": "map", "focus": focus, "labels": False, "neighbours": True, "rivers": ["Mekong"], "river_color": WATER,
         "country_hl": dict(TINTS), "country_opacity": .22, "lines": [line]}
    d.update(kw)
    return d


def _ev(line, tag, src=None):
    line["evidence"] = tag
    if src:
        line["source"] = src
    return line


# --- Short 1: "The River That Flows Backwards" (any time)
S1_BEATS = [
    ("It is the Tonle Sap River", lambda l: _sv(LOWER, _ev(l, "ESTABLISHED", MAPSRC),
        country_hl={"Cambodia": KH, "Laos": LA, "Thailand": TH, "Vietnam": VN},
        markers=[mk(TONLESAP, "Tonle Sap", WATER, at="@Tonle Sap")],
        overlays=[ov("chip", "Cambodia", "@Cambodia", y=250, x=380, size=44),
                  ov("chip", "Southeast Asia", "@Southeast Asia", y=330, x=350, size=36)])),
    ("In the rainy season", lambda l: _sv(LAKE, _ev(l, "ESTABLISHED", "MRC 2005"),
        routes=[rt(PHNOMPENH, TONLESAP, WATER, at="@pushes water", arrow=True, travel=True, bend=.1)],
        markers=[mk(PHNOMPENH, "Phnom Penh", KH, at=0.3)],
        overlays=[ov("chip", "rainy season", 0.2, y=250, x=380, size=36),
                  ov("text", "The *wrong* way", "@wrong way", y=330, x=200, size=100)])),
    ("The water fills the Tonle Sap", lambda l: _sv(LAKE, _ev(l, "ESTABLISHED", "Khmer Times 2018 · UNESCO 2021"),
        areas=[{"center": list(TONLESAP), "r_km": 45, "color": WATER, "label": None, "at": 0, "out": "@fills"},
               {"center": list(TONLESAP), "r_km": 85, "color": WATER, "label": "not to scale", "at": "@fills"}],
        overlays=[ov("text", "The *largest* lake", "@largest", y=250, x=200, size=96),
                  ov("chip", "floods the forests", "@floods", y=380, x=300, size=34)])),
    ("When the Mekong falls", lambda l: reel([art("tonlesap_reversal_out", **ILL), own("tonlesap_stilts", v=True, at="@drains back")],
        [_ev(l, "ESTABLISHED", "MRC 2005")], overlays=[ov("chip", "dry season: out again", "@turns around", y=250, size=40)])),
    ("A 2013 survey found", lambda l: reel([own("fisher_net", v=True), own("fish_trader_boat_fb", v=True, at="@three-quarters")],
        [_ev(l, "ESTIMATE", "2013 survey, via SEAFDEC · IFReDI")],
        overlays=[ov("text", "≈ *3/4*", "@three-quarters", y=250, x=330, size=150, color=FISH),
                  ov("chip", "of Cambodians' animal protein", "@three-quarters+0.4", y=420, size=34)])),
    ("But in 2019 and 2020", lambda l: {"type": "board", "title": "Came *late*",
        "rows": [{"tag": "ESTABLISHED", "text": "2019 · late", "at": "@in twenty nineteen"},
                 {"tag": "ESTABLISHED", "text": "2020 · late again", "at": "@and twenty twenty,"},
                 {"tag": "ESTABLISHED", "text": "2020–21 · lowest inflow on record", "at": "@lowest"}],
        "lines": [_ev(l, "ESTABLISHED", "Stimson 2019 · Reuters 2020 · MRC")]}),
    ("A fisher on the lake told NPR", lambda l: story([quote("About a *third* of the year before",
        "a fisher on the Tonle Sap · NPR, 2019 · paraphrase · name withheld", label="paraphrase")],
        [_ev(l, "ATTRIBUTED", "NPR, 9 Nov 2019")], qsize=64,
        overlays=[img("voice_cambodia", 0.2, 410, 860, 260, label="illustration", label_at=(0, -50))])),
    ("Why? The commission blamed", lambda l: {"type": "versus", "vs": False, "topic": "Why?", "at": [0.2, "@Others"],
        "card_h": 420, "head_colors": [RAIN, DAMC],
        "left": {"head": "River commission", "text": "low *rainfall* first", "text_size": 50},
        "right": {"head": "Others", "text": "the *dams*", "text_size": 50},
        "lines": [_ev(l, "DISPUTED", "MRC 2020 · Reuters · Stimson")]}),
    ("Scientists say the fish face", lambda l: reel([own("floating_village", v=True), own("fisher_net", v=True, at="@sand mining")],
        [_ev(l, "ESTABLISHED", "WWF · WCS · Chen et al. 2022")],
        overlays=[ov("chip", t, f"@{c}", y=250 + i * 70, size=36) for i, (t, c) in enumerate(
            (("overfishing", "overfishing"), ("dams", "dams"), ("sand mining", "sand mining"), ("climate", "climate")))])),
]
SHORT1 = short_scenes(1, lambda l: _hook_reel([art("tonlesap_reversal", **ILL), own("tonlesap_stilts", v=True, at=1.4, cut="whip")],
                                              "This river flows *backwards*", l),
                      S1_BEATS, "A lake that fills *backwards*")

# --- Short 2: "Why Did the Mekong Turn Blue?" (any time). The hook line has no date; the NASA pair always shows both dates.
_S2_BLUE = [nasa_pair(v=True)] if NASA else ribbons(1.0, v=True)
S2_BEATS = [
    ("That was the Mekong", lambda l: _sv(BASIN, _ev(l, "ESTABLISHED", "NASA Earth Observatory 2019 · " + MAPSRC),
        markers=[mk(PLATEAU, "Tibetan Plateau", GREY, at="@Tibetan"), mk(SEA_MOUTH, "the sea", WATER, at="@sea in Vietnam")],
        overlays=[ov("chip", "late 2019", "@late", y=250, x=380, size=40),
                  ov("text", "*6* countries", "@six countries", y=330, x=300, size=110)])),
    ("In northern Thailand", lambda l: reel(ribbons("@blue-green", v=True),
        [_ev(l, "ESTABLISHED", "NASA Earth Observatory 2019")],
        overlays=[ov("chip", "less sediment: mud and sand", "@much less", y=250, size=38)])),
    ("It looked beautiful", lambda l: story([big("Beautiful. A *bad* sign.", size=110)],
        [_ev(l, "ATTRIBUTED", "experts quoted by NatGeo 2020")])),
    ("Why? Downstream in Vietnam", lambda l: reel([own("delta_islands", v=True), own("delta_rice_harvest", v=True, at="@half")],
        [_ev(l, "ESTABLISHED", "Tuoi Tre 2026 · GSO")],
        overlays=[ov("chip", "mud builds the delta", "@builds", y=250, size=38),
                  ov("text", "≈ *½* of the rice", "@half", y=330, x=240, size=96)])),
    ("And the delta is low", lambda l: {"type": "view", "overlays": [
        img("ruler_82", 0.3, 290, 520, 500, label="illustration", label_at=(0, -56)),
        ov("text", "*82 cm*", "@eighty-two", y=250, x=330, size=150)], "lines": [_ev(l, "ESTABLISHED", "Minderhoud et al. 2019")]}),
    ("So what turned the river blue", lambda l: {"type": "versus", "vs": False, "topic": "Why *blue*?", "at": [0.2, "@Others"],
        "card_h": 420, "head_colors": [DAMC, RAIN],
        "left": {"head": "Some", "text": "sediment *trapped* by dams", "text_size": 48},
        "right": {"head": "Others", "text": "*drought*, low water", "text_size": 48},
        "lines": [_ev(l, "DISPUTED", "Stimson · MRC · NatGeo 2020")]}),
    ("The developer of Laos's new Xayaburi", lambda l: reel([own("xayaburi_dam", v=True)], [_ev(l, "ATTRIBUTED", "RFA, 26 Dec 2019")],
        overlays=[ov("chip", "the developer: no role", "@denied", y=250, size=40)])),
    ("Over the longer term", lambda l: {"type": "board", "title": "The *suspects*",
        "rows": [{"tag": "ESTIMATE", "text": "dams", "at": "@dams"}, {"tag": "ESTIMATE", "text": "sand mining", "at": "@sand mining"},
                 {"tag": "DISPUTED", "text": "tropical storms", "at": "@storms"}],
        "lines": [_ev(l, "ESTABLISHED", "Kondolf 2014 · Hackney 2020 · Darby 2016")]}),
    ("One study even found", lambda l: story([big("Storms, not *dams*?", small="one study, Nature 2016 · 1981–2005 · disputed", size=100)],
        [_ev(l, "ATTRIBUTED", "Darby et al. 2016 (Nature)")])),
]
SHORT2 = short_scenes(2, lambda l: _hook_reel(list(_S2_BLUE) + [own("river_low_sandbars", v=True, at=2.6, cut="whip")],
                                              "A muddy river turned *blue*", l),
                      S2_BEATS, "Beautiful, and a *warning*")

# --- Short 3: "Six Countries. Only Four Signed the Rules." (after the documentary: it gives away the reveal)
S3_BEATS = [
    ("It is the Mekong", lambda l: _sv(BASIN, _ev(l, "ESTABLISHED", MAPSRC),
        markers=[mk(PLATEAU, "Tibetan Plateau", GREY, at="@Tibetan"), mk(SEA_MOUTH, "the sea", WATER, at="@sea in Vietnam")],
        overlays=[ov("chip", "Southeast Asia", 0.2, y=250, size=40)])),
    ("In 1995, Cambodia, Laos", lambda l: _sv(BASIN, _ev(l, "ESTABLISHED", "1995 Mekong Agreement"),
        country_hl={"Laos": LA, "Thailand": TH, "Cambodia": KH, "Vietnam": VN},
        overlays=[ov("text", "*4* signed", "@signed", y=250, x=330, size=120), ov("chip", "no veto", "@veto", y=400, x=400, size=40)])),
    ("China and Myanmar", lambda l: _sv(BASIN, _ev(l, "ESTABLISHED", "MRC · Mekong Dam Monitor"),
        country_hl={"China": GREY, "Myanmar": GREY, "Laos": LA, "Thailand": TH, "Cambodia": KH, "Vietnam": VN},
        overlays=[ov("text", "*Never* signed", "@never signed", y=250, x=240, size=100),
                  ov("chip", "China: 12 large dams", "@twelve", y=400, x=300, size=36)])),
    ("Myanmar holds only about", lambda l: terrain([[100.5, 20.8, 0.30, 10, 0], [100.6, 20.8, 0.5, 28, 0]],
        [_ev(l, "ESTABLISHED", "MRC 2005 · CIA World Factbook")], cam_t=[0, "@border"], dim=.25, dim_others=False, label_scale=1.5,
        countries={"Myanmar": MM, "Laos": LA}, countries_at=0.2, country_opacity=.18,
        rivers=[{"name": "Mekong", "at": 0, "width": 7, "color": WATER}], routes=[dict(_BORDER_ROUTE, at="@border", mask_id=1803)],
        overlays=[ov("text", "≈ *3%*", "@three percent", y=250, x=380, size=130, out="@two hundred"),
                  ov("text", "*235 km* border", "@two hundred", y=250, x=200, size=100)])),
    ("In July 2026, companies", lambda l: {"type": "bars", "title": "*2,790* MW", "kicker": "a study, July 2026",
        "rows_top": 480, "evidence_pos": "top", "evidence_top": 350,
        "bars": [{"label": "Laos–Myanmar study", "value": 2790, "display": "up to 2,790 MW · STUDY ONLY", "color": "grey", "at": "@up to"},
                 {"label": "Xayaburi (Laos)", "value": 1285, "display": "1,285 MW", "color": POWER, "at": "@megawatts"}],
        "lines": [_ev(l, "ESTABLISHED", "KPL · The Star · Stimson, July 2026")]}),
    ("According to analysts", lambda l: {"type": "bars", "kicker": "mainstream dams outside China", "rows_top": 380,
        "evidence_pos": "top", "evidence_top": 1110, "evidence_src_w": 880,   # five rows need the height: the rail goes under them
        "bars": [{"label": "Laos–Myanmar study", "value": 2790, "display": "≤2,790 · STUDY ONLY", "color": "grey", "at": 0.3},
                 {"label": "Sambor", "value": 2600, "display": "2,600 · on hold to 2030", "color": "slate", "at": 0.55},
                 {"label": "Ban Koum", "value": 1872, "display": "≈1,872 · planned", "color": "slate", "at": 0.8},
                 {"label": "Luang Prabang", "value": 1460, "display": "1,460 · building", "color": "slate", "at": 1.05},
                 {"label": "Xayaburi", "value": 1285, "display": "1,285 · operating", "color": POWER, "at": 1.3}],
        "overlays": [ov("text", "according to *analysts*", 0, y=250, x=200, size=70)],
        "lines": [_ev(l, "ATTRIBUTED", "Bangkok Post · SCMP · Stimson, July 2026")]}),
    ("It is only a study", lambda l: {"type": "board", "title": "Only a *study*",
        "rows": [{"tag": "ESTABLISHED", "text": "no site", "at": "@no site"}, {"tag": "ESTABLISHED", "text": "no design", "at": "@no design"},
                 {"tag": "ESTABLISHED", "text": "no buyer", "at": "@no buyer"}],
        "lines": [_ev(l, "ESTABLISHED", "KPL · Gridwatch, July 2026")]}),
    ("But Myanmar is not bound", lambda l: {"type": "versus", "vs": False, "topic": "The *1995* rules", "at": [0.2, "@not bound"],
        "card_h": 420, "head_colors": [LA, MM],
        "left": {"head": "Laos", "text": "*inside*", "text_size": 60}, "right": {"head": "Myanmar", "text": "*outside*", "text_size": 60},
        "lines": [_ev(l, "ESTABLISHED", "1995 Mekong Agreement")]}),
]
SHORT3 = short_scenes(3, lambda l: _hook_reel([art("six_pins_signed", size="70%", pos="center 40%", zoom=[1.0, 1.03], **ILL), own("xayaburi_dam", v=True, at=1.6, cut="whip")],
                                              "6 countries · only *4* signed", l),
                      S3_BEATS, "Who makes the rules for a *shared* river?")

SHORTS = [
    {"id": "short-backwards", "title": "The River That Flows Backwards", "hook": "This river flows *backwards*",
     "scenes": SHORT1, "endcard_title": "Who Controls the Mekong?"},
    {"id": "short-blue", "title": "Why Did the Mekong Turn Blue?", "hook": "A muddy river turned *blue*",
     "scenes": SHORT2, "endcard_title": "Who Controls the Mekong?"},
    {"id": "short-four-signed", "title": "Six Countries. Only Four Signed the Rules.", "hook": "6 countries · only *4* signed",
     "scenes": SHORT3, "endcard_title": "Who Controls the Mekong?", "after_documentary": True},
]

# ================================================================ assemble the documentary
SCENES += tail()
SCENES = finish(SCENES, LINES, fallback, "documentary")

# the "2026" bookmark (VISUALS §4): a small gold chip under the logo from after the surprise line to the reveal
_first = next((k for k in LINES if "surprise" in LINES[k][0].lower()), None)
_last = next((k for k in LINES if LINES[k][0].startswith("According to analysts")), None)
_on = False
for _sc in SCENES:
    _ks = [EN2K[l["en"]] for l in _sc["lines"]]
    if _first in _ks:
        _on = True
        continue          # the surprise scene shows the envelope itself
    if _last in _ks:
        _on = False
    if _on:
        _sc.setdefault("overlays", []).append(ov("chip", "2026", 0, x=1772, y=176, size=22, color=GOLD))


# ================================================================ STILLS (VISUALS §10): one shared design
def _tcred(k):
    return f"{OCAP[k]} · {ocredit(k)}"


THUMB = {"A": "WHO CONTROLS IT?", "B": "ONLY 4 SIGNED", "C": "UPSTREAM POWER"}   # owner direction: 1-3 words, big, high contrast


def _draft_thumb(row_label, default):
    """A thumbnail text from SCRIPT-DRAFT.md's table (row 'A (main)', 'B', 'C (my pick)'), if it is 1-3 words."""
    p = HERE / "SCRIPT-DRAFT.md"
    if p.exists():
        for row in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\|\s*\**" + row_label + r"\b[^|]*\|\s*\*\*(.+?)\*\*", row)
            if m and 1 <= len(m.group(1).split()) <= 3:
                return m.group(1).strip()
    return default


THUMB = {k: _draft_thumb(k, v) for k, v in THUMB.items()}
# fact-check condition 2: thumbnail C carries no China flag, no "CHINA" text, no "controls" / "turned off the tap" framing
assert not re.search(r"china|control|tap", THUMB["C"], re.I), THUMB["C"]


def _hi(t, word):
    return t.replace(word, f"*{word}*", 1) if word in t else t


STILLS = {
    "key_art": {"photo": IMG + "o_china_dam_aerial.jpg", "pos": "50% 50%", "kicker": "Research Based Story",
                "title": "Who controls the *Mekong*?", "line": "One river. Six countries. Six different needs.",
                "credit": _tcred("china_dam_aerial")},
    # A: the strongest dam photo; 2-3 words at 170 px over the left gradient (stills.key_art 1280); bottom-right left clear
    "thumbnail": {"layout": "key_art", "title": _hi(THUMB["A"].replace("WHO ", "WHO|", 1), "CONTROLS"), "size": 170,
                  "photo": IMG + "o_china_dam_aerial.jpg", "pos": "62% 50%", "kicker": None, "line": None,
                  "credit": _tcred("china_dam_aerial"), "variants": [
        # B: the twin river as a split (high water | seasonal low water); the words over the low-water half
        {"file": "thumbnail-b.jpg", "photo": IMG + "o_river_high.jpg", "photo2": IMG + "o_river_low_sandbars.jpg",
         "split_at": 560, "title": _hi(THUMB["B"].replace("ONLY ", "ONLY|", 1), "4"), "size": 168,
         "credit": "Left: " + _tcred("river_high") + " · right: " + _tcred("river_low_sandbars")},
        # C: an RBS graphic (G8, art/thumb_upstream.svg): the Lancang's dam dots glowing above a pale lower river.
        # No flag, no country name, no "controls" (fact-check condition 2); no photo, so no "China" caption either.
        {"file": "thumbnail-c.jpg", "photo": ART + "thumb_upstream.svg", "fit": True, "pos": "50% 50%", "side": "right",
         "title": _hi(THUMB["C"].replace(" ", "|", 1), THUMB["C"].split()[-1]), "size": 160,
         "credit": "Graphic: RBS · dam positions after the Mekong Dam Monitor"}]},
    "carousel": {"series": "Who Controls the Mekong?", "slides": [
        {"layout": "cover", "photo": IMG + "o_china_dam_aerial.jpg", "title": "Who controls the *Mekong*?",
         "line": "One river. Six countries. About 65 million people in its lower basin. Swipe to see who shapes it.",
         "credit": _tcred("china_dam_aerial")},
        {"layout": "map", "title": "One river, *six* countries", "size": 76,
         "map": {"focus": BASIN, "labels": False, "neighbours": True, "rivers": ["Mekong"], "river_color": WATER,
                 "country_hl": dict(TINTS), "country_opacity": .3},
         "caption": "From the Tibetan Plateau to the sea in Vietnam: China, Myanmar, Laos, Thailand, Cambodia, Vietnam.",
         "evidence": "ESTABLISHED", "source": "MRC 2005 · " + MAPSRC},
        {"layout": "fact", "photo": ART + "car_flow.svg", "fit": True, "photo_h": 700, "reconstruction": "illustration",
         "title": "Not less water: water at other *times*", "size": 70,
         "body": "China's 12 large dams hold the most stored water. A study found they raise dry-season flow and cut wet-season flow.",
         "evidence": "ESTABLISHED", "source": "Mekong Dam Monitor · Räsänen et al. 2017 (Aalto University)"},
        {"layout": "fact", "photo": ART + "car_reversal.svg", "fit": True, "photo_h": 700, "reconstruction": "illustration",
         "title": "A river that runs *backwards*", "size": 70,
         "body": "Each wet season the Mekong pushes water up the Tonle Sap River into Southeast Asia's largest lake. "
                 "In 2019 and 2020 the reversal came late.",
         "evidence": "ESTABLISHED", "source": "MRC 2005 · Stimson 2019 · Reuters 2020"},
        {"layout": "numbers", "title": "The delta's *numbers*", "rows": [
            {"value": "≈½", "label": "of Vietnam's rice (GSO)", "tag": "ESTABLISHED"},
            {"value": "82 cm", "label": "average height above sea level (Minderhoud et al. 2019)", "tag": "ESTABLISHED"},
            {"value": "≈110 km", "label": "how far salt water reached inland, 2020", "tag": "ESTABLISHED"}],
         "evidence": "ESTABLISHED", "source": "GSO · Minderhoud et al. 2019 · Viet Nam News 2020"},
        {"layout": "fact", "photo": ART + "car_pins.svg", "fit": True, "photo_h": 640, "reconstruction": "illustration",
         "title": "Only *4* of 6 signed the rules", "size": 70,
         "body": "The 1995 Mekong Agreement binds Cambodia, Laos, Thailand and Vietnam: consult, but no veto. China and Myanmar "
                 "are dialogue partners. In July 2026 a Laos–Myanmar deal agreed to STUDY a dam of up to 2,790 MW on their border river.",
         "body_before": "The 1995 Mekong Agreement binds Cambodia, Laos, Thailand and Vietnam: consult, but no veto. "
                        "China and Myanmar are dialogue partners.",
         "evidence": "ESTABLISHED", "source": "1995 Mekong Agreement · MRC · KPL, July 2026"},
        {"layout": "sources", "items": [
            "Mekong River Commission (2005; 2016; 2021)", "Mekong Dam Monitor, Stimson Center", "Räsänen et al. (2017)",
            "Minderhoud et al. (2017; 2019)", "Kondolf et al. (2014)", "Hackney et al. (2020)", "Darby et al. (2016)",
            "NASA Earth Observatory (2019)", "Stimson Center & IUCN (2026)", "VOA 2021 · NPR 2019 · Al Jazeera 2020"],
         "note": "Maps: RBS · borders and rivers: Natural Earth", "fs": 30},
        {"layout": "end", "photo": IMG + "o_river_high.jpg", "pos": "50% 46%", "photo_h": 380,
         "title": "Can six countries share *one river*?", "size": 64,
         "question": "No one controls the Mekong alone. Every country shapes it; everyone downstream lives with the result. "
                     "What do you think?",
         "actions": ["Save", "Share", "Full documentary on Research Based Story"], "icons": ["save", "share", "watch"],
         "evidence": "OPINION", "credit": _tcred("river_high")}]},
    # Facebook photo story (owner decides the rights, VISUALS §13): the owner's crops in river order, captioned and credited
    "photo_story": {"captioned": True, "items": [
        {"photo": IMG + f"o_{k}.jpg", "caption": OCAP[k], "credit": ocredit(k)}
        for k in ("china_dam_aerial", "river_high", "river_low_sandbars", "xayaburi_dam", "dam_laos_aerial", "tonlesap_stilts",
                  "fisher_net", "delta_rice_harvest", "delta_islands", "delta_dry_canal")]},
}

SIMPLIFIED = []    # Production fills this in against VISUALS §11 (what was built, what was simplified)


if __name__ == "__main__":   # python3 episodes/18-mekong/story.py: the robustness report
    print(f"documentary: {len(SCENES)} scenes, {sum(len(sc['lines']) for sc in SCENES)} of {len(LINES)} lines")
    for s in SHORTS:
        print(f"{s['id']}: {len(s['scenes'])} scenes, {sum(len(sc['lines']) for sc in s['scenes'])} lines")
    print("thumbnails:", THUMB)
    print("\n".join(["warnings:"] + WARN) if WARN else "no warnings")
    sys.exit(0)
