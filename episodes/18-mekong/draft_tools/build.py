import re, sys, json
sys.path.insert(0, "/tmp/claude-0/s/974573992504/scratchpad/ep18")
from data_doc import S, CHAPTERS
from data_shorts import SHORTS
from check import words, sentences, width

ANCH = {"C4A": "Every year, one river in Cambodia stops", "C4END": "So are the fish disappearing?",
        "C5STORMS": "Third, the weather.", "C7RULES": "So what are the rules?", "C7VETO": "A country planning a dam",
        "C2DAMS": "Since the 1990s, China has built 12", "C6SHARE": "Remember Myanmar?", "C6BORDER": "Small, but not unimportant.",
        "C6DEAL": "During the visit, companies", "C6RULES": "And Myanmar is not bound", "STUDY": "But it is only a study",
        "TWICE": "The figure in the deal", "EYLER": "Brian Eyler", "PAYOFF": "So that was 2026",
        "ANSWER": "No single country does.", "ARSENIC": "Myanmar also feeds", "COUP": "Then there is politics.",
        "PRES": "In 2025 and 2026, the military", "XAY": "In 2019, Laos opened", "RAIN": "Then the river commission studied",
        "BOTH": "So both can be true.", "SINK": "And there is a fourth problem", "DELTA82": "But it is very low.",
        "LAKE": "In 2020 and 2021, the flow into the lake", "MYFIRST": "In China it is called the Lancang.",
        "MYLOC": "Myanmar is a country in Southeast Asia", "SHAN": "Remember Myanmar?", "UNW": "According to UN-Water",
        "EYES": "In 2020, a study funded", "LMC": "In 2016, China launched", "CRITICS": "Critics quoted by the Hong",
        "RULESQ": "It raises a question the 1995"}
NUM = {}
for i, r in enumerate(S, 1):
    if r[1]: NUM[r[1]] = i
for k, pre in ANCH.items():
    hits = [i for i, r in enumerate(S, 1) if r[2].startswith(pre)]
    assert len(hits) == 1, (k, hits); NUM[k] = hits[0]
def tok(t): return re.sub(r"\[\[(\w+)\]\]", lambda m: str(NUM[m.group(1)]), t)
def md(t): return t.replace("|", "\\|")
def mm(t): return "%d:%02d" % divmod(int(round(t)), 60)

T = {}; W = {}; SP = {}; t = 0.0
for i, (ch, tag, en, say, my, scr, lab, src) in enumerate(S, 1):
    T[i] = t; W[i] = words(en); SP[i] = words(say or en); t += SP[i] / 2.5
TOT = t
doc = []
for key, name, loop in CHAPTERS:
    idx = [i for i, r in enumerate(S, 1) if r[0] == key]
    doc.append(f"### {name}\n\n*Starts {mm(T[idx[0]])} (speed 1.0), {mm(T[idx[0]]/1.12)} at 1.12 · {sum(W[i] for i in idx)} words · scenes {idx[0]}–{idx[-1]}.* *Loop:* {tok(loop)}\n")
    doc.append("| # | Time | English narration | Burmese subtitle | On screen (rough visual note) | Evidence label | Source (research row) |")
    doc.append("|---|---|---|---|---|---|---|")
    for i in idx:
        ch, tag, en, say, my, scr, lab, src = S[i-1]
        e = md(en) + (f"<br>*say:* \"{md(say)}\"" if say else "")
        doc.append(f"| {i} | {mm(T[i])} | {e} | {md(my)} | {md(tok(scr))} | {lab} | {md(tok(src))} |")
    doc.append("")
sh = []; SHT = {}
for x in SHORTS:
    sp = sum(words(l[2] or l[1]) for l in x["lines"]); SHT[x["n"]] = sp
    sh.append(f"### Short {x['n']}: \"{x['title']}\" ({sp} spoken words: about {sp/2.5/1.13:.0f} s at voice speed 1.13, {sp/2.5/1.10:.0f} s at 1.10, {sp/2.5:.0f} s at 1.0)\n")
    sh.append(f"- **On screen at 0 s, with the first spoken words:** {x['hook_screen']}")
    sh.append(f"- **Ending card:** {x['end_screen']}")
    sh.append(f"- **Built from:** {tok(x['from'])}.")
    sh.append(f"- **When to post:** {tok(x['post'])}\n")
    sh.append("| # | Section | English narration | Burmese subtitle | Evidence label | Source |")
    sh.append("|---|---|---|---|---|---|")
    for i, (sec, en, say, my, lab, src) in enumerate(x["lines"], 1):
        e = md(en) + (f"<br>*say:* \"{md(say)}\"" if say else "")
        sh.append(f"| {i} | {sec} | {e} | {md(my)} | {lab} | {md(src)} |")
    sh.append("")
