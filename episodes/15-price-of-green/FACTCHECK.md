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

---

# Final script pass (production gate)

Fact-checking agent (`rbs-fact-check`) · 26 Dec 2026 · input: `SCRIPT-DRAFT.md` (English approved by the owner on
26 Dec 2026, Burmese written). `VISUALS.md` does not exist yet, so the image check covers every file named in the
script and in RESEARCH's visual table.

**Scope.** Every line of the package:
- the documentary narration, its on-screen text and evidence tags (scenes 1–104, including 93a);
- Shorts 1–4, the TikTok hooks and body, the IG and FB Reels;
- the carousel, the FB photo-story captions, the discussion post and the titles;
- the Burmese for every narrated line.

**Method.**
- I re-read the earlier verdicts (§1–§5 above) and compared each script line with its script-safe wording.
- New claims and new wordings were checked against sources independent of Research where reachable:
  - en.wikipedia.org (`action=raw`) and the Commons API;
  - the local Global Witness 2015 text and the Burma Library copy of The Irrawaddy (5 Apr 2022);
  - web-search summaries, marked "(search)".
- abc.net.au, hrw.org, un.org and state.gov could not be opened directly; those items rest on search summaries from
  two or more unrelated outlets.
- The Commons API returned HTTP 429 four times. Each time I waited for the Retry-After period, and every file was
  then read.

## A. Verdict

**FAIL for production, as the draft stands.** The fixes need no new research: apply the exact replacements in §B,
and the package passes.

Why it fails:
- **One ❌ remains (B1):** the Sentinel-2 image is dated "July 2020" on screen and in photo caption 6. Commons says it
  was captured on **3 August 2020**.
- **Eleven narrated lines carry an unhedged or overstated ⚠️:** scenes 33, 49, 51, 78, 89, 92, 93a and 100, the
  Short 4 payoff, TikTok hook T3 and IG Reel line 11.
- **Four more required fixes** are in on-screen text, a caption or the narration: the scene 12 specimen label,
  scenes 13, 71 and 94, and carousel slide 5.

**Re-check after the fixes.** The Storytelling agent applies the fixes in English and Burmese. Then I re-check only
the changed lines (ENGINE: "fact-check again after any script change"). If they match §B, the verdict becomes PASS
with no further full pass.

## B. Required fixes (exact wording)

Most of the Burmese in the right-hand column is suggested wording only. The owner should check it. The Storytelling
agent must re-measure each phrase (≤ 2,000 px) and keep the sentence count (။) equal to the English.

