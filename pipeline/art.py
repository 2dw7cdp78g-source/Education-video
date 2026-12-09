"""Animated 2D illustrations (inline SVG + CSS), drawn for the stories on this channel.

Each function returns an <svg> in a 600x600 box. Loops use the scene clock (--t0), so the
motion continues smoothly when a scene is split into several rendered segments.
"""

NAVY, PANEL, LAND, LINE = "#0e141b", "#16202b", "#26384a", "#2b3947"
TEXT, MUTED, GOLD, RED, GREEN = "#f3efe6", "#8796a5", "#e8b04b", "#d1495b", "#3fa87a"


def A(name, dur, delay=0.0, timing="ease-in-out", it="infinite", extra=""):
    """CSS animation declaration tied to the scene clock."""
    return (f"animation:{name} {dur}s {timing} {it} both;animation-delay:calc(var(--t0)*-1s + {delay}s);"
            f"transform-box:view-box;{extra}")


def _svg(body, style):
    return f"<svg viewBox='0 0 600 600' width='100%' height='100%' xmlns='http://www.w3.org/2000/svg'><style>{style}</style>{body}</svg>"


def _person(x, y, s=1.0, color=LAND, cap=False):
    """Simple silhouette: head + rounded shoulders."""
    cap_svg = f"<rect x='{x-24*s}' y='{y-62*s}' width='{48*s}' height='{14*s}' rx='{4*s}' fill='{color}'/><rect x='{x-30*s}' y='{y-52*s}' width='{60*s}' height='{7*s}' rx='3' fill='{color}'/>" if cap else ""
    return (f"<circle cx='{x}' cy='{y-30*s}' r='{22*s}' fill='{color}'/>{cap_svg}"
            f"<path d='M{x-42*s},{y+60*s} Q{x-42*s},{y+2*s} {x},{y+2*s} Q{x+42*s},{y+2*s} {x+42*s},{y+60*s} Z' fill='{color}'/>")


# ---------------------------------------------------------------- surveillance eye
def eye():
    style = f"""
    @keyframes sweep {{ to {{ transform: rotate(360deg); }} }}
    @keyframes look {{ 0%,100% {{ transform: translateX(-34px); }} 45%,55% {{ transform: translateX(34px); }} }}
    @keyframes blink {{ 0%,90%,100% {{ transform: scaleY(1); }} 94% {{ transform: scaleY(.08); }} }}
    @keyframes ping {{ from {{ transform: scale(.4); opacity: .9; }} to {{ transform: scale(1.5); opacity: 0; }} }}
    @keyframes orbit {{ to {{ transform: rotate(-360deg); }} }}
    @keyframes floatup {{ 0% {{ transform: translateY(40px); opacity: 0; }} 20%,70% {{ opacity: 1; }} 100% {{ transform: translateY(-120px); opacity: 0; }} }}
    .sweep {{ {A('sweep', 4, timing='linear', extra='transform-origin:300px 300px;')} }}
    .look {{ {A('look', 5)} }}
    .lid {{ {A('blink', 4.5, extra='transform-origin:300px 300px;')} }}
    .ping {{ {A('ping', 2.4, timing='ease-out', extra='transform-origin:300px 300px;')} }}
    .ping2 {{ {A('ping', 2.4, 1.2, timing='ease-out', extra='transform-origin:300px 300px;')} }}
    .orb {{ {A('orbit', 9, timing='linear', extra='transform-origin:300px 300px;')} }}
    .f1 {{ {A('floatup', 3.6, 0)} }} .f2 {{ {A('floatup', 3.6, 1.2)} }} .f3 {{ {A('floatup', 3.6, 2.4)} }}
    """
    rings = "".join(f"<circle cx='300' cy='300' r='{r}' fill='none' stroke='{LINE}' stroke-width='2'/>" for r in (140, 200, 260))
    sweep = (f"<defs><linearGradient id='sw' x1='0' y1='0' x2='1' y2='0'><stop offset='0' stop-color='{GOLD}' stop-opacity='0'/>"
             f"<stop offset='1' stop-color='{GOLD}' stop-opacity='.35'/></linearGradient></defs>"
             f"<g class='sweep'><path d='M300,300 L560,300 A260,260 0 0,0 525,170 Z' fill='url(#sw)'/></g>")
    dots = "".join(f"<circle cx='{300 + r}' cy='300' r='6' fill='{c}'/>" for r, c in ((200, GOLD), (-260, RED)))
    tags = (f"<g class='f1'><rect x='60' y='430' width='110' height='44' rx='12' fill='{PANEL}' stroke='{LINE}'/><text x='115' y='459' font-size='22' fill='{GOLD}' text-anchor='middle' font-weight='700'>@you</text></g>"
            f"<g class='f2'><rect x='440' y='420' width='110' height='44' rx='12' fill='{PANEL}' stroke='{LINE}'/><text x='495' y='449' font-size='22' fill='{RED}' text-anchor='middle' font-weight='700'>REC ●</text></g>"
            f"<g class='f3'><rect x='250' y='470' width='100' height='44' rx='12' fill='{PANEL}' stroke='{LINE}'/><text x='300' y='499' font-size='22' fill='{TEXT}' text-anchor='middle' font-weight='700'>IP</text></g>")
    eyeball = (f"<g class='lid'><path d='M110,300 Q300,130 490,300 Q300,470 110,300 Z' fill='{NAVY}' stroke='{GOLD}' stroke-width='7'/>"
               f"<g class='look'><circle cx='300' cy='300' r='78' fill='{PANEL}' stroke='{GOLD}' stroke-width='5'/>"
               f"<circle cx='300' cy='300' r='36' fill='{GOLD}'/><circle cx='318' cy='282' r='11' fill='#fff'/></g></g>")
    body = (rings + f"<circle class='ping' cx='300' cy='300' r='200' fill='none' stroke='{GOLD}' stroke-width='3'/>"
            f"<circle class='ping2' cx='300' cy='300' r='200' fill='none' stroke='{RED}' stroke-width='3'/>"
            + sweep + f"<g class='orb'>{dots}</g>" + eyeball + tags)
    return _svg(body, style)


# ---------------------------------------------------------------- family home + soldier knocking + phone ringing
def family():
    style = f"""
    @keyframes flicker {{ 0%,100% {{ opacity: .95; }} 40% {{ opacity: .75; }} 60% {{ opacity: 1; }} 80% {{ opacity: .8; }} }}
    @keyframes knock {{ 0%,40%,100% {{ transform: rotate(0deg); }} 10%,30% {{ transform: rotate(-28deg); }} 20% {{ transform: rotate(4deg); }} }}
    @keyframes hit {{ 0%,8%,40%,100% {{ opacity: 0; }} 12%,30% {{ opacity: 1; }} }}
    @keyframes wave {{ from {{ transform: scale(.5); opacity: .9; }} to {{ transform: scale(1.6); opacity: 0; }} }}
    @keyframes buzz {{ 0%,30%,100% {{ transform: rotate(0); }} 5%,15%,25% {{ transform: rotate(-8deg); }} 10%,20% {{ transform: rotate(8deg); }} }}
    @keyframes twinkle {{ 0%,100% {{ opacity: .2; }} 50% {{ opacity: 1; }} }}
    @keyframes shiver {{ 0%,100% {{ transform: translateX(0); }} 50% {{ transform: translateX(3px); }} }}
    .win {{ {A('flicker', 2.6)} }}
    .arm {{ {A('knock', 2, extra='transform-origin:118px 372px;')} }}
    .hit {{ {A('hit', 2)} }}
    .w1 {{ {A('wave', 1.6, timing='ease-out', extra='transform-origin:300px 92px;')} }}
    .w2 {{ {A('wave', 1.6, .8, timing='ease-out', extra='transform-origin:300px 92px;')} }}
    .phone {{ {A('buzz', 1.6, extra='transform-origin:300px 92px;')} }}
    .st {{ {A('twinkle', 2.2)} }} .st2 {{ {A('twinkle', 2.2, 1.1)} }}
    .fam {{ {A('shiver', .9)} }}
    """
    stars = "".join(f"<circle class='{c}' cx='{x}' cy='{y}' r='3' fill='#fff'/>" for x, y, c in ((70, 70, 'st'), (520, 60, 'st2'), (560, 160, 'st'), (40, 190, 'st2'), (460, 130, 'st')))
    house = (f"<rect x='40' y='520' width='520' height='6' rx='3' fill='{LINE}'/>"
             f"<path d='M180,300 L370,180 L560,300 Z' fill='{LAND}'/>"
             f"<rect x='205' y='300' width='330' height='220' fill='#1c2733' stroke='{LINE}' stroke-width='3'/>"
             f"<rect class='win' x='240' y='335' width='120' height='95' rx='6' fill='{GOLD}'/>"
             f"<g class='fam'>{_person(278, 395, .55, '#2a2218')}{_person(325, 400, .45, '#2a2218')}</g>"
             f"<rect x='240' y='335' width='120' height='95' rx='6' fill='none' stroke='#5b4a2a' stroke-width='4'/>"
             f"<rect x='405' y='395' width='80' height='125' rx='6' fill='#2b1d1d' stroke='{LINE}' stroke-width='3'/>"
             f"<circle cx='470' cy='460' r='5' fill='{GOLD}'/>")
    soldier = (f"<g>{_person(80, 430, .95, '#4a2a30', cap=True)}"
               f"<g class='arm'><rect x='105' y='364' width='78' height='18' rx='9' fill='#4a2a30'/></g></g>"
               f"<g class='hit' stroke='{RED}' stroke-width='5' stroke-linecap='round'><path d='M205,350 l22,-14'/><path d='M210,372 l26,0'/><path d='M205,394 l22,14'/></g>")
    phone = (f"<circle class='w1' cx='300' cy='92' r='50' fill='none' stroke='{RED}' stroke-width='4'/>"
             f"<circle class='w2' cx='300' cy='92' r='50' fill='none' stroke='{RED}' stroke-width='4'/>"
             f"<g class='phone'><rect x='276' y='48' width='48' height='88' rx='10' fill='{PANEL}' stroke='{TEXT}' stroke-width='4'/>"
             f"<circle cx='300' cy='92' r='10' fill='{RED}'/></g>")
    return _svg(stars + house + soldier + phone, style)


