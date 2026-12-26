"""Still images for the multi-platform package (docs/FORMAT.md §2 and §4), rendered with the Playwright scene renderer
and the episode's theme colours and fonts. Every image carries a small RBS mark (pipeline/assets/logo.png) in a corner.

Episode keys (paths are relative to the episode folder; full reference with examples in pipeline/PACKAGE.md):

  "key_art":    the one shared design for the Reel cover, the YouTube thumbnail and carousel slide 1
                {"photo", "pos", "fit", "kicker", "title" ("The price of *green*": *word* is highlighted), "line",
                 "credit", "reconstruction": "ai" | "illustration", "dim"}
  "cover":      true or {overrides of key_art}            -> reel-ig-cover.jpg      1080x1920, title in the centre 1080x1440
  "thumbnail":  {"layout": "key_art", overrides}          -> thumbnail.jpg          1280x720
                (a thumbnail without "layout" keeps the original 1920x1080 renderer in scenes.thumbnail)
  "carousel":   {"series": "The price of green", "slides": [slide, ...]} -> carousel/01.jpg ...  1080x1350
                slide layouts: "cover" (key art), "fact", "map", "timeline", "numbers", "sources", "end"
  "photo_story":{"captioned": true, "size": [1080, 1350], "items": [{"photo", "caption", "date", "credit", "pos",
                 "fit", "reconstruction"}]}                -> photo-story/01.jpg ...

Any slide or photo can carry "evidence" (ESTABLISHED, DISPUTED, ...) and "source" (shown as a pill + source line),
and "reconstruction" (burned-in "AI reconstruction" / "Illustration" label; the render fails if it is not visible).
"""
import json
import math
from pathlib import Path

import evidence as EV
import scenes as S

HERE = Path(__file__).resolve().parent
LOGO = HERE / "assets" / "logo.png"
e = S.e


def _rich(t):
    """*word* -> highlighted; | -> line break."""
    return "".join(f"<b>{e(w)}</b>" if k % 2 else e(w) for k, w in enumerate(str(t or "").split("*"))).replace("|", "<br>")


def _css(W, H):
    C = S.COLORS
    return f"""{S.css('v')}{EV.fonts_css()}{EV.css(True)}
html, body {{ width:{W}px; height:{H}px; }}
body.still {{ background:{C['bg']}; }}
.st-amb {{ position:absolute; inset:0; background:
  radial-gradient(circle at 85% 8%, color-mix(in srgb, {C['gold']} 22%, transparent), transparent 42%),
  radial-gradient(circle at 10% 95%, color-mix(in srgb, {C['green']} 20%, transparent), transparent 45%),
  linear-gradient(160deg, color-mix(in srgb, {C['bg']} 80%, #fff 4%) 0%, {C['bg']} 70%); }}
.st-mark {{ position:absolute; z-index:90; filter:drop-shadow(0 4px 14px rgba(0,0,0,.55)); opacity:.96; }}
.st-ph {{ position:absolute; background-size:cover; background-repeat:no-repeat; }}
.st-fill {{ position:absolute; background-size:cover; background-position:center; filter:blur(36px) brightness(.5) saturate(1.15); }}
.st-fit {{ background-size:contain; background-position:center; }}
.st-kick {{ font-family:Anton,Inter,sans-serif; font-size:30px; letter-spacing:.16em; text-transform:uppercase; color:{C['gold']}; }}
.st-pill {{ display:inline-block; align-self:flex-start; font-family:Inter,sans-serif; font-weight:800; font-size:28px; letter-spacing:.12em; text-transform:uppercase;
  color:#111; background:{C['gold']}; padding:9px 20px; border-radius:10px; }}
.st-h {{ font-family:Anton,Inter,sans-serif; line-height:.98; text-transform:uppercase; color:#fff; text-shadow:0 8px 40px rgba(0,0,0,.6); }}
.st-h b {{ font-weight:400; color:{C['gold']}; }}
.st-line {{ font-family:Playfair,serif; font-style:italic; font-weight:700; color:#fff; line-height:1.25; text-shadow:0 3px 18px rgba(0,0,0,.8); }}
.st-body {{ font-family:Inter,sans-serif; font-weight:600; color:{C['text']}; line-height:1.36; }}
.st-body b {{ color:{C['gold']}; font-weight:800; }}
.st-src b {{ color:{C['text']}; font-weight:600; font-style:italic; }}
.st-muted {{ color:{C['muted']}; }}
.st-cred {{ font-family:Inter,sans-serif; font-weight:600; font-size:21px; color:rgba(255,255,255,.78); text-shadow:0 1px 4px rgba(0,0,0,.9); }}
.st-foot {{ position:absolute; left:56px; right:56px; bottom:44px; display:flex; align-items:flex-end; justify-content:space-between; gap:24px; z-index:20; }}
.st-ev {{ display:flex; flex-wrap:wrap; align-items:center; gap:12px; max-width:840px; }}
.st-ev .evsrc {{ max-width:820px; font-size:25px; }}
.st-ev .evtag {{ font-size:25px; }}
.st-n {{ font-family:Anton,Inter,sans-serif; font-size:30px; letter-spacing:.08em; color:{C['muted']}; white-space:nowrap; }}
.st-head {{ position:absolute; left:56px; right:160px; top:58px; z-index:20; }}
.st-rec {{ position:absolute; z-index:40; }}
"""


