"""Episode 19, THE POISONED RIVER (How Mines in Myanmar Are Linked to Arsenic in Thailand's Rivers): the documentary's
scenes (16:9), the three Shorts (9:16) and the stills, built from VISUALS.md (Creative Director, 1 Jan 2027).

Narration, spoken forms and Burmese phrases come from lines.py (generated from SCRIPT-DRAFT.md; owner approved 1 Jan 2027,
script-stage and publication re-checks PASS); nothing here changes a spoken word. This file only decides what is on screen,
when, and with which evidence tag.

Robust to script edits (as episode 18):
- a scene finds its narration by a FINGERPRINT (the opening words of the English line), never by the line number;
- the cold open, the closing CTA lines and each Short's first and last lines are assembled from whatever lines.py holds,
  in its order, by keyword rules (COLD_RULES, tail(), short_scenes); an unknown line gets a safe fallback visual and a
  warning; any line no scene claimed is inserted after its predecessor, so every line is used once and in order;
- a "@phrase" cue whose phrase is no longer in its scene's narration becomes a line-start cue, with a warning;
- thumbnail texts are read from SCRIPT-DRAFT.md's thumbnail table, else THUMB.
python3 episodes/19-poisoned-river/story.py prints the robustness report.

Evidence (owner's rule, BRIEF): every line carries MEASURED (a test result), ATTRIBUTED (suspected / reported),
UNCERTAIN (not known yet), or ESTABLISHED / DISPUTED / OPINION / ESTIMATE, in the evidence rail with its source.
MEASURED and UNCERTAIN are new evidence words (pipeline/evidence.py, opt-in).

Photos (VISUALS §7; owner 1 Jan 2027): only the owner's screenshots, converted by prep_photos.py. Every photo shot carries
the burned-in label "Example image" (reconstruction "example", opt-in) and the caption "Example image: … · Photo via …".
The five photos with people are used ONLY as their face-blurred derivatives o_<key>_fb.jpg (NOT_ON_SCREEN guards the
originals). mine_valley_kachin appears ONLY in the Kachin scene, never with a Kok or Sai map. river_aerial_dusk and
open_pit_mine are never used (NEVER). Drawings: art/ (draw_art.py, labelled "Illustration"). Maps: the detailed relief in
map/ (pipeline/relief.py, zoom 10) and episode 14's wide relief; the Kok, Sai and Ruak are drawn approximately.
"""
import json
import re
import sys
from pathlib import Path

from lines import LINES, SHORT_LINES

HERE = Path(__file__).resolve().parent
IMG = str(HERE / "images") + "/"
ART = str(HERE / "art") + "/"
MAP = str(HERE / "map")                                        # z10 relief, 97.8-101.0°E, 18.4-21.6°N (built for this film)
MAPW = str((HERE.parent / "14-135-races" / "map").resolve())   # episode 14's z8 relief (89.5-103°E, 8.6-29.2°N), wide views
WARN = []

# ---------------------------------------------------------------- places (lon, lat), VISUALS §5 (approximate)
MAESAI, TACHILEIK = (99.883, 20.430), (99.878, 20.452)
CHIANGRAI, CHIANGMAI, THATON, CHIANGSAEN = (99.83, 19.91), (98.98, 18.79), (99.36, 20.06), (100.08, 20.27)
TRIPOINT = (100.083, 20.354)                     # Myanmar-Laos-Thailand, the "Golden Triangle" (Sop Ruak)
GUILIN, BANGKOK, TRAIL = (110.29, 25.27), (100.50, 13.75), (-117.71, 49.10)
NAYPYITAW, KUNMING, LAEMCHABANG = (96.13, 19.76), (102.71, 25.04), (100.88, 13.08)
KACHIN_C, SHAN_C = (97.4, 25.9), (98.6, 21.4)
# the three rivers, drawn approximately (no official line in pipeline/data); ALWAYS with the note "drawn approximately".
# The Sai and the Ruak follow the Natural Earth border where they form it, so the river and the country fill agree.
KOK = [[98.95, 20.95], [99.10, 20.70], [99.25, 20.45], [99.33, 20.20], [99.36, 20.06], [99.55, 19.97], [99.83, 19.92],
       [99.95, 20.05], [100.05, 20.15], [100.12, 20.22], [100.145, 20.24]]   # ends at Sop Kok on the Natural Earth Mekong
KOK_TH = KOK[4:]                                   # from Tha Ton (the Thai stretch)
KOK_UP = [[99.83, 19.92], [99.55, 19.97], [99.36, 20.06], [99.33, 20.20]]   # "that pointed upstream": Chiang Rai -> the border
SAI = [[99.74, 20.49], [99.80, 20.45], [99.85, 20.43], [99.89, 20.424], [99.93, 20.418], [99.955, 20.415]]
RUAK = [[99.90, 20.70], [99.93, 20.56], [99.955, 20.415], [100.004, 20.38], [100.06, 20.35], [100.097, 20.343]]
HEADWATERS = (99.15, 20.62)                        # the Kok's headwater hills in Shan State (shared-control halo, SHRF)
# sample points: schematic positions for the PCD rounds (VISUALS §5.3; never a measured location)
PTS_KOK = [(99.38, 20.05), (99.55, 19.97), (99.80, 19.92), (99.98, 20.08)]
PTS_SAI = [(99.82, 20.44), (99.88, 20.425), (99.94, 20.417)]
PTS_RUAK = [(100.02, 20.37), (100.07, 20.345)]
PTS_MEK = [(100.098, 20.30), (100.125, 20.245)]
PTS_MRC = [(100.11, 20.375), (100.097, 20.33), (100.10, 20.27), (100.145, 20.24), (100.17, 20.275)]

# ---------------------------------------------------------------- colours, VISUALS §2.2 (fixed meaning for the whole film)
GOLD = "#E3B04B"      # highlighted words, the envelope seal
KOKC, SAIC, RUAKC, MEKC = "#6FC3DF", "#4FD1A5", "#A8C66C", "#CFE3EC"   # one colour per river, all film
MUD = "#B48A57"       # cloudy water, sediment
ABOVE = "#F0775E"     # coral: a reading above the limit (the ONLY use of the warning colour)
WITHIN = "#DDE6EC"    # a reading within the limit; the 1x line is white, dashed
GOLDM, RARE = "#F2C94C", "#C58CF0"   # gold mining · rare-earth mining
CHEM, GREY = "#F3EEE4", "#8C98A4"    # chemicals · unknown / not published
CN, MM, LA, TH = "#8FA3D9", "#C9A66B", "#B9A3E8", "#E5A0B8"   # neutral country tints (never coral)
WA = "#9FB8D0"        # the second halo colour for "shared control" (SHRF); not a flag colour
TINTS = {"China": CN, "Myanmar": MM, "Laos": LA, "Thailand": TH}

# ---------------------------------------------------------------- the owner's photos (captions: SCRIPT-DRAFT photo table; FACTCHECK §4)
OCAP = {
    "river_town_aerial": "a river town in mainland Southeast Asia",
    "sampling_boat_fb": "officials sampling river water",
    "mine_satellite": "satellite view of a mining camp beside a river",
    "confluence_aerial": "a tributary meeting a larger river",
    "riverbank_boat_fb": "a fishing boat on a flooded river, northern Thailand",
    "officials_sampling_fb": "Thai water officials taking samples",
    "sediment_sampling_fb": "researchers sampling riverbed mud",
    "riverside_farm": "riverside vegetable plots, northern Thailand",
    "fishers_boat_fb": "fishers on a river in Thailand",
    "mine_valley_kachin": "a mine in Kachin State, Myanmar (not in the Kok basin)",
}
# Credits (BRIEF: "Photo via <site>" where the screenshot shows one, else "Photographer unknown"). Open (VISUALS §13):
# confluence_aerial ("space…", Thai site not legible), sediment_sampling and fishers_boat ("THAILAND…" agency caption).
OCREDIT = {"river_town_aerial": "Photo via detik", "sampling_boat_fb": "Photo via Thai PBS",
           "mine_satellite": "Image via Shan Herald Agency for News · Google imagery", "riverbank_boat_fb": "Photo via fm91",
           "officials_sampling_fb": "Photo via the Thai Department of Water Resources", "riverside_farm": "Photo via SCMP",
           "mine_valley_kachin": "Photo via AsiaNews"}
OCREDIT_DEFAULT = "Photographer unknown"
NOT_ON_SCREEN = {"sampling_boat", "fishers_boat", "officials_sampling", "sediment_sampling", "riverbank_boat"}   # faces: _fb only
NEVER = {"river_aerial_dusk", "open_pit_mine"}                 # owner: stock-like / probably a jade mine: never on screen
KACHIN_ONLY = "mine_valley_kachin"                              # one scene only (Chapter 6), never next to a Kok or Sai map
# background-size for a contained photo at about 1:1 in 16:9 (height / 1080); 9:16: full width
OSIZE = {"river_town_aerial": "auto 61%", "sampling_boat_fb": "auto 61%", "mine_satellite": "auto 92%",
         "confluence_aerial": "auto 72%", "riverbank_boat_fb": "auto 72%", "officials_sampling_fb": "auto 81%",
         "sediment_sampling_fb": "auto 72%", "riverside_farm": "auto 72%", "fishers_boat_fb": "auto 72%",
         "mine_valley_kachin": "auto 53%"}
_C = json.loads((HERE / "images" / "credits.json").read_text()) if (HERE / "images" / "credits.json").exists() else {}


def ocredit(k):
    return OCREDIT.get(k) or _C.get(f"o_{k}", {}).get("short") or OCREDIT_DEFAULT


def ocap(k, extra=""):
    return f"Example image: {OCAP[k]}{extra} · {ocredit(k)}"


# ================================================================ robustness layer (as episode 18)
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


CUE_KEYS = ("at", "out", "shrink_at", "split_at", "cam_t", "draw_at", "dim_at", "strike_at", "countries_at", "rows_at")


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


# ================================================================ helpers (as episode 18)
def own(k, v=False, **kw):
    """A reel shot of one owner photo: contained at about 1:1 over a blurred fill, a slow push, the "Example image" label
    (burned in while the shot shows) and the exact caption."""
    assert k not in NOT_ON_SCREEN and k not in NEVER, k
    d = {"src": IMG + f"o_{k}.jpg", "fit": True, "size": "100% auto" if v else OSIZE.get(k, "auto 72%"),
         "pos": "50% 45%", "zoom": [1.0, 1.05], "caption": ocap(k), "reconstruction": "example"}
    d.update(kw)
    if d.get("caption") is None:
        d.pop("caption")
    return d


def art(name, **kw):
    d = {"src": ART + f"{name}.svg", "fit": True, "zoom": [1.0, 1.04]}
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
    d = {"kind": "img", "src": ART + f"{name}.svg", "at": at, "x": x, "y": y, "w": w, "frame": frame}
    d.update(kw)
    return d


def ill(name, at, x, y, w, **kw):
    """A drawing inside a scene of facts, with its own burned-in Illustration badge."""
    return img(name, at, x, y, w, label="illustration", label_at=(0, -56), **kw)


def tagov(tag, text, at, x=110, y=560, size=28, **kw):
    return ov("tag", text, at, tag=tag, x=x, y=y, size=size, **kw)


def chapter(n, title, shot, lines, **kw):
    """Quick chapter card (owner direction): the title shrinks to the corner after 0.8 s while the chapter's first line runs."""
    d = {"type": "reel", "kicker": f"Chapter {n}", "title": title, "shrink_at": 0.8, "shots": [shot], "lines": lines,
         "first_trans": False}
    d.update(kw)
    return d


def chapter_ov(n, title, out=1.6, x=64):
    """A quick chapter title on a map, story or view scene: kicker + title, gone after 1.6 s."""
    return [ov("chip", f"Chapter {n}", 0, x=x, y=150, size=28, out=out), ov("text", title, 0, x=x, y=200, size=84, out=out)]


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


def view(title, overlays, lines, size=80, **kw):
    d = {"type": "view", "title": title, "size": size, "overlays": overlays, "lines": lines}
    d.update(kw)
    return d


def terrain(cam, lines, wide=False, **kw):
    d = {"type": "terrain", "map": MAPW if wide else MAP, "cam": cam, "lines": lines, "tilt_safe_out": True,
         "dim": .22, "dim_others": False, "label_scale": 1.2}
    d.update(kw)
    return d


def tl(p, text, at, kind="big", **kw):
    d = {"lon": p[0], "lat": p[1], "text": text, "at": at, "kind": kind}
    d.update(kw)
    return d


def mk(p, name="", color=KOKC, **kw):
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


def stamp(p, text, at, color=KOKC, **kw):
    d = {"lon": p[0], "lat": p[1], "text": text, "at": at, "color": color}
    d.update(kw)
    return d


_MID = [1900]


def river(coords, color, at, width=9, **kw):
    """A terrain route (polyline) with a fixed mask id, so the scene HTML (and its cached segment) stays stable."""
    _MID[0] += 1
    d = {"coords": coords, "color": color, "at": at, "width": width, "mask_id": _MID[0]}
    d.update(kw)
    return d


def three(at=0.0, step=0.0, kok=KOKC, sai=SAIC, ruak=RUAKC, width=9):
    """The Kok, the Sai and the Ruak (drawn approximately), in their fixed colours."""
    return [river(KOK, kok, at, width), river(SAI, sai, at + step if isinstance(at, (int, float)) else at, width),
            river(RUAK, ruak, at + 2 * step if isinstance(at, (int, float)) else at, width)]


