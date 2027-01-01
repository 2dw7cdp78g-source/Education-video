"""Timed overlays for any scene (VISUALS gap G1) and the photo caption chip (G12).

Scene keys
  overlays: [{kind, text, at, out, pos | x/y, size, color, tag, w}]
      kind  "text"    big Lilita line ("*word*" is highlighted in the theme's key colour)
            "chip"    Fredoka pill on a dark panel (labels such as "NEPHRITE", "COMING UP")
            "note"    small Fredoka line, no panel (schematic notes, "not to scale")
            "tag"     an evidence pill (evidence.TAGS) with optional text beside it
            "caption" the photo caption chip (place · date · Photo: author / licence), bottom-left above the subtitles
            "img"     a framed inset photo: src (absolute path), w, h (px), pos (object-position), caption
            "ring"    a thin circle (x, y = centre, r = radius) to point at something in a photo
            "stamp"   a rotated stamp ("delisted", "suspended")
      at / out   seconds from the scene start (the build resolves "@phrase" cues to seconds, see build.resolve_cues);
                 no "out" = until the scene ends
      pos   preset: "title" (top-left title zone), "center", "low" (above the caption band), "right" (right column),
            "top" (under the evidence rail); or x / y in px (left / top of the box) for the frame
      size  font size in px; color: theme colour name or CSS colour; w: max width in px
  caption: "text" (or {text, at, out}) on a scene: one caption chip for the photo background (replaces the old
           bottom-right credit, which sits under the subtitles in 16:9)
  Reel shots take "caption" too (shown with the shot).

Safe zones (VISUALS §2.5): nothing here enters the subtitle band (16:9 y > 760; 9:16 y 1230-1700), the logo corner or
the centre watermark's small-text area; presets are placed accordingly.
"""
import re

import scenes as S

e = S.e

# caption chip: 16:9 x 64, y 670-720; 9:16 y 1140-1190 (VISUALS §2.5)
CAP_H = {"top": 668, "left": 64, "max": 1180}
CAP_V = {"top": 1138, "left": 40, "max": 1000}

PRESETS_H = {"title": (64, 96), "center": (None, 330), "low": (64, 560), "right": (1180, 300), "top": (64, 34),
             "mid": (64, 300)}
PRESETS_V = {"title": (None, 230), "center": (None, 600), "low": (None, 1040), "right": (600, 600), "top": (None, 230),
             "mid": (None, 440)}


def rich(text):
    """*word* -> highlighted span; | -> line break."""
    parts = re.split(r"(\*[^*]+\*)", text)
    out = "".join(f"<b>{e(p[1:-1])}</b>" if p.startswith("*") and p.endswith("*") else e(p) for p in parts)
    return out.replace("|", "<br>")


def _col(c, default):
    if not c:
        return default
    return S.COLORS.get(c, c)


def _timing(o, t0):
    a = float(o.get("at", 0) or 0) - t0
    b = o.get("out")
    b = 99999 if b is None else float(b) - t0
    return f"--oa:{a:.3f}s;--ob:{b:.3f}s"


def caption_html(text, v, extra=""):
    C = CAP_V if v else CAP_H
    pos = (f"left:{C['left']}px;right:{C['left']}px;top:{C['top']}px;justify-content:center" if v else
           f"left:{C['left']}px;top:{C['top']}px;max-width:{C['max'] - C['left']}px")
    return f"<div class='ovcap' style='{pos};{extra}'><span>{e(text)}</span></div>"