# ---------------------------------------------------------------- fishing hook with money bait
def hook():
    style = f"""
    @keyframes swing {{ 0%,100% {{ transform: rotate(-7deg); }} 50% {{ transform: rotate(7deg); }} }}
    @keyframes spark {{ 0%,100% {{ transform: scale(.2); opacity: 0; }} 50% {{ transform: scale(1); opacity: 1; }} }}
    @keyframes bub {{ from {{ transform: translateY(0); opacity: .7; }} to {{ transform: translateY(-160px); opacity: 0; }} }}
    .sw {{ {A('swing', 3.2, extra='transform-origin:300px 0px;')} }}
    .s1 {{ {A('spark', 1.8, 0, extra='transform-origin:180px 330px;')} }}
    .s2 {{ {A('spark', 1.8, .6, extra='transform-origin:430px 300px;')} }}
    .s3 {{ {A('spark', 1.8, 1.2, extra='transform-origin:400px 450px;')} }}
    .b1 {{ {A('bub', 3, 0, timing='linear')} }} .b2 {{ {A('bub', 3, 1, timing='linear')} }} .b3 {{ {A('bub', 3, 2, timing='linear')} }}
    """
    bars = "".join(f"<rect x='{x}' y='360' width='12' height='220' rx='6' fill='{RED}' opacity='.28'/>" for x in range(110, 520, 52))
    star = lambda cls, x, y: f"<path class='{cls}' d='M{x},{y-18} L{x+5},{y-5} L{x+18},{y} L{x+5},{y+5} L{x},{y+18} L{x-5},{y+5} L{x-18},{y} L{x-5},{y-5} Z' fill='{GOLD}'/>"
    note = (f"<g transform='translate(300 360) rotate(-8)'><rect x='-140' y='-62' width='280' height='124' rx='12' fill='{GREEN}' stroke='#d8f0e3' stroke-width='4'/>"
            f"<circle cx='-80' cy='0' r='34' fill='none' stroke='#d8f0e3' stroke-width='4'/><text x='-80' y='12' font-size='36' font-weight='800' fill='#d8f0e3' text-anchor='middle'>K</text>"
            f"<text x='40' y='-6' font-size='26' font-weight='800' fill='#fff' text-anchor='middle'>SALARY</text>"
            f"<text x='40' y='30' font-size='34' font-weight='800' fill='{GOLD}' text-anchor='middle'>× 2</text></g>")
    line = (f"<g class='sw'><line x1='300' y1='0' x2='300' y2='236' stroke='#c6d0da' stroke-width='3'/>"
            f"<path d='M300,236 L300,290 Q300,330 268,330 Q240,330 240,300' fill='none' stroke='#c6d0da' stroke-width='9' stroke-linecap='round'/>"
            f"<path d='M240,300 l-12,14 M240,300 l14,10' stroke='#c6d0da' stroke-width='7' stroke-linecap='round'/>{note}</g>")
    bubbles = "".join(f"<circle class='{c}' cx='{x}' cy='560' r='{r}' fill='none' stroke='{MUTED}' stroke-width='2'/>" for x, r, c in ((150, 8, 'b1'), (470, 10, 'b2'), (380, 6, 'b3')))
    return _svg(bars + bubbles + line + star('s1', 180, 330) + star('s2', 430, 300) + star('s3', 400, 450), style)


# ---------------------------------------------------------------- ID card stamped REVOKED, chained
def documents():
    style = f"""
    @keyframes stamp {{ 0%,15% {{ transform: rotate(-14deg) scale(2.4); opacity: 0; }} 25% {{ transform: rotate(-14deg) scale(.95); opacity: 1; }}
        30%,90% {{ transform: rotate(-14deg) scale(1); opacity: 1; }} 100% {{ transform: rotate(-14deg) scale(1); opacity: 0; }} }}
    @keyframes jolt {{ 0%,23%,32%,100% {{ transform: translateY(0); }} 26% {{ transform: translateY(6px); }} }}
    @keyframes lock {{ 0%,100% {{ transform: rotate(-10deg); }} 50% {{ transform: rotate(10deg); }} }}
    .stamp {{ {A('stamp', 5, timing='ease-out', extra='transform-origin:330px 300px;')} }}
    .card {{ {A('jolt', 5)} }}
    .lock {{ {A('lock', 2.4, extra='transform-origin:300px 430px;')} }}
    """
    card = (f"<g class='card'><rect x='90' y='170' width='420' height='260' rx='22' fill='#e9e3d4'/>"
            f"<rect x='90' y='170' width='420' height='56' rx='22' fill='{LAND}'/><rect x='90' y='204' width='420' height='22' fill='{LAND}'/>"
            f"<text x='300' y='207' font-size='24' font-weight='800' fill='{TEXT}' text-anchor='middle' letter-spacing='2'>CERTIFICATE OF IDENTITY</text>"
            f"<rect x='120' y='250' width='120' height='150' rx='10' fill='#c9c1ae'/>{_person(180, 330, .8, '#8f8672')}"
            + "".join(f"<rect x='265' y='{y}' width='{w}' height='14' rx='7' fill='#bdb4a0'/>" for y, w in ((262, 210), (292, 170), (322, 200), (352, 140)))
            + f"<text x='265' y='408' font-size='30' font-weight='800' fill='{LAND}'>CI</text></g>")
    stamp = (f"<g class='stamp'><rect x='190' y='255' width='280' height='90' rx='10' fill='none' stroke='{RED}' stroke-width='9'/>"
             f"<text x='330' y='318' font-size='52' font-weight='900' fill='{RED}' text-anchor='middle' letter-spacing='4'>REVOKED</text></g>")
    chain = "".join(f"<ellipse cx='{x}' cy='{430 + (x - 300) * 0.0}' rx='30' ry='16' fill='none' stroke='#9aa5b1' stroke-width='9'/>" for x in range(40, 600, 48))
    lock = (f"<g class='lock'><path d='M272,440 V418 Q272,388 300,388 Q328,388 328,418 V440' fill='none' stroke='#9aa5b1' stroke-width='12'/>"
            f"<rect x='250' y='436' width='100' height='84' rx='14' fill='{GOLD}'/><circle cx='300' cy='470' r='10' fill='{NAVY}'/><rect x='296' y='472' width='8' height='24' fill='{NAVY}'/></g>")
    return _svg(card + stamp + chain + lock, style)


# ---------------------------------------------------------------- deportation truck to border gate
def truck():
    style = f"""
    @keyframes road {{ to {{ stroke-dashoffset: -120; }} }}
    @keyframes drive {{ 0% {{ transform: translateX(-330px); }} 55%,100% {{ transform: translateX(0); }} }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}
    @keyframes gate {{ 0%,50% {{ transform: rotate(-75deg); }} 65%,92% {{ transform: rotate(0deg); }} 100% {{ transform: rotate(-75deg); }} }}
    @keyframes blink {{ 0%,100% {{ opacity: .2; }} 50% {{ opacity: 1; }} }}
    .road {{ {A('road', 1, timing='linear')} }}
    .truck {{ {A('drive', 6, timing='cubic-bezier(.3,.6,.3,1)')} }}
    .wh1 {{ {A('spin', .6, timing='linear', extra='transform-origin:150px 470px;')} }}
    .wh2 {{ {A('spin', .6, timing='linear', extra='transform-origin:290px 470px;')} }}
    .bar {{ {A('gate', 6, extra='transform-origin:470px 400px;')} }}
    .light {{ {A('blink', .8)} }}
    """
    hills = f"<path d='M0,360 L90,270 L170,330 L260,240 L360,330 L440,260 L520,320 L600,280 L600,420 L0,420 Z' fill='#141d27'/>"
    road = (f"<rect x='0' y='420' width='600' height='110' fill='#1b242e'/>"
            f"<line class='road' x1='0' y1='478' x2='600' y2='478' stroke='{MUTED}' stroke-width='5' stroke-dasharray='40 20' opacity='.6'/>")
    gate = (f"<rect x='478' y='300' width='80' height='120' rx='8' fill='{LAND}' stroke='{LINE}' stroke-width='3'/>"
            f"<rect x='492' y='318' width='52' height='36' rx='4' fill='{GOLD}' opacity='.8'/>"
            f"<circle class='light' cx='518' cy='292' r='10' fill='{RED}'/>"
            f"<text x='518' y='394' font-size='18' font-weight='800' fill='{TEXT}' text-anchor='middle'>BORDER</text>"
            f"<g class='bar'><rect x='330' y='394' width='148' height='14' rx='7' fill='{RED}'/>"
            + "".join(f"<rect x='{x}' y='394' width='20' height='14' fill='#fff'/>" for x in (350, 390, 430)) + "</g>"
            f"<rect x='462' y='392' width='16' height='40' rx='4' fill='{MUTED}'/>")
    wheel = lambda cx, cls: (f"<g class='{cls}'><circle cx='{cx}' cy='470' r='26' fill='#0b0f14' stroke='{MUTED}' stroke-width='5'/>"
                             f"<path d='M{cx-18},470 H{cx+18} M{cx},452 V488' stroke='{MUTED}' stroke-width='4'/></g>")
    truck = (f"<g class='truck'><rect x='90' y='330' width='190' height='130' rx='10' fill='{LAND}' stroke='{LINE}' stroke-width='3'/>"
             + "".join(f"<rect x='{x}' y='352' width='8' height='60' rx='4' fill='{NAVY}'/>" for x in (120, 150, 180, 210, 240))
             + f"<path d='M280,370 H335 Q350,370 356,392 L364,430 V460 H280 Z' fill='#3a4f63' stroke='{LINE}' stroke-width='3'/>"
             f"<rect x='292' y='380' width='44' height='34' rx='5' fill='#9fc3e0' opacity='.7'/>"
             + wheel(150, 'wh1') + wheel(290, 'wh2') + "</g>")
    return _svg(hills + road + gate + truck, style)