| # | Scene | Now | Replace with | Burmese (suggested; owner to check) | Why |
|---|---|---|---|---|---|
| B1 | 5, 42, 64 (on screen); FB photo 6 (caption) | "Sentinel-2 satellite image, July 2020"; "Sentinel-2 image, 2020"; photo 6 "…July 2020" | On screen: "Sentinel-2 satellite image, 3 August 2020 · Contains modified Copernicus Sentinel data 2020". Photo 6: "Satellite image of the landslide site near Hpakant, 3 August 2020, the first cloud-free view after the 2 July collapse (European Union, 'Contains modified Copernicus Sentinel data 2020')". | (on screen only) | ❌ Commons file description (ESA): "captured by one of the Copernicus Sentinel-2 satellites on 3 August". |
| B2 | 12 (on screen) | St. John "chromian jade" specimen beside the narration about imperial jade, with the "Cr · chromium" tile | Use a polished green jadeite for scene 12, such as the Burke Museum cabochon already used in scene 1. If the St. John photo stays, caption it "Chromium-rich jade rock (maw sit sit), Kachin State · not imperial jade". | (on screen only) | ⚠️ The Commons description calls it "chromian jade (maw sit sit), a complex metamorphic rock". That is a different material from imperial jadeite, so the pairing would mislead. |
| B3 | 13 | "…much of it carried from the far west of the country." | "…much of it carried from the far west of today's China." | ဒါပေမဲ့ တရုတ် သမိုင်းရဲ့ အများစုမှာ \| အမြတ်နိုးဆုံး ကျောက်က \| အဖြူရောင် nephrite ဖြစ်ပြီး \| အများစုကို ဒီနေ့ တရုတ်ရဲ့ \| အနောက်ဘက် အစွန်ကနေ \| သယ်လာခဲ့တာပါ။ | ⚠️ Khotan (Hotan) was not part of China for much of that history; jade came from it partly as tribute (F07). |
| B4 | 33 (narration and on screen) | "…some jade sold for as much as 2.9 million dollars a kilo." On screen "up to US$2.9 million per kg". | "It found that at the government's 2014 sale, some jade sold for almost 2.9 million dollars a kilo." *say:* "…for almost two point nine million dollars a kilo." On screen: "up to US$2.89 million per kg". | အစိုးရရဲ့ ၂၀၁၄ ရောင်းပွဲမှာ \| ကျောက်စိမ်း တချို့ကို \| တစ်ကီလိုကို ဒေါ်လာ ၂.၉ သန်းနီးပါးအထိ \| ရောင်းခဲ့တယ်လို့ \| အဲဒီအဖွဲ့က တွေ့ရှိခဲ့ပါတယ်။ | ⚠️ GW p.26 says US$2.89m. "As much as 2.9" rounds a maximum up (BLUEPRINT §3: "No rounding up"). My own FC 5 wording was loose, and this corrects it. |
| B5 | 49 | "…one jade market alone sold 1.6 billion yuan of jade through livestreams in 2018." | "…one jade market alone reported selling 1.6 billion yuan of jade through livestreams in 2018." Tag: ATTRIBUTED, not ESTABLISHED. Source line: "Xinhua, 17 Jan 2020, citing the market's manager". | …\| ကျောက်စိမ်းဈေး တစ်ခုတည်းကပဲ \| ၂၀၁၈ မှာ \| အွန်လိုင်း တိုက်ရိုက်ထုတ်လွှင့်ပြီး \| ယွမ် ၁.၆ ဘီလီယံဖိုး \| ရောင်းခဲ့တယ်လို့ ဆိုပါတယ်။ | ⚠️ Single source: the market manager, quoted by Xinhua. BLUEPRINT §3: "Single source: say who says so." |
| B6 | 51 (and Short 4) | "The United States banned Burmese jade in 2008, even when it came through other countries, and lifted the ban in 2016." | "The United States banned imports from Burma in 2003, extended the ban in 2008 to Burmese jade that came through other countries, and lifted it in 2016." *say:* "…in two thousand three, … in two thousand eight … in twenty sixteen." On screen: add a first card "2003 · Burmese Freedom and Democracy Act: import ban". | အမေရိကန်က ၂၀၀၃ မှာ \| မြန်မာက ကုန်ပစ္စည်း တင်သွင်းမှုကို \| ပိတ်ပင်ခဲ့ပြီး \| ၂၀၀၈ မှာ တခြား နိုင်ငံတွေကနေ \| ဖြတ်လာတဲ့ မြန်မာ ကျောက်စိမ်းကိုပါ \| ပိတ်ပင်မှု တိုးချဲ့ခဲ့ကာ \| ၂၀၁၆ မှာ \| ရုပ်သိမ်းခဲ့ပါတယ်။ | ⚠️ The 2003 BFDA already banned Burmese goods, including gems shipped directly. The 2008 JADE Act closed the third-country loophole (HRW, "US: Burma gem ban strengthened", 29 Jul 2008; PBS *Antiques Roadshow*; GIA JADE Act FAQ (search); W-JADEACT: "via third party countries"). |
| B7 | 71 | "Aung San Suu Kyi, then the head of the elected government, blamed unemployment." | "Aung San Suu Kyi, then the leader of the elected government, blamed unemployment." | (unchanged: the Burmese already says ခေါင်းဆောင်, "leader") | ⚠️ She was State Counsellor, the de facto leader (W-2020: "then de facto leader"). Constitutionally, the head of government was President Win Myint. |
| B8 | 78 | "Some reports say most analysts think that figure is too high, while one of the Harvard researchers called it 'possible though not certain'." | "Global Witness itself says its figures are only estimates, and one of the Harvard researchers called this one 'possible though not certain'." Keep the DISPUTED tag. Source lines: "Global Witness 2015, p.26 ('All of these estimates are just that – estimates')" · "David Dapice, Harvard Ash Center, via AP, Oct 2015". | Global Witness ကိုယ်တိုင်က \| သူတို့ ကိန်းဂဏန်းတွေဟာ \| ခန့်မှန်းချက်တွေသာ ဖြစ်တယ်လို့ ဆိုပြီး \| ဟားဗတ် သုတေသီ တစ်ဦးကတော့ \| ဒီကိန်းဂဏန်းကို \| “ဖြစ်နိုင်ပေမဲ့ မသေချာဘူး” လို့ \| ပြောခဲ့ပါတယ်။ | ⚠️ "Most analysts" rests on one search summary (GIA News), with the analysts unnamed. W-JTM's "unsubstantiated" has no source. A fresh search (26 Dec) found no named critic. BLUEPRINT §2 avoids "some people say…" with no source. The range on screen (official US$3.5bn, Harvard US$8bn) still shows the dispute. |
| B9 | 89 | "But the scale is not equal: for decades, companies linked to the military held most of the licensed mining." Tag ESTABLISHED. | "But the scale is not equal: Global Witness found that the state's gem company and military-owned companies held stakes in most of the large jade mines." Tag: ATTRIBUTED. Source line: "Global Witness 2015, p.27 · UN Fact-Finding Mission 2019". | ဒါပေမဲ့ အတိုင်းအတာချင်း မတူပါဘူး၊ \| ကြီးမားတဲ့ ကျောက်စိမ်းမိုင်း အများစုမှာ \| နိုင်ငံပိုင် ကျောက်မျက် ကုမ္ပဏီနဲ့ \| စစ်တပ်ပိုင် ကုမ္ပဏီတွေက \| အစုရှယ်ယာ ပါဝင်ခဲ့တယ်လို့ \| Global Witness က တွေ့ရှိခဲ့ပါတယ်။ | ⚠️ GW p.27 (re-read) says that MGE "and army companies like Myanma Economic Holdings Limited have stakes in the majority of large jade mines". That is a single NGO source, and narrower than "companies linked to the military held most of the licensed mining". The proportion point (C7) survives. |
| B10 | 92 | "The Kachin army said the real aim was to cut off its income, and warned that the order 'will only hurt the people'." | "The Kachin army said the order was aimed at its funding, and warned that it 'will only hurt the people'." *say:* "The Kuh-chin army said the order was aimed at its funding, and warned that it will only hurt the people." On the quote card: "translated, if spoken in Burmese" only if production confirms the language; otherwise "The Irrawaddy, 5 Apr 2022". | KIA ကတော့ ဒီအမိန့်က \| သူတို့ ရန်ပုံငွေကို \| ပစ်မှတ်ထားတာပါလို့ ပြောပြီး \| ပြည်သူတွေကိုပဲ \| ထိခိုက်စေမှာပါလို့ \| သတိပေးခဲ့ပါတယ်။ | ⚠️ The Irrawaddy (re-read) says the order was issued "with the aim of putting pressure on the KIA, according to Colonel Naw Bu". Headline: "…Jade Mining Ban Targets Resistance Funding, KIA Says". "Cut the cash flow" was said by a *political analyst*, not the KIA. The quote fragment is verbatim ✅. My own FC 23 wording was looser than the source, and this corrects it. |
| B11 | 93a | "…elections that the UN, Human Rights Watch and the US State Department had said would be neither free nor fair." | "In 2025 and 2026, the military held elections that UN human rights officials and Human Rights Watch had said beforehand could not be free or fair." The second sentence is unchanged. *say:* "…that U.N. human rights officials and Human Rights Watch had said beforehand could not be free or fair." Source line: "UN Special Rapporteur Tom Andrews · UN High Commissioner Volker Türk · Human Rights Watch, Oct–Nov 2025". | ၂၀၂၅ နဲ့ ၂၀၂၆ မှာ \| စစ်တပ်က ရွေးကောက်ပွဲ ကျင်းပခဲ့ပြီး \| အဲဒီ ရွေးကောက်ပွဲတွေဟာ \| လွတ်လပ်မှုလည်း ရှိနိုင်မှာ မဟုတ်၊ \| တရားမျှတမှုလည်း ရှိနိုင်မှာ မဟုတ်ဘူးလို့ \| ကုလသမဂ္ဂ လူ့အခွင့်အရေး \| အရာရှိတွေနဲ့ \| Human Rights Watch က \| ကြိုပြီး ပြောခဲ့ကြပါတယ်။ \| (second sentence unchanged) | ⚠️ See §D1. "Had said beforehand" is right. But the UN voices are its human rights officials, not "the UN" as a body. The only State Department statements found are from 2022–23 (a US official to AFP, Jun 2022; US and Germany, Mar 2023), and in Jan 2026 the department was "muted" (Reuters, search). HRW said it before the vote, in Oct and Nov 2025 ✅. |
| B12 | 94 | "Even the source of that official figure is gone." | "Even the system that produced that official figure has stopped." | အဲဒီ တရားဝင် ကိန်းဂဏန်းကို \| ထုတ်ပေးခဲ့တဲ့ စနစ်တောင် \| ရပ်သွားပါပြီ။ | ⚠️ The MEITI reports still exist (EITI and NRGI host them). What ended is the reporting process (suspended in 2021, delisted in 2024). "Gone" invites a false reading. |
| B13 | 100 | "Global Witness called the jade trade Myanmar's 'big state secret'." | "A jade businessman described the trade to Global Witness as Myanmar's 'big state secret'." On screen: "Report title: Jade: Myanmar's 'Big State Secret' (Global Witness, 2015)". The second sentence is unchanged and stays tagged OPINION. | ကျောက်စိမ်း စီးပွားရေးသမား တစ်ဦးက \| ဒီ ကုန်သွယ်မှုကို \| မြန်မာ့ “နိုင်ငံတော် လျှို့ဝှက်ချက်ကြီး” လို့ \| Global Witness ကို ပြောခဲ့ပါတယ်။ | ⚠️ GW2015 (re-read): "Described as Myanmar's 'big state secret'…"², where endnote 2 is "Global Witness interview with jade businessman; 2014". GW quoted the phrase; it did not coin it. |
| B14 | Short 4 payoff | "Analysts point out that sanctions can hit the state company, but not stones that cross the border without a record." | "In our view, sanctions can hit the state company, but not stones that cross the border without a record." Tag: OPINION. | ကျွန်တော်တို့ အမြင်မှာတော့ \| ပိတ်ဆို့မှုတွေက \| နိုင်ငံပိုင် ကုမ္ပဏီကို \| ထိခိုက်နိုင်ပေမဲ့ \| မှတ်တမ်းမဲ့ နယ်စပ်ဖြတ်တဲ့ \| ကျောက်တွေကိုတော့ \| မထိနိုင်ပါဘူး။ | ⚠️ This is RESEARCH's own synthesis (C8). No named analyst says it in these words. Egreteau 2011 is about Chinese demand under the 2008 regime; JFM 2021 is about the missing US import ban. |
| B15 | TikTok T3 (and hook C, if ever used) | "There's a place where mountains disappear in days." | "There's a place where, one jade businessman says, mountains disappear in days." Keep the source line. | ကျောက်စိမ်း စီးပွားရေးသမား တစ်ဦးရဲ့ \| ပြောစကားအရ \| တောင်တွေ ရက်ပိုင်းအတွင်း \| ပျောက်သွားတဲ့ \| နေရာ တစ်ခု ရှိပါတယ်။ | ⚠️ A single anonymous quote (FC 12b) is spoken as fact. The documentary attributes it (scene 41); the hook must too. |
| B16 | IG Reel line 11 (and alternate title 3, if ever used) | "…the world's most valuable green stone?" | "So who really benefits from the world's finest jade?" Alternate title 3: "The World's Finest Jade, and Who Really Profits From It". | ဒါဆို ကမ္ဘာ့ အကောင်းဆုံး \| ကျောက်စိမ်းကနေ \| တကယ် အကျိုးခံစားရသူက \| ဘယ်သူလဲ။ | ⚠️ An unverified superlative. Green diamonds and top emeralds can be worth far more per carat, and no source ranks jadeite first among green stones. |
| B17 | Carousel slide 5 | "**1885** Britain takes over the jade quarries · **1962** the army nationalises gem mining" | "**1885** Britain conquers upper Burma, then takes over the jade quarries · **1962** army coup; gem mining is later nationalised" | (not translated at this stage) | ⚠️ Hansard: the quarries were leased "when Britain first occupied", recorded in 1887. The year of nationalisation is not verified (FC 10c, 10e). |

