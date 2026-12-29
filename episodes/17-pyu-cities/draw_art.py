"""Episode 17: draws every RBS drawing and diagram in art/ (VISUALS §5 map S, §8 illustrations, G2/G3 graphics).

Original vector art made for this film. Two worlds (VISUALS §2.1):
- the drawn world: cream paper, ink line, flat colours; things nobody photographed. Labelled "Illustration" on screen
  (the scene or shot carries "reconstruction": "illustration", or the overlay carries "label"). No faces, no ageing,
  no sepia, no invented script: inscription faces, coins and pages carry ruled lines or typeset Latin text only.
- the evidence world: diagrams on the ink panel (map S, timelines, icons, comparison cards). Not illustrations.

Map S (the Sri Ksetra site diagram) is our own generalised geometry, built only from the feature list in RESEARCH.md
("Visual sources" C: features and compass relations). It is not a tracing of Stargardt & Amable's figures. All sk_*
layers share one 1000 x 1000 viewBox (5.5 km across, about 182 units per km) and are placed in the same box on screen.

Run:  python3 episodes/17-pyu-cities/draw_art.py      (writes art/*.svg)
"""
import json
import math
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "art"
DATA = HERE.parent.parent / "pipeline" / "data"

INK, CREAM, CREAM2 = "#2B2A33", "#FBF5EA", "#F1E6D2"
PYU, WATER, BRICK, FIELD, BAGAN = "#E3B04B", "#6FC3DF", "#C8643B", "#9DBF6A", "#B9A3E8"
GREY, RED, PANEL, BG, LIGHT = "#8C98A4", "#E5484D", "#181D24", "#0F1216", "#F3EFE6"
INDIA, CHINA, SAND, STONE = "#E58FB0", "#8FA3D9", "#C9A66B", "#B9B1A3"
FONT = "font-family:RFredoka,Arial,sans-serif;font-weight:700"
TITLEF = "font-family:RLilita,RFredoka,Arial,sans-serif"
FONTS = HERE.parent.parent / "pipeline" / "fonts"


def _font_css():
    """SVGs shown as images cannot load the page's web fonts: embed the two house fonts (Fredoka, Lilita One) as data."""
    import base64
    out = ""
    for fam, f in (("RFredoka", "fredoka-latin-700-normal.woff2"), ("RLilita", "lilita-one-latin-400-normal.woff2")):
        b = base64.b64encode((FONTS / f).read_bytes()).decode()
        out += f"@font-face{{font-family:{fam};src:url(data:font/woff2;base64,{b}) format('woff2');}}"
    return out
ART = {}


def svg(name, w, h, body, bg=None, rx=0):
    b = f"<rect width='{w}' height='{h}' rx='{rx}' fill='{bg}'/>" if bg else ""
    fonts = _font_css() if "<text" in body else ""
    ART[name] = (f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 {w} {h}' width='{w}' height='{h}'>"
                 f"<defs><style>{fonts}text{{{FONT}}}</style></defs>{b}{body}</svg>")


HALO = "stroke='#0F1216' stroke-width='5' paint-order='stroke' stroke-linejoin='round'"


def T(x, y, s, txt, fill=LIGHT, anchor="start", extra=""):
    return f"<text x='{x}' y='{y}' font-size='{s}' fill='{fill}' text-anchor='{anchor}' {extra}>{txt}</text>"


def pts(p):
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)


def paper(w, h, horizon=None, sky=CREAM, ground=CREAM2):
    """Cream paper with a faint dot texture (as the doodle scenes); optional horizon."""
    out = (f"<defs><pattern id='dots' width='34' height='34' patternUnits='userSpaceOnUse'>"
           f"<circle cx='17' cy='17' r='1.7' fill='rgba(34,32,42,.07)'/></pattern></defs>"
           f"<rect width='{w}' height='{h}' fill='{sky}'/>")
    if horizon:
        out += f"<rect y='{horizon}' width='{w}' height='{h - horizon}' fill='{ground}'/>"
    return out + f"<rect width='{w}' height='{h}' fill='url(#dots)'/>"


def palm(x, y, s=1.0, c=INK):
    """A toddy palm: thin trunk, a fan of fronds (ink line)."""
    tr = f"<path d='M{x},{y} q{8 * s},{-110 * s} {-4 * s},{-230 * s}' stroke='{c}' stroke-width='{7 * s}' fill='none' stroke-linecap='round'/>"
    top = (x - 4 * s, y - 230 * s)
    fr = "".join(f"<path d='M{top[0]:.0f},{top[1]:.0f} q{math.cos(a) * 50 * s:.0f},{math.sin(a) * 50 * s - 30 * s:.0f} "
                 f"{math.cos(a) * 95 * s:.0f},{math.sin(a) * 95 * s:.0f}' stroke='{c}' stroke-width='{6 * s}' fill='none' stroke-linecap='round'/>"
                 for a in [math.radians(d) for d in (-170, -140, -110, -75, -40, -10, 15, -195)])
    return tr + fr


# ================================================================ map S: the Sri Ksetra site diagram (1000 x 1000)
CX, CY, R = 500, 515, 420          # wall circuit: 840 units across = 4.6 km (182 units/km); about 16.7 km²
KM = 1000 / 5.5


def circuit_pts(r=R, n=180, seed=4):
    rnd = random.Random(seed)
    ph = [rnd.uniform(0, 6.28) for _ in range(3)]
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (1 + .018 * math.sin(3 * a + ph[0]) + .012 * math.sin(5 * a + ph[1]) + .008 * math.sin(7 * a + ph[2]))
        out.append((CX + rr * math.cos(a), CY + rr * math.sin(a)))
    return out


GATES = [math.radians(d) for d in (-100, -55, -10, 30, 75, 118, 160, 205)]   # gate gaps (count not claimed)


