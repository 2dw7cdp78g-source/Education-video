"""HTML templates for every scene type, in landscape (16:9) and vertical (9:16), with animation.

Animation model: render.js freezes all CSS animations and steps them frame by frame.
- Entrance animations play when a scene starts (body.enter).
- A newly revealed item (bullet, bubble, box) pops in (.newi).
- Scene-long motion (photo Ken Burns, map zoom, particles) uses --t0 / --sd so it continues
  smoothly across the several segments a scene is split into.
"""
import html
import json
import math
import random
import re
from pathlib import Path

from art import ART

HERE = Path(__file__).resolve().parent
FONTS = HERE / "fonts"

COLORS = {
    "bg": "#0e141b",
    "panel": "#16202b",
    "land": "#26384a",
    "land_line": "#0e141b",
    "neighbour": "#1a242f",
    "neighbour_line": "#2b3947",
    "text": "#f3efe6",
    "muted": "#a9b4bf",
    "gold": "#e8b04b",
    "red": "#d1495b",
    "green": "#3fa87a",
    "blue": "#4a8fd6",
}

e = lambda s: html.escape(str(s or ""))
BRAND = "Myanmar <b>Stories</b>"
CTX = {}
SHADE = "14,20,27"
EXTRA_CSS = ""

_DEFAULT = dict(COLORS)

THEMES = {
    "default": {},
    # Cinematic documentary: near-black, red accent, black-and-white photos, letterbox bars, bold uppercase headlines
    "cinema": {
        "colors": {"bg": "#0a0a0b", "panel": "#141416", "land": "#2b2b30", "land_line": "#0a0a0b",
                   "neighbour": "#151517", "neighbour_line": "#26262b", "muted": "#b9b9bf", "gold": "#e63946",
                   "text": "#f5f5f2"},
        "shade": "10,10,11",
        "css": """
@font-face {{ font-family: InterDisplay; src: url('file://{fonts}/InterDisplay-Black.otf'); font-weight: 900; }}
@font-face {{ font-family: InterDisplay; src: url('file://{fonts}/InterDisplay-ExtraBold.otf'); font-weight: 800; }}
h1, h2 {{ font-family: InterDisplay, Inter, MM, sans-serif; font-weight: 900; text-transform: uppercase; letter-spacing: -.005em; }}
.bgimg {{ filter: grayscale(1) contrast(1.25) brightness(.92) !important; }}
.amb {{ background: radial-gradient(circle at 22% 30%, rgba(230,57,70,.16), transparent 38%),
        radial-gradient(ellipse at 70% 60%, #1a1a1d 0%, #0a0a0b 62%) !important; }}
.kicker {{ letter-spacing: .32em !important; }}
.hook span {{ background: #e63946 !important; color: #fff !important; }}
.lbx {{ position: absolute; left: 0; right: 0; height: 44px; background: #000; z-index: 5; }}
.p {{ background: rgba(255,255,255,.45) !important; }}
.grain {{ background-image: radial-gradient(rgba(255,255,255,.05) 1px, transparent 1px) !important; background-size: 4px 4px !important; }}
""",
        "art": {"GOLD": "#e63946", "NAVY": "#0a0a0b", "PANEL": "#141416", "LAND": "#2b2b30", "LINE": "#33333a"},
    },
}


THEMES["f2y"] = {
    # Inspired by the F2Y report design: red map, orange sunset, charcoal stripes, full-colour photos
    "colors": {"bg": "#170d10", "panel": "#26161b", "land": "#4a2f35", "land_line": "#170d10",
               "neighbour": "#21141a", "neighbour_line": "#3a252b", "muted": "#f1cfc2", "gold": "#ff8c1a",
               "red": "#e3262f", "text": "#fff7f0"},
    "shade": "23,13,16",
    "css": """
@font-face {{ font-family: InterDisplay; src: url('file://{fonts}/InterDisplay-Black.otf'); font-weight: 900; }}
@font-face {{ font-family: InterDisplay; src: url('file://{fonts}/InterDisplay-ExtraBold.otf'); font-weight: 800; }}
h1, h2 {{ font-family: InterDisplay, Inter, MM, sans-serif; font-weight: 900; letter-spacing: -.01em; }}
.bgimg {{ filter: saturate(1.25) contrast(1.06) brightness(.98) !important; }}
.amb {{ background: radial-gradient(circle at 80% 72%, rgba(255,140,26,.38), transparent 30%),
        radial-gradient(circle at 18% 22%, rgba(227,38,47,.34), transparent 42%),
        linear-gradient(155deg, #33111a 0%, #170d10 58%, #24100f 100%) !important; }}
.kicker {{ color: #ff8c1a !important; letter-spacing: .22em !important; }}
.hook {{ text-shadow: 0 4px 18px rgba(0,0,0,.8) !important; }}
.hook span {{ background: #ff8c1a !important; color: #1a0d10 !important; }}
.bars {{ position: absolute; left: -30px; bottom: 16px; display: flex; gap: 12px; transform: skewX(-38deg); z-index: 4; }}
.bars i {{ display: block; width: 120px; height: 12px; background: #e3262f; }}
.bars i:nth-child(2) {{ background: #ff8c1a; width: 70px; }}
.bars i:nth-child(3) {{ background: #3a2a2e; width: 160px; }}
.p {{ background: rgba(255,190,120,.6) !important; }}
""",
    "decor": "<div class='bars'><i></i><i></i><i></i></div>",
    "art": {"GOLD": "#ff8c1a", "NAVY": "#170d10", "PANEL": "#26161b", "LAND": "#5a3a40", "LINE": "#6a4248", "RED": "#e3262f"},
}


THEMES["border"] = {
    # Thai-Myanmar border camps: deep teal night, sunflower gold, coral alerts, teal for Thailand
    "colors": {"bg": "#0b1a22", "panel": "#12303b", "land": "#35525c", "land_line": "#0b1a22",
               "neighbour": "#10262e", "neighbour_line": "#24434d", "muted": "#cfe6ea", "gold": "#ffc23d",
               "red": "#ff5a4e", "teal": "#2ec4b6", "text": "#f6fbfb"},
    "shade": "11,26,34",
    "css": """
@font-face {{ font-family: InterDisplay; src: url('file://{fonts}/InterDisplay-Black.otf'); font-weight: 900; }}
@font-face {{ font-family: InterDisplay; src: url('file://{fonts}/InterDisplay-ExtraBold.otf'); font-weight: 800; }}
h1, h2 {{ font-family: InterDisplay, Inter, MM, sans-serif; font-weight: 900; letter-spacing: -.01em; }}
.bgimg {{ filter: saturate(1.2) contrast(1.05) !important; }}
.amb {{ background: radial-gradient(circle at 78% 70%, rgba(255,194,61,.30), transparent 32%),
        radial-gradient(circle at 18% 22%, rgba(46,196,182,.30), transparent 42%),
        linear-gradient(155deg, #0f2e38 0%, #0b1a22 58%, #1a1a10 100%) !important; }}
.kicker {{ color: #ffc23d !important; letter-spacing: .22em !important; }}
.hook {{ text-shadow: 0 4px 18px rgba(0,0,0,.8) !important; }}
.hook span {{ background: #ffc23d !important; color: #0b1a22 !important; }}
.bars {{ position: absolute; left: -30px; bottom: 16px; display: flex; gap: 12px; transform: skewX(-38deg); z-index: 4; }}
.bars i {{ display: block; width: 120px; height: 12px; background: #2ec4b6; }}
.bars i:nth-child(2) {{ background: #ffc23d; width: 70px; }}
.bars i:nth-child(3) {{ background: #ff5a4e; width: 160px; }}
.p {{ background: rgba(255,214,120,.6) !important; }}
""",
    "decor": "<div class='bars'><i></i><i></i><i></i></div>",
    "art": {"GOLD": "#ffc23d", "NAVY": "#0b1a22", "PANEL": "#12303b", "LAND": "#3d5c66", "LINE": "#2d4d57", "RED": "#ff5a4e"},
}

def set_theme(name):
    """Switch colours/fonts for an episode. Art colours follow the theme too."""
    global SHADE, EXTRA_CSS
    import art as _art
    t = THEMES.get(name or "default", {})
    COLORS.clear(); COLORS.update(_DEFAULT); COLORS.update(t.get("colors", {}))
    SHADE = t.get("shade", "14,20,27")
    EXTRA_CSS = t.get("css", "").format(fonts=FONTS) if t.get("css") else ""
    for k, v in {"GOLD": "#e8b04b", "NAVY": "#0e141b", "PANEL": "#16202b", "LAND": "#26384a", "LINE": "#2b3947", "RED": "#d1495b",
                 **t.get("art", {})}.items():
        setattr(_art, k, v)
    THEME[0] = name or "default"


THEME = ["default"]


def person_card(v):
    """Portrait card that slides in when the narration mentions a person."""
    p = CTX.get("person")
    if not p:
        return ""
    cls = "pcard pin" if CTX.get("person_enter") else "pcard"
    gray = "filter:grayscale(1) contrast(1.15);" if THEME[0] == "cinema" else ""
    acc = COLORS["gold"]
    if v:
        box = "left:200px;top:290px;width:680px;height:690px"
    else:
        box = "right:110px;top:110px;width:560px;height:700px"
    credit = f"<div style='position:absolute;right:10px;bottom:-30px;font-size:15px;color:rgba(255,255,255,.55)'>Photo: {e(p.get('credit', ''))}</div>" if p.get("credit") else ""
    shift = "" if v else "<style>.stage{right:720px !important} .col{max-width:900px}</style>"
    return (shift + f"<div class='pdim' style='position:absolute;inset:0;background:{'rgba(0,0,0,.72)' if v else f'linear-gradient(90deg, rgba({SHADE},0) 25%, rgba({SHADE},.88) 58%)'}'></div>"
            f"<div class='{cls}' style='position:absolute;{box}'>"
            f"<div class='pph' style='position:absolute;inset:0;background:url(\"file://{p['photo']}\") {p.get('pos', 'center 25%')}/cover;{gray}"
            f"border:5px solid {acc};box-shadow:0 30px 100px rgba(0,0,0,.7)'></div>"
            f"<div class='ptag' style='position:absolute;left:-30px;bottom:-26px;background:{COLORS['bg']};border-left:10px solid {acc};padding:16px 26px 18px'>"
            f"<div style='font-family:InterDisplay,Inter,sans-serif;font-weight:900;font-size:{50 if v else 46}px;text-transform:uppercase;letter-spacing:.01em'>{e(p['name'])}</div>"
            f"<div style='font-size:{28 if v else 24}px;color:{COLORS['muted']};margin-top:4px'>{e(p.get('role', ''))}</div></div>{credit}</div>")  # set by render_scene: enter, new, t0, sd, hook_enter


def css(orient):
    v = orient == "v"
    scene_long = "animation-delay: calc(var(--t0) * -1s); animation-duration: calc(var(--sd) * 1s); animation-timing-function: linear; animation-fill-mode: both;"
    return f"""
@font-face {{ font-family: Inter; src: url('file://{FONTS}/Inter-Regular.otf'); font-weight: 400; }}
@font-face {{ font-family: Inter; src: url('file://{FONTS}/Inter-SemiBold.otf'); font-weight: 600; }}
@font-face {{ font-family: Inter; src: url('file://{FONTS}/Inter-Bold.otf'); font-weight: 700; }}
@font-face {{ font-family: Inter; src: url('file://{FONTS}/Inter-ExtraBold.otf'); font-weight: 800; }}
@font-face {{ font-family: MM; src: url('file://{FONTS}/NotoSansMyanmar-Regular.ttf'); font-weight: 400; }}
@font-face {{ font-family: MM; src: url('file://{FONTS}/NotoSansMyanmar-Bold.ttf'); font-weight: 700; }}
@property --n {{ syntax: '<integer>'; inherits: false; initial-value: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 100%; height: 100%; overflow: hidden; }}
body {{ background: {COLORS['bg']}; color: {COLORS['text']}; font-family: Inter, MM, sans-serif; position: relative; }}

/* ---------- backgrounds ---------- */
.amb {{ position: absolute; inset: -20%; background:
    radial-gradient(circle at 30% 40%, rgba(232,176,75,.10), transparent 35%),
    radial-gradient(circle at 75% 65%, rgba(209,73,91,.10), transparent 40%),
    radial-gradient(ellipse at 60% 30%, #17222e 0%, {COLORS['bg']} 65%);
  animation-name: ambmove; {scene_long} }}
@keyframes ambmove {{ from {{ transform: translate(-3%, -2%) rotate(0deg); }} to {{ transform: translate(3%, 2%) rotate(4deg); }} }}
.bgimg {{ position: absolute; inset: 0; background-size: cover; filter: saturate(.92) contrast(1.08) brightness(.95);
  animation-name: kb; {scene_long} }}
@keyframes kb {{ from {{ transform: scale(1.16) translate(var(--kx), var(--ky)); }} to {{ transform: scale(1.02) translate(0, 0); }} }}
.bgclean, .bgfit, .bgpan {{ filter: saturate(1.15) contrast(1.06) brightness(1.03); }}
.bgfit {{ background-size: contain; background-repeat: no-repeat; background-position: center; filter: saturate(1.15) contrast(1.06) drop-shadow(0 0 40px rgba(0,0,0,.6)); }}
.bgfill {{ position: absolute; inset: -60px; background-size: cover; background-position: center; filter: blur(38px) brightness(.62) saturate(1.2); }}
.bgpan {{ background-size: auto 100%; background-repeat: no-repeat; animation-name: pan; {scene_long} }}
@keyframes pan {{ from {{ background-position: var(--pa) 50%; }} to {{ background-position: var(--pb) 50%; }} }}
.shade {{ position: absolute; inset: 0; }}
.vignette {{ position: absolute; inset: 0; background: radial-gradient(ellipse at center, transparent 50%, rgba(0,0,0,.55) 100%); }}
.grain {{ position: absolute; inset: 0; background-image: radial-gradient(rgba(255,255,255,.03) 1px, transparent 1px);
  background-size: 5px 5px; pointer-events: none; }}
.p {{ position: absolute; border-radius: 50%; background: rgba(255,236,200,.55); filter: blur(1px);
  animation-name: drift; {scene_long} }}
@keyframes drift {{ from {{ transform: translate(0, 0); opacity: 0; }} 15% {{ opacity: var(--o); }} 85% {{ opacity: var(--o); }} to {{ transform: translate(var(--dx), var(--dy)); opacity: 0; }} }}
.credit {{ position: absolute; {'bottom: 20px; left: 0; right: 0; text-align: center;' if v else 'bottom: 14px; right: 24px;'} font-size: {18 if v else 15}px; color: rgba(255,255,255,.55); }}
.fade {{ position: absolute; inset: 0; background: #000; pointer-events: none; opacity: 0; }}
body.enter .fade {{ animation: fadeout .5s ease-out both; }}
@keyframes fadeout {{ from {{ opacity: 1; }} to {{ opacity: 0; }} }}

/* ---------- text & layout ---------- */
.brand {{ position: absolute; {'top: 60px; left: 0; right: 0; text-align: center;' if v else 'top: 44px; left: 64px;'}
  font-size: {26 if v else 20}px; letter-spacing: .14em; text-transform: uppercase; color: {COLORS['muted']}; font-weight: 600; }}
.brand b {{ color: {COLORS['gold']}; }}
.source {{ position: absolute; {'bottom: 46px; left: 40px; right: 40px; text-align: center; font-size: 17px !important;' if v else 'top: 44px; right: 160px; text-align: right; max-width: 700px;'}
  font-size: {24 if v else 19}px; color: {COLORS['muted']}; }}
.hook {{ position: absolute; z-index: 6; top: 100px; left: 50px; right: 50px; text-align: center; font-weight: 800;
  font-size: 62px; line-height: 1.08; color: {COLORS['text']}; text-shadow: 0 4px 24px rgba(0,0,0,.6); }}
.hook span {{ color: #111; background: {COLORS['gold']}; padding: 0 12px; border-radius: 8px; box-decoration-break: clone; -webkit-box-decoration-break: clone; }}
body.hookenter .hook {{ animation: pop .6s cubic-bezier(.2,.9,.3,1.3) both; }}
.mapbox {{ -webkit-mask-image: radial-gradient(ellipse 72% 72% at 50% 50%, #000 72%, transparent 100%); }}
.mapbox svg {{ animation-name: mapzoom; {scene_long} transform-origin: 50% 50%; }}
@keyframes mapzoom {{ from {{ transform: scale(1); }} to {{ transform: scale(1.08); }} }}
.kicker {{ color: {COLORS['gold']}; font-weight: 700; letter-spacing: .16em; text-transform: uppercase; font-size: {32 if v else 26}px; }}
h1 {{ font-weight: 800; letter-spacing: -.02em; line-height: 1.05; text-shadow: 0 6px 30px rgba(0,0,0,.45); }}
h2 {{ font-weight: 800; letter-spacing: -.015em; line-height: 1.1; font-size: {66 if v else 64}px; text-shadow: 0 4px 24px rgba(0,0,0,.45); }}
.muted {{ color: {COLORS['muted']}; }}
.stage {{ position: absolute; {'top: 300px; bottom: 830px; left: 70px; right: 70px;' if v else 'top: 120px; bottom: 210px; left: 110px; right: 110px;'} }}

/* ---------- motion ---------- */
@keyframes rise {{ from {{ opacity: 0; transform: translateY(46px); filter: blur(12px); }} }}
@keyframes pop {{ 0% {{ opacity: 0; transform: scale(.82) translateY(24px); }} 60% {{ opacity: 1; transform: scale(1.04); }} }}
@keyframes flash {{ 0% {{ box-shadow: 0 0 0 0 rgba(232,176,75,.7); }} 100% {{ box-shadow: 0 0 0 26px rgba(232,176,75,0); }} }}
@keyframes grow {{ from {{ transform: scaleX(0); }} }}
@keyframes count {{ from {{ --n: var(--from); }} to {{ --n: var(--to); }} }}
@keyframes pulse {{ 0% {{ transform: scale(.6); opacity: .9; }} 100% {{ transform: scale(3.4); opacity: 0; }} }}
@keyframes shake {{ 0%, 24%, 100% {{ transform: rotate(0); }} 3% {{ transform: rotate(-3deg); }} 6% {{ transform: rotate(3deg); }}
  9% {{ transform: rotate(-3deg); }} 12% {{ transform: rotate(3deg); }} 15% {{ transform: rotate(-2deg); }} 18% {{ transform: rotate(2deg); }} }}
@keyframes wave {{ 0% {{ transform: scale(1); opacity: .7; }} 100% {{ transform: scale(2.4); opacity: 0; }} }}
@keyframes typing {{ 0% {{ opacity: 0; }} 12% {{ opacity: 1; }} 88% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
@keyframes dot {{ 0%, 100% {{ transform: translateY(0); opacity: .4; }} 50% {{ transform: translateY(-8px); opacity: 1; }} }}
@keyframes ghost {{ from {{ transform: translate(-50%, -50%) scale(1.15); opacity: 0; }} to {{ transform: translate(-50%, -50%) scale(1); opacity: .06; }} }}
@keyframes dash {{ to {{ stroke-dashoffset: -26; }} }}
@keyframes travel {{ 0% {{ stroke-dashoffset: 0; opacity: 0; }} 10% {{ opacity: 1; }} 90% {{ opacity: 1; }} 100% {{ stroke-dashoffset: calc(var(--L) * -1px); opacity: 0; }} }}
@keyframes hlin {{ from {{ fill: {COLORS['land']}; }} }}
body.enter .stage > *, body.enter .col > * {{ animation: rise .9s cubic-bezier(.2,.8,.2,1) both; }}
body.enter .stage > *:nth-child(2), body.enter .col > *:nth-child(2) {{ animation-delay: .12s; }}
body.enter .stage > *:nth-child(3), body.enter .col > *:nth-child(3) {{ animation-delay: .24s; }}
body.enter .stage > *:nth-child(4), body.enter .col > *:nth-child(4) {{ animation-delay: .36s; }}
body.enter .stage > *:nth-child(5), body.enter .col > *:nth-child(5) {{ animation-delay: .48s; }}
body.enter .stage > *:nth-child(6), body.enter .col > *:nth-child(6) {{ animation-delay: .60s; }}
body.enter .stage > *:nth-child(n+7) {{ animation-delay: .72s; }}
.newi {{ animation: pop .6s cubic-bezier(.2,.9,.3,1.2) both; }}
.newi .badge {{ animation: flash .9s .2s ease-out both; }}
body.enter .line {{ animation: grow .8s .3s cubic-bezier(.2,.8,.2,1) both; transform-origin: left; }}
body.enter .artwrap {{ animation: pop 1s .25s cubic-bezier(.2,.9,.3,1.1) both; }}
body.enter .phonewrap {{ animation: pop .8s cubic-bezier(.2,.9,.3,1.1) both; }}
.count {{ counter-reset: n var(--n); }}
.count::after {{ content: counter(n); }}
body.enter .count {{ animation: count 1.6s .2s cubic-bezier(.15,.8,.25,1) both; }}
.ring {{ transform-box: fill-box; transform-origin: center; animation: pulse 1.8s ease-out infinite; }}
body.enter .hl {{ animation: hlin 1.4s .3s ease-out both; }}
.shaking {{ animation: shake 1.6s infinite; transform-origin: 50% 60%; }}
.answer {{ position: relative; }}
.answer::before, .answer::after {{ content: ''; position: absolute; inset: 0; border-radius: 50%; border: 4px solid {COLORS['green']}; animation: wave 1.6s ease-out infinite; }}
.answer::after {{ animation-delay: .8s; }}
.typing {{ position: absolute; left: 0; top: 22px; padding: 26px 30px; border-radius: 26px; background: #2a3542; display: flex; gap: 10px; animation: typing .75s both; }}
.typing i {{ width: 14px; height: 14px; border-radius: 50%; background: #c6d0da; animation: dot .5s infinite; }}
.typing i:nth-child(2) {{ animation-delay: .12s; }} .typing i:nth-child(3) {{ animation-delay: .24s; }}
.newb {{ animation: pop .45s .75s cubic-bezier(.2,.9,.3,1.2) both; }}
.ghostnum {{ position: absolute; left: 50%; top: 50%; font-size: {700 if v else 760}px; font-weight: 800; color: #fff; opacity: .06; transform: translate(-50%, -50%);
  letter-spacing: -.06em; }}
body.enter .ghostnum {{ animation: ghost 1.4s cubic-bezier(.2,.8,.2,1) both; }}
@keyframes slidein {{ from {{ transform: translateX(120px); opacity: 0; }} }}
@keyframes tagin {{ from {{ transform: translateX(-60px); opacity: 0; }} }}
@keyframes pzoom {{ from {{ background-size: 112%; }} to {{ background-size: 100%; }} }}
@keyframes dimin {{ from {{ opacity: 0; }} }}
.pcard.pin {{ animation: slidein .8s cubic-bezier(.2,.8,.2,1) both; }}
.pcard.pin .ptag {{ animation: tagin .7s .35s cubic-bezier(.2,.8,.2,1) both; }}
body.penter .pdim {{ animation: dimin .6s ease-out both; }}
""" + EXTRA_CSS