## C. Claims table (final script)

"FC n" means the research-stage row above. "(search)" means a web-search summary. "Re-read" means I opened the local
copy myself in this pass.

| # | Line (scene) | Claim | Verdict | Independent source | Suggested fix |
|---|---|---|---|---|---|
| 1 | Doc 1 | China's luxury market wants this stone | ✅ | FC 18a, 25c (customs; Chinese state media) | — |
| 2 | Doc 2 | Necklace, April 2014, Hong Kong, US$27.4m, world record for jade jewellery | ✅ | FC 4; record still standing: Christie's HK, 26 May 2026, a jadeite necklace at HK$200.2m < HK$214m (Rapaport, TheValue, Tatler Asia; search) | — |
| 3 | Doc 2 (image) | Christie's HK preview, Nov 2018, captioned "not the 2014 sale" | ✅ | Commons: WiOOlcuielld, CC BY-SA 4.0, 26 Nov 2018 | Production: confirm the frame shows jadeite; credit the author (§F) |
| 4 | Doc 3–4 | Pickers dig mine waste by hand for stones the machines missed | ✅ | FC 14b, 16a | — |
| 5 | Doc 5 | Whole hills have been dug away | ✅ | FC 12a | — |
| 6 | Doc 5, 42, 64; photo 6 | Sentinel-2 image dated "July 2020" | ❌ | Commons/ESA description: captured 3 Aug 2020 | B1 |
| 7 | Doc 8 | One number from official records that experts still argue about | ✅ | FC 20a (MEITI; "under 2%" is disputed) | — |
| 8 | Doc 9–11 | "Jade" is two stones; jadeite rarer and harder; the necklace is jadeite | ✅ | FC 1a, 4 | — |
| 9 | Doc 12 | Imperial jade's green comes from chromium | ✅ | FC 2 | — |
| 10 | Doc 12 (image) | Chromian specimen shown with the imperial-jade line | ⚠️ | Commons: "chromian jade (maw sit sit)" | B2 |
| 11 | Doc 13 | Most prized jade was white nephrite, from "the far west of the country" | ⚠️ | F07 (Khotan tribute) | B3 |
| 12 | Doc 14 | In the 1700s, from the south-west, from a neighbouring kingdom | ✅ | FC 3a | — |
| 13 | Doc 15 | *fei cui* = kingfisher | ✅ | FC 3d | — |
| 14 | Doc 16 | A fashion at the court of China's last imperial dynasty by the end of the 1700s | ✅ | FC 3a, 3b; arrow vase described on Commons as "jadeite, China, 1700s (Qing dynasty), British Museum" | — |
| 15 | Doc 17 | Fashionable only about 250–300 years ago | ✅ | FC §4 (4) | — |
| 16 | Doc 20 | Jadeite is found in a few places; most of the finest comes from northern Myanmar | ✅ | FC 1b | Burmese flag E1 |
| 17 | Doc 21 | Myanmar / Burma first mention | ✅ | BLUEPRINT §1 | — |
| 18 | Doc 22 | Kachin State is the northernmost region and borders China; the Kachin are related peoples, most of them Christian | ✅ | FC 6d; F84 | — |
| 19 | Doc 23 | Hpakant in the western hills, heart of the industry; on screen "≈400 km" | ✅ | FC 6c; Hpakant 96.31°E against Myitkyina 97.4°E (computed) | — |
| 20 | Doc 24 | Legend written down by a British official in 1888 | ✅ | FC 7 | — |
| 21 | Doc 25–26 | Dealers' war-for-jade claim; historians find no evidence; 1760s war over the border states | ✅ | FC 9a | — |
| 22 | Doc 27 | For centuries jade passed through a "market town nearby", where Burmese rulers taxed it | ✅ | FC 8a; Hansard 1887 (historic Hansard, search); distance 72 km, bearing 119° (computed) | §D2 (optional wording) |
| 23 | Doc 28 | Mule caravans into China | ✅ | FC 8a; labelled AI reconstruction | — |
| 24 | Doc 29 | After Britain conquered upper Burma in 1885, its officials took over the quarries and leased them | ✅ | Historic Hansard HC Deb 23 Aug 1887 cc1520-1: quarries in the Mogaung District "leased to two lessees for 60,000 rupees" when Britain first occupied (search) | Copy the on-screen line from the historic Hansard page; §H |
| 25 | Doc 30 | After the 1962 coup, gem mining nationalised; much of the trade went underground | ✅ | FC 10c | — |
| 26 | Doc 31 | State auctions since the mid-1960s | ✅ | FC 10d | — |
| 27 | Doc 32 | Global Witness, a British research and campaign group | ✅ | FC §3 | — |
| 28 | Doc 33 | "As much as 2.9 million dollars a kilo" | ⚠️ | GW2015 p.26: US$2.89m | B4 |
| 29 | Doc 35–37 | KIA since 1961, fighting on and off; jade its main source of money | ✅ | FC 11a, 11b; Irrawaddy 2022 (re-read): "Jade is the main source of income for the KIA" | — |
| 30 | Doc 38 | 1994 ceasefire; Global Witness believes losing the mines was a key reason | ✅ | FC 11c, 11d (attributed) | — |
| 31 | Doc 39 | Concessions to companies, many linked to the military | ✅ | FC 11d; GW p.87 | — |
| 32 | Doc 40–41 | Machines and waste heaps; "Now jade mountains disappear in just a few days" | ✅ | FC 12a, 12b | — |
| 33 | Doc 42 | Craters, polluted lakes and streams, felled forests | ✅ | GW2015 p.9 (F109); NPR 2020 | Visual note §H |
| 34 | Doc 43–44 | 21 Nov 2015: more than 100 killed, many more missing; not the deadliest | ✅ | FC 13a, 13b | — |
| 35 | Doc 46 | Much of the demand comes from China | ✅ | FC 22d | Burmese flag E2 |
| 36 | Doc 47 | Customs: about US$12bn of jade and gems, 2014 | ✅ | FC 18a | — |
| 37 | Doc 48 | Chinese state media: about nine-tenths from Myanmar | ✅ (attributed) | FC 25c | Don't cut scene 48: it carries the title's "depends on" (§G) |
| 38 | Doc 49 | One Ruili market sold 1.6bn yuan by livestream in 2018 | ⚠️ | Xinhua 2020 only (FC 25a) | B5 |
| 39 | Doc 50 | Shoppers, traders, companies and the state play different roles | ✅ | C6 | — |
| 40 | Doc 51 | US banned Burmese jade "in 2008" | ⚠️ | HRW 29 Jul 2008; PBS; GIA FAQ (search): ban since 2003, extended in 2008 | B6 |
| 41 | Doc 51 | Ban lifted in 2016 | ✅ | FC 22b | — |
| 42 | Doc 52 | Feb 2021 coup | ✅ | BLUEPRINT §1 | — |
| 43 | Doc 53 | US, UK and EU sanctioned MGE within months | ✅ | FC 22c; UK FCDO release 17 May 2021 (re-read, Burma Library); W-MGE (2026 fetch) | — |
| 44 | Doc 54 | China, the biggest buyer, never joined | ✅ | FC 22d | Add "Justice For Myanmar 2021" to the source line (§H) |
| 45 | Doc 55–56 | China recorded under a third of Myanmar's declared weight (GW comparison) | ✅ (attributed) | FC 18b | — |
| 46 | Doc 57 | Part of the gap may be storage; insiders: perhaps 50–80% smuggled | ✅ (attributed, DISPUTED) | FC 18b, 18c | — |
| 47 | Doc 59 | Independent pickers "known locally as 'the unwashed'" | ✅ | FC 16b | — |
| 48 | Doc 60 | Government up to 400,000; journalists about 300,000 | ✅ | FC 16a | — |
| 49 | Doc 61 | Most are migrants from other parts of Myanmar | ✅ | F80; FC 14b | — |
| 50 | Doc 62 | Heroin and methamphetamine widespread, "many reports say"; some link it to pain | ✅ | FC 17a | — |
| 51 | Doc 63–65 | 2 Jul 2020, Wai Khar; at least 170 dead, most of them pickers | ✅ | FC 14a, 14b; ESA caption ("at least 162", first reports) | — |
| 52 | Doc 66 | Heavy rain before; authorities warned the day before; early reports blamed rain | ✅ | W-2020 (BBC 2 Jul 2020: "The day before the landslide, authorities issued a warning"); Reuters; ESA caption ("triggered by heavy rain") | — |
| 53 | Doc 67–68 | Satellite study: rain normal or lighter; walls too steep; slope moving for months | ✅ | FC 14c; citation confirmed: Lin et al., *ISPRS J. Photogramm. Remote Sens.* 177: 291–305 (1 Jul 2021), doi 10.1016/j.isprsjprs.2021.05.015 | — |
| 54 | Doc 69 | *Nature* headline "…caused by poor planning, say data sleuths" | ✅ | Nature news d41586-021-01740-2; Open Development Mekong repost (search) | On screen: "Nature (news), 29 June 2021", not "Nature 595" (volume not seen) |
| 55 | Doc 70 | Minister leading the inquiry: "because of their greed"; angered miners | ✅ | FC 15b; W-2020 (BBC) | Burmese flag E5 |
| 56 | Doc 71 | Suu Kyi "then the head of the elected government" | ⚠️ | W-2020: "then de facto leader" | B7 |
| 57 | Doc 72 | BBC: compensation only if a body was found | ✅ (attributed) | FC 15a | — |
| 58 | Doc 75 | Official 2014 auction sales about US$3.5bn | ✅ | FC 19a | — |
| 59 | Doc 76 | Harvard: about US$8bn in 2011 | ✅ | FC 19b | — |
| 60 | Doc 77 | GW: up to US$31bn, a sum equal to almost half of official economic output | ✅ (DISPUTED) | FC 19d, 19e | — |
| 61 | Doc 78 | "Some reports say most analysts think that figure is too high" | ⚠️ | Only a GIA News search summary; no named critic found (26 Dec search) | B8 |
| 62 | Doc 78 | Harvard researcher: "possible though not certain" | ✅ | FC 19d (Fox/AP) | — |
| 63 | Doc 79 | Hundreds of thousands make a living from jade; bans risk hurting the poorest (labelled OPINION) | ✅ | FC 16a; C4 (KIA 2022 quote; EU 2021 "avoid undue harm") | — |
| 64 | Doc 80–82 | MEITI: a few hundred million dollars; under 2% of GW's estimate | ✅ | FC 20a; GW p.27 re-read (US$373.99m table) | — |
| 65 | Doc 83 | GW: the top-priced kilo could have funded 147 clinics for a year | ✅ (attributed) | GW p.27 re-read: "would have generated enough revenue to fund 147 health clinics in Kachin State for one year" | — |
| 66 | Doc 85 | UN fact-finding mission: military companies held many jade licences | ✅ | FC 21a (A/HRC/42/CRP.3) | — |
| 67 | Doc 86 | GW: one of them held more than anyone else | ✅ (attributed) | FC 21a; W-MGE (2026 fetch): MEHL "becoming the country's largest licence holder" | — |
| 68 | Doc 87 | GW: companies linked to military leaders' families and other powerful figures recorded hundreds of millions in 2014 sales | ✅ (attributed) | GW p.10 re-read: companies linked to Than Shwe, Ohn Myint (a former army commander, through his son), Wei Hsueh Kang and Aike Htwe; "around US$430 million in pre-tax sales" | — |
| 69 | Doc 88 | GW and ICG: the warring sides also share jade profits | ✅ (attributed) | FC 21b; ABC News, 10 Nov 2026 (search): the two sides "cooperate to share jade profits" | — |
| 70 | Doc 89 | "for decades, companies linked to the military held most of the licensed mining" (ESTABLISHED) | ⚠️ | GW p.27 re-read (narrower wording; single NGO source) | B9 |
| 71 | Doc 90 | "The tree is in our garden…" (jade businessman, GW) | ✅ | FC 27 | — |
| 72 | Doc 91 | 2022: the military government (then the SAC) announced a halt around Hpakant, citing safety and the environment | ✅ (attributed) | Irrawaddy 5 Apr 2022, re-read: MGE notice in the 31 Mar state papers, citing conservation, the environment and miners' safety | — |
| 73 | Doc 92 | KIA: "the real aim was to cut off its income" | ⚠️ | Irrawaddy (re-read): "aim of putting pressure on the KIA"; headline "Targets Resistance Funding" | B10 |
| 74 | Doc 92 | Quote "will only hurt the people" | ✅ | Irrawaddy (re-read), verbatim | — |
| 75 | Doc 93 | 2024: KIA and allies captured positions and mines | ✅ | FC 24a; W-KIA (2026 fetch, citing Irrawaddy 16 Jun 2025) | — |
| 76 | Doc 93 | As of Dec 2026, control is split and fought over | ✅ (date-stamped) | ABC News, 10 Nov 2026: mines "divided between" the KIO and the military, with a contested zone; Irrawaddy 2026: regime retook the Lone Khin tract, KIA holds Seikmu (search) | Re-check at script lock (§D3) |
| 77 | Doc 93a | Elections held by the military in 2025 and 2026 | ✅ | W-election (2026 fetch): 28 Dec 2025, 11 Jan and 25 Jan 2026; Al Jazeera, Anadolu (search) | — |
| 78 | Doc 93a | The UN, HRW and the US State Department had said they would be neither free nor fair | ⚠️ | HRW, 23 Oct and 16 Nov 2025 ✅; UN Special Rapporteur Andrews and High Commissioner Türk ✅ (Irrawaddy, Jurist, UN News; search); State Department only 2022–23 (AFP/France24, 11 Jun 2022; Irrawaddy, 30 Mar 2023) | B11 |
| 79 | Doc 93a | In April 2026 the former coup leader, Min Aung Hlaing, became president | ✅ | W-Min Aung Hlaing (2026 fetch): elected 3 Apr (Al Jazeera), sworn in 10 Apr 2026 (The Nation, Thailand); his term as Commander-in-Chief ended 30 Mar 2026 | Optional §H |
| 80 | Doc 94 | "Even the source of that official figure is gone" | ⚠️ | MEITI reports still published (EITI, NRGI) | B12 |
| 81 | Doc 94–95 | EITI suspended Myanmar after the coup; delisted in 2024 | ✅ | FC 26a | — |
| 82 | Doc 97–98 | Resource curse (OPINION, "In our view") | ✅ | Labelled opinion; GW p.95 uses the term | — |
| 83 | Doc 99 | Auction houses, international machine makers, Western sanctions, livestream shoppers | ✅ | F13, F47 (Swedwatch via Reuters), GW p.56; FC 22c, 25a | — |
| 84 | Doc 100 | "Global Witness called the jade trade Myanmar's 'big state secret'" | ⚠️ | GW2015 re-read: the phrase comes from a jade businessman (endnote 2) | B13 |
| 85 | Doc 100 | A distant buyer can hardly know who was paid (OPINION) | ✅ | Labelled; FC 18c | — |
| 86 | Doc 101 | Line to remember (OPINION) | ✅ | Labelled | — |
| 87 | Doc 104 | Next: another mineral from Myanmar in new technology (Episode 12) | ✅ | `episodes/12-tin-and-ai/` exists | — |
| 88 | Short 1 | "China's favourite green jade is a newcomer"; payoff | ✅ | FC 3a, §4 (4); paid off by scenes 14–17 | — |
| 89 | Short 2 | Rain blamed; "a satellite study told a different story" | ✅ | FC 14c; paid off by scenes 66–69 | When used alone, scene 59 begins "In Hpakant", not "Back in Hpakant" |
| 90 | Short 3 | "Nobody agrees" on the value | ✅ | Range US$3.5bn–31bn | B8 applies (scene 78) |
| 91 | Short 4 | Hook "the West sanctions a gem…" | ✅ | B6 sources (US gem bans 2003/2008); FC 22c | B6 applies (scene 51) |
| 92 | Short 4 payoff | "Analysts point out that sanctions can hit the state company, but not stones that cross…" | ⚠️ | C8 is RESEARCH's own synthesis | B14 |
| 93 | TikTok T1, T2 | "Sells for millions"; "more than 27 million dollars" | ✅ | FC 4 (US$27.44m) | — |
| 94 | TikTok T3 | "Mountains disappear in days" spoken as fact | ⚠️ | FC 12b (one anonymous quote) | B15 |
| 95 | TikTok body | All ten sentences | ✅ | FC 4, 1b, 12a, 16a, 14a, 19a, 19d, 20a | — |
| 96 | IG Reel 1–10 | All lines | ✅ | FC 3a, 3d, 4, 1b, 12a, 16a, 14a, 14c, 20a, 19d | — |
| 97 | IG Reel 11 | "the world's most valuable green stone" | ⚠️ | Unverified superlative | B16 |
| 98 | FB Reel 1–20 | All lines | ✅ | As the documentary rows | — |
| 99 | Carousel 1–4, 6–8 | Text and sources | ✅ | As the documentary rows; ISPRS 177 confirmed | — |
| 100 | Carousel 5 | "1885 Britain takes over the quarries"; "1962 the army nationalises gem mining" | ⚠️ | Hansard 1887; FC 10c, 10e | B17 |
| 101 | Photo story 1–5 | Captions (vase 1700s; Cabbage "probably" 1889 dowry; Cixi "according to gem historians", c. 1903–05; Mandalay 2019; Hpakant 2018) | ✅ | Commons metadata (§F); FC 3c; F12 | — |
| 102 | FB discussion post | Text | ✅ | FC 4, 1b, 16a, 14a, 19a, 19d, 20a | — |
| 103 | Title (chosen) | "Why China's Luxury Market Depends on Myanmar's Jade" | ✅ (interpretive, delivered) | Delivered by scenes 2, 14–17, 46–49 | Keep scene 48 (§G) |
| 104 | Alternate title 3 | "The World's Most Valuable Green Stone…" | ⚠️ | As row 97 | B16 (only if used) |

