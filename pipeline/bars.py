"""Bar comparison for reveals (scene type "bars"), 16:9 and 9:16.

    {"type": "bars", "title": "Who *collected* what?", "kicker": "Jade and gems, 2014-15",
     "scale": "linear" | "log" | "broken",            # linear = to scale (default); log = decades; broken = big bars cut
     "unit": "US$",                                   # used for the log-scale grid labels
     "break_at": 10e9,                                # broken scale: bars above this are drawn cut, not to scale
     "bars": [
       {"label": "Government revenue", "note": "MEITI FY2014/15, via NRGI", "value": 389e6, "display": "≈ US$389m",
        "tag": "ESTABLISHED (official)", "color": "money", "at": 0.6},
       {"label": "Global Witness estimate", "note": "value of 2014 output", "value": 31e9, "display": "up to US$31bn",
        "tag": "DISPUTED", "color": "money", "at_line": 1}],
     "callout": {"text": "under 2%", "tag": "DISPUTED", "note": "depends on Global Witness's US$31bn estimate",
                 "bar": 0, "at_line": 2},
     "source": "MEITI FY2014/15 via NRGI; Global Witness 2015",
     "lines": [...]}

Colours: "money" (gold, the default: every money figure), "slate" (governments and official datasets), "grey"
(unknown / unrecorded), or any theme colour key or hex. Red is reserved for warnings, never for money bars.

Timing: each bar grows at "at" (scene seconds) or at the start of narration line "at_line"; the callout pops the same
way. Default: bars one after another from 0.5 s, the callout 1.2 s after the last bar.

Layout keeps the brand elements clear: tags sit in a fixed column outside the centre watermark (16:9: right column;
9:16: right-aligned), the source line goes in the evidence rail (16:9) or under the title (9:16), and nothing is
drawn in the subtitle area (16:9 below y 730; 9:16 below y 1080). A scale note ("To scale", "Log scale",
"Scale broken") is always shown, so a log or broken axis can never mislead.
"""
import math

import evidence as EV
import scenes as S

e = S.e


def _t():
    return float(S.CTX.get("t0", 0)), max(float(S.CTX.get("sd", 6)), 0.2)


# bar colours that work in any theme (a theme may override them in its colours)
BAR_COLORS = {"money": "#F2B52E", "slate": "#6B7A90", "grey": "#8C98A4"}


def _col(C, name):
    return C.get(name) or BAR_COLORS.get(name) or name


def _at(obj, default):
    lt = S.CTX.get("line_t") or []
    if obj.get("at_line") is not None:
        k = int(obj["at_line"])
        if k < len(lt):
            return float(lt[k]) + float(obj.get("delay", 0.3))
        # no timing (preview): spread by line index
        return default if not lt else float(lt[-1]) + 0.3
    if obj.get("at") is not None:
        return float(obj["at"])
    return default


def _fmt(v, unit):
    for div, suf in ((1e12, "tn"), (1e9, "bn"), (1e6, "m"), (1e3, "k")):
        if v >= div:
            x = v / div
            return f"{unit}{x:.0f}{suf}" if x >= 1 else f"{unit}{x:g}{suf}"
    return f"{unit}{v:g}"


def _rich(t):
    return "".join(f"<b>{e(w)}</b>" if k % 2 else e(w) for k, w in enumerate(str(t or "").split("*")))