def dots(points, color, at, r=2.2, step=0.15):
    """Sample points (schematic positions) as small dashed halos on the terrain, one after another."""
    out = []
    for i, p in enumerate(points):
        a = f"{at}+{i * step:.2f}" if isinstance(at, str) and "+" not in at else (at + i * step if not isinstance(at, str) else at)
        out.append({"center": list(p), "r_km": r, "color": color, "at": a})
    return out


MEKONG = [{"name": "Mekong", "at": 0, "width": 8, "color": MEKC}]
RIVERS_NOTE = "Kok, Sai and Ruak drawn approximately · sample points schematic"
MAPSRC = "Map: RBS · elevation: AWS Terrain Tiles · borders: Natural Earth · Kok, Sai, Ruak drawn approximately"
ILL = {"reconstruction": "illustration"}
QUOTE = 66
PCD = "Thai Pollution Control Department (PCD)"


def flat(focus, lines, **kw):
    d = {"type": "map", "focus": focus, "labels": False, "neighbours": True, "rivers": ["Mekong"], "river_color": MEKC,
         "country_hl": dict(TINTS), "country_opacity": .22, "lines": lines}
    d.update(kw)
    return d


def cta_card(line, v=False):
    """Any line that asks the viewer to act (subscribe, comment)."""
    t = line["en"].lower()
    if "subscrib" in t or "follow" in t:
        return story([big("Untold stories from *Southeast Asia*", size=90 if v else 100)], [line],
                     overlays=[img("icon_bell", 0.2, 440 if v else 1500, 1000 if v else 250, 200),
                               ov("chip", "Subscribe", 0.3, x=120, y=1150 if v else 660, size=44, color=GOLD)])
    if "comment" in t:
        return story([big("Can a country protect its *water*?", size=88 if v else 96)], [line],
                     overlays=[ov("chip", "when the pollution starts beyond its borders", "@#0+1.2", x=120, y=1080 if v else 600, size=32),
                               ov("chip", "Tell us in the comments", "@comments", x=120, y=1150 if v else 660, size=40, color=GOLD)])
    return reel([art("sai_schematic_v" if v else "sai_schematic", zoom=[1.0, 1.04], **ILL)], [line])


def fallback(line, v=False):
    t = line["en"].lower()
    if any(w in t for w in ("subscrib", "comment", "follow")):
        return cta_card(line, v)
    return reel([art("sai_schematic_v" if v else "sai_schematic", zoom=[1.0, 1.04], **ILL)], [line])


# ================================================================ THE DOCUMENTARY (16:9)
# ------------------------------------------------------------ Cold open (built from lines.py in its order), VISUALS §4.1
# Owner direction (LEARNINGS): the strongest images in the first 30 s (a real river town, the tap, the map, the sampling
# boat, the mine from space); a visual change every 1-2 s; the fingerprint reveal promised on screen by 0:55 (the envelope).
def c_rivers(l):
    return reel([own("river_town_aerial", zoom=[1.0, 1.07])], [l],
                overlays=[ov("text", "Rivers that *begin* somewhere else", -0.6, pos="title", size=80),
                          ov("chip", "millions of people", "@Millions", x=64, y=300, size=34),
                          ov("chip", "another country upstream", "@another country", x=64, y=360, size=34, color=GOLD)])


def c_tap(l):
    return reel([art("tap_river", zoom=[1.08, 1.0], pos="60% 40%", **ILL)], [l],
                overlays=[ov("chip", "minerals the world needs", "@minerals", x=64, y=160, size=34),
                          ov("text", "Linked to *your* water?", "@linked", x=64, y=230, size=84),
                          ov("note", "“linked”: not proven · arsenic: a poison", "@arsenic", x=64, y=350, size=26)])


def c_taps_off(l):
    return flat([97.0, 16.5, 102.5, 22.5], [l], country_hl={"Myanmar": MM, "Thailand": TH, "Laos": LA},
                markers=[mk(MAESAI, "Mae Sai", TH, at="@Mae Sai")],
                overlays=[ov("chip", "Nov 2026", "@November", x=110, y=200, size=34),
                          ov("text", "*14* villages · taps off", "@fourteen villages", x=110, y=260, size=76),
                          ill("tap_off", "@turned off", 1060, 220, 300),   # Production QC: badge clear of the rail source
                          ov("chip", "Thailand", "@Thai town", x=110, y=400, size=32, color=TH),
                          ov("chip", "Myanmar (Burma)", "@also called Burma", x=110, y=460, size=32, color=MM),
                          ov("note", MAPSRC.split(" · elevation")[0] + " · borders: Natural Earth", "@#0+1", x=110, y=700, size=20)])


def c_thirty(l):
    return reel([own("sampling_boat_fb", zoom=[1.0, 1.06])], [l],
                overlays=[ov("text", "≈ *30×* the limit", "@thirty times", x=64, y=160, size=100),
                          ov("note", "river water at the local waterworks, not water from the tap", "@local plant", x=64, y=290, size=28)])


def c_households(l):
    return story([value("20,000+", label="households in those villages · government figure")], [l],   # a counter would print "20000"
                 overlays=[img("icon_tap", 0.4, 1520, 240, 180)])


def c_sites(l):
    return reel([own("mine_satellite", zoom=[1.0, 1.08], pos="50% 40%")], [l],
                overlays=[ov("chip", "upstream · across the border", "@Upstream", x=64, y=160, size=32),
                          ov("text", "*33* suspected sites", "@thirty-three", x=64, y=220, size=96),
                          ov("note", "no site in this picture is marked as a polluter", "@suspected mining+0.4", x=64, y=340, size=24)])


def c_disputed(l):
    return {"type": "versus", "vs": False, "topic": "Whose *arsenic*?", "at": [0.3, "@Myanmar says"], "card_h": 330,
            "head_colors": [TH, MM],
            "left": {"head": "Thailand", "text": "suspects *mines* upstream", "text_size": 46, "foot": "Thai government, Dec 2026"},
            "right": {"head": "Myanmar", "text": "own tests *within* its national limits", "text_size": 44, "foot": "not published"},
            "lines": [l]}


def c_title(l):
    return reel([own("mine_satellite", zoom=[1.08, 1.0], pos="50% 45%", caption=None, credit=ocredit("mine_satellite"))], [l],
                overlays=[ov("text", "THE POISONED *RIVER*", 0, pos="title", size=110, out="@who is responsible"),
                          ov("text", "Who is *responsible*?", "@who is responsible", pos="title", size=100)])


def c_fingerprints(l):
    return story([big("Chemical *fingerprints*", size=104)], [l],
                 overlays=[ill("envelope_sealed", "@fingerprints", 1340, 230, 420),
                           ov("chip", "late 2026 · Thai researchers", "@Thai researchers", x=120, y=600, size=32),
                           ov("chip", "not the story most people had heard", "@not the story", x=120, y=660, size=32, color=GOLD)])


COLD_RULES = [   # (all keywords in the English line, builder); the first unused rule wins
    (("depend on rivers",), c_rivers), (("begin in another",), c_rivers), (("arsenic", "home"), c_tap),
    (("taps", "turned off"), c_taps_off), (("30 times",), c_thirty), (("households",), c_households),
    (("33",), c_sites), (("myanmar says",), c_disputed), (("responsible",), c_title), (("fingerprint",), c_fingerprints)]


def cold_evidence(en):
    if "30 times" in en:
        return {"evidence": "MEASURED", "source": "Thai government, via Reuters/AFP, 18 Nov 2026"}
    if "households" in en or "turned off" in en:
        return {"evidence": "ESTABLISHED", "source": "Thai government, via Reuters/AFP and Al Jazeera, 18 Nov 2026"}
    if "33" in en:
        return {"evidence": "ATTRIBUTED", "source": "Thai government, Dec 2026 (report to Myanmar and China)"}
    if "myanmar says" in en:
        return {"evidence": "DISPUTED", "source": "Thai government · Myanmar delegation, Nov–Dec 2026"}
    if "fingerprint" in en:
        return {"evidence": "ATTRIBUTED", "source": "Thai government-commissioned research, Nov 2026 (via The Nation)"}
    if "depend on rivers" in en:
        return {"evidence": "ESTABLISHED"}
    return {}


def cold_open():
    stop = find("We will follow the water") or find("follow the water")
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
        out[0]["chapter_label"] = "The poisoned river"
        if not any(o.get("pos") == "title" for o in out[0].get("overlays", [])):
            out[0].setdefault("overlays", []).append(ov("text", "Whose *poison*?", -0.6, pos="title", size=80))
    return out


SCENES = cold_open()

# ------------------------------------------------------------ Promise
SCENES += [
    view("From the mines to the *taps*", [
        ill("hills_to_tap", 0.2, 560, 250, 1000),
        tagov("MEASURED", "what has been measured", "@measured", x=110, y=560, size=30),
        tagov("ATTRIBUTED (suspected)", "what is suspected", "@suspected", x=640, y=560, size=30),
        tagov("UNCERTAIN (unknown)", "what nobody knows yet", "@nobody knows", x=1180, y=560, size=30),
        ov("chip", "coming up · what the fingerprints showed", "@#0+1.0", x=110, y=680, size=28, color=GOLD, out="@measured")],
        [L("We will follow the water from the mines")], size=76, chapter_label="Promise"),
    story([big("Tests: real · Sources: not yet *proven*", size=96)],
          [L("Because in this story, the tests are real", evidence="UNCERTAIN", source="our reading of the evidence (RESEARCH U03)")],
          overlays=[tagov("MEASURED", "", "@tests are real", x=120, y=640, size=28),
                    tagov("ATTRIBUTED", "", "@source+0.2", x=420, y=640, size=28),
                    tagov("UNCERTAIN", "", "@not yet proven", x=720, y=640, size=28),
                    ov("chip", "coming up · what the fingerprints showed", "@#0+2.4", x=120, y=560, size=28, color=GOLD)]),
]

