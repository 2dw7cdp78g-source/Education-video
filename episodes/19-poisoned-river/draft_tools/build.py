"""Generates ../SCRIPT-DRAFT.md (from template.md) and ../lines.py from data_doc.py and data_shorts.py.
Run: python3 episodes/19-poisoned-river/draft_tools/build.py   (run check.py --events first)."""
import re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
EP = HERE.parent
sys.path.insert(0, str(HERE))
from data_doc import S, CHAPTERS
from data_shorts import SHORTS
from check import words, sentences, width

ANCH = {"MAP": "Where Myanmar, Laos and Thailand meet", "DOWN": "Downstream, these rivers bring", "REUTERS": "In June 2025, Reuters reported",
        "COUNT": "Even the number of mines", "WHO": "Over many years, drinking water", "STREAMS": "Weeks later, Thailand's pollution agency",
        "NATURAL": "But arsenic also occurs naturally", "MAR26": "In March 2026, Thailand's pollution agency", "RUAK": "That time, the Ruak",
        "KOKPEAK": "On the Kok, most tests", "AFP": "Mongabay, an environmental news site", "SEASON": "Readings rise and fall",
        "WATER": "In Mae Sai, much of the tap water", "FARMER": "Farmers felt it too.", "EXPOSED": "Officials have not established",
        "MARCH": "In mid-2026, more than 600", "KACHIN": "In Kachin State", "UWSA": "The United Wa State Army is",
        "WA2": "In 2025, Reuters reported that it was protecting", "SUM": "So the mines sit in hills", "GW": "In 2023, Myanmar supplied about 98%",
        "HEARD": "So the story most people heard", "LOOKED": "But in late 2026, the same lead", "EST": "These are estimates for areas upstream",
        "PRIOR": "Even so, the researchers recommended", "GOLDWHERE": "And where does that gold go?", "CHEM": "Until 30 November 2026",
        "CTRL": "Since then, Thailand has put", "OTHER": "The minerals Mongabay named", "IMPORTER": "One importer told Mongabay",
        "MRC26": "The Mekong River Commission is more cautious.", "AUG": "In August 2026, Thailand signed", "DROP": "According to Mongabay, which saw both",
        "MYTESTS": "Myanmar says its own tests, from 2022", "CHINA": "China's foreign ministry said", "SIX": "Myanmar agreed to a joint review",
        "STOPPED": "At the end of 2026, no mine", "APP": "And in the 1941 case", "UNW": "And about 60% of the world's",
        "SUSPECTS": "Thailand suspects mines there.", "SITES": "Upstream, across the border, Thailand"}
NUM = {}
for i, r in enumerate(S, 1):
    if r[1]: NUM[r[1]] = i
for k, pre in ANCH.items():
    hits = [i for i, r in enumerate(S, 1) if r[2].startswith(pre)]
    assert len(hits) == 1, (k, hits); NUM[k] = hits[0]
def tok(t): return re.sub(r"\[\[(\w+)([+-]\d+)?\]\]", lambda m: str(NUM[m.group(1)] + int(m.group(2) or 0)), t)
def md(t): return t.replace("|", "\\|")
def mm(t): return "%d:%02d" % divmod(int(round(t)), 60)

T = {}; W = {}; SP = {}; t = 0.0
for i, (ch, tag, en, say, my, scr, lab, src) in enumerate(S, 1):
    T[i] = t; W[i] = words(en); SP[i] = words(say or en); t += SP[i] / 2.5
TOT = t
doc = []
for key, name, loop in CHAPTERS:
    idx = [i for i, r in enumerate(S, 1) if r[0] == key]
    doc.append(f"### {name}\n\n*Starts {mm(T[idx[0]])} (speed 1.0), {mm(T[idx[0]]/1.11)} at 1.11 · {sum(W[i] for i in idx)} words · scenes {idx[0]}–{idx[-1]}.* *Loop:* {tok(loop)}\n")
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
    sh.append(f"- **Hook type (for tracking, FORMAT §2.7):** {x['hook_type']}")
    sh.append(f"- **Ending card:** {x['end_screen']}")
    sh.append(f"- **Built from:** {tok(x['from'])}.")
    sh.append(f"- **When to post:** {tok(x['post'])}")
    sh.append(f"- **{x['related']}**")
    sh.append(f"- **Pinned comment:** \"{x['pinned']}\"\n")
    sh.append("| # | Section | English narration | Burmese subtitle | Evidence label | Source |")
    sh.append("|---|---|---|---|---|---|")
    for i, (sec, en, say, my, lab, src) in enumerate(x["lines"], 1):
        e = md(en) + (f"<br>*say:* \"{md(say)}\"" if say else "")
        sh.append(f"| {i} | {sec} | {e} | {md(my)} | {lab} | {md(tok(src))} |")
    sh.append("")
def q(x): return repr(x) if x is not None else "None"
L = ['"""Narration for Episode 19, THE POISONED RIVER: generated from SCRIPT-DRAFT.md (31 Dec 2026).', '',
     'Status: DRAFT for the owner. Not approved and not fact-checked at script stage. Do not build until the owner approves',
     'and the Fact-checking agent passes the final wording. Keep this file identical to SCRIPT-DRAFT.md: change the draft',
     'first, then this file (both are generated by draft_tools/build.py).', '',
     'LINES: one entry per documentary scene number: (English, spoken form or None, Burmese with hand-broken phrases "|").',
     "SHORT_LINES: the three Shorts (for episodes/shorts-14-poisoned-river/), keyed 'S<short>-<line>'.", '"""', '', 'LINES = {']