def q(x): return repr(x) if x is not None else "None"
L = ['"""Narration for Episode 18, THE RIVER THAT CONNECTS SIX COUNTRIES (Who Controls the Mekong?): generated from',
     'SCRIPT-DRAFT.md (30 Dec 2026).', '',
     'Status: Owner approved 30 Dec 2026; analytics changes (30 Dec) applied, changed lines re-checked: PASS (re-check 2, 30 Dec 2026).',
     '(Defaults kept: Xayaburi comparison, Thai fisher, four Burmese terms. Script-stage fact-check PASS for S1-S6, 30 Dec 2026.)',
     'Do not build until the Fact-checking agent passes the changed lines. Keep this file identical to SCRIPT-DRAFT.md: change the draft first,',
     'then this file.', '',
     'LINES: one entry per documentary scene number: (English, spoken form or None, Burmese with hand-broken phrases "|").',
     "SHORT_LINES: the three Shorts, keyed 'S<short>-<line>'.", '"""', '', 'LINES = {']
for i, (ch, tag, en, say, my, *r) in enumerate(S, 1):
    L.append(f"    '{i}': ({q(en)},\n           {q(say)},\n           {q(my)}),")
L += ["}", "", "SHORT_TITLES = {"]
for x in SHORTS: L.append(f"    {x['n']}: {q(x['title'])},")
L += ["}", "", "SHORT_LINES = {"]
for x in SHORTS:
    for i, (sec, en, say, my, lab, src) in enumerate(x["lines"], 1):
        L.append(f"    'S{x['n']}-{i}': ({q(en)},\n              {q(say)},\n              {q(my)}),")
L += ["}", ""]
# structure
rows = ["| Part | Starts (1.0) | Starts (1.12) | Words | Scenes | Loop opened → closed |", "|---|---|---|---|---|---|"]
yt = []
for key, name, loop in CHAPTERS:
    idx = [i for i, r in enumerate(S, 1) if r[0] == key]
    rows.append(f"| {name} | {mm(T[idx[0]])} | {mm(T[idx[0]]/1.12)} | {sum(W[i] for i in idx)} | {idx[0]}–{idx[-1]} | {tok(loop)} |")
    if key != "promise":
        yt.append(f"{mm(T[idx[0]]/1.12)} {'Six countries, one river' if key == 'cold' else name.split(': ', 1)[-1]}")
allph = [p.strip() for r in S for p in r[4].split("|")]
shph = [p.strip() for x in SHORTS for l in x["lines"] for p in l[3].split("|")]
sl = [words(s) for r in S for s in sentences(r[2])]
widest = max(allph + shph, key=width)
V = {"NDOC": len(S), "NSHORT": sum(len(x["lines"]) for x in SHORTS), "WORDS": f"{sum(W.values()):,}", "SPOKEN": f"{sum(SP.values()):,}",
     "TOT10": mm(TOT), "TOT110": mm(TOT/1.10), "TOT112": mm(TOT/1.12), "TOT113": mm(TOT/1.13),
     "PHR": f"{len(allph)+len(shph):,}", "DOCPH": f"{len(allph):,}", "SHPH": len(shph), "WIDEPX": f"{width(widest):,.0f}", "WIDE": widest,
     "MYW": f"{sum(len(r[4].replace('|', ' ').split()) for r in S):,}", "NSENT": len(sl), "AVG": f"{sum(sl)/len(sl):.1f}",
     "MAX": max(sl), "STRUCT": "\n".join(rows), "YTCH": " · ".join(yt), "DOC": "\n".join(doc), "SHORTS": "\n".join(sh)}
for n, sp in SHT.items():
    V[f"S{n}A"] = f"{sp/2.5/1.13:.0f}"; V[f"S{n}B"] = f"{sp/2.5/1.10:.0f}"; V[f"S{n}W"] = sp
    V[f"S{n}PH"] = sum(len(l[3].split("|")) for l in SHORTS[n-1]["lines"]); V[f"S{n}L"] = len(SHORTS[n-1]["lines"])
md_ = open("/tmp/claude-0/s/974573992504/scratchpad/ep18/template.md", encoding="utf-8").read()
def sub(m):
    k = m.group(1)
    if k in V: return str(V[k])
    kind, name = k.split(":")
    mo = re.match(r"(\w+?)([+-]\d+)?$", name); i = NUM[mo.group(1)] + int(mo.group(2) or 0)
    return {"N": str(i), "T": mm(T[i]), "T12": mm(T[i]/1.12), "T13": mm(T[i]/1.13), "P": f"{100*T[i]/TOT:.0f}"}[kind]