def _doc(W, H, body, mark=(36, 36, 92), extra_css=""):
    top, right, size = mark
    m = f"<img class='st-mark' src='file://{LOGO}' style='top:{top}px;right:{right}px;width:{size}px;height:{size}px'>"
    return (f"<!doctype html><html><head><meta charset='utf-8'><style>{_css(W, H)}{extra_css}</style></head>"
            f"<body class='still'>{body}{m}</body></html>")


def _photo(src, box, pos="center", fit=False, dim=0.0):
    """A photo in box=(left, top, width, height). fit=True shows the whole photo on a blurred copy of itself."""
    l, t, w, h = box
    st = f"left:{l}px;top:{t}px;width:{w}px;height:{h}px"
    out = ""
    if fit:
        out += f"<div class='st-fill' style=\"{st};background-image:url('file://{src}')\"></div>"
        out += f"<div class='st-ph st-fit' style=\"{st};background-image:url('file://{src}')\"></div>"
    else:
        out += f"<div class='st-ph' style=\"{st};background-image:url('file://{src}');background-position:{pos}\"></div>"
    if dim:
        out += f"<div style='position:absolute;{st};background:rgba(0,0,0,{dim})'></div>"
    return out


def _ev(d):
    """Evidence pill + source line for a slide footer."""
    parts = []
    if d.get("evidence"):
        parts.append(EV.tag_html(d["evidence"]))
    if d.get("source"):
        parts.append(f"<span class='evsrc'>{e(EV.source_text(d['source']))}</span>")
    return f"<div class='st-ev'>{''.join(parts)}</div>" if parts else "<div class='st-ev'></div>"


def _rec(d, where):
    lab = EV.recon_label(d.get("reconstruction"))
    if not lab:
        return ""
    return f"<div class='st-rec' style='{where}'>{EV.recon_html(lab)}</div>"


