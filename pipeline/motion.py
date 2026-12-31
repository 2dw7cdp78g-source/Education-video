"""Ep14 visual system: fast photo reels, a tilted 3D relief map with a flying camera, a 135-dot breakdown, and
citizenship cards. Scene functions here are registered into scenes.py (scene_<type>), so episodes use them like any
other scene type. Everything is deterministic: CSS animations are stepped by render.js, and the map camera runs from
window.__frame(t), which render.js calls with the segment time for every frame.

Scene time: a scene can span several rendered segments; CTX["t0"] is where this segment starts inside the scene and
CTX["sd"] is the whole scene's length. Animations use negative delays (-t0) so motion continues across segments.
"""
import json
import math
import random
from pathlib import Path

import scenes as S

HERE = Path(__file__).resolve().parent
e = S.e

# ---------------------------------------------------------------- theme: "loom" (Ep14)
# Ink-dark base, marigold, ruby and jade accents from Myanmar textiles; Anton headlines, Playfair italic kickers,
# Noto Serif Myanmar for Burmese titles.
S.THEMES["loom"] = {
    "colors": {"bg": "#0f0c12", "panel": "#1b1520", "land": "#2a2230", "land_line": "#0f0c12", "neighbour": "#17121b",
               "neighbour_line": "#2c2433", "text": "#fbf6ee", "muted": "#cbbfb2", "gold": "#f4b324", "red": "#e03b4f",
               "green": "#19b39c", "blue": "#3f86e0"},
    "shade": "15,12,18",
    "art": {"GOLD": "#f4b324", "NAVY": "#0f0c12", "PANEL": "#1b1520", "LAND": "#2a2230", "LINE": "#3a3040", "RED": "#e03b4f"},
    "css": """
@font-face {{ font-family: Anton; src: url('file://{fonts}/anton-latin-400-normal.woff2'); }}
@font-face {{ font-family: Playfair; src: url('file://{fonts}/playfair-display-latin-700-italic.woff2'); font-style: italic; font-weight: 700; }}
@font-face {{ font-family: Playfair; src: url('file://{fonts}/playfair-display-latin-600-normal.woff2'); font-weight: 600; }}
@font-face {{ font-family: MMS; src: url('file://{fonts}/noto-serif-myanmar-myanmar-700-normal.woff2'); font-weight: 700; }}
@font-face {{ font-family: MMS; src: url('file://{fonts}/noto-serif-myanmar-myanmar-900-normal.woff2'); font-weight: 900; }}
.p {{ display: none; }}
.grain {{ opacity: .6; }}
.brand {{ font-family: Anton, Inter, sans-serif !important; letter-spacing: .08em; font-weight: 400 !important; }}
""",
}

PALETTE = {"Kachin": "#e03b4f", "Kayah": "#f08a24", "Kayin": "#19b39c", "Chin": "#f4b324", "Bamar": "#9b6bd6",
           "Mon": "#3f86e0", "Rakhine": "#e05fa0", "Shan": "#7cc242"}


def _go():
    return bool(S.CTX.get("enter") or S.CTX.get("new"))


def _t():
    return float(S.CTX.get("t0", 0)), max(float(S.CTX.get("sd", 6)), 0.2)


# ---------------------------------------------------------------- reel: fast photo cuts
TRANS = ["whip", "zoom", "wipe", "flash", "rise", "whipl"]


def _shot_img(sh, v, idx, seed):
    """One photo filling the frame (or contained with a blurred fill when its shape is far from the frame)."""
    rnd = random.Random(seed * 31 + idx)
    src = sh["src"]
    pos = sh.get("pos", "center")
    kx, ky = rnd.choice([-1, 1]) * rnd.uniform(1.5, 4), rnd.choice([-1, 1]) * rnd.uniform(1, 3)
    z0, z1 = (1.04, 1.2) if rnd.random() < .5 else (1.2, 1.04)
    if sh.get("zoom"):   # explicit Ken Burns: [from, to] scale
        z0, z1 = sh["zoom"]
    kb = f"--kx:{kx:.1f}%;--ky:{ky:.1f}%;--z0:{z0};--z1:{z1}"
    if sh.get("size"):   # a tighter crop: background-size (e.g. "220%") with background-position as the crop centre
        kb += f";background-size:{sh['size']}"
    if sh.get("fit"):
        return (f"<div class='rfill' style=\"background-image:url('file://{src}')\"></div>"
                f"<div class='rimg rfit' style=\"background-image:url('file://{src}');background-position:{pos};{kb}\"></div>")
    return f"<div class='rimg' style=\"background-image:url('file://{src}');background-position:{pos};{kb}\"></div>"


def _chip(text, sub="", cls=""):
    if not text:
        return ""
    s = f"<i>{e(sub)}</i>" if sub else ""
    return f"<div class='rchip {cls}'><span class='pin'></span><b>{e(text)}</b>{s}</div>"