**Count (104 claims): ✅ 86 · ⚠️ 17 · ❌ 1.**

## D. The handoff questions

### D1. Scene 93a, the current-government line
- **Polling dates:** 28 Dec 2025, 11 Jan 2026 and 25 Jan 2026 (W-election infobox, fetched today). "In 2025 and 2026" ✅.
- **Presidency:**
  - Elected by parliament on 3 Apr 2026 (Al Jazeera) and sworn in on 10 Apr 2026 (The Nation, Thailand). Both are
    cited in W-Min Aung Hlaing, fetched today ✅.
  - His term as Commander-in-Chief ended on 30 Mar 2026 (successor: Ye Win Oo, per Wikipedia). So "former coup
    leader" is accurate.
- **"Neither free nor fair":**
  - W-election's "Conduct" section says the election "is expected… to be neither free nor fair". The verb is
    *expected*, so the claim is about what people said beforehand. The script's "had said would be" keeps that,
    and the Burmese ကြိုပြီး ("beforehand") keeps it too ✅. Nobody is said to have judged it afterwards.
  - The four citations behind that Wikipedia sentence are Crisis Group (2023), AP (UN expert, Jun 2022), AFP/France24
    ("'No chance' Myanmar polls will be free and fair: US official", Jun 2022) and The Economist (Dec 2025). None is
    from HRW.
