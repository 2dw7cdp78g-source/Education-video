#!/usr/bin/env python3
"""Build a finished episode: long 16:9 video, vertical shorts, subtitles, thumbnail, upload text.

Usage:
    python3 pipeline/build.py episodes/01-civil-war-explained [--only long|shorts|thumb] [--fast]

Inputs (in the episode folder):
    episode.json            script, scenes, Burmese lines, shorts, sources
    audio/narration.*       your recorded voice (wav/m4a/mp3). If missing, a silent
                            DRAFT is built with estimated timing so you can preview.
Outputs: output/<episode-id>/
"""
import argparse
import hashlib
import os
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path

import scenes as S
import motion  # noqa: F401  (registers the Ep14 scene types and the "loom" theme)
import stick  # noqa: F401  (registers the stick-figure cartoon scene and the "doodle" theme)
import bars  # noqa: F401  (registers the "bars" comparison scene)
import evidence as EV

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
FPS = 25


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit(f"Command failed: {' '.join(map(str, cmd))[:300]}\n{r.stderr[-2000:]}")
    return r


# ---------------------------------------------------------------- audio & timing
def find_audio(ep_dir):
    """All narration* files in audio/, sorted by name (narration-1, narration-2, ... are joined in order)."""
    exts = {".wav", ".m4a", ".mp3", ".aac", ".flac", ".ogg", ".webm", ".mp4", ".mov"}
    d = ep_dir / "audio"
    return sorted(p for p in d.glob("narration*") if p.suffix.lower() in exts) if d.exists() else []


def join_audio(files, dst):
    """Join section recordings with a 1.2 s pause between them."""
    if len(files) == 1:
        return files[0]
    ins, parts = [], []
    for i, f in enumerate(files):
        ins += ["-i", str(f)]
        parts.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,apad=pad_dur=1.2[a{i}]")
    fc = ";".join(parts) + ";" + "".join(f"[a{i}]" for i in range(len(files))) + f"concat=n={len(files)}:v=0:a=1[out]"
    run(["ffmpeg", "-y", *ins, "-filter_complex", fc, "-map", "[out]", str(dst)])
    return dst


def duration(path):
    r = run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)])
    return float(r.stdout.strip())


def clean_audio(src, dst):
    """Voice cleanup: rumble filter, denoise, gentle compression, loudness -14 LUFS (YouTube standard)."""
    af = ("highpass=f=80,afftdn=nf=-25,"
          "acompressor=threshold=-20dB:ratio=3:attack=5:release=120,"
          "loudnorm=I=-14:TP=-1.5:LRA=11")
    run(["ffmpeg", "-y", "-i", str(src), "-af", af, "-ar", "48000", "-ac", "2", str(dst)])


def silences(path):
    r = subprocess.run(["ffmpeg", "-i", str(path), "-af", "silencedetect=noise=-38dB:d=0.28", "-f", "null", "-"],
                       capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(starts, ends))


def align(lines, audio):
    """Give each subtitle line a (start, end) by matching the script to pauses in the voice."""
    total = duration(audio)
    sil = silences(audio)
    sp_start = sil[0][1] if sil and sil[0][0] < 0.05 else 0.0
    sp_end = sil[-1][0] if sil and sil[-1][1] > total - 0.05 else total
    inner = [(a, b) for a, b in sil if a > sp_start + 0.1 and b < sp_end - 0.1]
    # Dynamic programming: choose one pause after each line (except the last) so that
    # every line's spoken length best matches its expected length from its character count.
    n = len(lines)
    w = [len(l["en"]) + 8 for l in lines]
    speech = (sp_end - sp_start) - sum(b - a for a, b in inner)
    rate = speech / sum(w)  # seconds per character of actual speech
    # candidate cut points: pause starts/ends; index 0 = speech start, M+1 = speech end
    pts = [(sp_start, sp_start)] + inner + [(sp_end, sp_end)]
    M = len(pts)
    pre = [0.0] * M  # cumulative silence length before each point, to measure speech only
    for j in range(1, M):
        pre[j] = pre[j - 1] + (pts[j - 1][1] - pts[j - 1][0])

    def cost(i, j0, j1):  # line i spoken between end of pause j0 and start of pause j1
        spoken = (pts[j1][0] - pts[j0][1]) - (pre[j1] - pre[j0 + 1])
        exp = w[i] * rate
        bonus = 0.6 * min(pts[j1][1] - pts[j1][0], 1.5) if j1 < M - 1 else 0
        return (spoken - exp) ** 2 / exp - bonus

    INF = float("inf")
    if M - 2 < n - 1:  # not enough pauses: fall back to proportional split
        t, edges = sp_start, [0.0]
        for i in range(n - 1):
            t += (sp_end - sp_start) * w[i] / sum(w)
            edges.append(t)
        edges.append(total)
        return [(edges[i], edges[i + 1]) for i in range(n)], total
    best = [[INF] * M for _ in range(n + 1)]
    back = [[-1] * M for _ in range(n + 1)]
    best[0][0] = 0.0
    for i in range(n):
        for j0 in range(M):
            if best[i][j0] == INF:
                continue
            lo = j0 + 1
            hi = M - (n - i - 1) - 1 if i < n - 1 else M - 1
            rng = range(lo, hi + 1) if i < n - 1 else [M - 1]
            for j1 in rng:
                c = best[i][j0] + cost(i, j0, j1)
                if c < best[i + 1][j1]:
                    best[i + 1][j1], back[i + 1][j1] = c, j0
    chain, j = [], M - 1
    for i in range(n, 0, -1):
        chain.append(j)
        j = back[i][j]
    chain.reverse()  # chain[i] = pause index ending line i
    bounds = [min(pts[j][1], pts[j][0] + 0.25) for j in chain[:-1]]
    edges = [0.0] + bounds + [total]
    return [(edges[i], edges[i + 1]) for i in range(len(lines))], total


def estimate(lines):
    t, out = 0.4, []
    for l in lines:
        d = max(1.6, len(l["en"].split()) / 2.5) + 0.35
        out.append((t, t + d))
        t += d
    out[0] = (0.0, out[0][1])
    return out, t + 0.6


