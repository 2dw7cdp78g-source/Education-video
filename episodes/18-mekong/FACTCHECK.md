# Fact-check: THE RIVER THAT CONNECTS SIX COUNTRIES / Who Controls the Mekong? (episode 18). First pass, research stage

Fact-checking agent (`rbs-fact-check`) · 30 Dec 2026 · input: `RESEARCH.md` (Research agent, 30 Dec 2026) and `BRIEF.md`. There is
no script, Short, carousel or upload text yet. This pass checks the research sheet:
- all 126 fact rows;
- the 34 hand-off claims;
- the story paragraph, the reveals and hooks, the script-safe facts, the timeline and carousel and the first mentions;
- the published quotes and the visual sources.

The production PASS/FAIL comes after `SCRIPT-DRAFT.md` exists. It will cover every line, the Burmese subtitles, the hooks, the
carousel and the credits.

## Verdict: **FAIL** (research stage)

**173 rows checked (126 fact rows + 33 framing rows + 14 quote rows): 78 ✅, 86 ⚠️, 9 ❌.**

The facts table is mostly sound. Only two fact rows are wrong:
- **M14, the planned reveal.** The deal itself is confirmed. But two of the labels hung on it are false:
  - **"the first [dam] to span two countries" is wrong.** Laos's planned **Pak Chom** and **Ban Koum** dams are described as
    "trans-border" projects on the Thai–Lao stretch of the mainstream.
  - **"the largest dam proposed on the lower Mekong"** is wrong if it means *ever proposed*. In 1994 the Mekong Secretariat
    proposed a **3,300 MW Sambor** dam in Cambodia. It is right only as "larger than any other dam built or now planned on the
    lower Mekong", which is how Stimson's Brian Eyler and the *Bangkok Post* put it.
- **K12.** Cambodia has not "ruled out" or "cancelled" Sambor and Stung Treng. In March 2020 it announced a **10-year
  moratorium** on mainstream dams, which PM Hun Manet reaffirmed in late 2023. Sambor is still listed as proposed.

The other seven ❌ are in the **framing and quote rows** built on the facts:
- the "biggest dam yet proposed" label repeated in the story paragraph (F05), Reveal 1 (F09), script-safe fact 18 (F19) and
  carousel timeline item 7 (F23);
- Reveal 2's "the delta is sinking **about ten times faster** than the sea is rising" (F10);
- the NASA image dates in the visual sources (F30);
- the NPR fisher quote (Q03): its words are not in NPR's text, which uses pounds.

All nine have one-line fixes (fixes 1–6). Once they are made, and every ⚠️ row is used only with its hedge, the sheet is fit for
scripting.

**The reveal survives, and it stays the strongest verified fact.** The safe wording is in fix 1.

**The balance rule (dams are not the only cause).** The sheet follows it well. Every causal row carries a label, D1–D6 give the
competing explanations, and the avoid list bans "China turned off the tap". Four places still lean towards one cause:
- the owner's hook says "controlled by decisions made upstream" (F01);
- the brief's "65 million … depend on its resources" (F02);
- K08 lists dams alongside rain without saying that the MRC put rain first;
- the Reuters 2019 Thai-fisher story is headlined "rouse suspicions of China".

The fixes give the wording for each.

### How the claims were checked
- **Reachable:**
  - web search (summaries of the original pages);
  - commons.wikimedia.org (metadata API, after honouring `Retry-After: 12`).
- **Refused by the network (curl, HTTP 403 at the proxy) and by WebFetch (host not resolvable):** mrcmekong.org, stimson.org,
  rfa.org, reuters.com, kpl.gov.la, thestar.com.my, nationthailand.com, scmp.com, npr.org, aljazeera.com, voanews.com, pmc.ncbi,
  earthobservatory.nasa.gov, treaties.un.org, unwater.org, mongabay, economist.com, web.archive.org, crossref, gnlm.com.mm,
  laotiantimes.com, mfa.gov.cn and the rest of the Research agent's refused list.
  - So every outlet's wording below was confirmed through **search summaries of the original pages**, plus at least one
    unrelated outlet where one exists.
  - The table marks these as "(search)". As in episode 17, a search summary of the original page counts as reaching that source.
    It does not count as reading its exact words. **Quotes are ✅ only when two separate summaries return the same words.**
- **Not opened:** no book, thesis or article PDF was downloaded. Commons metadata is in
  `/tmp/claude-0/s/974573992504/scratchpad/fc18/commons/` (scratch). Python was run on it with `-I`.
- **Independence:**
  - Many rows rest on Wikipedia (W-MEK, W-HYD, W-TS, W-MD), which in turn cite MRC reports. Where I found no second source, the
    row stays ⚠️ "not re-checked" or "single source" and must be attributed in the script.
  - Low-risk rows I did not search are marked ⚠️ **"not re-checked"**. They must be re-checked before they go into narration.
- **One search summary was wrong:** it said Eyler's "The construction has quietly begun" was about the Lao–Myanmar dam. It is
  from RFA's August 2026 **Pak Beng** story. Another summary attributed a "180 km" border reach to Stimson; no other source gives
  it (see M03).

---

## 1. The owner's priority questions