- **Per speaker:**
  - **HRW, before the vote:** ✅ "ASEAN: Reject Myanmar Junta's Sham Elections" (23 Oct 2025) and "Myanmar Elections
    a Fraudulent Claim for Credibility" (16 Nov 2025). Both say the polls would not be "free, fair, or inclusive"
    (hrw.org via search; Jurist and The Irrawaddy report them).
  - **UN, before the vote:** ✅, but from UN human rights officials:
    - Special Rapporteur Tom Andrews: "You cannot have a free, fair or credible election when…";
    - High Commissioner Volker Türk: "no space for free or meaningful participation" (UN News, The Irrawaddy, Jurist;
      search).
    - The UN country team only called for a "free, fair, inclusive and credible" process (The Star, Al Arabiya,
      28 Dec 2025). So "the UN" as a body overstates it.
  - **US State Department:** only 2022–23 statements were found (a US official, Jun 2022; the US and Germany, Mar
    2023). In Jan 2026 a department spokesperson said only that it was "monitoring the situation closely" (Reuters,
    search). "Had said" is not false, but it implies a current US position that the sources don't show.
- **Post-vote statements exist** (Andrews: "By all measures, this is not a free, fair nor legitimate election"; Al
  Jazeera: derided by "the United Nations, some Western countries and human rights groups"). The line doesn't need
  them.