# ------------------------------------------------------------ Chapter 1: The River
SCENES += [
    {"type": "world", "focus": [60, -12, 150, 45], "zoom": 1.06, "hex": True, "kicker": "Chapter 1", "title": "The *River*",
     "highlight": {"Myanmar": MM, "India": GREY, "China": CN, "Thailand": TH},
     "markers": [wm((96.0, 21.0), "Myanmar (Burma)", MM, "@Myanmar is"), wm((79.0, 22.0), "India", GREY, "@between India"),
                 wm((103.0, 34.0), "China", CN, "@China"), wm((101.0, 15.0), "Thailand", TH, "@and Thailand")],
     "overlays": [ov("chip", "Southeast Asia", "@Southeast Asia", x=64, y=600, size=34)],
     "lines": [L("Myanmar is a country in Southeast Asia", evidence="ESTABLISHED", source="Map: RBS · Natural Earth")],
     "chapter_label": "The River"},
    terrain([[100.5, 19.0, 0.18, 0, 0], [100.08, 20.35, 0.9, 30, 0]],
            [L("Where Myanmar, Laos and Thailand meet", evidence="ESTABLISHED", source=MAPSRC)],
            cam_t=[0, "@Golden Triangle"], countries=dict(TINTS), countries_at=0.3, country_opacity=.16, rivers=MEKONG,
            labels=[tl((100.6, 19.3), "Thailand", 0.6, kind="town", k=1.1), tl((99.3, 21.3), "Myanmar", 0.8, kind="town", k=1.1),
                    tl((100.9, 20.9), "Laos", 1.0, kind="town", k=1.1), tl((100.35, 18.9), "Mekong", "@the Mekong", kind="side", k=1.0, color=MEKC),
                    tl(TRIPOINT, "Golden Triangle", "@Golden Triangle", k=.7)]),
    terrain([[100.0, 20.35, 1.05, 24, 0], [99.75, 20.35, 1.0, 26, 0]],
            [L("Three smaller rivers feed it here", evidence="ESTABLISHED", source=MAPSRC)],
            countries=dict(TINTS), country_opacity=.12, rivers=MEKONG,
            routes=[river(KOK, KOKC, "@the Kok"), river(SAI, SAIC, "@the Sai"), river(RUAK, RUAKC, "@the Ruak")],
            labels=[tl((99.25, 20.45), "Kok", "@the Kok", kind="side", color=KOKC), tl((99.78, 20.47), "Sai", "@the Sai", kind="sidel", color=SAIC),
                    tl((99.93, 20.58), "Ruak", "@the Ruak", kind="side", color=RUAKC)],
            overlays=[ov("note", "Kok, Sai and Ruak drawn approximately", "@the Kok+0.5", x=64, y=700, size=22)]),
    terrain([[99.7, 20.5, 0.55, 18, 0], [98.6, 21.3, 0.32, 14, 0]],
            [L("All three rise in the hills of Shan State", evidence="ESTABLISHED", source=MAPSRC)], wide=True,
            cam_t=[0, "@Shan State+0.4"], countries={"Myanmar": MM, "Thailand": TH, "Laos": LA}, country_opacity=.12,
            states={"Shan": MM}, draw_at="@Shan State", rivers=MEKONG,
            routes=[river(KOK, KOKC, 0, 7), river(SAI, SAIC, 0, 7), river(RUAK, RUAKC, 0, 7)],
            labels=[tl(SHAN_C, "Shan State", "@Shan State", k=.7), tl((96.4, 19.9), "Myanmar", "@eastern Myanmar", kind="town", k=1.2),
                    tl((100.0, 18.5), "Thailand", "@#0+0.5", kind="town", k=1.2)],
            overlays=[ov("chip", "a large region in eastern Myanmar", "@large region", x=64, y=600, size=32)]),
    terrain([[99.2, 20.5, 1.1, 22, 0], [99.6, 20.0, 1.15, 26, 0], [99.95, 20.1, 1.2, 26, 0]],
            [L("The Kok flows through the Thai provinces", evidence="ESTABLISHED", source=MAPSRC)],
            cam_t=[0, "@Chiang Mai", "@Chiang Rai"], countries=dict(TINTS), country_opacity=.12, rivers=MEKONG,
            routes=[river(KOK, KOKC, 0.2, 10, dur=4.0), river(SAI, SAIC, 0, 6), river(RUAK, RUAKC, 0, 6)],
            labels=[tl(THATON, "Tha Ton", "@The Kok+0.8", kind="town", k=.9),
                    tl((99.15, 19.75), "Chiang Mai province", "@Chiang Mai", kind="town", k=.9, color=TH),
                    tl(CHIANGRAI, "Chiang Rai", "@Chiang Rai", kind="town", k=.9),
                    tl((100.2, 20.12), "Mekong", "@reaches the Mekong", kind="side", color=MEKC)],
            overlays=[ov("chip", "Kok", 0.3, x=64, y=600, size=36, color=KOKC),
                      ov("note", "Kok drawn approximately · province names at their general location", "@#0+1", x=64, y=700, size=22)]),
    reel([art("sai_schematic", zoom=[1.0, 1.06], pos="30% 45%", **ILL)],
         [L("The Sai is the border itself", evidence="ESTABLISHED", source="Map: RBS · schematic, not to scale")],
         overlays=[ov("text", "The *border* itself", "@border itself", x=64, y=150, size=80, out="@Tachileik"),
                   ov("chip", "north bank · Tachileik, Myanmar", "@Tachileik", x=64, y=150, size=32, color=MM),   # QC: the title's place
                   ov("chip", "south bank · Mae Sai, Thailand", "@Mae Sai", x=560, y=650, size=32, color=TH)], no_bookmark=True),
    reel([art("sai_schematic", zoom=[1.0, 1.05], pos="70% 45%", **ILL),
          own("confluence_aerial", at="@Ruak joins", cut="wipe")],
         [L("The Sai flows into the Ruak", evidence="ESTABLISHED", source="Map: RBS · schematic, not to scale")],
         overlays=[ov("text", "Sai → Ruak → *Mekong*", "@flows into", x=64, y=150, size=76)], no_bookmark=True),
    reel([own("riverbank_boat_fb", zoom=[1.0, 1.05])],
         [L("Downstream, these rivers bring water", evidence="ESTABLISHED", source="Kok basin reports · The Star/ANN, Apr 2026")],
         overlays=[img("icon_tap", "@homes", 64, 160, 110), img("icon_field", "@fields", 190, 160, 110),
                   img("icon_fish", "@fish", 316, 160, 110), img("icon_boat", "@river tourism", 442, 160, 110)]),
    terrain([[99.55, 20.1, 1.15, 26, 0], [99.55, 20.05, 1.2, 28, 0]],
            [L("Then, in spring 2025, people on the Kok", evidence="ESTABLISHED", source=PCD + ", Apr 2025 · The Nation")],
            countries=dict(TINTS), country_opacity=.12, rivers=MEKONG,
            routes=[river(KOK, KOKC, 0, 11), river(KOK_TH, MUD, "@cloudy", 15, dur=2.2)],
            labels=[tl(THATON, "Tha Ton", 0.3, kind="town", k=.9), tl(CHIANGRAI, "Chiang Rai", 0.5, kind="town", k=.9)],
            overlays=[ov("chip", "Spring 2025", "@spring", x=64, y=600, size=36),
                      ov("note", "colour change: graphic only", "@cloudy+0.5", x=64, y=700, size=22)]),
    terrain([[99.55, 20.05, 1.2, 28, 0], [99.2, 20.6, 1.0, 44, 0]],
            [L("What had changed upstream")], cam_t=[0, "@#0+1.6"],
            countries=dict(TINTS), country_opacity=.12, rivers=MEKONG, routes=[river(KOK, MUD, 0, 13)],
            overlays=[ov("text", "What changed *upstream*?", 0.2, x=64, y=160, size=88)]),
]

# ------------------------------------------------------------ Chapter 2: The Mines
SCENES += [
    chapter(2, "The *Mines*", art("hills_mines", zoom=[1.0, 1.05], **ILL),
            [L("In the hills of Shan State, two kinds", evidence="ATTRIBUTED",
               source="Thai government · Shan Human Rights Foundation, 2025 · Reuters, 2025")],
            chapter_label="The Mines",
            overlays=[ov("chip", "rare earths", "@rare earths", x=64, y=560, size=34, color=RARE),
                      ov("chip", "gold", "@and gold", x=330, y=560, size=34, color=GOLDM)]),
    view("Rare earths → *magnets*", [ill("magnet_uses", 0.3, 760, 260, 1050),
                                    ov("chip", "electric cars", "@electric cars", x=110, y=400, size=34),
                                    ov("chip", "wind turbines", "@wind turbines", x=110, y=460, size=34)],
         [L("Rare earths are metals used", evidence="ESTABLISHED", source="USGS · IEA (general uses)")], size=80),
    reel([own("mine_satellite", zoom=[1.0, 1.1], pos="40% 40%")],
         [L("In June 2025, Reuters reported that satellite", evidence="ATTRIBUTED", source="Reuters, June 2025")],
         overlays=[ov("text", "A *dozen+* leaching pools", "@more than a dozen", x=64, y=160, size=80),
                   ov("chip", "new rare-earth mines · eastern Shan State", "@new rare-earth", x=64, y=280, size=30),
                   ov("note", "per Reuters · no site in this picture is pinned or named", "@eastern Shan+0.4", x=64, y=340, size=24)]),
    view("Gold, *too*", [ill("hills_mines", 0.2, 760, 230, 1000),
                         ov("ring", "", "@Gold is mined", x=760 + 740 * 1000 / 1100, y=230 + 210 * 1000 / 1100, r=80),
                         ov("chip", "keep that in mind", "@Keep that", x=110, y=560, size=34, color=GOLD)],
         [L("Gold is mined in these hills too", evidence="ATTRIBUTED", source="Thai officials · local reports, 2025–26")], size=84),
    {"type": "board", "title": "How many *mines*?", "kicker": "Thai figures, Dec 2026",
     "rows": [{"tag": "ATTRIBUTED", "text": "32 · mining confirmed (Thai government study, via The Nation, 9 Dec)", "at": "@thirty-two"},
              {"tag": "ATTRIBUTED", "text": "33 · suspected sites in the report to Myanmar and China (Reuters, 29 Dec)", "at": "@to fifty+0.2"},
              {"tag": "ATTRIBUTED", "text": "50 · mines Thailand wants examined (The Nation, 18–19 Dec; AP)", "at": "@fifty mines"}],
     "lines": [L("Even the number of mines is not settled", evidence="UNCERTAIN", source="The Nation, 9 and 18–19 Dec 2026 · Reuters, 29 Dec 2026 · AP")]},
    reel([own("mine_satellite", zoom=[1.1, 1.04], pos="55% 45%")],
         [L("And who owns them", evidence="UNCERTAIN", source="Reuters, June 2025")],
         overlays=[ov("text", "Owners: *unknown*", "@who owns", x=64, y=160, size=96),
                   ov("note", "Reuters could not independently identify them · no company named", "@could not", x=64, y=290, size=26)]),
    view("What comes *out*?", [ill("hills_runoff", 0.2, 760, 230, 1000),
                               ov("chip", "who controls these hills: later", "@later", x=110, y=420, size=30, color=GOLD)],
         [L("We will see who controls these hills later")], size=84),
]

# ------------------------------------------------------------ Chapter 3: The Invisible Poison
SCENES += [
    view("*Arsenic* (As)", chapter_ov(3, "The Invisible *Poison*", x=110) + [
        ill("glasses_two", 0.3, 1060, 240, 700),
        ov("chip", "natural: in rocks and soil", "@natural element", x=110, y=420, size=32, out=None),
        ov("text", "Which *one*?", "@cannot be seen", x=110, y=500, size=84)],
        [L("Arsenic is a natural element", evidence="ESTABLISHED", source="WHO arsenic fact sheet")], size=90,
        chapter_label="The Invisible Poison"),
    story([big("Long-term exposure → *cancer*, skin lesions", size=92)],
          [L("Over many years, drinking water", evidence="ESTABLISHED", source="WHO arsenic fact sheet")],
          overlays=[ov("chip", "over many years · drinking water", "@Over many years", x=120, y=600, size=32)]),
    {"type": "world", "focus": [-170, -50, 190, 72], "zoom": 1.06, "hex": True,
     "overlays": [ov("text", "*140 million+*", "@one hundred and forty", x=64, y=560, size=110),
                  ov("chip", "people · in 70+ countries · above WHO's guideline", "@seventy countries", x=64, y=690, size=30)],
     "lines": [L("It estimates that at least 140 million", evidence="ESTIMATE", source="WHO arsenic fact sheet")]},
    story([value("0.01 mg/L", label="the limit (1×): WHO guideline · Thai river-water standard")],
          [L("That guideline is 0.01 milligrams", evidence="ESTABLISHED", source="WHO · Thai surface-water quality standard")],
          overlays=[ov("note", "WHO calls its guideline provisional · this line is “1×” on every chart that follows",
                       "@Thailand uses", x=120, y=700, size=24)]),
    view("River water ≠ *tap water*", [ill("river_vs_tap", 0.3, 760, 230, 1050),
                                       ov("chip", "above the limit in a river = a warning sign", "@warning sign", x=110, y=420, size=30)],
         [L("River water is not drinking water", evidence="ESTABLISHED", source="WHO · Thai surface-water quality standard")], size=78),
    view("Both can release *arsenic*", [ill("hills_mines", 0.1, 760, 230, 1000)],
         [L("Both kinds of mining here can release", evidence="ESTABLISHED", source="USGS · Mongabay, 2025")], size=80),
    view("*Leaching*", [ill("leach_cutaway", 0.2, 760, 200, 1060),
                        ov("chip", "chemicals pumped into hillsides", "@pump chemical", x=110, y=380, size=30),
                        ov("chip", "polluted water can seep into rivers", "@seep back", x=110, y=440, size=30, color=ABOVE)],
         [L("Rare-earth miners pump chemical solutions", evidence="ESTABLISHED", source="Mongabay, 2025 · SBS")], size=90),
    view("*Sulphide* ore", [ill("sulphide_cutaway", 0.2, 760, 200, 1060),
                            ov("chip", "metal + sulphur (+ often arsenic)", "@sulphur", x=110, y=380, size=30),
                            ov("chip", "processing and waste can release it", "@Processing", x=110, y=440, size=30, color=ABOVE)],
         [L("Gold is often found in sulphide ores", evidence="ESTABLISHED", source="USGS (general science)")], size=90),
    terrain([[99.55, 20.05, 1.2, 26, 0], [99.6, 20.0, 1.25, 28, 0]],
            [L("In spring 2025, Thai government tests", evidence="MEASURED", source=PCD + ", via The Nation and Bangkok Post, Apr–May 2025")],
            countries=dict(TINTS), country_opacity=.12, rivers=MEKONG,
            routes=[river(KOK, MUD, 0, 11), river(KOK_TH, ABOVE, "@found arsenic", 13, dur=2.0)],
            labels=[tl(THATON, "Tha Ton", 0.3, kind="town", k=.9), tl(CHIANGRAI, "Chiang Rai", 0.4, kind="town", k=.9)],
            overlays=[ov("chip", "Kok · spring 2025", 0.3, x=64, y=560, size=34),
                      ov("text", "Arsenic + lead *above* limits", "@arsenic and lead", x=64, y=620, size=64)]),
    terrain([[99.6, 20.05, 1.25, 28, 0]],
            [L("Weeks later, Thailand's pollution agency", evidence="MEASURED", source="PCD, April 2025, via The Nation, 13 May 2025")],
            countries=dict(TINTS), country_opacity=.12, rivers=MEKONG,
            routes=[river(KOK_TH, ABOVE, 0, 13),
                    river([[99.45, 19.80], [99.48, 19.96]], WITHIN, "@smaller streams", 6, dash=True),
                    river([[99.70, 19.75], [99.70, 19.94]], WITHIN, "@smaller streams+0.2", 6, dash=True),
                    river([[99.62, 20.20], [99.62, 19.96]], WITHIN, "@smaller streams+0.4", 6, dash=True)],
            overlays=[ov("chip", "Thailand's Pollution Control Department (PCD)", "@pollution agency", x=64, y=160, size=30),
                      ov("chip", "main river: above the limit", "@main river", x=64, y=560, size=34, color=ABOVE),
                      ov("chip", "side streams: within it", "@smaller streams", x=64, y=620, size=34, color=WITHIN),
                      ov("note", "side streams drawn schematically", "@smaller streams+0.6", x=64, y=700, size=22)]),
    terrain([[99.6, 20.05, 1.25, 28, 0], [99.35, 20.2, 1.3, 30, 0]],
            [L("That pointed upstream", evidence="OPINION", source="our reading of PCD, Apr 2025")], cam_t=[0, "@#0+1.6"],
            countries=dict(TINTS), country_opacity=.14, rivers=MEKONG,
            routes=[river(KOK_TH, ABOVE, 0, 11), river(KOK_UP, GOLD, 0.2, 7, dash=True, dur=1.6)],
            labels=[tl((99.3, 20.27), "border", "@toward the border", kind="town", k=.9)],
            overlays=[ov("text", "→ *upstream*", "@upstream", x=64, y=600, size=84)]),
    view("Wells: *9* of 133 above", [ill("well_rock", 0.3, 1100, 200, 640),
                                     ov("chip", "groundwater · northern Thailand · 2026", "@groundwater", x=110, y=320, size=30),
                                     ov("chip", "believed natural: from the rock", "@rock itself", x=110, y=380, size=30),
                                     ov("note", "wells, not rivers: not a “side” equal to the river readings", "@rock itself+1", x=110, y=460, size=24)],
         [L("But arsenic also occurs naturally", evidence="UNCERTAIN", source="Thai Department of Groundwater Resources, Nov 2026, via The Nation")], size=76),
    story([big("Proven, not *assumed*", size=118)],
          [L("Those were wells, not rivers", evidence="OPINION", source="our reading")],
          overlays=[tagov("MEASURED", "", "@every source", x=120, y=640, size=28),
                    tagov("ATTRIBUTED", "", "@every source+0.2", x=420, y=640, size=28),
                    tagov("UNCERTAIN", "", "@every source+0.4", x=720, y=640, size=28)]),
]

