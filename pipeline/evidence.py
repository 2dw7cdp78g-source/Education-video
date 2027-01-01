"""Research credibility on screen: evidence tags, source lines and reconstruction labels.

Episode keys (all optional; see pipeline/PACKAGE.md):
  scene["evidence"]        "ESTABLISHED" | "DISPUTED" | "OPINION" | "ESTIMATE" | "ATTRIBUTED" | "LEGEND" | "RECONSTRUCTION",
                           optionally with a qualifier: "ESTABLISHED (official)" -> pill ESTABLISHED + "official"
  scene["source"]          short source line, e.g. "Global Witness, 2015" (shown as "Source: Global Witness, 2015";
                           a line that already starts with a label, e.g. "Map: RBS" or "Photo: ...", is shown as written)
  scene["reconstruction"]  "ai" -> burned-in "AI reconstruction" label, "illustration" -> "Illustration",
                           for the whole time the scene is on screen. Also allowed on scene["bg"] (the photo) and on
                           each shot of a "reel" scene (the label then shows exactly while that shot is on screen).
  line["evidence"], line["source"]   change the tag / source line from the start of that narration line
                           (set to null to clear it). Scene times come from the build (CTX["line_t"]).
  scene["evidence_pos"]    override where the rail sits: "left" (vertical default), "right", "top" (vertical),
                           "top-right" (16:9 default), "top-left" (16:9). Vertical stick scenes default to "top", one
                           row under the title (scenes.py works out evidence_top), so the rail never sits on the figures.

The tags, source line and label are drawn together in one "evidence rail" that never overlaps the subtitles, the
corner logo or the centre watermark:
  16:9  top-right, in one row just left of the logo (y 34-90 px), above every scene title;
  9:16  a narrow column on the left, beside the watermark (x 34-300, from y 740), above the subtitles.

The build fails (SystemExit) if something is marked as a reconstruction but its label is missing from the HTML, and
render.js fails the render if the label is not visible (in frame, opaque, not covered) on the frames it samples.
"""
import html
import math

e = lambda s: html.escape(str(s or ""))

# tag -> (fill, text colour). Bright fills with dark text read best at phone size.
TAGS = {
    "ESTABLISHED": ("#22c493", "#04231a"),
    "DISPUTED": ("#ff9a2e", "#2a1300"),
    "OPINION": ("#b48cff", "#1a0f2e"),
    "ESTIMATE": ("#5aa8ff", "#04172e"),
    "ATTRIBUTED": ("#b8c2cc", "#121820"),   # reported by a named source, not independently verified (BLUEPRINT §5)
    "LEGEND": ("#ff7ab8", "#2e0718"),
    "RECONSTRUCTION": ("#ece6da", "#151018"),
    # episode 19 (owner's rule: measured / suspected / unknown). New words only: older episodes never use them.
    "MEASURED": ("#2fd4c4", "#032421"),     # a test result from a named tester and date (it says what, not where from)
    "UNCERTAIN": ("#ffd166", "#2a2000"),    # not known yet, or not proven either way
}
RECON = {"ai": "AI reconstruction", "illustration": "Illustration",
         "example": "Example image"}   # ep19 (opt-in): a real photo that stands for the kind of place, not the exact place

# where the rail sits (px); the 16:9 logo is 104 px at 22 px from the top-right corner, the 9:16 logo 96 px at 18 px
RAIL_V_TOP = 740


def parse_tag(tag):
    """'ESTABLISHED (official)' -> ('ESTABLISHED', 'official'). Unknown tags stop the build (catches typos)."""
    if not tag:
        return None, ""
    t = str(tag).strip()
    word, _, rest = t.partition(" ")
    word = word.upper().strip(",;:")
    if word not in TAGS:
        raise SystemExit(f"Unknown evidence tag {tag!r}. Use one of: {', '.join(TAGS)} (optionally with a qualifier, "
                         "e.g. 'ESTABLISHED (official)').")
    return word, rest.strip().strip("()").strip()


def recon_label(val):
    if not val:
        return None
    if val is True:
        raise SystemExit("reconstruction: say which label, \"ai\" (AI reconstruction) or \"illustration\".")
    k = str(val).strip().lower()
    if k in RECON:
        return RECON[k]
    if k in ("ai reconstruction", "reconstruction"):
        return RECON["ai"]
    raise SystemExit(f"Unknown reconstruction value {val!r}: use \"ai\", \"illustration\" or \"example\".")