- **Fix:** B11. **The owner should also update the BLUEPRINT §1 table** to the same wording ("which UN human rights
  officials and Human Rights Watch said beforehand could not be free or fair"). Re-check before each use.

### D2. Scene 27, "a market town nearby"
- Mogaung is **72 km from Hpakant, bearing 119° (east-south-east)**, in a straight line (W-Mogaung 25°18′05″N
  96°56′30″E; W-Hpakant 25°36′46″N 96°18′41″E).
- For a mule route that ran on to Bhamo and Yunnan, hundreds of kilometres further, "nearby" is relative but **not
  misleading**, and the map shows the real distance. ✅, not a required fix.
- "Market town" fits FC 8a ("trading town") ✅. Mogaung was also the seat of a Shan principality (W-Mogaung), which
  the line doesn't contradict.
- **Optional, more precise:** "…passed through a market town on the road to China, where Burmese rulers taxed it."
  Burmese: တရုတ်ပြည်ဘက် သွားတဲ့ လမ်းပေါ်က ဈေးမြို့ တစ်မြို့ (owner to check). It also prepares scene 28.

### D3. Time-sensitive lines: status as of 26 Dec 2026 (re-check all at script lock)
| Line | Status found today | Effect on the script |
|---|---|---|
| Scene 93: who controls Hpakant | **Split and contested.** ABC News (10 Nov 2026, search): the mines are divided between the KIO and the military, with a contested zone. The Irrawaddy (2026, search): the regime retook the Lone Khin village tract; the KIA and allies hold the Seikmu tract; earlier KIA gains on the Tanai road. DMG / Irrawaddy (Feb 2026, search): a regime blockade and fighting halted mining. | Wording holds. Keep the date stamp and the DISPUTED tag. W-KIA's "retaken… most of the jade mines" (cited to Jun 2025) is out of date; don't use it. |
| Scene 53: MGE sanctions | No report of any US, UK or EU delisting of MGE found to Dec 2026 (search). One UK-list mirror marks the entry "historical", unverified. | The script states the 2021 designations only (historical) ✅. If any upload text says MGE "is" sanctioned, re-check OFAC, the UK list and the EU list first. |
| Scene 91: the 2022 halt | Announced 31 Mar 2022 (re-read). Reported as widely ignored (Frontier / BHRRC, Oct 2022, FC 23). In 2026, fighting and a blockade halted mining (DMG, search). | The narration says "announced", which is historical ✅. Don't say the ban is or was "in force". |
| Scene 93a: government | President Min Aung Hlaing since 10 Apr 2026 ✅ | B11 for the warnings. |
| Scene 95: EITI | Delisted 29 Feb 2024 (FC 26a). No readmission searched for. | Historical ✅ |
| Scene 2: auction record | Still standing (May 2026 sale lower) | ✅ |

## E. Burmese review: owner flags

**Mechanical checks (by script, `python3 -I`; 163 Burmese cells):**
- every number and year matches the English (၄ သိန်း = 400,000, ၃ သိန်း = 300,000, ၁၈ ရာစု = 1700s);
- the sentence count (။) equals the English sentence count in every line;
- no brackets and no em- or en-dashes;
- Latin letters appear only in names allowed by the script note (Global Witness, KIA after its first mention, EITI,
  BBC, *Nature*, Wai Khar, Guatemala, Myanma Gems Enterprise, Human Rights Watch, International Crisis Group,
  Research Based Story / RBS, *fei cui*, *nephrite*, *jadeite*);
- GLOSSARY terms are used (ကျောက်စိမ်း; the pickers are described as ကိုယ်ပိုင် ကျောက်ရှာသူ; no *yemase* spelling).

**Hedges and attributions kept:**
- every Global Witness figure names Global Witness;
- "many reports say" (62), "according to the BBC" (72), "in our view" (97), "often" (98), "risks" (79), "may" (57)
  and "beforehand" (93a) all survive.

I read Burmese but I am not a native reviewer. These are likely problems for the owner to decide:

| # | Scene | Issue | Suggestion |
|---|---|---|---|
| E1 | 20 | ကျောက်စိမ်းကို … နေရာ အနည်းငယ်မှာ တွေ့ရ says "*jade* is found in only a few places". The English says *jadeite*. Nephrite (also ကျောက်စိမ်း) is found widely, so the Burmese is less accurate than the English. **Meaning issue; please fix.** | jadeite ကျောက်ကို Guatemala ကနေ \| ဂျပန်အထိ … (as in scenes 10–11) |
| E2 | 30, 46, 101 | English "much of" → Burmese အများစု ("most of"), which is stronger. | အများအပြား ("a large part / much") |
| E3 | 18 | "help explain" → ရှင်းပြပေးပါတယ် ("explain"); the "help" hedge is lost. | …ကို ရှင်းပြရာမှာ အထောက်အကူ ဖြစ်ပါတယ်။ |
| E4 | 83 | "could have paid for" (past, hypothetical) → ထောက်ပံ့နိုင်ပါတယ် ("can fund"). | …ထောက်ပံ့နိုင်ခဲ့ပါတယ်။ |
| E5 | 70, 92 (also 41, 69, 78, 90) | The Burmese quotes in “ ” are back-translations of English quotes. Scene 70 (Minister Ohn Win) was almost certainly said in Burmese. Scene 92 (Col. Naw Bu) may have been too; The Irrawaddy's Burmese edition may carry the original. The on-screen card for 70 says "translated"; the card for 92 does not. | For 70 and 92: use the sourced original Burmese wording, or drop the quotation marks and use reported speech (…လို့ ပြောခဲ့ပါတယ်), so a translation is not shown as the speaker's own Burmese words. For 41, 69, 78 and 90 the English source is the original; quotation marks are acceptable. |
| E6 | 57 | "perhaps 50 to 80 percent" → ၅၀ ကနေ ၈၀ ရာခိုင်နှုန်းလောက် ("about"). Acceptable; ဖြစ်နိုင်ချေ would keep "perhaps" closer. | Optional |
| E7 | 93a | The new line (B11) needs the owner's wording for "UN human rights officials". I suggest ကုလသမဂ္ဂ လူ့အခွင့်အရေး အရာရှိတွေ. | Owner to confirm |
| E8 | B3–B16 | Every required English fix changes a Burmese line. The suggestions in §B are mine. Please check them, re-measure width and keep the ။ count. | — |
| E9 | 12, 15, 21, 36, 62, 97 | Already on Storytelling's list (ဧကရာဇ် ကျောက်စိမ်း, ပိန်ညင်းငှက်, ဗမာပြည်, ရပ်လိုက် တိုက်လိုက်, စိတ်ကြွဆေး, သယံဇာတ ကျိန်စာ). These read correctly to me. | Owner to confirm |
| E10 | 53 | The MGE Burmese name in W-MGE (fetched today) is မြန်မာ့ကျောက်မျက်ရတနာ ရောင်းဝယ်ရေး လုပ်ငန်း, the same as RESEARCH. English letters in the subtitle are acceptable. | — |
| E11 | 59 | The Burmese leaves out "known locally as 'the unwashed'" (owner decision 3); the English nickname stays on screen. | Accepted |

## F. Image licences (Commons API, 26 Dec 2026)

All 18 files were checked. VISUALS.md does not exist yet: re-run this check on its list when it does.

| Scene / use | File | Licence | Author / required credit | Date and place (verified) | Note |
|---|---|---|---|---|---|
| 1, 11, IG cover | Jadeite cabochon from Myanmar - Burke Museum.jpg | CC BY-SA 3.0 | "Joe Mabel, CC BY-SA 3.0" | 14 Dec 2019; Burke Museum, Seattle (acc. 10007) | ✅ |
| 2, alt. photo | HK … Christie's Auction 預展 preview exhibit November 2018 SSG 08.jpg | CC BY-SA 4.0 | "WiOOlcuielld, CC BY-SA 4.0" (RESEARCH named no author) | 26 Nov 2018; HKCEC, Hong Kong | ✅. Check that it shows jadeite. Keep "not the 2014 sale". |
| 3, 39, photo 5 | A large company Jade Mine in Hpakant 2018 January .jpg | CC BY-SA 3.0 | "Arezarni, CC BY-SA 3.0" | 13 Jan 2018; Hpakant | ✅ |
| 23 | Hpakant City in January 2018.jpg | CC BY-SA 3.0 | "Arezarni, CC BY-SA 3.0" | 13 Jan 2018; Hpakant town centre | ✅ |
| 4 | Jade Mine 2.jpg | CC BY-SA 3.0 | "Yin Min Tun, CC BY-SA 3.0" | 26 Mar 2018 (Exif); place not stated on Commons | Caption "Kachin State, 2018" only (RESEARCH). Blur faces. |
| 40 | Jade Mine 4.jpg | CC BY-SA 3.0 | "Yin Min Tun, CC BY-SA 3.0" | 25 Mar 2018 (Exif); place not stated | As above |
| (spare) | Jade Mine.jpg | CC BY-SA 3.0 | "Yin Min Tun, CC BY-SA 3.0" | 7 Apr 2018 (Exif) | As above |
| 5, 42, 64, photo 6 | Deadly landslide in jade mine - Hpakant, Kachin State, Myanmar.jpg | Copernicus attribution | "Contains modified Copernicus Sentinel data 2020" (European Union, Copernicus Sentinel-2) | **Captured 3 Aug 2020** (uploaded 5 Aug) | ❌ The script says July: fix B1 |
| 9 | Boulders of Jade (Nephrite and Jadeite) - British Museum.jpg | CC BY 2.0 | "Andres Rueda, CC BY 2.0" | 24 Mar 2012; British Museum | ✅ |
| 10 | Large mutton fat jade displayed in Hotan Cultural Museum lobby.jpg | CC BY-SA 3.0 | "John Hill, CC BY-SA 3.0" | 17 Jun 2011; Hotan Museum | ✅ |
| 11, alt. photo | Jadeite Sodium aluminum silicate Burma 3025.jpg | Public domain | "Dave Dyet, public domain" (courtesy credit) | 15 Apr 2007; specimen from northern Myanmar | ✅ Small (637×543): don't enlarge to full screen. |
| 12 | Chromian jade (Hpakan-Tawmaw Jade Tract…) 3 (15063941889).jpg | CC BY 2.0 | "James St. John, CC BY 2.0" | Photo 15 Sep 2014; specimen attributed to Tawmaw, Kachin State | ⚠️ It is *maw sit sit*: fix B2 |
| 7, 16, 102, photo 1 | British Museum China Jadeite 1700s Arrow vase 11022019 1669.jpg | CC0 | "Vassil, CC0" (courtesy) | Object: "jadeite, China, 1700s (Qing dynasty)", British Museum room 33b; photo 11 Feb 2019 | ✅ |
| 16, photo 2 | Jadeite Cabbage, National Palace Museum.jpg | OGDL-Taiwan 1.0 (attribution required) | "National Palace Museum, Taipei (OGDL-Taiwan 1.0)" | Qing dynasty; NPM Open Data | ✅ |
| alt. for 16 | Jade cabbage closeup.jpg | Public domain | "Peellden" (courtesy) | 19 Jan 2005; NPM | ✅ |
| photo 3 | FS-FSA A.13 SC-GR-275 Empress Dowager Cixi … Renshoudian, Summer Palace, Beijing.jpg | Public domain | "Xunling (Yu Xunling); Freer Gallery of Art and Arthur M. Sackler Gallery Archives, Smithsonian" | "1903–1905", Summer Palace, Beijing | ✅ The caption "c. 1903–05" matches. |
| 31, photo 4 | MandalayJadeInspection.jpg | CC BY-SA 4.0 | "Etan J. Tal, CC BY-SA 4.0" | 21 Feb 2019; Mandalay Jade Market | ✅ |
| 42 | Txu-pclmaps-oclc-22834566 h-10c.jpg | Public domain (US government) | "US Defense Mapping Agency, 1990 (via UT Austin PCL)" | Tactical Pilotage Chart H-10C, compiled 1990 | ✅ Label it "map, 1990", not a photograph (§H). |

**CC BY-SA files:** credit, licence and a link go in the description (`images/CREDITS.md`). A cropped or edited
version that is published as an image (the carousel or photo story) must carry the same licence. No GW, Crisis Group
or KDNG images are used ✅.

## G. Blueprint checklists (§1–5)

- [x] **Global question before Myanmar terminology:**
  - The first Myanmar term comes at 2:14 (scene 20).
  - All hooks open without one.
  - Shorts 1–4 give context after the hook.
- [x] **Terms explained at first mention, and still current:**
  - Myanmar, Kachin, Hpakant, KIA, MGE, the 2021 coup, SAC ("then called"), the EITI, Global Witness, ICG, Ruili,
    Wai Khar, Aung San Suu Kyi and Min Aung Hlaing are all explained.
  - The BLUEPRINT §1 "current government" wording needs updating (B11).
- [x] **Clear English:** average 15.3 words a sentence; every fix in §B stays under 30 words.
- [ ] **Facts, disputed points and opinion separated:** yes, once B5, B8, B9, B13 and B14 are applied (attributions
  and tags).
- [ ] **No false equivalence on the KIA and military revenue:** the structure is right: scenes 85–87 (documented),
  88 (both sides share), 89 (scale not equal). It holds once B9 attributes the proportion line correctly.
- [x] **No sensationalised suffering:**
  - no reconstructions of the disasters, no victims, no music under the casualty lines;
  - drug use is in words only;
  - private people stay anonymous; no accused person or company is named (owner decision 2).
- [ ] **No invented quotes, scenes or statistics:**
  - all quotes are verified ✅. The attribution of "big state secret" (B13) and the KIA paraphrase (B10) are fixed
    in §B; the 2.89 rounding (B4) too.
  - Reconstructions are labelled (scenes 15, 24, 28, 39, 68) ✅.
  - The Hansard card must be copied from the primary page and must not look like a facsimile (§H).
- [x] **The title delivers its promise:**
  - The chosen title is interpretive but delivered: Qing demand (scenes 14–17), customs (47), state media (48),
    livestreams (49).
  - **Keep scene 48** even if the render runs long. It is the most direct support for "depends on", so make it the
    last optional cut, not the first.

## H. Recommended (not blocking)

1. **Scene 27:** "a market town on the road to China" (§D2).
2. **Scene 29:**
   - Copy the highlighted line word for word from the historic Hansard page (HC Deb 23 Aug 1887 vol 319 cc1520-1). I
     saw only a search summary of it.
   - Typeset it as a plain RBS text card with the source line "Hansard, House of Commons, 23 Aug 1887 (text typeset by
     RBS)". Don't style it as a facsimile (BLUEPRINT §7: never fake a document).