# ------------------------------------------------------------ Chapter 4: Across the Border
SCENES += [
    chapter(4, "Across the *Border*", own("officials_sampling_fb", zoom=[1.0, 1.05]),
            [L("Arsenic does not stop at a border", evidence="ESTABLISHED", source="PCD · MRC · Thai ministries, 2025–26")],
            chapter_label="Across the Border",
            overlays=[ov("chip", "the testing followed it to the Mekong", "@all the way", x=64, y=560, size=32)]),
    terrain([[100.1, 20.3, 1.9, 30, 0]],
            [L("In June 2025, the Mekong River Commission", evidence="MEASURED", source="MRC, 3 June 2025, via Laotian Times, Jul 2025")],
            countries=dict(TINTS), country_opacity=.14, rivers=MEKONG, routes=three(0, 0, width=7),
            areas=dots(PTS_MRC[:4], ABOVE, "@four of five", r=1.6) + [{"center": list(PTS_MRC[4]), "r_km": 1.6, "color": WITHIN, "at": "@four of five+0.6"}],
            labels=[tl(TRIPOINT, "Golden Triangle", 0.3, kind="town", k=.8)],
            overlays=[ov("chip", "Mekong River Commission (MRC) · 4 downstream countries", "@Mekong River Commission", x=64, y=160, size=28),
                      ov("text", "*4* of 5 sites above", "@four of five", x=64, y=560, size=80),
                      ov("chip", "up to 0.025 mg/L (2.5×)", "@near the border", x=64, y=660, size=32, color=ABOVE),
                      ov("note", "3 June 2025 · site positions schematic", "@near the border+0.5", x=64, y=720, size=20)]),
    terrain([[99.8, 20.02, 1.1, 24, 0]],
            [L("In March 2026, Thailand's pollution agency", evidence="MEASURED", source="PCD round 16, Mar 2026, via The Nation")],
            countries=dict(TINTS), country_opacity=.12, rivers=MEKONG, routes=three(0, 0, width=7),
            areas=dots(PTS_KOK, ABOVE, "@points on the Kok") + dots(PTS_SAI, ABOVE, "@every point") + dots(PTS_MEK, ABOVE, "@two points")
                  + dots(PTS_RUAK, WITHIN, "@two points+0.6"),
            overlays=[ov("chip", "March 2026", 0.3, x=64, y=160, size=32),
                      ov("chip", "Kok: 4 points", "@points on the Kok", x=64, y=500, size=32, color=ABOVE),
                      ov("chip", "Sai: every point", "@every point", x=64, y=560, size=32, color=ABOVE),
                      ov("chip", "Mekong: 2 points", "@two points", x=64, y=620, size=32, color=ABOVE),
                      ov("note", RIVERS_NOTE, "@#0+1", x=64, y=700, size=20)]),
    terrain([[100.02, 20.38, 1.9, 30, 0]],
            [L("That time, the Ruak was within the limit", evidence="MEASURED", source="PCD, Mar 2026 (The Nation) · PCD, Aug 2026 (via Reuters, Dec 2026)")],
            countries=dict(TINTS), country_opacity=.14, rivers=MEKONG, routes=three(0, 0, width=8),
            areas=[{"center": list(p), "r_km": 1.6, "color": WITHIN, "at": 0.3, "out": "@By August"} for p in PTS_RUAK]
                  + [{"center": list(PTS_RUAK[0]), "r_km": 1.6, "color": WITHIN, "at": "@By August"},
                     {"center": list(PTS_RUAK[1]), "r_km": 1.6, "color": ABOVE, "at": "@By August+0.3"}],
            labels=[tl((99.93, 20.56), "Ruak", 0.2, kind="side", color=RUAKC)],
            overlays=[ov("chip", "Ruak · Mar 2026: within", 0.3, x=64, y=560, size=34, color=WITHIN),
                      ov("chip", "Aug 2026: above at some points", "@By August", x=64, y=620, size=34, color=ABOVE),
                      ov("note", "sample points schematic", 1.0, x=64, y=700, size=20)]),
    {"type": "bars", "title": "Against the *limit*", "kicker": "arsenic in river water · × the 0.01 mg/L limit",
     "scale_note": "To scale · dashed line: the limit (1×)", "ref": {"value": 1, "label": "", "at": 0.3},
     "bars": [{"label": "Kok · most tests", "note": "PCD rounds 2025–26 (0.011–0.047 mg/L)", "value": 4.7, "display": "up to ≈5×",
               "tag": "MEASURED", "color": KOKC, "at": "@up to about five"},
              {"label": "Kok · worst reading", "note": "Thai government study, via The Nation, 9 Dec 2026", "value": 13.1,
               "display": "≈13×", "tag": "ATTRIBUTED", "color": KOKC, "at": "@At its worst"},
              {"label": "Sai · Nov 2026", "note": "untreated river water · at the waterworks", "value": 30, "display": "≈25–30×",
               "tag": "MEASURED", "color": SAIC, "at": "@twenty-five"}],
     "overlays": [ov("note", "Sai bar: top of the reported range", "@twenty-five+1", x=600, y=690, size=22)],
     "lines": [L("On the Kok, most tests found", evidence="MEASURED", source="PCD rounds 2025–26 · Thai government study, via The Nation, 9 Dec 2026"),
               L("The Sai was far worse", evidence="MEASURED", source="Al Jazeera, 18 Nov 2026 · Reuters/AFP · Chiang Rai Times")]},
    reel([own("sediment_sampling_fb", zoom=[1.0, 1.06]), art("mud_section", at="@At its highest", cut="wipe", **ILL)],
         [L("Rivers carry mud as well as water", evidence="MEASURED", source="Thai PCD, Apr 2026, via Mongabay and AFP")],
         overlays=[ov("chip", "mud, as well as water", "@mud as well", x=64, y=160, size=32, out="@At its highest"),
                   ov("chip", "the Mekong · near Chiang Saen", "@Chiang Saen", x=64, y=220, size=32, out="@At its highest"),
                   ov("note", "sampled Mar 2026 · reported Apr 2026", "@April", x=64, y=280, size=24, out="@At its highest"),
                   ov("text", "up to *296* mg/kg", "@At its highest", x=64, y=150, size=84),
                   ov("chip", "danger level for river life: 33 mg/kg", "@considered dangerous", x=64, y=270, size=32),
                   ov("text", "≈ *9×*", "@nine times", x=64, y=340, size=110, color=ABOVE)]),
    story([big("A first for the *Mekong*", size=110)],
          [L("Mongabay, an environmental news site", evidence="ATTRIBUTED", source="Mongabay, May 2026 · AFP, 16 Jun 2026")],
          overlays=[ov("chip", "Thailand's stretch of the Mekong", "@Thailand's stretch", x=120, y=620, size=32)]),
    view("Rain changes the *readings*", [ill("rain_lines", 0.3, 760, 220, 1050),
                                         ov("chip", "mid-2025 · after heavy rain", "@after heavy rain", x=110, y=380, size=30),
                                         ov("chip", "Kok: less arsenic", "@less arsenic", x=110, y=440, size=30, color=KOKC),
                                         ov("chip", "Sai: still above", "@stayed above", x=110, y=500, size=30, color=SAIC),
                                         ov("note", "never “safe now”", "@stayed above+0.8", x=110, y=570, size=24)],
         [L("Readings rise and fall with rain", evidence="UNCERTAIN", source="PCD, via The Nation, 2025 (rain after storm Wipha)")], size=76),
    story([big("What, not *where from*", size=118)],
          [L("So the arsenic is measured, again", evidence="OPINION", source="our reading")],
          overlays=[tagov("MEASURED", "what is in the water", "@measured", x=120, y=620, size=28),
                    tagov("ATTRIBUTED", "next: where from?", "@where it came from", x=120, y=680, size=28)]),
]

# ------------------------------------------------------------ Chapter 5: The Human Cost
SCENES += [
    chapter(5, "The Human *Cost*", own("riverside_farm", zoom=[1.0, 1.05]),
            [L("For people downstream, these numbers", evidence="OPINION", source="our reading")], chapter_label="The Human Cost"),
    view("Taps back · *trucks* in", [ill("tap_off", 0.2, 1100, 200, 300, out="@came back"), ill("tap_on", "@came back", 1100, 200, 300),
                                     img("icon_truck", "@water trucks", 1440, 330, 220),
                                     ov("chip", "Mae Sai", 0.3, x=110, y=320, size=32, color=TH),
                                     ov("chip", "supply ≈80% back by 9 Nov", "@within days", x=110, y=380, size=32)],
         [L("In Mae Sai, much of the tap water", evidence="ESTABLISHED", source="The Nation · Reuters/AFP, Nov 2026")], size=80),
    reel([own("fishers_boat_fb", zoom=[1.0, 1.05]), art("animals_row", at="@Ten kinds", cut="wipe", **ILL)],
         [L("In November 2026, Thailand's fisheries", evidence="MEASURED", source="Thai Department of Fisheries, 23 Nov 2026")],
         overlays=[ov("chip", "Department of Fisheries · Kok", "@fisheries", x=64, y=160, size=32, out="@Ten kinds"),
                   ov("text", "*10* riverbed kinds above safety limits", "@Ten kinds", x=64, y=150, size=70),
                   ov("note", "the reports do not name the toxin", "@toxins", x=64, y=270, size=26)]),
    story([big("Advice: avoid *bottom-dwellers*", size=100)],
          [L("It advised people to avoid eating", evidence="ESTABLISHED", source="Thai Department of Fisheries, Nov 2026")]),
    reel([art("chilli_well", zoom=[1.0, 1.05], **ILL), own("riverside_farm", at="@Buyers still", cut="wipe",
                                                          caption=ocap("riverside_farm", " · Not the person quoted"))],
         [L("Farmers felt it too", evidence="ATTRIBUTED", source="Reuters, 1 Dec 2026 · Khaosod English, 3 Dec 2026")],
         overlays=[ov("chip", "a chilli farmer, Kok River · name withheld", "@chilli farmer", x=64, y=160, size=30),
                   ov("text", "≈ US$*1,180* for a well", "@one thousand", x=64, y=220, size=76),
                   ov("chip", "buyers still feared his crop · his price fell", "@Buyers still", x=64, y=340, size=30)]),
    view("*31* of 549 above", [ill("dot_grid", 0.2, 820, 200, 960),
                               ov("chip", "above the reference level · urine tests", "@reference level", x=110, y=340, size=28),
                               ov("note", "after screening 6,269 people in 338 villages", "@people tested", x=110, y=400, size=24)],
         [L("Health officials reported that 31 of 549", evidence="MEASURED", source="Thai Ministry of Public Health, 19 Nov 2026")], size=84),
    story([big("Exposure route: not *established*", size=96)],
          [L("Officials have not established how", evidence="UNCERTAIN", source="Thai Ministry of Public Health, Nov 2026")],
          overlays=[ov("chip", "illness linked to the rivers: none so far", "@not linked", x=120, y=620, size=34)]),
    {"type": "stick", "theme": "doodle", "sky": "paper", "ground": 640, "paper": True, "accent": "#B9791F", **ILL,
     "title": "*600+* walked for six days",
     # faceless walkers only (the stick "crowd" prop draws faces, so it is not used in this film)
     "items": [*[{"k": "man", "pose": "walk", "x": 180 + i * 120, "y": 630 - (i % 2) * 40, "s": .62 + (i % 2) * .06,
                  "at": 0.2 + i * .12, "c": (TH, "#ffb21e", "#8FA3D9", "#20a982")[i % 4], "faceless": True,
                  "to": [620 + i * 120, 630 - (i % 2) * 40], "dur": 7} for i, c in enumerate(range(8))],
               {"k": "sign", "text": "Chiang Rai", "x": 1600, "y": 630, "s": 1.0, "at": "@to Chiang Rai"},
               {"k": "chip", "text": "31 May – 5 Jun 2026", "x": 420, "y": 700, "at": "@mid", "c": "#ffffff"},
               {"k": "chip", "text": "residents · monks · students", "x": 1100, "y": 700, "at": "@monks", "c": "#ffffff"}],
     "lines": [L("In mid-2026, more than 600 residents", evidence="ATTRIBUTED", source="Mongabay, 8 Jun 2026")]},
    terrain([[99.7, 20.0, 1.2, 28, 0], [99.2, 20.6, 1.0, 46, 0]],
            [L("But who could stop the mining")], cam_t=[0, "@who controls"],
            countries=dict(TINTS), country_opacity=.14, rivers=MEKONG, routes=three(0, 0, kok=ABOVE, width=8),
            overlays=[ov("text", "Who controls the *hills*?", "@who controls", x=64, y=160, size=84)]),
]

