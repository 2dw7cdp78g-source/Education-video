# Research sheet: THE POISONED RIVER: How Myanmar's Mining Industry Is Contaminating Thailand's Water

Episode 19 · Research agent (`rbs-research`) · compiled 31 Dec 2026 · status: **fact-checked, first pass (FAIL at the research stage; see `FACTCHECK.md`)**

Owner's brief: `episodes/19-poisoned-river/BRIEF.md`. Built from `docs/RESEARCH-TEMPLATE.md`, in the format of
`episodes/18-mekong/RESEARCH.md`. This sheet reuses episode 18 row **M13** (and its FACTCHECK §1 row 7c), episode 16 rows
**G01, P09, P10** (Golden Triangle, UWSA), and episode 12 (tin; Crisis Group says leaching affects Mekong tributaries). Every claim
used in any script, caption, carousel slide or post must have a row here.

## The owner's rule, and how this sheet applies it

**Not every mine poisons every river.** Every fact row carries one of the labels below in its Status column. The script must keep
them apart on screen.

| Label | Meaning here | Must include |
|---|---|---|
| **MEASURED** (on screen: ESTABLISHED) | A test result published by a named tester | tester · place · date · value · the limit used |
| **ATTRIBUTED** | Someone links pollution to a source (a mine, an industry, an area) | who says so, and on what evidence (model, satellite, sampling) |
| **DISPUTED** | A named party rejects the measurement or the attribution | who disputes it, and their evidence |
| **UNCERTAIN** | Science that is not settled (background arsenic, seasons, testing limits, health links) | what is unknown, and why |
| ESTABLISHED / ESTIMATE / OPINION | As in BLUEPRINT §5, for facts that are not measurements (dates, laws, events, estimates, views) | |

**Naming rule.** No company, group or person is named as a polluter. Armed groups and areas (the United Wa State Army, areas
controlled by the Wa or shared with them) appear only as the sources describe them, always with "according to". Private people stay
anonymous.

Fact IDs: `B` the brief's claims · `R` the rivers (ch. 1) · `M` the mines (ch. 2) · `S` science and measurements (ch. 3–4) · `T` who
links the pollution to which source · `U` scientific uncertainty · `H` human cost (ch. 5) · `C` conflict economy (ch. 6) · `G` global
supply chain (ch. 7) · `A` actions and accountability (ch. 8) · `L` international law (ch. 8) · `P` owner photos.

Tier: **P** primary (official data, statements, treaties) · **A** peer-reviewed work or a recognised scholar · **R** established
reporting, think tank, NGO or UN agency · **E** encyclopaedia, used only to reach the source it names.

**How the sources were reached (31 Dec 2026)**
- **Reachable:** en.wikipedia.org only (`action=raw` and the API). It is rate-limited, and `Retry-After` was honoured.
- **Refused by the proxy (curl, HTTP 403) or not resolvable (WebFetch):**
  - news and wires: news.mongabay.com, nationthailand.com, bangkokpost.com, aljazeera.com, npr.org, reuters.com, apnews.com,
    scmp.com, khaosodenglish.com, thaipbs.or.th, thaipbsworld.com, rfa.org, theguardian.com, english.dvb.no, kitco.com,
    thestandard.co, isranews.org;
  - Myanmar outlets and NGOs: irrawaddy.com, frontiermyanmar.net, english.shan.org.mm / shannews.org, shanhumanrights.org,
    globalwitness.org, stimson.org, crisisgroup.org;
  - official and scientific sites: pcd.go.th, dwr.go.th, mfa.go.th, prd.go.th, who.int, pubmed/ncbi.

  Following the proxy's instruction, no further hosts were probed.
- **So every news, NGO, government and journal claim below was read through web-search summaries,** and is marked *(via search)*.
  - The Fact-checking agent must treat each *(via search)* quote as a lead to confirm against the original, not as a checked
    quotation.
  - Where two summaries gave different numbers, both are recorded.
- **Read directly (wikitext):**
  - "Kok River" (W-KOK), "Ruak River" (W-RUAK), "Sai River (Thailand)" (W-SAI);
  - "Mong Hsat Township" (W-MH), "Tachileik", "Mong Ton", "Wa State" (W-WA), "United Wa State Army" (W-UWSA);
  - "Arsenic poisoning", "Trail Smelter dispute" (W-TRAIL), "Convention on the Law of the Non-Navigational Uses of International
    Watercourses" (W-UNWC), "ASEAN Agreement on Transboundary Haze Pollution" (W-HAZE);
  - Burmese titles, through the en.wikipedia `langlinks` API (my.wikipedia itself was refused).
- **No book or thesis PDFs were downloaded.** Wikitext and API files are in `/tmp/claude-0/s/974573992504/scratchpad/ep19-dl/`
  (scratch, not committed).

---

## The story in one paragraph

**What happened.** Three small rivers, the **Kok, the Sai and the Ruak**, rise in the hills of Myanmar's **Shan State**. They flow
into northern Thailand's Chiang Mai and Chiang Rai provinces, then join the **Mekong** at the Golden Triangle. In March 2025 people on
the Kok noticed the water had turned unusually cloudy, and some developed rashes. Thai government tests then found **arsenic** and
lead above safe levels. Over the next 21 months, Thai agencies, the Mekong River Commission and Thai universities found arsenic above
the 0.01 mg/L standard again and again: in the Kok; in the Sai, at about 25–30 times the limit in late 2026; at times in the Ruak; in
Mekong riverbed sediment; and in bottom-dwelling fish, shellfish and rice. In **November 2026** the tap water of **14 villages in Mae
Sai district** was suspended after a waterworks test showed arsenic at about 30 times the limit. The government said those villages
hold **more than 20,000 households**.

**Why it happened (as reported, not yet proven mine by mine).** Satellite images, Thai government studies and reporters link the
pollution to a boom in largely unregulated **rare-earth and gold mining** upstream in Shan State. The areas are reported to be
controlled by, or shared between, the Myanmar military and the **United Wa State Army**. Thai researchers' chemical "fingerprints"
suggest that the Kok's excess arsenic matches mostly **rare-earth** mining, and the Sai's mostly **gold or sulphide-ore** mining.
The boom grew after the 2021 coup, as regulation collapsed. It moved south from Kachin State to Shan State after late 2024, when
fighting disrupted the older rare-earth hub near the Chinese border.

**How it connects to the world.** Myanmar's rare earths go almost entirely to **China**. In 2023 Myanmar supplied about **98% of
China's heavy rare-earth oxide imports**, according to Global Witness. These metals make the heat-proof magnets in electric vehicles
and wind turbines. Thailand turned out to be part of the chain too: Thai firms imported Myanmar's minerals for re-export to China, and
until 30 November 2026 Thai border districts could export leaching chemicals into Myanmar.

**Why everyone should care.** The case tests a 1941 principle of international law: a state must not let activities in its territory
harm its neighbours. Here, the state does not control its own territory. Myanmar says its own tests are within limits. China says
pollution has many causes, and that its companies must obey local law. On 27–28 December 2026, Thailand handed a report on **33
suspected mining sites** to Myanmar's president and China's premier, and asked for operations to be suspended. No mine has been
confirmed as stopped.

**Counterweight (owner's rule).** The tests are real; the source of each reading is not proven.
- Arsenic also occurs naturally in northern Thai rock and groundwater.
- Readings rise and fall with rain and turbidity.
- Nobody has published samples taken at the suspected mines themselves.
- No illness has yet been officially attributed to the rivers.

---

## Checking the brief's three claims

### B1. "A December 30 Mongabay investigation reported that Myanmar's mining boom was contributing to heavy-metal contamination in rivers flowing into northern Thailand"

**Verdict: ⚠️ correct the label.** The piece is a review of the year, not a new investigation, and its date still needs confirming.
Its substance ("linked to", "rare earth, gold and critical mineral mines") is consistent with Mongabay's own reporting.

- **What it is:** the Mongabay item whose wording matches the brief is a **year-end review**, "Environmental crises gripped
  Southeast Asia's air, water and wildlife in 2026" (news.mongabay.com/2026/12/…).
- **Date:** a Mongabay listing reportedly dates it **30 Dec 2026**. Not confirmed.
- **Quote** *(via search)*: "The expansion of rare earth, gold and critical mineral mines throughout Myanmar has resulted in
  transboundary river pollution that has predominantly affected the Kok-Sai-Ruak River system. Arsenic contamination linked to
  Myanmar's mining boom has seen at least 20,000 households in northern Thailand lose access to clean water." The review also
  mentions 16,000 ha of farmland.
- **The investigations behind it** are Mongabay's 2025–26 series: 9 Jun 2025; Sep and Oct 2025; 20 Apr 2026; May 2026; 8 Jun 2026;
  Oct 2026; 17 Nov 2026; and "Myanmar mining pollution sparks protests and policy shifts in Thailand" (Dec 2026, listed 7 Dec).
- **Use this wording:** "Mongabay, which has reported on these rivers since 2025, summed up the year in December 2026: …" Don't call
  the 30 December piece an investigation. Attribute with "linked to".

### B2. "At least 20,000 households in northern Thailand had reportedly lost access to clean water"

**Verdict: ⚠️ mostly right, but narrower and temporary.** It was one district, and village tap systems were suspended. "Lost access"
overstates a suspension that came with trucked replacement water.

- **Reuters / AFP, 18 Nov 2026** *(via search)*:
  - In early November, tap water to **14 villages in Mae Sai district** (Chiang Rai) was suspended, after the local waterworks
    tested at **30 times** the arsenic limit.
  - Quote: "The villages comprise more than 20,000 households, the government said."
- PM Anutin later said the pollution "affected more than 20,000 households" (Nation, "Why China and the Wa matter…").
- Residents were supplied by water trucks, and many paid for bottled water (ANN; Reuters).
- **Use this wording:** "In November 2026 the tap water was cut off in 14 villages in Mae Sai, on the Myanmar border. The government
  says more than 20,000 households live there."

### B3. "Thailand has identified 33 suspected mining sites in Myanmar and proposed suspending operations at mines suspected of causing cross-border pollution"

**Verdict: ✅ confirmed,** with a date wrinkle (27 or 28 December) and some context:
- Thailand first asked for a six-month suspension in late November, and Myanmar's delegation declined it at Tachileik on 30
  November (A06).
- The number of sites varies by document: 17, 32, 33, or "at least 50" (M10).

The sources:
- **Reuters, 29 Dec 2026** (via Bangkok Post, Mining.com and Yahoo; *via search*):
  - Quote: "Thailand has handed Myanmar a report identifying 33 mining sites and proposed suspending operations at mines suspected of
    causing cross-border river pollution, Thai government spokesman Ekkapob Pianpises said on Tuesday."
  - PM Anutin Charnvirakul presented the report to President Min Aung Hlaing "during a meeting in China on Monday", which is
    **28 Dec**.
- **The Nation and The Star** date the Anutin–Min Aung Hlaing meeting to the **evening of 27 Dec**, at the Shangri-La Hotel in
  **Guilin**, on the sidelines of the fifth Mekong-Lancang Cooperation leaders' meeting.
- **The Nation:** a report on **33 mines in the Kok and Sai basins** was also handed to Chinese Premier **Li Qiang** on 28 Dec.
- Min Aung Hlaing agreed to a joint working-group review of Thailand's research. No timeline was set for closing mines (Nation;
  Chiang Rai Times).
- **Use this wording:** "In late December 2026, Thailand handed Myanmar's president, and China's premier, a report on 33 suspected
  mining sites, and asked for them to stop work. Myanmar agreed only to review the evidence." Date on screen: "27–28 Dec 2026".

---

## Facts table

### Chapter 1: The river (R)

