"""Episode 18: draws every RBS drawing, diagram and icon in art/ (VISUALS §8, G8).

Original vector art made for this film, in two worlds (VISUALS §2.1):
- diagrams and graphics on the ink panel (basin, hydropower, run-of-river, flood pulse, flow chart, timing dial, ruler,
  well, sediment): schematic, never to scale unless said; labelled "Illustration" on screen;
- the drawn world on cream paper (voices, doodle river, treaty page): flat colours and ink line. The three voices are plain
  silhouettes (hat, net or rice sheaf) with NO face and no likeness; each is labelled Illustration on screen.

No AI images, no photographs, no fake age (no sepia, scratches or grain), no flags, no red "villain" tint for any country.
The brown -> blue-green ribbons are an illustration of the colour change NASA's Landsat 8 pair shows; they are captioned as
an illustration, never as a satellite photo.

Run:  python3 episodes/18-mekong/draw_art.py      (writes art/*.svg)
"""
import base64
import re
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "art"
FONTS = HERE.parent.parent / "pipeline" / "fonts"

# colour meaning (VISUALS §2.2)
GOLD, WATER, SEDI, BLUEG, FISH, POWER = "#E3B04B", "#6FC3DF", "#C8955A", "#5FD0C8", "#7FD3B0", "#F2C94C"
RAIN, SALT, DAMC, GREY = "#9FB8D0", "#F3EEE4", "#A7B3BF", "#8C98A4"
CN, MM, LA, TH, KH, VN = "#8FA3D9", "#C9A66B", "#B9A3E8", "#E5A0B8", "#5FB3A1", "#A8C66C"
INK, CREAM, CREAM2 = "#2B2A33", "#FBF5EA", "#F1E6D2"
PANEL, BG, LIGHT, MUTED, LAND, LAND2 = "#181D24", "#0F1216", "#F3EFE6", "#AEB6C0", "#2c333d", "#3a4350"
MUD, MUD2, GREEN, GREEN2 = "#9C7A4F", "#B48A57", "#3E5A3A", "#557A4C"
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


def arrow(x1, y1, x2, y2, c=WATER, w=8, head=22, bend=0.0, dash=""):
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
    """A gentle wavy centreline from x0 to x1 (list of points)."""
    out = []
    for i in range(61):
        t = i / 60
        out.append((x0 + (x1 - x0) * t, y + amp * math.sin(t * n * math.pi + seed)))
    return out


