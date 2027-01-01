"""Episode 19: draws every RBS drawing, diagram, schematic map and icon in art/ (VISUALS §8).

Original vector art made for this film, in two worlds (VISUALS §2.1, as episode 18):
- diagrams on the ink panel (leaching, sulphide ore, the well, the two glasses, the jars, the schematic readings, the
  dot grid, the Sai schematic map): flat shapes, never to scale unless said, labelled "Illustration" on screen;
- pages and scenes on cream paper (the two drafts, the Terms of Reference, the Trail Smelter award, the Stockholm
  Declaration, the chilli field): generic pages drawn for this film; a quoted line is exact, the page around it is not.

Rules (BRIEF, owner 31 Dec 2026; VISUALS §8):
- no AI images, no photographs, nothing drawn to look like a photo, no fake age (no sepia, scratches or grain);
- no skulls, no "poison" symbols, no sick people, no faces (the only figures in this film are faceless stick figures);
- coral (#F0775E) means "above the limit" and nothing else; no country ever carries it; no flags;
- the Kok, Sai and Ruak keep one colour each all film (blue, teal-green, olive); gold mining = gold, rare earths = violet.

Run:  python3 episodes/19-poisoned-river/draw_art.py      (writes art/*.svg; only changed files are rewritten)
"""
import base64
import math
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "art"
FONTS = HERE.parent.parent / "pipeline" / "fonts"

# colour meaning (VISUALS §2.2)
GOLD = "#E3B04B"                       # highlight (words), the envelope seal
KOK, SAI, RUAK, MEK = "#6FC3DF", "#4FD1A5", "#A8C66C", "#CFE3EC"
MUDC, ABOVE, WITHIN = "#B48A57", "#F0775E", "#DDE6EC"
GOLDM, RARE, CHEM, GREY = "#F2C94C", "#C58CF0", "#F3EEE4", "#8C98A4"
MM, TH, LA, CN = "#C9A66B", "#E5A0B8", "#B9A3E8", "#8FA3D9"
INK, CREAM, CREAM2 = "#2B2A33", "#FBF5EA", "#F1E6D2"
PANEL, BG, LIGHT, MUTED = "#181D24", "#0F1216", "#F3EFE6", "#AEB6C0"
ROCK, ROCK2, SOIL, HILL, HILL2 = "#5c4b33", "#7a6446", "#8a6a44", "#3E5A3A", "#557A4C"
FONT = "font-family:RFredoka,Arial,sans-serif;font-weight:700"
ART = {}


def _font_css():
    """SVGs shown as images cannot load the page's web fonts: embed the house font (Fredoka) as data."""
    b = base64.b64encode((FONTS / "fredoka-latin-700-normal.woff2").read_bytes()).decode()
    return f"@font-face{{font-family:RFredoka;src:url(data:font/woff2;base64,{b}) format('woff2');}}"


def svg(name, w, h, body, bg=None, rx=0):
    b = f"<rect width='{w}' height='{h}' rx='{rx}' fill='{bg}'/>" if bg else ""
    fonts = _font_css() if "<text" in body else ""
    ART[name] = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}'>"
                 f"<defs><style>{fonts}text{{{FONT}}}</style></defs>{b}{body}</svg>")


HALO = "stroke='#0F1216' stroke-width='6' paint-order='stroke' stroke-linejoin='round'"


def T(x, y, s, txt, fill=LIGHT, anchor="start", extra=HALO):
    return f"<text x='{x}' y='{y}' font-size='{s}' fill='{fill}' text-anchor='{anchor}' {extra}>{txt}</text>"


def P(d, stroke=INK, w=6, fill="none", extra=""):
    return f"<path d='{d}' stroke='{stroke}' stroke-width='{w}' fill='{fill}' stroke-linecap='round' stroke-linejoin='round' {extra}/>"


def pts(p):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)


def panel(w, h, rx=28):
    return f"<rect x='3' y='3' width='{w - 6}' height='{h - 6}' rx='{rx}' fill='{PANEL}' stroke='#2c333d' stroke-width='4'/>"


