# Fact-check: THE PRICE OF GREEN (episode 15). First pass, research stage

Fact-checking agent (`rbs-fact-check`) · 26 Dec 2026 · input: `RESEARCH.md` (Research agent, 26 Dec 2026). There is
no script yet.

**Scope of this pass.** This pass checks the 27 claim groups that Research flagged as most likely to be used, split
into 69 checkable sub-claims, plus the 5 discrepancies Research raised and the first-mention explanations. It is not
the production PASS/FAIL. That comes after `SCRIPT-DRAFT.md` exists, and covers every line, the Burmese subtitles,
the hooks, the carousel and the image credits.

**How the claims were checked.** For each claim I looked for a source independent of the one Research used. Only
some hosts were reachable: en.wikipedia.org (`action=raw`), Burma Library and Commons, plus web-search summaries of
official and press pages. home.treasury.gov, eiti.org, globalwitness.org, sciencedirect, theigc.org and
pmc.ncbi.nlm.nih.gov were **not** reachable.

- Where only a search summary of an official page was seen, the row says "(search summary)". I treated that as
  independent confirmation only when two or more unrelated outlets agreed.
- I re-read the Global Witness 2015 report in the local copy (`jade-src/gw/gw2015.txt`). Every GW page number in
  `RESEARCH.md` that I tested is correct.
- Commons rate-limited the image-metadata check (HTTP 429), so the image licences are re-checked at the script stage.

**Verdicts.** ✅ Verified: independent sources agree and the wording is accurate. ⚠️ Uncertain: single source,
disputed or outdated; a safer wording is given. ❌ Wrong: a correction is given.

**Labels.** "Attribute" means the script must name who says it ("according to Global Witness…"). ESTABLISHED and
DISPUTED are the on-screen evidence labels from BLUEPRINT §5.

---