def scene_reel(s, v, state):
    """Rapid photo sequence. s["shots"]: [{src, pos, fit, credit, label, sub}] or {"pair": [shotA, shotB], "labels": [..]}.
    Each shot holds sd/n seconds (sd = scene length), entering with a different cut. Optional group title:
    s["name"] (big Latin), s["name_my"] (Burmese), s["count"] ("12 groups"), s["kicker"]."""
    C = S.COLORS
    t0, sd = _t()
    shots = s["shots"]
    n = len(shots)
    wts = [float(sh.get("w", 1)) for sh in shots]   # optional per-shot weight: a shot with w=2 holds twice as long
    starts = [sd * sum(wts[:i]) / sum(wts) for i in range(n)]
    if any("at" in sh for sh in shots):   # explicit cut times (seconds from the scene start, e.g. resolved "@word" cues)
        starts = [float(sh.get("at", starts[i])) if i else 0.0 for i, sh in enumerate(shots)]
    ends = starts[1:] + [sd]
    seed = s.get("seed", 3)
    W, H = (1080, 1920) if v else (1920, 1080)
    out = []
    for i, sh in enumerate(shots):
        a = starts[i]
        seg = ends[i] - a
        tr = sh.get("cut") or ("cut" if i == 0 and s.get("first_cut") == "none" else TRANS[(i + seed) % len(TRANS)])
        if i == 0 and not s.get("first_trans"):
            tr = "none"
        dur = seg + .6
        style = f"--a:{a - t0:.3f}s;--dur:{dur:.3f}s;z-index:{10 + i}"
        if sh.get("pair"):
            A, B = sh["pair"]
            labs = sh.get("labels", ["", ""])
            halves = []
            for j, (P, lab) in enumerate(((A, labs[0]), (B, labs[1]))):
                side = (f"top:{0 if j == 0 else 50}%;left:0;right:0;height:50%" if v else f"left:{0 if j == 0 else 50}%;top:0;bottom:0;width:50%")
                cred = f"<div class='rcred'>{e(P.get('credit', ''))}</div>" if P.get("credit") else ""
                halves.append(f"<div class='rhalf rh{j}' style='{side}'>{_shot_img(P, v, i * 2 + j, seed)}"
                              f"<div class='rlab'>{e(lab)}</div>{cred}</div>")
            body = "".join(halves) + "<div class='rdiv'></div>"
        else:
            cred = f"<div class='rcred'>{e(sh.get('credit', ''))}</div>" if sh.get("credit") else ""
            body = _shot_img(sh, v, i, seed) + cred
        chip = _chip(sh.get("label", ""), sh.get("sub", ""))
        if sh.get("caption"):   # photo caption chip (place · date · credit), bottom-left above the subtitles (G12)
            import overlays as OV
            chip += OV.caption_html(sh["caption"], v, "animation:ovin .5s ease calc(var(--a) + .3s) both")
        flash = "<div class='rflash'></div>" if tr == "flash" else ""
        edge = "<div class='redge'></div>" if tr == "wipe" else ""
        out.append(f"<div class='shot t-{tr}' style='{style}'>{body}{chip}{flash}{edge}</div>")
    title = ""
    if s.get("name"):
        cnt = f"<div class='rcount'>{e(s['count'])}</div>" if s.get("count") else ""
        kick = f"<div class='rkick'>{e(s['kicker'])}</div>" if s.get("kicker") else ""
        my = f"<div class='rmy'>{e(s['name_my'])}</div>" if s.get("name_my") else ""
        col = s.get("color", C["gold"])
        title = (f"<div class='rtitle{' go' if _go() else ''}' style='--c:{col}'>{kick}<div class='rname'>{e(s['name'])}</div>"
                 f"<div class='rbar'></div>{my}{cnt}</div>")
    elif s.get("title"):
        txt = "".join(f"<b>{e(w)}</b>" if k % 2 else e(w) for k, w in enumerate(s["title"].split("*")))
        kick = f"<div class='rkick'>{e(s['kicker'])}</div>" if s.get("kicker") else ""
        title = f"<div class='rtitle rplain{' go' if _go() else ''}'>{kick}<div class='rhead'>{txt}</div></div>"
    if s.get("big"):
        sub = f"<div class='bsub'>{e(s['big_sub'])}</div>" if s.get("big_sub") else ""
        title += (f"<div class='bigw{' go' if _go() else ''}'><div class='bignum' style='font-size:{s.get('big_size', min(300 if v else 280, int((940 if v else 1700) / (.5 * len(s['big'])))))}px'>"
                  f"{''.join(f'<span style=--i:{k}>{e(ch)}</span>' for k, ch in enumerate(s['big']))}</div>{sub}</div>")
    css = f"""<style>
.bigw {{ position:absolute; inset:0; z-index:55; display:flex; flex-direction:column; align-items:center; justify-content:center;
  {'padding-bottom:300px' if v else 'padding-bottom:120px'}; background:radial-gradient(ellipse at center, rgba(15,12,18,.7), rgba(15,12,18,.25) 70%); }}
.bignum {{ font-family:Anton,Inter,sans-serif; line-height:1; color:#fff; letter-spacing:.02em; text-shadow:0 14px 60px rgba(0,0,0,.7); white-space:nowrap; }}
.bignum span {{ display:inline-block; }}
.go .bignum span {{ animation: bpop .5s cubic-bezier(.2,.9,.3,1.4) calc(var(--i) * .07s + .1s) both; }}
@keyframes bpop {{ from {{ opacity:0; transform:translateY(60px) scale(.5); }} }}
.bsub {{ font-family:Playfair,serif; font-style:italic; font-weight:700; font-size:{50 if v else 46}px; color:{C['gold']}; margin-top:10px;
  text-shadow:0 3px 16px rgba(0,0,0,.9); text-align:center; max-width:{940 if v else 1300}px; }}
.go .bsub {{ animation: tin .6s cubic-bezier(.2,.9,.2,1) .5s both; }}
.shot {{ position:absolute; inset:0; overflow:hidden; opacity:0; animation: sh-on .01s linear var(--a) both; }}
@keyframes sh-on {{ to {{ opacity:1; }} }}
.rimg {{ position:absolute; inset:-2%; background-size:cover; filter:saturate(1.12) contrast(1.06);
  animation: rkb var(--dur) linear var(--a) both; }}
.rfit {{ background-size:contain; background-repeat:no-repeat; inset:0; filter:drop-shadow(0 20px 60px rgba(0,0,0,.6)) saturate(1.1); }}
.rfill {{ position:absolute; inset:-6%; background-size:cover; background-position:center; filter:blur(34px) brightness(.55) saturate(1.2); }}
@keyframes rkb {{ from {{ transform:scale(var(--z0)) translate(var(--kx),var(--ky)); }} to {{ transform:scale(var(--z1)) translate(0,0); }} }}
.t-whip {{ animation: sh-on .01s linear var(--a) both, whip .38s cubic-bezier(.7,0,.2,1) var(--a) both; }}
.t-whipl {{ animation: sh-on .01s linear var(--a) both, whipl .38s cubic-bezier(.7,0,.2,1) var(--a) both; }}
@keyframes whip {{ from {{ transform:translateX(100%); filter:blur(24px); }} 60% {{ filter:blur(8px); }} to {{ transform:none; filter:none; }} }}
@keyframes whipl {{ from {{ transform:translateX(-100%); filter:blur(24px); }} 60% {{ filter:blur(8px); }} to {{ transform:none; filter:none; }} }}
.t-zoom {{ animation: zin .45s cubic-bezier(.2,.8,.2,1) var(--a) both; }}
@keyframes zin {{ from {{ opacity:0; transform:scale(1.35); filter:blur(10px); }} to {{ opacity:1; transform:none; filter:none; }} }}
.t-wipe {{ animation: sh-on .01s linear var(--a) both, wipe .5s cubic-bezier(.65,0,.25,1) var(--a) both; }}
@keyframes wipe {{ from {{ clip-path:polygon(100% 0,100% 0,100% 100%,100% 100%); }} to {{ clip-path:polygon(-20% 0,100% 0,100% 100%,0 100%); }} }}
.redge {{ position:absolute; top:0; bottom:0; width:10px; background:{C['gold']}; box-shadow:0 0 30px {C['gold']}; left:100%;
  animation: edge .5s cubic-bezier(.65,0,.25,1) var(--a) both; z-index:5; }}
@keyframes edge {{ from {{ left:100%; opacity:1; }} 90% {{ opacity:1; }} to {{ left:-2%; opacity:0; }} }}
.t-flash {{ animation: sh-on .01s linear var(--a) both; }}
.rflash {{ position:absolute; inset:0; background:#fff; z-index:6; opacity:0; animation: fl .35s ease-out var(--a) both; }}
@keyframes fl {{ 0% {{ opacity:.95; }} to {{ opacity:0; }} }}
.t-rise {{ animation: sh-on .01s linear var(--a) both, rise .45s cubic-bezier(.2,.9,.2,1) var(--a) both; }}
@keyframes rise {{ from {{ transform:translateY(100%); }} to {{ transform:none; }} }}
.t-none {{ animation: sh-on .01s linear var(--a) both; }}
.rhalf {{ position:absolute; overflow:hidden; }}
.rh0 {{ animation: hin0 .5s cubic-bezier(.2,.9,.2,1) var(--a) both; }}
.rh1 {{ animation: hin1 .5s cubic-bezier(.2,.9,.2,1) calc(var(--a) + .12s) both; }}
@keyframes hin0 {{ from {{ transform:translate{'Y' if v else 'X'}(-100%); }} }}
@keyframes hin1 {{ from {{ transform:translate{'Y' if v else 'X'}(100%); }} }}
.rdiv {{ position:absolute; {'left:0;right:0;top:50%;height:8px;margin-top:-4px' if v else 'top:0;bottom:0;left:50%;width:8px;margin-left:-4px'};
  background:{C['gold']}; z-index:4; box-shadow:0 0 24px rgba(0,0,0,.6); }}
.rlab {{ position:absolute; {'left:40px;top:40px' if v else 'left:36px;bottom:300px'}; font-family:Anton,Inter,sans-serif; font-size:{46 if v else 44}px;
  letter-spacing:.06em; text-transform:uppercase; color:#fff; background:rgba(15,12,18,.78); padding:6px 20px 8px; border-left:6px solid {C['gold']};
  animation: lab .5s cubic-bezier(.2,.9,.2,1) calc(var(--a) + .35s) both; }}
.rhalf.rh1 .rlab {{ {'top:auto;bottom:40px' if v else ''} }}
@keyframes lab {{ from {{ opacity:0; transform:translateY(20px); }} }}
.rcred {{ position:absolute; {'right:24px;bottom:16px' if not v else 'left:0;right:0;text-align:center;bottom:14px'}; font-size:{15 if not v else 18}px;
  color:rgba(255,255,255,.7); text-shadow:0 1px 4px rgba(0,0,0,.9); z-index:7; }}
.rhalf .rcred {{ {'right:16px;bottom:10px;left:auto;text-align:right' if not v else 'bottom:10px'}; font-size:13px; }}
.rchip {{ position:absolute; {'left:50%;transform:translateX(-50%);top:560px' if v else 'right:64px;top:120px'}; z-index:8; display:flex; align-items:center; gap:14px;
  background:rgba(15,12,18,.8); border:2px solid rgba(255,255,255,.18); border-radius:40px; padding:10px 26px 10px 16px; white-space:nowrap;
  font-family:Inter,MM,sans-serif; color:#fff; animation: chip .5s cubic-bezier(.2,.9,.3,1.3) calc(var(--a) + .3s) both; }}
.rchip b {{ font-size:{34 if v else 30}px; font-weight:800; }}
.rchip i {{ font-style:normal; font-size:{26 if v else 24}px; color:{C['muted']}; }}
.pin {{ width:18px; height:18px; border-radius:50% 50% 50% 0; transform:rotate(-45deg); background:{C['gold']}; box-shadow:0 0 0 5px rgba(244,179,36,.25); }}
@keyframes chip {{ from {{ opacity:0; transform:{'translateX(-50%) ' if v else ''}scale(.6); }} }}
.rtitle {{ position:absolute; z-index:60; {'left:0;right:0;top:250px;align-items:center;text-align:center' if v else 'left:70px;top:90px;align-items:flex-start'};
  display:flex; flex-direction:column; transform-origin:{'50% 0' if v else '0 0'}; animation: rshrink .6s cubic-bezier(.6,0,.2,1) {s.get('shrink_at', 2.4) - t0:.2f}s both; }}
@keyframes rshrink {{ to {{ transform:{'translateY(-60px) scale(.6)' if v else 'translate(-20px,-40px) scale(.55)'}; }} }}
.rkick {{ font-family:Playfair,serif; font-style:italic; font-weight:700; font-size:{40 if v else 36}px; color:{C['gold']}; text-shadow:0 3px 14px rgba(0,0,0,.9); }}
.rname {{ font-family:Anton,Inter,sans-serif; font-size:{s.get('name_size', 170 if v else 150)}px; line-height:.92; color:#fff; text-transform:uppercase;
  letter-spacing:.01em; text-shadow:0 10px 40px rgba(0,0,0,.65), 0 3px 0 rgba(0,0,0,.35); }}
.rbar {{ width:{260 if v else 300}px; height:10px; background:var(--c); margin:14px 0 6px; box-shadow:0 4px 18px rgba(0,0,0,.5); transform-origin:left; }}
.rmy {{ font-family:MMS,MM,serif; font-weight:900; font-size:{70 if v else 62}px; line-height:1.55; color:#fff; text-shadow:0 4px 22px rgba(0,0,0,.85); }}
.rcount {{ font-family:Anton,Inter,sans-serif; font-size:{50 if v else 44}px; color:var(--c); letter-spacing:.04em; text-shadow:0 3px 14px rgba(0,0,0,.9);
  background:rgba(15,12,18,.75); padding:2px 18px; margin-top:4px; }}
.rhead {{ font-family:Anton,Inter,sans-serif; font-size:{s.get('size', 112 if v else 96)}px; line-height:1; color:#fff; text-transform:uppercase;
  max-width:{960 if v else 1300}px; text-shadow:0 8px 34px rgba(0,0,0,.75); }}
.rhead b {{ font-weight:400; color:{C['gold']}; }}
.go.rtitle > * {{ animation: tin .6s cubic-bezier(.2,.9,.2,1) both; }}
.go.rtitle > *:nth-child(2) {{ animation-delay:.1s; }} .go.rtitle > *:nth-child(3) {{ animation:bar .5s .25s cubic-bezier(.7,0,.2,1) both; }}
.go.rtitle > *:nth-child(4) {{ animation-delay:.35s; }} .go.rtitle > *:nth-child(5) {{ animation-delay:.5s; }}
@keyframes tin {{ from {{ opacity:0; transform:translateY(40px); clip-path:inset(0 0 100% 0); }} to {{ clip-path:inset(0 0 -20% 0); }} }}
@keyframes bar {{ from {{ transform:scaleX(0); }} }}
.rshade {{ position:absolute; inset:0; z-index:50; pointer-events:none;
  background:{'linear-gradient(180deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,0) 30%, rgba(0,0,0,0) 62%, rgba(0,0,0,.6) 100%)' if v else
              'linear-gradient(90deg, rgba(0,0,0,.6) 0%, rgba(0,0,0,0) 45%), linear-gradient(0deg, rgba(0,0,0,.6) 0%, rgba(0,0,0,0) 30%)'}; }}
</style>"""
    if any(sh.get("caption") for sh in shots):
        import overlays as OV
        css += OV.css(v)
    return css + "".join(out) + "<div class='rshade'></div>" + title