for i, (ch, tag, en, say, my, *r) in enumerate(S, 1):
    L.append(f"    '{i}': ({q(en)},\n           {q(say)},\n           {q(my)}),")
L += ["}", "", "SHORT_TITLES = {"]
for x in SHORTS: L.append(f"    {x['n']}: {q(x['title'])},")
L += ["}", "", "SHORT_LINES = {"]
for x in SHORTS:
    for i, (sec, en, say, my, lab, src) in enumerate(x["lines"], 1):
        L.append(f"    'S{x['n']}-{i}': ({q(en)},\n              {q(say)},\n              {q(my)}),")
L += ["}", ""]
rows = ["| Part | Starts (1.0) | Starts (1.11) | Words | Scenes | Loop opened → closed |", "|---|---|---|---|---|---|"]
yt = []
for key, name, loop in CHAPTERS:
    idx = [i for i, r in enumerate(S, 1) if r[0] == key]
    rows.append(f"| {name} | {mm(T[idx[0]])} | {mm(T[idx[0]]/1.11)} | {sum(W[i] for i in idx)} | {idx[0]}–{idx[-1]} | {tok(loop)} |")
    if key != "promise":
        yt.append(f"{mm(T[idx[0]]/1.11)} {'Whose arsenic?' if key == 'cold' else name.split(': ', 1)[-1]}")
allph = [p.strip() for r in S for p in r[4].split("|")]
shph = [p.strip() for x in SHORTS for l in x["lines"] for p in l[3].split("|")]
sl = [words(s) for r in S for s in sentences(r[2])]
widest = max(allph + shph, key=width)
OPT = [("Mongabay, an environmental news site", "The \"first time in Thailand's Mekong\" framing. The sediment number stays."),
       ("Readings rise and fall", "The seasonal caveat (rain dilutes the Kok; the Sai stays above). Chapter 4 then reads as rising only."),
       ("Farmers felt it too.", "The only farmer (H01; verified at script stage, Reuters 1 Dec 2026)."),
       ("In mid-2026, more than 600", "The protest march (H06; verified at script stage)."),
       ("One importer told Mongabay", "The \"never learn which mines\" detail of the twist.")]
rows2 = ["| Scene | English | Spoken words | Saves (at 1.11) | What is lost |", "|---|---|---|---|---|"]
tw = 0
for pre, lost in OPT:
    i = [k for k, r in enumerate(S, 1) if r[2].startswith(pre)][0]
    w = SP[i]; tw += w
    rows2.append(f"| {i} | {md(S[i-1][2])} | {w} | about {w/2.5/1.11:.0f} s | {tok(lost)} |")
rows2.append(f"| **All five** | | **{tw}** | **about {tw/2.5/1.11:.0f} s** | Runtime becomes about {mm((TOT - tw/2.5)/1.11)} at 1.11. |")
V = {"NDOC": len(S), "NSHORT": sum(len(x["lines"]) for x in SHORTS), "WORDS": f"{sum(W.values()):,}", "SPOKEN": f"{sum(SP.values()):,}",
     "TOT10": mm(TOT), "TOT110": mm(TOT/1.10), "TOT111": mm(TOT/1.11), "TOT112": mm(TOT/1.12), "TOT113": mm(TOT/1.13),
     "PHR": f"{len(allph)+len(shph):,}", "DOCPH": f"{len(allph):,}", "SHPH": len(shph), "WIDEPX": f"{width(widest):,.0f}", "WIDE": widest,
     "MYW": f"{sum(len(r[4].replace('|', ' ').split()) for r in S):,}", "NSENT": len(sl), "AVG": f"{sum(sl)/len(sl):.1f}",
     "MAX": max(sl), "STRUCT": "\n".join(rows), "YTCH": " · ".join(yt), "DOC": "\n".join(doc), "SHORTS": "\n".join(sh),
     "OPTCUTS": "\n".join(rows2)}
for n, sp in SHT.items():
    V[f"S{n}A"] = f"{sp/2.5/1.13:.0f}"; V[f"S{n}B"] = f"{sp/2.5/1.10:.0f}"; V[f"S{n}W"] = sp
    V[f"S{n}PH"] = sum(len(l[3].split("|")) for l in SHORTS[n-1]["lines"]); V[f"S{n}L"] = len(SHORTS[n-1]["lines"])
    V[f"S{n}T"] = SHORTS[n-1]["title"]
md_ = (HERE / "template.md").read_text(encoding="utf-8")
def sub(m):
    k = m.group(1)
    if k in V: return str(V[k])
    kind, name = k.split(":")
    mo = re.match(r"(\w+?)([+-]\d+)?$", name); i = NUM[mo.group(1)] + int(mo.group(2) or 0)
    return {"N": str(i), "T": mm(T[i]), "T11": mm(T[i]/1.11), "T12": mm(T[i]/1.12), "P": f"{100*T[i]/TOT:.0f}"}[kind]
md_ = re.sub(r"\{\{([\w:+-]+)\}\}", sub, md_)
md_ = tok(md_)
assert "{{" not in md_ and "[[" not in md_
(EP / "SCRIPT-DRAFT.md").write_text(md_, encoding="utf-8")
(EP / "lines.py").write_text("\n".join(L), encoding="utf-8")
print({k: v for k, v in V.items() if k not in ("DOC", "SHORTS", "STRUCT", "OPTCUTS")})
print({k: (NUM[k], mm(T[NUM[k]]), mm(T[NUM[k]]/1.11), f"{100*T[NUM[k]]/TOT:.0f}%") for k in ("TEASE", "MYLOC", "GOLDPLANT", "SAI", "REVEAL", "TWIST", "KNOW", "LINE", "QUESTION")})