## 1. Claims table (the 27 flagged claim groups)

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix / script-safe wording |
|---|---|---|---|---|---|
| 1a | Part 1: why jade is valuable (F01) | "Jade" is two different minerals, jadeite and nephrite; jadeite is rarer and more valuable | ✅ | GIA Gem Encyclopedia, *Jade* (gia.edu/jade; search summary): two materials, jadeite a pyroxene and nephrite an amphibole; GW2015 p.24 fn iii (read) | "'Jade' is really two different stones: nephrite, and a rarer, harder stone called jadeite." ESTABLISHED |
| 1b | Part 1 (F05) | Gem-quality jadeite comes almost only from northern Myanmar | ✅ (with this wording) | GIA (search summary): Myanmar is "the main source" and remains the primary source of top-grade material; deposits also exist in Guatemala, Japan, Russia and California. GW2015 p.24: "world's dominant supplier of jadeite… highest quality stones" | Say "most of the world's finest jadeite comes from northern Myanmar." Don't say "only". |
| 1c | Part 1 (F06) | Myanmar's share: 70%, 90% or 95% | ⚠️ | The sources measure different things (high-quality jadeite, all "jade", "global supply") | Don't put a percentage on screen. Use 1b's wording. |
| 2 | Part 1 (F04) | "Imperial jade" is jadeite coloured intense emerald green by traces of chromium | ✅ | GIA buyer's guide, green jadeite: "chromium is responsible" for the colour (search summary); University of Texas gem notes: a little Cr gives imperial jade its colour | "The most valuable kind, 'imperial' jade, gets its intense green from tiny traces of chromium." |
| 3a | Part 1 (F10) | Burmese jadeite reached China "around 1800" / "in quantity only after about 1800" | ⚠️ (outdated) | Royal Collection Trust: jadeite was not used in China "until the eighteenth and nineteenth centuries"; a Qianlong-reign (1736–95) jadeite cup is RCIN 11636. Lotus Gemology (R. Hughes): *feicui* was used for Burmese jade by 1719, and jadeite entered the Qing court by 1726–27 (single-author research; search summary). Hansford (1948) is older scholarship. | "Burmese jadeite began to reach China in the 1700s. By the end of that century it had become a fashion at the Qing court." Don't say "around 1800" for first arrival. In the mid-film twist, "only about 250–300 years ago" is safe. |
| 3b | Part 1 (F10) | The Qing court took up jadeite in the 18th century | ✅ | Royal Collection Qianlong-reign jadeite objects; Lotus Gemology; British Museum jadeite arrow vase dated "1700s" (Commons file in RESEARCH) | As 3a. |
| 3c | Part 1 (F11) | Empress Dowager Cixi (1835–1908) loved jadeite | ⚠️ | Only the gem historian Richard Hughes (Hughes 2000; Lotus Gemology article) found. It is widely repeated, but no independent palace-archive source was seen. | "Empress Dowager Cixi, who ruled China in the late 1800s, was famous for her love of jadeite, according to gem historians." Or leave it out. Use the Cixi photo only with the date and source on screen. |
| 3d | Part 1 (F10) | *Fei cui* (翡翠) means "kingfisher" | ✅ | Standard Chinese dictionary meaning of 翡翠 (kingfisher); GIA and Lotus Gemology use *fei cui* for jadeite | "*fei cui*, the Chinese word for kingfisher, after the bird's bright feathers." |
| 4 | Part 1 (F13) | Hutton-Mdivani necklace: HK$214m (US$27.44m with premium), Sotheby's Hong Kong, April 2014; bought by the Cartier Collection | ✅ | Guinness World Records ("most expensive jade jewellery sold at auction"); National Jeweler; China Daily, 9 Apr 2014; Elite Traveler; JCK; Tatler Asia (search summaries). Sotheby's lot page HK0518 lot 1847 exists in search. | Say "April 2014". The sources give both 6 and 7 April, so give no day. "…sold in Hong Kong for 27.4 million US dollars, a world record for jadeite." |
| 5 | Part 1 (F14) | At the 2014 state Gems Emporium, jade sold for up to US$2.89 million per kg; the best stones "can approach those of diamonds, carat for carat" | ⚠️ (single source) | Only GW2015 (pp.26 and 98, read). No press report of a per-kg record was found. Irrawaddy and Nation reports of 2014 lots give lot values, not prices per kg. | Attribute: "Global Witness found that at the government's 2014 gem sale, some jade sold for as much as 2.9 million dollars a kilo." Don't call it a "record". |
| 6a | Part 3: Hpakant (F20) | Hpakant is in Kachin State | ✅ | W-HPAKANT; MIMU place codes (cited there); every press report | — |
| 6b | Part 3 (F19, F20) | Hpakant is on the Uyu River | ⚠️ | W-HPAKANT calls it the "Uyu River" in one line and the "Uru River" in another. Hughes (via W-JTM) gives "Uyu (Uru)". The name is not settled, and Uyu is also the name of the larger river downstream. | Leave the river name out of the narration. On the map, label "Uru (Uyu) River" only if the line is drawn from a source. |
| 6c | Part 3 and first mention (F20) | Hpakant is "about 350 km north of Mandalay" | ❌ | Straight-line distance from Wikipedia coordinates (Hpakant 25°36′46″N 96°18′41″E; Mandalay 21°58′59″N 96°05′04″E): **≈404 km**. The 350 km figure in W-HPAKANT has no source. By road it is much further, through Myitkyina. | "about 400 kilometres north of Mandalay, as the crow flies", or better, "in the far north of Myanmar, about 110 km west of Myitkyina, the capital of Kachin State" (computed ≈112 km). |
| 6d | First-mention table ("Hpakant") | Hpakant is "near the border with China" | ⚠️ (misleading) | Hpakant is roughly 150–200 km from the Chinese border, west of Myitkyina (computed). It is Kachin State that borders China. | "Hpakant, a mining town in Kachin State, the northernmost part of Myanmar, which borders China." |
| 7 | Part 2 (F22) | The trader-and-mule discovery story is a legend recorded in 1888 | ✅ (as a legend) | Hughes 1999 (Burma Library abstract) and ruby-sapphire.com: the story was recorded by W. Warry (Chinese Consular Service) in 1888 and reproduced in the 1912 *Burma Gazetteer* (Hertz). Samuels disputes it. | "A legend, written down by a British official in 1888, says…" Label it LEGEND / Illustration. Never present the 13th-century date as fact. |
| 8a | Part 2 (F24) | Mogaung was the centre of jade trade and taxation | ✅ | Hansard, HC Deb 23 Aug 1887 vol 319 cc1520-1: the jade quarries "in the Mogaung District" were leased for Rs 60,000 at the British occupation, and the trade was largely controlled by Chinese merchants. Dagon University paper (Kyaw Swe Nyunt): Chinese traders needed royal permission to go to the jade lands of Hpakant and Mogaung. Chang 2004 (via W-JTM). | "For centuries the jade passed through Mogaung, a trading town where Burmese rulers taxed it, before mule caravans carried it into China's Yunnan province." |
| 8b | Part 2 (F27) | Regular routes from the jade tract into Yunnan existed by 1798 | ⚠️ | Only one chain (Hughes via W-JTM). No independent confirmation. | Don't give the year. Say "by the late 1700s". |
| 8c | Part 2 (F28) | From 1861 Cantonese merchants opened a sea route via Mandalay | ⚠️ | Only one chain (Hughes and Zhang 2006 via W-JTM). | "In the 1800s, the best stones also began to travel by sea to southern China." Use "1861" only with "according to gem historians". |
| 9a | Part 2 (F25–26, C2) | The 1765–69 Qing–Burma war is not shown to have been about jade; border trade was banned afterwards | ✅ | Dai Yingcong 2004, *Modern Asian Studies* (abstract, search summary): after the war the Qing kept troops on the border and banned cross-border trade for two decades. W-SBW gives the causes as Shan border chiefs, including Mogaung's, and Qing frontier policy; it does not mention jade. EBSCO Research Starters. | "Some jade dealers claim China went to war for Burmese jade. Historians find no evidence of that: the war was about control of the border states, and afterwards China banned trade for about twenty years." Label the dealer claim DISPUTED / unsupported. **Never use the Qianlong "scalded soldiers" quotation.** |
| 9b | Part 2 (F25) | Treaty of Kaungton, 13 December 1769 | ⚠️ | W-SBW: 13 Dec (Kyaw Thet 1962) or 22 Dec (Myint-U 2006) | "December 1769". |
| 10a | Part 2 (F31) | After the Third Anglo-Burmese War (1885), the British took over the mines | ✅ | Hansard 23 Aug 1887 (above): the quarries were leased under British administration by 1887 | "After Britain conquered upper Burma in 1885, its officials took over the jade quarries and leased them out." |
| 10b | Part 2 (F31) | About two years of conflict with Kachin chiefs (*duwa*) | ⚠️ | Single dealer source (Samuels via W-JTM) | Leave it out, or say "after resistance from local Kachin chiefs". |
| 10c | Part 2 (F34) | After the 1962 coup, gem mining was nationalised | ✅ | W-MGE; Griffith Asia Insights, "Trade in the shadows" (state monopoly of gems and other key exports after 1962); W-JTM (Chang 2004) | "After the army seized power in 1962, it nationalised gem mining. Much of the trade went underground." |
| 10d | Part 2 (F35) | The first official Gems Emporium (state auction) was held in 1964 | ⚠️ (small conflict) | Myanmar state media (mdn.gov.mm) and Oxford Business Group 2014 both say 1964. But the US Bureau of Mines *Minerals Yearbook* calls the March 1969 sale the "fifth annual Gem, Jade, and Pearl Emporium", which suggests 1964 or 1965 depending on whether a year was skipped. | "The government has sold jade at its own auctions since the mid-1960s." "Since 1964" is acceptable if it is attributed to the Myanmar government. |
| 10e | Part 2 (F34) | In March 1969 the state declared all gem resources state property | ⚠️ | Single chain (Chang 2004 / Zhang 2006 / *Mining Journal* 1970 via W-JTM). The 1969 *Minerals Yearbook* entry does not mention a decree. | Leave out the month and year, or attribute: "by the late 1960s private jade trading was illegal, according to historian Wen-Chin Chang". |
| 11a | Part 6 (F38) | The KIA was founded on 5 February 1961 | ✅ | Kachinland News / Burmalink (6 Feb 2017, 2018); Free Burma Rangers, "60th anniversary of Kachin Revolution Day" (5 Feb 2021); BNI; UCDP. The KIO is dated 25 Oct 1960. | "the Kachin Independence Army, formed in 1961". The day is fine for on-screen text. |
| 11b | Part 6 (F39, F101) | Jade is the KIO/KIA's main source of income | ✅ | GW2015 p.14 (read); The Irrawaddy, 5 Apr 2022 (Burma Library repost; Research's source, but separate from GW); Crisis Group jade explainer (search summary); BBC 2010 via W-KIO | Attribute or keep general: "Jade has long been the Kachin army's main source of money." |
| 11c | Part 6 (F39) | KIO–military ceasefire of 24 February 1994 | ✅ | UCDP conflict 231 ("on 24 February 1994 the parties signed a ceasefire agreement in Myitkyina"); Irrawaddy chronology | "In 1994 the Kachin army signed a ceasefire with the military government." |
| 11d | Part 6 (F39) | The army took "full control" of the mines in the early 1990s, a "pivotal factor" in the ceasefire | ⚠️ | GW2015 p.87: "almost certainly a pivotal factor" (GW's judgement). W-KIA: the military "seized most of the jade mines" in a 1994 offensive before the ceasefire. Crisis Group: the ceasefire turned Hpakant mining from artisanal to industrial. | Attribute the motive: "The military had pushed into the jade mines. Global Witness believes losing them was a key reason the Kachin army signed." Fact part: "After the ceasefire, the government handed mining concessions to companies, many linked to the military." (F40; GW p.87 and Crisis Group) |
| 12a | Part 3 (F46–48, F109) | Industrial machine mining turned hills into craters and waste heaps; waste dumped above permitted heights; pits fill with water | ✅ | NPR, 29 Sep 2020 ("How a beloved gemstone became a symbol of environmental tragedy"); Lin et al. 2021 (abstract: "aggressive mining cycles", tailings); Irrawaddy, "Communities demand regulation as jade mining destroys landscape"; GW2015 pp.7, 9 | "Giant machines dig the hills away. The waste is piled into unstable mountains of rubble and mud." ESTABLISHED |
| 12b | Part 3 (F45) | "Now jade mountains disappear in just a few days." (jade businessman) | ✅ (quote verified in source) | GW2015 p.6 (read). Anonymous speaker. | Quote word for word: "a jade businessman told Global Witness in 2015". |
| 12c | Part 3 (F46) | Machines "each weighing around 200 tonnes" | ⚠️ | GW2015 p.56 only. It refers to one company's 40 machines (US$2m each), not all machines. | If used: "one company alone bought 40 giant machines, Global Witness reported". Don't generalise. |
| 13a | Part 3 (F49) | Hpakant waste-heap landslide on 21 November 2015 | ✅ | AP (via CBS, PBS); Al Jazeera, 23 Nov 2015; AGU Landslide Blog (D. Petley, 27 Nov 2015); W-2015. **Discrepancy resolved:** the event was on Saturday 21 Nov (pre-dawn local time); the first reports are dated 22 Nov. | "On 21 November 2015…" |
| 13b | Part 3 (F49) | At least 116 dead | ⚠️ | Reuters / W-2015: "at least 116 bodies"; AP: 113; Petley: 114 when recovery stopped; about 100 more were reported missing. The final toll is not settled. | "more than 100 people were killed, and many more were missing." |
| 14a | Part 3 (F51–52) | 2 July 2020, Wai Khar: a waste heap collapsed into a lake; at least 170 dead | ✅ | Lin et al. 2021 abstract ("at least 172"; NIE / Earth Observatory of Singapore repository pages); Academia Sinica summary ("at least 170"); AFP (174 bodies by 4 July); AP and Al Jazeera, 2 Jul ("more than 160") | "at least 170 people" ESTABLISHED. "Possibly up to 200" only as DISPUTED and attributed. |
| 14b | Part 3 (F53) | Most victims were independent jade pickers, many of them migrants | ✅ | Reuters ("freelance 'jade pickers' who scour tailings"); RFA, 17 Jul 2020; AFP via Asia Times | "Most of the dead were independent jade pickers, many of them migrants from other parts of Myanmar." |
| 14c | Part 3 (F54) | A satellite study found no extreme rain: conditions were normal or drier, and the slope was already failing | ✅ | Lin et al. 2021 abstract via two separate repository summaries (WUR, NIE/EOS): "the failure occurred under normal to drier conditions… sliding planes were already in a critical state", deformation speeding up since early 2020, seepage from compacting tailings. *Nature* news, Silver, 29 Jun 2021: "Deadly Myanmar mine disaster caused by poor planning, say data sleuths" (title). | "A satellite study later found the rain that year had been normal or lighter than usual. The pit walls were too steep, and the slope had been moving for months." **Note:** there *was* heavy rain in the days before, and authorities had warned against mining the day before (BBC and Red Cross via W-2020). So don't say "it wasn't the rain" or "no rain". Say "not extreme rain". |
| 14d | Part 3 (F54) | Rainfall 393 mm vs an "annual average" of 475 mm | ⚠️ | Only W-2020's paraphrase. An *annual* average of 475 mm is implausible for Kachin State, which gets well over 2,000 mm a year, so it is almost certainly a comparison for the same part of the year. The full paper was not reachable. | **Don't use these numbers** until the paper's figure is checked. Use 14c's wording. |
| 15a | Part 3 (F55) | Compensation of K3,500,000 (≈US$2,500), only if a body was recovered | ⚠️ | BBC, 4 Aug 2020 (via W-2020) only. Other reports mention compensation without an amount. | Attribute: "According to the BBC, families were paid only if a body was found." Leave out the amount, or show it with "BBC, 2020". |
| 15b | Part 3 (F57) | The minister suggested the dead were "greedy" | ✅ | BBC (via W-2020); The Irrawaddy quotes U Ohn Win, Minister of Natural Resources and Environmental Conservation, who led the inquiry: "These people died because of their greed"; second outlet (search summary). Toronto Star / AP, 4 Jul 2020: Aung San Suu Kyi blamed joblessness. | "The minister leading the government inquiry said the victims had died 'because of their greed', a remark that angered miners." Translated quote, so say it is reported. Then: "Aung San Suu Kyi blamed unemployment." |
| 16a | Part 5 (F79–80) | About 400,000 hand-pickers, mostly internal migrants | ✅ (as an attributed estimate) | IGC 2019 executive summary and project page: Ministry of Natural Resources estimate, "more than 400,000"; RFA citing Global Witness: "nearly 400,000". Lower estimates: TIME 2017, AFP and Pulitzer Center say about 300,000; Irrawaddy 2015 says over 200,000. | "Government estimates put the number of hand-pickers as high as 400,000; journalists' estimates are closer to 300,000." Or "hundreds of thousands". Not a count. |
| 16b | Part 5 (F81) | They are called *yemase*, "the unwashed" | ✅ | AFP (Jakarta Post, 6 Jul 2020: "Myanmar's 'unwashed' jade miners"); Pulitzer Center reports (the name comes from the grey, unwashed stones); Columban magazine | English gloss only. **No sourced Burmese spelling. Don't write one** (ENGINE Burmese rules). |
| 17a | Part 5 (F82) | Heroin and methamphetamine use is widespread among jade miners | ✅ (as a pattern) | GW2015 p.9; BBC 2019; NBC News, "Myanmar's jade scavengers use heroin to relieve pain"; VOA, "Drug addiction rises in Myanmar's Kachin State"; Al Jazeera 101 East 2014; Pulitzer Center 2020 | "Heroin and methamphetamine use is widespread in the mining camps, many reports say." No imagery of drug use (BLUEPRINT §6). |
| 17b | Part 5 | Any prevalence figure ("75%", "4 in 5", "75–90%") | ⚠️ → do not use | These are miners' guesses quoted by journalists, not surveys. The PMC clinic study (F83) covers one centre, and its authors and year are unconfirmed. | Don't use any percentage. |
| 18a | Part 4 (F61) | Chinese customs: 2014 imports from Myanmar in the jade-dominated gemstone category worth US$12.3bn | ✅ (attributed) | GW2015 pp.24, 101–103 (read). Independently: Myanmar Business Update, cited in an NRGI document ("China imported USD 12.3bn of Jade and Gems in 2014"); DVB | "China's own customs records show about 12 billion dollars of jade and other gems imported from Myanmar in 2014." |
| 18b | Part 4 (F62) | The imports weighed 5.4m kg, under a third of Myanmar's declared 2014 production of 16.7m kg | ⚠️ (single source) | GW2015 p.102 only. The arithmetic checks: 5.402 ÷ 16.684 = 32.4%. GW itself warns that the Chinese import records "cannot be relied upon as a comprehensive data source". | Attribute: "Global Witness compared the two sets of official figures. China recorded jade imports weighing less than a third of what Myanmar said it had mined that year." **Don't say "the rest vanished" or "was smuggled" as fact.** Some may have been stockpiled (GIA on the Ash Center report: "large stockpiles"). |
| 18c | Part 4 (F62) | 50–80% of jade is smuggled straight into China | ⚠️ | GW2015 p.24, citing "industry sources". GW 2021 says "up to 90%". No independent measure exists. | "Industry insiders told Global Witness that most jade, perhaps 50 to 80 percent, is smuggled straight across the border." DISPUTED |
| 19a | Part 6 (F63, C1) | Official figures: US$0.75–1.4bn | ❌ (as framed) | This mixes years and scopes. US$1.4bn is the emporium figure in the **first** MEITI report (FY2013/14), not 2014 (NRGI document). The first MEITI report put official 2014 gem sales at about **US$3.4bn**, and GW's table of official emporium data (p.101) gives **US$3.58bn** for 2014. The July 2014 emporium alone was reported at over US$3bn (Nation, Irrawaddy). US$750m is for 2016–17 (via W-2020) and was not confirmed. | Drop the "official US$0.75–1.4bn" range. Use: "Official sales at the government's 2014 auctions came to about 3.5 billion dollars." Then: "Independent estimates of the full value go much higher." |
| 19b | Part 6 (F96) | The Harvard Ash Center estimated about US$8bn for 2011 | ✅ | Reuters Special Report, Oct 2013, "Myanmar's old guard clings to $8 billion jade empire" (Gulf News, SCMP, Irrawaddy reposts); GIA news ("$7.9 billion in 2011") | "Harvard researchers estimated about 8 billion dollars in 2011." |
| 19c | Part 6 (F96) | Ash Center: "possibly rising to US$15bn by 2015" | ⚠️ | Not found in any source | Drop. |
| 19d | Part 6 (F90, C1) | Global Witness estimated 2014 official production at "as much as" US$31bn | ✅ (as attribution only) | GW2015 p.6 (read); Reuters, Irrawaddy, Al Jazeera, The Diplomat, 23 Oct 2015. Ash co-author David Dapice: $31bn is "possible though not certain" and the method "sound" (Fox/AP). Some press describe it as a figure "most analysts agree is excessive" (search summary; analysts not named). | Always: "an estimate by the campaign group Global Witness" + DISPUTED tag. Show the range: about 3.5bn official sales, about 8bn (Harvard, 2011), up to 31bn (Global Witness, 2014). |
| 19e | Part 6 (F90) | US$31bn = 48% of official GDP | ✅ | GW2015 p.6. Check: IMF, PR 14/462: GDP US$65.3bn for FY2014/15, and 31 ÷ 65.3 = 47.5%. | "a sum equal to almost half of Myanmar's official economic output". **Never say "jade is half of Myanmar's economy"** (C1c). |
| 20a | Part 6 (F92) | The state got under US$374m from jade in 2014: "under 2%" | ⚠️ (NGO estimate) | GW2015 p.27 (read). The order of magnitude is supported by the MEITI FY2014/15 report: government revenue from jade **and gems** about MMK 387bn ≈ US$389m (NRGI summary; MEITI notes it may be overstated). The "2%" depends entirely on GW's US$31bn. | "Myanmar's own transparency reports show the government collected only a few hundred million dollars from jade and gems. Against Global Witness's estimate, that is under two percent." Attributed and DISPUTED. |
| 20b | Part 6 (F94) | One kilogram of the top-priced 2014 jade could fund 147 Kachin clinics for a year | ⚠️ (NGO calculation) | GW2015 p.27 only; clinic cost from Physicians for Human Rights. It uses the single highest-priced kilogram, not a typical one. | Attribute: "By Global Witness's calculation…" Say "the most expensive kilo". |
| 21a | Part 6 (F99) | The military conglomerate MEHL was the biggest jade and gem permit holder | ⚠️ (single investigation) | GW, *Jade and Conflict*, June 2021 (press release; The Diplomat, Mongabay and RFA all report GW). Independent context: UN Independent International Fact-Finding Mission on Myanmar, *The economic interests of the Myanmar military* (A/HRC/42/CRP.3, 5 Aug 2019): MEHL, MEC and 26 subsidiaries held "numerous licenses for jade and ruby mining in Kachin and Shan States". | "A UN fact-finding mission found that the military's own companies held many jade-mining licences. Global Witness found that one of them, MEHL, held more than anyone else." |
| 21b | Part 6 (F100) | The army and armed groups both profit from jade even while fighting | ✅ (attributed) | GW 2021 (Mongabay repost); International Crisis Group jade explainer ("the two sides fight but also cooperate on jade profits", search summary); Irrawaddy, 5 Apr 2022, miner: "Even the military-linked companies have to pay tax to the armed group." | "Investigators from Global Witness and the International Crisis Group report that the warring sides also share jade profits." Keep the proportion (C7): the military-linked system held most licensed mining for decades. |
| 22a | Part 4 (F71) | US JADE Act, signed 29 July 2008, banned Burmese jadeite and rubies, including through third countries | ✅ | Pub. L. 110-286; Federal Register 82 FR 50071 (30 Oct 2017, CBP final rule) and 82 FR (16 Jun 2017) describe the JADE Act prohibition (search summaries) | — |
| 22b | Part 4 (F72) | The ban was lifted on 7 October 2016 | ✅ | EO 13742, 7 Oct 2016 (OFAC fact sheet; presidency.ucsb.edu; law-firm alerts): it revoked EO 13651, which held the import ban, and waived JADE Act §5(b). CBP removed the rule on 30 Oct 2017. | "In October 2016 the US lifted its ban on Burmese jade." Technically the Act was waived, not repealed. Don't say "repealed". |
| 22c | Part 4 (F73–75) | MGE sanctioned by the US (8 Apr 2021), UK (17 May 2021) and EU (21 Jun 2021) | ✅ | US: Treasury jy0115 (search result), UPI and VOA, 8 Apr 2021. UK: OFSI Financial Sanctions Notice, 17 May 2021 (Bermuda Monetary Authority copy) + FCDO release (Burma Library). EU: Council press release, 21 Jun 2021; Baker McKenzie; White & Case. | ESTABLISHED. |
| 22d | Part 4 (F76) | Western sanctions have little effect on jade because China did not join | ✅ (as analysis) | Egreteau 2011 (East-West Center); Hughes; Justice For Myanmar 2021 | Label it as analysis: "Analysts point out…" |
| 23 | Part 6 (F102) | 31 Mar 2022: MGE announced an end to jade mining in Lone Khin, Hpakant, Maw Lu and Maw Han; the KIA said the aim was to cut its revenue | ⚠️ (single outlet for the details) | Only The Irrawaddy, 5 Apr 2022. Related independent reports: Frontier Myanmar / BHRRC (Oct 2022) say the military council gave a verbal order in Dec 2021 to suspend all jade and gem mining, which was largely ignored. RFA, Jun 2023: no new Hpakant permits since the coup. | "In 2022 the military government announced a halt to jade mining around Hpakant, citing safety and the environment. The Kachin army said the real aim was to cut off its income (The Irrawaddy)." Attribute both sides. |
| 24a | Part 6 (F103) | In 2024 the KIA and its allies captured positions and mines around Hpakant | ✅ | The Irrawaddy (several reports 2024–26); Development Media Group; Crisis Group | — |
| 24b | Part 6 (F103) | Current status (W-KIA: the KIA "retaken control of most of the jade mines") | ⚠️ (time-sensitive) | The latest reports (Irrawaddy, DMG; dates uncertain) describe a 2026 military counter-offensive (it retook the Lone Khin village tract) and the mines **divided between the KIO and the military**, with contested zones. A Feb 2026 report describes a blockade halting mining. | "Today control of the mines is split and fought over" + a date stamp ("as of December 2026"). **Re-check in the week of script lock.** Don't use W-KIA's "most of the mines". |
| 25a | Part 4 (F67) | "Jade sales from Ruili via Taobao Live reached 1.6 billion yuan in 2018" | ❌ (scope wrong) | Xinhua, 17 Jan 2020: the 1.6bn yuan was **one market's** (Jiegao Jade Market's) Taobao Live sales, quoted by a market manager. Yicai: the Jiegao live base was set up in 2018, with monthly sales peaking near CNY 500m. | "One jade market in the Chinese border town of Ruili sold 1.6 billion yuan of jade through livestreams in 2018." Or simply "livestream sellers now sell billions of yuan of jade a year". |
| 25b | Part 4 (F67) | Ruili livestream jade sales estimated above 10bn yuan in 2019 | ⚠️ | Xinhua (Ruili municipal cultural industry office estimate) only | Attribute: "Ruili's officials estimated…" |
| 25c | Part 4 (F66) | "Some 90% of the jade sold in China comes from Myanmar" | ⚠️ | China Daily 2019 (Ruili livestream story) and China Daily 2016 ("90 percent of the raw jade traded in China"). Same outlet; no data behind it. | Attribute: "Chinese state media say about nine-tenths of the jade sold in China comes from Myanmar." |
| 26a | Part 6 (F108) | EITI suspended Myanmar after the 2021 coup and delisted it on 29 February 2024 | ✅ | EITI Board decision page "Myanmar is delisted as an EITI country" and EITI news item, 29 Feb 2024 (search result); EITI suspension Feb 2021 (eiti.org/board-decision/2021-05); Global Witness response, 2021 | "In 2024 the international transparency scheme for mining, the EITI, removed Myanmar from its list." |
| 26b | Part 6 (F108) | An independent review found nearly half of jade and gem companies' data missing or irreconcilable | ⚠️ | Not found. Irrawaddy, "Big holes still exist in financial reports of extractive companies", supports the gist (search title only). | "Myanmar's own transparency reports had big gaps in the jade data." No fraction. |
| 27 | Part 5 or 6 (F85) | Kachin saying: "the tree is in our garden, but we are not allowed to eat the fruit" | ⚠️ (attribution) | GW2015 p.14: "As some put it" (among the Kachin). p.74: credited to a "Jade businessman" (fn 348). No other source found. It is not documented as a traditional proverb. | Quote word for word and attribute: "As one jade businessman told Global Witness: 'The tree is in our garden, but we are not allowed to eat the fruit.'" Don't call it "an old Kachin saying". |