def source_text(src):
    if not src:
        return ""
    s = str(src).strip()
    head = s.split(":", 1)[0]
    if ":" in s and len(head) <= 14 and " " not in head.strip():   # "Map: RBS", "Photo: Arezarni", "Sources: ..."
        return s
    return "Source: " + s


def tag_html(tag, qual="", cls="evtag", style=""):
    word, q = parse_tag(tag) if qual == "" else (tag, qual)
    if not word:
        return ""
    fill, ink = TAGS[word]
    qh = f"<em>{e(q)}</em>" if q else ""
    return f"<span class='{cls}' style='{style}--c:{fill};--k:{ink}'><i></i>{word}{qh}</span>"


def recon_html(label, cls="evrecon"):
    return f"<span class='{cls}' data-recon='1'>{e(label)}</span>"


def _has_any(scene):
    if scene.get("evidence") or scene.get("reconstruction") or (scene.get("bg") or {}).get("reconstruction"):
        return True
    if any(("evidence" in l or "source" in l) for l in scene.get("lines", [])):
        return True
    return any(isinstance(sh, dict) and (sh.get("reconstruction") or any(p.get("reconstruction") for p in sh.get("pair", [])))
               for sh in scene.get("shots", []) or [])


def wants_rail(scene, style_on):
    """Use the evidence rail for this scene? Always when it has a tag, a label or per-line tags; for a plain "source"
    only when the episode opts in ("evidence_style": "rail"), so older episodes keep their original look."""
    if scene.get("type") in ("endcard",):
        return False
    return _has_any(scene) or (style_on and bool(scene.get("source")))


# ---------------------------------------------------------------- timeline (scene seconds)
def _shot_windows(scene, sd):
    """For a reel scene: [(start, end, label)] while each flagged shot is on screen (a shot stays visible about 0.5 s
    into the next one while that one slides in, so its label stays that long too)."""
    shots = scene.get("shots") or []
    if scene.get("type") != "reel" or not shots:
        return []
    wts = [float(sh.get("w", 1)) for sh in shots]
    tot = sum(wts)
    starts = [sd * sum(wts[:i]) / tot for i in range(len(shots))]
    if any("at" in sh for sh in shots):   # explicit cut times, exactly as motion.scene_reel uses them
        starts = [float(sh.get("at", starts[i])) if i else 0.0 for i, sh in enumerate(shots)]
    starts = starts + [sd]
    out = []
    for i, sh in enumerate(shots):
        lab = recon_label(sh.get("reconstruction"))
        if sh.get("pair"):
            labs = [recon_label(p.get("reconstruction")) for p in sh["pair"]]
            lab = lab or next((x for x in labs if x), None)
        if lab:
            out.append((starts[i], min(sd, starts[i + 1] + (0.55 if i + 1 < len(shots) else 0)), lab))
    return out


def timeline(scene, sd, line_t=None):
    """[(a, b, recon_label, tag, qualifier, source)] covering the scene, in scene seconds, merged where equal."""
    sd = max(float(sd), 0.05)
    base_recon = recon_label(scene.get("reconstruction")) or recon_label((scene.get("bg") or {}).get("reconstruction"))
    lines = scene.get("lines", [])
    lt = list(line_t or [])
    # line-level changes: (time, key, value)
    changes = []
    for j, l in enumerate(lines):
        t = lt[j] if j < len(lt) else None
        if t is None:
            if j == 0:
                t = 0.0
            elif "evidence" in l or "source" in l:
                t = sd * j / max(1, len(lines))   # no timing (stills, previews): spread lines evenly
            else:
                continue
        if "evidence" in l:
            changes.append((max(0.0, t), "evidence", l["evidence"]))
        if "source" in l:
            changes.append((max(0.0, t), "source", l["source"]))
    shots = _shot_windows(scene, sd)
    pts = sorted({0.0, sd} | {round(c[0], 3) for c in changes if c[0] < sd} | {round(x, 3) for a, b, _ in shots for x in (a, b) if x < sd})
    out = []
    for a, b in zip(pts, pts[1:]):
        if b - a < 1e-3:
            continue
        mid = (a + b) / 2
        ev, src = scene.get("evidence"), scene.get("source")
        for t, k, v in sorted(changes, key=lambda c: c[0]):
            if t <= mid:
                if k == "evidence":
                    ev = v
                else:
                    src = v
        rec = base_recon or next((lab for x, y, lab in shots if x <= mid < y), None)
        tag, qual = parse_tag(ev)
        st = (rec, tag, qual, src or "")
        if out and out[-1][2:] == st:
            out[-1] = (out[-1][0], b, *st)
        else:
            out.append((a, b, *st))
    return [x for x in out if any(x[2:5]) or x[5]]