# ---------------------------------------------------------------- propaganda megaphone + fake posts
def megaphone():
    style = f"""
    @keyframes wave {{ from {{ transform: scale(.6); opacity: .9; }} to {{ transform: scale(1.5); opacity: 0; }} }}
    @keyframes post {{ 0% {{ transform: translate(0, 120px); opacity: 0; }} 15%,75% {{ opacity: 1; }} 100% {{ transform: translate(60px, -260px); opacity: 0; }} }}
    @keyframes shout {{ 0%,100% {{ transform: rotate(0); }} 50% {{ transform: rotate(-4deg); }} }}
    .w1 {{ {A('wave', 1.4, 0, timing='ease-out', extra='transform-origin:250px 300px;')} }}
    .w2 {{ {A('wave', 1.4, .47, timing='ease-out', extra='transform-origin:250px 300px;')} }}
    .w3 {{ {A('wave', 1.4, .94, timing='ease-out', extra='transform-origin:250px 300px;')} }}
    .p1 {{ {A('post', 4.2, 0, timing='linear')} }} .p2 {{ {A('post', 4.2, 1.4, timing='linear')} }} .p3 {{ {A('post', 4.2, 2.8, timing='linear')} }}
    .meg {{ {A('shout', .7, extra='transform-origin:150px 330px;')} }}
    """
    waves = "".join(f"<path class='{c}' d='M300,190 Q380,300 300,410' fill='none' stroke='{GOLD}' stroke-width='8' stroke-linecap='round'/>" for c in ("w1", "w2", "w3"))
    meg = (f"<g class='meg'><path d='M110,260 L250,170 L250,430 L110,340 Z' fill='{GOLD}'/>"
           f"<rect x='60' y='255' width='60' height='90' rx='12' fill='#c48f2f'/>"
           f"<rect x='120' y='340' width='28' height='90' rx='10' fill='#c48f2f' transform='rotate(-12 134 340)'/></g>")

    def post(cls, x, y, badge, color):
        return (f"<g class='{cls}'><rect x='{x}' y='{y}' width='190' height='110' rx='16' fill='{PANEL}' stroke='{LINE}' stroke-width='3'/>"
                f"<circle cx='{x+30}' cy='{y+30}' r='14' fill='{LAND}'/><rect x='{x+54}' y='{y+22}' width='100' height='14' rx='7' fill='{LAND}'/>"
                f"<rect x='{x+20}' y='{y+58}' width='150' height='12' rx='6' fill='{LINE}'/><rect x='{x+20}' y='{y+80}' width='110' height='12' rx='6' fill='{LINE}'/>"
                f"<circle cx='{x+180}' cy='{y+6}' r='24' fill='{color}'/><text x='{x+180}' y='{y+16}' font-size='28' font-weight='900' fill='#fff' text-anchor='middle'>{badge}</text></g>")
    return _svg(waves + meg + post('p1', 370, 330, '!', RED) + post('p2', 340, 360, '♥', RED) + post('p3', 390, 380, '!', GOLD), style)


# ---------------------------------------------------------------- hiding at home
def hiding():
    style = f"""
    @keyframes hand {{ to {{ transform: rotate(360deg); }} }}
    @keyframes curtain {{ 0%,100% {{ transform: skewX(0deg); }} 50% {{ transform: skewX(3deg); }} }}
    @keyframes breathe {{ 0%,100% {{ transform: scaleY(1); }} 50% {{ transform: scaleY(1.03); }} }}
    @keyframes sweep {{ 0%,100% {{ transform: translateX(-60px); opacity: 0; }} 40%,60% {{ opacity: .5; }} 50% {{ transform: translateX(60px); }} }}
    @keyframes ping {{ 0%,70%,100% {{ transform: scale(1); }} 80% {{ transform: scale(1.25); }} }}
    .h1 {{ {A('hand', 2, timing='linear', extra='transform-origin:470px 150px;')} }}
    .h2 {{ {A('hand', 24, timing='linear', extra='transform-origin:470px 150px;')} }}
    .cur {{ {A('curtain', 3, extra='transform-origin:0px 80px;')} }}
    .me {{ {A('breathe', 2.4, extra='transform-origin:250px 520px;')} }}
    .torch {{ {A('sweep', 5)} }}
    .notif {{ {A('ping', 2.5, extra='transform-origin:150px 470px;')} }}
    """
    room = (f"<rect x='0' y='520' width='600' height='80' fill='#141d27'/>"
            f"<rect x='60' y='80' width='300' height='220' rx='8' fill='#0a1626' stroke='{LINE}' stroke-width='6'/>"
            f"<circle cx='290' cy='140' r='30' fill='#e9e3d4' opacity='.9'/><circle cx='304' cy='130' r='26' fill='#0a1626'/>"
            f"<g class='torch'><path d='M150,300 L210,80 L270,80 Z' fill='#fff8d6' opacity='.35'/></g>"
            f"<line x1='210' y1='80' x2='210' y2='300' stroke='{LINE}' stroke-width='5'/><line x1='60' y1='190' x2='360' y2='190' stroke='{LINE}' stroke-width='5'/>"
            f"<g class='cur'><path d='M60,70 H170 Q150,190 175,310 H60 Z' fill='#3a2a36'/></g>"
            f"<path d='M360,70 H250 Q270,190 245,310 H360 Z' fill='#3a2a36'/>")
    clock = (f"<circle cx='470' cy='150' r='62' fill='{PANEL}' stroke='{TEXT}' stroke-width='6'/>"
             f"<g class='h2'><rect x='466' y='108' width='8' height='46' rx='4' fill='{TEXT}'/></g>"
             f"<g class='h1'><rect x='468' y='98' width='4' height='56' rx='2' fill='{GOLD}'/></g><circle cx='470' cy='150' r='7' fill='{GOLD}'/>")
    person = (f"<g class='me'><circle cx='250' cy='400' r='34' fill='{LAND}'/>"
              f"<path d='M190,520 Q190,430 250,432 Q310,430 312,520 Z' fill='{LAND}'/>"
              f"<path d='M205,470 Q250,500 300,470' stroke='#34495e' stroke-width='16' fill='none' stroke-linecap='round'/></g>")
    bag = (f"<rect x='420' y='430' width='110' height='90' rx='10' fill='{GOLD}'/><path d='M445,430 Q475,395 505,430' fill='none' stroke='#c48f2f' stroke-width='8'/>"
           f"<g class='notif'><rect x='80' y='445' width='140' height='50' rx='25' fill='{PANEL}' stroke='{GOLD}' stroke-width='3'/>"
           f"<text x='150' y='478' font-size='22' font-weight='800' fill='{GOLD}' text-anchor='middle'>+ ฿ fee</text></g>")
    return _svg(room + clock + person + bag, style)


# ---------------------------------------------------------------- mutual-aid network
def network():
    import math
    style = f"""
    @keyframes flow {{ to {{ stroke-dashoffset: -60; }} }}
    @keyframes glow {{ 0%,100% {{ transform: scale(1); }} 50% {{ transform: scale(1.12); }} }}
    .ln {{ {A('flow', 1.2, timing='linear')} }}
    .nd {{ {A('glow', 2.4, extra='transform-box:fill-box;transform-origin:center;')} }}
    """
    pts = [(300, 300)] + [(300 + 200 * math.cos(a), 300 + 200 * math.sin(a)) for a in [i * math.pi / 3 for i in range(6)]]
    lines = "".join(f"<line class='ln' x1='{pts[0][0]}' y1='{pts[0][1]}' x2='{x:.0f}' y2='{y:.0f}' stroke='{GOLD}' stroke-width='4' stroke-dasharray='14 16'/>" for x, y in pts[1:])
    lines += "".join(f"<line x1='{pts[i][0]:.0f}' y1='{pts[i][1]:.0f}' x2='{pts[i % 6 + 1][0]:.0f}' y2='{pts[i % 6 + 1][1]:.0f}' stroke='{LINE}' stroke-width='3'/>" for i in range(1, 7))
    nodes = "".join(f"<g class='nd'><circle cx='{x:.0f}' cy='{y:.0f}' r='44' fill='{PANEL}' stroke='{GOLD if i == 0 else LINE}' stroke-width='4'/>{_person(x, y + 6, .5, GOLD if i == 0 else LAND)}</g>" for i, (x, y) in enumerate(pts))
    return _svg(lines + nodes, style)


ART = {"eye": eye, "family": family, "hook": hook, "documents": documents, "truck": truck,
       "megaphone": megaphone, "hiding": hiding, "network": network}


# ---------------------------------------------------------------- an arm reaching across the border
def reach():
    style = f"""
    @keyframes grab {{ 0%,100% {{ transform: translateX(-150px); }} 45%,60% {{ transform: translateX(0); }} }}
    @keyframes flee {{ 0%,35% {{ transform: translateX(0); }} 50%,62% {{ transform: translateX(26px); }} 100% {{ transform: translateX(0); }} }}
    @keyframes dash {{ to {{ stroke-dashoffset: -40; }} }}
    @keyframes glow {{ 0%,100% {{ opacity: .3; }} 50% {{ opacity: .9; }} }}
    .arm {{ {A('grab', 4)} }} .run {{ {A('flee', 4)} }} .bd {{ {A('dash', 1, timing='linear')} }} .gl {{ {A('glow', 2)} }}
    """
    sides = (f"<text x='150' y='110' font-size='30' font-weight='800' fill='{MUTED}' text-anchor='middle' letter-spacing='3'>MYANMAR</text>"
             f"<text x='450' y='110' font-size='30' font-weight='800' fill='{MUTED}' text-anchor='middle' letter-spacing='3'>THAILAND</text>"
             f"<line class='bd' x1='300' y1='140' x2='300' y2='560' stroke='{GOLD}' stroke-width='6' stroke-dasharray='22 18'/>")
    arm = (f"<g class='arm'><rect x='-120' y='300' width='420' height='46' rx='23' fill='#4a2a30'/>"
           f"<rect x='-140' y='290' width='70' height='66' rx='10' fill='#3a1f25'/>"
           f"<path d='M300,292 q40,-10 56,14 q-24,4 -30,18 q30,4 40,22 q-30,6 -66,0 Z' fill='#4a2a30'/>"
           f"<circle class='gl' cx='356' cy='324' r='40' fill='none' stroke='{RED}' stroke-width='4'/></g>")
    person = f"<g class='run'>{_person(440, 360, 1.1, LAND)}</g>"
    return _svg(sides + person + arm, style)


