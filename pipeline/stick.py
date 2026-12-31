"""2D cartoon scenes: stick figures, doodled props, split-screen comparisons (scene type "stick", theme "doodle").

A stick scene is a list of items placed on a 1080 x 1920 (vertical) or 1920 x 1080 stage:
    {"k": kind, "x": px, "y": px (bottom centre), "s": scale, "at": seconds into the scene, "out": seconds (optional),
     "pose": ..., "c": accent colour, "flip": bool, "text": label, "to": [x, y] + "dur" (walk/slide), "in": entrance}
kinds:  man (stick figure: poses stand, wave, walk, cheer, point, think, sad, hold; acc: scarf, sash, tie, badge)
        props: passport, ballot, scales, house, tree, hill, school, capitol, flag, shield, scroll, dozer, seat, book,
               coin, globe, drum, sun, cloud, mark ("yes" / "no" / "q"), bubble (speech bubble with text), sign, arrow,
               heart, chain, fade (a shape that fades away: culture disappearing), crowd (row of small figures)
        text (handwritten note), chip (label pill)
Scene keys: title ("*Gold* words"), title_my, tag (small kicker), split {"left", "right", "left_my", "right_my"}, sky,
            sky ("paper", "sky", "dusk", "night"), items.
Everything animates from scene time (CTX t0/sd), so motion continues across rendered segments.
"""
import scenes as S

e = S.e

INK = "#22202a"
S.THEMES["doodle"] = {
    "colors": {"bg": "#fbf5ea", "panel": "#ffffff", "land": "#e9dfcc", "land_line": "#22202a", "neighbour": "#efe6d6",
               "neighbour_line": "#cbbfa9", "text": "#22202a", "muted": "#6d6676", "gold": "#ffb21e", "red": "#ef4b5a",
               "green": "#20a982", "blue": "#3b7de0", "teal": "#20a982"},
    "shade": "251,245,234",
    "art": {"GOLD": "#ffb21e", "NAVY": "#22202a", "PANEL": "#ffffff", "LAND": "#e9dfcc", "LINE": "#cbbfa9", "RED": "#ef4b5a"},
    "css": """
@font-face {{ font-family: Lilita; src: url('file://{fonts}/lilita-one-latin-400-normal.woff2'); }}
@font-face {{ font-family: Fredoka; src: url('file://{fonts}/fredoka-latin-700-normal.woff2'); font-weight: 700; }}
@font-face {{ font-family: Caveat; src: url('file://{fonts}/caveat-latin-700-normal.woff2'); font-weight: 700; }}
@font-face {{ font-family: MMS; src: url('file://{fonts}/noto-serif-myanmar-myanmar-900-normal.woff2'); font-weight: 900; }}
body {{ background: #fbf5ea !important; color: #22202a; }}
.grain, .amb {{ display: none !important; }}
.hook {{ font-family: Lilita, Fredoka, MM, sans-serif !important; font-weight: 400 !important; color: #22202a !important; text-shadow: none !important; }}
.hook span {{ background: #ffb21e !important; color: #22202a !important; }}
.brand {{ color: #22202a !important; text-shadow: none !important; }}
h1, h2 {{ font-family: Lilita, Fredoka, MM, sans-serif !important; font-weight: 400 !important; color: #22202a !important; text-shadow: none !important; }}
.kicker {{ font-family: Caveat, Fredoka, cursive !important; color: #ef4b5a !important; text-transform: none !important; font-size: 56px !important; }}
""",
}

POSES = {   # (left arm, right arm, left leg, right leg) in degrees; arms hang at 0, positive swings the hand to the left
    "stand": (22, -22, 12, -12), "hold": (22, -70, 12, -12), "point": (22, -95, 12, -12), "think": (22, -150, 12, -12),
    "cheer": (150, -150, 14, -14), "sad": (8, -8, 6, -6), "wave": (22, -140, 12, -12), "walk": (30, -30, 22, -22),
    "shrug": (95, -95, 12, -12), "arms": (60, -60, 14, -14),
}