**Count (69 sub-claims): ✅ 36 · ⚠️ 30 · ❌ 3.**

---

## 2. The five discrepancies Research raised

| # | Item | Finding | Verdict | Use |
|---|---|---|---|---|
| D1 | 2020 disaster infobox longitude 98°18′41″E | Wrong. W-2020's own `lon_deg = 96.290260` and W-HPAKANT give 96°18′41″E. 98.3°E at that latitude is in China's Yunnan. | ✅ (Research was right) | Map pin at about 25.61°N, 96.31°E. |
| D2 | King Mindon's reign | 18 Feb 1853 – 1 Oct 1878 (W-Mindon Min infobox; standard chronology). W-JTM's "1857–78" confuses the reign with the founding of Mandalay (13 Feb 1857, W-Mandalay). | ✅ | "King Mindon (reigned 1853–1878)". F29 (Chinese lapidaries in Mandalay) is still single-source: attribute it or leave it out. |
| D3 | 2015 landslide: 21 or 22 Nov | 21 Nov 2015. The 22 Nov dates are report dates. | ✅ | See 13a/13b. |
| D4 | MGE founding: 1964 vs 1976/1989 | Not really a conflict. **1964** (or the mid-1960s) is the first state Gems Emporium (10d). **1976** is the Burma Gems Corporation, renamed **Myanma Gems Enterprise in 1989** (W-MGE citing Hilson 2003; repeated by other summaries). W-JTM's "MGE managed auctions from 1964" is loose wording. | ⚠️ (dates single-chain) | Don't date MGE in narration. "Myanma Gems Enterprise, the state company that controls and sells Myanmar's gems." |
| D5 | Gemstone Law: Dec 2018 vs Law 4/2019 | Both are right, for different stages. Oxford Business Group: passed by Parliament in December 2018. Open Development Mekong record: enacted and signed 31 Jan 2019, Law No. 4/2019. A Myanmar Times piece of 8 Feb 2019 reports passage in Feb 2019, possibly a later stage or reporting lag. | ✅ | "a new Gemstone Law in early 2019". No exact day in narration. |