# ---------------------------------------------------------------- globe with arrows crossing a border
def globe():
    style = f"""
    @keyframes spin {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-120px); }} }}
    @keyframes arc {{ from {{ stroke-dashoffset: 520; }} 60%,100% {{ stroke-dashoffset: 0; }} }}
    @keyframes hit {{ 0%,55% {{ transform: scale(0); }} 65% {{ transform: scale(1.3); }} 75%,100% {{ transform: scale(1); }} }}
    .mer {{ {A('spin', 4, timing='linear')} }}
    .a1 {{ {A('arc', 3.2, 0, timing='ease-out')} }} .a2 {{ {A('arc', 3.2, 1.6, timing='ease-out')} }}
    .t1 {{ {A('hit', 3.2, 0, extra='transform-origin:455px 210px;')} }} .t2 {{ {A('hit', 3.2, 1.6, extra='transform-origin:470px 400px;')} }}
    """
    mer = "".join(f"<ellipse cx='{x}' cy='300' rx='60' ry='200' fill='none' stroke='{LINE}' stroke-width='3'/>" for x in range(120, 600, 120))
    lat = "".join(f"<line x1='100' y1='{y}' x2='500' y2='{y}' stroke='{LINE}' stroke-width='3'/>" for y in (200, 300, 400))
    globe = (f"<defs><clipPath id='gc'><circle cx='300' cy='300' r='200'/></clipPath></defs>"
             f"<circle cx='300' cy='300' r='200' fill='{PANEL}' stroke='{GOLD}' stroke-width='5'/>"
             f"<g clip-path='url(#gc)'>{lat}<g class='mer'>{mer}</g>"
             f"<path d='M190,240 q30,-40 70,-10 q20,40 -10,80 q-50,20 -60,-70 Z' fill='{LAND}'/></g>")
    arcs = (f"<path class='a1' d='M230,280 Q330,80 455,210' fill='none' stroke='{RED}' stroke-width='6' stroke-dasharray='520' stroke-linecap='round'/>"
            f"<path class='a2' d='M240,300 Q380,470 470,400' fill='none' stroke='{RED}' stroke-width='6' stroke-dasharray='520' stroke-linecap='round'/>"
            f"<g class='t1'><circle cx='455' cy='210' r='20' fill='{RED}'/>{_person(455, 220, .3, '#fff')}</g>"
            f"<g class='t2'><circle cx='470' cy='400' r='20' fill='{RED}'/>{_person(470, 410, .3, '#fff')}</g>")
    return _svg(globe + arcs, style)


# ---------------------------------------------------------------- testimony waveform + microphone
def waveform():
    import random as _r
    rnd = _r.Random(7)
    style = f"""
    @keyframes bar {{ 0%,100% {{ transform: scaleY(.25); }} 50% {{ transform: scaleY(1); }} }}
    @keyframes ring {{ from {{ transform: scale(.8); opacity: .8; }} to {{ transform: scale(1.5); opacity: 0; }} }}
    .rg {{ {A('ring', 2, timing='ease-out', extra='transform-origin:300px 170px;')} }}
    """
    bars = ""
    for i in range(17):
        x = 60 + i * 30
        h = 60 + 220 * abs(math.sin(i * .55)) * rnd.uniform(.5, 1)
        d = rnd.uniform(0, 1.2)
        dur = rnd.uniform(.7, 1.3)
        bars += (f"<rect x='{x}' y='{440 - h / 2:.0f}' width='16' height='{h:.0f}' rx='8' fill='{GOLD if i % 4 else RED}' "
                 f"style='animation:bar {dur:.2f}s ease-in-out infinite both;animation-delay:calc(var(--t0)*-1s + {d:.2f}s);"
                 f"transform-box:fill-box;transform-origin:center'/>")
    mic = (f"<circle class='rg' cx='300' cy='170' r='80' fill='none' stroke='{GOLD}' stroke-width='4'/>"
           f"<rect x='262' y='90' width='76' height='130' rx='38' fill='{PANEL}' stroke='{TEXT}' stroke-width='6'/>"
           + "".join(f"<line x1='276' y1='{y}' x2='324' y2='{y}' stroke='{LINE}' stroke-width='4'/>" for y in (120, 140, 160, 180))
           + f"<path d='M240,180 q0,70 60,70 q60,0 60,-70' fill='none' stroke='{TEXT}' stroke-width='6'/><line x1='300' y1='250' x2='300' y2='285' stroke='{TEXT}' stroke-width='6'/>")
    return _svg(mic + bars, style)


# ---------------------------------------------------------------- phone flashing a warning
def alert():
    style = f"""
    @keyframes buzz {{ 0%,40%,100% {{ transform: rotate(0); }} 5%,15%,25%,35% {{ transform: rotate(-6deg); }} 10%,20%,30% {{ transform: rotate(6deg); }} }}
    @keyframes flash {{ 0%,100% {{ opacity: .35; }} 50% {{ opacity: 1; }} }}
    @keyframes wave {{ from {{ transform: scale(.7); opacity: .8; }} to {{ transform: scale(1.6); opacity: 0; }} }}
    .ph {{ {A('buzz', 1.8, extra='transform-origin:300px 300px;')} }} .fl {{ {A('flash', .9)} }}
    .w1 {{ {A('wave', 1.8, 0, timing='ease-out', extra='transform-origin:300px 300px;')} }} .w2 {{ {A('wave', 1.8, .9, timing='ease-out', extra='transform-origin:300px 300px;')} }}
    """
    body = (f"<circle class='w1' cx='300' cy='300' r='170' fill='none' stroke='{RED}' stroke-width='6'/>"
            f"<circle class='w2' cx='300' cy='300' r='170' fill='none' stroke='{RED}' stroke-width='6'/>"
            f"<g class='ph'><rect x='210' y='130' width='180' height='340' rx='30' fill='{PANEL}' stroke='{TEXT}' stroke-width='8'/>"
            f"<path class='fl' d='M300,200 L380,350 L220,350 Z' fill='{RED}'/><rect x='292' y='240' width='16' height='60' rx='8' fill='#fff'/>"
            f"<circle cx='300' cy='322' r='10' fill='#fff'/><rect x='260' y='400' width='80' height='16' rx='8' fill='{LINE}'/></g>")
    return _svg(body, style)


# ---------------------------------------------------------------- three-finger salute
def salute():
    style = f"""
    @keyframes rise {{ 0%,100% {{ transform: translateY(14px); }} 50% {{ transform: translateY(-14px); }} }}
    @keyframes rays {{ to {{ transform: rotate(360deg); }} }}
    .hand {{ {A('rise', 3)} }} .rays {{ {A('rays', 18, timing='linear', extra='transform-origin:300px 300px;')} }}
    """
    rays = "<g class='rays'>" + "".join(
        f"<path d='M300,300 L{300 + 320 * math.cos(a):.0f},{300 + 320 * math.sin(a):.0f} L{300 + 320 * math.cos(a + .14):.0f},{300 + 320 * math.sin(a + .14):.0f} Z' fill='{GOLD}' opacity='.12'/>"
        for a in [i * math.pi / 8 for i in range(16)]) + "</g>"
    hand = (f"<g class='hand'><rect x='225' y='290' width='150' height='170' rx='40' fill='{GOLD}'/>"
            + "".join(f"<rect x='{x}' y='{y}' width='40' height='{h}' rx='20' fill='{GOLD}'/>" for x, y, h in ((228, 140, 190), (280, 115, 215), (332, 140, 190)))
            + f"<rect x='370' y='300' width='40' height='70' rx='20' fill='#c48f2f'/>"
            f"<path d='M215,330 q-20,40 30,70' fill='none' stroke='#c48f2f' stroke-width='34' stroke-linecap='round'/>"
            f"<rect x='250' y='460' width='100' height='120' fill='{GOLD}'/></g>")
    return _svg(rays + hand, style)


# ---------------------------------------------------------------- four tools (icons in tiles)
def tools():
    style = f"""
    @keyframes hl {{ 0%,20%,100% {{ stroke: {LINE}; transform: scale(1); }} 6%,14% {{ stroke: {GOLD}; transform: scale(1.08); }} }}
    """
    icons = [
        f"<rect x='-26' y='-46' width='52' height='92' rx='10' fill='none' stroke='{TEXT}' stroke-width='6'/><path d='M0,-20 L20,16 L-20,16 Z' fill='{RED}'/>",
        f"<path d='M-50,0 L0,-40 L50,0 Z' fill='{TEXT}'/><rect x='-38' y='0' width='76' height='46' fill='{TEXT}'/><rect x='-10' y='16' width='20' height='30' fill='{PANEL}'/>",
        f"<rect x='-48' y='-32' width='96' height='64' rx='8' fill='#e9e3d4'/><rect x='-38' y='-20' width='26' height='34' rx='4' fill='#bdb4a0'/><rect x='-4' y='-16' width='40' height='8' rx='4' fill='#bdb4a0'/><rect x='-4' y='0' width='30' height='8' rx='4' fill='#bdb4a0'/>",
        f"<path d='M-50,0 Q0,-44 50,0 Q0,44 -50,0 Z' fill='none' stroke='{TEXT}' stroke-width='6'/><circle r='16' fill='{GOLD}'/>",
    ]
    tiles = ""
    for i, (x, y) in enumerate(((165, 165), (435, 165), (165, 435), (435, 435))):
        tiles += (f"<g style='animation:hl 4s ease-in-out infinite both;animation-delay:calc(var(--t0)*-1s + {i}s);transform-box:fill-box;transform-origin:center'"
                  f" stroke='{LINE}'><rect x='{x - 115}' y='{y - 115}' width='230' height='230' rx='34' fill='{PANEL}' stroke-width='6'/></g>"
                  f"<g transform='translate({x} {y}) scale(1.3)'>{icons[i]}</g>")
    return _svg(tiles, style)


# ---------------------------------------------------------------- protective shield
def shield():
    style = f"""
    @keyframes pulse {{ from {{ transform: scale(.85); opacity: .7; }} to {{ transform: scale(1.35); opacity: 0; }} }}
    @keyframes draw {{ from {{ stroke-dashoffset: 200; }} 40%,100% {{ stroke-dashoffset: 0; }} }}
    .p1 {{ {A('pulse', 2.4, 0, timing='ease-out', extra='transform-origin:300px 300px;')} }} .p2 {{ {A('pulse', 2.4, 1.2, timing='ease-out', extra='transform-origin:300px 300px;')} }}
    .ck {{ {A('draw', 3, timing='ease-out')} }}
    """
    sh = "M300,100 L470,160 Q470,400 300,500 Q130,400 130,160 Z"
    body = (f"<path class='p1' d='{sh}' fill='none' stroke='{GOLD}' stroke-width='5'/><path class='p2' d='{sh}' fill='none' stroke='{GOLD}' stroke-width='5'/>"
            f"<path d='{sh}' fill='{PANEL}' stroke='{GOLD}' stroke-width='10'/>"
            f"{_person(300, 300, 1.1, LAND)}"
            f"<path class='ck' d='M360,380 l30,30 l60,-70' fill='none' stroke='{GREEN}' stroke-width='18' stroke-linecap='round' stroke-linejoin='round' stroke-dasharray='200'/>")
    return _svg(body, style)