def man(it, n):
    """A stick figure, 100 x 200 units, feet at the bottom centre."""
    pose = it.get("pose", "stand")
    la, ra, ll, rl = POSES.get(pose, POSES["stand"])
    c = it.get("c", "#3b7de0")
    acc = ""
    for a in it.get("acc", []):
        if a == "scarf":
            acc += f"<path d='M34 52 Q50 64 66 52 L66 60 Q50 72 34 60Z' fill='{c}' stroke='{INK}' stroke-width='3'/><path d='M60 60 l6 22 l-10 -4z' fill='{c}' stroke='{INK}' stroke-width='3'/>"
        if a == "sash":   # a woven sash: stripes across the body
            acc += (f"<g transform='rotate(-32 50 88)'><rect x='26' y='80' width='48' height='14' rx='3' fill='{c}' stroke='{INK}' stroke-width='3'/>"
                    f"<path d='M30 87 h40' stroke='#fff' stroke-width='3' stroke-dasharray='5 4'/></g>")
        if a == "tie":
            acc += f"<path d='M50 50 l-6 8 l6 34 l6 -34z' fill='{c}' stroke='{INK}' stroke-width='3'/>"
        if a == "badge":
            acc += f"<circle cx='60' cy='76' r='7' fill='{c}' stroke='{INK}' stroke-width='3'/>"
        if a == "hat":
            acc += f"<path d='M26 18 h48 M34 18 q16 -26 32 0' fill='{c}' stroke='{INK}' stroke-width='5' stroke-linecap='round'/>"
        if a == "cap":   # a peaked cap (episode 16: the Nationalist soldiers, KMT blue)
            acc += (f"<path d='M31 16 Q50 -6 69 16 Z' fill='{c}' stroke='{INK}' stroke-width='4' stroke-linejoin='round'/>"
                    f"<path d='M28 16 H82' stroke='{INK}' stroke-width='6' stroke-linecap='round'/>")
        if a == "pack":   # a pack on the back
            acc += f"<rect x='18' y='58' width='22' height='40' rx='6' fill='#b09a74' stroke='{INK}' stroke-width='3'/>"
        if a == "band":
            acc += f"<path d='M33 20 Q50 12 67 20' fill='none' stroke='{c}' stroke-width='8' stroke-linecap='round'/>"
    mouth = {"sad": "M42 42 Q50 36 58 42", "think": "M43 40 h12"}.get(pose, "M41 37 Q50 46 59 37")
    held = ""
    if it.get("holds"):   # a prop in the right hand
        hx, hy = {"hold": (88, 70), "point": (96, 60), "cheer": (86, -4), "wave": (84, 12)}.get(pose, (88, 70))
        held = f"<g transform='translate({hx - 22} {hy - 22}) scale(.44)'>{PROPS[it['holds']](it)}</g>"
    anim = {"wave": "armwave", "walk": "armswing", "cheer": "cheerbob", "think": "", "point": "", "hold": ""}.get(pose, "")
    legs = "legswing" if pose == "walk" else ""
    body = (f"<g class='lim {anim}' style='--r:{ra}deg;transform-origin:50px 60px'><line x1='50' y1='60' x2='50' y2='108'/>{held}</g>"
            f"<g class='lim {'armswing2' if pose == 'walk' else ''}' style='--r:{la}deg;transform-origin:50px 60px'><line x1='50' y1='60' x2='50' y2='108'/></g>"
            f"<g class='lim {legs}' style='--r:{ll}deg;transform-origin:50px 122px'><line x1='50' y1='122' x2='50' y2='194'/></g>"
            f"<g class='lim {legs}2' style='--r:{rl}deg;transform-origin:50px 122px'><line x1='50' y1='122' x2='50' y2='194'/></g>"
            "<line x1='50' y1='48' x2='50' y2='124'/>"
            + ("<circle cx='50' cy='28' r='20' fill='#fff'/>" if it.get("faceless") else   # ep18: no face at all (published voices)
               f"<circle cx='50' cy='28' r='20' fill='#fff'/><circle cx='43' cy='26' r='2.6' fill='{INK}' stroke='none'/>"
               f"<circle cx='57' cy='26' r='2.6' fill='{INK}' stroke='none'/><path d='{mouth}' fill='none' stroke-width='3.5'/>"))
    tilt = " transform='rotate(8 50 28)'" if pose == "sad" else ""
    return (f"<svg viewBox='-20 -30 140 232' width='140' height='232' class='{'bob' if pose in ('stand', 'hold', 'point', 'think', 'shrug', 'arms') else ''}' "
            f"style='--bd:{(n % 5) * .23:.2f}s'><g fill='none' stroke='{INK}' stroke-width='7' stroke-linecap='round' stroke-linejoin='round'{tilt}>{body}</g>{acc}</svg>")


def _svg(w, h, inner, vb=None):
    return (f"<svg viewBox='{vb or f'0 0 {w} {h}'}' width='{w}' height='{h}'><g stroke='{INK}' stroke-width='5' stroke-linejoin='round' "
            f"stroke-linecap='round'>{inner}</g></svg>")


def _t(it, default=""):
    return e(it.get("text", default))


