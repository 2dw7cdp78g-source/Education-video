"""Episode 19 draft checks (copied from episodes/18-mekong/draft_tools/check.py and extended).

Checks every documentary and Short line: English sentence count = Burmese ။ count, no sentence over 30 words, digits
need a spoken (say) form, no brackets/dashes in Burmese, every Burmese phrase within 2,000 px at 125 px
NotoSansMyanmar-Bold. New for episode 19: a Burmese event-length estimate that runs the pipeline's own subtitle timing
(pipeline/build.py: _timed_my, _balance_cross) with the documentary and Shorts subtitle settings of episodes 18 and 13.
"""
import re, sys, statistics
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from data_doc import S, CHAPTERS
from data_shorts import SHORTS
from measure import width

def words(t): return len(re.findall(r"[A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF][A-Za-z0-9\u00C0-\u024F\u1E00-\u1EFF'’,.\-]*", t))
ABBR = re.compile(r"\b(?:[A-Z]\.){2,4}(?=[\s,])")
def sentences(t):
    t2 = ABBR.sub("X", t)
    t2 = re.sub(r"\.(?=\d)", "", t2)
    t2 = t2.replace("?\"", "?").replace(".\"", ".").replace(".”", ".")
    parts = re.findall(r"[^.?!]+[.?!]+['\"”’]?", t2)
    return [p.strip() for p in parts if p.strip()]
def my_sent(m): return m.count("။")
problems = []
HOOK_OK = set()          # episode 19: no line may pass 30 words
def check_line(key, en, say, my, tag=None):
    ns = len(sentences(en)); nm = my_sent(my)
    if ns != nm: problems.append(f"{key}: EN sentences {ns} vs ။ {nm}")
    if say and len(sentences(say)) != ns: problems.append(f"{key}: say sentences differ")
    for s in sentences(en):
        if words(s) > 30 and tag not in HOOK_OK: problems.append(f"{key}: sentence {words(s)} words")
    if re.search(r"\d", en) and not say: problems.append(f"{key}: digits but no say")
    if say and re.search(r"\d", say): problems.append(f"{key}: digits left in say")
    if any(c in my for c in "()—–-[]"): problems.append(f"{key}: dash/bracket in Burmese")
    if re.search(r"[()—–]", en): problems.append(f"{key}: bracket or dash in English")
    if re.search(r"[A-Za-z]{3,}\s*\(", my): problems.append(f"{key}: English parenthetical in Burmese")
    ws = []
    for ph in my.split("|"):
        ph = ph.strip(); w = width(ph); ws.append(w)
        if not ph: problems.append(f"{key}: empty phrase")
        if w > 2000: problems.append(f"{key}: {round(w)} px '{ph}'")
    return ws

def my_events(lines, speed, chunk, my_min, cap, pack, cross):
    """Burmese subtitle events as the pipeline would time them, with line lengths from 2.5 words/s at the voice speed."""
    sys.path.insert(0, str(HERE.parents[2] / "pipeline"))
    import build as B
    t, ev = 0.0, []
    for en, say, my in lines:
        d = words(say or en) / 2.5 / speed
        for x, y, c in B._timed_my(t, t + d, {"en": en, "my_split": my, "my": my}, chunk, my_min, cap, pack):
            ev.append([x, y, c, 0, ""])
        t += d
    ev = B._balance_cross(ev, my_min, cross)
    return [y - x for x, y, *_ in ev]

def ev_report(name, d):
    d = sorted(d)
    return (f"{name}: {len(d)} Burmese events, median {statistics.median(d):.2f} s, shortest {d[0]:.2f} s, "
            f"under 1.5 s: {sum(1 for x in d if x < 1.5)}, under 1.8 s: {sum(1 for x in d if x < 1.8)}")

if __name__ == "__main__":
    t = 0.0; tw = tsp = 0; rows = []; allw = []; sl = []
    for i, (ch, tag, en, say, my, scr, lab, src) in enumerate(S, 1):
        w = words(en); sp = words(say or en)
        rows.append((ch, i, t, w, sp, tag)); t += sp / 2.5; tw += w; tsp += sp
        allw += check_line(f"{i}", en, say, my, tag)
        sl += [words(s) for s in sentences(en)]
    print("doc words", tw, "spoken", tsp, "scenes", len(S), "sentences", len(sl), "avg %.1f" % (sum(sl)/len(sl)), "max", max(sl))
    print("runtime @1.0 %d:%02d" % divmod(int(t), 60), *["@%.2f %d:%02d" % (v, *divmod(int(t / v), 60)) for v in (1.10, 1.11, 1.12, 1.13)])
    for key in ("TEASE", "REVEAL"):
        rv = [r for r in rows if r[5] == key][0]
        print("%s scene %d at %d:%02d (%.1f%%), %d:%02d at 1.11" % (key, rv[1], *divmod(int(rv[2]), 60), 100 * rv[2] / t, *divmod(int(rv[2] / 1.11), 60)))
    for ch, name, _ in CHAPTERS:
        rr = [r for r in rows if r[0] == ch]
        print(f"  {ch}: start %d:%02d words {sum(r[3] for r in rr)} spoken {sum(r[4] for r in rr)} scenes {rr[0][1]}-{rr[-1][1]}" % divmod(int(rr[0][2]), 60))
    print("doc phrases", len(allw), "max px", round(max(allw)))
    if "--events" in sys.argv:
        for sp in (1.10, 1.12):
            print(ev_report(f"documentary @{sp}", my_events([(r[2], r[3], r[4]) for r in S], sp, 30, 2.0, None, (1600.0, 77), 0.7)))
    for sh in SHORTS:
        sw = ssp = 0; ph = []; n = 0
        for i, (sec, en, say, my, lab, src) in enumerate(sh["lines"], 1):
            sw += words(en); ssp += words(say or en)
            ph += check_line(f"S{sh['n']}-{i}", en, say, my); n += 1
        print(f"Short {sh['n']}: words {sw} spoken {ssp}: @1.0 {ssp/2.5:.0f}s @1.10 {ssp/2.5/1.10:.0f}s @1.13 {ssp/2.5/1.13:.0f}s lines {n} phrases {len(ph)} ({len(ph)/n:.1f}/line) max {max(ph):.0f} median {sorted(ph)[len(ph)//2]:.0f}")
        if "--events" in sys.argv:
            print("   ", ev_report(f"Short {sh['n']} @1.13", my_events([(l[1], l[2], l[3]) for l in sh["lines"]], 1.13, 22, 2.0, 50, (950.0, 120), 0.7)))
    print("\n".join(problems) or "no problems")