def arrow(x1, y1, x2, y2, c=KOK, w=8, head=22, bend=0.0, dash=""):
    """A curved arrow from (x1,y1) to (x2,y2) with a filled head."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    dx, dy = x2 - x1, y2 - y1
    cx, cy = mx - dy * bend, my + dx * bend
    ang = math.atan2(y2 - cy, x2 - cx)
    bx, by = x2 - head * math.cos(ang), y2 - head * math.sin(ang)
    l = (bx - head * .55 * math.sin(ang), by + head * .55 * math.cos(ang))
    r = (bx + head * .55 * math.sin(ang), by - head * .55 * math.cos(ang))
    da = f"stroke-dasharray='{dash}'" if dash else ""
    return (P(f"M{x1:.0f},{y1:.0f} Q{cx:.0f},{cy:.0f} {bx:.0f},{by:.0f}", c, w, extra=da)
            + f"<polygon points='{pts([(x2, y2), l, r])}' fill='{c}'/>")


def wave(x0, x1, y, amp=10, n=5, seed=0):
    return [(x0 + (x1 - x0) * i / 60, y + amp * math.sin(i / 60 * n * math.pi + seed)) for i in range(61)]


def smooth(p):
    """Catmull-Rom -> cubic bezier path through points."""
    d = f"M{p[0][0]:.1f},{p[0][1]:.1f}"
    for i in range(len(p) - 1):
        p0, p1, p2, p3 = p[max(i - 1, 0)], p[i], p[i + 1], p[min(i + 2, len(p) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d


def note(W, y, txt, anchor="middle"):
    return T(W / 2 if anchor == "middle" else 30, y, 20, txt, MUTED, anchor, extra="")


# ================================================================ small pieces reused by several drawings
def tap_shape(x, y, s=1.0, on=True, water=KOK):
    """A wall tap (spout pointing down at x+150*s, y+120*s); water falls when on."""
    g = f"<g transform='translate({x},{y}) scale({s})'>"
    g += f"<rect x='0' y='40' width='60' height='60' rx='10' fill='#9aa6b2' stroke='{INK}' stroke-width='7'/>"
    g += f"<path d='M60,52 L150,52 Q178,52 178,80 L178,112 L146,112 L146,88 L60,88 Z' fill='#c3ccd6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
    g += f"<rect x='92' y='14' width='24' height='40' rx='6' fill='#9aa6b2' stroke='{INK}' stroke-width='6'/>"
    g += f"<rect x='64' y='2' width='80' height='20' rx='10' fill='#c3ccd6' stroke='{INK}' stroke-width='6'/>"
    if on:
        g += f"<path d='M150,112 L174,112 Q176,200 168,300 L156,300 Q148,200 150,112 Z' fill='{water}' opacity='.9'/>"
        g += "".join(f"<ellipse cx='{162 + dx}' cy='{318 + dy}' rx='9' ry='12' fill='{water}' opacity='.8'/>" for dx, dy in ((-16, 0), (14, 10), (0, 26)))
    else:
        g += f"<ellipse cx='162' cy='132' rx='9' ry='12' fill='{water}' opacity='.9'/>"
    return g + "</g>"


def off_badge(x, y, r=54):
    return (f"<circle cx='{x}' cy='{y}' r='{r}' fill='{ABOVE}' stroke='{INK}' stroke-width='7'/>"
            + T(x, y + r * .3, r * .78, "OFF", INK, "middle", extra=""))


def glass(x, y, s=1.0, water=KOK, level=.62):
    g = f"<g transform='translate({x},{y}) scale({s})'>"
    wl = 40 + 250 * (1 - level)
    g += f"<path d='M10,{wl:.0f} L150,{wl:.0f} L138,290 L22,290 Z' fill='{water}' opacity='.55'/>"
    g += f"<path d='M0,30 L160,30 L140,300 L20,300 Z' fill='none' stroke='{LIGHT}' stroke-width='8' stroke-linejoin='round'/>"
    g += P(f"M20,{wl + 30:.0f} L28,250", "#ffffff", 6, extra="opacity='.35'")
    return g + "</g>"


def hills(W, y0, fill=HILL, fill2=HILL2):
    d1 = f"M0,{y0 + 60} C{W * .12},{y0 - 90} {W * .28},{y0 - 60} {W * .38},{y0 + 10} C{W * .5},{y0 - 140} {W * .72},{y0 - 120} {W * .82},{y0 - 10} C{W * .9},{y0 - 60} {W},{y0 - 30} {W},{y0 + 20} L{W},{y0 + 200} L0,{y0 + 200} Z"
    d2 = f"M0,{y0 + 110} C{W * .2},{y0 + 20} {W * .4},{y0 + 60} {W * .55},{y0 + 90} C{W * .7},{y0 + 40} {W * .88},{y0 + 50} {W},{y0 + 100} L{W},{y0 + 220} L0,{y0 + 220} Z"
    return f"<path d='{d1}' fill='{fill}'/><path d='{d2}' fill='{fill2}'/>"


def badge(x, y, kind, r=70):
    """A round label badge on the hills: 'gold' (a nugget) or 'rare' (a magnet), the same size (no share implied)."""
    c = GOLDM if kind == "gold" else RARE
    g = f"<circle cx='{x}' cy='{y}' r='{r}' fill='{PANEL}' stroke='{c}' stroke-width='9'/>"
    if kind == "gold":
        g += f"<path d='M{x - 34},{y + 18} L{x - 22},{y - 16} L{x + 4},{y - 28} L{x + 30},{y - 10} L{x + 36},{y + 16} L{x + 8},{y + 30} Z' fill='{GOLDM}' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
        g += P(f"M{x - 14},{y - 6} L{x + 6},{y - 14}", "#fff6d0", 5)
    else:   # a horseshoe magnet
        g += (f"<path d='M{x - 30},{y - 30} L{x - 30},{y + 4} A30,30 0 0 0 {x + 30},{y + 4} L{x + 30},{y - 30}' stroke='{RARE}' "
              f"stroke-width='20' fill='none' stroke-linecap='butt'/>")
        g += f"<rect x='{x - 40}' y='{y - 44}' width='20' height='16' fill='{LIGHT}'/><rect x='{x + 20}' y='{y - 44}' width='20' height='16' fill='{LIGHT}'/>"
    return g


def three_rivers(W, y, amp=14):
    out = ""
    for k, c in enumerate((KOK, SAI, RUAK)):
        p = wave(-20, W + 20, y + k * 34, amp, 3, seed=k * 1.1)
        out += P(smooth(p[::5] + [p[-1]]), c, 16, extra="opacity='.95'")
    return out


def page(x, y, w, h, rot=0, fill=CREAM):
    return (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='{fill}' stroke='{INK}' stroke-width='6' "
            f"transform='rotate({rot} {x + w / 2} {y + h / 2})'/>")


def lines_block(x, y, w, n, gap=40, skip=()):
    return "".join(f"<rect x='{x}' y='{y + i * gap}' width='{w - (i % 3) * 60}' height='12' rx='6' fill='#c9c2b4'/>"
                   for i in range(n) if i not in skip)


# ================================================================ cold open
def envelope(name, open_=False):
    w, h = (440, 310) if not open_ else (440, 400)
    oy = 0 if not open_ else 90
    body = ""
    if open_:   # the flap open behind, a card rising out of it (no numbers: the bars carry them)
        body += f"<polygon points='{pts([(20, oy + 40), (220, oy - 60), (420, oy + 40)])}' fill='{CREAM2}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
        body += (f"<rect x='70' y='{oy - 50}' width='300' height='210' rx='10' fill='#ffffff' stroke='{INK}' stroke-width='5'/>"
                 + T(220, oy + 4, 34, "FINGERPRINTS", INK, "middle", extra="")
                 + T(220, oy + 40, 22, "arsenic only", "#6b6a75", "middle", extra="")
                 + f"<rect x='110' y='{oy + 62}' width='150' height='18' rx='6' fill='{GOLDM}'/><rect x='260' y='{oy + 62}' width='70' height='18' rx='6' fill='{RARE}'/>"
                 + f"<rect x='110' y='{oy + 92}' width='120' height='18' rx='6' fill='{GOLDM}'/><rect x='230' y='{oy + 92}' width='100' height='18' rx='6' fill='{RARE}'/>")
    body += f"<rect x='20' y='{oy + 40}' width='400' height='250' rx='16' fill='{CREAM}' stroke='{INK}' stroke-width='6'/>"
    body += P(f"M20,{oy + 280} L190,{oy + 155} M420,{oy + 280} L250,{oy + 155}", INK, 5, extra="opacity='.5'")
    if not open_:
        body += f"<polygon points='{pts([(24, oy + 46), (220, oy + 180), (416, oy + 46)])}' fill='{CREAM2}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
        body += f"<circle cx='220' cy='{oy + 180}' r='40' fill='{GOLD}' stroke='{INK}' stroke-width='5'/>"
        body += T(220, oy + 255, 24, "FINGERPRINTS · LATE 2026", INK, "middle", extra="")
    else:
        body += P(f"M24,{oy + 46} L220,{oy + 180} L416,{oy + 46}", INK, 5, extra="opacity='.35'")
    svg(name, w, h, body)


def tap_river():
    """Cold open, scene 2: a tap in the foreground, a brown river behind it (flat drawing, Illustration)."""
    W, H = 1920, 1080
    b = f"<rect width='{W}' height='{H}' fill='#1a2420'/>"
    b += hills(W, 300, "#2f4530", "#3a5439")
    p = [(-60, 700), (400, 620), (800, 660), (1200, 590), (1600, 640), (2000, 600)]
    b += P(smooth(p), "#5f4a2e", 300) + P(smooth(p), MUDC, 240) + P(smooth(p), "#c9a06a", 80, extra="opacity='.35'")
    b += f"<rect x='0' y='820' width='{W}' height='260' fill='#20262e'/>"       # a wall in the foreground
    b += "".join(f"<rect x='{x}' y='{820 + (i % 2) * 60}' width='180' height='56' fill='none' stroke='#2c333d' stroke-width='4'/>"
                 for i, x in enumerate(range(-60, W, 190)))
    b += f"<g transform='translate(1180,430) scale(1.9)'>{tap_shape(0, 0, 1.0, on=False, water=MUDC)}</g>"
    b += f"<ellipse cx='1488' cy='700' rx='16' ry='22' fill='{MUDC}' opacity='.9'/>"
    svg("tap_river", W, H, b)


def taps():
    svg("tap_on", 360, 420, tap_shape(40, 40, 1.3, on=True))
    svg("tap_off", 360, 420, tap_shape(40, 40, 1.3, on=False) + off_badge(280, 330, 56))


def hills_to_tap():
    """Promise: hills on the left, a dotted line down to a tap on the right (the film's route)."""
    W, H = 1280, 460
    b = panel(W, H)
    b += f"<g transform='translate(20,120)'>{hills(560, 120)}</g>"
    b += P("M260,250 C420,360 700,380 980,300", GOLD, 8, extra="stroke-dasharray='4 22'")
    b += badge(160, 190, "rare", 44) + badge(330, 170, "gold", 44)
    b += tap_shape(1000, 110, 1.0, on=True)
    b += T(280, 420, 28, "mines", LIGHT, "middle") + T(1080, 420, 28, "taps", LIGHT, "middle")
    svg("hills_to_tap", W, H, b)


# ================================================================ chapter 2-3: mines, arsenic
def hills_mines(name, runoff=False):
    W, H = 1100, 600
    b = panel(W, H)
    b += f"<g transform='translate(6,140)'>{hills(W - 12, 150)}</g>"
    b += three_rivers(W, 470)
    b += badge(360, 210, "rare") + badge(740, 210, "gold")
    b += T(360, 330, 30, "rare earths", RARE, "middle") + T(740, 330, 30, "gold", GOLDM, "middle")
    if runoff:
        for x0, x1 in ((330, 300), (400, 470), (720, 690), (790, 860)):
            b += arrow(x0, 345, x1, 455, "#d9c7a6", 7, 20, dash="14 10")
    b += T(W - 30, 580, 20, "Shan State hills · drawn, not to scale", MUTED, "end", extra="")
    svg(name, W, H, b)


def magnet_uses():
    W, H = 1100, 520
    b = panel(W, H) + badge(180, 250, "rare", 90) + T(180, 390, 28, "rare-earth magnet", RARE, "middle")
    b += arrow(300, 200, 520, 150, LIGHT, 7, 22, bend=-.1) + arrow(300, 300, 520, 360, LIGHT, 7, 22, bend=.1)
    car = (f"<g transform='translate(560,80)'><path d='M20,110 L60,50 L200,50 L250,110 L300,120 L300,170 L0,170 L0,120 Z' fill='{KOK}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
           f"<circle cx='70' cy='172' r='28' fill='{INK}'/><circle cx='240' cy='172' r='28' fill='{INK}'/>"
           f"<path d='M150,70 L130,115 L155,115 L140,150 L185,100 L160,100 L175,70 Z' fill='{GOLDM}'/></g>")
    tur = (f"<g transform='translate(900,260)'>" + P("M0,240 L0,20", LIGHT, 12)
           + "".join(f"<path d='M0,20 L{90 * math.cos(math.radians(a)):.0f},{20 + 90 * math.sin(math.radians(a)):.0f}' stroke='{LIGHT}' stroke-width='14' stroke-linecap='round'/>" for a in (-90, 30, 150))
           + f"<circle cx='0' cy='20' r='14' fill='{GOLD}'/></g>")
    b += car + T(720, 300, 26, "electric car motors", LIGHT, "middle") + tur + T(900, 500, 26, "wind turbines", LIGHT, "middle")
    svg("magnet_uses", W, H, b)


def glasses_two():
    W, H = 760, 480
    b = panel(W, H) + glass(150, 90, 1.0) + glass(450, 90, 1.0)
    b += T(230, 440, 30, "A", LIGHT, "middle") + T(530, 440, 30, "B", LIGHT, "middle")
    svg("glasses_two", W, H, b)


def river_vs_tap():
    W, H = 1100, 520
    b = panel(W, H)
    rv = wave(80, 460, 250, 24, 3)
    b += P(smooth(rv[::5] + [rv[-1]]), MUDC, 60) + P(smooth(rv[::5] + [rv[-1]]), "#d8b784", 14, extra="opacity='.5'")
    b += T(270, 400, 34, "river water", LIGHT, "middle") + T(270, 444, 24, "a warning sign above 0.01", MUTED, "middle", extra="")
    b += T(550, 290, 120, "≠", GOLD, "middle")
    b += glass(760, 100, .85) + T(830, 400, 34, "drinking water", LIGHT, "middle") + T(830, 444, 24, "treated before the tap", MUTED, "middle", extra="")
    svg("river_vs_tap", W, H, b)


def leach_cutaway():
    """Rare-earth in-situ leaching: pipes into a hillside, liquid into a lined pond, a seep line to the river."""
    W, H = 1100, 620
    b = panel(W, H)
    b += f"<path d='M20,520 L20,300 C160,160 360,110 520,160 C640,200 700,300 760,380 L760,520 Z' fill='{ROCK2}'/>"
    b += f"<path d='M20,300 C160,160 360,110 520,160 C640,200 700,300 760,380' fill='none' stroke='{HILL2}' stroke-width='26'/>"
    for x in (220, 330, 440):   # injection pipes
        b += f"<rect x='{x}' y='{int(120 + (x - 220) * .05)}' width='16' height='{int(200 - (x - 220) * .1)}' fill='#c3ccd6' stroke='{INK}' stroke-width='4'/>"
        b += "".join(f"<circle cx='{x + 8 + dx}' cy='{330 + dy}' r='7' fill='{RARE}' opacity='.75'/>" for dx, dy in ((-20, 10), (18, 24), (0, 44), (-10, 70)))
    b += P("M228,118 L470,118", "#c3ccd6", 10) + T(350, 100, 24, "chemical solution pumped in", LIGHT, "middle")
    b += f"<path d='M780,420 L1060,420 L1030,500 L810,500 Z' fill='#1f2a36' stroke='#4a5866' stroke-width='6'/>"
    b += f"<path d='M796,440 L1044,440 L1026,490 L814,490 Z' fill='{RARE}' opacity='.55'/>"
    b += T(920, 400, 24, "plastic-lined pond", LIGHT, "middle")
    b += arrow(600, 330, 790, 440, RARE, 7, 20, bend=.15)
    b += P("M560,470 C640,520 700,560 820,575", ABOVE, 6, extra="stroke-dasharray='10 12'")
    b += f"<rect x='20' y='560' width='{W - 40}' height='40' rx='8' fill='{KOK}' opacity='.75'/>"
    b += T(60, 590, 22, "river", INK, "start", extra="") + T(700, 548, 22, "seepage can reach the river", ABOVE, "middle")
    svg("leach_cutaway", W, H, b)


def sulphide_cutaway():
    """Gold in sulphide ore: a rock with gold flecks and an arsenic-bearing mineral; a waste heap drains to the river."""
    W, H = 1100, 620
    b = panel(W, H)
    b += f"<path d='M70,440 L120,170 L330,110 L520,190 L560,430 L320,500 Z' fill='#4a5560' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
    for x, y in ((180, 250), (260, 320), (400, 230), (420, 380), (230, 420), (480, 300)):
        b += f"<path d='M{x},{y} l14,-8 l10,12 l-12,10 Z' fill='{GOLDM}'/>"
    for x, y in ((320, 200), (340, 400), (160, 350)):
        b += f"<rect x='{x}' y='{y}' width='44' height='44' fill='#b8c0c8' stroke='{INK}' stroke-width='4' transform='rotate(18 {x + 22} {y + 22})'/>"
        b += T(x + 22, y + 30, 20, "As", INK, "middle", extra="")
    b += T(315, 560, 24, "gold + sulphur (+ often arsenic)", LIGHT, "middle")
    b += f"<path d='M640,470 Q760,250 900,470 Z' fill='#6b5a44' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
    b += T(770, 230, 24, "processing waste", LIGHT, "middle")
    b += arrow(880, 470, 990, 555, "#d9c7a6", 7, 20, dash="14 10")
    b += f"<rect x='600' y='560' width='480' height='40' rx='8' fill='{KOK}' opacity='.75'/>" + T(1060, 590, 22, "river", INK, "end", extra="")
    svg("sulphide_cutaway", W, H, b)


def well_rock():
    W, H = 700, 580
    b = panel(W, H)
    layers = ((140, SOIL), (240, ROCK2), (360, "#4a5560"), (470, "#2f5a70"), (540, ROCK))
    prev = 110
    for y, c in layers:
        b += f"<rect x='20' y='{prev}' width='660' height='{y - prev}' fill='{c}'/>"
        prev = y
    b += f"<rect x='20' y='94' width='660' height='18' fill='{RUAK}'/>"
    b += "".join(f"<text x='{x}' y='{y}' font-size='22' fill='#e6e0d4'>As</text>" for x, y in ((90, 310), (200, 340), (520, 300), (600, 420), (140, 430)))
    b += f"<rect x='330' y='40' width='24' height='430' fill='#a7b3bf' stroke='{INK}' stroke-width='4'/>"
    b += f"<rect x='306' y='28' width='72' height='32' rx='6' fill='#a7b3bf' stroke='{INK}' stroke-width='4'/>"
    b += arrow(342, 460, 342, 70, KOK, 6, 18)
    b += T(190, 500, 22, "groundwater", "#e8f7fc", "middle") + T(560, 265, 22, "arsenic in the rock", LIGHT, "middle")
    svg("well_rock", W, H, b)


def jars():
    W, H = 820, 520
    b = panel(W, H)
    for k, (x, lab, c) in enumerate(((150, "2008–09", "#a68a63"), (480, "2025–26", MUDC))):
        b += f"<rect x='{x}' y='140' width='190' height='260' rx='24' fill='{c}' opacity='.75' stroke='{LIGHT}' stroke-width='8'/>"
        b += f"<rect x='{x + 20}' y='100' width='150' height='50' rx='10' fill='#a7b3bf' stroke='{INK}' stroke-width='5'/>"
        b += f"<rect x='{x + 24}' y='240' width='142' height='66' rx='8' fill='{CREAM}'/>" + T(x + 95, 284, 30, lab, INK, "middle", extra="")
        b += T(x + 95, 450, 26, ("old samples", "new samples")[k], LIGHT, "middle")
    svg("jars", W, H, b)


def mud_section():
    """Scene 48: a riverbed cross-section (Illustration). Full frame; key content above y 720."""
    W, H = 1920, 1080
    b = f"<rect width='{W}' height='{H}' fill='{BG}'/>"
    b += f"<path d='M0,180 L1920,180 L1920,470 C1500,560 420,560 0,470 Z' fill='{MUDC}' opacity='.45'/>"
    b += f"<path d='M0,470 C420,560 1500,560 1920,470 L1920,1080 L0,1080 Z' fill='#5f4a2e'/>"
    b += "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{ABOVE}' opacity='.85'/>"
                 for x, y, r in ((300, 560, 9), (520, 600, 11), (700, 585, 8), (930, 620, 12), (1120, 600, 9), (1340, 615, 11),
                                 (1500, 590, 8), (1680, 560, 10), (820, 660, 7), (1240, 670, 8), (420, 640, 7)))
    b += T(960, 250, 34, "water", LIGHT, "middle") + T(960, 760, 34, "riverbed mud", LIGHT, "middle")
    b += T(1880, 740, 24, "dots: arsenic in the mud · drawn, not to scale", MUTED, "end", extra="")   # QC: above the subtitles
    svg("mud_section", W, H, b)