def recon_windows(scene, sd, line_t=None):
    """Scene-time windows in which a reconstruction label must be visible."""
    return [(a, b) for a, b, rec, *_ in timeline(scene, sd, line_t) if rec]


def expected_labels(scene):
    """How many separate things in this scene are marked as reconstructions (the scene / its photo count as one)."""
    n = 1 if (scene.get("reconstruction") or (scene.get("bg") or {}).get("reconstruction")) else 0
    for sh in scene.get("shots", []) or []:
        if isinstance(sh, dict) and (sh.get("reconstruction") or any(p.get("reconstruction") for p in sh.get("pair", []))):
            n += 1
    return n


def flagged_unsupported(scene):
    """Paths of reconstruction flags in places the renderer cannot label (anything but the scene, its bg, reel shots)."""
    bad = []

    def walk(o, path):
        if isinstance(o, dict):
            for k, v in o.items():
                if k == "reconstruction" and v and path not in ("", "bg") and not path.startswith("shots"):
                    bad.append(path or "scene")
                walk(v, f"{path}.{k}" if path else k)
        elif isinstance(o, list):
            for i, v in enumerate(o):
                walk(v, f"{path}[{i}]")
    walk({k: v for k, v in scene.items() if k not in ("lines",)}, "")
    return bad


# ---------------------------------------------------------------- HTML
# display fonts used by the bar chart and the still images, whatever the episode theme
def fonts_css():
    from scenes import FONTS
    return (f"@font-face {{ font-family: Anton; src: url('file://{FONTS}/anton-latin-400-normal.woff2'); }}"
            f"@font-face {{ font-family: Playfair; src: url('file://{FONTS}/playfair-display-latin-700-italic.woff2'); font-style: italic; font-weight: 700; }}"
            f"@font-face {{ font-family: Playfair; src: url('file://{FONTS}/playfair-display-latin-600-normal.woff2'); font-weight: 600; }}"
            f"@font-face {{ font-family: MMS; src: url('file://{FONTS}/noto-serif-myanmar-myanmar-700-normal.woff2'); font-weight: 700; }}")


def css(v):
    """Rail styles. Sizes are for phone reading: 16:9 is shown about 0.45x on a phone held sideways, 9:16 about 0.36x."""
    fs_tag, fs_src, fs_rec = (30, 28, 30) if v else (27, 26, 27)
    return f"""
.evrail {{ position:absolute; z-index:80; display:flex; gap:10px; opacity:0;
  animation: evon 1s step-start var(--a) both, evoff 1s step-start var(--b) forwards; }}
.evrail.h {{ top:34px; right:150px; flex-direction:row; align-items:center; justify-content:flex-end; max-width:1180px; flex-wrap:wrap; }}
.evrail.hl {{ top:34px; left:64px; right:auto; justify-content:flex-start; }}
.evrail.vl {{ left:34px; top:var(--top); width:280px; flex-direction:column; align-items:flex-start; }}
.evrail.vr {{ right:34px; top:var(--top); width:280px; flex-direction:column; align-items:flex-end; text-align:right; }}
.evrail.vt {{ left:40px; right:150px; top:132px; flex-direction:row; flex-wrap:wrap; align-items:center; }}
.evrail.vt .evsrc {{ max-width:620px; }}
@keyframes evon {{ from {{ opacity:0; }} to {{ opacity:1; }} }}   /* step-start: fully on from the first frame of --a */
@keyframes evoff {{ from {{ opacity:1; }} to {{ opacity:0; }} }}
.evrail > .evnew {{ animation: evin .35s cubic-bezier(.2,.9,.3,1.2) var(--a) both; }}
@keyframes evin {{ from {{ transform:translateY(-14px); opacity:0; }} }}
.evtag {{ display:inline-flex; align-items:center; gap:10px; background:var(--c); color:var(--k); font-family:Inter,sans-serif; font-weight:800;
  font-size:{fs_tag}px; line-height:1; letter-spacing:.07em; padding:9px 18px 9px 14px; border-radius:40px; white-space:nowrap;
  box-shadow:0 4px 18px rgba(0,0,0,.45); }}
.evtag i {{ width:{fs_tag * .42:.0f}px; height:{fs_tag * .42:.0f}px; border-radius:50%; background:var(--k); opacity:.85; flex:none; }}
.evtag em {{ font-style:normal; font-weight:700; letter-spacing:.02em; text-transform:none; opacity:.85; font-size:.82em; }}
.evrecon {{ display:inline-block; background:rgba(10,10,12,.86); color:#fff; font-family:Inter,sans-serif; font-weight:800; font-size:{fs_rec}px;
  line-height:1; letter-spacing:.05em; text-transform:uppercase; padding:9px 16px; border:3px dashed rgba(255,255,255,.92); border-radius:10px;
  white-space:nowrap; box-shadow:0 4px 18px rgba(0,0,0,.5); }}
.evrail.vl .evtag, .evrail.vr .evtag {{ font-size:26px; max-width:280px; flex-wrap:wrap; row-gap:4px; border-radius:22px; white-space:normal; }}
.evrail.vl .evrecon, .evrail.vr .evrecon {{ font-size:27px; max-width:280px; white-space:normal; line-height:1.12; }}
.evsrc {{ display:inline-block; background:rgba(10,10,12,.72); color:#fff; font-family:Inter,sans-serif; font-weight:600; font-size:{fs_src}px;
  line-height:1.25; padding:7px 14px 8px; border-radius:8px; text-shadow:0 1px 3px rgba(0,0,0,.8); max-width:{'280px' if v else '520px'}; }}
"""