# ---------------------------------------------------------------- key art: cover / thumbnail / carousel slide 1
def key_art(d, W, H, n=None):
    C = S.COLORS
    title = _rich(d.get("title", ""))
    kick = f"<div class='st-pill'>{e(d['kicker'])}</div>" if d.get("kicker") else ""
    line = d.get("line", "")
    cred = f"<div class='st-cred'>{e(d['credit'])}</div>" if d.get("credit") else ""
    ph = _photo(d["photo"], (0, 0, W, H), d.get("pos", "center"), d.get("fit"), d.get("dim", 0)) if d.get("photo") else "<div class='st-amb'></div>"
    if W == 1280:   # YouTube thumbnail: big short title on the left, photo behind; nothing in the bottom-right (duration)
        grad = "linear-gradient(90deg, rgba(8,8,10,.92) 0%, rgba(8,8,10,.72) 38%, rgba(8,8,10,0) 70%)"
        size = d.get("size", 124)
        body = (ph + f"<div style='position:absolute;inset:0;background:{grad}'></div>"
                f"<div style='position:absolute;left:58px;top:0;bottom:0;width:760px;display:flex;flex-direction:column;justify-content:center;gap:22px'>"
                f"{kick}<div class='st-h' style='font-size:{size}px'>{title}</div></div>"
                + _rec(d, "left:58px;bottom:34px") +
                (f"<div class='st-cred' style='position:absolute;right:20px;top:92px;font-size:15px;writing-mode:vertical-rl;transform:rotate(180deg);bottom:auto'>{e(d['credit'])}</div>" if d.get("credit") else ""))
        return _doc(W, H, body, mark=(22, 22, 70))
    if H == 1920:   # IG Reel cover: everything that matters inside the centre 1080x1440 (y 240-1680) the grid shows
        size = d.get("size", 150)
        grad = "linear-gradient(180deg, rgba(8,8,10,.35) 0%, rgba(8,8,10,0) 30%, rgba(8,8,10,.25) 50%, rgba(8,8,10,.88) 78%, rgba(8,8,10,.95) 100%)"
        body = (ph + f"<div style='position:absolute;inset:0;background:{grad}'></div>"
                f"<div style='position:absolute;left:64px;right:64px;top:240px;height:1440px;display:flex;flex-direction:column;justify-content:flex-end;"
                f"align-items:flex-start;gap:26px;padding-bottom:110px'>{kick}<div class='st-h' style='font-size:{size}px'>{title}</div>"
                + (f"<div class='st-line' style='font-size:50px'>{e(line)}</div>" if line else "") + "</div>"
                + (f"<div style='position:absolute;left:64px;right:64px;top:1612px'>{cred}</div>" if cred else "")
                + _rec(d, "left:64px;top:276px"))
        return _doc(W, H, body, mark=(276, 40, 96))
    # carousel cover 1080x1350
    size = d.get("size", 136)
    grad = "linear-gradient(180deg, rgba(8,8,10,.45) 0%, rgba(8,8,10,0) 26%, rgba(8,8,10,.2) 45%, rgba(8,8,10,.9) 76%, rgba(8,8,10,.96) 100%)"
    swipe = (f"<div class='st-n' style='color:#fff'>{'1 / ' + str(n) if n else ''}&nbsp;&nbsp;SWIPE <span style='color:{C['gold']}'>&#8594;</span></div>")
    body = (ph + f"<div style='position:absolute;inset:0;background:{grad}'></div>"
            f"<div style='position:absolute;left:56px;right:56px;bottom:150px;display:flex;flex-direction:column;align-items:flex-start;gap:24px'>"
            f"{kick}<div class='st-h' style='font-size:{size}px'>{title}</div>"
            + (f"<div class='st-line' style='font-size:46px'>{e(line)}</div>" if line else "") + "</div>"
            f"<div class='st-foot'><div>{cred}</div>{swipe}</div>" + _rec(d, "left:56px;top:56px"))
    return _doc(W, H, body)


# ---------------------------------------------------------------- carousel slides (1080x1350)
def _frame(d, n, k, series, inner, W=1080, H=1350):
    chip = "background:rgba(8,8,10,.78);padding:6px 14px 4px;border-radius:8px;display:inline-block" if d.get("photo") else ""
    head = f"<div class='st-head'><div class='st-kick' style='{chip}'>{e(d.get('kicker') or series)}</div></div>"
    foot = f"<div class='st-foot'>{_ev(d)}<div class='st-n'>{k} / {n}</div></div>"
    return _doc(W, H, "<div class='st-amb'></div>" + head + inner + foot)