md_ = re.sub(r"\{\{([\w:+-]+)\}\}", sub, md_)
assert "{{" not in md_
open("/home/user/Education-video/episodes/18-mekong/SCRIPT-DRAFT.md", "w", encoding="utf-8").write(md_)
open("/home/user/Education-video/episodes/18-mekong/lines.py", "w", encoding="utf-8").write("\n".join(L))
print({k: v for k, v in V.items() if k not in ("DOC", "SHORTS", "STRUCT")})
print({k: (NUM[k], mm(T[NUM[k]]), f"{100*T[NUM[k]]/TOT:.0f}%") for k in ("REVEAL", "TEASE", "MYQ", "BLUE", "VOICE1", "VOICE2", "VOICE3", "LINE", "ANSWER", "STUDY")})

# ---- optional cuts and add-backs (second pass: fills {{OPTCUTS}} and {{ADDBACK}} in the written file)
import data_doc_v1src as V1, data_doc_v2src as V2, data_doc_v3src as V3
OPT = [("Who runs the wires", "Chapter 3's link between Laos and China. No later line depends on it."),
       ("Critics quoted by the Hong", "The SCMP \"stunt\" view. The reveal then has no sceptical voice except \"only a study\"."),
       ("And the fight over blame", "The data-transparency close of Chapter 7. Scene {{N:ANSWER}}'s \"much of the information\" then has less set-up."),
       ("Three suspects, all real", "A 3-second beat; the three cards still sit side by side on screen.")]
rows = ["| Scene | English | Words | Saves (at 1.10) | What is lost |", "|---|---|---|---|---|"]
tw = 0
for pre, lost in OPT:
    i = [k for k, r in enumerate(S, 1) if r[2].startswith(pre)][0]
    w = words(S[i-1][3] or S[i-1][2]); tw += w
    rows.append(f"| {i} | {md(S[i-1][2])} | {w} | about {w/2.5/1.10:.0f} s | {tok(lost)} |")
rows.append(f"| **All four** | | **{tw}** | **about {tw/2.5/1.10:.0f} s** | Runtime becomes about {mm((TOT - tw/2.5)/1.10)} at 1.10 and {mm((TOT - tw/2.5)/1.13)} at 1.13. |")
OPTCUTS = "\n".join(rows)
ADD = [(V1, "Downstream countries build big projects too. In August 2024", "End of Chapter 7, after scene {{N:BOTH}}", "P14; P16 (FACTCHECK §1 row 8d; statuses re-check at lock)"),
       (V1, "A Chinese company is building its second section", "Follows the line above", "P16"),
       (V3, "In November 2026, China's Wang Yi", "Chapter 8, after the \"no veto\" line", "N03; Q13; N04 (Wang Yi's title re-check at lock)"),
       (V3, "Dams are not the only reason salt comes in", "Chapter 5, after the Bến Tre farmer", "V11 (fix 19); D5"),
       (V1, "More are coming. Reports say a dam at Luang Prabang", "Chapter 3, after Don Sahong", "L08 (re-check at lock)"),
       (V1, "And according to the Lowy Institute", "Chapter 3, after the grid line", "L10 (ATTRIBUTED)"),
       (V1, "The wider world has rules too.", "Chapter 8, after \"no veto\"", "W04 (fix 29: re-check treaties.un.org at lock)"),
       (V1, "Britain and France agreed that line", "Chapter 6, after the 235 km border line", "M05"),
       (V1, "Some scholars argue that by buying Lao power", "Chapter 3, OPINION", "L13 (OPINION)"),
       (V1, "A second dam, Don Sahong", "Chapter 3, after Xayaburi", "L07 (fix 14)"),
       (V2, "The upstream position can also help.", "Chapter 2, after China's stated benefit", "C08; V12 (fix 25)")]
rows = ["| Add-back (cut for length; checked wording kept) | Burmese | Where it would go | Source |", "|---|---|---|---|"]
for mod, pre, where, src in ADD:
    hit = [r for r in mod.S if r[2].startswith(pre)]
    assert hit, pre
    r = hit[0]
    e = md(r[2]) + (f"<br>*say:* \"{md(r[3])}\"" if r[3] else "")
    rows.append(f"| {e} | {md(r[4])} | {tok(where)} | {src} |")
ADDBACK = "\n".join(rows)
out = open("/home/user/Education-video/episodes/18-mekong/SCRIPT-DRAFT.md", encoding="utf-8").read()
out = out.replace("@@OPTCUTS@@", OPTCUTS).replace("@@ADDBACK@@", ADDBACK)
out = re.sub(r"\{\{N:(\w+)\}\}", lambda m: str(NUM[m.group(1)]), out)
assert "@@" not in out and "{{" not in out
open("/home/user/Education-video/episodes/18-mekong/SCRIPT-DRAFT.md", "w", encoding="utf-8").write(out)