# ------------------------------------------------------------ Chapter 6: The Conflict Economy
SCENES += [
    story([value("February 2021", label="the military seizes power · a civil war follows", calm=True)],
          [L("In February 2021, Myanmar's military", evidence="ESTABLISHED", source="UN · Reuters, 1 Feb 2021")],
          overlays=chapter_ov(6, "The Conflict *Economy*", x=120), chapter_label="The Conflict Economy"),
    story([value("2025–26", label="elections held by the military", calm=True)],
          [L("In 2025 and 2026, the military held elections", evidence="ESTABLISHED (elections held; presidency)",
             source="UN Special Rapporteur · UN High Commissioner for Human Rights · Human Rights Watch")],
          overlays=[tagov("ATTRIBUTED", "warned beforehand: could not be free or fair", "@could not be free", x=120, y=662),   # QC: clear of the value label
                    ov("chip", "April 2026: Min Aung Hlaing becomes president", "@In April", x=120, y=722, size=32)]),
    flat([90.5, 9.0, 103.5, 29.0], [L("According to Reuters, the army-backed", evidence="ATTRIBUTED", source="Reuters, 29 Dec 2026")],
         country_hl={"Myanmar": MM}, country_opacity=.3,
         overlays=[ov("text", "“does not have full control over *swathes of territory*”", "@does not have", x=110, y=200, size=58, w=900),
                   ov("chip", "Reuters, 29 Dec 2026", "@full control", x=110, y=420, size=30),
                   ov("note", "no control lines are drawn: no map of them is precise enough", "@#0+1", x=110, y=700, size=22)]),
    flat([90.5, 9.0, 103.5, 29.0], [L("In Kachin State, in Myanmar's far north", evidence="ATTRIBUTED", source="Mongabay, 16 Sep 2025")],
         country_hl={"Myanmar": MM}, country_opacity=.2, highlight={"Kachin": MM},
         markers=[mk(KACHIN_C, "Kachin State", MM, at="@Kachin State")],
         overlays=[ov("text", "*Kachin* State · far north", "@Kachin", x=110, y=200, size=70),
                   ov("note", "hundreds of km from the Kok", "@far north", x=110, y=300, size=26),
                   {"kind": "img", "src": IMG + f"o_{KACHIN_ONLY}.jpg", "at": "@rare-earth mining", "x": 1200, "y": 330, "w": 560, "tight": True,
                    "caption": ocap(KACHIN_ONLY)},
                   ov("chip", "Example image", "@rare-earth mining+0.1", x=1200, y=290, size=26, color=GOLD)]),
    flat([90.5, 9.0, 103.5, 29.0], [L("After fighting closed the main rare-earth hub", evidence="ESTABLISHED",
                                      source="Yale e360, Oct 2024 · Mongabay, Oct 2025")],
         country_hl={"Myanmar": MM}, country_opacity=.2, highlight={"Kachin": MM, "Shan": RARE},
         routes=[rt(KACHIN_C, SHAN_C, RARE, at="@spread south", arrow=True, travel=True, bend=.12)],
         overlays=[ov("chip", "late 2024: the main hub closes", "@late", x=110, y=200, size=32),
                   ov("text", "→ *Shan State*", "@spread south", x=110, y=270, size=80)]),
    terrain([[99.3, 20.45, 0.95, 30, 0], [99.2, 20.6, 1.15, 38, 0]],
            [L("There, according to a Shan human rights group", evidence="ATTRIBUTED", source="Shan Human Rights Foundation, Oct 2025")],
            countries=dict(TINTS), country_opacity=.12, rivers=MEKONG, routes=three(0, 0, width=7),
            areas=[{"center": [HEADWATERS[0] - .05, HEADWATERS[1]], "r_km": 16, "color": MM, "at": "@shared control"},
                   {"center": [HEADWATERS[0] + .06, HEADWATERS[1] - .04], "r_km": 16, "color": WA, "at": "@controlled jointly"}],
            labels=[tl((HEADWATERS[0] + .3, HEADWATERS[1] + .12), "shared control, per SHRF", "@shared control", kind="side", k=.8, color=GOLD)],
            overlays=[ov("chip", "Myanmar's military", "@Myanmar's military", x=64, y=560, size=32, color=MM),
                      ov("chip", "United Wa State Army", "@United Wa", x=64, y=620, size=32, color=WA),
                      ov("note", "area approximate · no sites, companies or people named", "@#0+1", x=64, y=700, size=22)]),
    story([big("United Wa State *Army*", small="UWSA · Myanmar's largest non-state armed group", size=100)],
          [L("The United Wa State Army is Myanmar's largest", evidence="ESTABLISHED", source="USIP · Frontier Myanmar")]),
    story([big("Protecting new rare-earth *mines*", small="according to four people familiar with the matter · Reuters, 2025", size=96)],
          [L("In 2025, Reuters reported that it was protecting", evidence="ATTRIBUTED", source="Reuters, June 2025")]),
    terrain([[99.2, 20.6, 1.15, 38, 0], [99.25, 20.55, 1.0, 30, 0]],
            [L("So the mines sit in hills", evidence="ATTRIBUTED", source="Reuters · Shan Human Rights Foundation")],
            countries=dict(TINTS), country_opacity=.12, rivers=MEKONG, routes=three(0, 0, width=7),
            areas=[{"center": [HEADWATERS[0] - .05, HEADWATERS[1]], "r_km": 16, "color": MM, "at": 0},
                   {"center": [HEADWATERS[0] + .06, HEADWATERS[1] - .04], "r_km": 16, "color": WA, "at": 0}],
            overlays=[ov("text", "Does not *fully* control", "@fully control", x=64, y=160, size=84),
                      ov("note", "according to these sources · area approximate", "@according", x=64, y=700, size=22)]),
    story([big("Who can order it to *stop*?", size=112)], [L("So if a mine here pollutes a river", evidence="OPINION", source="our question")]),
]