def css(v):
    C = S.COLORS
    return f"""<style>
.ov {{ position:absolute; z-index:70; opacity:0; animation: ovin .5s cubic-bezier(.2,.8,.2,1) var(--oa) both, ovout .4s ease var(--ob) forwards; }}
@keyframes ovin {{ from {{ opacity:0; transform:translateY(18px); }} to {{ opacity:1; transform:none; }} }}
@keyframes ovout {{ from {{ opacity:1; }} to {{ opacity:0; }} }}
.ov.ovc {{ left:0; right:0; text-align:center; display:flex; justify-content:center; }}
.ovtext {{ font-family:Lilita,InterDisplay,Inter,MM,sans-serif; line-height:1.02; color:#fff;
  text-shadow:0 6px 30px rgba(0,0,0,.8), 0 2px 4px rgba(0,0,0,.6); }}
.ovtext b, .ovchip b, .ovnote b {{ font-weight:inherit; color:{C['gold']}; }}
.ovchip {{ font-family:Fredoka,Inter,MM,sans-serif; font-weight:700; color:#fff; background:rgba(11,20,17,.86);
  border:2px solid rgba(255,255,255,.16); border-left:6px solid {C['gold']}; border-radius:14px; padding:8px 22px 10px; line-height:1.2;
  box-shadow:0 10px 30px rgba(0,0,0,.4); }}
.ovnote {{ font-family:Fredoka,Inter,MM,sans-serif; font-weight:700; color:#e8ece9; line-height:1.25;
  text-shadow:0 2px 10px rgba(0,0,0,.95), 0 0 2px rgba(0,0,0,.9); }}
.ovtag {{ display:flex; align-items:center; gap:14px; flex-wrap:wrap; }}
.ovtag .ovnote {{ font-size:inherit; }}
.ovring {{ border-radius:50%; border:4px solid #fff; box-shadow:0 0 0 3px rgba(0,0,0,.45), 0 0 24px rgba(255,255,255,.4); }}
.ovstamp {{ font-family:Lilita,Inter,sans-serif; text-transform:uppercase; letter-spacing:.06em; color:{C.get('red', '#E5484D')};
  border:6px solid currentColor; border-radius:12px; padding:4px 26px; transform:rotate(-8deg); background:rgba(11,20,17,.55); }}
.ovcap {{ position:absolute; z-index:72; display:flex; }}
.ovcap span {{ font-family:Fredoka,Inter,MM,sans-serif; font-weight:700; font-size:{24 if v else 22}px; line-height:1.25; color:#f4f1ea;
  background:rgba(11,20,17,.82); border-radius:10px; padding:6px 16px 7px; box-shadow:0 6px 20px rgba(0,0,0,.35); }}
</style>"""


NATIVE_CAPTION = {"map", "image", "phone", "shot"}