3. **Scene 42:**
   - The before/after pairs a 1990 *map* with a 2020 *satellite image*. They are different kinds of picture.
   - Label them "map, 1990" and "satellite image, 3 Aug 2020", and don't imply a like-for-like photo comparison.
4. **Scene 54:** add "Justice For Myanmar, 2021" to the source line. Egreteau 2011 predates the 2021 sanctions.
5. **Scene 69:** on screen, "Nature (news), 29 June 2021".
6. **Scene 93a:** "Min Aung Hlaing, the general who led the 2021 coup, became president" reads more clearly than
   "former coup leader". Optional.
7. **Short 2:** when scene 59 is used alone, say "In Hpakant", not "Back in Hpakant".
8. **Scenes 81–82:** "only a few hundred million" gets its weight from the comparison in scene 82, because official
   *sales* were about US$3.5bn and the state's share of those is set by the tax rates.
   - Never use scene 81 without scene 82 in any cut.
   - Never pair "only a few hundred million" directly with the US$3.5bn sales figure as if the state should get all
     of it. (TikTok, IG and FB Reels and the FB post are acceptable as written.)

## I. Summary

**104 claims: ✅ 86 · ⚠️ 17 · ❌ 1. Production verdict: FAIL.**
- To pass, apply B1–B17 in English, Burmese and on screen, and settle Burmese flag E1 (a meaning error).
- E5 and the other Burmese flags are for the owner and do not block.
- After the fixes I re-check the changed lines only. If they match §B, the verdict is **PASS**.
- Re-check scenes 93 and 93a, and the sanctions status, in the week of script lock.