def rail_html(scene, v, ctx):
    """The rail(s) for one rendered segment: one block per stretch of the scene where the label/tag/source is the
    same; blocks switch instantly (a label never blinks out), and a newly changed tag or source slides in."""
    t0, sd = float(ctx.get("t0", 0)), max(float(ctx.get("sd", 6)), 0.1)
    tl = timeline(scene, sd, ctx.get("line_t"))
    if not tl:
        return ""
    pos = scene.get("evidence_pos") or ("left" if v else "top-right")
    cls = {"left": "vl", "right": "vr", "top": "vt", "top-right": "h", "top-left": "h hl"}.get(pos, "vl" if v else "h")
    if v and cls.startswith("h"):
        cls = "vt"
    if not v and cls in ("vl", "vr", "vt"):
        cls = "h"
    top = scene.get("evidence_top", RAIL_V_TOP)
    htop = f"top:{int(scene['evidence_top'])}px;" if (cls.startswith("h") or cls == "vt") and scene.get("evidence_top") else ""
    out, prev = [], (None, None, None, None)
    for a, b, rec, tag, qual, src in tl:
        last = b >= sd - 1e-3
        kids = []
        if rec:
            kids.append(recon_html(rec))
        if tag:
            new = " evnew" if (tag, qual) != (prev[1], prev[2]) and (a > 0 or ctx.get("enter")) else ""
            kids.append(tag_html(tag, qual, cls=f"evtag{new}"))
        if src:
            new = " evnew" if src != prev[3] and (a > 0 or ctx.get("enter")) else ""
            sw = f" style='max-width:{int(scene['evidence_src_w'])}px'" if scene.get("evidence_src_w") else ""   # opt-in (ep17 Shorts)
            kids.append(f"<span class='evsrc{new}'{sw}>{e(source_text(src))}</span>")
        prev = (rec, tag, qual, src)
        b_css = f"{(b - t0):.3f}s" if not last else "99999s"
        # on 0.03 s early (under one frame): at exactly --a a step animation has not switched yet
        out.append(f"<div class='evrail {cls}' style='{htop}--a:{(a - t0 - 0.03):.3f}s;--b:{b_css};--top:{top}px'>{''.join(kids)}</div>")
    return f"<style>{css(v)}</style>" + "".join(out)


def check_scene_html(scene, html_text, where):
    """Stop the build if a reconstruction flag cannot be shown."""
    bad = flagged_unsupported(scene)
    if bad:
        raise SystemExit(f"{where}: 'reconstruction' is set on {', '.join(bad)}, where the renderer cannot burn in a label. "
                         "Put it on the scene, on its 'bg' photo, or on a reel shot.")
    need = expected_labels(scene)
    if need and html_text.count("data-recon=") < 1:
        raise SystemExit(f"{where}: marked as a reconstruction, but the 'AI reconstruction' / 'Illustration' label did not "
                         "render. Refusing to build (BRAND: reconstructions are always labelled).")