---

## 3. First-mention explanations (BLUEPRINT §1) checked

| Term | Research's wording | Verdict | Fix |
|---|---|---|---|
| Hpakant | "…about 350 kilometres north of Mandalay, near the border with China" | ❌ / ⚠️ | "Hpakant, a mining town in Kachin State, the northernmost part of Myanmar, which borders China" (6c, 6d) |
| Gems Emporium | "the government's official gem auction, held since 1964" | ⚠️ | "…held since the 1960s" |
| Jadeite | "…found in gem quality almost only in northern Myanmar" | ⚠️ | "…whose finest gem quality comes mostly from northern Myanmar" |
| Imperial jade, *fei cui*, KIO/KIA ("since 1961"), Kachin ("most of them Christian"), MGE, MEHL ("owned by the military", confirmed by UN FFM 2019), EITI, Global Witness ("British", London-based), tailings | as written | ✅ | — |
| Military government now | SAC (Feb 2021 – 31 Jul 2025); SSPC from 31 Jul 2025 | ⚠️ **outdated** | Use the body's name at the time described. For 2021–22 events (sanctions, 2022 mining ban), say "the military government (then called the State Administration Council)". **Since April 2026** a new government has been in office after the 2025–26 elections. The pro-military USDP holds about 81% of seats. Former coup leader Min Aung Hlaing was elected president by parliament on 3 Apr and sworn in on 10 Apr 2026 (Al Jazeera, AP via The Star, Anadolu). The NUG calls the polls "fake elections". Say: "a military-backed government, led since April 2026 by the former coup leader as president". The SSPC's current status was not confirmed. **BLUEPRINT §1 table should be updated by the owner.** |
| NUG | BLUEPRINT wording | ✅ | — |