def _particles(n, w, h, seed):
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        s = rnd.uniform(2, 6)
        out.append(f"<div class='p' style='left:{rnd.uniform(0, w):.0f}px;top:{rnd.uniform(0, h):.0f}px;width:{s:.1f}px;height:{s:.1f}px;"
                   f"--dx:{rnd.uniform(-120, 120):.0f}px;--dy:{rnd.uniform(-220, -60):.0f}px;--o:{rnd.uniform(.25, .7):.2f}'></div>")
    return "".join(out)


def page(orient, body, source="", hook="", brand=True, bg=None, seed=0, shade=None):
    v = orient == "v"
    W, H = (1080, 1920) if v else (1920, 1080)
    t0, sd = CTX.get("t0", 0), max(CTX.get("sd", 6), 0.1)
    cls = " ".join(c for c, on in (("enter", CTX.get("enter")), ("hookenter", CTX.get("hook_enter")),
                                   ("penter", CTX.get("person_enter"))) if on)
    parts = [f"<!doctype html><html><head><meta charset='utf-8'><style>{css(orient)}</style></head>"
             f"<body class='{cls}' style='--t0:{t0:.3f};--sd:{sd:.3f}'>"]
    if bg:
        rnd = random.Random(seed)
        kx, ky = rnd.choice([-1, 1]) * rnd.uniform(1.5, 3.5), rnd.choice([-1, 1]) * rnd.uniform(1, 2.5)
        src = bg['src']
        if bg.get("fit"):  # photo shape far from the frame: show all of it, with a blurred copy filling the sides
            parts.append(f"<div class='bgfill' style=\"background-image:url('file://{src}')\"></div>"
                         f"<div class='bgimg bgfit' style=\"background-image:url('file://{src}');--kx:{kx / 3:.1f}%;--ky:{ky / 3:.1f}%\"></div>")
        elif isinstance(bg.get("pan"), list):  # explicit pan (G7): ["0% 50%", "100% 50%"], optional size ("auto 112%")
            a, b = (str(x).split()[0].rstrip("%") for x in bg["pan"])
            size = f"background-size:{bg['size']};" if bg.get("size") else ""
            parts.append(f"<div class='bgimg bgpan' style=\"background-image:url('file://{src}');{size}--pa:{a}%;--pb:{b}%\"></div>")
        elif bg.get("pan"):  # wide photo in a tall frame: pan across the whole view
            a, b = (0, 100) if rnd.random() < .5 else (100, 0)
            parts.append(f"<div class='bgimg bgpan' style=\"background-image:url('file://{src}');--pa:{a}%;--pb:{b}%\"></div>")
        else:
            kbs = {"in": "animation-name:kbin", "none": "animation:none;transform:scale(1.02)", "out": ""}.get(bg.get("kb", "out"), "")
            if bg.get("kb") == "in":   # slow push-in (only added when used, so older pages stay byte-identical)
                parts.append("<style>@keyframes kbin { from { transform: scale(1.0) translate(0, 0); } "
                             "to { transform: scale(1.12) translate(var(--kx), var(--ky)); } }</style>")
            size = f"background-size:{bg['size']};" if bg.get("size") else ""
            parts.append(f"<div class='bgimg{' bgclean' if bg.get('clean') else ''}' style=\"background-image:url('file://{src}');{size}background-position:{bg.get('pos', 'center')};--kx:{kx:.1f}%;--ky:{ky:.1f}%{';' + kbs if kbs else ''}\"></div>")
        dark = bg.get("dim", 0.5)
        if THEME[0] == "cinema":
            dark = min(0.9, dark + 0.14)
        if bg.get("clean"):  # keep the view bright: only soft edges for the top labels and the subtitles
            grad = ("linear-gradient(180deg, rgba(0,0,0,.5) 0%, rgba(0,0,0,0) 22%), "
                    + ("linear-gradient(0deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,.25) 22%, rgba(0,0,0,0) 40%)" if v else
                       "linear-gradient(0deg, rgba(0,0,0,.6) 0%, rgba(0,0,0,0) 34%)"))
        elif v:
            grad = (f"linear-gradient(180deg, rgba({SHADE},{min(1, dark + .25)}) 0%, rgba({SHADE},{dark - .2}) 22%, "
                    f"rgba({SHADE},{dark - .15}) 45%, rgba({SHADE},{min(1, dark + .3)}) 70%, rgba({SHADE},.95) 100%)")
        else:
            grad = (shade or f"linear-gradient(90deg, rgba({SHADE},{min(1, dark + .3)}) 0%, rgba({SHADE},{dark}) 50%, rgba({SHADE},{max(0, dark - .25)}) 100%)")
            grad += f", linear-gradient(0deg, rgba({SHADE},.85) 0%, rgba({SHADE},0) 30%)"
        parts.append(f"<div class='shade' style='background:{grad}'></div>" + ("" if bg.get("clean") else "<div class='vignette'></div>"))
    else:
        parts.append("<div class='amb'></div><div class='vignette'></div>")
    parts.append("<div class='grain'></div>")
    parts.append(_particles(26 if not v else 22, W, H, seed))
    if brand and not hook:
        parts.append(f"<div class='brand'>{BRAND}</div>")
    if hook:
        parts.append(f"<div class='hook'>{hook}</div>")
    parts.append(body)
    if source:
        parts.append(f"<div class='source'>Source: {e(source)}</div>")
    if bg and bg.get("credit"):
        parts.append(f"<div class='credit'>Photo: {e(bg['credit'])}</div>")
    parts.append(person_card(v))
    if THEME[0] == "cinema" and not v:
        parts.append("<div class='lbx' style='top:0'></div><div class='lbx' style='bottom:0'></div>")
    parts.append(THEMES.get(THEME[0], {}).get("decor", ""))
    parts.append("<div class='fade'></div></body></html>")
    return "".join(parts)


# ---------------------------------------------------------------- map
_GEO = None


def _geo():
    global _GEO
    if _GEO is None:
        regions = json.load(open(HERE / "data" / "myanmar_regions.geojson"))
        neighbours = json.load(open(HERE / "data" / "neighbours.geojson"))
        _GEO = (regions, neighbours)
    return _GEO


def _polys(geom):
    return geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]


LABEL_POS = {  # hand-tuned label anchors (lon, lat)
    "Kachin": (97.4, 26.2), "Sagaing": (95.2, 23.6), "Chin": (93.5, 22.2), "Shan": (98.2, 21.4),
    "Mandalay": (95.9, 21.3), "Magway": (94.6, 20.4), "Rakhine": (93.6, 19.6), "Kayah": (97.25, 19.25),
    "Bago": (96.0, 18.3), "Ayeyarwady": (95.0, 16.9), "Yangon": (96.2, 16.95), "Kayin": (97.9, 17.3),
    "Mon": (97.6, 15.9), "Tanintharyi": (98.7, 12.6),
}
COUNTRY_POS = {"Thailand": (100.6, 16.0), "China": (100.5, 25.8), "India": (93.2, 26.6),
               "Bangladesh": (90.6, 23.4), "Laos": (102.2, 20.5)}


def _q(x1, y1, mx, my, x2, y2, t):
    return ((1 - t) ** 2 * x1 + 2 * (1 - t) * t * mx + t * t * x2, (1 - t) ** 2 * y1 + 2 * (1 - t) * t * my + t * t * y2)


