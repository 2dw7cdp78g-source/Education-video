# Fact-check: THE POISONED RIVER (episode 19). First pass, research stage

Fact-checking agent (`rbs-fact-check`) · 31 Dec 2026 · input: `BRIEF.md` (with the owner's 31 Dec photo decisions) and
`RESEARCH.md` (Research agent, 31 Dec 2026). There is no script, Short, carousel or upload text yet. This pass checks:
- the brief's three claims and its hook and subtitle;
- the 25 hand-off claims ("Claims most likely to be used");
- the story paragraph, the counterweight, the three reveal candidates and the hook fact;
- consistency with episode 18 (row M13, line 71) and with BLUEPRINT's head-of-state line;
- the Burmese terms and the owner photos.

The production PASS/FAIL comes after `SCRIPT-DRAFT.md` exists. It will cover every line, the Burmese subtitles, the Shorts, the
carousel, the thumbnail and the upload text.

## Verdict: **FAIL** (research stage)

**55 distinct claims checked: 23 ✅, 29 ⚠️, 3 ❌.** All three ❌ have one-line fixes (section 5). Once they are applied, and every ⚠️ row
is used only with its hedge, the sheet is fit for scripting.

**The three ❌:**
1. **The planned reveal, "two rivers, two poisons" (T01, Reveal 1).** The Kok figure is out of date.
   - The "60–70% rare earths" estimate for the Kok is from 2025. HaRDstories says it described heavy metals in general, not
     arsenic alone.
   - In November 2026 the same lead researcher, Tanapon Phenrat (now at Thailand Science Research and Innovation, TSRI), gave
     arsenic-specific estimates. They compare river samples from 2008–09 with samples from 2025–26, using thorium as a marker:
     - **Kok:** rare-earth mining **39–50%**, gold or sulphide-ore mining **50–61%**;
     - **Sai:** rare-earth mining **32–33%**, gold or sulphide-ore mining **67–68%**.
   - Sources: The Nation 40073812, and Thai Examiner, 6 Dec 2026, which gives the same ranges.
   - So the latest estimates put **gold/sulphide as the larger share in both rivers**. "Kok = rare earths, Sai = gold" is no
     longer what the researchers say.
   - **The reveal survives in a better form** (section 6): the story everyone told was rare earths, but the latest fingerprints
     point more to gold.
2. **Reveal 3 runs two legal texts together.** "Since 1941, international law has said a state must not let activities in its
   territory, **or 'under its control'**, harm a neighbour."
   - "Jurisdiction or control" is from the **Stockholm Declaration (1972)**, not the 1941 Trail Smelter award.
   - The 1941 award speaks of a state's **territory**, and requires injury "established by clear and convincing evidence".
3. **The story paragraph says "the state does not control its own territory".**
   - Reuters says Myanmar's army-backed administration "does not have **full** control over swathes of territory".
   - SHRF says the Mong Yawn mining area is **jointly** controlled by the UWSA and the military.
   - Fix: "does not fully control".

**The owner's rule (measured / suspected / uncertain).** The research sheet follows it well. Every row carries a label, the
counterweight lists the real uncertainties, and the naming rule is applied (SHRF's named company is kept out). Five places still
blur the line:
- **The subtitle** states the cause as fact: "How Myanmar's Mining Industry **Is Contaminating** Thailand's Water".
- **"Lost access to clean water"** (brief) overstates a tap suspension. Supply was partly restored within days, and trucked water
  was provided.
- **The hook fact's "30 times"** was measured in the **river water at the local waterworks**, not in water coming out of the tap.
- **"Myanmar agreed only to review the evidence"** leaves out that it also backed sampling at **six sites on its side**.
- **"No illness has yet been officially attributed"** is an absence claim. Say what officials did say: they have not established
  how the 31 people were exposed.

The fixes give the wording for each.

**New facts found that the sheet does not have** (use only as marked):
- On 30 Nov, at Tachileik, a Shan State minister acknowledged that **a November sample from the Sai at Bridge 2 exceeded the
  WHO drinking-water guideline**. Myanmar's position was that its 2022–26 readings were within **national** limits. (Nation
  40074099 / The Star; one syndicated report.)
- Myanmar's surface-water limit for arsenic is reportedly **0.05 mg/L, five times Thailand's** (Bangkok Post, reprinted by The
  Irrawaddy). Single source.
- **"Two gold-mining areas are the first priority for inspection"** (Nation 40073812). One summary says officials "pinned the
  arsenic on two gold mines just across the border". This matches T02's "two areas in Myanmar, investigation targets".
- On 18 Dec 2026 a group of independent UN human rights experts reportedly called for an immediate six-month suspension of the
  mines. Only Chiang Rai Times was found, and OHCHR could not be opened. ⚠️: don't use it until the UN release is read.
- **Who supplies the leaching chemicals is contested.**
  - Bangkok Biznews (preliminary figures, as relayed): about **80%** of the chemicals used in the Shan State headwaters are shipped
    from or through Thailand.
  - Mongabay: China's chemical exports to the mines **dwarf** Thailand's.
  - Use neither share.
- **Myanmar sees the 27 Dec meeting differently.** Min Aung Hlaing backed a joint review, told the working group to analyse the
  data, and agreed that the next meeting will be in Nay Pyi Taw. Anutin thanked Myanmar for supporting water sampling at **six
  sites in Myanmar** (The Star, 28 Dec).

### How the claims were checked
- **Reachable:**
  - web search, giving summaries of the original pages;
  - en.wikipedia.org API (`langlinks`), until it rate-limited me. I honoured `Retry-After` (49 s, then 36 s) and then stopped.
- **Refused:**
  - nationthailand.com (WebFetch: host not resolvable);
  - doi.org (proxy, HTTP 403).
  - Following the proxy's instruction, no further hosts were probed. The Research agent's refused list (Mongabay, Reuters, Al
    Jazeera, Khaosod, PCD, WHO, Springer, the UN treaty and arbitration sites and others) is assumed to be unchanged.
- **As in episodes 17 and 18:**
  - a search summary of the original page counts as reaching that source, but not as reading its exact words;
  - **quotes are ✅ only when two separate summaries return the same words.**
  - The table marks these as "(search)".
- **Independence:**
  - Many outlets reprint each other: The Nation ⇄ The Star / ANN / Asia News Network, and Reuters ⇄ NST / bdnews24 / Kitco.
  - I count a reprint as **the same source**, not a second one.
  - Where only one source chain exists, the row is ⚠️ "single chain", and the script must attribute it.
- **Not opened:** no book, thesis or article PDF was downloaded. The Wikipedia API output is in
  `/tmp/claude-0/s/974573992504/scratchpad/fc19/` (scratch). Python was run on it with `-I`.
- **Weekdays (computed):** 27 Dec 2026 = Sunday, 28 Dec = Monday, 29 Dec = Tuesday, 30 Nov = Monday, 18 Nov = Wednesday,
  23 Nov = Monday.

---

## 1. The owner's priority questions

| # | Question | Finding | Use |
|---|---|---|---|
| 1a | **Mongabay "30 Dec" piece** | ⚠️ **It exists, and it is a year-end review, not an investigation.**<br>- **Title:** "Environmental crises gripped Southeast Asia's air, water and wildlife in 2026", URL under news.mongabay.com/2026/12/ (search; also reposted by ecotopical.com).<br>- **Framing** (search summary): 2026 was "a year of cross-border crises … pollution from mining".<br>- **Not confirmed:** the **30 December date**, the author, and the sheet's quoted sentence ("…at least 20,000 households in northern Thailand lose access to clean water"). Two searches for the quote failed.<br>- The investigations behind it are real: Mongabay 9 Jun 2025, Oct 2025, 20 Apr 2026, May 2026, 8 Jun 2026, Oct 2026, and 17 Nov 2026 (all found by search). | Don't call it "a 30 December investigation". If it is cited at all: "**Mongabay's review of 2026**". Better: cite the reporting it summarises (Reuters/AFP and Al Jazeera, 18 Nov 2026, for the households). |
| 1b | **20,000 households (Mae Sai)** | ✅ **for the figure;** ⚠️ **for "lost access".**<br>- **Al Jazeera, 18 Nov 2026:** authorities "raced to provide clean water for more than 20,000 households".<br>- **Reuters/AFP, 18 Nov:** the 14 villages "comprise more than 20,000 households, the government said" (as in the research sheet).<br>- **The Nation 40073283:** tap water was disrupted in **Mae Sai and Wiang Phang Kham** subdistricts after the PWA's local plant was shut down by turbidity and arsenic, and supply was **partly restored (~80%) by 9 Nov**.<br>- One outlet says 23,000 households. Officials said arsenic at the local waterworks reached **30 times** the limit. The Chiang Rai Times notes that comparable readings (28×) were **raw river water, not treated tap water**. | "**In November 2026, tap water was cut to 14 villages in Mae Sai, a Thai town on the Myanmar border, after arsenic in the river water feeding the local plant reached about 30 times the safe limit. The government says more than 20,000 households live there.**" Never "lost access to clean water", and never "drank water 30 times the limit". |
| 1c | **33 sites, the suspension proposal, Guilin** | ✅ **the event;** ⚠️ **the exact day.**<br>- **Reuters, 29 Dec (Tue)** (Kitco copy, search): "Thailand has handed Myanmar a report identifying 33 mining sites and proposed suspending operations at mines suspected of causing cross-border river pollution, Thai government spokesman Ekkapob Pianpises said on Tuesday". PM Anutin presented it to "Myanmar's military-backed President Min Aung Hlaing during a meeting in China on Monday" (= **28 Dec**).<br>- **The Nation 40075130 and The Star (28 Dec):** the Anutin–Min Aung Hlaing meeting, their third, was on **27 Dec** (Sun) in **Guilin**, on the sidelines of the fifth Mekong–Lancang leaders' meeting. **Deputy PM Yodchanan** handed over the study.<br>- **The Nation 40075174:** a report on **33 mines in the Kok and Sai basins** went to **Li Qiang**, Guilin, **28 Dec**.<br>- **Khaosod (27 Dec):** Anutin arrived in China on the 27th.<br>- **30 Nov, Tachileik** ✅: Nation 40074099 and The Star: Myanmar's delegation "**declined to commit**" to a halt of at least six months, and pledged to seek approval for six joint monitoring stations. Bloomberg via Anadolu: Thailand also asked Beijing to help shut the mines for at least six months.<br>- **The site count differs by document** (17, 32, 33, "at least 50"). | "**In late December 2026, in Guilin, China, Thailand handed Myanmar's president and China's premier a report on 33 suspected mining sites, and asked for operations to be suspended.**" On screen: "27–28 Dec 2026". Myanmar: "**agreed to a joint review and to sampling at six sites on its side, but not to a halt.**" Say "declined", not "refused". |
| 2a | **0.01 mg/L standard** | ✅ The Thai surface-water standard of **0.010 mg/L** (Nation 40050712; Nation 40064048; Irrawaddy/Bangkok Post). It equals the WHO drinking-water guideline of 10 µg/L, which WHO calls **provisional** (WHO fact sheet; PMC8985943). The Laotian Times calls 0.01 "the WHO threshold". | ✅ "Thailand's limit for arsenic in river water, 0.01 milligrams per litre, the same number the WHO uses for drinking water." |
| 2b | **Sai 0.25–0.30 mg/L; Kok peak 0.131** | **Sai** ✅ **as "about 25–30 times"**:<br>- 0.30 mg/L in early November (Chiang Rai Times; Asia Daily per the sheet);<br>- 25× in untreated Sai water (Al Jazeera, 18 Nov);<br>- 30× at the waterworks (Reuters/AFP).<br>⚠️ The 0.25 mg/L "PCD via Mongabay, Dec" figure and the 0.284 mg/L at Ban Hua Fai (Aug) were not found.<br>**Kok 0.131 mg/L (13.1×)** ⚠️ **single chain:** a government study reported by The Nation, 9 Dec 2026 (40074431). It says the readings exceeded the standard at every Kok site except one tributary, May 2025–Aug 2026. Most PCD rounds show far lower values (0.011–0.047 mg/L). | "**In November, the Sai carried about 25 to 30 times the limit.**" Kok: "**up to about 13 times the limit at its worst, according to a Thai government study**". Show the typical range too (round 16: 0.013–0.016). |
| 2c | **MRC, 3 June 2025** | ✅ Laotian Times (8 Jul 2025): the 3 June assessment found "0.025 milligrams per liter, 2.5 times … at four of five sampling sites along the Myanmar–Lao–Thai border region". Also Bangkok Tribune, The Irrawaddy and BHRRC. The MRC's 2026 wording: "no confirmed evidence establishing a direct link … to mining activities in any specific country or area" ✅ (Mongabay and AFP, search). | ✅ "**In June 2025, the Mekong River Commission found arsenic above the limit at four of five sites near the border.**" Pair it with the MRC's 2026 caution if the cause is discussed. |
| 2d | **Sediment 73–296 mg/kg vs 33** | ✅ Mongabay (May 2026) and AFP ("Toxic 'time bomb'", 16 Jun 2026: NST, The Star, Jordan Times, Malay Mail):<br>- "up to 296 milligrams per kilogram of sediment near Chiang Saen, more than nine times the level considered dangerous for aquatic life";<br>- three mainstream stations, 73–296;<br>- above 33 = dangerous, below 10 = broadly safe;<br>- tributary sediment up to 57. | ✅ "**up to 296 mg/kg near Chiang Saen, nine times the danger level for river life**" (Thai PCD, April 2026). "First time in the Mekong itself, **according to Mongabay and AFP**". |
| 2e | **10 fish species** | ✅ The Nation 40073840, ANN and Nature World News: Department of Fisheries, **23 Nov 2026 (Mon)**. Ten species, all **bottom-dwellers**, exceeded safety limits. **Neither report says which contaminant.**<br>⚠️ One summary says "300 aquatic species" were sampled; the sheet says ~300 samples. Use neither number. | "**Ten kinds of bottom-dwelling river animals from the Kok, such as prawns, snails, mussels and some catfish, had toxins above safety limits.**" Never "arsenic in 10 fish species". |
| 2f | **31 of 549 urine results** | ✅ The Nation 40073734, Chiang Rai Times, Reuters (Dec) and Khaosod (28 Dec):<br>- announced **19 Nov 2026**; inorganic arsenic above the reference level in 31 of 549;<br>- 6,269 screened in 338 villages, in all 18 districts;<br>- 399 Mae Sai results were pending;<br>- "**yet to establish whether any of the 31 were exposed through the Kok, Sai or Ruak rivers**";<br>- the rate rose from 0.3% (2025) to 5.6% (2026) **after the criteria were widened**. | ✅ "**31 of 549 people tested had arsenic above the reference level. Officials have not established how they were exposed.**" |
| 2g | **AECT 2026 paper (doi 10.1007/s00244-026-01188-3)** | ⚠️ **Not found.**<br>- Searches for the DOI and for the title return nothing.<br>- doi.org was refused (HTTP 403).<br>- The authors are unknown.<br>The finding ("substantial anthropogenic enrichment, particularly in the upstream reach") is plausible and consistent with other data, but unverified. | **Don't cite it** until the DOI resolves and the abstract is read. Use the Thai government and university data instead. |
| 3 | **Source attribution (the reveal)** | ❌ **for the Kok as worded;** ✅ **for the Sai.**<br>- **2025:** Tanapon Phenrat (Naresuan), cited by SBS, The Diplomat and Al Jazeera: "Concentrations in the Kok River can be attributed about 60 to 70 percent … [to] rare earth mining". His method then compared element ratios with water from Kachin rare-earth mines (SBS). HaRDstories says 70% "of the heavy metal contamination", and gives the Sai 45% rare earth.<br>- **Nov 2026:** Tanapon's team, now at TSRI, presented "arsenic fingerprints" at the 24–25 Nov talks with Myanmar and China (The Nation 40073812; Thai Examiner, 6 Dec):<br>&nbsp;&nbsp;- arsenic above natural background;<br>&nbsp;&nbsp;- thorium as the marker;<br>&nbsp;&nbsp;- 2008–09 samples compared with 2025–26 samples;<br>&nbsp;&nbsp;- **Kok:** rare earths 39–50%, gold/sulphide 50–61%;<br>&nbsp;&nbsp;- **Sai:** rare earths 32–33%, gold/sulphide 67–68%.<br>- One search summary also said rare earths were "a larger share in the Kok". That contradicts the ranges the same summary quoted, and the Thai Examiner. I treat it as a summary error, but it must be read in the original.<br>- **How firm:** model estimates for areas. The Nation: determining an individual mine's share "requires samples from the sites themselves". No peer-reviewed paper was found. A Thai mining lecturer and the MRC (2026) caution against blaming specific mines.<br>- **Sai, Al Jazeera, 18 Nov 2026:** "chemical analysis and satellite modelling traced much of the arsenic-laden sediment in the Sai River to gold mining operations across the border" ✅ (two summaries return these words). | Reveal rewritten in section 6. Status: **ATTRIBUTED (model estimate, government-commissioned, not peer-reviewed)**. Always add: "**areas, not yet individual mines**". If the 2025 figure is used, date it: "a first estimate in 2025". |
| 4a | **Thai leaching-chemical exports until 30 Nov 2026** | ✅ **as "controls", not a ban.**<br>- Sources: The Nation 40074123 and 40074113, The Star (1 Dec), Pattaya Mail and ANN.<br>- **Ammonium sulphate, oxalic acid, ammonium nitrate and sulphuric acid** were placed under control in **15 border districts** (Tak 5, Mae Hong Son 4, Chiang Rai 3, Kanchanaburi 3), under the 1981 border-goods decree, from **30 Nov 2026**.<br>- One report says the controls run until **31 Jan 2027**.<br>- Earlier coverage spoke of a "ban"; the final measure is narrower.<br>- ⚠️ Mongabay's "more symbolic than effective" was not seen in this pass. | "**Until 30 November 2026, four chemicals used to leach rare earths could be sent from Thai border districts without special controls.**" Not "Thailand exported the poison". Mongabay's assessment only as OPINION, after a re-check. |
| 4b | **50+ Thai firms (Mongabay)** | ✅ Mongabay, Oct 2026 ("Myanmar's polluting mines selling to China through Thai companies"), also reported by ua.news, ASEAN Now and The Nation 40073651:<br>- "more than 50 Thai-registered companies importing critical minerals from Myanmar", mostly re-exported to China, much of it via Laem Chabang;<br>- the minerals are **antimony, copper, lead, manganese, tin and tungsten**: **not rare earths, not gold**;<br>- an importer said they never learn which mines supply them. | ⚠️ in the wording: "**More than 50 Thai-registered companies import minerals from Myanmar, mostly for sale on to China, Mongabay found.**" Don't imply that these firms buy from the Kok or Sai mines. |
| 4c | **~98% of China's heavy rare-earth oxide imports, 2023 (Global Witness)** | ✅ **attributed.**<br>- Asialink (University of Melbourne), citing Global Witness's analysis of Chinese customs data: "approximately 98 percent of China's heavy rare earth oxide imports for that year", 41,700 t.<br>- 41,700 t (US$1.4 bn) also in Global Witness's press release, AsiaNews (May 2024) and the Warwick primer (Meehan).<br>- East Asia Forum repeats 98% with a different unit (concentrates). | "**In 2023, Myanmar supplied about 98% of the heavy rare-earth oxides China imported, according to Global Witness.**" Not "98% of China's rare earths". |
| 5 | **Disputes** | - **Myanmar** ✅: its 2022–26 readings are "within national limits" (Nation/Star, 30 Nov). Min Aung Hlaing told Anutin that readings on the Myanmar side were within safe limits (search summary of Mongabay/AFP coverage). The data is unpublished ✅ (no publication found). New: Myanmar's limit is reportedly 0.05 mg/L (⚠️ single), and a Shan State minister acknowledged one November Sai sample above the WHO guideline (⚠️ single chain).<br>- **China** ✅: Guo Jiakun, 25 Nov 2026 (Global Times; Anadolu; Nature World News): China "always asks Chinese enterprises overseas to abide by local laws and regulations and opposes any act that harms the ecological environment". It will send experts, and did not say whether it supports the halt. ⚠️ "**highly concerned**": Anadolu's wording is "**pays close attention**". ⚠️ "Pollution has many causes" (Global Times / embassy, 2026) was not re-seen.<br>- **Natural background** ✅: 9 of 133 well samples above 0.01, believed natural (The Nation 40073595; Chiang Rai Times, which says the 9 were near border waterways). This is about **groundwater**, not the rivers.<br>- **Seasons** ⚠️: Kok 0.008 mg/L on 28 Dec (Asia Daily only); PCD rounds vary (0.011–0.047). There is a pattern, but each number is single-source.<br>- **Illness** ⚠️: no source reports an illness officially linked to the rivers; officials have not established exposure for the 31 (✅). Absence claims stay hedged. | Myanmar: "**says its own tests were within its national limits; it has not published them.**" China: quote ✅. Natural arsenic: "**Arsenic also occurs naturally in some northern Thai groundwater**" (UNCERTAIN; not an equal "side": BRAND, no false equivalence). Health: "**Officials have not linked any illness to the rivers so far, and have not established how the 31 were exposed.**" |
| 6 | **1941 Trail Smelter** | ✅ **the quote:** "no State has the right to use or permit the use of its territory in such a manner as to cause injury by fumes in or to the territory of another or the properties or persons therein, when the case is of serious consequence and the injury is established by clear and convincing evidence". Sources: the final decision of 11 Mar 1941, RIAA vol. III p. 1905 (UNEP LEAP; Cambridge, *Transboundary Harm in International Law*; trans-lex; W-TRAIL).<br>✅ **Stockholm Principle 21 (1972):** "…the responsibility to ensure that activities within their jurisdiction or control do not cause damage to the environment of other States…" (the UN text, as known; also Rio Principle 2).<br>❌ Reveal 3 merges the two (see the Verdict).<br>**Application:** Trail was about **smoke**, a **private** smelter, and a dispute **both governments agreed to arbitrate**. Thailand has no such agreement with Myanmar. | "**In 1941, an international tribunal ruled that no state may let its territory be used to cause serious harm to a neighbour, when the harm is proven by clear and convincing evidence. In 1972, nations agreed that this covers activities under a state's 'jurisdiction or control'.**" The analysis that follows ("what if the state does not fully control the area?") is **OPINION**. |
| 7 | **Episode 18's M13 and the Ruak** | ✅ **Aug 2026 Ruak exceedance:** Reuters, 1–2 Dec 2026 (NST; bdnews24; Financial Express): "Tests conducted by Thailand's Pollution Control Department in August found arsenic exceeding standard levels at multiple locations along the Kok, Sai and Ruak rivers." One wire, but syndicated in full.<br>**Episode 18's actual line 71** (`episodes/18-mekong/lines.py`): "Thai government tests have found arsenic, a poison, above safe limits in two of them, the Kok and the Sai, and at points on the Mekong itself." On screen: "Arsenic above limits: Kok · Sai · points on the Mekong" (the Ruak drawn but not marked); source line "PCD, **March 2026**".<br>**The line does not say the Ruak was within limits**; that wording is only in episode 18's research and FACTCHECK files. | **No change to episode 18's narration or render is needed.** Line 71 is true, and its source line dates it to March 2026. **Optional:** a pinned-comment update on episode 18: "Update: Thai tests in August 2026 also found arsenic above the standard at points on the Ruak (Reuters, Dec 2026)." In episode 19 say "**at times the Ruak too**"; never "the Ruak was never affected". |
| 8 | **Myanmar's head of state** | ✅ Episode 18, line 74: "In 2025 and 2026, the military held elections that UN human rights officials and Human Rights Watch had said beforehand could not be free or fair. In April 2026, the former coup leader, Min Aung Hlaing, became president." That matches BLUEPRINT §1 (re-check before each use). Reuters (29 Dec 2026) calls him "Myanmar's military-backed President Min Aung Hlaing", so the title is current. | First mention in episode 19, as in episode 18: "**Myanmar's president, Min Aung Hlaing, the former coup leader. He took office in April 2026 after elections held by the military, which UN human rights officials and Human Rights Watch had said beforehand could not be free or fair.**" After that: "Myanmar's president". Not "the junta leader" (out of date) and not an unqualified "President". |
| 9 | **Burmese terms** | ⚠️ **They are Wikipedia titles only, and they clash with earlier episodes.**<br>- **Arsenic → စိန်ဖြူ:** I confirmed the langlink myself (en.wikipedia API, 31 Dec). But **episode 18 already used အာဆင်းနစ်** in published subtitles (line 71, and its SCRIPT-DRAFT glossary note "common transliteration").<br>- **Rare-earth element → မြေရှားဒြပ်စင်များ** (my.wikipedia title, from the Research agent's saved API file). But **episode 12 used ရှားပါးမြေသတ္တု**.<br>- **Kok → ကော့မြစ်**, **Ruak → ရောက်မြစ်** (my.wikipedia titles; my re-query was rate-limited, so they rest on the Research agent's API file). Episode 18 kept "Kok" and "Sai" in Latin letters in its Burmese lines.<br>- None of these terms is in `GLOSSARY.md`. | **The owner chooses one form for each, and it goes into `GLOSSARY.md` before the Burmese lines are written.** If not, keep episode 18's choices (အာဆင်းနစ်; Kok/Sai/Ruak in Latin letters) for consistency. Don't mix both forms in one episode. Sai: Latin only. |
| 10 | **Owner photos** | See section 4. The **RFA open pit is very probably a Hpakant jade mine:**<br>- the RFA article of 28 Dec 2018 ("Residents Call For End to Mining Activities in Myanmar's Kachin State") uses the image file `myanmar-jade-mine-kachin-state-oct4-2015.jpg`;<br>- another RFA story credits a Hpakant jade-mine photo of 4 Oct 2015 to **AFP**;<br>- it is not certain the owner's crop is that image. | **Don't use** open_pit_mine.png: it shows a different mineral, and it is probably an AFP photo. If the owner insists: "**Example image: a jade mine in Kachin State, Myanmar · photo via RFA**". |

---

## 2. The 25 hand-off claims

"Attribute" means the script must say who says it. "Not re-checked" means I found no independent source in this pass. That is not an
error, but the claim cannot go into narration until it is re-checked.

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| 1 | Cold open / ch. 4 | Taps off to 14 Mae Sai villages (more than 20,000 households) after ~30× arsenic at the waterworks, early Nov 2026 | ✅ (with fix) | Al Jazeera 18 Nov; Nation 40073283; Chiang Rai Times; Reuters/AFP (sheet) | §1 row 1b wording: "river water feeding the local plant". Not "lost access". |
| 2 | Ch. 8 | 33-site report to Min Aung Hlaing (27/28 Dec) and Li Qiang (28 Dec); suspension proposed | ✅ event · ⚠️ day | Reuters via Kitco; Nation 40075130 and 40075174; The Star 28 Dec; Khaosod 27 Dec | "late December 2026, in Guilin"; on screen "27–28 Dec 2026"; "Thailand handed" (Anutin per Reuters, Yodchanan per The Star). |
| 3 | Description / ch. 1 | The Mongabay "30 Dec" piece is a year-end review | ⚠️ | Search: the title and URL exist (2026/12); the date, author and quote are not confirmed | "Mongabay's review of 2026". Never "investigation". |
| 4 | Ch. 1, map | Kok, Sai and Ruak rise in Shan State and flow into Chiang Mai / Chiang Rai and the Mekong; the Sai is the border at Mae Sai–Tachileik | ✅ course · ⚠️ lengths | Episode 18 M13 (checked); Reuters/AFP 2026 coverage ("border rivers"); Nation 40074099 | "about 285 km" and "basin 10,875 km²" are unsourced in Wikipedia: leave them out. "Northernmost town": "a town on Thailand's northern border". |
| 5 | Ch. 3 | First detection Mar–Apr 2025 (a cloudy Kok; arsenic and lead) | ✅ | Nation 40049935 (13 May 2025); Thaiger, "Kok River contamination sparks fears"; W-KOK (Nation 5 Apr / Bangkok Post 6 Apr 2025) | "In spring 2025". |
| 6 | Ch. 4 | MRC, 3 Jun 2025: 4 of 5 sites above 0.01 | ✅ | Laotian Times 8 Jul 2025; Bangkok Tribune; Irrawaddy; BHRRC | §1 row 2c. |
| 7 | Ch. 4 | PCD Mar 2026 (Ruak within) and Aug 2026 (Ruak above at points) | ✅ | Nation 40064048; Reuters 1–2 Dec 2026 (NST, bdnews24, Financial Express) | §1 row 7. |
| 8 | Ch. 3–4 | Sai 0.25–0.30 mg/L (25–30×); Kok peak 0.131 (13×) | ✅ Sai · ⚠️ Kok peak and 0.25 | Chiang Rai Times (0.30); Al Jazeera (25×); Nation 40074431 (0.131, single chain) | §1 row 2b. |
| 9 | Ch. 4 | Mekong sediment 73–296 mg/kg (danger level 33) | ✅ | Mongabay May 2026; AFP 16 Jun 2026 (NST, The Star, Jordan Times) | §1 row 2d. |
| 10 | Ch. 5 | 10 Kok species above limits | ✅ | Nation 40073840; ANN; Nature World News | Don't name a contaminant; "bottom-dwellers". |
| 11 | Ch. 5 | 31 of 549 urine samples above the reference level | ✅ | Nation 40073734; Chiang Rai Times; Reuters (Dec); Khaosod 28 Dec | Add "officials have not established how they were exposed". |
| 12 | Reveal | Kok 60–70% rare earths; Sai ~68% gold/sulphide vs ~32% rare earths | ❌ Kok · ✅ Sai | Nation 40073812; Thai Examiner 6 Dec 2026; Al Jazeera 18 Nov; SBS/Diplomat (2025 figure) | Section 6, Reveal. |
| 13 | Ch. 2 | Rare earths and gold both upstream; UWSA areas "according to" the sources | ✅ | SHRF (26/28 Oct 2025; May 2025 imagery); Reuters Jun 2025 (Yahoo/AOL/Mining.com: "China-backed militia secures control of new rare earth mines"); Stimson; Nation 40073812 ("two gold-mining areas") | Attribute the UWSA every time. **Don't name SHRF's company** (China Investment Mining Company per SHRF; not confirmed by Reuters or Thai officials). |
| 14 | Ch. 8 | Myanmar declined the six-month halt, and says its tests are within limits | ✅ | Nation 40074099; The Star 30 Nov; Reuters/Kitco ("no public agreement") | "declined to commit"; "within **its national** limits"; unpublished. Optional (⚠️ single chain): the Shan minister's Bridge 2 admission; Myanmar's limit 0.05 mg/L. |
| 15 | Ch. 8 | China: "highly concerned", will send experts, firms must "abide by local laws" | ✅ quote and experts · ⚠️ "highly concerned" | Anadolu 26 Nov; Global Times 25 Nov; Nature World News 26 Nov; Nation 40073973 (ambassador: no protection for polluters) | Use "pays close attention" or leave it out; keep the "abide by local laws" quote. |
| 16 | Ch. 7 | Chemical controls: 4 chemicals, 15 districts | ✅ | Nation 40074123; The Star 1 Dec; Pattaya Mail; ANN | "controls", not a ban; from 30 Nov 2026, reportedly to 31 Jan 2027. |
| 17 | Ch. 7 | More than 50 Thai companies import Myanmar's critical minerals, mostly for re-export to China | ✅ (with fix) | Mongabay Oct 2026; ua.news; ASEAN Now | Name the minerals or say "minerals"; not linked to the Kok/Sai mines. |
| 18 | Ch. 7 | Myanmar ~98% of China's heavy rare-earth oxide imports (2023) | ✅ attributed | Asialink (Unimelb) citing Global Witness; GW press release (41,700 t); Warwick primer; AsiaNews 2024 | "according to Global Witness"; "heavy rare-earth oxides". |
| 19 | Ch. 7 | Dysprosium/terbium magnets in EVs and wind turbines; IEA 83% | ⚠️ not re-checked | — | The uses are low risk (general science). The 83% only after the IEA page is read. |
| 20 | Ch. 8 | Aug 2026 Terms of Reference; joint source investigation dropped at Myanmar's request | ✅ ToR · ⚠️ dropped clause (single source) | Mongabay 17 Nov 2026 (seen in search, "weakened then signed"); Eco-Business repost; Nation (the signing) | "**according to Mongabay, which saw both drafts**". |
| 21 | Ch. 3 (uncertainty) | Natural arsenic in some northern Thai groundwater (9 of 133 wells) | ✅ | Nation 40073595; Chiang Rai Times | "groundwater", not "the rivers". |
| 22 | Ch. 3 | WHO's 10 µg/L is provisional; health effects | ✅ | WHO arsenic fact sheet (as known; not opened); PMC8985943 | "at least 140 million people in at least 70 countries" (WHO wording). |
| 23 | Ch. 8 | Trail Smelter quote; Stockholm Principle 21's "jurisdiction or control" | ✅ quotes · ❌ the merged reveal | UNEP LEAP; Cambridge (11 Mar 1941 decision); trans-lex (RIAA III 1905) | §1 row 6 wording. |
| 24 | Ch. 6 | The boom after the coup; the shift to Shan State Oct–Dec 2024 | ✅ sequence · ⚠️ "after the coup" | Yale e360 (Oct 2024: Pangwa seized, China closed the crossing; Shan State a new frontier); Mongabay Oct 2025 | "**After fighting closed the main rare-earth hub in Kachin State in late 2024, mining spread south into Shan State, reports say.**" The 2021 surge: attribute (Mongabay, Sep 2025). |
| 25 | Burmese | Kok, Ruak, arsenic, rare earth | ⚠️ | Wikipedia titles only; they conflict with episodes 12 and 18 | §1 row 9: the owner decides, then add them to GLOSSARY. |

## 3. Framing rows (brief, story paragraph, counterweight, reveals, hook)

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| F01 | Owner's hook | "Millions of people depend on rivers they never knew were connected to a war." | ⚠️ | "Millions": the Mekong basin (episode 18: ~65 million live in the LMB). For the three tributaries alone, the only figure is ~1.8 million (old MRC planning data). | "**Millions of people in Southeast Asia depend on rivers that begin in another country, some of them in a war zone.**" |
| F02 | Owner's hook | "…minerals powering the global economy begin contaminating the water flowing into your home?" | ⚠️ | The tap cut-off (row 1); community tap and school-well exceedances (Khaosod 28 Dec; Thai Examiner 6 Dec, single each) | "**…when mining for the minerals the world needs is linked to arsenic in the water flowing toward your home?**" ("linked", "toward"). |
| F03 | Subtitle | "How Myanmar's Mining Industry Is Contaminating Thailand's Water" | ⚠️ | Thailand attributes it; Myanmar disputes it; the MRC (2026) finds "no confirmed evidence" of a link to a specific country; the fingerprints are area models | "**How Mines in Myanmar Are Linked to Arsenic in Thailand's Rivers**", or keep the question form: "**Who Is Poisoning Thailand's Rivers?**" The film must then answer it with the evidence levels. |
| F04 | Brief | "at least 20,000 households … lost access to clean water" | ⚠️ | Row 1b | "more than 20,000 households, the government says"; "tap water was cut". |
| F05 | Story paragraph | "Here, the state does not control its own territory." | ❌ | Reuters 29 Dec ("does not have full control"); SHRF (area jointly controlled) | "**does not fully control**". |
| F06 | Story paragraph | "Thai researchers' fingerprints suggest the Kok's excess arsenic matches mostly rare-earth mining" | ❌ (same as row 12) | Nation 40073812; Thai Examiner | "**the latest estimates match most of the excess arsenic in both rivers to gold or sulphide-ore mining, more strongly in the Sai**". |
| F07 | Story paragraph | "Myanmar agreed only to review the evidence" | ⚠️ | The Star 28 Dec | Add "and to sampling at six sites on its side, but not to a halt". |
| F08 | Counterweight | "Nobody has published samples taken at the suspected mines themselves" | ✅ (as of 31 Dec) | Nation 40073812 ("requires samples from the sites"); joint sampling set for Dec 2026–Jan 2027 (Nation 40074099) | Date it: "**As of the end of 2026, …**" Re-check at script lock. |
| F09 | Counterweight | "No illness has yet been officially attributed to the rivers" | ⚠️ | Absence; Nation 40073734 (exposure not established) | §1 row 5, health wording. |
| F10 | Reveal 1 | "Two rivers, two poisons" | ❌ | Row 12 | Section 6. |
| F11 | Reveal 2 | "Thailand was part of the chain" (chemicals until 30 Nov; 50+ firms) | ✅ (with fixes) | Rows 16–17 | Section 6, Twist. Don't add an "80% via Thailand" figure: it is contested. |
| F12 | Reveal 3 | "Since 1941 … or 'under its control'"; "So Thailand ended up handing its evidence to China's premier" | ❌ (legal merge) · ⚠️ ("so" is an inference) | Row 23; §1 row 6 | Section 6, Ending. Label the inference OPINION. |
| F13 | Hook fact | "after the waterworks found arsenic at about 30 times the safe limit. The river it came down, the Sai, is itself the border" | ⚠️ | Row 1b; Chiang Rai Times (raw river water) | Section 6, Hook. |
| F14 | Story paragraph | "Thai firms imported Myanmar's minerals for re-export to China" | ✅ | Row 17 | — |
| F15 | Story paragraph | "These metals make the heat-proof magnets in EVs and wind turbines" | ✅ (general) · ⚠️ (emphasis) | Row 19 | With gold now the larger arsenic signal, **don't let chapter 7 imply that EV magnets are the main cause of the arsenic.** Say: "Part of the arsenic is linked to rare earths…" |
| F16 | Ch. 7 | "Where does the gold go?" (G08) | ⚠️ | One summary says the gold travels via Xishuangbanna to Kunming, bypassing Thailand (outlet unclear) | Keep G08: **claim no destination for the gold**. |
| F17 | Ch. 8 (new) | UN experts called for a six-month halt (Dec 2026) | ⚠️ single | Chiang Rai Times only | Use only after the OHCHR release is read. Then: "independent UN human rights experts", not "the UN". |
| F18 | Ch. 6 | SHRF names a Chinese state-owned company | ✅ (that SHRF says so) | Nation 40057461; SHRF; BHRRC | **Keep the company unnamed** (owner rule). |
| F19 | Episode 18 link | "The Ruak was within limits in March 2026" | ✅ for March · update for Aug | Row 7 | §1 row 7. |
| F20 | First mentions | UWSA, PCD, MRC, KIA, NDA-K, GISTDA, NANOTEC, TSRI, AI CARE | ⚠️ (accessibility) | BLUEPRINT §1 | In narration use plain descriptions: "the largest armed group on the Thai border, the United Wa State Army"; "Thailand's pollution agency"; "the Mekong River Commission, a body of four downstream countries". Drop NDA-K, GISTDA, NANOTEC and AI CARE from narration. |

## 4. Photos and visuals

**Credit is not a licence.** Several screenshots carry **news-agency captions** ("THAILAND…" is the house style of AFP and
Reuters photo captions). BRAND and ENGINE require a licence, or public-domain status, for every image. The owner has decided to use
these with "Photo via <site>". The decision is noted here, but the **licence status is unknown** for all of them (⚠️), and the
owner carries that risk.

| # | File | Verdict | Finding | Suggested fix |
|---|---|---|---|---|
| P01 | mine_valley_kachin.png | ✅ caption · ⚠️ licence | AsiaNews caption: Myanmar, **Kachin**. AsiaNews covers Kachin rare earths (2022, May 2024). "Rare-earth" is inferred from the layout, and the caption doesn't say it. Kachin is far north of the Kok, Sai and Ruak headwaters. | Owner's wording ✅: "**Example image: a mine in Kachin State, Myanmar (not in the Kok basin) · photo via AsiaNews**". Say "rare-earth mine" only if the AsiaNews caption says so. Use it in ch. 6–7 only. |
| P02 | open_pit_mine.png | ⚠️ (drop recommended) | Very probably a **Hpakant jade mine**: the RFA file name is "myanmar-jade-mine-kachin-state-oct4-2015", and the image is probably AFP's. | Don't use it. If it is used: "Example image: a jade mine in Kachin State, Myanmar · photo via RFA". Never near the Kok/Sai story. |
| P03 | mine_satellite.png | ⚠️ place | SHRF/SHAN published Google imagery of the Mong Yawn mines (May and Oct 2025; Al Jazeera credits Google Earth / OnGeo Intelligence via SHRF). This crop's location is not confirmed. | "**Example image: satellite view of a mining camp beside a river · image via Shan Herald Agency for News · Google imagery**". Mark no site as a polluter. |
| P04 | confluence_aerial.png | ⚠️ place | Possibly Sop Ruak, not confirmed | Generic caption plus the "Example image" label (as in the sheet) ✅. |
| P05 | fishers_boat, officials_sampling, sampling_boat, riverbank_boat, sediment_sampling | ✅ (owner rule) · ⚠️ licence | Faces present | A light blur on every recognisable face, including officials (owner, 31 Dec). Don't put a caption that names a person. |
| P06 | river_aerial_dusk.png | ✅ (hold) | Possibly stock | Don't use it (owner rule). |
| P07 | river_town_aerial, riverside_farm | ⚠️ place | Unidentified (detik; SCMP) | "Example image" label; generic caption. |
| P08 | Description line | ✅ | Owner decision | "**Some photos are examples and do not show the exact places described.**" Also list the RBS illustrations as "Illustration". |
| P09 | Commons files (Tha Ton, Sop Ruak, Sai 2017, the Kok map) | ⚠️ not re-checked | Licences "to check" in the sheet; Commons was not queried in this pass (rate limit) | Check each licence before use. |

## 5. Fix list (for the Research and Storytelling agents)

1. **Reveal (❌, row 12 / F06 / F10).** Replace "two rivers, two poisons" with the wording in section 6. Drop "Kok = mostly rare
   earths". If the 2025 figure is used: "**A first estimate, in 2025, linked most of the Kok's pollution to rare earths. A later
   analysis, in 2026, put gold mining ahead in both rivers.**"
2. **Law (❌, row 23 / F12).** "**In 1941, an international tribunal ruled that no state may let its territory be used to cause
   serious harm to a neighbour, when the harm is proven by clear and convincing evidence. In 1972, nations agreed that this covers
   activities under a state's 'jurisdiction or control'.**" Everything after that is OPINION ("In our view, this raises a
   question…").
3. **Control (❌, F05).** "the state does not **fully** control the area".
4. **Hook fact (F13, row 1).** "river water feeding the local plant"; "the government says more than 20,000 households"; never "lost
   access".
5. **Mongabay (row 3).** "Mongabay's review of 2026", not "a 30 December investigation".
6. **Guilin (row 2).** "late December 2026, in Guilin"; on screen "27–28 Dec 2026". Myanmar "agreed to a joint review and to
   sampling at six sites, but not to a halt".
7. **Kok peak (row 8).** "up to about 13 times the limit at its worst, according to a Thai government study" (attributed), and
   show the typical range.
8. **Fish (row 10).** "toxins above safety limits", not "arsenic".
9. **Urine (row 11).** Always add "officials have not established how they were exposed".
10. **China (row 15).** Drop "highly concerned", or use "pays close attention". Keep the "abide by local laws" quote.
11. **Chemicals (row 16).** "controls", not a ban. No share of chemicals by country.
12. **Thai firms (row 17).** "minerals from Myanmar", not "minerals from the polluting mines".
13. **98% (row 18).** "heavy rare-earth oxides … according to Global Witness".
14. **AECT paper (S11).** Don't cite it until the DOI resolves.
15. **Subtitle (F03).** "Linked to", or the question form.
16. **Health (F09).** "Officials have not linked any illness to the rivers so far."
17. **Natural arsenic (row 21).** "some northern Thai groundwater". Don't present it as an equal explanation for the river readings
    (no false equivalence).
18. **Head of state (§1 row 8).** Use the BLUEPRINT first mention, as in episode 18, line 74.
19. **Burmese (row 25).** The owner picks one form for arsenic and one for rare earths, and they go into GLOSSARY. Otherwise keep
    episode 18's အာဆင်းနစ် and Latin river names.
20. **Photos (section 4).** Drop open_pit_mine. Use the Kachin photo only with the owner's "Example image" caption. Note in the
    upload kit that licences are unknown.
21. **UN experts (F17)** and **Myanmar's 0.05 limit / Bridge 2 sample (row 14).** Optional, ⚠️ single source: re-check before use.
22. **Episode 18.** No change to the narration. Optional: a pinned-comment update on the Ruak (§1 row 7).
23. **Re-check at script lock** (the story moves daily):
    - whether joint sampling has started;
    - whether any mine has stopped;
    - whether the Kok pollution-control zone has been gazetted (the NEB's in-principle decision is reported for 30 Nov / 2 Dec;
      the Royal Gazette was not found);
    - whether the chemical controls were extended past 31 Jan 2027.

## 6. Safe hook, reveal and twist wording

These are ready for the Storytelling agent. Each line keeps its evidence label.

- **Hook (MEASURED).** "In November 2026, the taps were turned off in 14 villages in Mae Sai, a Thai town on the border with
  Myanmar. Arsenic in the river water feeding the local plant had reached about 30 times the safe limit. The government says more
  than 20,000 households live in those villages."
- **Owner's opening question (global first).** "Millions of people in Southeast Asia depend on rivers that begin in another
  country. What happens when mining for the minerals the world needs is linked to arsenic in the water flowing toward your home?"
- **Bigger question.** "Can a country protect its water when the source of the pollution lies beyond its borders?" ✅ (a
  question, not a claim).
- **Reveal (ATTRIBUTED; at about 65–75% of the runtime).** "The story most people heard was rare earths, the metals inside
  electric-car magnets. But in late 2026, Thai researchers compared chemical fingerprints in river samples from 2008 and from
  2025–26. In the Sai, about two-thirds of the extra arsenic matched gold or sulphide-ore mining. In the Kok, the gold signal was
  about half or more. Rare-earth mining matched the rest. These are estimates for areas upstream, not proof against any single
  mine."
  - On screen: "ATTRIBUTED · model estimate · Thai government-commissioned research, Nov 2026 (via The Nation)".
- **Twist (ESTABLISHED + ATTRIBUTED; chapter 7).** "Thailand was also part of the chain. Until 30 November 2026, four chemicals
  used to leach rare earths could be sent from Thai border districts without special controls. And Mongabay found more than 50
  Thai-registered companies importing minerals from Myanmar, mostly for sale on to China."
- **Counter-voice (DISPUTED; chapter 8).** "Myanmar says its own tests, from 2022 to 2026, were within its national limits. It has
  not published them." Optional, after a re-check: "Its limit reportedly allows five times more arsenic than Thailand's."
- **Ending (ESTABLISHED law + OPINION).** "In 1941, an international tribunal ruled that no state may let its territory be used to
  cause serious harm to a neighbour, when the harm is proven by clear and convincing evidence. In 1972, nations agreed that this
  covers activities under a state's 'jurisdiction or control'. In our view, this case raises a hard question: what happens when
  the mines sit in areas the state does not fully control?"

## 7. For the owner to decide
1. **Burmese:** စိန်ဖြူ or အာဆင်းနစ် (arsenic); မြေရှားဒြပ်စင်များ or ရှားပါးမြေသတ္တု (rare earths); ကော့မြစ် / ရောက်မြစ်
   or Latin letters for the rivers.
2. **Photo licences:** use the agency screenshots as "Photo via <site>" with the risk accepted, or replace them with RBS
   illustrations and Commons images.
3. **Subtitle:** "linked to" or the question form (F03).

## Counts

| Section | ✅ | ⚠️ | ❌ | Rows |
|---|---|---|---|---|
| §2 hand-off claims (a split verdict counts as its worst) | 14 | 9 | 2 | 25 |
| §3 framing rows (F06, F10 and F12 repeat rows 12 and 23 and are not counted again) | 5 | 11 | 1 | 17 |
| §4 photos | 2 | 7 | 0 | 9 |
| §1 rows not covered elsewhere (2a standard, 2g AECT paper, 5 seasons, 8 head of state) | 2 | 2 | 0 | 4 |
| **Total (distinct claims)** | **23** | **29** | **3** | **55** |

The three distinct ❌ are: the Kok attribution (row 12 = §1 row 3 = F06 = F10), the legal merge (row 23 = §1 row 6 = F12) and
"does not control" (F05).

### Sources used at this stage (beyond the research sheet's own; all via search summaries)
- Reuters, 29 Dec 2026, "Thailand hands Myanmar report on 33 sites tied to river pollution", Kitco copy: https://www.kitco.com/news/off-the-wire/2026-12-29/thailand-hands-myanmar-report-33-sites-tied-river-pollution
- The Star, 28 Dec 2026, "Thai PM and Myanmar president discuss river pollution at third formal meeting": https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/28/thai-pm-and-myanmar-president-discuss-river-pollution-at-third-formal-meeting
- Khaosod English, 27 Dec 2026: https://khaosodenglish.com/politics/2026/12/27/anutin-arrives-in-china-for-mekong-lancang-summit-myanmar-leader-talks
- The Nation 40073812 ("arsenic fingerprints"): https://www.nationthailand.com/news/40073812
- Thai Examiner, 6 Dec 2026: https://www.thaiexaminer.com/thai-news-foreigners/2026/12/06/deadly-arsenic-levels-in-chiang-rai-schools-water-well-and-burmese-red-lines-in-river-pollution-crisis/
- HaRDstories, "Myanmar's mining boom is poisoning Thailand's rivers": https://hardstories.org/stories/environmental-justice/myanmar-mining-boom-poisons-thai-rivers
- The Nation 40074099 / The Star 30 Nov 2026, "No deal on six-month mine halt": https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/30/no-deal-on-six-month-mine-halt-at-thai-myanmar-arsenic-talks
- The Nation 40073283 (Mae Sai supply): https://www.nationthailand.com/news/general/40073283
- Al Jazeera, 18 Nov 2026: https://www.aljazeera.com/news/2026/11/18/arsenic-pollution-linked-to-myanmar-mining-prompts-water-alert-in-thailand
- Chiang Rai Times (0.30 mg/L; NANOTEC): https://www.chiangraitimes.com/chiang-rai/chiang-rai-arsenic-testing-tech/
- Reuters 1–2 Dec 2026 via NST: https://www.nst.com.my/amp/world/region/2026/12/1590956/i-dont-know-how-much-ive-taken-toxic-pollution-threatens-kok-river ; bdnews24: https://bdnews24.com/world/south-east-asia/2jgg4gfyrw
- Laotian Times via search (MRC, 3 Jun 2025); Irrawaddy: https://www.irrawaddy.com/news/asia/mekong-river-body-detects-heavy-metal-contamination.html
- AFP, "Toxic 'time bomb' threatens Mekong river basin", 16 Jun 2026: https://www.nst.com.my/amp/world/region/2026/06/1464576/toxic-time-bomb-threatens-mekong-river-basin
- Nature World News, 24 Nov 2026 (10 species): https://www.natureworldnews.com/articles/74032/20261124/thailand-finds-unsafe-toxin-levels-10-kok-river-species-warns-against-eating-bottom-dwellers.htm
- The Nation 40073734 (31 of 549): https://www.nationthailand.com/news/general/40073734
- The Nation 40073595 (groundwater): https://www.nationthailand.com/news/general/40073595
- The Star, 1 Dec 2026 (four chemicals): https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/01/thailand-curbs-four-mining-chemicals-plans-myanmar-ore-checks ; Pattaya Mail: https://www.pattayamail.com/thailandnews/thailand-restricts-exports-of-four-mining-chemicals-along-myanmar-border-to-curb-river-pollution-573708
- Mongabay, Oct 2026 (Thai companies): https://news.mongabay.com/2026/10/myanmars-polluting-mines-selling-to-china-through-thai-companies/
- Mongabay, 2026 year-end review (exists; date not confirmed): https://news.mongabay.com/2026/12/environmental-crises-gripped-southeast-asias-air-water-and-wildlife-in-2026/
- Asialink (University of Melbourne), citing Global Witness (98%): https://asialink.unimelb.edu.au/diplomacy/insights/myanmar-underbelly-rare-earth-china-dominance/
- Global Witness press release (41,700 t): https://globalwitness.org/en/press-releases/new-investigation-reveals-the-alarming-expansion-of-heavy-rare-earth-mining-in-myanmar-and-the-devastating-cost-for-communities-and-the-environment/
- Anadolu, 26 Nov 2026 (China): https://www.aa.com.tr/en/greenline/pollution/beijing-urges-against-harming-environment-as-thailand-myanmar-hold-river-pollution-talks/1832422 ; Global Times: https://www.globaltimes.cn/page/202611/1375027.shtml
- Yale e360 (Pangwa, Oct 2024): https://e360.yale.edu/features/myanmar-rare-earth-mining
- UNEP LEAP, Trail Smelter case: https://leap.unep.org/en/countries/ca/national-case-law/trail-smelter-case-united-states-v-canada
- RFA, 28 Dec 2018 (the jade-mine image file): https://www.rfa.org/english/news/myanmar/residents-call-for-end-to-mining-activities-12282018154301.html
- SHRF, Kok River mines (Oct 2025): https://shanhumanrights.org/?p=4404
- Chiang Rai Times (UN experts; single source): https://www.chiangraitimes.com/environment/un-halt-myanmar-mining/
- Irrawaddy (Myanmar's 0.05 mg/L limit, from the Bangkok Post): https://www.irrawaddy.com/news/asia/chinese-gold-mining-in-myanmars-shan-state-blamed-for-arsenic-in-kok-river.html

---

# Script stage (31 Dec 2026)

Fact-checking agent · 31 Dec 2026 · input: `SCRIPT-DRAFT.md` and `lines.py` (both 31 Dec 2026), checked against `BRIEF.md`,
`RESEARCH.md` and the research-stage pass above. Model: episode 18's script-stage check.

## Verdict: **FAIL** (script stage). **PASS once S1–S12 are applied word for word.** S13–S15 are recommended (dates, accessibility, labels)

**150 text units checked:**
- 108 documentary lines (narration, `say` form, Burmese, on-screen text, source lines, bar charts, ranges, captions);
- 31 Short lines;
- 9 carousel slides (8, plus the "before" version of slide 6);
- the Facebook post;
- the title, subtitle options and the three thumbnails (one unit).

Results: **133 ✅, 16 ⚠️, 1 ❌.**

**Why FAIL.**
- **One line is wrong as framed (❌, scene 26).** "Different Thai documents list 17, 32 or 33 sites" is not what the sources say. The 17 and
  the 32 come from **one** study (The Nation, 9 Dec 2026: "over 57 riverbank mines", 17 of them linked to murky water, mining confirmed
  at 32), and 17 is a subset linked to turbidity, not a count of mines. Later reports add a fourth figure: Thailand gave China details
  of **50** mines (33 on the Sai, 17 on the Kok; The Nation, 18–19 Dec; AP: "at least 50 mines"). Fix S1.
- **Five narrated lines go beyond their sources without a hedge (⚠️):**
  - scene 38 says the agency found "none" in the tributaries (the source says none above the standard);
  - scene 40's spoken form says "parts of northern Thailand", not "some groundwater", so the audio and the subtitle differ;
  - scene 50's late-December Kok reading could not be found again by any search;
  - scene 79 credits "Thai officials" with the researchers' recommendation;
  - scene 85 says the firms' minerals are "not the rare earths or gold mined along the Kok and the Sai", when Mongabay's list says
    only which minerals it *includes*.
- **Two Shorts fail to stand alone (⚠️).**
  - Short 3's hook says the fingerprints "pointed to another" kind of mine. They pointed **more** to gold; rare earths still match a
    third to a half.
  - Short 2 line 9 sets Myanmar's unpublished tests and well-water arsenic beside the measurements without the documentary's
    caveats ("not published"; "wells, not rivers").
- **Smaller required items:**
  - one Burmese line drops a hedge (Short 3 line 9 loses "special");
  - carousel slide 6 ("before" version) over-generalises SHRF;
  - photo captions name places that aren't confirmed;
  - scene 56's source line names an AFP story that wasn't found.

After the fixes, re-check only the changed lines.

**Mechanical checks.**
- **Sync:** `lines.py` matches the draft tables for all 139 entries (108 + 31): English, `say` and Burmese (compared by script).
- **Sentence marks:** the ။ count equals the English sentence count on every line.
- **Spoken forms:** every line with digits has a `say` form.
- **Numbers:** every figure in every English line appears in its Burmese line (compared by script).
- **One mismatch:** a word-by-word diff of English against `say` finds one difference that is not a number:
  - scene 40: subtitle "some groundwater in northern Thailand"; spoken "**parts of** northern Thailand" (S3).
- **Matches with earlier episodes:**
  - scene 62 matches episode 18's line 74 word for word, including the Burmese;
  - the CTA matches episode 18's scene 106.

**Burmese spot-check (about 50 lines: every number, hedge, quote and attribution).**
- The meaning, numbers and certainty match the English. "About" (လောက်), "according to" (အဆိုအရ), "at least" (အနည်းဆုံး), "so
  far" and "yet" (အခုထိ, သေး), "some" (တချို့), "one report" and "in our view" are all kept.
- **One hedge is lost:** Short 3 line 9 renders "without special controls" as ထိန်းချုပ်မှု မရှိဘဲ ("without controls"); scene 82 has
  the correct အထူး (S9).
- **No invented spellings:**
  - the river names and Thai place names are in Latin letters;
  - တာချီလိတ် is the my.wikipedia form;
  - arsenic (အာဆင်းနစ်) and rare earths (ရှားပါးမြေသတ္တု) follow episodes 18 and 12, as fix 19 allows.
- **For the owner to check (wording, not a fact):**
  - **ကန့်ဓာတ်ပါ သတ္တုရိုင်း** ("sulphide ore"; scenes 36 and 76, Short 3 line 6). It is a descriptive coinage: ကန့် is sulphur and
    သတ္တုရိုင်း is ore. No sourced Burmese term was found, so the owner should approve it or give the term in use.
  - **ငါးခူ** for "catfish" (scene 54). ငါးခူ usually names the walking catfish. The Fisheries list has pangasius, yellow mystus
    and sheatfish, so a general word for catfish may be more exact. This is minor.

**Hooks and the reveal.** Every documentary tease is paid off, and every payoff is true:
- scene 9's "not the story most people had heard" → scenes 76–77;
- scene 25's planted gold → the reveal;
- scene 8's "who is responsible?" → chapter 8's known/suspected/unknown.

The reveal ranges match the sources exactly: Sai 67–68% gold or sulphide vs 32–33% rare earths; Kok 50–61% vs 39–50% (The Nation
40073968 and 40073812; Thai Examiner, 6 Dec). "About two-thirds" and "about half or more" are fair. The 2025 estimate is dated
(scene 74), and "areas, not single mines" follows at once (scene 78).

The exception is Short 3's hook (S7).

**The owner's rule (measured / suspected / uncertain) and balance.**
- No line names a company or person as a polluter.
- No line claims that every mine poisons every river.
- Every cause line is attributed (scenes 6–7, 22, 25, 66–69, 74–79, 89–90).
- Natural arsenic is kept to "wells, not rivers" in the documentary (scenes 40–41).
- Myanmar's unpublished tests are called unpublished in scene 94 and Short 1. There is no false equivalence, except in Short 2 line 9
  (S8).

**Accessibility and fairness.**
- The first sentence has no Myanmar term. "Myanmar, also called Burma" comes at 0:14, and the BLUEPRINT locator line at scene 12.
- These are explained at first mention:
  - Shan State, Tachileik, Kachin State and the United Wa State Army;
  - the coup and the current government (BLUEPRINT wording);
  - WHO, the MRC ("a body of four downstream countries") and the PCD ("Thailand's pollution agency");
  - sulphide ore, Global Witness, AFP and the Stockholm conference.
- **Not explained:**
  - **Mongabay** (first named in scene 49);
  - **UN-Water** (scene 105; episode 18 explained it);
  - "arsenic" is not called a poison until scene 8 and is defined only in scene 29 (3:12).

  None of these is a blocker. S14 gives the wording.
- **The Shorts** each say "Myanmar" with no "also called Burma" (episode 18's Shorts had it; S14).
- **Fairness:**
  - private people are anonymous (the chilli farmer is named "Kob" by Reuters, and the script keeps him unnamed);
  - faces are blurred and there is no disaster imagery;
  - the illness line is hedged.

### Re-check at script lock (searches up to 31 Dec 2026)

| Item | Scene(s) | Finding | Result |
|---|---|---|---|
| Joint sampling at six sites | 97 | Agreed in principle on 25 Nov: 12 sites, six per country; each side samples four points on the Kok and two on the Sai. First round "provisionally" Dec 2026–Jan 2027 (Xinhua, 25 Nov; Pattaya Mail; The Nation 40073968). At Guilin, Anutin thanked Myanmar for supporting sampling at six sites in Myanmar (Nation 40075130; The Star, 28 Dec). **No report that sampling has begun.** | ✅ as worded ("agreed … to sampling"). Don't add "sampling began". |
| No mine confirmed stopped | 98 | No report of a confirmed stoppage. On 18 Dec Yodchanan said some Wa-area mines had stopped, without naming them (Khaosod, 18 Dec). On 12 Dec the Wa upgraded their mining department (Khaosod, 12 Dec), but that is not a stoppage. China's 18 Dec follow-up covers verifying investors and buyers, enforcement and traceability, not a halt (Nation 40074789; Khaosod, 18 Dec). Li Qiang's Guilin readouts (China Daily, 29–30 Dec) don't mention the mines. | ✅ |
| No published mine samples | 91; Short 2 line 8; FB post | None found. The British Geological Survey was invited to help build a mine-by-mine fingerprint (Chiang Rai Times / gsmglobalnews, 2 Dec), and that is still to come. | ✅ "As of the end of 2026" |
| Chemical controls past 31 Jan 2027 | 83 | Still in force. No extension or lapse found. The end date is reported (Bangkok Biznews, via search); the gazetted list may carry no expiry (Nation 40074113; Pattaya Mail; The Star, 1 Dec). | ✅ "reportedly until 31 Jan 2027" stays on screen |
| Head of state | 62 | Min Aung Hlaing is president (Al Jazeera, 23–24 Dec; The Star, 24 and 26 Dec; Nation 40075106). He met Anutin in Guilin on 27 Dec. | ✅ the BLUEPRINT line is current |
| UN-Water 60% | 105 | UN-Water: "Transboundary waters account for 60 per cent of the world's freshwater flows" (unwater.org/node/66). The wording is the one cleared in episode 18 (W05). | ✅ |
| Late-December Kok reading | 50 | **Not confirmed.** Three searches found no Asia Daily item with 0.008 mg/L on 28 Dec, and no second source. Better-sourced evidence for "readings fall as well as rise": Nation 40055086 (2025; the PCD said rain from the remnants of storm Wipha diluted arsenic in the Kok and the Mekong, while every Sai site stayed above the standard); Kok 0.011–0.012 mg/L in the Feb 2026 alert (Nation 40062536). | ⚠️ → S4 |
| China's position on a halt | 95 | Still no Chinese statement backing a halt up to 31 Dec. Yodchanan said only that China "was already aware" of the six-month proposal (Pattaya Mail; Nation 40074789). | ✅ |
| UN experts' halt call (F17) | not used | Still not read in the original. It stays out. | — |

### The 11 "Lines still open"

| # | Line | Result |
|---|---|---|
| 1 | Scene 19: "water for homes, fields, fish and river tourism" | ✅ **Homes:** the Kok is the main raw-water source for the PWA's Chiang Rai branch, which is moving its intake (Nation 40068784; Chiang Rai Times, "Chiang Rai shifts tap water source"). **Fields and fish:** Reuters, 1 Dec 2026 ("farmers and fishermen" pushed off the river; The Star, Financial Express, bdnews24). **Tourism:** The Star/ANN, 12 Apr 2026 (Tha Ton boat-trip trade); Nation 40064984. **The caption fails** ("Chiang Rai province" is not confirmed): S11. |
| 2 | Arsenic science (29, 34–36) | ✅ **Invisible in water:** "tasteless, colorless, and odorless" (NIEHS); "no smell, taste, or color when dissolved in water, even at high levels" (Massachusetts EPHT). **Natural element in rock and soil:** WHO; NIEHS. **Leaching (35):** in-situ leaching pumps chemicals into hillsides, and polluted water can seep into rivers (Mongabay 2025; NPR, 12 Jul 2025; SBS). **Sulphide ores (36):** arsenopyrite (FeAsS) is the most common arsenic mineral in gold ores, and mill tailings keep releasing arsenic (USGS pubs 70027522, Paktunc et al. 2004; USGS Lava Cap and Whitewood Creek studies). |
| 3 | S02, "none in the smaller streams" (38); "That pointed upstream" (39) | ⚠️ **38:** the PCD's April 2025 analysis found arsenic contamination "confined to the Mae Kok River itself, with no contamination detected in tributary streams". Later rounds found the Fang, Korn, Lao and Sruay tributaries "within the prescribed safety standards" (Nation 40049935 and 40050712; Chiang Rai Times, 5th round, Jun 2025). "None" claims more than "none above the standard" (S2). **39** ✅: OPINION, and it matches the agency's own reading. |
| 4 | H01, the chilli farmer (56) | ✅ See below. Source line: S12. |
| 5 | H06, the 600+ march (59) | ✅ See below. |
| 6 | "About 80% back by 9 Nov" (53, on screen) | ✅ The PWA cut supply to the 14 villages to 60% on 5 Nov, and about 80% was back the next day (The Nation 40073283; Chiang Rai Times, "nearly eighty percent"). Normal production resumed on 10 Nov (Nation). So "much of the tap water came back within days" holds. "Taps turned off" (3; Short 1) matches Reuters/AFP and Al Jazeera ("suspended") and the Chiang Rai Times (a 24-hour shutdown of the Mae Sai plant). The Nation's "reduced to 60%" is milder, but the wires' word stands. The plant draws on the **Sai** (Chiang Rai Times: arsenic and turbidity "in the Sai River … halted production at the PWA's Mae Sai branch"), so Short 1 line 5 is ✅. |
| 7 | "17, 32 or 33 sites" (26) | ❌ See the Verdict. S1. |
| 8 | UN-Water 60% (105) | ✅ See the re-check. |
| 9 | "No mine confirmed as stopped" (98) | ✅ See the re-check. |
| 10 | The bar ranges (76–77) | ✅ Sai: gold or sulphide **67–68%**, rare earths **32–33%**. Kok: gold or sulphide **50–61%**, rare earths **39–50%**. Same ranges in The Nation 40073968 and 40073812 (two articles) and the Thai Examiner (6 Dec). Name card: The Nation calls him "Associate Professor Tanapon Phenrat of Thailand Science Research and Innovation"; 2025 sources say Naresuan University. Scene 75's card is ✅, and scene 74 keeps "Naresuan University team" for the 2025 estimate. |
| 11 | The Shorts | Short 1 ✅ (lines 5–6 checked above). Short 2: line 9 ⚠️ (S8). Short 3: line 1 ⚠️ (S7), line 8 ⚠️ (S5), line 9 Burmese ⚠️ (S9), line 3 label (S15). |

### Chapter 5: H01 and H06. **Keep both** (verified)

- **H01, the chilli farmer (56): keep.**
  - **The story:** Reuters, dateline "CHIANG RAI, Thailand, Dec 1", "Farmers shun Thailand's Kok River over toxic pollution". It was
    carried in full by The Star (1 Dec), Internazionale (Reuters feed), Financial Express, bdnews24, Devdiscourse and SRN. NST ran it
    on 2 Dec under the headline "'I don't know how much I've taken in'…".
  - **What it says:** the farmer now relies on "a groundwater well he paid $1,180 to dig", buyers "remain concerned about contamination",
    and his crop fetches 13 baht a kg, down from 120 baht the year before.
  - **A second account:** Khaosod English (3 Dec, "Chiang Rai farmers say river pollution fears are driving down crop prices") reports
    the same price effect independently.
  - **No AFP version was found.** The source line must read "Reuters, 1 Dec 2026" (S12).
  - Reuters names the farmer; the script rightly does not.
- **H06, the march (59): keep.**
  - **Mongabay, 8 Jun 2026:** "Northern Thai residents march for action on polluted rivers. 'This is an emergency'". Reposted by
    Eco-Business and FishBio, which count as the same source.
  - **Independent:** Pattaya Mail ("Chiang Mai–Chiang Rai river march calls for action on toxic water pollution"), Prachatai English
    and BHRRC ("hundreds of locals").
  - **The details:** more than 600 residents, with monks, students and civil-society groups, walked from Tha Ton to Chiang Rai and
    arrived on **5 June**, World Environment Day, after a six-day walk. So "31 May–5 Jun" is ✅.
  - **The distance** is given as about 68 km and as 60 km. The script uses neither, which is right.

### The 23 research-stage fixes

All are applied as the draft's table says. Checked line by line:
- **Fix 1 (the reveal) ✅.**
  - Scenes 74–78, Short 3 lines 4–8 and carousel 6 use the 2026 arsenic shares, date the 2025 estimate, and never say "two rivers, two
    poisons".
  - Rare earths keep their 32–50% (scene 77: "Rare-earth mining matched the rest").
- **Fix 2 ✅.** Trail Smelter (99–100) and Stockholm (101) are separate sentences and separate cards. Scene 100 is the fix's wording,
  and the on-screen extract is the award's own text. Only scene 102 is OPINION.
- **Fix 3 ✅.**
  - "does not have full control" (63, Reuters, 29 Dec);
  - "does not fully control" (69, 102).
- **Fixes 4–13 ✅.** Specifically:
  - no "lost access", "drank" or "30 December investigation" anywhere (searched);
  - "late December 2026, in Guilin" with "27–28 Dec 2026" on screen;
  - "toxins above safety limits";
  - "controls", not a ban;
  - no chemical share by country;
  - "heavy rare-earth oxides … according to Global Witness";
  - no "highly concerned".
- **No unattributed cause claims ✅.** The only unhedged causal wording is the WHO's health line (30) and the 1941 ruling (100).
- **The Thai firms are kept apart from the Kok and Sai mines ✅ in intent,** but scene 85 now asserts more than Mongabay found (S6).
- **Fixes 14–23 ✅.**
  - Fix 21's optional lines stay out.
  - Fix 23's items are re-checked above.

### Flagged lines

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| SC1 | 26 | "Even the number of mines is uncertain. Different Thai documents list 17, 32 or 33 sites." | ❌ | Nation 40074431 (9 Dec): over 57 mines; 17 linked to murky water; 32 confirmed by the Department of Primary Industries and Mines. Nature World News, 11 Dec (via Pattaya Mail). Nation 40074789 and 40074817 (18–19 Dec): 50 mines (33 Sai + 17 Kok). AP (ABC News): "at least 50 mines". Reuters, 29 Dec: 33 | **S1** |
| SC2 | 38 | "…reported arsenic in the main river, but none in the smaller streams" | ⚠️ overstated | PCD Apr 2025 via Nation 40049935 ("no contamination detected in tributary streams"); Nation 40050712; Chiang Rai Times, Jun 2025 (tributaries "within … standards") | **S2** |
| SC3 | 40 (`say`) | Spoken: "occurs naturally in parts of northern Thailand" | ⚠️ audio ≠ subtitle; drops "groundwater" (fix 17) | Nation 40073595; Chiang Rai Times (groundwater only) | **S3** |
| SC4 | 50 (and on screen) | "In late December 2026, one report even put the Kok just below the limit" (0.008 mg/L, 28 Dec, Asia Daily) | ⚠️ single source; not found again | No second source. Better-sourced seasonal evidence: Nation 40055086 (PCD, 2025: rain diluted arsenic in the Kok and Mekong, Sai still above at every site); Nation 40062536 (Kok 0.011–0.012, Feb 2026) | **S4** |
| SC5 | 79; Short 3 line 8 | "Thai officials have named two gold-mining areas as their first priority for inspection" | ⚠️ wrong speaker | Nation 40073968 and 40073812: the **researchers** recommended joint sampling and better imagery, "with the two gold-mining areas first in line for inspection". Later, officials named **five** priority mines (Nation 40074817; Pattaya Mail; Khaosod, 18 Dec) | **S5** |
| SC6 | 85 (and on screen "separate trade") | "These were other minerals… not the rare earths or gold mined along the Kok and the Sai" | ⚠️ beyond the source | Mongabay, Oct 2026 (the minerals "include" antimony, tungsten, copper, lead, manganese and tin; importers "often do not know" which mines supply them; the data may be incomplete); ASEAN Now; ua.news | **S6** |
| SC7 | Short 3 line 1 (and the on-screen hook) | "Most people blamed one kind of mine. The chemical fingerprints pointed to another." | ⚠️ the hook overstates the reveal | Nation 40073968 (Kok: rare earths 39–50%); "most people" is unsupported | **S7** |
| SC8 | Short 2 line 9 | Well-water arsenic and Myanmar's tests, set beside the measurements without caveats | ⚠️ false-equivalence risk in a standalone Short | Scene 94 and Short 1 line 9 (data unpublished); fix 17 | **S8** |
| SC9 | Short 3 line 9 (Burmese) | "without special controls" → ထိန်းချုပ်မှု မရှိဘဲ ("without controls") | ⚠️ the hedge is lost | Nation 40074123 (controls, not a ban) | **S9** |
| SC10 | Carousel 6 ("before") | "The hills are under shared control… No one has published samples from the mines themselves." | ⚠️ over-generalised; undated | SHRF: the Mong Yawn area (some mining land on the Kok); F08 ("as of the end of 2026") | **S10** |
| SC11 | 4, 19, 42, 48, 54 (captions) | Places stated for photos whose place isn't confirmed. riverbank_boat: "Chiang Rai province", but the screenshot only shows fm91 "ประมงเชียง…" (could be Chiang Rai, Chiang Mai or Chiang Saen) | ⚠️ owner rule (BRIEF, 31 Dec) | BRIEF photo table; P05, P07 | **S11** |
| SC12 | 56 (on screen) | Source line "Reuters, 2 Dec 2026; AFP, 1 Dec 2026" | Narration ✅; source line ⚠️ | Reuters, Chiang Rai dateline 1 Dec (The Star; Internazionale; Financial Express; bdnews24). No AFP version found | **S12** |
| SC13 | 48; 54 | "In April 2026, Thai tests found…" (the sampling was in March); "In November 2026, … tested" (results announced on 23 Nov; sampling date not given) | ✅ (date precision) | AFP via The Star and NST (PCD announcement, April); MGR Online and Mongabay (March sampling near Sop Ruak); Nation/ANN (23 Nov meeting) | **S13** (recommended) |

### Everything else ✅ (grouped)

| # | Lines | Claims | Independent source | Fix |
|---|---|---|---|---|
| G1 | 1–3, 5–11 | Millions depend on rivers that begin in another country (the Mekong; episode 18); "linked to" hook; taps off in 14 villages, Nov 2026; about 30× in the river water at the plant (Nation: raw water up to 28×; AJ/Reuters 30×); 20,000+ households (government; Chiang Rai Times: 23,000); 33 suspected sites; Myanmar's "national limits"; the fingerprint tease (Nov 2026); the method promise | Al Jazeera, 18 Nov; Reuters/AFP; Nation 40073283; Chiang Rai Times; Reuters, 29 Dec; Nation 40074099 | S14(a) optional |
| G2 | 12–18, 20–25, 27–28 | BLUEPRINT locator; the Golden Triangle; three rivers rise in Shan State; the Kok through Chiang Mai and Chiang Rai; the Sai is the border at Tachileik–Mae Sai; Sai → Ruak → Mekong; cloudy Kok in spring 2025; both kinds of mining reported; rare-earth magnets; Reuters' dozen-plus leaching pools (images by Feb 2025) and "could not independently identify" the owners; gold per Thai officials and local reports | W-KOK, W-SAI, W-RUAK (and ep16 G01); Nation 40049935; Reuters Jun 2025 (Yahoo, Mining.com); SHRF; Nation 40073968 ("two gold-mining areas") | — |
| G3 | 29–37, 39, 41 | Arsenic science; WHO health effects and "at least 140 million … at least 70 countries"; 0.01 mg/L, provisional, the Thai standard; river ≠ drinking water; both mining types can release arsenic; leaching; sulphide ores; spring-2025 arsenic and lead; OPINION lines | WHO fact sheet; NIEHS; USGS 70027522; Nation 40050712; Thaiger | — |
| G4 | 43–47, 49, 51 | MRC, 3 Jun 2025, 4 of 5, up to 0.025; PCD Mar 2026 (Kok 4 points 0.013–0.016, Sai all points, Mekong 2, Ruak within); Ruak above in Aug 2026; Kok typically up to about 5×, peak about 13× (attributed); Sai about 25–30× in Nov 2026; "first such finding" per Mongabay and AFP | Laotian Times; Irrawaddy; Nation 40064048; Reuters 1 Dec; Nation 40074431; Al Jazeera; Mongabay May 2026; AFP 16 Jun 2026 | — |
| G5 | 52–53, 55, 57–60 | Supply mostly back within days and trucks (see open line 6); avoid bottom-dwellers; 31 of 549, 6,269 screened in 338 villages; exposure not established, no illness linked so far | Nation 40073283, 40073734, 40073840; Reuters (Dec: 31 people, 24 near the river); Nature World News | — |
| G6 | 61–70 | Coup and civil war; current government (BLUEPRINT); Reuters "does not have full control over swathes of territory"; the Kachin boom after the coup (Mongabay; Global Witness: sites up more than 40% 2021–23; Crisis Group); fighting closed Pangwa in late 2024 and mining moved into Shan State; SHRF shared control; UWSA the largest non-state armed group; Reuters, four people familiar; "does not fully control" | Reuters 29 Dec; Yale e360; Frontier Myanmar; Crisis Group; USIP; Frontier ("25,000 soldiers"); PRIO | S15 (scene 67 source line) |
| G7 | 71–78, 80–84, 86 | 98% (Global Witness); "the story most people heard" (OPINION); the 2025 estimate; the 2026 fingerprints (ranges ✅); areas, not single mines; gold destination unknown; Thailand in the chain (Mongabay's own headline: "Myanmar's polluting mines selling to China through Thai companies"); four chemicals, 15 districts, from 30 Nov; 50+ Thai-registered importers, mostly re-exported to China via Laem Chabang; an importer who gets no information about the mines | Asialink; GW press release; SBS; Nation 40073968, 40073812; Nation 40074113; The Star 1 Dec; Pattaya Mail; Mongabay Oct 2026; ASEAN Now | S15 (scene 72 label) |
| G8 | 87–108 | Known / suspected / unknown; the MRC 2026 quote; the Aug 2026 three-year ToR; the dropped clause (Mongabay, single, attributed); Myanmar 2022–26 within national limits, unpublished; China's quote, experts, no position on a halt; Guilin, 33 sites, suspension requested; joint review, six sites, no halt; 1941 Trail Smelter (smoke, US–Canada, by agreement); 1972 Stockholm Principle 21; OPINION lines; UN-Water 60%; the owner's question; CTA; watch next | Nation 40075130, 40075174; The Star 28 Dec; Reuters 29 Dec; Anadolu; Global Times; UNEP LEAP; UN-Water | S14(c), S15 (scene 105 label) |
| G9 | Shorts (other lines); carousel 1–5, 6 (after), 7, 8; FB post; title; thumbnails | As the documentary lines they reuse. Short 1 line 5: the Mae Sai plant draws on the Sai ✅. Short 1 line 6 ✅. Short 2 line 4: "up to about 30 times … in the Sai" ✅ (NANOTEC 0.30 mg/L; waterworks 30×). Subtitle "How Mines in Myanmar Are Linked to Arsenic in Thailand's Rivers" ✅. "WHOSE ARSENIC?", "TAPS TURNED OFF", "ACROSS THE BORDER" ✅. The YouTube title's question is answered with evidence levels ✅ | As above | S14(d) optional ("also called Burma") |

### Evidence tags

Every line's tag was checked against its evidence. All match, except these four (label-only fixes, S15):
- **Scene 72** (98%, spoken "according to Global Witness"): ESTIMATE → **ATTRIBUTED · ESTIMATE**. This follows episode 18's precedent
  (SC10/S6 there).
- **Scene 105** (60%, spoken "according to UN-Water"): ESTIMATE → **ATTRIBUTED · ESTIMATE**.
- **Short 3 line 3** is tagged ATTRIBUTED, but the words state "Upstream there are two kinds of mines" with no attribution, and "two
  kinds" excludes the other critical minerals Mongabay lists. Reword it (S15) rather than retag.
- **Scene 26's tag** becomes **UNCERTAIN · ATTRIBUTED** with S1.

Acceptable as they stand:
- **Scene 65** says "reports say" under ESTABLISHED: the sequence has several independent sources (Yale e360, Crisis Group, Frontier).
- **Scene 81** ("Thailand was also part of the chain", ESTABLISHED) is supported by scenes 82–84 and by Mongabay's own framing.

### Photos (owner rules: example labels, no stock, light face blur)

- **What is right:**
  - no stock image is used (`river_aerial_dusk.png` and the two deleted stock files stay out);
  - `open_pit_mine.png` is dropped;
  - the Kachin photo appears once (scene 64), with the owner's "Example image … (not in the Kok basin)" caption, away from the Kok
    and Sai maps;
  - faces are lightly blurred on all five people photos.
- **What is not:**
  - **Five captions state places the source doesn't confirm, and carry no "Example image" label.** Under the owner's 31 Dec rule
    ("photos whose exact place isn't confirmed carry an on-screen Example image label"), they need it: S11.
  - Two of them sit directly beside specific measurements, where an unlabelled photo implies it shows that test:
    - `sampling_boat.png` in scene 4 (the Mae Sai plant);
    - `fishers_boat.png` in scene 54 (the Kok fisheries results).
- **Carry-overs, not script blockers:**
  - licences are unknown for every screenshot (§4, P05);
  - the full site names for `confluence_aerial.png` and `sediment_sampling.png`;
  - the description's "Some photos are examples only…" line.

### Exact replacement lines

Phrase widths were measured with `draft_tools/measure.py` (PIL, 125 px Noto Sans Myanmar Bold; Latin runs at Inter Bold).
**Every phrase is 2,000 px or less (the widest is 1,912 px).** The ။ count matches the English sentence count in every replacement.

**S1. Scene 26 (required; ❌ → fix)**
- EN: Even the number of mines is not settled. Thai figures range from 32 confirmed mining sites to 50 mines that Thailand wants
  examined.
- say: Even the number of mines is not settled. Thai figures range from thirty-two confirmed mining sites to fifty mines that
  Thailand wants examined.
- MY: `သတ္တုတွင်း | အရေအတွက်တောင် | မသေချာသေးပါဘူး။ | ထိုင်း ကိန်းဂဏန်းတွေက | အတည်ပြုထားတဲ့ | သတ္တုတွင်း နေရာ ၃၂ ခုကနေ | ထိုင်းက | စစ်ဆေးစေချင်တဲ့ | သတ္တုတွင်း ၅၀ အထိ | ရှိပါတယ်။`
  (max 1,519 px)
- On screen: three cards:
  - **32** · mining confirmed (Thai government study, via The Nation, 9 Dec 2026);
  - **33** · suspected sites in the report to Myanmar and China (Reuters, 29 Dec 2026);
  - **50** · mines Thailand wants examined (The Nation, 18–19 Dec 2026; AP).
- Tag: **UNCERTAIN · ATTRIBUTED**. No "17" card.

**S2. Scene 38 (required)**
- EN: Weeks later, Thailand's pollution agency found arsenic above the limit in the main river, but not in the smaller streams that
  feed it.
- MY: `ရက်သတ္တပတ် အနည်းငယ် | အကြာမှာ | ထိုင်းရဲ့ | ညစ်ညမ်းမှု ထိန်းချုပ်ရေး | ဌာနက | မြစ်မကြီးထဲမှာ | ကန့်သတ်ချက်ထက် ကျော်တဲ့ | အာဆင်းနစ်ကို တွေ့ပေမဲ့ | သူ့ထဲ စီးဝင်တဲ့ | ချောင်းငယ်တွေမှာ | မတွေ့ခဲ့ပါဘူး။`
  (max 1,508 px)
- On screen: **Main river: above the limit · side streams: within it**. Source line: PCD, April 2025, via The Nation (13 May
  2025).

**S3. Scene 40, `say` only (required)**
- say: But arsenic also occurs naturally in some groundwater in northern Thailand. In twenty twenty-six, nine of one hundred and
  thirty-three groundwater samples there were above the limit, and officials believe that arsenic came from the rock itself.
- The English and Burmese are unchanged.

**S4. Scene 50 (required; replaces the unconfirmed 28 Dec reading)**
- EN: Readings rise and fall with rain and mud. In mid-2025, after heavy rain, Thailand's pollution agency found less arsenic in the
  Kok, while the Sai stayed above the limit.
- say: Readings rise and fall with rain and mud. In mid twenty twenty-five, after heavy rain, Thailand's pollution agency found less
  arsenic in the Kok, while the Sai stayed above the limit.
- MY: `တိုင်းတာချက်တွေဟာ | မိုးရေနဲ့ ရွှံ့နုန်းအလိုက် | တက်လိုက် ကျလိုက် | ဖြစ်ပါတယ်။ | ၂၀၂၅ အလယ်မှာ | မိုးသည်းထန်ပြီးနောက် | ထိုင်း ညစ်ညမ်းမှု | ထိန်းချုပ်ရေး ဌာနက | Kok မြစ်မှာ | အာဆင်းနစ် လျော့နည်းလာတာ | တွေ့ခဲ့ပေမဲ့ | Sai မြစ်ကတော့ | ကန့်သတ်ချက်ထက် | ကျော်နေဆဲ ဖြစ်ပါတယ်။`
  (max 1,578 px)
- On screen:
  - UNCERTAIN tag;
  - the Kok line dips after rain while the Sai line stays above 1× (schematic; no invented values);
  - source line: "Thai Pollution Control Department, via The Nation, 2025 (rain from the remnants of storm Wipha)";
  - **delete the 0.008 mg/L · 28 Dec 2026 point;**
  - keep "Never 'safe now'".
- **Alternative:** keep the original line only if the Asia Daily item is opened and a second source for the 28 Dec reading is found.
- Also update the optional-cuts row for scene 50.

**S5. Scene 79 and Short 3 line 8 (required)**
- **Scene 79:**
  - EN: Even so, the researchers recommended inspecting two gold-mining areas first.
  - MY: `ဒါပေမဲ့လည်း | သုတေသီတွေက | ရွှေတူးဖော်ရာ | ဒေသ နှစ်ခုကို | ပထမဆုံး | စစ်ဆေးဖို့ | အကြံပြုခဲ့ပါတယ်။` (max 1,035 px)
  - On screen: **2 gold-mining areas · first in line for inspection (researchers' recommendation)**; two shaded areas, no pins, no
    names. ATTRIBUTED. Source line: The Nation, Nov 2026.
- **Short 3, line 8:**
  - EN: These are estimates for areas, not proof against any single mine. The researchers recommended inspecting two gold-mining
    areas first.
  - MY: `ဒါတွေဟာ ဒေသအလိုက် | ခန့်မှန်းချက်တွေပါ၊ | ဘယ် သတ္တုတွင်းကိုမှ | စွပ်စွဲတဲ့ သက်သေ မဟုတ်ပါဘူး။ | သုတေသီတွေက | ရွှေတူးဖော်ရာ ဒေသ နှစ်ခုကို | ပထမဆုံး စစ်ဆေးဖို့ | အကြံပြုခဲ့တယ်။`
    (max 1,705 px)

**S6. Scene 85 (required)**
- EN: The minerals Mongabay named were others, such as tin, tungsten and antimony, not rare earths or gold.
- MY: `Mongabay က | ဖော်ပြတဲ့ သတ္တုတွေကတော့ | ရှားပါးမြေသတ္တု ဒါမှမဟုတ် | ရွှေ မဟုတ်ဘဲ | သံဖြူ၊ | tungsten နဲ့ antimony လို | တခြား သတ္တုတွေပါ။`
  (max 1,700 px)
- On screen: keep Mongabay's six-mineral list. Replace "separate trade" with **"Not shown to come from the Kok or Sai mines"**.
  ATTRIBUTED.
- Update "In ten lines" item 6 and "The reveal" twist paragraph to match.

**S7. Short 3, line 1 and the on-screen hook (required)**
- EN: Most early reports blamed one kind of mine. The latest chemical fingerprints pointed more to another.
- MY: `အစောပိုင်း သတင်း အများစုက | သတ္တုတွင်း တစ်မျိုးကို | အပြစ်တင်ခဲ့ကြတယ်။ | နောက်ဆုံး ဓာတုဗေဒ လက်ဗွေရာက | တခြား တစ်မျိုးကို | ပိုပြီး ညွှန်ပြတယ်။`
  (max 1,838 px)
- On screen at 0 s: **Blamed *one* kind of mine. Fingerprints pointed *more* to another.**
- Update the "Hook options" list.

**S8. Short 2, line 9 (required)**
- EN: Arsenic also occurs naturally in some northern Thai well water. And Myanmar says its own tests were within its national limits,
  but has not published them.
- MY: `ထိုင်း မြောက်ပိုင်းက | ရေတွင်း တချို့မှာ | အာဆင်းနစ် သဘာဝအတိုင်း ရှိတယ်။ | မြန်မာကလည်း | ကိုယ်ပိုင် စမ်းသပ်မှုတွေဟာ | ကန့်သတ်ချက်အတွင်း ရှိတယ်လို့ | ဆိုပေမဲ့ | မထုတ်ပြန်ရသေးပါဘူး။`
  (max 1,912 px)
- Tag: UNCERTAIN · DISPUTED (unchanged). About 1 s longer.

**S9. Short 3, line 9, Burmese only (required)**
- MY: `ထိုင်းကလည်း | ကွင်းဆက်ထဲမှာ ပါခဲ့တယ်။ | ၂၀၂၆ နိုဝင်ဘာ ၃၀ အထိ | ရှားပါးမြေသတ္တု ထုတ်ရာမှာ သုံးတဲ့ | ဓာတုပစ္စည်း လေးမျိုးကို | ထိုင်း နယ်စပ် မြို့နယ်တွေကနေ | အထူး ထိန်းချုပ်မှု မရှိဘဲ | ပို့နိုင်ခဲ့တယ်။`
  (max 1,833 px)

**S10. Carousel slide 6, "before" version (required)**
- Body: Some mining land on the Kok is under shared control, according to a Shan human rights group. At the end of 2026, no one had
  published samples from the mines themselves.
- Tag: ATTRIBUTED · UNCERTAIN (unchanged).

**S11. Photo captions (required; owner rule)**
Add the burned-in **Example image** label, and make the place generic unless the source page confirms it:

| Scene | File | Caption |
|---|---|---|
| 4 | `sampling_boat.png` | "Example image: officials sampling river water · Photo via Thai PBS" |
| 19 | `riverbank_boat.png` | "Example image: a fishing boat on a flooded river, northern Thailand · Photo via fm91". Drop "Chiang Rai province" unless the fm91 page says so |
| 42 | `officials_sampling.png` | "Example image: Thai water officials taking samples · Photo via the Thai Department of Water Resources" |
| 48 | `sediment_sampling.png` | "Example image: researchers sampling riverbed mud · Photo via <agency>" |
| 54 | `fishers_boat.png` | "Example image: fishers on a river in Thailand · Photo via <agency>" |

- Faces: light blur, as planned.
- Mirror the captions in the photo table.

**S12. Scene 56, source line (required, on screen only)**
- Source line: "Reuters, 1 Dec 2026". Drop "AFP, 1 Dec 2026".
- **Optional, for precision:** the narration may say "told the news agency Reuters" in place of "told reporters".
  - MY phrase: `Reuters သတင်းဌာနကို` in place of `သတင်းထောက်တွေကို`. The full line was measured at max 1,862 px.
- The farmer stays unnamed.

**S13. Dates (recommended)**
- **Scene 48:**
  - EN: Rivers carry mud as well as water. In April 2026, Thailand's pollution agency reported arsenic in the mud of the Mekong near
    Chiang Saen. At its highest, it was about nine times the level considered dangerous for river life.
  - say: … In April twenty twenty-six, Thailand's pollution agency reported arsenic … (rest unchanged).
  - MY: `မြစ်တွေဟာ | ရေတင်မကဘဲ | ရွှံ့နုန်းကိုပါ | သယ်ဆောင်ပါတယ်။ | ၂၀၂၆ ဧပြီမှာ | ထိုင်း ညစ်ညမ်းမှု | ထိန်းချုပ်ရေး ဌာနက | Chiang Saen အနီး | မဲခေါင်မြစ်ရဲ့ | ရွှံ့နုန်းထဲမှာ | အာဆင်းနစ် တွေ့ရှိကြောင်း | ဖော်ပြခဲ့ပါတယ်။ | အမြင့်ဆုံးမှာ | မြစ်နေ သတ္တဝါတွေအတွက် | အန္တရာယ်ရှိတယ်လို့ | သတ်မှတ်ထားတဲ့ အဆင့်ရဲ့ | ၉ ဆလောက် | ရှိခဲ့ပါတယ်။`
    (max 1,424 px)
  - On screen: "sampled Mar 2026 · reported Apr 2026".
- **Scene 54, first sentence:**
  - EN: In November 2026, Thailand's fisheries department reported tests on river animals from the Kok. (The second sentence is
    unchanged.)
  - MY: `၂၀၂၆ နိုဝင်ဘာမှာ | ထိုင်း ရေလုပ်ငန်း ဦးစီးဌာနက | Kok မြစ်က | ရေနေ သတ္တဝါတွေကို | စမ်းသပ်ခဲ့တဲ့ | ရလဒ်တွေကို | ထုတ်ပြန်ခဲ့ပါတယ်။ | ပုစွန်၊ ခရု၊ ယောက်သွားနဲ့ | ငါးခူ တချို့လို | မြစ်ကြမ်းပြင်မှာ နေတဲ့ | ဆယ်မျိုးမှာ | ဘေးကင်းရေး | ကန့်သတ်ချက်ထက် ကျော်တဲ့ | အဆိပ်အတောက်တွေ | တွေ့ခဲ့ပါတယ်။`
    (max 1,535 px)

**S14. Accessibility (recommended)**
- **(a) Scene 2:**
  - EN: …is linked to arsenic, a poison, in the water flowing toward your home?
  - MY: `ကမ္ဘာက လိုအပ်နေတဲ့ | သတ္တုတွေကို | တူးဖော်တာဟာ | သင့်အိမ်ဆီ | စီးလာနေတဲ့ ရေထဲက | အဆိပ်တစ်မျိုး ဖြစ်တဲ့ | အာဆင်းနစ်နဲ့ | ဆက်စပ်နေတယ် ဆိုရင် | ဘာဖြစ်မလဲ။`
    (max 1,220 px)
- **(b) Scene 49:**
  - EN: Mongabay, an environmental news site, and the news agency AFP reported it was the first such finding in Thailand's stretch of
    the Mekong.
  - MY: `ထိုင်းဘက်က | မဲခေါင်မြစ် အပိုင်းမှာ | ဒီလို တွေ့ရတာ | ပထမဆုံး အကြိမ်လို့ | ပတ်ဝန်းကျင် သတင်းဆိုက် | Mongabay နဲ့ | သတင်းဌာန AFP က | ဖော်ပြခဲ့ပါတယ်။`
    (max 1,410 px)
- **(c) Scene 105:**
  - EN: And about 60% of the world's fresh water flows through river basins shared by two or more countries, according to UN-Water,
    which coordinates the United Nations' work on water. So this question is not only Thailand's.
  - MY: `ကုလသမဂ္ဂရဲ့ | ရေဆိုင်ရာ လုပ်ငန်းတွေကို | ညှိနှိုင်းပေးတဲ့ | UN Water ရဲ့ အဆိုအရ | ကမ္ဘာ့ ရေချိုရဲ့ | ၆၀ ရာခိုင်နှုန်းလောက်ဟာ | နိုင်ငံ နှစ်ခု ဒါမှမဟုတ် | ဒီထက်ပိုပြီး | မျှဝေထားတဲ့ | မြစ်ဝှမ်းတွေကို | ဖြတ်စီးပါတယ်။ | ဒါကြောင့် | ဒီမေးခွန်းဟာ | ထိုင်းရဲ့ မေးခွန်း | သက်သက် မဟုတ်ပါဘူး။`
    (max 1,379 px; the phrases are episode 18's)
- **(d) "Also called Burma" in each Short's first mention of Myanmar.** Episode 18's Shorts did this.
  - **Short 1, line 2:**
    - EN: It happened in November 2026 in Mae Sai, a town in northern Thailand, on the border with Myanmar, also called Burma.
    - MY: `၂၀၂၆ နိုဝင်ဘာမှာ | ဗမာပြည်လို့လည်း ခေါ်တဲ့ | မြန်မာနဲ့ နယ်စပ်ချင်း ထိစပ်နေတဲ့ | ထိုင်း မြောက်ပိုင်းက | Mae Sai မြို့မှာ | ဖြစ်ခဲ့တာပါ။`
      (max 1,713 px)
  - **Short 2, line 2:**
    - EN: Three small rivers, the Kok, the Sai and the Ruak, flow from Shan State in Myanmar, also called Burma, into northern
      Thailand and the Mekong.
    - MY: `Kok၊ Sai နဲ့ Ruak ဆိုတဲ့ | မြစ်ငယ် သုံးစင်းဟာ | ဗမာပြည်လို့လည်း ခေါ်တဲ့ | မြန်မာရဲ့ ရှမ်းပြည်နယ်ကနေ | ထိုင်း မြောက်ပိုင်းနဲ့ | မဲခေါင်ထဲ စီးဝင်ပါတယ်။`
      (max 1,625 px)
  - **Short 3, line 2:**
    - EN: Since 2025, Thai tests have found arsenic above the limit in rivers flowing from Shan State in Myanmar, also called Burma,
      into northern Thailand.
    - MY: `၂၀၂၅ ကစပြီး | ဗမာပြည်လို့လည်း ခေါ်တဲ့ | မြန်မာရဲ့ ရှမ်းပြည်နယ်ကနေ | ထိုင်း မြောက်ပိုင်းကို | စီးဝင်တဲ့ မြစ်တွေမှာ | ကန့်သတ်ချက် ကျော်တဲ့ | အာဆင်းနစ်ကို | ထိုင်း စမ်းသပ်မှုတွေက | တွေ့ခဲ့တယ်။`
      (max 1,471 px)
- The `say` forms follow the English (Short 3 line 2: "Since twenty twenty-five, …"). Each adds about 1 s.

**S15. Labels and source lines (recommended)**
- Scene 72: ESTIMATE → **ATTRIBUTED · ESTIMATE**.
- Scene 105: ESTIMATE → **ATTRIBUTED · ESTIMATE**.
- Scene 67: source line "USIP; Frontier Myanmar", not "episode 16 (P09–P10)".
- **Short 3, line 3:**
  - EN: Reports point to two kinds of mines upstream: rare earths, used in magnets for electric cars and wind turbines, and gold.
  - MY: `မြစ်ညာမှာ | သတ္တုတွင်း နှစ်မျိုး ရှိတယ်လို့ | သတင်းတွေက ဆိုတယ်၊ | လျှပ်စစ်ကားနဲ့ လေရဟတ် | သံလိုက်တွေမှာ သုံးတဲ့ | ရှားပါးမြေသတ္တုနဲ့ | ရွှေ ပါ။`
    (max 1,544 px)

### Script-stage counts

| | ✅ | ⚠️ | ❌ | Units |
|---|---|---|---|---|
| Documentary (108 lines) | 96 | 11 (38, 40, 50, 79, 85; on screen only: 4, 19, 42, 48, 54, 56) | 1 (26) | 108 |
| Shorts (31 lines) | 27 | 4 (S2-9, S3-1, S3-8, S3-9) | 0 | 31 |
| Carousel (9, including the "before" slide 6), FB post (1), title and thumbnails (1) | 10 | 1 (carousel 6 "before") | 0 | 11 |
| **Total** | **133** | **16** | **1** | **150** |

- Lines whose only fix is recommended (S13–S15: scenes 2, 49, 67, 72, 105; Short 1–3 line 2; Short 3 line 3) count as ✅.
- Scene 48 counts as ⚠️ once, for its caption (S11). Its date (S13) is recommended.

**FAIL** until S1–S12 are applied. Then re-check only the changed lines and the on-screen items, and the script is cleared for
production. Re-check the current-government line and the scene 91, 97 and 98 status lines if publication slips into 2027.

#### Sources added at this stage (all via search summaries; no page, book, thesis or PDF opened)
- Mae Sai supply and source river:
  - The Nation 40073283: https://www.nationthailand.com/news/general/40073283
  - Chiang Rai Times: https://www.chiangraitimes.com/chiang-rai/arsenic-mae-sai-water ·
    https://www.chiangraitimes.com/chiang-rai/mae-sai-water-restored/
  - The Nation 40073611: https://www.nationthailand.com/news/general/40073611
- S02 / tributaries:
  - https://www.nationthailand.com/news/general/40049935
  - https://www.nationthailand.com/news/general/40050712
  - https://www.chiangraitimes.com/chiang-rai/kok-river-arsenic/
- H01:
  - Reuters via The Star: https://www.thestar.com.my/news/world/2026/12/01/farmers-shun-thailand039s-kok-river-over-toxic-pollution
  - Internazionale (Reuters feed): https://www.internazionale.it/ultime-notizie-reuters/2026/12/01/farmers-shun-thailand-s-kok-river-over-toxic-pollution
  - Khaosod, 3 Dec: https://www.khaosodenglish.com/news/environment/2026/12/03/chiang-rai-farmers-say-river-pollution-fears-are-driving-down-crop-prices/amp/
- H06:
  - Mongabay: https://news.mongabay.com/2026/06/northern-thai-residents-march-for-action-on-polluted-rivers-this-is-an-emergency/
  - Pattaya Mail: https://www.pattayamail.com/?p=552239
  - Prachatai: https://prachataienglish.com/node/11994
  - BHRRC: https://www.business-humanrights.org/en/latest-news/thailand-hundreds-of-locals-protest-cross-border-impact-of-gold-mines-in-myanmar-key-miners-reportedly-chinese
- Fingerprints and the priority areas:
  - https://www.nationthailand.com/news/asean/40073968
  - https://www.nationthailand.com/news/40073812
- Mine counts:
  - https://www.nationthailand.com/news/40074431
  - https://www.natureworldnews.com/articles/74369/20261211/thailand-traces-owners-myanmar-mines-it-links-polluted-border-rivers.htm
  - https://www.nationthailand.com/news/general/40074789
  - https://www.nationthailand.com/news/general/40074817
  - https://www.pattayamail.com/thailandnews/thailand-asks-china-to-investigate-five-myanmar-mines-linked-to-river-pollution-575602
  - AP via ABC News: https://abcnews.com/International/wireStory/thailand-acts-curb-toxic-runoff-rare-earth-mines-139161750
- Seasons:
  - https://www.nationthailand.com/news/general/40055086
  - https://www.nationthailand.com/news/general/40062536
  - https://www.nationthailand.com/health-wellness/40064048
- Sediment timing:
  - https://en.mgronline.com/society/shocking-kok-river-sediment-found-contaminated-with-arsenic-lead-and-chromium-ex/
  - https://www.thestar.com.my/aseanplus/aseanplus-news/2026/06/16/toxic-039time-bomb039-threatens-mekong-river-basin
- Fisheries:
  - https://asianews.network/?p=316697
  - https://www.natureworldnews.com/articles/74032/20261124/thailand-finds-unsafe-toxin-levels-10-kok-river-species-warns-against-eating-bottom-dwellers.htm
- Mongabay's Thai importers:
  - https://news.mongabay.com/2026/10/myanmars-polluting-mines-selling-to-china-through-thai-companies/
  - https://aseannow.com/thailand-news/thai-firms-import-myanmar-minerals-amid-river-pollution-r4035/
- Joint sampling and diplomacy:
  - Xinhua: https://english.news.cn/asiapacific/20261125/1377013fdfc2436a8956b8dc898be116/c.html
  - https://www.pattayamail.com/thailandnews/thailand-and-myanmar-agree-joint-river-pollution-monitoring-plan-for-kok-and-sai-573156
  - https://www.nationthailand.com/news/general/40075130
  - https://www.nationthailand.com/news/asean/40075174
  - https://www.khaosodenglish.com/politics/2026/12/18/china-agrees-to-review-thai-proposals-on-polluting-mines-in-myanmars-shan-state/
  - https://khaosodenglish.com/politics/2026/12/12/wa-upgrades-mining-oversight-amid-thai-pressure-over-arsenic-contamination
  - https://www.chiangraitimes.com/thailand-news/thailand-uk-kok-river-arsenic/
- Chemical controls:
  - https://www.nationthailand.com/news/40074113
  - https://www.pattayamail.com/thailandnews/thailand-restricts-exports-of-four-mining-chemicals-along-myanmar-border-to-curb-river-pollution-573708
- Head of state:
  - https://www.aljazeera.com/news/2026/12/24/myanmar-to-pause-offensives-over-christmas-as-air-strikes-continue
  - https://www.nationthailand.com/news/world/40075106
- Arsenic science:
  - https://www.niehs.nih.gov/health/topics/agents/arsenic
  - https://www.mass.gov/info-details/ma-epht-arsenic
  - https://pubs.usgs.gov/publication/70027522
  - https://www.usgs.gov/publications/arsenic-species-weathering-mine-tailings-and-biogenic-solids-lava-cap-mine-superfund
- Kachin boom:
  - https://e360.yale.edu/features/myanmar-rare-earth-mining
  - https://crisisgroup.org/visual-explainers/critical-minerals-myanmar/rare-earths/
  - https://www.frontiermyanmar.net/en/strategic-bargaining-chips-kachins-rare-earth-mining-pause/
- UWSA:
  - https://www.usip.org/sites/default/files/2019-07/pw_147-the_united_wa_state_army_and_burmas_peace_process.pdf (search listing
    only; not opened)
  - https://www.frontiermyanmar.net/en/armed-self-defence-needed-till-demands-are-met-says-wa-leader/
- UN-Water: https://www.unwater.org/node/66

**Web rules followed.**
- Search only: no WebFetch or curl request was made, so no User-Agent was sent and no `Retry-After` arose.
- No book, thesis or PDF was opened (the USIP PDF is cited from a search listing).
- No personal details were sent.
- Scripts were run with `python3 -I` from the scratchpad: the sync, number, hedge and `say`-diff checks, and the width measurement.

---

# Script re-check (31 Dec 2026)

Fact-checking agent · input: the "Script-stage fixes applied" section of `SCRIPT-DRAFT.md`, plus `lines.py`. Only the changed lines
were checked:
- scenes 2, 4, 19, 26, 38, 40, 42, 48, 49, 50, 54, 56, 67, 72, 79, 85 and 105;
- Short lines S1-2, S2-2, S2-9, S3-1 (with its on-screen hook), S3-2, S3-3, S3-6, S3-8 and S3-9;
- carousel slide 6 ("before" version) and the photo table.

## Verdict: **PASS**

All of S1–S15 are applied word for word, and no new error was introduced. One on-screen word is left over (R1 below); it changes no
claim.

**Mechanical checks.**
- **Sync:** `lines.py` matches the draft for all 139 entries (108 + 31): English, `say` and Burmese, compared by script.
- **Sentence marks:** the ။ count equals the English sentence count on every line.
- **Spoken forms:** every line with digits has a `say` form.
- **Numbers:** every figure in the English appears in the Burmese.
- **English against `say`:** a word-by-word diff now differs only in numbers and letter-spelled abbreviations (AFP, UN). Scene 40's
  spoken form is fixed.
- **Widths:** every changed Burmese phrase is 2,000 px or less. S3-6's merged phrase "Sai က ပိုလျှံ အာဆင်းနစ်ရဲ့" sits on a line whose
  widest phrase is still the existing 1,989 px "ရွှေ ဒါမှမဟုတ် ကန့်ဓာတ်ပါ သတ္တုရိုင်း". The meaning is unchanged ("of the Sai's excess
  arsenic").
- **Hedges:** the hedge check finds no lost hedge. Short 3 line 9 now has အထူး ("special").

**Fix by fix.**

| Fix | Lines | Result |
|---|---|---|
| S1 | 26 | ✅ English, `say` and Burmese as given; tag UNCERTAIN · ATTRIBUTED; cards 32 / 33 / 50 with their sources; no "17" card |
| S2 | 38 | ✅ "above the limit … but not in the smaller streams"; on screen "side streams: within it"; source line PCD, Apr 2025, via The Nation |
| S3 | 40 | ✅ the spoken form says "some groundwater in northern Thailand" |
| S4 | 50 | ✅ the mid-2025 rain line; the 0.008 mg/L point is deleted (no "0.008" left in either file); source line Nation, 2025 (Wipha) |
| S5 | 79; S3-8 | ✅ "the researchers recommended inspecting two gold-mining areas first"; on screen "(researchers' recommendation)"; no "Thai officials have named" left |
| S6 | 85 (and the summaries in "In ten lines" 6 and "The reveal") | ✅ "The minerals Mongabay named were others … not rare earths or gold"; on screen "Not shown to come from the Kok or Sai mines"; no "separate trade" or "mined along the Kok" left |
| S7 | S3-1 and its on-screen hook | ✅ "Most early reports … pointed more to another"; on screen "Blamed *one* kind of mine. Fingerprints pointed *more* to another." |
| S8 | S2-9 | ✅ "well water"; "but has not published them"; UNCERTAIN · DISPUTED |
| S9 | S3-9 (Burmese) | ✅ အထူး ထိန်းချုပ်မှု မရှိဘဲ |
| S10 | Carousel 6 ("before") | ✅ "Some mining land on the Kok…"; "At the end of 2026…"; ATTRIBUTED · UNCERTAIN |
| S11 | 4, 19, 42, 48, 54; the photo table | ✅ "Example image" labels and generic places. "Chiang Rai province" is dropped from riverbank_boat (scene 16's province names refer to the river, not a photo). Light blur on all five people photos. The Kachin caption is unchanged |
| S12 | 56 | ✅ source line "Reuters, 1 Dec 2026"; the narration says "told the news agency Reuters" and the Burmese says "Reuters သတင်းဌာနကို", which agree; the farmer stays unnamed |
| S13 | 48, 54 | ✅ "reported" in English, `say` and Burmese (တွေ့ရှိကြောင်း ဖော်ပြခဲ့ / ရလဒ်တွေကို ထုတ်ပြန်ခဲ့); on screen "sampled Mar 2026 · reported Apr 2026" |
| S14 | 2, 49, 105; S1-2, S2-2, S3-2 | ✅ "arsenic, a poison"; "Mongabay, an environmental news site"; "UN-Water, which coordinates the United Nations' work on water" (the Burmese is episode 18's); "also called Burma" in all three Shorts, rendered ဗမာပြည်လို့လည်း ခေါ်တဲ့ |
| S15 | 67, 72, 105; S3-3 | ✅ scene 67's source line is "USIP; Frontier Myanmar"; scenes 72 and 105 are tagged ATTRIBUTED · ESTIMATE; S3-3 now opens "Reports point to two kinds of mines upstream" and matches its ATTRIBUTED tag. **R1:** scene 72's "On screen" cell still says "ESTIMATE tag". Make it "ATTRIBUTED · ESTIMATE tag" to match the tag column. It is a label only and not a blocker |

**Counts after the re-check: 150 ✅, 0 ⚠️, 0 ❌ of 150 units.**

The script is cleared for production.

Carry-overs, not script blockers:
- **R1:** one on-screen label word in scene 72.
- **For the owner:** confirm the Burmese wording ကန့်ဓာတ်ပါ သတ္တုရိုင်း ("sulphide ore") and ငါးခူ ("catfish").
- **Photos:**
  - licences are unknown for every screenshot;
  - the agency names for `sediment_sampling.png` and `fishers_boat.png`, and the site name for `confluence_aerial.png`, are still
    missing;
  - the description must carry the "Some photos are examples only" line.
- **If publication slips into 2027:** re-check the status lines in scenes 62, 83, 91, 97 and 98.

---

# Publication re-check (1 Jan 2027)

Fact-checking agent · The owner has approved the script, and publication falls in 2027. I re-checked the time-sensitive status lines
against news searches up to 1 Jan 2027 (search summaries only; no page or PDF opened).

## Verdict: **PASS**. No wording change is needed

| Line | Status claim | Finding (to 1 Jan 2027) | Result |
|---|---|---|---|
| 62 | Min Aung Hlaing became president in April 2026 | Still president: he held the 27 Dec Guilin talks and announced the Christmas pause (Al Jazeera, 23–24 Dec; Nation 40075106). No change found | ✅ |
| 83 (and on screen "reportedly until 31 Jan 2027") | Four chemicals under export controls in 15 border districts | Still in force. I found no extension, lapse or widening. Reports of a broader "ban" or of new import lists describe plans from late November (The Star, 1 Dec; Nation 40074123), not new measures | ✅ **Re-check if publication slips past 31 Jan 2027** |
| 91; Short 2 line 8; carousel 6 ("before"); FB post | No published samples from the suspected mines (dated "end of 2026") | None published. The British Geological Survey's mine-fingerprint work is still planned | ✅ (dated) |
| 97 | Myanmar agreed to a joint review and to sampling at six sites, but not to a halt | Joint sampling is still "provisionally" due in Dec 2026–Jan 2027, and no report says it has begun. I found no Myanmar agreement to a halt. Thailand's fallback proposal (suspend if joint tests confirm exceedances) is still under consideration (Nation 40074099, 40073968) | ✅ |
| 98 | No mine confirmed stopped (dated "at the end of 2026") | None confirmed. The latest Wa step is still the 12 Dec department upgrade (Khaosod). The Nation's analysis (40074840) doubts that any Wa suspension will come soon | ✅ (dated) |
| 6, 96; Short 1 line 9; Short 2 line 6; carousel 5 | 33 suspected sites; the suspension request | On 29 Dec, Deputy PM Yodchanan said Thailand had shared the locations of 33 mines with Myanmar, Laos and China, with five sites for Myanmar to act on first (Nation 40075257; Reuters via Kitco). This is consistent with the script | ✅ |
| 7, 94; Short 1 line 9; Short 2 line 9; carousel 5; FB post | Myanmar says its own tests were within its national limits, and has not published them | No Myanmar publication of its data found | ✅ |

**New since 29 Dec:** only Thailand's 29 Dec statement on sharing the 33 locations with Myanmar, Laos and China. It adds nothing the
script needs. It could optionally appear in the upload description; it is not needed in the film.

I found no new Myanmar action.

One search summary repeats an older framing, "rare earths the larger contributor in the Kok". The Nation's ranges (Kok gold or
sulphide-ore 50–61%) stand, and the reveal is unchanged.

Sources (via search):
- https://www.nationthailand.com/news/general/40075257
- https://www.kitco.com/news/off-the-wire/2026-12-29/thailand-hands-myanmar-report-33-sites-tied-river-pollution
- https://www.nationthailand.com/news/40074840
- https://khaosodenglish.com/politics/2026/12/12/wa-upgrades-mining-oversight-amid-thai-pressure-over-arsenic-contamination
- https://www.nationthailand.com/news/40074099
- https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/01/thailand-curbs-four-mining-chemicals-plans-myanmar-ore-checks