# ---------------------------------------------------------------- subscribe bell
def bell():
    style = f"""
    @keyframes ring {{ 0%,50%,100% {{ transform: rotate(0); }} 5%,15%,25% {{ transform: rotate(-16deg); }} 10%,20%,30% {{ transform: rotate(16deg); }} }}
    @keyframes wave {{ from {{ transform: scale(.7); opacity: .8; }} to {{ transform: scale(1.5); opacity: 0; }} }}
    .bl {{ {A('ring', 2, extra='transform-origin:300px 130px;')} }} .w {{ {A('wave', 2, timing='ease-out', extra='transform-origin:300px 300px;')} }}
    """
    body = (f"<circle class='w' cx='300' cy='300' r='190' fill='none' stroke='{GOLD}' stroke-width='6'/>"
            f"<g class='bl'><path d='M300,130 q-110,0 -110,140 v80 l-40,50 h300 l-40,-50 v-80 q0,-140 -110,-140 Z' fill='{GOLD}'/>"
            f"<circle cx='300' cy='120' r='18' fill='{GOLD}'/><circle cx='300' cy='430' r='34' fill='#c48f2f'/></g>"
            f"<circle cx='400' cy='170' r='34' fill='{RED}'/><text x='400' y='183' font-size='38' font-weight='900' fill='#fff' text-anchor='middle'>1</text>")
    return _svg(body, style)


import math  # noqa: E402  (used by the illustrations above)

ART.update({"reach": reach, "globe": globe, "waveform": waveform, "alert": alert, "salute": salute,
            "tools": tools, "shield": shield, "bell": bell})


# ---------------------------------------------------------------- ballot box with "FRAUD?" claim
def ballot():
    style = f"""
    @keyframes drop {{ 0%,10% {{ transform: translateY(-200px); opacity: 0; }} 25% {{ opacity: 1; }} 45%,100% {{ transform: translateY(0); opacity: 1; }} }}
    @keyframes stamp {{ 0%,50% {{ transform: rotate(-12deg) scale(2.2); opacity: 0; }} 60% {{ transform: rotate(-12deg) scale(.95); opacity: 1; }} 65%,95% {{ transform: rotate(-12deg) scale(1); opacity: 1; }} 100% {{ opacity: 0; }} }}
    .v {{ {A('drop', 4.5, timing='ease-in')} }}
    .st {{ {A('stamp', 4.5, timing='ease-out', extra='transform-origin:300px 380px;')} }}
    """
    paper = (f"<g class='v'><rect x='250' y='150' width='100' height='130' rx='8' fill='#e9e3d4'/>"
             f"<rect x='266' y='172' width='24' height='24' rx='4' fill='none' stroke='{LAND}' stroke-width='4'/><path d='M270,184 l6,8 l12,-16' stroke='{GREEN}' stroke-width='5' fill='none'/>"
             f"<rect x='298' y='178' width='40' height='10' rx='5' fill='#bdb4a0'/><rect x='266' y='214' width='24' height='24' rx='4' fill='none' stroke='{LAND}' stroke-width='4'/>"
             f"<rect x='298' y='220' width='34' height='10' rx='5' fill='#bdb4a0'/></g>")
    box = (f"<rect x='150' y='290' width='300' height='240' rx='16' fill='{LAND}' stroke='{LINE}' stroke-width='4'/>"
           f"<rect x='130' y='270' width='340' height='40' rx='10' fill='#3a4f63'/><rect x='240' y='282' width='120' height='14' rx='7' fill='{NAVY}'/>"
           f"<text x='300' y='440' font-size='44' font-weight='900' fill='{TEXT}' text-anchor='middle' letter-spacing='6'>VOTE</text>")
    stamp = (f"<g class='st'><rect x='170' y='340' width='260' height='84' rx='10' fill='rgba(14,20,27,.6)' stroke='{RED}' stroke-width='8'/>"
             f"<text x='300' y='398' font-size='50' font-weight='900' fill='{RED}' text-anchor='middle' letter-spacing='4'>FRAUD?</text></g>")
    return _svg(paper + box + stamp, style)


# ---------------------------------------------------------------- banging pots and pans
def pots():
    style = f"""
    @keyframes hitL {{ 0%,100% {{ transform: rotate(0deg); }} 50% {{ transform: rotate(-38deg); }} }}
    @keyframes hitR {{ 0%,100% {{ transform: rotate(0deg); }} 50% {{ transform: rotate(38deg); }} }}
    @keyframes clang {{ 0%,40%,100% {{ opacity: 0; transform: scale(.6); }} 50% {{ opacity: 1; transform: scale(1.1); }} }}
    @keyframes note {{ from {{ transform: translate(0,0); opacity: 1; }} to {{ transform: translate(var(--x), -180px); opacity: 0; }} }}
    .sL {{ {A('hitL', .5, extra='transform-origin:190px 330px;')} }} .sR {{ {A('hitR', .5, .25, extra='transform-origin:410px 330px;')} }}
    .cl {{ {A('clang', .5, extra='transform-box:fill-box;transform-origin:center;')} }} .cl2 {{ {A('clang', .5, .25, extra='transform-box:fill-box;transform-origin:center;')} }}
    .n1 {{ {A('note', 2, 0, timing='linear')} --x:-80px; }} .n2 {{ {A('note', 2, .7, timing='linear')} --x:60px; }} .n3 {{ {A('note', 2, 1.4, timing='linear')} --x:-20px; }}
    """
    pot = lambda x: (f"<path d='M{x-90},360 h180 v60 q0,60 -60,60 h-60 q-60,0 -60,-60 Z' fill='#9aa5b1'/>"
                     f"<rect x='{x-100}' y='350' width='200' height='18' rx='9' fill='#c6d0da'/><rect x='{x+95}' y='372' width='60' height='14' rx='7' fill='#6d7884'/>")
    spoon = lambda cls, x: f"<g class='{cls}'><rect x='{x-6}' y='190' width='12' height='150' rx='6' fill='{GOLD}'/><ellipse cx='{x}' cy='190' rx='22' ry='30' fill='{GOLD}'/></g>"
    burst = lambda cls, x: f"<g class='{cls}'>" + "".join(f"<line x1='{x}' y1='330' x2='{x + dx}' y2='{330 + dy}' stroke='{GOLD}' stroke-width='6' stroke-linecap='round'/>" for dx, dy in ((-40, -30), (0, -50), (40, -30))) + "</g>"
    notes = "".join(f"<text class='{c}' x='{x}' y='300' font-size='54' fill='{TEXT}'>♪</text>" for x, c in ((150, 'n1'), (300, 'n2'), (430, 'n3')))
    return _svg(pot(190) + pot(410) + burst('cl', 190) + burst('cl2', 410) + spoon('sL', 190) + spoon('sR', 410) + notes, style)