def wall_path(r=R, gap=.06):
    """The wall as arcs between gate gaps (svg path)."""
    p = circuit_pts(r)
    n = len(p)
    def ang(i):
        return 2 * math.pi * i / n
    segs, cur = [], []
    for i in range(n + 1):
        a = ang(i % n)
        in_gap = any(abs(math.atan2(math.sin(a - g), math.cos(a - g))) < gap for g in GATES)
        if in_gap:
            if len(cur) > 1:
                segs.append(cur)
            cur = []
        else:
            cur.append(p[i % n])
    if len(cur) > 1:
        segs.append(cur)
    return " ".join("M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in s) for s in segs)


def ring(r, color, width, op=1.0, dash=""):
    return (f"<polygon points='{pts(circuit_pts(r))}' fill='none' stroke='{color}' stroke-width='{width}' "
            f"stroke-opacity='{op}' stroke-linejoin='round' {dash}/>")


NUCLEUS = (470, 492, 60, 44)
NTANK, STANK = (452, 238, 86, 40), (488, 772, 86, 40)
ETANK2, ETANK3 = (706, 410, 96, 190), (676, 340, 150, 330)
PALACE = (440, 468, 120, 96)
MON2 = {"Payagyi": (150, 150), "Payama": (858, 156), "Khin Ba": (452, 846), "Mathegya": (566, 858),
        "Yahanda": (214, 774), "Bawbawgyi": (520, 978)}
MON3 = [(300, 330), (640, 260), (360, 640), (620, 690), (260, 520), (400, 300), (700, 760), (330, 760), (590, 350),
        (780, 300), (240, 420), (420, 720)]
IRON = (408, 430)


def tank(b, fill=WATER, op=.92, rx=10):
    x, y, w, h = b
    return f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='{rx}' fill='{fill}' fill-opacity='{op}' stroke='#0F1216' stroke-width='3'/>"


def mdot(p, r=11, c=PYU):
    return f"<circle cx='{p[0]}' cy='{p[1]}' r='{r}' fill='{c}' stroke='#0F1216' stroke-width='3'/>"


def anvil(x, y, s=1.0):
    return (f"<g transform='translate({x},{y}) scale({s})'><path d='M-26,-8 h44 q10,0 14,8 h-20 v6 h-10 l6,14 h-24 l6,-14 h-10 v-6 h-20 z' "
            f"fill='{STONE}' stroke='#0F1216' stroke-width='3'/></g>")


CANALS = ["M538,258 C600,300 640,360 706,430", "M531,792 C590,720 650,640 706,560", "M452,258 C380,320 330,400 300,470",
          "M488,792 C420,760 340,700 290,620", "M802,500 C870,520 905,560 930,620", "M140,300 C200,330 240,360 270,400"]


def canals(op=.85, w=5):
    return "".join(f"<path d='{d}' fill='none' stroke='{WATER}' stroke-width='{w}' stroke-opacity='{op}' stroke-linecap='round'/>" for d in CANALS)


def fields():
    """Green hatching in patches inside the walls (ancient fields), clear of the palace and the tanks."""
    patches = [(150, 360, 230, 150), (170, 560, 200, 170), (300, 200, 150, 90), (580, 180, 150, 120), (300, 820, 140, 70),
               (590, 740, 120, 110), (600, 560, 80, 140), (340, 560, 90, 120)]
    out = ["<defs><pattern id='fh' width='16' height='16' patternUnits='userSpaceOnUse' patternTransform='rotate(35)'>"
           f"<line x1='0' y1='0' x2='0' y2='16' stroke='{FIELD}' stroke-width='5'/></pattern>"
           f"<clipPath id='inw'><polygon points='{pts(circuit_pts(R - 14))}'/></clipPath></defs><g clip-path='url(#inw)'>"]
    for x, y, w, h in patches:
        out.append(f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='14' fill='url(#fh)' fill-opacity='.85' stroke='{FIELD}' stroke-opacity='.5' stroke-width='2'/>")
    return "".join(out) + "</g>"


def burial_ticks():
    return "".join(f"<line x1='{x}' y1='{y}' x2='{x + 16}' y2='{y - 10}' stroke='{BRICK}' stroke-width='4' stroke-dasharray='5 4'/>"
                   for x, y in ((690, 760), (712, 780), (734, 800), (700, 800), (724, 822)))


def sk_base():
    hills = "".join(f"<ellipse cx='{120 + i * 6}' cy='{900 - i * 4}' rx='{210 - i * 38}' ry='{120 - i * 22}' fill='none' "
                    f"stroke='#55604a' stroke-width='3' stroke-opacity='{.55 + i * .08}' stroke-dasharray='{10 - i} 7'/>" for i in range(5))
    arrows = "".join(f"<path d='M{x},{y} l34,-24 m-12,-1 l12,1 l-4,12' stroke='{WATER}' stroke-opacity='.45' stroke-width='3' fill='none' "
                     f"stroke-linecap='round'/>" for x, y in ((830, 300), (880, 360), (900, 250), (930, 420)))
    sb = (f"<g transform='translate(40,58)'><rect width='{KM:.0f}' height='10' fill='{LIGHT}'/><rect x='{KM:.0f}' width='{KM:.0f}' height='10' "
          f"fill='none' stroke='{LIGHT}' stroke-width='3'/>{T(0, -12, 22, '0', LIGHT)}{T(KM, -12, 22, '1', LIGHT, 'middle')}"
          f"{T(2 * KM, -12, 22, '2 km', LIGHT, 'middle')}</g>")
    na = (f"<g transform='translate(955,60)'><path d='M0,-34 L14,14 L0,6 L-14,14 Z' fill='{LIGHT}'/>{T(0, 42, 24, 'N', LIGHT, 'middle')}</g>")
    grid = "".join(f"<line x1='{i * 100}' y1='0' x2='{i * 100}' y2='1000' stroke='#ffffff' stroke-opacity='.035' stroke-width='2'/>"
                   f"<line x1='0' y1='{i * 100}' x2='1000' y2='{i * 100}' stroke='#ffffff' stroke-opacity='.035' stroke-width='2'/>" for i in range(1, 10))
    return (f"<rect x='2' y='2' width='996' height='996' rx='26' fill='{PANEL}' stroke='#3a4250' stroke-width='4'/>" + grid + hills
            + T(70, 905, 20, 'hills', '#8a9479') + arrows + sb + na)


def p1():
    nx, ny, nw, nh = NUCLEUS
    earth = f"<path d='M452,258 C330,300 250,420 262,560 C276,690 380,770 488,792' fill='none' stroke='#9c8a6a' stroke-width='9' stroke-linecap='round' stroke-dasharray='2 0'/>"
    return (earth + tank(NTANK) + tank(STANK) + burial_ticks()
            + f"<rect x='{nx}' y='{ny}' width='{nw}' height='{nh}' rx='6' fill='{PYU}' stroke='#0F1216' stroke-width='3'/>" + anvil(*IRON))


def p2_walls(width=12):
    return (ring(R + 26, WATER, 14, .8) + f"<path d='{wall_path()}' fill='none' stroke='{BRICK}' stroke-width='{width}' stroke-linecap='round'/>")


def palace():
    x, y, w, h = PALACE
    return (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{PYU}' fill-opacity='.9' stroke='#0F1216' stroke-width='4'/>"
            f"<rect x='{x + 14}' y='{y + 14}' width='{w - 28}' height='{h - 28}' fill='none' stroke='#0F1216' stroke-width='3'/>")


def p2():
    mons = "".join(mdot(p) for p in MON2.values())
    return (canals() + p2_walls() + tank(NTANK) + tank(STANK) + tank(ETANK2) + palace() + anvil(*IRON) + burial_ticks() + mons)


def p3():
    more = "".join(mdot(p, 9) for p in MON3)
    ponds = "".join(f"<ellipse cx='{x}' cy='{y}' rx='{rx}' ry='{ry}' fill='{WATER}' fill-opacity='.85' stroke='#0F1216' stroke-width='3'/>"
                    for x, y, rx, ry in ((230, 680, 22, 14), (650, 470, 16, 12), (360, 420, 14, 10), (880, 700, 20, 14)))
    return (fields() + canals() + p2_walls() + tank(NTANK) + tank(STANK) + tank(ETANK3) + ponds + palace() + anvil(*IRON)
            + burial_ticks() + "".join(mdot(p) for p in MON2.values()) + more)


def p4():
    x, y, w, h = ETANK3
    return (f"<defs><pattern id='silt' width='14' height='14' patternUnits='userSpaceOnUse' patternTransform='rotate(-30)'>"
            f"<line x1='0' y1='0' x2='0' y2='14' stroke='#cfd6da' stroke-width='4'/></pattern></defs>"
            f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='#a9b6bd' fill-opacity='.9'/>"
            f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='url(#silt)' stroke='#0F1216' stroke-width='3'/>")


def glow(inner, color, sd=10):
    return (f"<defs><filter id='g' x='-20%' y='-20%' width='140%' height='140%'><feGaussianBlur stdDeviation='{sd}'/></filter></defs>"
            f"<g filter='url(#g)' opacity='.9'>{inner}</g><g>{inner}</g>")


def draw_map_s():
    B = 1000
    svg("sk_base", B, B, sk_base())
    svg("sk_p1", B, B, p1())
    svg("sk_p2", B, B, p2())
    svg("sk_p2_walls", B, B, p2_walls())
    svg("sk_p3", B, B, p3())
    svg("sk_p4", B, B, p4())
    water = canals(1, 9) + tank(NTANK, WATER, 1) + tank(STANK, WATER, 1) + tank(ETANK3, WATER, 1)
    svg("sk_water", B, B, glow(water, WATER, 12))
    svg("sk_walls_glow", B, B, glow(f"<path d='{wall_path()}' fill='none' stroke='{PYU}' stroke-width='16' stroke-linecap='round'/>", PYU, 14))
    kb = MON2["Khin Ba"]
    svg("sk_khinba", B, B, f"<circle cx='{kb[0]}' cy='{kb[1]}' r='40' fill='none' stroke='{PYU}' stroke-width='8'/>"
        f"<circle cx='{kb[0]}' cy='{kb[1]}' r='58' fill='none' stroke='{PYU}' stroke-width='3' stroke-opacity='.6'/>" + mdot(kb, 14, LIGHT))
    svg("sk_plan", B, B, sk_base() + p3())
    svg("sk_circuit", B, B, f"<polygon points='{pts(circuit_pts())}' fill='{PYU}' fill-opacity='.10' stroke='{PYU}' stroke-width='12' stroke-linejoin='round'/>")
    ticks = "".join(f"<line x1='{CX - R + i * KM:.1f}' y1='{CY - 16}' x2='{CX - R + i * KM:.1f}' y2='{CY + 16}' stroke='#0F1216' stroke-width='4'/>"
                    for i in range(0, 5))
    svg("sk_tape", B, B, f"<rect x='{CX - R}' y='{CY - 16}' width='{2 * R}' height='32' rx='4' fill='{PYU}' stroke='#0F1216' stroke-width='4'/>" + ticks
        + f"<rect x='{CX - 150}' y='{CY - 98}' width='300' height='62' rx='14' fill='#0F1216' fill-opacity='.85'/>"
        + T(CX, CY - 54, 38, 'about 4–5 km', LIGHT, 'middle'))
    svg("sk_palace", B, B, palace())
    svg("sk_monuments", B, B, "".join(mdot(p) for p in MON2.values()) + "".join(mdot(p, 9) for p in MON3))
    svg("sk_tanks", B, B, tank(NTANK) + tank(STANK) + tank(ETANK3))
    svg("sk_canals", B, B, canals(1, 7))
    svg("sk_fields", B, B, fields())


# ================================================================ the drawn world (cream paper; labelled "Illustration")
W16, H16 = 1920, 1080


def stroke(d, w=6, c=INK, fill="none", extra=""):
    return f"<path d='{d}' stroke='{c}' stroke-width='{w}' fill='{fill}' stroke-linecap='round' stroke-linejoin='round' {extra}/>"


def bricks(x, y, w, h, bw=64, bh=26, fill=BRICK):
    out = [f"<rect x='{x}' y='{y}' width='{w}' height='{h}' fill='{fill}' stroke='{INK}' stroke-width='6'/>"]
    rows = int(h // bh)
    for r in range(1, rows + 1):
        yy = y + r * bh
        if yy < y + h:
            out.append(f"<line x1='{x}' y1='{yy}' x2='{x + w}' y2='{yy}' stroke='{INK}' stroke-width='2.5' stroke-opacity='.55'/>")
    for r in range(rows + 1):
        off = (bw / 2) * (r % 2)
        xx = x + off + bw
        while xx < x + w:
            out.append(f"<line x1='{xx:.0f}' y1='{y + r * bh}' x2='{xx:.0f}' y2='{min(y + h, y + (r + 1) * bh)}' stroke='{INK}' stroke-width='2.5' stroke-opacity='.55'/>")
            xx += bw
    return "".join(out)


def sun(x, y, r=70):
    return f"<circle cx='{x}' cy='{y}' r='{r}' fill='#F6D58A' stroke='{INK}' stroke-width='5'/>"


def moat_tank():
    hz = 470
    b = paper(W16, H16, hz, "#FBF0DC", "#E9DDBF") + sun(1560, 200, 80)
    b += palm(1780, hz + 10, .9) + palm(1650, hz + 4, .75)
    b += bricks(560, 250, 900, 220)                            # the wall
    b += stroke("M560,250 h900", 8)
    b += f"<rect x='480' y='500' width='1100' height='100' rx='20' fill='{WATER}' stroke='{INK}' stroke-width='6'/>"  # moat
    b += "".join(stroke(f"M{x},{y} q20,-10 40,0", 4, "#ffffff", extra="stroke-opacity='.8'") for x, y in ((600, 545), (900, 535), (1250, 555), (1400, 535)))
    b += f"<path d='M1000,640 h540 l50,140 h-640 z' fill='{WATER}' stroke='{INK}' stroke-width='6'/>"   # the tank
    b += stroke("M980,640 h580", 10, "#9c8a6a")
    b += "".join(stroke(f"M{x},{y} q24,-12 48,0", 4, "#ffffff", extra="stroke-opacity='.8'") for x, y in ((1100, 700), (1300, 730), (1440, 690)))
    svg("moat_tank", W16, H16, b)


def salt_spring():
    hz = 520
    b = paper(W16, H16, hz, "#FBF0DC", "#E8DCC0")
    b += stroke("M700,520 q240,-180 520,-40 q200,-120 420,10 q120,-40 280,30", 6, INK, "#E3D3B0")
    b += f"<ellipse cx='1260' cy='760' rx='330' ry='120' fill='#ffffff' stroke='{INK}' stroke-width='6'/>"    # salt crust
    b += f"<ellipse cx='1260' cy='760' rx='250' ry='82' fill='{WATER}' stroke='{INK}' stroke-width='5'/>"      # the spring
    for i, x in enumerate((1150, 1250, 1350)):
        b += stroke(f"M{x},{700 - i * 5} q-30,-50 0,-100 q30,-50 0,-100 q-30,-50 0,-100", 6, "#b9b2a6", extra="stroke-opacity='.85'")
    for k, (x, y) in enumerate(((760, 900), (920, 950), (1600, 930), (1760, 880))):   # clay salt pans
        b += f"<ellipse cx='{x}' cy='{y}' rx='90' ry='34' fill='#C99872' stroke='{INK}' stroke-width='5'/>"
        b += f"<ellipse cx='{x}' cy='{y - 4}' rx='64' ry='20' fill='#ffffff' stroke='{INK}' stroke-width='3'/>"
    svg("salt_spring", W16, H16, b)


def hall_urns():
    b = paper(W16, H16)
    x0, y0, w, h = 790, 110, 960, 600
    b += f"<rect x='{x0}' y='{y0}' width='{w}' height='{h}' fill='#E9DCC2' stroke='{INK}' stroke-width='6'/>"
    b += f"<rect x='{x0 - 34}' y='{y0 - 34}' width='{w + 68}' height='{h + 68}' fill='none' stroke='{BRICK}' stroke-width='34'/>"
    b += f"<rect x='{x0 - 52}' y='{y0 - 52}' width='{w + 104}' height='{h + 104}' fill='none' stroke='{INK}' stroke-width='5'/>"
    b += f"<rect x='{x0 + w // 2 - 60}' y='{y0 + h + 14}' width='120' height='44' fill='{CREAM}'/>"    # doorway
    for r in range(5):
        for c in range(8):
            cx, cy = x0 + 72 + c * 116, y0 + 76 + r * 112
            b += f"<circle cx='{cx}' cy='{cy}' r='42' fill='#C99872' stroke='{INK}' stroke-width='5'/>"
            b += f"<circle cx='{cx}' cy='{cy}' r='26' fill='#B78360' stroke='{INK}' stroke-width='4'/>"   # closed lid
            b += f"<circle cx='{cx}' cy='{cy}' r='7' fill='{INK}'/>"
    svg("hall_urns", W16, H16, b)


def dry_earth():
    hz = 610
    b = paper(W16, H16, hz, "#FBEBD0", "#DCC39A") + sun(1500, 230, 95)
    b += "".join(palm(x, hz + 6, s) for x, s in ((1180, .55), (1300, .7), (1640, .6), (1760, .8), (420, .5)))
    rnd = random.Random(8)
    for i in range(26):   # cracks in the dry ground
        x, y = rnd.uniform(80, 1860), rnd.uniform(hz + 50, 1060)
        d = f"M{x:.0f},{y:.0f}"
        for _ in range(3):
            x += rnd.uniform(-90, 90)
            y += rnd.uniform(-30, 30)
            d += f" L{x:.0f},{max(hz + 20, y):.0f}"
        b += stroke(d, 4, "#8E6F45", extra="stroke-opacity='.8'")
    svg("dry_earth", W16, H16, b)


def coin_rising_sun():
    b = paper(W16, H16)
    cx, cy, r = 1180, 440, 300
    b += f"<circle cx='{cx + 14}' cy='{cy + 18}' r='{r}' fill='#00000018'/>"
    b += f"<circle cx='{cx}' cy='{cy}' r='{r}' fill='#D9DCE0' stroke='{INK}' stroke-width='7'/>"
    b += f"<circle cx='{cx}' cy='{cy}' r='{r - 34}' fill='none' stroke='{INK}' stroke-width='4'/>"
    b += "".join(f"<circle cx='{cx + (r - 17) * math.cos(a):.1f}' cy='{cy + (r - 17) * math.sin(a):.1f}' r='7' fill='{INK}'/>"
                 for a in [2 * math.pi * k / 40 for k in range(40)])
    base = cy + 70
    b += f"<path d='M{cx - 120},{base} a120,120 0 0 1 240,0 z' fill='#BFC4CA' stroke='{INK}' stroke-width='6'/>"   # the rising sun
    b += "".join(stroke(f"M{cx + 140 * math.cos(a):.0f},{base - 140 * math.sin(a):.0f} L{cx + 215 * math.cos(a):.0f},{base - 215 * math.sin(a):.0f}", 9)
                 for a in [math.radians(d) for d in range(15, 170, 18)])
    b += stroke(f"M{cx - 210},{base} h420", 7)
    svg("coin_rising_sun", W16, H16, b)


def brick_fingers():
    b = paper(W16, H16)
    # a brick in perspective: top face, front, side
    b += f"<path d='M700,560 L1440,560 L1620,450 L880,450 Z' fill='#D27A50' stroke='{INK}' stroke-width='7'/>"
    b += f"<path d='M700,560 L1440,560 L1440,760 L700,760 Z' fill='{BRICK}' stroke='{INK}' stroke-width='7'/>"
    b += f"<path d='M1440,560 L1620,450 L1620,650 L1440,760 Z' fill='#A9502E' stroke='{INK}' stroke-width='7'/>"
    for i in range(3):   # three finger lines on the top face
        b += stroke(f"M{930 + i * 140},{535} C{990 + i * 140},{500} {1080 + i * 140},{500} {1150 + i * 140},{470}", 12, "#8a3e22")
    # an open hand from above (outline only)
    b += stroke("M960,300 C960,240 1000,210 1040,215 L1040,120 C1040,95 1076,95 1078,120 L1080,205 L1082,90 C1084,64 1120,64 1120,90 "
                "L1122,205 L1128,105 C1130,80 1166,82 1164,108 L1160,215 L1176,150 C1182,128 1214,134 1208,158 L1180,290 "
                "C1170,340 1120,370 1060,370 C1000,370 960,345 960,300 Z", 6, INK, "#F7E6CF")
    b += stroke("M1250,330 L1210,420", 5, INK, extra="stroke-dasharray='10 10'") + stroke("M1210,420 l-6,-24 m6,24 l20,-14", 5)
    svg("brick_fingers", W16, H16, b)


def figure_back(x, y, s=1.0, cloth="#FFFFFF"):
    """A person seen from behind in a plain white cotton wrap (no face): shoulders, arms at the sides, hair in a knot."""
    skin = "#B07A55"
    return (f"<g transform='translate({x},{y}) scale({s})'>"
            f"<path d='M-112,-330 C-130,-250 -128,-150 -118,-60' stroke='{skin}' stroke-width='30' fill='none' stroke-linecap='round'/>"
            f"<path d='M112,-330 C130,-250 128,-150 118,-60' stroke='{skin}' stroke-width='30' fill='none' stroke-linecap='round'/>"
            f"<path d='M-112,-330 C-130,-250 -128,-150 -118,-60' stroke='{INK}' stroke-width='36' fill='none' stroke-linecap='round' opacity='.0'/>"
            f"<path d='M-95,0 C-110,-120 -112,-260 -100,-345 C-60,-372 60,-372 100,-345 C112,-260 110,-120 95,0 Z' fill='{cloth}' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-100,-345 C-40,-300 40,-300 100,-345' stroke='{INK}' stroke-width='4' fill='none' stroke-opacity='.55'/>"
            f"<path d='M-80,-200 C-30,-170 40,-175 85,-215' stroke='{INK}' stroke-width='4' fill='none' stroke-opacity='.4'/>"
            f"<path d='M-70,-90 C-20,-70 40,-72 80,-100' stroke='{INK}' stroke-width='4' fill='none' stroke-opacity='.35'/>"
            f"<rect x='-26' y='-392' width='52' height='40' fill='{skin}' stroke='{INK}' stroke-width='5'/>"
            f"<circle cx='0' cy='-440' r='62' fill='{INK}'/>"
            f"<circle cx='0' cy='-505' r='28' fill='{INK}'/></g>")


def white_cloth():
    hz = 760
    b = paper(W16, H16, hz, "#FBF0DC", "#E9DDBF")
    b += figure_back(880, 1000, 1.25) + figure_back(1240, 1020, 1.35) + figure_back(1600, 1000, 1.2)
    
    svg("white_cloth", W16, H16, b)


def urn(cx, by, s=1.0, fill=STONE):
    return (f"<g transform='translate({cx},{by}) scale({s})'>"
            f"<path d='M-150,0 h300 l-20,-40 h-260 z' fill='#9E968A' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-110,-40 C-200,-140 -190,-300 -90,-360 L90,-360 C190,-300 200,-140 110,-40 Z' fill='{fill}' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-140,-370 C-100,-430 100,-430 140,-370 Z' fill='#A59D90' stroke='{INK}' stroke-width='7'/>"    # the lid, closed
            f"<rect x='-26' y='-458' width='52' height='44' rx='12' fill='#A59D90' stroke='{INK}' stroke-width='7'/>"
            f"<path d='M-150,-200 C-50,-180 50,-180 150,-200' stroke='{INK}' stroke-width='3' fill='none' stroke-opacity='.45'/></g>")


def urn_closed():
    b = paper(W16, H16, 860, CREAM, CREAM2) + urn(1240, 880, 1.25)
    svg("urn_closed", W16, H16, b)


def reliquary_leaves():
    b = paper(W16, H16, 820, CREAM, CREAM2)
    # cylindrical silver reliquary with a domed lid
    b += f"<ellipse cx='900' cy='820' rx='210' ry='50' fill='#9DA4AC' stroke='{INK}' stroke-width='6'/>"
    b += f"<path d='M690,820 V470 H1110 V820' fill='#D5DADF' stroke='{INK}' stroke-width='6'/>"
    b += f"<ellipse cx='900' cy='470' rx='210' ry='50' fill='#E6EAED' stroke='{INK}' stroke-width='6'/>"
    b += f"<path d='M700,470 C720,300 1080,300 1100,470' fill='#E6EAED' stroke='{INK}' stroke-width='6'/>"
    b += f"<circle cx='900' cy='325' r='26' fill='#C9CED3' stroke='{INK}' stroke-width='6'/>"
    b += "".join(f"<circle cx='{760 + i * 46}' cy='{640 + 8 * math.sin(i)}' r='16' fill='#C2C8CE' stroke='{INK}' stroke-width='4'/>" for i in range(7))
    # a stack of blank gold leaves, slightly fanned
    for i in range(6):
        y = 760 - i * 16
        b += (f"<g transform='rotate({-6 + i * 2.2} 1450 {y})'><rect x='1260' y='{y - 40}' width='380' height='80' rx='6' "
              f"fill='{PYU if i % 2 else '#EBC46B'}' stroke='{INK}' stroke-width='5'/>"
              f"<circle cx='1300' cy='{y}' r='8' fill='{INK}'/></g>")
    svg("reliquary_leaves", W16, H16, b)


# portrait canvases (used in 16:9 and in the 9:16 Shorts)
WP, HP = 1080, 1350


def pillar():
    b = paper(WP, HP, 1180, CREAM, CREAM2)
    b += f"<path d='M300,1180 L780,1180 L840,1240 L240,1240 Z' fill='#A59D90' stroke='{INK}' stroke-width='7'/>"   # plinth
    b += f"<path d='M360,1180 L380,170 L560,140 L560,1180 Z' fill='#C9C1B2' stroke='{INK}' stroke-width='7'/>"      # face 1
    b += f"<path d='M560,1180 L560,140 L700,170 L720,1180 Z' fill='#B1A899' stroke='{INK}' stroke-width='7'/>"      # face 2
    b += f"<path d='M380,170 L560,110 L700,170 L560,140 Z' fill='#D8D1C4' stroke='{INK}' stroke-width='7'/>"         # top
    for k in range(26):   # ruled lines only: no letters are drawn
        y = 230 + k * 36
        b += f"<line x1='{396 - k * .2:.0f}' y1='{y}' x2='540' y2='{y - 2}' stroke='{INK}' stroke-width='3' stroke-opacity='.32'/>"
        b += f"<line x1='580' y1='{y - 2}' x2='{690 + k * .6:.0f}' y2='{y + 2}' stroke='{INK}' stroke-width='3' stroke-opacity='.28'/>"
    svg("pillar", WP, HP, b)


def pillar_faces():
    b = paper(WP, HP, 1220, CREAM, CREAM2)
    for i in range(4):
        x = 52 + i * 252
        col = PYU if i == 3 else "#C9C1B2"
        b += f"<path d='M{x},1200 L{x + 8},170 L{x + 212},170 L{x + 220},1200 Z' fill='{col}' fill-opacity='{.55 if i == 3 else 1}' stroke='{INK}' stroke-width='7'/>"
        b += f"<path d='M{x},1200 L{x + 8},170 L{x + 212},170 L{x + 220},1200 Z' fill='#C9C1B2' fill-opacity='{.6 if i == 3 else 0}'/>"
        for k in range(24):
            y = 220 + k * 40
            b += f"<line x1='{x + 26}' y1='{y}' x2='{x + 194}' y2='{y}' stroke='{INK}' stroke-width='3' stroke-opacity='.3'/>"
    svg("pillar_faces", WP, HP, b)


def bronzes():
    b = paper(WP, HP, 1000, CREAM, CREAM2)
    c = "#6B4A2B"
    fig = [   # five small silhouettes: four musicians and a dancer (not copies of the actual figures)
        "M140,980 C120,900 130,820 170,800 C150,770 160,730 190,728 C222,728 232,770 210,800 C250,820 262,900 240,980 Z M232,860 h70 v60 h-70 z",
        "M350,980 C330,900 340,820 380,800 C360,770 370,730 400,728 C432,728 442,770 420,800 C460,820 470,900 450,980 Z M340,840 l-40,-40 M460,840 l40,-40",
        "M560,980 C548,880 548,800 590,770 C570,740 580,700 610,700 C642,700 652,740 630,770 C672,800 670,880 660,980 Z M520,700 L700,860",
        "M770,980 C750,900 760,820 800,800 C780,770 790,730 820,728 C852,728 862,770 840,800 C880,820 890,900 870,980 Z M860,860 a40,40 0 1 1 0,1",
        "M520,560 C500,470 520,400 560,380 C540,350 550,310 580,308 C612,308 622,350 600,380 C640,400 650,470 640,560 L700,640 L660,650 L600,580 L560,580 L500,650 L460,640 Z M520,430 L420,360 M640,430 L740,350",
    ]
    b += "<g transform='translate(-150,-260) scale(1.3)'>"
    for d in fig:
        b += f"<path d='{d}' fill='{c}' stroke='{c}' stroke-width='10' stroke-linejoin='round' stroke-linecap='round'/>"
    b += "".join(f"<ellipse cx='{x}' cy='{y}' rx='70' ry='14' fill='#00000014'/>" for x, y in ((190, 990), (400, 990), (610, 990), (820, 990), (580, 660)))
    b += "</g>"
    svg("bronzes", WP, HP, b)


def harp():
    """A generic arched harp (bow harp), not a copy of any Pyu instrument; transparent, reads on cream and on ink."""
    b = (f"<path d='M70,360 C40,240 80,90 210,40 C250,26 300,36 318,60 C270,60 230,80 200,110 C130,180 110,280 130,360 Z' "
         f"fill='{PYU}' stroke='{INK}' stroke-width='8' stroke-linejoin='round'/>"
         f"<path d='M60,350 L300,350 C320,350 330,368 318,384 L300,392 L70,392 C50,392 44,368 60,350 Z' fill='#B4763E' stroke='{INK}' stroke-width='8'/>")
    for i in range(7):
        x0 = 140 + i * 24
        t = i / 6
        b += f"<line x1='{x0}' y1='350' x2='{150 + t * 120:.0f}' y2='{230 - t * 150:.0f}' stroke='{LIGHT}' stroke-width='4'/>"
        b += f"<line x1='{x0}' y1='350' x2='{150 + t * 120:.0f}' y2='{230 - t * 150:.0f}' stroke='{INK}' stroke-width='1.5' stroke-opacity='.6'/>"
    svg("harp", 360, 400, b)


def bagan_temple():
    """A generic Bagan-style temple silhouette (line drawing), light ink for a dark frame."""
    c = LIGHT
    b = (stroke("M30,370 H350", 6, c)
         + stroke("M60,370 V250 H320 V370", 6, c) + stroke("M90,250 V215 H290 V250", 6, c) + stroke("M120,215 V185 H260 V215", 6, c)
         + stroke("M150,185 C150,120 175,70 190,30 C205,70 230,120 230,185", 6, c) + stroke("M190,30 V8", 5, c)
         + stroke("M165,370 V300 C165,280 215,280 215,300 V370", 5, c)
         + "".join(stroke(f"M{x},250 v-14", 4, c) for x in (100, 140, 240, 280)))
    svg("bagan_temple", 380, 380, b)


def calendar_page():
    b = (f"<rect x='10' y='10' width='440' height='520' rx='10' fill='{CREAM}' stroke='{INK}' stroke-width='6'/>"
         f"<rect x='10' y='10' width='440' height='90' rx='10' fill='{PYU}' stroke='{INK}' stroke-width='6'/>"
         + "".join(f"<circle cx='{x}' cy='10' r='12' fill='{LIGHT}' stroke='{INK}' stroke-width='5'/>" for x in (110, 230, 350))
         + T(230, 72, 34, "Myanmar Era", INK, "middle")
         + f"<text x='230' y='250' font-size='130' fill='{INK}' text-anchor='middle' style='{TITLEF}'>ME 0</text>"
         + T(230, 330, 40, "22 March 638 CE", INK, "middle")
         + T(230, 380, 26, "the first day of the era", "#5a5866", "middle")
         + "".join(f"<line x1='60' y1='{y}' x2='400' y2='{y}' stroke='{INK}' stroke-opacity='.18' stroke-width='3'/>" for y in (430, 470, 510)))
    svg("calendar_page", 460, 540, b)


# ================================================================ graphics (diagrams on the ink panel; not illustrations)
def height_46m():
    W, H = 360, 480
    base, top = 440, 40
    px = (base - top) / 46.0                  # px per metre: the stupa is 46 m high, the block 10 x 3.2 = 32 m
    st = []
    st.append(f"<rect x='20' y='{base - 2}' width='320' height='6' fill='{LIGHT}'/>")
    for m in (0, 10, 20, 30, 40):
        y = base - m * px
        st.append(f"<line x1='8' y1='{y:.0f}' x2='20' y2='{y:.0f}' stroke='{LIGHT}' stroke-width='3'/>{T(4, y - 6, 18, str(m), LIGHT)}")
    st.append(T(4, top - 14, 18, "m", LIGHT))
    # stupa: three terraces, a tall cylindrical body, a small top
    sx = 120
    tiers = [(sx - 70, base - 5 * px, 140, 5 * px), (sx - 56, base - 9 * px, 112, 4 * px), (sx - 44, base - 12 * px, 88, 3 * px)]
    for x, y, w, h in tiers:
        st.append(f"<rect x='{x:.0f}' y='{y:.0f}' width='{w:.0f}' height='{h:.0f}' fill='{PYU}' fill-opacity='.35' stroke='{PYU}' stroke-width='4'/>")
    st.append(f"<path d='M{sx - 38},{base - 12 * px:.0f} C{sx - 40},{base - 30 * px:.0f} {sx - 26},{base - 40 * px:.0f} {sx},{base - 43 * px:.0f} "
              f"C{sx + 26},{base - 40 * px:.0f} {sx + 40},{base - 30 * px:.0f} {sx + 38},{base - 12 * px:.0f} Z' fill='{PYU}' fill-opacity='.35' stroke='{PYU}' stroke-width='4'/>")
    st.append(f"<line x1='{sx}' y1='{base - 43 * px:.0f}' x2='{sx}' y2='{base - 46 * px:.0f}' stroke='{PYU}' stroke-width='4'/>")
    st.append(T(sx, base + 34, 22, "c. 46 m", PYU, "middle"))
    # the 10-storey block (10 x 3.2 m = 32 m)
    bx, bw, fh = 230, 90, 3.2 * px
    for k in range(10):
        st.append(f"<rect x='{bx}' y='{base - (k + 1) * fh:.0f}' width='{bw}' height='{fh:.1f}' fill='{GREY}' fill-opacity='.3' stroke='{LIGHT}' stroke-width='2.5'/>")
    st.append(T(bx + bw / 2, base + 34, 22, "10 storeys", LIGHT, "middle"))
    svg("height_46m", W, H, "".join(st))


def icon(name, body, w=200, h=200):
    svg(name, w, h, body)


def icons():
    icon("icon_3dots", f"<path d='M50,40 L100,100 L150,165' stroke='{FIELD}' stroke-width='7' stroke-dasharray='12 10' fill='none'/>"
         + "".join(f"<circle cx='{x}' cy='{y}' r='26' fill='{PYU}' stroke='{BG}' stroke-width='5'/>" for x, y in ((50, 40), (100, 100), (150, 165))))
    icon("icon_journey", f"<path d='M30,150 C70,30 190,30 230,110' stroke='{LIGHT}' stroke-width='7' stroke-dasharray='4 14' stroke-linecap='round' fill='none'/>"
         + f"<path d='M230,110 l-34,-6 m34,6 l2,-34' stroke='{LIGHT}' stroke-width='7' stroke-linecap='round' fill='none'/>"
         + f"<circle cx='30' cy='150' r='22' fill='{PYU}' stroke='{BG}' stroke-width='5'/><circle cx='230' cy='110' r='16' fill='{CHINA}' stroke='{BG}' stroke-width='5'/>", 260, 200)
    icon("icon_pillar", f"<path d='M70,190 L74,30 L110,20 L110,190 Z' fill='#C9C1B2' stroke='{BG}' stroke-width='5'/>"
         f"<path d='M110,190 L110,20 L140,30 L144,190 Z' fill='#A59D90' stroke='{BG}' stroke-width='5'/>"
         + "".join(f"<line x1='80' y1='{y}' x2='104' y2='{y}' stroke='{BG}' stroke-width='3' stroke-opacity='.5'/>" for y in range(50, 180, 16))
         + T(170, 110, 64, "4", PYU), 200, 200)
    # water: catch the rain
    icon("icon_tank", f"<rect x='20' y='70' width='160' height='100' rx='14' fill='{WATER}' stroke='{LIGHT}' stroke-width='6'/>"
         + "".join(f"<path d='M{x},104 q14,-10 28,0' stroke='#fff' stroke-width='5' fill='none'/>" for x in (50, 110))
         + "".join(f"<path d='M{x},20 l-8,26' stroke='{WATER}' stroke-width='6' stroke-linecap='round'/>" for x in (60, 100, 140)))
    icon("icon_canal", f"<path d='M10,150 C60,150 70,60 120,60 C160,60 170,110 190,110' stroke='{WATER}' stroke-width='26' fill='none' stroke-linecap='round'/>"
         f"<path d='M10,150 C60,150 70,60 120,60 C160,60 170,110 190,110' stroke='{LIGHT}' stroke-width='4' fill='none' stroke-dasharray='10 12'/>")
    icon("icon_moat", f"<circle cx='100' cy='100' r='80' fill='none' stroke='{WATER}' stroke-width='22'/><circle cx='100' cy='100' r='56' fill='none' stroke='{BRICK}' stroke-width='12'/>")
    icon("icon_water", f"<path d='M100,20 C140,80 160,110 160,135 a60,60 0 0 1 -120,0 C40,110 60,80 100,20 Z' fill='{WATER}' stroke='{LIGHT}' stroke-width='6'/>")
    icon("icon_iron", f"<g transform='translate(100,115) scale(2.6)'><path d='M-26,-8 h44 q10,0 14,8 h-20 v6 h-10 l6,14 h-24 l6,-14 h-10 v-6 h-20 z' "
         f"fill='{STONE}' stroke='{LIGHT}' stroke-width='2.4'/></g>")
    icon("icon_trade", f"<circle cx='70' cy='100' r='48' fill='#D9DCE0' stroke='{LIGHT}' stroke-width='6'/><circle cx='130' cy='100' r='48' fill='#BFC4CA' stroke='{LIGHT}' stroke-width='6'/>"
         f"<path d='M100,100 m-30,22 a30,30 0 0 1 60,0 z' fill='{GREY}'/>")
    icon("icon_faith", f"<path d='M30,180 H170 L150,150 H50 Z' fill='{PYU}' stroke='{LIGHT}' stroke-width='5'/>"
         f"<path d='M58,150 C58,90 80,60 100,50 C120,60 142,90 142,150 Z' fill='{PYU}' stroke='{LIGHT}' stroke-width='5'/>"
         f"<path d='M100,50 V14' stroke='{LIGHT}' stroke-width='6'/>")


def tape():
    W, H = 560, 200
    b = (f"<rect x='150' y='92' width='400' height='34' fill='{PYU}' stroke='{BG}' stroke-width='4'/>"
         + "".join(f"<line x1='{150 + i * 20}' y1='92' x2='{150 + i * 20}' y2='{110 if i % 5 else 122}' stroke='{BG}' stroke-width='3'/>" for i in range(1, 20))
         + f"<circle cx='100' cy='110' r='86' fill='{PYU}' stroke='{BG}' stroke-width='6'/><circle cx='100' cy='110' r='56' fill='none' stroke='{BG}' stroke-width='5'/>"
         + f"<circle cx='100' cy='110' r='14' fill='{BG}'/><path d='M100,110 L150,60' stroke='{BG}' stroke-width='8' stroke-linecap='round'/>")
    svg("tape", W, H, b)


def geo_paths(names, box, proj):
    w = json.load(open(DATA / "world.geojson"))
    out = {}
    for f in w["features"]:
        n = f["properties"].get("name")
        if n not in names:
            continue
        g = f["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        d = ""
        for poly in polys:
            ring_ = poly[0]
            d += "M" + " L".join(f"{proj(x, y)[0]:.1f},{proj(x, y)[1]:.1f}" for x, y in ring_) + "Z"
        out[n] = d
    return out


def greece_inset():
    W, H = 380, 220
    lon0, lon1, lat0, lat1 = 19.3, 28.6, 35.6, 41.9
    k = min((W - 150) / (lon1 - lon0), (H - 20) / ((lat1 - lat0) * 1.25))

    def P(x, y):
        return (10 + (x - lon0) * k, 10 + (lat1 - y) * k * 1.25)
    d = geo_paths({"Greece"}, None, P)
    b = (f"<rect x='2' y='2' width='{W - 4}' height='{H - 4}' rx='14' fill='{PANEL}' stroke='#3a4250' stroke-width='3'/>"
         f"<path d='{d.get('Greece', '')}' fill='#3a4454' stroke='{LIGHT}' stroke-opacity='.6' stroke-width='2'/>")
    for nm, (lo, la) in (("Athens", (23.73, 37.98)), ("Sparta", (22.43, 37.07))):
        x, y = P(lo, la)
        b += f"<circle cx='{x:.0f}' cy='{y:.0f}' r='9' fill='{PYU}' stroke='{BG}' stroke-width='3'/>"
    xa, ya = P(23.73, 37.98)
    xs, ys = P(22.43, 37.07)
    b += f"<line x1='{xa:.0f}' y1='{ya:.0f}' x2='{xs:.0f}' y2='{ys:.0f}' stroke='{FIELD}' stroke-width='4' stroke-dasharray='8 7'/>"
    b += T(232, 70, 26, "Athens", LIGHT) + T(232, 112, 26, "Sparta", LIGHT) + T(232, 170, 20, "two city-states", "#c9d0d8")
    b += f"<line x1='{xa + 12:.0f}' y1='{ya:.0f}' x2='226' y2='62' stroke='{LIGHT}' stroke-opacity='.45' stroke-width='2'/>"
    b += f"<line x1='{xs + 12:.0f}' y1='{ys:.0f}' x2='226' y2='104' stroke='{LIGHT}' stroke-opacity='.45' stroke-width='2'/>"
    svg("greece_inset", W, H, b)


def india_nagarjunakonda():
    W, H = 440, 300
    lon0, lon1, lat0, lat1 = 66.5, 101.5, 6.5, 30.5

    def P(x, y):
        return ((x - lon0) * W / (lon1 - lon0), (lat1 - y) * H / (lat1 - lat0))
    d = geo_paths({"India", "Myanmar", "Sri Lanka", "Bangladesh", "Nepal", "Bhutan", "Pakistan", "China", "Thailand"}, None, P)
    b = f"<rect width='{W}' height='{H}' fill='#2a3a4a'/>"
    for n, p in d.items():
        fill = {"India": INDIA, "Myanmar": SAND}.get(n, "#46505e")
        b += f"<path d='{p}' fill='{fill}' fill-opacity='{.9 if n in ("India", "Myanmar") else .8}' stroke='#1a2230' stroke-width='1.5'/>"
    xn, yn = P(79.24, 16.52)
    xb, yb = P(95.38, 20.0)
    b += f"<circle cx='{xn:.0f}' cy='{yn:.0f}' r='9' fill='{LIGHT}' stroke='{BG}' stroke-width='3'/>{T(xn - 12, yn + 36, 22, 'Nagarjunakonda', LIGHT, 'middle', HALO)}"
    b += f"<circle cx='{xb:.0f}' cy='{yb:.0f}' r='9' fill='{PYU}' stroke='{BG}' stroke-width='3'/>{T(xb + 4, yb - 18, 22, 'Beikthano', LIGHT, 'end', HALO)}"
    svg("india_nagarjunakonda", W, H, b)


def three_shapes():
    W, H = 560, 220
    b = (f"<rect x='30' y='30' width='130' height='150' rx='6' fill='{PYU}' fill-opacity='.15' stroke='{BRICK}' stroke-width='8' transform='rotate(-3 95 105)'/>"
         f"<rect x='210' y='40' width='120' height='140' rx='6' fill='{PYU}' fill-opacity='.15' stroke='{BRICK}' stroke-width='8' transform='rotate(4 270 110)'/>"
         f"<ellipse cx='460' cy='110' rx='82' ry='78' fill='{PYU}' fill-opacity='.15' stroke='{BRICK}' stroke-width='8'/>"
         + T(95, 214, 22, "Halin", LIGHT, "middle") + T(270, 214, 22, "Beikthano", LIGHT, "middle") + T(460, 214, 22, "Sri Ksetra", LIGHT, "middle"))
    svg("three_shapes", W, H, b)


def gate_inturned():
    W, H = 260, 220
    b = (f"<path d='M10,60 H90 C110,60 118,80 118,110 V180' stroke='{BRICK}' stroke-width='18' fill='none' stroke-linecap='round'/>"
         f"<path d='M250,60 H170 C150,60 142,80 142,110 V180' stroke='{BRICK}' stroke-width='18' fill='none' stroke-linecap='round'/>"
         f"<path d='M130,20 V150' stroke='{LIGHT}' stroke-width='5' stroke-dasharray='8 8'/><path d='M130,150 l-12,-18 m12,18 l12,-18' stroke='{LIGHT}' stroke-width='5' fill='none'/>"
         + T(130, 214, 20, "gate (plan view)", LIGHT, "middle"))
    svg("gate_inturned", W, H, b)


def phase_strip():
    W, H = 900, 120
    labs = [("1", "c. 3rd–1st c. BCE"), ("2", "c. 1st–5th c. CE"), ("3", "c. 6th–8th c. CE"), ("4", "c. 9th c. CE")]
    b = f"<line x1='110' y1='34' x2='790' y2='34' stroke='{LIGHT}' stroke-opacity='.6' stroke-width='5'/>"
    for i, (n, d) in enumerate(labs):
        x = 110 + i * 226.7
        b += f"<circle cx='{x:.0f}' cy='34' r='22' fill='{PYU}' stroke='{BG}' stroke-width='4'/>{T(round(x), 43, 26, n, BG, 'middle')}"
        b += T(round(x), 96, 23, d, LIGHT, "middle")
    svg("phase_strip", W, H, b)


def timelines():
    b = (f"<line x1='10' y1='40' x2='550' y2='40' stroke='{GREY}' stroke-width='14' stroke-dasharray='22 14' stroke-linecap='round'/>"
         + T(10, 84, 24, "c. 200 BCE", "#c9d0d8") + T(550, 84, 24, "1 CE", "#c9d0d8", "end"))
    svg("tl_dashed", 560, 100, b)
    b = (f"<line x1='10' y1='40' x2='880' y2='40' stroke='{PYU}' stroke-width='14' stroke-linecap='round'/>"
         f"<path d='M880,40 l-22,-16 v32 z' fill='{PYU}'/>"
         + T(10, 84, 24, "1st century CE", LIGHT) + T(890, 84, 24, "c. 900 CE", LIGHT, "end"))
    svg("tl_solid", 900, 100, b)
    W = 1100
    b = (f"<rect x='10' y='26' width='1080' height='26' rx='13' fill='{PYU}' fill-opacity='.85'/>"
         + "".join(f"<line x1='{10 + 1080 * (4000 - y) / 3000:.0f}' y1='18' x2='{10 + 1080 * (4000 - y) / 3000:.0f}' y2='60' stroke='{LIGHT}' stroke-width='4'/>"
                   + T(10 + 1080 * (4000 - y) / 3000, 98, 26, f"{y:,} years ago", LIGHT, "middle" if 1000 < y < 4000 else ("start" if y == 4000 else "end"))
                   for y in (4000, 3000, 2000, 1000)))
    svg("tl_halin", W, 110, b)


def urn_grid():
    W, H = 620, 600
    cols, rows = 29, 16                 # 29 x 16 = 464
    sx, sy = W / cols, (H - 10) / rows
    one = ("<path d='M-6,4 C-10,-2 -8,-8 -4,-10 L4,-10 C8,-8 10,-2 6,4 Z' fill='{f}'/>"
           "<path d='M-7,-10 C-4,-14 4,-14 7,-10 Z' fill='{f}' fill-opacity='.8'/>")
    b = "".join(f"<g transform='translate({sx * (c + .5):.1f},{sy * (r + .62):.1f}) scale(1.15)'>" + one.format(f=STONE) + "</g>"
                for r in range(rows) for c in range(cols))
    svg("urn_grid", W, H, b)


def bagan_square():
    svg("bagan_square", 100, 100, f"<rect x='2.5' y='2.5' width='95' height='95' fill='{BAGAN}' fill-opacity='.8' stroke='#ffffff' stroke-width='5'/>")


def compare_base():
    W, H = 1920, 1080
    b = (f"<rect width='{W}' height='{H}' fill='{BG}'/>"
         f"<defs><radialGradient id='rg' cx='70%' cy='40%' r='70%'><stop offset='0' stop-color='#1d232c'/><stop offset='1' stop-color='{BG}'/></radialGradient></defs>"
         f"<rect width='{W}' height='{H}' fill='url(#rg)'/>"
         + "".join(f"<line x1='{x}' y1='0' x2='{x}' y2='{H}' stroke='#fff' stroke-opacity='.045' stroke-width='2'/>" for x in range(0, W, 60))
         + "".join(f"<line x1='0' y1='{y}' x2='{W}' y2='{y}' stroke='#fff' stroke-opacity='.045' stroke-width='2'/>" for y in range(0, H, 60)))
    svg("compare_base", W, H, b)


def network_card():
    """Carousel slide 3 (1080 x 760): the top 150 px stay clear for the slide header; nothing below y 640."""
    W, H = 1080, 760
    P = {"Halin": (540, 210), "Beikthano": (505, 395), "Sri Ksetra": (475, 580)}
    b = (f"<rect width='{W}' height='{H}' fill='{PANEL}'/>"
         f"<ellipse cx='505' cy='395' rx='290' ry='250' fill='{GREY}' fill-opacity='.12' stroke='{GREY}' stroke-width='4' stroke-dasharray='14 10'/>"
         + T(120, 210, 34, "one empire?", "#aab4bf")
         + f"<path d='M540,210 L505,395 L475,580' stroke='{FIELD}' stroke-width='8' stroke-dasharray='16 12' fill='none'/>")
    for n, (x, y) in P.items():
        b += f"<circle cx='{x}' cy='{y}' r='46' fill='{FIELD}' fill-opacity='.25'/><circle cx='{x}' cy='{y}' r='20' fill='{PYU}' stroke='{BG}' stroke-width='5'/>"
        b += T(x + 66, y + 12, 38, n, LIGHT)
    b += (f"<g transform='rotate(-8 880 520)'><rect x='735' y='476' width='310' height='84' rx='12' fill='{PANEL}' stroke='{RED}' stroke-width='7'/>"
          + f"<text x='890' y='532' font-size='38' fill='{RED}' text-anchor='middle' style='{TITLEF};text-transform:uppercase'>not one empire</text></g>")
    svg("network_card", W, H, b)


def compare_card():
    """Carousel slide 4 (1080 x 760): Sri Ksetra's circuit beside ten squares of Bagan's walled city, same scale."""
    W, H = 1080, 760
    r = 230                                  # circuit: 4.6 km across -> 460 px (100 px per km)
    side = 1.1 * 100                         # Bagan's walled city drawn as a square of the same area: about 1.1 km a side
    sc = r / R
    oy = 160
    poly = " ".join(f"{40 + r + (x - CX) * sc:.1f},{oy + r + (y - CY) * sc:.1f}" for x, y in circuit_pts(R))
    b = (f"<rect width='{W}' height='{H}' fill='{PANEL}'/>"
         f"<polygon points='{poly}' fill='{PYU}' fill-opacity='.14' stroke='{PYU}' stroke-width='8'/>"
         + T(40 + r, oy + r, 38, "Sri Ksetra", LIGHT, "middle") + T(40 + r, oy + r + 46, 30, "c. 15–19 km²", PYU, "middle"))
    for i in range(10):
        x, y = 545 + (i % 4) * (side + 10), oy + 20 + (i // 4) * (side + 10)
        b += f"<rect x='{x:.0f}' y='{y:.0f}' width='{side:.0f}' height='{side:.0f}' fill='{BAGAN}' fill-opacity='.8' stroke='#fff' stroke-width='3'/>"
    b += T(545, oy + 400, 32, "Bagan's walled city ×10", BAGAN) + T(545, oy + 440, 26, "each square ≈ 1.2 km², same scale", "#c9d0d8")
    svg("compare_card", W, H, b)


def main():
    OUT.mkdir(exist_ok=True)
    draw_map_s()
    for f in (moat_tank, salt_spring, hall_urns, dry_earth, coin_rising_sun, brick_fingers, white_cloth, urn_closed, reliquary_leaves,
              pillar, pillar_faces, bronzes, harp, bagan_temple, calendar_page, height_46m, icons, tape, greece_inset,
              india_nagarjunakonda, three_shapes, gate_inturned, phase_strip, timelines, urn_grid, bagan_square, compare_base,
              network_card, compare_card):
        f()
    n = 0
    for k, v in ART.items():   # rewrite only what changed: the build's segment cache keys on file stamps
        f = OUT / f"{k}.svg"
        if not f.exists() or f.read_text(encoding="utf-8") != v:
            f.write_text(v, encoding="utf-8")
            n += 1
    print(f"{len(ART)} drawings in {OUT} ({n} changed)")


if __name__ == "__main__":
    main()
