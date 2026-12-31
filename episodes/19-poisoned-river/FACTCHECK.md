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