PROPS = {
    "passport": lambda it: _svg(100, 130, f"<rect x='8' y='6' width='84' height='118' rx='10' fill='{it.get('c', '#2f4fa8')}'/>"
                                          "<circle cx='50' cy='56' r='20' fill='none' stroke='#ffd166'/><path d='M30 56h40M50 36v40' stroke='#ffd166' stroke-width='3'/>"
                                          "<path d='M28 98h44' stroke='#ffd166' stroke-width='4'/>"),
    "ballot": lambda it: _svg(140, 140, "<rect x='10' y='50' width='120' height='84' rx='8' fill='#fff'/><rect x='40' y='44' width='60' height='10' rx='3' fill='#22202a'/>"
                                        "<g class='slot'><rect x='50' y='4' width='40' height='48' fill='#fff' stroke-width='4'/><path d='M58 22l8 8l14-16' fill='none' stroke='#20a982' stroke-width='6'/></g>"
                                        f"<text x='70' y='108' text-anchor='middle' font-family='Lilita' font-size='26' fill='{INK}' stroke='none'>VOTE</text>"),
    "scales": lambda it: _svg(160, 150, "<path d='M80 20v112M50 140h60' fill='none'/><g class='tilt'><path d='M20 40h120' fill='none'/>"
                                        "<path d='M20 40l-16 40h32z M140 40l-16 40h32z' fill='#ffd166'/></g><circle cx='80' cy='18' r='8' fill='#ffb21e'/>"),
    "house": lambda it: _svg(170, 150, f"<path d='M14 66L85 10l71 56' fill='{it.get('c', '#ef4b5a')}'/><rect x='28' y='62' width='114' height='82' fill='#fff'/>"
                                       "<rect x='70' y='96' width='30' height='48' fill='#ffb21e'/><rect x='40' y='80' width='20' height='20' fill='#9fd3ff'/><rect x='110' y='80' width='20' height='20' fill='#9fd3ff'/>"),
    "tree": lambda it: _svg(140, 190, "<rect x='60' y='110' width='20' height='76' fill='#9a6b3f'/><circle cx='70' cy='70' r='52' fill='#3cbf6f'/>"
                                      "<circle cx='40' cy='92' r='28' fill='#35ad63'/><circle cx='100' cy='92' r='28' fill='#35ad63'/>"),
    "hill": lambda it: _svg(520, 200, f"<path d='M0 196 Q130 20 260 120 Q380 10 520 196Z' fill='{it.get('c', '#bfe3a5')}' stroke-width='5'/>"),
    "school": lambda it: _svg(200, 170, "<path d='M10 64L100 14l90 50' fill='#3b7de0'/><rect x='22' y='60' width='156' height='104' fill='#fff'/>"
                                        "<rect x='86' y='104' width='28' height='60' fill='#ffb21e'/><rect x='36' y='80' width='30' height='26' fill='#9fd3ff'/><rect x='134' y='80' width='30' height='26' fill='#9fd3ff'/>"
                                        "<path d='M100 14v-12' fill='none'/><path d='M100 2l18 6l-18 6z' fill='#ef4b5a'/>"),
    "capitol": lambda it: _svg(240, 190, "<path d='M70 64 Q120 0 170 64z' fill='#e9dfcc'/><rect x='20' y='64' width='200' height='16' fill='#fff'/>"
                                         + "".join(f"<rect x='{34 + i * 36}' y='82' width='14' height='80' fill='#fff'/>" for i in range(6))
                                         + "<rect x='10' y='162' width='220' height='22' fill='#e9dfcc'/>"),
    "flag": lambda it: _svg(130, 190, f"<path d='M20 184V10' fill='none' stroke-width='7'/><path class='wave' d='M22 14h96l-14 30l14 30h-96z' fill='{it.get('c', '#3b7de0')}'/>"
                                      "<circle cx='62' cy='44' r='12' fill='#fff' stroke-width='4'/>"),
    "shield": lambda it: _svg(140, 160, f"<path d='M70 8l58 22v40c0 40-26 70-58 84C38 140 12 110 12 70V30z' fill='{it.get('c', '#20a982')}'/>"
                                        "<path d='M44 78l18 18l34-36' fill='none' stroke='#fff' stroke-width='10'/>"),
    "scroll": lambda it: _svg(170, 200, "<rect x='26' y='20' width='118' height='164' fill='#fff8e1'/><rect x='14' y='8' width='142' height='22' rx='11' fill='#e9dfcc'/>"
                                        "<rect x='14' y='176' width='142' height='22' rx='11' fill='#e9dfcc'/>"
                                        f"<text x='85' y='82' text-anchor='middle' font-family='Lilita' font-size='38' fill='#3b7de0' stroke='none'>{_t(it, 'UN')}</text>"
                                        f"<text x='85' y='124' text-anchor='middle' font-family='Lilita' font-size='30' fill='{INK}' stroke='none'>{e(it.get('sub', '2007'))}</text>"
                                        "<path d='M46 148h78M46 162h60' stroke-width='4'/>"),
    "dozer": lambda it: _svg(240, 150, "<rect x='60' y='40' width='100' height='60' fill='#ffb21e'/><rect x='110' y='12' width='50' height='40' fill='#9fd3ff'/>"
                                       "<path d='M20 70l40 0l0 50l-48 0z' fill='#c9c2b5'/><rect x='54' y='98' width='170' height='40' rx='20' fill='#5b5866'/>"
                                       "<circle cx='80' cy='118' r='12' fill='#fff'/><circle cx='200' cy='118' r='12' fill='#fff'/><circle cx='140' cy='118' r='12' fill='#fff'/>"),
    "seat": lambda it: _svg(160, 170, f"<path d='M30 20h100v80H30z' fill='{it.get('c', '#ef4b5a')}'/><path d='M20 100h120v24H20z' fill='{it.get('c', '#ef4b5a')}'/>"
                                      "<path d='M34 124v40M126 124v40' fill='none' stroke-width='7'/>"
                                      f"<text x='80' y='70' text-anchor='middle' font-family='Lilita' font-size='{it.get('fs', 24)}' fill='#fff' stroke='none'>{_t(it, 'RESERVED')}</text>"),
    "book": lambda it: _svg(160, 110, f"<path d='M80 20Q50 4 10 12v86q40 -8 70 8z' fill='#fff'/><path d='M80 20Q110 4 150 12v86q-40 -8 -70 8z' fill='{it.get('c', '#9fd3ff')}'/>"
                                      "<path d='M24 34q26 -4 44 4M24 52q26 -4 44 4' fill='none' stroke-width='3'/>"),
    "coin": lambda it: _svg(110, 110, "<circle cx='55' cy='55' r='48' fill='#ffd166'/><circle cx='55' cy='55' r='34' fill='none' stroke-width='4'/>"
                                      f"<text x='55' y='70' text-anchor='middle' font-family='Lilita' font-size='44' fill='{INK}' stroke='none'>{_t(it, '$')}</text>"),
    "globe": lambda it: _svg(160, 160, "<circle cx='80' cy='80' r='72' fill='#9fd3ff'/><path d='M40 50q20 -10 30 10t30 0q10 20 30 10M30 100q30 -10 50 10t40 -6' fill='#3cbf6f' stroke-width='4'/>"
                                       "<path d='M8 80h144M80 8q-40 72 0 144M80 8q40 72 0 144' fill='none' stroke-width='3'/>"),
    "drum": lambda it: _svg(140, 140, "<ellipse cx='70' cy='30' rx='56' ry='18' fill='#ffd166'/><path d='M14 30v76q56 36 112 0v-76' fill='#ef4b5a'/>"
                                      "<path d='M14 30l40 90M126 30l-40 90M70 48v88' fill='none' stroke-width='3'/>"),
    "sun": lambda it: _svg(170, 170, "<g class='spin'>" + "".join(f"<path d='M85 6v22' transform='rotate({a} 85 85)' stroke='#ffb21e' stroke-width='8'/>" for a in range(0, 360, 45))
                                     + "</g><circle cx='85' cy='85' r='44' fill='#ffd166'/>"),
    "cloud": lambda it: _svg(220, 110, "<path d='M40 96q-34 0 -30 -30q4 -26 34 -24q8 -34 48 -30q30 2 40 30q36 -10 46 20q34 4 30 34z' fill='#fff' stroke-width='4'/>"),
    "mark": lambda it: _svg(130, 130, {"yes": "<circle cx='65' cy='65' r='58' fill='#20a982'/><path d='M36 66l20 20l40 -42' fill='none' stroke='#fff' stroke-width='12'/>",
                                       "no": "<circle cx='65' cy='65' r='58' fill='#ef4b5a'/><path d='M42 42l46 46M88 42l-46 46' fill='none' stroke='#fff' stroke-width='12'/>",
                                       "q": f"<circle cx='65' cy='65' r='58' fill='#ffb21e'/><text x='65' y='92' text-anchor='middle' font-family='Lilita' font-size='80' fill='{INK}' stroke='none'>?</text>",
                                       "warn": f"<circle cx='65' cy='65' r='58' fill='#ffb21e'/><text x='65' y='94' text-anchor='middle' font-family='Lilita' font-size='84' fill='{INK}' stroke='none'>!</text>"}
                                      [it.get("m", "yes")]),
    "heart": lambda it: _svg(120, 110, "<path d='M60 100C10 66 4 40 18 22c14 -16 36 -12 42 6c6 -18 28 -22 42 -6c14 18 8 44 -42 78z' fill='#ef4b5a'/>"),
    "chain": lambda it: _svg(200, 60, "".join(f"<rect x='{8 + i * 46}' y='14' width='54' height='32' rx='16' fill='none' stroke='{it.get('c', '#ffb21e')}' stroke-width='9'/>" for i in range(4))),
    "arrow": lambda it: _svg(200, 80, f"<path d='M10 40h150' fill='none' stroke='{it.get('c', INK)}' stroke-width='10'/><path d='M150 14l40 26l-40 26z' fill='{it.get('c', INK)}' stroke='none'/>"),
    "lock": lambda it: _svg(110, 130, "<path d='M28 58v-20a27 27 0 0 1 54 0v20' fill='none' stroke-width='10'/><rect x='12' y='56' width='86' height='68' rx='12' fill='#ffb21e'/>"
                                      "<circle cx='55' cy='86' r='9' fill='#22202a'/>"),
    "map": lambda it: _svg(200, 150, "<path d='M8 20l60 -12l64 12l60 -12v120l-60 12l-64 -12l-60 12z' fill='#fff8e1'/><path d='M68 8v120M132 20v120' fill='none' stroke-width='3'/>"
                                     "<path d='M30 60q30 -20 60 0t70 10' fill='none' stroke='#ef4b5a' stroke-width='6' stroke-dasharray='10 8'/><circle cx='150' cy='90' r='10' fill='#20a982'/>"),
}