---

## 4. Reveal candidates: what survived

1. **"Under 2%" survives, conditionally (⚠️ hedge).** Only as an attributed NGO estimate with a DISPUTED tag. Strengthen it with the MEITI revenue figure (a few hundred million dollars from jade and gems, FY2014/15), which is official and independent of GW. Show the honest range of estimates: about 3.5bn official sales, about 8bn Harvard (2011), up to 31bn Global Witness. Drop the "official 0.75–1.4bn" framing (19a ❌). The 147-clinics line is a vivid but attributed calculation (20b).
2. **"The paper trail that doesn't add up" survives, reworded (⚠️ hedge).** The customs value (18a) is ✅. The weight comparison is GW's analysis of two official datasets (18b). Say "China recorded imports weighing less than a third of what Myanmar said it mined", attributed. **Cut "The rest vanished from the books"**: GW itself warns the Chinese data are incomplete, and some stones may have been stockpiled.
3. **"Not extreme rain" is the strongest fully verified reveal (✅).** It rests on a peer-reviewed study plus *Nature* news. Wording: "A satellite study later found the rain that year had been normal or lighter than usual. The slope was already failing because the walls were too steep." **Cut the slogan "It wasn't the rain"** and the 393/475 mm numbers (14d). Acknowledge the heavy rain in the days before, which the study itself frames as not unusual for the season.
4. **Alternate twist (✅ with corrected date).** For thousands of years China's jade was nephrite. The green jadeite now seen as "Chinese" came from Burma only in the 1700s (3a, 3b). It fits the mid-film turn, and it delivers the title's "unexpected connection".