def slide_fact(d, n, k, series):
    C = S.COLORS
    inner = ""
    y = 150
    if d.get("photo"):
        ph_h = d.get("photo_h", 560)
        inner += _photo(d["photo"], (0, 0, 1080, ph_h), d.get("pos", "center"), d.get("fit"))
        inner += f"<div style='position:absolute;left:0;right:0;top:0;height:{ph_h}px;background:linear-gradient(180deg, rgba(0,0,0,.82) 0%, rgba(0,0,0,.35) 18%, rgba(0,0,0,0) 34%, rgba(0,0,0,0) 70%, {C['bg']} 100%)'></div>"
        if d.get("credit"):
            inner += f"<div class='st-cred' style='position:absolute;right:30px;top:{ph_h - 40}px'>{e(d['credit'])}</div>"
        inner += _rec(d, f"left:56px;top:{ph_h - 70}px")
        y = ph_h + 30
    else:
        inner += _rec(d, "left:56px;top:120px")
    big = ""
    if d.get("big"):
        big = (f"<div class='st-h' style='font-size:{d.get('big_size', 150)}px;color:{C['gold']};margin-top:6px'>{e(d['big'])}</div>"
               + (f"<div class='st-body st-muted' style='font-size:32px;margin-top:4px'>{e(d['big_sub'])}</div>" if d.get("big_sub") else ""))
    pts = ""
    if d.get("points"):
        pts = "".join(f"<div style='display:flex;gap:18px;margin-top:18px'><span style='flex:none;width:14px;height:14px;border-radius:50%;"
                      f"background:{C['gold']};margin-top:16px'></span><span>{_rich(p)}</span></div>" for p in d["points"])
        pts = f"<div class='st-body' style='font-size:{d.get('fs', 36)}px'>{pts}</div>"
    body = f"<div class='st-body' style='font-size:{d.get('fs', 38)}px;margin-top:26px'>{_rich(d.get('body', ''))}</div>" if d.get("body") else ""
    box = (f"top:{y}px" if d.get("photo") else "top:150px;bottom:150px;display:flex;flex-direction:column;justify-content:center")
    inner += (f"<div style='position:absolute;left:56px;right:56px;{box}'><div>"
              f"<div class='st-h' style='font-size:{d.get('size', 92)}px'>{_rich(d.get('title', ''))}</div>{big}{body}{pts}</div></div>")
    return _frame(d, n, k, series, inner)


def slide_map(d, n, k, series):
    m = d.get("map") or {}
    size = d.get("size", 84)
    title = d.get("title", "")
    t_lines = max(1, math.ceil(len(title.replace("*", "")) * 0.47 * size / 968)) + title.count("|")
    cap = d.get("caption", "")
    c_lines = math.ceil(len(cap.replace("*", "")) / 50) if cap else 0
    top = 120 + t_lines * size + 26
    bottom = 1350 - 140 - (c_lines * 44 + 24 if cap else 0)
    mh = bottom - top
    if d.get("img"):
        mp = f"<div style='position:absolute;left:40px;right:40px;top:{top}px;height:{mh}px;background:url(\"file://{d['img']}\") center/contain no-repeat'></div>"
    else:
        mp = f"<div style='position:absolute;left:40px;top:{top}px;width:1000px;height:{mh}px'>{S.map_svg(m, 1000, mh)}</div>"
    caph = f"<div class='st-body' style='position:absolute;left:56px;right:56px;top:{bottom + 12}px;font-size:32px;line-height:1.36'>{_rich(cap)}</div>" if cap else ""
    inner = (f"<div style='position:absolute;left:56px;right:56px;top:120px'><div class='st-h' style='font-size:{size}px'>{_rich(title)}</div></div>"
             + mp + caph + _rec(d, f"left:56px;top:{top + 10}px"))
    return _frame(d, n, k, series, inner)


def slide_timeline(d, n, k, series):
    C = S.COLORS
    ev = d["events"]
    fs = d.get("fs", 30 if len(ev) <= 7 else 28)
    rows = "".join(
        f"<div style='display:flex;align-items:flex-start;gap:0;position:relative'>"
        f"<div style='width:210px;flex:none;font-family:Anton,Inter,sans-serif;font-size:{fs + 12}px;line-height:1.05;color:{C['gold']};text-align:right;padding-right:30px'>{e(x['date'])}</div>"
        f"<div style='flex:none;width:22px;height:22px;border-radius:50%;background:{C['gold']};border:5px solid {C['bg']};box-shadow:0 0 0 3px {C['gold']};margin-top:8px;position:relative;z-index:2'></div>"
        f"<div class='st-body' style='font-size:{fs}px;line-height:1.28;padding-left:26px'>{_rich(x['text'])}</div></div>" for x in ev)
    inner = (f"<div style='position:absolute;left:56px;right:56px;top:120px'><div class='st-h' style='font-size:{d.get('size', 84)}px'>{_rich(d.get('title', ''))}</div></div>"
             f"<div style='position:absolute;left:20px;right:56px;top:{d.get('top', 260)}px;bottom:150px;display:flex;flex-direction:column;justify-content:space-between'>"
             f"<div style='position:absolute;left:{20 + 210 - 20 + 11}px;top:12px;bottom:12px;width:4px;background:color-mix(in srgb, {C['gold']} 45%, transparent)'></div>{rows}</div>")
    return _frame(d, n, k, series, inner)