# ---------------------------------------------------------------- earthquake: seismograph + shaking buildings
def quake():
    style = f"""
    @keyframes scroll {{ to {{ transform: translateX(-300px); }} }}
    @keyframes shake {{ 0%,100% {{ transform: translate(0,0) rotate(0); }} 20% {{ transform: translate(-6px,2px) rotate(-1.5deg); }} 40% {{ transform: translate(6px,-2px) rotate(1.5deg); }}
        60% {{ transform: translate(-4px,1px) rotate(-1deg); }} 80% {{ transform: translate(4px,0) rotate(1deg); }} }}
    @keyframes fall {{ 0%,60% {{ transform: translateY(0); opacity: 1; }} 100% {{ transform: translateY(120px); opacity: 0; }} }}
    .wave {{ {A('scroll', 1.6, timing='linear')} }}
    .b1 {{ {A('shake', .35, extra='transform-origin:180px 520px;')} }} .b2 {{ {A('shake', .3, .1, extra='transform-origin:330px 520px;')} }} .b3 {{ {A('shake', .4, .2, extra='transform-origin:460px 520px;')} }}
    .d1 {{ {A('fall', 1.4, 0, timing='ease-in')} }} .d2 {{ {A('fall', 1.4, .5, timing='ease-in')} }}
    """
    import random as _r
    rnd = _r.Random(3)
    pts, x = [], 0
    while x <= 900:
        amp = 70 if 300 < x % 600 < 420 else 12
        pts.append(f"{x},{150 + rnd.uniform(-amp, amp):.0f}")
        x += 12
    seis = (f"<rect x='40' y='60' width='520' height='180' rx='16' fill='{PANEL}' stroke='{LINE}' stroke-width='3'/>"
            f"<defs><clipPath id='sc'><rect x='50' y='70' width='500' height='160'/></clipPath></defs>"
            f"<g clip-path='url(#sc)'><g class='wave'><polyline points='{' '.join(pts)}' fill='none' stroke='{RED}' stroke-width='4' transform='translate(50,0)'/></g></g>"
            f"<text x='520' y='100' font-size='30' font-weight='900' fill='{GOLD}' text-anchor='end'>7.7</text>")
    bld = lambda cls, x, w, h: (f"<g class='{cls}'><rect x='{x}' y='{520-h}' width='{w}' height='{h}' fill='{LAND}' stroke='{LINE}' stroke-width='3'/>"
                                + "".join(f"<rect x='{x+14+c*28}' y='{520-h+16+r*36}' width='16' height='20' fill='{GOLD}' opacity='.6'/>" for r in range(int(h // 36) - 1) for c in range(int((w - 14) // 28))) + "</g>")
    ground = f"<rect x='0' y='520' width='600' height='14' fill='{LINE}'/><path d='M260,520 l20,14 l-12,14 l18,14' stroke='{RED}' stroke-width='5' fill='none'/>"
    debris = f"<rect class='d1' x='300' y='300' width='18' height='14' fill='{MUTED}'/><rect class='d2' x='200' y='330' width='14' height='12' fill='{MUTED}'/>"
    return _svg(seis + bld('b1', 110, 140, 230) + bld('b2', 270, 120, 190) + bld('b3', 400, 120, 260) + ground + debris, style)


# ---------------------------------------------------------------- calendar flipping through the years
def calendar():
    years = ["1948", "1962", "1988", "2011", "2015", "2021"]
    n, cyc = len(years), 7.2
    style = f"""
    @keyframes yr {{ 0% {{ opacity: 0; transform: translateY(40px); }} 4%,{100/n - 3:.1f}% {{ opacity: 1; transform: translateY(0); }} {100/n:.1f}%,100% {{ opacity: 0; transform: translateY(-40px); }} }}
    @keyframes flip {{ 0%,80% {{ transform: rotateX(0deg); }} 100% {{ transform: rotateX(-90deg); }} }}
    @keyframes bar {{ from {{ transform: scaleX(0); }} to {{ transform: scaleX(1); }} }}
    .pg {{ {A('flip', cyc / n, timing='ease-in', extra='transform-origin:300px 200px;')} }}
    .prog {{ {A('bar', cyc, timing='linear', extra='transform-origin:150px 500px;')} }}
    """
    labels = "".join(f"<text x='300' y='365' font-size='120' font-weight='900' fill='{RED if y == '2021' else TEXT}' text-anchor='middle' "
                     f"style='animation:yr {cyc}s linear infinite both;animation-delay:calc(var(--t0)*-1s + {i * cyc / n:.2f}s)'>{y}</text>" for i, y in enumerate(years))
    cal = (f"<rect x='130' y='150' width='340' height='300' rx='24' fill='{PANEL}' stroke='{LINE}' stroke-width='4'/>"
           f"<rect x='130' y='150' width='340' height='70' rx='24' fill='{RED}'/><rect x='130' y='190' width='340' height='30' fill='{RED}'/>"
           f"<rect x='200' y='120' width='18' height='60' rx='9' fill='{TEXT}'/><rect x='382' y='120' width='18' height='60' rx='9' fill='{TEXT}'/>"
           f"<g class='pg'><rect x='150' y='230' width='300' height='14' rx='7' fill='{LINE}' opacity='.5'/></g>")
    prog = (f"<rect x='150' y='494' width='300' height='12' rx='6' fill='{LINE}'/>"
            f"<rect class='prog' x='150' y='494' width='300' height='12' rx='6' fill='{GOLD}'/>")
    return _svg(cal + labels + prog, style)


ART.update({"ballot": ballot, "pots": pots, "quake": quake, "calendar": calendar})


# ---------------------------------------------------------------- slot machine with a near miss
def slot():
    style = f"""
    @keyframes spin {{ from {{ transform: translateY(0); }} to {{ transform: translateY(-600px); }} }}
    @keyframes stop1 {{ 0% {{ transform: translateY(-1200px); }} 30%,100% {{ transform: translateY(0); }} }}
    @keyframes stop3 {{ 0% {{ transform: translateY(-1200px); }} 62% {{ transform: translateY(-15px); }} 72%,100% {{ transform: translateY(-100px); }} }}
    @keyframes flash {{ 0%,70% {{ opacity: 0; }} 75%,95% {{ opacity: 1; }} 100% {{ opacity: 0; }} }}
    @keyframes lever {{ 0%,4% {{ transform: rotate(0); }} 10% {{ transform: rotate(40deg); }} 18%,100% {{ transform: rotate(0); }} }}
    .r1 {{ {A('stop1', 4.5, 0, timing='cubic-bezier(.2,.8,.3,1)')} }}
    .r2 {{ {A('stop1', 4.5, .2, timing='cubic-bezier(.2,.8,.3,1)')} }}
    .r3 {{ {A('stop3', 4.5, 0, timing='cubic-bezier(.2,.8,.3,1)')} }}
    .fl {{ {A('flash', 4.5)} }}
    .lv {{ {A('lever', 4.5, extra='transform-origin:520px 330px;')} }}
    """
    syms = ["7", "♦", "★", "7", "♣", "♥"]

    def reel(x, cls):
        cells = "".join(f"<text x='{x + 60}' y='{230 + i * 100}' font-size='78' font-weight='900' text-anchor='middle' fill='{RED if s == '7' else TEXT}'>{s}</text>"
                        for i, s in enumerate(syms * 3))
        return f"<g clip-path='url(#win)'><g class='{cls}'>{cells}</g></g>"
    body = (f"<defs><clipPath id='win'><rect x='70' y='160' width='400' height='120' rx='10'/></clipPath></defs>"
            f"<rect x='40' y='70' width='460' height='420' rx='40' fill='{PANEL}' stroke='{GOLD}' stroke-width='8'/>"
            f"<text x='270' y='130' font-size='40' font-weight='900' fill='{GOLD}' text-anchor='middle' letter-spacing='6'>JACKPOT</text>"
            f"<rect x='70' y='160' width='400' height='120' rx='10' fill='{NAVY}'/>"
            + reel(70, 'r1') + reel(210, 'r2') + reel(350, 'r3') +
            f"<line x1='200' y1='160' x2='200' y2='280' stroke='{LINE}' stroke-width='4'/><line x1='340' y1='160' x2='340' y2='280' stroke='{LINE}' stroke-width='4'/>"
            f"<text class='fl' x='270' y='360' font-size='44' font-weight='900' fill='{RED}' text-anchor='middle'>SO CLOSE!</text>"
            f"<rect x='150' y='400' width='240' height='56' rx='28' fill='{GOLD}'/><text x='270' y='438' font-size='28' font-weight='900' fill='#fff' text-anchor='middle'>SPIN</text>"
            f"<g class='lv'><rect x='512' y='200' width='14' height='130' rx='7' fill='{MUTED}'/><circle cx='519' cy='192' r='24' fill='{RED}'/></g>")
    return _svg(body, style)


# ---------------------------------------------------------------- pyramid scheme: money flows up, base crumbles
def pyramid():
    style = f"""
    @keyframes up {{ 0% {{ transform: translateY(0); opacity: 0; }} 15% {{ opacity: 1; }} 85% {{ opacity: 1; }} 100% {{ transform: translateY(-300px); opacity: 0; }} }}
    @keyframes crack {{ 0%,60% {{ transform: translateY(0) rotate(0); opacity: 1; }} 100% {{ transform: translateY(80px) rotate(8deg); opacity: 0; }} }}
    .c1 {{ {A('up', 2.4, 0, timing='linear')} }} .c2 {{ {A('up', 2.4, .8, timing='linear')} }} .c3 {{ {A('up', 2.4, 1.6, timing='linear')} }}
    .b1 {{ {A('crack', 5, 0, timing='ease-in')} }} .b2 {{ {A('crack', 5, .4, timing='ease-in')} }}
    """
    rows = [(1, 120, GOLD), (2, 220, LAND), (4, 320, LAND), (8, 420, LAND)]
    blocks = ""
    for n, y, col in rows:
        w = 560 / 8 * 0.9
        x0 = 300 - n * (560 / 8) / 2
        for i in range(n):
            cls = "b1" if (y == 420 and i % 3 == 0) else "b2" if (y == 420 and i % 3 == 1) else ""
            blocks += f"<g class='{cls}'><rect x='{x0 + i * 560 / 8 + 3:.0f}' y='{y}' width='{w:.0f}' height='80' rx='10' fill='{col}' stroke='{LINE}' stroke-width='3'/>{_person(x0 + i * 560 / 8 + 3 + w / 2, y + 52, .42, TEXT if col == GOLD else '#8a96a3')}</g>"
    coins = "".join(f"<g class='{c}'><circle cx='{x}' cy='500' r='16' fill='{GOLD}' stroke='#b47f1e' stroke-width='4'/><text x='{x}' y='508' font-size='20' font-weight='900' fill='#7a5512' text-anchor='middle'>$</text></g>"
                    for x, c in ((170, 'c1'), (300, 'c2'), (430, 'c3')))
    return _svg(coins + blocks, style)


ART.update({"slot": slot, "pyramid": pyramid})


# ---------------------------------------------------------------- forest classroom with a drone passing overhead
def school():
    style = f"""
    @keyframes fly {{ from {{ transform: translateX(-160px); }} to {{ transform: translateX(760px); }} }}
    @keyframes prop {{ 0%,100% {{ transform: scaleX(1); }} 50% {{ transform: scaleX(.2); }} }}
    @keyframes sway {{ 0%,100% {{ transform: rotate(-2deg); }} 50% {{ transform: rotate(2deg); }} }}
    @keyframes chalk {{ from {{ stroke-dashoffset: 300; }} 60%,100% {{ stroke-dashoffset: 0; }} }}
    @keyframes look {{ 0%,40%,100% {{ transform: translateY(0); }} 55%,85% {{ transform: translateY(-6px); }} }}
    .dr {{ {A('fly', 5, timing='linear')} }}
    .pr {{ {A('prop', .15, timing='linear', extra='transform-box:fill-box;transform-origin:center;')} }}
    .tr {{ {A('sway', 4, extra='transform-origin:110px 520px;')} }} .tr2 {{ {A('sway', 4.6, .8, extra='transform-origin:500px 520px;')} }}
    .ck {{ {A('chalk', 3, timing='ease-out')} }}
    .kid {{ {A('look', 5)} }}
    """
    tree = lambda cls, x, s: (f"<g class='{cls}'><rect x='{x - 10}' y='{520 - 150 * s}' width='20' height='{150 * s}' fill='#5a3a2a'/>"
                              f"<circle cx='{x}' cy='{520 - 190 * s}' r='{80 * s}' fill='#2f7d4f'/><circle cx='{x - 50 * s}' cy='{520 - 150 * s}' r='{55 * s}' fill='#3a9460'/>"
                              f"<circle cx='{x + 55 * s}' cy='{520 - 150 * s}' r='{55 * s}' fill='#2a6e45'/></g>")
    board = (f"<rect x='200' y='250' width='220' height='150' rx='8' fill='#24433a' stroke='#8a5a3a' stroke-width='10'/>"
             f"<path class='ck' d='M225,300 h60 M225,330 h110 M225,360 h80' stroke='#fff' stroke-width='6' stroke-linecap='round' stroke-dasharray='300'/>"
             f"<text x='380' y='305' font-size='34' font-weight='900' fill='{GOLD}' text-anchor='middle'>ABC</text>"
             f"<rect x='300' y='400' width='12' height='120' fill='#8a5a3a'/>")
    kids = "".join(f"<g class='kid' style='animation-delay:calc(var(--t0)*-1s + {i * .25}s)'>{_person(x, 505, .45, c)}</g>"
                   for i, (x, c) in enumerate(((210, '#ffcf9a'), (270, '#ffd9b0'), (330, '#ffcf9a'), (390, '#ffd9b0'))))
    drone = (f"<g class='dr'><rect x='0' y='96' width='90' height='22' rx='10' fill='{TEXT}'/><rect x='38' y='118' width='14' height='14' fill='{RED}'/>"
             f"<line x1='10' y1='96' x2='10' y2='84' stroke='{TEXT}' stroke-width='5'/><line x1='80' y1='96' x2='80' y2='84' stroke='{TEXT}' stroke-width='5'/>"
             f"<rect class='pr' x='-10' y='78' width='40' height='6' rx='3' fill='{TEXT}'/><rect class='pr' x='60' y='78' width='40' height='6' rx='3' fill='{TEXT}'/>"
             f"<path d='M45,132 L5,250 L85,250 Z' fill='{RED}' opacity='.18'/></g>")
    ground = f"<rect x='0' y='520' width='600' height='80' fill='#7a4a2a'/>"
    return _svg(ground + tree('tr', 100, 1.1) + tree('tr2', 520, 1.0) + board + kids + drone, style)


# ---------------------------------------------------------------- field clinic (inspired by the report's illustration)
def clinic():
    style = f"""
    @keyframes beat {{ 0%,100% {{ transform: scale(1); }} 10% {{ transform: scale(1.25); }} 20% {{ transform: scale(1); }} 30% {{ transform: scale(1.18); }} }}
    @keyframes ecg {{ from {{ stroke-dashoffset: 600; }} to {{ stroke-dashoffset: 0; }} }}
    @keyframes flag {{ 0%,100% {{ transform: skewY(0); }} 50% {{ transform: skewY(-8deg); }} }}
    .ht {{ {A('beat', 1.3, extra='transform-box:fill-box;transform-origin:center;')} }}
    .ecg {{ {A('ecg', 2.2, timing='linear')} }}
    .fl {{ {A('flag', 1.6, extra='transform-origin:300px 120px;')} }}
    """
    dome = lambda x: (f"<path d='M{x - 120},470 V390 Q{x - 120},270 {x},270 Q{x + 120},270 {x + 120},390 V470 Z' fill='#4a4a50' stroke='#d9d9df' stroke-width='8'/>"
                      f"<rect x='{x - 40}' y='360' width='80' height='110' fill='#fff'/>"
                      f"<circle cx='{x}' cy='320' r='24' fill='#fff'/><rect x='{x - 6}' y='306' width='12' height='28' fill='{RED}'/><rect x='{x - 14}' y='314' width='28' height='12' fill='{RED}'/>")
    pole = f"<rect x='296' y='110' width='8' height='200' fill='#d9d9df'/><path class='fl' d='M304,118 Q360,108 400,140 Q350,150 304,170 Z' fill='#fff'/>"
    ecg = (f"<path class='ecg' d='M20,540 H170 L190,500 L210,580 L230,520 L250,540 H350 L370,500 L390,580 L410,520 L430,540 H580' "
           f"fill='none' stroke='{GOLD}' stroke-width='6' stroke-dasharray='600' stroke-linejoin='round'/>")
    heart = f"<path class='ht' d='M520,190 c-20,-30 -70,-10 -50,30 l50,45 l50,-45 c20,-40 -30,-60 -50,-30 Z' fill='{RED}'/>"
    family = _person(205, 445, .5, '#1a1a1e') + _person(240, 455, .34, '#1a1a1e')
    return _svg(pole + dome(200) + dome(400) + family + ecg + heart + f"<rect x='60' y='470' width='480' height='10' fill='#d9d9df'/>", style)


# ---------------------------------------------------------------- justice scales tipping (weapons vs law)
def scales():
    style = f"""
    @keyframes tip {{ 0%,100% {{ transform: rotate(-9deg); }} 50% {{ transform: rotate(9deg); }} }}
    @keyframes cnt {{ 0%,100% {{ transform: rotate(9deg); }} 50% {{ transform: rotate(-9deg); }} }}
    .beam {{ {A('tip', 4, extra='transform-origin:300px 170px;')} }}
    .pan {{ {A('cnt', 4, extra='transform-box:fill-box;transform-origin:50% 0%;')} }}
    """
    gun = f"<rect x='-42' y='36' width='70' height='14' rx='4' fill='{TEXT}'/><rect x='-6' y='48' width='14' height='26' rx='3' fill='{TEXT}'/>"
    book = (f"<rect x='-40' y='26' width='80' height='54' rx='4' fill='{GOLD}'/><rect x='-2' y='26' width='4' height='54' fill='#7a4a12'/>"
            f"<text x='0' y='64' font-size='22' font-weight='900' fill='#3a2406' text-anchor='middle'>LAW</text>")

    def pan(x, content):
        return (f"<g transform='translate({x} 170)'><g class='pan'><line x1='0' y1='0' x2='-60' y2='120' stroke='{TEXT}' stroke-width='4'/>"
                f"<line x1='0' y1='0' x2='60' y2='120' stroke='{TEXT}' stroke-width='4'/>"
                f"<path d='M-80,120 Q0,170 80,120 Z' fill='{LAND}' stroke='{TEXT}' stroke-width='5'/><g transform='translate(0 50)'>{content}</g></g></g>")
    body = (f"<rect x='292' y='170' width='16' height='330' fill='{TEXT}'/><path d='M200,520 h200 l-30,-30 h-140 Z' fill='{TEXT}'/>"
            f"<circle cx='300' cy='160' r='22' fill='{GOLD}'/>"
            f"<g class='beam'><rect x='110' y='162' width='380' height='16' rx='8' fill='{TEXT}'/>{pan(120, gun)}{pan(480, book)}</g>")
    return _svg(body, style)


# ---------------------------------------------------------------- voices rising from the people
def voices():
    style = f"""
    @keyframes rise {{ 0% {{ transform: translateY(40px) scale(.6); opacity: 0; }} 20% {{ opacity: 1; }} 80% {{ opacity: 1; }} 100% {{ transform: translateY(-200px) scale(1); opacity: 0; }} }}
    @keyframes bob {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(-8px); }} }}
    .b1 {{ {A('rise', 4, 0, timing='ease-out')} }} .b2 {{ {A('rise', 4, 1, timing='ease-out')} }}
    .b3 {{ {A('rise', 4, 2, timing='ease-out')} }} .b4 {{ {A('rise', 4, 3, timing='ease-out')} }}
    """
    crowd = "".join(f"<g style='animation:bob {1.6 + (i % 3) * .3:.1f}s ease-in-out infinite both;animation-delay:calc(var(--t0)*-1s + {i * .2:.1f}s)'>"
                    f"{_person(x, 470 + (i % 2) * 20, .8 if i % 2 else .95, c)}</g>"
                    for i, (x, c) in enumerate(((90, '#e3262f'), (170, '#ff8c1a'), (250, '#ffd9b0'), (330, '#ff8c1a'), (410, '#e3262f'), (490, '#ffd9b0'))))

    def bubble(cls, x, y, txt, col):
        return (f"<g class='{cls}'><rect x='{x - 70}' y='{y - 40}' width='140' height='70' rx='20' fill='{col}'/>"
                f"<path d='M{x - 10},{y + 28} l-14,24 l30,-24 Z' fill='{col}'/>"
                f"<text x='{x}' y='{y + 8}' font-size='30' font-weight='900' fill='#1a0d10' text-anchor='middle'>{txt}</text></g>")
    return _svg(bubble('b1', 150, 300, 'LISTEN', '#fff7f0') + bubble('b2', 330, 260, 'HELP', '#ff8c1a') +
                bubble('b3', 470, 320, 'JUSTICE', '#fff7f0') + bubble('b4', 260, 330, 'SCHOOL', '#ffd9b0') + crowd, style)


ART.update({"school": school, "clinic": clinic, "scales": scales, "voices": voices})


# ---------------------------------------------------------------- the spotlight swings away from the camp to a distant war
def spotlight():
    style = f"""
    @keyframes swing {{ 0%,15% {{ transform: rotate(-24deg); }} 45%,100% {{ transform: rotate(26deg); }} }}
    @keyframes dim {{ 0%,15% {{ opacity: 1; }} 45%,100% {{ opacity: .25; }} }}
    @keyframes lit {{ 0%,15% {{ opacity: .2; }} 45%,100% {{ opacity: 1; }} }}
    @keyframes blinkr {{ 0%,49% {{ opacity: 1; }} 50%,100% {{ opacity: .2; }} }}
    .beam {{ {A('swing', 6, extra='transform-origin:300px 40px;')} }}
    .camp {{ {A('dim', 6)} }} .tv {{ {A('lit', 6)} }} .rec {{ {A('blinkr', 1, timing='linear')} }}
    """
    beam = (f"<defs><linearGradient id='bm' x1='0' y1='0' x2='0' y2='1'><stop offset='0' stop-color='#fff6d6' stop-opacity='.9'/>"
            f"<stop offset='1' stop-color='{GOLD}' stop-opacity='.15'/></linearGradient></defs>"
            f"<g class='beam'><path d='M290,40 L190,560 L410,560 L310,40 Z' fill='url(#bm)'/></g>"
            f"<rect x='270' y='14' width='60' height='40' rx='10' fill='{TEXT}'/>")
    tent = lambda x, s: (f"<path d='M{x - 60 * s},{520} L{x},{520 - 80 * s} L{x + 60 * s},{520} Z' fill='{GOLD}' stroke='{NAVY}' stroke-width='4'/>"
                         f"<path d='M{x - 12 * s},520 L{x},{520 - 34 * s} L{x + 12 * s},520 Z' fill='{NAVY}'/>")
    camp = f"<g class='camp'>{tent(70, 1)}{tent(160, .8)}{tent(110, .6)}<text x='110' y='575' font-size='24' font-weight='800' fill='{TEXT}' text-anchor='middle'>CAMPS</text></g>"
    tv = (f"<g class='tv'><rect x='400' y='380' width='180' height='130' rx='12' fill='{PANEL}' stroke='{TEXT}' stroke-width='6'/>"
          f"<rect x='418' y='398' width='144' height='94' rx='4' fill='{RED}'/>"
          f"<text x='490' y='444' font-size='26' font-weight='900' fill='#fff' text-anchor='middle'>BREAKING</text>"
          f"<text x='490' y='474' font-size='22' font-weight='800' fill='#fff' text-anchor='middle'>NEWS</text>"
          f"<circle class='rec' cx='550' cy='410' r='7' fill='#fff'/><rect x='470' y='510' width='40' height='20' fill='{TEXT}'/></g>")
    return _svg(camp + tv + beam + f"<rect x='20' y='530' width='560' height='6' fill='{LINE}'/>", style)


# ---------------------------------------------------------------- aid budget shrinking: $14B -> $4B
def budget():
    style = f"""
    @keyframes shrink {{ 0%,20% {{ transform: scaleY(1); }} 55%,100% {{ transform: scaleY(.29); }} }}
    @keyframes fall {{ 0% {{ transform: translateY(-60px); opacity: 0; }} 15% {{ opacity: 1; }} 100% {{ transform: translateY(420px); opacity: 0; }} }}
    @keyframes show {{ 0%,50% {{ opacity: 0; }} 60%,100% {{ opacity: 1; }} }}
    .bar {{ {A('shrink', 6, extra='transform-origin:390px 500px;')} }}
    .c1 {{ {A('fall', 2.4, 0, timing='ease-in')} }} .c2 {{ {A('fall', 2.4, .8, timing='ease-in')} }} .c3 {{ {A('fall', 2.4, 1.6, timing='ease-in')} }}
    .lab {{ {A('show', 6)} }}
    """
    coin = lambda cls, x: (f"<g class='{cls}'><circle cx='{x}' cy='120' r='22' fill='{GOLD}' stroke='{NAVY}' stroke-width='4'/>"
                           f"<text x='{x}' y='130' font-size='26' font-weight='900' fill='{NAVY}' text-anchor='middle'>$</text></g>")
    bars = (f"<rect x='110' y='140' width='160' height='360' rx='10' fill='{LINE}'/>"
            f"<text x='190' y='120' font-size='40' font-weight='900' fill='{MUTED}' text-anchor='middle'>$14B</text>"
            f"<rect class='bar' x='310' y='140' width='160' height='360' rx='10' fill='{GOLD}'/>"
            f"<text class='lab' x='390' y='370' font-size='48' font-weight='900' fill='{TEXT}' text-anchor='middle'>$4B</text>"
            f"<text x='190' y='550' font-size='26' font-weight='800' fill='{MUTED}' text-anchor='middle'>BEFORE</text>"
            f"<text x='390' y='550' font-size='26' font-weight='800' fill='{GOLD}' text-anchor='middle'>2025</text>")
    return _svg(bars + coin('c1', 360) + coin('c2', 420) + coin('c3', 330) + f"<rect x='80' y='500' width='440' height='6' fill='{TEXT}'/>", style)


# ---------------------------------------------------------------- oil price up, ship slowed, aid truck costs more
def oil():
    style = f"""
    @keyframes up {{ from {{ stroke-dashoffset: 520; }} 70%,100% {{ stroke-dashoffset: 0; }} }}
    @keyframes sail {{ 0% {{ transform: translateX(-40px); }} 100% {{ transform: translateX(60px); }} }}
    @keyframes wave {{ 0%,100% {{ transform: translateY(0); }} 50% {{ transform: translateY(6px); }} }}
    @keyframes pop {{ 0%,60% {{ transform: scale(0); }} 75% {{ transform: scale(1.2); }} 85%,100% {{ transform: scale(1); }} }}
    .ln {{ {A('up', 4, timing='ease-out')} }} .ship {{ {A('sail', 8, timing='linear', it='infinite alternate')} }}
    .wv {{ {A('wave', 2)} }} .ar {{ {A('pop', 4, extra='transform-box:fill-box;transform-origin:center;')} }}
    """
    chart = (f"<rect x='60' y='60' width='480' height='260' rx='16' fill='{PANEL}' stroke='{LINE}' stroke-width='3'/>"
             f"<text x='90' y='105' font-size='26' font-weight='800' fill='{MUTED}'>OIL PRICE</text>"
             f"<path class='ln' d='M90,280 L170,262 L240,270 L300,230 L360,200 L420,150 L500,100' fill='none' stroke='{RED}' stroke-width='8' "
             f"stroke-dasharray='520' stroke-linecap='round' stroke-linejoin='round'/>"
             f"<g class='ar'><path d='M480,96 l34,-6 l-12,32 Z' fill='{RED}'/></g>")
    barrel = (f"<g transform='translate(470,150)'><rect x='0' y='0' width='0' height='0'/></g>")
    ship = (f"<g class='ship'><path d='M130,440 L380,440 L350,490 L160,490 Z' fill='{GOLD}' stroke='{NAVY}' stroke-width='4'/>"
            f"<rect x='180' y='400' width='50' height='40' fill='{RED}'/><rect x='235' y='400' width='50' height='40' fill='{TEXT}'/>"
            f"<rect x='290' y='400' width='50' height='40' fill='{MUTED}'/><rect x='320' y='370' width='30' height='30' fill='{TEXT}'/></g>")
    sea = f"<g class='wv'><path d='M20,500 q40,-18 80,0 t80,0 t80,0 t80,0 t80,0 t80,0 t80,0 V600 H20 Z' fill='{LINE}'/></g>"
    clock = (f"<circle cx='500' cy='400' r='44' fill='{NAVY}' stroke='{TEXT}' stroke-width='6'/>"
             f"<path d='M500,400 V368 M500,400 L524,412' stroke='{TEXT}' stroke-width='6' stroke-linecap='round'/>"
             f"<text x='500' y='478' font-size='22' font-weight='800' fill='{TEXT}' text-anchor='middle'>DELAYS</text>")
    return _svg(chart + barrel + ship + sea + clock, style)


# ---------------------------------------------------------------- a refugee ID card in front of locked doors
def refcard():
    style = f"""
    @keyframes float {{ 0%,100% {{ transform: translateY(0) rotate(-4deg); }} 50% {{ transform: translateY(-14px) rotate(-2deg); }} }}
    @keyframes shake {{ 0%,80%,100% {{ transform: rotate(0); }} 84% {{ transform: rotate(-10deg); }} 88% {{ transform: rotate(10deg); }} 92% {{ transform: rotate(-6deg); }} }}
    @keyframes x {{ 0%,40% {{ opacity: 0; transform: scale(.4); }} 50%,100% {{ opacity: 1; transform: scale(1); }} }}
    .card {{ {A('float', 4, extra='transform-origin:300px 200px;')} }}
    .lk1 {{ {A('shake', 2.5, 0, extra='transform-box:fill-box;transform-origin:50% 0;')} }}
    .lk2 {{ {A('shake', 2.5, .8, extra='transform-box:fill-box;transform-origin:50% 0;')} }}
    .lk3 {{ {A('shake', 2.5, 1.6, extra='transform-box:fill-box;transform-origin:50% 0;')} }}
    .x1 {{ {A('x', 3, 0, extra='transform-box:fill-box;transform-origin:center;')} }}
    .x2 {{ {A('x', 3, .8, extra='transform-box:fill-box;transform-origin:center;')} }}
    .x3 {{ {A('x', 3, 1.6, extra='transform-box:fill-box;transform-origin:center;')} }}
    """
    card = (f"<g class='card'><rect x='150' y='90' width='300' height='190' rx='18' fill='#e9f2f7' stroke='{GOLD}' stroke-width='6'/>"
            f"<rect x='150' y='90' width='300' height='46' rx='18' fill='#2a7fc1'/><rect x='150' y='118' width='300' height='18' fill='#2a7fc1'/>"
            f"<text x='300' y='122' font-size='24' font-weight='900' fill='#fff' text-anchor='middle' letter-spacing='2'>REFUGEE ID</text>"
            f"<rect x='175' y='160' width='80' height='96' rx='8' fill='#b8c7d1'/>{_person(215, 220, .55, '#6c7f8c')}"
            + "".join(f"<rect x='275' y='{y}' width='{w}' height='14' rx='7' fill='#b8c7d1'/>" for y, w in ((170, 150), (200, 120), (230, 140)))
            + "</g>")

    def door(x, lab, i):
        return (f"<rect x='{x}' y='340' width='130' height='190' rx='8' fill='{PANEL}' stroke='{LINE}' stroke-width='4'/>"
                f"<text x='{x + 65}' y='575' font-size='24' font-weight='800' fill='{TEXT}' text-anchor='middle'>{lab}</text>"
                f"<g class='lk{i}'><path d='M{x + 50},430 v-18 a15,15 0 0,1 30,0 v18' fill='none' stroke='{GOLD}' stroke-width='6'/>"
                f"<rect x='{x + 40}' y='428' width='50' height='40' rx='6' fill='{GOLD}'/></g>"
                f"<g class='x{i}'><path d='M{x + 30},360 l70,70 M{x + 100},360 l-70,70' stroke='{RED}' stroke-width='10' stroke-linecap='round'/></g>")
    return _svg(card + door(40, 'WORK', 1) + door(235, 'STUDY', 2) + door(430, 'TRAVEL', 3), style)


# ---------------------------------------------------------------- camp at night: lights going out one by one
def camplights():
    style = f"""
    @keyframes out {{ 0%,30% {{ opacity: 1; }} 40%,100% {{ opacity: .08; }} }}
    @keyframes tw {{ 0%,100% {{ opacity: .3; }} 50% {{ opacity: 1; }} }}
    .o1 {{ {A('out', 8, 0)} }} .o2 {{ {A('out', 8, -1.2)} }} .o3 {{ {A('out', 8, -2.4)} }} .o4 {{ {A('out', 8, -3.6)} }} .o5 {{ {A('out', 8, -4.8)} }}
    .s1 {{ {A('tw', 2.2)} }} .s2 {{ {A('tw', 3, .7)} }}
    """
    hills = (f"<path d='M0,330 Q120,220 240,300 T480,260 T600,300 V600 H0 Z' fill='{LINE}'/>"
             f"<path d='M0,400 Q150,330 300,390 T600,370 V600 H0 Z' fill='{PANEL}'/>")
    stars = "".join(f"<circle class='s{1 + i % 2}' cx='{x}' cy='{y}' r='3' fill='{TEXT}'/>" for i, (x, y) in
                    enumerate(((60, 80), (150, 140), (260, 60), (380, 110), (470, 50), (540, 150), (320, 170))))
    moon = f"<circle cx='480' cy='110' r='36' fill='{GOLD}' opacity='.8'/><circle cx='496' cy='98' r='32' fill='{NAVY}'/>"

    def hut(x, y, i, cross=False):
        c = (f"<rect x='{x + 34}' y='{y - 52}' width='12' height='32' fill='{RED}'/><rect x='{x + 24}' y='{y - 42}' width='32' height='12' fill='{RED}'/>"
             if cross else "")
        return (f"<path d='M{x - 10},{y} L{x + 40},{y - 40} L{x + 90},{y} Z' fill='#5b4a3a'/>"
                f"<rect x='{x}' y='{y}' width='80' height='60' fill='#3d3128'/>{c}"
                f"<rect class='o{i}' x='{x + 26}' y='{y + 16}' width='28' height='24' fill='{GOLD}'/>")
    huts = hut(40, 450, 1) + hut(160, 420, 2, True) + hut(290, 460, 3) + hut(400, 430, 4) + hut(500, 470, 5)
    return _svg(f"<rect width='600' height='600' fill='{NAVY}'/>" + stars + moon + hills + huts, style)


ART.update({"spotlight": spotlight, "budget": budget, "oil": oil, "refcard": refcard, "camplights": camplights})