def smooth(p):
    """Catmull-Rom -> cubic bezier path through points."""
    d = f"M{p[0][0]:.1f},{p[0][1]:.1f}"
    for i in range(len(p) - 1):
        p0 = p[max(i - 1, 0)]
        p1, p2 = p[i], p[i + 1]
        p3 = p[min(i + 2, len(p) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d


# ================================================================ cold open: river line, pins, rings, envelopes, ribbons
def river_line():
    p = wave(10, 1670, 70, amp=9, n=4)
    d = smooth(p[::4] + [p[-1]])
    svg("river_line", 1680, 140, P(d, "#1d4a5c", 34) + P(d, WATER, 22) + P(d, "#bfe9f5", 4, extra="opacity='.7'"))


def pin(name, fill, ring="#0F1216", op=1.0):
    body = (f"<g opacity='{op}'><path d='M45,116 C30,86 6,66 6,42 A39,39 0 1 1 84,42 C84,66 60,86 45,116 Z' fill='{fill}' "
            f"stroke='{ring}' stroke-width='5'/><circle cx='45' cy='42' r='14' fill='{ring}' opacity='.55'/></g>")
    svg(name, 90, 120, body)


def ring_white():
    svg("ring_white", 120, 120, "<circle cx='60' cy='60' r='50' fill='none' stroke='#FFFFFF' stroke-width='8'/>"
                                 f"<circle cx='60' cy='60' r='50' fill='none' stroke='{GOLD}' stroke-width='3' opacity='.9'/>")


def envelope(name, open_=False):
    w, h = (420, 300) if not open_ else (420, 380)
    oy = 0 if not open_ else 80
    body = ""
    if open_:   # the flap open behind, a card rising out of it
        body += f"<polygon points='{pts([(20, oy + 40), (210, oy - 60), (400, oy + 40)])}' fill='{CREAM2}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
        body += (f"<rect x='70' y='{oy - 40}' width='280' height='200' rx='10' fill='#ffffff' stroke='{INK}' stroke-width='5'/>"
                 + T(210, oy + 40, 64, "2026", GOLD, "middle", extra="stroke='#2B2A33' stroke-width='4' paint-order='stroke'")
                 + "".join(f"<rect x='110' y='{oy + 70 + i * 22}' width='{200 - i * 40}' height='8' rx='4' fill='#c9c2b4'/>" for i in range(3)))
    body += f"<rect x='20' y='{oy + 40}' width='380' height='240' rx='16' fill='{CREAM}' stroke='{INK}' stroke-width='6'/>"
    body += P(f"M20,{oy + 270} L180,{oy + 150} M400,{oy + 270} L240,{oy + 150}", INK, 5, extra="opacity='.5'")
    if not open_:
        body += f"<polygon points='{pts([(24, oy + 46), (210, oy + 175), (396, oy + 46)])}' fill='{CREAM2}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
        body += f"<circle cx='210' cy='{oy + 175}' r='46' fill='{GOLD}' stroke='{INK}' stroke-width='5'/>"
        body += T(210, oy + 187, 30, "2026", INK, "middle", extra="")
    else:
        body += P(f"M24,{oy + 46} L210,{oy + 175} L396,{oy + 46}", INK, 5, extra="opacity='.35'")
    svg(name, w, h, body)


def ribbon(name, water, water2):
    """A flat aerial graphic of one river reach (banks, sandbars, the water): the same drawing, two colours."""
    W, H = 1920, 1080
    rnd = random.Random(7)
    body = f"<rect width='{W}' height='{H}' fill='{GREEN}'/>"
    for i in range(70):   # flat field patches
        x, y = rnd.uniform(-50, W), rnd.uniform(-50, H)
        body += f"<rect x='{x:.0f}' y='{y:.0f}' width='{rnd.uniform(80, 220):.0f}' height='{rnd.uniform(50, 140):.0f}' fill='{rnd.choice((GREEN2, '#4a6b40', '#5d7f4f', '#466340'))}' transform='rotate({rnd.uniform(-20, 20):.0f} {x:.0f} {y:.0f})' opacity='.8'/>"
    c = [(-80, 180), (300, 260), (620, 420), (880, 470), (1160, 560), (1450, 720), (1700, 800), (2000, 860)]
    d = smooth(c)
    body += P(d, "#6b5b3e", 330) + P(d, water, 280) + P(d, water2, 150, extra="opacity='.55'")
    for (x, y, rx, ry, a) in ((700, 470, 120, 34, 18), (1330, 650, 150, 36, 28)):   # sandbars
        body += f"<ellipse cx='{x}' cy='{y}' rx='{rx}' ry='{ry}' fill='#d9c49a' transform='rotate({a} {x} {y})' opacity='.9'/>"
    body += P(d, "#ffffff", 3, extra="opacity='.25' stroke-dasharray='30 40'")
    svg(name, W, H, body)


# ================================================================ icons (200 x 200, transparent)
def icon(name, body, w=200, h=200):
    svg(name, w, h, body)


def icons():
    icon("icon_fish", f"<path d='M30,100 C70,40 140,40 165,100 C140,160 70,160 30,100 Z' fill='{FISH}' stroke='{INK}' stroke-width='7'/>"
                      f"<polygon points='160,100 196,62 196,138' fill='{FISH}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                      f"<circle cx='70' cy='90' r='9' fill='{INK}'/>" + P("M100,70 Q115,100 100,130", INK, 5))
    stalk = "".join(P(f"M100,190 Q{100 + dx * .4:.0f},120 {100 + dx},{40 + abs(dx) * .5:.0f}", "#8a7a3a", 6) for dx in (-40, 0, 40))
    grains = "".join(f"<ellipse cx='{100 + dx + gx:.0f}' cy='{48 + abs(dx) * .5 + gy:.0f}' rx='9' ry='15' fill='{GOLD}' stroke='{INK}' stroke-width='3' transform='rotate({gx * 3:.0f} {100 + dx + gx:.0f} {48 + abs(dx) * .5 + gy:.0f})'/>"
                     for dx in (-40, 0, 40) for gx, gy in ((-14, 10), (14, 22), (-14, 38), (14, 52)))
    icon("icon_rice", stalk + grains)
    icon("icon_tree", f"<rect x='88' y='120' width='24' height='70' rx='6' fill='#8a6a44' stroke='{INK}' stroke-width='5'/>"
                      f"<circle cx='100' cy='85' r='62' fill='#6FAF6A' stroke='{INK}' stroke-width='7'/>"
                      f"<circle cx='70' cy='70' r='16' fill='#8fca82' opacity='.8'/>")
    dots = "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{SEDI}' stroke='{INK}' stroke-width='3'/>"
                   for x, y, r in ((60, 150, 22), (100, 155, 24), (140, 150, 22), (80, 115, 20), (120, 115, 20), (100, 80, 18),
                                   (40, 175, 12), (160, 175, 12)))
    icon("icon_sediment", P("M20,185 L180,185", INK, 6) + dots)
    icon("icon_battery", f"<rect x='30' y='55' width='130' height='90' rx='14' fill='{PANEL}' stroke='{POWER}' stroke-width='9'/>"
                         f"<rect x='160' y='80' width='16' height='40' rx='4' fill='{POWER}'/>"
                         f"<polygon points='100,62 70,108 95,108 84,140 122,90 98,90 112,62' fill='{POWER}'/>")
    icon("icon_bell", f"<path d='M100,30 C60,30 50,70 50,100 C50,130 40,145 30,155 L170,155 C160,145 150,130 150,100 C150,70 140,30 100,30 Z' "
                      f"fill='{GOLD}' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
                      f"<circle cx='100' cy='170' r='16' fill='{GOLD}' stroke='{INK}' stroke-width='7'/>"
                      f"<rect x='92' y='14' width='16' height='22' rx='6' fill='{GOLD}' stroke='{INK}' stroke-width='6'/>")
    icon("icon_dam", f"<rect x='10' y='70' width='86' height='110' fill='{WATER}' opacity='.85'/>"
                     f"<polygon points='96,40 130,40 160,180 96,180' fill='{DAMC}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                     f"<rect x='160' y='150' width='34' height='30' fill='{WATER}' opacity='.7'/>" + P("M10,180 L194,180", INK, 7))
    icon("icon_sand", f"<path d='M20,180 Q100,90 180,180 Z' fill='#d9c49a' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                      + P("M120,40 L120,110", INK, 7) + f"<path d='M95,110 L145,110 L135,140 L105,140 Z' fill='{DAMC}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
                      + P("M120,40 L170,40", INK, 7))
    icon("icon_storm", f"<path d='M50,120 C20,120 20,75 55,75 C60,40 115,35 125,70 C165,60 180,115 145,120 Z' fill='{RAIN}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
                       + "".join(P(f"M{x},140 L{x - 12},180", WATER, 7) for x in (70, 105, 140)))
    icon("icon_warn", f"<polygon points='100,18 188,176 12,176' fill='{GOLD}' stroke='{INK}' stroke-width='9' stroke-linejoin='round'/>"
                      f"<rect x='90' y='70' width='20' height='60' rx='8' fill='{INK}'/><circle cx='100' cy='150' r='11' fill='{INK}'/>")


def pylon():
    d = "M80,10 L40,200 M80,10 L120,200 M52,140 L108,140 M60,100 L100,100 M66,70 L94,70 M52,140 L100,100 M108,140 L60,100 M60,100 L94,70 M100,100 L66,70"
    arms = "M20,70 L140,70 M30,40 L130,40"
    svg("pylon", 160, 210, P(d, DAMC, 6) + P(arms, DAMC, 6) + "".join(f"<circle cx='{x}' cy='{y}' r='6' fill='{POWER}'/>"
                                                                     for x, y in ((20, 70), (140, 70), (30, 40), (130, 40))))


# ================================================================ diagrams on the ink panel
def basin_diagram():
    W, H = 760, 500
    b = panel(W, H)
    b += f"<path d='M60,120 C120,40 300,30 420,60 C560,90 700,80 720,170 C735,250 650,330 600,420 L180,440 C90,400 40,250 60,120 Z' fill='#223040' stroke='{GOLD}' stroke-width='5' stroke-dasharray='18 12'/>"
    main = smooth([(150, 110), (250, 190), (360, 250), (460, 330), (560, 410), (640, 470)])
    b += P(main, WATER, 16)
    for s in ([(90, 200), (180, 230), (300, 240)], [(420, 90), (400, 170), (380, 250)], [(650, 150), (560, 230), (480, 320)],
              [(200, 380), (330, 360), (450, 345)], [(690, 280), (620, 340), (560, 400)]):
        b += P(smooth(s), WATER, 7, extra="opacity='.85'")
    for x, y in ((150, 70), (330, 60), (600, 110)):
        b += "".join(P(f"M{x + i * 22},{y} L{x + i * 22 - 8},{y + 26}", RAIN, 5) for i in range(3))
    b += f"<rect x='560' y='452' width='170' height='40' rx='8' fill='#1d4a5c'/>"
    b += T(645, 480, 24, "the sea", WATER, "middle")
    b += T(110, 470, 24, "basin boundary", GOLD)
    b += T(300, 320, 24, "one river", WATER, "middle")
    b += T(560, 70, 22, "rain", RAIN, "middle")
    svg("basin_diagram", W, H, b)


def hydro_diagram():
    W, H = 760, 500
    b = panel(W, H)
    b += f"<rect x='40' y='150' width='300' height='280' fill='{WATER}' opacity='.75'/>" + P("M40,150 L300,150", "#bfe9f5", 4)
    b += f"<polygon points='300,90 360,90 430,430 300,430' fill='{DAMC}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
    b += P("M320,330 L470,410", "#4f7f99", 22) + P("M320,330 L470,410", WATER, 12)
    b += f"<circle cx='500' cy='415' r='38' fill='{PANEL}' stroke='{POWER}' stroke-width='8'/>"
    b += "".join(P(f"M500,415 L{500 + 30 * math.cos(a):.0f},{415 + 30 * math.sin(a):.0f}", POWER, 6) for a in (0, 2.09, 4.19))
    b += f"<rect x='470' y='230' width='70' height='110' rx='10' fill='{LAND2}' stroke='{POWER}' stroke-width='5'/>" + P("M500,377 L500,340", POWER, 6)
    b += f"<polygon points='508,250 488,285 503,285 495,315 520,278 505,278 514,250' fill='{POWER}'/>"
    b += arrow(545, 270, 680, 180, POWER, 7, 22, -.15, "14 10")
    b += f"<rect x='540' y='432' width='200' height='40' fill='{WATER}' opacity='.6'/>" + arrow(560, 452, 720, 452, WATER, 6, 18)
    b += T(170, 130, 26, "stored water", WATER, "middle") + T(330, 470, 24, "dam", DAMC, "middle")
    b += T(500, 220, 24, "generator", POWER, "middle") + T(640, 160, 26, "electricity", POWER, "middle")
    b += T(420, 380, 22, "turbine", MUTED, "end")
    svg("hydro_diagram", W, H, b)


def runofriver_diagram():
    W, H = 760, 500
    b = panel(W, H)
    b += f"<rect x='40' y='250' width='330' height='170' fill='{WATER}' opacity='.75'/>" + P("M40,250 L340,250", "#bfe9f5", 4)
    b += f"<rect x='410' y='290' width='320' height='130' fill='{WATER}' opacity='.65'/>"
    b += f"<polygon points='340,200 410,200 430,420 340,420' fill='{DAMC}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
    for i in range(4):
        b += f"<rect x='352' y='{232 + i * 44}' width='46' height='22' rx='4' fill='#4f7f99'/>"
    b += arrow(70, 330, 320, 330, "#e8f7fc", 7, 22) + arrow(440, 350, 700, 350, "#e8f7fc", 7, 22)
    dots = "".join(f"<circle cx='{x}' cy='{y}' r='{r}' fill='{SEDI}'/>" for x, y, r in
                   ((250, 410, 12), (280, 405, 13), (310, 408, 12), (295, 390, 10), (265, 392, 9), (325, 395, 9), (230, 412, 8)))
    b += dots
    b += f"<path d='M180,300 C195,285 220,285 232,300 C220,315 195,315 180,300 Z' fill='{FISH}' stroke='{INK}' stroke-width='4'/>"
    b += T(205, 285, 26, "?", GOLD, "middle")
    b += T(200, 230, 24, "the river keeps flowing", LIGHT, "middle") + T(575, 270, 24, "out below the dam", LIGHT, "middle")
    b += T(280, 465, 22, "sediment can settle", SEDI, "middle") + T(385, 185, 22, "low dam", DAMC, "middle")
    b += T(90, 100, 26, "no whole season of water stored", MUTED)
    b += P("M90,120 L560,120", GREY, 3, extra="stroke-dasharray='8 8'")
    svg("runofriver_diagram", W, H, b)


MONTHS = "J F M A M J J A S O N D".split()


def _hydro_axes(x0, y0, x1, y1, labels=True, col=MUTED):
    b = P(f"M{x0},{y1} L{x1},{y1} M{x0},{y1} L{x0},{y0}", col, 4)
    if labels:
        for i, m in enumerate(MONTHS):
            x = x0 + (i + .5) * (x1 - x0) / 12
            b += T(x, y1 + 36, 24, m, col, "middle", extra="")
    return b


def _curve(x0, x1, y_base, amp, base, flat=0.0):
    p = []
    for i in range(49):
        t = i / 48
        hump = math.exp(-((t - .67) / .17) ** 2)
        lvl = base + amp * (hump * (1 - flat) + flat * .45)
        p.append((x0 + (x1 - x0) * t, y_base - lvl))
    return p


def flood_pulse():
    W, H = 1920, 1080
    x0, y0, x1, y1 = 640, 210, 1820, 640
    b = f"<rect x='600' y='160' width='1260' height='560' rx='30' fill='{PANEL}' opacity='.94' stroke='#2c333d' stroke-width='4'/>"
    b += f"<rect x='{x0 + (x1 - x0) * 5 / 12:.0f}' y='{y0}' width='{(x1 - x0) * 5 / 12:.0f}' height='{y1 - y0}' fill='{WATER}' opacity='.10'/>"
    b += _hydro_axes(x0, y0, x1, y1)
    c = _curve(x0, x1, y1, 330, 40)
    b += f"<path d='{smooth(c[::3] + [c[-1]])} L{x1},{y1} L{x0},{y1} Z' fill='{WATER}' opacity='.35'/>" + P(smooth(c[::3] + [c[-1]]), WATER, 9)
    b += T(x0 + (x1 - x0) * 7.5 / 12, y0 + 40, 32, "wet season: the river swells", WATER, "middle")
    b += T(x0 + (x1 - x0) * 1.5 / 12, y1 - 80, 28, "dry season: low", MUTED)
    b += T(x0 + 20, y0 + 30, 24, "water level", MUTED, extra="")
    svg("flood_pulse", W, H, f"<rect width='{W}' height='{H}' fill='{BG}'/>" + b)


def flow_chart(name, after):
    W, H = 800, 480
    x0, y0, x1, y1 = 70, 60, 770, 390
    b = panel(W, H) + _hydro_axes(x0, y0, x1, y1)
    nat = _curve(x0, x1, y1, 260, 30)
    dn = smooth(nat[::3] + [nat[-1]])
    if after:
        reg = _curve(x0, x1, y1, 260, 30, flat=.42)
        reg = [(x, y - 45 * (1 - math.exp(-((i / 48 - .67) / .17) ** 2)) * (1 if (i / 48 < .4 or i / 48 > .9) else .4)) for i, (x, y) in enumerate(reg)]
        dr = smooth(reg[::3] + [reg[-1]])
        b += P(dn, MUTED, 5, extra="stroke-dasharray='14 10' opacity='.8'") + P(dr, WATER, 9)
        b += T(x1 - 10, y0 + 24, 24, "with dams", WATER, "end") + T(x1 - 10, y0 + 54, 22, "dashed: without", MUTED, "end", extra="")
        b += arrow(170, 360, 170, 300, GOLD, 6, 18) + arrow(540, 90, 540, 150, GOLD, 6, 18)
    else:
        b += P(dn, WATER, 9) + T(x1 - 10, y0 + 24, 24, "natural flow", WATER, "end")
    b += T(x0 + 12, y0 + 6, 20, "flow", MUTED, extra="")
    svg(name, W, H, b)


def timing_dial():
    W = H = 400
    cx, cy, r = 200, 200, 175
    b = f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='{PANEL}' stroke='{GOLD}' stroke-width='10'/>"
    for i, m in enumerate(MONTHS):
        a = -math.pi / 2 + i * math.pi / 6
        b += P(f"M{cx + (r - 18) * math.cos(a):.0f},{cy + (r - 18) * math.sin(a):.0f} L{cx + (r - 34) * math.cos(a):.0f},{cy + (r - 34) * math.sin(a):.0f}", MUTED, 5)
        b += T(cx + (r - 58) * math.cos(a), cy + (r - 58) * math.sin(a) + 9, 26, m, LIGHT, "middle", extra="")
    b += f"<rect x='{cx - 34}' y='{cy - 80}' width='68' height='160' rx='14' fill='#223040' stroke='{LIGHT}' stroke-width='5'/>"
    b += f"<rect x='{cx - 28}' y='{cy - 10}' width='56' height='84' rx='10' fill='{WATER}'/>"
    for i in range(5):
        b += P(f"M{cx + 34},{cy - 60 + i * 30} L{cx + 50},{cy - 60 + i * 30}", LIGHT, 4)
    b += P(f"M{cx},{cy} L{cx + 105 * math.cos(-0.4):.0f},{cy + 105 * math.sin(-0.4):.0f}", GOLD, 9)
    b += f"<circle cx='{cx}' cy='{cy}' r='12' fill='{GOLD}'/>"
    svg("timing_dial", W, H, b)


def ruler_82():
    W, H = 520, 560
    b = panel(W, H)
    sea = 430
    b += f"<rect x='20' y='{sea}' width='480' height='{H - sea - 20}' fill='{WATER}' opacity='.55'/>" + P(f"M20,{sea} L500,{sea}", "#bfe9f5", 5)
    b += f"<path d='M200,{sea} L200,180 L500,180 L500,{sea} Z' fill='#6a5a3a' stroke='{INK}' stroke-width='5'/>"
    b += f"<rect x='200' y='160' width='300' height='24' fill='{VN}'/>"
    for i in range(10):
        b += P(f"M{230 + i * 28},160 L{224 + i * 28},128", "#9DBF6A", 5)
    b += f"<rect x='90' y='170' width='60' height='{sea - 170}' fill='#f6e7b8' stroke='{INK}' stroke-width='5'/>"
    for k in range(0, 9):
        y = sea - k * (sea - 180) / 8.2
        b += P(f"M90,{y:.0f} L{120 if k % 2 else 132},{y:.0f}", INK, 4)
    b += P("M150,180 L196,180", GOLD, 5) + T(150, 162, 34, "82 cm", GOLD, "start")
    b += T(260, sea + 50, 26, "sea level", "#e8f7fc", "start") + T(350, 230, 22, "delta land", LIGHT, "middle")
    b += T(120, sea + 50, 20, "0", LIGHT, "middle")
    b += T(260, 80, 22, "average height,", MUTED, "middle", extra="") + T(260, 108, 22, "not to scale", MUTED, "middle", extra="")
    svg("ruler_82", W, H, b)


def well_cutaway():
    W, H = 640, 540
    b = panel(W, H)
    layers = ((120, "#5c4b33"), (200, "#7a6446"), (300, "#4a5560"), (400, "#2f5a70"), (480, "#5c4b33"))
    prev = 100
    for y, c in layers:
        b += f"<rect x='20' y='{prev}' width='600' height='{y - prev}' fill='{c}'/>"
        prev = y
    b += f"<rect x='20' y='400' width='600' height='80' fill='{WATER}' opacity='.45'/>"
    b += f"<rect x='20' y='84' width='600' height='18' fill='{VN}'/>"
    b += f"<polygon points='420,84 420,40 470,14 520,40 520,84' fill='{CREAM2}' stroke='{INK}' stroke-width='5'/>"
    b += f"<rect x='300' y='40' width='22' height='400' fill='{DAMC}' stroke='{INK}' stroke-width='4'/>"
    b += f"<rect x='280' y='30' width='62' height='30' rx='6' fill='{DAMC}' stroke='{INK}' stroke-width='4'/>"
    b += arrow(311, 420, 311, 60, WATER, 6, 18)
    for x in (120, 200, 470, 540):
        b += arrow(x, 120, x, 170, GOLD, 6, 18)
    b += T(160, 460, 24, "groundwater", "#e8f7fc", "middle") + T(160, 260, 22, "clay squeezed", LIGHT, "middle")
    b += T(500, 150, 22, "land sinks", GOLD, "middle") + T(330, 30, 20, "pump", LIGHT, "start")
    svg("well_cutaway", W, H, b)


# ================================================================ full-frame drawings (1920 x 1080; key content above y 720)
def _frame_bg():
    return f"<rect width='1920' height='1080' fill='{BG}'/>"


def tonlesap(name, out):
    """The Tonle Sap reversal, schematic: the Mekong on the right, the Tonle Sap River to the lake on the left."""
    b = _frame_bg()
    lake = "M300,250 C420,150 760,170 880,260 C960,330 900,450 760,480 C560,520 340,470 270,390 C230,340 250,290 300,250 Z"
    b += f"<path d='{lake}' fill='{WATER}' opacity='{.55 if not out else .38}' stroke='#bfe9f5' stroke-width='5'/>"
    if not out:
        b += f"<path d='M230,230 C380,100 800,120 940,240 C1030,320 960,500 780,530 C560,570 300,520 220,420 C170,350 180,280 230,230 Z' fill='{WATER}' opacity='.18' stroke='{WATER}' stroke-width='3' stroke-dasharray='14 12'/>"
    trib = smooth([(860, 420), (1000, 470), (1150, 520), (1330, 560)])
    b += P(trib, WATER, 34, extra="opacity='.9'")
    mek = smooth([(1480, 40), (1440, 220), (1400, 420), (1360, 560), (1400, 760), (1480, 1000)])
    b += P(mek, "#4f9fbf", 70) + P(mek, WATER, 50)
    if not out:
        b += arrow(1320, 540, 950, 450, "#FFFFFF", 12, 34, -.08) + arrow(1450, 120, 1410, 420, "#FFFFFF", 9, 28, 0)
        b += T(1110, 610, 34, "wet season: water pushed INTO the lake", "#FFFFFF", "middle")
    else:
        b += arrow(950, 450, 1320, 545, "#FFFFFF", 12, 34, .08) + arrow(1380, 600, 1430, 900, "#FFFFFF", 9, 28, 0)
        b += T(1110, 640, 34, "dry season: the lake drains OUT", "#FFFFFF", "middle")
    b += T(580, 340, 40, "Tonle Sap lake", LIGHT, "middle") + T(1120, 470, 28, "Tonle Sap River", LIGHT, "middle")
    b += T(1560, 300, 36, "Mekong", WATER, "start")
    b += T(1550, 700, 24, "to the sea", MUTED, "start")
    b += T(1550, 745, 22, "schematic, not to scale", MUTED, "start")
    svg(name, 1920, 1080, b)


def sediment_flow():
    b = _frame_bg()
    b += "<path d='M900,60 L1100,300 L1250,180 L1400,330 L1560,140 L1800,380 L1920,300 L1920,0 L900,0 Z' fill='#3a4350'/>"
    riv = smooth([(1250, 210), (1230, 360), (1160, 470), (1240, 560), (1420, 610), (1640, 640), (1880, 660)])
    b += P(riv, MUD, 46) + P(riv, MUD2, 26)
    rnd = random.Random(3)
    for i in range(46):
        t = i / 45
        x = 1250 + (1880 - 1250) * t + rnd.uniform(-30, 30)
        y = 210 + 450 * min(1, t * 1.6) + rnd.uniform(-14, 14)
        b += f"<circle cx='{x:.0f}' cy='{y:.0f}' r='{rnd.uniform(5, 10):.0f}' fill='{SEDI}' opacity='.9'/>"
    b += f"<path d='M1500,720 C1600,660 1760,650 1920,660 L1920,760 L1500,760 Z' fill='#7a6446'/>"
    b += f"<rect x='0' y='760' width='1920' height='320' fill='#1d4a5c'/>"
    b += T(1020, 470, 32, "mud and sand from the mountains", SEDI, "end")
    b += T(1700, 720, 30, "the delta is built from it", LIGHT, "middle")
    b += T(1880, 60, 22, "schematic", MUTED, "end")
    svg("sediment_flow", 1920, 1080, b)


def sediment_trap():
    b = _frame_bg()
    b += f"<rect x='700' y='300' width='520' height='400' fill='{WATER}' opacity='.7'/>"
    b += f"<path d='M700,700 L700,560 C820,540 1000,560 1220,600 L1220,700 Z' fill='{SEDI}'/>"
    rnd = random.Random(5)
    for i in range(40):
        b += f"<circle cx='{rnd.uniform(720, 1200):.0f}' cy='{rnd.uniform(340, 540):.0f}' r='{rnd.uniform(4, 8):.0f}' fill='{SEDI}' opacity='.8'/>"
    b += f"<polygon points='1220,240 1290,240 1400,700 1220,700' fill='{DAMC}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
    b += f"<rect x='1400' y='620' width='480' height='80' fill='{BLUEG}' opacity='.75'/>"
    b += arrow(1440, 660, 1840, 660, "#FFFFFF", 7, 22)
    b += P("M700,700 L1880,700", "#5c4b33", 10)
    b += T(960, 640, 32, "sediment settles behind the dam", LIGHT, "middle")
    b += T(1640, 600, 28, "clearer water below", BLUEG, "middle")
    b += T(1880, 60, 22, "schematic", MUTED, "end")
    svg("sediment_trap", 1920, 1080, b)


def sand_dredger():
    b = _frame_bg()
    b += f"<rect x='0' y='420' width='1920' height='660' fill='#4f7f99' opacity='.55'/>" + P("M0,420 L1920,420", "#bfe9f5", 4)
    b += f"<path d='M0,720 C300,690 700,700 1000,690 C1300,680 1600,700 1920,690 L1920,1080 L0,1080 Z' fill='#d9c49a'/>"
    b += f"<path d='M820,340 L1460,340 L1400,440 L880,440 Z' fill='{DAMC}' stroke='{INK}' stroke-width='7' stroke-linejoin='round'/>"
    b += f"<path d='M940,340 Q1080,230 1220,340 Z' fill='#e2cfa0' stroke='{INK}' stroke-width='5'/>"
    b += f"<rect x='1300' y='250' width='90' height='90' fill='{LAND2}' stroke='{INK}' stroke-width='5'/>"
    b += P("M1330,250 L1600,150", DAMC, 12) + P("M1600,150 L1640,650", "#cfd6dd", 5)
    b += f"<path d='M1600,650 L1680,650 L1665,700 L1615,700 Z' fill='{DAMC}' stroke='{INK}' stroke-width='5'/>"
    b += arrow(1640, 690, 1640, 520, GOLD, 6, 20)
    b += T(1080, 520, 32, "sand dug from the riverbed", LIGHT, "middle")
    b += T(1880, 60, 22, "schematic", MUTED, "end")
    svg("sand_dredger", 1920, 1080, b)


def storm_tracks():
    b = _frame_bg()
    b += f"<path d='M900,0 L1920,0 L1920,300 C1700,320 1500,420 1380,560 C1280,680 1100,720 900,700 Z' fill='{LAND}'/>"
    b += f"<path d='M900,700 C1100,720 1280,680 1380,560 C1500,420 1700,320 1920,300 L1920,1080 L900,1080 Z' fill='#1d3a4a'/>"
    riv = smooth([(1150, 80), (1200, 260), (1180, 420), (1260, 600)])
    b += P(riv, WATER, 14)
    for (cx, cy, r) in ((1700, 760, 70), (1560, 900, 56)):
        sp = "".join(f"M{cx + r * math.cos(a):.0f},{cy + r * math.sin(a):.0f} Q{cx + r * .3 * math.cos(a + 1.2):.0f},{cy + r * .3 * math.sin(a + 1.2):.0f} {cx:.0f},{cy:.0f} "
                     for a in (0, 2.09, 4.19))
        b += P(sp, RAIN, 12) + f"<circle cx='{cx}' cy='{cy}' r='12' fill='{RAIN}'/>"
    b += arrow(1700, 680, 1420, 440, RAIN, 7, 24, .12, "18 14") + arrow(1560, 830, 1300, 560, RAIN, 7, 24, .1, "18 14")
    for x in (1080, 1150, 1220, 1290):
        b += P(f"M{x},140 L{x - 16},200", RAIN, 6)
    b += T(1660, 600, 30, "tropical storms", RAIN, "middle") + T(1060, 300, 28, "heavy rain washes mud", LIGHT, "end")
    b += T(1060, 340, 28, "into the river", LIGHT, "end")
    b += T(1880, 60, 22, "schematic, not a map", MUTED, "end")
    svg("storm_tracks", 1920, 1080, b)


def treaty_doc():
    b = f"<rect width='1920' height='1080' fill='#20262e'/>"
    b += f"<rect x='1050' y='110' width='700' height='880' rx='10' fill='{CREAM}' stroke='{INK}' stroke-width='6' transform='rotate(3 1400 550)'/>"
    g = "<g transform='rotate(3 1400 550)'>"
    g += T(1400, 200, 40, "AGREEMENT", INK, "middle", extra="") + T(1400, 246, 26, "on the Mekong River Basin · 1995", "#5b5a66", "middle", extra="")
    for i in range(12):
        y = 300 + i * 46
        if i == 5:
            g += f"<rect x='1110' y='{y - 30}' width='580' height='44' fill='{GOLD}' opacity='.55'/>"
            g += T(1130, y, 28, "reasonable and equitable use", INK, "start", extra="")
        else:
            g += f"<rect x='1120' y='{y - 14}' width='{560 - (i % 3) * 60}' height='12' rx='6' fill='#c9c2b4'/>"
    g += T(1400, 900, 22, "generic page drawn for this film", "#8a8590", "middle", extra="") + "</g>"
    svg("treaty_doc", 1920, 1080, b + g)


# ================================================================ cream-paper drawings: voices, doodle river
def voice(name, kind):
    """A plain silhouette with no face: a hat and a net (Thailand), a basket of fish (Cambodia), a rice sheaf (Vietnam)."""
    W, H = 380, 480
    b = f"<rect x='4' y='4' width='{W - 8}' height='{H - 8}' rx='26' fill='{CREAM}' stroke='{INK}' stroke-width='6'/>"
    sil = "#3b3a46"
    b += f"<path d='M110,470 C110,360 130,300 190,290 C250,300 270,360 270,470 Z' fill='{sil}'/>"
    b += f"<ellipse cx='190' cy='240' rx='46' ry='54' fill='{sil}'/>"
    if kind == "vietnam":   # conical hat
        b += f"<polygon points='190,140 300,228 80,228' fill='{GOLD}' stroke='{INK}' stroke-width='6' stroke-linejoin='round'/>"
        b += "".join(P(f"M{272 - i * 22},{460 - i * 40} q-18,-40 10,-80", "#8a7a3a", 6) for i in range(3))
        b += "".join(f"<ellipse cx='{285 - i * 22}' cy='{372 - i * 40}' rx='8' ry='14' fill='{GOLD}'/>" for i in range(3))
    elif kind == "thai":   # wide-brim hat, a net over the shoulder
        b += f"<ellipse cx='190' cy='198' rx='92' ry='20' fill='#c9b48a' stroke='{INK}' stroke-width='5'/>"
        b += f"<path d='M140,198 Q190,140 240,198 Z' fill='#c9b48a' stroke='{INK}' stroke-width='5'/>"
        net = "".join(P(f"M{250 + i * 14},310 L{230 + i * 22},460", "#d9d2c3", 3) for i in range(6))
        net += "".join(P(f"M{240 + j * 4},{340 + j * 30} L{330 - j * 2},{340 + j * 30}", "#d9d2c3", 3) for j in range(4))
        b += net
    else:   # cambodia: a scarf headwrap, a basket of fish
        b += f"<path d='M140,230 Q190,160 240,230 L240,214 Q190,150 140,214 Z' fill='#5FB3A1' stroke='{INK}' stroke-width='5'/>"
        b += f"<path d='M250,380 L330,380 L318,450 L262,450 Z' fill='#c9955a' stroke='{INK}' stroke-width='5' stroke-linejoin='round'/>"
        b += "".join(f"<ellipse cx='{270 + i * 20}' cy='376' rx='14' ry='7' fill='{FISH}' stroke='{INK}' stroke-width='3'/>" for i in range(3))
    b += T(190, 60, 24, "drawn figure", "#6b6a75", "middle", extra="")
    svg(name, W, H, b)


def doodle_river():
    p = wave(10, 1750, 60, amp=18, n=5, seed=.6)
    d = smooth(p[::3] + [p[-1]])
    svg("doodle_river", 1760, 120, P(d, "#2b6f8a", 30) + P(d, "#8fd3ea", 18) + P(d, INK, 3, extra="opacity='.5' stroke-dasharray='2 18'"))


# ================================================================ Shorts and stills
def six_pins_signed():
    """Six pins down a winding river, source to sea; four ringed (signed 1995), China and Myanmar grey."""
    W, H = 1080, 1080
    b = f"<rect width='{W}' height='{H}' fill='{BG}'/>"
    riv = [(300, 60), (420, 200), (620, 300), (520, 460), (380, 600), (560, 760), (760, 880), (900, 1040)]
    d = smooth(riv)
    b += P(d, "#1d4a5c", 60) + P(d, WATER, 40)
    pins = [("China", 350, 120, False), ("Myanmar", 560, 270, False), ("Laos", 560, 420, True),
            ("Thailand", 400, 590, True), ("Cambodia", 600, 780, True), ("Vietnam", 830, 940, True)]
    for name, x, y, signed in pins:
        fill = "#FFFFFF" if signed else GREY
        op = 1 if signed else .8
        b += (f"<g transform='translate({x - 45},{y - 116})' opacity='{op}'><path d='M45,116 C30,86 6,66 6,42 A39,39 0 1 1 84,42 C84,66 60,86 45,116 Z' "
              f"fill='{fill}' stroke='{BG}' stroke-width='5'/><circle cx='45' cy='42' r='14' fill='{BG}' opacity='.55'/></g>")
        if signed:
            b += f"<circle cx='{x}' cy='{y - 74}' r='60' fill='none' stroke='{GOLD}' stroke-width='8'/>"
        lx = x + 90 if x < 700 else x - 90
        b += T(lx, y - 60, 44, name, LIGHT if signed else GREY, "start" if x < 700 else "end")
    b += T(60, 1040, 30, "ringed: signed 1995 · grey: not signed", MUTED, "start")
    svg("six_pins_signed", W, H, b)


def thumb_upstream():
    """Thumbnail C (fact-check condition 2): dam dots glowing on a dark upper river above a pale lower river. No flag, no
    country name, no "control", no tap. The title sits on the left (the key-art gradient), so the river runs down the right
    half; it leaves the frame at the bottom well left of the corner, which stays clear for YouTube's duration badge."""
    W, H = 1280, 720
    b = f"<defs><radialGradient id='gl'><stop offset='0' stop-color='{POWER}' stop-opacity='1'/><stop offset='1' stop-color='{POWER}' stop-opacity='0'/></radialGradient>" \
        f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#0a0d12'/><stop offset='1' stop-color='#1a2631'/></linearGradient></defs>"
    b += f"<rect width='{W}' height='{H}' fill='url(#sky)'/>"
    b += "<path d='M560,0 L1280,0 L1280,250 L1180,200 L1100,300 L1010,230 L930,330 L820,260 L700,330 L560,220 Z' fill='#202a35'/>"
    up = [(960, -20), (1010, 70), (980, 160), (1050, 240), (1030, 320), (1000, 400)]
    lo = [(1000, 400), (960, 470), (990, 560), (930, 650), (900, 740)]
    b += P(smooth(up), "#2c4a5e", 34) + P(smooth(up), "#3c6a85", 18)
    b += P(smooth(lo), "#7fb6cc", 46) + P(smooth(lo), "#d6eff7", 26)
    import itertools
    path = up
    dots = []
    for i in range(12):   # 12 dots spaced along the upper river (positions schematic)
        t = (i + .5) / 12 * (len(path) - 1)
        k = min(int(t), len(path) - 2); f = t - k
        dots.append((path[k][0] + (path[k + 1][0] - path[k][0]) * f, path[k][1] + (path[k + 1][1] - path[k][1]) * f))
    for x, y in dots:
        b += f"<circle cx='{x:.0f}' cy='{y:.0f}' r='40' fill='url(#gl)' opacity='.9'/><circle cx='{x:.0f}' cy='{y:.0f}' r='11' fill='#fff6d0'/>"
    svg("thumb_upstream", W, H, b)


def carousel_pad(src, name, W=1080, H=700, box=(90, 150, 900, 520)):
    """A carousel copy of a drawing, placed lower and smaller so the slide header and the RBS mark stay clear."""
    inner = ART[src].replace("<svg xmlns='http://www.w3.org/2000/svg' ", f"<svg x='{box[0]}' y='{box[1]}' width='{box[2]}' height='{box[3]}' "
                             "preserveAspectRatio='xMidYMid meet' ", 1)
    inner = re.sub(r"(viewBox='[^']*') width='\d+' height='\d+'>", r"\1>", inner, count=1)   # no duplicate size attributes
    ART[name] = f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {W} {H}' width='{W}' height='{H}'>{inner}</svg>"


def main():
    OUT.mkdir(exist_ok=True)
    river_line()
    pin("pin_white", "#FFFFFF")
    pin("pin_grey", GREY, op=.85)
    ring_white()
    envelope("envelope_sealed")
    envelope("envelope_open", open_=True)
    ribbon("ribbon_brown", MUD, MUD2)
    ribbon("ribbon_blue", "#3f9e9b", BLUEG)
    icons()
    pylon()
    basin_diagram()
    hydro_diagram()
    runofriver_diagram()
    flood_pulse()
    flow_chart("flow_chart_before", False)
    flow_chart("flow_chart_after", True)
    timing_dial()
    ruler_82()
    well_cutaway()
    tonlesap("tonlesap_reversal", False)
    tonlesap("tonlesap_reversal_out", True)
    sediment_flow()
    sediment_trap()
    sand_dredger()
    storm_tracks()
    treaty_doc()
    voice("voice_thai", "thai")
    voice("voice_cambodia", "cambodia")
    voice("voice_vietnam", "vietnam")
    doodle_river()
    six_pins_signed()
    thumb_upstream()
    carousel_pad("flow_chart_after", "car_flow")
    carousel_pad("tonlesap_reversal", "car_reversal")
    carousel_pad("six_pins_signed", "car_pins", box=(330, 30, 460, 460))
    for k, v in ART.items():   # write only what changed, so cached video segments keep their file stamps
        f = OUT / f"{k}.svg"
        if not f.exists() or f.read_text(encoding="utf-8") != v:
            f.write_text(v, encoding="utf-8")
    print(f"{len(ART)} drawings written to {OUT}")


if __name__ == "__main__":
    main()