def slide_numbers(d, n, k, series):
    C = S.COLORS
    rows = d["rows"]
    nums = [float(r["num"]) for r in rows if r.get("num") is not None]
    vmax = max(nums) if nums else 0
    out = []
    for r in rows:
        bar = ""
        if r.get("num") is not None and vmax:
            w = max(6, 968 * float(r["num"]) / vmax)
            bar = f"<div style='height:14px;width:{w:.0f}px;background:{C.get(r.get('color', 'gold'), r.get('color', C['gold']))};border-radius:4px;margin-top:10px'></div>"
        tag = EV.tag_html(r["tag"]) if r.get("tag") else ""
        out.append(f"<div><div style='display:flex;justify-content:space-between;align-items:center;gap:16px'>"
                   f"<div class='st-h' style='font-size:{d.get('fs', 62)}px;text-shadow:none'>{e(r['value'])}</div>{tag}</div>"
                   f"<div class='st-body st-muted' style='font-size:28px;margin-top:2px'>{e(r.get('label', ''))}</div>{bar}</div>")
    concl = ""
    if d.get("conclusion"):
        c = d["conclusion"]
        concl = (f"<div style='margin-top:10px;border:3px solid {C['gold']};border-radius:18px;padding:22px 26px;background:rgba(0,0,0,.25)'>"
                 f"<div style='display:flex;justify-content:space-between;align-items:center;gap:16px'><div class='st-body' style='font-size:36px;font-weight:800'>{_rich(c['text'])}</div>"
                 f"{EV.tag_html(c['tag']) if c.get('tag') else ''}</div></div>")
    scale = f"<div class='st-body st-muted' style='font-size:22px;letter-spacing:.08em;text-transform:uppercase'>{e(d.get('scale_note', 'Bars to scale'))}</div>" if nums else ""
    inner = (f"<div style='position:absolute;left:56px;right:56px;top:120px'><div class='st-h' style='font-size:{d.get('size', 84)}px'>{_rich(d.get('title', ''))}</div></div>"
             f"<div style='position:absolute;left:56px;right:56px;top:{d.get('top', 260)}px;bottom:150px;display:flex;flex-direction:column;justify-content:space-between'>"
             + "".join(out) + scale + concl + "</div>")
    return _frame(d, n, k, series, inner)


def slide_sources(d, n, k, series):
    items = d["items"]
    chars = sum(len(x) for x in items)
    fs = d.get("fs", 28 if chars < 700 else 25 if chars < 950 else 22)
    rows = "".join(f"<div style='display:flex;gap:16px;margin-top:{fs * .62:.0f}px'><span style='flex:none;width:44px;font-family:Anton,Inter,sans-serif;"
                   f"color:{S.COLORS['gold']};font-size:{fs + 4}px'>{i + 1:02d}</span><span>{_rich(x)}</span></div>" for i, x in enumerate(items))
    note = f"<div class='st-body st-muted' style='font-size:{fs}px;margin-top:28px'>{e(d['note'])}</div>" if d.get("note") else ""
    inner = (f"<div style='position:absolute;left:56px;right:56px;top:120px'><div class='st-h' style='font-size:{d.get('size', 84)}px'>{_rich(d.get('title', 'Sources'))}</div>"
             f"<div class='st-body st-src' style='font-size:{fs}px;line-height:1.3;margin-top:18px'>{rows}</div>{note}</div>")
    return _frame(d, n, k, series, inner)


