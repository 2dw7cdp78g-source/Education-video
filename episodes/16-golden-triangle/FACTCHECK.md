# Fact-check: THE GOLDEN TRIANGLE (episode 16). First pass, research stage

Fact-checking agent (`rbs-fact-check`) · 27 Dec 2026 · input: `RESEARCH.md` (Research agent, 27 Dec 2026). There is
no script, Short, carousel or upload text yet. This pass checks the research sheet: every fact row, the 32 hand-off
claims, the "script-safe facts", the key numbers, the first-mention table and the image candidates. The production
PASS/FAIL comes after `SCRIPT-DRAFT.md` exists, and will cover every line, the Burmese subtitles, the hooks, the
carousel and the credits.

## Verdict: **FAIL** (research stage)

**124 rows checked: 59 ✅, 58 ⚠️, 7 ❌.**

Seven claims are wrong as written, two of them in the headline 2026 numbers. Several "script-safe facts" also
overstate their sources. Most fixes are one-line wording changes. The sheet can go to scripting once fixes 1–8 are
made and every ⚠️ row is used only with the hedge given below.

**On the owner's rule (no single cartel):** the sheet's thesis is sound. Row C4, script-safe fact 28 and the "avoid"
list all say "a system, not a cartel". Every independent source I read supports that. Four places still pull the other
way:
- the working title, "drug **empire**";
- Reveal 1 ("turned Shan State into an opium zone");
- script-safe fact 3 ("historians now say");
- script-safe fact 8 ("retake southern China").

Fixes 10, 15, 18 and 32 cover them. Air America, the CIA's role and the gold-bar naming story are correctly marked
DISPUTED. Fix 20 tightens the CIA framing.

### How the claims were checked
- **Reachable:** web search; en.wikipedia.org (`action=raw`, used only to find citations); the Burma Library copy of
  Lintner 2000, re-read in Research's local text; and the Commons API for metadata only.
- **Refused by the network:** unodc.org, crisisgroup.org, gijn.org, history.state.gov, cia.gov, treasury.gov,
  drugsandalcohol.ie, tni.org, rfa.org and bnionline.net.
  - So UNODC, Crisis Group, FRUS and Treasury wording was confirmed through search summaries of the original pages,
    plus at least one unrelated outlet.
  - "(search)" in a row means that.
- **Commons rate limits:** Commons returned HTTP 429 after one metadata query. I honoured Retry-After three times, then
  stopped. The file-page licence rationales were therefore **not** read (see section 5).
- **Not opened:** no book or thesis PDF was downloaded.

---

## 1. Date conflicts and open questions (owner's priority 3–4)

| Question | Finding | Use |
|---|---|---|
| UN Res. 707 (VII): 22 or 23 April 1953? | **23 April 1953.** The UN Digital Library voting record (669592) gives a vote date of 1953-04-23, 59 yes, 0 no, 1 abstention. The FRUS 1952–54 vol. XII doc. 68 reports the same tally, with **the Republic of China abstaining** (search). Lintner 2000 p.7 ("22 April") is wrong. | "On 23 April 1953". ✅ |
| Li Mi's announcement: 29 or 30 May 1954? | **Not fully settled.** The primary record, a US embassy telegram printed in FRUS (doc. 165), says Li Mi "issued a public statement on May 29" announcing that the evacuation was complete and the army liquidated. Wikipedia's 30 May has no better source, and may reflect a time-zone or press-date difference. | "At the end of May 1954". If a day is needed: "29 May, according to a US diplomatic cable". |
| CPB headquarters stormed: 16 or 17 April 1989? | **17 April 1989** in Lintner 2000 p.16, the UWSA and Wa State articles' sources and several reports (search). The only "16 April" is Wikipedia's CPB article, citing Lintner 1990 p.1, which could not be opened. | "In April 1989". "17 April 1989" is fine on screen. |
| Khun Sa freed: 1973 or 1974? | **1974.** Lintner contradicts himself: 1973 on p.12, but "release from jail in Mandalay in 1974" on p.13. Detailed accounts give 7 September 1974, Mandalay, after the doctors were kidnapped in April 1973 (search; several secondary accounts). | "In 1974". |
| First use of the name: 12 July or 24 July 1971? | **Not settled.** The only dated print source is Lintner (GIJN 2022; Asia Pacific Media Services 2003): *Far Eastern Economic Review*, "A Wonderland of Opium", T.D. Allman, 24 July 1971, quoting Marshall Green. No source for "12 July" was found. A House Foreign Affairs hearing index lists Green as a witness on 9 July 1971, which may be the origin of a mid-July date (search). A CIA memo was already using the term by October 1971. | "In July 1971". Say "credited to", not "coined by". |
| Who led in 2026, Myanmar or Afghanistan? | **No UNODC statement ranks 2026.** On UNODC's own estimates: **Afghanistan produced more opium** (about 1,466 t, up from 296 t in 2025; Oct 2026 survey). **Myanmar had more land under poppy** (58,100 ha against just over 43,000 ha) and produced about 980 t. | Never say Myanmar "is" the world's largest producer. Give both numbers with the split (fix 3). |
| "Ban Khwan is now the casino zone" (K26) | **Not confirmed. Not for narration.** The circumstantial evidence:<br>- McCoy places Ban Khwan "twenty miles northwest of Ban Houei Sai", a lumber town on the Mekong. Ouane's sawmill was there, and the nearest Lao army post was Ton Peung (W-1967, citing McCoy and Gibson).<br>- Laungaramsri (IIAS 2017) says a village called **Ban Kwan**, 116 households, was moved for the GTSEZ in Ton Pheung district.<br>- My rough straight-line estimate puts today's casino about 34 km (21 miles) west-northwest of Houayxay, which fits.<br>But no scholarly source says the battle site and the zone are the same place. The only claim that they are is an op-ed (BNI). | Keep it out of narration, captions and titles. If a later source confirms it, use: "The battle was fought at a riverside village whose site, researchers say, is now inside the casino zone." |

---

## 2. Claims table

The verdicts apply to the claim as worded in `RESEARCH.md`. "Attribute" means the script must say who says it.