def map_svg(scene, w, h, focus=None):
    """Myanmar map. focus=(lon_min, lat_min, lon_max, lat_max) zooms in."""
    regions, neighbours = _geo()
    lon0, lat0, lon1, lat1 = focus or scene.get("focus") or (91.6, 9.4, 101.9, 28.8)
    k = math.cos(math.radians((lat0 + lat1) / 2))
    gw, gh = (lon1 - lon0) * k, (lat1 - lat0)
    s = min(w / gw, h / gh)
    ox, oy = (w - gw * s) / 2, (h - gh * s) / 2
    P = lambda lon, lat: (ox + (lon - lon0) * k * s, oy + (lat1 - lat) * s)

    def path(geom):
        d = []
        for poly in _polys(geom):
            for ring in poly:
                pts = [P(*c) for c in ring]
                d.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z")
        return "".join(d)

    hl = scene.get("highlight", {})
    out = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}' viewBox='0 0 {w} {h}'>"]
    for f in (neighbours["features"] if scene.get("neighbours", True) else []):
        if f["properties"]["iso"] == "MMR":
            continue
        ch = scene.get("country_hl", {}).get(f["properties"]["name"])
        fill = COLORS.get(ch, ch) if ch else COLORS['neighbour']
        out.append(f"<path class='{'hl' if ch else ''}' d='{path(f['geometry'])}' fill='{fill}' fill-opacity='{scene.get('country_opacity', .55) if ch else 1}' stroke='{COLORS['neighbour_line']}' stroke-width='2'/>")
    if scene.get("countries", True):
        for name, (lo, la) in COUNTRY_POS.items():
            x, y = P(lo, la)
            if 0 < x < w and 0 < y < h:
                out.append(f"<text x='{x:.0f}' y='{y:.0f}' fill='#4d5d6d' font-size='{min(30, max(16, s*0.32)):.0f}' font-weight='700' letter-spacing='4' text-anchor='middle'>{name.upper()}</text>")
    for f in regions["features"]:
        name = f["properties"]["name"]
        c = hl.get(name)
        fill = COLORS.get(c, c) if c else COLORS["land"]
        dim = hl and not c and scene.get("dim_others", True)
        out.append(f"<path class='{'hl' if c else ''}' d='{path(f['geometry'])}' fill='{fill}' fill-opacity='{0.55 if dim else 1}' stroke='{COLORS['land_line']}' stroke-width='2.2' stroke-linejoin='round'/>")
    if scene.get("labels", True):
        fs = min(30, max(14, s * 0.27))
        for f in regions["features"]:
            name = f["properties"]["name"]
            if scene.get("labels") not in (True, None) and name not in scene["labels"]:
                continue
            lo, la = LABEL_POS.get(name, (None, None))
            if lo is None:
                continue
            x, y = P(lo, la)
            on = name in hl
            out.append(f"<text x='{x:.0f}' y='{y:.0f}' fill='{'#fff' if on else '#b7c2cc'}' font-size='{fs*(1.12 if on else 1):.0f}' font-weight='{700 if on else 600}' text-anchor='middle' paint-order='stroke' stroke='rgba(14,20,27,.7)' stroke-width='4'>{e(name)}</text>")
    if scene.get("rivers"):   # named rivers (G3): pipeline/data/rivers.geojson (Natural Earth), thin pale cyan
        out.append(_rivers_svg(scene["rivers"], P, scene.get("river_color")))
    for ar in scene.get("areas") or []:   # "approximate, not a boundary" halos (G3)
        x, y = P(*ar["center"])
        rr = ar.get("r_km", 40) / 111.0 * s
        col = COLORS.get(ar.get("color", "gold"), ar.get("color", COLORS["gold"]))
        out.append(f"<g style='{_at_style(ar)}'><circle cx='{x:.0f}' cy='{y:.0f}' r='{rr:.0f}' fill='{col}' fill-opacity='.22' stroke='{col}' "
                   f"stroke-width='3' stroke-dasharray='10 8'/>"
                   + (f"<text x='{x:.0f}' y='{y - rr - 10:.0f}' fill='#fff' font-size='{ar.get('size', 26)}' font-weight='800' text-anchor='middle' "
                      f"paint-order='stroke' stroke='#0e141b' stroke-width='6'>{e(ar['label'])}</text>" if ar.get("label") else "") + "</g>")
    for ri, r in enumerate(scene.get("routes", [])):
        if "at" in r:   # cue-timed route (G3): draws on at "at", optional arrowhead, dashed ("dash") and travelling dot
            out.append(_route_timed(r, ri, P))
            continue
        (x1, y1), (x2, y2) = P(*r["from"]), P(*r["to"])
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - abs(x2 - x1) * r.get("bend", .35)
        L = sum(math.dist(_q(x1, y1, mx, my, x2, y2, i / 40), _q(x1, y1, mx, my, x2, y2, (i + 1) / 40)) for i in range(40))
        d = f"M{x1:.0f},{y1:.0f} Q{mx:.0f},{my:.0f} {x2:.0f},{y2:.0f}"
        dl = r.get("delay", ri * .6)
        rc = COLORS.get(r.get("color", "gold"), r.get("color", COLORS["gold"]))
        out.append(f"<path d='{d}' fill='none' stroke='{rc}' stroke-width='5' stroke-dasharray='14 12' stroke-linecap='round' opacity='.85' "
                   f"style='animation:dash 1s linear infinite;animation-delay:calc(var(--t0)*-1s)'/>")
        out.append(f"<path d='{d}' fill='none' stroke='#fff' stroke-width='16' stroke-linecap='round' stroke-dasharray='1 {L + 40:.0f}' "
                   f"style='--L:{L:.0f};animation:travel 3s cubic-bezier(.5,0,.5,1) infinite;animation-delay:calc(var(--t0)*-1s + {dl}s)'/>")
    for m in scene.get("markers", []):
        x, y = P(m["lon"], m["lat"])
        col = COLORS.get(m.get("color", "gold"), m.get("color"))
        if "at" in m or m.get("icon"):   # cue-timed marker, optional small icon beside it (G3)
            out.append(f"<g style='{_at_style(m)}'>")
        r = m.get("r") or min(13, max(9, s * 0.14))
        out.append(f"<circle class='ring' cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='none' stroke='{col}' stroke-width='3'/>")
        out.append(f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{r:.0f}' fill='{col}' stroke='#0e141b' stroke-width='4'/>")
        dx = m.get("dx", 1)
        if m.get("name"):
          out.append(f"<text x='{x + dx*min(24, max(18, s*0.25)):.0f}' y='{y + 9:.0f}' fill='#fff' font-size='{min(38, max(22, s*0.34)):.0f}' font-weight='800' text-anchor='{'start' if dx > 0 else 'end'}' paint-order='stroke' stroke='#0e141b' stroke-width='6'>{e(m['name'])}</text>")
        if "at" in m or m.get("icon"):
            if m.get("icon"):
                iw = m.get("icon_w", 150)
                out.append(f"<image href='file://{m['icon']}' x='{x - iw / 2 + m.get('icon_dx', 0):.0f}' y='{y + m.get('icon_dy', 24):.0f}' width='{iw}' height='{iw * .6:.0f}'/>")
            out.append("</g>")
    if any("at" in x for x in scene.get("markers", []) + scene.get("routes", []) + (scene.get("areas") or [])):
        out.append("<style>@keyframes mkin { from { opacity:0; transform:scale(.3); } } @keyframes rdraw { from { stroke-dashoffset:1; } } "
                   "@keyframes rshow { from { opacity:0; } } @keyframes mkout { to { opacity:0; } }</style>")
    out.append("</svg>")
    return "".join(out)


_RIVERS = None


def _rivers_svg(names, P, color=None):
    """Named rivers from pipeline/data/rivers.geojson (Natural Earth, public domain): Mekong, Salween, Irrawaddy."""
    global _RIVERS
    if _RIVERS is None:
        _RIVERS = {f["properties"]["name"]: f["geometry"]["coordinates"] for f in json.load(open(HERE / "data" / "rivers.geojson"))["features"]}
    col = color or COLORS.get("river", "#8FD8FF")
    d = "".join("M" + "L".join("%.1f,%.1f" % P(*c) for c in line) for n in names for line in _RIVERS.get(n, []))
    return (f"<path d='{d}' fill='none' stroke='#0e141b' stroke-opacity='.55' stroke-width='9' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{col}' stroke-width='4.5' stroke-linecap='round' stroke-linejoin='round' opacity='.95'/>")


def _at_style(o):
    """Inline animation for a map element that appears at o["at"] (seconds from the scene start, cues resolved)."""
    if "at" not in o:
        return ""
    out = f", mkout .4s ease {float(o['out']) - CTX.get('t0', 0):.3f}s forwards" if o.get("out") is not None else ""
    return (f"animation:mkin .55s cubic-bezier(.2,.9,.3,1.4) {float(o['at']) - CTX.get('t0', 0):.3f}s both{out};"
            "transform-box:fill-box;transform-origin:center")


def _route_timed(r, ri, P):
    """A route that draws on at r["at"] (G3): solid or dashed (r["dash"]), with an arrowhead (r["arrow"]) and the
    travelling dot (r["travel"], default on)."""
    (x1, y1), (x2, y2) = P(*r["from"]), P(*r["to"])
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 - abs(x2 - x1) * r.get("bend", .35)
    L = sum(math.dist(_q(x1, y1, mx, my, x2, y2, i / 40), _q(x1, y1, mx, my, x2, y2, (i + 1) / 40)) for i in range(40))
    d = f"M{x1:.0f},{y1:.0f} Q{mx:.0f},{my:.0f} {x2:.0f},{y2:.0f}"
    rc = COLORS.get(r.get("color", "gold"), r.get("color", COLORS["gold"]))
    a = float(r["at"]) - CTX.get("t0", 0)
    dur = r.get("dur", 1.2)
    w = r.get("width", 6)
    o = [f"<defs><mask id='rm{ri}' maskUnits='userSpaceOnUse'><path d='{d}' fill='none' stroke='#fff' stroke-width='{w * 4}' "
         f"stroke-linecap='round' pathLength='1' stroke-dasharray='1' style='animation:rdraw {dur}s cubic-bezier(.5,0,.3,1) {a:.3f}s both'/></mask></defs>",
         f"<path d='{d}' fill='none' stroke='#0e141b' stroke-opacity='.6' stroke-width='{w + 5}' stroke-linecap='round' mask='url(#rm{ri})'/>",
         f"<path d='{d}' fill='none' stroke='{rc}' stroke-width='{w}' stroke-linecap='round' mask='url(#rm{ri})'"
         + (" stroke-dasharray='16 12'" if r.get("dash") else "") + "/>"]
    if r.get("arrow", True):
        tx, ty = x2 - mx, y2 - my
        n = math.hypot(tx, ty) or 1
        ux, uy = tx / n, ty / n
        hs = w * 3.2
        pts = [(x2 + ux * hs * .4, y2 + uy * hs * .4), (x2 - ux * hs + uy * hs * .7, y2 - uy * hs - ux * hs * .7),
               (x2 - ux * hs - uy * hs * .7, y2 - uy * hs + ux * hs * .7)]
        o.append(f"<polygon points='{' '.join(f'{px:.1f},{py:.1f}' for px, py in pts)}' fill='{rc}' stroke='#0e141b' stroke-width='2' "
                 f"style='animation:rshow .25s ease-out {a + dur * .9:.3f}s both'/>")
    if r.get("travel", True):
        o.append(f"<path d='{d}' fill='none' stroke='#fff' stroke-width='{w + 8}' stroke-linecap='round' stroke-dasharray='1 {L + 40:.0f}' "
                 f"style='--L:{L:.0f};animation:travel 3s cubic-bezier(.5,0,.5,1) {a + dur:.3f}s infinite both'/>")
    return "".join(o)


def legend(items, v):
    rows = "".join(
        f"<div style='display:flex;align-items:center;gap:16px;margin-top:14px'><span style='width:30px;height:30px;border-radius:6px;background:{COLORS.get(i['color'], i['color'])}'></span><span style='font-size:{34 if v else 30}px'>{e(i['label'])}</span></div>"
        for i in items)
    return f"<div style='margin-top:30px'>{rows}</div>"


# ---------------------------------------------------------------- scene types
def render_scene(scene, orient, state=None, hook="", ctx=None, seed=0):
    """Return HTML for one scene. `state` = how many reveal items are visible.
    A scene may switch theme for itself ("theme": "doodle" for a paper-world illustration inside a dark film)."""
    if scene.get("theme") and scene["theme"] != THEME[0]:
        prev = THEME[0]
        set_theme(scene["theme"])
        try:
            return render_scene({k: v_ for k, v_ in scene.items() if k != "theme"}, orient, state, hook, ctx, seed)
        finally:
            set_theme(prev)
    CTX.clear()
    CTX.update(ctx or {})
    v = orient == "v"
    fn = globals()["scene_" + scene["type"]]
    body = fn(scene, v, state)
    art = scene.get("art")
    if art and scene["type"] != "flow":
        svg = ART[art["name"]]()
        mode = art.get("mode", "side")
        if mode == "side" and not v:
            body = (f"<style>.stage{{right:860px !important;padding:0 !important}}</style>{body}"
                    f"<div class='artwrap' style='position:absolute;right:90px;top:170px;width:700px;height:700px'>{svg}</div>")
        elif mode == "side" and v:
            body = f"<div class='artwrap' style='position:absolute;left:190px;top:290px;width:700px;height:700px;opacity:.1'>{svg}</div>{body}"
        elif mode == "top":
            sz = 330 if not v else 300
            disc = (f"background:radial-gradient(circle, rgba(14,20,27,.92) 0%, rgba(14,20,27,.85) 58%, rgba(14,20,27,0) 71%);"
                    f"border-radius:50%;box-shadow:inset 0 0 0 3px rgba(232,176,75,.35);padding:{sz * .13:.0f}px")
            body = (f"<div class='artwrap' style='position:absolute;left:50%;top:{'320' if v else '70'}px;width:{sz}px;height:{sz}px;"
                    f"margin-left:-{sz // 2}px;{disc}'>{svg}</div><style>.stage{{top:{'580' if v else '330'}px !important}}</style>{body}")
        else:  # back
            body = (f"<div class='artwrap' style='position:absolute;left:50%;top:{'640' if v else '540'}px;width:{900 if v else 980}px;height:{900 if v else 980}px;"
                    f"transform:translate(-50%,-50%);opacity:{art.get('opacity', .5)}'>{svg}</div>{body}")
    if scene.get("bg") and scene["type"] in READABLE:
        # text over a busy photo: put it on a dark, slightly blurred panel so it is always readable
        # (appended after the body so it wins over layout styles from art placement)
        pos = "top:690px !important;" if v else "top:52% !important;"
        if not v and (scene.get("art") or {}).get("mode", "side") == "side" and scene.get("art"):
            pos += "right:740px !important;"
        body += (f"<style>.stage{{bottom:auto !important;{pos}transform:translateY(-50%);height:auto;"
                 f"background:rgba({SHADE},.84);border-radius:22px;padding:{'36px 40px' if v else '44px 56px'} !important;"
                 f"box-shadow:0 30px 90px rgba(0,0,0,.55);border-left:6px solid {COLORS['gold']}}}"
                 f".bgimg{{filter:grayscale({1 if THEME[0] == 'cinema' else 0}) brightness(.7) blur(3px) !important}}</style>")
        if scene["type"] == "image":
            body += (f"<style>.stage.imgcap{{top:auto !important;bottom:{'900' if v else '230'}px !important;transform:none !important;"
                     f"right:{'70' if v else '700'}px !important}} .bgimg{{filter:grayscale({1 if THEME[0] == 'cinema' else 0}) brightness(.85) !important}}</style>")
    src = scene.get("source", "")
    if scene.get("cut_in") and CTX.get("enter"):   # G7 (episode 17): open on a cut, words on screen from the first frame
        body += "<style>body.enter .fade, body.hookenter .hook { animation: none !important; }</style>"
    if scene.get("hook_pill"):   # episode 17 Shorts: the hook header on a dark pill, readable over cream drawings
        body += (f"<style>.hook {{ width: fit-content; margin: 0 auto; padding: 6px 22px; border-radius: 16px;"
                 f" background: rgba({SHADE},.86); }}</style>")
    import overlays as OV
    body += OV.overlays_html(scene, v, CTX)   # timed overlays and the photo caption chip (G1, G12)
    bg_ = scene.get("bg")
    if bg_ and scene.get("caption") and bg_.get("credit") and scene.get("type") not in OV.NATIVE_CAPTION:
        bg_ = {k: v_ for k, v_ in bg_.items() if k != "credit"}   # the caption chip carries the credit
    import evidence as EV
    if EV.wants_rail(scene, EVIDENCE_STYLE):
        # evidence tag + source line + reconstruction label, in the rail that keeps clear of subtitles, logo and watermark
        sc = {k: v_ for k, v_ in scene.items() if not (k == "source" and CTX.get("own_source"))}
        if not v and scene.get("type") == "stick" and scene.get("title") and not scene.get("evidence_top"):
            sc["evidence_top"] = int(scene.get("title_y", 60)) + 150   # the centred stick title owns the top band
        if v and scene.get("type") == "stick" and not scene.get("evidence_pos"):
            # 9:16: the left column (x 34-300 from y 740) sits on the figures, so the rail becomes one row under the title
            sc["evidence_pos"] = "top"
            if not scene.get("evidence_top"):
                ty = int(scene.get("title_y", 182 if scene.get("split") else 196))
                if scene.get("title"):
                    n = max(1, -(-len(scene["title"].replace("*", "")) // 17))   # Lilita caps: about 17 per line
                    sc["evidence_top"] = (ty + int(scene.get("title_size", 104)) * n
                                          + (round(int(scene.get("title_my_size", 48)) * 1.75) if scene.get("title_my") else 0) + 14)
                else:
                    sc["evidence_top"] = 250   # under the Short hook header (y 100-235)
        body += EV.rail_html(sc, v, CTX)
        src = ""
    return page(orient, body, source=src, hook=hook,
                brand=scene.get("brand", True), bg=bg_, seed=seed)


EVIDENCE_STYLE = False   # episode key "evidence_style": "rail" -> plain "source" lines use the evidence rail too
READABLE = {"points", "timeline", "flow", "quote", "text", "image", "stat"}
# image captions sit low on the frame (placed after the readable panel style)


def _new(cur):
    return " newi" if cur and CTX.get("new") else ""


def scene_title(s, v, state):
    size = 120 if v else 132
    return f"""<div class='stage' style='display:flex;flex-direction:column;justify-content:center;{'align-items:center;text-align:center;' if v else ''}'>
      <div class='kicker'>{e(s.get('kicker', 'Myanmar Stories'))}</div>
      <h1 style='font-size:{size}px;margin-top:26px;max-width:{900 if v else 1150}px'>{e(s['title'])}</h1>
      <div class='line' style='width:200px;height:8px;background:{COLORS['gold']};margin-top:34px'></div>
      <div style='font-size:{40 if v else 40}px;margin-top:30px;max-width:1000px;line-height:1.35;color:#dfe6ec'>{e(s.get('subtitle', ''))}</div>
      <div style='margin-top:40px;font-size:{30 if v else 26}px;font-weight:600;color:{COLORS['gold']}'>{e(s.get('byline', ''))}</div>
    </div>""" + ("" if v or s.get("bg") else f"<div class='mapbox' style='position:absolute;right:40px;top:90px;bottom:90px;width:620px;opacity:.55'>{map_svg({'labels': False, 'countries': False, 'highlight': s.get('highlight', {})}, 620, 900)}</div>")


def scene_chapter(s, v, state):
    return f"""<div class='ghostnum'>{e(s.get('number', ''))}</div>
    <div class='stage' style='display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center'>
      <div class='kicker' style='font-size:{36 if v else 32}px'>Part {e(s.get('number', ''))}</div>
      <div class='line' style='width:140px;height:6px;background:{COLORS['gold']};margin:34px 0;transform-origin:center'></div>
      <h1 style='font-size:{110 if v else 124}px;max-width:1400px'>{e(s['title'])}</h1>
    </div>"""


def scene_map(s, v, state):
    if v:
        return f"""<div class='col' style='position:absolute;top:300px;left:0;right:0;text-align:center;padding:0 60px'><h2 style='font-size:54px'>{e(s.get('heading', ''))}</h2></div>
        <div class='mapbox' style='position:absolute;top:380px;left:90px;width:900px;height:650px'>{map_svg(s, 900, 650)}</div>"""
    return f"""<div class='col' style='position:absolute;left:110px;top:200px;width:700px'>
        <div class='kicker'>{e(s.get('kicker', ''))}</div>
        <h2 style='margin-top:18px'>{e(s.get('heading', ''))}</h2>
        <div class='muted' style='font-size:32px;line-height:1.4;margin-top:24px'>{e(s.get('caption', ''))}</div>
        {legend(s.get('legend', []), v)}
      </div>
      <div class='mapbox' style='position:absolute;right:60px;top:60px;width:960px;height:900px'>{map_svg(s, 960, 900)}</div>"""


def _visible(s, state):
    n = len(s["items"])
    return n if state is None else state


def scene_timeline(s, v, state):
    items = s["items"]
    shown = _visible(s, state)
    if v:
        rows = []
        for i, it in enumerate(items):
            on, cur = i < shown, i == shown - 1
            rows.append(f"""<div class='{_new(cur)}' style='display:flex;gap:30px;align-items:flex-start;opacity:{1 if on else .18};margin-bottom:24px'>
              <div style='min-width:200px;text-align:right;font-weight:800;font-size:42px;color:{COLORS['gold'] if cur else COLORS['text']}'>{e(it['date'])}</div>
              <div class='badge' style='width:18px;height:18px;border-radius:50%;margin-top:16px;background:{COLORS['gold'] if cur else COLORS['muted']}'></div>
              <div style='font-size:36px;line-height:1.25;font-weight:{700 if cur else 500}'>{e(it['text'])}</div></div>""")
        return f"<div class='stage' style='display:flex;flex-direction:column;justify-content:center'><h2 style='text-align:center;margin-bottom:40px;font-size:54px'>{e(s.get('heading', ''))}</h2>{''.join(rows)}</div>"
    n = len(items)
    cols = []
    for i, it in enumerate(items):
        on, cur = i < shown, i == shown - 1
        cols.append(f"""<div class='{_new(cur)}' style='flex:1;opacity:{1 if on else .16};position:relative;padding-top:70px'>
          <div class='badge' style='position:absolute;top:18px;left:0;width:28px;height:28px;border-radius:50%;background:{COLORS['gold'] if cur else COLORS['text']}'></div>
          <div style='font-weight:800;font-size:{52 if n <= 5 else 42}px;color:{COLORS['gold'] if cur else COLORS['text']}'>{e(it['date'])}</div>
          <div style='font-size:{32 if n <= 5 else 27}px;line-height:1.3;margin-top:14px;padding-right:30px;font-weight:{600 if cur else 400}'>{e(it['text'])}</div></div>""")
    return f"""<div class='stage' style='display:flex;flex-direction:column;justify-content:center'><div class='kicker'>{e(s.get('kicker', 'Timeline'))}</div><h2 style='margin-top:16px'>{e(s.get('heading', ''))}</h2>
      <div style='position:relative;margin-top:90px'><div class='line' style='position:absolute;top:31px;left:0;right:0;height:3px;background:#3a4856'></div>
      <div style='display:flex'>{''.join(cols)}</div></div></div>"""


def scene_points(s, v, state):
    shown = _visible(s, state)
    rows = []
    for i, it in enumerate(s["items"]):
        on, cur = i < shown, i == shown - 1
        rows.append(f"""<div class='{_new(cur)}' style='display:flex;gap:28px;align-items:flex-start;opacity:{1 if on else .14};margin-bottom:{26 if v else 34}px'>
          <div class='badge' style='min-width:62px;height:62px;border-radius:14px;background:{COLORS['gold'] if cur else COLORS['land']};color:{COLORS['bg'] if cur else COLORS['text']};font-weight:800;font-size:32px;display:flex;align-items:center;justify-content:center'>{i + 1}</div>
          <div style='font-size:{38 if v else 46}px;line-height:1.3;font-weight:{700 if cur else 500};padding-top:6px;text-shadow:0 3px 18px rgba(0,0,0,.6)'>{e(it)}</div></div>""")
    return f"""<div class='stage' style='display:flex;flex-direction:column;justify-content:center'><div class='kicker'>{e(s.get('kicker', ''))}</div>
      <h2 style='margin:16px 0 {40 if v else 54}px'>{e(s.get('heading', ''))}</h2>{''.join(rows)}</div>"""


def scene_stat(s, v, state):
    val = str(s["value"])
    if re.fullmatch(r"\d{1,6}", val):
        to = int(val)
        frm = 0 if to <= 100 else int(to * 0.97)
        value = f"<span class='count' style='--from:{frm};--to:{to};--n:{to}'></span>"
    else:
        value = e(val)
    return f"""<div class='stage' style='display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center'>
      <div class='kicker'>{e(s.get('kicker', ''))}</div>
      <div style='font-size:{170 if v else 240}px;font-weight:800;letter-spacing:-.04em;color:{COLORS.get(s.get('color', 'gold'), s.get('color'))};margin-top:20px;line-height:1;text-shadow:0 10px 60px rgba(0,0,0,.5)'>{value}</div>
      <div style='font-size:{46 if v else 56}px;font-weight:700;margin-top:30px;max-width:1300px;line-height:1.2'>{e(s.get('label', ''))}</div>
      <div style='font-size:{32 if v else 34}px;margin-top:20px;max-width:1200px;line-height:1.35;color:#d3dbe2'>{e(s.get('detail', ''))}</div></div>"""


def scene_quote(s, v, state):
    return f"""<div class='stage' style='display:flex;flex-direction:column;justify-content:center;{'' if v else 'padding:0 120px;'}'>
      <div style='font-size:220px;line-height:.6;color:{COLORS['gold']};font-weight:800'>“</div>
      <div style='font-size:{48 if v else 62}px;line-height:1.3;font-weight:700;text-shadow:0 4px 30px rgba(0,0,0,.6)'>{e(s['text'])}</div>
      <div style='font-size:{34 if v else 32}px;margin-top:40px;color:{COLORS['gold']};font-weight:700'>— {e(s.get('who', ''))}</div></div>"""


def scene_text(s, v, state):
    return f"""<div class='stage' style='display:flex;flex-direction:column;justify-content:center'>
      <div class='kicker'>{e(s.get('kicker', ''))}</div>
      <h2 style='margin-top:18px;font-size:{70 if v else 86}px;max-width:1400px'>{e(s.get('heading', ''))}</h2>
      <div class='line' style='width:160px;height:6px;background:{COLORS['gold']};margin-top:30px'></div>
      <div style='font-size:{40 if v else 42}px;line-height:1.45;margin-top:30px;max-width:1350px;color:#dfe6ec;text-shadow:0 3px 18px rgba(0,0,0,.6)'>{e(s.get('body', ''))}</div></div>"""


_WORLD = None


def _world():
    global _WORLD
    if _WORLD is None:
        _WORLD = json.load(open(HERE / "data" / "world.geojson"))
    return _WORLD


def _merc(lon, lat):
    lat = max(-80.0, min(80.0, lat))
    return lon, math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))


def world_svg(s, W, H):
    """A full-frame world map (Mercator, cropped to s['focus'] = lon0, lat0, lon1, lat1 and scaled to cover the frame).
    highlight: {country: colour name}; markers: [{lon, lat, label, color}]; arcs: [{from: [lon, lat], to: [lon, lat]}];
    regions: {Myanmar state/region: colour name} draws Myanmar's internal borders and fills the named ones."""
    C = COLORS
    pal = {"gold": C["gold"], "red": "#ef4b4b", "teal": "#3ad1c1", "blue": "#58a6ff", "white": "#ffffff"}
    lon0, lat0, lon1, lat1 = s.get("focus") or (-170, -56, 190, 76)
    x0, y0 = _merc(lon0, lat0)
    x1, y1 = _merc(lon1, lat1)
    k = min(W / (x1 - x0), H / (y1 - y0))  # the whole focus area is in frame; the rest of the world fills around it
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2

    def P(lon, lat):
        x, y = _merc(lon, lat)
        return W / 2 + (x - cx) * k, H / 2 - (y - cy) * k

    hl = s.get("highlight", {})
    order = {n: i for i, n in enumerate(hl)}
    base, top = [], []
    for f in _world()["features"]:
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        d = "".join("M" + "L".join("%.1f,%.1f" % P(*c) for c in ring) + "Z" for poly in polys for ring in poly)
        n = f["properties"]["name"]
        if n in hl:
            col = pal.get(hl[n], hl[n])
            top.append(f"<path class='whl' style='--d:{.25 + order[n] * s.get('stagger', .06):.2f}s;--c:{col}' d='{d}' fill='{col}' "
                       f"stroke='#0b1520' stroke-width='1.2'/>")
        else:
            base.append(f"<path d='{d}' fill='#3a4d66' stroke='#5a6f8a' stroke-width='1'/>")
    if s.get("regions") is not None:   # Myanmar's states and regions on top: named ones filled, the rest outlined
        rg = s["regions"]
        for f in json.load(open(HERE / "data" / "myanmar_regions.geojson"))["features"]:
            g = f["geometry"]
            polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
            d = "".join("M" + "L".join("%.1f,%.1f" % P(*c) for c in ring) + "Z" for poly in polys for ring in poly)
            n = f["properties"]["name"]
            if n in rg:
                col = pal.get(rg[n], rg[n])
                top.append(f"<path class='whl' style='--d:{.35 + list(rg).index(n) * .25:.2f}s;--c:{col}' d='{d}' fill='{col}' "
                           f"stroke='#0b1520' stroke-width='2'/>")
            else:
                top.append(f"<path d='{d}' fill='none' stroke='rgba(11,21,32,.55)' stroke-width='1.5'/>")
    arcs = []
    for i, a in enumerate(s.get("arcs", [])):
        (ax, ay), (bx, by) = P(*a["from"]), P(*a["to"])
        mx, my = (ax + bx) / 2, (ay + by) / 2 - abs(bx - ax) * .28 - 40
        col = pal.get(a.get("color", "gold"), a.get("color") if s.get("hex") else C["gold"])   # "hex": any CSS colour (G4)
        if "at" in a:   # timed arc: draws at "at" seconds from the scene start, in every segment (G6)
            st_ = f"animation:wdraw 1.6s cubic-bezier(.5,0,.3,1) {float(a['at']) - CTX.get('t0', 0):.3f}s both"
        else:
            st_ = f"--d:{.6 + i * .5:.2f}s"
        arcs.append(f"<path class='{'warct' if 'at' in a else 'warc'}' style='{st_}' d='M{ax:.1f},{ay:.1f} Q{mx:.1f},{my:.1f} {bx:.1f},{by:.1f}' "
                    f"fill='none' stroke='{col}' stroke-width='6' stroke-linecap='round' pathLength='1'/>")
    marks = []
    fs = 40 if W < H else 34
    for i, m in enumerate(s.get("markers", [])):
        x, y = P(m["lon"], m["lat"])
        col = pal.get(m.get("color", "gold"), m.get("color") if s.get("hex") else C["gold"])
        r = m.get("r", 11)
        dx = m.get("dx", 18)
        anchor = "end" if dx < 0 else "start"
        lab = (f"<text x='{x + dx:.1f}' y='{y + m.get('dy', 12):.1f}' text-anchor='{anchor}' class='wlab'>{e(m['label'])}</text>"
               if m.get("label") else "")
        if "at" in m:   # timed marker (G6)
            mst = (f"animation:wmk .6s cubic-bezier(.2,.9,.3,1.4) {float(m['at']) - CTX.get('t0', 0):.3f}s both;"
                   "transform-box:fill-box;transform-origin:center")
            mcls = "wmkt"
        else:
            mst, mcls = f"--d:{.4 + i * s.get('mstagger', .25):.2f}s", "wmk"
        marks.append(f"<g class='{mcls}' style='{mst}'><circle class='wpulse' cx='{x:.1f}' cy='{y:.1f}' r='{r}' "
                     f"fill='none' stroke='{col}' stroke-width='3'/><circle cx='{x:.1f}' cy='{y:.1f}' r='{r}' fill='{col}' "
                     f"stroke='#0b1520' stroke-width='3'/>{lab}</g>")
    for lb in s.get("labels") or []:   # country or region names: text only (G6)
        x, y = P(lb["lon"], lb["lat"])
        col = pal.get(lb.get("color", "white"), lb.get("color", "#fff"))
        st_ = f"fill:{col};font-size:{lb.get('size', fs)}px;letter-spacing:{lb.get('spacing', 0)}px"
        if "at" in lb:
            st_ += f";animation:wmk .6s ease {float(lb['at']) - CTX.get('t0', 0):.3f}s both;transform-box:fill-box;transform-origin:center"
        marks.append(f"<text x='{x:.1f}' y='{y:.1f}' text-anchor='middle' class='wlab' style='{st_}'>{e(lb['text'])}</text>")
    for st in s.get("stamps") or []:   # small chips on the map, e.g. "opium monopoly" (G4)
        x, y = P(st["lon"], st["lat"])
        fs_ = st.get("size", 24)
        w_ = len(st["text"]) * fs_ * .56 + 28
        sst = (f"animation:wmk .6s cubic-bezier(.2,.9,.3,1.4) {float(st.get('at', .5)) - CTX.get('t0', 0):.3f}s both;"
               "transform-box:fill-box;transform-origin:center")
        marks.append(f"<g style='{sst}'><rect x='{x - w_ / 2:.1f}' y='{y - fs_ * .9:.1f}' width='{w_:.1f}' height='{fs_ * 1.5:.1f}' rx='{fs_ * .5:.0f}' "
                     f"fill='rgba(14,18,24,.88)' stroke='{pal.get(st.get('color', 'gold'), st.get('color', C['gold']))}' stroke-width='2.5'/>"
                     f"<text x='{x:.1f}' y='{y + fs_ * .28:.1f}' text-anchor='middle' style='font-family:Fredoka,Inter,sans-serif;font-weight:700;"
                     f"font-size:{fs_}px;fill:#fff'>{e(st['text'])}</text></g>")
    return (f"<svg viewBox='0 0 {W} {H}' width='{W}' height='{H}' xmlns='http://www.w3.org/2000/svg'>"
            f"<style>.wlab{{font-family:Lilita,InterDisplay,Inter,sans-serif;font-size:{fs}px;fill:#fff;paint-order:stroke;"
            f"stroke:#0b1520;stroke-width:9px;stroke-linejoin:round}}</style>"
            f"<defs><radialGradient id='wsea' cx='50%' cy='45%' r='75%'><stop offset='0' stop-color='#1c3a5c'/><stop offset='1' stop-color='#0c1c30'/></radialGradient></defs><rect width='{W}' height='{H}' fill='url(#wsea)'/>{''.join(base)}{''.join(top)}{''.join(arcs)}{''.join(marks)}</svg>")


def scene_world(s, v, state):
    """A full-screen world map with highlighted countries, glowing markers and flight arcs, plus the small view label."""
    W, H = (1080, 1920) if v else (1920, 1080)
    sc = dict(s)
    if v and s.get("focus_v"):
        sc["focus"] = s["focus_v"]
    go = bool(CTX.get("new") or CTX.get("enter"))
    css_ = f"""<style>
.world {{ position:absolute; inset:0; overflow:hidden; }}
.world svg {{ display:block; transform-origin:{s.get('zoom_origin', '50% 50%')};
  animation: wz calc(var(--sd) * 1s) linear both; animation-delay: calc(var(--t0) * -1s); }}
@keyframes wz {{ from {{ transform: scale(1.0); }} to {{ transform: scale({s.get('zoom', 1.08)}); }} }}
.whl {{ filter: drop-shadow(0 0 10px var(--c)); }}
.go .whl {{ animation: whl .9s cubic-bezier(.2,.8,.2,1) both; animation-delay: var(--d); }}
@keyframes whl {{ from {{ fill-opacity:0; filter:none; }} }}
.warc, .warct {{ stroke-dasharray: 1; stroke-dashoffset: 0; filter: drop-shadow(0 0 8px rgba(255,210,63,.8)); }}
.go .warc {{ animation: wdraw 1.6s cubic-bezier(.5,0,.3,1) both; animation-delay: var(--d); }}
@keyframes wdraw {{ from {{ stroke-dashoffset: 1; }} }}
.go .wmk {{ animation: wmk .6s cubic-bezier(.2,.9,.3,1.4) both; animation-delay: var(--d); transform-box: fill-box; transform-origin: center; }}
@keyframes wmk {{ from {{ opacity:0; transform: scale(.2); }} }}
.wpulse {{ transform-box: fill-box; transform-origin: center; animation: wpl 1.8s ease-out infinite; }}
@keyframes wpl {{ from {{ transform: scale(1); opacity:.9; }} to {{ transform: scale(3.2); opacity:0; }} }}
.wshade {{ position:absolute; inset:0; background: linear-gradient(180deg, rgba(0,0,0,.45) 0%, rgba(0,0,0,0) 24%),
  linear-gradient(0deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,0) 32%); }}
</style>"""
    return css_ + f"<div class='world{' go' if go else ''}'>{world_svg(sc, W, H)}</div><div class='wshade'></div>" + scene_view(s, v, state)


def scene_view(s, v, state):
    """Ep10 style: the photo is the scene. Only a small place label sits in the top corner; subtitles go on the photo."""
    C = COLORS
    go = bool(CTX.get("new") or CTX.get("enter"))
    title = "".join(f"<b>{e(w)}</b>" if i % 2 else e(w) for i, w in enumerate(s.get("title", "").split("*")))
    kick = f"<div class='vk'>{e(s['kicker'])}</div>" if s.get("kicker") else ""
    val = f"<div class='vv'>{e(s['value'])}</div>" if s.get("value") else ""
    pos = "top:205px;left:0;right:0;align-items:center;text-align:center" if v else "top:92px;left:64px;align-items:flex-start"
    return f"""<style>
.vl {{ position:absolute; {pos}; display:flex; flex-direction:column; z-index:3; }}
.vk {{ font-family:Fredoka,Inter,MM,sans-serif; font-weight:700; font-size:{30 if v else 26}px; letter-spacing:.16em; text-transform:uppercase;
  color:{C['gold']}; text-shadow:0 2px 10px rgba(0,0,0,.9); }}
.vt {{ font-family:Lilita,InterDisplay,Inter,MM,sans-serif; font-size:{s.get('size', 74 if v else 64)}px; line-height:1.02; color:#fff;
  max-width:{960 if v else 1000}px; text-shadow:0 4px 22px rgba(0,0,0,.85), 0 2px 4px rgba(0,0,0,.6); margin-top:4px; }}
.vt b {{ font-weight:400; color:{C['gold']}; }}
.vv {{ font-family:Lilita,InterDisplay,Inter,sans-serif; font-size:{120 if v else 110}px; line-height:.95; color:{C['gold']};
  text-shadow:0 6px 30px rgba(0,0,0,.8), 0 3px 0 rgba(0,0,0,.4); }}
.go .vl > * {{ animation:vin .7s cubic-bezier(.2,.8,.2,1) both; }}
.go .vl > *:nth-child(2) {{ animation-delay:.12s; }} .go .vl > *:nth-child(3) {{ animation-delay:.24s; }}
@keyframes vin {{ from {{ opacity:0; transform:translate{'Y' if v else 'X'}(-30px); }} }}
</style><div class='vl{' go' if go else ''}'>{kick}{val}<div class='vt'>{title}</div></div>"""


def scene_image(s, v, state):
    return f"""<div class='stage imgcap' style='top:auto !important'><div class='kicker'>{e(s.get('kicker', ''))}</div>
        <h2 style='font-size:{52 if v else 58}px;margin-top:12px'>{e(s.get('caption', ''))}</h2>
        <div style='font-size:{28 if v else 28}px;margin-top:14px;color:{COLORS['muted']}'>{e(s.get('detail', ''))}</div></div>"""


def scene_endcard(s, v, state):
    if s.get("slots") and not v:   # G14: empty framed areas for YouTube's end-screen elements (video, playlist)
        return _endcard_slots(s)
    return f"""<div class='stage' style='display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center'>
      <div class='kicker'>{e(s.get('kicker', 'Watch the full story'))}</div>
      <h1 style='font-size:{96 if v else 108}px;margin-top:30px;max-width:1300px'>{e(s.get('title', ''))}</h1>
      <div style='margin-top:50px;font-size:{40 if v else 38}px;font-weight:800;color:#111;background:{COLORS['gold']};padding:18px 40px;border-radius:60px'>{e(s.get('cta', 'Full video on YouTube'))}</div></div>"""


def _endcard_slots(s):
    C = COLORS
    title = "".join(f"<b>{e(w)}</b>" if i % 2 else e(w) for i, w in enumerate(s.get("title", "").split("*")))
    sl = s.get("slots") if isinstance(s.get("slots"), dict) else {}
    tag = s.get("tag")
    tagh = ""
    if tag:
        import evidence as EV
        tagh = f"<div class='ectag'>{EV.tag_html(tag['tag'])}<span>{e(tag.get('text', ''))}</span></div>"
    if "short" in sl:   # G16 (ep18): one long video (16:9) + one Short (a portrait 9:16 slot); no playlist slot
        slots = (f"<div class='ecs' style='left:1000px;top:200px;width:560px;height:315px'><span><b>▶</b>{e(sl.get('video', 'Next video'))}</span></div>"
                 f"<div class='ecs' style='left:1600px;top:160px;width:220px;height:391px'><span><b>▶</b>Short<br>{e(sl['short'])}</span></div>")
    else:
        slots = (f"<div class='ecs' style='left:1100px;top:170px;width:700px;height:394px'><span><b>▶</b>{e(sl.get('video', 'Next video'))}</span></div>"
                 f"\n<div class='ecs' style='left:1100px;top:590px;width:700px;height:130px'><span><b>☰</b>{e(sl.get('playlist', 'Playlist'))}</span></div>")
    return f"""<style>
.ecl {{ position:absolute; left:110px; top:180px; width:820px; display:flex; flex-direction:column; gap:26px; }}
.eck {{ font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:30px; letter-spacing:.12em; text-transform:uppercase; color:{C['gold']}; }}
.ect {{ font-family:Lilita,Fredoka,MM,sans-serif; font-size:96px; line-height:1.02; color:#fff; text-shadow:0 6px 30px rgba(0,0,0,.6); }}
.ect b {{ font-weight:400; color:{C['gold']}; }}
.ecc {{ align-self:flex-start; font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:34px; color:#111; background:{C['gold']};
  padding:14px 34px; border-radius:60px; }}
.ectag {{ display:flex; align-items:center; gap:14px; font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:28px; color:#e8ece9; }}
.ectag .evtag {{ display:inline-flex; align-items:center; gap:10px; background:var(--c); color:var(--k); font-family:Inter,sans-serif; font-weight:800;
  font-size:24px; letter-spacing:.07em; padding:8px 16px 8px 12px; border-radius:40px; }}
.ectag .evtag i {{ width:10px; height:10px; border-radius:50%; background:var(--k); }}
.ecs {{ position:absolute; border:4px dashed rgba(255,255,255,.55); border-radius:18px; background:rgba(255,255,255,.04); display:flex; align-items:flex-end;
  padding:14px 20px; font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:26px; color:rgba(255,255,255,.75); }}
.ecs b {{ color:{C['gold']}; font-weight:700; margin-right:10px; }}
.go .ecl > * {{ animation:sfu2 .7s cubic-bezier(.2,.8,.2,1) both; }} .go .ecl > *:nth-child(2) {{ animation-delay:.12s; }}
.go .ecl > *:nth-child(3) {{ animation-delay:.24s; }} .go .ecl > *:nth-child(4) {{ animation-delay:.36s; }}
.go .ecs {{ animation:sfu2 .7s .4s cubic-bezier(.2,.8,.2,1) both; }}
@keyframes sfu2 {{ from {{ opacity:0; transform:translateY(26px); }} }}
</style><div class='{"go" if CTX.get("enter") else ""}'><div class='ecl'><div class='eck'>{e(s.get('kicker', ''))}</div><div class='ect'>{title}</div>
{tagh}<div class='ecc'>{e(s.get('cta', ''))}</div></div>
{slots}</div>"""


def _blocks_html(b, v):
    """G16: unscaled schematic blocks, e.g. a small 'formal economy' beside a much larger 'methamphetamine business'."""
    C = COLORS
    cells = []
    for i, k in enumerate(b["blocks"]):
        w, h = k.get("w", 160), k.get("h", 120)
        col = C.get(k.get("color", "grey"), k.get("color", "#8C98A4"))
        cells.append(f"<div class='sblk fu' style='--d:{.3 + i * .6:.2f}s'><div style='width:{w}px;height:{h}px;background:{col};border-radius:10px;"
                     f"box-shadow:0 14px 40px rgba(0,0,0,.45), inset 0 0 0 3px rgba(255,255,255,.18)'></div>"
                     f"<div class='sblkl'>{e(k['label'])}</div></div>")
    note = f"<div class='sblkn fu' style='--d:{.4 + len(cells) * .6:.2f}s'>{e(b.get('note', 'schematic · not to scale'))}</div>"
    return (f"<style>.sblks {{ display:flex; align-items:flex-end; gap:{40 if v else 60}px; margin-top:{24 if v else 30}px; }}"
            f".sblk {{ display:flex; flex-direction:column; align-items:center; gap:12px; }}"
            f".sblkl {{ font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:{30 if v else 30}px; color:#eef1f4; text-align:center; max-width:420px; "
            f"text-shadow:0 3px 12px rgba(0,0,0,.85); line-height:1.15; }}"
            f".sblkn {{ font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:{26 if v else 24}px; letter-spacing:.08em; text-transform:uppercase; "
            f"color:{C['muted']}; margin-top:14px; }}</style><div class='sblks'>{''.join(cells)}</div>{note}")


def scene_phone(s, v, state):
    """A phone screen showing an incoming call or threatening messages."""
    msgs = s.get("messages", [])
    shown = len(msgs) if state is None else state
    bubbles = []
    for i, m in enumerate(msgs):
        cur = i == shown - 1
        newb = cur and CTX.get("new") and not m.get("me")
        anim = " newb" if newb else (" newi" if cur and CTX.get("new") else "")
        b = (f"<div class='{anim}' style='align-self:{'flex-end' if m.get('me') else 'flex-start'};max-width:82%;margin-top:22px;padding:22px 28px;border-radius:26px;"
             f"background:{'#2f6fd6' if m.get('me') else '#2a3542'};font-size:30px;line-height:1.35;opacity:{1 if i < shown else 0}'>{e(m['text'])}</div>")
        if newb:
            b = f"<div style='position:relative;display:flex;flex-direction:column'><div class='typing'><i></i><i></i><i></i></div>{b}</div>"
        bubbles.append(b)
    call, ringing = "", s.get("caller") and not msgs
    if s.get("caller"):
        call = f"""<div style='text-align:center;margin-top:60px'><div style='font-size:26px;color:{COLORS['muted']}'>{e(s.get('call_label', 'Incoming call'))}</div>
          <div style='font-size:46px;font-weight:700;margin-top:14px'>{e(s['caller'])}</div>
          <div style='display:flex;justify-content:center;gap:120px;margin-top:{300 if not msgs else 40}px'>
            <div style='width:110px;height:110px;border-radius:50%;background:{COLORS['red']}'></div>
            <div class='{'answer' if ringing else ''}' style='width:110px;height:110px;border-radius:50%;background:{COLORS['green']}'></div></div></div>"""
    phone = f"""<div class='{'shaking' if ringing else ''}' style='width:560px;height:1000px;border-radius:70px;background:linear-gradient(180deg,#0f151c,#0a0e13);border:14px solid #2c3742;box-shadow:0 40px 140px rgba(0,0,0,.75), 0 0 80px rgba(232,176,75,.08);
        padding:70px 34px 40px;display:flex;flex-direction:column;overflow:hidden'>
        <div style='width:160px;height:34px;border-radius:20px;background:#000;align-self:center;margin-top:-50px'></div>
        {call}<div style='display:flex;flex-direction:column;margin-top:20px'>{''.join(bubbles)}</div></div>"""
    if v:
        return f"<div style='position:absolute;top:290px;left:0;right:0;display:flex;justify-content:center;transform:scale(.78);transform-origin:top center'><div class='phonewrap'>{phone}</div></div>"
    return f"""<div class='col' style='position:absolute;left:110px;top:0;bottom:0;width:760px;display:flex;flex-direction:column;justify-content:center'>
        <div class='kicker'>{e(s.get('kicker', ''))}</div><h2 style='margin-top:18px'>{e(s.get('heading', ''))}</h2>
        <div class='muted' style='font-size:32px;line-height:1.4;margin-top:24px'>{e(s.get('caption', ''))}</div></div>
      <div class='phonewrap' style='position:absolute;right:200px;top:40px'>{phone}</div>"""


def scene_flow(s, v, state):
    """Boxes connected by arrows, e.g. Junta -> Family -> Activist."""
    shown = len(s["items"]) if state is None else state
    boxes = []
    for i, it in enumerate(s["items"]):
        on, cur = i < shown, i == shown - 1
        col = COLORS.get(it.get("color", ""), it.get("color")) or ("#2a3846")
        boxes.append(f"""<div class='{_new(cur).strip()} badge' style='opacity:{1 if on else .12};flex:1;background:{COLORS['panel']};border:3px solid {COLORS['gold'] if cur else col};border-radius:24px;
            padding:{(12 if s.get('art') else 20) if v else (26 if s.get('art') else 38)}px;text-align:center'>
            <div style='font-size:{36 if v else 46}px;font-weight:800'>{e(it['title'])}</div>
            <div class='muted' style='font-size:{28 if v else 29}px;margin-top:12px;line-height:1.3'>{e(it.get('text', ''))}</div></div>""")
        if i < len(s["items"]) - 1:
            arrow = "↓" if v else "→"
            na = _new(i + 2 == shown)
            boxes.append(f"<div class='{na}' style='opacity:{1 if i + 1 < shown else .12};font-size:{36 if v else 80}px;line-height:1.1;color:{COLORS['gold']};text-align:center;padding:{'0' if v else '0 22px'};align-self:center'>{arrow}</div>")
    direction = "column" if v else "row"
    art_html = ""
    if s.get("art"):
        hh = 170 if v else 400
        svg = ART[s["art"]["name"]]().replace("viewBox='0 0 600 600'", "viewBox='0 60 600 480' preserveAspectRatio='xMidYMid meet'")
        art_html = (f"<div class='artwrap' style='height:{hh}px;margin:{'0 0 10px' if v else '6px 0 10px'};display:flex;justify-content:center'>"
                    f"<div style='width:{hh * 1.25:.0f}px;height:{hh}px'>{svg}</div></div>")
    return f"""<div class='stage' style='display:flex;flex-direction:column;justify-content:center'>
      <div class='kicker' style='{'text-align:center' if v else ''}'>{e(s.get('kicker', ''))}</div>
      <h2 style='margin:16px 0 {30 if v else (30 if s.get('art') else 70)}px;{'text-align:center;font-size:54px' if v else ''}'>{e(s.get('heading', ''))}</h2>
      {art_html}
      <div style='display:flex;flex-direction:{direction};align-items:stretch'>{''.join(boxes)}</div></div>"""


def thumbnail_form(t):
    """Ep08 style: a tilted vintage photo beside a paper 'royal register' form whose surname line is stamped NONE."""
    src = t["bg"]["src"]
    head = e(t.get("headline", "")).split("|")
    rows = "".join(f"<div class='fr'><span class='fl'>{e(a)}:</span><span class='fv'>{e(b)}</span></div>" for a, b in t.get("form_rows", []))
    body = f"""<style>
.tf-bg {{ position:absolute; inset:0; background:radial-gradient(circle at 30% 40%, #8c1c22 0%, #5a0d12 45%, #2a0507 100%); }}
.tf-bg::after {{ content:''; position:absolute; inset:0; opacity:.16;
  background:repeating-linear-gradient(45deg, #f2c14e 0 2px, transparent 2px 46px), repeating-linear-gradient(-45deg, #f2c14e 0 2px, transparent 2px 46px); }}
.tf-photo {{ position:absolute; left:70px; top:120px; width:640px; height:840px; background:#f6efe0; padding:22px 22px 96px; transform:rotate(-4deg);
  box-shadow:0 30px 80px rgba(0,0,0,.65); }}
.tf-photo div {{ width:100%; height:100%; background:url("file://{src}") {t.get('photo_pos', 'center 25%')}/{t.get('photo_size', 'cover')} no-repeat; filter:sepia(.55) contrast(1.15) brightness(1.02); }}
.tf-photo span {{ position:absolute; left:0; right:0; bottom:18px; text-align:center; font-family:Caveat,cursive; font-weight:700; font-size:58px; color:#3a2412; }}
.tf-h {{ position:absolute; left:780px; right:50px; top:40px; font-family:Lilita,sans-serif; line-height:.98; text-shadow:0 8px 0 rgba(0,0,0,.35), 0 12px 40px rgba(0,0,0,.6); }}
.tf-h b {{ display:block; font-weight:400; font-size:168px; color:#ffd23f; letter-spacing:.01em; text-transform:uppercase; }}
.tf-h i {{ display:block; font-style:normal; font-size:96px; color:#fff; }}
.tf-form {{ position:absolute; left:820px; top:462px; width:1010px; height:520px; background:#f3e7c9; transform:rotate(2.2deg); border-radius:8px;
  box-shadow:0 30px 80px rgba(0,0,0,.6); padding:30px 50px; box-sizing:border-box;
  background-image:linear-gradient(#f3e7c9 0 0), repeating-linear-gradient(transparent 0 98px, rgba(120,80,40,.18) 98px 100px); }}
.tf-form .ft {{ font-family:Fredoka,sans-serif; font-weight:700; font-size:34px; letter-spacing:.18em; text-transform:uppercase; color:#8c1c22;
  border-bottom:4px solid #8c1c22; padding-bottom:10px; margin-bottom:14px; }}
.fr {{ display:flex; align-items:baseline; gap:22px; height:88px; border-bottom:2px dashed rgba(120,80,40,.35); }}
.fl {{ font-family:Fredoka,sans-serif; font-weight:700; font-size:40px; color:#7a5a3a; width:230px; flex:none; }}
.fv {{ font-family:Lilita,sans-serif; font-size:66px; color:#1d140c; }}
.fr.sur .fl {{ color:#8c1c22; }}
.tf-stamp {{ position:absolute; left:1270px; top:780px; transform:rotate(-13deg); border:12px solid #d0142c; border-radius:22px; padding:2px 34px 8px;
  color:#d0142c; display:flex; align-items:center; gap:26px; opacity:.93; mix-blend-mode:multiply; }}
.tf-stamp b {{ font-family:Lilita,sans-serif; font-weight:400; font-size:150px; line-height:1; letter-spacing:.04em; }}
.tf-stamp i {{ font-family:MM,sans-serif; font-style:normal; font-weight:700; font-size:84px; line-height:1.5; }}
</style>
<div class='tf-bg'></div>
<div class='tf-photo'><div></div><span>{e(t.get('caption', 'Thibaw, the last king'))}</span></div>
<div class='tf-h'><b>{head[0]}</b><i>{head[1] if len(head) > 1 else ''}</i></div>
<div class='tf-form'><div class='ft'>{e(t.get('form_title', ''))}</div>{rows}<div class='fr sur'><span class='fl'>Surname:</span><span class='fv'></span></div></div>
<div class='tf-stamp'><b>{e(t.get('stamp', 'NONE'))}</b><i>{e(t.get('stamp_my', ''))}</i></div>"""
    return page("h", body, brand=False, bg=None, shade="transparent")


def thumbnail_measure(t):
    """Ep09 style: "page vs you". A stone page in an arched shrine frame, a height marker, and a human silhouette for scale."""
    src = t["photo"]
    head = e(t.get("headline", "")).split("|")
    you = ("<svg viewBox='0 0 100 330' width='262' height='864'><circle cx='50' cy='22' r='20' fill='#fff'/>"
           "<path fill='#fff' d='M50 46 C30 46 18 56 16 76 L10 170 C9 178 20 180 22 172 L30 100 L32 180 L28 322 C28 330 46 330 46 322 "
           "L50 200 L54 322 C54 330 72 330 72 322 L68 180 L70 100 L78 172 C80 180 91 178 90 170 L84 76 C82 56 70 46 50 46Z'/></svg>")
    body = f"""<style>
.tm-shade {{ position:absolute; inset:0; background:linear-gradient(90deg, rgba(8,10,14,.94) 0%, rgba(8,10,14,.82) 42%, rgba(8,10,14,.35) 100%); }}
.tm-k {{ position:absolute; left:70px; top:190px; font-family:Fredoka,sans-serif; font-weight:700; font-size:44px; color:#111; background:#ffd23f;
  padding:8px 26px; border-radius:12px; text-transform:uppercase; letter-spacing:.04em; }}
.tm-h {{ position:absolute; left:66px; top:290px; width:900px; font-family:Lilita,sans-serif; line-height:.95; text-shadow:0 8px 0 rgba(0,0,0,.4), 0 14px 50px rgba(0,0,0,.7); }}
.tm-h b {{ display:block; font-weight:400; font-size:160px; color:#ffd23f; text-transform:uppercase; }}
.tm-h i {{ display:block; font-style:normal; font-size:104px; color:#fff; text-transform:uppercase; margin-top:14px; }}
.tm-slab {{ position:absolute; left:1010px; top:170px; width:585px; height:780px; padding:18px; box-sizing:border-box; background:#fbf8f1;
  border-radius:300px 300px 14px 14px; box-shadow:0 30px 90px rgba(0,0,0,.7), inset 0 0 0 4px #e5dccb; }}
.tm-slab div {{ width:100%; height:100%; border-radius:282px 282px 6px 6px; background:url("file://{src}") center 30%/cover no-repeat; filter:contrast(1.15) brightness(1.05); }}
.tm-tag {{ position:absolute; left:1110px; top:880px; width:385px; text-align:center; font-family:Lilita,sans-serif; font-size:52px; color:#111;
  background:#ffd23f; border-radius:12px; padding:6px 0; transform:rotate(-2deg); box-shadow:0 10px 30px rgba(0,0,0,.5); }}
.tm-mark {{ position:absolute; left:946px; top:170px; height:780px; width:6px; background:#ffd23f; border-radius:3px; }}
.tm-mark::before, .tm-mark::after {{ content:''; position:absolute; left:-17px; width:40px; height:6px; background:#ffd23f; border-radius:3px; }}
.tm-mark::before {{ top:0; }} .tm-mark::after {{ bottom:0; }}
.tm-mark span {{ position:absolute; top:50%; left:50%; transform:translate(-50%,-50%) rotate(-90deg); white-space:nowrap; font-family:Lilita,sans-serif;
  font-size:64px; color:#ffd23f; background:rgba(8,10,14,.92); padding:0 18px; }}
.tm-you {{ position:absolute; left:1630px; top:86px; opacity:.92; filter:drop-shadow(0 16px 40px rgba(0,0,0,.7)); }}
.tm-you span {{ position:absolute; left:0; right:0; top:330px; text-align:center; font-family:Lilita,sans-serif; font-size:58px; color:#111; }}
</style>
<div class='tm-shade'></div>
<div class='tm-k'>{e(t.get('kicker', ''))}</div>
<div class='tm-h'><b>{head[0]}</b><i>{head[1] if len(head) > 1 else ''}</i></div>
<div class='tm-mark'><span>{e(t.get('mark', ''))}</span></div>
<div class='tm-slab'><div></div></div>
<div class='tm-tag'>{e(t.get('tag', ''))}</div>
<div class='tm-you'>{you}<span>{e(t.get('you', 'You'))}</span></div>"""
    return page("h", body, brand=False, bg=dict(t["bg"], dim=0.05), shade="transparent")


def thumbnail_mosaic(t):
    """Ep10 style: "has everything". Eight photo tiles, a gold Myanmar map in the middle, the headline on a dark band below."""
    tiles = t["tiles"][:8]
    head = e(t.get("headline", "")).split("|")
    grid = "".join(f"<div style=\"background:url('file://{p}') center/cover\"></div>" for p in tiles)
    regions = ["Kachin", "Sagaing", "Chin", "Shan", "Mandalay", "Magway", "Rakhine", "Kayah", "Bago", "Ayeyarwady", "Yangon",
               "Kayin", "Mon", "Tanintharyi"]
    mp = map_svg({"labels": False, "countries": False, "highlight": {r: COLORS["gold"] for r in regions}, "dim_others": False,
                  "neighbours": False, "focus": (92.0, 9.4, 101.4, 28.6)}, 430, 860)
    body = f"""<style>
.mz-grid {{ position:absolute; inset:0; display:grid; grid-template-columns:repeat(4,1fr); grid-template-rows:repeat(2,1fr); gap:8px; background:#0b0e12; }}
.mz-grid div {{ filter:saturate(1.25) contrast(1.08); }}
.mz-glow {{ position:absolute; left:960px; top:420px; width:900px; height:900px; transform:translate(-50%,-50%);
  background:radial-gradient(circle, rgba(8,10,14,.92) 0%, rgba(8,10,14,.7) 35%, rgba(8,10,14,0) 68%); }}
.mz-map {{ position:absolute; left:745px; top:-10px; filter:drop-shadow(0 0 26px rgba(255,210,63,.8)) drop-shadow(0 20px 50px rgba(0,0,0,.9)); }}
.mz-band {{ position:absolute; left:0; right:0; bottom:0; height:330px; background:linear-gradient(0deg, rgba(8,10,14,.97) 0%, rgba(8,10,14,.9) 62%, rgba(8,10,14,0) 100%); }}
.mz-h {{ position:absolute; left:0; right:0; bottom:46px; text-align:center; font-family:Lilita,sans-serif; line-height:.9; text-transform:uppercase;
  text-shadow:0 8px 0 rgba(0,0,0,.45), 0 14px 50px rgba(0,0,0,.8); }}
.mz-h i {{ font-style:normal; font-size:120px; color:#fff; margin-right:26px; }}
.mz-h b {{ font-weight:400; font-size:196px; color:#ffd23f; }}
.mz-tag {{ position:absolute; left:50%; top:34px; transform:translateX(-50%) rotate(-2deg); font-family:Lilita,sans-serif; font-size:50px; color:#111;
  background:#ffd23f; border-radius:12px; padding:4px 28px; box-shadow:0 10px 30px rgba(0,0,0,.6); white-space:nowrap; }}
</style>
<div class='mz-grid'>{grid}</div><div class='mz-glow'></div><div class='mz-map'>{mp}</div><div class='mz-band'></div>
<div class='mz-h'><i>{head[0]}</i><b>{head[1] if len(head) > 1 else ''}</b></div>
<div class='mz-tag'>{e(t.get('tag', ''))}</div>"""
    CTX.clear()
    return page("h", body, brand=False, bg=None, shade="transparent")


def thumbnail(t):
    if t.get("mosaic"):
        return thumbnail_mosaic(t)
    if t.get("form"):
        return thumbnail_form(t)
    if t.get("measure"):
        return thumbnail_measure(t)
    big = e(t["text"]).replace("|", "<br>")
    CTX.clear()
    if t.get("sagaing") or t.get("map"):
        mp = map_svg(t.get("map") or {"labels": False, "countries": False, "highlight": {"Sagaing": "red"}, "dim_others": True,
                                      "focus": (91.8, 20.6, 98.6, 27.8)}, 900, 1000)
        art = (f"<div style='position:absolute;right:20px;top:20px;width:900px;height:1000px'>{mp}</div>"
               f"<div style='position:absolute;right:150px;top:500px;width:500px;height:500px;border-radius:50%;mix-blend-mode:screen;opacity:.9;"
               f"background:radial-gradient(circle,#ffc061 0%,#ff8c1a 50%,rgba(227,38,47,.6) 100%)'></div>")
        body_extra = True
    elif t.get("faces"):
        n = len(t["faces"])
        gray = "filter:grayscale(1) contrast(1.2);" if THEME[0] == "cinema" else ""
        panels = "".join(
            f"<div style='flex:1;background:url(\"file://{f['photo']}\") {f.get('pos', 'center 15%')}/cover;{gray}"
            f"{'border-left:10px solid ' + COLORS['gold'] + ';' if i else ''}'></div>" for i, f in enumerate(t["faces"]))
        art = f"<div style='position:absolute;right:0;top:0;bottom:0;width:{560 * n}px;display:flex'>{panels}</div>"
    elif t.get("inset"):   # one framed portrait laid over the full background photo
        ins = t["inset"]
        w, h = ins.get("w", 560), ins.get("h", 620)
        art = (f"<div style='position:absolute;right:{ins.get('right', 90)}px;top:{ins.get('top', 230)}px;width:{w}px;height:{h}px;z-index:2;"
               f"background:url(\"file://{ins['photo']}\") {ins.get('pos', 'center 25%')}/cover;border:10px solid {COLORS['gold']};"
               f"border-radius:28px;box-shadow:0 30px 90px rgba(0,0,0,.75), 0 0 0 16px rgba(0,0,0,.25);transform:rotate({ins.get('rot', 2)}deg)'></div>")
    elif t.get("letters"):
        art = (f"<div style='position:absolute;right:40px;top:0;bottom:0;width:900px;display:flex;align-items:center;justify-content:center;"
               f"font-family:MM,sans-serif;font-size:{t.get('letter_size', 330)}px;line-height:1.1;color:{COLORS['gold']};text-align:center;"
               f"text-shadow:0 10px 60px rgba(0,0,0,.8)'>{e(t['letters'])}</div>")
    elif t.get("bg"):
        art = ""
    else:
        art = f"<div style='position:absolute;right:-40px;top:-30px;width:720px;height:1140px'>{map_svg({'labels': False, 'countries': False, 'highlight': t.get('highlight', {}), 'dim_others': False}, 720, 1140)}</div>"
    grad = ("linear-gradient(90deg,rgba(0,0,0,.25) 0%,rgba(0,0,0,0) 60%)" if t.get("sagaing") or t.get("map") else
            f"linear-gradient(90deg,rgba({SHADE},.72) 0%,rgba({SHADE},.45) 40%,rgba({SHADE},0) 47%)" if t.get("faces") and t.get("bg")
            else f"linear-gradient(90deg,rgba({SHADE},1) 0%,rgba({SHADE},.96) 40%,rgba({SHADE},0) 47%)" if t.get("faces")
            else f"linear-gradient(90deg,rgba({SHADE},.95) 0%,rgba({SHADE},.75) 45%,rgba({SHADE},0) 80%)")
    body = f"""{art}
      <div style='position:absolute;inset:0;background:{grad}'></div>
      <div style='position:absolute;left:70px;top:0;bottom:0;width:1000px;display:flex;flex-direction:column;justify-content:center'>
        <div style='font-size:38px;font-weight:800;color:#111;background:{COLORS['gold']};align-self:flex-start;padding:8px 22px;border-radius:10px;letter-spacing:.06em;text-transform:uppercase'>{e(t.get('kicker', ''))}</div>
        <h1 style='font-size:{t.get('size', 128)}px;margin-top:26px;line-height:.95;text-transform:uppercase;text-shadow:0 8px 40px rgba(0,0,0,.8)'>{big}</h1></div>"""
    bg = dict(t["bg"], dim=0.05) if t.get("bg") else None
    return page("h", body, brand=False, bg=bg, shade="linear-gradient(90deg, rgba(14,20,27,.2) 0%, rgba(14,20,27,0) 100%)")


def _icon(name):
    if name == "mail":
        return (f"<svg viewBox='0 0 60 60' width='54' height='54'><rect x='6' y='14' width='48' height='34' rx='6' fill='none' stroke='{COLORS['gold']}' stroke-width='5'/>"
                f"<path d='M8,17 L30,34 L52,17' fill='none' stroke='{COLORS['gold']}' stroke-width='5'/></svg>")
    return (f"<svg viewBox='0 0 60 60' width='54' height='54'><path d='M8,12 H52 V40 H24 L12,50 V40 H8 Z' fill='none' stroke='{COLORS['gold']}' stroke-width='5' stroke-linejoin='round'/>"
            f"<circle cx='20' cy='26' r='3.5' fill='{COLORS['gold']}'/><circle cx='30' cy='26' r='3.5' fill='{COLORS['gold']}'/><circle cx='40' cy='26' r='3.5' fill='{COLORS['gold']}'/></svg>")


def scene_author(s, v, state):
    """About the author: monogram badge, name, role, bio tags revealed one by one."""
    shown = len(s["tags"]) if state is None else state
    initials = "".join(w[0] for w in s["name"].split()[:3]).upper()
    tags = "".join(
        f"<div class='{_new(i == shown - 1).strip()}' style='opacity:{1 if i < shown else .15};display:flex;align-items:center;gap:18px;margin-top:{18 if v else 22}px'>"
        f"<span class='badge' style='width:16px;height:16px;border-radius:50%;background:{COLORS['gold'] if i < shown else COLORS['muted']}'></span>"
        f"<span style='font-size:{34 if v else 38}px;font-weight:600'>{e(t)}</span></div>" for i, t in enumerate(s["tags"]))
    if s.get("photo"):
        sz = 380 if v else 480
        badge = (f"<div class='artwrap' style='position:relative;width:{sz}px;height:{sz}px;flex:none;border-radius:26px;"
                 f"background:url(\"file://{s['photo']}\") center/contain no-repeat #000;border:6px solid {COLORS['gold']};"
                 f"box-shadow:0 30px 90px rgba(0,0,0,.6), 0 0 0 14px rgba(232,176,75,.12)'></div>")
    else:
        badge = (f"<div class='artwrap' style='position:relative;width:{300 if v else 380}px;height:{300 if v else 380}px;flex:none'>"
                 f"<svg viewBox='0 0 400 400' width='100%' height='100%'>"
                 f"<circle cx='200' cy='200' r='150' fill='{COLORS['panel']}' stroke='{COLORS['gold']}' stroke-width='8'/>"
                 f"<text x='200' y='232' font-size='96' font-weight='800' fill='{COLORS['text']}' text-anchor='middle' letter-spacing='4'>{e(initials)}</text></svg></div>")
    text = (f"<div class='col' style='display:flex;flex-direction:column;{'align-items:center;text-align:center' if v else ''}'>"
            f"<div class='kicker'>About the author</div>"
            f"<h2 style='margin-top:14px;font-size:{60 if v else 72}px'>{e(s['name'])}</h2>"
            f"<div style='font-size:{32 if v else 34}px;color:{COLORS['gold']};font-weight:700;margin-top:10px'>{e(s['role'])}</div>"
            f"<div style='margin-top:{20 if v else 26}px;{'text-align:left' if v else ''}'>{tags}</div></div>")
    if v:
        return f"<div class='stage' style='display:flex;flex-direction:column;align-items:center;gap:30px'>{badge}{text}</div>"
    return f"<div class='stage' style='display:flex;align-items:center;gap:80px'>{badge}{text}</div>"


def scene_outro(s, v, state):
    """Standard channel ending: subscribe + share experience + contact for research animation."""
    shown = len(s["actions"]) + 1 if state is None else state
    acts = "".join(
        f"<div class='{_new(i + 1 == shown - 1).strip()}' style='opacity:{1 if i + 1 < shown else .15};display:flex;align-items:center;gap:22px;"
        f"background:rgba(22,32,43,.9);border:2px solid {COLORS['gold'] if i + 1 == shown - 1 else '#2b3947'};border-radius:22px;padding:22px 30px;margin-top:22px;text-align:left'>"
        f"{_icon(a['icon'])}<span style='font-size:{32 if v else 36}px;font-weight:600;line-height:1.3'>{e(a['text'])}</span></div>"
        for i, a in enumerate(s["actions"]))
    bell = ART["bell"]()
    return f"""<div class='stage' style='display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center'>
      <div class='artwrap' style='width:{200 if v else 220}px;height:{200 if v else 220}px'>{bell}</div>
      <h1 style='font-size:{70 if v else 78}px;max-width:1500px;margin-top:6px'>{e(s['title'])}</h1>
      <div style='margin-top:26px;font-size:{36 if v else 36}px;font-weight:800;color:#111;background:{COLORS['gold']};padding:14px 40px;border-radius:60px'>Subscribe</div>
      <div style='max-width:1300px'>{acts}</div>
      <div style='margin-top:26px;font-size:{24 if v else 24}px;color:{COLORS['muted']}'>{e(s.get('safety', ''))}</div></div>"""


def scene_shot(s, v, state):
    """A real screenshot inside a phone frame (or a wide card), slowly scrolling, with a caption."""
    src = s["src"]
    if s.get("wide"):
        frame = (f"<div class='phonewrap' style='width:{960 if v else 1100}px;border:6px solid {COLORS['gold']};border-radius:18px;overflow:hidden;"
                 f"box-shadow:0 40px 120px rgba(0,0,0,.7);background:#fff'><img src='file://{src}' style='display:block;width:100%'></div>")
    else:
        h = 1000 if not v else 760
        frame = (f"<div class='phonewrap' style='width:{int(h * .5)}px;height:{h}px;border-radius:60px;border:14px solid #2c2c31;background:#000;"
                 f"overflow:hidden;box-shadow:0 40px 140px rgba(0,0,0,.75), 0 0 0 3px {COLORS['gold']}'>"
                 f"<img class='scroll' src='file://{src}' style='display:block;width:100%;height:100%;object-fit:cover;--sy:{s.get('scroll', 0)}%'></div>")
    tag = (f"<div style='position:absolute;{'left:50%;transform:translateX(-50%);top:-28px' if v else 'left:-26px;top:40px'};"
           f"background:{COLORS['gold']};color:#fff;font-weight:800;font-size:22px;letter-spacing:.14em;padding:8px 16px;text-transform:uppercase;z-index:2'>"
           f"{e(s.get('stamp', 'Real screenshot'))}</div>")
    css_ = ("<style>@keyframes scr { from { object-position: 50% 0%; } to { object-position: 50% calc(var(--sy) * 4); } }"
            ".scroll { animation: scr calc(var(--sd) * 1s) ease-in-out both; animation-delay: calc(var(--t0) * -1s); }</style>")
    if v:
        return (css_ + f"<div style='position:absolute;top:{300 if not s.get('wide') else 420}px;left:0;right:0;display:flex;justify-content:center;"
                f"transform:scale(1);transform-origin:top center'>"
                f"<div style='position:relative'>{tag}{frame}</div></div>")
    left = (f"<div class='col' style='position:absolute;left:110px;top:0;bottom:0;width:{620 if s.get('wide') else 820}px;display:flex;flex-direction:column;justify-content:center'>"
            f"<div class='kicker'>{e(s.get('kicker', ''))}</div><h2 style='margin-top:18px'>{e(s.get('heading', ''))}</h2>"
            f"<div class='muted' style='font-size:32px;line-height:1.4;margin-top:24px'>{e(s.get('caption', ''))}</div></div>")
    if s.get("wide"):
        return css_ + left + f"<div style='position:absolute;right:70px;top:50%;transform:translateY(-50%) scale(.95)'><div style='position:relative'>{tag}{frame}</div></div>"
    return css_ + left + f"<div style='position:absolute;right:240px;top:40px'><div style='position:relative'>{tag}{frame}</div></div>"


def _words(text, start=0.0, step=0.09):
    """Kinetic words: each word pops in after the previous; *word* is highlighted."""
    out, i = [], 0
    for chunk in re.split(r"(\*[^*]+\*)", text):
        if not chunk:
            continue
        hl = chunk.startswith("*")
        for w in chunk.strip("*").split():
            st = f"color:{COLORS['gold']};" if hl else ""
            span = f"<span class='w' style='{st}animation-delay:{start + i * step:.2f}s'>{e(w)}</span>"
            if out and not w[0].isalnum() and w[0] not in "\"'(":
                out[-1] += span  # punctuation sticks to the previous word
            else:
                out.append(span)
            i += 1
    return " ".join(out), start + i * step


def scene_hook(s, v, state):
    """Scroll-stopping opener: huge kinetic words over a glowing Sagaing silhouette and orange sun."""
    big, t = _words(s["big"])
    sub, _ = _words(s.get("sub", ""), t + .15, .05) if s.get("sub") else ("", t)
    if s.get("plain"):
        mp = ""
    else:
        mp = map_svg(s.get("map") or {"labels": False, "countries": False, "highlight": {"Sagaing": "red"}, "dim_others": True,
                                      "focus": (91.8, 20.6, 98.6, 27.8)}, 900, 1000)
    css_ = (f"<style>.w{{display:inline-block}} body.enter .w{{animation:wpop .5s cubic-bezier(.2,.9,.3,1.35) both}}"
            f"@keyframes wpop{{from{{opacity:0;transform:translateY(40px) scale(.7)}}}}"
            f"@keyframes sunp{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.06)}}}}"
            f".sun{{animation:sunp 3s ease-in-out infinite;animation-delay:calc(var(--t0)*-1s)}}</style>")
    sun = (f"<div class='sun' style='position:absolute;{'left:290px;top:880px;width:500px;height:500px' if v else 'right:250px;top:560px;width:460px;height:460px'};"
           f"border-radius:50%;background:radial-gradient(circle,#ffb347 0%,#ff8c1a 45%,#e3262f 100%);opacity:.85;filter:blur(1px)'></div>")
    mask = ";-webkit-mask-image:radial-gradient(ellipse 50% 50% at 50% 50%,#000 60%,transparent 100%)" if s.get("map") else ""
    art = (f"<div class='mapbox' style='position:absolute;{'left:90px;top:520px;width:900px;height:1000px;opacity:.55' if v else 'right:60px;top:40px;width:900px;height:1000px;opacity:.9'}{mask}'>{mp}</div>")
    if s.get("plain"):
        sun = art = ""
    kick = f"<div class='kicker' style='font-size:{30 if v else 28}px'>{e(s.get('kicker', ''))}</div>" if s.get("kicker") else ""
    if v:
        text = (f"<div style='position:absolute;left:60px;right:60px;top:330px;text-align:center'>{kick}"
                f"<div style='font-family:InterDisplay,Inter,MM;font-weight:900;font-size:{s.get('size_v', 92)}px;line-height:1.02;margin-top:20px;text-shadow:0 6px 30px rgba(0,0,0,.7)'>{big}</div>"
                f"<div style='font-size:38px;font-weight:700;margin-top:30px;color:{COLORS['muted']}'>{sub}</div></div>")
    else:
        text = (f"<div style='position:absolute;left:110px;top:0;bottom:120px;width:1080px;display:flex;flex-direction:column;justify-content:center'>{kick}"
                f"<div style='font-family:InterDisplay,Inter,MM;font-weight:900;font-size:{s.get('size', 112)}px;line-height:1.0;margin-top:22px;text-shadow:0 6px 30px rgba(0,0,0,.7)'>{big}</div>"
                f"<div style='font-size:40px;font-weight:700;margin-top:34px;color:{COLORS['muted']};max-width:1000px;line-height:1.3'>{sub}</div></div>")
    return css_ + sun + art + text


def scene_book(s, v, state):
    """The research report: tilted cover with shadow, plus key facts."""
    shown = len(s.get("items", [])) if state is None else state
    rows = "".join(
        f"<div class='{_new(i == shown - 1).strip()}' style='opacity:{1 if i < shown else .15};display:flex;gap:16px;align-items:center;margin-top:18px'>"
        f"<span class='badge' style='min-width:16px;height:16px;border-radius:50%;background:{COLORS['gold']}'></span>"
        f"<span style='font-size:{32 if v else 36}px;font-weight:600'>{e(it)}</span></div>" for i, it in enumerate(s.get("items", [])))
    cover = (f"<div class='phonewrap' style='width:{400 if v else 470}px;height:{600 if v else 705}px;background:url(\"file://{s['src']}\") center/cover;"
             f"border-radius:6px 16px 16px 6px;box-shadow:-18px 30px 80px rgba(0,0,0,.7), inset 8px 0 14px rgba(0,0,0,.35);"
             f"transform:perspective(1400px) rotateY(-16deg) rotateZ(-2deg)'></div>")
    text = (f"<div class='col'><div class='kicker'>{e(s.get('kicker', ''))}</div>"
            f"<h2 style='margin-top:14px;font-size:{56 if v else 64}px'>{e(s.get('heading', ''))}</h2>{rows}</div>")
    if v:
        return f"<div class='stage' style='display:flex;flex-direction:column;align-items:center;gap:40px;text-align:left'>{cover}{text}</div>"
    return f"<div class='stage' style='display:flex;align-items:center;gap:100px'>{cover}{text}</div>"


# ---------------------------------------------------------------- storybook cartoon: full-frame animated illustration + caption
def scene_cartoon(s, v, state):
    import cartoon
    svg = cartoon.CARTOONS[s["cartoon"]]()
    kick = f"<div class='kicker ckick'>{e(s.get('kicker', ''))}</div>" if s.get("kicker") else ""
    head = f"<h2 class='chead'>{e(s.get('heading', ''))}</h2>" if s.get("heading") else ""
    if v:
        return (f"<div style='position:absolute;left:0;right:0;top:400px;height:608px;"
                f"-webkit-mask-image:linear-gradient(180deg,transparent 0,#000 8%,#000 92%,transparent 100%)'>{svg}</div>"
                f"<div class='col' style='position:absolute;top:200px;left:60px;right:60px;text-align:center'>{kick}"
                f"<h2 style='font-size:56px;margin-top:8px'>{e(s.get('heading', ''))}</h2></div>")
    cap = ""
    where = s.get("cap", "tl")
    if (kick or head) and where != "none":
        side = "left:70px" if where == "tl" else "right:70px"
        cap = (f"<div class='col capcard' style='position:absolute;{side};top:70px;max-width:760px;padding:26px 34px 30px;"
               f"background:rgba(20,22,30,.62);border-left:6px solid {COLORS['gold']};border-radius:6px;backdrop-filter:blur(3px)'>"
               f"{kick}<h2 style='font-size:52px;margin-top:6px'>{e(s.get('heading', ''))}</h2></div>")
    return f"<div style='position:absolute;inset:0'>{svg}</div>{cap}"


# ---------------------------------------------------------------- headline wall: war headlines pile up and bury the refugee story
def scene_headlines(s, v, state):
    items = s["items"]
    buried = s.get("buried")
    css_ = ("<style>@keyframes hdrop{0%{opacity:0;transform:var(--r) translateY(-120px) scale(1.15)}"
            "60%{opacity:1;transform:var(--r) translateY(8px) scale(.99)}100%{opacity:1;transform:var(--r)}}"
            "@keyframes bury{0%{filter:none;opacity:1}100%{filter:grayscale(1) brightness(.6);opacity:.55}}"
            ".hcard{position:absolute;background:#f3ede4;color:#1c1a18;border-radius:4px;box-shadow:0 18px 50px rgba(0,0,0,.55);"
            "padding:20px 26px 24px;font-family:Lora,Georgia,serif}"
            ".hcard .o{font-family:Inter,sans-serif;font-weight:800;font-size:17px;letter-spacing:.14em;text-transform:uppercase;color:#a12a22;"
            "border-bottom:2px solid #1c1a18;padding-bottom:8px;margin-bottom:12px;display:flex;justify-content:space-between}"
            ".hcard .t{font-weight:700;line-height:1.15}</style>")
    W = 1080 if v else 1920
    pos_h = [(120, 150, -4), (1040, 120, 3), (560, 330, -2), (180, 560, 2), (1060, 520, -3), (620, 640, 4)]
    pos_v = [(60, 290, -3), (260, 430, 3), (40, 570, -2), (280, 710, 2), (70, 850, -3), (260, 990, 3)]
    pos = pos_v if v else pos_h
    out = [css_]
    t0 = s.get("start", 0.4)
    if buried:
        bx, by = (140, 760) if v else (650, 420)
        out.append(f"<div class='hcard' style='left:{bx}px;top:{by}px;width:{800 if v else 640}px;--r:rotate(0deg);z-index:1;"
                   f"animation:hdrop .7s cubic-bezier(.2,.9,.3,1.1) both, bury 1.2s ease {t0 + 1.2 + .7 * len(items):.2f}s both;"
                   f"animation-delay:calc(var(--t0)*-1s + {t0:.2f}s), calc(var(--t0)*-1s + {t0 + 1.2 + .7 * len(items):.2f}s)'>"
                   f"<div class='o'><span>{e(buried['outlet'])}</span><span>{e(buried.get('date', ''))}</span></div>"
                   f"<div class='t' style='font-size:{36 if v else 34}px'>{e(buried['text'])}</div></div>")
        t0 += 1.4
    for i, it in enumerate(items):
        x, y, r = pos[i % len(pos)]
        w = 760 if v else 760
        out.append(f"<div class='hcard' style='left:{x}px;top:{y}px;width:{w}px;--r:rotate({r}deg);z-index:{2 + i};"
                   f"animation:hdrop .6s cubic-bezier(.2,.9,.3,1.2) both;animation-delay:calc(var(--t0)*-1s + {t0 + .7 * i:.2f}s)'>"
                   f"<div class='o'><span>{e(it['outlet'])}</span><span>{e(it.get('date', ''))}</span></div>"
                   f"<div class='t' style='font-size:{40 if v else 40}px'>{e(it['text'])}</div></div>")
    if s.get("note"):
        out.append(f"<div class='kicker' style='position:absolute;{'top:215px;left:0;right:0;text-align:center' if v else 'left:80px;bottom:200px'};z-index:20;"
                   f"font-size:{40 if v else 38}px;text-shadow:0 3px 14px #000'>{e(s['note'])}</div>")
    return "".join(out)


THEMES["sorrow"] = {
    # Storybook dusk: muted blue-violet night, candle gold, rose; serif headings, handwritten kickers, softened photos
    "colors": {"bg": "#141821", "panel": "#1f2533", "land": "#3a4254", "land_line": "#141821",
               "neighbour": "#1a1f2b", "neighbour_line": "#2b3243", "muted": "#cfc7bb", "gold": "#e8b46a",
               "red": "#c96a6a", "teal": "#6f9aa8", "text": "#f3ede4"},
    "shade": "20,24,33",
    "css": """
@font-face {{ font-family: Lora; src: url('file://{fonts}/lora-latin-600-normal.woff2'); font-weight: 600; }}
@font-face {{ font-family: Lora; src: url('file://{fonts}/lora-latin-700-normal.woff2'); font-weight: 700 900; }}
@font-face {{ font-family: Lora; src: url('file://{fonts}/lora-latin-400-italic.woff2'); font-style: italic; }}
@font-face {{ font-family: Caveat; src: url('file://{fonts}/caveat-latin-700-normal.woff2'); font-weight: 700; }}
h1, h2 {{ font-family: Lora, Georgia, MM, serif !important; font-weight: 700 !important; letter-spacing: 0 !important; text-transform: none !important; }}
.kicker {{ font-family: Caveat, Lora, MM, cursive !important; text-transform: none !important; letter-spacing: .01em !important;
  font-size: 46px !important; color: #e8b46a !important; font-weight: 700 !important; }}
.bgimg {{ filter: saturate(.72) sepia(.14) brightness(.9) contrast(1.04) !important; }}
.amb {{ background: radial-gradient(circle at 75% 30%, rgba(232,180,106,.14), transparent 40%),
        radial-gradient(circle at 20% 75%, rgba(111,154,168,.16), transparent 45%),
        linear-gradient(160deg, #1d2232 0%, #141821 60%, #1b1720 100%) !important; }}
.vignette {{ background: radial-gradient(ellipse at center, transparent 45%, rgba(0,0,0,.7) 100%) !important; }}
.hook {{ font-family: Lora, Georgia, MM, serif !important; font-weight: 700 !important; }}
.hook span {{ background: none !important; color: #e8b46a !important; padding: 0 !important; }}
.p {{ background: rgba(255,230,190,.45) !important; }}
""",
    "art": {"GOLD": "#e8b46a", "NAVY": "#141821", "PANEL": "#1f2533", "LAND": "#3a4254", "LINE": "#2f3647", "RED": "#c96a6a"},
}


THEMES["pop"] = {
    # Edu-tainment documentary: full-bleed colour photos, bold display type, yellow marker highlights, handwritten notes,
    # tape-label captions. No panels, no bullet lists: one idea on screen at a time.
    "colors": {"bg": "#101317", "panel": "#1b2027", "land": "#3a4250", "land_line": "#101317",
               "neighbour": "#181c22", "neighbour_line": "#2a303a", "muted": "#d3d8de", "gold": "#ffc93c",
               "red": "#ff5a5f", "teal": "#3ec7c2", "text": "#fbfaf7"},
    "shade": "12,14,18",
    "css": """
@font-face {{ font-family: InterDisplay; src: url('file://{fonts}/InterDisplay-Black.otf'); font-weight: 900; }}
@font-face {{ font-family: InterDisplay; src: url('file://{fonts}/InterDisplay-ExtraBold.otf'); font-weight: 800; }}
@font-face {{ font-family: Caveat; src: url('file://{fonts}/caveat-latin-700-normal.woff2'); font-weight: 700; }}
h1, h2 {{ font-family: InterDisplay, Inter, MM, sans-serif !important; font-weight: 900 !important; letter-spacing: -.01em !important; }}
.kicker {{ font-family: Caveat, Inter, MM, cursive !important; text-transform: none !important; letter-spacing: .01em !important;
  font-size: 50px !important; color: #ffc93c !important; font-weight: 700 !important; }}
.bgimg {{ filter: saturate(1.08) contrast(1.06) brightness(.95) !important; }}
.amb {{ background: radial-gradient(circle at 78% 28%, rgba(255,201,60,.16), transparent 38%),
        radial-gradient(circle at 18% 78%, rgba(62,199,194,.14), transparent 44%),
        linear-gradient(160deg, #1a1f27 0%, #101317 60%, #19141a 100%) !important; }}
.hook {{ font-family: InterDisplay, Inter, MM, sans-serif !important; font-weight: 900 !important; text-shadow: 0 4px 18px rgba(0,0,0,.85) !important; }}
.hook span {{ background: #ffc93c !important; color: #101317 !important; }}
.capcard {{ background: #ffc93c !important; border-left: none !important; border-radius: 3px !important; backdrop-filter: none !important;
  transform: rotate(-1.6deg); padding: 14px 26px 18px !important; box-shadow: 0 14px 40px rgba(0,0,0,.45); max-width: 700px !important; }}
.capcard .kicker {{ color: #3a2a00 !important; font-size: 38px !important; }}
.capcard h2 {{ color: #101317 !important; font-size: 42px !important; text-shadow: none !important; line-height: 1.08 !important; }}
.p {{ background: rgba(255,225,150,.5) !important; }}
""",
    "art": {"GOLD": "#e8b46a", "NAVY": "#141821", "PANEL": "#1f2533", "LAND": "#3a4254", "LINE": "#2f3647", "RED": "#c96a6a"},
}


THEMES["punch"] = dict(THEMES["pop"])
THEMES["punch"]["css"] = THEMES["pop"]["css"] + """
@font-face {{ font-family: Lilita; src: url('file://{fonts}/lilita-one-latin-400-normal.woff2'); }}
@font-face {{ font-family: Fredoka; src: url('file://{fonts}/fredoka-latin-700-normal.woff2'); font-weight: 700; }}
/* Shorts style: one short phrase on screen at a time, playful type */
h1, h2, .hook, .sbig, .cnt, .sval {{ font-family: Lilita, Fredoka, MM, sans-serif !important; font-weight: 400 !important; letter-spacing: .005em !important; }}
.sbig {{ line-height: 1.08 !important; }}
.slabel, .glab, .gsub, .ssearch, .cta, .btn {{ font-family: Fredoka, Inter, MM, sans-serif !important; }}
.skick, .ssmall, .ckick, .kicker {{ display: none !important; }}
.sbig {{ zoom: 1.15; }}
.phonewrap div[style*='border-radius:26px'] {{ font-family: Fredoka, Inter, MM, sans-serif !important; font-size: 44px !important; line-height: 1.2 !important; }}
"""


THEMES["jade"] = dict(THEMES["punch"])
THEMES["jade"]["colors"] = {
    # Episode 15 (VISUALS §2.2): ink green-black; the accent key "gold" is JADE GREEN (the stone, Hpakant, title highlight);
    # money is always "money" (gold), governments and official datasets "slate", unknowns "grey", warnings only "red".
    "bg": "#0B1411", "panel": "#13201B", "land": "#2b3c34", "land_line": "#0B1411", "neighbour": "#16231e",
    "neighbour_line": "#2a3a33", "muted": "#c9d3cd", "gold": "#34C38F", "red": "#E5484D", "teal": "#6B7A90",
    "text": "#F4F1EA", "money": "#F2B52E", "slate": "#6B7A90", "grey": "#8C98A4", "ivory": "#E9E4D4", "white": "#F4F1EA",
    "green": "#34C38F", "blue": "#6B7A90"}
THEMES["jade"]["shade"] = "11,20,17"
THEMES["jade"]["art"] = {"GOLD": "#34C38F", "NAVY": "#0B1411", "PANEL": "#13201B", "LAND": "#2b3c34", "LINE": "#2a3a33", "RED": "#E5484D"}
THEMES["jade"]["css"] = THEMES["punch"]["css"] + """
@font-face {{ font-family: Caveat; src: url('file://{fonts}/caveat-latin-700-normal.woff2'); font-weight: 700; }}
/* Jade: Lilita titles, Fredoka labels, Caveat only for handwritten notes; no Anton, Playfair or Inter Display */
body {{ background: #0B1411 !important; }}
.amb {{ background: radial-gradient(circle at 78% 28%, rgba(52,195,143,.13), transparent 40%),
        radial-gradient(circle at 18% 78%, rgba(242,181,46,.07), transparent 44%),
        linear-gradient(160deg, #12201a 0%, #0B1411 60%, #101a16 100%) !important; }}
.rhead, .rname, .bignum {{ font-family: Lilita, Fredoka, MM, sans-serif !important; text-transform: none !important; letter-spacing: .005em !important; }}
.rkick {{ font-family: Fredoka, Inter, sans-serif !important; font-style: normal !important; font-weight: 700 !important; font-size: 40px !important; letter-spacing: .06em; text-transform: uppercase; text-shadow: 0 2px 4px rgba(0,0,0,.95), 0 3px 18px rgba(0,0,0,.9) !important; }}
.bsub, .rchip b, .rchip i, .rlab {{ font-family: Fredoka, Inter, MM, sans-serif !important; font-style: normal !important; }}
.rlab {{ text-transform: none !important; letter-spacing: .02em !important; }}
.squote {{ font-family: Fredoka, Inter, MM, sans-serif !important; line-height: 1.18 !important; }}
.qm {{ font-family: Lilita, Fredoka, sans-serif !important; }}
.skick {{ display: block !important; font-family: Caveat, Fredoka, cursive !important; }}
.ssmall {{ display: block !important; font-family: Fredoka, Inter, MM, sans-serif !important; }}
.kicker {{ display: block !important; font-family: Fredoka, Inter, MM, sans-serif !important; font-size: 30px !important;
  letter-spacing: .12em !important; text-transform: uppercase !important; color: #34C38F !important; }}
.mk {{ color: #0B1411 !important; }}
.hook span {{ background: #34C38F !important; color: #0B1411 !important; }}
.lbox b, .thead {{ font-family: Lilita, Fredoka, sans-serif !important; text-transform: none !important; letter-spacing: .01em !important; }}
.lin.town .lbox b {{ font-family: Fredoka, Inter, sans-serif !important; }}
.tcam {{ background: radial-gradient(ellipse at 50% 30%, #17261f 0%, #0B1411 70%) !important; }}
.tfog {{ background: linear-gradient(180deg, #0B1411 0%, rgba(11,20,17,.85) 28%, rgba(11,20,17,0) 100%) !important; }}
"""


# Episode 16 (VISUALS §2.2, gap G1): "triangle" is a colour variant of "jade": ink blue-black (night river), the accent
# key "gold" is GOLD #E9B949 (the place and the highlighted word, never money or drugs). Fixed meaning colours for maps,
# bars and doodles: opium terracotta, meth silver, kmt blue, us white (dashed routes), state slate, armed khaki, river
# cyan, jade green (scene 94 only), grey "the rest"; red only for "no" marks. Lilita/Fredoka replace Anton everywhere.
THEMES["triangle"] = dict(THEMES["jade"])
THEMES["triangle"]["colors"] = {
    "bg": "#0E1218", "panel": "#171D26", "land": "#2a3340", "land_line": "#0E1218", "neighbour": "#151b24",
    "neighbour_line": "#2a3340", "muted": "#c9d0d8", "gold": "#E9B949", "red": "#E5484D", "teal": "#3FB8AF",
    "text": "#F3EFE6", "money": "#E9B949", "slate": "#8E9AAF", "grey": "#8C98A4", "ivory": "#F3EFE6", "white": "#F3EFE6",
    "green": "#34C38F", "blue": "#5B8DEF", "opium": "#E8875B", "meth": "#C9D3DD", "kmt": "#5B8DEF", "us": "#F3EFE6",
    "state": "#8E9AAF", "armed": "#B3A369", "river": "#8FD8FF", "jade": "#34C38F"}
THEMES["triangle"]["shade"] = "14,18,24"
THEMES["triangle"]["art"] = {"GOLD": "#E9B949", "NAVY": "#0E1218", "PANEL": "#171D26", "LAND": "#2a3340", "LINE": "#2a3340",
                             "RED": "#E5484D"}
_tri = THEMES["jade"]["css"]
for _a, _b in (("#0B1411", "#0E1218"), ("11,20,17", "14,18,24"), ("52,195,143", "233,185,73"), ("#34C38F", "#E9B949"),
               ("#12201a", "#161c26"), ("#101a16", "#10151d"), ("#17261f", "#1a2230"), ("242,181,46", "143,216,255")):
    _tri = _tri.replace(_a, _b)
THEMES["triangle"]["css"] = _tri + """
/* Triangle: no Anton anywhere (bars, versus, terrain and reel titles use Lilita; labels Fredoka) */
.bhd, .bval, .cbig, .vtl, .vh b, .vprog span, .snum, .rname, .rcount, .dcount, .glab2 b {{ font-family: Lilita, Fredoka, MM, sans-serif !important;
  text-transform: none !important; letter-spacing: .005em !important; font-weight: 400 !important; }}
.bkick {{ font-family: Fredoka, Inter, sans-serif !important; font-style: normal !important; font-weight: 700 !important; letter-spacing: .1em; text-transform: uppercase; font-size: 28px !important; }}
.blab b, .slabel {{ font-family: Fredoka, Inter, MM, sans-serif !important; }}
.vh i, .vtmy {{ display: none !important; }}
.st-h, .st-n {{ font-family: Lilita, Fredoka, MM, sans-serif !important; text-transform: none !important; letter-spacing: .005em !important; }}
.st-kick {{ font-family: Caveat, Fredoka, sans-serif !important; font-weight: 700 !important; text-transform: none !important; letter-spacing: 0 !important; font-size: 40px !important; }}
.thead, .lin:not(.town) .lbox b {{ font-family: Lilita, Fredoka, sans-serif !important; text-transform: none !important; letter-spacing: .01em !important; }}
.ovchip {{ background: rgba(14,18,24,.88) !important; }}
.ovcap span {{ background: rgba(14,18,24,.84) !important; }}
"""

# Episode 17 (VISUALS §2.2, gap G1): "pyu" is "triangle" with the accent key "gold" set to PYU GOLD #E3B04B (the Pyu
# cities, always dots, and the highlighted word) and a warmer ink. Fixed meaning colours (by name, for maps, bars and
# overlays): water, brick, field, india, china, nanzhao, bagan, angkor, other, grey, red (only the "no" stamp).
THEMES["pyu"] = dict(THEMES["triangle"])
THEMES["pyu"]["colors"] = dict(THEMES["triangle"]["colors"], **{
    "bg": "#0F1216", "panel": "#181D24", "land": "#2c333d", "land_line": "#0F1216", "neighbour": "#161b22",
    "neighbour_line": "#2c333d", "gold": "#E3B04B", "money": "#E3B04B", "river": "#6FC3DF", "teal": "#5FB3A1",
    "water": "#6FC3DF", "brick": "#C8643B", "field": "#9DBF6A", "india": "#E58FB0", "china": "#8FA3D9", "nanzhao": "#F08A3C",
    "bagan": "#B9A3E8", "angkor": "#5FB3A1", "other": "#A7B3BF", "grey": "#8C98A4", "sand": "#C9A66B"})
THEMES["pyu"]["shade"] = "15,18,22"
THEMES["pyu"]["art"] = {"GOLD": "#E3B04B", "NAVY": "#0F1216", "PANEL": "#181D24", "LAND": "#2c333d", "LINE": "#2c333d",
                        "RED": "#E5484D"}
_pyu = THEMES["triangle"]["css"]
for _a, _b in (("#E9B949", "#E3B04B"), ("233,185,73", "227,176,75"), ("#0E1218", "#0F1216"), ("14,18,24", "15,18,22")):
    _pyu = _pyu.replace(_a, _b)
THEMES["pyu"]["css"] = _pyu + """
/* Pyu: the flat map panel fades out on every side (the base mask leaves the middle of each edge hard) */
.mapbox {{ -webkit-mask-image: radial-gradient(ellipse 50% 50% at 50% 50%, #000 74%, transparent 100%) !important; }}
"""

# Episode 18 (VISUALS §2.2, gap G1): "mekong" is "pyu" plus the episode's fixed colour meanings (water, sediment, fish,
# power, rain, salt, dams). No red anywhere in this film (no "villain" colour): the "red" key is an amber warning colour.
THEMES["mekong"] = dict(THEMES["pyu"])
THEMES["mekong"]["colors"] = dict(THEMES["pyu"]["colors"], **{
    "red": "#E8A33D", "river": "#6FC3DF", "water": "#6FC3DF", "sediment": "#C8955A", "bluegreen": "#5FD0C8", "fish": "#7FD3B0",
    "power": "#F2C94C", "rain": "#9FB8D0", "salt": "#F3EEE4", "dam": "#A7B3BF"})
THEMES["mekong"]["art"] = dict(THEMES["pyu"]["art"], RED="#E8A33D")

# Episode 19 (VISUALS §2.2): "arsenic" is "pyu" plus the episode's fixed colour meanings. Red ("warning") is a soft coral
# used ONLY for a reading above the limit; no country ever carries it. Opt-in: only episodes with theme "arsenic" see it.
THEMES["arsenic"] = dict(THEMES["pyu"])
THEMES["arsenic"]["colors"] = dict(THEMES["pyu"]["colors"], **{
    "red": "#F0775E", "above": "#F0775E", "within": "#DDE6EC", "river": "#6FC3DF", "water": "#6FC3DF", "mud": "#B48A57",
    "kok": "#6FC3DF", "sai": "#4FD1A5", "ruak": "#A8C66C", "mekong": "#CFE3EC", "goldmine": "#F2C94C", "rareearth": "#C58CF0",
    "chem": "#F3EEE4", "unknown": "#8C98A4"})
THEMES["arsenic"]["art"] = dict(THEMES["pyu"]["art"], RED="#F0775E")

# ---------------------------------------------------------------- story: full-bleed photo, one beat per narration line
def _swords(text, d0=0.0, step=0.07):
    """Kinetic words for story beats; *word* gets a yellow marker stroke that draws in."""
    out, i = [], 0
    for chunk in re.split(r"(\*[^*]+\*)", text):
        if not chunk:
            continue
        hl = chunk.startswith("*")
        for w in [w for w in chunk.strip("*").split(" ") if w]:  # split on plain spaces only: a no-break space keeps "1.5 m" together
            d = d0 + i * step
            inner = f"<span class='mk' style='--d:{d + .25:.2f}s'>{e(w)}</span>" if hl else e(w)
            span = f"<span class='w' style='--d:{d:.2f}s'>{inner}</span>"
            if out and not w[0].isalnum() and w[0] not in "\"'(“$฿·–—":   # a spaced dot or dash is its own word
                out[-1] += span
            else:
                out.append(span)
            i += 1
    return " ".join(out), d0 + i * step


def _beat(b, v, go):
    C = COLORS
    kick = f"<div class='skick fu' style='--d:0s'>{e(b['kick'])}</div>" if b.get("kick") else ""
    t_end = 0.25
    body = ""
    if "big" in b:
        n = len(b["big"])
        size = b.get("size") or ((96 if n < 34 else 80 if n < 60 else 66) if v else (118 if n < 30 else 98 if n < 52 else 80))
        words, t_end = _swords(b["big"], .1)
        body = f"<div class='sbig' style='font-size:{size}px'>{words}</div>"
    elif "count" in b:
        to, frm = int(b["count"]), int(b.get("from", 0))
        num = f"<span class='cnt' style='--from:{frm};--to:{to};--n:{to}'></span>"
        body = (f"<div class='snum'><span class='pre'>{e(b.get('pre', ''))}</span>{num}<span class='suf'>{e(b.get('suf', ''))}</span></div>"
                f"<div class='slabel fu' style='--d:.5s'>{e(b.get('label', ''))}</div>")
        t_end = .7
    elif "value" in b:
        n = len(b["value"])  # long words shrink to fit the text column
        fs = b.get("vsize") or min(220 if v else 260, int((900 if v else 1240) / (0.5 * max(n, 1))))
        calm = b.get("calm")   # casualty figures: a plain fade, never a pop or a count-up
        body = (f"<div class='snum{' fu' if calm else ' pp'}' style='font-size:{fs}px;color:{C.get(b.get('color', 'gold'), b.get('color'))}"
                f"{';--d:.1s;animation-name:sfade' if calm else ''}'>{e(b['value'])}</div>"
                f"<div class='slabel fu' style='--d:.4s'>{e(b.get('label', ''))}</div>")
        t_end = .6
    elif "dots" in b:
        lit, groups = b.get("lit", len(b["dots"])), b["dots"]
        dots, k = [], 0
        for gi, (cnt, col, _lab) in enumerate(groups):
            for _ in range(cnt):
                on = gi < lit
                c = C.get(col, col) if on else "rgba(255,255,255,.42)"
                anim = " dp" if (gi == lit - 1 or lit == 0 or b.get("all_pop")) else ""
                dots.append(f"<i class='{anim.strip()}' style='background:{c};--d:{.1 + (k % 60) * .025:.3f}s'></i>")
                k += 1
        leg = "".join(f"<span class='{'fu' if gi == lit - 1 else ''}' style='--d:.5s'><i style='background:{C.get(col, col)}'></i>{e(lab)}</span>"
                      for gi, (cnt, col, lab) in enumerate(groups) if gi < lit and lab)
        body = (f"<div class='sbig' style='font-size:{78 if v else 92}px'>{_swords(b.get('title', ''), .05)[0]}</div>"
                f"<div class='sdots' style='--cols:{b.get('cols', 9 if v else 14)}'>{''.join(dots)}</div>"
                f"<div class='sleg'>{leg}</div>")
        t_end = .6
    elif "bars" in b:
        mx = max(x[2] for x in b["bars"])
        rows = "".join(
            f"<div class='sbar'><div class='sbl'>{e(lab)}</div><div class='sbt'><div class='sbf' style='width:{val / mx * 100:.1f}%;"
            f"background:{C.get(col, col)};--d:{.15 + i * .45:.2f}s'></div><div class='sbv fu' style='--d:{.6 + i * .45:.2f}s;color:{C.get(col, col)}'>{e(txt)}</div></div></div>"
            for i, (lab, txt, val, col) in enumerate(b["bars"]))
        body = f"<div class='sbars'>{rows}</div>"
        t_end = 1.2
    elif "search" in b:
        q = b["search"]
        body = (f"<div class='ssearch pp'><svg width='46' height='46' viewBox='0 0 46 46'><circle cx='19' cy='19' r='13' fill='none' stroke='#5f6368' stroke-width='5'/>"
                f"<path d='M29,29 L41,41' stroke='#5f6368' stroke-width='5' stroke-linecap='round'/></svg>"
                f"<span class='styped' style='--n:{len(q)}'>{e(q)}</span><i class='scaret'></i></div>")
        t_end = .4 + len(q) * .045
    elif "glyph" in b:
        size = b.get("gsize", 400 if v else 440)
        fam = b.get("font", "MM")
        gw, gh = size * b.get("wmul", 1.25), size * 1.05
        title = f"<div class='sbig' style='font-size:{b.get('size', 84 if v else 96)}px'>{_swords(b['title'], .05)[0]}</div>" if b.get("title") else ""
        body = (f"{title}<svg class='sglyph' width='{gw:.0f}' height='{gh:.0f}' viewBox='0 0 {gw:.0f} {gh:.0f}'>"
                f"<text x='50%' y='{size * b.get('base', .78):.0f}' text-anchor='middle' font-family='{fam},MM,sans-serif' font-size='{size}' "
                f"class='gtxt'>{e(b['glyph'])}</text></svg>"
                f"<div class='slabel fu' style='--d:1.4s'>{e(b.get('label', ''))}</div>")
        t_end = 1.6
    elif "glyphs" in b:
        gl, lit = b["glyphs"], b.get("lit", len(b["glyphs"]))
        cards = []
        for i, (ch, fam, lab, sub) in enumerate(gl):
            cls = ("gcur pp" if i == lit - 1 else "") + (" goff" if i >= lit else "")
            cards.append(_gcard(ch, fam, lab, sub, cls))
        sep = "<div class='garrow'>→</div>" if b.get("arrows") else ""
        title = f"<div class='sbig' style='font-size:{b.get('size', 72 if v else 84)}px'>{_swords(b['title'], .05)[0]}</div>" if b.get("title") else ""
        body = f"{title}<div class='grow{' many' if len(gl) > 4 else ''}'>{sep.join(cards)}</div>"
        t_end = .7
    elif "compose" in b:
        parts = b["compose"]
        cards = []
        for i, (ch, lab) in enumerate(parts):
            if i:
                cards.append(f"<div class='garrow fu' style='--d:{i * .45 - .2:.2f}s'>{'+' if i < len(parts) - 1 else '='}</div>")
            cards.append(f"<div class='fu' style='--d:{i * .45:.2f}s'>{_gcard(ch, 'MM', lab, '', 'gcur' if i == len(parts) - 1 else '')}</div>")
        title = f"<div class='sbig' style='font-size:{b.get('size', 72 if v else 84)}px'>{_swords(b['title'], .05)[0]}</div>" if b.get("title") else ""
        body = f"{title}<div class='grow'>{''.join(cards)}</div>"
        t_end = len(parts) * .45
    elif "img" in b:
        # a framed picture (e.g. a historical map) with its title and era beside it
        yrs = f"<div class='syears fu' style='--d:.35s'>{e(b['years'])}</div>" if b.get("years") else ""
        ttl = f"<div class='sbig' style='font-size:{b.get('size', 70 if v else 76)}px'>{_swords(b['title'], .15)[0]}</div>" if b.get("title") else ""
        cs = ""
        if b.get("crop"):   # optional crop: {"w", "h", "pos"} -> the picture is cut to this box (object-fit: cover)
            c_ = b["crop"]
            cs = (f" style='width:{c_['w']}px;height:{c_['h']}px;max-width:none;max-height:none;object-fit:cover;"
                  f"object-position:{c_.get('pos', 'center')}'")
        body = (f"<div class='simg'><div class='simgf pp'><img src=\"file://{b['img']}\"{cs}></div>"
                f"<div class='simgt'>{yrs}{ttl}@@REF@@</div></div>")
        t_end = .8
    elif "state" in b:
        # state title card: Myanmar map with the state(s) lit in gold, the name big beside it (below it in vertical)
        names = b["state"] if isinstance(b["state"], list) else [b["state"]]
        mw, mh = (520, 600) if v else (470, 720)
        svg = map_svg({"highlight": {n: C["gold"] for n in names}, "labels": False, "countries": False, "dim_others": False,
                       "neighbours": False, "focus": (92.0, 9.4, 101.4, 28.6)}, mw, mh)
        words, _ = _swords(b["name"], .35, .09)
        my = f"<div class='stmy fu' style='--d:.8s'>{e(b['my'])}</div>" if b.get("my") else ""
        body = (f"<div class='stc'><div class='stmap pp'>{svg}</div>"
                f"<div class='stt'><div class='stname' style='font-size:{b.get('size', 140 if v else 170)}px'>{words}</div>{my}</div></div>")
        t_end = 1.0
    elif "tree" in b:
        # family tree: one card per generation, newest card pops in; "born" shows the birth name behind the famous one
        cards, lit = b["tree"], b.get("lit", len(b["tree"]))
        out = []
        for i, c in enumerate(cards):
            hid = " thid" if i >= lit else ""
            cur = " tcur pp" if i == lit - 1 else ""
            if i:
                rel = c.get("rel", "son")
                out.append(f"<div class='tarr{hid}'><span class='tai'>{'↓' if v else '→'}</span><span class='trel'>{e(rel)}</span></div>")
            born = (f"<div class='tborn'><span>born</span> {e(c['born'])}</div>" if c.get("born") else "")
            yr = f"<div class='tyr'>{e(c['yr'])}</div>" if c.get("yr") else ""
            out.append(f"<div class='tcard{cur}{hid}'><div class='tnm'><div class='tn'>{e(c['n'])}</div>"
                       f"<div class='tmy'>{e(c.get('my', ''))}</div>"
                       f"{yr}</div>{born}</div>")
        title = f"<div class='sbig' style='font-size:{b.get('size', 64 if v else 70)}px'>{_swords(b['title'], .05)[0]}</div>" if b.get("title") else ""
        many = " many" if len(cards) > 4 else ""
        body = f"{title}<div class='tree{many}'>{''.join(out)}</div>"
        t_end = .7
    elif "blocks" in b:   # G16: a title and unscaled schematic blocks
        title = f"<div class='sbig' style='font-size:{b.get('size', 84 if v else 96)}px'>{_swords(b['title'], .05)[0]}</div>" if b.get("title") else ""
        body = title + _blocks_html(b, v)
        t_end = .6 + len(b["blocks"]) * .6
    elif "quote" in b:
        words, t_end = _swords(b["quote"], .15, .05)
        body = (f"<div class='squote'><span class='qm'>“</span>{words}</div>"
                f"<div class='swho fu' style='--d:{t_end + .1:.2f}s'>— {e(b.get('who', ''))}</div>")
    small = f"<div class='ssmall fu' style='--d:{t_end + .15:.2f}s'>{e(b['small'])}</div>" if b.get("small") else ""
    ref = ""
    if b.get("ref"):  # citation chip: "Author, _Title_, year" (underscores = italic title)
        txt = re.sub(r"_([^_]+)_", r"<i>\1</i>", e(b["ref"]))
        book = ("<svg width='30' height='26' viewBox='0 0 30 26'><path d='M2 4 Q8 1 15 5 Q22 1 28 4 V23 Q22 20 15 24 Q8 20 2 23 Z' fill='none' "
                f"stroke='{C['gold']}' stroke-width='2.6' stroke-linejoin='round'/><path d='M15 5 V24' stroke='{C['gold']}' stroke-width='2.4'/></svg>")
        ref = f"<div class='sref fu' style='--d:{t_end + .3:.2f}s'>{book}<span>{txt}</span></div>"
    if "@@REF@@" in body:  # picture cards keep their credit beside the picture, clear of the subtitles
        body, ref = body.replace("@@REF@@", ref), ""
    hl = (f"<style>.beat .mk::before {{ background:{C.get(b['hl'], b['hl'])} !important; }}</style>" if b.get("hl") else "")
    return f"{hl}<div class='beat{' go' if go else ''}'>{kick}{body}{small}{ref}</div>"


SCRIPT_FONTS = {"NBrahmi": "noto-sans-brahmi-brahmi-400-normal.woff2", "NGrantha": "noto-sans-grantha-grantha-400-normal.woff2",
                "NThai": "noto-sans-thai-thai-700-normal.woff2", "NKhmer": "noto-sans-khmer-khmer-700-normal.woff2",
                "NTamil": "noto-sans-tamil-tamil-700-normal.woff2", "NTibetan": "noto-serif-tibetan-tibetan-700-normal.woff2"}


def _script_fonts():
    return "".join(f"@font-face {{ font-family: {k}; src: url('file://{FONTS}/{f}'); }}" for k, f in SCRIPT_FONTS.items()
                   if (FONTS / f).exists())


def _gcard(ch, fam, lab, sub, cls=""):
    return (f"<div class='gcard {cls}'><div class='gch' style=\"font-family:{fam},MM,sans-serif\">{e(ch)}</div>"
            f"<div class='glab'>{e(lab)}</div>{f'<div class=gsub>{e(sub)}</div>' if sub else ''}</div>")


def scene_story(s, v, state):
    beats = s["items"]
    i = (len(beats) if state is None else max(1, state)) - 1
    go = bool(CTX.get("new") or CTX.get("enter"))
    C = COLORS
    align = "center" if v else "left"
    box = ("left:64px;right:64px;top:210px;bottom:900px;align-items:center;text-align:center" if v else
           f"left:120px;right:{s.get('right', 560)}px;top:120px;bottom:250px;align-items:flex-start;text-align:left")
    tag = f"<div class='stag'>{e(s['tag'])}</div>" if s.get("tag") else ""
    css_ = f"""<style>
.story {{ position:absolute; {box}; display:flex; flex-direction:column; justify-content:center; }}
.beat {{ display:flex; flex-direction:column; align-items:{'center' if v else 'flex-start'}; position:relative; }}
.beat::before {{ content:''; position:absolute; z-index:-1; inset:{'-120px -140px' if v else '-140px -260px -140px -220px'};
  background:radial-gradient(ellipse closest-side, rgba({SHADE},.72), rgba({SHADE},.45) 55%, rgba({SHADE},0)); }}
.story {{ z-index:1; }}
.stag {{ position:absolute; {'top:150px;left:0;right:0;text-align:center' if v else 'top:96px;left:120px'}; font-family:Caveat,Inter,MM,cursive;
  font-size:{44 if v else 44}px; font-weight:700; color:{C['gold']}; text-shadow:0 3px 14px rgba(0,0,0,.8); }}
.skick {{ font-family:Caveat,Inter,MM,cursive; font-weight:700; font-size:{50 if v else 54}px; color:{C['gold']}; margin-bottom:6px;
  text-shadow:0 3px 14px rgba(0,0,0,.8); transform:rotate(-1.5deg); }}
.sbig {{ font-family:InterDisplay,Inter,MM,sans-serif; font-weight:900; line-height:1.02; letter-spacing:-.015em;
  text-shadow:0 6px 34px rgba(0,0,0,.75), 0 2px 6px rgba(0,0,0,.6); max-width:{950 if v else 1250}px; }}
.sbig .w, .squote .w {{ display:inline-block; }}
.mk {{ position:relative; display:inline-block; color:#101317; text-shadow:none; padding:0 .08em; z-index:0; }}
.mk::before {{ content:''; position:absolute; left:-.04em; right:-.04em; top:.12em; bottom:.02em; background:{C['gold']}; z-index:-1;
  transform:skewX(-6deg) rotate(-1deg); border-radius:4px; transform-origin:left; }}
.ssmall {{ font-size:{38 if v else 40}px; font-weight:600; line-height:1.3; color:#eef1f4; margin-top:26px; max-width:{900 if v else 1100}px;
  text-shadow:0 3px 18px rgba(0,0,0,.85); }}
.snum {{ font-family:InterDisplay,Inter,MM,sans-serif; font-weight:900; font-size:{220 if v else 260}px; line-height:.95; color:{C['gold']};
  letter-spacing:-.04em; text-shadow:0 10px 50px rgba(0,0,0,.6); }}
.snum .pre, .snum .suf {{ font-size:.55em; vertical-align:.32em; }}
.cnt {{ counter-reset:n var(--n); }} .cnt::after {{ content:counter(n); }}
.slabel {{ font-family:InterDisplay,Inter,MM,sans-serif; font-weight:800; font-size:{52 if v else 58}px; line-height:1.1; margin-top:14px;
  max-width:{950 if v else 1150}px; text-shadow:0 4px 24px rgba(0,0,0,.8); }}
.sdots {{ display:grid; grid-template-columns:repeat(var(--cols), {40 if v else 44}px); gap:{14 if v else 16}px; margin-top:34px; }}
.sdots i {{ width:{40 if v else 44}px; height:{40 if v else 44}px; border-radius:50%; display:block; box-shadow:0 4px 14px rgba(0,0,0,.45); }}
.sleg {{ display:flex; flex-wrap:wrap; gap:16px 34px; margin-top:30px; font-size:{36 if v else 38}px; font-weight:700; {'justify-content:center;' if v else ''}
  text-shadow:0 3px 14px rgba(0,0,0,.85); }}
.sleg i {{ display:inline-block; width:26px; height:26px; border-radius:50%; margin-right:12px; vertical-align:-3px; }}
.sbars {{ width:{940 if v else 1180}px; }}
.sbar {{ margin-bottom:36px; text-align:left; }}
.sbl {{ font-size:{38 if v else 40}px; font-weight:700; margin-bottom:12px; text-shadow:0 3px 14px rgba(0,0,0,.85); }}
.sbt {{ display:flex; align-items:center; gap:24px; }}
.sbf {{ height:{70 if v else 78}px; border-radius:6px; transform-origin:left; box-shadow:0 8px 30px rgba(0,0,0,.45); }}
.sbv {{ font-family:InterDisplay,Inter,MM,sans-serif; font-weight:900; font-size:{64 if v else 74}px; white-space:nowrap; text-shadow:0 4px 20px rgba(0,0,0,.8); }}
.squote {{ font-family:Caveat,Inter,MM,cursive; font-weight:700; font-size:{s.get('qsize', 84 if v else 96)}px; line-height:1.08; max-width:{960 if v else 1250}px;
  text-shadow:0 5px 26px rgba(0,0,0,.85); position:relative; }}
.qm {{ font-family:Caveat,cursive; color:{C['gold']}; font-size:1.5em; line-height:0; vertical-align:-.32em; margin-right:.06em; }}
.swho {{ font-size:{34 if v else 34}px; font-weight:700; color:{C['gold']}; margin-top:24px; text-shadow:0 3px 14px rgba(0,0,0,.85); }}
.go .w {{ animation:swp .5s cubic-bezier(.2,.9,.3,1.35) both; animation-delay:var(--d); }}
.go .mk::before {{ animation:mkin .45s cubic-bezier(.3,.8,.3,1) both; animation-delay:var(--d); }}
.go .fu {{ animation:sfu .6s cubic-bezier(.2,.8,.2,1) both; animation-delay:var(--d); }}
.go .pp {{ animation:pop .7s cubic-bezier(.2,.9,.3,1.25) both; }}
.go .cnt {{ animation:count 1.5s .1s cubic-bezier(.15,.8,.25,1) both; }}
.go .snum {{ animation:pop .6s cubic-bezier(.2,.9,.3,1.25) both; }}
.go .dp {{ animation:dpop .45s cubic-bezier(.2,.9,.3,1.5) both; animation-delay:var(--d); }}
.go .sbf {{ animation:grow .9s cubic-bezier(.2,.8,.2,1) both; animation-delay:var(--d); }}
.go .skick {{ animation:sfu .5s both; }}
{_script_fonts()}
.ssearch {{ display:flex; align-items:center; gap:22px; background:#fff; color:#202124; border-radius:60px; padding:{'22px 30px' if v else '26px 40px'};
  width:{900 if v else 1120}px; max-width:100%; margin-top:26px; box-shadow:0 18px 60px rgba(0,0,0,.5); font-family:Inter,sans-serif; font-size:{40 if v else 46}px; font-weight:500; }}
.styped {{ white-space:nowrap; overflow:hidden; display:inline-block; }}
.go .styped {{ animation:typing calc(var(--n) * .045s) .4s steps(30) both; }}
@keyframes typing {{ from {{ max-width:0; }} to {{ max-width:100%; }} }}
.scaret {{ display:inline-block; width:4px; height:1.1em; background:#1a73e8; margin-left:-14px; animation:blink 1s steps(1) infinite; }}
@keyframes blink {{ 50% {{ opacity:0; }} }}
.sglyph {{ display:block; margin:6px 0 -10px; overflow:visible; {'margin-left:auto;margin-right:auto;' if v else 'margin-left:-30px;'} }}
.gtxt {{ fill:{C['text']}; stroke:{C['gold']}; stroke-width:4; stroke-dasharray:5200; stroke-dashoffset:0; paint-order:stroke;
  filter:drop-shadow(0 10px 40px rgba(0,0,0,.55)); }}
.go .gtxt {{ animation:gdraw 2.4s .1s cubic-bezier(.4,0,.2,1) both, gfill .9s 1.1s ease-out both; }}
@keyframes gdraw {{ from {{ stroke-dashoffset:5200; }} }}
@keyframes gfill {{ from {{ fill-opacity:0; stroke-width:7; }} }}
.grow {{ display:flex; flex-wrap:wrap; gap:{16 if v else 18}px; align-items:center; margin-top:30px; {'justify-content:center;' if v else ''} }}
.gcard {{ width:{200 if v else 196}px; padding:16px 10px 16px; border-radius:18px; background:rgba({SHADE},.72); border:2px solid rgba(255,255,255,.14);
  text-align:center; box-shadow:0 14px 40px rgba(0,0,0,.4); }}
.gcard.gcur {{ border-color:{C['gold']}; background:rgba({SHADE},.86); }}
.gcard.goff {{ opacity:.16; }}
{'.grow.many { gap:12px; } .grow.many .gcard { width:142px; padding:12px 4px; } .grow.many .gch { font-size:86px; height:112px; }' if v else ''}
.gch {{ font-size:{116 if v else 112}px; line-height:1.25; height:{150 if v else 144}px; display:flex; align-items:center; justify-content:center; color:{C['text']}; }}
.gcur .gch {{ color:{C['gold']}; }}
.glab {{ font-family:InterDisplay,Inter,MM,sans-serif; font-weight:800; font-size:{28 if v else 28}px; margin-top:6px; }}
.gsub {{ font-size:{22 if v else 22}px; color:{C['muted']}; margin-top:2px; }}
.garrow {{ font-family:InterDisplay,Inter,sans-serif; font-weight:900; font-size:{54 if v else 60}px; color:{C['gold']}; }}
.tree {{ display:flex; flex-direction:{'column' if v else 'row'}; align-items:center; margin-top:{18 if v else 34}px; gap:{4 if v else 6}px; }}
.tcard {{ background:rgba({SHADE},.84); border:3px solid rgba(255,255,255,.16); border-radius:24px; box-shadow:0 14px 40px rgba(0,0,0,.45);
  {'width:820px; padding:14px 30px; display:flex; align-items:center; justify-content:space-between; gap:20px;' if v else 'width:262px; padding:22px 14px; text-align:center;'} }}
.tcard.tcur {{ border-color:{C['gold']}; background:rgba({SHADE},.94); }}
.tn {{ font-family:Lilita,InterDisplay,Inter,MM,sans-serif; font-weight:900; font-size:{58 if v else 46}px; line-height:1.05; color:{C['text']}; text-align:{'left' if v else 'center'}; }}
.tcur .tn {{ color:{C['gold']}; }}
.tmy {{ font-family:MM,sans-serif; font-weight:700; font-size:{34 if v else 30}px; line-height:1.6; color:{C['muted']}; text-align:{'left' if v else 'center'}; }}
.tborn {{ font-family:Fredoka,Inter,MM,sans-serif; font-weight:700; font-size:{38 if v else 32}px; color:{C['text']}; white-space:nowrap;
  {'text-align:right;' if v else 'margin-top:12px;'} }}
.tborn span {{ display:{'block' if v else 'block'}; font-size:.62em; color:{C['teal']}; text-transform:uppercase; letter-spacing:.12em; }}
.tarr {{ display:flex; {'flex-direction:row; gap:14px; height:58px;' if v else 'flex-direction:column; width:76px;'} align-items:center; justify-content:center;
  font-family:Fredoka,Inter,sans-serif; font-weight:700; color:{C['gold']}; text-shadow:0 3px 12px rgba(0,0,0,.85); }}
.tai {{ font-size:{44 if v else 52}px; line-height:1; }}
.trel {{ font-size:{30 if v else 24}px; text-align:center; line-height:1.1; }}
.thid {{ visibility:hidden; }}
.tyr {{ font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:{28 if v else 24}px; color:{C['gold']}; text-align:{'left' if v else 'center'}; margin-top:2px; }}
.simg {{ display:flex; flex-direction:{'column' if v else 'row'}; align-items:center; gap:{30 if v else 56}px; }}
.simgf {{ background:#f6efe0; padding:14px; border-radius:10px; box-shadow:0 24px 70px rgba(0,0,0,.6); transform:rotate(-1.5deg); flex:none; }}
.simgf img {{ display:block; max-height:{s.get('img_h', 760 if v else 560)}px; max-width:{900 if v else 760}px; }}
.simgt {{ display:flex; flex-direction:column; align-items:{'center' if v else 'flex-start'}; gap:12px; max-width:{950 if v else 640}px; }}
.syears {{ font-family:Lilita,InterDisplay,Inter,sans-serif; font-size:{62 if v else 66}px; color:{C['gold']}; background:rgba({SHADE},.88);
  padding:6px 24px; border-radius:12px; text-shadow:none; }}
.sref {{ display:flex; align-items:center; gap:14px; margin-top:{26 if v else 30}px; padding:{'10px 22px' if v else '10px 24px'}; border-radius:14px;
  background:rgba({SHADE},.86); border-left:6px solid {C['gold']}; font-family:Fredoka,Inter,MM,sans-serif; font-weight:700;
  font-size:{30 if v else 30}px; line-height:1.2; color:#eef1f4; max-width:{900 if v else 1200}px; box-shadow:0 8px 26px rgba(0,0,0,.4); text-align:left; }}
.sref svg {{ flex:none; }}
.sref i {{ color:{C['gold']}; }}
.stc {{ display:flex; flex-direction:{'column' if v else 'row'}; align-items:center; gap:{0 if v else 70}px; margin-top:{110 if v else 0}px; }}
.stmap svg {{ display:block; filter:drop-shadow(0 18px 50px rgba(0,0,0,.6)); }}
.stmap path.hl {{ filter:drop-shadow(0 0 18px {C['gold']}); }}
.stt {{ display:flex; flex-direction:column; align-items:{'center' if v else 'flex-start'}; margin-top:{10 if v else 0}px; }}
.stname {{ font-family:Lilita,InterDisplay,Inter,MM,sans-serif; line-height:.95; color:#fff; text-transform:uppercase; letter-spacing:.01em;
  text-shadow:0 8px 40px rgba(0,0,0,.8), 0 3px 0 rgba(0,0,0,.5); max-width:{1000 if v else 900}px; }}
.stname .w {{ display:inline-block; }}
.stmy {{ font-family:MM,sans-serif; font-weight:700; font-size:{64 if v else 60}px; line-height:1.7; color:{C['gold']}; margin-top:8px;
  background:rgba({SHADE},.8); padding:0 26px; border-radius:14px; }}
.tree.many .tcard {{ {'padding:8px 26px;' if v else 'width:232px;'} }}
.tree.many .tarr {{ {'height:44px;' if v else 'width:56px;'} }}
.tree.many .tn {{ font-size:{50 if v else 40}px; }}
@keyframes swp {{ from {{ opacity:0; transform:translateY(.45em) scale(.8); }} }}
@keyframes mkin {{ from {{ transform:skewX(-6deg) rotate(-1deg) scaleX(0); }} }}
@keyframes sfu {{ from {{ opacity:0; transform:translateY(26px); }} }}
@keyframes sfade {{ from {{ opacity:0; }} }}
@keyframes dpop {{ 0% {{ opacity:0; transform:scale(0); }} 70% {{ transform:scale(1.25); }} }}
</style>"""
    return css_ + tag + f"<div class='story'>{_beat(beats[i], v, go)}</div>"


# ---------------------------------------------------------------- board: the evidence board (episode 16, gap G5)
BOARD_EXTRA = {"NO RELIABLE EVIDENCE": ("#8C98A4", "#0e1218"), "DOCUMENTED": ("#22c493", "#04231a")}


def scene_board(s, v, state):
    """Rows of evidence: s["rows"] = [{tag, text, at}] (tag: an evidence.TAGS word, "DOCUMENTED" or "NO RELIABLE EVIDENCE"),
    s["focus"] = [{row, at}] re-glows a row; s["title"], s["kicker"]. A row is an empty "?" slot until its "at"."""
    import evidence as EV
    C = COLORS
    t0 = float(CTX.get("t0", 0))
    rows = []
    for i, r in enumerate(s["rows"]):
        word = str(r["tag"]).upper()
        fill, ink = BOARD_EXTRA.get(word) or EV.TAGS[EV.parse_tag(word)[0]]
        a = float(r.get("at", .3)) - t0
        glow = "".join(f"<i class='bglow' style='--g:{float(f['at']) - t0:.3f}s'></i>" for f in s.get("focus", []) if f["row"] == i)
        rows.append(f"<div class='brw'><div class='bq'>?</div><div class='bfull' style='--a:{a:.3f}s'>{glow}"
                    f"<span class='bpill' style='background:{fill};color:{ink}'><i style='background:{ink}'></i>{e(word)}</span>"
                    f"<span class='btx'>{e(r['text'])}</span></div></div>")
    title = "".join(f"<b>{e(w)}</b>" if k % 2 else e(w) for k, w in enumerate(s.get("title", "").split("*")))
    kick = f"<div class='bdk'>{e(s['kicker'])}</div>" if s.get("kicker") else ""
    return f"""<style>
.bdh {{ position:absolute; {'left:60px;right:60px;top:230px;text-align:center' if v else 'left:110px;top:110px'}; z-index:5; }}
.bdk {{ font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:{30 if v else 28}px; letter-spacing:.12em; text-transform:uppercase; color:{C['gold']}; }}
.bdt {{ font-family:Lilita,Fredoka,MM,sans-serif; font-size:{80 if v else 72}px; line-height:1.02; color:#fff; text-shadow:0 6px 30px rgba(0,0,0,.6); }}
.bdt b {{ font-weight:400; color:{C['gold']}; }}
.bdr {{ position:absolute; {'left:50px;right:50px;top:520px' if v else 'left:110px;right:200px;top:300px'}; display:flex; flex-direction:column; gap:{26 if v else 22}px; }}
.brw {{ position:relative; min-height:{170 if v else 118}px; border-radius:20px; background:rgba(255,255,255,.04); border:3px dashed rgba(255,255,255,.18); }}
.bq {{ position:absolute; left:28px; top:50%; transform:translateY(-50%); font-family:Lilita,sans-serif; font-size:60px; color:rgba(255,255,255,.28); }}
.bfull {{ position:absolute; inset:-3px; border-radius:20px; background:rgba({SHADE},.95); border:3px solid rgba(255,255,255,.16); display:flex;
  {'flex-direction:column;align-items:flex-start;justify-content:center;gap:12px;padding:18px 26px' if v else 'align-items:center;gap:30px;padding:0 30px'};
  box-shadow:0 18px 50px rgba(0,0,0,.45); opacity:0; animation:bdin .55s cubic-bezier(.2,.9,.3,1.2) var(--a) both; overflow:hidden; }}
@keyframes bdin {{ from {{ opacity:0; transform:translateX(-40px); }} to {{ opacity:1; transform:none; }} }}
.bpill {{ display:inline-flex; align-items:center; gap:10px; flex:none; font-family:Inter,sans-serif; font-weight:800; font-size:{30 if v else 28}px;
  letter-spacing:.07em; padding:10px 20px 10px 16px; border-radius:40px; white-space:nowrap; position:relative; z-index:1; }}
.bpill i {{ width:12px; height:12px; border-radius:50%; opacity:.85; }}
.btx {{ font-family:Fredoka,Inter,MM,sans-serif; font-weight:700; font-size:{40 if v else 38}px; line-height:1.2; color:#fff; position:relative; z-index:1; }}
.bglow {{ position:absolute; inset:0; border-radius:18px; box-shadow:inset 0 0 0 4px {C['gold']}; background:rgba(233,185,73,.10); opacity:0;
  animation:bgl 1.6s ease-out var(--g) both; }}
@keyframes bgl {{ 0% {{ opacity:0; }} 20% {{ opacity:1; }} 100% {{ opacity:.85; }} }}
</style><div class='bdh'>{kick}<div class='bdt'>{title}</div></div><div class='bdr'>{''.join(rows)}</div>"""