# Episode 15 props (VISUALS G9): a pack mule with panniers, a jade boulder with a green glint, a phone with a LIVE badge.
PROPS.update({
    "mule": lambda it: _svg(260, 190,
        "<g class='mlegs'><path d='M70 120l-8 60M92 122l6 58M180 120l-6 60M202 118l10 60' fill='none' stroke-width='8'/></g>"
        f"<ellipse cx='136' cy='100' rx='86' ry='38' fill='{it.get('c', '#9a8f86')}'/>"
        f"<path d='M206 86q22 -30 34 -46l18 6q-4 24 -22 52z' fill='{it.get('c', '#9a8f86')}'/>"
        "<path d='M236 40l-6 -30l12 22M246 42l4 -30l6 26' fill='#9a8f86' stroke-width='5'/>"
        "<circle cx='246' cy='56' r='3' fill='#22202a'/><path d='M52 92q-26 8 -34 40' fill='none' stroke-width='6'/>"
        "<path d='M100 66h72v60h-72z' fill='#c98a4b'/><path d='M100 82h72M136 66v60' fill='none' stroke-width='3'/>"
        + ("<circle class='mstone' cx='136' cy='60' r='16' fill='#34c38f'/>" if it.get("stone") else "")),
    "stone": lambda it: _svg(150, 110,
        "<path d='M14 98q-8 -40 22 -64q30 -24 66 -14q40 12 38 54q-2 22 -16 26z' fill='#b7b0a2'/>"
        "<path class='glint' d='M70 46q14 -10 30 0q-6 18 -24 18q-10 -6 -6 -18z' fill='#34c38f' stroke-width='3'/>"
        "<path d='M40 80q20 8 50 0' fill='none' stroke-width='3'/>"),
    "phone": lambda it: _svg(150, 260,
        "<rect x='10' y='6' width='130' height='248' rx='22' fill='#22202a'/><rect x='20' y='30' width='110' height='196' rx='8' fill='#fbf5ea'/>"
        "<rect x='28' y='40' width='46' height='22' rx='6' fill='#ef4b5a' stroke='none'/>"
        "<text x='51' y='57' text-anchor='middle' font-family='Lilita' font-size='17' fill='#fff' stroke='none'>LIVE</text>"
        "<circle cx='75' cy='140' r='38' fill='none' stroke='#34c38f' stroke-width='12'/>"
        "<circle cx='75' cy='140' r='38' fill='none' stroke='#22202a' stroke-width='3'/>"
        "<path d='M34 206h50M34 194h80' fill='none' stroke-width='3' stroke='#cbbfa9'/>"),
})

