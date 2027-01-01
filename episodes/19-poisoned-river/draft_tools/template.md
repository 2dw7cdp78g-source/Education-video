# Script draft: THE POISONED RIVER (episode 19)

Storytelling agent (`rbs-storytelling`) · 31 Dec 2026 · inputs: `BRIEF.md` (the owner's brief and 31 Dec photo decisions),
`RESEARCH.md`, `FACTCHECK.md` (research-stage verdict FAIL with 23 fixes; FACTCHECK overrides RESEARCH), `docs/BLUEPRINT.md`,
`docs/BRAND.md`, `docs/FORMAT.md`, `docs/ENGINE.md`, `analytics/LEARNINGS.md`, `GLOSSARY.md`,
`research/shorts-ideas/FORMULA.md`. House style and tooling: episode 18.

**Status: Owner approved 1 Jan 2027 ("Yes": all defaults kept, including subtitle, opening, Burmese terms, MEASURED tag, thumbnail WHOSE ARSENIC?; news photos credited "Photo via <site>"; dusk aerial left out). Script-stage fixes S1–S15 applied; changed lines re-checked: PASS (31 Dec 2026).** The
script-stage fixes (FACTCHECK "Script stage (31 Dec 2026)") are listed in "Script-stage fixes applied", with the changed
scene and line ids. All 23 research-stage fixes are applied or deliberately left out, as listed in "FACTCHECK fixes applied". `lines.py` matches this file line for line
({{NDOC}} documentary entries and {{NSHORT}} Short entries). Both files are generated from one source
(`draft_tools/data_doc.py`, `draft_tools/data_shorts.py`) by `draft_tools/build.py`, after `draft_tools/check.py --events`
has checked them. `VISUALS.md`, `story.py`, `make_episode.py` and the Shorts folder `episodes/shorts-14-poisoned-river/`
are not written: they come after the owner approves this draft.

## In ten lines

1. **The question:** what happens when mining for the minerals the world needs is linked to arsenic, a poison, in the water
   flowing toward your home? And who is responsible when the poison crosses a border (scene {{N:HOOKQ}}, scene {{N:TAPS+5}})?
2. **Global first:** scene 1 says "Millions of people in Southeast Asia depend on rivers that begin in another country."
   No Myanmar term in the first sentence. "Myanmar, also called Burma" first appears in scene {{N:TAPS}} ({{T:TAPS}}), with
   a quick locator; the BLUEPRINT locator line is scene {{N:MYLOC}} ({{T:MYLOC}}).
3. **The most striking facts come first, the answer last:** the taps turned off in 14 villages, about 30 times the
   limit, 20,000+ households, 33 suspected sites and Myanmar's denial are all in the first 45 seconds. The cold open
   ends on a sealed tease (scene {{N:TEASE}}, {{T11:TEASE}} at 1.11): "Thai researchers traced the arsenic's chemical
   fingerprints. What they found was not the story most people had heard."
4. **Owner's rule, made visible:** every factual line carries one of the film's three on-screen tags, introduced in the
   promise (scene {{N:PROMISE}}): **MEASURED** (who tested, where, when, value against limit), **ATTRIBUTED** (suspected,
   said by a named source) and **UNCERTAIN** (nobody knows yet), plus DISPUTED, ESTIMATE and OPINION where they apply.
   Chapter 8 opens with the "what we know / what is suspected / what nobody knows yet" beat (scenes
   {{N:KNOW}}–{{N:UNKNOWN}}). The film never says every mine poisons every river, and names no company or person as a
   polluter.
5. **Reveal:** scene {{N:REVEAL}}, at **{{T:REVEAL}} of {{TOT10}} at speed 1.0 ({{P:REVEAL}}%)**, about {{T11:REVEAL}} at
   1.11. The latest chemical fingerprints matched gold or sulphide-ore mining to the larger share of the extra arsenic in
   **both** rivers: about two-thirds in the Sai, about half or more in the Kok. Attributed, model estimates, for areas
   upstream, not single mines. Never "two rivers, two poisons" (fix 1).
6. **Twist:** Thailand was part of the chain (scenes {{N:TWIST}}–{{N:IMPORTER}}): four leaching chemicals left Thai border
   districts without special controls until 30 November 2026, and more than 50 Thai-registered firms import
   minerals from Myanmar. The minerals Mongabay named were others (tin, tungsten, antimony), not rare earths or gold,
   and are not shown to come from the Kok or Sai mines (S6).
7. **Ending:** 1941 Trail Smelter (scenes {{N:TRAIL}}–{{N:TRAIL+1}}) and 1972 Stockholm (scene {{N:STOCKHOLM}}) are separate
   sentences and separate cards; then OPINION "what happens when the mines sit in areas the state does not fully
   control?"; the line to remember; the owner's bigger question; the CTA; watch next.
8. **Length:** **{{WORDS}} words** ({{SPOKEN}} as spoken), {{NDOC}} scenes, a cold open, a promise and the owner's 8
   chapters in order: **{{TOT10}} at speed 1.0, {{TOT110}} at 1.10, {{TOT111}} at 1.11, {{TOT112}} at 1.12.**
9. **Three Shorts** (45–75 s at voice speed 1.13; for `episodes/shorts-14-poisoned-river/`):
   - "{{S1T}}": {{S1A}}–{{S1B}} s;
   - "{{S2T}}": {{S2A}}–{{S2B}} s;
   - "{{S3T}}": {{S3A}}–{{S3B}} s (gives away the reveal: post after the documentary).
   Each ends on a question and the CTA "Subscribe for more untold stories from Southeast Asia", with episode 18's Burmese
   CTA line. Times are at voice speed 1.13–1.10.
10. **Photos:** only the owner's photos, with "Example image" labels where the place is not confirmed, light face blur,
    and no stock photos. The dusk aerial (on hold) and the RFA open pit (probably Hpakant jade) are not used. The Kachin
    mine appears once, in Chapter 6, captioned as the owner asked, far from the Kok and Sai maps.

---

## Defaults, owner may change

These follow the brief and the fact-check. Each can be reversed with one line from the owner.

| # | Default | Where it shows |
|---|---|---|
| 1 | **Subtitle: "How Mines in Myanmar Are Linked to Arsenic in Thailand's Rivers"** (fix 15, F03). The owner's original, "How Myanmar's Mining Industry Is Contaminating Thailand's Water", is listed as an option; the fact-check marks it ⚠️, because Thailand attributes the pollution, Myanmar disputes it, the MRC finds "no confirmed evidence" of a link to a specific country, and the fingerprints are area models. Working title stays **THE POISONED RIVER**. | Title, thumbnail, description |
| 2 | **Hook: the fact-check's "Opening question" (FACTCHECK §6), word for word.** The owner's "rivers they never knew were connected to a war" is softened (F01). A version that keeps the war is ready (hook A2 below). | Scenes 1–2 |
| 3 | **Evidence tags on screen: MEASURED, ATTRIBUTED, UNCERTAIN** (owner's rule), plus BLUEPRINT's DISPUTED, ESTIMATE and OPINION. MEASURED is not a BLUEPRINT tag: it is a sub-type of ESTABLISHED for test results, and says so in the description's evidence-label note. If the owner prefers BLUEPRINT's tags only, MEASURED becomes "ESTABLISHED · test result". | Every factual scene |
| 4 | **The lead researcher is named on screen only** ("Tanapon Phenrat, Thailand Science Research and Innovation"), not in narration ("the same lead researcher's team"). | Scene {{N:LOOKED}} |
| 5 | **The shared-control claim is the Shan human rights group's** (the Shan Human Rights Foundation, named on screen), and the Wa line is Reuters' (four sources). No company is named (F18). | Scenes {{N:WA}}–{{N:WA2}} |
| 6 | **Myanmar's head of state** gets the BLUEPRINT current-government first mention, word for word from episode 18 (line 74) (fix 18). Re-check at lock. | Scenes {{N:COUP}}–{{N:PRES}} |
| 7 | **Burmese terms:** episode 18's အာဆင်းနစ် (arsenic), episode 12's ရှားပါးမြေသတ္တု (rare earths), river and Thai place names in Latin letters (fix 19). Alternatives are listed in "Terms for owner approval". | Every Burmese line |
| 8 | **Two Chapter 5 lines are kept, attributed:** the chilli farmer (scene {{N:FARMER}}) and the march (scene {{N:MARCH}}). The script-stage fact-check has since verified both ("Keep both"; the farmer's source is Reuters, 1 Dec 2026). Both are still in "Optional cuts" if the owner prefers to drop them. | Chapter 5 |
| 9 | **Posting order.** Shorts 1 and 2 can go out any time. Short 3, carousel slide 6 and the full Facebook post go after the documentary, because they give away the reveal. | Shorts, carousel, FB |
| 10 | **Cut for length (on screen only, or out):** the November halt request at Tachileik (on screen, scene {{N:MYTESTS}}), the 6,269 people screened (on screen, scene {{N:URINE}}), bottled water (H04), heavy rare earths explained, "the chain runs through many hands". | Chapters 5, 7, 8 |

---

| | |
|---|---|
| Documentary narration | **{{WORDS}} words**; **{{SPOKEN}} words** with years and numbers counted as spoken. |
| Estimated runtime | **{{TOT10}}** at 2.5 words/s (speed 1.0) · **{{TOT110}} at voice speed 1.10** · **{{TOT111}} at 1.11** · **{{TOT112}} at 1.12** · {{TOT113}} at 1.13. No planned silences are counted; the reveal (scene {{N:REVEAL}}) asks for a one-beat pause. Production confirms after the voice render. |
| Sentences | {{NSENT}}; average **{{AVG}} words**; longest {{MAX}}. No sentence is over 30 words. |
| Tease | Scene {{N:TEASE}}, {{T:TEASE}} (speed 1.0), about {{T11:TEASE}} at 1.11: inside the first minute, as asked. |
| Main reveal | Scene {{N:REVEAL}}, at **{{T:REVEAL}} (speed 1.0) = {{P:REVEAL}}%**, about {{T11:REVEAL}} at 1.11 |
| Other turns | The Sai at 25–30× (scene {{N:SAI}}, {{P:SAI}}%); the natural-arsenic caveat (scene {{N:NATURAL}}, {{P:NATURAL}}%); the MRC's "no confirmed evidence" (scene {{N:MRC26}}, {{P:MRC26}}%); the twist (scene {{N:TWIST}}, {{P:TWIST}}%) |
| First Myanmar term | None in scene 1 or 2. "Myanmar, also called Burma" is in scene {{N:TAPS}} ({{T:TAPS}}), with a quick locator on screen; the BLUEPRINT locator line is scene {{N:MYLOC}}. Shan State is explained in scene {{N:SHAN}}; Kachin State in scene {{N:KACHIN}}; the United Wa State Army in scene {{N:UWSA}}. |
| Series | Myanmar and the World. The end screen points to episode 18 ("Who Controls the Mekong?"), the river these three flow into. |
| Burmese | Every narrated line: {{NDOC}} documentary lines and {{NSHORT}} Short lines. **{{PHR}} subtitle phrases ({{DOCPH}} documentary, {{SHPH}} Shorts); {{MYW}} space-separated Burmese words in the documentary.** The widest phrase is **{{WIDEPX}} px** ("{{WIDE}}"). Every phrase is within 2,000 px, measured with PIL at 125 px Noto Sans Myanmar Bold; Latin runs with Inter Bold at 125 px. The ။ count matches the English sentence count on every line. No brackets, no dashes, no English parentheticals. ကျွန်တော်တို့ is used for first person. |
| Burmese timing | Simulated with the pipeline's own `_timed_my` and `_balance_cross` (`check.py --events`). Documentary, episode 18's settings (chunk 30, min 2.0 s, pack 1,600 px, scale 1.6) at 1.10–1.12: **median about 2.6 s, shortest about 1.6 s, none under 1.5 s**, the same as episode 18 (2.61–2.66 s). Shorts, shorts-13's settings (chunk 22, min 2.0 s, cap 50, pack 950 px, scale 2.3) at 1.13: **median 2.0 s each; none under 1.5 s** (shortest 1.51–1.63 s; episode 18's Shorts had 0–2 under 1.5 s). |
| Shorts Burmese | Short 1: {{S1PH}} phrases over {{S1L}} lines; Short 2: {{S2PH}} over {{S2L}}; Short 3: {{S3PH}} over {{S3L}}. About 5–6 phrases a line, with short endings (တယ်). |

**Burmese in the tables.** Phrase breaks are written `\|` inside tables, because a bare `|` would end the Markdown
cell. In `lines.py` they are plain `|`.

**Evidence labels.** MEASURED (a test result: who tested, where, when, value against the limit, always with a source
line), ATTRIBUTED (reported or suspected by a named source, spoken with the source), UNCERTAIN (not known, or not yet
proven), plus BLUEPRINT's ESTABLISHED, DISPUTED, ESTIMATE and OPINION.

- Two labels joined by "·" mean the line has two claims of different kinds; the on-screen tag sits by the stronger
  claim's number.
- A "—" means a question, a transition or a structural line with no factual claim.
- Drawn scenes (tap, well, sample jars, chemical cards, walkers) carry a burned-in **Illustration** label. No
  RECONSTRUCTION or LEGEND is needed.

**Source column.** Letter-number codes (R02, S16, T02, …) are rows in `RESEARCH.md`. "fix #", "FACTCHECK §#" and "F##"
are the fixes, sections and framing rows in `FACTCHECK.md`.

---

## Title and thumbnails

**Working title: THE POISONED RIVER.**

| Subtitle option | Note |
|---|---|
| **"How Mines in Myanmar Are Linked to Arsenic in Thailand's Rivers"** (default) | FACTCHECK F03's wording. Search-friendly: "Myanmar", "arsenic", "Thailand" early. |
| "Who Is Poisoning Thailand's Rivers?" | F03's question form. One curiosity gap (LEARNINGS: long-form CTR is the weak point). The film answers it with evidence levels, not a name. |
| "How Myanmar's Mining Industry Is Contaminating Thailand's Water" (owner's original) | ⚠️ in FACTCHECK (F03): it states as fact what Thailand attributes and Myanmar disputes. Usable only if the owner accepts that risk. |

YouTube title suggestion (SEO agent decides): "The Poisoned River: Who Is Responsible When Arsenic Crosses a Border?"

**Thumbnail text** (1–3 words, FORMAT §2.3):

| | Text | Image idea |
|---|---|---|
| **A (main)** | **WHOSE ARSENIC?** | mine_satellite.png (Example image) on the left, a brown river on the right, a dotted border line between them |
| B | **TAPS TURNED OFF** | A drawn tap with a red "off" mark over a brown river (Illustration; no stock photo) |
| C | **ACROSS THE BORDER** | The Sai as a border line, Tachileik and Mae Sai on either bank (map style) |

None names gold (the reveal) or a company.

---

## Hook options for the documentary cold open

Each hook must create a question and keep the answer back. The answer is the reveal (scene {{N:REVEAL}}): the fingerprints
point more to gold than to rare earths, in both rivers, as area estimates.

| | Hook (first 2 s / first 30 s) | Question it opens | What it keeps back | Check |
|---|---|---|---|---|
| **A (CHOSEN; FACTCHECK §6 "Opening question")** | "Millions of people in Southeast Asia depend on rivers that begin in another country. What happens when mining for the minerals the world needs is linked to arsenic, a poison, in the water flowing toward your home?" Then the taps in Mae Sai, 30×, 20,000+ households, 33 suspected sites, Myanmar's denial, "So where is the poison really coming from?" and the fingerprint tease. | Which minerals? Where is the poison from? Who is responsible? What did the fingerprints show? | Which kind of mining matches the arsenic (scene {{N:REVEAL}}); who can be held responsible (Chapter 8) | **Creates a question:** yes. **Keeps the answer back:** yes; "the minerals the world needs" names neither rare earths nor gold, and the tease names no metal. **No Myanmar term in the first sentence:** yes (Myanmar first comes in scene {{N:TAPS}}). |
| A2 (owner's war, kept, F01 wording) | "Millions of people in Southeast Asia depend on rivers that begin in another country, some of them in a war zone." Then scene 2 as in A. | The same, plus: which war? | The same | Yes / yes. 20 words. Keeps the owner's "war" in FACTCHECK F01's suggested wording. Adds a stake but points to Chapter 6 early. |
| B (Short 1's hook) | "Why were the taps turned off in 14 villages?" | Why? Where? | Where the arsenic comes from; who is responsible | Yes / yes. Strongest stake (a real cut-off), best for the Short. As the film's first line it would start in Thailand rather than with the global question. |
| C (Short 2's hook) | "This river tests positive for arsenic. But whose arsenic is it?" | Whose? | The suspects and the fingerprints | Yes / yes. Sharp, but it asks the reveal's question so directly that the reveal must then carry the whole film. |

All three Short hooks open without a Myanmar term:
- Short 1: "Why were the taps turned off in 14 villages?"
- Short 2: "This river tests positive for arsenic. But whose arsenic is it?"
- Short 3: "Most early reports blamed one kind of mine. The latest chemical fingerprints pointed more to another." (S7)

---

## The reveal: what it is, where it lands, and why

- **What** (FACTCHECK §6 "Reveal", fix 1; scenes {{N:HEARD}}–{{N:EST}}): "So the story most people heard was about rare
  earths… In 2025, a first estimate by Thai researchers seemed to agree. It linked most of the Kok's pollution to
  rare-earth mining. But in late 2026, the same lead researcher's team looked again, at arsenic alone… **In the Sai,
  about two-thirds of the extra arsenic matched gold or sulphide-ore mining.** In the Kok, the gold signal was about half
  or more. Rare-earth mining matched the rest. These are estimates for areas upstream, not proof against any single mine."
- **Where:** the key line is **scene {{N:REVEAL}}, at {{T:REVEAL}} of {{TOT10}} ({{P:REVEAL}}%)**, inside BLUEPRINT's 60–80%,
  in Chapter 7, after the viewer has met both kinds of mine, the measurements and the conflict.
- **How it is set up:**
  - scene {{N:TEASE}} (cold open, {{T11:TEASE}} at 1.11): "What they found was not the story most people had heard." No
    metal named;
  - scene {{N:GOLDPLANT}} (Chapter 2): "Gold is mined in these hills too… Keep that in mind.";
  - scene 36 (Chapter 3) explains sulphide ores, so "sulphide-ore mining" lands without a new term at the reveal;
  - scene {{N:GW}} (98% of China's heavy rare-earth oxide imports) and scene {{N:HEARD}} build the rare-earth story the
    reveal turns over.
- **How it is kept honest:**
  - ATTRIBUTED tag, with "model estimate · Thai government-commissioned research, Nov 2026 (via The Nation)" on screen at
    the same size as the numbers;
  - "estimates for areas upstream, not proof against any single mine" is spoken straight after (scene {{N:EST}});
  - the 2025 estimate is dated, never presented as current (fix 1);
  - gold is "the larger share in both rivers", never "two rivers, two poisons"; rare earths still match a third to a half;
  - the gold's destination is not claimed (scene {{N:GOLDWHERE}}, F16).
- **Payoff:** scene {{N:SUSPECT}} restates it in the know/suspect/unknown beat, and scene {{N:LINE}} turns it into the line
  to remember: "A test can show what is in the water. Proving where it came from, and who must answer for it, takes far
  longer."

**The twist** (FACTCHECK §6 "Twist"; scenes {{N:TWIST}}–{{N:IMPORTER}}): "There is one more twist. Thailand was also part
of the chain." Then the chemical controls (fix 11: "controls", not a ban; no share by country), the 50+ Thai-registered
importers (fix 12: "minerals from Myanmar"), and scene {{N:OTHER}}: "The minerals Mongabay named were others, such as tin,
tungsten and antimony, not rare earths or gold." On screen: "Not shown to come from the Kok or Sai mines" (S6).

---

## Structure at a glance

{{STRUCT}}

YouTube chapters for the description, at voice speed 1.11 (confirm after the render): {{YTCH}}

**Term load.** The cold open carries Myanmar (Burma), Mae Sai and arsenic in about 50 s, each with a locator or card.
Chapter 1 carries the Mekong, the Golden Triangle, the Kok, the Sai, the Ruak, Shan State and Tachileik in about 1:00:
more than BLUEPRINT's 3 a minute, but the rivers and towns are one map that builds line by line, and only Shan State is
a Myanmar-specific term. Chapter 6 carries the coup, the president, Kachin State and the United Wa State Army over about
1:30. Every other chapter stays at about 3 or fewer.

---

## Pronunciation (`say`) forms

Years and numbers have a `say` form in the tables. These names have no entry in `pipeline/channel.json` yet. I propose
adding them at production (the Production agent edits `channel.json`, not this draft):

| Name | Say | Where |
|---|---|---|
| Mae Sai | May Sigh | cold open, Ch. 1, 5 |
| Tachileik | Tah-chee-layk | Ch. 1 |
| Kok, Sai, Ruak | Kok, Sigh, Roo-ak | throughout |
| Chiang Mai, Chiang Rai, Chiang Saen | Chyang My, Chyang Rye, Chyang Sen | Ch. 1, 4, 5 |
| Mekong | MAY-kong | throughout |
| Shan | Shahn | throughout |
| Wa | Wah | Ch. 6 |
| Kachin | (already in `channel.json`) | Ch. 6 |
| Min Aung Hlaing | Min Aung Lai (already in `channel.json`) | Ch. 6 |
| Guilin | Gway-lin | Ch. 8 |
| Mongabay | MON-ga-bay | Ch. 4, 5, 6, 7, 8 |
| AFP | spelled as letters in the `say` text (A.F.P.) | Ch. 4 |
| antimony, tungsten | AN-ti-moh-nee, TUNG-sten | Ch. 7 |

---

## The documentary

{{DOC}}

---

## Optional cuts

If the owner wants it shorter, or the fact-checker cannot confirm a line, these come out without breaking anything:

{{OPTCUTS}}

**Cut for length already (not in the film):** "Look at a map of mainland Southeast Asia" (the map stays); the heavy
rare-earth explanation (magnets that keep working when hot); a separate sulphide-ore definition in Chapter 7 (now in
Chapter 3); "The chain runs through many hands"; bottled water (H04); the 6,269 people screened (now on screen); the
late-November six-month halt request and Myanmar "declined to commit" (now on screen, scene {{N:MYTESTS}}).

---

## Shorts cut list

All three follow `research/shorts-ideas/FORMULA.md`: a 2-second hook with no Myanmar term, minimum context with a map,
evidence beats, what researchers know (with the dispute), then a question and the CTA "Subscribe for more untold stories
from Southeast Asia" (FORMAT §2.2), spoken and on the end card (`short_cta`), with episode 18's Burmese CTA. Each stands
alone. The same three files go to YouTube Shorts, TikTok, Instagram Reels and Facebook Reels. No Short promises a part two.

| Short | Angle | Gives away the reveal? | Length (1.13 / 1.10) |
|---|---|---|---|
| 1. "{{S1T}}" | The taps turned off in Mae Sai: the stake, the numbers, the dispute | No | about {{S1A}} s / {{S1B}} s |
| 2. "{{S2T}}" | The owner's rule as a Short: what we know, suspect, and don't know | No (names both kinds of mine, not which is larger) | about {{S2A}} s / {{S2B}} s |
| 3. "{{S3T}}" | The gold surprise, then Thailand in the chain | **Yes**: post after the documentary | about {{S3A}} s / {{S3B}} s |

Each Short gets a **Related video** link to the documentary (YouTube Studio → the Short's details → Related video; the
documentary must be public first) and a **pinned comment** with one question (FORMAT §2.5). For tracking (FORMAT §2.7),
the Analytics agent records subscribers per 1,000 views by hook type: Short 1 is a stake hook, Short 2 a question hook,
Short 3 a contrast hook.

{{SHORTS}}

---

## Instagram carousel (8 slides, about 25 words each)

Post slides 1–5, 7 and 8 any time. **Slide 6 gives away the reveal:** post the full carousel after the documentary, or
use the "before" version of slide 6.

| Slide | Headline | Body text | Tag | Visual |
|---|---|---|---|---|
| 1 (cover) | **WHOSE ARSENIC?** | In November 2026, taps were turned off in 14 Thai villages. The river came from across the border. Swipe for what is known. | — | Thumbnail A design; mine_satellite.png labelled "Example image" |
| 2 (map) | **Three rivers, one border** | The Kok, the Sai and the Ruak rise in Myanmar's Shan State and flow into northern Thailand and the Mekong. | ESTABLISHED | Map: Shan State, the three rivers, Mae Sai, the Golden Triangle |
| 3 (measured) | **What was measured** | Thai tests: arsenic above the limit in all three rivers at times. The Sai: about 25–30 times the limit in November 2026. Mekong mud: about 9× the danger level for river life. | MEASURED | Bar chart; Thai PCD, Mongabay/AFP |
| 4 (people) | **What it means for people** | Taps cut in 14 villages. Ten kinds of riverbed animals above safety limits. Officials have not linked any illness to the rivers so far. | MEASURED · UNCERTAIN | Drawn icons (Illustration) |
| 5 (suspected) | **What is suspected** | Thailand lists 33 suspected mining sites upstream. Myanmar says its own tests were within national limits, but has not published them. | ATTRIBUTED · DISPUTED | Two-column card |
| 6 (after the documentary) | **Not only rare earths** | Late-2026 Thai research: gold or sulphide-ore mining matched about two-thirds of the extra arsenic in the Sai, about half or more in the Kok. Area estimates, not single mines. | ATTRIBUTED | Two bars, Sai and Kok |
| 6 (before version) | **Who can stop a mine?** | Some mining land on the Kok is under shared control, according to a Shan human rights group. At the end of 2026, no one had published samples from the mines themselves. | ATTRIBUTED · UNCERTAIN | Hatched map, no site pins |
| 7 (sources) | **Sources** | Thai Pollution Control Department · Thai Ministry of Public Health · Thai Department of Fisheries · Mekong River Commission · WHO · Reuters · AFP · Mongabay · The Nation · Global Witness · Shan Human Rights Foundation | — | Plain list; "Some photos are examples only" |
| 8 (save/share) | **Can a country protect its water when the pollution starts beyond its borders?** | A test shows what is in the water. Proving where it came from takes longer. Tell us what you think. Save and share. | OPINION | Full story on RBS · logo |

---

## Facebook discussion post

> Three small rivers flow from the hills of Myanmar's Shan State into northern Thailand. Since 2025, Thai tests have
> found arsenic above the limit in all three at times. In November 2026, the taps were turned off in 14 villages in Mae
> Sai, after the river water feeding the local plant reached about 30 times the safe limit. Thailand suspects mines across
> the border and has listed 33 suspected sites. Myanmar says its own tests were within its national limits, but has not
> published them. At the end of 2026, no one had published samples from the mines themselves.
>
> **When the source of a river's pollution lies in another country, who should have to prove where it came from?**

(After the documentary, add: "Late-2026 Thai research matched most of the extra arsenic to gold or sulphide-ore mining
areas, not only rare earths." The question takes no side.)

---

## Photos and visual sources

**The owner's photos** (`images/raw/`), with the owner's 31 Dec decisions (BRIEF): "Example image" where the place is not
confirmed; **light face blur**, enough that no one can be identified, without hiding the scene; credit "Photo via <site>";
no stock photos. No still photo stays more than about 5 s (LEARNINGS): each gets a slow move or a cut. The Creative
Director plans the exact use in `VISUALS.md`; this is which lines want which photos.

| File | Scene(s) | Caption | Rule |
|---|---|---|---|
| river_town_aerial.png | 1 | "Example image: a river town in mainland Southeast Asia · Photo via detik" | **Example image** label; no place named |
| sampling_boat.png | 4 | "Example image: officials sampling river water · Photo via Thai PBS" | **Example image**; **light face blur** (S11) |
| mine_satellite.png | 6, {{N:REUTERS}}; thumbnail A; carousel 1 | "Example image: satellite view of a mining camp beside a river · Image via Shan Herald Agency for News · Google imagery" | **Example image**; no site marked as a polluter |
| confluence_aerial.png | {{N:MAP+5}} | "Example image: a tributary meeting a larger river · Photo via <Thai site, full name to confirm>" | **Example image**; never named as the Ruak or Kok mouth unless confirmed |
| riverbank_boat.png | {{N:DOWN}} | "Example image: a fishing boat on a flooded river, northern Thailand · Photo via fm91" | **Example image**; wide; **light face blur**; no province unless the fm91 page confirms it (S11) |
| officials_sampling.png | {{N:MRC-1}} (Chapter 4 opens) | "Example image: Thai water officials taking samples · Photo via the Thai Department of Water Resources" | **Example image**; **light face blur** (S11) |
| sediment_sampling.png | {{N:SEDIMENT}} | "Example image: researchers sampling riverbed mud · Photo via <agency>" | **Example image**; faces mostly away; **light blur** if any face shows (S11) |
| riverside_farm.png | {{N:FISH-2}} (Chapter 5 opens), {{N:FARMER}} | "Example image: riverside vegetable plots, northern Thailand · Photo via SCMP" | **Example image**; with the farmer line, add "Not the person quoted" |
| fishers_boat.png | {{N:FISH}} | "Example image: fishers on a river in Thailand · Photo via <agency>" | **Example image**; wide; **light face blur** (identifiable adults) (S11) |
| mine_valley_kachin.png | {{N:KACHIN}} only | "Example image: a mine in Kachin State, Myanmar (not in the Kok basin) · Photo via AsiaNews" | Owner's caption; never next to the Kok or Sai map; never presented as a source of Thailand's pollution |

**Not used:** river_aerial_dusk.png (on hold: possibly stock; owner rule); open_pit_mine.png (RFA; probably a Hpakant
jade mine, fix 20); the two removed stock images (farmer silhouette, hazmat scientist). Where a scene needs a person or a
lab, it uses a labelled RBS **Illustration** instead.

**Licences** (fix 20): every owner photo is a screenshot of someone else's picture; licences are unknown. The upload kit
must say so, and the description adds one line: "Some photos are examples only and may not show the exact places
described." The owner decides between "Photo via <site>" with the risk accepted, or RBS illustrations and Commons
swaps (FACTCHECK §7.2).

**Maps** (LEARNINGS: detailed, readable maps): Asia → Myanmar locator; the Myanmar–Laos–Thailand tripoint and the Golden
Triangle; Shan State with the Kok, Sai and Ruak; the Sai as a border line (Tachileik | Mae Sai); the Kok through Chiang
Mai and Chiang Rai provinces; Chiang Saen; Kachin State (far north, its own map); the hatched shared-control area (no
site pins); Guilin; Trail, British Columbia.

---

## Terms for owner approval

| English | Burmese used | Basis | Note / alternatives |
|---|---|---|---|
| arsenic | အာဆင်းနစ် | Episode 18 (fix 19 default) | Alternative: စိန်ဖြူ (traditional name). The owner picks one; it then goes into `GLOSSARY.md` |
| rare earths | ရှားပါးမြေသတ္တု | Episode 12 | Alternative: မြေရှားဒြပ်စင်များ. Same rule |
| the Kok, the Sai, the Ruak | Kok, Sai, Ruak (Latin) | Episode 18 | Alternatives: ကော့မြစ် / ရောက်မြစ် (FACTCHECK §7.1). No sourced Burmese spelling for the Sai was found |
| Mae Sai, Chiang Mai, Chiang Rai, Chiang Saen, Guilin, Stockholm, Trail | Latin | No sourced Burmese spelling used | Common Burmese forms exist for some (e.g. ချင်းမိုင်); say if you want them |
| Tachileik | တာချီလိတ် | my.wikipedia form | — |
| catfish | ငါးခူ | Common word | Usually means the walking catfish; a general word for catfish may be more exact (scene {{N:FISH}}) |
| sulphide ore | ကန့်ဓာတ်ပါ သတ္တုရိုင်း | Descriptive, mine ("sulphur-bearing ore") | Please check |
| the United Wa State Army | United Wa State Army (Latin) | Episode 12's Burmese name (ဝ ပြည်သွေးစည်းညီညွတ်ရေး တပ်မတော်) measures 2,160 px, over the 2,000 px line, and cannot be broken inside a name | Owner choice: keep Latin, or allow the Burmese name with a smaller font for that phrase |
| the Shan Human Rights Foundation | ရှမ်း လူ့အခွင့်အရေး အဖွဲ့ တစ်ခု ("a Shan human rights group") | Descriptive, as in the English narration | The full name is on screen in English |
| the Mekong River Commission | Mekong River Commission (Latin) | Episode 18 | — |
| the World Health Organization | ကမ္ဘာ့ ကျန်းမာရေး အဖွဲ့ WHO | Common form | — |
| Shan State, Kachin State | ရှမ်းပြည်နယ်, ကချင်ပြည်နယ် | Earlier episodes | — |
| the Mekong, the Golden Triangle | မဲခေါင်မြစ်, ရွှေတြိဂံ | Episodes 16 and 18 | — |
| Thai province / district | ခရိုင် / မြို့နယ် | Common words | — |
| the coup and the president line | episode 18 line 74, word for word | Episode 18 | Re-check at lock |
| "Subscribe for more untold stories from Southeast Asia" (CTA) | အရှေ့တောင်အာရှရဲ့ မကြားဖူးတဲ့ \| ဇာတ်လမ်း ထပ်ရဖို့ စာရင်းသွင်းပါ။ | Episode 18 (approved) | — |
| **Stay in Latin letters** | Mongabay, Reuters, AFP, Global Witness, tungsten, antimony, Human Rights Watch, Min Aung Hlaing's title line as in episode 18 | No sourced Burmese spelling | Never invented (ENGINE Burmese rules) |

---

## Burmese lines for the owner to check

1. **Scene 2 (the hook question).** "Your home" is သင့်အိမ်, the polite second person, so the question speaks to the viewer.
2. **Scene {{N:TAPS}}.** "Myanmar, also called Burma" is "ဗမာပြည် လို့လည်း | ခေါ်တဲ့ မြန်မာ", as in earlier episodes.
3. **Scene 36 and the reveal (scene {{N:REVEAL}}).** "Sulphide ore" is ကန့်ဓာတ်ပါ သတ္တုရိုင်း, described once in Chapter 3
   and reused at the reveal.
4. **Scene {{N:CHINA}} (China's quote).** The quoted words keep their quotation marks in Burmese and end with
   "လို့ ပြောပါတယ်", so they read as China's words.
5. **Scene {{N:FISH}} ("some catfish").** ငါးခူ usually means the walking catfish. The Fisheries list has pangasius, yellow
   mystus and sheatfish, so a general word for catfish may be more exact (FACTCHECK script stage; minor). Please give the
   word you prefer, or keep ငါးခူ.
6. **Scenes {{N:OPQ}} and {{N:LINE}} (OPINION).** Both open with ကျွန်တော်တို့ အမြင်မှာ ("in our view"), so the opinion is
   labelled in Burmese too.

---

## Re-check at script lock (fix 23; the story moves daily)

| Item | Scene(s) | What to check |
|---|---|---|
| Joint sampling at six sites | {{N:SIX}} | Has it started? If so, add "Sampling began on …" |
| Any mine stopped | {{N:STOPPED}} (on screen: "a Thai deputy PM said some had stopped, without saying which") | Still "no mine confirmed as stopped"? |
| No published mine samples | {{N:UNKNOWN}}; Short 2 line 8; FB post | "As of the end of 2026" (F08) |
| Chemical controls | {{N:CTRL}} | Extended past 31 Jan 2027? Change "Since then" wording only if they lapsed |
| Kok pollution-control zone | not used | If gazetted, it could be one on-screen line in Chapter 8 |
| Head of state | {{N:PRES}} | BLUEPRINT current-government line (fix 18) |
| UN-Water 60% | {{N:UNW}} | Reused from episode 18 (W05); confirm the current UN-Water wording |
| Seasonal readings | {{N:SEASON}} | The unconfirmed late-December Kok reading is gone (S4); the line now uses the PCD's 2025 rain finding |

---

## BLUEPRINT script checklist (§5)

- [x] **The opening asks a global or human question, with no Myanmar terminology in the first sentence.** Scene 1:
  rivers that begin in another country; scene 2: the minerals the world needs. "Myanmar" first appears at {{T:TAPS}}.
- [x] **Every Myanmar term is explained at first mention.** Myanmar (also called Burma, with a locator; the BLUEPRINT
  line in scene {{N:MYLOC}}), Shan State, Tachileik, the coup and the current government (BLUEPRINT lines), Kachin State,
  the United Wa State Army. **Term load:** see "Structure at a glance".
- [x] **Clear international English.** {{NSENT}} sentences; the longest is {{MAX}} words. **The average is {{AVG}}
  words, below BLUEPRINT's 15–20**, as in episodes 17 and 18: short questions and turns ("What had changed upstream?",
  "Follow the minerals.") pull it down. Fact-bearing lines run about 15–25 words. Abbreviations are spelled out (World
  Health Organization, Mekong River Commission, United Wa State Army); AFP is "the news agency AFP".
- [x] **The strongest fact is held back and paid off.** Scene {{N:REVEAL}} ({{P:REVEAL}}%), teased in scene {{N:TEASE}},
  planted in scene {{N:GOLDPLANT}}, paid off in scenes {{N:SUSPECT}} and {{N:LINE}}. The title's question ("who is
  responsible?") is answered with the evidence levels in Chapter 8.
- [x] **Facts, disputed interpretations and opinions are separated in the words.** "Thai tests found", "according to",
  "reports say", "Thailand suspects… Myanmar says", "these are estimates", "no one had published", "in our view".
- [x] **Counterarguments are included where they really exist. No false equivalence.** Myanmar's position (scenes
  {{N:SUSPECTS}}, {{N:MYTESTS}}), the MRC's caution (scene {{N:MRC26}}), natural arsenic in some groundwater (scene
  {{N:NATURAL}}, "wells, not rivers"; fix 17), readings that fall after rain in the Kok while the Sai stays above (scene {{N:SEASON}}). Myanmar's
  unpublished tests are never weighed equally with published Thai measurements: the narration says they are unpublished.
- [x] **No invented quotes, scenes or statistics.** One quote (China's foreign ministry, ✅ words only). The farmer is
  anonymous and attributed. No mine, company or person is named as a polluter.
- [x] **Suffering is not sensationalised.** No disaster imagery; faces lightly blurred; "officials have not established
  how they were exposed, and have not linked any illness to the rivers so far" (fixes 9 and 16).
- [x] **The ending explains why it matters globally, and asks an open question.** Scene {{N:UNW}}: about 60% of the
  world's fresh water flows through shared basins; scene {{N:QUESTION}} asks the owner's bigger question.
- [x] **The Burmese lines match the English.** (Script stage: one lost hedge restored, Short 3 line 9, S9.) The ။ count matches on every line; no English in brackets; no dashes;
  ကျွန်တော်တို့; phrases within 2,000 px. Checked by script.

---

## FACTCHECK fixes applied

| Fix | Where | How |
|---|---|---|
| 1 | Scenes {{N:EST2025}}–{{N:EST}}; Short 3 lines 4–8; carousel 6 | §6 Reveal wording; the 2025 estimate dated ("a first estimate, in 2025"); never "two rivers, two poisons" or "Kok = mostly rare earths" as current |
| 2 | Scenes {{N:TRAIL}}–{{N:STOCKHOLM}} | 1941 (two sentences, the fix's words) and 1972 ("jurisdiction or control") separate; everything after is OPINION (scene {{N:OPQ}}) |
| 3 | Scenes {{N:CONTROL}}, {{N:SUM}}, {{N:OPQ}} | "does not have full control"; "does not fully control" |
| 4 | Scenes {{N:TAPS}}–{{N:TAPS+2}}; Short 1 | "river water feeding the local plant"; "the government says more than 20,000 households"; never "lost access" |
| 5 | Scenes {{N:MARCH}}, {{N:FIRMS}} | Mongabay is cited by its reports; never "a 30 December investigation" |
| 6 | Scenes {{N:GUILIN}}–{{N:SIX}} | "late December 2026, in Guilin"; on screen "27–28 Dec 2026"; "agreed to a joint review, and to sampling at six sites…, but not to a halt" |
| 7 | Scene {{N:KOKPEAK}} | Typical range ("up to about five times") then "At its worst, a Thai government study recorded about 13 times" (attributed) |
| 8 | Scene {{N:FISH}}; Short 1 line 8 | "toxins above safety limits", never "arsenic in fish" |
| 9 | Scenes {{N:URINE}}–{{N:EXPOSED}} | "Officials have not established how they were exposed" |
| 10 | Scene {{N:CHINA}} | No "highly concerned"; the "abide by local laws and regulations" quote kept |
| 11 | Scenes {{N:CHEM}}–{{N:CTRL}}; Short 3 line 9 | "without special controls" / "export controls"; no share by country |
| 12 | Scenes {{N:FIRMS}}–{{N:OTHER}} | "minerals from Myanmar"; then "The minerals Mongabay named were others… not rare earths or gold" (S6) |
| 13 | Scene {{N:GW}} | "heavy rare-earth oxides… according to Global Witness" |
| 14 | — | The AECT paper is not cited |
| 15 | Title section | Default subtitle "Linked to"; question form and owner's original listed |
| 16 | Scene {{N:EXPOSED}}; Short 1 line 10 | "have not linked any illness to the rivers so far" |
| 17 | Scenes {{N:NATURAL}}–{{N:NATURAL+1}}; Short 2 line 9 | "some groundwater in northern Thailand"; "wells, not rivers"; not presented as an equal explanation |
| 18 | Scenes {{N:COUP}}–{{N:PRES}} | Episode 18 line 74, word for word |
| 19 | Every Burmese line | Episode 18's အာဆင်းနစ် and Latin river names; episode 12's ရှားပါးမြေသတ္တု; owner choice listed |
| 20 | Photo table | open_pit_mine dropped; Kachin photo only with the owner's caption; licences unknown, noted for the upload kit |
| 21 | — | **Left out on purpose** (optional, single source): the UN experts' halt call (F17), Myanmar's 0.05 limit, the Bridge 2 sample |
| 22 | — | No change to episode 18's narration. Optional, for the SEO agent: a pinned-comment update on episode 18 about the Ruak (above the limit at some points by August 2026) |
| 23 | "Re-check at script lock" | Listed above |

---

## Script-stage fixes applied (FACTCHECK "Script stage (31 Dec 2026)")

S1–S12 (required) and S13–S15 (recommended) are applied word for word, including the `say` forms and Burmese given in
the fact-check. **Only these lines changed; please re-check only them.**

| Fix | Changed (scene / Short line) | What changed |
|---|---|---|
| S1 | Scene {{N:COUNT}} | New English, `say`, Burmese; three cards 32 / 33 / 50 (no 17); tag UNCERTAIN · ATTRIBUTED |
| S2 | Scene {{N:STREAMS}} | "found arsenic above the limit in the main river, but not in the smaller streams"; Burmese; card "side streams: within it"; source line with The Nation, 13 May 2025 |
| S3 | Scene {{N:NATURAL}} (`say` only) | Spoken "some groundwater in northern Thailand", matching the subtitle |
| S4 | Scene {{N:SEASON}} | Mid-2025 rain line (Kok lower, Sai still above); Burmese; the 0.008 mg/L · 28 Dec point deleted; new source line |
| S5 | Scene {{N:PRIOR}}; Short 3 line 8 | "the researchers recommended inspecting two gold-mining areas first"; Burmese; on screen "researchers' recommendation" |
| S6 | Scene {{N:OTHER}}; "In ten lines" item 6; the twist paragraph; fixes table row 12 | "The minerals Mongabay named were others…"; Burmese; on screen "Not shown to come from the Kok or Sai mines" |
| S7 | Short 3 line 1 and its on-screen hook; hook list | "Most early reports blamed one kind of mine. The latest chemical fingerprints pointed more to another." |
| S8 | Short 2 line 9 | "some northern Thai well water"; "but has not published them"; Burmese |
| S9 | Short 3 line 9 (Burmese only) | အထူး ထိန်းချုပ်မှု မရှိဘဲ ("without special controls") restored |
| S10 | Carousel slide 6 ("before") | "Some mining land on the Kok…"; "At the end of 2026, no one had published…" |
| S11 | Scenes 4, {{N:DOWN}}, {{N:MRC-1}}, {{N:SEDIMENT}}, {{N:FISH}} (on screen); photo table | "Example image" label and generic places; "Chiang Rai province" dropped |
| S12 | Scene {{N:FARMER}} | Source line "Reuters, 1 Dec 2026" (AFP dropped). The optional narration change is taken: "told the news agency Reuters" (`say` and Burmese Reuters သတင်းဌာနကို) |
| S13 | Scenes {{N:SEDIMENT}} and {{N:FISH}} | "Thailand's pollution agency reported…" (on screen "sampled Mar 2026 · reported Apr 2026"); "the fisheries department reported tests…"; `say` and Burmese |
| S14 | Scene 2; scene {{N:AFP}}; scene {{N:UNW}}; Short 1 line 2, Short 2 line 2, Short 3 line 2 | "arsenic, a poison"; "Mongabay, an environmental news site"; "UN-Water, which coordinates the United Nations' work on water"; "Myanmar, also called Burma" in each Short; `say` and Burmese |
| S15 | Scenes {{N:GW}} and {{N:UNW}} (tag ATTRIBUTED · ESTIMATE); scene {{N:UWSA}} (source line USIP; Frontier Myanmar); Short 3 line 3 | Labels and source lines; Short 3 line 3 reworded "Reports point to two kinds of mines upstream…" |
| (mine) | Short 3 line 6, Burmese only | To lift the one sub-1.5 s subtitle event: "Sai မြစ်မှာ \| ပိုလျှံ အာဆင်းနစ်ရဲ့" became one phrase, "Sai က ပိုလျှံ အာဆင်းနစ်ရဲ့" (1,918 px). Same meaning ("of the Sai's extra arsenic"); please check the wording |

**Changed ids, for the re-check:** scenes 2, 4, 19, {{N:COUNT}}, {{N:STREAMS}}, {{N:NATURAL}}, {{N:MRC-1}}, {{N:SEDIMENT}}, {{N:AFP}}, {{N:SEASON}}, {{N:FISH}}, {{N:FARMER}}, {{N:UWSA}}, {{N:GW}}, {{N:PRIOR}}, {{N:OTHER}}, {{N:UNW}};
Shorts S1-2, S2-2, S2-9, S3-1 (and its on-screen hook), S3-2, S3-3, S3-6 (Burmese), S3-8, S3-9 (Burmese); carousel
slide 6 ("before"); the photo table.

The research-stage "Lines still open" were all resolved by the script-stage check (FACTCHECK "The 11 Lines still open").

---

## Handoff

1. **Owner:** please approve or change the defaults above, choose the subtitle, the Burmese terms (arsenic, rare earths,
   river and Thai place names, sulphide ore, the United Wa State Army), the thumbnail text, and whether to keep the two
   two Chapter 5 lines (now verified).
2. **Fact-checking agent:** re-check only the changed lines listed in "Script-stage fixes applied" (scenes, Short lines,
   on-screen items, carousel slide 6 "before"), then the re-check-at-lock items if publication slips into 2027.
3. **Creative Director:** `VISUALS.md` from the "On screen" column and the photo table.
4. **Storytelling (me), after approval:** `make_episode.py` for the documentary and the Shorts folder
   `episodes/shorts-14-poisoned-river/`, following episode 18 and shorts-13.
