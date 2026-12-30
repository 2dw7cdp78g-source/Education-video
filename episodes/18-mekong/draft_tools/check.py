import re, sys
sys.path.insert(0, "/tmp/claude-0/s/974573992504/scratchpad/ep18")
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
HOOK_OK = {"HOOK"}
def check_line(key, en, say, my, tag=None):
    ns = len(sentences(en)); nm = my_sent(my)
    if ns != nm: problems.append(f"{key}: EN sentences {ns} vs ။ {nm}")
    if say and len(sentences(say)) != ns: problems.append(f"{key}: say sentences differ")
    for s in sentences(en):
        if words(s) > 30 and tag not in HOOK_OK: problems.append(f"{key}: sentence {words(s)} words")
    if re.search(r"\d", en) and not say: problems.append(f"{key}: digits but no say")
    if any(c in my.replace("မဲခေါင်-လန်ချန်း", "") for c in "()—–-"): problems.append(f"{key}: dash/bracket in Burmese")
    if re.search(r"\(|\)", en) : problems.append(f"{key}: bracket in English")
    ws = []
    for ph in my.split("|"):
        ph = ph.strip(); w = width(ph); ws.append(w)
        if not ph: problems.append(f"{key}: empty phrase")
        if w > 2000: problems.append(f"{key}: {round(w)} px '{ph}'")
    return ws

if __name__ == "__main__":
    t = 0.0; tw = tsp = 0; rows = []; allw = []; sl = []
    for i, (ch, tag, en, say, my, scr, lab, src) in enumerate(S, 1):
        w = words(en); sp = words(say or en)
        rows.append((ch, i, t, w, sp, tag)); t += sp / 2.5; tw += w; tsp += sp
        allw += check_line(f"{i}", en, say, my, tag)
        sl += [words(s) for s in sentences(en)]
    print("doc words", tw, "spoken", tsp, "scenes", len(S), "sentences", len(sl), "avg %.1f" % (sum(sl)/len(sl)), "max", max(sl))
    print("runtime @1.0 %d:%02d" % divmod(int(t), 60), *["@%.2f %d:%02d" % (v, *divmod(int(t / v), 60)) for v in (1.10, 1.12, 1.13)])
    rv = [r for r in rows if r[5] == "REVEAL"][0]
    print("reveal scene %d at %d:%02d (%.1f%%)" % (rv[1], *divmod(int(rv[2]), 60), 100 * rv[2] / t))
    for ch, name, _ in CHAPTERS:
        rr = [r for r in rows if r[0] == ch]
        print(f"  {ch}: start %d:%02d words {sum(r[3] for r in rr)} spoken {sum(r[4] for r in rr)} scenes {rr[0][1]}-{rr[-1][1]}" % divmod(int(rr[0][2]), 60))
    print("doc phrases", len(allw), "max px", round(max(allw)))
    for sh in SHORTS:
        sw = ssp = 0; ph = []; n = 0
        for i, (sec, en, say, my, lab, src) in enumerate(sh["lines"], 1):
            sw += words(en); ssp += words(say or en)
            ph += check_line(f"S{sh['n']}-{i}", en, say, my); n += 1
        print(f"Short {sh['n']}: words {sw} spoken {ssp}: @1.0 {ssp/2.5:.0f}s @1.10 {ssp/2.5/1.10:.0f}s @1.13 {ssp/2.5/1.13:.0f}s lines {n} phrases {len(ph)} ({len(ph)/n:.1f}/line) max {max(ph):.0f} median {sorted(ph)[len(ph)//2]:.0f}")
    print("\n".join(problems) or "no problems")