### Part A: the name and the place

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| G01 | Cold open, Ch.1 | Tripoint of Myanmar, Laos and Thailand, centred on the Ruak–Mekong confluence at Sop Ruak | ✅ | W-BSR; Laungaramsri 2017; standard maps | — |
| G02 | Ch.1 map; story paragraph ("size of a mid-sized country") | About 200,000 km², 6–7 million people | ⚠️ | Only Lintner gives this (GIJN; search). Other reference works give far larger areas: about 150,000 sq mi (SAGE *Encyclopedia of Drug Policy*), or 950,000 km² for the wide definition. | "It has no fixed border; definitions vary widely." If a number is shown: "about 200,000 km², by one estimate (Lintner)", labelled ESTIMATE. Drop "size of a mid-sized country". |
| G03 | Ch.1, "The name answered", Short 1 | Name from 1971, credited to Marshall Green | ✅ | Chouvy 2010 (JSTOR excerpt: "first coined by ... Marshall Green"); Lintner (GIJN; APMS 2003); CIA usage by Oct 1971 (search) | Say "**credited to**" a US diplomat. Green was Assistant Secretary of State for East Asian and Pacific Affairs. |
| G04 | same | Press conference 12 July vs FEER 24 July 1971 | ⚠️ | See section 1. 12 July is unconfirmed. | "In July 1971". Don't fake the FEER cover. |
| G05 | same | Green said most opium was not grown in China, as Washington opened to Beijing | ✅ (attribute) | Lintner, GIJN and APMS reprint (same author); Nixon's China visit was announced on 15 July 1971 | "According to the journalist Bertil Lintner…" |
| G06 | Short 1 twist | Lintner 2000 gave the gold-bar origin; Lintner 2022 says gold "was not how and why the area got its name" | ✅ as DISPUTED | Lintner 2000 p.11 re-read: "exchanged for bars of pure gold, hence the area's nickname"; GIJN 2022 wording confirmed (search) | Both are the same author. Say "the journalist who first wrote down the gold story later corrected it", not "historians now say" (fix 10). |
| G07 | — | "The CIA named it": unsupported | ✅ (the row's assessment is right) | No source found | Don't mention it, or label it as having no reliable support. |
| G08 | — | "Capital 'G' and 'T'" quote | ⚠️ | Lintner only (APMS reprint and GIJN) | Attribute to Lintner, or omit. |
| G09 | Ch.1 | Sop Ruak tourist site, Hall of Opium (2003), House of Opium, no opium grown | ✅ | W-BSR; Lintner, APMS 2003 (the Hall of Opium took 4 years and US$10m) | — |
| G10 | Ch.1, Ch.5 | GTSEZ: 2007, Kings Romans (HK), 99-year lease, 10,000 ha, of which 3,000 ha duty-free | ✅ | Laungaramsri 2017 ("more than 100 square kilometers", 99-year lease); SCMP; W-GTSEZ | — |
| G11 | optional | Myanmar-side resort casino | ⚠️ | W-BSR only | Optional; don't name the business. |

### Part B: opium before the Cold War

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| H01 | Ch.2 | Before WWII, opium was legal across SE Asia under government monopolies | ✅ | Foster, *J. Canadian Hist. Assoc.* 2009 (nearly all legal opium came through government monopoly or farm systems); Trocki, *JSEAS* 2002 (search) | "…sold through government monopolies or licensed franchises." |
| H02 | Ch.2; timeline "1852" | 1852 royal franchise "under British pressure"; farms gave 40–50% of revenue | ⚠️ | Tarling, *JSS* 1962: Mongkut's opium-farm regulations date from **1851** and were written into the 1855 Bowring Treaty. The LSE SEAC blog stresses Mongkut's revenue motive. 40–50% not confirmed. | "In the early 1850s, Siam's king legalised and taxed opium through a royal franchise run by Chinese tax farmers; an 1855 treaty with Britain then opened Siam to opium imports." Drop 40–50%. |
| H03 | — | 147 t in 1913; 200,000 addicts; 15–20% of revenue | ⚠️ | McCoy only (via Lintner) | Attribute to McCoy, or omit. |
| H04 | Ch.2 | East India Company opium; Treaty of Nanjing, 29 Aug 1842; Hong Kong; 6,500 t in 1880 | ✅ | Standard history; Lintner p.3 re-read | — |
| H05 | Ch.2 | China banned smoking in 1729, and cultivation and import in 1799 | ⚠️ | 1729 is standard. Sources give 1796–1800 for the import ban. | "China banned opium in the 1700s." |
| H06 | Ch.2 | Poppy spread from Yunnan; earned 2–4× wheat | ⚠️ | Lintner only | Attribute the 2–4×, or drop it. |
| H07 | Ch.2 | The Régie: "more than half of all revenues" by 1900; 3,500 dens in 1930 | ❌ | Budget figures excerpted from the *Bulletin de la Société des Études Indochinoises* (Cambodge Mag) and entreprises-coloniales.fr: opium supplied about **a quarter** of the general budget in 1902–05 (e.g. 8.1m of 32m piastres in 1905). "Almost half" appears only for c. 1919–20. | "Opium was one of French Indochina's biggest sources of revenue: about a quarter of the colony's budget in the early 1900s." Drop "more than half by 1900". 3,500 dens: attribute or drop. |
| H08 | Ch.2 | Shan principalities were British protectorates, not "Burma proper" | ✅ | Standard; Lintner p.4 re-read | — |
| H09 | Ch.2 | Pre-war Shan hills grew "perhaps 30 tons" | ⚠️ | Lintner only (an estimate) | ESTIMATE, attributed: "by one estimate". |
| H10 | — | Milne 1910 quote | ✅ (attribute) | Verbatim in Lintner p.5 (re-read) | — |
| H11 | — | Colonial officials judged the Burmese "ill-suited" to opium | ⚠️ | Wright 2014 summary only | Attribute to the historian Ashley Wright. |
| H12 | Ch.2 | British Burma never stopped upland poppy or smuggling | ✅ | Lally 2024 (UCL open access); Maule 1992 and 2002 (search) | "State complicity" is Lally's term: attribute it. |
| H13 | — | Touby Lyfoung quote | ⚠️ | Single chain (Lamour & Lamberti via Lintner) | Attribute, or omit. |
| H14 | Ch.2 | Communist China's suppression pushed production south | ✅ (direction) | McCoy via W-GT; Lintner p.7 | No "ten million addicts". |
| H15 | Ch.5, Short 3 | Ban by proclamation of 9 Dec 1958; >8,000 pipes burned at Sanam Luang, 1 Jul 1959 | ✅ | ONCB history (GlobalSecurity); *Bangkok Post* "Thailand Journey" (search) | The Sarit quote's exact words come only from the *Bangkok Post*: "as reported by the Bangkok Post", or paraphrase. |

### Part C: the Cold War

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| K01 | Ch.3, Short 2 | KMT crossed into Shan State, Dec 1949–Jan 1950; later led by Li Mi | ✅ | Lintner p.7; W-KMT (Young; Taylor) | KMT first mention: fix 30. |
| K02 | Ch.3 | Driven from Tachileik in 1950; base at Mong Hsat; airstrip rebuilt | ✅ | Lintner p.7; W-KMT (Young) | — |
| K03 | Ch.3 | About 12,000 men by the end of 1953 | ⚠️ | Lintner p.7 only for 12,000 | "about 12,000, by one estimate" (ESTIMATE). |
| K04 | Ch.3 | Repeated failed invasions of Yunnan | ✅ | Lintner; McCoy (via W-KMT) | No count, no force size. |
| K05 | Ch.3 | CIA covert supply ("Operation Paper"), approved by Truman, via Thailand | ✅ | Peter Dale Scott, "Operation Paper", *Asia-Pacific Journal* (Truman approved it, Nov 1950); Kaufman 2001; McCoy; Lintner p.8 (re-read) | Leave out "largely without the State Department's knowledge" unless sourced to Kaufman's text. |
| K06 | Ch.3 | US motive: harass China and divert it from Korea | ✅ | Kaufman 2001 p.441 (via W-KMT); Scott | Citation fix: see F1. |
| K07 | Ch.3 | Opium rose from 30 t to 300–600 t, vs about 150 t in 1956 | ⚠️ | Lintner 2000 and 2022 (same author) vs Derks 2012 | "Production rose several-fold" (ESTIMATE, DISPUTED on the size). |
| K08 | — | Phao Sriyanond handled KMT opium; "client of the CIA" | ⚠️ | McCoy only | Attribute to McCoy. |
| K09 | Ch.3, Short 2 | Duan Xiwen: "…the only money is opium" (*Weekend Telegraph*, 10 Mar 1967) | ✅ (attribute) | Quoted by Lintner (p.7, fn 27, re-read) and McCoy 1972; the original was not seen | "A KMT general told a British newspaper in 1967…" |
| K10 | — | Missionary quote, Kengtung, 1957 | ⚠️ | Lintner only | Attribute. |
| K11 | Ch.3, carousel | Res. 707 (VII), 23 Apr 1953, 59–0–1; "foreign forces" must be disarmed and interned, or leave | ✅ | UN Digital Library 669592; FRUS doc. 68; Refworld text (search) | Abstainer: the Republic of China. |
| K12 | Ch.3 | Operative text names no country | ✅ | Refworld text summary (search) | — |
| K13 | Ch.3 | Four-Nation Commission; evacuations 1953–54; dissolution in May 1954; about 6,000 stayed | ✅ | FRUS docs 165 and 89; W-KMT | "Thousands stayed" (the 6,000 figure varies between sources). |
| K14 | — | "Rusting museum pieces" | ⚠️ | Single chain | Attribute. |
| K15 | Ch.3 | 1960–61 joint operations; aircraft shot down 15 Feb 1961; about 4,400 evacuated | ✅ | Air-force histories and aviation records (search: a KMT-chartered PB4Y shot down by Burmese Sea Furies on 15 Feb 1961); W-KMT (Gibson) | "About 4,000". |
| K16 | Ch.4 | KMT remnants at Mae Salong and Tam Ngob taxed opium convoys | ✅ | Lintner pp.10–11; W-Mae Salong | — |
| K17 | — | About 40% of the budget went to the army in 1952–54 | ⚠️ | Taylor only | Attribute, or omit. |
| K18 | Ch.4 | First Shan battles 1959; coup 2 Mar 1962 | ✅ | Standard; Lintner p.8 | — |
| K19 | Ch.4 | Chao Tzang Yawnghwe quote | ✅ (OPINION) | Verbatim via Lintner p.9 | Label it his view, and say he was a Shan nationalist leader. |
| K20 | — | ">80% of consumer goods smuggled" | ⚠️ | Lintner only | Attribute. |
| K21 | bridge to ep15 | Jade vs opium quote | ⚠️ | Lintner only | Attribute. |
| K22 | — | First heroin refineries near Ban Houay Xay | ⚠️ | Lintner only | Attribute. |
| K23 | Ch.4, Reveal 2 | 1963 KKY militias allowed to move opium on government roads; disbanded 1973 | ✅ | Lintner pp.10, 12; *The Irrawaddy*; Mannheim Pro-Government Militias Database; McCoy (search) | ESTABLISHED. |
| K24 | Ch.4 | China armed the CPB from 1968; base area along Yunnan | ✅ | Lintner p.10; Smith 1991 | — |
| K25 | Ch.4 | 1967 Opium War at Ban Khwan; Ouane bombed both sides and took the opium | ✅ | McCoy pp.322–329 and Gibson ch.21 (two works); akha.org McCoy text (search) | No reconstruction of the battle. |
| K26 | — | Ban Khwan = casino zone | ⚠️ | See section 1 | **Not for narration.** |
| K27 | Ch.4 | Air America and the CIA: McCoy vs Leary | ✅ as DISPUTED | Quotes confirmed in W-AIRAM (McCoy 2003 p.385; Leary in *Studies in Intelligence*, the CIA's own journal) | Say Leary wrote in the CIA's journal. Fix 20. |
| K28 | Ch.4 | CIA sought the galleys of McCoy's book; Harper & Row published anyway; 1972 IG inquiry | ✅ | Hersh, NYT, 21 Jul 1972 (CIA Reading Room copy); *NY Review of Books* correspondence, 21 Sep 1972; CIA IG memo (search) | Add the CIA's own finding: the IG found "nothing to substantiate" Agency or Air America involvement. |
| K29 | — | 10–15% of US enlisted men in Vietnam used heroin (1971) | ⚠️ | The figure is from the May 1971 Steele–Murphy congressional report and Army doctors. Later reviews questioned it: about 5% failed urine tests (search). | "A 1971 US congressional report estimated 10–15%; later studies questioned the figure." Or drop it. |
| K30 | — | UNFDAC 1976–81 phase "had no impact" | ⚠️ | Lintner only | Attribute. |
| K31 | — | KMT intelligence "for Taiwan, the US and Thailand" | ⚠️ | Lintner only | Attribute. |
| K32 | — | 1972 burning of "26 tons said to be opium" | ⚠️ | Lintner only (re-read) | Attribute; optional. |

### Part D: people

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| D01 | Ch.4 | Khun Sa (1934–2007): KKY 1963; arrested 1969 for treason, not drugs; freed 1974; SUA, then MTA (1985) | ✅ | W-KS (Lintner; Smith); Taipei Times and CTV obituaries; Lintner pp.12–13 | Release year: 1974 (section 1). |
| D02 | Ch.4 | Indicted January 1990; US$2m reward; surrendered January 1996; not extradited | ❌ (indictment date) | AP, March 1990: a Brooklyn grand jury returned the indictment in **December 1989**; it was made public in **March 1990**. Reward: only a 2007 Dawn obituary. Surrender on 5 Jan 1996 ✅. | "In 1989 a US grand jury indicted him on heroin charges." Drop the reward, or say "the US offered a reward". |
| D03 | — | Refiners paid him; sale offers to the US (1977) and Australia (1988); Evans quote | ⚠️ | 1977 offer: Frontline letters; TIME. Evans quote and the 1988 year: W-KS only. | Attribute; check Hansard before quoting Evans. |
| D04 | Ch.4 | Lo Hsing Han (1935–2013): arrested in Thailand 1973; death sentence for insurrection; amnestied 1980 | ⚠️ | Al Jazeera, CBS, *The Irrawaddy*, *Bangkok Post* obituaries agree on 1973, the treason/insurrection conviction, the 1980 amnesty and death on 6 Jul 2013. Birth year conflicts (1933 vs 1935). | Give no birth year. Don't name his relatives or companies. |
| D05 | optional | Olive Yang | ✅ | Lintner p.7 (re-read); Ong 2023 | — |
| D06 | — | Other figures named (all deceased public figures) | ✅ | — | Neutral wording, sourced facts only. |

### Part E: 1988–2008

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| P01 | Ch.5 | US estimates: 836 t (1987) → 2,340 t (1995) | ⚠️ (acceptable if attributed) | Single chain: US INCSR via Lintner p.15 (re-read) | "US government estimates…" (ESTIMATE). |
| P02 | Ch.5 | Region's share 1/3 (1998) → ~5% (2007); "in 1990 Myanmar alone produced more than half" | ⚠️ | TNI 2008 quoting UNODC ✅ for 1998 and 2007. For 1990, a UNODC release says **Southeast Asia** produced more than half of the world's illicit opium. The Myanmar-alone claim rests on an AP line via Wikipedia. | "In 1990, Southeast Asia produced more than half of the world's illicit opium, most of it in Myanmar (UNODC)." |
| P03 | Ch.5 | CPB collapse: Kokang mutiny 12 Mar 1989; HQ stormed April 1989; split into UWSA, MNDAA, NDAA, NDA-K | ✅ | Lintner p.16; W-MNDAA (South 2008); UWSA sources | "April 1989" (section 1). |
| P04 | Ch.5 | Ceasefire groups were allowed to do "any kind of business" | ✅ (attribute) | Lintner pp.16–17 (re-read); the pattern is in Meehan 2011 and ICG 2019 | Attribute the quote. |
| P05 | Ch.5 | Junta's motive after 1988 | ✅ (attribute) | Lintner; Smith | "As historians such as Lintner and Smith explain…" |
| P06 | Ch.5 | Meehan: the drugs trade "a central arena through which state power has been constructed and reproduced" | ✅ | Cambridge abstract page (search) | OPINION/analysis, attributed. |
| P07 | — | 17 new refineries near Kokang | ⚠️ | Lintner only (re-read) | Attribute ("intelligence sources, according to Lintner"). |
| P08 | — | "Whitening tax" | ⚠️ | Lintner only (re-read) | Attribute. |
| P09 | Ch.5 | UWSA: largest non-state army, 20,000–30,000; does not seek independence | ✅ (ESTIMATE) | Myanmar Peace Monitor; *The Irrawaddy* (WikiLeaks cables) via W-UWSA | "usually described as the largest". |
| P10 | Ch.5; timeline 2003 | "The DEA labelled the UWSA a narcotics trafficking organisation (2003)"; OFAC listed 11 people and 16 companies (Nov 2005) | ❌ (agency) | OFAC/Treasury and GlobalSecurity (search): on 29 May 2003 the UWSA was designated under the **Foreign Narcotics Kingpin Designation Act**, a presidential/Treasury listing, not a DEA one. The Nov 2005 OFAC action ✅. | "In 2003 the US government listed the UWSA under its drug-kingpin law; in 2005 the US Treasury added 11 people and 16 companies it said were part of the network." Name no individuals. |
| P11 | Ch.5 | 2005 Wa poppy ban, with UN and Chinese help | ✅ | TNI/Kramer; W-UWSA | The "pawns" framing is the UWSP's own: attribute it. |
| P12 | Ch.5 | TNI: the decline "caused major suffering" | ✅ | TNI 2008 entry (read by Research) | Attribute. |
| P13 | Ch.5 | 21,500 ha (2006) → 27,700 ha (2007) | ✅ | UNODC press release, 10 Oct 2007 (UN press, UNIS Vienna, US cables) | — |
| P14 | Ch.5 | Early-1990s labs began making meth | ⚠️ | Lintner only | "By the 1990s…", attributed. |
| P15 | — | "Asia's first and only state which survives on the export of narcotics" | ✅ (as OPINION) | Verbatim, Lintner p.21 (re-read) | Never as fact. Give the government's position. |

### Part F: the modern numbers

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| M01 | Ch.5 chart; timeline "2014: a second peak" | Peak of 57,600 ha in 2014 → 29,500 ha in 2020 | ⚠️ | 2014 = 57,600 ✅ (*The Irrawaddy*, UN News), but **2013 = 57,800**, slightly higher. 2020 = 29,500 ✅ (UNODC 2021 release). | "After peaking at about 58,000 hectares in 2013–14…" |
| M02 | Ch.5, script-safe 20 | 2022: +33% to 40,100 ha; 790 t (+88%); Douglas: "economic, security and governance disruptions" | ✅ | UNODC Jan 2023 release; Al Jazeera; AA; RFA ("nearly doubles"); the Douglas quote is confirmed (search) | +88% = 423 → 790 t. "Nearly doubled" is the safer spoken form. |
| M03 | script-safe 27 | Douglas, May 2021: "a poverty economy" | ⚠️ | VOA via W-OPMY only | A UNODC official said it, not "the UN" (fix 16). |
| M04 | Ch.5, carousel | 2023: 1,080 t from 47,100 ha; Afghanistan down about 95% to about 330 t | ✅ | UN News (12 Dec 2023); *The Diplomat*; NBC. Afghanistan: 333 t, cultivation down 95% (UNODC Nov 2023; Al Jazeera; Dawn). | "about 330 tonnes" is fine. |
| M05 | Ch.5 | 2024: 45,200 ha, about 995 t; UNODC quote | ✅ | W-GT; W-OPMY; myanmar.un.org listing (search) | The 88% Shan share was not independently confirmed: say "most". |
| M06 | — | 2025: +17% to 53,100 ha; about 1,010 t; farm-gate US$365/kg | ⚠️ | Area and production ✅: 1,010 t (range 822–1,340), per UNODC 2025 (UN News, Al Jazeera, AA). The price conflicts: US$365 (UNODC Bangkok) vs US$329 (Al Jazeera). | Drop the price. |
| M07 | Ch.5, key numbers, script-safe 22 | 2026: +9% to 58,100 ha, highest since 2003; **976 t (772–1,334)**; Shan 89%; **19% → 61% of villages** | ❌ | 58,100 ha, +9% ✅. "Highest since 2003" ✅: UNODC data give 62,200 ha in 2003 and 44,200 in 2004 (press say "21-year high"). Shan 89% ✅ (*Nation Thailand*). **Production is reported as "about 980 t", down 3% (*Nation*), or "stable at around 1,000 t" (AFP/*The Star*). 976 t and the range were not found.** **19% → 61% is "households", not villages**, and only *The Edge* reports it. | "About 980 tonnes" or "close to 1,000 tonnes". "The most land under poppy in more than twenty years". Households, attributed, or drop. |
| M08 | Ch.5 | WDR 2026: largest producer "over the 2023-2025 period" | ✅ | data.unodc.org/wdr2026 (search) | — |
| M09 | Ch.5 | Afghanistan 2026: about 43,000 ha, 1,466 t (800–2,400); the Taliban disputed it; the ranges overlap | ⚠️ | 43,000+ ha and 1,466 t ✅ (UNIS Vienna; UN News; Dawn; APP). The range, the Taliban dispute and "ranges overlap" were not found. | Fix 3. |
| M10 | Ch.5 | Shan State "believed to be the largest methamphetamine producing area in the world" | ✅ (attribute) | UNODC statement via CNN, 2018 (W-GT) | "UNODC has said…" |
| M11 | Ch.5 | ICG three phases; meth "dwarfs the area's formal economy"; military quote | ✅ (attribute) | ICG via *Frontier* summary (Burma Library; read by Research) | Attribute to Crisis Group, 2019. |
| M12 | Ch.5 | ICG: infrastructure, precursors, safe haven | ✅ (attribute) | as M11 | — |
| M13 | Ch.5, script-safe 23 | 171 t (2021), 236 t (2024), **349 t (2025, +48%)**; Thailand >159 t; ketamine 52.5 t; ">5× a decade earlier" | ⚠️ | 349 t, +48%, 236 t ✅ (UNODC 12 Jun 2026 release; AsiaNews). 2021 = 171.5 t ✅ (VOA, RFA). Ketamine 52.5 t ✅. **Thailand >159 t and "more than five times a decade earlier": not found.** | Keep the confirmed numbers, always "seized". Drop the Thailand figure and the "five times". |
| M14 | Global connection | Meth US$5.50/g Myanmar, US$13.50 Thailand, ~US$508 Japan | ⚠️ | AsiaNews summary only | "UNODC figures, as reported by AsiaNews…", or leave out the Japan price. |
| M15 | — | Meth is the leading drug for treatment in the region | ⚠️ | UNODC only | Attribute. |
| M16 | Ch.5 | "April–May 2020": 193 million tablets | ❌ (dates) | UNODC and *The Diplomat*: the operation ran **20 Feb – 9 Apr 2020** in Kutkai Township, and was announced on 18 May 2020. 193.55 million tablets ✅. | "In early 2020, Myanmar police reported Asia's largest drug seizure…" (ATTRIBUTED). |
| M17 | Ch.5 | "Underlying drivers … remain firmly in place" | ⚠️ | The search shows Schantz (UNODC) saying the drivers "remain in place". "Firmly" is not confirmed. | Paraphrase; no quote marks. |
| M18 | Ch.5 | Scam losses of US$18–37bn in 2023; quote "inaccessible and autonomous…" | ⚠️ | The figure ✅ (UNODC Oct 2024; OCCRP; Infosecurity; Jurist). The quote was not found. | Keep the figure (ESTIMATE). Paraphrase the quote. |

### Part G: three countries, plus China

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| L01 | Short 3 | Thailand grew little; mainly a transit and finance hub | ⚠️ | Lintner only | Attribute. |
| L02 | Short 3 | Royal Project, 1969, Doi Pui; Magsaysay Award 1988 | ✅ | Ramon Magsaysay Award Foundation (rmaward.asia); Google Arts & Culture (search) | Neutral wording. |
| L03 | Short 3 | Doi Tung: 1988; about 15,000 ha; about 11,000 people, 29 villages; UNODC recognition 2003 | ✅ | *Bangkok Post*; UN DESA SDG partnership page (10,617 people, 29 villages, 2019) | The forest-cover figures are the foundation's own: attribute them. |
| L04 | — | Laos 140–160 t (2000) | ⚠️ | Lintner only | Attribute; no law date. |
| L05 | Ch.5, Short 3 | Treasury, 30 Jan 2018: Zhao Wei TCO, "array of horrendous illicit activities…"; owner's denial | ✅ | Quote confirmed (Free Beacon; Treasury page; Federal Register, 5 Feb 2018). Denial: RFA, 5 Feb 2018. | An official allegation, not a court finding. See section 4. |
| L06 | Ch.5 | Chinese-enclave description; Bokeo "poorest to best-off" | ⚠️ | Single source each | Attribute both. |
| L07 | Ch.5, Short 3 | 5 Oct 2011: 13 Chinese crew killed; joint patrols from Dec 2011 | ✅ | Reuters; *Bangkok Post*; Irish Times | No imagery of the victims. |
| L08 | — | Naw Kham captured in 2012, executed 1 Mar 2013; **nine Thai soldiers arrested** | ⚠️ | Naw Kham ✅ (some outlets say Feb 2013). Soldiers: no conviction found. | Keep Naw Kham brief, with no execution imagery. **Drop the soldiers line.** |
| L09 | Short 3 | 172nd patrol, Dec 2026 | ✅ | China Daily; ECNS; GMW (23 Dec 2026, "first patrol of the 15th year") | Chinese state media: attribute. |
| L10 | — | TNI 2012 on opium substitution | ⚠️ | TNI only | Attribute. |
| L11 | Ch.5 | ICG 2024: Beijing tacitly supported the late-2023 offensive, partly over scam centres | ✅ (attribute) | ICG summary; *The Register*; Stimson; USIP (search) | Add the counterpoint (ISEAS, USIP): this was not proxy sponsorship. |
| L12 | — | Heroin routes shifted to southern China | ⚠️ | Chin 2007 only | Attribute. |

### Part H: the human side

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| U01 | Ending | Farmers "earned a pittance" | ⚠️ | Lintner only (re-read) | Attribute. |
| U02 | — | 70–80% male addiction "in some villages" (1960s) | ⚠️ | Lintner's own footnote shows the figure comes from **one** "middle-sized Red Lahu village" (re-read). | Drop it. If kept: "one 1960s study of a single village", with no ethnic group named on screen. |
| U03 | Ending, script-safe 27 | 19% → 61% of villages grow poppy | ❌ | As M07: reported as **households**, by one outlet | "UNODC found far more households growing poppy than in 2019", attributed, or drop. |
| U04 | — | "Cycle of poverty … will only deepen" | ⚠️ | A paraphrase in reports | No quote marks. |
| U05 | Ch.5 | Meth use and injecting rose; harm-reduction reach "tiny" | ✅ | TNI 2008 (read) | Attribute. |
| U06 | Ending | Hill peoples grew poppy; profits went to armed groups and traders | ✅ (pattern) | Lintner; W-OPMY; TNI | Never present an ethnic group as criminal. |

### Framing and source-key rows

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| F1 | Source key KAUFMAN2001 | "*Diplomatic History* 25(3): 440–456" | ❌ | Cambridge Core and JSTOR 3451165: **Kaufman, V.S., "Trouble in the Golden Triangle: The United States, Taiwan and the 93rd Nationalist Division", *The China Quarterly* 166 (June 2001): 440–456** | Correct the citation. Add Scott (APJ) as the 2nd source for K05. |
| F2 | Title | "…Became a Global Drug **Empire**" | ⚠️ | Contradicts the film's own conclusion (C4) and the owner's rule | Owner decision (section 6). |
| F3 | Story paragraph | "the size of a mid-sized country" | ⚠️ | As G02 | Drop it. |
| F4 | Reveal 1 | The KMT "turned Shan State into an opium zone" | ⚠️ | Opium was already grown in Kokang and the Wa hills (H09). The KMT-led expansion is Lintner's and McCoy's account. | "The first big expansion of opium here came with a defeated foreign army, which the US supplied in secret", attributed. |
| F5 | Script-safe 3 | "historians now say that is not where the name came from" | ⚠️ | One journalist (Lintner) revised himself; Chouvy credits Green | Fix 10. |
| F6 | Script-safe 8 | "hoping they would retake southern China" | ⚠️ | Kaufman: "harass southwest China and divert Chinese resources from the Korean War" | Fix 15. |
| F7 | Script-safe 26 | Thailand cut poppy "with crop-replacement projects" | ⚠️ | A single-cause credit. Eradication, enforcement and economic growth also played a part (LSE "Development not drug control"; TNI). | Fix 17. |
| F8 | Script-safe 27 | "The UN calls it a poverty economy" | ⚠️ | One UNODC official, 2021 | Fix 16. |
| F9 | First-mention table | KMT = "China's Nationalist army"; CPB = "an insurgent army" | ⚠️ | The KMT is a party; the CPB was a party with an army | Fix 30. |

---

## 3. The 32 hand-off claims (summary)

| # | Item | Result |
|---|---|---|
| 1 | Geography; ~200,000 km² **(P)** | G01 ✅. Size ⚠️: single source; others give much larger areas. Drop the number, or attribute it. |
| 2 | Name: 1971, Green, venue **(P)**; gold story **(P)** | Credited to Green, July 1971 ✅. The day is unresolved ⚠️. Gold story ✅ as DISPUTED. |
| 3 | Museums; GTSEZ | ✅ |
| 4 | Monopolies; Siam 1852 **(P)**; Régie "more than half" **(P)** | Monopolies ✅. Siam: 1851–55 ⚠️. Régie ❌ (about a quarter). |
| 5 | Thailand 1958/59; Sarit quote | ✅; the quote is single-source ⚠️ |
| 6 | KMT crossing, Mong Hsat, 12,000 | ✅; 12,000 ⚠️ |
| 7 | CIA covert supply and motives **(P)** | ✅ (Scott APJ; Kaufman, *China Quarterly*, citation corrected) |
| 8 | Opium tax and rise; Duan Xiwen quote **(P)** | Rise ⚠️ ("several-fold"); quote ✅, attributed |
| 9 | Res. 707 **(P)** | ✅ 23 Apr 1953, 59–0–1, the ROC abstaining |
| 10 | Evacuations 1953–54, 1961 | ✅ |
| 11 | 1959, 1962, the Burmese Way to Socialism | ✅ |
| 12 | KKY **(P)** | ✅ |
| 13 | China–CPB 1968–78 | ✅ |
| 14 | 1967 Opium War ✅; Ban Khwan = GTSEZ **(P)** | Not confirmed; not for narration |
| 15 | McCoy vs Leary; 10–15% | ✅ as DISPUTED; 10–15% ⚠️ (questioned) |
| 16 | Khun Sa, Lo Hsing Han | Mostly ✅; indictment date ❌; Lo's birth year ⚠️ |
| 17 | 836 → 2,340 t | ⚠️ attributed US estimate (acceptable) |
| 18 | CPB collapse, ceasefires, Meehan | ✅ |
| 19 | UWSA size, designations, 2005 ban | Size and ban ✅; "DEA 2003" ❌ |
| 20 | Region's share of world opium | ✅ for 1998 and 2007; the 1990 Myanmar-alone claim ⚠️ |
| 21 | UNODC series 2006–2026 **(P)** | 2006–25 ✅ (2014 "peak" ⚠️); 2026 area ✅, **976 t ❌** |
| 22 | Largest 2023–25; Afghan rebound 2026 **(P)** | ✅; the 2026 ranking is split (fix 3) |
| 23 | 19% → 61% **(P)** | ❌ households, not villages; single outlet |
| 24 | Douglas quotes | ✅ ("disruptions"); "poverty economy" ⚠️ single |
| 25 | ICG 2019 | ✅ attributed |
| 26 | Meth seizures **(P)**; prices **(P)** | 349/236/171/52.5 ✅; Thailand 159 t and "5×" ⚠️ dropped; prices ⚠️ |
| 27 | Mekong 2011, patrols | ✅ |
| 28 | Treasury wording, denial **(P)** | ✅ |
| 29 | Royal Project, Doi Tung, UNODC 2003 | ✅ |
| 30 | TNI 2012; ICG 2024 | ⚠️ / ✅ attributed |
| 31 | Current Shan State situation; governing body **(P)** | Not researched. Re-check at script lock. For any 2026 line, use the BLUEPRINT first-mention text for the current government. |
| 32 | Image licences | Section 5 |

---

## 4. Defamation, safety and dignity (owner's priority 5)

- **Living people.**
  - The only living individual named in the sheet as linked to crime is the GTSEZ owner, Zhao Wei (L05). That is an
    official US sanction, not a court finding.
  - If he is named at all, use the exact official wording ("the network the US Treasury calls the Zhao Wei
    Transnational Criminal Organization"), attribute it to the Treasury and 2018, and give his denial in the same beat.
  - Recommendation: don't speak his name. Put the designation title only in the on-screen source line, and show no
    image of him.
  - In narration, summarise the allegation as "drug, human and wildlife trafficking". Don't read out "child
    prostitution".
  - UWSA leaders and other US-designated or indicted people (for example Wei Hsueh-kang) stay unnamed, as the sheet
    says.
- **The "nine Thai soldiers" (L08):** they were suspects with no conviction found. Drop the line, because it implies
  guilt of an identifiable unit.
- **Deceased public figures** (Khun Sa, Lo Hsing Han, Li Mi, Duan Xiwen, Ouane Rattikone, Phao Sriyanond, Olive Yang,
  Naw Kham, Marshall Green): acceptable with the sourced facts and attribution as listed. McCoy's "client of the CIA"
  for Phao must be attributed.
- **Thailand:** describe the royal projects neutrally, with no evaluative words about the monarchy (lèse-majesté risk).
  Thailand's 2003 "war on drugs" has not been researched; do not mention it without separate research (section 6).
- **Ethnic groups:**
  - U02 is a single-village figure: drop it.
  - The 1954 photo file is captioned "Meo", an exonym the Hmong consider derogatory. Rejected below.
  - Never pair a named people with drug production on screen. Name organisations, not peoples.
- **Graphic or violent images:** none planned in the sheet. Confirmed bans:
  - no reconstruction of the 1967 battle, the 2011 killings, executions, laboratories or drug use;
  - no seizure close-ups.

  Add to the bans:
  - no image of the 1961 shoot-down wreck;
  - no Naw Kham trial or execution footage (Chinese state TV broadcast it);
  - no "latex collection" close-ups (rejected below).
- **Faces of farmers or victims:** reject the 1954 family photo and *Young MTA Recruits* (minors). Use only the
  faceless Maejantai frames (02, 04, 05, 06). Crowds at the ferry are acceptable only at a distance.
- **Owner safety:** the episode relies on published sources only. No source or interviewee is at risk.

---

## 5. Image licences (owner's priority 6)

Metadata was read from the Commons API on 27 Dec 2026 (one query, then HTTP 429). The file-page licence rationales
could not be opened, so rows marked "conditional" need one more look when Commons allows.

| File | Commons metadata seen | Verdict |
|---|---|---|
| Golden Triangle 2.jpg | CC BY 4.0, Douglas Perkins, 30 Dec 2014, 5270×1750 | ✅ Use. Credit "Douglas Perkins, CC BY 4.0". |
| Major illicit opium cultivation areas and trafficking routes, 1989 … LOC 2010593018.jpg | PD, US CIA, via loc.gov | ✅ |
| 1985 at Mae Sai-Tachileik Bridge. Spielvogel Archiv.jpg | CC BY-SA 3.0, own work, 1985 | ✅ Date as given by the photographer. |
| Siam (Thailand) and Shan States in 1892 Map by Britannica.jpg | PD; the file dates the edition to **1898** | ✅ Caption: "Britannica map, 1890s". |
| Ministers of Shan saopha.jpg | PD, J.G. Scott, 1906 | ✅ |
| A busy stacking room in the opium factory at Patna … V0019154.jpg | PD (Wellcome), lithograph after Sherwill, c. 1850 | ✅ |
| Marshall Green.png | PD (US government, 1965), 128×175 | ✅ Use small, in a frame. |
| Golden Triangle Special Economic Zone 1.jpg | CC0, Slleong, 2019 | ✅ |
| Kapok Star Hotel - view of building.jpg | CC0, Millethills, 2024; described as the Kings Roman casino | ✅ Building only; a factual caption with no allegation. |
| Air America Cap - Flickr - The Central Intelligence Agency.jpg | PD, CIA | ✅ |
| Opium-related items … img 01.jpg | CC BY 4.0, Chainwit.; the file itself says "Opium weights" | ✅ Caption per C14 ("often called 'opium weights'"). |
| Golden Triangle Buddha.jpg | PD (self-release), Nov 2003, 1536 px | ✅ |
| Maejantai Chiang Rai province 02.JPG | CC BY-SA 3.0, Takeaway, 2011, 1920 px | ✅ |
| Burmese troops surveying the Burma–China border in 1954.png | "Public domain", Burma Army, c. Apr 1954, **780×500** | ⚠️ Conditional. The PD rationale was not seen. Confirm the tag (e.g. PD-Myanmar) and the original publication before use. Low resolution. |
| Golden Triangle Monument at the Mekong River.jpg | CC BY-SA 4.0, own work; date **self-declared** 1995-05-01 | ⚠️ Usable, captioned "1995, according to the photographer". Don't build a "then vs now" beat on it. |
| 國防部 … 01–03.jpg (ROC MND) | Not read | ⚠️ Avoid unless the "Attribution" terms are confirmed; <1920 px. |
| **Khun Sa 1974.jpg** | "CC BY-SA 3.0", but the uploader (Battlesnake1) is **not** the author. It is credited to Satharn Pairaoh, "during documentary, Opium Warlords, produced by Adrian Cowell". | ❌ **Reject**: the licence is unverifiable, and it is probably a frame or still from a copyrighted documentary. Use only if a Commons VRT permission ticket exists. |
| **ครอบครัวของชาวแม้ว (2497) … .jpg** (Hmong family, 1954) | PD claim from a Thai book; identifiable faces; captioned "Meo" | ❌ **Reject**: faces of farmers, a derogatory exonym, and an uncertain US copyright status for a 1954 Thai photograph. |
| **Young MTA Recruits.jpg** | CC BY-SA 4.0, 1990, 1200 px; minors in uniform | ❌ Reject. |
| **Kings Romans tower seen across the Mekong from Sop Ruak.jpg** | CC BY 4.0; author field "NaN · Mot Dang"; the uploader differs | ❌ Reject (provenance). |
| **Collecting the latex from the opium poppy capsules.jpg** | CC BY 4.0, 2026, place unknown; shows hands harvesting | ❌ Reject (shows the harvesting process; place unknown). Use whole capsules or a labelled UK or Bangladesh field instead. |
| UN Photo, UNODC photos and maps, GIJN, Reuters, AFP, Al Jazeera, and the self-uploaded GTSEZ files | — | ❌ Not usable (owner's rule). Redraw UNODC data as our own chart or map, with a source line. Don't screenshot UN Digital Library pages; typeset the Res. 707 operative words ourselves, with the source line. |

All other candidates in RESEARCH "Visual sources" were not re-checked this pass. Their licences as listed are
plausible, but they need the same metadata check before `VISUALS.md` is locked.

---

## 6. Fix list (for the Research and Storytelling agents)

Fixes 1–8 are required to clear the ❌ rows. The rest are hedges for the ⚠️ rows that are likely to be scripted.

1. **M07 and key numbers:** replace "976 t (772–1,334)" with "about 980 tonnes", or "close to 1,000 tonnes"
   (UNODC, Dec 2026, as reported). No range unless it is read in the report.
2. **M07, U03 and script-safe 27:** 19% → 61% is **households**, reported only by *The Edge*. Say "households" and
   attribute it, or drop it.
3. **2026 ranking (M09, C10, timeline):** never say Myanmar "is" the world's largest producer. Script-safe wording:
   "From 2023 to 2025, the UN ranked Myanmar first. In 2026 Myanmar still had more land under poppy, but Afghanistan's
   harvest rebounded to an estimated 1,466 tonnes, more than Myanmar's estimated 980." (ESTIMATE.) Drop "the ranges
   overlap".
4. **P10, timeline 2003, OFAC-2005 key:** the 2003 UWSA listing was under the US Foreign Narcotics Kingpin
   Designation Act, not by the DEA.
5. **D02:** Khun Sa was indicted by a Brooklyn grand jury in **December 1989** (made public in March 1990), not
   January 1990. Drop the US$2m reward or make it general.
6. **M16:** the 2020 operation ran **20 Feb – 9 Apr 2020** (Kutkai Township) and was announced in May.
7. **H07:** replace "more than half of all revenues by 1900" with "about a quarter of the colony's budget in the early
   1900s".
8. **F1:** correct KAUFMAN2001 to *The China Quarterly* 166 (2001): 440–456. Add Peter Dale Scott, "Operation Paper"
   (*Asia-Pacific Journal: Japan Focus*) as the second source for K05.
9. **G03–G04:** "credited to Marshall Green" and "July 1971". No day. Not "coined by".
10. **G06 and script-safe 3:** "The journalist who first wrote that the name came from gold later said that 'was not
    how and why the area got its name'." Label it DISPUTED. Not "historians now say".
11. **G02 and story paragraph:** drop "size of a mid-sized country". Use "no fixed border; definitions vary", or
    attribute the 200,000 km² to Lintner.
12. **K29:** if used: "a 1971 US congressional report estimated 10–15%; later studies questioned it."
13. **U02:** drop the 70–80% figure (it comes from one village).
14. **H02 and carousel item 1:** "In the early 1850s…" (fix in section 2). Drop the 40–50%. "Under British pressure"
    is Lintner's reading: attribute it, or leave it out.
15. **Script-safe 8:** "hoping they would harass southern China and draw Chinese troops away from the Korean War".
16. **Script-safe 27:** "A UN drugs official called it 'a poverty economy'." Then the household drivers, attributed
    to UNODC.
17. **Script-safe 26 and Short 3:** "UN surveys now find very little poppy in Thailand. Crop-replacement projects,
    enforcement and economic growth all played a part — and the trade moved next door." Neutral on the monarchy.
18. **Reveal 1:** "The first big expansion of opium here came with a defeated foreign army that the United States
    supplied in secret", attributed to Lintner and McCoy. Opium was already grown in Kokang and the Wa hills.
19. **K26:** Ban Khwan = casino zone is **not for narration**, a caption, a Short or the description.
20. **K27–K28 and C2:** keep the DISPUTED tag.
    - **Documented:** the CIA armed and supplied the KMT and the Hmong army, and some of its allies traded opium.
    - **Contested:** whether US personnel knowingly carried drugs.
    - **Unsupported:** that the CIA ran the trade.
    - Say that Leary's article appeared in the CIA's own journal, and that the CIA's 1972 inspector-general memo found
      "nothing to substantiate" the charges against the Agency and Air America. Use McCoy's own careful words.
21. **M01 and timeline:** "peaked at about 58,000 hectares in 2013–14".
22. **P02:** "In 1990 Southeast Asia produced more than half of the world's illicit opium, most of it in Myanmar."
23. **M06:** drop the farm-gate price.
24. **M13:** keep 349 / 236 / 171.5 t and 52.5 t ketamine. Drop "Thailand over 159 t" and "five times a decade
    earlier". Always "seized".
25. **M14:** attribute the prices ("UNODC figures, as reported…"), or leave them out of narration.
26. **M17, M18 and U04:** paraphrase; no quotation marks until the original is read.
27. **D04:** give no birth year for Lo Hsing Han.
28. **L08:** drop the "nine Thai soldiers" line.
29. **L05:** use the official wording, attributed, with the denial (section 4).
30. **First mentions:**
    - "soldiers of the Kuomintang, China's Nationalist party, which lost the civil war to Mao's Communists in 1949";
    - "the Communist Party of Burma, a communist insurgency with its own army, backed by China from 1968 into the late
      1970s";
    - add the BLUEPRINT current-government line before any 2026 line about Myanmar's government.
31. **H15:** the Sarit quote: "as reported by the Bangkok Post", or paraphrase.
32. **Title:** see section 7.
33. **Images:** apply section 5. Reject Khun Sa 1974, the 1954 Hmong family photo, Young MTA Recruits, the "Mot Dang"
    file and the latex close-up.

---

## 7. For the owner to decide

1. **Title.** "How One Remote Borderland Became a Global Drug **Empire**" suggests one organisation, which the film's
   own conclusion denies. Options:
   - "…Became the Centre of a Global Drug Trade";
   - "…a Global Drug Hub";
   - keep "Empire" and use the film to take the word apart on screen.
2. **Naming the GTSEZ owner** (L05): recommend the source line only, with no spoken name.
3. **Thailand's 2003 "war on drugs"**: leave it out, or commission separate research (HRW, Thai inquiries) before
   Short 3.
4. **Burmese terms:** ရွှေတြိဂံ for "Golden Triangle" has only a weak source. Burmese words for opium and
   methamphetamine are unsourced. They need approval before the Burmese subtitles.
5. **Ban Khwan:** confirm it stays out unless a scholarly source is found.

---

## Counts

| | ✅ | ⚠️ | ❌ | Rows |
|---|---|---|---|---|
| A: name and place (G) | 7 | 4 | 0 | 11 |
| B: pre-Cold War (H) | 7 | 7 | 1 | 15 |
| C: Cold War (K) | 18 | 14 | 0 | 32 |
| D: people (D) | 3 | 2 | 1 | 6 |
| E: 1988–2008 (P) | 9 | 5 | 1 | 15 |
| F: modern numbers (M) | 7 | 9 | 2 | 18 |
| G: three countries (L) | 6 | 6 | 0 | 12 |
| H: human side (U) | 2 | 3 | 1 | 6 |
| Framing and source key (F) | 0 | 8 | 1 | 9 |
| **Total** | **59** | **58** | **7** | **124** |

**FAIL** for now: 7 ❌ remain on the sheet. Once fixes 1–8 are applied, and the ⚠️ rows are used only with the hedges
above, the sheet is fit for scripting. A full fact-check of `SCRIPT-DRAFT.md`, the Shorts, the carousel, the Burmese
lines and the upload text is still required before production.

---
---

# Script stage

Fact-checking agent (`rbs-fact-check`) · 27 Dec 2026 · input: `SCRIPT-DRAFT.md` (27 Dec 2026) and `lines.py`, which is
generated from it. I checked every narrated line in English and Burmese (95 documentary scenes and 27 Short lines),
the 8 carousel slides, the FB post, the evidence tags and the on-screen claims in the visual notes.

## Verdict: **FAIL** (script stage), with 2 ❌

**111 claim rows: 96 ✅, 13 ⚠️, 2 ❌.**

- **Both ❌ are in Chapter 5, at the reveal.**
  - Scene 64 says the trade ran "with official permission". Lintner 2000, the reveal's own main source, says
    "unofficial permission" and that the law "officially prohibited drug trafficking".
  - Scene 65 says both men "had begun as" militia commanders. Khun Sa had his own armed band, and KMT training, before
    1963.
- **The fixes are small.** Both are one-line changes, and the reveal (scene 63) still holds as written.
- **After the fixes:** apply the 15 exact replacements in "Script-stage fix list" below. If they go in word for word,
  the script is a **PASS**. Re-check only the changed lines.
- **Unchanged:** `lines.py` matches `SCRIPT-DRAFT.md` exactly (122 entries, no mismatch). I edited neither file.

### How the claims were checked
- **Re-read:** Research's local text of Lintner 2000, a working paper, not a book or thesis. I re-read it for every
  Lintner line: scenes 33, 50, 53, 60, 63–65, 67, 70–71, 88 and 94, and Short 1 line 5.
- **Read locally:** the cached Burma Library page with *Frontier*'s summary of Crisis Group, and cached Wikipedia text
  (used only to find citations).
- **Web search (summaries only):** the 2026 UNODC survey coverage, Crisis Group, Treasury and OFAC, RFA, the Thai
  ban, Shan State's size, the 1959 abdications and the Burmese name spellings.
- **Not reachable:** WebFetch could not reach thestar.com.my or ucanews.com. Following the network rule, I stopped
  trying other hosts after that. No book or thesis PDF was opened. No personal data was sent.

## 1. The 15 lines the Storytelling agent flagged

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| SC05 | 5 | "in the mountains around it, poppy fields are spreading again" | ⚠️ | "Spreading again" ✅: the area fell in 2024 (45,200 ha), then rose in 2025 (53,100) and 2026 (58,100, +9%). Coverage of the 2026 survey reports eastern Shan State, which includes the tripoint, up 20% and northern Shan up 48% (search). But "around it" puts the poppy around a casino on the Lao bank. | Fix 3: "in the hills nearby". |
| SC13 | 13 | Shan State is "Myanmar's largest state" | ✅ | snl.no (*Store norske leksikon*): 155,801 km², "the largest state in Myanmar"; other reference works rank it 1st of 14 states and regions, about a quarter of the country (search) | — |
| SC41 | 41 | "Some of America's allies in the region traded opium. That much is documented." | ✅ | The allies' own words: Gen. Duan Xiwen (*Weekend Telegraph*, 10 Mar 1967; Lintner fn 27, re-read). Gen. Ouane Rattikone of the US-backed Royal Lao Army seized the 1967 convoy's opium (McCoy pp.322–329; Gibson ch.21; W-KS citing Lintner 2007). | — |
| SC49 | 49 | Nixon announced his China visit "that same month" (July 1971) | ✅ | Nixon's broadcast of 15 July 1971 (US Office of the Historian, "Rapprochement with China"); the name dates to July 1971 (G04). The link stays implicit; scene 48 attributes the motive to Lintner. | — |
| SC53 | 53 | First battles in 1959, "the same year the Shan princes gave up their powers" | ✅ | *The Irrawaddy*: the saophas gave up their hereditary rights at a ceremony in Taunggyi on **29 April 1959**, with Ne Win present. Hsipaw and Yawnghwe abdication records give 1959 (search). Lintner 2000 p.8 (re-read): "renounced all their powers at a grand ceremony in Taunggyi". | — (if a day is shown: 29 April 1959) |
| SC65 | 65 | "Both men had begun as commanders of these government militias. The opium alone, it seems, was not the problem." (OPINION) | ❌ (1st sentence) | Lintner 2000 p.10 (re-read): Lo was "chief of Kokang KKY" and Khun Sa "headed the KKY unit in Loi Maw" ✅. But Khun Sa "formed his first independent band of young men when he was sixteen" and had KMT training in the early 1950s; in 1963 he "re-formed his army" into a KKY unit (W-KS, citing Lintner 2007, and NYT obituary). So he did not *begin* as a militia commander. The OPINION sentence is well grounded: Lintner says Lo traded opium "with the government's unofficial permission" and was sentenced for "insurrection against the state". It is ambiguous, though ("not the problem" for whom?). | Fix 2: "Both men had commanded these government militias. For the government, it seems, the opium itself was not the problem." |
| SC67 | 67 | According to Lintner, refinery owners from Bangkok, Hong Kong and Taiwan paid Khun Sa's army for protection | ⚠️ | **Not in Lintner 2000** (re-read). The only text is an uncited sentence in W-KS. The following sentence there cites Lintner 1999 pp.313–314, which could not be read. A search found no independent source; search tools flag it as a mirror-only claim. So "According to Lintner" cannot be confirmed. | Fix 6: replace it with what Lintner 2000 pp.10–11 does say, or cut (it is already the first optional cut). |
| SC71 | 71 | "In such remote, underdeveloped hills, he wrote, that inevitably meant opium production." | ✅ | Lintner 2000 p.17 (re-read), verbatim: "which, in Burma's remote and underdeveloped hill areas inevitably meant opium production". Attributed, so it is a fair paraphrase. | — (see SC70 in section 2 for the line before it) |
| SC76 | 76 | ICG 2019: the meth business "dwarfs the area's formal economy" (in quotation marks) | ⚠️ | The substance ✅: Crisis Group's own report page says meth has grown to outweigh Shan State's legal economy (search). But the exact words "dwarfs the area's formal economy" are ***Frontier*'s** summary sentence (Burma Library node 105376, read locally), and its subject is "illicit drug production", not ICG's text. The report itself could not be opened. | Fix 8: paraphrase, with no quotation marks; change the card title. |
| SC88 | 88 | Most profit went to armed groups, traders and financiers; farmers "earned little" | ✅ (ATTRIBUTED) | Lintner 2000 p.10 (re-read): farmers "earned a pittance", paid "taxes" to rebels and bribes, while merchants lived as "respectable, local businessmen". Coverage of the UNODC 2026 survey says farmers receive "only part of the value generated" as the crop moves through processing and trade (search). | — |
| SC89 | 89 | 2026 UN survey linked poppy to "food shortages, medical costs, debt and conflict" | ⚠️ | Two press summaries of the survey (Dec 2026) say:<br>- "food insecurity, medical costs and household debt" were the main drivers for conflict-displaced families;<br>- buying food was the top reason given, followed by land ownership and debt.<br>Conflict and displacement are the stated backdrop. "Food shortages" is not the survey's term; the issue is money for food. The report itself was not read. | Fix 10. |
| SC94 | 94 | Lintner: jade funded war in the north; in Shan State "the one thing that could bring in cash was opium" | ✅ (ATTRIBUTED) | Lintner 2000 p.9 (re-read): Kachin rebels "gained control over the jade mining district"; "in Shan State there was no similar source of income ... One commodity, however ... could bring in cash: opium." A fair paraphrase. | — |
| SH1-5 | Short 1, line 5 | Lintner 2000: opium "exchanged 'for bars of pure gold, hence the area's nickname'" | ✅ | Verbatim in Lintner 2000 p.11 (re-read): "There, the opium was exchanged for bars of pure gold, hence the area's nickname 'the Golden Triangle'." | — |
| SH3-3 | Short 3, line 3 | "Thailand banned opium smoking in 1958" | ✅ | Revolutionary Party Proclamation No. 37, **9 Dec 1958**, abolished opium smoking and sale. Smokers became offenders from 1 July 1959, after a six-month treatment period (UNODC *Bulletin on Narcotics*, 1962; ONCB history via GlobalSecurity; Thai MFA 2021; search). | — (scene 73's on-screen chip "1958–59" is also right) |
| SH3-7 | Short 3, line 7 | 2011: 13 Chinese sailors killed on this river; four countries have patrolled it together since | ✅ | Research-stage L07 and L09 (Reuters; *Bangkok Post*; Irish Times; China Daily/ECNS, 172nd patrol, Dec 2026). "Sailors" = the crews of two cargo boats. No perpetrator is named, and the visual plan has no images of the victims. | — |

## 2. Every other line

### Documentary

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| SC02–04 | 2–4 | Three countries visible from a hill; a museum about a drug; casino towers across the water | ✅ | G01, G09, G10 (W-BSR; Laungaramsri 2017; Lintner APMS 2003) | — |
| SC06 | 6 | "It has been called a drug empire" | ✅ | Common press usage; a framing line, answered in scene 90 | — |
| SC11–12 | 11–12 | Tripoint on the Mekong; BLUEPRINT first mention of Myanmar | ✅ | G01; BLUEPRINT §1, word for word | — |
| SC14–15 | 14–15 | For decades one of the world's biggest sources of opium and heroin; today, researchers say, also meth | ✅ | P02 (UNODC: >50% in 1990); M10–M12 (UNODC via CNN; ICG 2019) | — |
| SC16–17 | 16–17 | The popular gold answer (DISPUTED); opium once a government business | ✅ | G06; H01 | — |
| SC18 | 18 | The East India Company "grew opium in India and shipped it to China" | ⚠️ | The Company ran the Bengal opium monopoly and sold the drug at auction in Calcutta. Private "country traders" shipped it to China, because the Company kept its own ships out of the banned trade (standard; Britannica, "Opium Wars"; Lintner p.3). | Fix 4. |
| SC19–24 | 19–24 | 1842 Hong Kong; monopolies and franchises; Siam in the early 1850s; a quarter of French Indochina's budget; Shan protectorates; ~30 tons (ESTIMATE) | ✅ | H04; H01; H02 as fixed (Tarling 1962); H07 as fixed (*Bulletin SEI* figures); H08; H09 (Lintner p.4 re-read: "perhaps 30 tons or so") | — |
| SC26 | 26 | The KMT lost the civil war in 1949 to "Mao's Communists" | ⚠️ (Burmese only) | The English is ✅. The Burmese drops "Mao's" (ကွန်မြူနစ်တွေ only), which loses a fact. | Fix 5. |
| SC27–28 | 27–28 | Crossing around the start of 1950; "independent for only two years"; driven from the border; base around an old wartime airstrip | ✅ | K01–K02. Lintner p.7 (re-read): the Mong Hsat airstrip was "built during World War Two". Independence on 4 Jan 1948, Tachileik fighting in mid-1950: about 2½ years, so "only two years" is fair. | — |
| SC30–32 | 30–32 | Truman approved; CIA flights via Thailand from early 1951; the Korea motive; opium tax, "several-fold" (ATTRIBUTED/ESTIMATE) | ✅ | K05–K07 (Scott, *APJ*; Kaufman, *China Quarterly* 166) | — |
| SC33 | 33 | Duan Xiwen quote, 1967, a British newspaper | ✅ | Lintner p.7 and fn 27 (re-read): *Weekend Telegraph* (London), 10 Mar 1967. Wording verbatim. | — |
| SC34–36 | 34–36 | Res. 707: 23 Apr 1953, 59–0–1, "disarmed and interned, or leave"; ROC abstained; flown out 1953–54; thousands stayed | ✅ | K11–K13; UN Digital Library 669592; FRUS doc. 68 | — |
| SC37–38 | 37–38 | First big expansion with a foreign army (attributed to McCoy and Lintner); the US supplied it in secret | ✅ | Fix 18 wording; K05 | — |
| SC40 | 40 | The CIA backed an army in Laos; Air America, secretly CIA-owned | ✅ | K27 (W-AIRAM; Leary 1999) | — |
| SC43–46 | 43–46 | McCoy quote; Leary quoting Westermeyer; IG 1972 "nothing to substantiate"; no reliable evidence that the CIA ran the trade | ✅ | K27–K28 (W-AIRAM verbatim; Hersh, NYT 1972; CIA Reading Room). Leary's sentence continues "in or out of Laos"; the cut does not change its meaning. | — |
| SC47–48 | 47–48 | Name in July 1971, credited to Green; Green's point, per Lintner, "as Washington had once claimed" | ✅ | G03–G05 (Chouvy 2010; Lintner GIJN 2022) | — |
| SC50–51 | 50–51 | Lintner 2000 vs 2022; "it seems" Cold War name (OPINION) | ✅ | G06 (re-read p.11) | — |
| SC54–55 | 54–55 | 1962 coup; nationalisation and black market; China armed the CPB from 1968 | ✅ | K18–K20, K24 | — |
| SC56–58 | 56–58 | Two famous names; 1967 caravan into Laos attacked by Nationalist remnants; a Lao general bombed both sides and took the opium | ✅ | K25; W-KS citing Lintner 2007; McCoy pp.322–329. "Took the opium himself" = his troops seized it, which is acceptable. | — |
| SC59–60 | 59–60 | Khun Sa arrested 1969 for treason, not drugs; Lo arrested in Thailand 1973, sentenced to death for insurrection | ✅ | D01, D04. Lintner p.12 (re-read): "not for opium trafficking ... but for 'insurrection against the state'". The arrest of 29 Oct 1969 was "two years" after 1967. | — |
| SC61 | 61 | "two famous opium traders" (both dead) | ✅ | D01, D04 | — |
| SC63 | 63 | **Reveal:** in 1963 the government created militias and let them move opium on government roads and through towns, if they fought rebels | ✅ | Lintner p.10 (re-read): Ne Win "authorised the setting up" of the KKY; "given the right to use all government-controlled roads and towns in Shan State for opium smuggling in exchange for fighting the rebels". Also McCoy and the Mannheim PGMD. | Optional: "set up" for "created", closer to "authorised the setting up". |
| SC64 | 64 | "For ten years, until 1973, part of the opium trade ran **with official permission**" | ❌ | Lintner 2000, the reveal's own source (re-read): Lo trafficked "with the government's **unofficial** permission" (p.12), and the law "**officially prohibited** drug trafficking" (p.11). The 1973 disbanding ✅. | Fix 1. |
| SC66 | 66 | Both later freed; 1989 grand-jury indictment; surrendered 1996; never sent to the US | ✅ | D01–D02 as fixed (AP, Mar 1990; Khun Sa freed 1974, Lo amnestied 1980; surrender 5 Jan 1996) | Accessibility, optional: gloss "grand jury" ("a US grand jury, the panel that decides on charges"). |
| SC69 | 69 | 1989 CPB collapse by mutiny, a year after the 1988 uprising was crushed | ✅ | P03 | — |
| SC70 | 70 | Ceasefire groups "were allowed to do 'any kind of business'" | ⚠️ | Lintner p.17 (re-read): "granted **unofficial** permission to engage in any kind of business". "Allowed", with no qualifier, drops the word that matters, especially next to scene 64. | Fix 7. |
| SC72–75 | 72–75 | 1990 SE Asia >50% (UN); Thailand's several causes; the trade moved next door; ~5% by 2007 | ✅ | P02 as fixed; F7 / fix 17; C8; TNI 2008 quoting UNODC | — |
| SC77–80 | 77–80 | BLUEPRINT coup line; 2022 +33% and nearly doubled, with the Douglas quote; ranked largest 2023–25; 2026 split, 1,466 t vs ~980 t | ✅ | M02, M04, M07–M09 as fixed (UN News; *Nation Thailand*; search: "about 980 tonnes, down 3%") | — |
| SC81 | 81 | 349 t seized in 2025, a record, up almost 50% | ✅ | M13 (UNODC, 12 Jun 2026; +48%) | — |
| SC82 | 82 | Laos leased the zone in 2007, for 99 years, to a Hong Kong-registered company | ✅ | G10; OFAC SDN list: "Kings Romans International (HK) Co., Limited", Hong Kong reg. 51510606 (search) | — |
| SC83 | 83 | Treasury sanctioned "that company" in 2018 for drug, human and wildlife trafficking; "The company **denies** the allegations" | ⚠️ (minor) | The designation and wording ✅ (Treasury sm0272; *Federal Register*, 5 Feb 2018; OFAC lists the HK company). The rejection is dated **2018** (RFA, 5 Feb 2018: "Lao Casino Operator Rejects U.S. ... Designation"). No current statement was found, so the present tense is not supported. | Fix 9 ("has rejected"). |
| SC85–87 | 85–87 | Not one cartel; the seven builders; taxed, armed, allowed | ✅ | C4; H01, K05, K23 | — |
| SC90–92, 95 | 90–92, 95 | "Empire" = a regional economy over 70+ years; why it matters; "empire without an emperor"; "same pattern" | ✅ (OPINION, labelled) | C4 | — |

### Shorts

| # | Line | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| SH1-2–4 | Short 1, lines 2–4 | Where it is; for decades a top opium source; the popular gold answer (DISPUTED) | ✅ | G01, P02, G06 | — |
| SH1-6–9 | Short 1, lines 6–9 | July 1971, credited to Green; Green's point per Lintner; the 2022 correction; "In our view" (OPINION) | ✅ | G03–G06 | — |
| SH2-2–4 | Short 2, lines 2–4 | Start of 1950 crossing, "eastern Myanmar"; CIA via Thailand, Korea motive; historians say taxed, several-fold | ✅ | K01, K05–K07. "Myanmar" for 1950 is fine for clarity; Shan State is in the east. | — |
| SH2-5–8 | Short 2, lines 5–8 | Duan quote; "voted 59 to 0" (true; the abstention is omitted but not denied); flown out 1953–54; McCoy links the expansion to the army | ✅ | K09, K11, K13, fix 18 | — |
| SH3-2 | Short 3, line 2 | Tripoint on the Mekong; hills long known for opium | ✅ | G01, P02 | — |
| SH3-4 | Short 3, line 4 | Laos in French Indochina; opium about a quarter of the budget | ✅ | H07 as fixed | — |
| SH3-5 | Short 3, line 5 | Casino zone leased to an HK company the Treasury sanctioned in 2018; "The company denies **the allegations**" | ⚠️ | Facts ✅ as SC82–83. But the line never says what the allegations are, so the viewer hears a denial of something unstated. That is unfair to both sides. | Fix 11. |
| SH3-6 | Short 3, line 6 | "where conflict has gone on since a 2021 coup"; largest poppy area in 20+ years in 2026 | ⚠️ | The poppy figure ✅ (M07). But Myanmar's armed conflicts date from 1948–49 (scenes 52–55 say so). "Gone on since" implies they began in 2021; what happened is that fighting spread after the coup. A bare "coup" also skips the BLUEPRINT first mention. | Fix 12. |
| SH3-8 | Short 3, line 8 | "One river, four governments" | ✅ | L07, L09 | — |

### Carousel and FB post

| # | Item | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| CA1–2 | Slides 1–2 | Not one cartel; where it is; "definitions vary" | ✅ | C4; G01–G02 | — |
| CA3 | Slide 3 | "...1953: the UN votes 59–0–1 that they **must leave**" | ⚠️ | Res. 707 says the forces must be "disarmed and either agree to internment or leave" (K11). | Fix 13. |
| CA4 | Slide 4 | "**1842 Opium War**" | ⚠️ | The First Opium War was 1839–42. 1842 is the treaty and Hong Kong. | Fix 14. |
| CA5–6 | Slides 5–6 | System and profits (attributed); 2026 split numbers; 349 t seized | ✅ | as SC85–88, SC80–81 | — |
| CA7–8 | Slides 7–8 | Source list; question | ✅ | — | — |
| FB1 | FB post, sentence 1 | "For **most of the 20th century**, the hills ... were one of the world's biggest sources of opium" | ⚠️ | Before the Second World War the Shan hills grew "perhaps 30 tons" a year (H09, said in scene 24). The region's world-scale role runs from the 1950s to the 2000s (P01–P02). The rest of the post ✅. | Fix 15. |

## 3. Cross-checks the brief asked for

- **Evidence tags.** Correct on every factual line.
  - ESTIMATE is on every UNODC or US figure. ATTRIBUTED is on every single-source claim (15, 37, 45, 48, 67, 70–71,
    76, 88–89, 94). DISPUTED is on the gold story and the CIA views. OPINION is on 51, 65 (2nd sentence), 90–92 and 95.
  - Two lines carry ESTABLISHED for a causal summary: 73 and Short 3 line 3 ("all played a part"), and 74. This is
    acceptable, because fix 17 supplied the wording, but ATTRIBUTED ("researchers credit...") would be stricter.
- **No-single-cartel rule: holds.**
  - Scenes 6, 67, 85–87, 90 and 92, carousel slides 1 and 5, and the FB post all frame a system. No line implies one
    organisation runs the trade.
  - The only pull the other way is the kept title, "Drug Empire". That is the owner's decision (default 1), and scenes
    90–92 answer it.
- **No living private person named as a criminal: holds.**
  - The traffickers named are Khun Sa (d. 2007) and Lo Hsing Han (d. 2013). Duan Xiwen (d. 1980) appears on screen only.
  - The casino company and its owner are unnamed in narration. The OFAC designation title is in the description only.
  - The living people named (McCoy, Lintner, Jeremy Douglas on screen) are authors and officials, not accused.
  - No relatives of Lo are named. No ethnic group is paired with production.
- **Hooks pay off truthfully.**
  - Scene 9's "one decision" is paid off at 63, and stays true after fix 1. The name surprise (8, 16) is paid off at
    47–50.
  - The Short 1 hook ("named after gold?") is answered: probably not. Shorts 2 and 3 are answered by their last lines.
  - Neither Short 1 nor Short 2 leaks the reveal.
- **Burmese = English.** Checked by script on all 122 entries.
  - Every number and date matches, allowing for spelled-out words and centuries: "1800s" = ၁၉ ရာစု and "1900s" = ၂၀
    ရာစု, both correct.
  - The ။ count equals the English sentence count on every line.
  - There are no em or en dashes, no brackets or English parentheticals, and no ကျွန်မ or ငါ. First person is
    ကျွန်တော်/ကျွန်တော်တို့ throughout.
  - Latin script is used only for names with no sourced Burmese form.
  - One dropped fact: scene 26 loses "Mao's" (fix 5). No added facts were found.
  - Every Burmese replacement below has been measured: the widest phrase is 1,865 px, within the 2,000 px limit, and the
    sentence counts match.
- **Accessibility.**
  - The global question comes first. "Myanmar" first appears at 1:00, with the BLUEPRINT wording. Every first
    mention is explained (KMT, CIA, CPB, ICG, special economic zone on screen).
  - Not explained: "grand jury" (66, optional gloss), and "Golden Crescent", which appears in scene 72's visual
    label only (explain it or drop it).
  - No line describes the government after April 2026, so the current-government line is not needed.
  - No graphic material is planned.
- **Visual notes.**
  - Scene 27's base map, the "US Army Map Service Kengtung sheet", was not among the files checked in research-stage
    §5. Confirm its licence before `VISUALS.md` is locked.
  - Scene 3's caption names the "Mekong Basin Civilization Museum": confirm the museum on the Commons file page.
  - Everything else uses §5-approved files.
- **Draft prose (not narrated).** "In ten lines" item 4 and "The reveal" section say "ten years with official
  permission" and "licensed by one". Align them with fix 1.

## 4. Burmese name spellings

| Name | Spelling in the draft | Source found | Recommendation |
|---|---|---|---|
| Khun Sa | ခွန်ဆာ | English Wikipedia gives ခွန်ဆာ (langx template, Burmese) with IPA /kʰʊ̀ɰ̃ sʰà/ (native-name field and lead sentence). | **There is a source**, though it is a reference work. Keep it, and ask the owner, as a Burmese reader, to confirm. |
| Lo Hsing Han | လော်စစ်ဟန် | English Wikipedia gives "Law Sit Han (လော်စစ်ဟန်)" with IPA /lɔ̀ sɪʔ hàɰ̃/. The Burmese form is the source of the romanisation "Law Sit Han". | **There is a source**, though it is a reference work. Keep it, and ask the owner to confirm. |

I could not reach any Burmese-language press page to give a second source, so these rest on one reference work. Latin
letters are not required. If the owner is unsure, "Khun Sa" and "Lo Hsing Han" in Latin script are the safe fallback,
matching the other names in the film.

## Script-stage fix list (exact replacements; Burmese phrase breaks as in `lines.py`)

**Required (❌):**

1. **Scene 64**
   - EN: For ten years, until the militias were disbanded in 1973, part of the opium trade ran with the government's
     unofficial permission, even though the law banned it.
   - say: "For ten years, until the militias were disbanded in nineteen seventy-three, part of the opium trade ran with
     the government's unofficial permission, even though the law banned it."
   - MY: ၁၉၇၃ မှာ | ဒီ ပြည်သူ့စစ်တွေကို | ဖျက်သိမ်းလိုက်တဲ့အထိ | ဆယ်နှစ်ကြာအောင် | ဥပဒေက တားမြစ်ထားပေမဲ့ | ဘိန်း ကုန်သွယ်မှုရဲ့ | တစ်စိတ်တစ်ပိုင်းဟာ | အစိုးရရဲ့ | တရားဝင် မဟုတ်တဲ့ ခွင့်ပြုချက်နဲ့ | လည်ပတ်ခဲ့ပါတယ်။
   - Source line: Lintner 2000, pp.10–12.
2. **Scene 65**
   - EN: Both men had commanded these government militias. For the government, it seems, the opium itself was not the
     problem.
   - MY: လူ နှစ်ဦးစလုံးဟာ | ဒီ အစိုးရ ပြည်သူ့စစ်တွေရဲ့ | တပ်မှူးတွေ ဖြစ်ခဲ့ကြပါတယ်။ | အစိုးရအတွက်တော့ | ဘိန်း ကိုယ်တိုင်က | ပြဿနာ မဟုတ်ခဲ့ပုံ ရပါတယ်။
   - Badge: "commanded a government militia". Tags unchanged (ESTABLISHED, then OPINION).

**Hedges (⚠️):**

3. **Scene 5**
   - EN: And in the hills nearby, poppy fields are spreading again.
   - MY: အနီးအနား တောင်တန်းတွေမှာတော့ | ဘိန်းခင်းတွေ | ပြန်ပြီး | ကျယ်ပြန့်လာနေပါတယ်။
4. **Scene 18**
   - EN: In the 1800s, the British East India Company grew opium in India, and traders shipped it to China.
   - say: "In the eighteen hundreds, the British East India Company grew opium in India, and traders shipped it to China."
   - MY: ၁၉ ရာစုမှာ | ဗြိတိသျှ အရှေ့အိန္ဒိယ ကုမ္ပဏီက | အိန္ဒိယမှာ ဘိန်း စိုက်ခဲ့ပြီး | ကုန်သည်တွေက | တရုတ်ကို တင်ပို့ခဲ့ကြပါတယ်။
5. **Scene 26** (the Burmese only; the English is unchanged)
   - MY: ၁၉၄၉ မှာ | တရုတ်ရဲ့ အမျိုးသားရေးဝါဒီ ပါတီ | Kuomintang ဟာ | Mao ရဲ့ ကွန်မြူနစ်တွေကို | ပြည်တွင်းစစ်မှာ ရှုံးနိမ့်ခဲ့ပါတယ်။
6. **Scene 67** (or cut it, as optional cut 1)
   - EN: And even Khun Sa was not the whole system. According to Lintner, his convoys also carried opium for merchants
     who lived openly in government-held market towns.
   - say: "And even Koon Sah was not the whole system. According to Lint-ner, his convoys also carried opium for
     merchants who lived openly in government-held market towns."
   - MY: ခွန်ဆာ ကိုယ်တိုင်တောင် | စနစ် တစ်ခုလုံး မဟုတ်ပါဘူး။ | Lintner ရဲ့ အဆိုအရ | သူ့ ကုန်တင်တန်းတွေဟာ | အစိုးရ ထိန်းချုပ်တဲ့ ဈေးမြို့တွေမှာ | ပွင့်ပွင့်လင်းလင်း နေထိုင်ကြတဲ့ | ကုန်သည်တွေရဲ့ ဘိန်းကိုပါ | သယ်ဆောင်ပေးခဲ့ပါတယ်။
   - Visual: the chain becomes "merchants (government-held towns) → militia convoys → Thai border". Source line:
     Lintner 2000, pp.10–11. Tag ATTRIBUTED.
7. **Scene 70**
   - EN: The military government quickly agreed ceasefires with the new armed groups. According to Lintner, they were
     given unofficial permission to do 'any kind of business'.
   - say: "The military government quickly agreed ceasefires with the new armed groups. According to Lint-ner, they
     were given unofficial permission to do any kind of business."
   - MY: စစ်အစိုးရက | လက်နက်ကိုင် အဖွဲ့သစ်တွေနဲ့ | အမြန် | အပစ်အခတ်ရပ်စဲရေး | ချုပ်ဆိုခဲ့ပါတယ်။ | Lintner ရဲ့ အဆိုအရ | သူတို့ဟာ | “ဘယ်လို စီးပွားရေးမျိုးမဆို” | လုပ်ခွင့်ကို | တရားဝင် မဟုတ်ဘဲ | ရခဲ့ကြပါတယ်။
8. **Scene 76**
   - EN: Meanwhile, methamphetamine was rising. In 2019, the International Crisis Group, a conflict research
     organisation, reported that the methamphetamine business in Shan State had grown far bigger than the area's
     formal economy.
   - say: "Meanwhile, methamphetamine was rising. In twenty nineteen, the International Crisis Group, a conflict
     research organisation, reported that the methamphetamine business in Shan State had grown far bigger than the
     area's formal economy."
   - MY: တစ်ချိန်တည်းမှာ | စိတ်ကြွဆေး | တိုးလာနေပါတယ်။ | ၂၀၁၉ မှာ | International Crisis Group | ဆိုတဲ့ ပဋိပက္ခ သုတေသန အဖွဲ့က | ရှမ်းပြည်နယ်က | စိတ်ကြွဆေး လုပ်ငန်းဟာ | ဒေသရဲ့ တရားဝင် စီးပွားရေးထက် | အများကြီး ပိုကြီးလာပြီလို့ | အစီရင်ခံခဲ့ပါတယ်။
   - Card title: "Bigger than the *economy*", with no quotation marks. Restore the quote only if the report text is read.
9. **Scene 83**
   - EN: In 2018, the US Treasury sanctioned that company, accusing its network of drug, human and wildlife trafficking.
     The company has rejected the allegations.
   - say: "In twenty eighteen, the U.S. Treasury sanctioned that company, accusing its network of drug, human and
     wildlife trafficking. The company has rejected the allegations."
   - MY: ၂၀၁၈ မှာ | အမေရိကန် | ဘဏ္ဍာရေး ဌာနက | အဲဒီ ကုမ္ပဏီကို | ပိတ်ဆို့ အရေးယူခဲ့ပြီး | သူ့ ကွန်ရက်ကို | မူးယစ်ဆေး၊ လူကုန်ကူးမှုနဲ့ | တောရိုင်းတိရစ္ဆာန် ကုန်ကူးမှုတွေနဲ့ | စွပ်စွဲခဲ့ပါတယ်။ | ကုမ္ပဏီကတော့ | စွပ်စွဲချက်တွေကို | ငြင်းပယ်ခဲ့ပါတယ်။
   - Card: "The company rejected the allegations (RFA, 5 Feb 2018)".
10. **Scene 89**
    - EN: In 2021, a UN drugs official called it 'a poverty economy'. In its 2026 survey, the UN said many families grew
      poppy to pay for food, medical costs and debts, as conflict drove people from their homes.
    - say: "In twenty twenty-one, a U.N. drugs official called it a poverty economy. In its twenty twenty-six survey,
      the U.N. said many families grew poppy to pay for food, medical costs and debts, as conflict drove people from
      their homes."
    - MY: ၂၀၂၁ မှာ | ကုလသမဂ္ဂ မူးယစ်ဆေး | အရာရှိ တစ်ဦးက | ဒါကို “ဆင်းရဲမှု စီးပွားရေး” | လို့ ခေါ်ခဲ့ပါတယ်။ | ၂၀၂၆ စစ်တမ်းမှာ | ပဋိပက္ခကြောင့် | အိုးအိမ်စွန့်ခွာရတဲ့ ကြားမှာ | မိသားစု အများအပြားဟာ | စားစရာ၊ ဆေးကုသစရိတ်နဲ့ | ကြွေးမြီတွေအတွက် | ဘိန်း စိုက်ခဲ့ကြတယ်လို့ | ကုလသမဂ္ဂက ဆိုပါတယ်။
    - Icons: food · medicine · debt · displacement.
11. **Short 3, line 5** (3 sentences; adds about 3 s, so the Short stays under 70 s at voice speed 1.13)
    - EN: Today, a casino zone on its riverbank is leased to a Hong Kong-registered company. In 2018, the US Treasury
      sanctioned it over alleged drug, human and wildlife trafficking. The company has rejected the allegations.
    - say: "Today, a casino zone on its riverbank is leased to a Hong Kong-registered company. In twenty eighteen, the
      U.S. Treasury sanctioned it over alleged drug, human and wildlife trafficking. The company has rejected the
      allegations."
    - MY: ဒီနေ့ သူ့ မြစ်ကမ်းပေါ်က | ကာစီနို ဇုန် တစ်ခုကို | ဟောင်ကောင်မှာ | မှတ်ပုံတင်ထားတဲ့ | ကုမ္ပဏီ တစ်ခုကို | ငှားရမ်းထားပါတယ်။ | အဲဒီ ကုမ္ပဏီကို | အမေရိကန် ဘဏ္ဍာရေး ဌာနက | ၂၀၁၈ မှာ | မူးယစ်ဆေး၊ လူကုန်ကူးမှုနဲ့ | တောရိုင်းတိရစ္ဆာန် ကုန်ကူးမှု | စွပ်စွဲချက်တွေနဲ့ | ပိတ်ဆို့ အရေးယူခဲ့ပါတယ်။ | ကုမ္ပဏီကတော့ | စွပ်စွဲချက်တွေကို | ငြင်းပယ်ခဲ့ပါတယ်။
12. **Short 3, line 6**
    - EN: In Myanmar, where fighting has spread since the military seized power in 2021, the UN found the largest area
      of poppy in more than twenty years in 2026.
    - say: "In Myanmar, where fighting has spread since the military seized power in twenty twenty-one, the U.N. found
      the largest area of poppy in more than twenty years in twenty twenty-six."
    - MY: ၂၀၂၁ မှာ | စစ်တပ်က အာဏာသိမ်းပြီးနောက် | တိုက်ပွဲတွေ ပြန့်ပွားလာတဲ့ | မြန်မာမှာတော့ | ၂၀၂၆ မှာ | နှစ် နှစ်ဆယ်ကျော်အတွင်း | အကျယ်ဆုံး ဘိန်းစိုက်မြေကို | ကုလသမဂ္ဂက | တွေ့ရှိခဲ့ပါတယ်။
13. **Carousel slide 3:** replace "1953: the UN votes 59–0–1 that they must leave." with "1953: the UN votes 59–0–1
    that they must be disarmed and interned, or leave."
14. **Carousel slide 4:** replace "1842 Opium War" with "1839–42 First Opium War".
15. **FB post, sentence 1:** replace "For most of the 20th century, the hills..." with "From the 1950s to the 2000s, the
    hills where Myanmar, Laos and Thailand meet were one of the world's biggest sources of opium."

**Optional:**
- Scene 63: "set up" for "created".
- Scene 66: gloss "grand jury".
- Scene 72: drop "Golden Crescent" from the visual label, or explain it.
- Scenes 73 and 74, and Short 3 line 3: ATTRIBUTED in place of ESTABLISHED.
- Align the draft prose ("official permission", "licensed").

## Script-stage counts

| Part | ✅ | ⚠️ | ❌ | Rows |
|---|---|---|---|---|
| Documentary (81 rows) | 71 | 8 | 2 | 81 |
| Shorts (21 rows) | 19 | 2 | 0 | 21 |
| Carousel (8) and FB post (1) | 6 | 3 | 0 | 9 |
| **Total** | **96** | **13** | **2** | **111** |

**FAIL** for production: 2 ❌ remain (scenes 64 and 65), and four ⚠️ lines are narrated without a hedge (5, 18, 67,
76). Apply fixes 1–15 as written above. Then a check of the changed lines only is needed, and the script is a
**PASS**.

### Sources used at this stage (beyond the research-stage list)
- [Crisis Group, *Fire and Ice*, report page](https://crisisgroup.org/node/8906) · [*Frontier* summary, Burma Library node 105376](https://www.burmalibrary.org/en/node/105376)
- [*The Irrawaddy*, the 1959 Taunggyi abdication ceremony](https://www.irrawaddy.com/?p=25522) · [snl.no, Shan](https://snl.no/Shan)
- [UNODC *Bulletin on Narcotics*, 1962, "Present opium policy"](https://unodc.org/unodc/en/data-and-analysis/bulletin/bulletin_1962-01-01_2_page002.html) · [ONCB history (GlobalSecurity)](https://www.globalsecurity.org/intell/world/thailand/oncb.htm)
- [US Treasury sm0272](https://home.treasury.gov/news/press-releases/sm0272) · [OFAC list, 30 Jan 2018](https://ofac.treasury.gov/media/7496/download) · [RFA, 5 Feb 2018](https://rfa.org/english/news/laos/lao-zhaowei-02052018145742.html)
- Coverage of the UNODC Myanmar Opium Survey 2026: [*Nation Thailand*](https://www.nationthailand.com/news/asean/40074549), [*The Irrawaddy*](https://www.irrawaddy.com/news/burma/myanmar-opium-poppy-farms-expand-to-two-decade-record-un.html), [*The Star*](https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/12/civil-war-struggles-drive-record-opium-boom) (search summaries; the report itself was not read)
- Wikipedia "Khun Sa" and "Lo Hsing Han", used for the Burmese spellings and to find citations only

---

# Script stage: re-check

Fact-checking agent · 27 Dec 2026 · input: commit 5a7cc88 (`SCRIPT-DRAFT.md`, `lines.py`). Only the changed lines
were checked.

## Verdict: **PASS** for the script, with one condition before render (`story.py`)

| Item | Result |
|---|---|
| Narration, scenes 5, 18, 64, 65, 67, 70, 76, 83, 89 and Short 3 lines 5–6 (English, say, Burmese) | ✅ Word for word as fixes 1–12. Scene 26's Burmese has "Mao ရဲ့" (fix 5) ✅. Scene 67 also uses Latin "Khun Sa" in the Burmese line, per the owner ✅. |
| `lines.py` vs `SCRIPT-DRAFT.md` | ✅ All 122 entries match. On every line, numbers, dates and the ။ count match the English. There are no dashes or brackets, and the first person is ကျွန်တော်. |
| Latin names in the Burmese, scenes 57, 59, 60 and 66 | ✅ The grammar reads naturally ("တစ်ဦးက Khun Sa ပါ။", "Khun Sa ကို ဖမ်းဆီးခဲ့ပါတယ်", "Lo Hsing Han ကို", "Khun Sa ကို ... တရားစွဲခဲ့ပေမဲ့"). The particles attach as they do for the other Latin-script names, and the meaning is unchanged. |
| Carousel slides 3–4 and FB post sentence 1 | ✅ As fixes 13–15. |
| Scene 72 visual (no "Golden Crescent") | ✅ |
| On-screen titles and cards in the draft for scenes 65, 67, 76, 83 and 89 | ✅ "commanded a government militia"; the merchants → convoys → border chain, sourced to Lintner pp.10–11; "Bigger than the *economy*", with no quotation marks; "The company rejected the allegations (RFA, 5 Feb 2018)"; food · medicine · debt · displacement. |
| The reveal notes in the draft | ✅ "unofficial permission, even though the law banned it", and "had commanded". |
| Optional items not applied: scene 63 "set up", the scene 66 "grand jury" gloss, and ATTRIBUTED for 73–74 and Short 3 line 3 | ✅ None is needed for accuracy. "Created" fairly summarises Ne Win "authorised the setting up" of the KKY programme. The other two are style and labelling preferences. |

**Condition before render:** `story.py` (generated from the draft) still carries the old on-screen text.
- Scene 65: the badge "began as a government militia commander".
- Scene 67: the refiners chain (Bangkok · Hong Kong · Taiwan → protection payments).
- Scene 72: Golden Crescent.
- Scene 76: the card title '"Dwarfs" the *economy*'.
- Scene 83: "The company denies…".

Scenes 65, 67 and 76 would put unsupported claims on screen. `story.py` must be regenerated, or brought into line with
the draft's on-screen column, before any build. Production's frame check should confirm this.

**Housekeeping, not narrated:** the draft's old handoff table (around lines 630–637) still describes the pre-fix
lines 67, 76 and 89. This is harmless, but it could be marked as superseded.