# ------------------------------------------------------------ Chapter 7: The Global Supply Chain, and THE REVEAL
SCENES += [
    flat([94.0, 17.0, 106.0, 27.0], [L("So why mine here at all")], country_hl={"Myanmar": MM, "China": CN, "Thailand": TH},
         routes=[rt((99.3, 21.0), KUNMING, RARE, at="@Follow", arrow=True, travel=True, bend=.15),
                 rt((98.0, 24.5), (101.0, 25.8), RARE, at="@Follow+0.4", arrow=True, travel=True, bend=.1)],
         overlays=chapter_ov(7, "The Global Supply *Chain*", x=110) + [ov("text", "Follow the *minerals*", "@Follow", x=110, y=200, size=80)],
         chapter_label="The Global Supply Chain"),
    story([value("≈98%", label="of the heavy rare-earth OXIDES China imported · 2023")],
          [L("In 2023, Myanmar supplied about 98%", evidence="ATTRIBUTED (estimate)", source="Global Witness, 2024 (Chinese customs data)")],
          overlays=[tagov("ESTIMATE", "not 98% of all China's rare earths", "@heavy rare-earth", x=120, y=700)]),
    story([big("The story most people *heard*", size=104)],
          [L("So the story most people heard", evidence="OPINION", source="2025 reporting: Mongabay · NPR · Stimson")],
          overlays=[ov("chip", "rare earths → clean energy → poisoned water downstream", "@clean-energy", x=120, y=600, size=30),
                    ov("note", "the 2025 framing in Mongabay, NPR and Stimson reports (outlets named, no headlines reproduced)", "@poisoned", x=120, y=670, size=22)]),
    story([big("2025 · first estimate: Kok, mostly *rare earths*", size=90)],
          [L("In 2025, a first estimate by Thai researchers", evidence="ATTRIBUTED", source="Naresuan University team, via SBS and The Diplomat, 2025")],
          overlays=[ov("note", "heavy metals in general, not arsenic alone", "@linked most", x=120, y=660, size=26)]),
    view("Late 2026: *arsenic alone*", [ill("envelope_sealed", 0.2, 1460, 240, 340),   # QC: clear of the rail ill("jars", "@old river samples", 820, 330, 620),
                                       ov("chip", "Tanapon Phenrat · Thailand Science Research and Innovation (TSRI)", "@lead researcher", x=110, y=300, size=26),
                                       ov("chip", "2008–09: old", "@two thousand and eight", x=110, y=380, size=30),
                                       ov("chip", "2025–26: new", "@with new ones", x=110, y=440, size=30),
                                       ov("note", "thorium used as a marker", "@chemical fingerprints", x=110, y=520, size=24)],
         [L("But in late 2026, the same lead researcher's", evidence="ATTRIBUTED", source="The Nation · Thai Examiner, 6 Dec 2026")], size=76,
         no_bookmark=True),   # QC: the envelope itself is on screen; the chip would sit on it
    # THE REVEAL (VISUALS §9): the envelope opens; Sai rows grow on "two-thirds"; a soft bell at the end of the line and a
    # one-beat silence; then the Kok rows. Bar length = the middle of each reported range, on a 0-100% scale.
    {"type": "bars", "title": "What the fingerprints *matched*", "kicker": "share of the extra arsenic · model estimate",
     "max": 100, "scale_note": "bar length: middle of each range · dashed line: half (50%)", "ref": {"value": 50, "label": "", "at": "@two-thirds"},
     "bars": [{"label": "Sai · gold / sulphide ore", "value": 67.5, "display": "≈67–68%", "tag": "ATTRIBUTED", "color": GOLDM, "at": "@two-thirds"},
              {"label": "Sai · rare earths", "value": 32.5, "display": "≈32–33%", "tag": "ATTRIBUTED", "color": RARE, "at": "@two-thirds+0.35"},
              {"label": "Kok · gold / sulphide ore", "value": 55.5, "display": "≈50–61%", "tag": "ATTRIBUTED", "color": GOLDM, "at": "@#1"},
              {"label": "Kok · rare earths", "value": 44.5, "display": "≈39–50%", "tag": "ATTRIBUTED", "color": RARE, "at": "@Rare-earth mining"}],
     "rows_at": "@In the Sai",
     "overlays": [ill("envelope_open", 0.1, 800, 330, 380, out="@two-thirds"),
                  ov("note", "model estimate · Thai government-commissioned research, Nov 2026 (via The Nation)", "@#0+0.6", x=600, y=700, size=24),
                  ov("chip", "gold: the larger share in BOTH rivers", "@half or more", x=1180, y=190, size=28, color=GOLD)],
     "lines": [L("In the Sai, about two-thirds", evidence="ATTRIBUTED", source="Thai government-commissioned research, Nov 2026 (via The Nation)",
                 pause=1.0, bell="end"),
               L("In the Kok, the gold signal", evidence="ATTRIBUTED", source="The Nation, Nov–Dec 2026 · Thai Examiner")]},
    story([big("Areas, not yet individual *mines*", size=100)],
          [L("These are estimates for areas upstream", evidence="UNCERTAIN", source="FACTCHECK §1 row 3 · The Nation, Nov 2026")],
          overlays=[ov("note", "not peer-reviewed · individual mines need site samples", "@not proof", x=120, y=660, size=28)]),
    view("Inspect *gold* areas first", [ill("two_areas", 0.2, 760, 220, 1050),
                                        ov("chip", "the researchers' recommendation", "@recommended", x=110, y=400, size=30)],
         [L("Even so, the researchers recommended", evidence="ATTRIBUTED", source="The Nation, Nov 2026")], size=80),
    view("Where does the gold *go*?", [ill("gold_question", 0.2, 760, 260, 1050),
                                       ov("chip", "no reliable source traces it", "@could not find", x=110, y=420, size=30)],
         [L("And where does that gold go", evidence="UNCERTAIN", source="our search (RESEARCH G08)")], size=80),
    flat([94.0, 12.0, 106.0, 27.0], [L("There is one more twist", evidence="ESTABLISHED", source="The Nation · Mongabay, Oct–Dec 2026")],
         country_hl={"Myanmar": MM, "China": CN, "Thailand": TH},
         routes=[rt((99.3, 21.0), KUNMING, RARE, at=0.1, arrow=True, bend=.15),
                 rt((99.0, 17.5), (98.9, 20.6), CHEM, at="@Thailand was also", arrow=True, travel=True, bend=-.2)],
         overlays=[ov("text", "Thailand in the *chain*", "@Thailand was also", x=110, y=200, size=80)]),
    view("Four *chemicals*", [img("icon_chem", "@four chemicals", 1400, 200, 220),
                              ov("chip", "ammonium sulphate", "@four chemicals+0.2", x=110, y=330, size=32, color=CHEM),
                              ov("chip", "oxalic acid", "@four chemicals+0.5", x=110, y=390, size=32, color=CHEM),
                              ov("chip", "ammonium nitrate", "@four chemicals+0.8", x=110, y=450, size=32, color=CHEM),
                              ov("chip", "sulphuric acid", "@four chemicals+1.1", x=110, y=510, size=32, color=CHEM),
                              ov("note", "until 30 Nov 2026: no special controls from Thai border districts · no share by country is claimed",
                                 "@without special", x=110, y=590, size=24)],
         [L("Until 30 November 2026, four chemicals", evidence="ESTABLISHED", source="The Nation · The Star, 1 Dec 2026")], size=84),
    flat([96.5, 13.0, 101.8, 21.2], [L("Since then, Thailand has put them under", evidence="ESTABLISHED", source="The Nation · The Star, 1 Dec 2026")],
         country_hl={"Thailand": TH, "Myanmar": MM}, country_opacity=.2,
         markers=[mk((98.9, 16.9), "Tak · 5", TH, at="@fifteen"), mk((97.97, 19.3), "Mae Hong Son · 4", TH, at="@fifteen+0.3"),
                  mk(CHIANGRAI, "Chiang Rai · 3", TH, at="@fifteen+0.6"), mk((99.5, 14.0), "Kanchanaburi · 3", TH, at="@fifteen+0.9")],
         overlays=[ov("text", "Controls, not a *ban*", "@export controls", x=110, y=200, size=76),
                   ov("chip", "15 border districts", "@fifteen", x=110, y=320, size=34),
                   ov("note", "from 30 Nov 2026 · reportedly until 31 Jan 2027 · markers: provinces", "@border districts", x=110, y=390, size=24)]),
    flat([94.0, 10.0, 112.0, 27.0], [L("And Mongabay found more than 50", evidence="ATTRIBUTED", source="Mongabay, Oct 2026")],
         country_hl={"Myanmar": MM, "China": CN, "Thailand": TH},
         routes=[rt((98.6, 19.5), (100.3, 15.5), GREY, at="@importing", arrow=True, travel=True, bend=.1),
                 rt(LAEMCHABANG, (112.0, 22.5), GREY, at="@on to China", arrow=True, travel=True, bend=-.2)],
         markers=[mk(LAEMCHABANG, "Laem Chabang port", TH, at="@on to China")],
         overlays=[ov("text", "*50+* Thai-registered importers", "@more than fifty", x=110, y=200, size=70),
                   ov("chip", "mostly re-exported to China", "@on to China", x=110, y=310, size=32),
                   ov("note", "no company named · routes schematic", "@on to China+0.6", x=110, y=380, size=22)]),
    view("*Other* minerals", [ov("chip", m, f"@others+{i * .3:.1f}", x=110 + (i % 3) * 330, y=340 + (i // 3) * 70, size=34, color=GREY)
                              for i, m in enumerate(("antimony", "copper", "lead", "manganese", "tin", "tungsten"))]
                             + [ov("text", "Not shown to come from the Kok or Sai *mines*", "@not rare earths", x=110, y=520, size=54, w=1500),
                                ov("note", "Mongabay's list · the data may be incomplete", "@not rare earths+0.6", x=110, y=610, size=24)],
         [L("The minerals Mongabay named", evidence="ATTRIBUTED", source="Mongabay, Oct 2026")], size=84),
    story([quote("We never learn which *mines* supply us", "an importer · Mongabay, Oct 2026 · paraphrase · name withheld", label="paraphrase")],
          [L("One importer told Mongabay", evidence="ATTRIBUTED", source="Mongabay, Oct 2026")], qsize=QUOTE),
]

# ------------------------------------------------------------ Chapter 8: Who Is Responsible? (then the tail, built from lines.py)
ROWS = [("MEASURED (known)", "all three rivers at times · Mekong mud · taps cut · 10 river animals · 31 of 549"),
        ("ATTRIBUTED (suspected)", "mining areas upstream · more gold than rare earths (model) · 33 suspected sites"),
        ("UNCERTAIN (unknown)", "which mines · how much is natural · any health harm · no mine samples published")]


def board(title, ats, line, **kw):
    d = {"type": "board", "title": title, "kicker": "Known · suspected · unknown",
         "rows": [{"tag": t, "text": x, "at": a} for (t, x), a in zip(ROWS, ats)], "lines": [line]}
    d.update(kw)
    return d


SCENES += [
    board("Who is *responsible*?", [99, 99, 99], L("So who is responsible? Start with the evidence"),
          overlays=chapter_ov(8, "Who Is *Responsible*?", x=110, out=1.2), chapter_label="Who Is Responsible?"),
    board("What we *know*", ["@measured", 99, 99],
          L("What we know", evidence="MEASURED", source="PCD · MRC · Thai ministries of health and fisheries, 2025–26"),
          focus=[{"row": 0, "at": "@mud of the Mekong"}]),
    board("What is *suspected*", [0, "@suspected", 99],
          L("What is suspected", evidence="ATTRIBUTED", source="Thai government-commissioned research, Nov 2026 · Thai government, Dec 2026"),
          focus=[{"row": 1, "at": "@more to gold"}]),
    story([quote("no confirmed evidence establishing a direct link … to mining activities in any specific country or *area*",
                 "Mekong River Commission, 2026")],
          [L("The Mekong River Commission is more cautious", evidence="DISPUTED", source="Mekong River Commission, 2026")], qsize=60,
          overlays=[ov("chip", "more cautious", "@more cautious", x=120, y=160, size=32)]),
    board("What nobody *knows*", [0, 0, "@nobody knows"],
          L("What nobody knows yet", evidence="UNCERTAIN", source="as of 31 Dec 2026 (re-check at lock)"),
          focus=[{"row": 2, "at": "@no one had published"}]),
    reel([art("tor_doc", zoom=[1.0, 1.06], pos="70% 40%", **ILL)],
         [L("In August 2026, Thailand signed a three-year", evidence="ESTABLISHED", source="The Nation · Mongabay, 17 Nov 2026")],
         overlays=[ov("text", "Terms of *Reference*", "@agreement", x=64, y=160, size=84),
                   ov("chip", "Aug 2026 · 3 years", "@three-year", x=64, y=280, size=32),
                   ov("chip", "joint water monitoring", "@joint water", x=64, y=340, size=32)]),
    view("A plan *dropped*", [img("drafts", 0.2, 760, 170, 1060, out="@dropped"), img("drafts_struck", "@dropped", 760, 170, 1060),   # QC: clear of title, chips, subtitles
                              ov("chip", "per Mongabay, which saw both drafts", "@saw both", x=110, y=600, size=30),
                              ov("chip", "at Myanmar's request", "@Myanmar's request", x=110, y=660, size=30)],
         [L("According to Mongabay, which saw both drafts", evidence="ATTRIBUTED", source="Mongabay, 17 Nov 2026 (single source)")], size=76,
         **ILL),
    story([big("Myanmar: own tests *within* national limits", small="2022–26 · data not published", size=88)],
          [L("Myanmar says its own tests, from 2022", evidence="DISPUTED", source="Myanmar delegation, via The Nation and Mongabay, Nov–Dec 2026")],
          overlays=[ov("note", "Tachileik, 30 Nov 2026: its delegation “declined to commit” to a six-month halt", "@not published", x=120, y=680, size=26)]),
    story([quote("always asks Chinese enterprises overseas to abide by local laws and regulations and opposes any act that harms "
                 "the ecological *environment*", "Guo Jiakun, PRC Foreign Ministry, 25 Nov 2026 (official English)")],
          [L("China's foreign ministry said", evidence="ATTRIBUTED", source="PRC Foreign Ministry press conference, 25 Nov 2026")], qsize=54,
          overlays=[ov("chip", "experts: yes · a halt: not said", "@send experts", x=120, y=160, size=30)]),
    {"type": "world", "focus": [92, 8, 118, 32], "zoom": 1.04, "hex": True, "highlight": {"China": CN, "Myanmar": MM, "Thailand": TH},
     "arcs": [{"from": list(BANGKOK), "to": list(GUILIN), "color": "#F3EEE4", "at": "@Thailand handed"}],
     "markers": [wm(GUILIN, "Guilin, China", CN, "@Guilin"), wm(BANGKOK, "Thailand", TH, 0.3)],
     "overlays": [ov("chip", "27–28 Dec 2026", "@late December", x=64, y=560, size=32),
                  ov("text", "*33* sites · suspend, please", "@thirty-three", x=64, y=620, size=64)],
     "lines": [L("Then, in late December 2026, in Guilin", evidence="ESTABLISHED", source="Reuters, 29 Dec 2026 · The Nation · The Star, 28 Dec 2026")]},
    view("Review *yes* · halt *no*", [img("icon_check", "@joint review", 110, 330, 100), ov("chip", "joint review", "@joint review", x=230, y=355, size=34),
                                      img("icon_check", "@sampling", 110, 450, 100), ov("chip", "sampling at 6 sites in Myanmar", "@sampling", x=230, y=475, size=34),
                                      img("icon_cross", "@not to a halt", 110, 570, 100), ov("chip", "a halt", "@not to a halt", x=230, y=595, size=34)],
         [L("Myanmar agreed to a joint review", evidence="ESTABLISHED", source="The Star, 28 Dec 2026")], size=80),
    story([value("none", label="mines confirmed as stopped · 31 Dec 2026", calm=True)],
          [L("At the end of 2026, no mine had been confirmed", evidence="UNCERTAIN", source="Reuters · The Nation, Dec 2026 (re-check at lock)")],
          overlays=[ov("note", "a Thai deputy prime minister said some had stopped, without saying which", "@stopped", x=120, y=700, size=24)]),
    {"type": "world", "focus": [-135, 38, -100, 56], "zoom": 1.04, "hex": True, "highlight": {"Canada": "#d9a6a6", "United States of America": CN},
     "markers": [wm(TRAIL, "Trail, British Columbia", GOLD, "@smelter"), wm((-106.0, 52.0), "Canada", "#d9a6a6", "@Canada"),
                 wm((-112.0, 44.0), "United States", CN, "@United States")],
     "overlays": [ov("text", "Trail Smelter case · *1941*", "@nineteen forty-one", x=64, y=560, size=70),
                  ov("note", "smoke from a smelter crossed the border", "@smoke", x=64, y=660, size=26)],
     "lines": [L("Is there a rule for this", evidence="ESTABLISHED", source="Trail Smelter arbitration (US v. Canada), 1938–41")]},
    reel([art("trail_doc", zoom=[1.0, 1.12], pos="68% 42%", **ILL)],
         [L("It ruled that no state may let", evidence="ESTABLISHED", source="Trail Smelter award, 11 Mar 1941 (UN RIAA vol. III)")],
         overlays=[ov("chip", "serious consequence", "@serious harm", x=64, y=200, size=32),
                   ov("chip", "clear and convincing evidence", "@clear and convincing", x=64, y=260, size=32, color=GOLD),
                   ov("note", "words quoted exactly · the page is drawn", 0.6, x=64, y=700, size=22)]),
    reel([art("stockholm_doc", zoom=[1.0, 1.12], pos="68% 40%", **ILL)],
         [L("In 1972, at a United Nations conference", evidence="ESTABLISHED", source="Stockholm Declaration, 1972, Principle 21")],
         overlays=[ov("chip", "Stockholm · 1972 · Principle 21", "@Stockholm", x=64, y=200, size=32),
                   ov("text", "“jurisdiction or *control*”", "@jurisdiction", x=64, y=270, size=64),
                   ov("note", "a separate document from the 1941 award", 0.6, x=64, y=700, size=22)]),
    terrain([[99.2, 20.6, 1.1, 38, 0]],
            [L("In our view, this case raises a hard question", evidence="OPINION", source="our view")],
            countries=dict(TINTS), country_opacity=.12, rivers=MEKONG, routes=three(0, 0, width=7),
            areas=[{"center": [HEADWATERS[0] - .05, HEADWATERS[1]], "r_km": 16, "color": MM, "at": 0},
                   {"center": [HEADWATERS[0] + .06, HEADWATERS[1] - .04], "r_km": 16, "color": WA, "at": 0}],
            overlays=[ov("text", "“jurisdiction or *control*”", 0.2, x=64, y=160, size=70),
                      ov("chip", "areas the state does not fully control?", "@does not fully", x=64, y=280, size=32, color=GOLD)]),
    {"type": "versus", "vs": False, "topic": "Who agreed to a *tribunal*?", "at": [0.3, "@Thailand and Myanmar"], "card_h": 330,
     "head_colors": [GREY, GOLD],
     "left": {"head": "1941", "text": "both governments *agreed*", "text_size": 50, "foot": "United States · Canada"},
     "right": {"head": "Today", "text": "*no* such agreement", "text_size": 50, "foot": "Thailand · Myanmar"},
     "lines": [L("And in the 1941 case, both governments", evidence="ESTABLISHED", source="Trail Smelter arbitration · our check, Dec 2026")]},
    reel([art("sai_schematic", zoom=[1.08, 1.0], pos="40% 45%", **ILL)],
         [L("In our view, that is the lesson", evidence="OPINION", source="our conclusion")],
         overlays=[ov("text", "A test shows *what*.", "@A test", x=64, y=150, size=80),
                   ov("text", "Proof of *where* takes longer.", "@Proving where", x=64, y=250, size=80)]),
    {"type": "world", "focus": [-170, -50, 190, 72], "zoom": 1.06, "hex": True,
     "stamps": [stamp((31.0, 22.0), "Nile", "@sixty"), stamp((22.0, 45.5), "Danube", "@sixty+0.3"),
                stamp((-60.0, -3.5), "Amazon", "@sixty+0.6"), stamp((70.0, 28.0), "Indus", "@sixty+0.9"),
                stamp((104.5, 15.5), "Mekong", "@shared by two", GOLD)],
     "overlays": [ov("text", "≈ *60%* of the world's fresh water", "@sixty", x=64, y=560, size=72),
                  ov("note", "flows through basins shared by two or more countries · UN-Water", "@coordinates", x=64, y=660, size=26)],
     "lines": [L("And about 60% of the world's fresh water", evidence="ATTRIBUTED (estimate)", source="UN-Water")]},
]

# ================================================================ THE THREE SHORTS (9:16), VISUALS §10.2
SHORT_END = {"cta": "Subscribe for more untold stories from Southeast Asia", "kicker": "Research Based Story", "len": 2.0}
SHORT_TITLE_END = "Why Were the Taps Turned Off?"      # the one Short offered on the documentary's end screen


def tail():
    """Every line after the last fixed scene, in lines.py order: the question card, the subscribe card, and the end screen on
    the 'Watch next' line (one long video + one Short, owner direction)."""
    last = max(ORDER[u] for u in USED)
    out = []
    for k in [k for k in LINES if k not in USED and ORDER[k] > last]:
        en = LINES[k][0].lower()
        line = LK(k)
        if "watch next" in en or k == list(LINES)[-1]:
            out.append({"type": "endcard", "kicker": "Watch next on Research Based Story", "title": "Who Controls the *Mekong*?",
                        "cta": "The great river these three flow into, and the six countries that share it",
                        "slots": {"video": "Who Controls the Mekong?", "short": SHORT_TITLE_END,
                                  "playlist": "Myanmar and the World"},
                        "lines": [line]})
        else:
            out.append(cta_card(line))
    return out


def _hook_reel(shots, hook, line, extra=(), size=104):
    """A Short's first scene: bold visual and the hook on frame 0, no fade (cut_in), the hook pill."""
    return reel(shots, [line], cut_in=True, hook_pill=True, overlays=[ov("text", hook, -0.6, pos="title", size=size), *extra])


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


def _ev(line, tag, src=None):
    line["evidence"] = tag
    if src:
        line["source"] = src
    return line


def _sv(focus, line, **kw):
    d = {"type": "map", "focus": focus, "labels": False, "neighbours": True, "rivers": ["Mekong"], "river_color": MEKC,
         "country_hl": dict(TINTS), "country_opacity": .22, "lines": [line]}
    d.update(kw)
    return d


def _tv(cam, line, **kw):
    """A vertical terrain map of the three rivers."""
    d = terrain(cam, [line], countries=dict(TINTS), country_opacity=.14, rivers=MEKONG, label_scale=1.5)
    d.update(kw)
    return d


def _bars_v(title, kicker, bars, line, **kw):
    d = {"type": "bars", "title": title, "kicker": kicker, "bars": bars, "lines": [line]}
    d.update(kw)
    return d


LIMIT_BAR = {"label": "The limit", "note": "0.01 mg/L", "value": 1, "display": "1×", "color": WITHIN, "at": 0.3}

# --- Short 1: "Why Were the Taps Turned Off?" (any time)
S1_BEATS = [
    ("It happened in November 2026", lambda l: _sv([97.5, 17.0, 102.0, 22.2], _ev(l, "ESTABLISHED", "Thai government, Nov 2026"),
        country_hl={"Myanmar": MM, "Thailand": TH, "Laos": LA}, markers=[mk(MAESAI, "Mae Sai", TH, at="@Mae Sai")],
        overlays=[ov("chip", "northern Thailand", "@northern Thailand", y=250, x=330, size=40),
                  ov("chip", "Myanmar (Burma)", "@also called Burma", y=330, x=350, size=40)])),
    ("Arsenic in the river water feeding", lambda l: reel([own("sampling_boat_fb", v=True)],
        [_ev(l, "MEASURED", "Thai government, via Reuters/AFP, 18 Nov 2026")],
        overlays=[ov("text", "≈ *30×* the limit", "@thirty times", y=250, x=200, size=120),
                  ov("note", "river water at the plant · not tap water", "@local plant", y=420, x=150, size=32)])),
    ("The government says more than 20,000", lambda l: story([value("20,000+", label="households · government figure")],
        [_ev(l, "ESTABLISHED", "Thai government, Nov 2026")])),
    # Production QC: the compact 1080x780 schematic sits at y 460-1240 (between the rail row and the subtitles); the rail goes
    # in one row under the title, so it no longer covers TACHILEIK
    ("The river is the Sai", lambda l: reel([art("sai_schematic_v", zoom=[1.0, 1.04], size="100% auto", pos="50% 40%", **ILL)],
        [_ev(l, "ESTABLISHED", "Map: RBS · schematic, not to scale")], evidence_pos="top", evidence_top=380,
        overlays=[ov("text", "The *border* itself", "@border itself", y=250, x=240, size=96)])),
    # Owner-side QC (1 Jan 2027): tap and truck moved down 100/80 px so the Illustration badge clears the source box
    ("Water trucks filled the gaps", lambda l: {"type": "view", "overlays": [
        ill("tap_on", "@back", 390, 580, 300), img("icon_truck", 0.2, 420, 940, 240),
        ov("text", "Trucks · then taps *back*", 0.2, y=250, x=150, size=90)], "lines": [_ev(l, "ESTABLISHED", "The Nation · Reuters/AFP, Nov 2026")]}),
    ("But the tests kept coming back high", lambda l: _bars_v("The Sai: ≈*25–30×*", "November 2026",
        [dict(LIMIT_BAR), {"label": "Sai", "note": "Nov 2026", "value": 30, "display": "≈25–30×", "tag": "MEASURED", "color": SAIC,
                           "at": "@twenty-five"}],
        _ev(l, "MEASURED", "Al Jazeera · Reuters/AFP, Nov 2026"), scale_note="To scale · Sai bar: top of the range")),
    ("On the nearby Kok River", lambda l: reel([own("fishers_boat_fb", v=True), art("animals_row_v", at="@ten kinds", cut="wipe", size="100% auto",
                                                                                     pos="50% 40%", **ILL)],
        [_ev(l, "MEASURED", "Thai Department of Fisheries, 23 Nov 2026")],
        overlays=[ov("text", "*10* riverbed kinds", "@ten kinds", y=250, x=240, size=100),
                  ov("note", "toxins above safety limits · toxin not named", "@toxins", y=400, x=180, size=30)])),
    ("Thailand suspects mines across", lambda l: {"type": "versus", "vs": False, "topic": "Whose *arsenic*?", "at": [0.2, "@Myanmar says"],
        "card_h": 420, "head_colors": [TH, MM],
        "left": {"head": "Thailand", "text": "*33* suspected sites", "text_size": 56},
        "right": {"head": "Myanmar", "text": "tests *within* limits · not published", "text_size": 48},
        "lines": [_ev(l, "DISPUTED", "Thai government · Myanmar delegation, Nov–Dec 2026")]}),
    ("Officials have not linked", lambda l: story([big("Illness linked to the rivers: *none so far*", size=92)],
        [_ev(l, "UNCERTAIN", "Thai Ministry of Public Health, Nov 2026")])),
]
SHORT1 = short_scenes(1, lambda l: _hook_reel([art("tap_off_v", **ILL), own("sampling_boat_fb", v=True, at=1.4, cut="whip", caption=None,
                                                                              credit=ocredit("sampling_boat_fb"))],
                                              "Why were the taps *turned off*?", l),
                      S1_BEATS, "Whose water is it to *protect*?")

# --- Short 2: "Measured, Suspected, Unknown: A Poisoned River" (any time; no gold-vs-rare-earth share)
S2_BEATS = [
    ("Three small rivers", lambda l: _tv([[99.7, 20.3, 0.55, 20, 0]], _ev(l, "ESTABLISHED", MAPSRC),
        routes=[river(KOK, KOKC, "@the Kok"), river(SAI, SAIC, "@the Sai"), river(RUAK, RUAKC, "@the Ruak")],
        labels=[tl((99.55, 19.97), "Kok", "@the Kok", kind="side", color=KOKC), tl((99.75, 20.5), "Sai", "@the Sai", kind="sidel", color=SAIC),
                tl((99.93, 20.6), "Ruak", "@the Ruak", kind="side", color=RUAKC), tl((99.1, 20.9), "Shan State", "@Shan State", kind="town")])),
    ("Here is what has been measured", lambda l: {"type": "board", "title": "Three *kinds*",
        "rows": [{"tag": "MEASURED", "text": "what has been measured", "at": "@measured"},
                 {"tag": "ATTRIBUTED", "text": "what is suspected", "at": "@suspected"},
                 {"tag": "UNCERTAIN", "text": "what nobody knows yet", "at": "@nobody knows"}], "lines": [l]}),
    ("Measured: Thai tests", lambda l: _bars_v("*Measured*", "arsenic · × the limit",
        [dict(LIMIT_BAR), {"label": "Sai", "note": "Nov 2026", "value": 30, "display": "up to ≈30×", "tag": "MEASURED", "color": SAIC,
                           "at": "@thirty times"}],
        _ev(l, "MEASURED", "PCD 2025–26 · Reuters/AFP, Nov 2026"), scale_note="To scale")),
    ("In 2026, arsenic in the Mekong's riverbed", lambda l: reel([own("sediment_sampling_fb", v=True)],
        [_ev(l, "MEASURED", "Thai PCD, Apr 2026, via Mongabay and AFP")],
        overlays=[ov("text", "≈ *9×*", "@nine times", y=250, x=380, size=150, color=ABOVE),
                  ov("note", "the danger level for river life · Mekong mud near Chiang Saen", "@danger", y=430, x=120, size=30)])),
    ("Suspected: Thailand links", lambda l: reel([own("mine_satellite", v=True, zoom=[1.0, 1.08])],
        [_ev(l, "ATTRIBUTED", "Thai government, Dec 2026")],
        overlays=[ov("text", "*Suspected*: 33 sites", "@Suspected", y=250, x=180, size=96)])),
    ("Researchers and reporters point", lambda l: {"type": "view", "overlays": [
        ill("hills_mines", 0.2, 60, 520, 960), ov("text", "Rare earths · *gold*", 0.2, y=250, x=200, size=90)],
        "lines": [_ev(l, "ATTRIBUTED", "Reuters · Shan Human Rights Foundation · Thai officials, 2025–26")]}),
    ("Unknown: which individual mines", lambda l: story([big("Which mines? *Unknown*", small="no samples from the mines published · 31 Dec 2026", size=100)],
        [_ev(l, "UNCERTAIN", "as of 31 Dec 2026")])),
    ("Arsenic also occurs naturally", lambda l: {"type": "view", "overlays": [
        ill("well_rock", 0.2, 190, 520, 700), ov("text", "Natural in some *wells*", 0.2, y=250, x=150, size=88),
        tagov("DISPUTED", "Myanmar: own tests within limits · not published", "@Myanmar says", x=80, y=1120, size=30)],
        "lines": [_ev(l, "UNCERTAIN", "Thai Dept of Groundwater Resources · Myanmar delegation, 2026")]}),
]
SHORT2 = short_scenes(2, lambda l: _hook_reel([own("sampling_boat_fb", v=True, caption=None, credit=ocredit("sampling_boat_fb")),
                                               own("mine_satellite", v=True, at=1.6, cut="whip", caption=None, credit=ocredit("mine_satellite"))],
                                              "Whose *arsenic* is it?", l),
                      S2_BEATS, "Who has to *prove* it?")

# --- Short 3: "Not Only Rare Earths: What the Arsenic Fingerprints Showed" (post AFTER the documentary: gives away the reveal)
S3_BEATS = [
    ("Since 2025, Thai tests", lambda l: _tv([[99.7, 20.3, 0.55, 20, 0]], _ev(l, "MEASURED", "PCD · MRC, 2025–26"),
        routes=three(0.2, 0.2, kok=ABOVE, sai=ABOVE, ruak=RUAKC), labels=[tl((99.1, 20.9), "Shan State", "@Shan State", kind="town")],
        overlays=[ov("chip", "above the limit", "@above the limit", y=250, x=330, size=40, color=ABOVE)])),
    ("Reports point to two kinds", lambda l: {"type": "view", "overlays": [
        ill("hills_mines", 0.2, 60, 520, 960), ov("text", "Rare earths · *gold*", 0.2, y=250, x=200, size=90)],
        "lines": [_ev(l, "ATTRIBUTED", "Reuters · Thai officials, 2025")]}),
    ("Most early reports focused", lambda l: story([big("2025: mostly *rare earths*", small="a first estimate · the Kok · heavy metals in general", size=96)],
        [_ev(l, "ATTRIBUTED", "Naresuan University team, via SBS and The Diplomat, 2025")])),
    ("Then, in late 2026", lambda l: {"type": "view", "overlays": [
        ill("jars", 0.2, 130, 520, 820), ov("text", "Arsenic *alone*", 0.2, y=250, x=250, size=96)],
        "lines": [_ev(l, "ATTRIBUTED", "The Nation · Thai Examiner, Dec 2026")]}),
    ("In the Sai, about two-thirds", lambda l: _bars_v("Sai: ≈*⅔* gold", "share of the extra arsenic · model estimate",
        [{"label": "gold / sulphide ore", "value": 67.5, "display": "≈67–68%", "tag": "ATTRIBUTED", "color": GOLDM, "at": "@two-thirds"},
         {"label": "rare earths", "value": 32.5, "display": "≈32–33%", "tag": "ATTRIBUTED", "color": RARE, "at": "@two-thirds+0.4"}],
        _ev(l, "ATTRIBUTED", "Thai government-commissioned research, Nov 2026 (via The Nation)"), max=100, rows_top=590,
        scale_note="middle of each range · 0–100%", ref={"value": 50, "label": "half", "at": 0.2})),
    ("In the Kok, the gold signal", lambda l: _bars_v("Kok: *half* or more", "share of the extra arsenic · model estimate",
        [{"label": "gold / sulphide ore", "value": 55.5, "display": "≈50–61%", "tag": "ATTRIBUTED", "color": GOLDM, "at": 0.3},
         {"label": "rare earths", "value": 44.5, "display": "≈39–50%", "tag": "ATTRIBUTED", "color": RARE, "at": 0.7}],
        _ev(l, "ATTRIBUTED", "The Nation, Nov–Dec 2026"), max=100, rows_top=590,
        scale_note="middle of each range · 0–100%", ref={"value": 50, "label": "half", "at": 0.2})),
    ("These are estimates for areas", lambda l: story([big("Areas, not single *mines*", small="inspect 2 gold-mining areas first", size=100)],
        [_ev(l, "UNCERTAIN", "The Nation, Nov 2026")])),
    ("And Thailand was part of the chain", lambda l: {"type": "view", "overlays": [
        img("icon_chem", 0.2, 420, 480, 240), ov("text", "Thailand in the *chain*", 0.2, y=250, x=150, size=90)]
        + [ov("chip", c, f"@four chemicals+{i * .3:.1f}", x=110, y=800 + i * 80, size=40, color=CHEM)
           for i, c in enumerate(("ammonium sulphate", "oxalic acid", "ammonium nitrate", "sulphuric acid"))],
        "lines": [_ev(l, "ESTABLISHED", "The Nation · The Star, 1 Dec 2026")]}),
]
SHORT3 = short_scenes(3, lambda l: _hook_reel([art("envelope_v", **ILL), own("mine_satellite", v=True, at=1.6, cut="whip", caption=None,
                                                                             credit=ocredit("mine_satellite"))],
                                              "Blamed *one* kind of mine. Fingerprints pointed *more* to another.", l, size=76),
                      S3_BEATS, "Who answers for the *water*?")

SHORTS = [
    {"id": "short-taps", "title": "Why Were the Taps Turned Off?", "hook": "Why were the taps *turned off*?",
     "scenes": SHORT1, "endcard_title": "The Poisoned River"},
    {"id": "short-measured", "title": "Measured, Suspected, Unknown: A Poisoned River", "hook": "Whose *arsenic* is it?",
     "scenes": SHORT2, "endcard_title": "The Poisoned River"},
    {"id": "short-fingerprints", "title": "Not Only Rare Earths: What the Arsenic Fingerprints Showed",
     "hook": "Blamed *one* kind of mine. Fingerprints pointed *more* to another.",
     "pill": "What the *fingerprints* showed",   # Production QC: the header pill (the 3-line hook covered every title)
     "trim": {"max_pause": 0.3, "gap": -0.3},   # Production QC: 77.5 s -> under 75 s by pauses only (no words cut)
     "scenes": SHORT3, "endcard_title": "The Poisoned River", "after_documentary": True},
]

# ================================================================ assemble the documentary
SCENES += tail()
SCENES = finish(SCENES, LINES, fallback, "documentary")

# the "fingerprints" bookmark (as episode 18's "2026" chip): a small gold chip under the logo from after the envelope line to
# the reveal, so the promise stays in view
_first = next((k for k in LINES if "fingerprints" in LINES[k][0].lower()), None)
_last = next((k for k in LINES if LINES[k][0].startswith("In the Sai, about two-thirds")), None)
_on = False
for _sc in SCENES:
    _ks = [EN2K[l["en"]] for l in _sc["lines"]]
    if _first in _ks:
        _on = True
        continue          # the envelope scene shows the envelope itself
    if _last in _ks:
        _on = False
    if _on and _sc["type"] not in ("bars", "board", "stick") and not _sc.pop("no_bookmark", False):   # QC: not over the schematic's Mekong label
        _sc.setdefault("overlays", []).append(ov("chip", "fingerprints", 0, x=1690, y=176, size=22, color=GOLD))


# ================================================================ STILLS (VISUALS §10): one shared design
def _tcred(k):
    return f"Example image: {OCAP[k]} · {ocredit(k)}"


THUMB = {"A": "WHOSE ARSENIC?", "B": "TAPS TURNED OFF", "C": "ACROSS THE BORDER"}   # owner: 1-3 words; the owner's text wins


def _draft_thumb(row_label, default):
    """A thumbnail text from SCRIPT-DRAFT.md's table (row 'A (main)', 'B', 'C'), if it is 1-4 words."""
    p = HERE / "SCRIPT-DRAFT.md"
    if p.exists():
        for row in p.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\|\s*\**" + row_label + r"\b[^|]*\|\s*\*\*(.+?)\*\*", row)
            if m and 1 <= len(m.group(1).split()) <= 4:
                return m.group(1).strip()
    return default


THUMB = {k: _draft_thumb(k, v) for k, v in THUMB.items()}
# the reveal and the naming rule: no thumbnail names gold or a company (SCRIPT-DRAFT)
assert not any(re.search(r"gold|company", t, re.I) for t in THUMB.values()), THUMB


def _hi(t, word):
    return t.replace(word, f"*{word}*", 1) if word in t else t


def _split2(t):
    w = t.split()
    return " ".join(w[:len(w) // 2]) + "|" + " ".join(w[len(w) // 2:]) if len(w) > 1 else t


STILLS = {
    "key_art": {"photo": IMG + "o_mine_satellite.jpg", "pos": "50% 45%", "kicker": "Research Based Story",
                "title": "Whose *arsenic*?", "line": "Three rivers. One border. Who proves where the poison came from?",
                "credit": _tcred("mine_satellite"), "reconstruction": "example"},
    # A: the mine from space (left) | a brown river town (right); the seam is the border. Both real photos, both Example images.
    "thumbnail": {"layout": "key_art", "photo": IMG + "o_mine_satellite.jpg", "pos": "45% 45%",
                  "photo2": IMG + "o_river_town_aerial.jpg", "pos2": "50% 50%", "split_at": 600,
                  "title": _hi(_split2(THUMB["A"]), THUMB["A"].split()[-1]), "size": 150, "kicker": None, "line": None,
                  "reconstruction": "example",
                  "credit": "Example images · left: " + ocredit("mine_satellite") + " · right: " + ocredit("river_town_aerial"),
                  "variants": [
        # B: the drawn tap with the coral OFF mark over a brown river (Illustration; no stock photo)
        {"file": "thumbnail-b.jpg", "photo": ART + "thumb_tap.svg", "fit": True, "pos": "50% 50%", "photo2": None,
         "title": _hi(_split2(THUMB["B"]), THUMB["B"].split()[-1]), "size": 140, "reconstruction": "illustration",
         "credit": "Illustration: RBS"},
        # C: the Sai as the border (schematic map), the words on the right over Thailand's side
        {"file": "thumbnail-c.jpg", "photo": ART + "thumb_border.svg", "fit": True, "pos": "50% 50%", "photo2": None,
         "title": _hi(_split2(THUMB["C"]), THUMB["C"].split()[-1]), "size": 130, "reconstruction": None,
         "credit": None}]},   # the credit is burned into thumb_border.svg bottom-left (the layout's vertical credit touches the logo)
    "carousel": {"series": "The Poisoned River", "slides": [
        {"layout": "cover", "photo": IMG + "o_mine_satellite.jpg", "title": "Whose *arsenic*?",
         "line": "In November 2026, taps were turned off in 14 Thai villages. The river came from across the border. Swipe for what is known.",
         "credit": _tcred("mine_satellite"), "reconstruction": "example"},
        {"layout": "map", "title": "Three rivers, one *border*", "size": 76, "img": ART + "rivers_map.svg",
         "caption": "The Kok, the Sai and the Ruak rise in Myanmar's Shan State and flow into northern Thailand and the Mekong. "
                    "Rivers drawn approximately.",
         "evidence": "ESTABLISHED", "source": "Map: RBS · Natural Earth"},
        {"layout": "numbers", "title": "What was *measured*", "rows": [
            {"value": "≈25–30×", "label": "the Sai, Nov 2026 (× the 0.01 mg/L limit)", "tag": "MEASURED", "num": 27.5, "color": SAIC},
            {"value": "up to ≈5×", "label": "the Kok, most tests 2025–26", "tag": "MEASURED", "num": 4.7, "color": KOKC},
            {"value": "≈9×", "label": "Mekong mud near Chiang Saen: the danger level for river life", "tag": "MEASURED"}],
         "scale_note": "Bars to scale (river water) · Sai: middle of the range",
         "evidence": "MEASURED", "source": "Thai PCD · Reuters/AFP · Mongabay/AFP, 2025–26"},
        {"layout": "fact", "photo": ART + "car_people.svg", "fit": True, "photo_h": 640, "reconstruction": "illustration",
         "title": "What it means for *people*", "size": 70,
         "body": "Taps cut in 14 villages. Ten kinds of riverbed animals above safety limits. Officials have not linked any illness "
                 "to the rivers so far.",
         "evidence": "MEASURED", "source": "Thai government · Dept of Fisheries · Ministry of Public Health, Nov 2026"},
        {"layout": "fact", "photo": ART + "car_versus.svg", "fit": True, "photo_h": 640, "reconstruction": "illustration",
         "title": "What is *suspected*", "size": 70,
         "body": "Thailand lists 33 suspected mining sites upstream. Myanmar says its own tests were within national limits, but has "
                 "not published them.",
         "evidence": "DISPUTED", "source": "Thai government · Myanmar delegation, Nov–Dec 2026"},
        # slide 6 gives away the reveal: post the full carousel AFTER the documentary, or swap in "before" (VISUALS §10.3)
        {"layout": "numbers", "title": "Not only rare *earths*", "rows": [
            {"value": "Sai ≈⅔", "label": "of the extra arsenic matched gold or sulphide-ore mining", "tag": "ATTRIBUTED", "num": 67.5, "color": GOLDM},
            {"value": "Kok ≈½+", "label": "the gold signal: about half or more", "tag": "ATTRIBUTED", "num": 55.5, "color": GOLDM}],
         "scale_note": "model estimate · areas, not single mines",
         "evidence": "ATTRIBUTED", "source": "Thai government-commissioned research, Nov 2026 (via The Nation)",
         "before": {"layout": "map", "title": "Who can stop a *mine*?", "size": 76, "img": ART + "rivers_map_halo.svg",
                    "caption": "Some mining land on the Kok is under shared control, according to a Shan human rights group. At the end "
                               "of 2026, no one had published samples from the mines themselves.",
                    "evidence": "UNCERTAIN", "source": "Shan Human Rights Foundation, Oct 2025 · as of 31 Dec 2026"}},
        {"layout": "sources", "items": [
            "Thai Pollution Control Department (2025–26)", "Thai Ministry of Public Health (Nov 2026)",
            "Thai Department of Fisheries (Nov 2026)", "Mekong River Commission (2025; 2026)", "World Health Organization",
            "Reuters · AFP · Al Jazeera", "Mongabay (2025–26)", "The Nation (Thailand)", "Global Witness (2024)",
            "Shan Human Rights Foundation (2025)"],
         "note": "Some photos are examples only and may not show the exact places described. Maps and drawings: RBS.", "fs": 30},
        {"layout": "end", "question": "Can a country protect its water when the pollution starts beyond its borders?", "size": 70,
         "actions": ["A test shows what is in the water. Proving where it came from takes longer.", "Save · Share",
                     "Full documentary on Research Based Story"], "icons": ["comment", "share", "watch"],
         "evidence": "OPINION"}]},
    # Facebook photo story: only if the owner accepts the screenshot licences (FACTCHECK §7.2); the order tells the story
    "photo_story": {"captioned": True, "items": [
        {"photo": IMG + f"o_{k}.jpg", "caption": "Example image: " + OCAP[k], "credit": ocredit(k)}
        for k in ("river_town_aerial", "sampling_boat_fb", "mine_satellite", "officials_sampling_fb", "sediment_sampling_fb",
                  "riverbank_boat_fb", "riverside_farm", "fishers_boat_fb")]},
}

SIMPLIFIED = []    # Production fills this in against VISUALS §11 (what was built, what was simplified)


if __name__ == "__main__":   # python3 episodes/19-poisoned-river/story.py: the robustness report
    print(f"documentary: {len(SCENES)} scenes, {sum(len(sc['lines']) for sc in SCENES)} of {len(LINES)} lines")
    for s in SHORTS:
        print(f"{s['id']}: {len(s['scenes'])} scenes, {sum(len(sc['lines']) for sc in s['scenes'])} lines")
    print("thumbnails:", THUMB)
    print("\n".join(["warnings:"] + WARN) if WARN else "no warnings")
    sys.exit(0)