# ---------------------------------------------------------------- subtitles
def ts_srt(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def ts_ass(t):
    cs = int(round(t * 100))
    return f"{cs // 360000}:{cs // 6000 % 60:02d}:{cs // 100 % 60:02d}.{cs % 100:02d}"


def write_srt(path, items, key):
    with open(path, "w", encoding="utf-8") as f:
        for n, (a, b, l) in enumerate(items, 1):
            f.write(f"{n}\n{ts_srt(a)} --> {ts_srt(b - 0.04)}\n{l[key]}\n\n")


def _my_chunks(text, limit):
    """Split a Burmese subtitle into short phrases: at ။ and ၊ first, then at the space nearest the middle.
    A line written with "|" marks (a line's "my_split") is split only at those marks, exactly as written."""
    if "|" in text:
        return [p.strip() for p in text.split("|") if p.strip()]
    parts, cur = [], ""
    for ch in text:
        cur += ch
        if ch in "။၊":
            parts.append(cur.strip()); cur = ""
    if cur.strip():
        parts.append(cur.strip())
    out = []

    digits = set("0123456789၀၁၂၃၄၅၆၇၈၉")
    units = ("ခုနှစ်", "ရက်", "နှစ်", "လ", "ကြိမ်", "ယောက်", "ဦး")

    def bad(t, i):
        """Splitting at space i would separate words that belong together (a number from its unit, a possessive from its noun)."""
        left, right = t[:i].split()[-1], t[i + 1:].split()[0]
        if left[-1] in digits:                        # ၁၉၀၉ | ခုနှစ်, ၃ | ရက်မှာ, နိုဝင်ဘာ ၃ ...
            return True
        if left in ("ဇန်နဝါရီ", "ဖေဖော်ဝါရီ", "မတ်", "ဧပြီ", "မေ", "ဇွန်", "ဇူလိုင်", "ဩဂုတ်", "စက်တင်ဘာ",
                    "အောက်တိုဘာ", "နိုဝင်ဘာ", "ဒီဇင်ဘာ", "ဇန်နဝါရီလ", "ဖေဖော်ဝါရီလ", "မတ်လ", "ဧပြီလ", "မေလ", "ဇွန်လ",
                    "ဇူလိုင်လ", "ဩဂုတ်လ", "စက်တင်ဘာလ", "အောက်တိုဘာလ", "နိုဝင်ဘာလ", "ဒီဇင်ဘာလ") and right[0] in digits:   # ဇန်နဝါရီ | ၂၂
            return True
        if right.startswith(units) and left[-1] in digits:
            return True
        if left.endswith("့") and not left.endswith(("တဲ့", "နဲ့", "လို့")) and len(left) <= 8:   # ကမ္ဘာ့ | ငြိမ်းချမ်းရေး (not "and"/"that"/"so")
            return True
        return False

    def cut(t):
        if len(t) <= limit or " " not in t:
            out.append(t); return
        mid = len(t) / 2
        sp = min((i for i, c in enumerate(t) if c == " "), key=lambda i: abs(i - mid) + (1000 if bad(t, i) else 0))
        if bad(t, sp):          # no good place to break: keep the phrase whole rather than split a date or name
            out.append(t); return
        cut(t[:sp].strip()); cut(t[sp + 1:].strip())
    for pt in parts:
        cut(pt)
    return _merge_orphans([o for o in out if o], limit + 4, "။၊", 4)


def _merge_orphans(chunks, cap, stops, short):
    """Never show a lone tiny word ("UN", "Dr.", "လူ") as its own phrase: join it to its neighbour if the result still fits."""
    out = list(chunks)
    i = 0
    while i < len(out):
        c = out[i]
        if len(c) <= short and len(out) > 1:
            if i + 1 < len(out) and not c.endswith(tuple(stops)) and len(c) + 1 + len(out[i + 1]) <= cap:
                out[i:i + 2] = [c + " " + out[i + 1]]; continue
            if i > 0 and not out[i - 1].endswith(tuple(stops)) and len(out[i - 1]) + 1 + len(c) <= cap:
                out[i - 1:i + 1] = [out[i - 1] + " " + c]; i -= 1; continue
        i += 1
    return out


_MONTHS = {"January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"}


def _en_bad(ws, k):
    """Splitting before word k would separate a date ("3 | November", "January | 1909") or a name ("General | Assembly")."""
    a, b = ws[k - 1], ws[k]
    num = lambda w: w.strip(",.:;").isdigit()
    if num(a) and (b.strip(",.:;") in _MONTHS or num(b)):
        return True
    if a in _MONTHS and num(b):
        return True
    if a[:1].isupper() and b[:1].isupper() and a[-1] not in ",.:;?!" and k > 1:
        return True
    return False


def _en_chunks(text, limit):
    """Split an English subtitle into short phrases: at sentence ends first, then at the word nearest the middle."""
    import re
    out = []

    def cut(t):
        ws = t.split()
        if len(t) <= limit or len(ws) < 2:
            out.append(t); return
        best = min(range(1, len(ws)), key=lambda k: abs(len(" ".join(ws[:k])) - len(t) / 2) + (1000 if _en_bad(ws, k) else 0))
        if _en_bad(ws, best) and len(t) <= limit * 1.4:   # slightly long line beats a split date or name
            out.append(t); return
        cut(" ".join(ws[:best])); cut(" ".join(ws[best:]))
    for pt in _en_sentences(text):
        cut(pt)
    return _merge_orphans(out, round(limit * 1.4), ".?!", 6)


def _en_sentences(text):
    """Split at sentence ends, but not after titles like Dr. or Mr."""
    import re
    return [x for x in re.split(r"(?<!\bDr\.)(?<!\bMr\.)(?<!\bMs\.)(?<!\bSt\.)(?<=[.?!])\s+", text.strip()) if x]


def _timed(a, b, chunks):
    tot = sum(len(c) for c in chunks) or 1
    t, res = a, []
    for c in chunks:
        d = (b - a) * len(c) / tot
        res.append((t, t + d, c)); t += d
    return res


def _spoken_weight(text):
    """Roughly how long a phrase takes to say: numbers take far longer to say than to read (84,537 -> eighty-four thousand ...)."""
    import re
    w = 0
    for tok in text.split():
        d = len(re.findall(r"[0-9\u1040-\u1049]", tok))
        if d:
            w += d * (9 if ("," in tok or d >= 5) else 5) + (6 if "." in tok.strip(".") else 0) + (8 if "%" in tok else 0) + 1
        else:
            w += len(tok) + 1
    return max(w, 1)


def _speech_starts(a, b, weights, segs, ends=None):
    """Start time of each phrase: share out the time the voice is actually speaking (pauses excluded) by spoken weight,
    then move each change to the moment the voice starts again after a nearby pause, so text and voice change together."""
    S = [(max(a, x), min(b, y)) for x, y in segs if y > a and x < b] or [(a, b)]
    total = sum(y - x for x, y in S)
    W = sum(weights) or 1
    starts, c = [a], 0
    for w in weights[:-1]:
        c += w
        target, acc, t = total * c / W, 0.0, None
        for x, y in S:
            if acc + (y - x) >= target:
                t = x + (target - acc); break
            acc += y - x
        t = S[-1][1] if t is None else t
        # pauses near the estimate: (time the voice starts again, pause length). A phrase that ends a sentence looks
        # further and prefers the long pause a sentence end makes.
        sent = bool(ends and ends[len(starts) - 1])
        reach = 1.6 if sent else 0.45
        near = [(S[i][0], S[i][0] - S[i - 1][1]) for i in range(1, len(S)) if abs(S[i][0] - t) <= reach]
        if near:
            t = min(near, key=lambda p: abs(p[0] - t) - (2.0 if sent else 0.4) * min(p[1], 1.0))[0] - 0.06
        starts.append(min(max(t, starts[-1] + 0.3), b - 0.3))
    return starts


def _timed_speech(a, b, chunks, segs, min_show=0.6):
    st = _speech_starts(a, b, [_spoken_weight(c) for c in chunks], segs, [c.rstrip().endswith((".", "?", "!", "။")) for c in chunks])
    ends = st[1:] + [b]
    d = [y - x for x, y in zip(st, ends)]
    m = min(min_show, (b - a) / max(len(d), 1) * 0.9)
    short = sum(m - x for x in d if x < m)
    spare = sum(x - m for x in d if x > m)
    if short > 0 and spare > 0:   # no phrase flashes by: borrow time from the longer phrases around it, same total
        k = min(1.0, short / spare)
        d = [m if x < m else x - (x - m) * k for x in d]
        st = [a]
        for x in d[:-1]:
            st.append(st[-1] + x)
    return [(st[i], st[i + 1] if i + 1 < len(st) else b, c) for i, c in enumerate(chunks)]


def _hold(items, min_d, cap, sep=" ", max_lines=None):
    """Burmese takes longer to read than English: join a phrase that would be on screen for less than min_d seconds to
    its neighbour (the shorter one, preferably inside the same sentence), as long as the joined phrase fits in cap."""
    items = list(items)
    skip = set()
    while True:
        short = [i for i, (x, y, c) in enumerate(items) if y - x < min_d and i not in skip]
        if not short or len(items) < 2:
            return items
        i = min(short, key=lambda k: items[k][1] - items[k][0])
        opts = []
        for j in (i - 1, i + 1):
            if 0 <= j < len(items):
                lo, hi = min(i, j), max(i, j)
                txt = items[lo][2] + sep + items[hi][2]
                if (len(txt) <= cap) if max_lines is None else (txt.count("\n") < max_lines):
                    crosses = items[lo][2].rstrip().endswith("။")
                    opts.append((crosses, items[j][1] - items[j][0], lo, hi, txt))
        if not opts:
            skip.add(i); continue
        _, _, lo, hi, txt = min(opts)
        items[lo:hi + 1] = [(items[lo][0], items[hi][1], txt)]
        skip = {k if k < lo else k - 1 for k in skip if k != lo and k != hi}


def _balance(items, min_d):
    """After _hold: a phrase still shorter than min_d (it could not be joined: too long together) borrows time from a
    neighbour that has more than min_d, by moving the boundary between them. Reading time beats exact sync."""
    items = [list(x) for x in items]
    for _ in range(4 * len(items)):
        short = [i for i, (x, y, _c) in enumerate(items) if y - x < min_d - 0.01]
        if not short:
            break
        i = min(short, key=lambda k: items[k][1] - items[k][0])
        need = min_d - (items[i][1] - items[i][0])
        best = None
        for j in (i + 1, i - 1):
            if 0 <= j < len(items):
                spare = (items[j][1] - items[j][0]) - min_d
                if spare > 0.05 and (best is None or spare > best[1]):
                    best = (j, spare)
        if not best:
            break
        j, spare = best
        give = min(need, spare)
        if j > i:
            items[i][1] += give; items[j][0] += give
        else:
            items[i][0] -= give; items[j][1] -= give
    return [tuple(x) for x in items]


def _balance_cross(ev, min_d, max_shift):
    """Like _balance, over the whole film: a Burmese event shorter than min_d takes time from a touching neighbour
    (also across a line boundary) that has more than min_d, but no boundary moves more than max_shift seconds from where
    the speech put it."""
    ev = [list(x) for x in ev]
    orig = [(x[0], x[1]) for x in ev]
    for _ in range(6 * len(ev)):
        moved = False
        for i in sorted(range(len(ev)), key=lambda k: ev[k][1] - ev[k][0]):
            need = min_d - (ev[i][1] - ev[i][0])
            if need <= 0.01:
                continue
            for j in (i + 1, i - 1):
                if not (0 <= j < len(ev)) or abs((ev[j][0] if j > i else ev[j][1]) - (ev[i][1] if j > i else ev[i][0])) > 0.05:
                    continue   # only touching neighbours
                spare = (ev[j][1] - ev[j][0]) - min_d
                if j > i:
                    room = orig[i][1] + max_shift - ev[i][1]
                else:
                    room = ev[i][0] - (orig[i][0] - max_shift)
                give = min(need, spare, room)
                if give > 0.02:
                    if j > i:
                        ev[i][1] += give; ev[j][0] += give
                    else:
                        ev[i][0] -= give; ev[j][1] -= give
                    need -= give; moved = True
                if need <= 0.01:
                    break
        if not moved:
            break
    return [tuple(x) for x in ev]


_MY_FONT = {}


def _my_width(text, px=77):
    """Rendered width of one Burmese subtitle line in px (Noto Sans Myanmar at the subtitle size)."""
    if px not in _MY_FONT:
        from PIL import ImageFont
        _MY_FONT[px] = ImageFont.truetype(str(HERE / "fonts" / "NotoSansMyanmar-Bold.ttf"), px)
    return _MY_FONT[px].getlength(text)


def _pack_lines(phrases, max_px, px):
    """Greedy: put whole hand-broken phrases side by side on one line while the line fits in max_px."""
    lines = []
    for p in phrases:
        if lines and _my_width(lines[-1] + " " + p, px) <= max_px:
            lines[-1] += " " + p
        else:
            lines.append(p)
    return lines


def _hold_pack(items, min_d, max_px, px):
    """Like _hold for hand-broken Burmese, but whole phrases may share a line (a phrase is never split), so one subtitle
    can carry three or four short phrases in its two lines. Tries every grouping of the line's phrases and keeps the one
    whose shortest subtitle is longest (up to min_d), then the one that crosses fewest sentence ends, then the finest."""
    from functools import lru_cache
    items = list(items)
    n = len(items)
    if n < 2:
        return items
    flat = [c.split("\n") for _x, _y, c in items]

    @lru_cache(None)
    def lines(i, j):   # phrases i..j-1 packed into lines, or None when more than two lines are needed
        ls = _pack_lines([p for k in range(i, j) for p in flat[k]], max_px, px)
        return ls if len(ls) <= 2 else None

    best = None
    for mask in range(1 << (n - 1)):
        cuts = [0] + [k + 1 for k in range(n - 1) if mask >> k & 1] + [n]
        groups = list(zip(cuts, cuts[1:]))
        if any(lines(i, j) is None for i, j in groups):
            continue
        durs = [items[j - 1][1] - items[i][0] for i, j in groups]
        cross = sum(1 for i, j in groups for k in range(i, j - 1) if items[k][2].rstrip().endswith("။"))
        key = (round(min(min(durs), min_d), 2), -cross, len(groups), min(durs))
        if best is None or key > best[0]:
            best = (key, groups)
    if best is None:
        return items
    return [(items[i][0], items[j - 1][1], "\n".join(lines(i, j))) for i, j in best[1]]


def _timed_my(a, b, l, limit, min_d=None, cap=None, pack=None):
    """Burmese phrases: each Burmese sentence follows its English sentence; inside it, phrases share its speaking time.
    pack = (max line px, font px): episode key "subtitle_my_pack" lets short phrases share a line (off by default)."""
    import re
    out = _timed_my_raw(a, b, l, limit)
    if l.get("my_split") and pack:
        return _balance(_hold_pack(out, min_d or 2.0, *pack), min_d or 2.0)
    if l.get("my_split"):   # hand-broken phrases: each is one line; a subtitle shows at most two of them
        return _balance(_hold(out, min_d or 2.0, 0, sep="\n", max_lines=2), min_d or 2.0)
    return _balance(_hold(out, min_d, cap or round(limit * 2)), min_d) if min_d else out


def _timed_my_raw(a, b, l, limit):
    import re
    segs = l.get("_segs")
    if not segs:
        return _timed(a, b, _my_chunks(l.get("my_split") or l["my"], limit))
    segs = [(a + x, a + y) for x, y in segs]
    en_s = _en_sentences(l["en"])
    my_s = [x.strip(" |") for x in re.split(r"(?<=။)", l.get("my_split") or l["my"]) if x.strip(" |")]
    if len(en_s) != len(my_s) or len(en_s) < 2:
        return _timed_speech(a, b, _my_chunks(l.get("my_split") or l["my"], limit), segs)
    st = _speech_starts(a, b, [_spoken_weight(x) for x in en_s], segs, [True] * len(en_s)) + [b]
    out = []
    for k, sent in enumerate(my_s):
        cs = [p.strip() for p in sent.split("|") if p.strip()] if l.get("my_split") else _my_chunks(sent, limit)
        out += _timed_speech(st[k], st[k + 1], cs, segs)
    return out


def write_ass(path, items, vertical, english, burmese=True, scale=1.0, my_scale=None, v_margins=None, my_bold=False,
              chunk=None, en_chunk=None, pop=False, my_min=None, my_cap=None, my_top=None, my_pop=True, my_box=True,
              my_cross=None, my_pack=None, my_latin=None):
    """my_cross (seconds): let a too-short Burmese phrase borrow reading time across a line boundary, moving no
    boundary more than this far from the speech (episode key "subtitle_my_cross"; off by default).
    my_top (vertical only): hang the Burmese block from this many px below the top of the frame, so a phrase that
    wraps to a third line grows down into free space instead of up into the English line."""
    my_scale = my_scale or scale
    if vertical:
        W, H = 1080, 1920
        en_v, my_v = v_margins or (640, 400)
        st = [("EN", "Inter", round(56 * scale), 1, 2, en_v), ("MY", "Noto Sans Myanmar", round(52 * my_scale), 0, 2, my_v)]
    else:
        W, H = 1920, 1080
        st = [("EN", "Inter", round(44 * scale), 1, 2, 150), ("MY", "Noto Sans Myanmar", round(48 * my_scale), 0, 2, 56)]
    my_margin = st[1][5]
    my_align = 2
    if vertical and my_top:
        my_margin, my_align = my_top, 8
    en_margin = st[0][5] if vertical else (my_margin + round(110 * my_scale) if burmese else 52)
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: EN,{st[0][1]},{st[0][2]},&H00FFFFFF,&H00FFFFFF,&H00141B0E,&H96141B0E,{-1 if vertical else 0},0,0,0,100,100,0,0,{3 if not vertical else 1},{10 if not vertical else 5},0,2,{90 if vertical else 200},{90 if vertical else 200},{en_margin},1
Style: MY,{st[1][1]},{st[1][2]},&H0066E0FF,&H0066E0FF,&H00141B0E,&H50141B0E,{-1 if my_bold else 0},0,0,0,100,100,0,0,{3 if my_box else 1},{12 if my_box else 4},{0 if my_box else 1},{my_align},{50 if vertical else 120},{50 if vertical else 120},{my_margin},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    esc = lambda s: s.replace("{", "(").replace("}", ")").replace("\n", "\\N")
    if my_latin:   # Latin words inside a Burmese line: drawn at the Burmese letters' visual size (they render much larger)
        import re as _re
        k = round(float(my_latin) * 100)
        _lat = _re.compile(r"(?<![A-Za-z])[A-Za-z][A-Za-z0-9'’.\-]*(?:[ ,]+[A-Za-z0-9][A-Za-z0-9'’.\-]*)*")
        my_esc = lambda s: "\\N".join(_lat.sub(lambda m: f"{{\\fscx{k}\\fscy{k}}}{m.group(0)}{{\\fscx100\\fscy100}}", esc(part))
                                       for part in s.split("\n"))
    else:
        my_esc = esc
    with open(path, "w", encoding="utf-8") as f:
        f.write(hdr)
        if chunk:  # one short phrase at a time; English and Burmese each follow their own rhythm
            def zoom(x, y, big):
                """Fast zoom: each phrase pops in from small, overshoots, settles, then zooms out as it leaves."""
                if not pop or (big and not my_pop):   # my_pop False: Burmese appears still (a zoom re-wraps it mid-animation)
                    return ""
                ms = round((y - 0.04 - x) * 1000)
                o = 118 if big else 110
                tail = f"\\t({ms - 110},{ms},\\fscx70\\fscy70\\alpha&HFF&)" if ms > 400 else ""
                return f"{{\\fscx45\\fscy45\\t(0,110,\\fscx{o}\\fscy{o})\\t(110,200,\\fscx100\\fscy100){tail}}}"
            myev = []   # with my_cross: Burmese events are balanced across lines before writing
            for a, b, l in items:
                env, myv = l.get("sub_v") or (0, 0)   # per-line subtitle height (0 = the style's), e.g. above a presenter
                if english:
                    en_cs = _en_chunks(l["en"], en_chunk or 34)
                    timed = (_timed_speech(a, b, en_cs, [(a + x, a + y) for x, y in l["_segs"]]) if l.get("_segs")
                             else _timed(a, b, en_cs))
                    for x, y, c in timed:
                        f.write(f"Dialogue: 0,{ts_ass(x)},{ts_ass(y - 0.04)},EN,,0,0,{env},,{zoom(x, y, False)}{esc(c)}\n")
                if burmese and l.get("my"):
                    nowrap = "{\\q2}" if l.get("my_split") else ""   # hand-broken lines: never re-wrap them
                    pk = (float(my_pack), round(48 * my_scale)) if my_pack and not vertical else (
                        (float(my_pack), round(52 * my_scale)) if my_pack else None)
                    for x, y, c in _timed_my(a, b, l, chunk, my_min, my_cap, pk):
                        if my_cross:
                            myev.append([x, y, c, myv, nowrap]); continue
                        y_end = y if not my_pop else y - 0.04   # still Burmese: no blank frame between phrases
                        f.write(f"Dialogue: 0,{ts_ass(x)},{ts_ass(y_end)},MY,,0,0,{myv},,{zoom(x, y, True)}{nowrap}{my_esc(c)}\n")
            if my_cross and myev:
                for x, y, c, myv, nowrap in _balance_cross(myev, my_min or 2.0, float(my_cross)):
                    y_end = y if not my_pop else y - 0.04
                    f.write(f"Dialogue: 0,{ts_ass(x)},{ts_ass(y_end)},MY,,0,0,{myv},,{zoom(x, y, True)}{nowrap}{my_esc(c)}\n")
            return
        for a, b, l in items:
            if vertical and english and burmese and l.get("my"):
                # one event, English stacked directly on the Burmese: libass can never shove them apart
                f.write(f"Dialogue: 0,{ts_ass(a)},{ts_ass(b - 0.04)},MY,,70,70,0,,"
                        f"{{\\rEN}}{esc(l['en'])}\\N{{\\fs22}} \\N{{\\rMY}}{esc(l['my'])}\n")
                continue
            if english:
                f.write(f"Dialogue: 0,{ts_ass(a)},{ts_ass(b - 0.04)},EN,,0,0,0,,{esc(l['en'])}\n")
            if burmese and l.get("my"):
                f.write(f"Dialogue: 0,{ts_ass(a)},{ts_ass(b - 0.04)},MY,,0,0,0,,{esc(l['my'])}\n")


# ---------------------------------------------------------------- visuals
def reveal_states(scene):
    """For each line in a scene, how many reveal items are visible (None = no reveal)."""
    m = len(scene["lines"])
    if not scene.get("reveal"):
        return [None] * m
    n = len(scene.get("items") or scene.get("messages"))
    at = scene.get("reveal_at") or [min(i, m - 1) if m >= n else math.floor(i * m / n) for i in range(n)]
    return [sum(1 for x in at if x <= j) for j in range(m)]


def plan_segments(ep, times):
    """Split the timeline into visual segments: (scene_idx, state, start, end)."""
    segs, k = [], 0
    for si, sc in enumerate(ep["scenes"]):
        states = reveal_states(sc)
        for j, stt in enumerate(states):
            a, b = times[k]
            per = sc["lines"][j].get("person")
            if segs and segs[-1][0] == si and segs[-1][1] == stt and segs[-1][4] == per:
                segs[-1][3] = b
            else:
                segs.append([si, stt, a, b, per])
            k += 1
    return segs


def render_pngs(jobs, work):
    if not jobs:
        return
    jf = work / "jobs.json"
    jf.write_text(json.dumps(jobs))
    run(["node", str(HERE / "render.js"), str(jf)], cwd=str(HERE))


def assemble(seg_files, audio, ass, out, fast, audio_filter=None, vertical=None):
    lst = out.with_suffix(".txt")
    lst.write_text("".join(f"file '{p}'\n" for p in seg_files))
    cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(audio)]
    vf = f"ass={ass}:fontsdir={HERE / 'fonts'}"
    logo = CHANNEL.get("logo")
    wm = CHANNEL.get("watermark") or {}
    # The RBS watermark is mandatory on every video (copyright protection against re-uploads): refuse to build without it
    if not (wm.get("file") and (HERE / wm["file"]).exists() and logo and (HERE / logo).exists()):
        raise SystemExit("RBS watermark or logo missing: every video must carry the corner logo and the centre watermark "
                         "(pipeline/channel.json 'logo' and 'watermark', files in pipeline/assets/).")
    if logo and (HERE / logo).exists():
        # channel logo, small, top-right corner, on every frame
        if vertical is None:
            vertical = "short" in out.name
        size, margin = (96, 18) if vertical else (104, 22)
        cmd += ["-i", str(HERE / logo)]
        pre = ""
        if wm.get("file") and (HERE / wm["file"]).exists():
            # faint RBS mark in the middle of every frame, under the subtitles: cropping the corner logo off
            # doesn't remove it
            ws = wm.get("size_v", 460) if vertical else wm.get("size_h", 380)
            cmd += ["-i", str(HERE / wm["file"])]
            pre = (f"[3:v]scale={ws}:{ws},format=rgba,colorchannelmixer=aa={wm.get('opacity', 0.16)}[wm];"
                   f"[0:v][wm]overlay=(W-w)/2:(H-h)/2[v00];[v00]")
        else:
            pre = "[0:v]"
        cmd += ["-filter_complex",
                f"{pre}{vf}[v0];[2:v]scale={size}:{size},format=rgba,colorchannelmixer=aa=0.95[lg];"
                f"[v0][lg]overlay=W-w-{margin}:{margin}[v]", "-map", "[v]", "-map", "1:a"]
    else:
        cmd += ["-vf", vf]
    if audio_filter:
        cmd += ["-af", audio_filter]
    cmd += ["-c:v", "libx264", "-preset", "veryfast" if fast else "medium", "-crf", "19", "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)]
    run(cmd)
    lst.unlink()


def render_parallel(jobs, work, name, workers=3):
    """Render animated segment jobs across several Chromium processes."""
    if not jobs:
        return
    # longest first, round-robin, so workers finish at about the same time
    order = sorted(range(len(jobs)), key=lambda i: -jobs[i]["dur"])
    chunks = [[jobs[i] for i in order[w::workers]] for w in range(workers)]
    procs = []
    for w, ch in enumerate(chunks):
        if not ch:
            continue
        jf = work / f"{name}_jobs{w}.json"
        jf.write_text(json.dumps(ch))
        procs.append(subprocess.Popen(["node", str(HERE / "render.js"), str(jf)], cwd=str(HERE),
                                      stdout=subprocess.DEVNULL, stderr=subprocess.PIPE, text=True))
    failed = None
    for p in procs:
        _, err = p.communicate()
        if p.returncode:
            failed = err
    if failed:
        for j in jobs:
            Path(j.get("sig", "/nonexistent")).unlink(missing_ok=True)
        sys.exit(f"Render failed:\n{failed[-2000:]}")


def segment_context(segs):
    """For each segment: does its scene start here, is a new item revealed, scene-relative time."""
    span = {}
    for si, stt, a, b, *_ in segs:
        lo, hi = span.get(si, (a, b))
        span[si] = (min(lo, a), max(hi, b))
    ctx, prev = [], None
    for si, stt, a, b, per in segs:
        first = prev is None or prev[0] != si
        new = (not first) and stt is not None and prev[1] is not None and stt > prev[1]
        ctx.append({"enter": first, "new": new, "person_key": per,
                    "person_enter": bool(per) and (prev is None or prev[2] != per),
                    "t0": a - span[si][0], "sd": span[si][1] - span[si][0]})
        prev = (si, stt, per)
    return ctx


def overlay_presenter(raw, out, pres, ss, fade_in, fade_out_at, dur, W, H, fast):
    """Lay a cut-out presenter (a video with alpha, e.g. VP9 WebM made by presenter.py) over a rendered segment.
    pres: {src, w (px wide), bottom (y of its bottom edge), x (left edge; centred if absent)}.
    ss: where in the presenter clip this segment starts. fade_in: fade in at the segment start.
    fade_out_at: segment-local time to start a 0.35 s fade out (None for no fade)."""
    src = pres["src"]
    w = pres.get("w", 560)
    x = pres.get("x", f"({W}-w)/2")
    fades = []
    if fade_in:
        fades.append("fade=t=in:st=0:d=0.35:alpha=1")
    if fade_out_at is not None:
        fades.append(f"fade=t=out:st={max(0.0, fade_out_at):.3f}:d=0.35:alpha=1")
    chain = ",".join([f"scale={w}:-2", "format=yuva420p", *fades])
    cmd = ["ffmpeg", "-y", "-v", "error", "-i", str(raw)]
    if str(src).endswith(".webm"):
        cmd += ["-c:v", "libvpx-vp9"]     # the native VP9 decoder drops the alpha channel
    cmd += ["-ss", f"{ss:.3f}", "-i", str(src), "-filter_complex",
            f"[1:v]{chain}[p];[0:v][p]overlay=x={x}:y={pres.get('bottom', H - 740)}-h:eof_action=pass:format=auto[v]",
            "-map", "[v]", "-t", f"{dur:.3f}", "-r", str(FPS), "-c:v", "libx264", "-preset", "ultrafast" if fast else "veryfast",
            "-crf", "16", "-pix_fmt", "yuv420p", str(out)]
    run(cmd)
    Path(raw).unlink(missing_ok=True)


CUE_KEYS = ("at", "out", "shrink_at", "split_at", "cam_t", "draw_at", "dim_at", "strike_at", "countries_at", "rows_at")


def _cue_time(cue, lines):
    """"@phrase", "@phrase+0.4", "@#2" (start of the scene's third line), "@#2-0.3" -> seconds from the scene start.
    lines: [(start, end, line)] of this scene, times relative to the scene start. A phrase is found in the spoken text
    ("say") or the English line; its time is its character position spread over the voiced parts of that line."""
    m = re.match(r"^@(.*?)([+-]\d+(?:\.\d+)?)?$", cue)
    body, off = m.group(1), float(m.group(2) or 0)
    if body.startswith("#"):
        a, _b, _l = lines[int(body[1:])]
        return round(a + off, 3)
    for a, b, l in lines:
        for txt in (l.get("say"), l["en"]):
            if not txt:
                continue
            k = txt.lower().find(body.lower())
            if k < 0:
                continue
            f = k / max(1, len(txt))
            segs = [(a + x, a + y) for x, y in l.get("_segs") or []] or [(a, b)]
            want = f * sum(y - x for x, y in segs)
            for x, y in segs:
                if want <= y - x:
                    return round(x + want + off, 3)
                want -= y - x
            return round(segs[-1][1] + off, 3)
    raise SystemExit(f"Cue {cue!r}: phrase not found in this scene's narration")


def resolve_cues(obj, lines):
    """Copy of a scene with every "@..." cue in CUE_KEYS replaced by seconds from the scene start."""
    if isinstance(obj, dict):
        def one(k, v):
            if k == "lines":
                return v
            if k in CUE_KEYS and isinstance(v, str) and v.startswith("@"):
                return _cue_time(v, lines)
            if k in CUE_KEYS and isinstance(v, list):
                return [_cue_time(x, lines) if isinstance(x, str) and x.startswith("@") else x for x in v]
            return resolve_cues(v, lines)
        return {k: one(k, v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [resolve_cues(x, lines) for x in obj]
    return obj


def build_video(ep, segs, items, audio, total, out_dir, work, vertical, name, fast, hook="", endcard=None,
                audio_filter=None, english=None, presenter=None):
    """presenter: a cut-out presenter over the whole video (not the end card), its clip time = video time."""
    if presenter and not os.path.exists(presenter["src"]):
        print(f"  WARNING: presenter clip missing: {presenter['src']} (building without it)")
        presenter = None
    if presenter and presenter.get("sub_v"):   # lift the subtitles above the presenter
        items = [(x, y, {**l, "sub_v": l.get("sub_v") or presenter["sub_v"]}) for x, y, l in items]
    p_end = max((b for si, _, _, b, _ in segs if si >= 0), default=0.0)
    tag = "v" if vertical else "h"
    W, H = (1080, 1920) if vertical else (1920, 1080)
    jobs, files, overlays = [], [], []
    ctxs = segment_context(segs)
    line_starts = {}   # scene -> start time of each of its narration lines (for per-line evidence tags, bar timings)
    for a_, _b, l_ in items:
        line_starts.setdefault(l_["scene"], []).append(a_)
    scene_lines = {}   # scene -> [(start, end, line)] relative to the scene start, for "@word" cues
    for (si, stt, a, b, per), ctx in zip(segs, ctxs):
        if si >= 0 and si not in scene_lines:
            z = a - ctx["t0"]
            scene_lines[si] = [(x - z, y - z, l_) for x, y, l_ in items if l_["scene"] == si]
    for i, ((si, stt, a, b, per), ctx) in enumerate(zip(segs, ctxs)):
        sc = ep["scenes"][si] if si >= 0 else endcard
        if si >= 0 and "@" in json.dumps(sc, ensure_ascii=False):
            sc = resolve_cues(sc, scene_lines[si])
        ctx["hook_enter"] = i == 0
        ctx["person"] = ep.get("people", {}).get(per) if per else None
        ctx["line_t"] = [round(x - (a - ctx["t0"]), 3) for x in line_starts.get(si, [])] if si >= 0 else []
        frames = round(b * FPS) - round(a * FPS)
        key = f"{name}_{i:03d}"
        htmlp = work / f"{key}.html"
        htmlp.write_text(S.render_scene(sc, tag, stt, hook=hook if si >= 0 else "", ctx=ctx, seed=si * 7 + 3),
                         encoding="utf-8")
        mp4 = work / f"{key}.mp4"
        html_text = htmlp.read_text(encoding="utf-8")
        check = None
        if si >= 0:
            EV.check_scene_html(sc, html_text, f"{name}, scene {si} ({sc.get('type')})")   # a reconstruction must carry its label
            wins = [(max(0.0, x - ctx["t0"]), min(frames / FPS, y - ctx["t0"]))
                    for x, y in EV.recon_windows(sc, ctx["sd"], ctx["line_t"])]
            wins = [w for w in wins if w[1] - w[0] > 0.02]
            if wins:
                check = {"sel": "[data-recon]", "windows": wins}
        # include every referenced file's size and mtime, so a replaced photo is re-rendered
        refs = sorted(set(re.findall(r"file://([^'\")]+)", html_text)))
        stamp = "|".join(f"{r}:{os.path.getsize(r)}:{os.path.getmtime(r)}" for r in refs if os.path.exists(r))
        pres = sc.get("presenter") if si >= 0 and sc and sc.get("presenter") and os.path.exists(sc["presenter"]["src"]) else None
        if pres:   # a cut-out presenter laid over this one scene; the clip starts with the scene
            po = (ctx["t0"], ctx["t0"] < 0.4, ctx["sd"] - ctx["t0"] - 0.35)
        elif presenter and si >= 0:   # one presenter across the whole video
            pres = presenter
            po = (a, a < 0.4, (b - a) - 0.35 if b >= p_end - 0.01 else None)
        if pres:
            stamp += f"|presenter:{json.dumps(pres, sort_keys=True)}:{os.path.getmtime(pres['src'])}:{po}"
        sig = hashlib.sha1(f"{html_text}|{stamp}|{frames}|{W}x{H}|{fast}".encode()).hexdigest()
        sigf = mp4.with_suffix(".sig")
        files.append(mp4)
        if mp4.exists() and sigf.exists() and sigf.read_text() == sig:
            continue  # unchanged since the last build: reuse the rendered segment
        sigf.unlink(missing_ok=True)  # the marker is written only after this segment has rendered
        raw = work / f"{key}_raw.mp4" if pres else mp4
        if pres:
            overlays.append((raw, mp4, pres, *po, frames / FPS))
        jobs.append({"html": str(htmlp), "mp4": str(raw), "w": W, "h": H, "dur": frames / FPS, "fps": FPS,
                     "preset": "ultrafast" if fast else "veryfast", "sig": str(sigf), "sigval": sig})
        if check:
            jobs[-1]["check"] = check
    print(f"  [{name}] rendering {len(jobs)} of {len(files)} animated segments (rest unchanged) ...", flush=True)
    render_parallel(jobs, work, name)
    for raw, mp4, pres, ss, fin, fout, dur in overlays:
        overlay_presenter(raw, mp4, pres, ss, fin, fout, dur, W, H, fast)
    for j in jobs:  # mark as done only now, so an interrupted build never reuses a stale segment
        if Path(j["mp4"]).exists():
            Path(j["sig"]).write_text(j["sigval"])
    ass = work / f"{name}.ass"
    if english is None:
        english = (vertical and ep.get("burn_english_vertical", True)) or (not vertical and ep.get("burn_english_long", False))
    sub = {**ep, **(ep.get("long_subtitles", {}) if not vertical else {})}  # the long video can override subtitle sizes
    write_ass(ass, items, vertical, english=english, scale=sub.get("subtitle_scale", 1.0),
              my_scale=sub.get("subtitle_my_scale"), v_margins=sub.get("subtitle_v_margins"), my_bold=sub.get("subtitle_my_bold", False),
              chunk=sub.get("subtitle_chunk"), en_chunk=sub.get("subtitle_en_chunk"),
              pop=sub.get("subtitle_pop", False), my_min=sub.get("subtitle_my_min"), my_cap=sub.get("subtitle_my_cap"), my_cross=sub.get("subtitle_my_cross"), my_pack=sub.get("subtitle_my_pack"), my_latin=sub.get("subtitle_my_latin_scale"),
              my_top=sub.get("subtitle_my_top"), my_pop=sub.get("subtitle_my_pop", True),
              my_box=sub.get("subtitle_my_box", True))
    out = out_dir / f"{name}.mp4"
    assemble(files, audio, ass, out, fast, audio_filter, vertical=vertical)
    return out


# ---------------------------------------------------------------- upload text
def fmt_clock(t):
    t = int(t)
    return f"{t // 3600}:{t // 60 % 60:02d}:{t % 60:02d}" if t >= 3600 else f"{t // 60}:{t % 60:02d}"


def write_upload(ep, segs, total, out_dir, draft):
    chapters = [(0, ep["scenes"][0].get("chapter_label", "Intro"))]
    seen = set()
    for si, stt, a, b, *_ in segs:
        sc = ep["scenes"][si]
        label = sc["title"] if sc["type"] == "chapter" else (sc.get("chapter_label") if si else None)
        if label and si not in seen:
            seen.add(si)
            chapters.append((a, label))
    up = ep.get("upload", {})
    lines = [f"# Upload kit: {ep['title']}", ""]
    if draft:
        lines += ["> **DRAFT**: built without narration audio. Timings are estimates. Do not upload.", ""]
    lines += ["## YouTube (long video: `long.mp4`)", "", "**Title options**", ""]
    lines += [f"- {t}" for t in up.get("titles", [ep["title"]])]
    lines += ["", "**Description** (copy everything in the box)", "", "```"]
    lines += [up.get("description", ""), ""]
    if len(chapters) >= 3:
        lines += ["Chapters"] + [f"{fmt_clock(t)} {n}" for t, n in chapters] + [""]
    if ep.get("sources"):
        lines += ["Sources"] + [f"- {s}" for s in ep["sources"]] + [""]
    credits = []
    for sc in ep["scenes"] + [ep.get("thumbnail") or {}]:
        c = (sc.get("bg") or {}).get("credit_full")
        if c and c not in credits:
            credits.append(c)
    for sc in ep["scenes"]:  # pictures shown inside a beat (e.g. maps) take their credit from credits.json beside them
        for it in sc.get("items") or []:
            if isinstance(it, dict) and it.get("img"):
                cf = Path(it["img"]).parent / "credits.json"
                c = (json.loads(cf.read_text()).get(Path(it["img"]).stem) or {}).get("full") if cf.exists() else None
                if c and c not in credits:
                    credits.append(c)
    for p in ep.get("people", {}).values():
        if p.get("credit_full") and p["credit_full"] not in credits:
            credits.append(p["credit_full"])
    if credits:
        lines += ["Photo credits (Wikimedia Commons)"] + [f"- {c}" for c in credits] + [""]
    if ep.get("author_intro", True):
        lines += ["About the author", CHANNEL["author"]["bio"], ""]
    lines += [up.get("footer", "")]
    lines += ["```", "", f"**Tags:** {', '.join(up.get('tags', []))}", "",
              "**Subtitles:** upload `en.srt` (English) and `my.srt` (Burmese) under Subtitles.", "",
              "**Altered or synthetic content:** answer *No*. An AI narrator that doesn't imitate a real person doesn't need this label. The AI voice is already disclosed in the description.", ""]
    for sh in ep.get("shorts", []):
        lines += [f"## Short: `{sh['id']}.mp4`", "", f"**Caption:** {sh.get('caption', sh.get('hook', ''))}", "",
                  f"**Hashtags:** {' '.join(sh.get('hashtags', up.get('hashtags', [])))}", ""]
        if sh.get("altered"):   # e.g. a real person's face lip-synced by AI: YouTube asks for the label
            lines += [f"**Altered or synthetic content:** answer *Yes* for this Short. {sh['altered']}", ""]
    (out_dir / "upload.md").write_text("\n".join(lines), encoding="utf-8")



CHANNEL = json.loads((HERE / "channel.json").read_text(encoding="utf-8"))


def apply_channel_defaults(ep):
    """Every episode: author intro after the title scene, and the standard channel outro at the end."""
    sc = ep["scenes"]
    if ep.get("author_intro", True):
        a = CHANNEL["author"]
        ti = next((i for i, s in enumerate(sc) if s["type"] == "title"), 0)
        tags = a["tags"]
        author = {"type": "author", "name": a["name"], "role": a["role"], "tags": tags, "items": tags,
                  "photo": str((HERE / a["photo"]).resolve()) if a.get("photo") else None,
                  "reveal": True, "reveal_at": [1, 1, 2, 2][:len(tags)], "lines": a["lines"]}
        sc.insert(ti + 1, author)
        for sh in ep.get("shorts", []):
            sh["scenes"] = [i + 1 if i > ti else i for i in sh["scenes"]]
    if ep.get("standard_outro", True):
        while sc and sc[-1]["type"] in ("endcard", "outro"):
            sc.pop()
        o = dict(CHANNEL["outro"])
        o["items"] = [o["title"]] + o["actions"]
        o["reveal"], o["reveal_at"] = True, [0, 1, 2]
        sc.append(o)
    ep.setdefault("short_cta", CHANNEL.get("short_cta", "Full video on YouTube"))
    apply_pronunciations(sc)


def apply_pronunciations(scenes):
    """Pronunciation rules: change only what the AI voice says, never the on-screen spelling."""
    pron = CHANNEL.get("pronunciations", {})
    for s in scenes:
        for l in s.get("lines", []):
            say = l.get("say", l["en"])
            for word, spoken in pron.items():
                say = say.replace(word, spoken)
            if say != l["en"]:
                l["say"] = say


def resolve_scene_paths(scenes, ep_dir):
    """Image paths in scenes are relative to the episode folder: make them absolute (a missing photo is skipped)."""
    for sc in scenes:
        if sc["type"] in ("shot", "book"):
            sc["src"] = str((ep_dir / sc["src"]).resolve())
    for sc in scenes:  # pictures inside story beats (maps etc.) are relative to the episode folder too
        for it in sc.get("items") or []:
            if isinstance(it, dict) and it.get("img") and not it["img"].startswith("/"):
                it["img"] = str((ep_dir / it["img"]).resolve())
    for sc in scenes:   # reel shots and single photos given relative to the episode folder
        for sh in sc.get("shots") or []:
            for p in ([sh] + list(sh.get("pair", []))) if isinstance(sh, dict) else []:
                if p.get("src") and not p["src"].startswith("/"):
                    p["src"] = str((ep_dir / p["src"]).resolve())
        if isinstance(sc.get("photo"), str) and sc["photo"] and not sc["photo"].startswith("/"):
            sc["photo"] = str((ep_dir / sc["photo"]).resolve())
    for sc in scenes:  # image paths are relative to the episode folder
        if sc.get("bg"):
            p = (ep_dir / sc["bg"]["src"]).resolve()
            if p.exists():
                sc["bg"]["src"] = str(p)
            else:
                if sc["bg"].get("reconstruction"):
                    raise SystemExit(f"Reconstruction image missing: {sc['bg']['src']}")
                print(f"  (photo missing, skipped: {sc['bg']['src']})")
                del sc["bg"]


# platform length limits in seconds (docs/FORMAT.md): (min, max)
LIMITS = {"tiktok": (30, 75), "reel-ig": (30, 90), "reel-fb": (60, 120), "short": (0, 180)}


def limits_for(name, declared=None):
    if declared:
        return tuple(declared)
    for k, v in LIMITS.items():
        if name.startswith(k):
            return v
    return None


def narrate_timeline(ep, scenes, ep_dir, out_dir, work, args, prefix=""):
    """Voice (recorded, AI or silent draft) and timing for a list of scenes, with the music bed mixed under it.
    prefix "" is the episode's main timeline (files narration_ai.wav etc., exactly as before); a platform piece uses
    its own prefix so its narration is cached separately. Returns (items, total, audio, lines, times, draft)."""
    lines = [dict(l, scene=si) for si, sc in enumerate(scenes) for l in sc["lines"]]
    for l in lines:   # recorded clips are given relative to the episode folder
        if l.get("clip") and not os.path.isabs(l["clip"]):
            l["clip"] = str((ep_dir / l["clip"]).resolve())
    found = find_audio(ep_dir) if not prefix else []   # recorded narration belongs to the main timeline only
    use_ai = not found and ep.get("ai_voice") and not args.silent
    draft = not found and not use_ai
    src = join_audio(found, work / "narration_joined.wav") if found else None
    if use_ai:
        import tts
        print(f"Generating AI narration{' for ' + prefix.rstrip('_') if prefix else ''} "
              f"(voice: {ep['ai_voice'].get('blend') or ep['ai_voice'].get('voice')})")
        audio = out_dir / f"{prefix}narration_ai.wav"
        chapters = {i for i, sc in enumerate(scenes) if sc["type"] == "chapter"}
        key = hashlib.sha1(json.dumps([[l.get("say", l["en"]), l["scene"], l.get("pause", 0),
                                         [l["clip"], os.path.getmtime(l["clip"]), l.get("clip_range")] if l.get("clip") else 0]
                                        + ([l["max_pause"]] if l.get("max_pause") else []) for l in lines] + [ep["ai_voice"], sorted(chapters), "speech-segments-v1"]).encode()).hexdigest()
        cache = out_dir / f"{prefix}narration_ai.json"
        if audio.exists() and cache.exists() and json.loads(cache.read_text()).get("key") == key:
            c = json.loads(cache.read_text())
            times, total, spsegs = [tuple(t) for t in c["times"]], c["total"], c.get("segs")
            print("  (narration unchanged: reusing it)")
        else:
            times, total, spsegs = tts.narrate(lines, [l["scene"] for l in lines], chapters, ep["ai_voice"], audio)
            cache.write_text(json.dumps({"key": key, "times": times, "total": total, "segs": spsegs}))
        if spsegs:   # where the voice really speaks inside each line: subtitle phrases follow it
            for l, sg in zip(lines, spsegs):
                l["_segs"] = [tuple(x) for x in sg]
    elif draft:
        print("No narration found in audio/: building a silent DRAFT with estimated timing.")
        times, total = estimate(lines)
        audio = work / f"{prefix}silence.wav"
        run(["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", f"{total:.3f}", str(audio)])
    else:
        print(f"Cleaning narration: {src.name}")
        audio = out_dir / "narration_clean.wav"
        clean_audio(src, audio)
        times, total = align(lines, audio)
    times = list(times)
    times[-1] = (times[-1][0], total)
    items = [(a, b, l) for (a, b), l in zip(times, lines)]
    if ep.get("music") and not draft:
        import music
        bed = out_dir / f"{prefix}music_bed.wav"
        mixed = out_dir / f"{prefix}narration_music.wav"
        print("Composing background music and mixing it under the voice")
        if ep["music"].get("style") == "pulse":
            music.make_pulse_bed(total + 3.5, bed, level_lufs=ep["music"].get("level_lufs", -27))
        elif ep["music"].get("style") == "sorrow":
            music.make_sorrow_bed(total + 3.5, bed, level_lufs=ep["music"].get("level_lufs", -26))
        elif ep["music"].get("style") == "orchestral":   # G11 (episode 17): timpani into each chapter, bells on cue
            first = {}
            for (a, b), l in zip(times, lines):
                first.setdefault(l["scene"], a)
            swells = [first[si] for si, sc in enumerate(scenes) if sc.get("chapter_label") and si and si in first]
            bells = []
            for (a, b), l in zip(times, lines):   # "bell": "end" (after the last word), "@phrase" or seconds from its start
                bl = l.get("bell")
                if bl is None:
                    continue
                sg = l.get("_segs") or []
                if bl == "end":
                    bells.append(a + (sg[-1][1] + 0.25 if sg else b - a))
                elif isinstance(bl, str) and bl.startswith("@"):
                    bells.append(a + _cue_time(bl, [(0.0, b - a, l)]))
                else:
                    bells.append(a + float(bl))
            music.make_orchestral_bed(total + 3.5, bed, level_lufs=ep["music"].get("level_lufs", -30), swells=swells, bells=bells)
        else:
            music.make_bed(total + 3.5, bed, level_lufs=ep["music"].get("level_lufs", -28))
        outs = merge_windows([(a - 0.2, b + 0.3) for (a, b), l in zip(times, lines) if l.get("music_out")])
        if outs:   # lines marked "music_out": the bed fades out under them (casualty lines, silences; G11)
            g = "+".join(f"min(clip((t-{x - .8:.2f})/0.8,0,1),clip(({y + .8:.2f}-t)/0.8,0,1))" for x, y in outs)
            quiet = bed.with_name(bed.stem + "_out.wav")
            run(["ffmpeg", "-y", "-v", "error", "-i", str(bed), "-af", f"volume='max(0,1-({g}))':eval=frame", str(quiet)])
            bed = quiet
        music.mix_under(audio, bed, mixed)
        audio = mixed
    return items, total, audio, lines, times, draft


def merge_windows(ws):
    """Merge overlapping or near (< 1.6 s apart) windows so the bed doesn't bob up between them."""
    out = []
    for a, b in sorted(ws):
        if out and a - out[-1][1] < 1.6:
            out[-1][1] = max(out[-1][1], b)
        else:
            out.append([a, b])
    return out


def piece_versions(pc):
    """A platform piece -> [(output name, scenes, hook)]. With "versions" (TikTok hook tests), every version is its own
    hook scenes followed by the shared body scenes, and is written as <id>-<version>.mp4."""
    body = pc.get("scenes", [])
    if not pc.get("versions"):
        return [(pc["id"], json.loads(json.dumps(body)), pc.get("hook", ""))]
    out = []
    for name, ver in pc["versions"].items():
        hs = ver if isinstance(ver, list) else ver.get("scenes", [])
        hook = pc.get("hook", "") if isinstance(ver, list) else ver.get("hook", pc.get("hook", ""))
        out.append((f"{pc['id']}-{name}", json.loads(json.dumps(hs + body)), hook))
    return out


def build_piece(ep, pc, name, scenes, hook, ep_dir, out_dir, work, args):
    """One vertical platform cut with its own narration and scenes (reel-ig, reel-fb, tiktok-<hook>).
    It keeps the watermark, logo and the episode's vertical subtitle style (piece "subtitles" can override keys)."""
    if not scenes or not all(sc.get("lines") for sc in scenes):
        raise SystemExit(f"{name}: every scene of a piece needs its own narration lines.")
    resolve_scene_paths(scenes, ep_dir)
    apply_pronunciations(scenes)
    pep = {**ep, **pc.get("subtitles", {}), "scenes": scenes}
    items, total, audio, lines, times, draft = narrate_timeline(pep, scenes, ep_dir, out_dir, work, args, prefix=f"{name}_")
    segs = plan_segments(pep, times)
    end = pc.get("endcard", {})
    end_len = 0.0 if end is False else float(pc.get("endcard_len", 3.0))
    endcard = None
    if end_len:
        end = end or {}
        endcard = {"type": "endcard", "title": end.get("title") or ep.get("short_endcard_title", ep["title"]),
                   "cta": end.get("cta") or ep.get("short_cta", "Full video on YouTube")}
        if end.get("kicker") or ep.get("short_endcard_kicker"):
            endcard["kicker"] = end.get("kicker") or ep["short_endcard_kicker"]
        segs.append([-1, None, total, total + end_len, None])
    p_audio = work / f"{name}.wav"
    run(["ffmpeg", "-y", "-i", str(audio), "-af", f"apad=pad_dur={end_len + 0.5:.2f}", "-t", f"{total + end_len:.3f}", str(p_audio)])
    (out_dir / "subs").mkdir(exist_ok=True)
    write_srt(out_dir / "subs" / f"{name}.en.srt", items, "en")
    write_srt(out_dir / "subs" / f"{name}.my.srt", items, "my")
    hk = S.e(hook).replace("*", "<span>", 1).replace("*", "</span>", 1)
    p = build_video(pep, segs, items, p_audio, total + end_len, out_dir, work, True, name, args.fast, hook=hk, endcard=endcard)
    print(f"Piece: {p} ({total + end_len:.1f}s)")
    return total + end_len


def length_report(rows, strict):
    """rows: [(name, seconds, (min, max) or None)]. Prints the platform length check; --strict makes a miss fatal."""
    if not rows:
        return
    print("Length check (docs/FORMAT.md limits):")
    bad = []
    for name, sec, lim in rows:
        ok = lim is None or (lim[0] <= sec <= lim[1])
        lims = f"{lim[0]}-{lim[1]} s" if lim else "no limit"
        print(f"  {'OK  ' if ok else 'MISS'} {name}: {sec:.1f} s ({lims})")
        if not ok:
            bad.append(name)
    if bad and strict:
        raise SystemExit(f"Outside platform length limits: {', '.join(bad)}")


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode")
    ap.add_argument("--only", choices=["long", "shorts", "thumb", "pieces", "stills"],
                    help="pieces = platform cuts (tiktok-*, reel-ig, reel-fb); stills = carousel, Reel cover, thumbnail, photo story")
    ap.add_argument("--short", help="with --only shorts: build just the Short with this id (the others are left as they are)")
    ap.add_argument("--piece", help="with --only pieces: build just this piece id (or one TikTok version, e.g. tiktok-contrast)")
    ap.add_argument("--fast", action="store_true", help="quicker, lower-quality encode for previews")
    ap.add_argument("--silent", action="store_true", help="skip AI voice; silent draft with estimated timing")
    ap.add_argument("--out", help="output folder (default: output/<episode id>)")
    ap.add_argument("--strict", action="store_true", help="fail if a video is outside its platform length limits")
    args = ap.parse_args()

    ep_dir = Path(args.episode).resolve()
    ep = json.loads((ep_dir / "episode.json").read_text(encoding="utf-8"))
    S.BRAND = ep.get("channel_html", S.BRAND)
    S.set_theme(ep.get("theme", "default"))
    S.EVIDENCE_STYLE = ep.get("evidence_style") == "rail"
    apply_channel_defaults(ep)
    for p in ep.get("people", {}).values():
        p["photo"] = str((ep_dir / p["photo"]).resolve())
    for f in (ep.get("thumbnail") or {}).get("faces", []):
        f["photo"] = str((ep_dir / f["photo"]).resolve())
    if (ep.get("thumbnail") or {}).get("photo"):
        ep["thumbnail"]["photo"] = str((ep_dir / ep["thumbnail"]["photo"]).resolve())
    if ep.get("thumbnail", {}).get("tiles"):
        ep["thumbnail"]["tiles"] = [str((ep_dir / p).resolve()) for p in ep["thumbnail"]["tiles"]]
    new_thumb = bool((ep.get("thumbnail") or {}).get("layout"))   # the new RBS thumbnail layout is built with the stills
    if ep.get("thumbnail") and not new_thumb and ep["thumbnail"].get("bg"):
        p = (ep_dir / ep["thumbnail"]["bg"]["src"]).resolve()
        if p.exists():
            ep["thumbnail"]["bg"]["src"] = str(p)
        else:
            print(f"  (photo missing, skipped: {ep['thumbnail']['bg']['src']})")
            del ep["thumbnail"]["bg"]
    resolve_scene_paths(ep["scenes"], ep_dir)
    out_dir = Path(args.out).resolve() if args.out else ROOT / "output" / ep["id"]
    work = out_dir / "_work"
    work.mkdir(parents=True, exist_ok=True)
    lengths = []

    # still images need no narration: carousel, Reel cover, photo story, and the new-layout thumbnail
    if args.only in (None, "stills") or (args.only == "thumb" and new_thumb):
        import stills
        made = stills.build_all(ep, ep_dir, out_dir, work, only_thumb=args.only == "thumb", render=render_pngs)
        for m in made:
            print(f"Still: {m}")
        if args.only in ("stills", "thumb") and (args.only == "stills" or new_thumb):
            return

    if args.only == "pieces":
        build_pieces(ep, ep_dir, out_dir, work, args, lengths)
        length_report(lengths, args.strict)
        return

    items, total, audio, lines, times, draft = narrate_timeline(ep, ep["scenes"], ep_dir, out_dir, work, args)
    write_srt(out_dir / "en.srt", items, "en")
    write_srt(out_dir / "my.srt", items, "my")
    segs = plan_segments(ep, times)
    (out_dir / "timing.json").write_text(json.dumps(
        [{"start": round(a, 2), "end": round(b, 2), "en": l["en"]} for a, b, l in items], indent=1, ensure_ascii=False))
    print(f"Runtime {fmt_clock(total)}, {len(lines)} lines, {len(segs)} visual segments")

    if args.only in (None, "thumb") and ep.get("thumbnail") and not new_thumb:
        th = work / "thumb.html"
        th.write_text(S.thumbnail(ep["thumbnail"]), encoding="utf-8")
        render_pngs([{"html": str(th), "png": str(out_dir / "thumbnail.png"), "w": 1920, "h": 1080, "scale": 1}], work)
        run(["ffmpeg", "-y", "-i", str(out_dir / "thumbnail.png"), "-vf", "scale=1280:720", "-q:v", "2", str(out_dir / "thumbnail.jpg")])
        print("Thumbnail done")

    if args.only in (None, "long"):
        p = build_video(ep, segs, items, audio, total, out_dir, work, False, "long", args.fast)
        print(f"Long video: {p}")
        if ep.get("long_length"):
            lengths.append(("long", total, tuple(ep["long_length"])))

    if args.only in (None, "shorts"):
        for sh in ep.get("shorts", []):
            if args.short and sh["id"] != args.short:
                continue
            want = set(sh["scenes"])
            spans = []  # (orig_start, orig_end) for each kept scene
            for si in sh["scenes"]:
                ks = [k for k, l in enumerate(lines) if l["scene"] == si]
                spans.append((times[ks[0]][0] if ks[0] else 0.0, times[ks[-1]][1]))
            spans[0] = (max(spans[0][0], 0.0), spans[0][1])
            sh_segs, sh_items, off, parts = [], [], 0.0, []
            for (a0, b0), si in zip(spans, sh["scenes"]):
                for s_si, stt, a, b, per in segs:
                    if s_si == si:
                        sh_segs.append([si, stt, a - a0 + off, b - a0 + off, per])
                for a, b, l in items:
                    if l["scene"] == si:
                        sh_items.append((a - a0 + off, b - a0 + off, l))
                parts.append(f"atrim={a0:.3f}:{b0:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st={max(0, b0 - a0 - 0.12):.3f}:d=0.12")
                off += b0 - a0
            end_len = float(ep.get("short_endcard_len", 3.0))
            endcard = {"type": "endcard", "title": sh.get("endcard_title") or ep.get("short_endcard_title", ep["title"]),
                       "cta": ep.get("short_cta", "Full video on YouTube")}
            if ep.get("short_endcard_kicker"):
                endcard["kicker"] = ep["short_endcard_kicker"]
            if sh.get("end_hold") is not None:   # ep18 (opt-in): no separate end card; the last scene (the CTA card) is
                end_len = float(sh["end_hold"])   # held end_hold seconds after the voice ends, so the Short stays within 75 s
                last = max(i for i, sg in enumerate(sh_segs) if sg[0] == sh["scenes"][-1])
                sh_segs[last][3] += end_len
            else:
                sh_segs.append([-1, None, off, off + end_len, None])
            n = len(parts)
            af = ";".join(f"[0:a]{p}[a{i}]" for i, p in enumerate(parts))
            af += ";" + "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1,apad=pad_dur={end_len}[aout]"
            sh_audio = work / f"{sh['id']}.wav"
            run(["ffmpeg", "-y", "-i", str(audio), "-filter_complex", af, "-map", "[aout]",
                 "-t", f"{off + end_len:.3f}", str(sh_audio)])
            voice = out_dir / "narration_ai.wav"
            if voice.exists() and voice != Path(audio):   # the narration without music, cut the same way (for lip sync)
                run(["ffmpeg", "-y", "-i", str(voice), "-filter_complex", af, "-map", "[aout]",
                     "-t", f"{off + end_len:.3f}", str(work / f"{sh['id']}_voice.wav")])
            if off + end_len > 180:
                print(f"  WARNING: {sh['id']} is {off + end_len:.0f}s. YouTube Shorts max is 180s.")
            hook = S.e(sh.get("hook", "")).replace("*", "<span>", 1).replace("*", "</span>", 1)
            p = build_video(ep, sh_segs, sh_items, sh_audio, off + end_len, out_dir, work, True, sh["id"],
                            args.fast, hook=hook, endcard=endcard, presenter=sh.get("presenter"))
            print(f"Short: {p} ({off + end_len:.0f}s)")
            lengths.append((sh["id"], off + end_len, limits_for(sh["id"], sh.get("length"))))

    if args.only is None:
        build_pieces(ep, ep_dir, out_dir, work, args, lengths)

    write_upload(ep, segs, total, out_dir, draft)
    print(f"Upload kit: {out_dir / 'upload.md'}")
    length_report(lengths, args.strict)


def build_pieces(ep, ep_dir, out_dir, work, args, lengths):
    for pc in ep.get("pieces", []):
        for name, scenes, hook in piece_versions(pc):
            if args.piece and args.piece not in (pc["id"], name):
                continue
            sec = build_piece(ep, pc, name, scenes, hook, ep_dir, out_dir, work, args)
            lengths.append((name, sec, limits_for(name, pc.get("length"))))


if __name__ == "__main__":
    main()