def scene_bars(s, v, state):
    if s.get("panels"):   # episode 16 (G8): independent bar groups side by side, each with its own unit and scale
        return _panels(s, v)
    C = S.COLORS
    t0, sd = _t()
    bars = s["bars"]
    n = len(bars)
    scale = s.get("scale", "linear")
    unit = s.get("unit", "")
    vals = [float(b["value"]) for b in bars]
    vmax = max(vals)
    # bar length as a fraction of the track
    if scale == "log":
        lo = s.get("log_min") or 10 ** math.floor(math.log10(min(vals)))
        hi = s.get("log_max") or 10 ** math.ceil(math.log10(vmax))
        frac = [max(0.0, (math.log10(x) - math.log10(lo)) / (math.log10(hi) - math.log10(lo))) for x in vals]
        note = s.get("scale_note") or "Log scale: each step is ×10"
        grid = [10 ** k for k in range(int(round(math.log10(lo))), int(round(math.log10(hi))) + 1)]
        gpos = [(math.log10(g) - math.log10(lo)) / (math.log10(hi) - math.log10(lo)) for g in grid]
    elif scale == "broken":
        cut = float(s.get("break_at") or sorted(vals)[-2] * 1.25)
        frac = [min(x, cut) / cut * 0.82 if x <= cut else 1.0 for x in vals]
        note = s.get("scale_note") or f"Scale broken above {_fmt(cut, unit)}: cut bars are not to scale"
        grid, gpos = [], []
    else:
        vmax = float(s.get("max") or vmax)   # ep19 (opt-in): a fixed scale end, e.g. 100 for shares in per cent
        frac = [x / vmax for x in vals]
        note = s.get("scale_note") or "To scale"
        grid, gpos = [], []
    # timings
    base = [_at(b, 0.5 + i * 0.9) for i, b in enumerate(bars)]
    co = s.get("callout")
    co_at = _at(co, max(base) + 1.2) if co else None
    # geometry
    if v:
        top = int(s.get("rows_top") or (560 if s.get("title") else 420))   # rows_top: room for a rail row under the title
        avail = 1060 - top
        co_h = 230 if co else 0
        rh = min(190, (avail - co_h) / max(1, n))
        track_x0, track_x1 = 50, 1030
    else:
        # the title block starts below the channel byline (y < 70); rows start below the title (and its kicker)
        top = (300 if s.get("kicker") else 250) if s.get("title") else 210
        avail = 720 - top
        co_h = 120 if co else 0
        rh = min(124, (avail - co_h - 10) / max(1, n))
        track_x0, track_x1 = 600, 1430
    tw = track_x1 - track_x0
    rows = []
    ends = []
    for i, b in enumerate(bars):
        col = _col(C, b.get("color", "money"))
        w = max(frac[i] * tw, 8.0)      # a tiny value stays visible as a sliver
        ends.append(w)
        at = base[i] - t0
        cut_mark = ""
        if scale == "broken" and vals[i] > float(s.get("break_at") or 0) > 0:
            cut_mark = "<span class='bcut'></span>"
        inside = frac[i] > 0.62
        pos = 'right:18px' if inside else f'left:{w + 16:.0f}px'
        if inside and s.get("max"):   # opt-in (a fixed "max" leaves bars shorter than the track): the value sits at the bar's own end
            pos = f'left:{w - 18:.0f}px;transform:translate(-100%,-50%)'
        val = (f"<span class='bval{' in' if inside else ''}' style='--at:{at + .55:.2f}s;{pos}'>"
               f"{e(b.get('display', _fmt(vals[i], unit)))}</span>")
        tag = EV.tag_html(b["tag"], cls="evtag btag", style=f"--at:{at + .75:.2f}s;") if b.get("tag") else ""
        lab = (f"<div class='blab' style='--at:{at:.2f}s'><b>{e(b.get('label', ''))}</b>"
               + (f"<i>{e(b['note'])}</i>" if b.get("note") else "") + "</div>")
        bar = f"<div class='btrack'><div class='bfill' style='--w:{w:.0f}px;--c:{col};--at:{at:.2f}s'>{cut_mark}</div>{val}</div>"
        y = top + i * rh
        if v:
            rows.append(f"<div class='brow' style='top:{y:.0f}px;height:{rh:.0f}px'><div class='bhead'>{lab}{tag}</div>{bar}</div>")
        else:
            rows.append(f"<div class='brow' style='top:{y:.0f}px;height:{rh:.0f}px'>{lab}{bar}<div class='btagc'>{tag}</div></div>")
    callout = ""
    if co:
        tb = int(co.get("bar", min(range(n), key=lambda k: vals[k])))
        cat = co_at - t0
        ctag = EV.tag_html(co["tag"]) if co.get("tag") else ""
        cnote = f"<div class='cnote'>{e(co['note'])}</div>" if co.get("note") else ""
        y_rows_end = top + n * rh
        bx = track_x0 + ends[tb]
        if v:
            cy = y_rows_end + 24
            by = top + tb * rh + rh - 16 - 31          # centre of the target bar
            callout = (f"<div class='bco v' style='top:{cy:.0f}px;--at:{cat:.2f}s'><div class='crow'><div class='cbig'>{_rich(co['text'])}</div>"
                       f"<div class='ctag'>{ctag}</div></div>{cnote}</div>")
            ptr = (f"<svg class='cptr' width='1080' height='1920' style='--at:{cat:.2f}s'>"
                   f"<path d='M{bx:.0f},{by + 40:.0f} L{bx:.0f},{cy - 6:.0f}' pathLength='1'/></svg>")
        else:
            cy = y_rows_end + 8
            by = top + tb * rh + rh / 2
            callout = (f"<div class='bco h' style='top:{cy:.0f}px;--at:{cat:.2f}s'><div class='cbig'>{_rich(co['text'])}</div>"
                       f"<div class='ccol'>{ctag}{cnote}</div></div>")
            # leader line: down from the bar end, then across to the left edge of the big text (estimated from its length)
            big_w = len(str(co["text"]).replace("*", "")) * 0.47 * 96
            ex = 1920 - 110 - 460 - 28 - big_w - 18
            ptr = (f"<svg class='cptr' width='1920' height='1080' style='--at:{cat:.2f}s'>"
                   f"<path d='M{bx:.0f},{by + 34:.0f} L{bx:.0f},{cy + 50:.0f} L{ex:.0f},{cy + 50:.0f}' pathLength='1'/></svg>")
        ring = f"<div class='cring' style='left:{bx:.0f}px;top:{by:.0f}px;--at:{cat:.2f}s'></div>"
        callout += ptr + ring
    gridh = ""
    if grid:
        ys = (top - 30, top + n * rh) if not v else (top - 30, top + n * rh)
        for g, p in zip(grid, gpos):
            x = track_x0 + p * tw
            gridh += (f"<div class='bgrid' style='left:{x:.0f}px;top:{ys[0]:.0f}px;height:{ys[1] - ys[0]:.0f}px'>"
                      f"<span>{e(_fmt(g, unit))}</span></div>")
    if s.get("ref") and scale != "log":   # ep19 (opt-in): a dashed reference line, e.g. the 1x limit, across every track
        rf = s["ref"]
        rv = float(rf["value"])
        rfrac = (min(rv, cut) / cut * 0.82) if scale == "broken" else rv / vmax
        x = track_x0 + rfrac * tw
        y0, y1 = top - (46 if v else 40), top + n * rh
        ra = float(rf.get("at", base[0])) - t0
        gridh += (f"<div class='bref' style='left:{x:.0f}px;top:{y0:.0f}px;height:{y1 - y0:.0f}px;--at:{ra:.2f}s'>"
                  f"<span>{e(rf.get('label', ''))}</span></div>"
                  f"<style>.bref {{ position:absolute; z-index:3; width:0; border-left:4px dashed {rf.get('color', '#FFFFFF')}; "
                  f"animation:bfade .5s ease-out var(--at) both; }} .bref span {{ position:absolute; top:-8px; left:12px; white-space:nowrap; "
                  f"font-family:Inter,sans-serif; font-weight:800; font-size:{24 if v else 21}px; letter-spacing:.06em; text-transform:uppercase; "
                  f"color:{rf.get('color', '#FFFFFF')}; }}"
                  # Production (ep19 QC): the line runs under the bars (hidden inside a filled bar) and a value printed
                  # beside a bar gets a dark backing, so the dashed line never crosses the numbers
                  f".brow {{ z-index:4; }} .bval:not(.in) {{ background:#0c0e12; padding:4px 12px; border-radius:8px; }} "
                  f".bnote {{ z-index:5; background:#0c0e12; padding:2px 8px; border-radius:6px; }}</style>")
    title = ""
    if s.get("title"):
        kick = f"<div class='bkick'>{e(s['kicker'])}</div>" if s.get("kicker") else ""
        srcl = ""
        if v and s.get("source"):
            S.CTX["own_source"] = True    # 9:16: the source line sits under the title, not in the left rail (bars are there)
            srcl = f"<div class='bsrc'>{e(EV.source_text(s['source']))}</div>"
        title = f"<div class='btitle'>{kick}<div class='bhd'>{_rich(s['title'])}</div>{srcl}</div>"
    elif v and s.get("source"):
        S.CTX["own_source"] = True
        title = f"<div class='btitle'><div class='bsrc'>{e(EV.source_text(s['source']))}</div></div>"
    note_y = (top + n * rh + co_h + 6) if v else (top - 36)
    scale_note = f"<div class='bnote' style='top:{note_y:.0f}px'>{e(note)}</div>"
    fs_lab, fs_note, fs_val = (40, 27, 50) if v else (34, 23, 44)
    css = f"""<style>{EV.fonts_css()}{EV.css(v)}
.bbg {{ position:absolute; inset:0; background:radial-gradient(ellipse at 50% 35%, rgba(255,255,255,.05), transparent 60%); }}
.btitle {{ position:absolute; z-index:5; {'left:50px;right:50px;top:230px;text-align:center' if v else 'left:110px;top:104px;max-width:1080px'}; }}
.bkick {{ font-family:Playfair,serif; font-style:italic; font-weight:700; font-size:{40 if v else 34}px; color:{C['gold']}; }}
.bhd {{ font-family:Anton,InterDisplay,Inter,sans-serif; font-size:{s.get('size', 92 if v else 76)}px; line-height:1.02; text-transform:uppercase; color:{C['text']};
  text-shadow:0 6px 30px rgba(0,0,0,.6); }}
.bhd b {{ font-weight:400; color:{C['gold']}; }}
.bsrc {{ display:inline-block; margin-top:14px; font-family:Inter,sans-serif; font-weight:600; font-size:28px; color:#fff; background:rgba(10,10,12,.6);
  padding:6px 14px; border-radius:8px; }}
.brow {{ position:absolute; left:{50 if v else 110}px; right:{50 if v else 110}px; }}
.bhead {{ display:flex; justify-content:space-between; align-items:flex-start; gap:20px; }}
.blab {{ {'' if v else 'position:absolute;left:0;top:50%;transform:translateY(-50%);width:460px;'} animation: bfade .5s ease-out var(--at) both; }}
.blab b {{ display:block; font-family:Inter,sans-serif; font-weight:800; font-size:{fs_lab}px; line-height:1.1; color:{C['text']}; }}
.blab i {{ display:block; font-style:normal; font-family:Inter,sans-serif; font-weight:600; font-size:{fs_note}px; color:{C['muted']}; margin-top:4px; }}
.btrack {{ position:absolute; {'left:0;right:0;bottom:16px;height:62px' if v else f'left:{track_x0 - 110}px;width:{tw}px;top:50%;height:58px;margin-top:-29px'};
  background:rgba(255,255,255,.07); border-radius:8px; }}
.bfill {{ position:absolute; left:0; top:0; bottom:0; width:var(--w); border-radius:8px; overflow:hidden;
  background:linear-gradient(90deg, color-mix(in srgb, var(--c) 70%, #000), var(--c)); box-shadow:0 0 30px color-mix(in srgb, var(--c) 45%, transparent);
  animation: bgrow 1s cubic-bezier(.2,.8,.2,1) var(--at) both; }}
@keyframes bgrow {{ from {{ width:0; }} }}
.bcut {{ position:absolute; top:-6px; bottom:-6px; left:86%; width:26px; background:{C['bg']};
  clip-path:polygon(0 0, 60% 0, 30% 25%, 70% 50%, 30% 75%, 60% 100%, 0 100%, 30% 75%, 0 50%, 30% 25%); transform:skewX(-14deg); }}
.bval {{ position:absolute; top:50%; transform:translateY(-50%); white-space:nowrap; font-family:Anton,Inter,sans-serif; font-size:{fs_val}px; line-height:1;
  color:{C['text']}; text-shadow:0 3px 14px rgba(0,0,0,.8); animation: bfade .45s ease-out var(--at) both; }}
.bval.in {{ color:#0d0b10; text-shadow:none; }}
.btagc {{ position:absolute; left:{track_x1 - 110 + 40}px; top:50%; transform:translateY(-50%); }}
.btag {{ animation: btin .45s cubic-bezier(.2,.9,.3,1.3) var(--at) both; }}
@keyframes btin {{ from {{ opacity:0; transform:translateX(30px); }} }}
@keyframes bfade {{ from {{ opacity:0; }} }}
.bgrid {{ position:absolute; width:2px; background:rgba(255,255,255,.12); }}
.bgrid span {{ position:absolute; top:-30px; left:50%; transform:translateX(-50%); font-family:Inter,sans-serif; font-weight:700; font-size:{22 if v else 20}px;
  color:{C['muted']}; white-space:nowrap; }}
.bnote {{ position:absolute; {'left:50px' if v else f'left:{track_x0}px'}; font-family:Inter,sans-serif; font-weight:700; font-size:{24 if v else 21}px;
  letter-spacing:.08em; text-transform:uppercase; color:{C['muted']}; }}
.bco {{ position:absolute; z-index:6; display:flex; animation: cpop .65s cubic-bezier(.2,.9,.3,1.5) var(--at) both; transform-origin:0 50%; }}
.bco.v {{ left:50px; right:50px; flex-direction:column; }}
.bco.v .crow {{ display:flex; justify-content:space-between; align-items:center; }}
.bco.h {{ right:110px; justify-content:flex-end; align-items:center; gap:28px; }}
.cbig {{ font-family:Anton,Inter,sans-serif; font-size:{128 if v else 96}px; line-height:1; text-transform:uppercase; color:{C['gold']};
  text-shadow:0 0 40px color-mix(in srgb, {C['gold']} 45%, transparent), 0 8px 30px rgba(0,0,0,.7); white-space:nowrap; }}
.cbig b {{ font-weight:400; color:#fff; }}
.ccol {{ display:flex; flex-direction:column; align-items:flex-start; gap:8px; width:460px; }}
.cnote {{ font-family:Inter,sans-serif; font-weight:600; font-size:{30 if v else 24}px; line-height:1.25; color:{C['text']}; margin-top:{10 if v else 0}px; }}
@keyframes cpop {{ 0% {{ opacity:0; transform:scale(.55); }} 70% {{ opacity:1; transform:scale(1.06); }} 100% {{ transform:scale(1); }} }}
.cptr {{ position:absolute; left:0; top:0; z-index:4; overflow:visible; pointer-events:none; }}
.cptr path {{ fill:none; stroke:{C['gold']}; stroke-width:4; stroke-dasharray:1; stroke-dashoffset:1; stroke-linecap:round;
  animation: cdraw .55s ease-out var(--at) both; }}
@keyframes cdraw {{ to {{ stroke-dashoffset:0; }} }}
.cring {{ position:absolute; width:34px; height:34px; margin:-17px 0 0 -17px; border-radius:50%; border:4px solid {C['gold']}; z-index:5;
  animation: cring 1.4s ease-out var(--at) infinite; opacity:0; }}
@keyframes cring {{ 0% {{ transform:scale(.6); opacity:1; }} 100% {{ transform:scale(2.6); opacity:0; }} }}
</style>"""
    if s.get("rows_at") is not None:   # ep18 (opt-in): empty tracks, labels and scale note stay hidden until rows_at
        ra = float(s["rows_at"]) - t0
        return (css + "<div class='bbg'></div>" + title
                + f"<div style='position:absolute;inset:0;animation:brws .35s ease {ra:.2f}s both'>{gridh}{''.join(rows)}{scale_note}</div>"
                + "<style>@keyframes brws { from { opacity:0; } }</style>" + callout)
    return css + "<div class='bbg'></div>" + title + gridh + "".join(rows) + callout + scale_note