# ---------------------------------------------------------------- terrain: tilted relief map, flying camera
_MAPS = {}


def _relief(d):
    d = Path(d)
    if str(d) not in _MAPS:
        meta = json.loads((d / "relief.json").read_text())
        _MAPS[str(d)] = meta
    return _MAPS[str(d)]


def _mpx(meta, lon, lat):
    z = meta["zoom"]
    n = 256 * 2 ** z
    r = math.radians(lat)
    x = (lon + 180) / 360 * n - meta["origin"][0]
    y = (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * n - meta["origin"][1]
    return x, y


def _region_paths(meta):
    regions = json.load(open(HERE / "data" / "myanmar_regions.geojson"))
    out = {}
    for f in regions["features"]:
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        d = []
        for poly in polys:
            for ring in poly:
                pts = [_mpx(meta, lon, lat) for lon, lat in ring]
                d.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z")
        out[f["properties"]["name"]] = "".join(d)
    return out


def scene_terrain(s, v, state):
    """3D relief map. s["map"]: folder with relief.jpg/json. s["cam"]: list of [lon, lat, zoom, tilt_deg, rot_deg]
    keyframes, spread over the scene (or s["cam_t"]: their times in seconds). zoom = screen px per map px.
    s["states"]: {region: colour} filled and outlined in order (s["draw_at"] seconds for the first, then every s["draw_step"]).
    s["labels"]: [{lon, lat, text, my, at, kind: group|town|big, color}] standing upright on the map."""
    C = S.COLORS
    t0, sd = _t()
    meta = _relief(s["map"])
    mw, mh = meta["size"]
    paths = _region_paths(meta)
    states = s.get("states", {})
    da, dstep = s.get("draw_at", .3), s.get("draw_step", .5)
    svg = [f"<svg class='tsvg' width='{mw}' height='{mh}' viewBox='0 0 {mw} {mh}'>"]
    allmm = "".join(paths.values())
    # everything outside Myanmar is darkened, so the country stands out
    svg.append(f"<path d='M-12000,-12000H{mw + 12000}V{mh + 12000}H-12000Z{allmm}' fill='rgba(8,6,12,{s.get('dim', .58)})' fill-rule='evenodd'/>")
    if states and s.get("dim_others", True):
        rest = "".join(p for k, p in paths.items() if k not in states)
        svg.append(f"<path d='{rest}' fill='rgba(8,6,12,.32)'/>")
    svg.append(f"<path d='{allmm}' fill='none' stroke='rgba(255,255,255,.62)' stroke-width='2.6'/>")
    for i, (name, col) in enumerate(states.items()):
        col = C.get(col, col)
        at = da + i * dstep - t0
        svg.append(f"<path class='tfill' style='--at:{at:.2f}s' d='{paths[name]}' fill='{col}' fill-opacity='.30'/>"
                   f"<path class='tglow' style='--at:{at:.2f}s' pathLength='1' d='{paths[name]}' fill='none' stroke='{col}' stroke-width='22' stroke-opacity='.35' stroke-linejoin='round'/>"
                   f"<path class='tline' style='--at:{at:.2f}s' pathLength='1' d='{paths[name]}' fill='none' stroke='{col}' stroke-width='7' stroke-linejoin='round'/>")
    if any(s.get(k) for k in ("countries", "rivers", "routes", "outline", "areas")):
        svg.append(_terrain_extras(s, meta, t0))   # G2: country fills, traced rivers, routes, "approximate" areas, outline
    svg.append("</svg>")
    labs = []
    for L in s.get("labels", []):
        x, y = _mpx(meta, L["lon"], L["lat"])
        kind = L.get("kind", "group")
        col = C.get(L.get("color", "gold"), L.get("color", C["gold"]))
        my = f"<span class='lmy'>{e(L['my'])}</span>" if L.get("my") else ""
        at = L.get("at", .8) - t0
        inner = (f"<div class='lin {kind}' style='--at:{at:.2f}s;--c:{col}'><div class='lbox'><b>{e(L['text'])}</b>{my}</div>"
                 f"<div class='lstem'></div><div class='ldot'></div></div>")
        fade = (f" style='animation:tlout .4s ease {float(L['out']) - t0:.2f}s forwards'" if L.get("out") is not None else "")
        if fade and s.get("tilt_safe_out"):
            # an opacity animation on the preserve-3d .tlab flattens it, so a tilted camera hides the label: fade a flat
            # inner wrapper instead (opt-in, episode 16; older scenes keep their HTML)
            inner, fade = f"<div style='position:absolute;left:0;top:0;width:0;height:0;{fade[8:-1]}'>{inner}</div>", ""
        labs.append(f"<div class='tlab' data-x='{x:.1f}' data-y='{y:.1f}' data-k='{L.get('k', 1)}'{fade}>{inner}</div>")
    if any(L.get("out") is not None for L in s.get("labels", [])):   # a label can leave ("out"), e.g. before the camera moves on
        labs.append("<style>@keyframes tlout { to { opacity:0; } }</style>")
    cams = [[*_mpx(meta, c[0], c[1]), c[2], c[3], c[4] if len(c) > 4 else 0] for c in s["cam"]]
    ct = s.get("cam_t") or [sd * i / max(1, len(cams) - 1) for i in range(len(cams))]
    W, H = (1080, 1920) if v else (1920, 1080)
    title = ""
    if s.get("title"):
        txt = "".join(f"<b>{e(w)}</b>" if k % 2 else e(w) for k, w in enumerate(s["title"].split("*")))
        kick = f"<div class='rkick'>{e(s['kicker'])}</div>" if s.get("kicker") else ""
        title = f"<div class='ttitle{' go' if _go() else ''}'>{kick}<div class='thead'>{txt}</div></div>"
    css = f"""<style>
.tcam {{ position:absolute; inset:0; perspective:{s.get('persp', 1500)}px; perspective-origin:50% {s.get('horizon', 40)}%; overflow:hidden;
  background:radial-gradient(ellipse at 50% 30%, #1d2a3a 0%, #0b0f16 70%); }}
.tworld {{ position:absolute; left:50%; top:{s.get('cy', 60 if not v else 56)}%; width:{mw}px; height:{mh}px; transform-origin:0 0; transform-style:preserve-3d; }}
.tworld img {{ position:absolute; left:0; top:0; filter:saturate(1.08) contrast(1.04); }}
.tworld img.tmain {{ width:{mw}px; height:{mh}px; }}
.tfog {{ position:absolute; left:0; right:0; top:0; height:{'30%' if v else '34%'}; pointer-events:none; z-index:30;
  background:linear-gradient(180deg, #0d1420 0%, rgba(13,20,32,.85) 28%, rgba(13,20,32,0) 100%); }}
.rkick {{ font-family:Playfair,serif; font-style:italic; font-weight:700; font-size:{40 if v else 36}px; color:{C['gold']}; text-shadow:0 3px 14px rgba(0,0,0,.9); }}
.tsvg {{ position:absolute; left:0; top:0; overflow:visible; }}
.tfill {{ animation: tf .8s ease-out calc(var(--at) + .4s) both; }}
@keyframes tf {{ from {{ fill-opacity:0; }} }}
.tline, .tglow {{ stroke-dasharray:1; animation: td 1.3s cubic-bezier(.5,0,.2,1) var(--at) both; }}
@keyframes td {{ from {{ stroke-dashoffset:1; }} to {{ stroke-dashoffset:0; }} }}
.tlab {{ position:absolute; left:0; top:0; width:0; height:0; transform-style:preserve-3d; }}
.lin {{ position:absolute; left:0; bottom:0; transform:translateX(-50%); display:flex; flex-direction:column; align-items:center;
  animation: lp .55s cubic-bezier(.2,.9,.3,1.35) var(--at) both; transform-origin:50% 100%; }}
@keyframes lp {{ from {{ opacity:0; transform:translateX(-50%) translateY(30px) scale(.4); }} }}
.lbox {{ background:rgba(15,12,18,.86); border:3px solid var(--c); border-radius:14px; padding:8px 22px 10px; text-align:center; white-space:nowrap;
  box-shadow:0 14px 40px rgba(0,0,0,.55); display:flex; flex-direction:column; align-items:center; }}
.lbox b {{ font-family:Anton,Inter,sans-serif; font-weight:400; font-size:44px; line-height:1.05; color:#fff; letter-spacing:.03em; text-transform:uppercase; }}
.lmy {{ font-family:MMS,MM,serif; font-weight:700; font-size:30px; line-height:1.5; color:var(--c); }}
.lstem {{ width:4px; height:46px; background:var(--c); }}
.ldot {{ width:20px; height:20px; border-radius:50%; background:var(--c); border:4px solid #fff; margin-top:-4px; box-shadow:0 0 18px var(--c); }}
.lin.town .lbox {{ background:rgba(255,255,255,.92); border:none; padding:4px 14px 6px; border-radius:8px; }}
.lin.town .lbox b {{ font-family:Inter,sans-serif; font-weight:800; font-size:30px; color:#151018; text-transform:none; letter-spacing:0; }}
.lin.town .lstem {{ height:24px; background:#fff; }} .lin.town .ldot {{ width:14px; height:14px; background:#151018; border:3px solid #fff; }}
.lin.side, .lin.sidel {{ bottom:auto; top:0; flex-direction:row; transform:translate(-10px,-50%); animation-name:lps; transform-origin:0 50%; }}
.lin.sidel {{ left:auto; right:0; flex-direction:row-reverse; transform:translate(10px,-50%); transform-origin:100% 50%; animation-name:lpl; }}
@keyframes lps {{ from {{ opacity:0; transform:translate(-10px,-50%) scale(.3); }} }}
@keyframes lpl {{ from {{ opacity:0; transform:translate(10px,-50%) scale(.3); }} }}
.lin.side .lbox, .lin.sidel .lbox {{ flex-direction:row; align-items:baseline; gap:12px; padding:4px 16px 6px; border-width:3px; border-radius:10px; }}
.lin.side .lbox b, .lin.sidel .lbox b {{ font-size:36px; }} .lin.side .lmy, .lin.sidel .lmy {{ font-size:26px; line-height:1.3; }}
.lin.side .lstem, .lin.sidel .lstem {{ width:34px; height:4px; order:-1; }} .lin.side .ldot, .lin.sidel .ldot {{ margin:0; order:-2; }}
.lin.big .lbox {{ padding:12px 34px 14px; border-width:4px; }} .lin.big .lbox b {{ font-size:74px; }} .lin.big .lmy {{ font-size:44px; }}
.ttitle {{ position:absolute; z-index:60; {'left:0;right:0;top:230px;align-items:center;text-align:center' if v else 'left:70px;top:84px;align-items:flex-start'};
  display:flex; flex-direction:column; }}
.thead {{ font-family:Anton,Inter,sans-serif; font-size:{s.get('size', 100 if v else 84)}px; line-height:1; color:#fff; text-transform:uppercase;
  max-width:{980 if v else 1200}px; text-shadow:0 8px 34px rgba(0,0,0,.8); }}
.thead b {{ font-weight:400; color:{C['gold']}; }}
.go.ttitle > * {{ animation: tin .6s cubic-bezier(.2,.9,.2,1) both; }} .go.ttitle > *:nth-child(2) {{ animation-delay:.1s; }}
.tvig {{ position:absolute; inset:0; pointer-events:none; z-index:40;
  background:radial-gradient(ellipse at 50% 55%, transparent 55%, rgba(5,4,8,.6) 100%), linear-gradient(180deg, rgba(5,4,8,.55) 0%, rgba(5,4,8,0) 22%); }}
</style>"""
    js = f"""<script>
(function(){{
const CAM={json.dumps(cams)}, CT={json.dumps(ct)}, T0={t0:.3f}, W={W}, H={H};
const world=document.querySelector('.tworld'), labs=[...document.querySelectorAll('.tlab')];
const ease=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
function cam(T){{
  if(T<=CT[0]) return CAM[0]; const n=CAM.length-1; if(T>=CT[n]) return CAM[n];
  let i=0; while(i<n-1 && T>CT[i+1]) i++;
  const u=ease((T-CT[i])/Math.max(.001,CT[i+1]-CT[i])), a=CAM[i], b=CAM[i+1];
  // zoom interpolates in log space so a fly-in feels even
  return [a[0]+(b[0]-a[0])*u, a[1]+(b[1]-a[1])*u, Math.exp(Math.log(a[2])+(Math.log(b[2])-Math.log(a[2]))*u), a[3]+(b[3]-a[3])*u, a[4]+(b[4]-a[4])*u];
}}
window.__frame=function(t){{
  const [x,y,z,tilt,rot]=cam(T0+t);
  world.style.transform=`rotateX(${{tilt}}deg) rotateZ(${{rot}}deg) scale(${{z}}) translate(${{-x}}px,${{-y}}px)`;
  for(const l of labs){{ const k=+l.dataset.k;
    l.style.transform=`translate(${{l.dataset.x}}px,${{l.dataset.y}}px) rotateZ(${{-rot}}deg) rotateX(${{-tilt}}deg) scale(${{k/z}})`; }}
}};
window.__frame(0);
}})();
</script>"""
    mdir = Path(s["map"]).resolve()
    ctx = ""
    if meta.get("context"):  # wide, coarser relief under the detailed one: no edge in view however the camera tilts
        c = meta["context"]
        f = 2 ** (meta["zoom"] - c["zoom"])
        ctx = (f"<img class='tctx' src='file://{mdir}/context.jpg' style='left:{c['origin'][0] * f - meta['origin'][0]}px;"
               f"top:{c['origin'][1] * f - meta['origin'][1]}px;width:{c['size'][0] * f}px;height:{c['size'][1] * f}px'>")
    if s.get("tilt_safe_out"):
        # episode 16 (opt-in): labels stand in a flat layer over the map, placed every frame on the projected screen
        # position of an invisible anchor in the tilted world. Labels inside the 3D world sink into the map when the
        # camera tilts at high zoom.
        anc = "".join(f"<i class='tanc' style='position:absolute;left:{ax:.1f}px;top:{ay:.1f}px;width:1px;height:1px'></i>"
                      for ax, ay in (_mpx(meta, L_["lon"], L_["lat"]) for L_ in s.get("labels", [])))
        js = js.replace("labs=[...document.querySelectorAll('.tlab')];",
                        "labs=[...document.querySelectorAll('.tlab')], ancs=[...document.querySelectorAll('.tanc')];")
        js = js.replace("for(const l of labs){", "labs.forEach((l,i)=>{const a=ancs[i].getBoundingClientRect(); "
                        "l.style.transform=`translate(${a.left}px,${a.top}px) scale(${+l.dataset.k*(s.get_k_mul)})`;}); if(0) for(const l of labs){")
        js = js.replace("(s.get_k_mul)", str(s.get("label_scale", 1.0)))
        return (css + "<style>.tflat {{ position:absolute; inset:0; z-index:35; pointer-events:none; }} .tflat .tlab {{ transform-style:flat; }}</style>"
                .replace("{{", "{").replace("}}", "}")
                + f"<div class='tcam'><div class='tworld'>{ctx}<img class='tmain' src='file://{mdir}/relief.jpg'>{''.join(svg)}{anc}</div></div>"
                + f"<div class='tflat'>{''.join(labs)}</div>" + "<div class='tfog'></div><div class='tvig'></div>" + title + js)
    return (css + f"<div class='tcam'><div class='tworld'>{ctx}<img class='tmain' src='file://{mdir}/relief.jpg'>{''.join(svg)}{''.join(labs)}</div></div>"
            + "<div class='tfog'></div><div class='tvig'></div>" + title + js)


def _terrain_extras(s, meta, t0):
    """Episode 16 (G2), in relief pixels: countries {name: colour} from neighbours.geojson; rivers [{name, at, color}] from
    pipeline/data/rivers.geojson, drawn on at "at"; routes [{coords, color, dash, at, arrow}]; areas [{center, r_km,
    color, at}] (dashed halos, "approximate"); outline {coords, at, color} (a loose dashed shape, e.g. the Golden
    Triangle's unfixed border)."""
    C = S.COLORS
    P = lambda lon, lat: _mpx(meta, lon, lat)

    def poly_d(geom):
        polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        return "".join("M" + "L".join("%.1f,%.1f" % P(*c) for c in ring) + "Z" for poly in polys for ring in poly)

    def line_d(coords):
        return "M" + "L".join("%.1f,%.1f" % P(*c) for c in coords)

    def drawn(at, dur=1.4):
        return f"stroke-dasharray:1;animation:td {dur}s cubic-bezier(.5,0,.2,1) {float(at) - t0:.2f}s both"

    out = ["<style>@keyframes tapp { from { opacity:0; } }</style>"]
    if s.get("countries"):
        nb = {f["properties"]["name"]: f["geometry"] for f in json.load(open(HERE / "data" / "neighbours.geojson"))["features"]}
        for name, col in s["countries"].items():
            col = C.get(col, col)
            at = float(s.get("countries_at", 0)) - t0
            out.append(f"<path d='{poly_d(nb[name])}' fill='{col}' fill-opacity='{s.get('country_opacity', .30)}' stroke='{col}' stroke-width='5' "
                       f"stroke-opacity='.8' stroke-linejoin='round' style='animation:tapp .8s ease-out {at:.2f}s both'/>")
    if s.get("rivers"):
        rv = {f["properties"]["name"]: f["geometry"]["coordinates"] for f in json.load(open(HERE / "data" / "rivers.geojson"))["features"]}
        for r in s["rivers"]:
            col = C.get(r.get("color", "river"), r.get("color", "#8FD8FF"))
            for k, ln in enumerate(rv.get(r["name"], [])):
                out.append(f"<path d='{line_d(ln)}' pathLength='1' fill='none' stroke='{col}' stroke-width='{r.get('width', 8)}' stroke-linecap='round' "
                           f"stroke-linejoin='round' style='filter:drop-shadow(0 0 6px {col});{drawn(r.get('at', 0), 2.2)}'/>")
    for a in s.get("areas") or []:
        x, y = P(*a["center"])
        rr = a.get("r_km", 40) * 256 * 2 ** meta["zoom"] / (40075 * math.cos(math.radians(a["center"][1])))
        col = C.get(a.get("color", "gold"), a.get("color", C["gold"]))
        out.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{rr:.0f}' fill='{col}' fill-opacity='.22' stroke='{col}' stroke-width='6' stroke-dasharray='18 12' "
                   f"style='animation:tapp .8s ease-out {float(a.get('at', 0)) - t0:.2f}s both'/>")
    for r in s.get("routes") or []:
        col = C.get(r.get("color", "gold"), r.get("color", C["gold"]))
        d = line_d(r["coords"])
        dash = " stroke-dasharray='22 16'" if r.get("dash") else ""
        mid = r.get("mask_id") or id(r) % 99991   # ep18 (opt-in): a fixed id keeps the HTML, and so the cached segment, stable
        out.append(f"<mask id='trm{mid}' maskUnits='userSpaceOnUse'><path d='{d}' pathLength='1' fill='none' stroke='#fff' stroke-width='40' "
                   f"style='{drawn(r.get('at', 0), r.get('dur', 1.6))}'/></mask>"
                   f"<path d='{d}' fill='none' stroke='{col}' stroke-width='{r.get('width', 9)}' stroke-linecap='round' stroke-linejoin='round'{dash} "
                   f"mask='url(#trm{mid})'/>")
    if s.get("outline"):
        o = s["outline"]
        col = C.get(o.get("color", "gold"), o.get("color", C["gold"]))
        out.append(f"<path d='{line_d(o['coords'])}Z' fill='{col}' fill-opacity='.10' stroke='{col}' stroke-width='{o.get('width', 7)}' "
                   f"stroke-dasharray='20 14' stroke-linejoin='round' style='animation:tapp 1s ease-out {float(o.get('at', 0)) - t0:.2f}s both'/>")
    return "".join(out)