def rain_lines():
    """Scene 50: schematic only, no values: after heavy rain the Kok line dips, the Sai line stays above the 1x line."""
    W, H = 1100, 560
    b = panel(W, H)
    x0, x1, y1x = 90, 1040, 380
    b += P(f"M{x0},470 L{x1},470", MUTED, 4) + P(f"M{x0},80 L{x0},470", MUTED, 4)
    b += P(f"M{x0},{y1x} L{x1},{y1x}", "#ffffff", 4, extra="stroke-dasharray='16 12'") + T(x1 - 6, y1x - 12, 22, "1× limit", LIGHT, "end")
    kok = [(x0, 300), (300, 280), (480, 300), (600, 430), (720, 440), (880, 360), (x1, 320)]
    sai = [(x0, 160), (300, 150), (480, 170), (600, 220), (720, 230), (880, 180), (x1, 160)]
    b += P(smooth(sai), SAI, 10) + P(smooth(kok), KOK, 10)
    b += f"<rect x='560' y='60' width='200' height='400' fill='{MEK}' opacity='.08'/>" + T(660, 100, 24, "heavy rain", MEK, "middle")
    b += T(x1, 140, 26, "Sai", SAI, "end") + T(x1, 305, 26, "Kok", KOK, "end")
    b += T(W / 2, 530, 20, "schematic: no values · Thai Pollution Control Department, 2025", MUTED, "middle", extra="")
    svg("rain_lines", W, H, b)