# Episode 16 props (VISUALS G9): a poppy plant with its flower and a whole seed capsule (no cuts, no sap), drawn as a
# botanical doodle; it grows from the ground ("grow" animation).
PROPS.update({
    "poppy": lambda it: _svg(120, 220,
        "<g class='pgrow'><path d='M60 216 Q56 150 62 84' fill='none' stroke='#5f8f4e' stroke-width='6'/>"
        "<path d='M60 170 Q30 150 22 120 Q48 132 60 160Z' fill='#8fbf6e' stroke-width='4'/>"
        "<path d='M62 140 Q92 122 100 96 Q74 108 62 132Z' fill='#8fbf6e' stroke-width='4'/>"
        + (f"<ellipse cx='62' cy='70' rx='15' ry='18' fill='#a9c48f' stroke-width='4'/><path d='M50 54 h24' stroke-width='5'/>"
           if it.get("capsule") else
           f"<g class='pflower'><path d='M62 78 Q20 70 28 38 Q48 28 62 58Z' fill='{it.get('c', '#E8875B')}' stroke-width='4'/>"
           f"<path d='M62 78 Q104 70 96 38 Q76 28 62 58Z' fill='{it.get('c', '#E8875B')}' stroke-width='4'/>"
           f"<path d='M62 66 Q40 30 62 14 Q84 30 62 66Z' fill='{it.get('c', '#E8875B')}' stroke-width='4' opacity='.92'/>"
           "<circle cx='62' cy='60' r='9' fill='#3a3346' stroke-width='3'/></g>") + "</g>"),
})

# their animations, added to a stick scene only when it uses them (so older scenes render byte-identical)
PROP_CSS = """<style>
.glint, .mstone { animation: glint 1.6s ease-in-out infinite; animation-delay: calc(var(--t0) * -1s); }
@keyframes glint { 50% { fill:#7ff0c4; filter:drop-shadow(0 0 6px #34c38f); } }
.mlegs path { animation: mstep .5s ease-in-out infinite alternate; animation-delay: calc(var(--t0) * -1s); transform-box:fill-box; transform-origin:top; }
@keyframes mstep { from { transform:rotate(-7deg); } to { transform:rotate(7deg); } }
</style>"""


def crowd(it, n):
    k = it.get("count", 5)
    cols = it.get("cols") or ["#3b7de0", "#ef4b5a", "#20a982", "#ffb21e", "#8a5cd6"]
    figs = "".join(f"<div class='cm' style='--i:{j}'>{man({'pose': it.get('pose', 'stand'), 'c': cols[j % len(cols)], 'acc': it.get('acc', ['scarf'])}, n + j)}</div>"
                   for j in range(k))
    return f"<div class='crowd' style='gap:{it.get('gap', -30)}px'>{figs}</div>"


def bubble(it, n):
    side = "left" if it.get("tail") == "left" else "right"
    return (f"<div class='bub bub-{side}' style='font-size:{it.get('fs', 46)}px;max-width:{it.get('w', 520)}px'>{_rich(it.get('text', ''))}"
            + (f"<i>{e(it['my'])}</i>" if it.get("my") else "") + "</div>")


def sign(it, n):
    return (f"<div class='sign'><div class='sbd' style='background:{it.get('c', '#fff')};font-size:{it.get('fs', 44)}px'>{_rich(it.get('text', ''))}</div>"
            "<div class='spole'></div></div>")


def note(it, n):
    return f"<div class='note' style='font-size:{it.get('fs', 64)}px;color:{it.get('c', INK)}'>{_rich(it.get('text', ''))}</div>"


def chip(it, n):
    my = f"<i>{e(it['my'])}</i>" if it.get("my") else ""
    return f"<div class='chip' style='background:{it.get('c', '#ffb21e')}'><b>{_rich(it.get('text', ''))}</b>{my}</div>"


def fade(it, n):
    """A figure that fades and drifts away: a culture disappearing."""
    return f"<div class='fadeaway' style='--fa:{it.get('fade_at', 1.5)}s'>{man(dict(it, pose=it.get('pose', 'stand')), n)}</div>"