---

## 5. Must hedge (if used) / must not use

**Hedge (attribute, or label DISPUTED, in narration and on screen):**
- US$31bn, the "under 2%" share and the 147 clinics (Global Witness estimates).
- The 5.4m vs 16.7m kg comparison, and the 50–80% smuggling share.
- MEHL as the biggest permit holder; the warring sides sharing profits.
- US$2.89m per kg.
- 400,000 hand-pickers (a government estimate; others say about 300,000).
- The 2022 mining ban and the KIA's response.
- Who controls Hpakant now (date-stamp it).
- Ruili's 10bn yuan; "90% of China's jade" (Chinese state media).
- Cixi's love of jadeite.
- The 1798 and 1861 route dates.
- 1969 as the year gems became state property.
- The compensation rule (BBC).
- "The tree is in our garden" (a jade businessman, via GW).
- Any named person or company in GW's allegations (F97–F100): owner and legal review first (BACKLOG and BLUEPRINT §10).

**Do not use:**
- "About 350 km north of Mandalay"; "near the border with China" for Hpakant.
- "Official figures US$0.75–1.4bn" as a 2014 range.
- "Ruili sold 1.6bn yuan via Taobao Live" as a city figure.
- Ash Center "US$15bn by 2015".
- The 393 mm vs 475 mm "annual average"; "It wasn't the rain".
- "Jadeite reached China around 1800" as first arrival.
- Any drug-use percentage.
- "Jade is half of Myanmar's GDP / economy" (C1c).
- The Qianlong "scalded soldiers" quotation; "China went to war for jade" as fact.
- "MGE generates about half of government revenue" (C11).
- "The rest vanished from the books" / "was smuggled" as fact.
- "An old Kachin proverb".
- A Burmese spelling for *yemase* or "jade" without a source.
- "At least 116" for 2015 (use "more than 100").
- "The JADE Act was repealed".