# ---------------------------------------------------------------- 135 dots -> eight national races
GROUPS = [("Kachin", "ကချင်", 12), ("Kayah", "ကယား", 9), ("Kayin", "ကရင်", 11), ("Chin", "ချင်း", 53),
          ("Bamar", "ဗမာ", 9), ("Mon", "မွန်", 1), ("Rakhine", "ရခိုင်", 7), ("Shan", "ရှမ်း", 33)]


def scene_dots(s, v, state):
    """135 dots fill the frame while a counter runs to 135, then fly into eight coloured groups (at s["split_at"] s).
    s["focus"]: optional group name to highlight at s["focus_at"]."""
    C = S.COLORS
    t0, sd = _t()
    W, H = (1080, 1920) if v else (1920, 1080)
    split = s.get("split_at", 3.2)
    if split < 0:   # counted from the end of the scene (its last narration line)
        split = max(2.6, sd + split)
    # phase 1: a centred grid
    cols = 15 if not v else 9
    r = 26 if not v else 28
    gap = 56 if not v else 66
    rows = math.ceil(135 / cols)
    gx0 = W / 2 - (cols - 1) * gap / 2
    gy0 = (H / 2 + 40) - (rows - 1) * gap / 2 if not v else 500
    # phase 2: eight clusters in two rows (long) or four rows of two (vertical)
    if v:
        slots = [(270 + (i % 2) * 540, 640 + (i // 2) * 300) for i in range(8)]
    else:
        slots = [(240 + (i % 4) * 480, 360 + (i // 4) * 360) for i in range(8)]
    dots, labels = [], []
    k = 0
    for gi, (name, my, n) in enumerate(GROUPS):
        col = PALETTE[name]
        cx, cy = slots[gi]
        cc = max(1, math.ceil(math.sqrt(n * 1.6)))
        sp = 22 if not v else 26
        crow = math.ceil(n / cc)
        for j in range(n):
            ax, ay = gx0 + (k % cols) * gap, gy0 + (k // cols) * gap
            bx, by = cx + (j % cc - (cc - 1) / 2) * sp, cy - 40 + (j // cc - (crow - 1) / 2) * sp
            d_in = .2 + k * .014
            dots.append(f"<i style='left:{ax:.0f}px;top:{ay:.0f}px;--dx:{bx - ax:.0f}px;--dy:{by - ay:.0f}px;--c:{col};"
                        f"--din:{d_in - t0:.3f}s;--dsp:{split + gi * .06 + j * .004 - t0:.3f}s'></i>")
            k += 1
        hl = " hl" if s.get("focus") == name else ""
        labels.append(f"<div class='glab2{hl}' style='left:{cx}px;top:{cy - 40 + (crow - 1) * sp / 2 + 34:.0f}px;--c:{col};--dl:{split + .5 + gi * .08 - t0:.2f}s'>"
                      f"<b>{e(name)}</b><span>{e(my)}</span><em>{n}</em></div>")
    css = f"""<style>
.dots i {{ position:absolute; width:{r}px; height:{r}px; margin:-{r / 2}px 0 0 -{r / 2}px; border-radius:50%; background:#f3ece0;
  box-shadow:0 0 14px rgba(255,255,255,.25); animation: din .35s cubic-bezier(.2,.9,.3,1.5) var(--din) both, dsp 1.1s cubic-bezier(.6,0,.2,1) var(--dsp) both; }}
@keyframes din {{ from {{ transform:scale(0); }} }}
@keyframes dsp {{ from {{ transform:none; background:#f3ece0; }} to {{ transform:translate(var(--dx),var(--dy)) scale(.62); background:var(--c); box-shadow:0 0 12px var(--c); }} }}
.dcount {{ position:absolute; {'left:0;right:0;top:250px;text-align:center' if v else 'left:0;right:0;top:40px;text-align:center'}; font-family:Anton,Inter,sans-serif;
  font-size:{200 if v else 150}px; line-height:1; color:{C['gold']}; text-shadow:0 10px 40px rgba(0,0,0,.6);
  animation: dfade .6s ease-in calc({split - t0:.3f}s - .2s) both; }}
.dcount span {{ counter-reset:n var(--n); animation: dcnt 2.2s cubic-bezier(.3,.6,.3,1) {.2 - t0:.3f}s both; }}
.dcount span::after {{ content:counter(n); }}
@property --n {{ syntax:'<integer>'; initial-value:0; inherits:false; }}
@keyframes dcnt {{ from {{ --n:0; }} to {{ --n:135; }} }}
@keyframes dfade {{ to {{ opacity:0; transform:translateY(-40px); }} }}
.glab2 {{ position:absolute; transform:translate(-50%,0); text-align:center; display:flex; flex-direction:column; align-items:center;
  animation: gl .5s cubic-bezier(.2,.9,.3,1.3) var(--dl) both; }}
.glab2 b {{ font-family:Anton,Inter,sans-serif; font-weight:400; font-size:{46 if v else 40}px; line-height:1; color:#fff; letter-spacing:.04em; text-transform:uppercase; }}
.glab2 span {{ font-family:MMS,MM,serif; font-weight:700; font-size:{30 if v else 26}px; line-height:1.5; color:var(--c); }}
.glab2 em {{ position:absolute; top:-6px; {'right:-70px' if v else 'right:-62px'}; font-style:normal; font-family:Anton,Inter,sans-serif; font-size:{40 if v else 34}px;
  background:var(--c); color:#120e15; border-radius:30px; padding:0 14px; }}
.glab2.hl b {{ color:var(--c); }}
@keyframes gl {{ from {{ opacity:0; transform:translate(-50%,24px); }} }}
.dhead {{ position:absolute; {'left:0;right:0;top:250px;text-align:center' if v else 'left:0;right:0;top:56px;text-align:center'};
  font-family:Anton,Inter,sans-serif; font-size:{96 if v else 72}px; color:#fff; text-transform:uppercase; text-shadow:0 6px 30px rgba(0,0,0,.7);
  animation: gl2 .6s cubic-bezier(.2,.9,.2,1) {split + .3 - t0:.2f}s both; }}
.dhead b {{ font-weight:400; color:{C['gold']}; }}
@keyframes gl2 {{ from {{ opacity:0; transform:translateY(-30px); }} }}
</style>"""
    head = s.get("after_title", "8 *national races*")
    headh = "".join(f"<b>{e(w)}</b>" if k2 % 2 else e(w) for k2, w in enumerate(head.split("*")))
    return (css + f"<div class='dcount'><span></span></div><div class='dhead'>{headh}</div>"
            f"<div class='dots'>{''.join(dots)}</div>{''.join(labels)}")


# ---------------------------------------------------------------- citizenship cards
def scene_cards(s, v, state):
    """Three ID cards (pink / blue / green) dealt onto the screen one after another; s["focus"] index glows.
    s["cards"]: [{title, my, note}] (defaults: the three tiers of the 1982 law); s["at"]: when each card lands."""
    C = S.COLORS
    t0, sd = _t()
    cards = s.get("cards") or [
        {"title": "Citizen", "my": "နိုင်ငံသား", "note": "135 national races · settled before 1823", "col": "#f2b7cf"},
        {"title": "Associate citizen", "my": "ဧည့်နိုင်ငံသား", "note": "applied under the 1948 law", "col": "#a9c9f0"},
        {"title": "Naturalised citizen", "my": "နိုင်ငံသားပြုခွင့်ရသူ", "note": "here before 1948, applied later", "col": "#a8e2c4"}]
    at = s.get("at") or [.3 + i * .9 for i in range(len(cards))]
    out = []
    for i, c in enumerate(cards):
        if v:
            pos = f"left:50%;top:{404 + i * 262}px;margin-left:-410px"
        else:
            pos = f"left:{150 + i * 560}px;top:300px"
        rot = (-4, 2, 5)[i % 3]
        foc = " foc" if s.get("focus") == i else (" dim" if s.get("focus") is not None else "")
        out.append(f"<div class='idc{foc}' style='{pos};--bg:{c['col']};--r:{rot}deg;--at:{at[i] - t0:.2f}s'>"
                   f"<div class='idtop'><span>MYANMAR</span></div><span class='ph'></span>"
                   f"<div class='idt'>{e(c['title'])}</div><div class='idmy'>{e(c['my'])}</div>"
                   f"<div class='idn'>{e(c.get('note', ''))}</div><div class='idlines'><i></i><i></i><i></i></div></div>")
    css = f"""<style>
.idc {{ position:absolute; width:{820 if v else 500}px; height:{250 if v else 380}px; border-radius:22px; background:var(--bg); color:#1b1420;
  padding:{'16px 28px' if v else '22px 30px'}; box-shadow:0 30px 80px rgba(0,0,0,.55); transform:rotate(var(--r)); font-family:Inter,MM,sans-serif;
  animation: deal .7s cubic-bezier(.2,.9,.25,1.15) var(--at) both; overflow:hidden; }}
.idc::after {{ content:''; position:absolute; inset:0; background:linear-gradient(115deg, transparent 30%, rgba(255,255,255,.55) 45%, transparent 60%);
  transform:translateX(-120%); animation: shine 1.2s ease-out calc(var(--at) + .6s) both; }}
@keyframes shine {{ to {{ transform:translateX(120%); }} }}
@keyframes deal {{ from {{ opacity:0; transform:translate(0,-900px) rotate(-30deg); }} }}
.idtop {{ display:flex; justify-content:space-between; align-items:flex-start; font-weight:800; letter-spacing:.3em; font-size:20px; opacity:.7; }}
.ph {{ position:absolute; right:28px; top:24px; width:{90 if v else 96}px; height:{110 if v else 116}px; border-radius:10px; background:rgba(27,20,32,.18); display:block; }}
.idt {{ font-family:Anton,Inter,sans-serif; font-size:{58 if v else 50}px; line-height:1.02; text-transform:uppercase; margin-top:{8 if v else 14}px; max-width:72%; }}
.idmy {{ font-family:MMS,MM,serif; font-weight:900; font-size:{36 if v else 34}px; line-height:{1.75 if v else 1.9}; margin-top:{12 if v else 14}px; }}
.idn {{ font-size:{26 if v else 24}px; font-weight:700; opacity:.85; margin-top:2px; }}
.idlines {{ position:absolute; left:30px; right:30px; bottom:20px; display:flex; gap:10px; }}
.idlines i {{ flex:1; height:8px; border-radius:4px; background:rgba(27,20,32,.16); }}
.idc.foc {{ box-shadow:0 0 0 8px {C['gold']}, 0 30px 90px rgba(0,0,0,.6); z-index:3; scale:1.08; }}
.idc.dim {{ filter:brightness(.45) saturate(.5); }}
.chead {{ position:absolute; {'left:0;right:0;top:250px;text-align:center' if v else 'left:0;right:0;top:110px;text-align:center'};
  font-family:Anton,Inter,sans-serif; font-size:{92 if v else 74}px; color:#fff; text-transform:uppercase; text-shadow:0 6px 30px rgba(0,0,0,.7);
  animation: gl2 .6s cubic-bezier(.2,.9,.2,1) {-t0:.2f}s both; }}
.chead b {{ font-weight:400; color:{C['gold']}; }}
@keyframes gl2 {{ from {{ opacity:0; transform:translateY(-30px); }} }}
</style>"""
    head = s.get("title", "Three kinds of *citizen*")
    headh = "".join(f"<b>{e(w)}</b>" if k % 2 else e(w) for k, w in enumerate(head.split("*")))
    js = ""
    if s.get("focus_seq"):   # [[t, index or null], ...]: the card in focus over time (scene seconds)
        js = (f"<script>(function(){{const Q={json.dumps(s['focus_seq'])}, T0={t0:.3f}, cs=[...document.querySelectorAll('.idc')];"
              "const f=t=>{let k=null; for(const [a,i] of Q) if(t+T0>=a) k=i;"
              " cs.forEach((c,j)=>{c.classList.toggle('foc',k===j); c.classList.toggle('dim',k!==null&&k!==j);});};"
              "const p=window.__frame; window.__frame=t=>{if(p)p(t); f(t);}; f(0);})();</script>")
    drift = f"<style>.cdrift {{ position:absolute; inset:0; animation: cdr {sd:.2f}s linear {-t0:.2f}s both; }} @keyframes cdr {{ from {{ transform:scale(1); }} to {{ transform:scale({1.03 if v else 1.07}); }} }}</style>"
    deck = "".join(out)
    if v and s.get("compact"):   # a smaller, overlapped deck in the right-middle (room for subtitles and a presenter)
        out = [o.replace(f"top:{404 + i * 262}px", f"top:{i * 110}px") for i, o in enumerate(out)]
        deck = ("<div style='position:absolute;left:0;top:0;width:1080px;height:600px;transform:translate(330px,800px) scale(.65);"
                "transform-origin:0 0'>" + "".join(out) + "</div>")
    return css + drift + f"<div class='chead'>{headh}</div><div class='cdrift'>" + deck + "</div>" + js


# ---------------------------------------------------------------- versus: one comparison, two cards side by side
def scene_versus(s, v, state):
    """One row of a comparison. s["topic"] (Latin heading), s["topic_my"] (Burmese heading), s["num"], s["of"] (progress),
    s["left"] / s["right"]: {head, my, text, mark: "yes" | "no" | "warn"}, s["at"]: [left card, right card] (scene seconds),
    s["photo"] (blurred, darkened background) and s["credit"]."""
    if s.get("vs") is False:   # episode 16 (G6): two equal cards, no VS badge, no tick or cross
        return _versus_plain(s, v)
    C = S.COLORS
    t0, sd = _t()
    at = s.get("at") or [1.2, 3.5]
    marks = {"yes": ("&#10003;", C["green"]), "no": ("&#10005;", C["red"]), "warn": ("!", C["gold"])}
    cards = []
    for j, side in enumerate(("left", "right")):
        c = s[side]
        sym, col = marks[c.get("mark", "yes")]
        hcol = "#f2b7cf" if j == 0 else "#9aa3ad"
        cards.append(f"<div class='vc vc{j}' style='--at:{at[j] - t0:.2f}s;--hc:{hcol};--mc:{col}'>"
                     f"<div class='vh'><b>{e(c['head'])}</b><i>{e(c.get('my', ''))}</i></div>"
                     f"<div class='vm'>{sym}</div><div class='vt'{f" style='font-size:{c['text_size']}px'" if c.get('text_size') else ''}>{e(c['text'])}</div></div>")
    pips = "".join(f"<i class='{'on' if k + 1 == s.get('num') else ('done' if k + 1 < (s.get('num') or 0) else '')}'></i>"
                   for k in range(s.get("of", 0)))
    prog = (f"<div class='vprog'>{pips}<span>{s['num']} / {s['of']}</span></div>" if s.get("num") else "")
    topic = "".join(f"<b>{e(w)}</b>" if k % 2 else e(w) for k, w in enumerate(s.get("topic", "").split("*")))
    my = f"<div class='vtmy'>{e(s['topic_my'])}</div>" if s.get("topic_my") else ""
    bg = (f"<div class='vbg' style=\"background-image:url('file://{s['photo']}')\"></div>" if s.get("photo") else "")
    cred = f"<div class='rcred vcred'>{e(s['credit'])}</div>" if s.get("credit") else ""
    css = f"""<style>
.vbg {{ position:absolute; inset:-4%; background-size:cover; background-position:center; filter:blur(10px) brightness(.38) saturate(1.1);
  animation: vkb {sd:.2f}s linear {-t0:.2f}s both; }}
@keyframes vkb {{ from {{ transform:scale(1.04); }} to {{ transform:scale(1.16) translateY(-1.5%); }} }}
.vshade {{ position:absolute; inset:0; background:radial-gradient(ellipse at 50% 40%, rgba(15,12,18,.25), rgba(15,12,18,.85) 80%); }}
.vprog {{ position:absolute; left:0; right:0; top:{262 if v else 60}px; display:flex; justify-content:center; align-items:center; gap:14px; }}
.vprog i {{ width:46px; height:10px; border-radius:5px; background:rgba(255,255,255,.22); }}
.vprog i.done {{ background:rgba(244,179,36,.55); }}
.vprog i.on {{ background:{C['gold']}; box-shadow:0 0 18px {C['gold']}; animation: vpip .6s ease-out {-t0:.2f}s both; }}
@keyframes vpip {{ from {{ transform:scaleX(.2); }} }}
.vprog span {{ font-family:Anton,Inter,sans-serif; font-size:30px; color:{C['gold']}; letter-spacing:.1em; margin-left:10px; }}
.vtop {{ position:absolute; left:40px; right:40px; top:{300 if v else 100}px; text-align:center; animation: tin .6s cubic-bezier(.2,.9,.2,1) {-t0:.2f}s both; }}
.vtl {{ font-family:Anton,Inter,sans-serif; font-size:{s.get('size', 96 if v else 84)}px; line-height:1.02; color:#fff; text-transform:uppercase;
  text-shadow:0 8px 34px rgba(0,0,0,.75); }}
.vtl b {{ font-weight:400; color:{C['gold']}; }}
.vtmy {{ font-family:MMS,MM,serif; font-weight:900; font-size:{48 if v else 44}px; line-height:1.7; color:{C['muted']}; margin-top:4px; }}
.vc {{ position:absolute; top:{560 if v else 330}px; width:{490 if v else 760}px; height:{540 if v else 560}px; border-radius:26px;
  background:rgba(27,21,32,.92); box-shadow:0 30px 80px rgba(0,0,0,.6); overflow:hidden; display:flex; flex-direction:column; align-items:center;
  animation: vin .6s cubic-bezier(.2,.9,.3,1.2) var(--at) both; border:2px solid rgba(255,255,255,.08); }}
.vc0 {{ left:{28 if v else 150}px; }} .vc1 {{ right:{28 if v else 150}px; }}
@keyframes vin {{ from {{ opacity:0; transform:translateY(120px) scale(.85); }} }}
.vh {{ align-self:stretch; background:var(--hc); color:#1b1420; padding:14px 18px 10px; text-align:center; }}
.vh b {{ display:block; font-family:Anton,Inter,sans-serif; font-weight:400; font-size:{40 if v else 40}px; letter-spacing:.04em; text-transform:uppercase; line-height:1.1; }}
.vh i {{ display:block; font-style:normal; font-family:MMS,MM,serif; font-weight:900; font-size:{30 if v else 30}px; line-height:1.7; }}
.vm {{ width:120px; height:120px; border-radius:50%; margin:26px 0 18px; display:flex; align-items:center; justify-content:center;
  background:var(--mc); color:#fff; font-family:Inter,sans-serif; font-weight:900; font-size:74px; line-height:1;
  box-shadow:0 0 0 10px rgba(255,255,255,.06), 0 0 50px var(--mc); animation: vmk .5s cubic-bezier(.2,.9,.3,1.6) calc(var(--at) + .35s) both; }}
@keyframes vmk {{ from {{ transform:scale(0) rotate(-40deg); }} }}
.vt {{ font-family:Inter,sans-serif; font-weight:800; font-size:{s.get('text_size', 46 if v else 40)}px; line-height:1.18; color:#fbf6ee; text-align:center;
  padding:0 28px; animation: tin .6s cubic-bezier(.2,.9,.2,1) calc(var(--at) + .25s) both; }}
.vvs {{ position:absolute; left:50%; top:{790 if v else 560}px; width:96px; height:96px; margin-left:-48px; border-radius:50%; z-index:5;
  background:{C['gold']}; color:#1b1420; font-family:Anton,Inter,sans-serif; font-size:44px; display:flex; align-items:center; justify-content:center;
  box-shadow:0 0 0 8px rgba(15,12,18,.9), 0 10px 40px rgba(0,0,0,.6); animation: vmk .5s cubic-bezier(.2,.9,.3,1.6) {at[1] - t0 - .15:.2f}s both; }}
.vcred {{ z-index:7; }}
@keyframes tin {{ from {{ opacity:0; transform:translateY(40px); clip-path:inset(0 0 100% 0); }} to {{ clip-path:inset(0 0 -20% 0); }} }}
</style>"""
    return (css + bg + "<div class='vshade'></div>" + prog + f"<div class='vtop'><div class='vtl'>{topic}</div>{my}</div>"
            + "".join(cards) + "<div class='vvs'>VS</div>" + cred)


def _versus_plain(s, v):
    """Two cards of the same size and style side by side (stacked in 9:16): for two views (fair, no winner), or two
    charge sheets. s["left"] / s["right"]: {head, sub, text, quote (bool), foot, strike: {text, at}}; s["at"]: [left, right]
    entry times; s["head_colors"]; s["topic"] (title); s["badge"]: {text, at} lands on both cards; s["dim_at"] dims both;
    s["question"]: {text, at} across the middle."""
    C = S.COLORS
    t0, sd = _t()
    at = s.get("at") or [0.4, 1.0]
    hc = s.get("head_colors") or [C.get("slate", "#8E9AAF")] * 2
    ch = s.get("card_h", 600 if v else 430)
    cards = []
    for j, side in enumerate(("left", "right")):
        c = s[side]
        txt = e(c.get("text", ""))
        txt = "".join(f"<b>{w}</b>" if k % 2 else w for k, w in enumerate(txt.split("*")))
        if c.get("quote"):
            txt = f"<span class='vq'>“</span>{txt}<span class='vq'>”</span>"
        sub = f"<div class='vsb'>{e(c['sub'])}</div>" if c.get("sub") else ""
        stk = ""
        if c.get("strike"):
            sa = float(c["strike"].get("at", at[j] + 1)) - t0
            stk = (f"<div class='vsk' style='--sa:{sa:.3f}s'><span>{e(c['strike']['text'])}<i></i></span></div>")
        foot = f"<div class='vft'>{e(c['foot'])}</div>" if c.get("foot") else ""
        badge = ""
        if s.get("badge"):
            ba = float(s["badge"].get("at", 2)) - t0
            badge = f"<div class='vbd' style='--ba:{ba:.3f}s'>{e(s['badge']['text'])}</div>"
        cards.append(f"<div class='vp vp{j}' style='--at:{float(at[j]) - t0:.3f}s;--hc:{S.COLORS.get(hc[j], hc[j])}'>"
                     f"<div class='vph'>{e(c['head'])}</div>{sub}<div class='vpt'{f" style='font-size:{c['text_size']}px'" if c.get('text_size') else ''}>{txt}</div>"
                     f"{stk}{foot}{badge}</div>")
    topic = "".join(f"<b>{e(w)}</b>" if k % 2 else e(w) for k, w in enumerate(s.get("topic", "").split("*")))
    q = ""
    if s.get("question"):
        qa = float(s["question"].get("at", 2)) - t0
        qt = "".join(f"<b>{e(w)}</b>" if k % 2 else e(w) for k, w in enumerate(s["question"]["text"].split("*")))
        halo = (";background:radial-gradient(ellipse 60% 50% at 50% 50%, rgba(0,0,0,.82) 55%, rgba(0,0,0,0) 100%);padding:40px 0"
                if s["question"].get("halo") else "")   # opt-in (episode 17): a dark halo so the dimmed cards never read through
        q = f"<div class='vqq' style='--qa:{qa:.3f}s{halo}'>{qt}</div>"
    dim = f".vp {{ animation: vin .6s cubic-bezier(.2,.9,.3,1.2) var(--at) both, vdim .6s ease {float(s['dim_at']) - t0:.3f}s forwards; }}" if s.get("dim_at") is not None else ""
    top = s.get("card_top", 560 if v else 250)
    css = f"""<style>
.vtop2 {{ position:absolute; left:{60 if v else 110}px; right:{60 if v else 200}px; top:{300 if v else 104}px; {'text-align:center;' if v else ''}
  font-family:Lilita,Fredoka,MM,sans-serif; font-size:{s.get('size', 84 if v else 66)}px; line-height:1.02; color:#fff; text-shadow:0 8px 34px rgba(0,0,0,.75);
  animation: tin2 .6s cubic-bezier(.2,.9,.2,1) {-t0:.2f}s both; }}
.vtop2 b {{ font-weight:400; color:{C['gold']}; }}
@keyframes tin2 {{ from {{ opacity:0; transform:translateY(30px); }} }}
.vp {{ position:absolute; {'left:50px;right:50px' if v else 'width:790px'}; top:{top}px; height:{ch}px; border-radius:24px; background:rgba({S.SHADE},.92);
  border:2px solid rgba(255,255,255,.12); box-shadow:0 30px 80px rgba(0,0,0,.55); overflow:hidden; display:flex; flex-direction:column;
  animation: vin .6s cubic-bezier(.2,.9,.3,1.2) var(--at) both; }}
{'.vp0 { top:' + str(top - 0) + 'px; height:' + str(ch // 2 - 14) + 'px; } .vp1 { top:' + str(top + ch // 2 + 14) + 'px; height:' + str(ch // 2 - 14) + 'px; }' if v else '.vp0 { left:110px; } .vp1 { left:1010px; }'}
@keyframes vin {{ from {{ opacity:0; transform:translateY(80px) scale(.92); }} }}
@keyframes vdim {{ to {{ opacity:.4; }} }}
{dim}
.vph {{ background:var(--hc); color:#0e1218; font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:{34 if v else 32}px; padding:12px 26px 12px; line-height:1.15; }}
.vsb {{ font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:{32 if v else 30}px; color:{C['gold']}; padding:16px 28px 0; line-height:1.2; }}
.vpt {{ font-family:Fredoka,Inter,MM,sans-serif; font-weight:700; font-size:{s.get('text_size', 40 if v else 38)}px; line-height:1.22; color:#fbf6ee; padding:16px 28px 0; }}
.vpt b {{ color:{C['gold']}; font-weight:700; }}
.vq {{ font-family:Lilita,sans-serif; color:{C['gold']}; font-size:1.2em; }}
.vft {{ margin-top:auto; padding:0 28px 18px; font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:{26 if v else 24}px; color:{C['muted']}; line-height:1.2; }}
.vsk {{ padding:18px 28px 0; font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:{44 if v else 42}px; color:#fbf6ee; }}
.vsk span {{ position:relative; display:inline-block; }}
.vsk i {{ position:absolute; left:-3%; right:-3%; top:50%; height:7px; margin-top:-3px; border-radius:4px; background:{C.get('red', '#E5484D')};
  transform:rotate(-3deg); transform-origin:left; animation: vstk .45s cubic-bezier(.5,0,.3,1) var(--sa) both; box-shadow:0 2px 8px rgba(0,0,0,.6); }}
@keyframes vstk {{ from {{ transform:rotate(-3deg) scaleX(0); }} }}
.vbd {{ position:absolute; right:22px; bottom:20px; font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:{30 if v else 28}px; color:#0e1218;
  background:{C.get('slate', '#8E9AAF')}; border:3px solid #fff; border-radius:12px; padding:8px 18px; transform:rotate(-4deg); white-space:nowrap;
  box-shadow:0 10px 30px rgba(0,0,0,.5); animation: vbd .5s cubic-bezier(.2,.9,.3,1.6) var(--ba) both; }}
@keyframes vbd {{ from {{ opacity:0; transform:rotate(-12deg) scale(2.2); }} }}
.vqq {{ position:absolute; left:0; right:0; top:{900 if v else 380}px; text-align:center; z-index:10; font-family:Lilita,Fredoka,sans-serif;
  font-size:{120 if v else 130}px; color:#fff; text-shadow:0 10px 40px rgba(0,0,0,.9), 0 3px 0 rgba(0,0,0,.5);
  animation: vqq .6s cubic-bezier(.2,.9,.3,1.3) var(--qa) both; }}
.vqq b {{ font-weight:400; color:{C['gold']}; }}
@keyframes vqq {{ from {{ opacity:0; transform:scale(.6); }} }}
</style>"""
    return css + f"<div class='vtop2'>{topic}</div>" + "".join(cards) + q


for _n, _f in list(globals().items()):
    if _n.startswith("scene_"):
        setattr(S, _n, _f)


def scene_names(s, v, state):
    """A wall of names. Names light up one after another (s["times"]: seconds from scene start, else spread evenly over
    s["span"] or the scene); s["dups"]: groups of indexes drawn in red and linked (duplicates); s["title"]."""
    C = S.COLORS
    t0, sd = _t()
    names = s["names"]
    n = len(names)
    times = s.get("times") or [s.get("start", .4) + i * (s.get("span", sd - 1.2) / max(1, n)) for i in range(n)]
    cols = s.get("cols") or (3 if v else (6 if n > 30 else 4 if n > 8 else 3))
    fs = s.get("fs") or (26 if v else (30 if n > 30 else 40))
    dupcls = {}
    for gi, grp in enumerate(s.get("dups", [])):
        for i in grp:
            dupcls[i] = gi
    cells = []
    for i, nm in enumerate(names):
        d = f" dup d{dupcls[i]}" if i in dupcls else ""
        cells.append(f"<div class='nm{d}' style='--at:{times[i] - t0:.2f}s'><em>{s.get('first', 1) + i}</em>{e(nm)}</div>")
    head = s.get("title", "")
    headh = "".join(f"<b>{e(w)}</b>" if k % 2 else e(w) for k, w in enumerate(head.split("*")))
    col = s.get("color", C["gold"])
    dup_at = s.get("dup_at", 1.0) - t0
    css = f"""<style>
.nwrap {{ position:absolute; {'left:26px;right:26px;top:400px;bottom:620px' if v else 'left:90px;right:90px;top:190px;bottom:250px'};
  display:grid; grid-template-columns:repeat({cols}, 1fr); align-content:center; gap:{'10px 12px' if v else '10px 22px'}; }}
.nm {{ font-family:Inter,sans-serif; font-weight:800; font-size:{fs}px; line-height:1.15; color:rgba(251,246,238,.28); white-space:nowrap;
  overflow:hidden; text-overflow:ellipsis; animation: nmon .35s ease-out var(--at) both; }}
.nm em {{ font-style:normal; font-family:Anton,Inter,sans-serif; font-weight:400; font-size:.7em; color:{col}; margin-right:10px; opacity:.8; }}
@keyframes nmon {{ from {{ color:rgba(251,246,238,.28); transform:none; }} 30% {{ color:{col}; transform:scale(1.12); }} to {{ color:#fbf6ee; transform:none; }} }}
.nm.dup {{ animation: nmon .35s ease-out var(--at) both, dup .6s ease-out {dup_at:.2f}s both; border-radius:8px; padding:0 8px; }}
@keyframes dup {{ to {{ background:{C['red']}; color:#fff; box-shadow:0 0 30px rgba(224,59,79,.6); }} }}
.nhead {{ position:absolute; {'left:0;right:0;top:250px;text-align:center' if v else 'left:90px;top:80px'}; font-family:Anton,Inter,sans-serif;
  font-size:{s.get('size', 96 if v else 76)}px; color:#fff; text-transform:uppercase; text-shadow:0 6px 30px rgba(0,0,0,.7);
  animation: gl2 .6s cubic-bezier(.2,.9,.2,1) {-t0:.2f}s both; }}
.nhead b {{ font-weight:400; color:{col}; }}
@keyframes gl2 {{ from {{ opacity:0; transform:translateY(-30px); }} }}
</style>"""
    bg = ""
    if s.get("photo"):
        bg = f"<div class='rfill' style=\"position:absolute;inset:-6%;background:url('file://{s['photo']}') center/cover;filter:blur(30px) brightness(.32) saturate(1.2)\"></div>"
    return css + bg + f"<div class='nhead'>{headh}</div><div class='nwrap'>{''.join(cells)}</div>"


S.scene_names = scene_names