def _panels(s, v):
    """s["panels"]: [{title, unit, at, bars: [{label, value, display, color, tag, at}], note}]. 16:9: two columns left and
    right of the centre watermark; 9:16: stacked. Each panel is to scale on its own (its longest bar fills the track)."""
    C = S.COLORS
    t0, sd = _t()
    P = s["panels"]
    out = []
    for k, p in enumerate(P):
        bars = p["bars"]
        vmax = max(float(b["value"]) for b in bars)
        pa = float(p.get("at", bars[0].get("at", .4) if bars else .4)) - t0
        if v:
            x, y, w = 60, int(s.get("rows_top", 520)) + k * 300, 960
        else:
            x, y, w = (110 if k == 0 else 1180), 300, 640
        rows = []
        for i, b in enumerate(bars):
            at = float(b.get("at", .4 + i * .6)) - t0
            frac = max(float(b["value"]) / vmax, .02)
            col = _col(C, b.get("color", "money"))
            tag = EV.tag_html(b["tag"], cls="evtag btag", style=f"--at:{at + .6:.2f}s;") if b.get("tag") else ""
            rows.append(f"<div class='prow'><div class='plab' style='--at:{at:.2f}s'>{e(b.get('label', ''))}{tag}</div>"
                        f"<div class='ptrack'><div class='pfill' style='--w:{frac * 100:.1f}%;--c:{col};--at:{at:.2f}s'></div>"
                        f"<span class='pval' style='--at:{at + .5:.2f}s'>{e(b.get('display', b['value']))}</span></div></div>")
        note = f"<div class='pnote' style='--at:{pa + .3:.2f}s'>{e(p['note'])}</div>" if p.get("note") else ""
        out.append(f"<div class='panel' style='left:{x}px;top:{y}px;width:{w}px;--pa:{pa:.2f}s'><div class='ptl'>{_rich(p.get('title', ''))}</div>"
                   f"{''.join(rows)}{note}</div>")
    title = ""
    if s.get("title"):
        kick = f"<div class='bkick'>{e(s['kicker'])}</div>" if s.get("kicker") else ""
        title = f"<div class='btitle'>{kick}<div class='bhd'>{_rich(s['title'])}</div></div>"
    css = f"""<style>{EV.fonts_css()}{EV.css(v)}
.bbg {{ position:absolute; inset:0; background:radial-gradient(ellipse at 50% 35%, rgba(255,255,255,.05), transparent 60%); }}
.btitle {{ position:absolute; z-index:5; {'left:50px;right:50px;top:230px;text-align:center' if v else 'left:110px;top:104px;max-width:1300px'}; }}
.bkick {{ font-family:Playfair,serif; font-style:italic; font-weight:700; font-size:{40 if v else 34}px; color:{C['gold']}; }}
.bhd {{ font-family:Anton,InterDisplay,Inter,sans-serif; font-size:{s.get('size', 84 if v else 70)}px; line-height:1.02; color:{C['text']}; text-shadow:0 6px 30px rgba(0,0,0,.6); }}
.bhd b {{ font-weight:400; color:{C['gold']}; }}
.panel {{ position:absolute; animation: pin .6s cubic-bezier(.2,.9,.3,1.2) var(--pa) both; }}
@keyframes pin {{ from {{ opacity:0; transform:translateY(30px); }} }}
.ptl {{ font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:{36 if v else 34}px; color:{C['gold']}; margin-bottom:14px; }}
.ptl b {{ color:#fff; }}
.prow {{ margin-bottom:{16 if v else 18}px; }}
.plab {{ display:flex; align-items:center; gap:14px; font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:{32 if v else 30}px; color:{C['text']};
  margin-bottom:8px; animation: bfade .45s ease-out var(--at) both; }}
.plab .evtag {{ font-size:20px !important; padding:6px 12px 6px 10px !important; }}
.ptrack {{ position:relative; height:{58 if v else 54}px; background:rgba(255,255,255,.07); border-radius:8px; }}
.pfill {{ position:absolute; left:0; top:0; bottom:0; width:calc(var(--w) * .72); border-radius:8px;
  background:linear-gradient(90deg, color-mix(in srgb, var(--c) 70%, #000), var(--c)); animation: bgrow2 1s cubic-bezier(.2,.8,.2,1) var(--at) both; }}
@keyframes bgrow2 {{ from {{ width:0; }} }}
.pval {{ position:absolute; top:50%; transform:translateY(-50%); left:calc(var(--w) * .72 + 14px); white-space:nowrap; font-family:Lilita,Inter,sans-serif;
  font-size:{44 if v else 40}px; color:#fff; text-shadow:0 3px 14px rgba(0,0,0,.8); animation: bfade .45s ease-out var(--at) both; }}
.pnote {{ font-family:Fredoka,Inter,sans-serif; font-weight:700; font-size:{24 if v else 22}px; letter-spacing:.06em; text-transform:uppercase; color:{C['muted']};
  margin-top:4px; animation: bfade .45s ease-out var(--at) both; }}
.btag {{ animation: bfade .45s ease-out var(--at) both; }}
@keyframes bfade {{ from {{ opacity:0; }} }}
</style>"""
    return css + "<div class='bbg'></div>" + title + "".join(out)


S.scene_bars = scene_bars