---

## 6. Images, accessibility, fairness (research-stage notes)

- **Images.** RESEARCH's visual table gives a licence, author and date for every Commons file. My Commons API spot-check was refused (HTTP 429, Retry-After 29 s), so licence and date checks move to the script-stage pass.
  - Already flagged: GW, Crisis Group and KDNG photos are copyrighted (not to be used). Redraw the "Jadeite world locations" map from sources.
  - The Sentinel-2 image needs "Contains modified Copernicus Sentinel data 2020".
  - The Cixi photo is c. 1903–05 (Xunling, Freer|Sackler, public domain). Caption: "c. 1903–05", not "1903".
  - All planned reconstructions (caravan, Qing workshop, mule legend) must carry "AI reconstruction" or "Illustration", and the legend must be labelled as a legend.
  - No reconstruction of disasters, victims, the 2022 airstrike or drug use. RESEARCH already says this, and I agree.
- **Accessibility.** The context ladder is well supported. The global question (why is a green stone worth more than diamonds? who benefits?) needs no Myanmar terms. The ESTABLISHED / DISPUTED split is clear for the money figures.
- **Fairness.**
  - C1, C4–C8 present competing views where they really exist.
  - Avoid false equivalence (C7). Documented facts (UN FFM, customs data, the peer-reviewed slope study) should not be balanced against unsupported statements, such as the minister's "greed" remark or "victims trespassed", as if they were equal.
  - Keep survivors, widows and the Maw Sizar mother anonymous.
  - Distinguish Chinese consumers, traders, companies and the Chinese state (C6).

---

## 7. Overall verdict for the research stage

