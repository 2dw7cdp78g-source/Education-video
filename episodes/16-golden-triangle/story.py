"""Episode 16, THE GOLDEN TRIANGLE: DRAFT scene skeleton (Storytelling agent, 27 Dec 2026).

A placeholder for the Creative Director, not a visual plan. Every scene is a plain text card that shows the
on-screen title from SCRIPT-DRAFT.md, with its evidence tag and source line, so the order, the tags and the
timing can be checked before VISUALS.md exists. The rough visual note for each scene is kept as a comment.
The Creative Director replaces these cards with photos, maps and illustrations (see SCRIPT-DRAFT.md and
FACTCHECK.md section 5 for the approved images).

Narration, spoken forms and Burmese come from lines.py; nothing here changes a spoken word.
"""
from lines import LINES


def L(n, **kw):
    """One narration line from lines.py, with its hand-broken Burmese phrases."""
    en, say, my = LINES[n]
    d = {"en": en, "my": " ".join(my.replace("|", " ").split()), "my_split": my}
    if say:
        d["say"] = say
    d.update(kw)
    return d


def card(text, lines, **kw):
    d = {"type": "story", "items": [{"big": text}], "lines": lines}
    d.update(kw)
    return d


SCENES = [
    # ---------------------------------------------------------------- Cold open: the global question
    # 1: Black, then a slow fade up on the river panorama (Golden Triangle 2.jpg, Douglas Perkins, CC BY 4.0, 2014). No place names, no labels. The owner's hoo…
    card('Not created by *criminals* alone?', [L('1', source="Owner's hook · thesis C4")], chapter_label='the global question'),
    # 2: Same panorama, slow left-to-right pan. Three small unlabelled dots appear on the three banks (names held to Chapter 1).
    card('*3* countries · 1 river', [L('2', evidence='ESTABLISHED', source='G01')]),
    # 3: Golden Triangle Buddha.jpg (public domain, 2003), then 'Opium-related items' img 01 (Chainwit., CC BY 4.0), caption "Bronze weights, often called 'opi…
    card('A museum about a *drug*', [L('3', evidence='ESTABLISHED', source='G09')]),
    # 4: Golden Triangle Special Economic Zone 1.jpg (Slleong, CC0, 2019): skyline from the Thai bank. Caption: place and year only, no allegation.
    card('Across the *water*', [L('4', evidence='ESTABLISHED', source='G10')]),
    # 5: Animated relief map of the hills (no place names yet); soft green dots spread across them. No poppy photo (no licensed photo of a Shan State field exi…
    card('Spreading *again*', [L('5', evidence='ESTIMATE', source='M07 (cultivation +9% in 2026)')]),
    # 6: Title card THE GOLDEN TRIANGLE over the panorama. On "drug empire", the word EMPIRE appears in quotation marks. Cut to black: "Who *built* it?" One se…
    card('Who *built* it?', [L('6', source='Main loop · C4', pause=1.0)]),
    # ---------------------------------------------------------------- Promise
    # 7: Four-panel strip builds, one per phrase: Patna lithograph (c. 1850) → stick-figure soldiers on a hill path (label 'Illustration') → Air America cap (C…
    card('One crop · four *stops*', [L('7', source='Structure of Chapters 2–5')], chapter_label='Promise'),
    # 8: The words GOLDEN TRIANGLE in large type; the word GOLDEN flickers to a question mark.
    card('Even the *name*', [L('8', source='G03–G06 (held to Chapter 4)')]),
    # 9: Blurred document card "19__ · ???" with the chip COMING UP. Paper-rustle effect.
    card('One *decision*', [L('9', source='K23 (held to the reveal)')]),
    # ---------------------------------------------------------------- Chapter 1: Three countries, one river
    # 10: Chapter card. Globe turning to Southeast Asia.
    card('1 · Three countries, one *river*', [L('10')], chapter_label='Three countries, one river'),
    # 11: LOCATOR MAP (first mention of every place): Southeast Asia → the tripoint. Myanmar, Laos and Thailand labelled; the Mekong traced in light blue; pin a…
    card('Where *three* countries meet', [L('11', evidence='ESTABLISHED', source='G01, G02')]),
    # 12: Map pulls out: Myanmar highlighted between India, China and Thailand.
    card('Myanmar (Burma)', [L('12', evidence='ESTABLISHED', source='BLUEPRINT §1 first mention')]),
    # 13: Map zooms in: Shan State shaded; the China, Laos and Thailand borders traced one by one.
    card('Shan *State*', [L('13', evidence='ESTABLISHED', source='RESEARCH first-mention table (W-SHAN)')]),
    # 14: CIA map 'Major illicit opium cultivation areas and trafficking routes, 1989' (Library of Congress, public domain), slow push-in on Southeast Asia, dat…
    card('Opium · *heroin*', [L('14', evidence='ESTABLISHED', source='P02, M04 · RESEARCH first-mention table')]),
    # 15: Text card only: "methamphetamine · a synthetic stimulant · sold as pills or crystals". No seizure photos, no drug images. Source line: UNODC (via CNN,…
    card('And now *methamphetamine*', [L('15', evidence='ATTRIBUTED', source='M10, M11, M12')]),
    # 16: GOLDEN TRIANGLE in type; GOLDEN glints. Claim card: "Popular claim: named after gold paid for opium", tag DISPUTED, note "we test this in Chapter 4".
    card('Paid in *gold*?', [L('16', evidence='DISPUTED', source='G06, C1 (opens the name loop)')]),
    # 17: Map drifts back in time: the Britannica map of Siam and the Shan States fades in (public domain), caption "Britannica map, 1890s".
    card('When opium was *legal*', [L('17', evidence='ESTABLISHED', source='H01 (loop to Chapter 2)')]),
    # ---------------------------------------------------------------- Chapter 2: When opium was legal
    # 18: Chapter card, then the Patna lithograph 'A busy stacking room in the opium factory at Patna' (after W.S. Sherwill, c. 1850, Wellcome, public domain), …
    card('2 · When opium was *legal*', [L('18', evidence='ESTABLISHED', source='H04')], chapter_label='When opium was legal'),
    # 19: Animated map: India → China shipping arrow; Hong Kong pin. Date card "Treaty of Nanjing · 29 Aug 1842 · Hong Kong ceded to Britain".
    card('The Opium *War*', [L('19', evidence='ESTABLISHED', source='H04')]),
    # 20: Map of Southeast Asia c. 1900 (redrawn from the Britannica map): each colony gets a small "opium monopoly" stamp.
    card('Sold by the *state*', [L('20', evidence='ESTABLISHED', source='H01 · FC H01 wording')]),
    # 21: Siam on the Britannica map, label "Siam (today Thailand)". Text card "early 1850s · royal opium franchise". Source line: Tarling, Journal of the Siam …
    card('Siam: a royal *franchise*', [L('21', evidence='ESTABLISHED', source='H02 as corrected · FC fix 14')]),
    # 22: French Indochina shaded, Laos outlined. Pie graphic: one quarter. Source line: Bulletin de la Société des Études Indochinoises (budget figures, 1902–0…
    card('About *¼* of the budget', [L('22', evidence='ESTABLISHED', source='H07 as corrected · FC fix 7')]),
    # 23: 'Ministers of Shan saopha.jpg' (J.G. Scott, 1906, public domain), caption "Ministers of a Shan chief (saopha), 1906". Slow drift; not held over 5 s.
    card('The Shan *princes*', [L('23', evidence='ESTABLISHED', source='H08')]),
    # 24: Small number card "≈ 30 tons a year · before 1939", tag ESTIMATE, source line "Lintner 2000 (one estimate)".
    card('≈ *30* tons a year', [L('24', evidence='ESTIMATE', source='H09')]),
    # 25: The 30-ton card shrinks to a dot. Sound: distant footsteps.
    card('Then came an *army*', [L('25', source='(loop to Chapter 3)')]),
    # ---------------------------------------------------------------- Chapter 3: The lost army
    # 26: Chapter card. Text card "Kuomintang (KMT) · China's Nationalist party · lost the civil war, 1949". Map of China, then Yunnan in the south-west.
    card('3 · The lost *army*', [L('26', evidence='ESTABLISHED', source='K01 · FC fix 30')], chapter_label='The lost army'),
    # 27: Animated map (base: US Army Map Service Kengtung sheet, public domain): a line of small soldier icons crosses from Yunnan into Shan State. Date "Dec 1…
    card('Across the *border*', [L('27', evidence='ESTABLISHED', source='K01')]),
    # 28: Date chip "independent since 4 Jan 1948". Map pins Tachileik (1950) and Mong Hsat (labels only, not narrated); a small runway icon at Mong Hsat.
    card('A base in the *hills*', [L('28', evidence='ESTABLISHED', source='K02 · RESEARCH timeline (4 Jan 1948)')]),
    # 29: Black frame, the question in type.
    card('Who *supplied* them?', [L('29', source='(small loop)')]),
    # 30: Map: dashed air route Thailand → Mong Hsat; small parachute icons (motion graphic, not a reconstruction of real drops). Source line: P.D. Scott, 'Oper…
    card('A *secret* airlift', [L('30', evidence='ESTABLISHED', source='K05 · FC fix 8')]),
    # 31: Wider map: arrows from Shan State into Yunnan, which push in and bounce back (no count, no force size); Korea highlighted in the north-east with "Kore…
    card('A second *front*', [L('31', evidence='ESTABLISHED', source='K06 · FC fix 15 · K04')]),
    # 32: Stick-figure mule caravan on a hill path, burned-in label "Illustration" (no faces, no drug handling). Then a bar rises from the 30-ton dot with no nu…
    card('A war paid in *opium*', [L('32', evidence='ATTRIBUTED · ESTIMATE · DISPUTED (size)', source='K07, C3 · FC K07 wording')]),
    # 33: Quote card, word for word, with the words before it in small type ("...an army must have guns, and to buy guns you must have money"). Source line: "Ge…
    card('"The only money is *opium*"', [L('33', evidence='ESTABLISHED (quote, attributed)', source='K09')]),
    # 34: Typeset card (RBS typesetting, labelled as such): "Complaint by the Union of Burma regarding aggression against it by the Government of the Republic o…
    card('*59* – 0 – 1', [L('34', evidence='ESTABLISHED', source='K11, K12 · FC §1')]),
    # 35: The "1" lights up: "Republic of China (Taiwan)". Source line: FRUS 1952–54, vol. XII, doc. 68.
    card('The one *abstention*', [L('35', evidence='ESTABLISHED', source='FC §1 (UN vote record; FRUS doc. 68)')]),
    # 36: Map: arrow Bangkok → Taiwan; most of the soldier icons stay in the hills. No figure for those who stayed (FACTCHECK K13). Small chip: "1961: about 4,0…
    card('Thousands *stayed*', [L('36', evidence='ESTABLISHED', source='K13, K15')]),
    # 37: Text card with both names and their works: McCoy, The Politics of Heroin (1972; 2003) · Lintner, The Golden Triangle Opium Trade (2000). Tag ATTRIBUTE…
    card('A *foreign* army', [L('37', evidence='ATTRIBUTED', source='FC fix 18, F4 · K07')]),
    # 38: The dashed air route from Thailand returns and pulses.
    card('Supplied in *secret*', [L('38', evidence='ESTABLISHED', source='K05')]),
    # 39: Soldier icons fade; the caravan paths stay lit.
    card('Why did it *outlast* them?', [L('39', source='(carried to Chapters 4–5)')]),
    # ---------------------------------------------------------------- Chapter 4: A secret war, and a name
    # 40: Chapter card. Map with Laos highlighted. Then 'Air America Cap' (CIA, Flickr, public domain), caption "Air America cap · CIA Museum collection". Slow …
    card('4 · A secret war, and a *name*', [L('40', evidence='ESTABLISHED', source='K27')], chapter_label='A secret war, and a name'),
    # 41: Three-row evidence board appears; row 1 fills: "DOCUMENTED · the CIA armed and supplied the KMT and an army in Laos · some allies traded opium".
    card('Documented', [L('41', evidence='ESTABLISHED', source='FC fix 20 (documented)')]),
    # 42: Row 2 fills: "DISPUTED · did US personnel knowingly carry drugs?"
    card('Did they *know*?', [L('42', evidence='DISPUTED', source='FC fix 20 (contested) · C2')]),
    # 43: Quote card, left side. Source line: "Alfred McCoy, The Politics of Heroin (2003), p.385".
    card("One historian's *view*", [L('43', evidence='DISPUTED (one view)', source='K27')]),
    # 44: Quote card, right side, facing the first. Source line: "William M. Leary, Studies in Intelligence (the CIA's journal), 1999 · quoting Joseph Westermey…
    card('Another *view*', [L('44', evidence='DISPUTED (other view)', source='K27')]),
    # 45: Text card "CIA Inspector General, 1972 · 'nothing to substantiate'", tag ATTRIBUTED (the agency's own finding). Source line: CIA Reading Room.
    card("The CIA's own *inquiry*", [L('45', evidence='ATTRIBUTED', source='K28 · FC fix 20')]),
    # 46: Row 3 fills: "NO RELIABLE EVIDENCE · that the CIA ran the trade". Then row 1 glows again.
    card('What the record *shows*', [L('46', evidence='ESTABLISHED (support) · no reliable evidence (ran the trade)', source='C2 · FC fix 20')]),
    # 47: 'Marshall Green.png' (US Government, 1965, public domain), small, in a frame. Caption "Marshall Green, US Assistant Secretary of State for East Asian …
    card('July *1971*', [L('47', evidence='ESTABLISHED', source='G03, G04 · FC fix 9')]),
    # 48: Map: a triangle drawn over the tripoint; China's border dims. Source line: Lintner, GIJN, 2022. Tag ATTRIBUTED.
    card('Not grown in *China*', [L('48', evidence='ATTRIBUTED', source='G05')]),
    # 49: Date card "15 July 1971 · Nixon announces his visit to China". Text only.
    card('15 July 1971', [L('49', evidence='ESTABLISHED', source='G05 · FC G05')]),
    # 50: The Chapter 1 claim card returns. Two dated cards side by side: "2000: 'hence the area's nickname'" and "2022: 'not how and why the area got its name'…
    card('The writer *corrected* it', [L('50', evidence='DISPUTED', source='G06 · FC fix 10')]),
    # 51: GOLDEN TRIANGLE type settles over the 1989 CIA map. Tag OPINION.
    card('A Cold War *name*', [L('51', evidence='OPINION', source='Our reading of G03–G06')]),
    # ---------------------------------------------------------------- Chapter 5: A state at war with itself
    # 52: Chapter card. Map of Myanmar with Shan State.
    card('5 · A state at war with *itself*', [L('52', source='K18')], chapter_label='A state at war with itself'),
    # 53: Date card; the 1906 Shan ministers photo returns briefly, dimmed, caption "Ministers of a Shan chief, 1906".
    card('1959', [L('53', evidence='ESTABLISHED', source='K18')]),
    # 54: Date card "2 March 1962 · army coup". Text card "the Burmese Way to Socialism". Shop-shutter icon, then arrows to the borders ("black market"). Option…
    card('1962 · the *coup*', [L('54', evidence='ESTABLISHED', source='K18, K19')]),
    # 55: Map: the Communist Party of Burma base area shaded along the Yunnan border, label "backed by China from 1968 into the late 1970s". Other rebel areas p…
    card('China arms the *communists*', [L('55', evidence='ESTABLISHED', source='K24 · FC fix 30')]),
    # 56: Two empty name frames (no photos: the 'Khun Sa 1974' image is rejected, FACTCHECK §5).
    card('Two famous *names*', [L('56', evidence='ESTABLISHED', source='D01, D04')]),
    # 57: Name frame 1 fills with text only: "Khun Sa (1934–2007)". Animated map: caravan route from Shan State across the Mekong into Laos. No battle reconstru…
    card('Khun Sa (1934–2007)', [L('57', evidence='ESTABLISHED', source='K25, D01')]),
    # 58: Map only: two arrow groups meet; a third symbol closes over both. Chips: "a Shan opium caravan" · "Chinese Nationalist remnants" · "Royal Lao Army" (t…
    card('Both sides *bombed*', [L('58', evidence='ESTABLISHED', source='K25')]),
    # 59: Stamp on frame 1: "1969 · arrested · charge: treason" and a struck-through "drug trafficking".
    card('Charge: *treason*', [L('59', evidence='ESTABLISHED', source='D01')]),
    # 60: Frame 2: "Lo Hsing Han (died 2013)" (no birth year, FACTCHECK fix 27). Stamp "1973 · arrested · charge: insurrection", struck-through "drugs".
    card('Charge: *insurrection*', [L('60', evidence='ESTABLISHED', source='D04')]),
    # 61: Both struck-through stamps side by side. Black frame, the question in type.
    card('Why *not* drugs?', [L('61', source='(reveal set-up)')]),
    # 62: Music drops to a single low note. The blurred "19__ · ???" card from the promise returns.
    card('The *decision*', [L('62', source='(reveal set-up)')]),
    # 63: THE REVEAL. The card unblurs: "1963 · Ka Kwe Ye ('defence') militias · may use government roads and towns · in return: fight the rebels" (an RBS summa…
    card('THE REVEAL · 1963', [L('63', evidence='ESTABLISHED', source='K23')]),
    # 64: Timeline bar 1963 → 1973 fills; stamp "disbanded 1973".
    card('1963–1973', [L('64', evidence='ESTABLISHED', source='K23')]),
    # 65: Both name frames gain the same badge: "began as a government militia commander". Tags: ESTABLISHED, then OPINION on the second sentence.
    card('Government *commanders*', [L('65', evidence='ESTABLISHED · OPINION (second sentence)', source='D01, D04, K23')]),
    # 66: '1985 at Mae Sai-Tachileik Bridge. Spielvogel Archiv.jpg' (CC BY-SA 3.0), caption "Thai–Burmese border bridge, 1985 (date as given by the photographer…
    card('Never *extradited*', [L('66', evidence='ESTABLISHED', source='D01, D02 as corrected · FC fix 5')]),
    # 67: "Who gets paid" chain, stick-figure style, labelled "Illustration": refiners (Bangkok · Hong Kong · Taiwan) → protection payments → an armed group. No…
    card('Not the whole *system*', [L('67', evidence='ATTRIBUTED', source='D03 · C4')]),
    # ---------------------------------------------------------------- Chapter 6: Ceasefires and pills
    # 68: Chapter card.
    card('6 · Ceasefires and *pills*', [L('68', source='(small loop)')], chapter_label='Ceasefires and pills'),
    # 69: Date card "1988 · uprising crushed" (no crackdown images). Then the 1968–89 base area breaks into four pieces (labels on screen only: UWSA, MNDAA, NDA…
    card('April 1989 · the *split*', [L('69', evidence='ESTABLISHED', source='P03, P05')]),
    # 70: Text card with the quoted words highlighted; source line "Lintner 2000, pp.16–17". The same pattern is described by Meehan (2011) and Crisis Group (20…
    card('"Any kind of *business*"', [L('70', evidence='ATTRIBUTED', source='P04')]),
    # 71: Relief map of the Shan hills, with US estimates as a bar chart: 836 t (1987) → 2,340 t (1995), tag ESTIMATE, source line "US State Department INCSR, v…
    card('That meant *opium*', [L('71', evidence='ATTRIBUTED', source='P04 · P01 (on screen)')]),
    # 72: World map (the 1989 CIA map): Golden Triangle and Golden Crescent areas glow; a half-filled circle "> 50% · Southeast Asia · 1990". Source line: UNODC…
    card('More than *half*', [L('72', evidence='ESTIMATE', source='P02 · FC fix 22')]),
    # 73: Date chips "opium smoking banned 1958–59". Then 'Maejantai Chiang Rai province 02/04/05.JPG' (Takeaway, CC BY-SA 3.0, 2011): coffee drying, nursery, r…
    card('Coffee instead of *poppy*', [L('73', evidence='ESTABLISHED', source='H15, L02, L03, F7 · FC fix 17')]),
    # 74: Map: an arrow slides from northern Thailand across the border into Shan State.
    card('It moved *next door*', [L('74', evidence='ESTABLISHED', source='C8 · FC fix 17')]),
    # 75: Share bars: about one-third (1998) → about 5% (2007), source line UNODC via TNI 2008. Then a wide valley ('Maejantai Chiang Rai province 06.JPG', no p…
    card('Down to *≈ 5%*', [L('75', evidence='ESTIMATE', source='P02 (P12 on screen)')]),
    # 76: Two blocks: a small "formal economy" block beside a much larger "methamphetamine business" block (schematic, no numbers). Text only: no labs, no drugs…
    card('"Dwarfs" the *economy*', [L('76', evidence='ATTRIBUTED', source='M11, P14')]),
    # 77: Date card "1 February 2021 · coup". Map of Myanmar.
    card('1 February *2021*', [L('77', evidence='ESTABLISHED', source='BLUEPRINT §1 first mention')]),
    # 78: Chart (redrawn by RBS from UNODC): area 30,200 → 40,100 ha; production 423 → 790 t. Tag ESTIMATE. Then the quote card, tag ATTRIBUTED, source line "Je…
    card('+33% · nearly *×2*', [L('78', evidence='ESTIMATE · ATTRIBUTED', source='M02')]),
    # 79: Chart: Myanmar and Afghanistan production lines, 2021–2025, crossing in 2023 (1,080 t against about 330 t). Source line: UNODC World Drug Report 2026.
    card('Largest, *2023–2025*', [L('79', evidence="ESTABLISHED (UNODC's assessment)", source='M04, M08 · FC fix 3')]),
    # 80: Two pairs of bars: area (Myanmar 58,100 ha, Afghanistan just over 43,000 ha) and production (Myanmar about 980 t, Afghanistan about 1,466 t). Tag ESTI…
    card('2026: a *split* picture', [L('80', evidence='ESTIMATE', source='M07, M09 · FC fixes 1 and 3')]),
    # 81: Bar chart of seizures: 171.5 t (2021) · 236 t (2024) · 349 t (2025). Label "seized", never "produced". Source line: UNODC, Synthetic Drugs in East and…
    card('*349* tonnes seized', [L('81', evidence='ESTABLISHED', source='M13 · FC fix 24')]),
    # 82: 'Kapok Star Hotel - view of building.jpg' (Millethills, CC0, 2024), building only, caption "Casino building, Golden Triangle Special Economic Zone, La…
    card('A *99-year* lease', [L('82', evidence='ESTABLISHED', source='G10 · owner default 2')]),
    # 83: Two cards in the same beat: "30 Jan 2018 · US Treasury sanctions · an official allegation, not a court finding" and "The company denies the allegation…
    card('Sanctioned · *denied*', [L('83', evidence='ATTRIBUTED (official allegation; denied)', source='L05 · FC §4 · owner default 2 · L07 (chip)')]),
    # 84: Montage of three earlier visuals, one per second: 1989 CIA map → seizure chart → casino skyline.
    card('It *adapted*', [L('84', source='Summary of Chapter 6')]),
    # ---------------------------------------------------------------- Chapter 7: Who built it?
    # 85: Chapter card over the panorama from scene 1. Type: NOT ONE CARTEL. NOT ONE KINGPIN.
    card('7 · Who *built* it?', [L('85', evidence='ESTABLISHED (pattern)', source='C4')], chapter_label='Who built it?'),
    # 86: The "who gets paid" chain from Chapter 5 grows into a full system map, labelled "Illustration": seven icons in a ring, joined by lines, no single cent…
    card('A *system*', [L('86', evidence='ESTABLISHED (pattern)', source="C4 · owner's rule")]),
    # 87: Three quick cards, each with its date and earlier visual: Patna lithograph (1800s) · air-route map (1951) · the 1963 reveal card.
    card('Taxed · armed · *allowed*', [L('87', evidence='ESTABLISHED (recap)', source='H01, K05, K07, K23')]),
    # 88: System map: the money lines thicken towards armed groups, traders and financiers; the farmer icon's line stays thin. No farmer faces; no ethnic group …
    card('Who got *paid*?', [L('88', evidence='ATTRIBUTED', source='U06, U01')]),
    # 89: Quote card "a poverty economy" (Jeremy Douglas, UNODC, via VOA, May 2021). Then four icons: food · medicine · debt · conflict. Source line: UNODC Myan…
    card('"A poverty *economy*"', [L('89', evidence='ATTRIBUTED', source='M03, M07 (drivers) · FC fix 16')]),
    # 90: The word EMPIRE from scene 6 returns in quotation marks, then unfolds into the system map. Tag OPINION. A callback to the hook's own words.
    card('"Empire" = an *economy*', [L('90', evidence='OPINION', source='C4 · owner default 1')]),
    # 91: Globe pulls out from the tripoint: thin lines to Washington, Beijing, Taipei, Bangkok, London and Paris (the capitals whose decisions appear in this f…
    card('Why it *matters*', [L('91', evidence='OPINION', source="RESEARCH 'Why people everywhere should care'")]),
    # 92: THE LINE TO REMEMBER, large type over the panorama (the same photo, colour-graded only). Silence after the line.
    card('An empire without an *emperor*', [L('92', evidence='OPINION', source='Summary of the film (C4)', pause=1.0)]),
    # 93: Comment prompt card: "Can a war economy end while the war goes on?"
    card('Can it *end*?', [L('93', source='(open question)')]),
    # 94: Split screen: left, the episode 15 jade image (jadeite vase, British Museum, CC0); right, the 1989 CIA map. Source line: Lintner 2000, p.9.
    card('Jade · *opium*', [L('94', evidence='ATTRIBUTED', source='K21 · series bridge to episode 15')]),
    # 95: End screen: episode 15, "The Price of Green" · playlist "Myanmar and the World" · RBS logo.
    card('Next: *The Price of Green*', [L('95', evidence='OPINION (first sentence)', source='Series link (episodes/15-price-of-green)')]),
]