| # | Question | Finding | Use |
|---|---|---|---|
| 1 | **The 4–5 July 2026 Laos–Myanmar study (M14–M15)** | **The deal is confirmed independently.**<br>- **Sources (search):** *The Star*/ANN 6 and 8 Jul 2026; Energy Global 7 Jul; Gridwatch; Power Line 16 Jul; KPL; *Global New Light of Myanmar* (quoted by Nation Thailand); Tourism Laos / Laotian Times; Vientiane Times; Stimson; SCMP; ICSF; Mekong Memo.<br>- **Date:** **4 July 2026**, at the Crowne Plaza, Vientiane, during Min Aung Hlaing's state visit of 3–5 July. Stimson, *The Star* and GNLM all give the 4th. "5 July" appears in one summary only.<br>- **Parties:** companies, not the governments: **Phongsupthavy Group Sole Co., Ltd.** (Laos) and **Primus Sapphire Power Co., Ltd.** (Myanmar). The deal builds on an earlier electricity-sector MoU between the two governments.<br>- **What it is:** a **Joint Development Agreement** for a **34-month feasibility study**. "Construction is not authorized under its terms" (Gridwatch).<br>- **Size:** "**up to** 2,790 MW" (GNLM). Stimson notes the figure is an estimate from elevation maps and hydrological data, and that the design is unspecified. The site is not public; it is expected in a canyon section of the border reach.<br>- **"Largest proposed on the lower Mekong":** ✅ **only in the present tense.** Eyler (Stimson): "No other dam on the Mekong mainstream in Laos, Thailand or Cambodia is that large." *Bangkok Post* (opinion, "Myanmar faces Mekong choice"): it "would be the largest mainstream dam in the Lower Mekong Basin in terms of generating capacity". SCMP's headline: "downstream Mekong's biggest dam yet". But in **1994 the Mekong Secretariat proposed a 3,300 MW Sambor dam** (Sambor Dam articles; NHI); Sambor's later design is 2,600 MW. So "**the largest ever proposed**" is ❌.<br>- **"First to span two countries":** ❌. Pak Chom (~1,079 MW) and Ban Koum (~1,872 MW) are planned on the Thai–Lao border reach and are called "trans-border" projects (RFA/BenarNews Dec 2020; hobomaps). None of the 2026 reporting found calls the new dam the first transboundary dam.<br>- **Rules gap:** ✅ (*Bangkok Post*; Stimson). Laos is bound by the 1995 Agreement; Myanmar is not, and is only a dialogue partner. Whether either government has notified the MRC: **not found**. | Fix 1. Say "**agreed to study**". Say "**larger than any other dam built or now planned on the lower Mekong, according to analysts**", or attribute to Stimson. Drop "first to span two countries" and "largest ever / yet proposed". Date: "**4 July 2026**" or "in July 2026". |
| 2 | **MRC "65 million": live in, or depend on? (R06, R06b)** | ✅ **"Live in."** The MRC *Basin Development Strategy 2016–2020* says "the LMB is home for 65 million people, 80% of whom live in rural areas …" (search, NCDD library copy). Independent: OECD (about 65 million in 2018, projected 83 million by 2060); *Phnom Penh Post* ("nearly 65 million inhabitants"). Older MRC figures are lower ("over 55 million", 2005; "more than 60 million … most of these rely on it for their livelihoods", 2010). A 2025 GIZ MRC factsheet says "**70 million** people depend on the Mekong for their livelihoods". No current *State of the Basin* figure was found. | "**About 65 million people live in the lower Mekong basin, according to the Mekong River Commission.**" If "depend" is wanted: "**most of them rely on the river in some way**" (MRC 2010). Never "65 million depend on it". |
| 3a | **Chinese dam count (C02)** | ✅ **11 large mainstream dams.** Sources: Reuters 2019 ("China's 11 Mekong dams … more than 21,300 MW"); Stimson 2019 ("11 are now complete"); ISEAS (11 mainstream plus 95 tributary dams); MDM (tracks "China's 11 upper mainstream dams"). The MERFI count of 13 includes very small plants. | "**China has built 11 large dams on its stretch of the river**" (Mekong Dam Monitor), or "about a dozen". |
| 3b | **Storage share (C04)** | ✅ MDM *Annual Report 2022–23*: Xiaowan and Nuozhadu "together hold about 50% of the active storage in the Mekong Basin". Stimson/IUCN, June 2026: "more than half". MDM one-year findings: Xiaowan 11.17 km³ and Nuozhadu 11.35 km³ of active storage; the 45 largest dams hold ~47 km³. | ✅ as worded, credited to the Mekong Dam Monitor (Stimson). |
| 3c | **Räsänen 2017 (C06)** | ✅ The Aalto release, ScienceDaily and phys.org report that hydropower "considerably increased dry season flows and decreased wet season flows". Changes were visible from 2011, largest in 2014 after Nuozhadu, and observable 2,000 km downstream. Räsänen 2012 (IDEAS/RePEc) modelled Dec–May +34–155% and Jul–Sep −29–36% at Chiang Saen. Independent: the **MRC low-flow report** says that since 2015 the regime has had more dry-season and less wet-season flow because of storage. | ✅ "Dams don't simply take water away. They move it from the wet season to the dry season." |
| 3d | **22 Oct 2020 data deal (C10)** | ✅ Yahoo/Reuters ("China commits to share year-round water data"); PreventionWeb (MRC statement); *The Diplomat*; RFA (Li Keqiang's Aug 2020 pledge). Year-round data from **Yunjinghong** (mainstream) and **Manan** (tributary), twice daily, rainfall and water level, plus notice of unusual rises or falls. Before that, data covered June–October only (from 2002). | ✅. Pair it with C11: the MRC asked for "more data that covers more stations and includes the dry season". |
| 4 | **Xayaburi and Don Sahong (L05–L07)** | **Xayaburi** ✅:<br>- CK Power: commercial operation **29 Oct 2019**, after EGAT's readiness certificate;<br>- **1,285 MW** installed; EGAT buys **95%** (≈1,220 MW);<br>- developer: Xayaburi Power Co., a CH. Karnchang subsidiary (Bangkok Post, Nation, Power Technology, World Bank PPP database).<br>**Don Sahong** ⚠️: it "began operations" and connected to Cambodia's grid in **January 2020** (Reuters, 8 Jan 2020). Mega First's Bursa filing gives **commercial operation as October 2020**. A **fifth 65 MW turbine** (commissioned 4 Jul 2024) took it to **325 MW**, with a new commercial operation date of 1 Jan 2025 (Mega First; *The Star* 10 Dec 2024). | Xayaburi: "**opened in 2019; Thailand buys about 95% of its power**" ✅. Don Sahong: "**began operating in early 2020**" and "**now 325 MW**" (or leave the MW out). Not "260 MW, fully operating January 2020". |
| 5a | **Tonle Sap late reversals and record low (K08)** | **Late reversal** ✅:<br>- 2019: Stimson, "finally reversed at the end of August";<br>- 2020: Reuters/Jakarta Post, 22 Jul 2020, "Fishermen without fish as Cambodia's river reversal runs late"; RFA, 27 Jul 2020.<br>**Record low** ⚠️: the MRC's later report found the **2019 reverse flow was close to average**. The **lowest on record were 2020 and 2021**, at 58% and 51% of the 2008–2021 average (UCAN, PreventionWeb, Vice). The sheet's "July 2020 lake levels a record low for the season in ~60 years" was not found in any summary.<br>**Cause:** a Tonle Sap Authority official blamed weather (RFA). The MRC pointed to record-low rainfall in 2020 and said it could not verify the dams' share. | "**In 2019 and again in 2020, the river reversed late. In 2020 and 2021 the flow into the lake was the lowest the river commission had recorded.**" Cause: DISPUTED, rain first (MRC). |
| 5b | **Fish protein share (K07, R12)** | ✅ IFReDI 2013 (1,200 households): fish and aquatic animals give **76% of animal protein** (WorldFish reports; *Frontiers* 2021, "three-quarters"). About half of that is freshwater capture fish. WorldFish now says "**more than half**". | "**Fish give Cambodians about three-quarters of their animal protein** (2013 survey)", or "more than half" (WorldFish). Never "80% of protein". |
| 6 | **Delta figures (V01–V11)** | - **V01 rice** ✅: "about 50% of rice output and over 90% of rice exports" (*Nông nghiệp & Môi trường*, Dec 2025; several Vietnamese outlets).<br>- **V04, 0.82 m** ✅: Minderhoud et al. 2019, *Nat. Commun.* 10:3847 (WUR, UU and DOAJ abstracts). ⚠️ "75% below 1 m, home to 12 million" was not found. Press uses "12 million" for people who could be displaced.<br>- **V05, 1.1 cm/yr** ✅: Minderhoud 2017 abstract (PMC6192430), "1.1 cm yr⁻¹ … areas subsiding over 2.5 cm yr⁻¹ … almost by an order of magnitude", ~18 cm in 25 years. These are **model** results. The authors say pumping is a dominant driver, "but does not explain the total measured subsidence".<br>- **Sand mining:** ✅ Hackney 2020, 50 vs 6.18 Mt/yr (Southampton/Exeter/Illinois); press gives "five to nine times".<br>- **Darby 2016** ✅: 52.6 ± 10.2 Mt decline, of which 33.0 ± 7.1 Mt from cyclones (abstract, Southampton/Exeter) = 63%.<br>- **Eslami 2019** ✅: salinity rising by 0.2–0.5 PSU a year in the channels, tidal amplitude up 1.5–2 cm a year, attributed to bed incision from sediment starvation (PMC6904557). ⚠️ The "2–3 m" bed drop was not seen. | Use the figures with "according to one study" for Darby, Hackney and Eslami. **Reveal 2's "ten times faster" is ❌** (fix 2). "Faster than the sea is rising" ✅. |
| 7a | **Myanmar's basin share (M01–M02)** | ⚠️ Not re-checked beyond the MRC 2005 table. Other tables give ~27,600 km² (~4%). Flow share: estimates of 1–2%. | "**About 3% of the basin**" (MRC); "a small share of its water". |
| 7b | **1896 border and length (M03, M05)** | **1896** ✅ from the primary text: London Gazette issue 26701 and FRUS 1896 doc. 113 (search). Art. III: "From the mouth of the Nam Houk northwards as far as the Chinese frontier the thalweg of the Mekong shall form the limit of the possessions or spheres of influence of France and Great Britain." Also Hansard, Feb–Mar 1896, and Jeshurun, JSS 58(2).<br>**Length** ✅ "about 235 km": CIA World Factbook archive, 238 km (IndexMundi); Laos geography, 235 km; *The Star*, 234 km; Tourism Laos, 230 km. One search summary attributed "180 km" to Stimson; it is not confirmed and should not be used. The river forms the whole border (W-LMB; IBS-33). | ✅ "**For about 235 km the Mekong is the border between Myanmar and Laos, a line Britain and France agreed in January 1896.**" |
| 7c | **Arsenic in the Kok, Sai and Ruak (M13)** | ✅ with a correction.<br>- **Thai PCD round 16 (20 Mar 2026; Nation Thailand):** arsenic above the 0.01 mg/L standard in the **Kok** (4 points), the **Sai** (all points) and the **Mekong** (2 points). **The Ruak was within the standard at every point.**<br>- **Sediment (Mongabay, May 2026):** arsenic in Kok, Sai and Ruak sediment ranged from below the 33 mg/kg limit up to 57 mg/kg.<br>- **Source:** linked to unregulated rare-earth (in-situ leaching) and gold mining in Shan State, some of it in United Wa State Army areas (Mongabay 2025; NPR 12 Jul 2025; SHRF's map of 47 sites). The PCD has not formally confirmed the source.<br>- **Latest:** Al Jazeera, 18 Nov 2026, "Myanmar-linked arsenic pollution prompts clean water scramble in Thailand". | "**Thai government tests have found arsenic above safe limits in rivers flowing from Myanmar's Shan State, and at points on the Mekong itself. Researchers and reporters link it to unregulated mining upstream.**" Name armed groups only as the reports do. Don't name individuals. |
| 8a | **Eyes on Earth, its correction, Tsinghua (P06–P08)** | ✅ as DISPUTED, attributed.<br>- **Stimson 2021**, "Consultative processes lead to more accurate monitoring": the SSM/I overpass time drifted; the model now uses only afternoon passes; the authors say the corrected model "reinforces" the April 2020 findings. That is **the authors' own account**; no independent review of the corrected numbers was found.<br>- **Tsinghua/IWHR (July 2020):** the 2019 drought was among the most severe in 120 years, caused by low rainfall and El Niño. Its own wording is hedged: regulation "could play an active role", and the reservoirs "may not supplement enough water" in a downstream drought.<br>- **Aalto WDRG:** the Tsinghua report gives "no substantial new information" on the causes of 2019.<br>- ⚠️ Basist's "compounded, not caused" is a paraphrase; no verbatim words were found. | Don't quote Basist. Say "**the study's authors said the dams made the drought worse**". |
| 8b | **The MRC low-flow report and the 9.3% figure (P09, P10)** | **"Not the primary driver"** ✅: Water Power Magazine, UCAN/Examiner and PreventionWeb all report the MRC Secretariat's 2019–2021 report as finding upstream storage was not the main cause, but "the combination of worsening climate and unusually low rainfall". The report recommended a water-balance study of each reservoir.<br>⚠️ The sheet's "water held back in 2019 was less than in 2018, 2020 or 2021" was not found.<br>⚠️ **9.3% was not found.** The MDM's findings page says flow at Stung Treng would have been **11% higher in 2021** without upstream restrictions, and that Xiaowan and Nuozhadu account for "almost twice as much of the missing water" as the other 43 dams tracked. Stimson's "a severe lack of rainfall between 2019 and 2021 was the core driver" ✅. | Narration: "**The river commission found failed rains were the main cause. Researchers who track the dams say the dams still made the dry years worse.**" No percentage unless it is read in the MDM source. |
| 8c | **Blue Mekong (P12)** | ✅ The event:<br>- NASA EO "Mekong Turns from Brown to Blue-Green": first reported in northern Thailand in **November 2019**, then spread along the lower Mekong. It attributes the colour to **lower sediment loads**.<br>- Also NatGeo, Jan 2020; RFA, 26 Dec 2019; VOA Learning English.<br>The cause is DISPUTED: sediment trapped by dams vs low flow letting sediment settle while clear tributary water dominates (NatGeo). The Xayaburi developer denied a role.<br>❌ **The images are Landsat 8, January 2015 vs January 2020, near Huay Xai** (search summary of the NASA page), not "Nov/Dec 2019". | ✅ "**In late 2019 the brown Mekong turned clear blue-green, because it was carrying much less sediment.**" Caption the NASA pair with the right dates (fix 5). |
| 8d | **Funan Techo (P14–P16)** | ✅ Groundbreaking 5 Aug 2024 (AP via W-FTC).<br>✅ **Section II broke ground on 11 April 2026**: Reuters via *The Star*, 12 Apr 2026, "152 kilometres long … total length reaches 180 kilometres"; BHRRC. Hun Manet and China's ambassador presided; China's CCCC is the builder. Completion target: **2028** (Sun Chanthol).<br>✅ **Section I largely stalled** over compensation (Mongabay Feb 2026; BHRRC: "neither clear information regarding compensation nor construction work on the first section").<br>⚠️ Cambodia's "0.053% of flow" and the US$1.7 bn / 1.2 bn figures were not re-checked. | ✅ "**Cambodia broke ground on the 180 km Funan Techo Canal in August 2024; a second section began in April 2026, while work on the first had stalled.**" Re-check at script lock. |
| 8e | **The 2026 meetings (N01–N04)** | ✅ **N01**, 23 Mar 2026: the reception for the 10th anniversary of the first LMC leaders' meeting, Beijing; "LMC 2.0"; the ten-year master plan (PRC MFA; People's Daily; Nation Thailand; CGTN).<br>⚠️ **N02**, 25 Mar Cooperation Week: not re-checked.<br>✅ **N03**, 4 Nov 2026: the 11th LMC Foreign Ministers' Meeting, Beijing, co-chaired by Wang Yi and Sihasak Phuangketkeow. Wang: "a new golden decade". He also proposed a cross-border disaster early-warning mechanism (PRC MFA; CGTN; Global Times). Note that "golden decade" was already the theme in Aug 2025.<br>✅ **N04**, 33rd MRC Council, Hanoi, **20 Nov 2026**, chaired by Vietnam's minister Trịnh Việt Hùng; the 2027 chair went to Cambodia's Thor Chetha (VNA/VietnamPlus; MAE). The 2026–2030 strategy was adopted at the 32nd session (VnEconomy, Nov 2025). | ✅ as dated events. |
| 8f | **UN Watercourses Convention (W04) and the "60%" figure (W05)** | **W04** ⚠️:<br>- entry into force **17 Aug 2014**, triggered by **Vietnam's** accession as the 35th party on 19 May 2014 ✅ (IISD; SIWI; internationalwaterlaw.org; UNTS);<br>- "only Vietnam" of the ASEAN states is a party: IWRA 2023 (Devlaeminck) and the CIL/NUS table;<br>- China is not a party (it manages shared rivers bilaterally and through soft law; Cambridge, *TEL* 2022);<br>- but there were new accessions in 2024–Jan 2026 (InforMEA), and the UN treaty page could not be opened.<br>**W05** ⚠️: UN-Water says "transboundary waters account for **60 per cent of the world's freshwater flows**" and 153 countries share basins. | W04: "**Of the six Mekong countries, only Vietnam has joined the UN treaty on shared rivers**", re-checked on treaties.un.org at lock. W05: "**About 60% of the world's fresh water flows through river basins shared by two or more countries** (UN-Water)." |
| 9 | **The 1995 Manwan "boat ran aground" anecdote (C12)** | **Not confirmed. Drop it.**<br>- The only full text is W-MRC's summary of *The Economist* (1995); the 1995 article itself was not found.<br>- A National Geographic piece (search) gives a **different** version: the trip was **cancelled ("scrapped")** because the reservoir was filling. It does not say the boat "ran aground mid-river".<br>- Manwan's timing also varies: completed 1993 per one site; commissioned 1995 per MERFI. | ❌ for the cold open. Optional at most, in this form only: "**In 1995, reports said a boat trip to celebrate the new agreement was disrupted by low water as China filled its first dam.**" Only if the *Economist* or NatGeo text is read first. |
| 10 | **The "three ordinary people" (published accounts)** | **Thai fisher:**<br>- Reuters, Panu Wongcha-um, Ban Nong Chan, 25 Jul 2019 ✅ exists (Euronews, Stabroek, Yahoo, ODM copies);<br>- what it reports: the river below 1.5 m vs an 8 m average at Nakhon Phanom; fishers switched to finer nets, went out less and earned much less;<br>- ⚠️ the "never happened before" quote was not found;<br>- **VOA**, Vijitra Duangdee, Nong Khai, **c. April 2021** ✅: a fisher said he wants no more dams, "enough is enough"; his earnings once ~US$250 a month.<br>**Cambodian fisher:**<br>- NPR, Michael Sullivan, 9 Nov 2019 ✅ exists: a fisher caught about **22 pounds** a day the year before and now about a third of that;<br>- ❌ the sheet's "ten kilos … only three" wording is not NPR's;<br>- Reuters (Thomson Reuters Foundation), **8 Mar 2021** ✅ exists. ⚠️ "No big fish anymore" was not found; the fisher quoted in the summaries is a 32-year-old, not the sheet's 57-year-old.<br>**Vietnamese farmer:**<br>- Al Jazeera, 22 Apr 2020 ✅: a rice farmer in **Bến Tre**: "The river is dead."<br>- AFP, 20 Mar 2024 (Bến Tre) ✅: a 31-year-old farmer: "I have to change to raising cows instead." ⚠️ "It's a waste leaving the rice field empty …" was not found. | Use the three outlets as attributed, **anonymous** voices. Exact lines in fix 4. **No Thai riverside *farmer*** was found, so the Thai voice is a fisher, or a labelled "Illustration" composite with the owner's approval. |

---

## 2. Claims table

The verdicts apply to the claim as worded in `RESEARCH.md`. "Attribute" means the script must say who says it. "Not re-checked"
means I found no independent source in this pass. It is not an error, but the claim cannot go into narration until it is
re-checked.

### Part R: the river of six nations

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| R01 | Ch.1, cold open | Six countries; Lancang in China | ✅ | MRC BDS 2016; all 2026 dam reporting; Tsinghua/IWHR 2020 ("Lancang–Mekong") | — |
| R02 | Ch.1 | Rises on the Tibetan Plateau, in Qinghai | ⚠️ | Not re-checked (low risk) | Say "**the Tibetan Plateau**", not "Tibet" (the source is in Qinghai, not the Tibet Autonomous Region). |
| R03 | Ch.1 | Length 4,909 / 4,350 / ~4,800 km | ⚠️ | Not re-checked | Keep the sheet's hedge: "nearly 5,000 km by one recent measurement". |
| R04 | Ch.1 | 795,000 km²; 475 km³/yr | ⚠️ | Not re-checked (MRC 2010 via W-MEK only) | Attribute to the MRC. |
| R05 | Map | Country areas (Myanmar 24,000 km²) | ⚠️ | One MRC table; others give ~27,600 km² | Use rounded shares and cite "MRC 2005". |
| R06 | Ch.1 | About 65 million live in the LMB | ✅ | MRC BDS 2016 (search); OECD 2018; *Phnom Penh Post* | Date-bound: "according to the river commission". |
| R06b | Ch.1 | 40 million in the wild fishery; "depend" wording | ⚠️ | MRC 2010 also says "most of these rely on it for their livelihoods" | Section 1, row 2. |
| R07 | Ch.2 | Upper basin 24% area, 15–20% flow; ~30–40% dry-season share at Kratié | ⚠️ | Not re-checked; Tsinghua puts the Lancang at 64.4% of the annual flow at **Chiang Saen** (consistent) | Attribute to the MRC (2005). |
| R08 | Ch.2 | China 16–18% of total water | ⚠️ | Single (Robertson 2006) | Prefer R07 (MRC). |
| R09 | Ch.1 | Drops 4,500 m; 2,600 km more | ⚠️ | Not re-checked | Optional. |
| R10 | Ch.1 | ~850 fish species; second to the Amazon | ⚠️ | Not re-checked | "Hundreds of fish species" if it is not re-checked. |
| R11 | Ch.1, Ch.4 | ~2 Mt wild catch; 4.5 Mt with aquaculture; US$3.9–7 bn | ⚠️ | Not re-checked | ESTIMATE, attributed to the MRC. |
| R12 | Ch.1 | 47–80% of rural animal protein (LMB) | ⚠️ | Single chain | Prefer K07's Cambodia figure. |
| R13 | Ch.1 | 300 kg stingray, June 2022 | ⚠️ | Not re-checked (low risk) | Re-check before use. |
| R14 | Burmese | မဲခေါင်မြစ် | ⚠️ | W-MEK `langx`; already used in ep16 lines; not in `GLOSSARY.md` | Owner to confirm; add to GLOSSARY. |
| R15 | Colour | "Khong" = "river" | ⚠️ | Single chain | Optional. Attribute if used. |

### Part C: China's upstream advantage

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| C01 | Ch.2 | Manwan the first mainstream dam; begun 1984, commissioned 1995, 1,570 MW | ✅ | Salon 1998 ("the Manwan Dam, the first ever built on the river"); Lowy (construction from 1984) | One site says it was completed in 1993; say "**opened in the mid-1990s**" or "1995". |
| C02 | Ch.2 | 11 vs 13 dams | ✅ | Reuters 2019; Stimson 2019; ISEAS; MDM | "11 large dams" or "about a dozen". |
| C03 | Map | Dam list and years | ⚠️ | Nuozhadu 2014 ✅ (Aalto); the others not re-checked | Drop Ganlanba; re-check years for the map. |
| C04 | Ch.2 | Xiaowan + Nuozhadu ≈ 50% of active storage | ✅ | MDM 2022–23; Stimson/IUCN 2026; HESS 2022 (85% of **Lancang** storage) | Credit MDM. |
| C05 | Ch.2 | Cascade controls ~55% of the flow to N. Thailand / Laos | ⚠️ | Single (HESS 2022) | Attribute, or omit. |
| C06 | Ch.2 | Higher dry-season, lower wet-season flows | ✅ | Aalto/ScienceDaily; Räsänen 2012; MRC low-flow report | — |
| C07 | Ch.2 | Yunnan power goes east | ⚠️ | Single chain | Attribute, or omit. |
| C08 | Ch.2 | March 2016 Jinghong release at Vietnam's request | ✅ | *The Diplomat* 2016; China Daily 16 Mar 2016; VnExpress; Tuoi Tre | Vietnam gave the end date as 4 April, China 10 April: say "**from mid-March into April 2016**". The MFA quote is ⚠️ (Q09). |
| C09 | Ch.2 | Flood-season data from 2002 | ✅ | MRC statement 2020 (PreventionWeb: "over the last 18 years … June–October") | — |
| C10 | Ch.2 | 22 Oct 2020 year-round data | ✅ | Section 1, row 3d | — |
| C11 | Ch.2 | Limits of the data | ✅ | MRC's quote (search); Stimson/IUCN 2026 report confirmed to exist (stimson.org; iucn.org PDF, June 2026) | Attribute each. |
| C12 | Cold open | 1995 boat ran aground (Manwan) | ⚠️ | Section 1, row 9 | **Drop.** |
| C13 | Ch.2, Ch.7 | China's position: drought, not dams | ✅ | NBC (China blames climate change and reduced rainfall); Tsinghua/IWHR; Reuters 2019 (Hua Chunying) | ATTRIBUTED. |

### Part L: Laos, the battery of Southeast Asia

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| L01 | Ch.3 | Laos has the largest basin share; ~35% of flow | ⚠️ | Not re-checked | Attribute. |
| L02 | Ch.3 | "Battery of Southeast Asia"; two-thirds to 80% exported | ⚠️ | Slogan widely used; the share varies | Slogan ✅; say "**most of its electricity is exported**". |
| L03 | Ch.3 | 82% exported (2021); 12.8% of GDP; ~29% of export value | ⚠️ | Single source each | ESTIMATE, attributed (Bank of the Lao PDR). |
| L04 | Ch.3 | ~81 hydro plants | ⚠️ | Single (US ITA) | "About 80" (US Commerce Dept.). |
| L05 | Ch.3 | Xayaburi: 1,285 MW, 95% EGAT, 29 Oct 2019, Thai banks | ✅ | CK Power via Bangkok Post and Nation; Power Technology; World Bank PPP | Cost (US$3.5–3.8 bn) not re-checked: leave it out, or say "billions of dollars". |
| L06 | Ch.3 | No consensus in prior consultation; Cambodia's protest | ⚠️ | Not re-checked (W-XAY cites Reuters and RFA) | Re-check if scripted. "Went ahead without the four countries agreeing" is low risk. |
| L07 | Ch.3 | Don Sahong: 260 MW, full operation January 2020 | ⚠️ | Reuters 8 Jan 2020; Mega First (COD Oct 2020; 325 MW since 2024) | Section 1, row 4. |
| L08 | Ch.3 | Luang Prabang >70%, 2030; Pak Beng early works, main construction Oct 2026 | ✅ | Nation Thailand / ANN, July 2026 (72%, 2030); RFA 6 Aug 2026; MRC (via search) | Re-check at lock. Pak Beng's 912 MW was not confirmed: leave the MW out. |
| L09 | Ch.3 | EDL-T, 25-year concession, ≥230 kV; operating Jan 2024; CSG 90% | ✅ | RFA; VOA; *The Star* 12 Mar 2021; *The Diplomat* 2024 (90%); Power Line 2024 | "**A company majority-owned by China Southern Power Grid runs Laos's high-voltage grid**"; 90% attributed. |
| L10 | Ch.3 | China holds nearly half of Laos's external debt; EDL ~US$5.4 bn | ⚠️ | Single chain (Lowy) | Attribute to the Lowy Institute. |
| L11 | Ch.3 | Coal 38% of energy supply; Hongsa | ⚠️ | Single chain | Optional; attribute (IEA). |
| L12 | Ch.3 | Xe Pian–Xe Namnoy saddle dam failure, 23 Jul 2018 | ⚠️ | Event widely reported; toll contested | Event only; no toll; no victim imagery. |
| L13 | Ch.3 | Thailand "exported" the costs | ⚠️ | Opinion, single chain | OPINION, attributed to the scholars. |
| L14 | Ch.3 | Thai court dismissed the PPA case, 17 Aug 2022 | ✅ | RFA; Bangkok Post; International Rivers; TimesLive (37 villagers, five agencies) | — |

### Part K: Cambodia, the disappearing fish?

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| K01 | Ch.4 | Largest lake in SE Asia; UNESCO biosphere reserve | ✅ | NPR 19 Nov 2019 ("Southeast Asia's Largest Lake …") | The UNESCO dates were not re-checked: say "a UNESCO biosphere reserve" without a year. |
| K02 | Ch.4, Short 1 | The Tonle Sap River reverses each year | ✅ | MRC reverse-flow data (UCAN; Vice); Stimson 2019 | Never "the only river that flows backwards". |
| K03 | Ch.4 | 2,500–3,000 → 16,000 km² | ⚠️ | Not re-checked | Attribute (MRC); "**up to five times larger**" is safe if re-checked. |
| K04 | Ch.4 | Flood safety valve | ⚠️ | Not re-checked | Optional. |
| K05 | Ch.4 | 1.2 million in fishing communes | ⚠️ | Not re-checked | ESTIMATE, attributed. |
| K06 | Ch.4 | Catch figures (400,000 / 470,000 / 368,000 t) | ⚠️ | Contested methods | One figure, with who measured it. |
| K07 | Ch.4 | ~70–76% of animal protein from fish | ✅ | IFReDI 2013; WorldFish; *Frontiers* 2021 | Section 1, row 5b. |
| K08 | Ch.4 | Late reversals 2019–20; record low | ⚠️ | Section 1, row 5a | Fix 7. |
| K09 | Ch.4 | One fisher's earnings collapse (Reuters 2020) | ⚠️ | Single source; not re-checked | Attribute, anonymised; re-check the numbers. |
| K10 | Ch.4 | Multi-cause decline | ✅ | Reuters 2021 (WWF's Goichot: dams and sand mining can contribute); NPR 2019 (drought, dams, overfishing) | The Goichot quote is ⚠️ (Q08). |
| K11 | Ch.4 | MRC Council Study: 30–40% fisheries loss by 2040 | ⚠️ | Not re-checked | Hold, as the sheet says. |
| K12 | Ch.4 | Cambodia "ruled out" mainstream dams; Sambor and Stung Treng "cancelled" | ❌ | *The Star* 18 Mar 2020 and VOA ("halts … until 2030"); *The Diplomat* Dec 2023 ("reaffirms ban"); Sambor still proposed | Fix 6. |
| K13 | Ch.4 | Dams reshaping the flooded forests (Stimson/IUCN 2026) | ✅ | Report confirmed (stimson.org; iucn.org PDF, June 2026) | ATTRIBUTED. |
| K14 | Ch.4 | Fishers of Vietnamese origin; Cham | ⚠️ | Sensitive, single chain | Avoid, as the sheet says. |

### Part V: Vietnam, a delta under pressure

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| V01 | Ch.5 | ~50% of the rice; ~90% of rice exports | ✅ | *Nông nghiệp & Môi trường* (Dec 2025); several Vietnamese outlets | "About half … nine in ten". |
| V02 | Ch.5 | ~17 million people (2011) | ⚠️ | Dated (2011) | "About 17 million" with the year, or re-check. |
| V03 | Ch.5, captions | Since 1 Jul 2025: four provinces + Cần Thơ; Trà Vinh now in Vĩnh Long | ✅ | VietNamNet; VnEconomy; Vietnam Briefing | Note that former **Long An** joined **Tây Ninh**. When V13 names 2020 provinces, say "then-province". |
| V04 | Ch.5 | Mean 0.82 m; 75% below 1 m, 12 million people | ⚠️ | 0.82 m ✅ (Minderhoud 2019, WUR/UU/DOAJ); the 75% / 12 million part was not found | Use 0.82 m only. |
| V05 | Ch.5 | 1.1 cm/yr subsidence from pumping; >2.5 cm in places | ✅ | Minderhoud 2017 abstract (PMC); UU news | "**Model estimates**". Add that pumping is the main, but not the only, cause. |
| V06 | Ch.5 | Half the delta below sea level by 2100 | ⚠️ | Not re-checked; scenario-dependent | Give the scenario, or omit. |
| V07 | Ch.5 | ~160 Mt/yr historically; decline from dams and mining | ✅ (decline) | Darby (lead author's comment); NASA EO (lower sediment loads) | Numbers ESTIMATE. |
| V08 | Ch.5 | Darby: 52.6 Mt decline, 33.0 Mt from cyclones | ✅ | Abstract (Southampton/Exeter repositories) | "One study in *Nature* found…"; it covers 1981–2005 only. |
| V09 | Ch.5 | Planned dams could trap ~96% | ⚠️ | NASA EO cites an MRC estimate of ~97% blocked by 2040 | "**Nearly all**, if every planned dam is built (model estimates)". |
| V10 | Ch.5 | 50 vs 6.2 Mt/yr sand | ✅ | Hackney 2020 abstract; Southampton news ("five to nine times") | "**Several times more sand is dug out than the river brings down, by one study's estimate.**" |
| V11 | Ch.5 | Eslami: salinity rising despite more upstream dry-season flow; beds down 2–3 m | ⚠️ | Finding ✅ (PMC6904557); the "2–3 m" was not seen | Drop "2–3 m". Keep the ATTRIBUTED finding. |
| V12 | Ch.5 | 2015–16: worst saltwater intrusion in 90 years | ✅ | UNDP Viet Nam 2016 report; ReliefWeb ("worst drought in 90 years") | Attribute to the UN Development Programme. |
| V13 | Ch.5 | 2020: five provinces declare emergencies; 110 km inland | ✅ | Vietnam News / Tuoi Tre 5 Mar 2020; VietNamNet; UN Viet Nam (7 Mar; 50–110 km) | "**Up to about 110 km inland**". |
| V14 | Ch.5 | Vietnam's own dams on the Sesan and Srepok | ⚠️ | Not re-checked | Good balance point; re-check before use. |
| V15 | Ch.5 | Resolution 120 (2017) | ⚠️ | Not re-checked | Re-check before use. |

### Part M: Myanmar, the overlooked upstream connection

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| M01 | Ch.6, Short 3 | ~3% of the basin, in eastern Shan State | ⚠️ | MRC 2005 table only; others ~4% | "**About 3%**" (MRC). |
| M02 | Ch.6 | ~2% of the flow | ⚠️ | Not re-checked | "**A small share of the water**". |
| M03 | Ch.6 | Border runs along the Mekong, 234–238 km | ✅ | CIA WFB archive (IndexMundi, 238 km); *The Star* (234); Tourism Laos (230) | "About 235 km". Don't use "180 km" or "100 km". |
| M04 | Ch.6 | ~10 km of China–Myanmar border on the Mekong | ⚠️ | Wikipedia only (unsourced) | "**A short stretch**", or omit. |
| M05 | Ch.6 | 15 Jan 1896, thalweg from the Nam Hok to China | ✅ | London Gazette 26701; FRUS 1896 d113; Hansard 1896 | — |
| M06 | Ch.6 | 1993 survey; friendship bridge 2015; border gate 2018 | ⚠️ | Not re-checked | Optional; re-check. |
| M07 | Ch.6 | One plant ≥15 MW in Myanmar's part of the basin | ⚠️ | Single dataset | Attribute (CGIAR dataset, 2024). |
| M08 | Ch.6 | Dialogue partner since 1996; reason "only 3%" | ✅ (status) | VOA Khmer; MRC press 2006; GIZ "20th year" brochure | The stated reason is ⚠️: attribute it or omit it. |
| M09 | Ch.6 | W-MRC: Myanmar "does not significantly rely on" the Mekong | ⚠️ | Unsourced encyclopaedia sentence | Don't use. |
| M10 | Ch.6 | LMC member; 2000 Tachileik navigation agreement; patrols from Dec 2011 | ✅ (patrols) | ep16 FACTCHECK L07 (Reuters, *Bangkok Post*); MFA readouts list Myanmar in the LMC | Re-check the 2000 Tachileik agreement before use. |
| M11 | Ch.6 | LMC FMM at Bagan, July 2022; "lifeline" | ✅ (event) | PRC MFA; China Daily: **7th LMC FMM, Bagan, 4 Jul 2022** | "Lifeline" is OPINION, attributed to *The Irrawaddy*. |
| M12 | Ch.6 | LMC Special Fund money | ⚠️ | Single source each | Attribute, or omit. |
| M13 | Ch.6 | Arsenic in the Kok, Sai and Ruak; PCD Mar 2026 | ✅ (with fix) | Nation Thailand (PCD round 16); Mongabay 2025 and May 2026; NPR 2025; Al Jazeera Nov 2026 | Fix 8: **the Ruak was within limits in March 2026**. |
| M14 | Ch.6 (reveal) | 4–5 Jul 2026 study; up to 2,790 MW; "largest proposed on the lower Mekong"; "first to span two countries" | ❌ | Section 1, row 1 | Fix 1. |
| M15 | Ch.6 | Rules gap; "total surprise"; sediment and fish impacts; "stunt" | ✅ | *Bangkok Post* opinion; Stimson; SCMP; ICSF | Eyler's "part of Myanmar's new push to look like a legitimate government" and SCMP's "political stunt" are OPINION, attributed. |
| M16 | Ch.6 | The lower basin begins at the Golden Triangle | ✅ | ep16 FACTCHECK G01 | — |

### Part P: the politics of water

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| P01 | Ch.7 | Mekong Committee, Sept 1957; LBJ's "T.V.A." line | ⚠️ | Not re-checked | Re-check (Jacobs 2002). |
| P02 | Ch.7 | 1995: notify and consult; no veto | ✅ (core) | Stimson 2026 (proposals go to the MRC "for a period of review"); Mongabay 2026 commentary; Xayaburi record (L06) | The 1975 "prior approval" wording is ⚠️, not re-checked. |
| P03 | Ch.7 | Four members; dialogue partners | ✅ | VOA Khmer; GIZ | — |
| P04 | Ch.7 | LMC proposed Nov 2014 (Nay Pyi Taw); launched Sanya, 23 Mar 2016 | ✅ (2016) | PRC MFA and CGTN, 23 Mar 2026 (tenth anniversary of the first leaders' meeting) | The 2014 proposal was not re-checked. |
| P05 | Ch.7 | Critics vs China on LMC | ✅ (as opinion) | ISEAS Perspective 2022/116 (Hoang Thi Ha); PRC MFA 2026 | OPINION, both sides attributed. |
| P06 | Ch.7 | Eyes on Earth findings | ✅ (as DISPUTED) | Stimson 2020; Tsinghua report's summary of it; Stimson 2021 | No Basist quote. |
| P07 | Ch.7 | Correction and critiques | ✅ | Stimson 2021; Aalto WDRG | The correction is the authors' own account. The Chulalongkorn critique was not re-checked. |
| P08 | Ch.7 | Tsinghua/IWHR "can generally alleviate drought" | ✅ (attributed) | Tsinghua PDF summary; CGTN 22 Jul 2020; Aalto critique | Note the report's own hedges. |
| P09 | Ch.7 | MRC: "not the primary driver"; less water held in 2019 | ✅ (core) | Water Power Magazine; UCAN/Examiner; PreventionWeb | Drop "less held in 2019 than 2018/20/21" unless it is read. |
| P10 | Ch.7 | MDM 9.3% (2020) and the "core driver" quote | ⚠️ | "Core driver" ✅ (MDM findings); 9.3% not found (11% for 2021 found) | No percentage in narration. |
| P11 | Ch.7 | 19 Jul 2019 lowest "in a century"; <1.5 m vs 8 m | ⚠️ | Reuters 2019 (1.5 m vs 8 m ✅); MRC (18 Jul 2019: Chiang Saen 1.3 m below its recorded minimum; June–Oct lowest in nearly 30 years); "century" is media framing (NatGeo, Thai PBS) | "**the lowest levels the river commission had ever recorded at some stations**". |
| P12 | Ch.7, Short 2 | Blue Mekong, Nov 2019 | ✅ (event) | NASA EO; NatGeo; RFA; VOA | Cause DISPUTED. Dates fix 5. |
| P13 | Ch.7 | Near-real-time hydropower data; only Thailand and Laos share | ⚠️ | Single source each | Attribute. |
| P14 | Ch.7 | Funan Techo: 180 km; 5 Aug 2024; 2028 | ✅ | *The Star*/Reuters 12 Apr 2026; AP via W-FTC | Dimensions and costs not re-checked: leave them out or re-check. |
| P15 | Ch.7 | Notify-only position; 0.053% of flow | ⚠️ | Not re-checked | ATTRIBUTED to Cambodia's government; "**impacts not yet independently assessed**". |
| P16 | Ch.7 | Section I stalled; Section II April 2026 | ✅ | *The Star* (11 Apr 2026); BHRRC; Mongabay Feb 2026 | Re-check at lock. |
| P17 | Ch.7 | Overlapping forums since 1992 | ⚠️ | Not re-checked | Low risk; re-check the years. |
| P18 | Ch.7 | Cogels 2007 defended the dams | ⚠️ | Single | Optional. |

### Part W: who owns a river?

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| W01 | Ch.8 | "Reasonable and equitable utilization"; no veto | ✅ | As P02 | — |
| W02 | Ch.8 | China and Myanmar outside; China prefers dialogue status | ✅ | VOA Khmer; Nation Thailand ("unlikely to become a full member") | — |
| W03 | Ch.8 | 1999 World Bank paper; the MRC "always wanted" them | ⚠️ | Not re-checked | Optional. |
| W04 | Ch.8 | UN Watercourses Convention; only Vietnam a party | ⚠️ | IISD; SIWI; IWRA 2023; CIL table; *TEL* 2022 | Section 1, row 8f. Re-check treaties.un.org. |
| W05 | Ch.8 | ~60% of river flow crosses borders | ⚠️ | UN-Water: "60 per cent of the world's freshwater flows" | Fix 9. |
| W06 | Ch.8 | No war fought over the Mekong | ⚠️ | Not re-checked | Hold. If used: "no country has gone to war over the Mekong" as an observation, never "water wars are coming". |
| W07 | Ch.8 | Pa Mong postponed | ⚠️ | Single chain | Attribute. |
| W08 | Ch.8 | Thai fisher: "Please don't build any more dams. Enough is enough." | ✅ | VOA (Vijitra Duangdee, Nong Khai, c. Apr 2021); VOA Learning English adaptation | Anonymous; OPINION; give "VOA, 2021". |

### Part N: 2026 news

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| N01 | Ch.8 | 23 Mar 2026: LMC tenth anniversary; "LMC 2.0"; master plan | ✅ | PRC MFA; People's Daily; Nation Thailand; CGTN | — |
| N02 | Ch.8 | 25 Mar 2026: Cooperation Week | ⚠️ | Not re-checked | Optional. |
| N03 | Ch.8 | 4 Nov 2026: 11th LMC FMM; "new golden decade" | ✅ | PRC MFA; CGTN; Global Times | — |
| N04 | Ch.8 | 20 Nov 2026: 33rd MRC Council, Hanoi | ✅ | VNA/VietnamPlus; MAE; VnEconomy (2025) | — |
| N05 | Ch.8 | MRC–China–Myanmar 30-year event, Q3 2026 | ⚠️ | Not confirmed | Don't use. |
| N06 | Ch.6 | 4–5 Jul 2026 border-dam study | ✅ (the deal) | As M14 | Date: 4 July. Labels: fix 1. |
| N07 | Ch.3 | Aug 2026: Pak Beng works | ✅ | RFA 6 Aug 2026; MRC (main works from Oct 2026) | Attribute. |
| N08 | Ch.8 | Mongabay commentary, Mar 2026 | ✅ | Confirmed to exist (news.mongabay.com 2026/03) | OPINION, attributed. |
| N09 | — | "October 2026 Thai petition" is a misdated 2019 event | ✅ | Agree with the sheet | Never use as 2026. |

### Part H: empires and history

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| H01 | Ch.1/8 | French expedition 1866–68 | ⚠️ | Not re-checked | Re-check (Keay 2005). |
| H02 | Ch.6 | 1893 crisis; 1896 line | ⚠️ (1893) | 1896 ✅ (M05); 1893 not re-checked | — |
| H03 | — | Wartime ordnance in the Cambodian Mekong | ⚠️ | Single | Optional. |

### Framing rows (brief, story paragraph, reveals, hooks, script-safe facts, timeline, first mentions, visuals)

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| F01 | Cold open (owner's hook) | "…the river … is being **controlled** by decisions made hundreds or thousands of kilometres upstream. This is the reality facing millions" | ⚠️ | C06 and P09: dams **shape** the timing of the flow; the MRC put rain first for 2019–21 | "…is being **shaped** by decisions made hundreds or thousands of kilometres upstream." The distances are fine (Jinghong to Chiang Saen is hundreds of km; to the delta, thousands). The ending must answer "controlled?" with "no one controls it alone". |
| F02 | Brief | "Around 65 million … **depend** on its resources" | ⚠️ | Section 1, row 2 | "live in the lower basin". |
| F03 | Title | "The River That Connects Six Countries" | ✅ | R01 | — |
| F04 | Alt. title, thumbnail | "Who Controls the Mekong?" | ✅ | A question; the film answers it (D1–D9) | Pay it off: China holds the most storage, but no single country controls the river, and the rules bind only four. |
| F05 | Story paragraph | "…to study **the biggest dam yet proposed** on the lower Mekong" | ❌ | Sambor, 3,300 MW proposed in 1994 | Fix 1. |
| F06 | Story paragraph | "sinking **several times faster** from groundwater pumping than the sea is rising" | ⚠️ | 1.1 cm/yr vs global sea-level rise of ~3–4.5 mm/yr ≈ 2.5–3.5× | "**two to three times faster on average**", or just "faster". |
| F07 | Story paragraph | "Chinese state companies run the Lao grid" | ⚠️ | L09: only the ≥230 kV network; a majority-owned JV | Fix 10. |
| F08 | Story paragraph, global frame | "About 60% of the world's river flow crosses borders" | ⚠️ | W05 | Fix 9. |
| F09 | Reveal 1 | "larger than any dam proposed so far on the lower Mekong, and the first spanning two countries" | ❌ | Section 1, row 1 | Fix 1. |
| F10 | Reveal 2 | "the delta is sinking about **ten times faster** from groundwater pumping than the sea is rising" | ❌ | Minderhoud 2017: 1.1 cm/yr on average; "almost an order of magnitude" holds only against older sea-level rates, or in hotspots (>2.5 cm/yr) | Fix 2. |
| F11 | Reveal 3 | Blue river; clear water was bad news | ✅ | P12 | Keep "debated causes". |
| F12 | Alternate reveal | 1995 boat ran aground | ⚠️ | Section 1, row 9 | Drop. |
| F13 | Alternate reveal | About eight times more sand dug out than the river brings | ✅ (ESTIMATE) | V10 | "**Roughly eight times, by one study's estimate**". |
| F14 | Alternate reveal | Most of the 1981–2005 sediment loss due to fewer storms | ✅ (attributed) | V08 | "One study found…". |
| F15 | Alternate reveal | The 1896 border | ✅ | M05 | — |
| F16 | Hook | "Shared by six countries. Only four of them signed the rules." | ✅ | P03, W02 | — |
| F17 | Hook | "Every year, one river in Cambodia stops, and flows backwards." | ✅ | K02 | — |
| F18 | Hook | "In 2019 one of Asia's muddiest rivers suddenly turned blue. … Scientists were alarmed." | ⚠️ | NASA EO (spread over months from Nov 2019); VOA ("experts say … worrying sign") | "**In late 2019, the muddy Mekong turned blue. It looked beautiful. Experts warned it was a bad sign.**" |
| F19 | Script-safe fact 18 | "…the largest yet proposed on the lower Mekong" | ❌ | As F05 | Fix 1. |
| F20 | Script-safe fact 12 | "sink about a centimetre a year, faster than the sea is rising" | ✅ | V05 | Add "according to model estimates". |
| F21 | Script-safe fact 14 | US-funded study; China rejected it; MRC found failed rains the main cause | ✅ | P06, C13, P09 | — |
| F22 | Script-safe fact 17 | ~235 km border; 1896 | ✅ | M03, M05 | "agreed by Britain and France in 1896". |
| F23 | Carousel timeline 7 | "2026: … the biggest dam yet proposed on the lower Mekong" | ❌ | As F05 | "**2026: Laos and Myanmar agree to study a giant dam on their border river.**" |
| F24 | Master timeline | "Jan 2020: Don Sahong fully operating" | ⚠️ | L07 | "Early 2020: Don Sahong begins operating." |
| F25 | First mention: Mekong | "…Southeast Asia's longest river, which flows **from Tibet** through six countries…" | ⚠️ | R02 (the source is in Qinghai) | "**…which flows from the Tibetan Plateau in China through six countries to the sea in Vietnam**". "Longest in Southeast Asia" was not re-checked; drop it, or re-check. |
| F26 | First mention: MRC | "set up in 1995 by Cambodia, Laos, Thailand and Vietnam to share information and consult" | ✅ | P02, P03 | — |
| F27 | First mention: LMC | "a forum China launched in 2016 with all five downstream countries" | ✅ | N01, P04 | — |
| F28 | First mention: run-of-river | "…does not store a whole season of water, but **still blocks** fish and sediment" | ⚠️ | Xayaburi has a fish pass and sediment flushing (claimed); impacts are debated | "…but **can still block** fish and sediment". |
| F29 | Safety notes | "Myanmar's military-led government" (2026 deal) | ⚠️ | BLUEPRINT (current government from Apr 2026); Stimson calls him a "disputed president" | "**Myanmar's government, led since April 2026 by the former coup leader Min Aung Hlaing**", with the BLUEPRINT election clause at first mention. Re-check at lock. |
| F30 | Visual sources A, photo story 2 | NASA EO image 146209, "Nov/Dec 2019" | ❌ | NASA EO page (search): Landsat 8, **January 2015 vs January 2020**, near Huay Xai | Fix 5. |
| F31 | "Three ordinary people" verdict | Documented accounts exist for all three roles | ✅ (with fix 4) | Section 1, row 10 | The NPR wording ❌ (Q03). |
| F32 | Global connection | "the United States funded the satellite study" | ⚠️ | Not re-checked (US–Lower Mekong Initiative / Pact, via the sheet's search) | "**funded through a US government programme**", attributed to the study's own credits; re-check. |
| F33 | Reveal 1, D14 | Myanmar is not bound by the 1995 Agreement | ✅ | *Bangkok Post* opinion; Stimson; Mekong Memo | — |

### Quote rows (Published interviews table)

| # | Speaker (on screen) | Quote | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| Q01 | Thai fisher, Reuters 2019 | "What I have seen this year has never happened before." | ⚠️ | The story exists (Euronews, Stabroek, Yahoo); the words were not found | Paraphrase: "**Fishers told Reuters they had switched to finer nets and were earning much less.**" |
| Q02 | Thai fisher, VOA | "Please don't build any more dams. Enough is enough." | ✅ | VOA; VOA Learning English; ODM | "A fisher in Nong Khai, Thailand, told VOA in 2021…". Anonymous; OPINION. |
| Q03 | Cambodian fisher, NPR 2019 | "Last year, I could catch about ten kilos of fish a day. But today, you see I caught only three." | ❌ | NPR 9 Nov 2019 and member stations: about **22 pounds** a day the year before, now about a third | Fix 4. |
| Q04 | Cambodian fisher, Reuters 2021 | "There are no big fish anymore." | ⚠️ | Story exists (Inquirer, *The Star*, StreetInsider, 8 Mar 2021); the words were not found; the fisher quoted in the summaries is 32, not 57 | Don't quote. Use NPR (fix 4). |
| Q05 | Tour-boat owner, Reuters 2020 | "People in Kampong Khleang are fishermen without fish." | ⚠️ | The headline "Fishermen without fish as Cambodia's river reversal runs late" ✅; the speaker's line was not seen | Quote the **headline**, credited to Reuters, 2020. |
| Q06 | Vietnamese rice farmer, Al Jazeera 2020 | "The river is dead." | ✅ | Al Jazeera 22 Apr 2020 (two separate summaries: a rice farmer in Bến Tre) | "**A rice farmer in Bến Tre told Al Jazeera in 2020: 'The river is dead.'**" Anonymous. Same article: "this year, Tonle Sap did not fill up". |
| Q07 | Vietnamese farmer, AFP 2024 | "It's a waste leaving the rice field empty…" / "I have to change to raising cows instead." | ⚠️ | AFP 20 Mar 2024 (phys.org, Borneo Post): "raising cows" ✅; "a waste…" not found | Use only "I have to change to raising cows instead." |
| Q08 | Marc Goichot, WWF | "Basically the entire system is under stress and changing." | ⚠️ | The Reuters 2021 summaries paraphrase him (dams and sand mining can contribute) | Paraphrase, attributed. |
| Q09 | PRC MFA, 2016 | "overcome its own difficulties to offer emergency water flows" | ⚠️ | China Daily: "for emergency use"; the exact words were not seen | Paraphrase: "China said it would release water for emergency use." |
| Q10 | MRC, 2019–21 low-flow report | "not the primary driver … worsening climate and unusually low rainfall" | ✅ | Water Power Magazine; UCAN; PreventionWeb | — |
| Q11 | Stimson, on the MRC report | "a severe lack of rainfall between 2019 and 2021 was the core driver of low annual flows" | ✅ | MDM findings page (search); VnExpress | — |
| Q12 | Brian Eyler, Stimson | "a total surprise" (Lao–Myanmar dam) / "The construction has quietly begun" (Pak Beng) | ✅ / ⚠️ | "Total surprise": Stimson; ICSF. "Quietly begun": RFA 6 Aug 2026; speaker not confirmed | Use "a total surprise". For Pak Beng, credit "RFA reported…". |
| Q13 | Wang Yi | "usher in a new golden decade of the LMC together" | ✅ | PRC MFA; CGTN | — |
| Q14 | Lyndon B. Johnson (as reported) | "dwarf even our own T.V.A." | ⚠️ | Not re-checked | Re-check (Jacobs 2002). |

---

## 3. The 34 hand-off claims (summary)

| # | Item | Result |
|---|---|---|
| 1 | R01–R02 | ✅ six countries and Lancang; ⚠️ "Tibetan Plateau", not "Tibet" |
| 2 | R03 length | ⚠️ keep the hedge ("nearly 5,000 km") |
| 3 | R04–R05 | ⚠️ attribute to the MRC; rounded shares |
| 4 | R06–R06b | ✅ "65 million **live in**" (MRC 2016); never "depend" |
| 5 | R07 | ⚠️ attribute to the MRC (2005) |
| 6 | R10–R13 | ⚠️ not re-checked; K07 ✅ replaces R12 |
| 7 | C01–C04 | ✅ Manwan first; 11 large dams; ~50% of active storage; C03 years ⚠️ |
| 8 | C06 | ✅ |
| 9 | C08–C10 | ✅ (2016 release "mid-March into April"; data 2002 and 22 Oct 2020) |
| 10 | C12 | ⚠️ **drop** |
| 11 | L02–L04 | ⚠️ attribute; "most of its electricity is exported" |
| 12 | L05–L06 | Xayaburi ✅; L06 ⚠️ re-check |
| 13 | L07–L08 | Don Sahong ⚠️ ("early 2020", 325 MW now); L08 ✅ (72%, 2030; Pak Beng) |
| 14 | L09–L10 | EDL-T ✅; debt ⚠️ attributed |
| 15 | K02–K07 | Reversal ✅; protein ✅ ("about three-quarters", 2013); areas and 1.2 m ⚠️ |
| 16 | K08 | ⚠️ (late 2019 and 2020; record lows 2020–21; cause DISPUTED) |
| 17 | V01–V03 | ✅ (V02 dated) |
| 18 | V04–V06 | 0.82 m ✅; 1.1 cm ✅ (model); V06 ⚠️ |
| 19 | V08–V11 | Darby ✅; Hackney ✅; Eslami ✅ (drop "2–3 m"); Kondolf 96% ⚠️ |
| 20 | V12–V13 | ✅ |
| 21 | M01–M06 | Border length and 1896 ✅; 3% and 2% ⚠️; M04 ⚠️; M06 ⚠️ |
| 22 | M08–M10 | Dialogue partner 1996 ✅; patrols ✅; 2000 agreement ⚠️ |
| 23 | M13 | ✅, but the Ruak was within limits in March 2026 |
| 24 | **M14–M15 (reveal)** | **Deal ✅ (4 Jul 2026; companies; up to 2,790 MW; 34 months). "First to span two countries" ❌. "Largest yet/ever proposed" ❌; "larger than any other dam built or now planned" ✅ attributed. Rules gap ✅.** |
| 25 | P01–P02 | P02 core ✅; P01 ⚠️ |
| 26 | P04 | ✅ (2016) |
| 27 | P06–P10 | ✅ as DISPUTED and attributed; 9.3% ⚠️ (not found); no Basist quote |
| 28 | P11 | ⚠️ "lowest on record at some stations", not "in a century" |
| 29 | P12 | ✅ event, DISPUTED cause; NASA dates ❌ in visuals |
| 30 | P14–P16 | ✅ (Section II, 11 Apr 2026; Section I stalled); 0.053% ⚠️ attributed |
| 31 | N01–N04 | N01, N03, N04 ✅; N02 ⚠️ |
| 32 | W04–W05 | ⚠️ (re-check treaties.un.org; reword the 60%) |
| 33 | Quotes | Q02, Q06, Q10, Q11, Q13 ✅; Q03 ❌; the rest ⚠️ (paraphrase) |
| 34 | Owner photos | Section 4 |

---

## 4. Photos and visuals

### 4a. Commons (metadata re-read 30 Dec 2026, API, after `Retry-After`)

| File | Licence and date (Commons) | Ruling |
|---|---|---|
| Nuozhadu Dam 2024, Lancang River.jpg | CC BY-SA 4.0 · 3 Feb 2024 · CaiDie | ✅ "Nuozhadu Dam, Yunnan, 2024. Photo: CaiDie / CC BY-SA 4.0" |
| Mekong River on the Laos-Myanmar border.jpg | CC0 · 4 Jul 2025 · EmeraldRange | ✅ "The Mekong on the Myanmar–Laos border, 2025". Note the date: one year to the day before the dam deal. Don't imply the photo shows the dam site. |
| Xayaburi Mainstream Mekong Dam (5602997343).jpg | CC BY 2.0 · 23 Mar 2011 · Prince Roy (Flickr) | ✅ "Xayaburi dam site, 2011 (before construction)" |
| Kampong Khleang Village.jpg | CC BY 2.0 · 23 Nov 2023 · Radek Kucharski | ✅ "Kampong Khleang, Tonle Sap, 2023". Check for identifiable faces. |
| Mekongmembersangkor.jpg | Public domain (author "undetermined" on Commons) | ✅ "Engraving, 1873 (Garnier/Doudart de Lagrée)". Credit as public domain. |
| Mekong river basin.png | CC BY-SA 4.0 · 19 Jan 2018 · Shannon1 | ✅. Better to redraw from it with MRC areas. |
| Other Commons rows (Kampong Khleang 2018 series, ESA Sentinel, Garnier engravings, MRC banner, Golden Triangle 2) | Not re-read (rate limit) | ⚠️ Confirm before `VISUALS.md` is locked. The ESA "Attribution" licence must be checked against ESA's terms. |
| NASA EO "Mekong Turns from Brown to Blue-Green" (146209) | NASA, public domain (NASA media policy); page not opened | ❌ in the sheet's date: **Landsat 8, January 2015 vs January 2020**, near Huay Xai (fix 5). |

### 4b. The owner's screenshots (`images/raw/`)
Not re-viewed in this pass. I agree with the sheet's rulings:
- `china_dam_aerial.png`: **unidentified**. Caption it "A Chinese dam on the upper Mekong (Lancang)". Don't caption it as
  Jinghong.
- `dam_laos_aerial.png`: **probably Xayaburi, not confirmed.** Caption generically: "A dam on the Mekong mainstream in Laos".
- `river_high.png` / `river_low_sandbars.png`: "same place, different season". No date, and never "the same year".
- Blur or use wide for `fish_trader_boat.png` and `delta_cracked_field.png`; no close crops of the children in
  `floating_village.png`.
- `delta_islands.png`: Trà Vinh "(now part of Vĩnh Long province)" ✅ (V03).
- Licence: all of these are screenshots of other people's photos ("Photo via <site>"). Keep any watermark. Rights are an owner
  decision (section 6).

---

## 5. Fix list (for the Research and Storytelling agents)

Fixes 1–6 clear the ❌ rows. The rest are hedges for ⚠️ rows likely to be scripted.

1. **M14, F05, F09, F19, F23 (the reveal).** Safe wording:
   - "In July 2026, during a state visit by Myanmar's president, companies from Laos and Myanmar signed a deal to study a dam of up
     to 2,790 megawatts on the stretch of the Mekong that forms their border.
   - According to analysts, it would be larger than any other dam built or now planned on the lower Mekong.
   - It is only a study. There is no site, no design and no buyer yet.
   - And Myanmar is not bound by the 1995 rules that Laos signed."

   Drop "the first to span two countries" and "the largest ever / yet proposed". Date: "4 July 2026" or "July 2026".
   "Laos and Myanmar agreed to study…" is acceptable, as the two states' media put it. Carousel: "2026: Laos and Myanmar agree to
   study a giant dam on their border river."
2. **F10 (Reveal 2).** "The delta is sinking **faster** than the sea is rising: about a centimetre a year on average from
   groundwater pumping, according to model estimates, and more than 2.5 cm in some places." Never "ten times".
3. **Q03 and the other quotes.** Quote only the ✅ words (Q02, Q06, the "raising cows" line in Q07, Q10, Q11, "a total surprise",
   Q13). Paraphrase every ⚠️ quote with the outlet and year. All private people stay anonymous on screen.
4. **The three ordinary people:**
   - **Thai fisher:** "A fisher in Nong Khai, Thailand, told VOA in 2021: 'Please don't build any more dams. Enough is enough.'"
     (OPINION). For 2019 colour, Reuters: the river was under 1.5 m deep at Nakhon Phanom, against an average of 8 m.
   - **Cambodian fisher:** "A fisher on the Tonle Sap told NPR in 2019 that a year earlier he caught about 10 kilos of fish a day.
     Now he caught about a third of that." This is a paraphrase, not a quote; NPR gave 22 pounds.
   - **Vietnamese farmer:** "A rice farmer in Bến Tre told Al Jazeera in 2020: 'The river is dead.'" Optional second voice: "A
     farmer told AFP in 2024: 'I have to change to raising cows instead.'"
5. **F30 (NASA images).** "Landsat 8, January 2015 and January 2020, near Huay Xai, Laos. Image: NASA Earth Observatory (public
   domain)". Re-confirm when the page can be opened.
6. **K12 (Cambodia).** "In 2020 Cambodia put its own plans for dams on the Mekong mainstream on hold for ten years. Prime Minister
   Hun Manet reaffirmed that in 2023." Not "cancelled" or "ruled out".
7. **K08 (Tonle Sap).** "In 2019 and again in 2020, the river reversed late. In 2020 and 2021 the flow into the lake was the lowest
   the river commission had recorded. The commission blamed record-low rainfall first. Others also point to upstream dams."
   (DISPUTED tag on the cause.)
8. **M13 (arsenic).** "Thai government tests have found arsenic above safe limits in the Kok and Sai rivers, which flow from
   Myanmar's Shan State, and at points on the Mekong itself. Reports link it to unregulated mining upstream." Don't say the Ruak
   was over the limit in 2026.
9. **W05 (and F08).** "About 60% of the world's fresh water flows through river basins shared by two or more countries
   (UN-Water)."
10. **L09 (and F07).** "A company majority-owned by China Southern Power Grid now runs Laos's high-voltage grid under a 25-year
    concession." 90% only as "reportedly".
11. **R06 (and F02).** "About 65 million people live in the lower Mekong basin, according to the Mekong River Commission."
12. **F01 (owner's hook).** "controlled" → "**shaped**". The ending answers "Who controls the Mekong?" with: no single country does,
    but the country upstream holds the most storage, and the rules bind only four.
13. **C02.** "China has built 11 large dams on its stretch of the river" (Mekong Dam Monitor), or "about a dozen".
14. **L07 (and F24).** "Don Sahong began operating in early 2020." Leave out the MW, or say 325 MW (since 2024).
15. **P09–P10 (the drought dispute).** "The river commission found failed rains were the main cause of the 2019–21 low flows.
    Researchers who track the dams say the dams still made the dry years worse." No 9.3%. No Basist quote. DISPUTED tag. Always
    pair the US-funded study with the MRC finding.
16. **P11.** "the lowest levels the river commission had recorded at some stations", not "lowest in a century".
17. **P12 and F18 (blue river).** "In late 2019, the muddy Mekong turned blue-green, because it was carrying much less sediment.
    Experts warned it was a bad sign." The cause is DISPUTED (dams vs low flow).
18. **V04.** "On average, the delta is only 82 centimetres above sea level." Drop "75% / 12 million below 1 m".
19. **V08, V10, V11.** "One study found…" for each. Sand: "several times more sand is dug out than the river brings down, by one
    study's estimate". Eslami: drop "2–3 m".
20. **V03 / V13 (provinces).** "the then-provinces of …" for 2020. Trà Vinh "now part of Vĩnh Long". Long An is now in Tây Ninh.
21. **M03.** "about 235 km". Never "100 km" or "180 km".
22. **M04.** "a short stretch of the China–Myanmar border", or omit.
23. **M08.** The status ✅. The reason ("only 3%") must be attributed, or omitted.
24. **C12.** Drop the 1995 boat anecdote unless *The Economist* (1995) or NatGeo's text is read. If it is, use the cautious form
    in section 1, row 9.
25. **C08.** "from mid-March into April 2016". Paraphrase the MFA ("release water for emergency use").
26. **F25 (first mention).** "the Mekong, which flows from the Tibetan Plateau in China through six countries to the sea in
    Vietnam".
27. **F28 (first mention).** "a dam that does not store a whole season of water, but can still block fish and sediment".
28. **F29 (Myanmar's government).** Use the BLUEPRINT current-government line at first mention. Re-check it at lock.
29. **W04.** "Of the six Mekong countries, only Vietnam has joined the UN treaty on shared rivers", re-checked on
    treaties.un.org at lock.
30. **Not re-checked rows.** Before any ⚠️ "not re-checked" row goes into narration, it needs one independent source. Those rows
    are R02–R05, R07, R09–R13, C03, L01, L06, K03–K05, V06, V14–V15, M01–M02, M06, M10 (2000 agreement), P01, P15, P17, W03, W06,
    H01–H03 and Q14.
31. **Balance tags.** Keep the sheet's labels: ESTABLISHED for C06 and K02; ATTRIBUTED for V08, V10 and V11; DISPUTED for D1, the
    K08 cause and the P12 cause; OPINION for L13, M15's "stunt", P05, Q02 and the Irrawaddy "lifeline".

---

## 6. For the owner to decide

1. **The hook word.** "Controlled" → "shaped" (fix 12). It keeps the hook's force without telling viewers the conclusion before
   the evidence.
2. **A Thai *farmer*.** No published account was found. Choose one:
   - use the Thai **fisher** (VOA 2021);
   - or approve a clearly labelled "Illustration" composite.
3. **Third-party screenshots.** All 14 owner photos are other people's pictures. Choose one:
   - ask for permission and credit each site;
   - or swap in the Commons equivalents (section 4a).
4. **Burmese terms.** None of the Mekong terms are in `GLOSSARY.md`: မဲခေါင်မြစ်, မဲခေါင်-လန်ချန်း, ရေကာတာ, and the descriptive forms
   for the MRC, the Tonle Sap and the delta. Confirm them and add them, or keep the names in Latin letters.
5. **Naming the companies in the dam deal.** Phongsupthavy Group and Primus Sapphire Power are named in state and trade media, and
   nothing alleges wrongdoing. Naming them is optional. "Companies from Laos and Myanmar" is enough on screen.

---

## Counts

| | ✅ | ⚠️ | ❌ | Rows |
|---|---|---|---|---|
| R: river of six nations | 2 | 14 | 0 | 16 |
| C: China | 9 | 4 | 0 | 13 |
| L: Laos | 4 | 10 | 0 | 14 |
| K: Cambodia | 5 | 8 | 1 | 14 |
| V: Vietnam | 8 | 7 | 0 | 15 |
| M: Myanmar | 8 | 7 | 1 | 16 |
| P: politics of water | 11 | 7 | 0 | 18 |
| W: who owns a river | 3 | 5 | 0 | 8 |
| N: 2026 news | 7 | 2 | 0 | 9 |
| H: history | 0 | 3 | 0 | 3 |
| F: framing rows | 15 | 12 | 6 | 33 |
| Q: quote rows | 6 | 7 | 1 | 14 |
| **Total** | **78** | **86** | **9** | **173** |

Q12 is split (✅ "a total surprise", ⚠️ "quietly begun"); it is counted once, as ✅.

**FAIL** for now: 9 ❌ remain on the sheet. Once fixes 1–6 are applied, and the ⚠️ rows are used only with the hedges above, the
sheet is fit for scripting. A full fact-check of `SCRIPT-DRAFT.md`, the Shorts, the carousel, the Burmese lines and the upload text
is still required before production.

### Sources used at this stage (beyond the research sheet's own)

**Reached through search summaries; not opened directly.**

The Lao–Myanmar dam (M14–M15):
- *The Star* (ANN), 6 and 8 Jul 2026: https://www.thestar.com.my/aseanplus/aseanplus-news/2026/07/06/myanmar-and-laos-sign-deal-to-study-2790mw-mekong-hydropower-project ·
  https://www.thestar.com.my/aseanplus/aseanplus-news/2026/07/08/laos-myanmar-ink-deal-to-study-2790mw-mekong-hydropower-project
- Energy Global, 7 Jul 2026: https://www.energyglobal.com/other-renewables/07072026/laos-and-myanmar-sign-agreement-for-border-mekong-hydropower-feasibility-study/
- Gridwatch: https://gridwatch.ph/laos-and-myanmar-sign-joint-development-agreement-for-2790-mw-mekong-hydropower-feasibility-study/ ·
  Power Line, 16 Jul 2026: https://powerline.net.in/2026/07/16/laos-and-myanmar-launch-feasibility-study-for-2790-mw-border-hydropower-project/
- KPL: https://kpl.gov.la/detail.aspx?id=101980 · GNLM: https://www.gnlm.com.mm/myanmar-laos-sign-joint-agreement-on-feasibility-study-for-mekong-hydropower-project/ ·
  Nation Thailand: https://www.nationthailand.com/news/world/40068315
- Laotian Times / Tourism Laos: https://laotiantimes.com/2026/07/06/myanmars-leader-wraps-first-asean-visit-in-laos-signs-mekong-dam-study ·
  https://www.tourismlaos.org/2026/07/07/myanmars-leader-wraps-first-asean-visit-in-laos-signs-mekong-dam-study/
- Stimson: https://www.stimson.org/2026/new-mekong-mainstream-dam-announcement-raises-eyebrows/ · SCMP:
  https://www.scmp.com/week-asia/health-environment/article/3361456/myanmar-and-laos-plan-downstream-mekongs-biggest-dam-yet ·
  ICSF: https://icsf.net/newss/proposed-laos-myanmar-mega-dam-raises-eyebrows-concerns-of-risks-to-downstream-mekong-communities/ ·
  *Bangkok Post*, "Myanmar faces Mekong choice": https://www.bangkokpost.com/opinion/opinion/3290392/myanmar-faces-mekong-choice ·
  Mekong Memo: https://www.mekongmemo.com/p/myanmar-20260728

Sambor and the trans-border Pak Chom and Ban Koum dams:
- https://en.wikipedia.org/wiki/Sambor_Dam (source finder) · NHI: https://n-h-i.org/programs/restoring-natural-functions-in-developed-river-basins/mekong-river-basin/cambodia-sambor/
- RFA, Dec 2020: https://www.rfa.org/english/news/laos/dam-12292020161835.html · BenarNews: https://www.benarnews.org/english/news/thai/mekong-dams-12302020163013.html ·
  https://hobomaps.com/BanKoumDamInfo.html

The MRC 65 million:
- MRC BDS 2016: https://lib.ncdd.gov.kh/storage/app/public/test_library/CAT_20653_1/2016-MRC-BDP-strategy-complete-2016-2010-en.pdf ·
  OECD: https://www.oecd.org/en/publications/innovation-for-water-infrastructure-development-in-the-mekong-region_167498ea-en/full-report/component-5.html ·
  GIZ 2025: https://www.giz.de/sites/default/files/media/els-document/2026-04/twc-factsheet-2025-eng.pdf

Dams, storage and flows:
- MDM 2022–23 annual report: https://stimson.org/2023/mekong-dam-monitor-annual-report-2022-2023/ · MDM one-year findings:
  https://www.stimson.org/2022/mdm-one-year-findings/ · Stimson/IUCN 2026: https://www.stimson.org/2026/engineering-the-mekong-how-upstream-dams-are-reshaping-cambodias-flooded-forests/
- Stimson 2019, China's dams: https://www.stimson.org/2019/chinas-mainstream-mekong-dams/ · ISEAS 2022/116: https://www.iseas.edu.sg/articles-commentaries/iseas-perspective/2022-116-chinas-hydro-politics-through-the-lancang-mekong-cooperation-by-hoang-thi-ha/
- Aalto, Räsänen 2017: https://www.aalto.fi/en/news/hydropower-in-china-impacts-the-flow-of-the-mekong-river · ScienceDaily:
  https://www.sciencedaily.com/releases/2017/01/170109092545.htm · Räsänen 2012: https://ideas.repec.org/a/spr/waterr/v26y2012i12p3495-3513.html

The data deal and the 2016 release:
- Yahoo/Reuters, Oct 2020: https://news.yahoo.com/china-signs-pact-share-round-083352362.html · PreventionWeb: https://www.preventionweb.net/news/view/74320 ·
  RFA, Aug 2020: https://www.rfa.org/english/news/china/pledges-08242020185639.html
- *The Diplomat*, 2016: https://thediplomat.com/2016/03/facing-mekong-drought-china-to-release-water-from-yunnan-dam ·
  China Daily, 16 Mar 2016: https://covid-19.chinadaily.com.cn/usa/china/2016-03/16/content_23891785.htm

Xayaburi, Don Sahong and the Lao grid:
- Xayaburi: https://www.bangkokpost.com/business/1768004/xayaburi-plant-kicks-into-gear · https://www.nationthailand.com/in-focus/30368119 ·
  https://ppp.worldbank.org/node/4538
- Don Sahong: https://theedgemarkets.com/article/mega-first-says-its-hydropower-project-laos-has-commenced-operation ·
  https://mega-first.com/don-sahong-hydropower-project · https://thestar.com.my/business/business-news/2024/12/10/mega-first-inks-supplemental-agreements-for-don-sahong-hydropower-project
- Luang Prabang, 72%: https://www.nationthailand.com/news/world/40068878 · Pak Beng: https://rfa.org/english/laos/2026/08/06/mekong-dam-pak-beng-construction/
- EDL-T: https://www.rfa.org/english/news/laos/grid-03162021152622.html · https://www.thestar.com.my/aseanplus/aseanplus-news/2021/03/12/chinese-lao-grid-joint-venture-signs-concession-pact-with-laos-govt ·
  https://thediplomat.com/2024/07/is-laos-planning-to-sell-off-more-of-its-energy-sector-to-china
- Thai court, 2022: https://www.rfa.org/english/news/laos/thailand-sayaburi-08172022184604.html · https://www.bangkokpost.com/thailand/general/2370701/court-throws-out-decade-long-legal-fight-over-laos-dam

The Tonle Sap:
- Stimson 2019: https://www.stimson.org/2019/tonle-sap-lake-finally-begins-to-expand-after-weakened-mekong-monsoon-pulse/ ·
  Jakarta Post / Reuters: https://www.thejakartapost.com/seasia/2020/07/22/fishermen-without-fish-as-cambodias-river-reversal-runs-late ·
  RFA, Jul 2020: https://www.rfa.org/english/news/cambodia/lake-07272020174242.html
- UCAN: https://www.ucanews.com/news/mekong-river-drought-enters-fourth-year/95724 · PreventionWeb: https://www.preventionweb.net/news/mekong-countries-urged-take-bold-actions-river-experiences-three-consecutive-years-low-flows
- Fish protein: https://digitalarchive.worldfishcenter.org/bitstream/handle/20.500.12348/506/3709_WF-3709.pdf · https://www.worldfishcenter.org/node/15172 ·
  https://www.frontiersin.org/articles/10.3389/fsufs.2021.704320/full
- Cambodia moratorium: https://www.thestar.com.my/news/2020/03/18/cambodia-halts-mekong-river-dam-plans-for-10-years ·
  https://manage.thediplomat.com/2023/12/cambodian-pm-affirms-ban-on-mekong-hydropower-projects

The delta:
- Minderhoud 2019: https://research.wur.nl/en/publications/mekong-delta-much-lower-than-previously-assumed-in-sea-level-rise/ ·
  Minderhoud 2017: https://pmc.ncbi.nlm.nih.gov/articles/PMC6192430
- Darby 2016: https://eprints.soton.ac.uk/401212 · Hackney 2020: https://eprints.soton.ac.uk/436012 · https://www.southampton.ac.uk/news/2020/01/mekong-river-sand.page ·
  Eslami 2019: https://pmc.ncbi.nlm.nih.gov/articles/PMC6904557
- Rice share: https://van.nongnghiepmoitruong.vn/positioning-vietnamese-rice-in-the-new-era-d749971.html · province mergers:
  https://vietnamnet.vn/en/three-tier-government-and-province-mergers-mark-vietnam-s-reform-era-2411387.html ·
  https://en.vneconomy.vn/resolutions-and-decisions-on-merger-of-local-administrative-units-nationwide-announced.htm
- Salinity, 2020: https://news.tuoitre.vn/vietnams-mekong-provinces-declare-state-of-emergency-amid-record-drought-saltwater-intrusion-10353314.htm ·
  https://vietnam.un.org/en/node/38962 · UNDP 2016: https://www.undp.org/sites/g/files/zskgke326/files/migration/vn/Recovery-draft-Sep-2016_final.pdf

Myanmar's border and the arsenic tests:
- 1896: https://thegazette.co.uk/London/issue/26701/page/356/data.pdf · https://history.state.gov/historicaldocuments/frus1896/d113 ·
  https://api.parliament.uk/historic-hansard/commons/1896/mar/27/france-and-siam
- Border length: https://www.indexmundi.com/factbook/compare/burma.laos/geography
- Arsenic: https://www.nationthailand.com/blogs/health-wellness/40064048 · https://news.mongabay.com/2026/05/dangerous-arsenic-levels-detected-in-thailands-mekong-mainstream-for-first-time/ ·
  https://news.mongabay.com/2025/06/rare-earth-rush-in-myanmar-blamed-for-toxic-river-spillover-into-thailand/ ·
  https://www.npr.org/2025/07/12/nx-s1-5437955/myanmar-rare-earth-metals-regional-environmental-disaster ·
  https://www.aljazeera.com/news/2026/11/18/arsenic-pollution-linked-to-myanmar-mining-prompts-water-alert-in-thailand

The drought dispute and the blue river:
- Stimson 2021 correction: https://www.stimson.org/2021/consultative-processes-lead-to-more-accurate-monitoring-of-the-mekong-from-eyes-on-earth-and-the-stimson-center/
- Tsinghua/IWHR: https://www.civil.tsinghua.edu.cn/__local/E/51/F4/17CC2F6125F5E6CF765651EE386_F23D3345_510726.pdf · Aalto critique:
  https://wdrg.aalto.fi/link-between-chinese-dams-mekong-drought/ · CGTN: https://news.cgtn.com/news/2020-07-22/What-causes-severe-droughts-in-Lancang-Mekong-countries--SkkuqGqX4c/index.html
- MRC low-flow report coverage: https://www.waterpowermagazine.com/news/mrc-says-bold-actions-needed-to-address-low-mekong-flows-9409261/ · https://examiner.org.hk/2022/01/19/four-years-of-drought-for-mekong-river/news/
- 2019 low water: https://www.nationthailand.com/international/30373342 · https://smartwatermagazine.com/news/mekong-river-commission/mekong-water-levels-reach-low-record
- Blue Mekong: https://earthobservatory.nasa.gov/images/146209/mekong-turns-from-brown-to-blue-green · https://www.nationalgeographic.com/science/article/southeast-asia-most-critical-river-enters-uncharted-waters ·
  https://www.rfa.org/english/news/laos/blue-mekong-2019-12262019140931.html · https://learningenglish.voanews.com/amp/experts-say-mekong-s-new-sky-blue-color-could-be-worrying-sign/5195660.html

Funan Techo:
- https://www.thestar.com.my/aseanplus/aseanplus-news/2026/04/12/cambodia-launches-construction-of-funan-techo-canal-section-ii ·
  https://www.business-humanrights.org/en/latest-news/cambodia-funan-techo-canals-second-section-commences-amid-concerns-from-residents-regarding-compensation/ ·
  https://news.mongabay.com/2026/02/farmers-fear-displacement-drought-flooding-tied-to-cambodias-funan-techo-canal/

The 2026 meetings:
- PRC MFA, 23 Mar 2026: https://www.mfa.gov.cn/eng/wjbzhd/202603/t20260324_11880160.html · Nation Thailand: https://www.nationthailand.com/news/asean/40064210
- PRC MFA, 4 Nov 2026: https://www.fmprc.gov.cn/eng/wjbzhd/202611/t20261106_12054467.html · CGTN: https://news.cgtn.com/news/2026-11-04/Wang-Yi-calls-for-new-golden-decade-of-Lancang-Mekong-cooperation-1RNTnpFOUco/p.html
- MRC Council 2026: https://en.vietnamplus.vn/mekong-river-cooperation-strengthened-to-safeguard-regional-water-security-post355847.vnp · https://en.mae.gov.vn/water/viet-nam-to-chair-the-mekong-river-commission-council-in-2026-9133.htm
- Bagan 2022: https://www.chinadaily.com.cn/a/202207/05/WS62c37b63a310fd2b29e6a524.html

The UN convention and the 60% figure:
- https://siwi.org/latest/landmark-day-for-the-un-watercourses-convention · IWRA 2023: https://iwra.org/proceedings/congress/resource/IWRA2023_Beijing_China_20230913_RS18_ORAL_4_O_6_7_6_David_J_Devlaeminck_Transboundary_Watercourses_ASEAN_Region_Perspectives_Prospects_International_Water_Law.pdf ·
  https://cil.nus.edu.sg/databasecil/1997-convention-on-the-law-of-the-non-navigational-uses-of-international-watercourses-3
- UN-Water: https://www.unwater.org/node/66

The 1995 boat:
- https://www.nationalgeographic.com/magazine/article/mekong-river-dams · Manwan: https://www.salon.com/1998/01/20/feature_157 ·
  https://www.lowyinstitute.org/the-interpreter/how-mekong-river-commission-ignores-reality

Quotes:
- Reuters 2019: https://www.euronews.com/2019/07/25/missing-mekong-waters-rouse-suspicions-of-china · VOA: https://www.voanews.com/east-asia-pacific/damming-mekong-thai-villagers-lament-river-crisis
- NPR 2019: https://www.npr.org/sections/goatsandsoda/2019/11/09/777539946/the-lake-that-feeds-the-mekong-basin-is-facing-a-shortage-of-fish ·
  Reuters 2021: https://newsinfo.inquirer.net/1404264/cambodias-dwindling-fish-stocks-put-spotlight-on-changing-rivers
- Al Jazeera 2020: https://www.aljazeera.com/features/2020/4/22/the-great-salt-drought-desiccating-vietnams-mekong-delta · AFP 2024:
  https://phys.org/news/2024-03-vietnam-farmers-struggle-fresh-drought.html

**Read directly.** Commons API metadata for six files (section 4a). Episode 16's `FACTCHECK.md` (G01, L07).

---

# Script-stage check (30 Dec 2026)

Fact-checking agent · 30 Dec 2026 · input: `SCRIPT-DRAFT.md` and `lines.py` (both 30 Dec 2026), checked against `RESEARCH.md`
and the research-stage pass above.

## Verdict: **FAIL** (script stage). **PASS once S1 and S2 are applied word for word.** S3 is strongly recommended; S4–S6 are small on-screen and label fixes

**150 text units checked:**
- 107 documentary lines;
- 32 Short lines;
- 9 carousel slides (8, plus the "before" version of slide 6);
- the FB post;
- the title and the three thumbnails (one unit).

Results: **142 ✅, 4 ⚠️, 4 ❌.** On-screen chips, source lines, captions and the Commons list were checked too.

**Why FAIL.**
- **One fact has gone out of date, in four places (❌).** "China has built 11 large dams" (scene 22, Short 3 line 4, carousel 3,
  FB post) was true in 2019. Since the Tuoba dam came into service in 2024, the count is **12**: Stimson's own July 2026 article on
  the Lao–Myanmar deal says "19 Mekong mainstream dams — 12 of which are now fully operational"; ISEAS (2025/29) and Mongabay
  (March 2026) also give 12. My research-stage row C02 and fix 13 are wrong on this point and are superseded by S1.
- **Scene 83 overstates its source (⚠️).** The SCMP's words are "more political stunt than power plan, critics say": a comparison,
  from critics the paper quotes. The draft has critics "in" the paper calling it "a political stunt" outright (S2).

After the fixes, re-check only the changed lines.

**Mechanical checks: all pass.**
- `lines.py` matches the draft tables for all 139 entries (107 + 32): English, `say` form and Burmese (compared by script).
- The ။ count equals the English sentence count on every line. Every line with digits has a `say` form.
- The Burmese has no brackets or dashes, except the hyphen inside the sourced term မဲခေါင်-လန်ချန်း.
- Scenes 73–74 match episode 15's scenes 52 and 93a and the BLUEPRINT current-government line, word for word.

**Burmese spot-check (about 45 lines, including every number, hedge and quote).** Numbers, dates and certainty match the English.
"About", "up to", "yet", "according to", "one study", "model estimates", "would" and "in our view" are all kept. No facts are added.
One accepted narrowing:
- scene 101 renders "what reaches them" as ရောက်လာတဲ့ ရေ ("the water that reaches them").

  This is true, but narrower; ရောက်လာတဲ့ အရာတွေ is the exact sense if the owner prefers.

**Hooks and the reveal.** Every tease is paid off, and every payoff is true:
- scene 1 → scenes 100 and 104;
- scene 4's sinking delta → scenes 63–64 (pumping, not dams);
- scene 5 → scene 54;
- scene 6 → scenes 86–88 and 102;
- scene 7 → scene 100;
- scene 8 → scenes 78–79. Myanmar's 3% is the smallest share on both the MRC and the EC figures, so "the country with the
  smallest share" holds.

The reveal sequence (scenes 76–84) is sound:
- the date, the companies, "up to 2,790 MW", the 34 months, "not authorised" and the rules gap all match the sources;
- "a total surprise" is Eyler's;
- scene 84 matches Stimson's "the dam's largest impacts will be the trapping of sediment and the blocking of fish migration".

Two exceptions: scene 83 (S2) and the "lower Mekong" wording of scene 78 (S3).

**Balance rule.** Every causal line was checked:
- scenes 4, 24–26, 33, 46–47, 54–64, 67, 72, 84, 92–98 and 100–104;
- Short 1 line 9, and Short 2 lines 7–11.

None makes dams the only cause. Rain is put first wherever the river commission put it first (46, 94–97; Short 1 line 9). Scene 4's
montage ("giant dams store water … a delta is sinking") sets facts side by side without claiming a link, and scene 63 gives
pumping as the cause of the sinking. Scenes 92–97 weight the evidence as the sources do: the river commission's finding is the
main one, and the US-funded study's claim is DISPUTED. There is no false equivalence.

**Accessibility and fairness.**
- The first sentence has no Myanmar term. The global frame (UN-Water) comes in scene 11.
- Every term and body is explained at first mention: basin, MRC, flood pulse, hydropower, run-of-river, delta, sediment,
  dialogue partner, LMC, Stimson, IUCN, NPR, VOA, UN-Water and El Niño.
- The governing-body line is current. Min Aung Hlaing was elected president on 3 Apr 2026 and sworn in on 10 Apr (Al Jazeera;
  AA; Nation Thailand). No report found shows a change through late December 2026.
- "Beforehand" holds: Human Rights Watch (16 Nov 2025: polls "would not be free, fair"), the UN Special Rapporteur (Oct 2025: "a
  sham") and the High Commissioner (Türk) all spoke before the first poll on 28 Dec 2025.
- All private people are anonymous. The companies are not named. There is no disaster imagery.

### The 11 "Lines still open"

| # | Line | Result |
|---|---|---|
| 1 | M01 "about 3%" (68; Short 3; carousel 6) | ✅ MRC 2005 (24,000 of 795,000 km²; MRC flood report and "about the Mekong" pages, archived) and Open Development Mekong ("Myanmar (3 percent)"). The EC basin table gives 27,581 km² (labelled 4%), so "about 3%" with "by the river commission's figures" is the right form. Short 3 and carousel 6 may stay unhedged. |
| 2 | F32 "funded through a US government programme" (92) | ✅ Reuters/Thomson Reuters Foundation (Apr 2020): "funding from the U.S. State Department's Lower Mekong Initiative"; RFA: "US-Funded Study". The report (Basist & Williams, 10 Apr 2020) carries the Lower Mekong Initiative branding (ODM record). The programme's name on screen is wrong (S4). |
| 3 | Fix 28, the current-government line (74) | ✅ See "Accessibility and fairness". Re-check if publication slips past a change of office. |
| 4 | "Since the 1990s … 11 large dams" (22) | "Since the 1990s" ✅ (Manwan, the first, opened in the mid-1990s). **"11" ❌: it is now 12** (S1). |
| 5 | "Laos has no coastline" (30) | ✅ Laos is the only landlocked country in Southeast Asia (CIA World Factbook; any atlas). |
| 6 | "More than twice the capacity of Xayaburi" (77) | ✅ 2,790 ÷ 1,285 = **2.17**, so "more than twice" is right (the draft's "≈ 2.2" is a fair rounding). Both inputs are checked (M14; L05). The ESTIMATE · ESTABLISHED tag is right. |
| 7 | SCMP "political stunt" (83) | ⚠️ It is the paper's standfirst, reporting critics: "A joint study for a 2,790MW hydropower project is more political stunt than power plan, critics say" (two search summaries; RESEARCH M15). It is critics quoted by the paper, not "critics in" it, and a comparison, not a label (S2). |
| 8 | "Its authors said the dams made the drought worse" (92) | ✅ Now there is a verbatim source too. Basist, quoted by Reuters and RFA (Apr 2020): the dams "didn't directly cause the drought, but they compounded it." "Made … worse" is a faithful paraphrase. |
| 9 | "Since 2020 … from two stations" (27) | ✅ C10: the agreement of 22 Oct 2020; Yunjinghong and Manan. |
| 10 | NASA pair (54) | ✅ Landsat 8 (OLI), **27 Jan 2015 and 25 Jan 2020**, near Huay Xai, Laos. Images by Lauren Dauphin, using USGS Landsat data; story by Kasha Patel. The page now also lives at science.nasa.gov. The caption wording is fine (S5 adds the credit). |
| 11 | Stimson quote (95) | ✅ Stimson says the river commission's report gives "compelling evidence that a severe lack of rainfall between 2019 and 2021 was the core driver of low annual flows". "Agreed" is fair, and quoting only the end is exact. |

### The 31 research-stage fixes

All 31 are applied as the draft's table says. Checked line by line:
- Fix 1 (reveal) ✅. Scenes 74–76 give "during a state visit by Myanmar's president".
- Fixes 2–12 ✅.
- Fix 13: applied as written, but superseded by S1 (12 dams).
- Fixes 14–31 ✅. Fixes 14, 25 and 29 are add-backs only. Fix 30: no not-re-checked row is in the narration; R02's "Tibetan
  Plateau" is general reference. Fix 31: one label slip, scene 60 (S6).

Add-backs: the wording is sound, but each still needs its status re-check before it goes back in (W04 on treaties.un.org; L08;
P16; N03 title).

### Flagged lines

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| SC1 | 22 (and on screen) | "China has built 11 large dams on its stretch" | ❌ outdated | Stimson, Jul 2026 ("19 Mekong mainstream dams — 12 of which are now fully operational"); ISEAS Perspective 2025/29 (a cascade of 12); Mongabay commentary, Mar 2026 (12 mainstream dams); Circle of Blue 2025 (MDM: "China's 12 dams"); *The Diplomat*, Jul 2024 (Tuoba began filling Feb 2024) | **S1** |
| SC2 | Short 3, line 4 | Same | ❌ | As SC1 | **S1** |
| SC3 | Carousel 3 | Same | ❌ | As SC1 | **S1** |
| SC4 | FB post | Same | ❌ | As SC1 | **S1** |
| SC5 | 83 | "Some critics in … the SCMP called it a political stunt" | ⚠️ overstated | SCMP standfirst (two search summaries): "more political stunt than power plan, critics say"; RESEARCH M15 | **S2** |
| SC6 | 78 (the reveal) | "larger than any other dam built or now planned on the lower Mekong" (ATTRIBUTED) | ⚠️ true as attributed, but it clashes with scene 107 | The comparison holds: no built or planned mainstream dam outside China comes near 2,790 MW (Sambor's current design is 2,600; Ban Koum about 1,872; Luang Prabang 1,460).<br><br>But the **site is on the Myanmar–Laos reach, above the Golden Triangle** (Stimson: "somewhere above the Golden Triangle"). By the MRC's own geography, the lower basin begins at the Golden Triangle (MRC 2005; scene 107 says so). The MRC's 24% "upper basin" is China's 21% plus Myanmar's 3% (R07).<br><br>So the film would put the dam both inside and outside the "lower Mekong". SCMP's "downstream Mekong's biggest dam yet" supports a wording with no such clash. | **S3** (strongly recommended) |
| SC7 | Short 3, line 7 | Same | ⚠️ | As SC6 | **S3** |
| SC8 | 92 (on screen only) | "funded through the US–Lower Mekong Initiative (per the study's credits)" | Narration ✅; the name on screen ⚠️ | Reuters/TRF, RFA, ODM record: the programme is the **Lower Mekong Initiative** (US State Department). There is no "US–" in its name. | **S4** |
| SC9 | 54 (on screen) | NASA caption | ✅ | NASA EO 146209 (and the science.nasa.gov copy), IBTimes | **S5** (credit; drop "re-confirm") |
| SC10 | 60 (label) | Sand-mining estimate tagged ESTIMATE | ✅ claim; label ⚠️ | Fix 31 asks for ATTRIBUTED on V10 | **S6** |

### Everything else ✅ (grouped)

| # | Lines | Claims | Independent source | Fix |
|---|---|---|---|---|
| G1 | 1–20 | Hook ("shaped"); millions along the river; six countries; dams store water, a river reverses, a delta sinks; blue river in late 2019; four of six signed; UN-Water 60%; basin definition; Tibetan Plateau to the sea in Vietnam; Lancang; Myanmar first mention (BLUEPRINT); 65 million live in the lower basin, "most rely on it in some way" (MRC 2016; MRC 2010); MRC set up 1995 by four; flood pulse; six needs (OPINION); Myanmar teaser | R01, R06, R06b, F01, F16, F25, F26, W05; UN-Water; MRC; OECD | — |
| G2 | 21, 23–29 | Yunnan; Xiaowan and Nuozhadu about half of active storage; timing power (OPINION); Räsänen 2017; China's stated benefit (ATTRIBUTED); data from 2002, year-round from 2020; Stimson/IUCN June 2026 on dam-operation data | C03, C04, C06, C09–C11, C13 | — |
| G3 | 30–37 | Landlocked; "battery", most exported; hydropower defined; Xayaburi first lower-mainstream dam (2019), run-of-river "can still block", 1,285 MW, Thai builder, Thai banks, EGAT about 95%; CSG-majority grid company, 25-year concession; VOA fisher 2021 (exact) | L02, L05, L09, F28, Q02 | — |
| G4 | 38–49 | Tonle Sap reverses; largest freshwater lake in Southeast Asia; wet- and dry-season mechanics; about three-quarters of animal protein (2013); late reversals 2019 and 2020; lowest inflow 2020 and 2021 (58% and 51%, on screen); NPR paraphrase (22 lb on screen); rain first (DISPUTED); five pressures; 2020 moratorium, reaffirmed 2023 | K01, K02, K07, K08, K10, K12, Q03, Q05 | — |
| G5 | 50–59, 61–67 | Delta defined; about half the rice, nine in ten exports; 0.82 m; sediment defined; the blue-green river in late 2019, less sediment; "a worrying sign" (VOA); cause DISPUTED; developer's denial; "nearly all … could be trapped" (models); Darby 1981–2005, storms; 1.1 cm/yr and >2.5 cm (model), faster than the sea, not the only cause; 2020: five provinces, up to about 110 km; "most extensive in 90 years" (UNDP's words, on screen); "The river is dead." (Al Jazeera 2020) | V01, V04, V05, V07–V10, V12, V13, P12, F18, Q06 | — |
| G6 | 68–77, 79–82, 84–85 | 3% (MRC); Shan State; about 235 km; 1896 (on screen); dialogue partner since 1996; arsenic in the Kok, Sai and Mekong (PCD, Mar 2026), the Ruak not marked; link to mining (ATTRIBUTED); 2021 coup; 2025–26 elections and the April 2026 presidency; state visit, July 2026; companies' deal to study; up to 2,790 MW, more than twice Xayaburi; payoff; "a total surprise"; 34 months, no site, design or buyer, construction not authorised; Myanmar not bound; Stimson's expected impacts; the rules question (OPINION) | M01, M03, M05, M08, M13–M15, F29, F33; §1 rows 1 and 7; BLUEPRINT | — |
| G7 | 86–91, 93–98 | "Reasonable and equitable"; Chiang Rai, 5 Apr 1995; consult, no veto; China and Myanmar never signed; a Chinese official on dialogue status; LMC launched 2016 with all five; both views (OPINION); 2019 lows at some stations; Reuters depth (on screen); China's rejection and the Tsinghua/IWHR study; the river commission's "not the primary driver" ("storages … are not the primary driver of low flows to the LMB"); Stimson's "core driver"; "made the dry years worse" (DISPUTED); "both can be true" (OPINION) | W01, W02, P02–P05, P08–P11, C13, Q10, Q11 | — |
| G8 | 99–107 | No single country controls the river (OPINION, answering the title); China's storage and data; Laos sells, Thailand buys; four of six, no veto; the three voices recalled; line to remember (OPINION); 60%; the Golden Triangle, where the lower basin begins | F04, C04, C11, L05, W01, W02, W05, M16 | — |
| G9 | The Shorts' other lines; carousel 1–2, 4–8; title; thumbnails; captions | As the documentary lines they reuse. Short 1 line 7 names the MRC in full. Short 2 line 8's "new" is right for 2019. Carousel 6 uses fix 1's wording. The FB post's other sentences are ✅. Title ✅; "ONLY 4 SIGNED" ✅. Owner-photo captions follow §4b word for word. | As above | Carry-over items, not script blockers:<br>- owner permissions and credits (§6.3);<br>- the full site name for `delta_cracked_field.png`;<br>- faces in *Kampong Khleang Village.jpg*;<br>- Commons rows not re-read;<br>- Burmese terms for owner approval (§6.4) |

### Exact replacement lines

Phrase widths were measured with PIL at 125 px, using `pipeline/fonts/NotoSansMyanmar-Bold.ttf`, with Latin runs measured at full
Inter Bold width. **Every phrase is 2,000 px or less (widest 1,966 px).** The ။ count matches the English sentence count in every
replacement.

**S1. The Chinese dam count: 11 → 12 (required; four places plus on screen)**
- **Scene 22:**
  - EN: Since the 1990s, China has built 12 large dams on its stretch of the river, according to the Mekong Dam Monitor, a project
    that tracks the river's dams.
  - say: Since the nineteen nineties, China has built twelve large dams on its stretch of the river, according to the Mekong Dam
    Monitor, a project that tracks the river's dams.
  - MY: `၁၉၉၀ ပြည့်လွန်နှစ်တွေ ကစပြီး | တရုတ်ဟာ | သူ့ဘက်က မြစ်ပိုင်းမှာ | ရေကာတာကြီး ၁၂ ခု | ဆောက်ခဲ့ပြီလို့ | မြစ်ပေါ်က ရေကာတာတွေကို | စောင့်ကြည့်တဲ့ | Mekong Dam Monitor | စီမံကိန်းက | ဆိုပါတယ်။`
    (max 1,680 px)
  - On screen: **12 large dams** · "Manwan · mid-1990s, then eleven more". Use the Stimson/MDM list of 12, including Tuoba; not
    Ganlanba. Source line: Stimson Center (Mekong Dam Monitor), 2026.
- **Short 3, line 4:**
  - EN: China and Myanmar, also called Burma, never signed. China has built 12 large dams on its stretch of the river.
  - say: China and Myanmar, also called Burma, never signed. China has built twelve large dams on its stretch of the river.
  - MY: `တရုတ်နဲ့ ဗမာပြည်လို့လည်း | ခေါ်တဲ့ မြန်မာ | လက်မှတ် မထိုးခဲ့ပါဘူး။ | တရုတ်က သူ့ဘက် မြစ်ပိုင်းမှာ | ရေကာတာကြီး ၁၂ ခု ဆောက်ပြီ။` (max 1,730 px)
- **Carousel 3:** China has built 12 large dams on its stretch. Two hold about half the basin's usable storage. Dams move water from
  the wet season to the dry.
- **FB post:** "China has built 12 large dams on its stretch."
- **Also:** the photo table's "Chapter 2 (11 dams)" becomes "(12 dams)". The fixes table's row 13 now reads "12 (Stimson 2026;
  supersedes fix 13)".

**S2. Scene 83 (required; OPINION)**
- EN: Critics quoted by the Hong Kong newspaper the South China Morning Post said it was more a political stunt than a power plan.
- MY: `Hong Kong သတင်းစာ | South China Morning Post က | ကိုးကားတဲ့ | ဝေဖန်သူတွေကတော့ | ဒါဟာ | လျှပ်စစ် စီမံကိန်းထက် | နိုင်ငံရေး ပြကွက် | ပိုဆန်တယ်လို့ | ဆိုကြပါတယ်။` (max 1,844 px)
- On screen: OPINION tag. Source line: "Critics quoted in the *South China Morning Post*, 2026". Delete the fact-check note.
- Update the optional-cuts row for scene 83 to match. It is 23 words, about 2 s longer.

**S3. Scene 78 and Short 3, line 7 (strongly recommended; ATTRIBUTED)**
- **Scene 78:**
  - EN: According to analysts, it would be larger than any other dam built or now planned on the Mekong downstream of China.
  - MY: `လေ့လာသုံးသပ်သူတွေရဲ့ | အဆိုအရ | ဒါဟာ | တရုတ်ရဲ့ မြစ်အောက်ဘက်က | မဲခေါင်မြစ်ပေါ်မှာ | ဆောက်ပြီးသား | ဒါမှမဟုတ် | အခု စီစဉ်ထားတဲ့ | တခြား ဘယ်ရေကာတာထက်မဆို | ပိုကြီးပါလိမ့်မယ်။` (max 1,726 px)
- **Short 3, line 7:**
  - EN: as scene 78.
  - MY: `လေ့လာသုံးသပ်သူတွေ အဆိုအရ | ဒါဟာ တရုတ်ရဲ့ မြစ်အောက်ဘက် | မဲခေါင်မြစ်ပေါ်မှာ ဆောက်ပြီးသား | ဒါမှမဟုတ် စီစဉ်ထားတဲ့ | ဘယ်ရေကာတာထက်မဆို ပိုကြီးမယ်။` (max 1,966 px)
- **On screen, scene 78:**
  - **Larger than any other dam built or now planned on the Mekong downstream of China**;
  - the attribution line: "according to analysts: *Bangkok Post*; *South China Morning Post*; Brian Eyler, Stimson Center, July
    2026";
  - the comparison bars use **current** designs: Sambor 2,600 MW, never the 1994 3,300 MW proposal.
- **Elsewhere:** change "lower Mekong" to "Mekong downstream of China" in the draft's "In ten lines" item 4 and in "The reveal"
  section.
- **If the owner keeps "lower Mekong" instead:** cut ", and where the lower Mekong basin begins" from scene 107 and its Burmese, so
  the film does not contradict itself.

**S4. Scene 92, on screen only:** "Funded through the Lower Mekong Initiative, a US State Department programme (Reuters, April
2020)". This replaces "US–Lower Mekong Initiative (per the study's credits)".

**S5. Scene 54, on screen only:** "Landsat 8, 27 January 2015 and 25 January 2020, near Huay Xai, Laos. Images: Lauren Dauphin,
NASA Earth Observatory, using USGS Landsat data". Drop "(re-confirm)".

**S6. Scene 60, label only:** ESTIMATE → **ATTRIBUTED · ESTIMATE**, as fix 31 asks for V10. The spoken words stay.

### Script-stage counts

| | ✅ | ⚠️ | ❌ | Units |
|---|---|---|---|---|
| Documentary (107 lines) | 103 | 3 (78, 83; 92 on screen only) | 1 (22) | 107 |
| Shorts (32 lines) | 30 | 1 (Short 3 line 7) | 1 (Short 3 line 4) | 32 |
| Carousel (9, including the "before" slide 6), FB post (1), title and thumbnails (1) | 9 | 0 | 2 (carousel 3; FB post) | 11 |
| **Total** | **142** | **4** | **4** | **150** |

Scene 54 and scene 60 count as ✅. Their fixes, S5 and S6, are on-screen credit and label only.

**FAIL** until S1 (the four ❌) and S2 (the overstated SCMP line) are applied. S3 is strongly recommended because it is the reveal.
S4–S6 are small. Once S1 and S2 are in, the script is cleared for production. Re-check only the changed lines, plus the current
government line if publication slips.

#### Sources added at this stage (all via search summaries; no page or PDF opened)
- The Chinese dam count:
  - Stimson, Jul 2026: https://www.stimson.org/2026/new-mekong-mainstream-dam-announcement-raises-eyebrows/ (mirror:
    https://fishbio.com/news/new-mekong-mainstream-dam-announcement-raises-eyebrows/)
  - ISEAS Perspective 2025/29 (search listing only): https://iseas.edu.sg/wp-content/uploads/2025/03/ISEAS_Perspective_2025_29.pdf
  - Mongabay, Mar 2026: https://news.mongabay.com/2026/03/the-promise-and-perils-of-the-1995-mekong-river-agreement-commentary/
  - Circle of Blue, 2025: https://www.circleofblue.org/2025/technology/the-mekong-dam-monitor-tracks-a-river-under-pressure/
  - *The Diplomat*, Jul 2024: https://thediplomat.com/2024/07/the-intensifying-impacts-of-upstream-dams-on-the-mekong
- SCMP: https://scmp.com/week-asia/health-environment/article/3361456/myanmar-and-laos-plan-downstream-mekongs-biggest-dam-yet
- Eyes on Earth funding and the Basist quote:
  - RFA: https://www.rfa.org/english/news/china/mekong-drought-04132020190929.html
  - Thomson Reuters Foundation: https://smartwatermagazine.com/news/thomson-reuters-foundation/chinese-dams-held-back-mekong-waters-during-drought-study-finds
  - *Japan Times*/Reuters: https://japantimes.co.jp/news/2020/04/14/asia-pacific/chinese-dams-held-back-mekong-river-drought-study
  - ODM report record: https://data.opendevelopmentmekong.net/dataset/f6c50f2b-a30f-49e6-a779-3c3c30143e29
- NASA:
  - https://earthobservatory.nasa.gov/images/146209/mekong-turns-from-brown-to-blue-green
  - https://science.nasa.gov/earth/earth-observatory/mekong-turns-from-brown-to-blue-green-146209
- Basin share and the upper/lower split:
  - MRC (archived): https://archive.iwlearn.net/mrcmekong.org/about_mekong/about_mekong.htm and
    https://archive.iwlearn.net/mrcmekong.org/flood_report/2005/the_flood1.htm
  - Open Development Mekong: https://opendevelopmentmekong.net/topics/the-mekong/
  - EC table: https://capacity4dev.europa.eu/groups/hhlawaid/info/mekong-143_en
- Myanmar's government:
  - Al Jazeera, 3 and 10 Apr 2026: https://www.aljazeera.com/news/2026/4/3/myanmars-coup-leader-elected-president-by-pro-military-parliament ·
    https://www.aljazeera.com/news/2026/4/10/myanmars-coup-leader-min-aung-hlaing-sworn-in-as-president
  - Human Rights Watch, 16 Nov 2025: https://www.hrw.org/news/2025/11/16/myanmar-elections-a-fraudulent-claim-for-credibility
  - UN News, Jan 2026: https://news.un.org/en/story/2026/01/1166729
- Not used: one Stimson summary again gave "roughly 180 km" for the border reach. It stays unconfirmed (M03 keeps about 235 km).

---

# Re-check (30 Dec 2026)

Fact-checking agent · input: the S1–S6 changes in `SCRIPT-DRAFT.md` and `lines.py`.

## Verdict: **PASS**

All six fixes are applied word for word, and no new error was introduced.
- **Sync:** `lines.py` still matches the draft for all 139 entries (English, `say` and Burmese; compared by script). The ။ count equals
  the English sentence count on every line, and every line with digits has a `say` form.
- **S1 ✅.** "12 large dams" (`say` "twelve"; Burmese ၁၂) now appears in scene 22, Short 3 line 4, carousel 3, the FB post and the
  photo table. No "11 dams" is left. The on-screen list is Manwan plus eleven, with Tuoba in and Ganlanba out, from the Stimson/MDM
  list of 12, as S1 asked.
- **S2 ✅.** Scene 83 and its optional-cuts row now read "Critics quoted by … said it was more a political stunt than a power plan".
  The OPINION tag and the source line are right.
- **S3 ✅.**
  - Scene 78, Short 3 line 7, "In ten lines" item 4 and "The reveal" all say "on the Mekong downstream of China". No "lower Mekong"
    is left in the reveal.
  - Scene 107's "where the lower Mekong basin begins" no longer clashes with the reveal.
  - The bars are checked:
    - Sambor **2,600 MW** (current design; Wikipedia's *Sambor Dam*, Cornell/CNBC 2018, Power Technology);
    - Ban Koum **about 1,872 MW** (Hobo Maps, 26 × 72 MW; Global Energy Monitor; Power Technology);
    - Luang Prabang **1,460 MW** (MRC via RESEARCH L08; Global Energy Monitor; the *Mekong River Basin Hydropower* table; older
      MRC figure 1,410);
    - Xayaburi 1,285 MW (L05).

    All are below 2,790 MW.
  - Optional: label the Sambor bar "on hold to 2030", to match scene 48.
- **S4 ✅.** The scene 92 on-screen line names the Lower Mekong Initiative, a US State Department programme.
- **S5 ✅.** The scene 54 caption reads 27 Jan 2015 and 25 Jan 2020, near Huay Xai, with the Lauren Dauphin, NASA EO and USGS credit.
- **S6 ✅.** Scene 60 is tagged ATTRIBUTED · ESTIMATE.

**Counts after the re-check: 150 ✅, 0 ⚠️, 0 ❌ of 150 units.**

The script is cleared for production. Not script blockers:
- the carry-overs listed under G9 above (permissions, one site name, faces, Commons rows, Burmese terms);
- re-check the current-government line if publication slips;
- re-check each add-back's status before it goes back in.

Sources added:
- https://hobomaps.com/BanKoumDamInfo.html
- https://www.gem.wiki/Ban_Koum_hydroelectric_plant
- https://gem.wiki/Luang_Prabang_hydroelectric_plant
- https://www.power-technology.com/marketdata/power-plant-profile-ban-koum-dam-laos/
- https://en.wikipedia.org/wiki/Sambor_Dam (source finder)
- https://www.cnbc.com/2018/05/17/study-says-china-backed-dam-would-destroy-mekong.html

All were reached via search summaries.

---

# Re-check 2 (30 Dec 2026)

Fact-checking agent · input: the "Analytics changes applied (30 Dec 2026)" table in `SCRIPT-DRAFT.md`, plus `lines.py`.

## Verdict: **PASS**

- **Sync:** `lines.py` matches the draft for all 140 entries (108 documentary + 32 Short), compared by script.
  - The ။ count equals the English sentence count on every line, and every line with digits has a `say` form (S2-2 has
    "twenty nineteen").
  - The new Burmese phrases measure 1,939 px or less.
  - Old 106/107 are now 107/108, with the text unchanged.
- **S2-1 and S2-2 ✅.**
  - "A muddy river in Asia turned blue." carries no date. S2-2 then dates it: "That was the Mekong in late 2019." That matches P12
    (NASA EO: first reported in northern Thailand in **November 2019**, then spread; VOA; RFA; NatGeo) and scene 54.
  - It is consistent with the NASA pair (Landsat 8, 27 Jan 2015 vs 25 Jan 2020). The 2020 image shows the river still blue-green
    after it turned in late 2019.
  - **Condition:** if Short 2 shows the NASA pair, it must carry scene 54's caption with both dates, never "late 2019" as the
    image date.
  - S2-2's second sentence is the checked F25 wording (fix 26).
  - The Burmese ("အဲဒါက ၂၀၁၉ နှောင်းပိုင်းက | မဲခေါင်မြစ်ပါ။" …) says the same and adds nothing.
- **CTA (S1-11, S2-11, S3-10, new scene 106) ✅.**
  - The English is the wording BLUEPRINT §5 and FORMAT §2.2 prescribe. It makes no factual claim.
  - The Burmese "အရှေ့တောင်အာရှရဲ့ မကြားဖူးတဲ့ | ဇာတ်လမ်း ထပ်ရဖို့ စာရင်းသွင်းပါ။" ("subscribe to get more unheard stories of Southeast
    Asia") is a CTA only. It adds no fact, number or hedge change.
  - The questions before it are unchanged. Scene 106 sits after the answer and the 60% line, so it does not interrupt any evidence.
- **Scene 4, on screen ✅.** A graphic flow arrow over `tonlesap_stilts.png` illustrates K02 (the reversal), which scene 4 states.
  The photo keeps its caption, and the arrow is plainly a graphic, not archival.
- **Title and thumbnails ✅.**
  - **"Who Controls the Mekong?"** is a question the film answers (scenes 7, 100, 104).
  - **"WHO CONTROLS IT?"** works the same way.
  - **"ONLY 4 SIGNED"** is F16, P03 and W02.
  - **"UPSTREAM POWER"** is not misleading. It is true in both senses the film shows: hydropower, and the timing power of
    upstream storage (Chapter 2, "China's Upstream Advantage"; C04, C06; scene 24, OPINION). It claims power, not control, and names
    no country. Paired with the title, it hints at the part of the answer the film confirms (scene 100: "China holds the most
    stored water"), while the film's full answer is "no single country".
  - **Keep it that way:** no China flag or "CHINA" text on the thumbnail, and no "controls" or "turned off the tap" wording in the
    upload text.

**Counts:** 151 ✅ of 151 units (the new scene 106 is the only unit added). Cleared for production. The carry-overs listed in the
script-stage check still apply.