## Sources used in this pass (independent of Research unless marked)

- Wikipedia (`action=raw`, fetched 26 Dec 2026):
  - "2025–26 Myanmar general election" (infobox dates; "Conduct" section and its four citations; ASEAN
    non-recognition);
  - "Min Aung Hlaing" (3 Apr election, 10 Apr 2026 oath, citing The Nation (Thailand) and Al Jazeera;
    Commander-in-Chief term to 30 Mar 2026);
  - "Kachin Independence Army"; "Hpakant"; "Myanma Gems Enterprise";
  - local copies: "2020 Hpakant jade mine disaster" (BBC warning; Lin et al. citation), "Mogaung" and "Hpakant"
    (coordinates), "Tom Lantos Block Burmese JADE Act of 2008".
- Wikimedia Commons API, `extmetadata` for 18 files (licence, author, date, description), 26 Dec 2026.
- Global Witness, *Jade: Myanmar's "Big State Secret"* (2015), local text re-read: p.10 (US$430m), p.26 ("just that –
  estimates"; US$2.89m), p.27 (stakes in the majority of large mines; US$373.99m; 147 clinics), intro and endnote 2
  ("big state secret", jade businessman). This is Research's source, re-read for exact wording.
- The Irrawaddy, "Myanmar Junta's Jade Mining Ban Targets Resistance Funding, KIA Says", 5 Apr 2022 (Burma Library
  repost, local); UK FCDO release on MGE, 17 May 2021 (Burma Library, local).
- Human Rights Watch, "ASEAN: Reject Myanmar Junta's Sham Elections" (23 Oct 2025) and "Myanmar: Elections a
  Fraudulent Claim for Credibility" (16 Nov 2025); Jurist; The Irrawaddy (search).
- UN Special Rapporteur Tom Andrews and UN High Commissioner Volker Türk on the 2025–26 polls (UN News, The Irrawaddy,
  Jurist; search); UN in Myanmar statement (The Star, Al Arabiya, 28 Dec 2025).
- AFP/France24, "'No chance' Myanmar polls will be free and fair: US official", 11 Jun 2022; The Irrawaddy, 30 Mar 2023
  (US and Germany); Reuters, Jan 2026 (State Department "monitoring") (search).
- ABC News, "The world's largest jade mines are fuelling Myanmar's civil war", 10 Nov 2026; The Irrawaddy, Hpakant
  reports 2026; Development Media Group, "Fighting in Hpakant halts jade mining" (search).
- HRW, "US: Burma Gem Ban Strengthened", 29 Jul 2008; PBS *Antiques Roadshow*, "Burmese Gems: Updated Sanctions"; GIA
  JADE Act FAQ (search).
- Historic Hansard, HC Deb 23 Aug 1887 vol 319 cc1520-1, "Burmah – The Jade Workings – Concessions to Chinese
  Merchants" (search).
- *Nature* news d41586-021-01740-2 (2021); Open Development Mekong repost (search).
- Rapaport, TheValue, Tatler Asia: Christie's Hong Kong, 26 May 2026 jadeite necklace HK$200.2m (search).

---

# Re-check after the final-pass fixes

Fact-checking agent · 26 Dec 2026 · input: `SCRIPT-DRAFT.md` at commit 4ef7fd9, its "Handoff… (re-check after the
final pass)" table, and `git diff 3b41231 4ef7fd9`. Only the changed lines were checked, against §B and §E above.

**Fixes B1–B17: all applied as specified ✅.** I read each changed line in the script itself, not only in the
handoff table:
- Documentary scenes 5, 12, 13, 33, 42, 49, 51, 64, 71, 78, 89, 92, 93a, 94 and 100: English, *say*, on-screen text,
  tags and source lines.
- Short 4 payoff; TikTok T3; hook C; alternate title 3; IG Reel line 11 (the narration block and its table); carousel
  slide 5; FB photo 6.
- No uses of "most valuable green stone" remain. The IG cover line also uses "world's finest jade" ✅.

**The deliberate deviations are accepted:**
- **Scene 83:** ထောက်ပံ့နိုင်ခဲ့မှာပါ ("would have been able to fund") keeps the hypothetical, closer to the English
  than my suggestion ✅.
- **Scene 13:** အများအပြားကို matches "much of it" better than my အများစုကို ✅.
- **Scene 100:** the reordered Burmese ("told Global Witness that this trade is Myanmar's 'big state secret'") keeps
  the speaker, the recipient and the phrase ✅.
- **Phrase breaks in 18, 20, 33, 78, 89, 93a and T3:** meaning unchanged ✅.
- **Scene 27:** "a market town on the road to China" (D2) ✅. Mogaung lies on the Hpakant–Bhamo–Yunnan route
  (bearing 119°).
- **The ATTRIBUTED tag (BLUEPRINT §5):** the definition is sound, and it is now used on scenes 49 and 89 ✅. The
  BLUEPRINT §1 government row has the corrected wording too ✅.

**Burmese flags E1–E5 and E7 are applied ✅:**
- E1 (scene 20 now says jadeite);
- E2 (scenes 30, 46 and 101: အများအပြား);
- E3 (scene 18 keeps "help explain");
- E4 (scene 83 hypothetical);
- E5 (scenes 70 and 92 use reported speech, with no quotation marks);
- E7 (ကုလသမဂ္ဂ လူ့အခွင့်အရေး အရာရှိတွေ; the owner still confirms the term).

**Mechanical re-run** (`python3 -I`, 163 subtitle cells):
- every ။ count equals the English sentence count;
- no brackets and no dashes in any subtitle;
- Latin letters appear only in the allowed names;
- every number matches, apart from the intended unit conversions (1700s = ၁၈ ရာစု; ၄ သိန်း / ၃ သိန်း; "two percent"
  written out in the English).

The only bracket and dash hits are in the pronunciation and handoff tables, which are not subtitles.

**One on-screen wording correction, not blocking.** The quote-card notes in scenes 70 and 92 say "translated from
English report" on a card that shows the English quote, which reads oddly. Suggested:
- **Scene 70:** "Reported remark, translated (English as published by The Irrawaddy and the BBC)". The minister
  spoke Burmese, so the English quote is the translation.
- **Scene 92:** "As reported in English by The Irrawaddy, 5 Apr 2022". The Burmese subtitle is a translation of this
  English report.

The Creative Director or Production can carry this into `VISUALS.md`. It is not a claim and not narration.

**Still open (unchanged from §D3):**
- re-check scenes 93 and 93a and the MGE sanctions status in the week of script lock;
- the §H items left to the Creative Director and the owner (Hansard text verbatim, scene 54 source line, scene 69
  citation).

**Verdict: PASS.** No ❌ remains, and no ⚠️ claim is left in the narration without a hedge. The script can go into
`make_episode.py`, subject to the script-lock re-check above.
