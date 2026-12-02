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