_ICONS = {
    "save": "<path d='M14 6h32v48L30 42 14 54z' fill='none' stroke='currentColor' stroke-width='5' stroke-linejoin='round'/>",
    "share": "<path d='M6 30 L54 8 L42 54 L28 36 Z M28 36 L54 8' fill='none' stroke='currentColor' stroke-width='5' stroke-linejoin='round'/>",
    "watch": "<circle cx='30' cy='30' r='24' fill='none' stroke='currentColor' stroke-width='5'/><path d='M24 19 L42 30 L24 41 Z' fill='currentColor'/>",
    "comment": "<path d='M8 12 H52 V40 H24 L12 50 V40 H8 Z' fill='none' stroke='currentColor' stroke-width='5' stroke-linejoin='round'/>",
}


def slide_end(d, n, k, series):
    C = S.COLORS
    acts = d.get("actions") or ["Save this for later", "Share it with someone who loves history", "Full documentary on RBS"]
    icons = d.get("icons") or ["save", "share", "watch", "comment"]
    rows = "".join(f"<div style='display:flex;align-items:center;gap:26px;margin-top:30px'><svg viewBox='0 0 60 60' width='64' height='64' "
                   f"style='color:{C['gold']};flex:none'>{_ICONS.get(icons[i % len(icons)], _ICONS['save'])}</svg>"
                   f"<span class='st-body' style='font-size:40px;font-weight:700'>{_rich(a)}</span></div>" for i, a in enumerate(acts))
    inner = (f"<div style='position:absolute;left:56px;right:56px;top:190px'>"
             f"<div class='st-h' style='font-size:{d.get('size', 88)}px;line-height:1.04'>{_rich(d.get('question', ''))}</div>"
             f"<div style='width:180px;height:10px;background:{C['gold']};margin:44px 0 20px'></div>{rows}</div>"
             f"<div style='position:absolute;left:0;right:0;bottom:130px;text-align:center'><img src='file://{LOGO}' style='width:150px;height:150px;"
             f"filter:drop-shadow(0 8px 24px rgba(0,0,0,.6))'><div class='st-kick' style='margin-top:12px;color:#fff'>Research Based Story</div></div>")
    return _frame(d, n, k, series, inner)


LAYOUTS = {"fact": slide_fact, "map": slide_map, "timeline": slide_timeline, "numbers": slide_numbers,
           "sources": slide_sources, "end": slide_end}


# ---------------------------------------------------------------- photo story
def photo_story_item(d, k, n, W, H, captioned):
    C = S.COLORS
    if not captioned:   # clean: the photo, its credit, the mark
        body = (_photo(d["photo"], (0, 0, W, H), d.get("pos", "center"), d.get("fit"))
                + (f"<div style='position:absolute;left:0;right:0;bottom:0;padding:14px 30px 16px;background:linear-gradient(0deg, rgba(0,0,0,.75), rgba(0,0,0,0))'>"
                   f"<div class='st-cred'>{e(d.get('credit', ''))}</div></div>" if d.get("credit") else "")
                + _rec(d, "left:30px;top:30px"))
        return _doc(W, H, body)
    cap = d.get("caption", "")
    lines = max(1, math.ceil(len(cap) / 40))
    band = 160 + lines * 46 + (54 if d.get("date") else 0)
    ph_h = H - band
    date = f"<div class='st-pill' style='font-size:26px;margin-bottom:16px'>{e(d['date'])}</div>" if d.get("date") else ""
    body = (_photo(d["photo"], (0, 0, W, ph_h + 30), d.get("pos", "center"), d.get("fit"))
            + f"<div style='position:absolute;left:0;right:0;top:{ph_h - 120}px;height:150px;background:linear-gradient(180deg, rgba(0,0,0,0), {C['bg']})'></div>"
            f"<div style='position:absolute;left:0;right:0;bottom:0;height:{band}px;background:{C['bg']};border-top:6px solid {C['gold']}'></div>"
            f"<div style='position:absolute;left:56px;right:56px;top:{ph_h + 34}px'>{date}"
            f"<div class='st-body' style='font-size:34px;line-height:1.32'>{_rich(cap)}</div></div>"
            f"<div class='st-foot' style='bottom:30px'><div class='st-cred' style='font-size:20px;max-width:820px'>{e(d.get('credit', ''))}</div>"
            f"<div class='st-n' style='font-size:26px'>{k} / {n}</div></div>"
            + _rec(d, "left:40px;top:40px"))
    return _doc(W, H, body)