| ID | Claim | Source (tier) | Quote / location | Confidence | Status |
|---|---|---|---|---|---|
| R01 | The **Kok** rises in the Daen Lao Range in Shan State, Myanmar. Its first ~170 km are in Myanmar, upstream of the Thai border town of **Tha Ton**. It then flows through **Mae Ai** district (Chiang Mai) and, for most of its Thai length, Chiang Rai province (Mueang Chiang Rai, Mae Chan, Wiang Chai, Chiang Saen). It joins the Mekong at Sop Kok. Length 285 km; basin 10,875 km². | W-KOK infobox and "Source" section (E). The length and basin figures are unsourced in the article; the Kok basin report (tnmckc.org) is cited for tributaries. | "The first 170 km of the Kok are in Myanmar, upstream from Tha Ton … It flows to Mae Ai District, Chiang Mai Province. Most of its length in Thailand is in Chiang Rai Province" | single source (E) | ESTABLISHED (course) · say "about 285 km" only after a check |
| R02 | The **Sai** rises in the Daen Lao Range, Shan State, and **forms the border** between Tachileik (Myanmar) and Mae Sai (Thailand). Mae Sai town and its border bridge are named after it. It joins the **Ruak** less than 3 km south-east of Tachileik airport. Thailand's northernmost-point sign stands beside the bridge. | W-SAI (E). The northernmost-point sentence is tagged "citation needed". | "a river that forms the natural border between Thailand and Myanmar at Tachileik and Mae Sai Districts … It is a tributary of the Ruak River, itself a tributary of the Mekong." | single source (E) | ESTABLISHED (course) · northernmost point: confirm |
| R03 | The **Ruak** rises in the Daen Lao Range, Shan State. It becomes the Thailand–Myanmar border where the Sai joins it, and enters the Mekong at **Ban Sop Ruak**, Chiang Saen district, the "Golden Triangle". The boundary section is 26.75 km long. | W-RUAK (E); ep16 G01 | "empties into the Mekong River at Ban Sop Ruak … The boundary section of the river is 26.75 km long." | single source (E) + ep16 | ESTABLISHED |
| R04 | All three rivers drain into the Mekong, so the pollution question reaches the main river shared by six countries (ep18). | ep18 M13, M16 | — | strong | ESTABLISHED |
| R05 | The Kok is the **main raw-water source for the Provincial Waterworks Authority's Chiang Rai branch**. In July 2026 the PWA said it would move its main intake to the cleaner **Mae Lao** basin (budget reported as 2,176 million baht). The PWA covers only ~15% of Chiang Rai; ~1,500 village waterworks serve the rest. Eight village systems on the Kok switched to other surface water. | Nation 40068784 (Jul 2026) and Chiang Rai Times *(via search)* (R) | "serves as the main raw water source for the PWA's Chiang Rai branch" | single source chain | ESTABLISHED (as reported) |
| R06 | **How many people use the rivers?** No population figure for the Kok alone was found. An older Thai MRC planning document puts the population of its SA-2T area (the Kok basin plus part of the Thai Mekong basin) at about **1.8 million**. | TNMC-0410a-SA-2T (MRC / Thai National Mekong Committee, archived on iwlearn) *(via search)* (P) | "total population … about 1.8 million" | single source; older data | ESTIMATE · say "hundreds of thousands of people live along these rivers" only if Fact-check finds a current figure. Otherwise use the 20,000-household and Chiang Rai water-supply facts. |
| R07 | The Kok has about 600 m of small-scale whitewater between Tha Ton and Chiang Rai. River tourism (boat trips from Tha Ton to Chiang Rai) is part of the local economy. | W-KOK (E); Star/ANN 12 Apr 2026; Nation 40064984 *(via search)* | "about 600 m of small-scale whitewater halfway between the towns of Tha Ton and Chiang Rai" | single source each | ESTABLISHED |

### Chapter 2: The mines (M)

| ID | Claim | Source (tier) | Quote / location | Confidence | Status |
|---|---|---|---|---|---|
| M01 | **Both rare earths and gold** are reported upstream. Mongabay's review: "rare earth, gold and critical mineral mines". SHRF (Oct 2025): rare-earth **and** gold mining on both sides of the Kok near **Mong Yawn**, in southern Mong Hsat township. Thai reports: gold mines at the head of the Sai. | Mongabay Dec 2026 review; SHRF statement, 28 Oct 2025 (R, advocacy); Stimson 2025 *(via search)* | SHRF *(summary)*: "expanding rare earth and gold mining operations" along the Kok | strong (both minerals are present) | ATTRIBUTED (to the area) · the brief's question: **both** |
| M02 | **Kok headwaters (Stimson 2025):** three rare-earth mines active upstream on the Kok, and at least two possibly under development; one rare-earth mine in the Sai headwaters. Separately, Stimson counted **58 mines** along the Ruak, Lwe and Kok rivers, **44 of them opened 2022–2025**. Stimson notes that satellite imagery generally cannot show who owns or runs a mine. | Stimson Center, "Toxic Rare Earth Mining is Ruining Mekong Tributaries in the Golden Triangle" (2025) and related analyses *(via search)* (R) | "three rare earth mines are active on the upstream of the Kok River, and at least two are possibly under development" | single source (two analyses that don't agree) | ATTRIBUTED · the counts are ESTIMATE |
| M03 | **Sai headwaters:** one rare-earth mine and at least nine gold mines are active near the head of the Sai, with five more gold mines in development (reporting citing Stimson). | Asia Daily / Stimson *(via search)* (R) | as summarised | single source | ATTRIBUTED |
| M04 | **Reuters (June 2025):** the United Wa State Army is protecting new rare-earth mines in eastern Myanmar, between Mong Hsat and Mong Yun, according to four people familiar with the matter. Satellite images showed more than a dozen leaching pools by February 2025. Trucks carried material towards the Chinese border, ~200 km away. Reuters could not independently identify the mines' owners. | Reuters exclusive, via Yahoo Finance, Mining.com, Asia Financial *(via search)* (R) | "Reuters could not independently identify the ownership of the mines" | single source (strong outlet) | ATTRIBUTED (UWSA protection, per the sources) |
| M05 | **Al Jazeera (7 Aug 2025):** Google Earth images showed two new mine sites inside the UWSA's enclave on the Thai border, developed over the previous one to two years. The images are credited to Google Earth / OnGeo Intelligence via SHRF, dated 26 Oct 2024 and 6 May 2025. | Al Jazeera, 7 Aug 2025 *(via search)* (R) | "two new mine sites inside the UWSA's enclave on the Thai border" | single source | ATTRIBUTED |
| M06 | **GISTDA, the Thai space agency,** identified more than 40 new land-clearance sites near the Kok and Sai headwaters in two years (reported June 2025). | Mongabay, 9 Jun 2025 *(via search)* (P via R) | "more than 40 new land-clearance sites" | single source | MEASURED (land clearance; not proof of mining or pollution) |
| M07 | **Thai government study (published 9 Dec 2026):** satellite imagery, field data and lab results for 2019–2026 found **more than 57 mining sites** along the rivers. **17** are associated with increased turbidity entering Thailand. Of 60 exposed areas (4,435 rai), **32 sites covering 3,835 rai (~614 ha)** were confirmed as mining sites. Officials are tracing the owners, investors and buyers. The 17 are linked to **turbidity**, not directly to arsenic. | Nation 40074431 / The Star, 9 Dec 2026; Pattaya Mail; Nature World News *(via search)* (P via R) | "17 associated with increased water turbidity entering Thailand" | single source chain (official) | ATTRIBUTED (turbidity) · not proof of arsenic |
| M08 | **Five priority sites:** researchers singled out five Shan State mines "requiring urgent intervention due to their lack of wastewater treatment systems". On 18 Dec 2026, Deputy PM Yodchanan said some mines in Wa territory had stopped operating, without saying which. | Khaosod English, 18 Dec 2026; Nation 40074840 *(via search)* (R) | as quoted | single source | ATTRIBUTED · "some stopped" is UNCONFIRMED |
| M09 | **October 2024 Thai study after the Mae Sai flood:** sediment left by the September 2024 flood had high levels of mining-linked metals (arsenic, nickel, zinc; zinc reported at 18× the standard). Satellite images pointed to **gold-mining areas in eastern Mong Hsat**, upstream on the Sai. SHRF and The Irrawaddy describe the mines as run by the UWSA. | Thai Department of Natural Resources study (Oct 2024), as relayed by SHRF (27 Nov 2024) and The Irrawaddy *(via search)* (P via R) | Irrawaddy headline: "UWSA gold mines in Myanmar flooding Thai border with toxic mud: report" | single source chain | ATTRIBUTED (the study's conclusion; the UWSA link is per SHRF and The Irrawaddy) |
| M10 | **The mine counts disagree** (sources in the rows above, plus AP, 23 Dec 2026, and Mongabay, Oct 2025, *via search*):<br>- 17: the turbidity link (M07);<br>- 32: confirmed mining sites (9 Dec);<br>- 33: the report to Myanmar and China (27–28 Dec);<br>- "at least 33 mines on the Sai and Kok in Mong Hsat and Tachileik": a Thai deputy PM, via The Diplomat;<br>- "at least 50 mines believed to be responsible": AP, 23 Dec;<br>- 58: Stimson, three rivers;<br>- 513: rare-earth sites along rivers feeding the Mekong, Salween and Irrawaddy (Mongabay/Stimson, Oct 2025). | see left | — | — | **Use only "33 suspected sites" (B3) on screen,** sourced to the Thai government, Dec 2026 |
| M11 | **Methods.**<br>- **Rare earths:** in-situ leaching pumps chemical solutions into hillsides to dissolve the rare earths, which collect in ponds. Mongabay lists ammonium nitrate, ammonium sulphate, oxalic acid and sulphuric acid among the main leaching chemicals used in Myanmar. Contaminated water can be pumped back into the river, and polluted groundwater can seep into it (a Naresuan researcher, via SBS and The Diplomat).<br>- **Gold:** where gold sits in sulphide minerals such as arsenopyrite, processing and tailings release arsenic. Cyanide processing makes the other minerals in the ore more soluble (USGS and academic studies; general science). | Mongabay 2025–26; SBS; USGS publication 70027522; University of Otago geology *(via search)* (R/A) | Mongabay: "pump water and chemicals below the Earth's surface to dissolve and extract valuable minerals" | strong (general method) | ESTABLISHED (how the methods work) · which method each upstream mine uses is ATTRIBUTED |
| M12 | **Mercury and cyanide:** no published measurement or report was found that ties mercury or cyanide use to the specific Kok or Sai mines. According to Mongabay (June 2026), the PCD has reported mercury and cadmium in northern rivers, without attributing a source. | Mongabay, 8 Jun 2026 *(via search)* | "dangerous levels of arsenic, mercury, cadmium and other heavy metals" | single source | MEASURED (presence, per Mongabay) · **don't claim mercury or cyanide use at these mines** |
| M13 | **Who controls the area:** the Mong Yawn area of eastern Mong Hsat is "jointly controlled by the UWSA and the Burmese military regime", so mines need permission from both (SHRF). Wa State's southern region (~13,000 km², ~200,000 people) borders Thailand. The Wa gained it in the 1990s, and run it as the "171st military region". | SHRF, Oct 2025 *(via search)* (R); W-WA (E, citing jqgc 2011 and The Diplomat 2022); ep16 P09–P10 | W-WA: "the 13000 km2 southern region bordering Thailand and consisting of 200,000 people" | single source each | ATTRIBUTED (control, per SHRF) · ESTABLISHED (the Wa southern region exists) |
| M14 | SHRF names a Chinese state-owned company as expanding the Kok mines near Mong Yawn. | SHRF, 28 Oct 2025 *(via search)* (R, advocacy) | — | single source (allegation) | ATTRIBUTED · **Don't name the company in the script** (owner's naming rule; not confirmed by Reuters or Thai officials) |

### Chapters 3–4: The invisible poison, and across the border (S = measurements)

**Limits used.**
- The **Thai surface-water standard for arsenic is 0.01 mg/L** (= 10 µg/L). That is the same number as the **WHO drinking-water
  guideline** (10 µg/L, provisional).
- River water is not drinking water. Say "river water above the standard" for river tests, and say "tap water" only for waterworks
  tests.
- The PCD's guide for sediment: below 10 mg/kg is broadly safe; **above 33 mg/kg is dangerous** for aquatic life.

| ID | Tester · place · date | Value · limit | Source (tier) | Confidence | Status |
|---|---|---|---|---|---|
| S01 | Thai authorities (PCD) · Kok River, Chiang Mai section · **March 2025**, after residents reported cloudy water and rashes after swimming | turbidity ~10× the standard; "unsafe levels of lead and arsenic" | W-KOK, citing Nation 5 Apr 2025 and Bangkok Post 6 Apr 2025 (Tanraksa) *(E → R)* | strong (two outlets) | MEASURED |
| S02 | PCD · Kok River · inspection of **April 2025** | arsenic found in the Kok itself and **none in its tributaries** (which points to the main river, flowing from Myanmar) | Nation 40049935, 13 May 2025 *(via search)* (P via R) | single source | MEASURED |
| S03 | Thai public-health warning · Kok at Mae Ai · May 2025 | 0.026 mg/L vs 0.01 | Nation 40050251; Thaiger *(via search)* | single source | MEASURED |
| S04 | **Mekong River Commission** · the Kok and nearby Mekong · assessment of **3 June 2025** | arsenic above 0.01 mg/L at **4 of 5 sites**, up to ~0.025 mg/L. The upstream sites (Myanmar–Laos border) and Luang Prabang were below the limit. | Laotian Times, 8 Jul 2025; Bangkok Post; Chiang Rai Times; BHRRC *(via search)* (P via R) | strong (several outlets) | MEASURED |
| S05 | PCD · Kok · reported July 2025 | "nearly four times" the WHO limit | NPR, Michael Sullivan, 12 Jul 2025 *(via search)* (R) | single source | MEASURED |
| S06 | **Chiang Mai University** · Kok, Sai, Ruak · Sep 2025 | arsenic **5×** the 0.01 mg/L standard (a government test: nearly 4×) | Mongabay, Gerald Flynn, 20 Apr 2026 *(via search)* (A via R) | single source | MEASURED |
| S07 | PCD **round 16** · Kok, Sai, Ruak, Mekong · reported **20 Mar 2026** | above 0.01 in the **Kok (4 points), Sai (all points) and Mekong (2 points)**. The **Ruak was within the standard at every point.** | Nation 40064048 (ep18 FACTCHECK row 7c) *(via search)* (P via R) | strong (ep18 check) | MEASURED |
| S08 | PCD sediment survey · **Mekong mainstream**, 3 stations in Chiang Rai · published **mid-April 2026** | **73–296 mg/kg**, highest near **Chiang Saen** (more than 9× the 33 mg/kg danger level). Kok, Sai and Ruak sediment: from below 33 up to **57 mg/kg**. | Mongabay, May 2026, "Dangerous arsenic levels detected in Thailand's Mekong mainstream for first time" *(via search)* (P via R) | single source (official data via Mongabay) | MEASURED (the first detection in the main river, per Mongabay) |
| S09 | Chiang Mai University researchers · Kok sediment | arsenic ~**10× "normal"** (baseline not stated) | Mongabay, May 2026 *(via search)* | single source | MEASURED · baseline UNCERTAIN |
| S10 | PCD **round 18** · 27 Apr–1 May 2026 | Kok **0.011 mg/L** (Tha Ton Bridge, Mae Ai) and **0.012** (Mae Na Wang–Tha Ton Friendship Bridge). The Ruak's end section (RU01–RU02) and the Golden Triangle–Ban Hua Wiang section (NK01–NK04) were **within** the standard. | Nation 40066680; Khaosod, 30 Nov 2026 *(via search)* | single source chain (official) | MEASURED |
| S11 | Peer-reviewed study of river water, soil and sediment in the "Mae-Kok River system", with arsenic speciation | As, Pb and Ni in river water "**frequently exceeded international guideline values**". Enrichment factors show "**substantial anthropogenic enrichment, particularly in the upstream reach**". | "Multi-matrix Investigation of Heavy Metals and Arsenic Speciation in the Mae-Kok River System: Chemical Characterization and Source Attribution", *Archives of Environmental Contamination and Toxicology* 90:24 (Springer); accepted 13 Mar, published 27 Apr 2026; doi:10.1007/s00244-026-01188-3; authors not retrieved *(via search)* (A) | single source (peer-reviewed) | MEASURED · "anthropogenic" means human-caused; **it does not name a mine** |
| S12 | PCD · **August 2026** · Kok, Sai and **Ruak** | arsenic above the standard "at multiple locations along the Kok, Sai and Ruak" | Reuters/AFP, 1–2 Dec 2026 (The Star, NST) *(via search)* | strong (wire) | MEASURED · **updates ep18: the Ruak was within limits in Mar 2026, but above at some points in Aug 2026** |
| S13 | Thai monitoring · Sai at **Ban Hua Fai**, Mae Sai · Aug 2026 | **0.284 mg/L** (~28×). Naresuan's AI CARE data: highest reading 28.4×, Aug 2026. | Irrawaddy; Thairath *(via search)* | single source chain | MEASURED |
| S14 | PCD · Sai River · late 2026 | **0.25 mg/L** | Mongabay, Dec 2026, "…sparks protests and policy shifts…" *(via search)* | single source | MEASURED |
| S15 | Thailand's National Nanotechnology Center (NANOTEC) · Sai · **5–6 Nov 2026** | **0.30 mg/L** vs 0.01 | Asia Daily *(via search)* | single source | MEASURED |
| S16 | **Mae Sai local waterworks** · early **Nov 2026** | arsenic at **30×** the safe limit, after which tap water to **14 villages** was suspended | Reuters/AFP, 18 Nov 2026 (The Star, Manila Times, Jakarta Globe) *(via search)* | strong (wire, government source) | MEASURED · the hook |
| S17 | Untreated Sai water · Nov 2026 | **25×** the drinking-water limit | Al Jazeera, 18 Nov 2026 *(via search)* | single source | MEASURED · not tap water |
| S18 | Thai monitoring · Kok · May 2025–Aug 2026 | peak **0.131 mg/L (≈13×)**. A study of 15 Kok stations covered Mar 2025–Oct 2026. | Nation 40074431 (9 Dec 2026); Chiang Rai Times; Asia Daily *(via search)* | single source chain | MEASURED |
| S19 | Kok · **28 Dec 2026** | arsenic **0.008 mg/L (below the limit)**; lead at 0.014 mg/L sent for retest | Asia Daily 24325 *(via search)* | single source | MEASURED · readings fall as well as rise |
| S20 | Community tap water · Chiang Rai · late Dec 2026 ("My School, Safe Water" checks, from 26 Dec) | **0.25 mg/L** in one sample; contamination at 7 educational institutions | Khaosod English, 28 Dec 2026 *(via search)* | single source (fragments only) | MEASURED · confirm before use |
| S21 | Thai **Department of Fisheries** · ~300 aquatic samples from the Kok · announced **23 Nov 2026** | **10 bottom-dwelling species** above safety limits (freshwater prawn, snails, clam, mussel, several catfish and barbs). Reports don't say which contaminant. Advice: avoid bottom-dwellers and fish organs. | Nation 40073840; Khaosod, 23 Nov 2026 (DG Pinsak Suraswadi) *(via search)* | strong (two outlets) | MEASURED |
| S22 | Thai agencies · rice and soil · reported Nov 2026 | Sai and Ruak basins: arsenic over the limits in **soil at 11 of 20** sites and in **rice grains at 16 of 20**. Kok: rice at **7 of 20**. About **16,000 ha** (~100,000 rai) of rice land "at risk". | Nation 40073601 *(via search)* | single source | MEASURED (samples) · 16,000 ha is an ESTIMATE (risk, not loss) |
| S23 | Thai **Department of Groundwater Resources** · Chiang Mai and Chiang Rai · 2026 | **9 of 133** groundwater samples above 0.01; believed to be **natural** (minerals in rock) | Nation 40073595 (17 Nov 2026) *(via search)* | single source | MEASURED · source UNCERTAIN (see U01) |
| S24 | Thai **Ministry of Public Health** · urine of at-risk residents, Chiang Rai · announced **19 Nov 2026** | **31 of 549** above the reference level for inorganic arsenic. They were tested after a screening of 6,269 people in 338 villages; 399 Mae Sai results were pending. How they were exposed is not established. | Nation 40073734; Chiang Rai Times *(via search)* | strong (official) | MEASURED · health link UNCERTAIN |
| S25 | Lao Ministry of Agriculture and Environment · 4 sites in **Vientiane** · Dec 2026 | "slightly" above 0.01. Cause not established (experts quoted by RFA suspect upstream gold mining). | RFA, 9 Dec 2026; The Star, 18 Dec 2026 *(via search)* | single source | MEASURED · source UNCERTAIN · **don't link it to the Kok without evidence** |
| S26 | **Salween** (Thai stretch, Mae Sam Laep) · 2025–26 | A government test found nearly 4× the limit (Mongabay). A PCD spokesperson said no heavy metal was "significantly exceeding" standards in domestic tributaries. | Mongabay, 20 Apr 2026 *(via search)* | contested | MEASURED / DISPUTED · keep to one line, or leave it out |

### Who links the pollution to which source (ATTRIBUTED, all chapters)

| ID | Claim | Source (tier) | Quote / location | Confidence | Status |
|---|---|---|---|---|---|
| T01 | **Kok:** a Naresuan University team led by **Tanapon Phenrat**, commissioned by the Thai government, sampled the Kok in early June 2025. It concluded that the arsenic was more likely linked to **rare-earth** mining, at about **60–70%**. | SBS; The Diplomat, Sep 2025; Latitude Ten *(via search)* (A via R) | "Concentrations in the Kok River can be attributed about 60 to 70 percent … [to] rare earth mining" | single source | ATTRIBUTED |
| T02 | **Sai:** Naresuan researchers (Nov 2026) used chemical analysis and satellite modelling.<br>- "Much of the arsenic-laden sediment in the Sai River" was traced to **gold mining** across the border.<br>- The split was about **68% gold/sulphide vs 32% rare-earth** signal (AI CARE data: 62–73% vs 27–38%).<br>- Arsenic was highest at the border and fell downstream.<br>- Seventeen Sentinel-2 images plus a sediment model pointed to two areas in Myanmar, described as **investigation targets, not confirmed operators**. | Al Jazeera, 18 Nov 2026; Thairath; Asia Daily; Nation 40073812 ("arsenic fingerprints") *(via search)* (A via R) | Al Jazeera: "chemical analysis and satellite modelling traced much of the arsenic-laden sediment in the Sai River to gold mining operations across the border in Myanmar" | single source chain (no paper found) | ATTRIBUTED · **reveal candidate** |
| T03 | Thailand's science minister: "arsenic does not come from nature, it came from mining sites". | Irrawaddy / Thai reports *(via search)* | as quoted | single source | OPINION (an official's, attributed) |
| T04 | Thai Foreign Minister **Sihasak Phuangketkeow** blamed "wastewater from mining". | Reuters/AFP, 18 Nov 2026 *(via search)* | as quoted | single source | ATTRIBUTED |
| T05 | The MRC (2025 summaries) linked the contamination to mining. In 2026 the MRC said "there is no confirmed evidence establishing a direct link between the observed conditions in the Mekong River and mining activities in any specific country or area". | BHRRC summary of the MRC 2025 findings; Mongabay, May 2026 *(via search)* | as quoted | contested (the wording shifted) | DISPUTED / UNCERTAIN · if the MRC is used, quote the 2026 line |
| T06 | Stimson's **Regan Kwan** suggested that heavy seasonal rain may make the leaching ponds at mining sites overflow. | Mongabay, May 2026 *(via search)* | paraphrase | single source | OPINION (an expert's hypothesis) |
| T07 | A Thai mining-engineering lecturer: without identifying the specific chemicals used, it is premature to blame particular mines for the Sai's arsenic. | Thai report, via search (outlet to confirm) | paraphrase | single source | DISPUTED (an expert's caution) |