def _rich(t):
    return "".join(f"<em>{e(w)}</em>" if k % 2 else e(w) for k, w in enumerate(t.split("*")))


KINDS = {"man": man, "crowd": crowd, "bubble": bubble, "sign": sign, "text": note, "chip": chip, "fade": fade}


def scene_stick(s, v, state):
    C = S.COLORS
    t0 = float(S.CTX.get("t0", 0))
    sd = max(float(S.CTX.get("sd", 6)), .2)
    W, H = (1080, 1920) if v else (1920, 1080)
    out = []
    for n, it in enumerate(s.get("items", [])):
        k = it["k"]
        inner = KINDS[k](it, n) if k in KINDS else PROPS[k](it)
        at = it.get("at", 0) - t0
        ent = it.get("in", "pop")
        unit = (1.8 if v else 1.2) if (k in ("man", "crowd", "fade") or k in PROPS) else 1.0   # drawings are small: scale them up
        style = [f"left:{it.get('x', W / 2)}px", f"top:{it.get('y', H / 2)}px", f"--s:{it.get('s', 1) * unit:.3f}", f"--at:{at:.3f}s",
                 f"z-index:{it.get('z', 10 + n)}"]
        anims = [f"in-{ent} .6s cubic-bezier(.2,.9,.3,1.25) var(--at) both"]
        if it.get("to"):
            dx, dy = it["to"][0] - it.get("x", 0), it["to"][1] - it.get("y", 0)
            style += [f"--dx:{dx}px", f"--dy:{dy}px"]
            anims.append(f"move {it.get('dur', 2)}s ease-in-out calc(var(--at) + {it.get('move_at', 0)}s) both")
        if it.get("out") is not None:
            anims.append(f"outx .4s ease-in {it['out'] - t0:.3f}s both")
        if it.get("loop"):
            anims.append(f"{it['loop']} {it.get('loop_d', 2)}s ease-in-out {-(t0 % 7):.3f}s infinite")
        flip = " flip" if it.get("flip") else ""
        out.append(f"<div class='it{flip}' style='{';'.join(style)};animation:{', '.join(anims)}'><div class='inn'>{inner}</div></div>")
    title = ""
    if s.get("title"):
        my = f"<div class='tmy'>{e(s['title_my'])}</div>" if s.get("title_my") else ""
        tag = f"<div class='ttag'>{e(s['tag'])}</div>" if s.get("tag") else ""
        title = f"<div class='ttl'>{tag}<div class='tl'>{_rich(s['title'])}</div>{my}</div>"
    split = ""
    if s.get("split"):
        sp = s["split"]
        split = ("<div class='half hl'></div><div class='half hr'></div><div class='mid'></div>"
                 f"<div class='shead sh0' style='--at:{sp.get('at', .3) - t0:.2f}s'><b>{e(sp['left'])}</b><i>{e(sp.get('left_my', ''))}</i></div>"
                 f"<div class='shead sh1' style='--at:{sp.get('at', .3) + .2 - t0:.2f}s'><b>{e(sp['right'])}</b><i>{e(sp.get('right_my', ''))}</i></div>")
    bg = {"sky": "linear-gradient(180deg,#bfe6ff 0%,#e9f6ff 45%,#fbf5ea 70%)", "dusk": "linear-gradient(180deg,#ffd9b0 0%,#ffeede 50%,#fbf5ea 75%)",
          "paper": "#fbf5ea", "night": "linear-gradient(180deg,#2b2d52 0%,#4a4470 55%,#7a6a8a 100%)"}[s.get("sky", "paper")]
    ground = f"<div class='ground' style='top:{s.get('ground', 1110 if v else 900)}px'></div>" if s.get("ground", True) is not False else ""
    css = f"""<style>
.stage2 {{ position:absolute; inset:0; background:{bg}; overflow:hidden; font-family:Fredoka,MM,sans-serif; color:{INK}; }}
.paper {{ position:absolute; inset:0; background-image:radial-gradient(rgba(34,32,42,.07) 1.6px, transparent 1.8px); background-size:34px 34px; }}
.cam {{ position:absolute; inset:0; transform-origin:50% 45%; animation: cam {sd:.2f}s linear {-t0:.3f}s both; }}
@keyframes cam {{ from {{ transform:scale(1); }} to {{ transform:scale({s.get('zoom', 1.06)}) translateY(-8px); }} }}
.ground {{ position:absolute; left:-40px; right:-40px; height:12px; background:{INK}; border-radius:6px; transform:rotate(-.4deg); }}
.ground::after {{ content:''; position:absolute; left:0; right:0; top:12px; height:900px; background:{s.get('soil', '#efe3cc')}; }}
.it {{ position:absolute; transform:translate(-50%,-100%) scale(var(--s)); transform-origin:50% 100%; }}
.it.flip .inn {{ transform:scaleX(-1); }}
.it.flip .inn .bub, .it.flip .inn .sign, .it.flip .inn text {{ transform:scaleX(-1); }}
@keyframes in-pop {{ from {{ opacity:0; transform:translate(-50%,-100%) scale(calc(var(--s) * .2)); }} }}
@keyframes in-drop {{ from {{ opacity:0; transform:translate(-50%,-180%) scale(var(--s)); }} }}
@keyframes in-left {{ from {{ opacity:0; transform:translate(-260%,-100%) scale(var(--s)); }} }}
@keyframes in-right {{ from {{ opacity:0; transform:translate(160%,-100%) scale(var(--s)); }} }}
@keyframes in-rise {{ from {{ opacity:0; transform:translate(-50%,-40%) scale(var(--s)); }} }}
@keyframes in-fade {{ from {{ opacity:0; }} }}
@keyframes in-none {{ from {{ opacity:1; }} }}
@keyframes move {{ to {{ translate:var(--dx) var(--dy); }} }}
@keyframes outx {{ to {{ opacity:0; scale:.6; }} }}
@keyframes float {{ 50% {{ translate:0 -14px; }} }}
@keyframes sway {{ 50% {{ rotate:4deg; }} }}
@keyframes pulse {{ 50% {{ scale:1.08; }} }}
@keyframes shake {{ 20%,60% {{ translate:-8px 0; }} 40%,80% {{ translate:8px 0; }} }}
@keyframes drift {{ to {{ translate:120px 0; }} }}
.lim {{ transform:rotate(var(--r)); }}
.armwave {{ animation: armwave .7s ease-in-out infinite alternate; animation-delay:{-(t0 % 7):.3f}s; }}
@keyframes armwave {{ from {{ transform:rotate(calc(var(--r) - 20deg)); }} to {{ transform:rotate(calc(var(--r) + 20deg)); }} }}
.armswing {{ animation: sw1 .55s ease-in-out infinite alternate; animation-delay:{-(t0 % 7):.3f}s; }}
.armswing2 {{ animation: sw2 .55s ease-in-out infinite alternate; animation-delay:{-(t0 % 7):.3f}s; }}
.legswing {{ animation: sw2 .55s ease-in-out infinite alternate; animation-delay:{-(t0 % 7):.3f}s; }}
.legswing2 {{ animation: sw1 .55s ease-in-out infinite alternate; animation-delay:{-(t0 % 7):.3f}s; }}
@keyframes sw1 {{ from {{ transform:rotate(-26deg); }} to {{ transform:rotate(26deg); }} }}
@keyframes sw2 {{ from {{ transform:rotate(26deg); }} to {{ transform:rotate(-26deg); }} }}
.cheerbob {{ animation: cb .45s ease-in-out infinite alternate; animation-delay:{-(t0 % 7):.3f}s; }}
@keyframes cb {{ from {{ transform:rotate(calc(var(--r) - 12deg)); }} to {{ transform:rotate(calc(var(--r) + 8deg)); }} }}
.bob {{ animation: bob 2.4s ease-in-out infinite; animation-delay:calc({-(t0 % 7):.3f}s - var(--bd)); }}
@keyframes bob {{ 50% {{ transform:translateY(-4px) rotate(.6deg); }} }}
.spin {{ transform-origin:85px 85px; animation: spin 12s linear infinite; animation-delay:{-(t0 % 12):.3f}s; }}
@keyframes spin {{ to {{ transform:rotate(360deg); }} }}
.wave {{ transform-origin:22px 44px; animation: fw 1.2s ease-in-out infinite alternate; animation-delay:{-(t0 % 7):.3f}s; }}
@keyframes fw {{ to {{ transform:skewY(-6deg) scaleX(.94); }} }}
.tilt {{ transform-origin:80px 40px; animation: tilt 3s ease-in-out infinite alternate; animation-delay:{-(t0 % 6):.3f}s; }}
@keyframes tilt {{ from {{ transform:rotate(-7deg); }} to {{ transform:rotate(7deg); }} }}
.slot {{ animation: slot 1.6s ease-in infinite; animation-delay:{-(t0 % 8):.3f}s; }}
@keyframes slot {{ 0% {{ transform:translateY(-30px); opacity:0; }} 20% {{ opacity:1; }} 80% {{ transform:translateY(40px); opacity:1; }} 100% {{ transform:translateY(40px); opacity:0; }} }}
.crowd {{ display:flex; align-items:flex-end; }}
.crowd .cm {{ animation: in-cm .5s cubic-bezier(.2,.9,.3,1.3) calc(var(--at) + var(--i) * .12s) both; }}
@keyframes in-cm {{ from {{ opacity:0; transform:translateY(60px); }} }}
.bub {{ position:relative; background:#fff; border:5px solid {INK}; border-radius:36px; padding:18px 30px 20px; font-family:Fredoka,MM,sans-serif; font-weight:700;
  line-height:1.15; text-align:center; box-shadow:8px 8px 0 rgba(34,32,42,.15); }}
.bub em {{ font-style:normal; color:#ef4b5a; }}
.bub i {{ display:block; font-style:normal; font-family:MMS,MM,serif; font-weight:900; font-size:.62em; line-height:1.7; color:#6d6676; }}
.bub::after {{ content:''; position:absolute; bottom:-30px; width:36px; height:36px; background:#fff; border-right:5px solid {INK}; border-bottom:5px solid {INK}; }}
.bub-right::after {{ left:30%; transform:skewX(30deg) rotate(45deg); }}
.bub-left::after {{ right:30%; transform:skewX(-30deg) rotate(45deg); }}
.sign {{ display:flex; flex-direction:column; align-items:center; }}
.sbd {{ border:5px solid {INK}; border-radius:12px; padding:10px 24px; font-family:Lilita,Fredoka,sans-serif; line-height:1.05; text-align:center; }}
.sbd em {{ font-style:normal; color:#ef4b5a; }}
.spole {{ width:12px; height:120px; background:#9a6b3f; border:4px solid {INK}; border-top:none; }}
.note {{ font-family:Caveat,Fredoka,cursive; font-weight:700; line-height:1; white-space:nowrap; }}
.note em {{ font-style:normal; color:#ef4b5a; }}
.chip {{ border:5px solid {INK}; border-radius:50px; padding:10px 30px 12px; text-align:center; box-shadow:6px 6px 0 rgba(34,32,42,.18); white-space:nowrap; }}
.chip b {{ display:block; font-family:Lilita,Fredoka,sans-serif; font-weight:400; font-size:46px; line-height:1.05; }}
.chip b em {{ font-style:normal; color:#fff; }}
.chip i {{ display:block; font-style:normal; font-family:MMS,MM,serif; font-weight:900; font-size:28px; line-height:1.7; }}
.fadeaway {{ animation: fadeaway 2.6s ease-in both; animation-delay:calc(var(--at) + var(--fa)); }}
@keyframes fadeaway {{ to {{ opacity:.05; filter:blur(6px) grayscale(1); transform:translateY(-30px); }} }}
.ttl {{ position:absolute; left:40px; right:40px; top:{s.get('title_y', (182 if s.get('split') else 196) if v else 60)}px; text-align:center; z-index:80;
  animation: tdrop .6s cubic-bezier(.2,.9,.3,1.3) {-t0:.3f}s both; }}
@keyframes tdrop {{ from {{ opacity:0; transform:translateY(-60px) rotate(-3deg); }} }}
.ttag {{ display:inline-block; font-family:Caveat,cursive; font-weight:700; font-size:54px; color:#ef4b5a; transform:rotate(-3deg); }}
.tl {{ font-family:Lilita,Fredoka,sans-serif; font-size:{s.get('title_size', 104 if v else 92)}px; line-height:1; color:{INK}; text-transform:uppercase; }}
.tl em {{ font-style:normal; color:#fff; background:#ef4b5a; padding:0 14px; border-radius:10px; display:inline-block; transform:rotate(-2deg); }}
.tmy {{ font-family:MMS,MM,serif; font-weight:900; font-size:{s.get('title_my_size', 48 if v else 44)}px; line-height:1.75; color:#6d6676; }}
.half {{ position:absolute; top:{s.get('split_top', 478)}px; height:{s.get('split_h', 730)}px; width:50%; }}
.hl {{ left:0; background:rgba(59,125,224,.10); }} .hr {{ right:0; background:rgba(32,169,130,.12); }}
.mid {{ position:absolute; left:50%; top:{s.get('split_top', 478)}px; height:{s.get('split_h', 730)}px; width:0; border-left:6px dashed {INK}; opacity:.5; }}
.shead {{ position:absolute; top:{s.get('split_top', 478) + 20}px; width:500px; text-align:center; animation: in-head .5s cubic-bezier(.2,.9,.3,1.3) var(--at) both; z-index:70; }}
.sh0 {{ left:20px; }} .sh1 {{ right:20px; }}
.shead b {{ display:inline-block; font-family:Lilita,Fredoka,sans-serif; font-weight:400; font-size:50px; color:#fff; padding:4px 22px 6px; border:5px solid {INK};
  border-radius:16px; box-shadow:5px 5px 0 rgba(34,32,42,.2); }}
.sh0 b {{ background:#3b7de0; }} .sh1 b {{ background:#20a982; }}
.shead i {{ display:block; font-style:normal; font-family:MMS,MM,serif; font-weight:900; font-size:32px; line-height:1.8; color:{INK}; }}
@keyframes in-head {{ from {{ opacity:0; transform:translateY(-40px); }} }}
</style>"""
    if any(it.get("k") in ("mule", "stone", "phone") for it in s.get("items", [])):
        css += PROP_CSS
    if any(it.get("k") == "poppy" for it in s.get("items", [])):
        css += ("<style>.pgrow { transform-origin:60px 216px; animation: pgrow 1.2s cubic-bezier(.2,.8,.2,1) var(--at) both; }"
                "@keyframes pgrow { from { transform:scaleY(.05); } } .pflower { transform-origin:62px 60px; animation: psway 3s ease-in-out infinite;"
                f" animation-delay:{-(t0 % 6):.3f}s; }} @keyframes psway {{ 50% {{ transform:rotate(5deg); }} }}</style>")
    if s.get("paper"):   # G13 paper fold: the doodle world opens from cream paper and folds back to it at the end
        css += (f"<style>.fade {{ background:#FBF5EA !important; }} .pexit {{ position:absolute; inset:0; z-index:79; background:#FBF5EA; "
                f"opacity:0; animation: pexit .45s ease-in {sd - .45 - t0:.3f}s both; }} @keyframes pexit {{ from {{ opacity:0; }} to {{ opacity:1; }} }}</style>"
                "<div class='pexit'></div>")
    if s.get("accent"):   # ep18 (opt-in): the doodle's red highlight in another colour (no red in that film)
        css = css.replace("#ef4b5a", s["accent"])
    return (css + "<div class='stage2'><div class='paper'></div><div class='cam'>" + split + ground + "".join(out) + "</div>" + title + "</div>")


S.scene_stick = scene_stick