**Ready for scripting, with conditions.** Of 69 checked sub-claims, 36 are ✅, 30 ⚠️ and 3 ❌. None of the ❌ items is central: they are a distance, an "official range" and the scope of a Ruili figure, and each has a correction above. The core arc is sound once the ⚠️ wordings above are used:
- nephrite to jadeite;
- Qing demand;
- Hpakant's industrial transformation;
- the deadly waste-heap collapses;
- the estimate gap;
- sanctions that miss China;
- a war economy on both sides.

Conditions:
1. Use only the script-safe wordings in §1 and §5 for every ⚠️ item. Every Global Witness number is spoken as "according to Global Witness" and tagged DISPUTED or ESTIMATE on screen.
2. Fix the three ❌ items and the first-mention table (§3) before drafting.
3. Update the governing-body first mention (April 2026 government) in the script, and ask the owner to update the BLUEPRINT §1 table.
4. Re-check Hpakant's control status (24b) in the week of script lock.
5. The owner approves any naming of individuals or companies from GW's allegations.
6. The final fact-check runs again on `SCRIPT-DRAFT.md` (narration, Shorts, hooks, carousel, Burmese lines, captions, descriptions) and on the image credits. The production **PASS/FAIL** is given there.

---

## 8. Open questions for the owner

1. **Network access.** Please allow `eiti.org`/`api.eiti.org`, `home.treasury.gov`, `globalwitness.org`, `theigc.org`, `sciencedirect.com` (or the UNESP / NIE repository for Lin et al. 2021) and `bbc.com`. That would turn several ⚠️ items into ✅: the rainfall numbers, compensation, MEHL permits, the IGC income data, and the EITI data-gap figure.
2. **Burmese terms.** Is ကျောက်စိမ်း acceptable as "jade" in `GLOSSARY.md`? There is still no cited source. Should "the unwashed" (*yemase*) stay English-only in the Burmese subtitles?
3. **Naming.** Should the episode name Than Shwe's family, Wei Hsueh Kang or Aung Pyae Sone at all (GW allegations), or speak only of "companies linked to military leaders' families"?
4. **Governing body.** Please confirm the wording for the current government (April 2026), and whether the BLUEPRINT first-mention table should be updated.

---

## Sources used in this pass (independent of Research unless marked)

- GIA, *Jade* gem encyclopedia and buyer's guide (gia.edu/jade); GIA News, "Jade report: increased mining creates large stockpiles"
- University of Texas, Geo 347K gem notes, *Jade*
- Royal Collection Trust, RCIN 11636 (Qianlong jadeite cup) and "Chinese jade" trail
- Lotus Gemology (R. Hughes), "From Baoshi to Fei Cui: Qing-Burmese Gem Trade, c. 1644–1800" and "Empress Dowager Cixi and the Chinese History of Burmese Fei Cui Jade"
- Guinness World Records 780290; National Jeweler; China Daily (9 Apr 2014); Elite Traveler; JCK; Tatler Asia
- Hansard, HC Deb 23 Aug 1887 vol 319 cc1520-1 (api.parliament.uk)
- Dai Yingcong (2004), "A Disguised Defeat", *Modern Asian Studies* (abstract); EBSCO Research Starters, Burmese–Chinese wars
- Kyaw Swe Nyunt, Dagon University paper on Myanmar–Yunnan trade
- Griffith Asia Institute, "Trade in the shadows: Burma's unofficial economy under military socialism 1962–1988"; US Bureau of Mines, *Minerals Yearbook*, Burma chapter (1969 emporium)
- Myanmar state media (mdn.gov.mm) and Oxford Business Group (2014): first emporium in 1964; OBG and Open Development Mekong: Gemstone Law
- UCDP conflict 231 (Kachin); Kachinland News / Burmalink; Free Burma Rangers (5 Feb 2021); Irrawaddy Kachin chronology
- AP (CBS, PBS), Al Jazeera, AGU Landslide Blog (Petley), 2015 landslide
- Lin et al. 2021 abstract (WUR, NIE / Earth Observatory of Singapore, Academia Sinica pages); Silver 2021, *Nature* 595 (title); Netherlands Red Cross / IFRC DREF report (rain before the collapse)
- The Irrawaddy (Ohn Win quote); Toronto Star / AP, 4 Jul 2020 (Suu Kyi blames joblessness)
- IGC project page; RFA (citing GW: nearly 400,000); TIME 2017; Pulitzer Center; AFP via Jakarta Post (6 Jul 2020)
- NBC News; VOA; Al Jazeera 101 East (2014): drug use
- NRGI documents on MEITI (FY2013/14 emporium US$1.4bn; FY2014/15 revenue ≈US$389m); IMF Press Release 14/462 (GDP FY2014/15 US$65.3bn)
- Reuters Special Report, Oct 2013 (Ash Center ~US$8bn); Fox/AP 2015 (Dapice on GW method)
- UN IIFFMM, A/HRC/42/CRP.3 (5 Aug 2019); Crisis Group, "The Critical Minerals Linking Myanmar's Civil War to the World: Jade"
- OFAC Burma fact sheet (7 Oct 2016); EO 13742; Federal Register (30 Oct 2017; 16 Jun 2017); UPI and VOA (8 Apr 2021); OFSI notice, 17 May 2021; Baker McKenzie and White & Case alerts (21 Jun 2021)
- Frontier Myanmar / BHRRC (Oct 2022: Dec 2021 suspension order); RFA (Jun 2023)
- The Irrawaddy and Development Media Group (2025–26 Hpakant fighting)
- Xinhua, 17 Jan 2020; Yicai Global; China Daily (2019, 2016): Ruili
- EITI Board decision and news, 29 Feb 2024; EITI suspension 2021
- Al Jazeera, The Star (AP), Anadolu, Outlook India (Mar–Apr 2026: parliament and president)
- Wikipedia (`action=raw`) for coordinates and Mindon's reign: Hpakant, Mandalay, Myitkyina, Mogaung, Mindon Min
- Global Witness 2015 local copy (Research's source; re-read to confirm quotes and page numbers)