### Scientific uncertainty (U)

| ID | Claim | Source (tier) | Quote / location | Confidence | Status |
|---|---|---|---|---|---|
| U01 | **Natural background:** arsenic occurs naturally in northern Thai rock and groundwater, and Groundwater Department officials believe the 2026 well exceedances come from minerals in soil and rock. But no source rules out mining for the rivers, and some reporting says contaminated river water seeps into shallow village wells. | Nation 40073595; Chiang Rai Times *(via search)*; Lampang basin study (FAO AGRIS record) | "naturally occurring minerals in soil and rock that dissolve into the groundwater" | strong (natural arsenic exists) | UNCERTAIN (how much is natural and how much is from mining) |
| U02 | **Readings change with the season and with sediment.** Arsenic appears to rise with turbidity; dredging and high flows also contribute. PCD readings dropped after rains while the Sai stayed high, and the Kok was below the limit on 28 Dec 2026. | Chiang Rai Times; Nation; Asia Daily *(via search)* | "arsenic levels appeared to increase with turbidity" | single source chain | UNCERTAIN |
| U03 | **No mine-by-mine proof yet.**<br>- Thai and Chinese teams planned a lab at Mae Fah Luang University to compare chemical fingerprints from individual mines.<br>- Isotope tests were being prepared.<br>- Joint sampling at 12 sites was set for Dec 2026–Jan 2027.<br>- Nobody has published samples taken at the suspected mines. | Nation 40073968; Asia Daily; Khaosod, 27 Nov 2026 (the Chinese envoy's lab offer) *(via search)* | "the origin of arsenic from any single mine still needs site sampling" | strong (that site data is missing) | UNCERTAIN |
| U04 | **Organic vs inorganic arsenic in food:** the fisheries department noted that living things can convert some arsenic into less toxic organic forms. Reports did not say which substances exceeded the limits in the 10 species. | Khaosod; Nature World News *(via search)* | as summarised | single source | UNCERTAIN |
| U05 | **Health:**<br>- No illness has been officially attributed to the rivers. A fisheries-linked summary says surveillance found no cases of illness from arsenic or lead.<br>- The 31 urine cases have no established exposure route.<br>- In 2025, urine samples from two Mae Ai children were reported abnormal. Chiang Mai health officials later said random checks found no one above the standards. | Nation 40052313 (2025); Chiang Mai CityLife, 8 Jul 2025; Nation 40073734 *(via search)* | Chiang Mai official: "long-term health risks cannot yet be dismissed" (paraphrase) | contested | UNCERTAIN / DISPUTED · never claim cases of poisoning |
| U06 | **WHO's 10 µg/L is provisional.** It is set by what labs and treatment can achieve; a value based on health alone would be lower. Long-term exposure can cause cancer and skin lesions. WHO estimates ~140 million people in more than 70 countries drink water above it. | WHO arsenic fact sheet (who.int, *via search*) (P); PMC8985943 review (A) | "The current recommended limit of arsenic in drinking-water is 10 μg/L, although this guideline value is designated as provisional" | strong | ESTABLISHED |

### Chapter 5: The human cost (H)

Private people stay anonymous on screen ("a chilli farmer on the Kok", "a restaurant owner in Tha Ton"). Public figures may be
named.

| ID | Claim | Source (tier) | Quote / location | Confidence | Status |
|---|---|---|---|---|---|
| H01 | Farmers and fishers on the Kok say they have been forced away from the river. One chilli farmer dug a groundwater well costing about **US$1,180**, but buyers still feared contamination, and his price fell sharply. | Reuters via NST, 2 Dec 2026 ("'I don't know how much I've taken in'…"); AFP via The Star, 1 Dec 2026 *(via search)* (R) | the headline quotes a resident | strong (two wires) | ESTABLISHED (as reported) · keep the farmer anonymous |
| H02 | Tourism:<br>- fear of contamination "severely dampened" visitor interest around Tha Ton, a stopover for river trips to Chiang Rai;<br>- restaurants that serve boat tours are struggling ("nobody wants to come due to the pollution", a restaurant representative);<br>- more than 10 Tha Ton schools moved swimming lessons to a pool ~30 km away. | Star/ANN, 12 Apr 2026; Nation 40064984 *(via search)* | as quoted | single source chain | ESTABLISHED (as reported) · no figure for rafting revenue was found |
| H03 | The local outlet Lanner estimated losses of up to **1.3 billion baht a year**, including fishing and tourism (core estimate: **511 million baht** for 20 subdistricts), Sept 2025. | Nation 40055779 *(via search)* | as summarised | single source | ESTIMATE |
| H04 | Mae Sai households pay extra for bottled or trucked water. | ANN ("Mae Sai households bear extra water costs") *(via search)* | as titled | single source | ESTABLISHED (as reported) |
| H05 | A rapid assessment of 424 people in Chiang Mai and Chiang Rai found that **70%** had changed how they use water, and many were paying more. | Mongabay, 8 Jun 2026 *(via search)* | as summarised | single source | ESTIMATE (survey) |
| H06 | **31 May–5 Jun 2026:** more than 600 residents, with monks and students, walked ~68 km over six days, ending in Chiang Rai on World Environment Day. Organiser **Pianporn Deetes**: "This is an emergency." | Mongabay, 8 Jun 2026; Eco-Business *(via search)* | "This is an emergency." | single source chain | ESTABLISHED |
| H07 | Thai activist **Niwat Roykaew**: China is the only country with real influence over the UWSA, and should use it to stop the mining or reduce the damage. | NPR, 12 Jul 2025 *(via search)* | paraphrase | single source | OPINION (attributed) |
| H08 | There was a protest in Chiang Rai on 22 Nov 2026, and Thai river groups demanded that Myanmar halt the mines. | Mongabay, Dec 2026; Nation 40069352 *(via search)* | — | single source each | ESTABLISHED |
| H09 | Indigenous and riverside communities on the Kok are organising to protect it (Global Voices, Aug 2026). | Global Voices, 24 Aug 2026 *(via search)* | — | single source | ESTABLISHED (as reported) |

### Chapter 6: The conflict economy (C)

| ID | Claim | Source (tier) | Quote / location | Confidence | Status |
|---|---|---|---|---|---|
| C01 | Since the 2021 coup and the civil war that followed, Myanmar's army-backed administration "does not have full control over swathes of territory". | Reuters, 29 Dec 2026 *(via search)* | as quoted | strong | ESTABLISHED |
| C02 | Rare-earth mining in Kachin's Chipwi and Momauk "increased rapidly in late 2021", the year of the coup (a local spokesperson). The Kachin mining area grew from ~26,000 ha (Apr 2018) to ~46,700 ha (Apr 2024), with nearly 400 sites by the end of 2024 (a report co-authored by Patrick Meehan). | Mongabay, 16 Sep 2025 *(via search)* (R citing A) | as summarised | single source chain | ESTABLISHED (as reported) |
| C03 | Global Witness: Myanmar had about **300 rare-earth mining sites in 2023**, ~40% more than in 2021, with more than 2,700 collection pools. | Global Witness 2024, via secondary coverage *(via search)* (R) | "more than 2,700 mining collection pools at almost 300 sites" | single source (NGO, satellite) | ESTIMATE |
| C04 | **Why the boom moved south:**<br>- China tightened its own rare-earth rules after finding in 2012 that mining had caused "great damage", and mining shifted into northern Myanmar.<br>- After the **KIA** captured **Pangwa and Chipwi in Oct 2024**, China closed the border crossings.<br>- Mining then expanded into Shan State, where ceasefire groups such as the UWSA kept the border open.<br>- Mongabay dates the shift to Dec 2024, after the KIA defeated the NDA-K. | Rest of World 2026; Frontier Myanmar; Mongabay, Oct 2025; Foreign Policy, 27 Aug 2026 *(via search)* (R) | "rare earths have become a key, competing extractive resource for ethnic armed organizations" (a researcher, in Rest of World) | strong (several outlets) | ESTABLISHED (the sequence) · the causes are ATTRIBUTED |
| C05 | Kachin still holds most of the mines (~80% of those established since 2022), but Stimson identified at least **86 active sites in Shan State**. | Shan Herald / Stimson *(via search)* | as summarised | single source | ESTIMATE |
| C06 | The **UWSA** (formed 1989) is Myanmar's largest non-state army, with an estimated 20,000–30,000 troops. The US designated it a narcotics trafficking organisation in 2003. | ep16 P09, P10 (W-UWSA) | — | strong | ESTABLISHED · name no individuals |
| C07 | NPR: the UWSA declined to comment. Analyst **David Merriman** said China's role is mainly as a buyer, though there is "likely to have been some initial help in setting up some of these assets", and that the mines are controlled by the UWSA. BHRRC describes the mining as "directed by Chinese enterprises". | NPR, 12 Jul 2025; BHRRC *(via search)* | as quoted | contested | ATTRIBUTED / DISPUTED (how much Chinese firms control) |
| C08 | **Dec 2026:** the United Wa State Party upgraded its Department of Industry and Mining Management to a Department of Natural Resources Management, amid Thai pressure. A source close to the party said the aim is to balance extraction and conservation. Earlier, the UWSA reportedly summoned mine owners to enforce environmental standards. | Khaosod English, 12 Dec 2026; Shan News *(via search)* | as summarised | single source each | ESTABLISHED (as reported) |
| C09 | SHRF (May 2026) alleges that trafficked scam-centre workers from Tachileik are used as labour at rare-earth mines in southern Mong Hsat. | Progressive Voice / SHRF, 19 May 2026 *(via search)* (R, advocacy) | — | single source (allegation) | ATTRIBUTED · sensitive: mention only with attribution, or leave it out |

### Chapter 7: The global supply chain (G)

| ID | Claim | Source (tier) | Quote / location | Confidence | Status |
|---|---|---|---|---|---|
| G01 | Global Witness analysis of Chinese customs data: in 2023 Myanmar shipped about **41,700 t of heavy rare-earth oxides** to China. That is more than double China's domestic quota, and about **98% of China's heavy rare-earth oxide imports**. | Global Witness 2024, via Asia Daily and others *(via search)* (R using P data) | "approximately 98 percent of China's heavy rare earth oxide imports for that year" | single source (an NGO's analysis of official data) | ESTIMATE · attribute to Global Witness |
| G02 | Myanmar supplied ~57% of China's total rare-earth imports in a recent year (CSIS), or 60–87% by volume in 2017–2024 (other analysis). Stimson: more than 290,000 t, worth more than US$4.2 bn, exported to China in 2017–2024. | NBC and CNBC, citing CSIS; Stimson *(via search)* | as summarised | contested (different measures) | ESTIMATE · use "most of China's imported rare earths" |
| G03 | USGS: Myanmar produced ~27,000 t of rare earths in 2024, all of it exported to China (via S&P Global). | S&P Global *(via search)* (P via R) | as summarised | single source | ESTIMATE · confirm against USGS Mineral Commodity Summaries 2025 |
| G04 | **Uses:** dysprosium and terbium make neodymium-iron-boron magnets heat-resistant, and these magnets drive **EV motors and wind turbines** (IEA, via S&P). IEA: Myanmar and China together hold ~83% of mined supply of heavy magnet rare earths; China has ~91% of refining and ~94% of sintered-magnet output. | IEA, *Rare earth elements*, executive summary; S&P Global *(via search)* (P) | "Together, Myanmar and China account for approximately 83% of global mined supply of heavy-magnet rare earths" | strong (IEA) | ESTABLISHED |
| G05 | **Thailand in the chain:** Mongabay (Oct 2026) found more than **50 Thai-registered companies** importing critical minerals from Myanmar (antimony, copper, lead, manganese, tin, tungsten and others). Much of it is re-exported to China. Mongabay says the data may be incomplete, and the PCD did not answer which minerals are responsible. | Mongabay, Oct 2026 *(via search)* (R) | "more than 50 Thai-registered companies importing critical minerals from Myanmar" | single source | ATTRIBUTED · **reveal candidate** |
| G06 | **Thai chemicals:** on 30 Nov / 1 Dec 2026, Defence Minister Adul Boonthumjaroen signed controls on exporting **ammonium nitrate, ammonium sulphate, oxalic acid and sulphuric acid** from **15 border districts** (3 in Chiang Rai, 3 in Kanchanaburi, 5 in Tak and 4 in Mae Hong Son). Mongabay calls the measure "more symbolic than effective", because China's chemical exports to Myanmar's mines dwarf Thailand's. | Nation 40074123; ANN; The Star, 1 Dec 2026; Mongabay, Dec 2026 *(via search)* (P via R) | "more symbolic than effective" | strong (the event); single (the assessment) | ESTABLISHED (the controls) · OPINION (Mongabay's assessment) |
| G07 | Thailand plans tighter import controls, a **transit ban on 10 minerals** (including tungsten and manganese), and proof of origin for Myanmar ore. | Nation 40074541 (11 Dec 2026) *(via search)* | as titled | single source | ESTABLISHED (as a plan) |
| G08 | Gold: no reliable source was found on where the upstream gold goes. | — | — | — | **Don't claim a destination for the gold** |
| G09 | Link to episode 12: Myanmar's tin (from the Wa hills) also flows to China, partly through Thai companies (Mongabay / Lighthouse Reports, Dec 2026). | ep12 [MG] | — | strong | ESTABLISHED |

### Chapter 8: Who is responsible? (A = actions, L = law)

| ID | Claim | Source (tier) | Quote / location | Confidence | Status |
|---|---|---|---|---|---|
| A01 | May 2025: Thailand's deputy PM set up a 17-agency taskforce, and the National Environment Board created a surface-water subcommittee. Thailand urged talks with Myanmar and China. | Nation 40049935 (13 May 2025); Khaosod, 28 May 2025 *(via search)* | as summarised | single source chain | ESTABLISHED |
| A02 | **6 (or 7) Aug 2026:** during Min Aung Hlaing's visit to Bangkok, Thailand and Myanmar signed a six-page, three-year Terms of Reference for joint water monitoring, data sharing and technical cooperation on the Kok and Sai. Thailand's PCD and Myanmar's Environmental Conservation Department lead. | Nation; BKK Tribune; InDepthNews; Mongabay, 17 Nov 2026 *(via search)* | "six-page agreement" | strong | ESTABLISHED · date: "August 2026" |
| A03 | Mongabay saw both the Thai draft and the signed text. At Myanmar's request, the final version dropped joint investigation of pollution sources and joint reports (and, according to another outlet, early-warning systems). A Thai government source confirmed the changes came from Myanmar. | Mongabay, 17 Nov 2026; Chiang Rai Times *(via search)* | "the changes came from the Myanmar side" (paraphrase) | single source | ATTRIBUTED |
| A04 | **25–26 Nov 2026:** first Joint Working Group meeting, in Bangkok. The two sides agreed on a three-year action plan, and agreed in principle on **12 sampling sites, six in each country** (the split by river is reported differently). | Nation 40073995; The Star, 27 Nov 2026 *(via search)* | "12 locations … six in each country" | strong | ESTABLISHED |
| A05 | Thailand proposed a **six-month suspension** at suspected mines, and (Bloomberg, 24 Nov 2026) asked China to help. | Nation 40073968; Bloomberg, 24 Nov 2026 *(via search)* | as summarised | strong | ESTABLISHED |
| A06 | **30 Nov 2026, Tachileik:** a Thai delegation (Sihasak, Yodchanan) met Myanmar officials.<br>- Myanmar's delegation **declined** the six-month halt, and agreed to seek approval for six joint monitoring stations.<br>- Myanmar said its own tests were within its surface-water standard.<br>- Myanmar has not accepted that the contamination comes from its territory. | Nation 40074099; Irrawaddy; Khaosod, 30 Nov 2026; The Star *(via search)* | "Myanmar has not accepted that the contamination comes from its territory" (Khaosod paraphrase) | strong | ESTABLISHED (the talks) · DISPUTED (the source) |
| A07 | The National Environment Board agreed **in principle**, around 1–2 Dec 2026, to a **pollution control zone** covering ~150 km of the Kok (and areas on the Sai and Ruak). No Royal Gazette publication was found. | Nation 40073795, 40073781; Khaosod, 24 Nov 2026 *(via search)* | as summarised | single source chain | ESTABLISHED (in principle) · not yet in force |
| A08 | China:<br>- On 25 Nov 2026, MFA spokesperson **Guo Jiakun** said China is "highly concerned" and will send experts to support the joint field investigation.<br>- He said China "always asks Chinese enterprises overseas to abide by local laws and regulations and opposes any act that harms the ecological environment".<br>- China did not say whether it supports the six-month halt.<br>- Ambassador **Zhang Jianwei** offered specialists and a joint testing lab, and said China would take legal action if Chinese firms were found responsible. | Global Times, 25 Nov 2026; Anadolu; Khaosod, 27 Nov 2026 *(via search)* (P via R) | as quoted | strong | ESTABLISHED (the statements) |
| A09 | PM Anutin said he raised the pollution with **Xi Jinping**, who told him China did not support industries that harmed people's health. On 18 Dec 2026, Deputy PM Yodchanan asked China to help investigate the mines, and China "agreed to review" Thailand's proposals. | Nation 40074061, 40074781; Khaosod, 18 Dec 2026 *(via search)* | as summarised | single source chain | ATTRIBUTED (Anutin's account of Xi) |
| A10 | **27–28 Dec 2026, Guilin:** the 33-site report went to Min Aung Hlaing and Li Qiang (see B3). | B3 sources | — | strong | ESTABLISHED |
| A11 | ASEAN: no ASEAN agreement on transboundary **river** pollution was found. ASEAN does have a legally binding **Agreement on Transboundary Haze Pollution (2002)**. | W-HAZE (E) | "a legally binding environmental agreement signed in 2002 … to reduce haze pollution" | strong (the haze treaty); the absence is a research finding | ESTABLISHED (haze) · say "ASEAN has a treaty for smoke, but none for rivers" only after Fact-check confirms it |
| A12 | The **MRC** does no independent field testing, and has no regulatory authority over China or Myanmar, which are only dialogue partners. | Irrawaddy; KPL *(via search)*; ep18 | as summarised | strong | ESTABLISHED |
| L01 | **Trail Smelter (1941):** a US–Canada arbitral tribunal ruled on smoke from a smelter in Trail, British Columbia. The case helped establish the "harm principle" of transboundary pollution law. The tribunal: "no State has the right to use or permit the use of its territory in such a manner as to cause injury by fumes in or to the territory of another … when the case is of serious consequence and the injury is established by clear and convincing evidence." | W-TRAIL (E; Wirth 1996, *Environmental History*); the award is in the UN *Reports of International Arbitral Awards*, vol. III (P; quote to confirm at legal.un.org) | W-TRAIL: "eventually contributed to establishing the harm principle in the environmental law of transboundary pollution" | strong | ESTABLISHED · note the burden of proof: "clear and convincing evidence" |
| L02 | **Stockholm Declaration (1972), Principle 21** (repeated as **Rio 1992, Principle 2**): states have the sovereign right to exploit their own resources, "and the responsibility to ensure that activities within their **jurisdiction or control** do not cause damage to the environment of other States". | UN Stockholm Declaration text (P; quote from the text, to confirm at un.org) | as quoted | strong | ESTABLISHED |
| L03 | The **UN Watercourses Convention (1997)** entered into force in 2014. Among the Mekong countries, only **Vietnam** is a party; Thailand and Myanmar are not. | W-UNWC categories "Treaties entered into force in 2014" and the party list (E) | — | single source (E) | ESTABLISHED once checked against the UN Treaty Collection |
| L04 | **Analysis (label OPINION / ANALYSIS):** the words "jurisdiction or control" are the legal puzzle here. The suspected mines are in areas the Myanmar government does not fully control (C01), and which SHRF says are shared with the UWSA (M13). | RBS analysis built on L02, C01 and M13 | — | — | OPINION · say "this raises a question", not "the law fails" |

### Owner photos (P), with the owner's decisions of 31 Dec 2026

Owner rules (BRIEF.md):
- Photos whose exact place isn't confirmed carry an on-screen **"Example image"** label. The upload description adds one line
  saying some photos are examples only.
- **No stock photos.** The two stock images were deleted, and are not listed here.
- **Recognisable faces get a light blur.**

| ID | File | Research finding | Use |
|---|---|---|---|
| P01 | mine_valley_kachin.png | The AsiaNews caption reads "Myanmar, **Kachin**". The plastic-lined heap-and-pond layout is consistent with rare-earth leaching (Global Witness describes collection pools in Kachin). Kachin State lies several hundred km north of the headwaters of the Kok, Sai and Ruak (southern Shan State, on the Thai border), and is not in their basins. | **Confirmed not in the Kok basin.** Show only as a labelled **"Example image"**, e.g. "Example image: a rare-earth mine in Kachin State, Myanmar (not in the Kok basin) · photo via AsiaNews". Best placed in ch. 6–7 (where the boom began). Never present it as a source of Thailand's pollution. |
| P02 | open_pit_mine.png | The terraced dark rock walls and green pit lakes look like **jade mining at Hpakant, Kachin**, not rare-earth or gold mining. An RFA article, "Residents Call For End to Mining Activities in Myanmar's Kachin State" (28 Dec 2018), uses an image file named `myanmar-jade-mine-kachin-state-oct4-2015.jpg`. Not confirmed to be the same image. | **Probably a Kachin jade mine** (see ep15). Don't use it for the Kok or Sai story. If it is used at all: "Example image: a mine in northern Myanmar · photo via RFA". |
| P03 | mine_satellite.png | A blue-roofed camp and processing sheds beside a brown river in forest; Google imagery credited via Shan Herald. SHRF/SHAN published Google imagery of mines on both sides of the Kok near Mong Yawn (Oct 2025), but this image's location is not confirmed. | Use the place only as the source article states it. Until that is confirmed: "Example image: satellite view of a mining camp beside a river · image via Shan Herald Agency for News · Google imagery". |
| P04 | confluence_aerial.png | A narrower brown river meets a wide river beside a town with a golden statue on the riverside. The high-rises on the far bank resemble the Laos side of the Golden Triangle. It may be the Ruak–Mekong confluence at Sop Ruak, but this is **not certain**. | Generic caption ("A tributary meets the Mekong, northern Thailand"), with the "Example image" label unless the source page names the place. |
| P05 | fishers_boat, officials_sampling, sampling_boat, riverbank_boat, sediment_sampling | Recognisable or partly visible faces. | **Light blur** on recognisable faces, enough that no one can be identified, without hiding the scene. Credit "Photo via <site>". |
| P06 | river_aerial_dusk.png | Unidentified; may be a stock photo (BRIEF.md). | **Don't use** unless the owner confirms it is not stock. |
| P07 | river_town_aerial.png, riverside_farm.png | Places unidentified (detik; SCMP). | Generic caption plus the "Example image" label. |

---

## Timeline (carousel: pick 5–8)

| Date | Event | Rows | Status |
|---|---|---|---|
| Feb 2021 | Military coup; rare-earth mining in Kachin "increased rapidly in late 2021" | C02, BLUEPRINT | ESTABLISHED |
| Sep–Oct 2024 | Flood mud in Mae Sai; a Thai study links it to gold-mining areas in eastern Mong Hsat | M09 | ATTRIBUTED |
| Oct–Dec 2024 | The KIA takes Pangwa; China shuts the crossings; mining expands into Shan State | C04 | ESTABLISHED (sequence) |
| **Mar–Apr 2025** | The Kok turns cloudy; Thai tests find arsenic and lead | S01–S02 | MEASURED |
| 3 Jun 2025 | Mekong River Commission: arsenic above the limit at 4 of 5 sites | S04 | MEASURED |
| Apr 2026 | Arsenic found in Mekong riverbed sediment, up to 296 mg/kg near Chiang Saen | S08 | MEASURED |
| 31 May–5 Jun 2026 | 600+ residents walk 68 km: "This is an emergency" | H06 | ESTABLISHED |
| Aug 2026 | Thailand and Myanmar sign a three-year monitoring agreement | A02–A03 | ESTABLISHED |
| **Early Nov 2026** | Tap water cut to 14 Mae Sai villages (more than 20,000 households) | S16, B2 | MEASURED |
| 19 Nov 2026 | 31 of 549 tested residents above the arsenic reference level | S24 | MEASURED |
| 30 Nov–1 Dec 2026 | Myanmar declines a six-month halt; Thailand controls four mining chemicals at the border | A06, G06 | ESTABLISHED |
| **27–28 Dec 2026** | A report on 33 suspected sites is handed to Myanmar's president and China's premier | B3, A10 | ESTABLISHED |

## Key numbers

| Number | What | Row | Status |
|---|---|---|---|
| 0.01 mg/L (10 µg/L) | Thai surface-water standard and WHO drinking-water guideline for arsenic | S, U06 | ESTABLISHED |
| 30× | Mae Sai waterworks arsenic, Nov 2026 | S16 | MEASURED |
| 14 villages / more than 20,000 households | tap water suspended, Mae Sai | B2 | MEASURED (government figure) |
| ~25–30× | untreated Sai water, Nov 2026 (0.25–0.30 mg/L) | S14–S17 | MEASURED |
| ~13× | peak on the Kok, 2025–26 (0.131 mg/L) | S18 | MEASURED |
| 296 mg/kg | Mekong sediment near Chiang Saen (danger level: 33) | S08 | MEASURED |
| 10 species | bottom-dwellers in the Kok above the limits | S21 | MEASURED |
| 31 of 549 | residents above the urine reference level | S24 | MEASURED |
| ~68% / ~32% | excess arsenic in the Sai: gold/sulphide vs rare-earth signal | T02 | ATTRIBUTED |
| 60–70% | share of the Kok's arsenic linked to rare-earth mining | T01 | ATTRIBUTED |
| 33 | suspected sites in Thailand's Dec 2026 report | B3 | ESTABLISHED (that Thailand says so) |
| ~98% | Myanmar's share of China's heavy rare-earth oxide imports, 2023 | G01 | ESTIMATE (Global Witness) |
| 50+ | Thai-registered firms importing Myanmar's critical minerals | G05 | ATTRIBUTED (Mongabay) |
| 15 districts / 4 chemicals | Thai export controls, 30 Nov 2026 | G06 | ESTABLISHED |
| 16,000 ha | rice land "at risk" | S22 | ESTIMATE |

## Key people and places

**Public figures (may be named):**
- **Anutin Charnvirakul**, Thai prime minister.
- **Min Aung Hlaing**, Myanmar's president since April 2026 (use the BLUEPRINT first-mention line).
- **Li Qiang**, Chinese premier.
- **Ekkapob Pianpises**, Thai government spokesman.
- **Sihasak Phuangketkeow**, Thai foreign minister and deputy PM.
- **Yodchanan Wongsawat**, deputy PM.
- **Adul Boonthumjaroen**, defence minister.
- **Pinsak Suraswadi**, director-general of fisheries.
- **Guo Jiakun** and **Mao Ning**, PRC foreign ministry spokespeople.
- **Zhang Jianwei**, Chinese ambassador.
- Researchers: **Tanapon Phenrat** (Naresuan University), **Regan Kwan** (Stimson), **David Merriman** (analyst, quoted by NPR).
- Campaigners: **Pianporn Deetes** and **Niwat Roykaew** (public advocates, quoted in published reporting).

Residents stay anonymous.

**Places and Burmese spellings.** Every Burmese form below is the **title of a my.wikipedia article**, reached through en.wikipedia
`langlinks`. That is a weak source, and the owner should confirm each one. Anything not found stays in Latin letters.

| English | Burmese (source) | Note |
|---|---|---|
| Kok River | ကော့မြစ် (my.wikipedia title) | The brief's ကော့ခ် / ကုတ် were **not found**; don't use them |
| Ruak River | ရောက်မြစ် (my.wikipedia title) | |
| Sai River (Mae Sai River) | not found → **Latin only** | |
| Mekong | မဲခေါင်မြစ် (my.wikipedia title) | |
| Salween | သံလွင်မြစ် (my.wikipedia title) | |
| Shan State | ရှမ်းပြည်နယ် (my.wikipedia title) | |
| Tachileik | တာချီလိတ်မြို့ (my.wikipedia title) | |
| Mong Hsat (town / township) | မိုင်းဆတ်မြို့ / မိုင်းဆတ်မြို့နယ် (my.wikipedia title; en.wikipedia infobox) | |
| Mong Yawn (southern Mong Hsat) | not found → **Latin only** | **Not** the same place as Mong Yawng township (မိုင်းယောင်း), east of Kengtung |
| Mong Yun | not found → Latin only | |
| Kengtung | ကျိုင်းတုံမြို့ (my.wikipedia title) | |
| Mae Sai | မယ်ဆိုင်မြို့ (my.wikipedia title) | |
| Chiang Rai / Chiang Mai province | ချင်းရိုင်ခရိုင် / ချင်းမိုင်ခရိုင် (my.wikipedia titles) | |
| Thailand | ထိုင်းနိုင်ငံ | |
| Tha Ton, Mae Ai, Chiang Saen, Sop Ruak, Ban Hua Fai | not found → Latin only | |
| United Wa State Army | ဝပြည် သွေးစည်းညီညွတ်ရေး တပ်မတော် (my.wikipedia title) | |
| Wa State | ဝပြည်နယ် (my.wikipedia title) | |
| Tatmadaw | တပ်မတော် | |
| **arsenic** | **စိန်ဖြူ** (my.wikipedia title of "Arsenic") | The brief's အာဆင်းနစ် was **not found**; use စိန်ဖြူ after the owner checks it |
| rare-earth elements | မြေရှားဒြပ်စင်များ (my.wikipedia title) | |
| gold / mercury / cyanide / lead / cadmium | ရွှေ / ပြဒါး / ဆိုင်ယာနိုက် / ခဲ / ကတ်မီယမ် (my.wikipedia titles) | |
| mining | သတ္တုတွင်းလုပ်ငန်း (my.wikipedia title) | |
| electric vehicles | လျှပ်စစ်စွမ်းအင်သုံး ယာဉ်များ (my.wikipedia title) | |
| heavy metals, in-situ leaching, sediment | not found → describe in plain Burmese, for the owner to approve | |

---

## 1. Primary sources

| Claim | Document / record | Date | Where | Quote | Confidence |
|---|---|---|---|---|---|
| Arsenic in the Kok, Sai and Mekong; Ruak within (round 16) | Thai Pollution Control Department, monitoring round 16 | 20 Mar 2026 | via Nation 40064048 | see S07 | strong |
| Round 18 values | PCD round 18 | 27 Apr–1 May 2026 | via Nation 40066680 | see S10 | single chain |
| Mekong sediment, 73–296 mg/kg | PCD sediment survey | mid-Apr 2026 | via Mongabay, May 2026 | see S08 | single chain |
| August 2026 exceedances, including the Ruak | PCD | Aug 2026 | via Reuters/AFP, Dec 2026 | see S12 | strong |
| 4 of 5 sites above the limit | MRC assessment | 3 Jun 2025 | via Laotian Times, Bangkok Post | see S04 | strong |
| 14 villages, more than 20,000 households | Thai government statement; the PM's order | 17–18 Nov 2026 | via Reuters/AFP | see B2 | strong |
| 31 of 549 urine samples | Ministry of Public Health | 19 Nov 2026 | via Nation 40073734 | see S24 | strong |
| 10 species | Department of Fisheries | 23 Nov 2026 | via Nation, Khaosod | see S21 | strong |
| 9 of 133 wells | Department of Groundwater Resources | Nov 2026 | via Nation 40073595 | see S23 | single |
| 2019–26 study: 57 / 17 / 32 sites | Thai government (study led by the environment ministry and GISTDA) | 9 Dec 2026 | via Nation 40074431 | see M07 | single chain |
| 33-site report | Thai government spokesman | 29 Dec 2026 | via Reuters | see B3 | strong |
| Chemical export controls | Defence Ministry notice, Royal Gazette | 30 Nov 2026 | via Nation 40074123, The Star | see G06 | strong |
| Thai–Myanmar Terms of Reference | signed text (6 pp.) | Aug 2026 | via Mongabay, 17 Nov 2026 | see A02–A03 | strong |
| China's position | PRC MFA briefing (Guo Jiakun) | 25 Nov 2026 | via Global Times | see A08 | strong |
| WHO guideline | WHO arsenic fact sheet | current | who.int (not opened) | see U06 | strong |
| Heavy rare-earth supply shares | IEA, *Rare earth elements* | 2025 | iea.org (not opened) | see G04 | strong |
| Myanmar's rare-earth output | USGS Mineral Commodity Summaries | 2025 | via S&P Global | see G03 | single |
| The harm principle | Trail Smelter award, RIAA vol. III | 1938/1941 | legal.un.org (not opened) | see L01 | strong |
| Responsibility for activities under a state's "jurisdiction or control" | Stockholm Declaration, Principle 21; Rio Declaration, Principle 2 | 1972; 1992 | un.org (not opened) | see L02 | strong |
| Parties to the UN Watercourses Convention | UN Treaty Collection | — | via W-UNWC | see L03 | check |

## 2. Academic sources

| Claim | Author, title, journal or publisher, year | Page / section | Quote | Confidence |
|---|---|---|---|---|
| As, Pb and Ni exceed guidelines; human-caused enrichment upstream | (authors to retrieve), "Multi-matrix Investigation of Heavy Metals and Arsenic Speciation in the Mae-Kok River System: Chemical Characterization and Source Attribution", *Archives of Environmental Contamination and Toxicology* 90, art. 24, 2026, doi:10.1007/s00244-026-01188-3 | abstract | see S11 | single (peer-reviewed) |
| 60–70% of the Kok's arsenic linked to rare earths | Tanapon Phenrat et al., Naresuan University, study commissioned by the government (2025) | via SBS, The Diplomat | see T01 | single (not peer-reviewed, as far as found) |
| The Sai's 68/32 fingerprint | Naresuan University / AI CARE cluster (2026) | via Al Jazeera, Thairath | see T02 | single (no paper found) |
| Kok sediment 10× normal; Kok, Sai and Ruak water 5× the limit | Chiang Mai University researchers (2025–26) | via Mongabay | see S06, S09 | single |
| The Kachin rare-earth frontier, and its mining area 2018–2024 | Meehan, P., Sadan, M., and Dan Seng Lawn, "The Myanmar borderlands as a green energy transition 'sacrifice zone': a case study of rare earth mining in Kachin state", *The Extractive Industries and Society*, 2025. Related report co-authored by Meehan (Oct 2026), "Contested Rare Earth Frontiers in the Myanmar–China Borderlands" (not opened). | abstract; via Mongabay | see C02 | single |
| Arsenic in gold ores and cyanidation tailings | USGS publication 70027522, "Speciation and characterization of arsenic in gold ores and cyanidation tailings using X-ray absorption spectroscopy" | abstract | see M11 | strong (general science) |
| WHO's 10 µg/L is not health-based | PMC8985943 (2022 review) | abstract | see U06 | single |
| History of the Trail Smelter case | Wirth, J.D., "The Trail Smelter Dispute: Canadians and Americans Confront Transboundary Pollution, 1927–41", *Environmental History* 1(2), 1996 | via W-TRAIL | see L01 | strong |

## 3. Independent reporting

| Claim | Outlet / organisation, author, date | URL | Quote | Confidence |
|---|---|---|---|---|
| 33-site report | Reuters, 29 Dec 2026 | https://www.bangkokpost.com/thailand/general/3379648/thailand-hands-myanmar-report-on-33-sites-tied-to-river-pollution · https://www.mining.com/web/thailand-hands-myanmar-report-on-33-sites-tied-to-river-pollution/ | see B3 | strong |
| The Guilin meeting, 27 Dec | The Nation; The Star; Khaosod; CNA | https://www.nationthailand.com/news/general/40075130 · https://www.thestar.com.my/aseanplus/aseanplus-news/2026/12/28/myanmar-president-meets-thai-prime-minister-in-china | see B3 | strong |
| Report to Li Qiang | The Nation | https://www.nationthailand.com/news/asean/40075174 | see B3 | single |
| Tap water, 14 villages | Reuters/AFP, 18 Nov 2026; Al Jazeera, 18 Nov 2026 | https://www.thestar.com.my/aseanplus/aseanplus-news/2026/11/18/thailand-orders-clean-water-for-thousands-facing-arsenic-pollution · https://www.aljazeera.com/news/2026/11/18/arsenic-pollution-linked-to-myanmar-mining-prompts-water-alert-in-thailand | see B2, S16, T02 | strong |
| Year-end review (the brief's "Dec 30") | Mongabay, Dec 2026 | https://news.mongabay.com/2026/12/environmental-crises-gripped-southeast-asias-air-water-and-wildlife-in-2026/ | see B1 | single |
| Protests and policy shifts; the chemical ban "symbolic" | Mongabay, Dec 2026 | https://news.mongabay.com/2026/12/myanmar-mining-pollution-sparks-protests-and-policy-shifts-in-thailand/ | see G06 | single |
| Agreement weakened | Mongabay, 17 Nov 2026 | https://news.mongabay.com/2026/11/thailand-myanmar-river-pollution-agreement-was-weakened-then-signed-china-remains-silent/ | see A03 | single |
| Thai firms and China | Mongabay, Oct 2026 | https://news.mongabay.com/2026/10/myanmars-polluting-mines-selling-to-china-through-thai-companies/ | see G05 | single |
| Peace walk | Mongabay, 8 Jun 2026 | https://news.mongabay.com/2026/06/northern-thai-residents-march-for-action-on-polluted-rivers-this-is-an-emergency/ | see H06 | single |
| Mekong sediment | Mongabay, May 2026 | https://news.mongabay.com/2026/05/dangerous-arsenic-levels-detected-in-thailands-mekong-mainstream-for-first-time/ | see S08 | single |
| Salween | Mongabay, Gerald Flynn, 20 Apr 2026 | https://news.mongabay.com/2026/04/asias-longest-free-flowing-river-contaminated-by-arsenic-linked-to-myanmar-mines/ | see S06, S26 | single |
| Mining shifts to Shan State; 513 sites | Mongabay, Oct 2025 | https://news.mongabay.com/2025/10/more-thai-rivers-and-downstream-communities-at-risk-from-myanmars-rare-earth-mines/ | see C04, M10 | single |
| Kachin deforestation | Mongabay, 16 Sep 2025 | https://news.mongabay.com/2025/09/satellite-data-show-burst-of-deforestation-in-myanmar-rare-earth-mining-hotspots/ | see C02 | single |
| First Mongabay report; GISTDA | Mongabay, 9 Jun 2025 | https://news.mongabay.com/2025/06/rare-earth-rush-in-myanmar-blamed-for-toxic-river-spillover-into-thailand/ | see M06 | single |
| UWSA, Merriman, Niwat | NPR, Michael Sullivan, 12 Jul 2025 | https://www.npr.org/2025/07/12/nx-s1-5437955/myanmar-rare-earth-metals-regional-environmental-disaster | see S05, C07, H07 | single |
| UWSA protects new mines | Reuters exclusive, Jun 2025 | https://www.mining.com/web/china-backed-militia-secures-control-of-new-rare-earth-mines-in-myanmar | see M04 | single |
| Satellite surge | Al Jazeera, 7 Aug 2025 | https://www.aljazeera.com/news/2025/8/7/satellite-images-show-surge-in-rare-earth-mining-in-rebel-held-myanmar | see M05 | single |
| Mine counts in the headwaters | Stimson Center, 2025 | https://www.stimson.org/2025/toxic-rare-earth-mining-is-ruining-mekong-tributaries-in-the-golden-triangle/ | see M02 | single |
| Farmers forced away | Reuters (NST), 2 Dec 2026; AFP (The Star), 1 Dec 2026 | https://www.nst.com.my/amp/world/region/2026/12/1590956/i-dont-know-how-much-ive-taken-toxic-pollution-threatens-kok-river · https://www.thestar.com.my/news/world/2026/12/01/farmers-shun-thailand039s-kok-river-over-toxic-pollution | see H01, S12 | strong |
| AP overview | AP, 23 Dec 2026 | https://www.wral.com/news/ap/16e70-thailand-acts-to-curb-toxic-runoff-from-rare-earth-mines-in-myanmar/ | see M10 | single |
| China and the Wa | The Nation | https://www.nationthailand.com/news/asean/40074061 | see B2, A09 | single |
| Six-month halt; no deal | The Nation | https://www.nationthailand.com/news/asean/40073968 · https://www.nationthailand.com/news/asean/40074099 | see A05–A06 | strong |
| Myanmar's position | Khaosod English, 30 Nov 2026 | https://www.khaosodenglish.com/politics/2026/11/30/thailand-seeks-joint-water-stations-and-mine-pause-in-myanmar/ | see A06 | single |
| SHRF on the Kok mines | Shan Human Rights Foundation, 28 Oct 2025 | https://shanhumanrights.org/?p=4404 | see M01, M13 | single (advocacy) |
| SHRF/Irrawaddy on flood mud | The Irrawaddy | https://www.irrawaddy.com/news/burma/uwsa-gold-mines-in-myanmar-flooding-thai-border-with-toxic-mud-report.html | see M09 | single |
| Wa reorganisation | Khaosod English, 12 Dec 2026 | https://khaosodenglish.com/politics/2026/12/12/wa-upgrades-mining-oversight-amid-thai-pressure-over-arsenic-contamination | see C08 | single |
| China's foreign ministry | Global Times, 25 Nov 2026; Anadolu | https://www.globaltimes.cn/page/202611/1375027.shtml · https://www.aa.com.tr/en/greenline/pollution/beijing-urges-against-harming-environment-as-thailand-myanmar-hold-river-pollution-talks/1832422 | see A08 | strong |
| Rare-earth supply chain | Global Witness 2024 (via Asia Daily and D+C); CNBC, 24 Jun 2025; S&P Global | https://asiadaily.org/news/24266/ · https://www.dandc.eu/en/article/myanmar-rare-earths-kachin-china | see G01–G03 | single (Global Witness) |
| UNDP local data project | UNDP Thailand | https://www.undp.org/thailand/stories/kok-river-still-safe-connecting-data-and-communities-tackle-pollution | (not read in full) | — |

## 4. Counterarguments and disputed claims

| Interpretation or claim | Who holds it | Evidence offered | How strong that evidence is | How the video presents it |
|---|---|---|---|---|
| Myanmar's rivers meet standards on its side; it is not proven that the contamination comes from Myanmar | Myanmar government (Min Aung Hlaing to Anutin; Myanmar's delegation at Tachileik, 30 Nov 2026) | Myanmar's own tests at six Tachileik sites, within its surface-water standard. The data is not published. | Weak to moderate: unpublished, one-sided, and taken after Myanmar refused a Thai inspection. But it is the only upstream data. | *Shown as a competing interpretation*, with the evidence gap stated ("Myanmar's own results have not been published") |
| Pollution has many causes (geology, climate, human activity); Chinese firms must obey local laws; Thai tests show the water "meets safety standards in general" (June 2026) | PRC foreign ministry, Global Times, Chinese Embassy in Bangkok | General statements, and a selective reading of earlier Thai test rounds | Weak for these specific rivers, which have exceeded the limits repeatedly since. But it is correct that natural arsenic exists. | State China's position as given, then show the measurements |
| Natural arsenic explains some readings | Thai Groundwater Department (for groundwater); a sediment study (patterns consistent with both natural weathering and human activity) | Groundwater chemistry; enrichment factors | Real for groundwater. It does not explain the river profile (highest at the border, falling downstream) or why it started in 2025. | *Shown as genuine uncertainty* (U01), not as a "side" equal to the measurements |
| It is too early to blame specific mines | A Thai mining-engineering lecturer; the MRC (2026 wording); Thai officials themselves (the 17 sites are a turbidity link) | No sampling at the mine sites; models only | Strong as a caution. It does not dispute the measurements. | Say plainly: "Researchers can trace the poison to areas, but not yet to individual mines." |
| Rare earths are to blame | Much early reporting (Mongabay 2025, NPR, Stimson) | Satellite counts, leaching pools, Naresuan 2025 (the Kok) | Moderate for the Kok. The Sai's fingerprint points mainly to gold (T02). | *Correct the simple story:* "In the Kok, mostly rare earths; in the Sai, mostly gold, according to Thai researchers." |
| Chinese companies direct the mines | BHRRC summary; SHRF (names a state-owned firm); Thai officials (researchers say "many are Chinese-run") | Local testimony, satellite imagery | Neither Reuters nor Stimson established ownership; Merriman calls China "mainly a buyer" | Attribute every time; don't name firms; say "Reuters could not establish who owns the mines" |
| The UWSA runs the mines | SHRF, The Irrawaddy, NPR, Reuters ("four people familiar" say the UWSA protects them) | Local sources; control of territory | Moderate. Control of the territory is well documented; who operates and profits is less so. | "In areas controlled by, or shared with, the United Wa State Army, according to…" |
| Children were poisoned (2025) | A report from Mae Ai (urine of two children) | Four urine samples | Weak; the health office later reported no exceedances in random checks | *Mentioned as unsupported* for any "poisoning" claim. Use the official 31-of-549 figure instead. |
| The river is now safe | Health Ministry (Feb 2026); a Kok reading of 0.008 mg/L on 28 Dec 2026 | Individual test rounds | Readings vary by season and site, and the Sai stayed high | Show the rise and fall honestly. Never say "safe now" or "poisoned everywhere". |
| The 30 Dec Mongabay "investigation" | the brief | — | It is a year-end review (B1) | Fix the wording |

## 5. Fact-check log

*Filled in by the Fact-checking agent (`rbs-fact-check`), first pass, 31 Dec 2026. Full table and fixes in `FACTCHECK.md`.
Research-stage verdict: **FAIL** (3 ❌; 23 ✅, 29 ⚠️ of 55 distinct claims). The sheet is fit for scripting once fixes 1–3 are applied
and every ⚠️ row keeps its hedge.*

| Item | Type (name / date / figure / location / quote) | Verified against | Result |
|---|---|---|---|
| B1 Mongabay "30 Dec" | date / label | Search: the review's title and URL (2026/12) exist | ⚠️ a year-end review, not an investigation; the 30 Dec date, author and quote are not confirmed |
| B2 / S16 Mae Sai | figure / location | Al Jazeera 18 Nov; Nation 40073283; Chiang Rai Times; Reuters/AFP | ✅ 14 villages, "more than 20,000 households, the government said", ~30× in the river water at the plant; ⚠️ "lost access" (supply partly restored by 9 Nov) |
| B3 / A10 33 sites | date / names | Reuters (Kitco) 29 Dec; Nation 40075130, 40075174; The Star 28 Dec; Khaosod 27 Dec | ✅ the event; ⚠️ the day: Min Aung Hlaing 27 Dec (Nation/Star) or "Monday" 28 Dec (Reuters); Li Qiang 28 Dec |
| A06 Tachileik, 30 Nov | date / position | Nation 40074099; The Star | ✅ "declined to commit"; Myanmar: 2022–26 readings within **national** limits; new: a Shan minister acknowledged one Nov Sai sample above the WHO guideline (⚠️ single chain) |
| S04 MRC, 3 Jun 2025 | figure | Laotian Times; Bangkok Tribune; Irrawaddy; BHRRC | ✅ 4 of 5 sites, up to 0.025 mg/L |
| S07 / S12 Ruak | figure / date | Nation 40064048; Reuters 1–2 Dec 2026 (NST, bdnews24) | ✅ within the standard in Mar 2026; above at multiple points in Aug 2026. Episode 18's narration needs no change |
| S13–S17 Sai | figure | Chiang Rai Times (0.30); Al Jazeera (25×); Reuters (30×) | ✅ "about 25–30 times"; ⚠️ 0.25 (PCD via Mongabay) and 0.284 not seen |
| S18 Kok peak 0.131 | figure | Nation 40074431 only | ⚠️ single chain; attribute it |
| S08 sediment | figure | Mongabay May 2026; AFP 16 Jun 2026 | ✅ 73–296 mg/kg; >33 dangerous |
| S21 10 species | figure | Nation 40073840; ANN; Nature World News | ✅; the contaminant is not named |
| S24 31 of 549 | figure | Nation 40073734; Chiang Rai Times; Reuters; Khaosod | ✅; exposure route not established |
| S11 AECT paper | citation | DOI search; doi.org refused | ⚠️ not found; don't cite |
| T01 Kok 60–70% rare earths | figure | SBS / Diplomat (2025); Nation 40073812 and Thai Examiner (Nov–Dec 2026) | ❌ outdated: 2026 arsenic estimate is rare earths 39–50%, gold/sulphide 50–61% |
| T02 Sai ~68% gold | figure | Nation 40073812; Thai Examiner; Al Jazeera 18 Nov | ✅ 67–68% gold/sulphide, 32–33% rare earths (model, areas only) |
| A08 China | quote | Anadolu 26 Nov; Global Times 25 Nov; Nature World News | ✅ "always asks Chinese enterprises overseas to abide by local laws and regulations…"; ⚠️ "highly concerned" → "pays close attention" |
| G05 50+ Thai firms | figure | Mongabay Oct 2026; ua.news; ASEAN Now | ✅; the minerals are not rare earths or gold |
| G06 chemicals | date / figure | Nation 40074123; The Star 1 Dec; Pattaya Mail | ✅ controls (not a ban) on 4 chemicals in 15 districts from 30 Nov 2026 |
| G01 98% | figure | Asialink (Unimelb) citing Global Witness; GW press release (41,700 t) | ✅ attributed to Global Witness |
| S23 / U01 groundwater | figure | Nation 40073595; Chiang Rai Times | ✅ 9 of 133, believed natural (groundwater only) |
| L01 / L02 law | quote | UNEP LEAP; Cambridge; trans-lex | ✅ quotes; ❌ Reveal 3 merges 1941 with 1972's "jurisdiction or control" |
| C01 control | wording | Reuters 29 Dec; SHRF | ❌ "does not control" → "does not fully control" |
| Head of state | name / title | Episode 18 line 74; BLUEPRINT §1; Reuters 29 Dec | ✅ use the BLUEPRINT first mention |
| Burmese terms | spelling | en.wikipedia langlinks (Arsenic → စိန်ဖြူ re-confirmed) | ⚠️ Wikipedia titles only; episode 18 used အာဆင်းနစ်, episode 12 used ရှားပါးမြေသတ္တု; the owner decides, then GLOSSARY |
| P02 open pit | location | RFA 28 Dec 2018, file "myanmar-jade-mine-kachin-state-oct4-2015" | ⚠️ very probably a Hpakant jade mine (likely AFP); don't use it |

*Script stage, 31 Dec 2026 (Fact-checking agent). Full table and replacement lines in `FACTCHECK.md`, "Script stage (31 Dec 2026)".
Verdict: **FAIL** until S1–S12 are applied (133 ✅, 16 ⚠️, 1 ❌ of 150 units).*

| Item | Type | Verified against | Result |
|---|---|---|---|
| M07 / M10 mine counts (scene 26) | figure | Nation 40074431; Nature World News; Nation 40074789, 40074817; AP; Reuters 29 Dec | ❌ "Different documents list 17, 32 or 33" is wrong: 17 and 32 are from one study (17 = linked to turbidity). Use 32 confirmed → 50 to be examined (S1) |
| S02 tributaries (scene 38) | figure | Nation 40049935, 40050712; Chiang Rai Times (Jun 2025) | ⚠️ "no contamination" / "within standards" in tributaries, not "none" (S2) |
| S19 Kok 0.008 on 28 Dec (scene 50) | figure / date | three searches; no second source | ⚠️ not found again; replace with the PCD's 2025 rain-dilution finding (Nation 40055086) (S4) |
| "Two gold-mining areas first" (scene 79) | attribution | Nation 40073968, 40073812 | ⚠️ the researchers' recommendation, not officials'; officials later named five priority mines (Nation 40074817) (S5) |
| G05 minerals (scene 85) | scope | Mongabay Oct 2026; ASEAN Now | ⚠️ the list "includes" six minerals and the data may be incomplete; supersedes this sheet's "not rare earths or gold" as a firm claim (S6) |
| T02 ranges (scenes 76–77) | figure | Nation 40073968, 40073812; Thai Examiner | ✅ Sai 67–68 / 32–33; Kok 50–61 / 39–50; Tanapon Phenrat "of TSRI" per The Nation |
| H01 chilli farmer (scene 56) | figure / quote | Reuters 1 Dec (The Star, Internazionale, Financial Express, bdnews24); Khaosod 3 Dec | ✅ US$1,180 well; price 13 baht vs 120; no AFP version found (S12) |
| H06 march (scene 59) | figure / date | Mongabay 8 Jun; Pattaya Mail; Prachatai; BHRRC | ✅ 600+, six days, arrived 5 Jun |
| B2 supply restored (scene 53) | date | Nation 40073283; Chiang Rai Times | ✅ 60% on 5 Nov, ~80% next day, normal on 10 Nov; the Mae Sai plant draws on the Sai |
| S08 sediment date (scene 48) | date | MGR Online; AFP (The Star) | ✅ sampled March, announced April 2026 (S13, recommended) |
| U06 / M11 science (scenes 29, 35–36) | science | NIEHS; Mass. EPHT; USGS 70027522; USGS Lava Cap | ✅ |
| C06 UWSA largest (scene 67) | figure | USIP; Frontier Myanmar; PRIO | ✅ |
| UN-Water 60% (scene 105) | figure | unwater.org/node/66 | ✅ |
| Re-check at lock (31 Dec) | status | Xinhua; Pattaya Mail; Nation 40075130, 40074789; Khaosod 12 and 18 Dec; Al Jazeera 23–24 Dec | ✅ joint sampling not yet started; no mine confirmed stopped; no mine samples published; chemical controls still in force; Min Aung Hlaing president; China has not backed a halt |

---

## Global connection

- **China** buys almost all of Myanmar's rare earths (G01–G03) and supplies most of the leaching chemicals (G06). According to
  activists and analysts, it is also the only power with real influence over the UWSA (H07, C07). Thailand took the issue to Xi
  Jinping and Li Qiang (A09–A10).
- **The energy transition:** heavy rare earths make the magnets in EV motors and wind turbines (G04). A "green" supply chain can carry
  a hidden environmental cost upstream; Meehan and colleagues call the Kachin borderlands a "sacrifice zone".
- **Thailand is a link in the chain:** Thai importers re-export Myanmar's minerals to China (G05); Thai border chemicals could be
  exported until 30 Nov 2026 (G06); and the same applies to tin (ep12, G09).
- **The Mekong and six countries:** the same water reaches Laos (readings in Vientiane, cause not established, S25) and is watched by
  the MRC (S04, T05). See ep18 for context.
- **International law:** Trail Smelter (US–Canada, 1941), Stockholm 1972 and Rio 1992, and the UN Watercourses Convention (L01–L03).
  ASEAN's haze treaty is the regional precedent (A11).
- Similar cross-border mine pollution elsewhere (e.g. Zambia 2025, Liberia) appeared in search results but was not researched; don't
  use it.

## Why it happened (causes, as reported)

1. **Demand:** China's magnet and EV industries need heavy rare earths, and China tightened its rules at home after 2012 (C04).
2. **Supply moved to where rules were weak:** first to Myanmar's borderlands, and then, after the 2021 coup, regulation collapsed
   (C01–C03).
3. **War redirected it:** the KIA's capture of Pangwa (Oct 2024) and China's border closure pushed operators into areas of Shan State
   held by ceasefire groups (C04).
4. **Gold rose too:** gold mines on the upper Sai have been reported since at least 2020, and were blamed for flood mud in 2024 (M03,
   M09).
5. **Nobody upstream answers for it:**
   - the areas are shared between the military and the UWSA;
   - Myanmar is not a member of the MRC;
   - the August 2026 agreement dropped joint investigation of the pollution's sources (A03, A12).

## Visual sources

| Visual | Type | Source and licence | Date and place | On-screen label |
|---|---|---|---|---|
| The Kok at Tha Ton | landscape photo | Wikimedia Commons file "Tha Ton, Kok River, Mae Ai, Thailand.jpg" (W-KOK infobox; licence to check on Commons) | Tha Ton, Mae Ai | credit as on Commons |
| The Ruak–Mekong confluence | landscape photo | Commons file "Golden Triangle Mekong at Doi Pu Khao 06.jpg" (W-RUAK infobox; licence to check) | Ban Sop Ruak | credit as on Commons |
| The Sai at Mae Sai | landscape photo | Commons file "Sai River, Chiang Rai - 2017-07-01.jpg" (W-SAI infobox; licence to check) | Mae Sai, Jul 2017 | credit as on Commons |
| Map of the Kok basin | map | Commons file "Kok river.png" (W-KOK; licence to check), or our own map built from OpenStreetMap / Natural Earth | — | "Map: RBS, data © OpenStreetMap" |
| Locator map for Mong Hsat district | map | Commons file "Monghsat district in Shan state.svg" (W-MH; licence to check) | — | credit as on Commons |
| Satellite before/after of headwater mines | satellite | Sentinel-2 (Copernicus; free with the attribution "contains modified Copernicus Sentinel data [year]"), at coordinates only where a published source gives them. Or credit SHRF/Stimson images, with permission. | Shan State | "Satellite image · source, date" · never mark a site as a polluter |
| Chart of arsenic readings | motion graphic | built from S07, S10 and S13–S19 | 2025–26 | ESTABLISHED, with a source line on each bar |
| "Two rivers, two fingerprints" | motion graphic | T01–T02 | — | ATTRIBUTED |
| Supply-chain map: Shan State → China → magnets | motion graphic | G01, G04, G05 | — | ESTIMATE / ATTRIBUTED tags |
| Scenes without a usable photo (e.g. a scientist sampling, a farmer at the river) | illustration | RBS illustrations (stick figures or motion graphics) instead of stock photos (owner rule) | — | "Illustration" |
| Owner photos | see P01–P07 | as in BRIEF.md | — | "Photo via <site>"; the "Example image" label where the place isn't confirmed; the Kachin photo is never used for the Kok |

## Reveal candidates

1. **Two rivers, two poisons (ATTRIBUTED; research findings).**
   - The story everyone told was "rare earths". Thai researchers' chemical fingerprints say the Kok's arsenic matches mostly
     rare-earth mining (60–70%).
   - But the Sai's arsenic, the river that shut the taps in Mae Sai, matches mostly **gold or sulphide-ore mining (~68%)**.
   - It is strong and surprising, and it rewards the owner's rule of precise attribution. It needs the "areas, not yet individual
     mines" caveat.
2. **Thailand was part of the chain (ESTABLISHED + ATTRIBUTED).**
   - Until 30 November 2026, Thai border districts could export into Myanmar the four chemicals used to leach rare earths.
   - More than 50 Thai-registered companies imported Myanmar's critical minerals, mostly for re-export to China (Mongabay).
   - The poisoned country was also a supplier and a transit route.
3. **The law's blind spot (ESTABLISHED law + OPINION analysis).**
   - Since 1941, international law has said a state must not let activities in its territory, or "under its control", harm a
     neighbour.
   - But the mines sit where Myanmar's government does not fully control its own land. So Thailand ended up handing its evidence to
     China's premier as well as to Myanmar's president.

Recommended: hold **#1** as the main reveal (at about 65–75% of the runtime), use **#2** as the turn in chapter 7, and end on **#3**
as the meaning.

**Strongest hook fact (MEASURED):** in early November 2026 the taps were turned off in 14 villages of Mae Sai, Thailand's northernmost
town, after the waterworks found arsenic at about **30 times** the safe limit. The river it came down, the Sai, is itself the border
with Myanmar.

## Open questions and contested points

1. The exact date and author of the Mongabay year-end review (B1).
2. The Anutin–Min Aung Hlaing meeting: 27 Dec (The Nation, The Star) or "Monday" 28 Dec (Reuters)?
3. The authors and full results of the 2026 AECT paper (S11). Is there a published Naresuan paper behind T01–T02?
4. Which contaminants exceeded the limits in the 10 species (S21)?
5. Whether the Kok pollution control zone has been published in the Royal Gazette (A07), and whether the chemical controls expire on
   31 Jan 2027.
6. Whether joint sampling at the 12 sites has started (Dec 2026–Jan 2027), and any results.
7. Where the upstream gold goes (G08).
8. The current population along the Kok, Sai and Ruak (R06).
9. The Thai science minister's quote (T03), and the mining lecturer's name and outlet (T07).
10. Whether any of the five priority mines actually stopped (M08).
11. Owner photos: the source pages for mine_satellite (Shan Herald article), open_pit_mine (RFA) and confluence_aerial (Thai site).
12. Burmese forms: the owner to confirm ကော့မြစ်, ရောက်မြစ်, စိန်ဖြူ and မြေရှားဒြပ်စင်များ.

## Needs access

- **News and wires:** news.mongabay.com, nationthailand.com, bangkokpost.com, aljazeera.com, npr.org, reuters.com, apnews.com,
  scmp.com, khaosodenglish.com, thaipbsworld.com, rfa.org, english.dvb.no.
- **Myanmar outlets, NGOs and think tanks:** irrawaddy.com, english.shan.org.mm, shanhumanrights.org, globalwitness.org, stimson.org,
  crisisgroup.org.
- **Official and scientific sources:** pcd.go.th (PCD monitoring rounds), dwr.go.th, who.int, iea.org, link.springer.com (the AECT
  paper), legal.un.org (Trail Smelter award), treaties.un.org (UNWC parties).

All quotes from these hosts were returned by search.

## Consistency with episode 18

- Keep ep18's wording for March 2026 ("arsenic above limits in the Kok, Sai and Mekong; the Ruak within limits"). **Add** that PCD
  tests in August 2026 found arsenic above the standard at some points on the Ruak as well (S12). Don't say "the Ruak was never
  affected".
- ep18 says "since 2025". This sheet confirms that the first Thai detection reported was in March–April 2025 (S01–S02). One search
  summary (May 2025) suggested detections in 2024; that was not supported.

---

## Claims most likely to be used: for the Fact-checking agent

| # | Claim | Rows | Check against |
|---|---|---|---|
| 1 | Tap water suspended to 14 Mae Sai villages (more than 20,000 households) after waterworks arsenic reached ~30× the limit (early Nov 2026) | B2, S16 | Reuters/AFP, 18 Nov 2026; Thai government release |
| 2 | Thailand handed a report on 33 suspected sites to Min Aung Hlaing (27 or 28 Dec) and Li Qiang (28 Dec), and proposed suspending operations | B3, A10 | Reuters, 29 Dec; Nation 40075130, 40075174 |
| 3 | The Mongabay "30 Dec" piece is a year-end review; its date | B1 | the Mongabay page |
| 4 | The Kok, Sai and Ruak rise in Shan State and flow into Chiang Mai / Chiang Rai and the Mekong; the Sai is the border at Mae Sai–Tachileik | R01–R03 | the sources behind W-KOK, W-RUAK and W-SAI; maps |
| 5 | First Thai detection in March–April 2025 (a cloudy Kok; arsenic and lead) | S01–S02 | Nation, 5 Apr and 13 May 2025; Bangkok Post, 6 Apr 2025 |
| 6 | MRC, 3 Jun 2025: 4 of 5 sites above 0.01 mg/L | S04 | MRC release |
| 7 | PCD, Mar 2026 (Ruak within limits) and Aug 2026 (Ruak above at some points) | S07, S12 | PCD round 16 and later rounds |
| 8 | Sai 0.25–0.30 mg/L (25–30×); Kok peak 0.131 mg/L (13×) | S13–S18 | PCD, NANOTEC, Nation 40074431 |
| 9 | Mekong sediment 73–296 mg/kg (danger level 33) | S08 | PCD, via Mongabay, May 2026 |
| 10 | 10 species from the Kok above the limits | S21 | Department of Fisheries, 23 Nov 2026 |
| 11 | 31 of 549 urine samples above the reference level | S24 | Ministry of Public Health, 19 Nov 2026 |
| 12 | Kok: 60–70% rare earths; Sai: ~68% gold/sulphide vs ~32% rare earths | T01–T02 | Naresuan / Al Jazeera / Nation 40073812 |
| 13 | Both rare earths and gold upstream; UWSA areas "according to" the sources | M01–M05, M13 | Reuters, Jun 2025; SHRF; Stimson |
| 14 | Myanmar declined the six-month halt, and says its tests are within limits | A06 | Nation 40074099; Khaosod, 30 Nov |
| 15 | China: "highly concerned", will send experts, firms must "abide by local laws" | A08 | PRC foreign ministry transcript, 25 Nov 2026 |
| 16 | Chemical export controls: 4 chemicals, 15 districts | G06 | Royal Gazette / Nation 40074123 |
| 17 | More than 50 Thai companies import Myanmar's critical minerals, mostly for re-export to China | G05 | Mongabay, Oct 2026 |
| 18 | Myanmar supplied ~98% of China's heavy rare-earth oxide imports (2023) | G01 | Global Witness 2024 report |
| 19 | Dysprosium/terbium magnets in EVs and wind turbines; IEA's 83% | G04 | IEA |
| 20 | The August 2026 Terms of Reference; joint source investigation dropped | A02–A03 | Mongabay, 17 Nov 2026; the signed text |
| 21 | Arsenic is natural in some northern Thai groundwater (9 of 133 wells) | S23, U01 | Department of Groundwater Resources |
| 22 | WHO's 10 µg/L is provisional; health effects | U06 | WHO fact sheet |
| 23 | The Trail Smelter quote; Stockholm Principle 21's "jurisdiction or control" | L01–L02 | RIAA vol. III; the UN text |
| 24 | The boom after the coup, and the shift to Shan State in Oct–Dec 2024 | C02, C04 | Mongabay, Sep and Oct 2025; Frontier; Rest of World |
| 25 | Burmese terms (Kok, Ruak, arsenic, rare earth) | key places table | the owner |

## Safety and dignity notes

- No graphic images and no images of sick people. Urine results and children's data appear only as official aggregate figures.
- Residents in the reporting (farmers, restaurant owners, fishers) stay anonymous. In owner photos, recognisable faces get a light
  blur (P05).
- Armed groups: name the UWSA only "according to" the source. Name no individuals, and no companies.
- No stock photos (owner rule). Use labelled RBS illustrations where a scene needs one. Photos whose exact place isn't confirmed
  carry the "Example image" label.
- Avoid "poisoned" as a verdict on any named place. In the script, balance the title's "Poisoned River" with the measured, attributed
  and uncertain labels.
