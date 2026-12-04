"""Storybook cartoons (inline SVG + CSS), drawn to explain a sentence of narration.

Each function returns a 1600x900 <svg>. Animations run on the scene clock (--t0) through art.A,
so a cartoon "plays" once from the start of its scene and continues smoothly across segments.
Characters are simple, round and gentle, with sad faces. Nothing graphic is ever shown.
"""
from art import A

INK = "#2b2420"
SKIN, SKIN2, SKIN3 = "#c68a5e", "#b47a50", "#d49a6c"
HAIR = "#211814"


def _svg(body, style, defs=""):
    return (f"<svg viewBox='0 0 1600 900' width='100%' height='100%' preserveAspectRatio='xMidYMid slice' "
            f"xmlns='http://www.w3.org/2000/svg'><defs>{defs}</defs><style>text {{ font-family: Inter, MM, sans-serif; }} {style}</style>{body}</svg>")


def limb(d, color, w=13):
    return (f"<path d='{d}' fill='none' stroke='{INK}' stroke-width='{w + 7}' stroke-linecap='round' stroke-linejoin='round'/>"
            f"<path d='{d}' fill='none' stroke='{color}' stroke-width='{w}' stroke-linecap='round' stroke-linejoin='round'/>")


def person(shirt, lower, skin=SKIN, hair=HAIR, female=False, mood="sad", arms=None, belly=False, bandage=False,
           scarf=None, badge=None, sleeve=None):
    """A standing person with feet at (0, 0), about 320 units tall. Wrap it in a <g transform=...>."""
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
    sleeve = sleeve or skin
    if arms is None:
        arms = ["M-44,-222 Q-64,-190 -60,-150", "M44,-222 Q64,-190 60,-150"]
    out = [f"<ellipse cx='-18' cy='-5' rx='19' ry='8' fill='#3a2b22' {st}/>",
           f"<ellipse cx='18' cy='-5' rx='19' ry='8' fill='#3a2b22' {st}/>",
           f"<path d='M-40,-152 L40,-152 L46,-12 L-46,-12 Z' fill='{lower}' {st}/>",
           f"<path d='M-36,-110 L36,-110' stroke='rgba(0,0,0,.18)' stroke-width='4'/>"]
    out.append("".join(limb(a, sleeve) for a in arms))
    out.append(f"<path d='M-46,-150 L-46,-205 Q-46,-234 -16,-238 L16,-238 Q46,-234 46,-205 L46,-150 Z' fill='{shirt}' {st}/>")
    if belly:
        out.append(f"<ellipse cx='0' cy='-165' rx='47' ry='40' fill='{shirt}' {st}/>")
    if badge:
        out.append(f"<rect x='10' y='-215' width='30' height='22' rx='4' fill='#f3ede4' {st}/>"
                   f"<text x='25' y='-199' font-size='11' font-weight='800' fill='{INK}' text-anchor='middle'>{badge}</text>")
    out.append(f"<rect x='-10' y='-250' width='20' height='16' fill='{skin}'/>")
    out.append(f"<circle cx='0' cy='-278' r='41' fill='{skin}' {st}/>")
    if scarf:
        out.append(f"<path d='M-48,-270 Q-50,-330 0,-332 Q50,-330 48,-270 Q44,-240 30,-236 Q40,-300 0,-304 Q-40,-300 -30,-236 Q-44,-240 -48,-270 Z' fill='{scarf}' {st}/>")
    else:
        out.append(f"<path d='M-42,-284 Q-42,-326 0,-324 Q42,-326 42,-284 Q22,-306 -42,-284 Z' fill='{hair}' {st}/>")
        if female:
            out.append(f"<circle cx='26' cy='-318' r='17' fill='{hair}' {st}/><path d='M-42,-284 Q-48,-250 -40,-236' fill='none' stroke='{hair}' stroke-width='9' stroke-linecap='round'/>")
    if bandage:
        out.append(f"<path d='M-42,-296 Q0,-312 42,-296 L42,-282 Q0,-298 -42,-282 Z' fill='#f6f2ea' {st}/>"
                   f"<path d='M38,-292 l18,-10 l2,14 Z' fill='#f6f2ea' {st}/>")
    out.append(f"<ellipse cx='-14' cy='-276' rx='4.5' ry='5.5' fill='{INK}'/><ellipse cx='14' cy='-276' rx='4.5' ry='5.5' fill='{INK}'/>")
    if mood == "sad":
        out.append(f"<path d='M-27,-290 L-8,-297 M8,-297 L27,-290' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>"
                   f"<path d='M-11,-251 Q0,-261 11,-251' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    elif mood == "hope":
        out.append(f"<path d='M-10,-256 Q0,-250 10,-256' fill='none' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    else:
        out.append(f"<path d='M-9,-254 L9,-254' stroke='{INK}' stroke-width='4' stroke-linecap='round'/>")
    out.append(f"<circle cx='-24' cy='-262' r='7' fill='#e07a6a' opacity='.35'/><circle cx='24' cy='-262' r='7' fill='#e07a6a' opacity='.35'/>")
    return "".join(out)


def at(x, y, s, inner, cls="", flip=False):
    sx = -s if flip else s
    g = f"<g transform='translate({x},{y}) scale({sx},{s})'>{inner}</g>"
    return f"<g class='{cls}'>{g}</g>" if cls else g


def night_sky(top="#1a2036", bottom="#4a3f5c", stars=True):
    d = (f"<linearGradient id='sky' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='{top}'/>"
         f"<stop offset='1' stop-color='{bottom}'/></linearGradient>")
    s = f"<rect width='1600' height='900' fill='url(#sky)'/>"
    if stars:
        pts = ((120, 80), (260, 150), (420, 60), (610, 120), (790, 50), (980, 140), (1130, 70), (1290, 160), (1450, 90), (1530, 200), (350, 230), (880, 220))
        s += "".join(f"<circle class='tw{i % 3}' cx='{x}' cy='{y}' r='{2 + i % 2}' fill='#f3ede4'/>" for i, (x, y) in enumerate(pts))
    return d, s


STAR_CSS = (f"@keyframes tw {{ 0%,100% {{ opacity: .25; }} 50% {{ opacity: 1; }} }}"
            f".tw0 {{ {A('tw', 2.4)} }} .tw1 {{ {A('tw', 3.1, .8)} }} .tw2 {{ {A('tw', 2.7, 1.6)} }}")


def hills(c1="#2c3346", c2="#22283a", y=560):
    return (f"<path d='M0,{y} Q200,{y - 120} 420,{y - 40} T860,{y - 60} T1300,{y - 30} T1600,{y - 70} V900 H0 Z' fill='{c1}'/>"
            f"<path d='M0,{y + 70} Q300,{y + 10} 640,{y + 60} T1600,{y + 40} V900 H0 Z' fill='{c2}'/>")


def hut(x, y, w=260, h=150, roof="#9c7a4a", wall="#7a5a3a", window=None, cls_win=""):
    """Bamboo stilt hut; (x, y) = floor-left corner."""
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
    posts = "".join(f"<rect x='{x + px}' y='{y}' width='12' height='70' fill='#5a4130' {st}/>" for px in (10, w // 2 - 6, w - 22))
    slats = "".join(f"<line x1='{x + i}' y1='{y - h + 8}' x2='{x + i}' y2='{y - 4}' stroke='rgba(0,0,0,.22)' stroke-width='3'/>" for i in range(18, w, 18))
    win = ""
    if window:
        win = f"<rect class='{cls_win}' x='{x + w * .38}' y='{y - h * .7}' width='{w * .24}' height='{h * .36}' fill='{window}' {st}/>"
    return (posts + f"<rect x='{x}' y='{y - h}' width='{w}' height='{h}' fill='{wall}' {st}/>" + slats + win +
            f"<path d='M{x - 30},{y - h + 6} L{x + w / 2},{y - h - 110} L{x + w + 30},{y - h + 6} Z' fill='{roof}' {st}/>"
            + "".join(f"<path d='M{x - 10 + i},{y - h} l18,-26' stroke='rgba(0,0,0,.2)' stroke-width='3'/>" for i in range(0, w + 20, 26)))


# ---------------------------------------------------------------- 1. Mahn falls from the roof (cartoon, non-graphic)
def roof():
    d, sky = night_sky("#2a3150", "#8a6a6a", stars=False)
    style = STAR_CSS + f"""
    @keyframes fix {{ 0%,100% {{ transform: rotate(0); }} 50% {{ transform: rotate(-18deg); }} }}
    @keyframes slip {{ 0%,40% {{ transform: translate(0,0) rotate(0); opacity: 1; }}
                      48% {{ transform: translate(40px,-20px) rotate(28deg); opacity: 1; }}
                      70% {{ transform: translate(260px,380px) rotate(200deg); opacity: 1; }}
                      71%,100% {{ transform: translate(260px,380px) rotate(200deg); opacity: 0; }} }}
    @keyframes appear {{ 0%,70% {{ opacity: 0; }} 72%,100% {{ opacity: 1; }} }}
    @keyframes alarm {{ 0%,40% {{ opacity: 0; transform: scale(.3); }} 46% {{ opacity: 1; transform: scale(1.2); }} 60% {{ opacity: 1; transform: scale(1); }} 66%,100% {{ opacity: 0; }} }}
    @keyframes orbit {{ to {{ transform: rotate(360deg); }} }}
    @keyframes runin {{ 0%,74% {{ transform: translateX(520px); }} 92%,100% {{ transform: translateX(0); }} }}
    @keyframes leaf {{ 0%,45% {{ transform: translate(0,0) rotate(0); opacity: 0; }} 50% {{ opacity: 1; }} 100% {{ transform: translate(120px,360px) rotate(260deg); opacity: 0; }} }}
    .arm {{ {A('fix', .8, extra='transform-origin:822px 322px;')} }}
    .faller {{ {A('slip', 6, .6, timing='ease-in', it='1', extra='transform-origin:830px 330px;')} }}
    .sitter {{ {A('appear', 6, .6, timing='linear', it='1')} }}
    .alarm {{ {A('alarm', 6, .6, it='1', extra='transform-box:fill-box;transform-origin:center;')} }}
    .stars {{ {A('orbit', 1.6, timing='linear', extra='transform-origin:1110px 520px;')} }}
    .wife {{ {A('runin', 6, .6, timing='ease-out', it='1')} }}
    .lf1 {{ {A('leaf', 6, .6, it='1', extra='transform-origin:840px 330px;')} }} .lf2 {{ {A('leaf', 6, 1.0, it='1', extra='transform-origin:800px 330px;')} }}
    """
    ground = f"<rect y='760' width='1600' height='140' fill='#3b3a2c'/><path d='M0,760 Q400,740 800,762 T1600,750' fill='none' stroke='#55513b' stroke-width='6'/>"
    house = hut(480, 620, 520, 230, window="#f0c070")
    roofman = person("#5b7fa6", "#6a4b8a", arms=["M-44,-222 Q-80,-200 -96,-176", "M44,-222 Q70,-246 92,-262"])
    faller = f"<g class='faller'>{at(830, 420, .42, roofman)}</g>"
    sitter = person("#5b7fa6", "#6a4b8a", arms=["M-44,-222 Q-70,-260 -30,-300", "M44,-222 Q70,-260 30,-300"])
    stars = "".join(f"<path transform='translate({1110 + 60 * c},{520 + 22 * s})' d='M0,-12 L4,-4 L12,0 L4,4 L0,12 L-4,4 L-12,0 L-4,-4 Z' fill='#ffd36a' stroke='{INK}' stroke-width='2'/>"
                    for c, s in ((1, 0), (-1, 0), (0, 1)))
    sit = f"<g class='sitter'>{at(1110, 770, .62, sitter)}<g class='stars'>{stars}</g></g>"
    alarm = f"<g class='alarm'><text x='900' y='280' font-size='90' font-weight='900' fill='#ffd36a' stroke='{INK}' stroke-width='4'>!</text></g>"
    wife = f"<g class='wife'>{at(1300, 770, .62, person('#c0566a', '#3f6a5a', female=True, arms=['M-44,-222 Q-80,-210 -110,-200', 'M44,-222 Q64,-190 60,-150']))}</g>"
    leaves = "".join(f"<g class='lf{i}'><path d='M{x},330 q16,-12 30,0 q-14,12 -30,0 Z' fill='#b8925a' stroke='{INK}' stroke-width='3'/></g>" for i, x in ((1, 840), (2, 800)))
    moon = "<circle cx='1380' cy='150' r='58' fill='#f3dfa8' opacity='.9'/>"
    return _svg(sky + moon + hills("#3a3a55", "#2f3246", 600) + ground + house + leaves + faller + alarm + sit + wife, style, d)


# ---------------------------------------------------------------- 2. The camp hospital closes overnight
def closed():
    d, sky = night_sky("#141a2c", "#3b3552")
    style = STAR_CSS + f"""
    @keyframes shut {{ 0%,25% {{ transform: scaleX(.08); }} 45%,100% {{ transform: scaleX(1); }} }}
    @keyframes drop {{ 0%,47% {{ transform: translateY(-260px) rotate(0); opacity: 0; }} 48% {{ opacity: 1; }} 56% {{ transform: translateY(0) rotate(14deg); }}
                      64% {{ transform: rotate(-9deg); }} 72% {{ transform: rotate(5deg); }} 80%,100% {{ transform: rotate(0); }} }}
    @keyframes off {{ 0%,60% {{ opacity: 1; }} 66%,100% {{ opacity: .08; }} }}
    @keyframes walk {{ 0%,8% {{ transform: translateX(0); }} 60%,100% {{ transform: translateX(-760px); }} }}
    @keyframes bob {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-8px); }} }}
    @keyframes q {{ 0%,62% {{ opacity: 0; transform: translateY(20px); }} 72%,100% {{ opacity: 1; transform: translateY(0); }} }}
    .door {{ {A('shut', 7, .3, it='1', extra='transform-origin:740px 0;')} }}
    .sign {{ {A('drop', 7, .3, timing='ease-out', it='1', extra='transform-origin:800px 330px;')} }}
    .win {{ {A('off', 7, .3, timing='linear', it='1')} }}
    .doc {{ {A('walk', 7, .3, timing='linear', it='1')} }} .step {{ {A('bob', .5)} }}
    .q {{ {A('q', 7, .3, it='1')} }}
    """
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
    ground = f"<rect y='740' width='1600' height='160' fill='#2a2a24'/>"
    clinic = (f"<rect x='560' y='400' width='560' height='340' fill='#d8d0c0' {st}/>"
              f"<path d='M520,410 L840,250 L1160,410 Z' fill='#7d8a96' {st}/>"
              f"<rect class='win' x='920' y='470' width='140' height='100' fill='#f6d98a' {st}/>"
              f"<rect x='740' y='520' width='120' height='220' fill='#1b1712' {st}/>"
              f"<rect class='door' x='740' y='520' width='120' height='220' fill='#8a6a4a' {st}/>"
              f"<rect x='770' y='290' width='140' height='70' rx='10' fill='#f6f2ea' {st}/>"
              f"<rect x='832' y='300' width='16' height='50' fill='#d14a4a'/><rect x='815' y='317' width='50' height='16' fill='#d14a4a'/>"
              f"<rect x='600' y='470' width='110' height='70' fill='#f6f2ea' {st}/>"
              f"<text x='655' y='500' font-size='16' font-weight='800' fill='{INK}' text-anchor='middle'>FUNDING</text>"
              f"<text x='655' y='524' font-size='16' font-weight='800' fill='#c0392b' text-anchor='middle'>ENDED</text>")
    sign = (f"<g class='sign'><line x1='770' y1='330' x2='770' y2='560' stroke='{INK}' stroke-width='3'/>"
            f"<line x1='830' y1='330' x2='830' y2='560' stroke='{INK}' stroke-width='3'/>"
            f"<rect x='700' y='555' width='200' height='70' rx='8' fill='#c0392b' {st}/>"
            f"<text x='800' y='602' font-size='38' font-weight='900' fill='#fff' text-anchor='middle' letter-spacing='3'>CLOSED</text></g>")
    doctor = person("#f4f4f4", "#5d6d7e", skin=SKIN3, mood="sad", arms=["M-44,-222 Q-70,-190 -66,-160", "M44,-222 Q60,-180 30,-170"])
    box = f"<rect x='-10' y='-205' width='70' height='50' fill='#c9a46a' stroke='{INK}' stroke-width='4'/>"
    doc = f"<g class='doc'><g class='step'>{at(600, 760, .62, doctor + box)}</g></g>"
    mahn = person("#5b7fa6", "#6a4b8a", bandage=True, arms=["M-44,-222 Q-60,-190 -40,-160", "M44,-222 Q60,-190 40,-160"])
    wife = person("#c0566a", "#3f6a5a", female=True, arms=["M-44,-222 Q-80,-220 -100,-235", "M44,-222 Q64,-190 60,-150"])
    bench = f"<rect x='1170' y='690' width='260' height='22' fill='#6a4b30' {st}/><rect x='1190' y='710' width='14' height='40' fill='#6a4b30'/><rect x='1396' y='710' width='14' height='40' fill='#6a4b30'/>"
    people = at(1240, 770, .62, mahn) + at(1380, 770, .62, wife)
    q = f"<g class='q'><text x='1228' y='520' font-size='80' font-weight='900' fill='#ffd36a' stroke='{INK}' stroke-width='3'>?</text></g>"
    return _svg(sky + hills("#262b3e", "#1f2333", 600) + ground + clinic + doc + sign + bench + people + q, style, d)


# ---------------------------------------------------------------- 3. The whole world watches the war; the camp sits in the dark
def tvwall():
    style = f"""
    @keyframes tick {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-1300px); }} }}
    @keyframes flick {{ 0%,100% {{ opacity: 1; }} 50% {{ opacity: .82; }} }}
    @keyframes blink {{ 0%,49% {{ opacity: 1; }} 50%,100% {{ opacity: 0; }} }}
    @keyframes help {{ 0%,100% {{ opacity: .15; }} 50% {{ opacity: .7; }} }}
    @keyframes sway {{ 0%,100% {{ transform: rotate(-2deg); }} 50% {{ transform: rotate(2deg); }} }}
    .tick {{ {A('tick', 9, timing='linear')} }} .scr {{ {A('flick', .9)} }} .live {{ {A('blink', 1, timing='linear')} }}
    .help {{ {A('help', 3)} }} .c0 {{ {A('sway', 3)} }} .c1 {{ {A('sway', 3.6, .5)} }}
    """
    d = ("<radialGradient id='glow' cx='50%' cy='35%' r='60%'><stop offset='0' stop-color='#b0413e' stop-opacity='.55'/>"
         "<stop offset='1' stop-color='#0d0f16' stop-opacity='0'/></radialGradient>"
         "<clipPath id='tk'><rect x='500' y='420' width='600' height='44'/></clipPath>")
    st = f"stroke='{INK}' stroke-width='5'"
    bg = "<rect width='1600' height='900' fill='#0d0f16'/><rect width='1600' height='900' fill='url(#glow)'/>"
    ticker_txt = "BREAKING NEWS  •  STRIKES ON IRAN  •  OIL PRICES RISE  •  WORLD LEADERS MEET  •  MARKETS FALL  •  "
    tv = (f"<rect x='470' y='110' width='660' height='380' rx='22' fill='#1c1c22' {st}/>"
          f"<g class='scr'><rect x='500' y='140' width='600' height='324' fill='#8e2b2b'/>"
          f"<rect x='500' y='140' width='600' height='70' fill='#c0392b'/>"
          f"<text x='530' y='188' font-size='40' font-weight='900' fill='#fff'>BREAKING NEWS</text>"
          f"<g class='live'><circle cx='1050' cy='175' r='12' fill='#fff'/></g>"
          f"<text x='800' y='300' font-size='64' font-weight='900' fill='#fff' text-anchor='middle'>WAR IN THE</text>"
          f"<text x='800' y='370' font-size='64' font-weight='900' fill='#ffd36a' text-anchor='middle'>MIDDLE EAST</text></g>"
          f"<rect x='500' y='420' width='600' height='44' fill='#111'/>"
          f"<g clip-path='url(#tk)'><g class='tick'><text x='510' y='451' font-size='24' font-weight='800' fill='#fff'>{ticker_txt * 3}</text></g></g>"
          f"<rect x='770' y='490' width='60' height='40' fill='#1c1c22'/>")

    def small(x, y, w, h):
        return (f"<rect x='{x}' y='{y}' width='{w}' height='{h}' rx='10' fill='#1c1c22' {st}/>"
                f"<rect class='scr' x='{x + 10}' y='{y + 10}' width='{w - 20}' height='{h - 20}' fill='#a33a36'/>"
                f"<rect x='{x + 10}' y='{y + 10}' width='{w - 20}' height='{(h - 20) * .3:.0f}' fill='#c0392b'/>")
    smalls = small(150, 150, 230, 150) + small(1220, 150, 230, 150) + small(190, 360, 180, 120) + small(1240, 360, 180, 120)
    crowd = ""
    for i, x in enumerate(range(260, 1400, 95)):
        y = 820 + (i % 2) * 30
        crowd += (f"<g class='c{i % 2}' style='transform-origin:{x}px {y}px'>"
                  f"<circle cx='{x}' cy='{y - 120}' r='38' fill='#191a22'/><path d='M{x - 60},{y + 60} Q{x - 60},{y - 70} {x},{y - 74} Q{x + 60},{y - 70} {x + 60},{y + 60} Z' fill='#191a22'/>"
                  f"<path d='M{x - 36},{y - 140} Q{x},{y - 172} {x + 36},{y - 140}' fill='none' stroke='#d9614f' stroke-width='5' opacity='.6'/></g>")
    camp = (f"<g opacity='.85'>{hut(40, 820, 150, 70, '#4a4a40', '#3a352c')}"
            f"{at(250, 860, .28, person('#5b7fa6', '#6a4b8a', arms=['M-44,-222 Q-60,-260 -40,-300', 'M44,-222 Q64,-190 60,-150']))}"
            f"{at(290, 860, .2, person('#c0566a', '#3f6a5a', female=True))}</g>"
            f"<g class='help'><rect x='40' y='610' width='230' height='60' rx='8' fill='#2b2b33' stroke='#5a5a66' stroke-width='3'/>"
            f"<text x='155' y='650' font-size='26' font-weight='800' fill='#c9c2b8' text-anchor='middle'>108,000 PEOPLE</text></g>")
    return _svg(bg + smalls + tv + crowd + camp, style, d)


# ---------------------------------------------------------------- 4. Aid cuts: hospital, food and flights float away like balloons
def balloons():
    d, sky = night_sky("#4a5a78", "#a7a0a8", stars=False)
    style = f"""
    @keyframes away {{ 0% {{ transform: translate(0,0); }} 100% {{ transform: translate(var(--dx), -820px); }} }}
    @keyframes cut {{ 0% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
    @keyframes snip {{ 0%,100% {{ transform: rotate(0); }} 50% {{ transform: rotate(-22deg); }} }}
    @keyframes snip2 {{ 0%,100% {{ transform: rotate(0); }} 50% {{ transform: rotate(22deg); }} }}
    @keyframes sway {{ 0%,100% {{ transform: rotate(-3deg); }} 50% {{ transform: rotate(3deg); }} }}
    @keyframes reach {{ 0%,100% {{ transform: rotate(0); }} 50% {{ transform: rotate(-12deg); }} }}
    .b1 {{ --dx: -160px; {A('away', 5, 1.2, timing='ease-in', it='1')} }}
    .b2 {{ --dx: 120px; {A('away', 5, 2.6, timing='ease-in', it='1')} }}
    .b3 {{ --dx: 260px; {A('away', 5, 4.0, timing='ease-in', it='1')} }}
    .s1 {{ {A('cut', .2, 1.2, it='1')} }} .s2 {{ {A('cut', .2, 2.6, it='1')} }} .s3 {{ {A('cut', .2, 4.0, it='1')} }}
    .bl1 {{ {A('snip', .7, extra='transform-origin:300px 200px;')} }} .bl2 {{ {A('snip2', .7, extra='transform-origin:300px 200px;')} }}
    .sw {{ {A('sway', 3, extra='transform-box:fill-box;transform-origin:50% 100%;')} }}
    .kid {{ {A('reach', 1.6, extra='transform-origin:820px 640px;')} }}
    """
    st = f"stroke='{INK}' stroke-width='4'"
    ground = f"<rect y='720' width='1600' height='180' fill='#4a4636'/>"
    huts = hut(80, 740, 240, 120, '#8a7350', '#6b5440') + hut(1260, 740, 260, 130, '#8a7350', '#6b5440')
    post = f"<rect x='786' y='420' width='16' height='320' fill='#5a4130' {st}/>"

    def balloon(i, x, y, col, label):
        return (f"<g class='b{i}'><g class='sw'><path d='M{x},{y + 95} Q{x - 10},{y + 160} {794},{430}' fill='none' stroke='{INK}' stroke-width='2' class='s{i}'/>"
                f"<ellipse cx='{x}' cy='{y}' rx='90' ry='105' fill='{col}' {st}/><path d='M{x - 12},{y + 104} l12,16 l12,-16 Z' fill='{col}' {st}/>"
                f"<ellipse cx='{x - 30}' cy='{y - 40}' rx='18' ry='30' fill='#fff' opacity='.35'/>"
                f"<text x='{x}' y='{y + 10}' font-size='26' font-weight='900' fill='#fff' text-anchor='middle' stroke='{INK}' stroke-width='1'>{label}</text></g>"
                f"<path class='s{i}' d='M{x},{y + 120} Q{(x + 794) / 2},{y + 220} 794,430' fill='none' stroke='{INK}' stroke-width='2'/></g>")
    bl = balloon(1, 560, 180, '#d65a5a', 'HOSPITAL') + balloon(2, 800, 140, '#e0a43a', 'FOOD') + balloon(3, 1040, 190, '#4f86b8', 'FLIGHTS')
    scissors = (f"<g><g class='bl1'><path d='M300,200 L120,120 L130,100 Z' fill='#cfd6dd' {st}/><circle cx='330' cy='230' r='26' fill='none' stroke='#c0392b' stroke-width='10'/></g>"
                f"<g class='bl2'><path d='M300,200 L120,280 L130,300 Z' fill='#cfd6dd' {st}/><circle cx='330' cy='170' r='26' fill='none' stroke='#c0392b' stroke-width='10'/></g>"
                f"<text x='230' y='360' font-size='30' font-weight='900' fill='#fff' text-anchor='middle' stroke='{INK}' stroke-width='1'>AID CUTS</text></g>")
    dad = person("#5b7fa6", "#6a4b8a", arms=["M-44,-222 Q-70,-190 -60,-150", "M44,-222 Q80,-270 96,-320"])
    mom = person("#c0566a", "#3f6a5a", female=True)
    kid = person("#e0a43a", "#4f86b8", arms=["M-44,-222 Q-64,-190 -60,-150", "M44,-222 Q70,-280 70,-340"])
    fam = at(660, 780, .62, dad) + at(940, 780, .62, mom) + f"<g class='kid'>{at(820, 780, .4, kid)}</g>"
    return _svg(sky + hills("#6d6f80", "#5a5c6b", 640) + ground + huts + post + bl + scissors + fam, style, d)


# ---------------------------------------------------------------- 5. A family meal with almost nothing in the pot; prices rising
def bowl():
    style = f"""
    @keyframes flame {{ 0%,100% {{ transform: scale(1,1); }} 50% {{ transform: scale(.85,1.15); }} }}
    @keyframes shrink {{ 0%,20% {{ transform: scale(1); }} 60%,100% {{ transform: scale(.55); }} }}
    @keyframes up {{ 0% {{ transform: translateY(30px); opacity: 0; }} 30% {{ opacity: 1; }} 100% {{ transform: translateY(-40px); opacity: 1; }} }}
    @keyframes ladle {{ 0%,100% {{ transform: rotate(0); }} 50% {{ transform: rotate(-20deg); }} }}
    @keyframes steam {{ 0% {{ transform: translateY(0); opacity: 0; }} 30% {{ opacity: .5; }} 100% {{ transform: translateY(-80px); opacity: 0; }} }}
    .fl {{ {A('flame', .6, extra='transform-origin:1380px 330px;')} }}
    .coin {{ {A('shrink', 5, .5, it='1', extra='transform-origin:800px 170px;')} }}
    .p1 {{ {A('up', 2.5, 1.0, it='1')} }} .p2 {{ {A('up', 2.5, 1.6, it='1')} }} .p3 {{ {A('up', 2.5, 2.2, it='1')} }}
    .ld {{ {A('ladle', 2.2, extra='transform-origin:700px 600px;')} }}
    .stm {{ {A('steam', 2.6)} }} .stm2 {{ {A('steam', 2.6, 1.3)} }}
    """
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
    room = (f"<rect width='1600' height='900' fill='#3a2c22'/>"
            + "".join(f"<line x1='{x}' y1='0' x2='{x}' y2='640' stroke='#30241b' stroke-width='10'/>" for x in range(30, 1600, 60))
            + f"<rect y='640' width='1600' height='260' fill='#5a4532'/><ellipse cx='800' cy='760' rx='560' ry='90' fill='#a8884a' {st}/>")
    lamp = (f"<rect x='1350' y='340' width='60' height='60' rx='8' fill='#6a5a40' {st}/>"
            f"<g class='fl'><path d='M1380,330 Q1360,300 1380,270 Q1400,300 1380,330 Z' fill='#ffcf5a' {st}/></g>"
            f"<circle cx='1380' cy='310' r='140' fill='#ffcf5a' opacity='.08'/>")
    pot = (f"<ellipse cx='800' cy='700' rx='90' ry='26' fill='#2a2522' {st}/><path d='M710,700 Q720,770 800,775 Q880,770 890,700' fill='#4a4440' {st}/>"
           f"<g class='stm'><path d='M780,680 q-14,-20 0,-40 q14,-20 0,-40' fill='none' stroke='#f3ede4' stroke-width='5' opacity='.5'/></g>"
           f"<g class='stm2'><path d='M820,680 q-14,-20 0,-40 q14,-20 0,-40' fill='none' stroke='#f3ede4' stroke-width='5' opacity='.5'/></g>")

    def bowl_(x):
        return (f"<path d='M{x - 40},740 Q{x},790 {x + 40},740 Z' fill='#e8e2d6' {st}/>"
                + "".join(f"<circle cx='{x - 8 + 8 * k}' cy='744' r='3' fill='#fff'/>" for k in range(3)))
    bowls = bowl_(560) + bowl_(1040) + bowl_(680) + bowl_(920)
    mom = person("#c0566a", "#3f6a5a", female=True, arms=["M-44,-222 Q-70,-190 -60,-150", "M44,-222 Q90,-170 120,-160"])
    dad = person("#5b7fa6", "#6a4b8a")
    k1 = person("#e0a43a", "#4f86b8")
    k2 = person("#7aa86a", "#a05a5a", female=True)
    fam = (at(470, 860, .72, dad) + at(1130, 860, .72, mom, flip=True) + at(620, 830, .45, k1) + at(980, 830, .45, k2))
    ladle = f"<g class='ld'><path d='M1010,560 L860,690' stroke='#8a6a4a' stroke-width='10' stroke-linecap='round'/><circle cx='855' cy='695' r='16' fill='#8a6a4a' {st}/></g>"
    coin = (f"<g class='coin'><circle cx='800' cy='170' r='90' fill='#e8b46a' {st}/><circle cx='800' cy='170' r='70' fill='none' stroke='#b8843a' stroke-width='5'/>"
            f"<text x='800' y='192' font-size='62' font-weight='900' fill='{INK}' text-anchor='middle'>฿77</text></g>"
            f"<text x='800' y='300' font-size='30' font-weight='800' fill='#f3ede4' text-anchor='middle'>per adult, per month</text>")

    def tag(cls, x, label):
        return (f"<g class='{cls}'><rect x='{x}' y='110' width='170' height='64' rx='10' fill='#f3ede4' {st}/>"
                f"<text x='{x + 70}' y='152' font-size='28' font-weight='900' fill='{INK}' text-anchor='middle'>{label}</text>"
                f"<path d='M{x + 140},160 v-34 m-12,12 l12,-14 l12,14' fill='none' stroke='#c0392b' stroke-width='6' stroke-linecap='round'/></g>")
    tags = tag('p1', 1010, 'RICE') + tag('p2', 1200, 'OIL') + tag('p3', 1390, 'EGGS')
    return _svg(room + lamp + fam + pot + bowls + ladle + coin + tags, style)


# ---------------------------------------------------------------- 6. A pregnant woman wades back across the river at night
def river():
    d, sky = night_sky("#0f1428", "#2d3150")
    style = STAR_CSS + f"""
    @keyframes cross {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-640px); }} }}
    @keyframes wade {{ 0%,100% {{ transform: translateY(0) rotate(-1deg); }} 50% {{ transform: translateY(6px) rotate(1deg); }} }}
    @keyframes rip {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-120px); }} }}
    @keyframes fly {{ 0%,100% {{ transform: translate(0,0); opacity: .2; }} 50% {{ transform: translate(30px,-20px); opacity: 1; }} }}
    .walker {{ {A('cross', 16, .3, timing='linear', it='1')} }}
    .wd {{ {A('wade', 1.4, extra='transform-origin:1130px 640px;')} }}
    .rip {{ {A('rip', 3, timing='linear')} }}
    .ff0 {{ {A('fly', 3)} }} .ff1 {{ {A('fly', 4, 1)} }} .ff2 {{ {A('fly', 3.5, 2)} }}
    """
    d += "<clipPath id='water'><rect x='0' y='560' width='1600' height='160'/></clipPath>"
    st = f"stroke='{INK}' stroke-width='4'"
    moon = "<circle cx='1180' cy='140' r='64' fill='#f3dfa8'/><circle cx='1180' cy='140' r='120' fill='#f3dfa8' opacity='.08'/>"
    banks = (f"<path d='M0,560 L420,560 Q380,640 0,700 Z' fill='#262a22'/><path d='M1600,560 L1230,560 Q1280,640 1600,700 Z' fill='#262a22'/>"
             f"<rect y='700' width='1600' height='200' fill='#1d2019'/>")
    water = (f"<rect y='560' width='1600' height='160' fill='#24365a'/>"
             f"<g clip-path='url(#water)'><g class='rip'>"
             + "".join(f"<path d='M{x},{y} q30,-8 60,0 t60,0' fill='none' stroke='#5a78a8' stroke-width='3' opacity='.7'/>" for x in range(0, 1800, 160) for y in (590, 630, 680))
             + "</g><ellipse cx='1180' cy='620' rx='40' ry='8' fill='#f3dfa8' opacity='.4'/></g>")
    signs = (f"<rect x='110' y='450' width='12' height='120' fill='#5a4130'/><rect x='40' y='420' width='170' height='50' rx='6' fill='#e8e2d6' {st}/>"
             f"<text x='125' y='455' font-size='26' font-weight='900' fill='{INK}' text-anchor='middle'>MYANMAR</text>"
             f"<rect x='1470' y='450' width='12' height='120' fill='#5a4130'/><rect x='1390' y='420' width='170' height='50' rx='6' fill='#e8e2d6' {st}/>"
             f"<text x='1475' y='455' font-size='26' font-weight='900' fill='{INK}' text-anchor='middle'>THAILAND</text>")
    camp = f"<g opacity='.6'>{hut(1300, 560, 120, 60, '#4a4a40', '#3a352c', window='#f0c070')}</g>"
    woman = person("#8a5a9a", "#3f5a7a", female=True, belly=True, scarf="#5a6a8a",
                   arms=["M-44,-222 Q-70,-190 -30,-170", "M44,-222 Q70,-200 60,-170"])
    bundle = f"<ellipse cx='-60' cy='-150' rx='34' ry='26' fill='#c9a46a' {st}/>"
    walker = (f"<g class='walker'><g class='wd'>{at(1130, 680, .62, woman + bundle)}</g>"
              f"<ellipse cx='1130' cy='676' rx='70' ry='10' fill='none' stroke='#9fb5d8' stroke-width='3' opacity='.6'/></g>")
    flies = "".join(f"<circle class='ff{i % 3}' cx='{x}' cy='{y}' r='5' fill='#ffe58a'/>" for i, (x, y) in enumerate(((200, 520), (520, 500), (1000, 480), (1250, 520), (760, 450))))
    return _svg(sky + moon + hills("#1c2236", "#171b2b", 500) + banks + water + signs + camp + walker + flies, style, d)


# ---------------------------------------------------------------- 7. Some walk out to work; the most vulnerable stay behind
def work():
    d, sky = night_sky("#6f86a3", "#d6c6a8", stars=False)
    style = f"""
    @keyframes walk {{ from {{ transform: translateX(0); }} to {{ transform: translateX(720px); }} }}
    @keyframes step {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-7px); }} }}
    @keyframes smoke {{ 0% {{ transform: translate(0,0) scale(.6); opacity: .7; }} 100% {{ transform: translate(40px,-140px) scale(1.4); opacity: 0; }} }}
    @keyframes wave {{ 0%,100% {{ transform: rotate(0); }} 50% {{ transform: rotate(-14deg); }} }}
    .w1 {{ {A('walk', 9, 0, timing='linear')} }} .w2 {{ {A('walk', 9, 3, timing='linear')} }} .w3 {{ {A('walk', 9, 6, timing='linear')} }}
    .st {{ {A('step', .6)} }}
    .sm1 {{ {A('smoke', 3)} }} .sm2 {{ {A('smoke', 3, 1.5)} }}
    """
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
    ground = f"<rect y='700' width='1600' height='200' fill='#7a7050'/><path d='M420,760 L1600,740 L1600,800 L420,800 Z' fill='#a09070'/>"
    fence = (f"<rect x='0' y='520' width='420' height='14' fill='#8a6a4a' {st}/><rect x='0' y='600' width='420' height='14' fill='#8a6a4a' {st}/>"
             + "".join(f"<rect x='{x}' y='500' width='16' height='240' fill='#9c7a4a' {st}/>" for x in range(10, 420, 50))
             + f"<rect x='380' y='470' width='26' height='300' fill='#6a4b30' {st}/>")
    camp = hut(40, 520, 200, 90, '#8a7350', '#6b5440')
    factory = (f"<rect x='1220' y='420' width='340' height='300' fill='#9aa3ad' {st}/><path d='M1220,420 l85,-60 v60 l85,-60 v60 l85,-60 v60 l85,-60 v60' fill='#b5bdc6' {st}/>"
               f"<rect x='1500' y='250' width='40' height='170' fill='#7a838c' {st}/>"
               f"<g class='sm1'><circle cx='1520' cy='230' r='28' fill='#e8e2d6' opacity='.7'/></g><g class='sm2'><circle cx='1520' cy='230' r='22' fill='#e8e2d6' opacity='.7'/></g>"
               f"<rect x='1250' y='470' width='280' height='70' rx='8' fill='#f3ede4' {st}/>"
               f"<text x='1390' y='516' font-size='25' font-weight='900' fill='#c0392b' text-anchor='middle'>WORKERS WANTED</text>"
               f"<rect x='1350' y='600' width='80' height='120' fill='#4a4f56' {st}/>")
    walkers = ""
    for i, (sh, lo, fem) in enumerate((("#5b7fa6", "#6a4b8a", False), ("#c0566a", "#3f6a5a", True), ("#7aa86a", "#a05a5a", False))):
        p = person(sh, lo, female=fem, mood="neutral", badge="PERMIT")
        walkers += f"<g class='w{i + 1}'><g class='st'>{at(470, 790, .5, p)}</g></g>"
    elder = person("#8a8a8a", "#5a4a6a", hair="#c8c4bc", female=True, arms=["M-44,-222 Q-60,-190 -70,-120", "M44,-222 Q64,-190 60,-150"])
    cane = f"<line x1='-70' y1='-120' x2='-80' y2='0' stroke='#6a4b30' stroke-width='8'/>"
    child = person("#e0a43a", "#4f86b8", arms=["M-44,-222 Q-64,-190 -60,-150", "M44,-222 Q70,-250 60,-290"])
    behind = at(200, 760, .5, elder + cane) + at(300, 760, .34, child)
    return _svg(sky + hills("#8e9a8a", "#7d8a78", 560) + ground + camp + behind + fence + factory + walkers, style, d)


# ---------------------------------------------------------------- 8. There is still time: an hourglass, donor help, lights coming back on
def hope():
    style = f"""
    @keyframes sky {{ from {{ opacity: 0; }} to {{ opacity: 1; }} }}
    @keyframes rise {{ from {{ transform: translateY(160px); }} to {{ transform: translateY(0); }} }}
    @keyframes sand {{ to {{ stroke-dashoffset: -40; }} }}
    @keyframes fall {{ 0% {{ transform: translateY(0); opacity: 0; }} 15% {{ opacity: 1; }} 100% {{ transform: translateY(420px); opacity: 0; }} }}
    @keyframes on {{ 0% {{ opacity: .05; }} 100% {{ opacity: 1; }} }}
    @keyframes pile {{ from {{ transform: scaleY(.4); }} to {{ transform: scaleY(1); }} }}
    .warm {{ {A('sky', 10, 0, timing='linear', it='1')} }} .sun {{ {A('rise', 12, 0, timing='ease-out', it='1')} }}
    .sd {{ {A('sand', .5, timing='linear')} }} .pl {{ {A('pile', 12, 0, timing='linear', it='1', extra='transform-origin:800px 470px;')} }}
    .c1 {{ {A('fall', 2.4, 0)} }} .c2 {{ {A('fall', 2.4, .8)} }} .c3 {{ {A('fall', 2.4, 1.6)} }}
    .l1 {{ {A('on', 1, 2, it='1')} }} .l2 {{ {A('on', 1, 3.5, it='1')} }} .l3 {{ {A('on', 1, 5, it='1')} }} .l4 {{ {A('on', 1, 6.5, it='1')} }}
    """
    d = ("<linearGradient id='cold' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#1a2036'/><stop offset='1' stop-color='#3b3552'/></linearGradient>"
         "<linearGradient id='warmg' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#3a4a78'/><stop offset='.6' stop-color='#d9876a'/><stop offset='1' stop-color='#f3c07a'/></linearGradient>")
    st = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round'"
    sky = "<rect width='1600' height='900' fill='url(#cold)'/><rect class='warm' width='1600' height='900' fill='url(#warmg)'/>"
    sun = "<g class='sun'><circle cx='800' cy='640' r='130' fill='#ffcf7a'/><circle cx='800' cy='640' r='220' fill='#ffcf7a' opacity='.15'/></g>"
    glass = (f"<path d='M700,180 H900 M700,500 H900' stroke='#8a6a4a' stroke-width='16' stroke-linecap='round'/>"
             f"<path d='M715,190 Q715,300 800,340 Q885,300 885,190 Z' fill='rgba(240,240,255,.25)' {st}/>"
             f"<path d='M715,490 Q715,380 800,340 Q885,380 885,490 Z' fill='rgba(240,240,255,.25)' {st}/>"
             f"<path d='M745,215 Q745,290 800,320 Q855,290 855,215 Z' fill='#e8c27a'/>"
             f"<line class='sd' x1='800' y1='330' x2='800' y2='470' stroke='#e8c27a' stroke-width='6' stroke-dasharray='10 10'/>"
             f"<g class='pl'><path d='M735,485 Q800,410 865,485 Z' fill='#e8c27a'/></g>")
    hands = (f"<path d='M0,120 Q160,110 300,150 Q340,160 330,185 Q300,195 260,180 L230,175 Q240,200 200,205 Q120,200 0,200 Z' fill='{SKIN3}' {st}/>"
             f"<path d='M1600,120 Q1440,110 1300,150 Q1260,160 1270,185 Q1300,195 1340,180 L1370,175 Q1360,200 1400,205 Q1480,200 1600,200 Z' fill='{SKIN2}' {st}/>")
    coins = "".join(f"<g class='c{i}'><circle cx='{x}' cy='230' r='18' fill='#e8b46a' stroke='{INK}' stroke-width='3'/></g>"
                    for i, x in ((1, 300), (2, 1300), (3, 330)))
    ground = "<path d='M0,700 Q400,640 800,690 T1600,670 V900 H0 Z' fill='#2b2a2a'/>"

    def lit_hut(x, k):
        return hut(x, 820, 200, 100, '#5a4a3a', '#3e3229') + f"<rect class='l{k}' x='{x + 76}' y='750' width='48' height='36' fill='#ffd36a' stroke='{INK}' stroke-width='4'/>"
    huts = lit_hut(80, 1) + lit_hut(420, 2) + lit_hut(980, 3) + lit_hut(1320, 4)
    fam = at(760, 860, .45, person('#5b7fa6', '#6a4b8a', mood='hope')) + at(840, 860, .45, person('#c0566a', '#3f6a5a', female=True, mood='hope')) \
        + at(800, 860, .3, person('#e0a43a', '#4f86b8', mood='hope'))
    return _svg(sky + sun + ground + huts + glass + hands + coins + fam, style, d)


CARTOONS = {"roof": roof, "closed": closed, "tvwall": tvwall, "balloons": balloons, "bowl": bowl,
            "river": river, "work": work, "hope": hope}


# ================================================================ Episode 06: "Illegal by force, not by choice"
def _room(wall="#1e2233", floor="#2a2620", y=640):
    return f"<rect width='1600' height='900' fill='{wall}'/><rect y='{y}' width='1600' height='{900 - y}' fill='{floor}'/>"


# ---------------------------------------------------------------- 9. A recurring nightmare of arrest and deportation
def nightmare():
    style = STAR_CSS + f"""
    @keyframes breathe {{ 0%,100% {{ transform: scaleY(1); }} 50% {{ transform: scaleY(1.05); }} }}
    @keyframes z {{ 0% {{ transform: translate(0,0); opacity: 0; }} 20% {{ opacity: 1; }} 100% {{ transform: translate(50px,-110px); opacity: 0; }} }}
    @keyframes dream {{ 0%,8% {{ opacity: 0; transform: scale(.5); }} 16%,72% {{ opacity: 1; transform: scale(1); }} 77%,100% {{ opacity: 0; transform: scale(1.12); }} }}
    @keyframes drive {{ 0%,18% {{ transform: translateX(0); }} 70%,100% {{ transform: translateX(-170px); }} }}
    @keyframes siren {{ 0%,49% {{ fill: #e04a4a; }} 50%,100% {{ fill: #4a7ae0; }} }}
    @keyframes sleep {{ 0%,75% {{ opacity: 1; }} 76%,100% {{ opacity: 0; }} }}
    @keyframes wake {{ 0%,75% {{ opacity: 0; }} 77%,100% {{ opacity: 1; }} }}
    @keyframes shake {{ 0%,100% {{ transform: translateX(0); }} 25% {{ transform: translateX(-3px); }} 75% {{ transform: translateX(3px); }} }}
    @keyframes drip {{ 0%,78% {{ opacity: 0; transform: translateY(0); }} 84% {{ opacity: 1; }} 100% {{ opacity: 0; transform: translateY(46px); }} }}
    .dr {{ {A('dream', 13, .3, it='1', extra='transform-box:fill-box;transform-origin:10% 100%;')} }}
    .car {{ {A('drive', 13, .3, it='1')} }}
    .sir {{ {A('siren', .5, timing='step-end')} }}
    .bl {{ {A('breathe', 3.2, extra='transform-box:fill-box;transform-origin:50% 100%;')} }}
    .zz0 {{ {A('z', 3)} }} .zz1 {{ {A('z', 3, 1)} }} .zz2 {{ {A('z', 3, 2)} }}
    .slp {{ {A('sleep', 13, .3, timing='linear', it='1')} }} .awk {{ {A('wake', 13, .3, timing='linear', it='1')} }}
    .shk {{ {A('shake', .22)} }} .dp {{ {A('drip', 13, .3, it='1')} }}
    """
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
    room = _room("#1c2134", "#2b2520", 650)
    window = (f"<rect x='1230' y='130' width='250' height='240' fill='#0d1222' {st}/>"
              f"<circle cx='1400' cy='200' r='34' fill='#f3dfa8' opacity='.85'/>"
              f"<path d='M1355,130 V370 M1230,250 H1480' stroke='{INK}' stroke-width='8'/>"
              f"<path d='M1230,370 L1080,650 L1630,650 L1480,370 Z' fill='#f3dfa8' opacity='.05'/>")
    clock = (f"<circle cx='1530' cy='470' r='0' fill='none'/>")
    mat = f"<rect x='560' y='648' width='620' height='34' rx='10' fill='#6a5a7a' {st}/>"
    pillow = f"<ellipse cx='640' cy='640' rx='70' ry='26' fill='#e8e2d6' {st}/>"
    sleeper = person("#5b7fa6", "#6a4b8a", arms=["M-40,-222 Q-44,-190 -38,-156", "M40,-222 Q44,-190 38,-156"])
    lying = f"<g transform='translate(910,628) rotate(-90) scale(.9)'>{sleeper}</g>"
    blanket = f"<g class='bl'><path d='M712,596 Q730,580 770,584 L1130,590 Q1160,596 1160,630 L1160,662 L712,662 Z' fill='#4f6a9a' {st}/></g>"
    zz = "".join(f"<text class='zz{i}' x='{640 + 30 * i}' y='{560 - 20 * i}' font-size='{34 + 8 * i}' font-weight='900' fill='#c9d6ff'>z</text>" for i in range(3))
    sleep_g = f"<g class='slp'>{pillow}{lying}{blanket}{zz}</g>"
    # the dream: a van with a siren drives toward a "MYANMAR" sign
    d = "<clipPath id='bub'><ellipse cx='560' cy='290' rx='330' ry='170'/></clipPath>"
    bubble = (f"<g class='dr'><circle cx='640' cy='520' r='14' fill='#e8e2d6' opacity='.9'/><circle cx='610' cy='480' r='22' fill='#e8e2d6' opacity='.9'/>"
              f"<ellipse cx='560' cy='290' rx='330' ry='170' fill='#e8e2d6' {st}/>"
              f"<g clip-path='url(#bub)'><rect x='200' y='330' width='740' height='140' fill='#b9b0a2'/>"
              f"<path d='M200,372 H940' stroke='#f3ede4' stroke-width='6' stroke-dasharray='30 24'/>"
              f"<rect x='415' y='240' width='12' height='95' fill='#5a4130'/><rect x='335' y='196' width='170' height='48' rx='6' fill='#c0392b' {st}/>"
              f"<text x='420' y='230' font-size='26' font-weight='900' fill='#fff' text-anchor='middle'>MYANMAR</text>"
              f"<g class='car'><rect x='640' y='280' width='200' height='76' rx='14' fill='#f6f2ea' {st}/>"
              f"<rect x='660' y='292' width='60' height='34' rx='5' fill='#7a8a9a' {st}/>"
              f"<circle cx='680' cy='300' r='0'/><rect class='sir' x='720' y='262' width='40' height='18' rx='6' fill='#e04a4a' {st}/>"
              f"<rect x='640' y='322' width='200' height='12' fill='#4a7ae0'/>"
              f"<circle cx='680' cy='358' r='20' fill='{INK}'/><circle cx='800' cy='358' r='20' fill='{INK}'/></g></g></g>")
    awake = person("#5b7fa6", "#6a4b8a", arms=["M-44,-222 Q-10,-170 30,-196", "M44,-222 Q10,-170 -30,-196"])
    wake_g = (f"<g class='awk'><g class='shk'>{at(770, 690, .78, awake)}</g>"
              f"<path d='M690,600 Q760,586 840,592 L1160,600 L1160,662 L690,662 Z' fill='#4f6a9a' {st}/>"
              f"<g class='dp'><path d='M830,440 q8,14 0,22 q-8,-8 0,-22 Z' fill='#9fd0ff' {st}/></g>"
              f"<text x='850' y='410' font-size='70' font-weight='900' fill='#ffd36a' stroke='{INK}' stroke-width='3'>!</text></g>")
    return _svg(room + window + clock + mat + sleep_g + bubble + wake_g, style, d)


# ---------------------------------------------------------------- 10. Too afraid to walk to the corner of the road
def corner():
    d, sky = night_sky("#3b3d5e", "#c98a6a", stars=False)
    style = f"""
    @keyframes peek {{ 0%,15% {{ transform: translateX(0); }} 30%,45% {{ transform: translateX(46px); }} 60%,100% {{ transform: translateX(0); }} }}
    @keyframes tremble {{ 0%,100% {{ transform: translateX(0); }} 25% {{ transform: translateX(-2px); }} 75% {{ transform: translateX(2px); }} }}
    @keyframes step {{ 0%,20% {{ opacity: 0; }} 30%,55% {{ opacity: .9; }} 70%,100% {{ opacity: 0; }} }}
    @keyframes blink {{ 0%,49% {{ fill: #e04a4a; }} 50%,100% {{ fill: #4a7ae0; }} }}
    @keyframes glow {{ 0%,100% {{ opacity: .35; }} 50% {{ opacity: .7; }} }}
    .pk {{ {A('peek', 8, .4)} }} .tr {{ {A('tremble', .2)} }}
    .f0 {{ {A('step', 8, .4)} }} .f1 {{ {A('step', 8, .7)} }} .f2 {{ {A('step', 8, 1.0)} }} .f3 {{ {A('step', 8, 1.3)} }}
    .bk {{ {A('blink', .6, timing='step-end')} }} .gl {{ {A('glow', 2.4)} }}
    """
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
    ground = (f"<rect y='690' width='1600' height='70' fill='#8a8070'/><rect y='760' width='1600' height='140' fill='#3e3c3a'/>"
              f"<path d='M0,830 H1600' stroke='#d8d0c0' stroke-width='6' stroke-dasharray='50 40'/>")
    house = (f"<rect x='0' y='300' width='480' height='390' fill='#8a6a5a' {st}/><path d='M-20,310 L240,170 L500,310 Z' fill='#6a4a3e' {st}/>"
             f"<rect x='300' y='450' width='130' height='240' fill='#1a1512' {st}/>"
             f"<rect x='60' y='400' width='150' height='120' fill='#f0c070' {st}/><path d='M135,400 V520 M60,460 H210' stroke='{INK}' stroke-width='6'/>")
    teacher = person("#c0566a", "#3f5a7a", female=True, arms=["M-44,-222 Q-30,-180 10,-176", "M44,-222 Q40,-190 20,-180"])
    books = f"<rect x='-26' y='-200' width='60' height='40' rx='4' fill='#e0a43a' {st}/>"
    t = f"<g class='pk'><g class='tr'>{at(365, 700, .62, teacher + books)}</g></g>"
    frame = f"<rect x='430' y='440' width='50' height='250' fill='#8a6a5a' {st}/>"
    shop = (f"<rect x='1170' y='380' width='360' height='310' fill='#a69a86' {st}/>"
            f"<path d='M1150,380 h400 l-30,70 h-340 Z' fill='#d65a5a' {st}/>"
            + "".join(f"<path d='M{1150 + 50 * i},380 l-4,70' stroke='#f3ede4' stroke-width='14'/>" for i in range(1, 8))
            + f"<rect class='gl' x='1210' y='480' width='280' height='150' fill='#ffd98a' {st}/>"
              f"<text x='1350' y='572' font-size='44' font-weight='900' fill='{INK}' text-anchor='middle'>SHOP</text>")
    path = (f"<path d='M500,725 H1150' stroke='#f3ede4' stroke-width='5' stroke-dasharray='4 18' stroke-linecap='round' opacity='.8'/>"
            f"<rect x='690' y='600' width='240' height='56' rx='28' fill='rgba(20,22,30,.7)'/>"
            f"<text x='810' y='638' font-size='28' font-weight='800' fill='#f3ede4' text-anchor='middle'>just to the corner</text>")
    feet = "".join(f"<g class='f{i}'><ellipse cx='{530 + 46 * i}' cy='{718 + (i % 2) * 12}' rx='14' ry='7' fill='#f3ede4'/></g>" for i in range(4))
    pole = (f"<rect x='1010' y='470' width='14' height='220' fill='#555' {st}/><rect x='960' y='430' width='120' height='50' rx='8' fill='#f6f2ea' {st}/>"
            f"<text x='1020' y='463' font-size='19' font-weight='900' fill='{INK}' text-anchor='middle'>CHECKPOINT</text>"
            f"<circle class='bk' cx='1017' cy='410' r='14' fill='#e04a4a' {st}/>")
    return _svg(sky + ground + shop + path + feet + pole + house + t + frame, style, d)


# ---------------------------------------------------------------- 11. The passport obstacle course
def passport():
    d, sky = night_sky("#55607a", "#b9a998", stars=False)
    style = f"""
    @keyframes walk {{ 0% {{ transform: translateX(0); }} 40%,100% {{ transform: translateX(210px); }} }}
    @keyframes bob {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-6px); }} }}
    @keyframes shutter {{ 0%,10% {{ transform: scaleY(.04); }} 30%,100% {{ transform: scaleY(1); }} }}
    @keyframes rattle {{ 0%,100% {{ transform: rotate(0); }} 25% {{ transform: rotate(-6deg); }} 75% {{ transform: rotate(6deg); }} }}
    @keyframes cross {{ 0%,35% {{ opacity: 0; transform: scale(1.6); }} 42%,100% {{ opacity: 1; transform: scale(1); }} }}
    @keyframes q {{ 0%,45% {{ opacity: 0; }} 55%,100% {{ opacity: 1; }} }}
    .wk {{ {A('walk', 10, .3, it='1')} }} .bb {{ {A('bob', .55)} }}
    .sh {{ {A('shutter', 10, .3, it='1', extra='transform-origin:0 470px;')} }}
    .lk0 {{ {A('rattle', .9, extra='transform-box:fill-box;transform-origin:50% 0;')} }} .lk1 {{ {A('rattle', .9, .3, extra='transform-box:fill-box;transform-origin:50% 0;')} }}
    .lk2 {{ {A('rattle', .9, .6, extra='transform-box:fill-box;transform-origin:50% 0;')} }}
    .px {{ {A('cross', 10, .3, it='1', extra='transform-box:fill-box;transform-origin:center;')} }} .qq {{ {A('q', 10, .3, it='1')} }}
    """
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
    ground = f"<rect y='700' width='1600' height='200' fill='#6e6656'/><path d='M0,760 H1600' stroke='#857c6a' stroke-width='60'/>"

    def gate(x, top, bottom, k):
        return (f"<rect x='{x}' y='560' width='18' height='160' fill='#5a5a5a' {st}/><rect x='{x + 182}' y='560' width='18' height='160' fill='#5a5a5a' {st}/>"
                f"<rect x='{x - 6}' y='600' width='212' height='26' fill='#f3ede4' {st}/>"
                + "".join(f"<rect x='{x - 6 + 42 * i}' y='600' width='21' height='26' fill='#c0392b'/>" for i in range(5))
                + f"<g class='lk{k}'><path d='M{x + 88},622 v-16 a12,12 0 0 1 24,0 v16' fill='none' stroke='{INK}' stroke-width='6'/>"
                  f"<rect x='{x + 82}' y='620' width='36' height='32' rx='5' fill='#e8b46a' {st}/></g>"
                  f"<rect x='{x - 20}' y='470' width='240' height='80' rx='10' fill='#2a2f40' {st}/>"
                  f"<text x='{x + 100}' y='503' font-size='22' font-weight='900' fill='#f3ede4' text-anchor='middle'>{top}</text>"
                  f"<text x='{x + 100}' y='533' font-size='22' font-weight='900' fill='#e8b46a' text-anchor='middle'>{bottom}</text>")
    gates = gate(420, "NAY PYI TAW", "APPROVAL", 0) + gate(700, "POLICE &amp;", "OFFICE LETTERS", 1) + gate(980, "PARENTS'", "LETTER", 2)
    booth = (f"<rect x='1270' y='300' width='300' height='400' fill='#9aa3ad' {st}/><rect x='1250' y='270' width='340' height='60' fill='#5d6d7e' {st}/>"
             f"<text x='1420' y='312' font-size='30' font-weight='900' fill='#fff' text-anchor='middle'>PASSPORTS</text>"
             f"<rect x='1300' y='370' width='240' height='200' fill='#1b1712' {st}/>"
             f"<g class='sh'><rect x='1300' y='370' width='240' height='200' fill='#b5bdc6' {st}/>"
             + "".join(f"<path d='M1300,{390 + 20 * i} H1540' stroke='#8a939c' stroke-width='3'/>" for i in range(9))
             + f"<rect x='1320' y='440' width='200' height='56' rx='6' fill='#c0392b' {st}/>"
               f"<text x='1420' y='478' font-size='28' font-weight='900' fill='#fff' text-anchor='middle'>SUSPENDED</text></g>")
    book = (f"<rect x='1370' y='120' width='100' height='130' rx='10' fill='#7a2a2a' {st}/><circle cx='1420' cy='170' r='22' fill='none' stroke='#e8b46a' stroke-width='4'/>"
            f"<text x='1420' y='228' font-size='14' font-weight='900' fill='#e8b46a' text-anchor='middle'>PASSPORT</text>"
            f"<g class='px'><path d='M1350,110 L1490,260 M1490,110 L1350,260' stroke='#e04a4a' stroke-width='16' stroke-linecap='round'/></g>")
    p = person("#5b7fa6", "#6a4b8a", arms=["M-44,-222 Q-64,-190 -60,-150", "M44,-222 Q70,-200 70,-160"])
    walker = f"<g class='wk'><g class='bb'>{at(150, 760, .58, p)}</g></g>"
    q = f"<g class='qq'><text x='370' y='520' font-size='80' font-weight='900' fill='#ffd36a' stroke='{INK}' stroke-width='3'>?</text></g>"
    return _svg(sky + hills("#6f7486", "#636878", 560) + ground + gates + booth + book + walker + q, style, d)


# ---------------------------------------------------------------- 12. The CI centre: a database check, a name on a wanted list
def cicentre():
    style = f"""
    @keyframes scan {{ 0% {{ transform: translateY(0); }} 100% {{ transform: translateY(180px); }} }}
    @keyframes hit {{ 0%,55% {{ opacity: 0; }} 58%,100% {{ opacity: 1; }} }}
    @keyframes scanbar {{ 0%,55% {{ opacity: 1; }} 57%,100% {{ opacity: 0; }} }}
    @keyframes stamp {{ 0%,62% {{ opacity: 0; transform: translateY(-160px) scale(1.4); }} 66% {{ opacity: 1; transform: translateY(0) scale(1); }} 100% {{ opacity: 1; }} }}
    @keyframes leave {{ 0%,78% {{ transform: translateX(0); }} 100% {{ transform: translateX(-230px); }} }}
    @keyframes blink {{ 0%,49% {{ opacity: 1; }} 50%,100% {{ opacity: .3; }} }}
    .sc {{ {A('scan', 1.4, timing='linear', it='4', extra='')} }} .sb {{ {A('scanbar', 10, .3, timing='linear', it='1')} }}
    .ht {{ {A('hit', 10, .3, timing='linear', it='1')} }} .hb {{ {A('blink', .6, timing='step-end')} }}
    .stp {{ {A('stamp', 10, .3, timing='ease-in', it='1', extra='transform-box:fill-box;transform-origin:center;')} }}
    .lv {{ {A('leave', 10, .3, it='1')} }}
    """
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
    room = _room("#2e3a4a", "#3a3530", 700)
    monitor = (f"<rect x='960' y='90' width='560' height='360' rx='16' fill='#14181f' {st}/>"
               f"<rect x='980' y='110' width='520' height='320' fill='#0d2a2a'/>"
               f"<text x='1000' y='150' font-size='24' font-weight='900' fill='#7fe0c0'>DATABASE CHECK</text>"
               + "".join(f"<rect x='1000' y='{180 + 40 * i}' width='{300 + (i * 53) % 140}' height='18' rx='4' fill='#3a6a64'/>" for i in range(6))
               + f"<g class='sb'><g class='sc'><rect x='985' y='172' width='510' height='34' fill='#7fe0c0' opacity='.25'/></g></g>"
                 f"<g class='ht'><g class='hb'><rect x='985' y='292' width='510' height='34' fill='#c0392b'/>"
                 f"<text x='1240' y='317' font-size='22' font-weight='900' fill='#fff' text-anchor='middle'>MATCH · WANTED LIST</text></g></g>"
                 f"<rect x='1220' y='450' width='40' height='40' fill='#14181f'/>")
    clerk = at(1240, 650, .62, person("#3e4a5c", "#2e3644", skin=SKIN3, mood="neutral"))
    counter = (f"<rect x='620' y='600' width='980' height='120' fill='#6a5a4a' {st}/>"
               f"<rect x='620' y='590' width='980' height='22' fill='#8a7a64' {st}/>"
               f"<text x='1110' y='675' font-size='30' font-weight='900' fill='#f3ede4' text-anchor='middle' letter-spacing='2'>CERTIFICATE OF IDENTITY (CI)</text>")
    glass = f"<rect x='1050' y='330' width='380' height='262' fill='#bfe0ff' opacity='.12' stroke='#9fc0dd' stroke-width='4'/>"
    form = (f"<rect x='760' y='545' width='140' height='50' fill='#f6f2ea' {st} transform='rotate(-4 830 570)'/>"
            f"<g class='stp'><g transform='rotate(-10 830 560)'><rect x='740' y='520' width='180' height='70' rx='8' fill='none' stroke='#c0392b' stroke-width='8'/>"
            f"<text x='830' y='570' font-size='40' font-weight='900' fill='#c0392b' text-anchor='middle'>DENIED</text></g></g>")
    appl = person("#7aa86a", "#5a4a6a", arms=["M-44,-222 Q-64,-190 -60,-150", "M44,-222 Q90,-200 120,-190"])
    applicant = f"<g class='lv'>{at(600, 840, .85, appl)}</g>"
    queue = at(190, 840, .7, person("#c0566a", "#3f6a5a", female=True)) + at(370, 840, .75, person("#e0a43a", "#4f86b8"))
    return _svg(room + monitor + glass + clerk + counter + form + queue + applicant, style)


# ---------------------------------------------------------------- 13. Always watched: eyes open in every window
def watched():
    d, sky = night_sky("#0f1426", "#2a2f4a")
    style = STAR_CSS + f"""
    @keyframes open {{ 0% {{ transform: scaleY(0); }} 100% {{ transform: scaleY(1); }} }}
    @keyframes look {{ 0%,100% {{ transform: translateX(-8px); }} 50% {{ transform: translateX(8px); }} }}
    @keyframes walk {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-520px); }} }}
    @keyframes bob {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-6px); }} }}
    @keyframes pan {{ 0%,100% {{ transform: rotate(-14deg); }} 50% {{ transform: rotate(14deg); }} }}
    @keyframes ph {{ 0%,100% {{ opacity: .5; }} 50% {{ opacity: 1; }} }}
    .wk {{ {A('walk', 16, .3, timing='linear', it='1')} }} .bb {{ {A('bob', .6)} }} .lk {{ {A('look', 4)} }} .ph {{ {A('ph', 1.6)} }}
    .cam {{ {A('pan', 5, extra='transform-box:fill-box;transform-origin:0% 50%;')} }}
    """ + "".join(f".e{i} {{ {A('open', .5, .6 + 1.1 * i, it='1', extra='transform-box:fill-box;transform-origin:center;')} }}" for i in range(8))
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
    blds, eyes = "", ""
    xs = [(0, 300, 300), (300, 220, 380), (520, 280, 260), (800, 240, 360), (1040, 300, 300), (1340, 260, 340)]
    k = 0
    for i, (x, w, top) in enumerate(xs):
        blds += f"<rect x='{x}' y='{top}' width='{w}' height='{700 - top}' fill='{['#232842', '#1d2238'][i % 2]}' stroke='#11141f' stroke-width='4'/>"
        for wy in range(top + 50, 600, 130):
            for wx in range(x + 40, x + w - 60, 110):
                lit = (wx + wy) % 3 == 0
                blds += f"<rect x='{wx}' y='{wy}' width='70' height='70' fill='{'#3a3f5c' if not lit else '#5a5468'}' stroke='#11141f' stroke-width='3'/>"
                if k < 8 and (wx * 7 + wy) % 5 in (0, 2):
                    eyes += (f"<g class='e{k}'><path d='M{wx + 8},{wy + 35} Q{wx + 35},{wy + 12} {wx + 62},{wy + 35} Q{wx + 35},{wy + 58} {wx + 8},{wy + 35} Z' fill='#f3ede4'/>"
                             f"<g class='lk'><circle cx='{wx + 35}' cy='{wy + 35}' r='10' fill='{INK}'/></g></g>")
                    k += 1
    ground = f"<rect y='700' width='1600' height='200' fill='#1a1c26'/><rect y='690' width='1600' height='20' fill='#2a2c38'/>"
    cams = "".join(f"<rect x='{x}' y='420' width='12' height='280' fill='#444a5a'/><g class='cam'><rect x='{x + 6}' y='410' width='70' height='34' rx='6' fill='#cfd6dd' {st}/>"
                   f"<circle cx='{x + 70}' cy='427' r='8' fill='#e04a4a'/></g>" for x in (420, 1130))
    walker = person("#4a5a6a", "#3a3a4a", scarf="#2e3644", arms=["M-44,-222 Q-64,-190 -60,-150", "M44,-222 Q50,-200 30,-190"])
    glow = "<g class='ph'><circle cx='1218' cy='672' r='26' fill='#9fd0ff' opacity='.5'/></g>"
    w = f"<g class='wk'><g class='bb'>{at(1200, 790, .55, walker)}</g>{glow}</g>"
    return _svg(sky + blds + eyes + ground + cams + w, style, d)


# ---------------------------------------------------------------- 14. Punishment by proxy: the family back home pays
def proxy():
    d, sky = night_sky("#141a2c", "#3b3552")
    style = STAR_CSS + f"""
    @keyframes knock {{ 0%,100% {{ transform: translateX(0); }} 20% {{ transform: translateX(-6px); }} 40% {{ transform: translateX(6px); }} 60% {{ transform: translateX(-4px); }} }}
    @keyframes kt {{ 0%,30% {{ opacity: 0; transform: scale(.6); }} 34%,48% {{ opacity: 1; transform: scale(1); }} 52%,100% {{ opacity: 0; }} }}
    @keyframes nail {{ 0%,50% {{ opacity: 0; transform: translateY(-40px) rotate(-12deg); }} 58%,100% {{ opacity: 1; transform: translateY(0) rotate(-3deg); }} }}
    @keyframes paper {{ 0% {{ transform: translate(0,-300px) rotate(0); opacity: 0; }} 10% {{ opacity: 1; }} 100% {{ transform: translate(var(--dx),0) rotate(var(--r)); opacity: 1; }} }}
    @keyframes sig {{ 0%,100% {{ opacity: .15; }} 50% {{ opacity: .8; }} }}
    @keyframes ph {{ 0%,100% {{ opacity: .4; }} 50% {{ opacity: 1; }} }}
    .dr {{ {A('knock', .5, 3, it='6')} }} .kt {{ {A('kt', 10, .3, it='1', extra='transform-box:fill-box;transform-origin:center;')} }}
    .nl {{ {A('nail', 10, .3, it='1', extra='transform-box:fill-box;transform-origin:center;')} }}
    .p1 {{ --dx: -30px; --r: -18deg; {A('paper', 2, 6.5, timing='ease-out', it='1', extra='transform-box:fill-box;transform-origin:center;')} }} .p2 {{ --dx: 40px; --r: 12deg; {A('paper', 2, 7.2, timing='ease-out', it='1', extra='transform-box:fill-box;transform-origin:center;')} }}
    .s0 {{ {A('sig', 2)} }} .s1 {{ {A('sig', 2, .4)} }} .s2 {{ {A('sig', 2, .8)} }} .ph {{ {A('ph', 1.6)} }}
    """
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
    ground = f"<rect y='720' width='1600' height='180' fill='#24261f'/>"
    divide = (f"<path d='M640,900 Q700,800 660,720 Q620,640 700,560' fill='none' stroke='#3e5a8a' stroke-width='60' opacity='.7'/>"
              f"<path d='M640,900 Q700,800 660,720 Q620,640 700,560' fill='none' stroke='#5a78a8' stroke-width='6' stroke-dasharray='14 16'/>")

    def post(x, label):
        return (f"<rect x='{x + 74}' y='600' width='12' height='120' fill='#5a4130'/><rect x='{x}' y='566' width='160' height='46' rx='6' fill='#e8e2d6' {st}/>"
                f"<text x='{x + 80}' y='598' font-size='24' font-weight='900' fill='{INK}' text-anchor='middle'>{label}</text>")
    son = person("#5b7fa6", "#6a4b8a", arms=["M-44,-222 Q-60,-190 -30,-170", "M44,-222 Q70,-230 40,-262"])
    left = (at(330, 770, .62, son) + "<g class='ph'><rect x='336' y='592' width='22' height='36' rx='4' fill='#9fd0ff'/></g>"
            + post(80, "THAILAND")
            + "".join(f"<path class='s{i}' d='M{420 + 40 * i},{560 - 10 * i} q30,-30 0,-60' fill='none' stroke='#9fd0ff' stroke-width='6' stroke-linecap='round' transform='rotate(40 {420 + 40 * i} {530})'/>" for i in range(3)))
    house = (f"<rect x='860' y='420' width='420' height='300' fill='#7a5a3a' {st}/><path d='M830,430 L1070,280 L1310,430 Z' fill='#5a4130' {st}/>"
             f"<g class='dr'><rect x='980' y='560' width='110' height='160' fill='#4a3020' {st}/><circle cx='1070' cy='645' r='7' fill='#e8b46a'/></g>"
             f"<rect x='1140' y='500' width='100' height='80' fill='#f0c070' {st}/>"
             f"<g class='kt'><text x='930' y='540' font-size='40' font-weight='900' fill='#ffd36a' stroke='{INK}' stroke-width='2' transform='rotate(-12 930 540)'>KNOCK</text>"
             f"<text x='1110' y='520' font-size='40' font-weight='900' fill='#ffd36a' stroke='{INK}' stroke-width='2' transform='rotate(10 1110 520)'>KNOCK</text></g>"
             f"<g class='nl'><rect x='880' y='450' width='130' height='90' fill='#f6f2ea' {st}/>"
             f"<text x='945' y='482' font-size='18' font-weight='900' fill='#c0392b' text-anchor='middle'>NOTICE</text>"
             f"<text x='945' y='508' font-size='15' font-weight='800' fill='{INK}' text-anchor='middle'>PROPERTY TO</text>"
             f"<text x='945' y='528' font-size='15' font-weight='800' fill='{INK}' text-anchor='middle'>BE SEIZED</text></g>")
    papers = "".join(f"<g class='p{i}'><rect x='{x}' y='700' width='90' height='60' fill='#f6f2ea' {st}/>"
                     f"<text x='{x + 45}' y='738' font-size='16' font-weight='900' fill='{INK}' text-anchor='middle'>LAWSUIT</text></g>"
                     for i, x in ((1, 1300), (2, 1400)))
    father = person("#8a8a8a", "#5a4a6a", hair="#c8c4bc", arms=["M-44,-222 Q-64,-190 -60,-150", "M44,-222 Q80,-260 46,-286"])
    mother = person("#9a6a8a", "#4a5a4a", hair="#c8c4bc", female=True, arms=["M-44,-222 Q-60,-190 -70,-120", "M44,-222 Q64,-190 60,-150"])
    cane = "<line x1='-70' y1='-120' x2='-80' y2='0' stroke='#6a4b30' stroke-width='8'/>"
    parents = at(1380, 780, .55, father) + at(1500, 780, .52, mother + cane)
    return _svg(sky + hills("#262b3e", "#1f2333", 600) + ground + divide + left + post(1430, "MYANMAR") + house + papers + parents, style, d)


# ---------------------------------------------------------------- 15. Sent back across the water, toward the frontline
def deport():
    d, sky = night_sky("#5a5a78", "#c9a088", stars=False)
    style = f"""
    @keyframes sail {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-640px); }} }}
    @keyframes rock {{ 0%,100% {{ transform: rotate(-2deg); }} 50% {{ transform: rotate(2deg); }} }}
    @keyframes rip {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-160px); }} }}
    @keyframes point {{ 0%,100% {{ transform: translateX(0); }} 50% {{ transform: translateX(-10px); }} }}
    @keyframes bird {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-1800px); }} }}
    .boat {{ {A('sail', 14, .3, timing='ease-in-out', it='1')} }} .rk {{ {A('rock', 2.2, extra='transform-box:fill-box;transform-origin:50% 100%;')} }}
    .rip {{ {A('rip', 3, timing='linear')} }} .pt {{ {A('point', 1.4)} }} .bd {{ {A('bird', 20, timing='linear')} }}
    """
    d += "<clipPath id='sea'><rect x='0' y='560' width='1600' height='340'/></clipPath>"
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"
    sea = (f"<rect y='560' width='1600' height='340' fill='#3f5a7a'/><g clip-path='url(#sea)'><g class='rip'>"
           + "".join(f"<path d='M{x},{y} q30,-8 60,0 t60,0' fill='none' stroke='#7a98bf' stroke-width='3' opacity='.6'/>" for x in range(0, 1800, 170) for y in (600, 660, 740, 820))
           + "</g></g>")
    left_shore = f"<path d='M0,520 L330,520 Q380,600 300,640 L0,660 Z' fill='#4a5038' {st}/>"
    right_shore = f"<path d='M1600,520 L1300,520 L1280,600 L1600,600 Z' fill='#5a5a48' {st}/><rect x='1180' y='590' width='200' height='18' fill='#8a6a4a' {st}/>"
    truck = (f"<rect x='40' y='410' width='190' height='100' rx='10' fill='#4f5f3a' {st}/><rect x='230' y='440' width='70' height='70' rx='8' fill='#5d6d48' {st}/>"
             f"<circle cx='90' cy='515' r='22' fill='{INK}'/><circle cx='250' cy='515' r='22' fill='{INK}'/>")
    sign = (f"<rect x='150' y='280' width='12' height='130' fill='#5a4130'/><g class='pt'><path d='M60,240 H240 V300 H60 L20,270 Z' fill='#c0392b' {st}/>"
            f"<text x='140' y='280' font-size='26' font-weight='900' fill='#fff' text-anchor='middle'>FRONTLINE</text></g>")

    def label(x, y, t):
        return f"<rect x='{x - 100}' y='{y - 34}' width='200' height='48' rx='6' fill='#e8e2d6' {st}/><text x='{x}' y='{y}' font-size='26' font-weight='900' fill='{INK}' text-anchor='middle'>{t}</text>"
    labels = label(1470, 490, "RANONG") + label(260, 590, "KAWTHAUNG")
    men = "".join(at(1230 + 50 * i, 640, .3, person(c, "#4a4a5a")) for i, c in enumerate(("#5b7fa6", "#7aa86a", "#c06a4a", "#e0a43a")))
    hull = f"<path d='M1180,630 L1450,630 L1420,690 Q1300,705 1200,690 Z' fill='#8a6a4a' {st}/><rect x='1430' y='590' width='12' height='60' fill='#5a4130'/>"
    boat = f"<g class='boat'><g class='rk'>{men}{hull}</g></g>"
    birds = "<g class='bd'>" + "".join(f"<path d='M{1650 + 60 * i},{120 + 30 * (i % 2)} q15,-14 30,0 q15,-14 30,0' fill='none' stroke='#3a3a4a' stroke-width='4'/>" for i in range(3)) + "</g>"
    return _svg(sky + hills("#7d7a8a", "#6a687a", 520) + sea + left_shore + right_shore + truck + sign + labels + boat + birds, style, d)


# ---------------------------------------------------------------- 16. Lanterns rise over Chiang Mai; one stays tied down
def lantern():
    d, sky = night_sky("#0c1024", "#2e2a48")
    style = STAR_CSS + f"""
    @keyframes rise {{ 0% {{ transform: translate(0,0); opacity: 0; }} 8% {{ opacity: 1; }} 100% {{ transform: translate(var(--dx),-900px); opacity: .9; }} }}
    @keyframes tug {{ 0%,100% {{ transform: translateY(0) rotate(-3deg); }} 50% {{ transform: translateY(-26px) rotate(3deg); }} }}
    @keyframes flick {{ 0%,100% {{ opacity: .85; }} 50% {{ opacity: 1; }} }}
    @keyframes look {{ 0%,100% {{ transform: rotate(0); }} 50% {{ transform: rotate(-6deg); }} }}
    .tg {{ {A('tug', 2.6, extra='transform-box:fill-box;transform-origin:50% 100%;')} }} .fk {{ {A('flick', .9)} }}
    """ + "".join(f".l{i} {{ --dx: {(-1) ** i * (30 + 17 * i)}px; {A('rise', 9 + i % 4, .2 + 1.1 * i, timing='linear')} }}" for i in range(9))
    st = f"stroke='{INK}' stroke-width='4' stroke-linejoin='round'"

    def lamp(x, y, s=1.0):
        return (f"<path d='M{x - 30 * s},{y - 70 * s} Q{x},{y - 90 * s} {x + 30 * s},{y - 70 * s} L{x + 24 * s},{y} L{x - 24 * s},{y} Z' fill='#f0a04a' stroke='#8a4a1a' stroke-width='3'/>"
                f"<ellipse cx='{x}' cy='{y - 6 * s}' rx='{14 * s}' ry='{6 * s}' fill='#ffe58a'/>"
                f"<circle cx='{x}' cy='{y - 40 * s}' r='{70 * s}' fill='#ffb85a' opacity='.12'/>")
    flying = "".join(f"<g class='l{i}'>{lamp(140 + 160 * i, 880, .8 + .1 * (i % 3))}</g>" for i in range(9))
    wall = (f"<rect y='520' width='1600' height='380' fill='#5a3a2a' {st}/>"
            + "".join(f"<rect x='{x}' y='490' width='60' height='40' fill='#5a3a2a' {st}/>" for x in range(20, 1600, 120))
            + "".join(f"<path d='M0,{y} H1600' stroke='#4a2e22' stroke-width='3'/>" for y in range(560, 900, 40))
            + f"<rect x='640' y='560' width='200' height='340' fill='#2a1a14' {st}/>"
            + "<rect y='760' width='1600' height='140' fill='#2a201c'/>")
    p = person("#5b7fa6", "#6a4b8a", arms=["M-44,-222 Q-64,-190 -60,-150", "M44,-222 Q80,-280 70,-330"])
    who = at(1060, 770, .62, p)
    tied = (f"<g class='tg'>{lamp(1120, 300, 1.2)}</g>"
            f"<path d='M1120,300 Q1110,400 1104,566' fill='none' stroke='#e8e2d6' stroke-width='3'/>"
            f"<path d='M1104,566 Q1180,640 1230,700' fill='none' stroke='#e8e2d6' stroke-width='3'/>"
            f"<ellipse cx='1250' cy='716' rx='80' ry='42' fill='#7a7a7a' {st}/>"
            f"<text x='1250' y='724' font-size='22' font-weight='900' fill='#f3ede4' text-anchor='middle'>NO PAPERS</text>")
    return _svg(sky + flying + wall + tied + who, style, d)


CARTOONS.update({"nightmare": nightmare, "corner": corner, "passport": passport, "cicentre": cicentre,
                 "watched": watched, "proxy": proxy, "deport": deport, "lantern": lantern})


# ---------------------------------------------------------------- Episode 07: the Myanmar alphabet
def stylus():
    """Why the letters are round: a straight stroke tears the palm leaf; round letters don't; soot makes them visible."""
    style = """
    @keyframes fin { from { opacity: 0; } to { opacity: 1; } }
    @keyframes fout { from { opacity: 1; } to { opacity: 0; } }
    @keyframes drawl { from { stroke-dashoffset: 470; } to { stroke-dashoffset: 0; } }
    @keyframes gdr { from { stroke-dashoffset: 1400; } to { stroke-dashoffset: 0; } }
    @keyframes ink { from { fill-opacity: 0; } to { fill-opacity: 1; } }
    @keyframes split { from { transform: translateY(0); } to { transform: translateY(-10px) rotate(-1deg); } }
    @keyframes stamp { 0% { opacity: 0; transform: scale(2); } 60% { opacity: 1; transform: scale(.92); } 100% { opacity: 1; transform: scale(1); } }
    @keyframes sty { 0%,10% { transform: translate(300px,402px); opacity: 0; } 12.5% { transform: translate(300px,402px); opacity: 1; }
      22.5% { transform: translate(770px,402px); } 30% { transform: translate(840px,250px); } 43% { transform: translate(330px,240px); }
      45% { transform: translate(350px,420px); } 50.5% { transform: translate(560px,420px); } 56% { transform: translate(790px,420px); }
      61.5% { transform: translate(1020px,420px); } 67% { transform: translate(1250px,420px); } 70%,100% { transform: translate(1380px,250px); opacity: 1; } }
    @keyframes wipe { 0% { transform: translateX(0); opacity: 0; } 8% { opacity: 1; } 92% { opacity: 1; } 100% { transform: translateX(1280px); opacity: 0; } }
    @keyframes cap { 0% { opacity: 0; transform: translateY(14px); } 12%, 88% { opacity: 1; transform: none; } 100% { opacity: 0; } }
    .sty { """ + A('sty', 20, 0, 'ease-in-out', '1') + """ }
    .ln { stroke-dasharray: 470; """ + A('drawl', 2, 2.5, 'linear', '1') + """ }
    .tear { """ + A('fin', .35, 5.6, 'ease-out', '1') + """ }
    .top { """ + A('split', .4, 5.7, 'ease-out', '1') + """ }
    .xx { """ + A('stamp', .5, 6.1, 'ease-out', '1', 'transform-box:fill-box;transform-origin:center;') + """ }
    .l1 { """ + A('fout', .6, 8.2, 'ease-in', '1') + """ }
    .l2 { """ + A('fin', .6, 8.6, 'ease-out', '1') + """ }
    .g0 { stroke-dasharray: 1400; """ + A('gdr', 1.1, 9.0, 'ease-in-out', '1') + """ }
    .g1 { stroke-dasharray: 1400; """ + A('gdr', 1.1, 10.1, 'ease-in-out', '1') + """ }
    .g2 { stroke-dasharray: 1400; """ + A('gdr', 1.1, 11.2, 'ease-in-out', '1') + """ }
    .g3 { stroke-dasharray: 1400; """ + A('gdr', 1.1, 12.3, 'ease-in-out', '1') + """ }
    .ok { """ + A('stamp', .5, 14.2, 'ease-out', '1', 'transform-box:fill-box;transform-origin:center;') + """ }
    .inked { """ + A('ink', 1.6, 15.8, 'ease-in', '1') + """ }
    .cloth { """ + A('wipe', 2.2, 15.5, 'ease-in-out', '1') + """ }
    .c1 { """ + A('cap', 7.9, .3, 'ease-out', '1') + """ }
    .c2 { """ + A('cap', 6.6, 8.6, 'ease-out', '1') + """ }
    .c3 { opacity: 0; """ + A('fin', .6, 15.5, 'ease-out', '1') + """ }
    """
    st = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round'"
    bg = ("<rect width='1600' height='900' fill='#3a2a1f'/>"
          + "".join(f"<rect x='{x}' y='0' width='6' height='560' fill='#33251b'/>" for x in range(40, 1600, 160))
          + "<rect y='560' width='1600' height='340' fill='#6b4a2e'/><rect y='560' width='1600' height='14' fill='#7e5a38'/>")

    def leaf(extra=""):
        ribs = "".join(f"<path d='M230,{y} H1370' stroke='#d2b574' stroke-width='2' opacity='.7'/>" for y in (352, 380, 420, 448))
        return (f"<rect x='180' y='325' width='1240' height='150' rx='70' fill='#ecd394' {st}/>{ribs}"
                f"<circle cx='430' cy='400' r='9' fill='#3a2a1f'/><circle cx='1170' cy='400' r='9' fill='#3a2a1f'/>{extra}")

    tear = (f"<g class='tear'><path d='M300,402 L340,394 L380,408 L420,392 L460,410 L500,394 L540,408 L580,393 L620,409 L660,395 L700,407 L770,401' "
            f"fill='none' stroke='#3a2a1f' stroke-width='12' stroke-linejoin='round'/></g>")
    leaf1 = (f"<g class='l1'><g class='top'><rect x='180' y='325' width='1240' height='78' rx='0' fill='none'/></g>{leaf()}"
             f"<path class='ln' d='M300,402 H770' stroke='#7a5a2a' stroke-width='7' fill='none' stroke-linecap='round'/>{tear}"
             f"<g class='xx'><circle cx='900' cy='400' r='56' fill='#c0392b' {st}/><path d='M876,376 L924,424 M924,376 L876,424' stroke='#fff' stroke-width='12' stroke-linecap='round'/></g></g>")
    letters = "".join(f"<text class='g{i}' x='{430 + i * 230}' y='452' font-size='150' text-anchor='middle' fill='none' stroke='#8a6a3a' stroke-width='5' "
                      f"font-family='MM, sans-serif'>{ch}</text>" for i, ch in enumerate("ဝဂကဓ"))
    inked = "".join(f"<text x='{430 + i * 230}' y='452' font-size='150' text-anchor='middle' fill='#2b2420' font-family='MM, sans-serif'>{ch}</text>"
                    for i, ch in enumerate("ဝဂကဓ"))
    leaf2 = (f"<g class='l2'>{leaf()}{letters}<g class='inked'>{inked}</g>"
             f"<g class='ok'><circle cx='1500' cy='400' r='56' fill='#3fa87a' {st}/><path d='M1472,400 L1494,424 L1532,378' stroke='#fff' stroke-width='12' fill='none' stroke-linecap='round' stroke-linejoin='round'/></g>"
             f"<g class='cloth'><rect x='70' y='330' width='150' height='140' rx='40' fill='#3b3530' {st}/><path d='M100,350 q30,20 0,40 q30,20 0,40' stroke='#55504a' stroke-width='6' fill='none'/></g></g>")
    pen = (f"<g class='sty'><g transform='rotate(-35)'><path d='M0,0 L14,-36 L14,-300 L-14,-300 L-14,-36 Z' fill='#c9a56a' {st}/>"
           f"<rect x='-14' y='-300' width='28' height='60' fill='#8a5a2a' {st}/><path d='M0,0 L6,-16 L-6,-16 Z' fill='#5a5a5a'/></g></g>")
    capf = "font-family='Caveat, MM, cursive' font-size='64' font-weight='700' text-anchor='middle'"
    caps = (f"<text class='c1' x='800' y='190' {capf} fill='#ffc93c'>A straight line… tears the leaf</text>"
            f"<text class='c2' x='800' y='190' {capf} fill='#ffc93c'>Curves glide along it</text>"
            f"<text class='c3' x='800' y='190' {capf} fill='#ffc93c'>Rub in soot, and the letters appear</text>")
    return _svg(bg + leaf1 + leaf2 + pen + caps, style)


def chant():
    """A classroom: letters appear on the board while children chant their names."""
    names = [("က", "ka gyi"), ("ခ", "kha gwe"), ("ဂ", "ga nge"), ("ဃ", "ga gyi"), ("င", "nga")]
    style = """
    @keyframes pop { 0% { opacity: 0; transform: scale(.3); } 60% { opacity: 1; transform: scale(1.15); } 100% { opacity: 1; transform: scale(1); } }
    @keyframes bub { 0% { opacity: 0; transform: scale(.4) translateY(30px); } 12% { opacity: 1; transform: scale(1); } 80% { opacity: 1; } 100% { opacity: 0; transform: translateY(-30px); } }
    @keyframes bob { 0%,100% { transform: translateY(0); } 50% { transform: translateY(-8px); } }
    @keyframes point { 0%,100% { transform: rotate(0); } 50% { transform: rotate(-6deg); } }
    """
    for i in range(5):
        style += f".b{i} {{ {A('pop', .6, .6 + i * 1.4, 'ease-out', '1', 'transform-box:fill-box;transform-origin:center;')} }}\n"
        style += f".s{i} {{ opacity:0; {A('bub', 1.8, .7 + i * 1.4, 'ease-out', '1', 'transform-box:fill-box;transform-origin:50% 100%;')} }}\n"
    style += ".kid0 { " + A('bob', 1.4, 0) + " } .kid1 { " + A('bob', 1.4, .35) + " } .kid2 { " + A('bob', 1.4, .7) + " } .kid3 { " + A('bob', 1.4, 1.05) + " }"
    style += ".tch { " + A('point', 1.4, 0, extra='transform-box:fill-box;transform-origin:0% 100%;') + " }"
    st = f"stroke='{INK}' stroke-width='5' stroke-linejoin='round'"
    room = ("<rect width='1600' height='900' fill='#e7d3a8'/><rect y='0' width='1600' height='60' fill='#d9c08e'/>"
            "<rect y='690' width='1600' height='210' fill='#9a6b43'/><rect y='690' width='1600' height='12' fill='#b07c4e'/>")
    board = (f"<rect x='430' y='110' width='740' height='330' rx='14' fill='#2f4a3c' stroke='#6b4a2e' stroke-width='16'/>"
             + "".join(f"<text class='b{i}' x='{530 + i * 135}' y='330' font-size='130' fill='#f3ede4' text-anchor='middle' font-family='MM, sans-serif'>{ch}</text>"
                       for i, (ch, _) in enumerate(names)))
    teacher = at(1330, 760, .95, person("#f3ede4", "#7a3b2e", female=True, mood="hope",
                                       arms=["M-44,-222 Q-80,-250 -110,-300", "M44,-222 Q64,-190 60,-150"]), "tch")
    stick = "<path d='M1225,470 L1060,330' stroke='#6b4a2e' stroke-width='10' stroke-linecap='round'/>"
    kids = "".join(at(330 + k * 230, 860, .78, person("#f6f2ea", "#2f6b4a", female=k % 2 == 1, mood="hope",
                                                      arms=["M-44,-222 Q-70,-250 -60,-300" if k == 1 else "M-44,-222 Q-64,-190 -60,-150",
                                                            "M44,-222 Q64,-190 60,-150"]), f"kid{k}") for k in range(4))
    bubbles = ""
    for i, (ch, nm) in enumerate(names):
        x = 330 + (i % 4) * 230
        bubbles += (f"<g class='s{i}'><rect x='{x - 105}' y='470' width='210' height='86' rx='40' fill='#fff' {st}/>"
                    f"<path d='M{x - 10},554 L{x},590 L{x + 14},554' fill='#fff' {st}/>"
                    f"<text x='{x}' y='528' font-size='40' font-weight='800' text-anchor='middle' fill='{INK}'>{nm}!</text></g>")
    return _svg(room + board + stick + teacher + kids + bubbles, style)


CARTOONS.update({"stylus": stylus, "chant": chant})