# ---------------------------------------------------------------- build
def _abs(ep_dir, d, keys=("photo", "img")):
    d = dict(d)
    for kk in keys:
        if d.get(kk) and not str(d[kk]).startswith("/"):
            d[kk] = str((ep_dir / d[kk]).resolve())
        if d.get(kk) and not Path(d[kk]).exists():
            raise SystemExit(f"Image missing for a still: {d[kk]}")
    return d


def _job(html, out, W, H, d, work, name):
    hp = work / f"still_{name}.html"
    hp.write_text(html, encoding="utf-8")
    if d.get("reconstruction"):
        if "data-recon=" not in html:
            raise SystemExit(f"{name}: marked as a reconstruction, but its label did not render. Refusing to build.")
    job = {"html": str(hp), "png": str(out), "w": W, "h": H, "scale": 1}
    if EV.recon_label(d.get("reconstruction")):
        job["check"] = {"sel": "[data-recon]"}
    return job


def build_all(ep, ep_dir, out_dir, work, only_thumb=False, render=None):
    """Render every still the episode declares (render: build.render_pngs). Returns the written paths."""
    ka = _abs(ep_dir, ep.get("key_art") or {})
    jobs, made = [], []

    def merged(over):
        d = dict(ka)
        d.update(_abs(ep_dir, over if isinstance(over, dict) else {}))
        return d

    th = ep.get("thumbnail") or {}
    if th.get("layout"):
        d = merged({k: v for k, v in th.items() if k != "layout"})
        jobs.append(_job(key_art(d, 1280, 720), out_dir / "thumbnail.jpg", 1280, 720, d, work, "thumbnail"))
    if not only_thumb:
        if ep.get("cover"):
            d = merged(ep["cover"])
            jobs.append(_job(key_art(d, 1080, 1920), out_dir / d.get("name", "reel-ig-cover.jpg"), 1080, 1920, d, work, "cover"))
        car = ep.get("carousel")
        if car:
            slides = car if isinstance(car, list) else car.get("slides", [])
            series = "" if isinstance(car, list) else car.get("series", "")
            series = series or ep.get("title", "")
            cdir = out_dir / "carousel"
            cdir.mkdir(parents=True, exist_ok=True)
            for old in cdir.glob("*.jpg"):
                old.unlink()
            n = len(slides)
            if not 1 <= n <= 10:
                print(f"  WARNING: carousel has {n} slides; Instagram allows 1-10 (docs/FORMAT.md asks for 6-10).")
            for k, sl in enumerate(slides, 1):
                lay = sl.get("layout", "fact")
                if lay == "cover":
                    d = merged({kk: vv for kk, vv in sl.items() if kk != "layout"})
                    html = key_art(d, 1080, 1350, n)
                else:
                    if lay not in LAYOUTS:
                        raise SystemExit(f"carousel slide {k}: unknown layout {lay!r} (use cover, {', '.join(LAYOUTS)})")
                    d = _abs(ep_dir, sl)
                    html = LAYOUTS[lay](d, n, k, series)
                jobs.append(_job(html, cdir / f"{k:02d}.jpg", 1080, 1350, d, work, f"carousel_{k:02d}"))
        ps = ep.get("photo_story")
        if ps:
            items = ps if isinstance(ps, list) else ps.get("items", [])
            W, H = (ps.get("size") if isinstance(ps, dict) else None) or (1080, 1350)
            cap = True if isinstance(ps, list) else ps.get("captioned", True)
            pdir = out_dir / "photo-story"
            pdir.mkdir(parents=True, exist_ok=True)
            for old in pdir.glob("*.jpg"):
                old.unlink()
            for k, it in enumerate(items, 1):
                d = _abs(ep_dir, it)
                jobs.append(_job(photo_story_item(d, k, len(items), W, H, cap), pdir / f"{k:02d}.jpg", W, H, d, work, f"photo_{k:02d}"))
    if jobs:
        render(jobs, work)
        made = [j["png"] for j in jobs]
        (out_dir / "stills.json").write_text(json.dumps([{"file": str(Path(j["png"]).relative_to(out_dir)), "w": j["w"], "h": j["h"],
                                                           "labelled": bool(j.get("check"))} for j in jobs], indent=1))
    return made