# ================================================================ chapter 5: people
def dot_grid():
    """Scene 57: 549 people tested, 31 above the reference level (coral). 27 columns x 21 rows minus 18."""
    W, H = 1040, 640
    b = panel(W, H)
    cols, r, g = 27, 8, 29
    marked = set(range(0, 549, 549 // 31))
    marked = set(sorted(marked)[:31])
    for i in range(549):
        x, y = 60 + (i % cols) * (g + 5), 50 + (i // cols) * g
        c = ABOVE if i in marked else "#5a6470"
        b += f"<circle cx='{x}' cy='{y}' r='{r + (2 if i in marked else 0)}' fill='{c}'/>"
    b += T(W / 2, 630, 20, "one dot = one person tested · 31 marked · urine tests", MUTED, "middle", extra="")
    svg("dot_grid", W, H, b)


def chilli_well():
    """Scene 56: a chilli field and a dug well on cream paper (Illustration; no person, no face)."""
    W, H = 1920, 1080
    b = f"<rect width='{W}' height='{H}' fill='{CREAM}'/>"
    b += f"<rect x='0' y='640' width='{W}' height='440' fill='#d9c8a4'/>"
    for row in range(5):
        y = 660 + row * 70
        b += P(f"M{700 + row * 30},{y} L1880,{y}", "#8a6a44", 8)
        for x in range(760 + row * 30, 1880, 90):
            b += P(f"M{x},{y} l0,-34", "#4f7a3c", 6) + f"<path d='M{x},{y - 30} q-6,26 6,40 q10,-14 4,-40 Z' fill='#e0533d' stroke='{INK}' stroke-width='3'/>"
    b += f"<ellipse cx='420' cy='700' rx='170' ry='50' fill='#a7b3bf' stroke='{INK}' stroke-width='7'/>"
    b += f"<path d='M250,700 L250,820 Q420,880 590,820 L590,700' fill='#c3ccd6' stroke='{INK}' stroke-width='7'/>"
    b += f"<ellipse cx='420' cy='700' rx='130' ry='34' fill='#2f5a70'/>"
    b += P("M300,700 L300,520 L540,520 L540,700", "#8a6a44", 12) + P("M420,520 L420,620", INK, 4)
    b += f"<rect x='396' y='600' width='48' height='40' rx='6' fill='#8a6a44' stroke='{INK}' stroke-width='4'/>"
    b += T(420, 470, 34, "a new well", INK, "middle", extra="") + T(1290, 560, 34, "chilli field by the Kok", INK, "middle", extra="")
    svg("chilli_well", W, H, b)


# ================================================================ chapter 7-8: the chain, the papers
def two_areas():
    W, H = 1100, 560
    b = panel(W, H) + f"<g transform='translate(6,120)'>{hills(W - 12, 160)}</g>" + three_rivers(W, 460)
    for x, y in ((380, 250), (720, 230)):
        b += f"<circle cx='{x}' cy='{y}' r='95' fill='{GOLDM}' fill-opacity='.18' stroke='{GOLDM}' stroke-width='7' stroke-dasharray='18 12'/>"
        b += badge(x, y, "gold", 44)
    b += T(W / 2, 90, 30, "2 gold-mining areas: inspect first", GOLDM, "middle")
    b += T(W - 30, 545, 20, "drawn: the areas' positions are not shown", MUTED, "end", extra="")
    svg("two_areas", W, H, b)


def gold_question():
    W, H = 1100, 420
    b = panel(W, H) + badge(150, 210, "gold", 70)
    b += (f"<defs><linearGradient id='fade' x1='0' x2='1'><stop offset='0' stop-color='{GOLDM}'/><stop offset='1' stop-color='{GOLDM}' stop-opacity='0'/>"
          f"</linearGradient></defs>")
    b += P("M240,210 C420,120 620,300 820,210", "url(#fade)", 16, extra="stroke-dasharray='30 16'")
    b += T(930, 260, 160, "?", LIGHT, "middle")
    b += T(W / 2, 390, 22, "no reliable source traces the gold", MUTED, "middle", extra="")
    svg("gold_question", W, H, b)


def chem_jar():
    b = (f"<path d='M70,30 L130,30 L130,70 L175,170 Q180,190 160,190 L40,190 Q20,190 25,170 L70,70 Z' fill='{CHEM}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
         f"<path d='M45,140 L155,140 L170,175 Q172,184 160,184 L40,184 Q28,184 30,175 Z' fill='{RARE}' opacity='.6'/>"
         f"<rect x='62' y='16' width='76' height='20' rx='6' fill='#a7b3bf' stroke='{INK}' stroke-width='5'/>")
    svg("icon_chem", 200, 200, b)


def tor_doc():
    W, H = 1920, 1080
    b = f"<rect width='{W}' height='{H}' fill='#20262e'/>"
    g = "<g transform='rotate(-2 1400 540)'>" + page(1060, 110, 680, 860)
    g += T(1400, 200, 40, "TERMS OF REFERENCE", INK, "middle", extra="") + T(1400, 244, 24, "joint water monitoring · Aug 2026 · 3 years", "#5b5a66", "middle", extra="")
    g += lines_block(1120, 300, 560, 12, 46)
    g += T(1400, 900, 22, "generic page drawn for this film", "#8a8590", "middle", extra="") + "</g>"
    svg("tor_doc", W, H, b + g)


def drafts(name, struck):
    """Scene 93: two drafts side by side; the signed text has the 'joint investigation of sources' line struck (Mongabay)."""
    W, H = 1920, 1080
    b = f"<rect width='{W}' height='{H}' fill='#20262e'/>"
    for k, (x, head, rot) in enumerate(((760, "DRAFT", -2), (1300, "SIGNED TEXT", 2))):
        g = f"<g transform='rotate({rot} {x + 250} 540)'>" + page(x, 150, 500, 740)
        g += T(x + 250, 230, 34, head, INK, "middle", extra="")
        g += lines_block(x + 50, 290, 400, 11, 44, skip=(5,))
        g += f"<rect x='{x + 36}' y='{290 + 5 * 44 - 30}' width='428' height='46' fill='{GOLD}' opacity='.5'/>"
        g += T(x + 50, 290 + 5 * 44 + 2, 24, "joint investigation of sources", INK, "start", extra="")
        if k == 1 and struck:
            g += P(f"M{x + 40},{290 + 5 * 44 - 8} L{x + 440},{290 + 5 * 44 - 4}", ABOVE, 9)
        g += "</g>"
        b += g
    b += T(1520, 990, 22, "generic pages drawn for this film · per Mongabay, which saw both drafts", "#8a8590", "middle", extra="")
    svg(name, W, H, b)


def quote_doc(name, title, sub, quote_lines, hl, foot):
    """A generic page with one highlighted passage (the quoted words are exact; the page is drawn)."""
    W, H = 1920, 1080
    b = f"<rect width='{W}' height='{H}' fill='#20262e'/>"
    g = "<g transform='rotate(-1.5 1300 540)'>" + page(760, 70, 1080, 930)
    g += T(1300, 160, 42, title, INK, "middle", extra="") + T(1300, 206, 24, sub, "#5b5a66", "middle", extra="")
    g += lines_block(840, 260, 920, 3, 40)
    y = 400
    for i, ln in enumerate(quote_lines):
        on = i in hl
        if on:
            g += f"<rect x='820' y='{y - 36}' width='960' height='50' fill='{GOLD}' opacity='.55'/>"
        g += T(840, y, 30, ln, INK if on else "#6b6a75", "start", extra="")
        y += 56
    g += lines_block(840, y + 20, 920, 3, 40)
    g += T(1300, 960, 22, foot, "#8a8590", "middle", extra="") + "</g>"
    svg(name, W, H, b + g)


def docs():
    quote_doc("trail_doc", "TRAIL SMELTER CASE", "United States / Canada · award of 11 March 1941",
              ["“… no State has the right to use or permit the use",
               "of its territory in such a manner as to cause injury",
               "by fumes in or to the territory of another or the",
               "properties or persons therein, when the case is of",
               "serious consequence and the injury is established",
               "by clear and convincing evidence.”"], {0, 1, 4, 5},
              "quoted from the award (UN Reports of International Arbitral Awards, vol. III) · page drawn for this film")
    quote_doc("stockholm_doc", "STOCKHOLM DECLARATION", "UN Conference on the Human Environment · 1972 · Principle 21",
              ["“… the responsibility to ensure that activities",
               "within their jurisdiction or control do not cause",
               "damage to the environment of other States or of",
               "areas beyond the limits of national jurisdiction.”"], {1},
              "quoted from Principle 21 · page drawn for this film")


# ================================================================ maps drawn for this film (schematic, not to scale)
def sai_schematic(name, W=1920, H=1080):
    """The Sai as the border: Tachileik (Myanmar) on the north bank, Mae Sai (Thailand) on the south bank, the bridge;
    the Sai flows east into the Ruak, the Ruak into the Mekong at the Golden Triangle. Schematic, not to scale."""
    v = H > W
    b = f"<rect width='{W}' height='{H}' fill='#141a21'/>"
    ry = H * (.42 if not v else .46)
    b += f"<rect x='0' y='0' width='{W}' height='{ry:.0f}' fill='{MM}' fill-opacity='.16'/>"
    b += f"<rect x='0' y='{ry:.0f}' width='{W}' height='{H - ry:.0f}' fill='{TH}' fill-opacity='.14'/>"
    sx1 = W * (.68 if not v else .72)
    sai = [(-20, ry + 10), (W * .2, ry - 14), (W * .4, ry + 12), (W * .55, ry - 6), (sx1, ry)]
    b += P(smooth(sai), "#0f3b34", 44) + P(smooth(sai), SAI, 30)
    ruak = [(sx1, H * .05), (sx1 + 10, ry * .5), (sx1, ry), (sx1 + W * .06, ry + H * .16), (W * .86, H * (.78 if not v else .70))]
    b += P(smooth(ruak), "#2d3b1c", 40) + P(smooth(ruak), RUAK, 26)
    mek = [(W * .80, -20), (W * .88, H * .3), (W * .86, H * .7), (W * .93, H + 20)]
    b += P(smooth(mek), "#3b4a52", 90) + P(smooth(mek), MEK, 70)
    bx = W * .36
    b += f"<rect x='{bx - 12:.0f}' y='{ry - 60:.0f}' width='24' height='120' rx='6' fill='#e8e2d4' stroke='{INK}' stroke-width='4'/>"
    fs = 44 if not v else 40
    b += T(W * .06, ry - 120, fs, "TACHILEIK", LIGHT) + T(W * .06, ry - 120 + fs * .9, fs * .62, "Myanmar", MM)
    b += T(W * .06, ry + 130, fs, "MAE SAI", LIGHT) + T(W * .06, ry + 130 + fs * .9, fs * .62, "Thailand", TH)
    b += T(bx + 22, ry - 74, 24, "bridge", LIGHT)
    b += T(W * .44, ry + 64, 34, "Sai", SAI) + T(sx1 - 14, H * .14, 34, "Ruak", RUAK, "end")
    b += T(W * .9, H * .22, 34, "Mekong", MEK, "end") + T(W * .84, H * (.86 if not v else .78), 26, "Golden Triangle", GOLD, "end")
    for x in (W * .12, W * .28, W * .5):
        b += arrow(x, ry - 2, x + 70, ry - 2, "#e8fff7", 5, 14)
    if W == 1080 and H < 1000:   # compact Short version: bottom-left, clear of the Mekong band
        b += T(40, H - 26, 24, "schematic map · not to scale · RBS", MUTED, "start", extra="")
    else:
        b += T(W - 30, H - 26, 22, "schematic map · not to scale · RBS", MUTED, "end", extra="")
    svg(name, W, H, b)


def thumb_tap():
    """Thumbnail B: a drawn tap with a coral OFF mark over a brown river (Illustration; title sits on the left)."""
    W, H = 1920, 1080
    b = f"<rect width='{W}' height='{H}' fill='#141a1c'/>"
    p = [(-60, 760), (500, 700), (1000, 760), (1500, 690), (2000, 740)]
    b += P(smooth(p), "#5f4a2e", 420) + P(smooth(p), MUDC, 360) + P(smooth(p), "#c9a06a", 110, extra="opacity='.3'")
    b += f"<g transform='translate(1060,150) scale(2.9)'>{tap_shape(0, 0, 1.0, on=False, water=MUDC)}</g>"
    b += off_badge(1640, 560, 120)
    svg("thumb_tap", W, H, b)


def rivers_map(name, W=1080, H=700, bbox=(98.55, 19.55, 100.55, 21.15), halo=False, labels=True):
    """A flat map drawn from real data: Natural Earth borders (pipeline/data/neighbours.geojson), Shan State
    (myanmar_regions.geojson), the Mekong (rivers.geojson); the Kok, Sai and Ruak from story.py's approximate lines."""
    import json
    import sys
    sys.path.insert(0, str(HERE))
    import story   # noqa: E402  (the river lines and towns: one source for maps and scenes)
    data = HERE.parent.parent / "pipeline" / "data"
    x0, y0, x1, y1 = bbox
    k = min(W / (x1 - x0) / math.cos(math.radians((y0 + y1) / 2)), H / (y1 - y0))
    cx = math.cos(math.radians((y0 + y1) / 2))
    ox = (W - (x1 - x0) * cx * k) / 2
    oy = (H - (y1 - y0) * k) / 2

    def pr(lon, lat):
        return ox + (lon - x0) * cx * k, oy + (y1 - lat) * k

    def poly(geom):
        ps = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        return "".join("M" + "L".join("%.1f,%.1f" % pr(*c) for c in ring) + "Z" for pg in ps for ring in pg)

    b = f"<defs><clipPath id='mc'><rect width='{W}' height='{H}'/></clipPath></defs><rect width='{W}' height='{H}' fill='#141a21'/><g clip-path='url(#mc)'>"
    tint = {"Myanmar": MM, "Thailand": TH, "Laos": LA, "China": CN}
    for f in json.load(open(data / "neighbours.geojson"))["features"]:
        n = f["properties"]["name"]
        if n in tint:
            b += f"<path d='{poly(f['geometry'])}' fill='{tint[n]}' fill-opacity='.22' stroke='{tint[n]}' stroke-width='3' stroke-opacity='.8'/>"
    for f in json.load(open(data / "myanmar_regions.geojson"))["features"]:
        if "Shan" in str(f["properties"].get("name", "")):
            b += f"<path d='{poly(f['geometry'])}' fill='{MM}' fill-opacity='.16' stroke='{MM}' stroke-width='4' stroke-dasharray='12 8'/>"
    for f in json.load(open(data / "rivers.geojson"))["features"]:
        if f["properties"]["name"] == "Mekong":
            g = f["geometry"]
            lines = g["coordinates"] if g["type"] == "MultiLineString" else [g["coordinates"]]
            for ln in lines:
                b += P("M" + "L".join("%.1f,%.1f" % pr(*c) for c in ln), MEK, 12)
    for pts_, c in ((story.KOK, KOK), (story.SAI, SAI), (story.RUAK, RUAK)):
        b += P("M" + "L".join("%.1f,%.1f" % pr(*c_) for c_ in pts_), c, 8)
    if halo:
        hx, hy = pr(*story.HEADWATERS)
        r = 22 / 111 * k
        b += f"<circle cx='{hx:.0f}' cy='{hy:.0f}' r='{r:.0f}' fill='{MM}' fill-opacity='.2' stroke='{GOLD}' stroke-width='5' stroke-dasharray='16 10'/>"
        b += T(hx, hy + r + 32, 24, "shared control, per SHRF", GOLD, "middle") + T(hx, hy + r + 58, 20, "area approximate · no sites", LIGHT, "middle")
    b += "</g>"
    if labels:
        for (lon, lat), txt, dx, dy, c in ((story.MAESAI, "Mae Sai", -12, 32, LIGHT), (story.TACHILEIK, "Tachileik", -14, -14, LIGHT),
                                           (story.CHIANGRAI, "Chiang Rai", 12, 24, LIGHT), (story.THATON, "Tha Ton", -12, 30, LIGHT),
                                           (story.TRIPOINT, "Golden Triangle", 16, -30, GOLD)):
            x, y = pr(lon, lat)
            b += f"<circle cx='{x:.0f}' cy='{y:.0f}' r='7' fill='#ffffff' stroke='{INK}' stroke-width='3'/>"
            b += T(x + dx, y + dy, 24, txt, c, "end" if dx < 0 else "start")
        for (lon, lat), txt, c in (((99.12, 20.78), "Kok", KOK), ((99.70, 20.55), "Sai", SAI), ((99.95, 20.66), "Ruak", RUAK),
                                   ((100.35, 20.55), "Mekong", MEK), ((99.2, 21.02), "SHAN STATE · MYANMAR", MM),
                                   ((99.0, 19.7), "THAILAND", TH), ((100.4, 20.95), "LAOS", LA)):
            x, y = pr(lon, lat)
            b += T(x, y, 26, txt, c, "middle")
    b += T(W - 16, H - 14, 18, "Map: RBS · borders: Natural Earth · Kok, Sai, Ruak drawn approximately", MUTED, "end", extra="")
    svg(name, W, H, b)


def thumb_border():
    """Thumbnail C: the Sai as the border, big labels on the right (the title sits on the left third)."""
    W, H = 1920, 1080
    b = f"<rect width='{W}' height='{H}' fill='#141a21'/>"
    ry = 560
    b += f"<rect x='0' y='0' width='{W}' height='{ry}' fill='{MM}' fill-opacity='.22'/><rect x='0' y='{ry}' width='{W}' height='{H - ry}' fill='{TH}' fill-opacity='.2'/>"
    sai = [(-20, ry + 10), (500, ry - 16), (1000, ry + 14), (1500, ry - 10), (1940, ry + 6)]
    b += P(smooth(sai), "#0f3b34", 90) + P(smooth(sai), SAI, 64) + P(smooth(sai), "#ffffff", 6, extra="stroke-dasharray='6 22' opacity='.9'")
    # Production QC (1 Jan 2027): the town and country labels made the frame busy; only the river keeps a label, on the far right
    # (well clear of the title, which ends at x ~1160 in this 1920 space), and the credit is burned in at the bottom, right of centre, past the title's dark gradient (the pipeline's
    # vertical credit for this layout touches the logo; the bottom-right stays clear for YouTube's timestamp)
    b += T(1840, 680, 64, "Sai", SAI, "end")
    b += T(1560, 1040, 32, "Map: RBS · schematic map, not to scale", LIGHT, "end")
    svg("thumb_border", W, H, b)


def carousel_pad(src, name, W=1080, H=700, box=(90, 150, 900, 520)):
    """A carousel copy of a drawing, placed lower and smaller so the slide header and the RBS mark stay clear."""
    inner = ART[src].replace("<svg xmlns='http://www.w3.org/2000/svg' ", f"<svg x='{box[0]}' y='{box[1]}' width='{box[2]}' height='{box[3]}' "
                             "preserveAspectRatio='xMidYMid meet' ", 1)
    inner = re.sub(r"(viewBox='[^']*') width='\d+' height='\d+'>", r"\1>", inner, count=1)
    ART[name] = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' width='{W}' height='{H}'>{inner}</svg>"


def car_people():
    W, H = 1100, 520
    b = panel(W, H) + tap_shape(70, 70, .95, on=False) + off_badge(300, 330, 46)
    b += f"<g transform='translate(420,120) scale(1.4)'>{ART_ICONS['icon_prawn']}</g>"
    b += T(800, 280, 150, "?", LIGHT, "middle")
    b += T(200, 470, 24, "taps cut", LIGHT, "middle") + T(560, 470, 24, "riverbed animals", LIGHT, "middle") + T(800, 470, 24, "illness link: none so far", LIGHT, "middle")
    svg("car_people_src", W, H, b)


def car_versus():
    W, H = 1100, 520
    b = panel(W, H)
    for k, (x, head, txt, c) in enumerate(((40, "Thailand", ["suspects mines", "upstream · lists", "33 suspected sites"], TH),
                                           (570, "Myanmar", ["own tests within", "national limits ·", "not published"], MM))):
        b += f"<rect x='{x}' y='60' width='490' height='400' rx='22' fill='#20262e' stroke='{c}' stroke-width='6'/>"
        b += T(x + 245, 130, 40, head, c, "middle") + "".join(T(x + 245, 220 + i * 56, 32, t, LIGHT, "middle") for i, t in enumerate(txt))
    svg("car_versus_src", W, H, b)


# ================================================================ icons (200 x 200, transparent)
ART_ICONS = {}


def icon(name, body, w=200, h=200):
    ART_ICONS[name] = body
    svg(name, w, h, body)


def icons():
    icon("icon_tap", tap_shape(6, 20, .9, on=True))
    icon("icon_field", "".join(P(f"M{30 + i * 35},180 Q{40 + i * 35},110 {30 + i * 35 + (10 if i % 2 else -10)},50", "#6FAF6A", 9) for i in range(5))
         + P("M10,182 L190,182", INK, 7))
    icon("icon_fish", f"<path d='M30,100 C70,40 140,40 165,100 C140,160 70,160 30,100 Z' fill='#7FD3B0' stroke='{INK}' stroke-width='7'/>"
                      f"<polygon points='160,100 196,62 196,138' fill='#7FD3B0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                      f"<circle cx='70' cy='90' r='9' fill='{INK}'/>")
    icon("icon_boat", f"<path d='M10,120 L190,120 L160,160 L40,160 Z' fill='#3b7de0' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                      + P("M100,120 L100,40", INK, 6) + f"<path d='M104,46 L150,110 L104,110 Z' fill='{CREAM}' stroke='{INK}' stroke-width='5'/>"
                      + P("M0,180 Q50,166 100,180 Q150,194 200,180", KOK, 7))
    icon("icon_truck", f"<rect x='10' y='60' width='120' height='80' rx='10' fill='{KOK}' stroke='{INK}' stroke-width='7'/>"
                       f"<path d='M130,85 L170,85 L192,115 L192,140 L130,140 Z' fill='#c3ccd6' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                       f"<circle cx='50' cy='150' r='20' fill='{INK}'/><circle cx='160' cy='150' r='20' fill='{INK}'/>"
                       + T(70, 110, 30, "H₂O", INK, "middle", extra=""))
    icon("icon_gold", badge(100, 100, "gold", 80))
    icon("icon_rare", badge(100, 100, "rare", 80))
    icon("icon_prawn", P("M40,120 C40,60 110,40 150,70 C170,85 165,120 140,130", "#F4A582", 26) + P("M140,130 L170,150 M140,130 L160,165", "#F4A582", 10)
                       + P("M60,70 C30,40 20,30 10,20 M70,64 C50,30 46,22 40,10", INK, 4) + f"<circle cx='62' cy='88' r='7' fill='{INK}'/>")
    icon("icon_snail", f"<circle cx='110' cy='100' r='56' fill='#c9a66b' stroke='{INK}' stroke-width='7'/>" + P("M110,100 m-30,0 a30,30 0 1 1 30,30 a16,16 0 1 1 -14,-16", INK, 5)
                       + f"<path d='M20,160 L170,160 Q180,150 160,140 L40,140 Q24,146 20,160 Z' fill='#b8a88a' stroke='{INK}' stroke-width='6'/>"
                       + P("M40,140 L28,104 M52,140 L48,102", INK, 4))
    icon("icon_mussel", f"<path d='M40,150 C20,90 90,30 160,50 C190,100 140,170 40,150 Z' fill='#3b4a6b' stroke='{INK}' stroke-width='7'/>"
                        + P("M50,140 C80,110 120,80 155,58", "#8fa3d9", 5) + P("M60,146 C100,120 140,100 165,80", "#8fa3d9", 4))
    icon("icon_catfish", f"<path d='M20,110 C60,60 140,70 170,100 C140,135 70,150 20,110 Z' fill='#8C98A4' stroke='{INK}' stroke-width='7'/>"
                         f"<polygon points='168,100 198,72 198,130' fill='#8C98A4' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                         + P("M30,112 C10,130 8,150 14,170 M34,106 C6,100 0,86 4,70", INK, 4) + f"<circle cx='50' cy='100' r='7' fill='{INK}'/>")
    icon("icon_well", f"<ellipse cx='100' cy='110' rx='70' ry='22' fill='#a7b3bf' stroke='{INK}' stroke-width='7'/>"
                      f"<path d='M30,110 L30,170 Q100,196 170,170 L170,110' fill='#c3ccd6' stroke='{INK}' stroke-width='7'/>"
                      + P("M50,110 L50,30 L150,30 L150,110", "#8a6a44", 9))
    icon("icon_bell", f"<path d='M100,30 C60,30 50,70 50,100 C50,130 40,145 30,155 L170,155 C160,145 150,130 150,100 C150,70 140,30 100,30 Z' "
                      f"fill='{GOLD}' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
                      f"<circle cx='100' cy='170' r='16' fill='{GOLD}' stroke='{INK}' stroke-width='7'/>"
                      f"<rect x='92' y='14' width='16' height='22' rx='6' fill='{GOLD}' stroke='{INK}' stroke-width='6'/>")
    icon("icon_check", f"<circle cx='100' cy='100' r='84' fill='#22c493' stroke='{INK}' stroke-width='8'/>" + P("M58,102 L88,132 L146,70", INK, 18))
    icon("icon_cross", f"<circle cx='100' cy='100' r='84' fill='{ABOVE}' stroke='{INK}' stroke-width='8'/>" + P("M66,66 L134,134 M134,66 L66,134", INK, 18))
    icon("icon_question", f"<circle cx='100' cy='100' r='84' fill='{GREY}' stroke='{INK}' stroke-width='8'/>" + T(100, 140, 120, "?", INK, "middle", extra=""))
    chem_jar()


def animals_row(name, W=1920, H=1080):
    """Scene 54 / Short 1: the riverbed animals the fisheries tests name as kinds (drawn icons, no species count implied)."""
    v = H > W
    b = f"<rect width='{W}' height='{H}' fill='{BG}'/>"
    b += f"<rect x='0' y='{H * .62:.0f}' width='{W}' height='{H * .38:.0f}' fill='#5f4a2e'/>"
    b += P(f"M0,{H * .62:.0f} C{W * .3},{H * .58:.0f} {W * .7},{H * .66:.0f} {W},{H * .61:.0f}", MUDC, 10)
    names = ("icon_prawn", "icon_snail", "icon_mussel", "icon_catfish")
    labs = ("prawns", "snails", "mussels", "some catfish")
    compact = W == 1080 and H < 1000   # Short 1 (Production QC): 1080x780, icons right of the left rail, all above the subtitles
    if compact:
        b = f"<rect width='{W}' height='{H}' fill='{BG}'/><rect x='0' y='{H * .5:.0f}' width='{W}' height='{H * .5:.0f}' fill='#5f4a2e'/>"
        b += P(f"M0,{H * .5:.0f} C{W * .3},{H * .47:.0f} {W * .7},{H * .53:.0f} {W},{H * .49:.0f}", MUDC, 10)
    for i, (k, lab) in enumerate(zip(names, labs)):
        if compact:
            x, y, s = (W * .47 if i % 2 == 0 else W * .80) - 100, (40 if i < 2 else H * .5 + 30), 1.0
            b += f"<g transform='translate({x:.0f},{y:.0f}) scale({s})'>{ART_ICONS[k]}</g>"
            b += T(x + 100, y + 236, 34, lab, LIGHT, "middle")
            continue
        if v:
            x, y, s = (W * .28 if i % 2 == 0 else W * .72) - 130, H * (.42 if i < 2 else .66) - 130, 1.3
        else:
            x, y, s = 190 + i * 420, H * .62 - 240, 1.3
        b += f"<g transform='translate({x:.0f},{y:.0f}) scale({s})'>{ART_ICONS[k]}</g>"
        b += T(x + 130, y + 300, 34, lab, LIGHT, "middle")
    b += T(W / 2, H - (24 if compact else 40), 22, "drawn icons · examples of riverbed kinds named in the reports", MUTED, "middle", extra="")
    svg(name, W, H, b)


def vertical_copies():
    """9:16 versions for the Shorts' first frames: the drawing centred on a 1080x1920 ink field, clear of the hook title."""
    for src, name, box in (("tap_off", "tap_off_v", (240, 420, 600, 700)), ("envelope_sealed", "envelope_v", (90, 460, 900, 640))):
        inner = ART[src].replace("<svg xmlns='http://www.w3.org/2000/svg' ", f"<svg x='{box[0]}' y='{box[1]}' width='{box[2]}' height='{box[3]}' "
                                 "preserveAspectRatio='xMidYMid meet' ", 1)
        inner = re.sub(r"(viewBox='[^']*') width='\d+' height='\d+'>", r"\1>", inner, count=1)
        ART[name] = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1080 1920' width='1080' height='1920'>"
                     f"<rect width='1080' height='1920' fill='{BG}'/>{inner}</svg>")


def main():
    OUT.mkdir(exist_ok=True)
    envelope("envelope_sealed")
    envelope("envelope_open", open_=True)
    icons()
    tap_river()
    taps()
    hills_to_tap()
    hills_mines("hills_mines")
    hills_mines("hills_runoff", runoff=True)
    magnet_uses()
    glasses_two()
    river_vs_tap()
    leach_cutaway()
    sulphide_cutaway()
    well_rock()
    jars()
    mud_section()
    rain_lines()
    dot_grid()
    chilli_well()
    two_areas()
    gold_question()
    tor_doc()
    drafts("drafts", False)
    drafts("drafts_struck", True)
    docs()
    sai_schematic("sai_schematic")
    sai_schematic("sai_schematic_v", 1080, 780)    # Short 1 (Production QC): short enough to sit between the rail row and the subtitles
    thumb_tap()
    rivers_map("rivers_map")
    rivers_map("rivers_map_halo", halo=True)
    rivers_map("rivers_map_v", 1080, 1200, bbox=(98.75, 19.55, 100.45, 21.1))
    thumb_border()
    animals_row("animals_row")
    animals_row("animals_row_v", 1080, 780)
    vertical_copies()
    car_people()
    car_versus()
    carousel_pad("car_people_src", "car_people")
    carousel_pad("car_versus_src", "car_versus")
    carousel_pad("hills_mines", "car_mines")
    del ART["car_people_src"], ART["car_versus_src"]
    for k, v in ART.items():   # write only what changed, so cached video segments keep their file stamps
        f = OUT / f"{k}.svg"
        if not f.exists() or f.read_text(encoding="utf-8") != v:
            f.write_text(v, encoding="utf-8")
    print(f"{len(ART)} drawings written to {OUT}")


if __name__ == "__main__":
    main()