def overlays_html(scene, v, ctx):
    items = scene.get("overlays") or []
    cap = scene.get("caption")
    if scene.get("type") in NATIVE_CAPTION:   # these scene types already print their own "caption" text
        cap = None
    if not items and not cap:
        return ""
    t0 = float(ctx.get("t0", 0))
    out = [css(v)]
    if cap:
        c = cap if isinstance(cap, dict) else {"text": cap}
        out.append(caption_html(c["text"], v, _timing(c, t0) + ";opacity:0;animation:ovin .5s ease var(--oa) both, ovout .4s ease var(--ob) forwards"))
    P = PRESETS_V if v else PRESETS_H
    for o in items:
        kind = o.get("kind", "chip")
        x, y = (o.get("x"), o.get("y"))
        if x is None and y is None:
            x, y = P.get(o.get("pos", "low"), P["low"])
        style = _timing(o, t0)
        cls = "ov"
        if x is None:
            cls += " ovc"
        else:
            style += f";left:{x}px"
        if y is not None:
            style += f";top:{y}px"
        w = o.get("w") or (940 if v else 1150)
        col = _col(o.get("color"), "#fff")
        if kind == "text":
            size = o.get("size", 96 if v else 84)
            inner = f"<div class='ovtext' style='font-size:{size}px;max-width:{w}px;color:{col}'>{rich(o['text'])}</div>"
        elif kind == "note":
            size = o.get("size", 34 if v else 30)
            inner = f"<div class='ovnote' style='font-size:{size}px;max-width:{w}px;color:{_col(o.get('color'), '#e8ece9')}'>{rich(o['text'])}</div>"
        elif kind == "tag":
            import evidence as EV
            size = o.get("size", 30 if v else 26)
            tag, qual = EV.parse_tag(o["tag"])
            note = f"<div class='ovnote'>{rich(o['text'])}</div>" if o.get("text") else ""
            inner = f"<div class='ovtag' style='font-size:{size}px;max-width:{w}px'>{EV.tag_html(tag, qual)}{note}</div>"
        elif kind == "caption":
            out.append(caption_html(o["text"], v, style + ";opacity:0;animation:ovin .5s ease var(--oa) both, ovout .4s ease var(--ob) forwards"))
            continue
        elif kind == "ring":
            r = o.get("r", 60)
            cls = "ov"
            style = _timing(o, t0) + f";left:{o['x'] - r}px;top:{o['y'] - r}px;width:{2 * r}px;height:{2 * r}px"
            inner = "<div class='ovring' style='width:100%;height:100%;box-sizing:border-box'></div>"
        elif kind == "black":   # full-frame black from "at" (G7: cut to black); later overlays sit on top of it
            fade = o.get("fade", .25)
            out.append(f"<div style='position:absolute;inset:0;z-index:69;background:#000;opacity:0;"
                       f"animation:ovblk {fade}s linear {float(o.get('at', 0) or 0) - t0:.3f}s forwards'></div>"
                       "<style>@keyframes ovblk { to { opacity:1; } }</style>")
            continue
        elif kind == "img" and o.get("frame") is False:   # a bare picture or icon (svg), no paper frame
            inner = (f"<img src=\"file://{o['src']}\" style='display:block;width:{o.get('w', 200)}px;"
                     f"height:{str(o['h']) + 'px' if o.get('h') else 'auto'};object-fit:contain'>")
            if o.get("label"):   # a drawing inside a scene of facts: its own burned-in "Illustration" badge, while it shows
                import evidence as EV
                lx, ly = o.get("label_at", (0, -52))
                inner = (f"<style>{EV.css(v)}</style><div style='position:relative'>{inner}<div style='position:absolute;"
                         f"left:{lx}px;top:{ly}px'>{EV.recon_html(EV.recon_label(o['label']))}</div></div>")
        elif kind == "img":   # a framed inset photo (src absolute path), w px wide; optional caption under it
            capn = (f"<div class='ovnote' style='font-size:{22 if not v else 26}px;margin-top:8px"
                    + (f";max-width:{o.get('w', 520) + 20}px" if o.get("tight") else "") + f"'>{e(o['caption'])}</div>") if o.get("caption") else ""
            tight = ";width:fit-content" if o.get("tight") else ""   # opt-in: the paper frame hugs the photo (else it runs to the right edge)
            inner = (f"<div style='background:#f4f1ea;padding:10px;border-radius:8px;box-shadow:0 20px 60px rgba(0,0,0,.6);transform:rotate({o.get('rot', -1.5)}deg){tight}'>"
                     f"<img src=\"file://{o['src']}\" style='display:block;width:{o.get('w', 520)}px;height:{o.get('h', 'auto') if isinstance(o.get('h'), str) else str(o.get('h')) + 'px' if o.get('h') else 'auto'};object-fit:cover;object-position:{o.get('pos', 'center')}'></div>{capn}")
        elif kind == "stamp":
            size = o.get("size", 64 if v else 60)
            inner = f"<div class='ovstamp' style='font-size:{size}px;color:{_col(o.get('color'), S.COLORS.get('red', '#E5484D'))}'>{e(o['text'])}</div>"
        else:  # chip
            size = o.get("size", 38 if v else 32)
            inner = f"<div class='ovchip' style='font-size:{size}px;max-width:{w}px'>{rich(o['text'])}</div>"
        if o.get("strike"):   # a red line drawn through the text (G7), at "strike_at" (default 0.5 s after it appears)
            sa = float(o.get("strike_at", float(o.get("at", 0) or 0) + .5)) - t0
            inner = (f"<div style='position:relative;display:inline-block'>{inner}<i style='position:absolute;left:-2%;right:-2%;top:52%;height:7px;"
                     f"margin-top:-3px;border-radius:4px;background:{S.COLORS.get('red', '#E5484D')};box-shadow:0 2px 8px rgba(0,0,0,.6);"
                     f"transform-origin:left;transform:rotate(-3deg);animation:ovstk .45s cubic-bezier(.5,0,.3,1) {sa:.3f}s both'></i></div>"
                     "<style>@keyframes ovstk { from { transform:rotate(-3deg) scaleX(0); } }</style>")
        out.append(f"<div class='{cls}' style='{style}'>{inner}</div>")
    return "".join(out)
