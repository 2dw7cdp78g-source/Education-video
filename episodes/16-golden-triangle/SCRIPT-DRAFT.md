# Script draft: THE GOLDEN TRIANGLE (episode 16)

Storytelling agent (`rbs-storytelling`) · 27 Dec 2026 · inputs: `RESEARCH.md`, `FACTCHECK.md` (research-stage verdict
FAIL with 33 fixes; FACTCHECK overrides RESEARCH), `docs/BLUEPRINT.md`, `docs/BRAND.md`, `docs/FORMAT.md`,
`docs/ENGINE.md`, `analytics/LEARNINGS.md`, `GLOSSARY.md`, `research/shorts-ideas/FORMULA.md`. House style: episode 15.

**Status: Owner approved 27 Dec 2026; script-stage fixes applied, awaiting re-check of changed lines.** `lines.py` matches
this file line for line (122 entries, checked by script). `story.py` and `VISUALS.md` were not changed in this pass (the
Creative Director is working on them); see "Script-stage fixes applied" for the card titles and notes they need to pick
up. `make_episode.py` is not written yet.

## In ten lines

1. **Title kept:** "The Golden Triangle: How One Remote Borderland Became a Global Drug Empire". The narration says
   plainly that "empire" means a regional economy, not one organisation (scene 90).
2. **Hook:** the owner's line, word for word, is the first sentence (scene 1). No Myanmar term until scene 11 (0:59).
3. **Main question:** "Who actually built it?" (scene 6). **Answer:** not one cartel; colonial states, Cold War
   governments, armies, militias, traders, farmers and foreign intelligence agencies (scenes 85–87).
4. **Reveal:** in 1963, Burma's own government let local militias move opium on government roads (scene 63, **7:59,
   60%**). It is set up as a mystery: the two most famous traders were charged with treason and insurrection, never drugs.
5. **Other turns:** the UN vote's one abstention was the Nationalists' own government (scene 35); the man who
   popularised "gold" as the source of the name later corrected himself (scene 50).
6. **CIA:** split into documented / disputed / no reliable evidence, with McCoy and Leary side by side (scenes 40–46).
7. **Numbers:** Myanmar "was" the largest producer 2023–2025; 2026 is a split picture (more land, less opium than
   Afghanistan); 349 t of meth **seized** in 2025. Never "Myanmar is the largest producer".
8. **Length:** **1,925 words**, about **13:13 at speed 1.0** and **about 11:42 at voice speed 1.13**; 95 scenes, 7 chapters.
9. **Package:** 3 Shorts with the owner's titles (about 58–65 s at voice speed), an 8-slide carousel, an FB question,
   and Burmese for every narrated line (881 subtitle phrases, all within 2,000 px except one sourced term at 2,004 px).
10. **Ending:** "The Golden Triangle is an empire without an emperor", a comment question, and a bridge to episode 15
    (jade funded war in the north; opium in Shan State).

---

## Defaults, owner may change

These follow the brief. Each can be reversed with one line from the owner.

| # | Default | Where it shows |
|---|---|---|
| 1 | Keep the title. The narration makes clear that "empire" means a region's economy. | Scenes 6, 90 |
| 2 | The casino zone's owner is not named. The script says "a Hong Kong-registered company", "sanctioned by the US Treasury in 2018", and "the company has rejected the allegations", in the same beat. No person is named. | Scenes 82–83; Short 3 line 5 |
| 3 | Thailand's 2003 war on drugs is left out. | Scene 73 covers Thailand without it |
| 4 | The Ban Khwan twist is left out (the 1967 battle is told without the site name). | Scenes 57–58 |
| 5 | Myanmar is never "the" largest producer in the present tense. It was ranked largest from 2023 to 2025; 2026 is told as a split picture. | Scenes 79–80; Short 3 line 6 |

---

| | |
|---|---|
| Documentary narration | **1,925 words** (target 1,450–1,900: the script-stage fixes added 25 words; see "Optional cuts"). **1,979 words** when years and numbers are counted as spoken. |
| Estimated runtime | **13:13** at 2.5 words/s from the spoken form, including 2 s of planned silence. **About 11:42 at voice speed 1.13.** Production confirms after the voice render; optional cuts are listed below. |
| Sentences | 138; average **13.9 words**; longest 30 (scene 66, at the limit; the hook is 26). See the checklist: the average is below BLUEPRINT's 15–20 because of short questions and turns. |
| Main reveal | Scene 63, at **7:59 (60%)** |
| Second strong beats | Scene 35 (4:19, 33%), the abstention; scene 50 (6:11, 47%), the name correction; scene 65 (8:21, 63%), "both men had commanded these government militias" |
| First Myanmar term | Scene 11, at 0:59 ("Myanmar"), explained in scene 12. The hook and cold open use only "the Golden Triangle", which is a regional, not a Myanmar, term. |
| Series | Myanmar and the World. The ending bridges to episode 15, "The Price of Green". |
| Burmese | Every narrated line: 95 documentary lines and 27 Short lines. **881 subtitle phrases (695 documentary, 186 Shorts); 1,337 space-separated Burmese words in the documentary. Widest phrase 2,004 px** (scene 54, the sourced name of the Burmese Way to Socialism; see "Burmese lines for the owner to check"). Every other phrase is within 2,000 px, measured with PIL at 125 px Noto Sans Myanmar Bold (Latin words measured at full size with Inter Bold, or the font's fallback box if wider). The ။ count matches the English sentence count on every line. |

**Burmese in the tables.** Phrase breaks are written `\|` inside tables, because a bare `|` would end the Markdown
cell. In `lines.py` they are plain `|`.

**Evidence labels.** The on-screen tags from BLUEPRINT §5: ESTABLISHED, DISPUTED, OPINION, ESTIMATE, ATTRIBUTED
(a claim reported by a named source and not independently verified, always spoken with its source). No
RECONSTRUCTION or LEGEND is needed: nothing is re-enacted. Drawn scenes (the caravan, the opium chain in scene 67,
the system map) carry a burned-in **Illustration** label. A "—" means a question, a transition or a structural line
with no factual claim.

**Source column.** Letter-number codes (G01, K23, M07, ...) are rows in `RESEARCH.md`; "C#" are its counterarguments;
"FC fix #" and "FC §#" are the fixes and sections in `FACTCHECK.md` whose wording is used.

---

## Title (kept) and the "empire" problem

**"The Golden Triangle: How One Remote Borderland Became a Global Drug Empire"** (owner's title, kept by default 1).

- The risk: "drug empire" suggests one boss and one organisation, which breaks the owner's rule.
- The fix is inside the film. Scene 6 puts "drug empire" in the mouth of others ("It has been called a drug empire").
  Scene 90 answers it: "the empire is not one organisation. It is a regional economy". Scene 92 makes the point the
  line to remember: "an empire without an emperor".
- Alternates for A/B tests, if wanted: "Who Really Built the Golden Triangle?" · "The Golden Triangle: An Empire Without an Emperor".

---

## Hook options for the documentary cold open

Each must create a question and keep the answer back. The answer is "a system, not a cartel"; the reveal is the 1963
decision to let militias move opium.

| | Hook (first 2 s / first 30 s) | Question it opens | What it keeps back | Check |
|---|---|---|---|---|
| **A (CHOSEN, owner's line)** | "What if one of the world's most notorious drug-producing regions wasn't created by criminals alone, but by decades of war, political instability, and international power struggles?" Then the river, the museum, the casino, the poppy, and "But who actually built it?" | Who built it, if not criminals alone? | Which wars, which governments, and the 1963 decision | Creates a question: yes. Keeps the answer back: yes; it names the forces in general, not the actors. No Myanmar term. |
| B (alternate) | "Stand on this river bend and you can see three countries at once. Tourists come for the view, and for a museum about a drug. Few ask who made this place famous." | Who made it famous? | Everything | Yes / yes. Weaker stake. |
| C (alternate, also a Short hook) | "Why would a government charge two famous opium traders with treason, but never with drugs?" | Why not drugs? | The 1963 militia decision | Strong, but it points straight at the reveal; better kept for the documentary's Chapter 5 than used as the opener. |

All Short hooks open without a Myanmar term (Short 1: "Why is a drug region named after gold?"; Short 2: "What happens
when a superpower's secret war arrives in someone else's hills?"; Short 3: "Three countries share this river bend.").

---

## The reveal: what it is, where it lands, and why

- **What:** "In 1963, Burma's own government created local militias and let them move opium on government roads and
  through government towns, as long as they fought the rebels." (K23, ESTABLISHED: Lintner 2000, McCoy 1972, the
  Mannheim Pro-Government Militias Database.)
- **Where:** scene 63, **7:59 of 13:13 (60%)**. If the render comes in shorter, the percentage stays about the same,
  because the cuts offered below sit on both sides of it.
- **How it is set up:**
  - Scene 9, the promise: "one decision that changes how the whole story looks" (blurred card "19__ · ???").
  - Scenes 56–60 tell the two famous traders' stories first: arrested for treason and insurrection, "not drug trafficking".
  - Scene 61 asks why. Scene 62 promises "the clearest answer to the question we started with".
- **How it pays off:** scene 64 (ten years with the government's unofficial permission, even though the law banned it),
  scene 65 (both men had commanded these government militias; "for the government, it seems, the opium itself was not
  the problem", tagged OPINION), and the Chapter 7 recap (scene 87,
  "Burma's own government let militias move it").
- **Why this fact:** it is the clearest proof of the owner's rule. The trade was not only fought by states; at times it
  ran with one's unofficial permission.

---

## Structure at a glance

| Part | Starts | Words | Scenes | Loop opened → closed |
|---|---|---|---|---|
| Cold open | 0:00 | 92 | 1–6 | Who built it? → Chapter 7 |
| Promise | 0:37 | 51 | 7–9 | The name; one decision → Chapters 4, 5 |
| 1 · Three countries, one river | 0:58 | 144 | 10–17 | Where is it? (closed); why "golden"? → Chapter 4 |
| 2 · When opium was legal | 1:55 | 154 | 18–25 | How did a small crop become a world supply? → "with an army" |
| 3 · The lost army | 2:59 | 269 | 26–39 | Who supplied them? → the US, in secret; why did the trade outlast them? → Chapters 4–6 |
| 4 · A secret war, and a name | 4:50 | 251 | 40–51 | How far did the CIA go? → three evidence rows; the name → closed |
| 5 · A state at war with itself | 6:32 | 345 | 52–67 | Why not drugs? → THE REVEAL (scene 63) |
| 6 · Ceasefires and pills | 8:54 | 352 | 68–84 | Did the trade end with the Cold War? → "It adapted." |
| 7 · Who built it? | 11:24 | 267 | 85–95 | Main loop answered; why it matters; question; bridge to episode 15 |

YouTube chapters for the description (from these start times; confirm after the render): 0:00 Cold open · 0:58 Three
countries, one river · 1:55 When opium was legal · 2:59 The lost army · 4:50 A secret war, and a name · 6:32 A state
at war with itself · 8:54 Ceasefires and pills · 11:24 Who built it?

---

## Pronunciation (`say`) notes

`pipeline/channel.json` has none of these names yet. Proposed additions (the `say` forms in the tables already use them):

| Written | Say | Note |
|---|---|---|
| Mekong | May-kong | |
| Kuomintang | Kwo-min-tang | First mention only; afterwards "the Nationalists" |
| Yunnan | Yoon-nahn | |
| Khun Sa | Koon Sah | |
| Lo Hsing Han | Law Sing Hahn | |
| Lintner | Lint-ner | |
| CIA / US / UN | C.I.A. / U.S. / U.N. | Letter by letter |
| Years and numbers | spelled out | e.g. "nineteen sixty-three", "one thousand four hundred and sixty-six tonnes" |

McCoy, Leary, Truman, Nixon, Marshall Green and Siam are read correctly by the voice as written; production should
listen for "Siam" (SY-am).

---

## The documentary, scene by scene

Times are estimates at speed 1.0 (2.5 words/s); multiply by about 0.88 for voice speed 1.13. "On screen" gives the
title card in bold, then a rough visual note for the Creative Director. Only images confirmed in FACTCHECK §5 are
named; everything else is an animated map, a text card or a labelled illustration. No graphic violence, no executions,
no identifiable farmers, no living private person named as a criminal.

### Cold open: the global question

*Loop:* Main loop opens: who really built one of the world's most notorious drug regions? Paid off at the reveal (Chapter 5) and answered in full in Chapter 7.

| # | Time | English narration | Burmese subtitle | On screen (rough visual note) | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 1 | 0:00 | What if one of the world's most notorious drug-producing regions wasn't created by criminals alone, but by decades of war, political instability, and international power struggles? | ကမ္ဘာပေါ်မှာ \| အဆိုးနဲ့ နာမည်အကြီးဆုံး \| မူးယစ်ဆေး ထုတ်လုပ်ရာ \| ဒေသတွေထဲက တစ်ခုကို \| ရာဇဝတ်သားတွေချည်းပဲ \| ဖန်တီးခဲ့တာ မဟုတ်ဘဲ \| ဆယ်စုနှစ်ချီ စစ်ပွဲတွေ၊ \| နိုင်ငံရေး မတည်ငြိမ်မှုနဲ့ \| နိုင်ငံတကာ အာဏာလုပွဲတွေက \| ဖန်တီးခဲ့တာ ဆိုရင်ကော။ | **Not created by *criminals* alone?** · Black, then a slow fade up on the river panorama (Golden Triangle 2.jpg, Douglas Perkins, CC BY 4.0, 2014). No place names, no labels. The owner's hook, word for word, spoken and on screen at 0 s. | — | Owner's hook · thesis C4 |
| 2 | 0:10 | Stand on a hill above this river bend, and you can see three countries at once. | ဒီ မြစ်ကွေ့ အပေါ်က \| တောင်ကုန်း တစ်ခုပေါ် ရပ်ကြည့်ရင် \| နိုင်ငံ သုံးနိုင်ငံကို \| တစ်ပြိုင်နက် မြင်ရပါတယ်။ | ***3* countries · 1 river** · Same panorama, slow left-to-right pan. Three small unlabelled dots appear on the three banks (names held to Chapter 1). | ESTABLISHED | G01 |
| 3 | 0:16 | Today, tourists come here for photos, and for a museum about a drug. | ဒီနေ့ ခရီးသွားတွေက \| ဓာတ်ပုံ ရိုက်ဖို့နဲ့ \| မူးယစ်ဆေး တစ်မျိုးအကြောင်း \| ပြတိုက်အတွက် \| ဒီကို လာကြပါတယ်။ | **A museum about a *drug*** · Golden Triangle Buddha.jpg (public domain, 2003), then 'Opium-related items' img 01 (Chainwit., CC BY 4.0), caption "Bronze weights, often called 'opium weights' · Mekong Basin Civilization Museum" (FACTCHECK C14). | ESTABLISHED | G09 |
| 4 | 0:22 | Across the water rise the towers of a casino zone. | ရေပြင်ရဲ့ တစ်ဖက်ကမ်းမှာတော့ \| ကာစီနို ဇုန် တစ်ခုရဲ့ \| မိုးမျှော်တိုက်တွေ \| ထိုးထွက်နေပါတယ်။ | **Across the *water*** · Golden Triangle Special Economic Zone 1.jpg (Slleong, CC0, 2019): skyline from the Thai bank. Caption: place and year only, no allegation. | ESTABLISHED | G10 |
| 5 | 0:26 | And in the hills nearby, poppy fields are spreading again. | အနီးအနား တောင်တန်းတွေမှာတော့ \| ဘိန်းခင်းတွေ \| ပြန်ပြီး \| ကျယ်ပြန့်လာနေပါတယ်။ | **Spreading *again*** · Animated relief map of the hills (no place names yet); soft green dots spread across them. No poppy photo (no licensed photo of a Shan State field exists, RESEARCH 'Gap'). Source line: UNODC Myanmar Opium Survey 2026. | ESTIMATE | M07 (cultivation +9% in 2026) · FC script fix 3 |
| 6 | 0:30 | This is the Golden Triangle. It has been called a drug empire. But who actually built it? | ဒါက ရွှေတြိဂံ ပါ။ \| မူးယစ်ဆေး အင်ပါယာလို့ \| အခေါ်ခံခဲ့ရပါတယ်။ \| ဒါပေမဲ့ ဒါကို တကယ် \| တည်ဆောက်ခဲ့တာ ဘယ်သူလဲ။ | **Who *built* it?** · Title card THE GOLDEN TRIANGLE over the panorama. On "drug empire", the word EMPIRE appears in quotation marks. Cut to black: "Who *built* it?" One second of silence, then the theme enters. | — | Main loop · C4 |

### Promise

*Loop:* Promises a journey and two surprises (the name, and one decision). Gives away neither.

| # | Time | English narration | Burmese subtitle | On screen (rough visual note) | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 7 | 0:37 | To answer that, we'll follow one crop through an empire's trade, a lost army, a secret airlift, and a government's own decisions. | အဲဒါကို ဖြေဖို့ \| ကျွန်တော်တို့ အပင် တစ်မျိုးကို \| အင်ပါယာ တစ်ခုရဲ့ ကုန်သွယ်ရေး၊ \| ပြည်ပြေး တပ်တစ်တပ်၊ \| လျှို့ဝှက် လေကြောင်း ထောက်ပံ့ရေးနဲ့ \| အစိုးရ တစ်ရပ်ရဲ့ \| ကိုယ်ပိုင် ဆုံးဖြတ်ချက်တွေကို \| ဖြတ်ပြီး လိုက်ကြည့်သွားပါမယ်။ | **One crop · four *stops*** · Four-panel strip builds, one per phrase: Patna lithograph (c. 1850) → stick-figure soldiers on a hill path (label 'Illustration') → Air America cap (CIA, public domain) → a blank government document icon. | — | Structure of Chapters 2–5 |
| 8 | 0:46 | Along the way, we'll find that even the region's famous name hides a surprise. | လမ်းတစ်လျှောက်မှာ \| ဒီဒေသရဲ့ နာမည်ကြီး အမည်မှာတောင် \| အံ့ဩစရာ တစ်ခု \| ပုန်းနေတာကို တွေ့ရပါမယ်။ | **Even the *name*** · The words GOLDEN TRIANGLE in large type; the word GOLDEN flickers to a question mark. | — | G03–G06 (held to Chapter 4) |
| 9 | 0:52 | And near the end, we'll reach one decision that changes how the whole story looks. | ပြီးတော့ အဆုံးပိုင်းနားမှာ \| ဇာတ်လမ်း တစ်ခုလုံးကို \| မြင်ပုံ ပြောင်းသွားစေမယ့် \| ဆုံးဖြတ်ချက် တစ်ခုဆီ \| ရောက်လာပါမယ်။ | **One *decision*** · Blurred document card "19__ · ???" with the chip COMING UP. Paper-rustle effect. | — | K23 (held to the reveal) |

### Chapter 1: Three countries, one river

*Loop:* Small loop: what is this place, and why is it called 'golden'? The geography closes here. The name stays open until Chapter 4.

| # | Time | English narration | Burmese subtitle | On screen (rough visual note) | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 10 | 0:58 | First, where are we? | ပထမဆုံး \| ကျွန်တော်တို့ ဘယ်မှာ ရောက်နေလဲ။ | **1 · Three countries, one *river*** · Chapter card. Globe turning to Southeast Asia. | — | — |
| 11 | 0:59 | The Golden Triangle is the mountain borderland where Myanmar, Laos and Thailand meet on the Mekong River.<br>*say:* "The Golden Triangle is the mountain borderland where Myanmar, Laos and Thailand meet on the May-kong River." | ရွှေတြိဂံဟာ \| မြန်မာ၊ လာအိုနဲ့ ထိုင်း \| မဲခေါင်မြစ်ပေါ်မှာ ဆုံကြတဲ့ \| တောင်တန်း နယ်စပ်ဒေသ \| ဖြစ်ပါတယ်။ | **Where *three* countries meet** · LOCATOR MAP (first mention of every place): Southeast Asia → the tripoint. Myanmar, Laos and Thailand labelled; the Mekong traced in light blue; pin at the confluence (Sop Ruak, label only). Dashed outline with the note "no fixed border; definitions vary" (no area figure, FACTCHECK fix 11). | ESTABLISHED | G01, G02 |
| 12 | 1:06 | Myanmar, also called Burma, is a country in Southeast Asia, between India, China and Thailand. | ဗမာပြည် လို့လည်း ခေါ်တဲ့ မြန်မာဟာ \| အိန္ဒိယ၊ တရုတ်နဲ့ ထိုင်းကြားက \| အရှေ့တောင်အာရှ နိုင်ငံ တစ်ခုပါ။ | **Myanmar (Burma)** · Map pulls out: Myanmar highlighted between India, China and Thailand. | ESTABLISHED | BLUEPRINT §1 first mention |
| 13 | 1:12 | Its side of the triangle is Shan State, Myanmar's largest state, in the hills along its borders with China, Laos and Thailand. | တြိဂံရဲ့ မြန်မာဘက်ခြမ်းက \| တရုတ်၊ လာအိုနဲ့ ထိုင်း \| နယ်စပ်တလျှောက် \| တောင်တန်းတွေထဲက \| မြန်မာ့ အကြီးဆုံး ပြည်နယ်ဖြစ်တဲ့ \| ရှမ်းပြည်နယ် ဖြစ်ပါတယ်။ | **Shan *State*** · Map zooms in: Shan State shaded; the China, Laos and Thailand borders traced one by one. | ESTABLISHED | RESEARCH first-mention table (W-SHAN) |
| 14 | 1:21 | For decades, these hills were one of the world's biggest sources of opium, the dried sap of the poppy, and of heroin, a stronger drug made from it. | ဆယ်စုနှစ်ချီ \| ဒီ တောင်တန်းတွေဟာ \| ဘိန်းပင်ရဲ့ \| အခြောက်ခံ အစေးဖြစ်တဲ့ ဘိန်းနဲ့ \| ဘိန်းကနေ ပြုလုပ်တဲ့ \| ပိုပြင်းတဲ့ ဘိန်းဖြူရဲ့ \| ကမ္ဘာ့ အဓိက ရင်းမြစ်တွေထဲက \| တစ်ခု ဖြစ်ခဲ့ပါတယ်။ | **Opium · *heroin*** · CIA map 'Major illicit opium cultivation areas and trafficking routes, 1989' (Library of Congress, public domain), slow push-in on Southeast Asia, date stamp 1989. Then a whole dried poppy capsule (no harvesting, no people). | ESTABLISHED | P02, M04 · RESEARCH first-mention table |
| 15 | 1:32 | Today, researchers say, they are also a major source of methamphetamine, a cheap synthetic stimulant. | ဒီနေ့မှာတော့ \| ဒီ တောင်တန်းတွေဟာ \| ဈေးပေါတဲ့ ဓာတုနည်းနဲ့ လုပ်တဲ့ \| စိတ်ကြွဆေးရဲ့ \| အဓိက ရင်းမြစ် တစ်ခုလည်း \| ဖြစ်တယ်လို့ \| သုတေသီတွေက ဆိုပါတယ်။ | **And now *methamphetamine*** · Text card only: "methamphetamine · a synthetic stimulant · sold as pills or crystals". No seizure photos, no drug images. Source line: UNODC (via CNN, 2018) · International Crisis Group 2019. | ATTRIBUTED | M10, M11, M12 |
| 16 | 1:38 | And why 'golden'? A popular answer is that opium here was once paid for in gold. We'll test that later. | ဘာကြောင့် ရွှေ လို့ ခေါ်တာလဲ။ \| လူသိများတဲ့ အဖြေကတော့ \| ဒီမှာ တစ်ချိန်က ဘိန်းကို \| ရွှေနဲ့ ပေးချေခဲ့ကြလို့ ဆိုတာပါ။ \| အဲဒါကို နောက်မှ \| စမ်းစစ်ကြည့်ပါမယ်။ | **Paid in *gold*?** · GOLDEN TRIANGLE in type; GOLDEN glints. Claim card: "Popular claim: named after gold paid for opium", tag DISPUTED, note "we test this in Chapter 4". | DISPUTED | G06, C1 (opens the name loop) |
| 17 | 1:46 | To understand who built it, we have to go back to when opium was not a crime, but a business run by governments. | ဒါကို ဘယ်သူ တည်ဆောက်ခဲ့လဲ \| နားလည်ဖို့ဆိုရင် \| ဘိန်းဟာ ရာဇဝတ်မှု မဟုတ်ဘဲ \| အစိုးရတွေ လုပ်ကိုင်တဲ့ \| စီးပွားရေး ဖြစ်ခဲ့တဲ့ ခေတ်ကို \| ပြန်သွားရပါမယ်။ | **When opium was *legal*** · Map drifts back in time: the Britannica map of Siam and the Shan States fades in (public domain), caption "Britannica map, 1890s". | ESTABLISHED | H01 (loop to Chapter 2) |

### Chapter 2: When opium was legal

*Loop:* Small loop: if opium was legal and taxed, how did a small crop in remote hills become a world supply? Closed with 'the answer arrived with an army'.

| # | Time | English narration | Burmese subtitle | On screen (rough visual note) | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 18 | 1:55 | In the 1800s, the British East India Company grew opium in India, and traders shipped it to China.<br>*say:* "In the eighteen hundreds, the British East India Company grew opium in India, and traders shipped it to China." | ၁၉ ရာစုမှာ \| ဗြိတိသျှ အရှေ့အိန္ဒိယ ကုမ္ပဏီက \| အိန္ဒိယမှာ ဘိန်း စိုက်ခဲ့ပြီး \| ကုန်သည်တွေက \| တရုတ်ကို တင်ပို့ခဲ့ကြပါတယ်။ | **2 · When opium was *legal*** · Chapter card, then the Patna lithograph 'A busy stacking room in the opium factory at Patna' (after W.S. Sherwill, c. 1850, Wellcome, public domain), slow pan, caption with date. | ESTABLISHED | H04 · FC script fix 4 |
| 19 | 2:03 | When China tried to stop the trade, Britain went to war, and in 1842 it took Hong Kong.<br>*say:* "When China tried to stop the trade, Britain went to war, and in eighteen forty-two it took Hong Kong." | တရုတ်က ဒီ ကုန်သွယ်မှုကို \| ရပ်တန့်ဖို့ ကြိုးစားတဲ့အခါ \| ဗြိတိန်က စစ်ဆင်ခဲ့ပြီး \| ၁၈၄၂ မှာ \| ဟောင်ကောင်ကို ရယူခဲ့ပါတယ်။ | **The Opium *War*** · Animated map: India → China shipping arrow; Hong Kong pin. Date card "Treaty of Nanjing · 29 Aug 1842 · Hong Kong ceded to Britain". | ESTABLISHED | H04 |
| 20 | 2:11 | Across Southeast Asia, colonial governments and kings did not ban opium. They sold it, through government monopolies or licensed franchises. | အရှေ့တောင်အာရှ တစ်ဝှမ်းမှာ \| ကိုလိုနီ အစိုးရတွေနဲ့ \| ဘုရင်တွေက \| ဘိန်းကို မပိတ်ပင်ခဲ့ပါဘူး။ \| အစိုးရ လက်ဝါးကြီးအုပ်မှု \| ဒါမှမဟုတ် လိုင်စင်ပေးထားတဲ့ \| ရောင်းချခွင့်တွေကနေ \| ရောင်းချခဲ့ကြပါတယ်။ | **Sold by the *state*** · Map of Southeast Asia c. 1900 (redrawn from the Britannica map): each colony gets a small "opium monopoly" stamp. | ESTABLISHED | H01 · FC H01 wording |
| 21 | 2:19 | In the early 1850s, the king of Siam, today's Thailand, legalised and taxed opium through a royal franchise run by Chinese tax farmers.<br>*say:* "In the early eighteen fifties, the king of Siam, today's Thailand, legalised and taxed opium through a royal franchise run by Chinese tax farmers." | ၁၈၅၀ ပြည့်လွန်နှစ် အစောပိုင်းမှာ \| ဒီနေ့ ထိုင်းနိုင်ငံ ဖြစ်တဲ့ \| ဆီယမ်ရဲ့ ဘုရင်က \| တရုတ် အခွန်ခံ ကုန်သည်တွေ \| လုပ်ကိုင်တဲ့ \| တော်ဝင် လုပ်ပိုင်ခွင့်နဲ့ \| ဘိန်းကို တရားဝင်ခွင့်ပြုပြီး \| အခွန် ကောက်ခဲ့ပါတယ်။ | **Siam: a royal *franchise*** · Siam on the Britannica map, label "Siam (today Thailand)". Text card "early 1850s · royal opium franchise". Source line: Tarling, Journal of the Siam Society, 1962. Neutral wording on the monarchy. | ESTABLISHED | H02 as corrected · FC fix 14 |
| 22 | 2:28 | In French Indochina, which included today's Laos, opium supplied about a quarter of the colony's budget in the early 1900s.<br>*say:* "In French Indochina, which included today's Laos, opium supplied about a quarter of the colony's budget in the early nineteen hundreds." | ဒီနေ့ လာအို ပါဝင်ခဲ့တဲ့ \| ပြင်သစ် အင်ဒိုချိုင်းနားမှာတော့ \| ၂၀ ရာစု အစောပိုင်းမှာ \| ကိုလိုနီ ဘတ်ဂျက်ရဲ့ \| လေးပုံ တစ်ပုံလောက်ကို \| ဘိန်းက ရှာပေးခဲ့ပါတယ်။ | **About *¼* of the budget** · French Indochina shaded, Laos outlined. Pie graphic: one quarter. Source line: Bulletin de la Société des Études Indochinoises (budget figures, 1902–05). | ESTABLISHED | H07 as corrected · FC fix 7 |
| 23 | 2:37 | In British Burma, the Shan hills were run as protectorates, where local princes kept their titles. | ဗြိတိသျှ မြန်မာပြည်မှာ \| ရှမ်း တောင်တန်းတွေကို \| အစောင့်အရှောက်ခံ နယ်တွေအဖြစ် \| အုပ်ချုပ်ခဲ့ပြီး \| ဒေသခံ စော်ဘွားတွေဟာ \| သူတို့ ဘွဲ့အမည်တွေကို \| ဆက်ထိန်းထားခဲ့ကြပါတယ်။ | **The Shan *princes*** · 'Ministers of Shan saopha.jpg' (J.G. Scott, 1906, public domain), caption "Ministers of a Shan chief (saopha), 1906". Slow drift; not held over 5 s. | ESTABLISHED | H08 |
| 24 | 2:43 | By one estimate, the Shan hills grew only about 30 tons of opium a year before the Second World War.<br>*say:* "By one estimate, the Shan hills grew only about thirty tons of opium a year before the Second World War." | ခန့်မှန်းချက် တစ်ခုအရ \| ဒုတိယ ကမ္ဘာစစ် မတိုင်ခင်က \| ရှမ်း တောင်တန်းတွေမှာ \| ဘိန်း တစ်နှစ်ကို \| တန် ၃၀ လောက်ပဲ \| ထွက်ခဲ့ပါတယ်။ | **≈ *30* tons a year** · Small number card "≈ 30 tons a year · before 1939", tag ESTIMATE, source line "Lintner 2000 (one estimate)". | ESTIMATE | H09 |
| 25 | 2:51 | So how did a small crop in remote hills become a world supply? The answer arrived with an army. | ဒါဆို ဝေးလံတဲ့ တောင်တန်းတွေက \| သီးနှံ အသေးလေး တစ်ခုဟာ \| ကမ္ဘာ့ ထောက်ပံ့ရေး ရင်းမြစ် \| ဘယ်လို ဖြစ်လာခဲ့သလဲ။ \| အဖြေက တပ်တစ်တပ်နဲ့အတူ \| ရောက်လာခဲ့ပါတယ်။ | **Then came an *army*** · The 30-ton card shrinks to a dot. Sound: distant footsteps. | — | (loop to Chapter 3) |

### Chapter 3: The lost army

*Loop:* Small loop: who were these soldiers, and who paid for them? Closed with the attributed finding that the first big expansion of opium came with a foreign army the US supplied in secret. A bigger question (why did the trade outlast them?) carries on to Chapters 4–5.

| # | Time | English narration | Burmese subtitle | On screen (rough visual note) | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 26 | 2:59 | In 1949, China's Nationalist party, the Kuomintang, lost the civil war to Mao's Communists.<br>*say:* "In nineteen forty-nine, China's Nationalist party, the Kwo-min-tang, lost the civil war to Mao's Communists." | ၁၉၄၉ မှာ \| တရုတ်ရဲ့ အမျိုးသားရေးဝါဒီ ပါတီ \| Kuomintang ဟာ \| Mao ရဲ့ ကွန်မြူနစ်တွေကို \| ပြည်တွင်းစစ်မှာ ရှုံးနိမ့်ခဲ့ပါတယ်။ | **3 · The lost *army*** · Chapter card. Text card "Kuomintang (KMT) · China's Nationalist party · lost the civil war, 1949". Map of China, then Yunnan in the south-west. | ESTABLISHED | K01 · FC fix 30 · FC script fix 5 |
| 27 | 3:05 | Around the start of 1950, some of its defeated soldiers crossed from China's Yunnan province into Burma's Shan State.<br>*say:* "Around the start of nineteen fifty, some of its defeated soldiers crossed from China's Yoon-nahn province into Burma's Shan State." | ၁၉၅၀ အစပိုင်းလောက်မှာ \| ရှုံးနိမ့်ခဲ့တဲ့ \| သူ့ စစ်သားတချို့ဟာ \| တရုတ်ရဲ့ ယူနန် ပြည်နယ်ကနေ \| မြန်မာ့ ရှမ်းပြည်နယ်ထဲ \| ဖြတ်ဝင်လာခဲ့ကြပါတယ်။ | **Across the *border*** · Animated map (base: US Army Map Service Kengtung sheet, public domain): a line of small soldier icons crosses from Yunnan into Shan State. Date "Dec 1949 – Jan 1950". | ESTABLISHED | K01 |
| 28 | 3:13 | Burma, independent for only two years, drove them away from the border, so they built a base deeper in the hills, around an old wartime airstrip.<br>*say:* "Burma, independent for only two years, drove them away from the border, so they built a base deeper in the hills, around an old wartime airstrip." | လွတ်လပ်ရေး ရခဲ့တာ \| နှစ်နှစ်ပဲ ရှိသေးတဲ့ မြန်မာက \| သူတို့ကို နယ်စပ်ကနေ \| မောင်းထုတ်တော့ \| သူတို့ဟာ တောင်တန်းတွေထဲ \| ပိုနက်နက် ဝင်ပြီး \| စစ်အတွင်းက လေယာဉ်ကွင်းဟောင်း \| တစ်ခုမှာ \| စခန်း ဆောက်ခဲ့ကြပါတယ်။ | **A base in the *hills*** · Date chip "independent since 4 Jan 1948". Map pins Tachileik (1950) and Mong Hsat (labels only, not narrated); a small runway icon at Mong Hsat. | ESTABLISHED | K02 · RESEARCH timeline (4 Jan 1948) |
| 29 | 3:23 | Who was supplying them? The record points to the United States. | သူတို့ကို ဘယ်သူ ထောက်ပံ့နေတာလဲ။ \| မှတ်တမ်းတွေက \| အမေရိကန်ကို ညွှန်ပြပါတယ်။ | **Who *supplied* them?** · Black frame, the question in type. | — | (small loop) |
| 30 | 3:27 | President Harry Truman approved a secret programme, and from early 1951 the CIA, America's foreign intelligence agency, flew in weapons and supplies through Thailand.<br>*say:* "President Harry Truman approved a secret programme, and from early nineteen fifty-one the C.I.A., America's foreign intelligence agency, flew in weapons and supplies through Thailand." | သမ္မတ Harry Truman က \| လျှို့ဝှက် အစီအစဉ် တစ်ခုကို \| အတည်ပြုခဲ့ပြီး \| ၁၉၅၁ အစောပိုင်းကစပြီး \| အမေရိကန်ရဲ့ \| နိုင်ငံခြား ထောက်လှမ်းရေး \| အေဂျင်စီ CIA က \| ထိုင်းကနေတစ်ဆင့် \| လက်နက်နဲ့ ရိက္ခာတွေကို \| လေကြောင်းနဲ့ ပို့ပေးခဲ့ပါတယ်။ | **A *secret* airlift** · Map: dashed air route Thailand → Mong Hsat; small parachute icons (motion graphic, not a reconstruction of real drops). Source line: P.D. Scott, 'Operation Paper', Asia-Pacific Journal · Kaufman, The China Quarterly 166 (2001). | ESTABLISHED | K05 · FC fix 8 |
| 31 | 3:37 | Washington hoped they would harass south-west China and draw Chinese troops away from the Korean War. | အမေရိကန် အစိုးရက \| သူတို့ဟာ တရုတ် \| အနောက်တောင်ပိုင်းကို \| နှောင့်ယှက်ပြီး \| တရုတ် တပ်တွေကို \| ကိုရီးယား စစ်ပွဲကနေ \| လွှဲထုတ်ပေးလိမ့်မယ်လို့ \| မျှော်လင့်ခဲ့ပါတယ်။ | **A second *front*** · Wider map: arrows from Shan State into Yunnan, which push in and bounce back (no count, no force size); Korea highlighted in the north-east with "Korean War, 1950–53". | ESTABLISHED | K06 · FC fix 15 · K04 |
| 32 | 3:44 | To pay for their war, historians say, they taxed opium and pushed local farmers to grow more. Production rose several-fold, though estimates differ. | သူတို့ စစ်ပွဲအတွက် ငွေရှာဖို့ \| ဘိန်းကို အခွန်ကောက်ပြီး \| ဒေသခံ လယ်သမားတွေကို \| ပိုစိုက်ဖို့ \| ဖိအားပေးခဲ့တယ်လို့ \| သမိုင်းပညာရှင်တွေက ဆိုပါတယ်။ \| ထုတ်လုပ်မှုဟာ \| အဆများစွာ တိုးလာခဲ့ပေမဲ့ \| ခန့်မှန်းချက်တွေကတော့ \| ကွဲပြားပါတယ်။ | **A war paid in *opium*** · Stick-figure mule caravan on a hill path, burned-in label "Illustration" (no faces, no drug handling). Then a bar rises from the 30-ton dot with no number at its top; note "estimates differ". Tags ATTRIBUTED, then ESTIMATE · DISPUTED. | ATTRIBUTED · ESTIMATE · DISPUTED (size) | K07, C3 · FC K07 wording |
| 33 | 3:53 | In 1967, one of their generals told a British newspaper that 'to buy guns you must have money. In these mountains, the only money is opium.'<br>*say:* "In nineteen sixty-seven, one of their generals told a British newspaper that to buy guns you must have money. In these mountains, the only money is opium." | ၁၉၆၇ မှာ သူတို့ရဲ့ \| ဗိုလ်ချုပ် တစ်ဦးက \| ဗြိတိသျှ သတင်းစာ တစ်စောင်ကို \| “သေနတ် ဝယ်ဖို့ ငွေ ရှိရမယ်။ \| ဒီ တောင်တန်းတွေမှာ \| တစ်ခုတည်းသော ငွေက \| ဘိန်းပဲ” လို့ ပြောခဲ့ပါတယ်။ | **"The only money is *opium*"** · Quote card, word for word, with the words before it in small type ("...an army must have guns, and to buy guns you must have money"). Source line: "Gen. Duan Xiwen, KMT 5th Army · Weekend Telegraph (London), 10 Mar 1967 · quoted in Lintner 2000 and McCoy 1972". | ESTABLISHED (quote, attributed) | K09 |
| 34 | 4:04 | In 1953, Burma took its complaint to the United Nations. On 23 April, the General Assembly voted 59 to 0, with one abstention, that the foreign forces must be disarmed and interned, or leave.<br>*say:* "In nineteen fifty-three, Burma took its complaint to the United Nations. On the twenty-third of April, the General Assembly voted fifty-nine to nothing, with one abstention, that the foreign forces must be disarmed and interned, or leave." | ၁၉၅၃ မှာ \| မြန်မာက ကုလသမဂ္ဂကို \| တိုင်ကြားခဲ့ပါတယ်။ \| ဧပြီ ၂၃ ရက်မှာ \| အထွေထွေ ညီလာခံက \| ထောက်ခံ ၅၉ မဲ၊ ကန့်ကွက် ၀ မဲ၊ \| ကြားနေ ၁ မဲနဲ့ \| နိုင်ငံခြား တပ်တွေကို \| လက်နက်သိမ်းပြီး \| ထိန်းသိမ်းထားရမယ်၊ \| ဒါမှမဟုတ် ထွက်ခွာရမယ်လို့ \| ဆုံးဖြတ်ခဲ့ပါတယ်။ | ***59* – 0 – 1** · Typeset card (RBS typesetting, labelled as such): "Complaint by the Union of Burma regarding aggression against it by the Government of the Republic of China". Then the tally builds: 59 · 0 · 1, card "Resolution 707 (VII) · 23 April 1953", key words "foreign forces" highlighted. Source line: UN Digital Library record 669592. No screenshots of UN pages (FACTCHECK §5). | ESTABLISHED | K11, K12 · FC §1 |
| 35 | 4:19 | The one abstention came from the Nationalists' own government, by then based on Taiwan. | ကြားနေ မဲ တစ်မဲကတော့ \| အဲဒီအချိန် ထိုင်ဝမ်မှာ \| အခြေစိုက်နေတဲ့ \| အမျိုးသားရေးဝါဒီတွေရဲ့ \| ကိုယ်ပိုင် အစိုးရဆီက \| လာခဲ့တာပါ။ | **The one *abstention*** · The "1" lights up: "Republic of China (Taiwan)". Source line: FRUS 1952–54, vol. XII, doc. 68. | ESTABLISHED | FC §1 (UN vote record; FRUS doc. 68) |
| 36 | 4:24 | Thousands of soldiers were flown out to Taiwan in 1953 and 1954. But thousands more stayed.<br>*say:* "Thousands of soldiers were flown out to Taiwan in nineteen fifty-three and nineteen fifty-four. But thousands more stayed." | ၁၉၅၃ နဲ့ ၁၉၅၄ မှာ \| စစ်သား ထောင်ချီကို \| ထိုင်ဝမ်ကို လေကြောင်းနဲ့ \| ပြန်ပို့ခဲ့ပါတယ်။ \| ဒါပေမဲ့ နောက်ထပ် ထောင်ချီက \| ကျန်ခဲ့ကြပါတယ်။ | **Thousands *stayed*** · Map: arrow Bangkok → Taiwan; most of the soldier icons stay in the hills. No figure for those who stayed (FACTCHECK K13). Small chip: "1961: about 4,000 more flown out after joint Burmese–Chinese attacks" (on screen only). | ESTABLISHED | K13, K15 |
| 37 | 4:31 | So, according to the historian Alfred McCoy and the journalist Bertil Lintner, the first big expansion of opium here came with a defeated foreign army.<br>*say:* "So, according to the historian Alfred McCoy and the journalist Bertil Lint-ner, the first big expansion of opium here came with a defeated foreign army." | ဒါကြောင့် သမိုင်းပညာရှင် \| Alfred McCoy နဲ့ \| သတင်းစာဆရာ \| Bertil Lintner တို့ရဲ့ အဆိုအရ \| ဒီဒေသမှာ ဘိန်း \| ပထမဆုံး အကြီးအကျယ် \| တိုးချဲ့လာတာဟာ \| ရှုံးနိမ့်ခဲ့တဲ့ \| နိုင်ငံခြား တပ်တစ်တပ်နဲ့အတူ \| ဖြစ်ခဲ့ပါတယ်။ | **A *foreign* army** · Text card with both names and their works: McCoy, The Politics of Heroin (1972; 2003) · Lintner, The Golden Triangle Opium Trade (2000). Tag ATTRIBUTED. Small note: "opium was already grown in Kokang and the Wa hills" (FACTCHECK F4). | ATTRIBUTED | FC fix 18, F4 · K07 |
| 38 | 4:41 | And the United States had supplied that army in secret. | ပြီးတော့ အဲဒီ တပ်ကို \| အမေရိကန်က \| လျှို့ဝှက်စွာ ထောက်ပံ့ခဲ့တာပါ။ | **Supplied in *secret*** · The dashed air route from Thailand returns and pulses. | ESTABLISHED | K05 |
| 39 | 4:45 | But armies come and go. Why did the trade outlast them? | ဒါပေမဲ့ တပ်တွေက \| လာလိုက် သွားလိုက်ပါပဲ။ \| ဘိန်း ကုန်သွယ်မှုက \| ဘာကြောင့် သူတို့ထက် \| ပိုကြာကြာ ရှင်သန်ခဲ့သလဲ။ | **Why did it *outlast* them?** · Soldier icons fade; the caravan paths stay lit. | — | (carried to Chapters 4–5) |

### Chapter 4: A secret war, and a name

*Loop:* Two small loops: how far did the CIA go? (answered with what is documented, what is disputed, and what has no reliable support); and the name, opened in Chapter 1, now closed.

| # | Time | English narration | Burmese subtitle | On screen (rough visual note) | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 40 | 4:50 | In the 1960s, in neighbouring Laos, the CIA backed an anti-communist army, supplied by an airline it secretly owned, called Air America.<br>*say:* "In the nineteen sixties, in neighbouring Laos, the C.I.A. backed an anti-communist army, supplied by an airline it secretly owned, called Air America." | ၁၉၆၀ ပြည့်လွန်နှစ်တွေမှာ \| အိမ်နီးချင်း လာအိုမှာ \| CIA က \| ကွန်မြူနစ် ဆန့်ကျင်ရေး \| တပ်တစ်တပ်ကို \| ကျောထောက်နောက်ခံ ပေးခဲ့ပြီး \| သူ လျှို့ဝှက် ပိုင်ဆိုင်တဲ့ \| Air America ဆိုတဲ့ \| လေကြောင်းလိုင်းက \| ထောက်ပံ့ပေးခဲ့ပါတယ်။ | **4 · A secret war, and a *name*** · Chapter card. Map with Laos highlighted. Then 'Air America Cap' (CIA, Flickr, public domain), caption "Air America cap · CIA Museum collection". Slow push-in. | ESTABLISHED | K27 |
| 41 | 4:59 | Some of America's allies in the region traded opium. That much is documented. | ဒေသတွင်းက အမေရိကန်ရဲ့ \| မဟာမိတ် တချို့ဟာ \| ဘိန်း ကုန်သွယ်ခဲ့ကြပါတယ်။ \| ဒီအချက်ကတော့ \| မှတ်တမ်း အထောက်အထား \| ရှိပါတယ်။ | **Documented** · Three-row evidence board appears; row 1 fills: "DOCUMENTED · the CIA armed and supplied the KMT and an army in Laos · some allies traded opium". | ESTABLISHED | FC fix 20 (documented) |
| 42 | 5:04 | The hard question is whether Americans knowingly helped to move it. | ခက်ခဲတဲ့ မေးခွန်းကတော့ \| အမေရိကန်တွေက \| သိသိနဲ့ ဘိန်းကို \| သယ်ယူရာမှာ ကူညီခဲ့သလား \| ဆိုတာပါ။ | **Did they *know*?** · Row 2 fills: "DISPUTED · did US personnel knowingly carry drugs?" | DISPUTED | FC fix 20 (contested) · C2 |
| 43 | 5:08 | The historian Alfred McCoy wrote that the CIA 'did not handle heroin, but it did provide its drug lord allies with transport, arms, and political protection.' | သမိုင်းပညာရှင် Alfred McCoy က \| CIA ဟာ \| “ဘိန်းဖြူကို \| ကိုင်တွယ်ခဲ့တာ မဟုတ်ပေမဲ့ \| သူ့ရဲ့ မူးယစ်ဂိုဏ်းခေါင်း \| မဟာမိတ်တွေကို \| သယ်ယူပို့ဆောင်ရေး၊ လက်နက်နဲ့ \| နိုင်ငံရေး အကာအကွယ်တွေ \| ပေးခဲ့တယ်” လို့ ရေးခဲ့ပါတယ်။ | **One historian's *view*** · Quote card, left side. Source line: "Alfred McCoy, The Politics of Heroin (2003), p.385". | DISPUTED (one view) | K27 |
| 44 | 5:19 | The historian William Leary, writing in the CIA's own journal, quoted a doctor who worked in Laos: American-owned airlines 'never knowingly transported opium'. | CIA ရဲ့ ကိုယ်ပိုင် ဂျာနယ်မှာ \| ရေးသားခဲ့တဲ့ \| သမိုင်းပညာရှင် William Leary က \| လာအိုမှာ အလုပ်လုပ်ခဲ့တဲ့ \| ဆရာဝန် တစ်ဦးရဲ့ စကားကို \| ကိုးကားပြီး \| အမေရိကန် ပိုင် \| လေကြောင်းလိုင်းတွေဟာ \| “ဘိန်းကို သိသိနဲ့ \| ဘယ်တုန်းကမှ မသယ်ခဲ့ဘူး” \| လို့ ဆိုခဲ့ပါတယ်။ | **Another *view*** · Quote card, right side, facing the first. Source line: "William M. Leary, Studies in Intelligence (the CIA's journal), 1999 · quoting Joseph Westermeyer". | DISPUTED (other view) | K27 |
| 45 | 5:28 | In 1972, the CIA's own inspector general found 'nothing to substantiate' the charges against the agency or its airline.<br>*say:* "In nineteen seventy-two, the C.I.A.'s own inspector general found nothing to substantiate the charges against the agency or its airline." | ၁၉၇၂ မှာ \| CIA ရဲ့ ကိုယ်ပိုင် \| စစ်ဆေးရေးမှူးချုပ်က \| အေဂျင်စီနဲ့ \| သူ့ လေကြောင်းလိုင်းအပေါ် \| စွပ်စွဲချက်တွေကို \| “အတည်ပြုစရာ ဘာမှ မတွေ့ဘူး” \| လို့ ဆိုခဲ့ပါတယ်။ | **The CIA's own *inquiry*** · Text card "CIA Inspector General, 1972 · 'nothing to substantiate'", tag ATTRIBUTED (the agency's own finding). Source line: CIA Reading Room. | ATTRIBUTED | K28 · FC fix 20 |
| 46 | 5:36 | There is no reliable evidence that the CIA ran the drug trade. But its support for armies that traded opium is on the record. | CIA က မူးယစ်ဆေး ကုန်သွယ်မှုကို \| လုပ်ကိုင်ခဲ့တယ်ဆိုတာ \| ယုံကြည်ရတဲ့ အထောက်အထား \| မရှိပါဘူး။ \| ဒါပေမဲ့ ဘိန်း ကုန်သွယ်ခဲ့တဲ့ \| တပ်တွေကို \| သူ ထောက်ပံ့ခဲ့တာကတော့ \| မှတ်တမ်းမှာ ရှိပါတယ်။ | **What the record *shows*** · Row 3 fills: "NO RELIABLE EVIDENCE · that the CIA ran the trade". Then row 1 glows again. | ESTABLISHED (support) · no reliable evidence (ran the trade) | C2 · FC fix 20 |
| 47 | 5:46 | And the name? 'Golden Triangle' came into use in July 1971, and it is credited to Marshall Green, a senior US diplomat for East Asia.<br>*say:* "And the name? Golden Triangle came into use in July nineteen seventy-one, and it is credited to Marshall Green, a senior U.S. diplomat for East Asia." | နာမည်ကရော။ \| ရွှေတြိဂံ ဆိုတဲ့ နာမည်ဟာ \| ၁၉၇၁ ဇူလိုင်မှာ \| စတင် သုံးစွဲလာခဲ့ပြီး \| အရှေ့အာရှဆိုင်ရာ \| အမေရိကန် အကြီးတန်း သံတမန် \| Marshall Green က \| ပေးခဲ့တဲ့ နာမည်လို့ \| ယူဆကြပါတယ်။ | **July *1971*** · 'Marshall Green.png' (US Government, 1965, public domain), small, in a frame. Caption "Marshall Green, US Assistant Secretary of State for East Asian and Pacific Affairs". Typographic motion graphic of the name; no fake magazine cover (FACTCHECK). | ESTABLISHED | G03, G04 · FC fix 9 |
| 48 | 5:56 | According to the journalist Bertil Lintner, Green was making a point: most of the region's opium was not grown in China, as Washington had once claimed.<br>*say:* "According to the journalist Bertil Lint-ner, Green was making a point: most of the region's opium was not grown in China, as Washington had once claimed." | သတင်းစာဆရာ \| Bertil Lintner ရဲ့ အဆိုအရ \| Green က \| ဒီဒေသရဲ့ ဘိန်း အများစုဟာ \| အမေရိကန် အစိုးရက \| တစ်ချိန်က ပြောခဲ့သလို \| တရုတ်မှာ စိုက်တာ မဟုတ်ဘူး \| ဆိုတာကို ထောက်ပြနေတာပါ။ | **Not grown in *China*** · Map: a triangle drawn over the tripoint; China's border dims. Source line: Lintner, GIJN, 2022. Tag ATTRIBUTED. | ATTRIBUTED | G05 |
| 49 | 6:06 | That same month, President Nixon announced that he would visit China. | အဲဒီလထဲမှာပဲ \| သမ္မတ Nixon က \| တရုတ်ကို သွားရောက်မယ်လို့ \| ကြေညာခဲ့ပါတယ်။ | **15 July 1971** · Date card "15 July 1971 · Nixon announces his visit to China". Text only. | ESTABLISHED | G05 · FC G05 |
| 50 | 6:11 | And the gold? In 2000, Lintner himself had written that the name came from gold. In 2022, he corrected that: gold was used to pay for opium, but it 'was not how and why the area got its name'.<br>*say:* "And the gold? In two thousand, Lintner himself had written that the name came from gold. In twenty twenty-two, he corrected that: gold was used to pay for opium, but it was not how and why the area got its name." | ရွှေကရော။ \| ၂၀၀၀ ခုနှစ်မှာ \| Lintner ကိုယ်တိုင်က \| နာမည်ဟာ ရွှေကနေ လာတယ်လို့ \| ရေးခဲ့ဖူးပါတယ်။ \| ၂၀၂၂ မှာတော့ \| ဘိန်းဖိုးကို ရွှေနဲ့ ပေးခဲ့ပေမဲ့ \| အဲဒါဟာ “ဒီဒေသ နာမည်ရလာတဲ့ \| ပုံနဲ့ အကြောင်းရင်း မဟုတ်ဘူး” \| လို့ ပြင်ဆင် ရေးသားခဲ့ပါတယ်။ | **The writer *corrected* it** · The Chapter 1 claim card returns. Two dated cards side by side: "2000: 'hence the area's nickname'" and "2022: 'not how and why the area got its name'". Same author. Tag DISPUTED on the gold story. | DISPUTED | G06 · FC fix 10 |
| 51 | 6:27 | So even the name, it seems, came out of Cold War diplomacy. | ဒါကြောင့် နာမည်ကိုယ်တိုင်တောင် \| စစ်အေးခေတ် သံတမန်ရေးကနေ \| ပေါ်ထွက်လာခဲ့ပုံ ရပါတယ်။ | **A Cold War *name*** · GOLDEN TRIANGLE type settles over the 1989 CIA map. Tag OPINION. | OPINION | Our reading of G03–G06 |

### Chapter 5: A state at war with itself

*Loop:* Small loop: why were the two most famous opium traders charged with crimes against the state, but never with drugs? Closed by THE REVEAL (1963: the state let militias move opium on government roads, and both men had commanded these militias).

| # | Time | English narration | Burmese subtitle | On screen (rough visual note) | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 52 | 6:32 | Back in Burma, the government was fighting wars of its own. | မြန်မာပြည်ဘက်မှာတော့ \| အစိုးရဟာ \| ကိုယ်ပိုင် စစ်ပွဲတွေကို \| တိုက်နေရပါတယ်။ | **5 · A state at war with *itself*** · Chapter card. Map of Myanmar with Shan State. | — | K18 |
| 53 | 6:36 | In 1959, the first battles broke out between the army and Shan rebels, the same year the Shan princes gave up their powers.<br>*say:* "In nineteen fifty-nine, the first battles broke out between the army and Shan rebels, the same year the Shan princes gave up their powers." | ၁၉၅၉ မှာ \| စစ်တပ်နဲ့ ရှမ်း သူပုန်တွေကြား \| ပထမဆုံး တိုက်ပွဲတွေ \| ဖြစ်ပွားခဲ့ပြီး \| အဲဒီနှစ်မှာပဲ \| ရှမ်း စော်ဘွားတွေဟာ \| သူတို့ရဲ့ အာဏာတွေကို \| စွန့်လွှတ်ခဲ့ကြပါတယ်။ | **1959** · Date card; the 1906 Shan ministers photo returns briefly, dimmed, caption "Ministers of a Shan chief, 1906". | ESTABLISHED | K18 |
| 54 | 6:46 | In 1962, the army seized power in a coup. Its policy, called the Burmese Way to Socialism, nationalised business, and a black market took over.<br>*say:* "In nineteen sixty-two, the army seized power in a coup. Its policy, called the Burmese Way to Socialism, nationalised business, and a black market took over." | ၁၉၆၂ မှာ \| စစ်တပ်က အာဏာသိမ်းခဲ့ပါတယ်။ \| မြန်မာ့နည်းမြန်မာ့ဟန် ဆိုရှယ်လစ်စနစ် \| လို့ ခေါ်တဲ့ သူ့ မူဝါဒက \| စီးပွားရေး လုပ်ငန်းတွေကို \| ပြည်သူပိုင် သိမ်းခဲ့ပြီး \| မှောင်ခိုဈေးကွက်က \| နေရာယူသွားပါတယ်။ | **1962 · the *coup*** · Date card "2 March 1962 · army coup". Text card "the Burmese Way to Socialism". Shop-shutter icon, then arrows to the borders ("black market"). Optional on-screen quote, tag OPINION: a Shan nationalist leader, Chao Tzang Yawnghwe (1987), said it "delivered the economy into the hands of the opium traffickers". | ESTABLISHED | K18, K19 |
| 55 | 6:56 | Then China stepped in. From 1968, it armed the Communist Party of Burma, a communist insurgency with its own army, along the Chinese border.<br>*say:* "Then China stepped in. From nineteen sixty-eight, it armed the Communist Party of Burma, a communist insurgency with its own army, along the Chinese border." | ပြီးတော့ တရုတ် ဝင်လာပါတယ်။ \| ၁၉၆၈ ကစပြီး \| ကိုယ်ပိုင် တပ်ရှိတဲ့ \| ကွန်မြူနစ် သူပုန် အဖွဲ့ဖြစ်တဲ့ \| ဗမာပြည်ကွန်မြူနစ်ပါတီကို \| တရုတ် နယ်စပ်တလျှောက်မှာ \| လက်နက် ထောက်ပံ့ခဲ့ပါတယ်။ | **China arms the *communists*** · Map: the Communist Party of Burma base area shaded along the Yunnan border, label "backed by China from 1968 into the late 1970s". Other rebel areas pulse at the same time. | ESTABLISHED | K24 · FC fix 30 |
| 56 | 7:06 | Two of the most famous names in the opium trade rose in these same hills. | ဘိန်း ကုန်သွယ်မှုမှာ \| နာမည်အကြီးဆုံး \| လူ နှစ်ဦးဟာ \| ဒီ တောင်တန်းတွေထဲမှာပဲ \| ထင်ပေါ်လာခဲ့ကြပါတယ်။ | **Two famous *names*** · Two empty name frames (no photos: the 'Khun Sa 1974' image is rejected, FACTCHECK §5). | ESTABLISHED | D01, D04 |
| 57 | 7:12 | One was Khun Sa. In 1967, his opium caravan crossed into Laos, where Nationalist remnants attacked it.<br>*say:* "One was Koon Sah. In nineteen sixty-seven, his opium caravan crossed into Laos, where Nationalist remnants attacked it." | တစ်ဦးက Khun Sa ပါ။ \| ၁၉၆၇ မှာ \| သူ့ ဘိန်း ကုန်တင်တန်းဟာ \| လာအိုထဲ ဖြတ်ဝင်သွားတော့ \| ကျန်ရစ်ခဲ့တဲ့ \| အမျိုးသားရေးဝါဒီ တပ်တွေက \| တိုက်ခိုက်ခဲ့ပါတယ်။ | **Khun Sa (1934–2007)** · Name frame 1 fills with text only: "Khun Sa (1934–2007)". Animated map: caravan route from Shan State across the Mekong into Laos. No battle reconstruction (FACTCHECK K25). | ESTABLISHED | K25, D01 |
| 58 | 7:20 | Then a Lao army general bombed both sides and took the opium himself. | ပြီးတော့ လာအို တပ်မတော်က \| ဗိုလ်ချုပ် တစ်ဦးက \| နှစ်ဖက်စလုံးကို ဗုံးကြဲပြီး \| ဘိန်းကို ကိုယ်တိုင် \| သိမ်းယူသွားခဲ့ပါတယ်။ | **Both sides *bombed*** · Map only: two arrow groups meet; a third symbol closes over both. Chips: "a Shan opium caravan" · "Chinese Nationalist remnants" · "Royal Lao Army" (the caravan's militia status is held back to the reveal). Source line: McCoy 1972, pp.322–329 · Gibson 2011, ch.21. | ESTABLISHED | K25 |
| 59 | 7:25 | Two years later, Burma's government arrested Khun Sa. The charge was treason, for his contacts with rebels, not drug trafficking.<br>*say:* "Two years later, Burma's government arrested Koon Sah. The charge was treason, for his contacts with rebels, not drug trafficking." | နှစ်နှစ်အကြာမှာ \| မြန်မာ အစိုးရက \| Khun Sa ကို ဖမ်းဆီးခဲ့ပါတယ်။ \| စွဲချက်ကတော့ \| မူးယစ်ဆေး ကုန်ကူးမှု မဟုတ်ဘဲ \| သူပုန်တွေနဲ့ \| ဆက်သွယ်မှုအတွက် \| နိုင်ငံတော် သစ္စာဖောက်မှု \| ဖြစ်ပါတယ်။ | **Charge: *treason*** · Stamp on frame 1: "1969 · arrested · charge: treason" and a struck-through "drug trafficking". | ESTABLISHED | D01 |
| 60 | 7:33 | The other, Lo Hsing Han, was arrested in Thailand in 1973 and sentenced to death in Burma for insurrection, not for drugs.<br>*say:* "The other, Law Sing Hahn, was arrested in Thailand in nineteen seventy-three and sentenced to death in Burma for insurrection, not for drugs." | နောက်တစ်ဦးဖြစ်တဲ့ \| Lo Hsing Han ကို \| ၁၉၇၃ မှာ ထိုင်းမှာ \| ဖမ်းဆီးခဲ့ပြီး \| မြန်မာပြည်မှာ \| မူးယစ်ဆေးအတွက် မဟုတ်ဘဲ \| သူပုန်ထမှုအတွက် \| သေဒဏ် ချမှတ်ခဲ့ပါတယ်။ | **Charge: *insurrection*** · Frame 2: "Lo Hsing Han (died 2013)" (no birth year, FACTCHECK fix 27). Stamp "1973 · arrested · charge: insurrection", struck-through "drugs". | ESTABLISHED | D04 |
| 61 | 7:42 | Why would a government charge two famous opium traders with crimes against the state, but not with drugs? | အစိုးရ တစ်ရပ်က \| နာမည်ကြီး ဘိန်း ကုန်သည် \| နှစ်ဦးကို \| မူးယစ်ဆေးနဲ့ မဟုတ်ဘဲ \| နိုင်ငံတော်အပေါ် ပြစ်မှုတွေနဲ့ \| ဘာကြောင့် စွဲချက်တင်ရတာလဲ။ | **Why *not* drugs?** · Both struck-through stamps side by side. Black frame, the question in type. | — | (reveal set-up) |
| 62 | 7:49 | The answer lies in how the government chose to fight its rebels. It is also the clearest answer to the question we started with. | အဖြေက \| အစိုးရဟာ သူပုန်တွေကို \| ဘယ်လို တိုက်ဖို့ \| ရွေးချယ်ခဲ့သလဲ \| ဆိုတာမှာ ရှိပါတယ်။ \| ဒါဟာ ကျွန်တော်တို့ စခဲ့တဲ့ \| မေးခွန်းအတွက်လည်း \| အရှင်းဆုံး အဖြေပါ။ | **The *decision*** · Music drops to a single low note. The blurred "19__ · ???" card from the promise returns. | — | (reveal set-up) |
| 63 | 7:59 | In 1963, Burma's own government created local militias and let them move opium on government roads and through government towns, as long as they fought the rebels.<br>*say:* "In nineteen sixty-three, Burma's own government created local militias and let them move opium on government roads and through government towns, as long as they fought the rebels." | ၁၉၆၃ မှာ \| မြန်မာ့ ကိုယ်ပိုင် အစိုးရက \| ဒေသခံ ပြည်သူ့စစ်တွေကို \| ဖွဲ့စည်းပြီး \| သူပုန်တွေကို \| တိုက်ခိုက်ပေးသရွေ့ \| အစိုးရ လမ်းတွေ၊ \| အစိုးရ မြို့တွေကို ဖြတ်ပြီး \| ဘိန်း သယ်ယူခွင့် \| ပေးခဲ့ပါတယ်။ | ****THE REVEAL** · 1963** · THE REVEAL. The card unblurs: "1963 · Ka Kwe Ye ('defence') militias · may use government roads and towns · in return: fight the rebels" (an RBS summary card, labelled as a summary, not an original document). Map: government roads light up through Shan State. Source line: Lintner 2000, pp.10, 12 · McCoy 1972 · Mannheim Pro-Government Militias Database. Two seconds of silence after the line. | ESTABLISHED | K23 |
| 64 | 8:10 | For ten years, until the militias were disbanded in 1973, part of the opium trade ran with the government's unofficial permission, even though the law banned it.<br>*say:* "For ten years, until the militias were disbanded in nineteen seventy-three, part of the opium trade ran with the government's unofficial permission, even though the law banned it." | ၁၉၇၃ မှာ \| ဒီ ပြည်သူ့စစ်တွေကို \| ဖျက်သိမ်းလိုက်တဲ့အထိ \| ဆယ်နှစ်ကြာအောင် \| ဥပဒေက တားမြစ်ထားပေမဲ့ \| ဘိန်း ကုန်သွယ်မှုရဲ့ \| တစ်စိတ်တစ်ပိုင်းဟာ \| အစိုးရရဲ့ \| တရားဝင် မဟုတ်တဲ့ ခွင့်ပြုချက်နဲ့ \| လည်ပတ်ခဲ့ပါတယ်။ | **1963–1973** · Timeline bar 1963 → 1973 fills; stamp "disbanded 1973". | ESTABLISHED | K23 (Lintner 2000, pp.10–12) · FC script fix 1 |
| 65 | 8:21 | Both men had commanded these government militias. For the government, it seems, the opium itself was not the problem. | လူ နှစ်ဦးစလုံးဟာ \| ဒီ အစိုးရ ပြည်သူ့စစ်တွေရဲ့ \| တပ်မှူးတွေ ဖြစ်ခဲ့ကြပါတယ်။ \| အစိုးရအတွက်တော့ \| ဘိန်း ကိုယ်တိုင်က \| ပြဿနာ မဟုတ်ခဲ့ပုံ ရပါတယ်။ | **Government *commanders*** · Both name frames gain the same badge: "commanded a government militia". Tags: ESTABLISHED, then OPINION on the second sentence. | ESTABLISHED · OPINION (second sentence) | D01, D04, K23 · FC script fix 2 |
| 66 | 8:29 | Both were later freed. In 1989, a US grand jury indicted Khun Sa on heroin charges, but after he surrendered to Myanmar's military government in 1996, he was never sent to the United States.<br>*say:* "Both were later freed. In nineteen eighty-nine, a U.S. grand jury indicted Koon Sah on heroin charges, but after he surrendered to Myanmar's military government in nineteen ninety-six, he was never sent to the United States." | နှစ်ဦးစလုံး \| နောက်ပိုင်းမှာ \| လွတ်မြောက်လာခဲ့ကြပါတယ်။ \| ၁၉၈၉ မှာ \| အမေရိကန် ဂျူရီ အဖွဲ့ကြီးက \| Khun Sa ကို \| ဘိန်းဖြူ စွဲချက်တွေနဲ့ \| တရားစွဲခဲ့ပေမဲ့ \| ၁၉၉၆ မှာ \| သူ မြန်မာ စစ်အစိုးရထံ \| လက်နက်ချပြီးနောက် \| အမေရိကန်ကို \| ဘယ်တော့မှ လွှဲမပေးခဲ့ပါဘူး။ | **Never *extradited*** · '1985 at Mae Sai-Tachileik Bridge. Spielvogel Archiv.jpg' (CC BY-SA 3.0), caption "Thai–Burmese border bridge, 1985 (date as given by the photographer)"; crowd at a distance only. Then two date cards: "Dec 1989 · indicted (made public Mar 1990)" · "Jan 1996 · surrender". Source line: AP, March 1990. | ESTABLISHED | D01, D02 as corrected · FC fix 5 |
| 67 | 8:43 | And even Khun Sa was not the whole system. According to Lintner, his convoys also carried opium for merchants who lived openly in government-held market towns.<br>*say:* "And even Koon Sah was not the whole system. According to Lint-ner, his convoys also carried opium for merchants who lived openly in government-held market towns." | Khun Sa ကိုယ်တိုင်တောင် \| စနစ် တစ်ခုလုံး မဟုတ်ပါဘူး။ \| Lintner ရဲ့ အဆိုအရ \| သူ့ ကုန်တင်တန်းတွေဟာ \| အစိုးရ ထိန်းချုပ်တဲ့ ဈေးမြို့တွေမှာ \| ပွင့်ပွင့်လင်းလင်း နေထိုင်ကြတဲ့ \| ကုန်သည်တွေရဲ့ ဘိန်းကိုပါ \| သယ်ဆောင်ပေးခဲ့ပါတယ်။ | **Not the whole *system*** · Opium chain, stick-figure style, labelled "Illustration": merchants (government-held towns) → militia convoys → Thai border. No faces. Source line: Lintner 2000, pp.10–11. | ATTRIBUTED | K23 (Lintner 2000, pp.10–11) · C4 · FC script fix 6 (replaces the D03 line) |

### Chapter 6: Ceasefires and pills

*Loop:* Small loop: when the Cold War ended, did the trade end too? Closed with 'It adapted'.

| # | Time | English narration | Burmese subtitle | On screen (rough visual note) | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 68 | 8:54 | When the Cold War ended, did the drug trade end with it? | စစ်အေး ပြီးဆုံးသွားတော့ \| မူးယစ်ဆေး ကုန်သွယ်မှုလည်း \| အတူ ပြီးဆုံးသွားသလား။ | **6 · Ceasefires and *pills*** · Chapter card. | — | (small loop) |
| 69 | 8:58 | In 1989, a year after the military crushed a nationwide democracy uprising, the Communist Party of Burma collapsed when its own soldiers mutinied.<br>*say:* "In nineteen eighty-nine, a year after the military crushed a nationwide democracy uprising, the Communist Party of Burma collapsed when its own soldiers mutinied." | ၁၉၈၉ မှာ \| စစ်တပ်က \| တစ်နိုင်ငံလုံး \| ဒီမိုကရေစီ အရေးတော်ပုံကို \| နှိမ်နင်းပြီး \| တစ်နှစ်အကြာမှာ \| ဗမာပြည်ကွန်မြူနစ်ပါတီဟာ \| သူ့ စစ်သားတွေ ပုန်ကန်လို့ \| ပြိုလဲသွားခဲ့ပါတယ်။ | **April 1989 · the *split*** · Date card "1988 · uprising crushed" (no crackdown images). Then the 1968–89 base area breaks into four pieces (labels on screen only: UWSA, MNDAA, NDAA, NDA-K). | ESTABLISHED | P03, P05 |
| 70 | 9:08 | The military government quickly agreed ceasefires with the new armed groups. According to Lintner, they were given unofficial permission to do 'any kind of business'.<br>*say:* "The military government quickly agreed ceasefires with the new armed groups. According to Lint-ner, they were given unofficial permission to do any kind of business." | စစ်အစိုးရက \| လက်နက်ကိုင် အဖွဲ့သစ်တွေနဲ့ \| အမြန် \| အပစ်အခတ်ရပ်စဲရေး \| ချုပ်ဆိုခဲ့ပါတယ်။ \| Lintner ရဲ့ အဆိုအရ \| သူတို့ဟာ \| “ဘယ်လို စီးပွားရေးမျိုးမဆို” \| လုပ်ခွင့်ကို \| တရားဝင် မဟုတ်ဘဲ \| ရခဲ့ကြပါတယ်။ | **"Any kind of *business*"** · Text card with the quoted words highlighted; source line "Lintner 2000, pp.16–17". The same pattern is described by Meehan (2011) and Crisis Group (2019). | ATTRIBUTED | P04 · FC script fix 7 |
| 71 | 9:18 | In such remote, underdeveloped hills, he wrote, that inevitably meant opium production. | ဒီလို ဝေးလံပြီး \| ဖွံ့ဖြိုးမှု နည်းတဲ့ \| တောင်တန်းတွေမှာ \| အဲဒါဟာ မလွဲမသွေ \| ဘိန်း ထုတ်လုပ်မှုကို \| ဆိုလိုတယ်လို့ \| သူ ရေးခဲ့ပါတယ်။ | **That meant *opium*** · Relief map of the Shan hills, with US estimates as a bar chart: 836 t (1987) → 2,340 t (1995), tag ESTIMATE, source line "US State Department INCSR, via Lintner 2000" (on screen only). | ATTRIBUTED | P04 · P01 (on screen) |
| 72 | 9:23 | By the UN's count, in 1990 Southeast Asia produced more than half of the world's illicit opium, most of it in Myanmar.<br>*say:* "By the U.N.'s count, in nineteen ninety Southeast Asia produced more than half of the world's illicit opium, most of it in Myanmar." | ကုလသမဂ္ဂရဲ့ စာရင်းအရ \| ၁၉၉၀ မှာ \| ကမ္ဘာ့ တရားမဝင် ဘိန်းရဲ့ \| ထက်ဝက်ကျော်ကို \| အရှေ့တောင်အာရှက \| ထုတ်လုပ်ခဲ့ပြီး \| အများစုက \| မြန်မာနိုင်ငံမှာ ဖြစ်ပါတယ်။ | **More than *half*** · World map (the 1989 CIA map): the Golden Triangle area glows; a half-filled circle "> 50% · Southeast Asia · 1990". Source line: UNODC. | ESTIMATE | P02 · FC fix 22 · "Golden Crescent" dropped (FC script stage) |
| 73 | 9:32 | Across the river, Thailand took a different path. Today, UN surveys find very little poppy there. Crop-replacement projects, enforcement and economic growth all played a part.<br>*say:* "Across the river, Thailand took a different path. Today, U.N. surveys find very little poppy there. Crop-replacement projects, enforcement and economic growth all played a part." | မြစ်ရဲ့ တစ်ဖက်မှာ \| ထိုင်းက တခြား လမ်းကို \| ရွေးခဲ့ပါတယ်။ \| ဒီနေ့ ကုလသမဂ္ဂ စစ်တမ်းတွေက \| အဲဒီမှာ ဘိန်းပင် \| အလွန်နည်းနည်းပဲ တွေ့ပါတယ်။ \| အစားထိုး သီးနှံ စီမံကိန်းတွေ၊ \| ဥပဒေ စိုးမိုးရေးနဲ့ \| စီးပွားရေး တိုးတက်မှု \| အားလုံးက \| အထောက်အကူ ဖြစ်ခဲ့ပါတယ်။ | **Coffee instead of *poppy*** · Date chips "opium smoking banned 1958–59". Then 'Maejantai Chiang Rai province 02/04/05.JPG' (Takeaway, CC BY-SA 3.0, 2011): coffee drying, nursery, ripe cherries; no faces. Caption "Coffee, Chiang Rai province, Thailand, 2011". Neutral wording on the royal projects (FACTCHECK §4). | ESTABLISHED | H15, L02, L03, F7 · FC fix 17 |
| 74 | 9:42 | And the trade moved next door. | ပြီးတော့ ကုန်သွယ်မှုက \| အိမ်နီးချင်းဆီ \| ရွှေ့သွားပါတယ်။ | **It moved *next door*** · Map: an arrow slides from northern Thailand across the border into Shan State. | ESTABLISHED | C8 · FC fix 17 |
| 75 | 9:45 | By 2007, UN figures show, the region's share of world opium had fallen to about 5 percent.<br>*say:* "By two thousand seven, U.N. figures show, the region's share of world opium had fallen to about five percent." | ကုလသမဂ္ဂ ကိန်းဂဏန်းတွေအရ \| ၂၀၀၇ ရောက်တော့ \| ကမ္ဘာ့ ဘိန်းမှာ \| ဒီဒေသရဲ့ ဝေစုဟာ \| ၅ ရာခိုင်နှုန်းလောက်အထိ \| ကျဆင်းသွားခဲ့ပါတယ်။ | **Down to *≈ 5%*** · Share bars: about one-third (1998) → about 5% (2007), source line UNODC via TNI 2008. Then a wide valley ('Maejantai Chiang Rai province 06.JPG', no people). Optional on-screen note: "The fall 'caused major suffering' among former poppy-growing communities · Transnational Institute, 2008". | ESTIMATE | P02 (P12 on screen) |
| 76 | 9:52 | Meanwhile, methamphetamine was rising. In 2019, the International Crisis Group, a conflict research organisation, reported that the methamphetamine business in Shan State had grown far bigger than the area's formal economy.<br>*say:* "Meanwhile, methamphetamine was rising. In twenty nineteen, the International Crisis Group, a conflict research organisation, reported that the methamphetamine business in Shan State had grown far bigger than the area's formal economy." | တစ်ချိန်တည်းမှာ \| စိတ်ကြွဆေး \| တိုးလာနေပါတယ်။ \| ၂၀၁၉ မှာ \| International Crisis Group \| ဆိုတဲ့ ပဋိပက္ခ သုတေသန အဖွဲ့က \| ရှမ်းပြည်နယ်က \| စိတ်ကြွဆေး လုပ်ငန်းဟာ \| ဒေသရဲ့ တရားဝင် စီးပွားရေးထက် \| အများကြီး ပိုကြီးလာပြီလို့ \| အစီရင်ခံခဲ့ပါတယ်။ | **Bigger than the *economy*** · Two blocks: a small "formal economy" block beside a much larger "methamphetamine business" block (schematic, no numbers). Text only: no labs, no drugs. Source lines: Crisis Group, Fire and Ice, 2019 · Lintner 2000 (meth from the 1990s). | ATTRIBUTED | M11, P14 · FC script fix 8 |
| 77 | 10:05 | In February 2021, Myanmar's military seized power from the elected government.<br>*say:* "In February twenty twenty-one, Myanmar's military seized power from the elected government." | ၂၀၂၁ ဖေဖော်ဝါရီမှာ \| မြန်မာ့ စစ်တပ်က \| ရွေးကောက်တင်မြှောက်ခံ အစိုးရဆီက \| အာဏာ သိမ်းယူခဲ့ပါတယ်။ | **1 February *2021*** · Date card "1 February 2021 · coup". Map of Myanmar. | ESTABLISHED | BLUEPRINT §1 first mention |
| 78 | 10:10 | By 2022, the UN found that poppy fields had grown by a third, and the estimated harvest had nearly doubled. A UN drugs official linked the rise to the 'economic, security and governance disruptions' that followed.<br>*say:* "By twenty twenty-two, the U.N. found that poppy fields had grown by a third, and the estimated harvest had nearly doubled. A U.N. drugs official linked the rise to the economic, security and governance disruptions that followed." | ၂၀၂၂ ရောက်တော့ \| ဘိန်းခင်းတွေ \| သုံးပုံ တစ်ပုံ တိုးလာပြီး \| ခန့်မှန်း ထွက်ရှိမှုဟာ \| နှစ်ဆနီးပါး ဖြစ်လာတာကို \| ကုလသမဂ္ဂက တွေ့ရှိခဲ့ပါတယ်။ \| ကုလသမဂ္ဂ မူးယစ်ဆေး \| အရာရှိ တစ်ဦးက \| ဒီ တိုးလာမှုကို \| နောက်ပိုင်း ဖြစ်လာတဲ့ \| “စီးပွားရေး၊ လုံခြုံရေးနဲ့ \| အုပ်ချုပ်ရေး ပြတ်တောက်မှုတွေ” နဲ့ \| ဆက်စပ်ပြခဲ့ပါတယ်။ | **+33% · nearly *×2*** · Chart (redrawn by RBS from UNODC): area 30,200 → 40,100 ha; production 423 → 790 t. Tag ESTIMATE. Then the quote card, tag ATTRIBUTED, source line "Jeremy Douglas, UNODC, January 2023". | ESTIMATE · ATTRIBUTED | M02 |
| 79 | 10:25 | From 2023 to 2025, the UN ranked Myanmar as the world's largest opium producer.<br>*say:* "From twenty twenty-three to twenty twenty-five, the U.N. ranked Myanmar as the world's largest opium producer." | ၂၀၂၃ ကနေ ၂၀၂၅ အထိ \| ကုလသမဂ္ဂက မြန်မာကို \| ကမ္ဘာ့ အကြီးဆုံး \| ဘိန်း ထုတ်လုပ်သူအဖြစ် \| သတ်မှတ်ခဲ့ပါတယ်။ | **Largest, *2023–2025*** · Chart: Myanmar and Afghanistan production lines, 2021–2025, crossing in 2023 (1,080 t against about 330 t). Source line: UNODC World Drug Report 2026. | ESTABLISHED (UNODC's assessment) | M04, M08 · FC fix 3 |
| 80 | 10:31 | In 2026, Myanmar still had more land under poppy than Afghanistan, its largest area in more than twenty years. But Afghanistan's harvest rebounded to an estimated 1,466 tonnes, more than Myanmar's estimated 980.<br>*say:* "In twenty twenty-six, Myanmar still had more land under poppy than Afghanistan, its largest area in more than twenty years. But Afghanistan's harvest rebounded to an estimated one thousand four hundred and sixty-six tonnes, more than Myanmar's estimated nine hundred and eighty." | ၂၀၂၆ မှာ \| မြန်မာဟာ \| အာဖဂန်နစ္စတန်ထက် \| ဘိန်းစိုက်မြေ \| ပိုများနေဆဲဖြစ်ပြီး \| နှစ် နှစ်ဆယ်ကျော်အတွင်း \| အကျယ်ဆုံး ဖြစ်ပါတယ်။ \| ဒါပေမဲ့ အာဖဂန်နစ္စတန်ရဲ့ \| ထွက်ရှိမှုက ခန့်မှန်းခြေ \| တန် ၁,၄၆၆ အထိ \| ပြန်တက်လာပြီး \| မြန်မာရဲ့ ခန့်မှန်းခြေ ၉၈၀ ထက် \| ပိုများပါတယ်။ | **2026: a *split* picture** · Two pairs of bars: area (Myanmar 58,100 ha, Afghanistan just over 43,000 ha) and production (Myanmar about 980 t, Afghanistan about 1,466 t). Tag ESTIMATE. Source lines: UNODC Myanmar Opium Survey 2026 (Dec 2026) · UNODC Afghanistan Opium Survey 2026 (Oct 2026). Never "Myanmar is the largest producer". | ESTIMATE | M07, M09 · FC fixes 1 and 3 |
| 81 | 10:48 | Meanwhile, authorities across East and Southeast Asia seized a record 349 tonnes of methamphetamine in 2025, up almost 50 percent in a year.<br>*say:* "Meanwhile, authorities across East and Southeast Asia seized a record three hundred and forty-nine tonnes of methamphetamine in twenty twenty-five, up almost fifty percent in a year." | တစ်ချိန်တည်းမှာ \| အရှေ့အာရှနဲ့ \| အရှေ့တောင်အာရှ တစ်ဝှမ်းက \| အာဏာပိုင်တွေဟာ \| ၂၀၂၅ မှာ \| စိတ်ကြွဆေး တန် ၃၄၉ ကို \| စံချိန်တင် ဖမ်းဆီးရမိခဲ့ပြီး \| တစ်နှစ်အတွင်း \| ၅၀ ရာခိုင်နှုန်းနီးပါး \| တိုးလာခဲ့ပါတယ်။ | ***349* tonnes seized** · Bar chart of seizures: 171.5 t (2021) · 236 t (2024) · 349 t (2025). Label "seized", never "produced". Source line: UNODC, Synthetic Drugs in East and Southeast Asia, June 2026. No seizure photos. | ESTABLISHED | M13 · FC fix 24 |
| 82 | 10:59 | Back at the river, the casino towers stand in a special economic zone that Laos leased in 2007, for 99 years, to a Hong Kong-registered company.<br>*say:* "Back at the river, the casino towers stand in a special economic zone that Laos leased in two thousand seven, for ninety-nine years, to a Hong Kong-registered company." | မြစ်ဘက် ပြန်သွားရင် \| ကာစီနို မိုးမျှော်တိုက်တွေဟာ \| လာအိုက ၂၀၀၇ မှာ \| ဟောင်ကောင်မှာ \| မှတ်ပုံတင်ထားတဲ့ \| ကုမ္ပဏီ တစ်ခုကို \| နှစ် ၉၉ ငှားရမ်းပေးခဲ့တဲ့ \| အထူး စီးပွားရေး ဇုန်ထဲမှာ \| ရှိပါတယ်။ | **A *99-year* lease** · 'Kapok Star Hotel - view of building.jpg' (Millethills, CC0, 2024), building only, caption "Casino building, Golden Triangle Special Economic Zone, Laos, 2024". Chip "special economic zone: a zone with its own rules and low taxes for investors". No company or person named on screen. | ESTABLISHED | G10 · owner default 2 |
| 83 | 11:10 | In 2018, the US Treasury sanctioned that company, accusing its network of drug, human and wildlife trafficking. The company has rejected the allegations.<br>*say:* "In twenty eighteen, the U.S. Treasury sanctioned that company, accusing its network of drug, human and wildlife trafficking. The company has rejected the allegations." | ၂၀၁၈ မှာ \| အမေရိကန် \| ဘဏ္ဍာရေး ဌာနက \| အဲဒီ ကုမ္ပဏီကို \| ပိတ်ဆို့ အရေးယူခဲ့ပြီး \| သူ့ ကွန်ရက်ကို \| မူးယစ်ဆေး၊ လူကုန်ကူးမှုနဲ့ \| တောရိုင်းတိရစ္ဆာန် ကုန်ကူးမှုတွေနဲ့ \| စွပ်စွဲခဲ့ပါတယ်။ \| ကုမ္ပဏီကတော့ \| စွပ်စွဲချက်တွေကို \| ငြင်းပယ်ခဲ့ပါတယ်။ | **Sanctioned · *rejected*** · Two cards in the same beat: "30 Jan 2018 · US Treasury sanctions · an official allegation, not a court finding" and "The company rejected the allegations (RFA, 5 Feb 2018)". Tag ATTRIBUTED. Source line: US Treasury press release sm0272 (the designation title appears only in the description). Small chip, on screen only: "Since 2011: joint China–Laos–Myanmar–Thailand Mekong patrols". | ATTRIBUTED (official allegation; rejected by the company) | L05 · FC §4 · owner default 2 · L07 (chip) · FC script fix 9 |
| 84 | 11:20 | So the Cold War ended, but the trade did not. It adapted. | ဒါကြောင့် စစ်အေးက \| ပြီးသွားပေမဲ့ \| ကုန်သွယ်မှုကတော့ \| မပြီးသေးပါဘူး။ \| အခြေအနေနဲ့ \| လိုက်လျောညီထွေ \| ပြောင်းလဲသွားခဲ့တာပါ။ | **It *adapted*** · Montage of three earlier visuals, one per second: 1989 CIA map → seizure chart → casino skyline. | — | Summary of Chapter 6 |

### Chapter 7: Who built it?

*Loop:* Answers the main loop and BRAND's third question (why should anyone care?). Ends on the line to remember, the open question, and the bridge to episode 15.

| # | Time | English narration | Burmese subtitle | On screen (rough visual note) | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 85 | 11:24 | So, who built the Golden Triangle? Not one cartel, and not one kingpin. | ဒါဆို ရွှေတြိဂံကို \| ဘယ်သူ တည်ဆောက်ခဲ့တာလဲ။ \| ဂိုဏ်း တစ်ဂိုဏ်းတည်း မဟုတ်သလို \| ဂိုဏ်းခေါင်း တစ်ယောက်တည်းလည်း \| မဟုတ်ပါဘူး။ | **7 · Who *built* it?** · Chapter card over the panorama from scene 1. Type: NOT ONE CARTEL. NOT ONE KINGPIN. | ESTABLISHED (pattern) | C4 |
| 86 | 11:30 | It was built by colonial states, Cold War governments, armies, militias, traders, farmers and foreign intelligence agencies, each for its own reasons. | ကိုလိုနီ နိုင်ငံတွေ၊ \| စစ်အေးခေတ် အစိုးရတွေ၊ \| တပ်တွေ၊ ပြည်သူ့စစ်တွေ၊ \| ကုန်သည်တွေ၊ တောင်သူတွေနဲ့ \| နိုင်ငံခြား ထောက်လှမ်းရေး \| အေဂျင်စီတွေက \| ကိုယ့် အကြောင်းရင်းနဲ့ကိုယ် \| တည်ဆောက်ခဲ့ကြတာပါ။ | **A *system*** · The opium chain from Chapter 5 (scene 67) grows into a full system map, labelled "Illustration": seven icons in a ring, joined by lines, no single centre. | ESTABLISHED (pattern) | C4 · owner's rule |
| 87 | 11:38 | Colonial states taxed opium. A superpower armed an exiled army that lived on it. Burma's own government let militias move it. | ကိုလိုနီ နိုင်ငံတွေက \| ဘိန်းကို အခွန် ကောက်ခဲ့ပါတယ်။ \| စူပါပါဝါ တစ်ခုက \| ဘိန်းနဲ့ ရပ်တည်ခဲ့တဲ့ \| ပြည်ပြေး တပ်တစ်တပ်ကို \| လက်နက် တပ်ဆင်ပေးခဲ့ပါတယ်။ \| မြန်မာ့ ကိုယ်ပိုင် အစိုးရက \| ပြည်သူ့စစ်တွေကို \| ဘိန်း သယ်ခွင့် ပေးခဲ့ပါတယ်။ | **Taxed · armed · *allowed*** · Three quick cards, each with its date and earlier visual: Patna lithograph (1800s) · air-route map (1951) · the 1963 reveal card. | ESTABLISHED (recap) | H01, K05, K07, K23 |
| 88 | 11:47 | Most of the profit went to armed groups, traders and financiers, researchers say. The farmers who grew the poppy earned little. | အမြတ်ငွေ အများစုက \| လက်နက်ကိုင် အဖွဲ့တွေ၊ \| ကုန်သည်တွေနဲ့ \| ငွေကြေး ထောက်ပံ့သူတွေဆီ \| ရောက်သွားတယ်လို့ \| သုတေသီတွေက ဆိုပါတယ်။ \| ဘိန်း စိုက်ခဲ့တဲ့ \| တောင်သူတွေကတော့ \| နည်းနည်းပဲ ရခဲ့ကြပါတယ်။ | **Who got *paid*?** · System map: the money lines thicken towards armed groups, traders and financiers; the farmer icon's line stays thin. No farmer faces; no ethnic group named. | ATTRIBUTED | U06, U01 |
| 89 | 11:55 | In 2021, a UN drugs official called it 'a poverty economy'. In its 2026 survey, the UN said many families grew poppy to pay for food, medical costs and debts, as conflict drove people from their homes.<br>*say:* "In twenty twenty-one, a U.N. drugs official called it a poverty economy. In its twenty twenty-six survey, the U.N. said many families grew poppy to pay for food, medical costs and debts, as conflict drove people from their homes." | ၂၀၂၁ မှာ \| ကုလသမဂ္ဂ မူးယစ်ဆေး \| အရာရှိ တစ်ဦးက \| ဒါကို “ဆင်းရဲမှု စီးပွားရေး” \| လို့ ခေါ်ခဲ့ပါတယ်။ \| ၂၀၂၆ စစ်တမ်းမှာ \| ပဋိပက္ခကြောင့် \| အိုးအိမ်စွန့်ခွာရတဲ့ ကြားမှာ \| မိသားစု အများအပြားဟာ \| စားစရာ၊ ဆေးကုသစရိတ်နဲ့ \| ကြွေးမြီတွေအတွက် \| ဘိန်း စိုက်ခဲ့ကြတယ်လို့ \| ကုလသမဂ္ဂက ဆိုပါတယ်။ | **"A poverty *economy*"** · Quote card "a poverty economy" (Jeremy Douglas, UNODC, via VOA, May 2021). Then four icons: food · medicine · debt · displacement. Source line: UNODC Myanmar Opium Survey 2026. | ATTRIBUTED | M03, M07 (drivers) · FC fix 16 · FC script fix 10 |
| 90 | 12:11 | So when people call this region a drug empire, the empire is not one organisation. It is a regional economy, built over more than seventy years by war, political instability and international power struggles. | ဒါကြောင့် ဒီဒေသကို \| မူးယစ်ဆေး အင်ပါယာလို့ \| ခေါ်ကြတဲ့အခါ \| အဲဒီ အင်ပါယာဟာ \| အဖွဲ့အစည်း တစ်ခုတည်း \| မဟုတ်ပါဘူး။ \| နှစ် ခုနစ်ဆယ်ကျော် ကာလအတွင်း \| စစ်ပွဲ၊ နိုင်ငံရေး မတည်ငြိမ်မှုနဲ့ \| နိုင်ငံတကာ အာဏာလုပွဲတွေက \| တည်ဆောက်ခဲ့တဲ့ \| ဒေသဆိုင်ရာ စီးပွားရေး တစ်ခုပါ။ | **"Empire" = an *economy*** · The word EMPIRE from scene 6 returns in quotation marks, then unfolds into the system map. Tag OPINION. A callback to the hook's own words. | OPINION | C4 · owner default 1 |
| 91 | 12:24 | In our view, that is why this story matters beyond these hills. Drug economies are made less by masterminds than by wars, borders, poverty and the decisions of states, near and far. | ကျွန်တော်တို့ အမြင်မှာတော့ \| ဒါကြောင့် ဒီဇာတ်လမ်းဟာ \| ဒီ တောင်တန်းတွေထက် \| ကျော်လွန်ပြီး \| အရေးပါပါတယ်။ \| မူးယစ်ဆေး စီးပွားရေးတွေကို \| ကြိုးကိုင်သူတွေထက် \| စစ်ပွဲ၊ နယ်စပ်၊ ဆင်းရဲမှုနဲ့ \| အနီးအဝေး \| နိုင်ငံတော်တွေရဲ့ \| ဆုံးဖြတ်ချက်တွေက \| ပိုပြီး ဖန်တီးတာပါ။ | **Why it *matters*** · Globe pulls out from the tripoint: thin lines to Washington, Beijing, Taipei, Bangkok, London and Paris (the capitals whose decisions appear in this film). Tag OPINION. | OPINION | RESEARCH 'Why people everywhere should care' |
| 92 | 12:37 | The Golden Triangle is an empire without an emperor. | ရွှေတြိဂံဟာ \| ဧကရာဇ် မရှိတဲ့ \| အင်ပါယာ တစ်ခုပါ။ | **An empire without an *emperor*** · THE LINE TO REMEMBER, large type over the panorama (the same photo, colour-graded only). Silence after the line. | OPINION | Summary of the film (C4) |
| 93 | 12:42 | So here is our question: can a drug economy built by war and by governments ever end while the war goes on? | ဒါကြောင့် သင့်ကို \| မေးခွန်း တစ်ခု မေးချင်ပါတယ်၊ \| စစ်ပွဲနဲ့ အစိုးရတွေက \| တည်ဆောက်ခဲ့တဲ့ \| မူးယစ်ဆေး စီးပွားရေး တစ်ခုဟာ \| စစ်ပွဲ ဆက်ဖြစ်နေသရွေ့ \| ပြီးဆုံးနိုင်ပါ့မလား။ | **Can it *end*?** · Comment prompt card: "Can a war economy end while the war goes on?" | — | (open question) |
| 94 | 12:51 | In our last episode, we followed jade from Myanmar's far north. As Lintner noted, rebels there could fund their war with jade, but in Shan State, the one thing that could bring in cash was opium.<br>*say:* "In our last episode, we followed jade from Myanmar's far north. As Lint-ner noted, rebels there could fund their war with jade, but in Shan State, the one thing that could bring in cash was opium." | ကျွန်တော်တို့ရဲ့ \| ပြီးခဲ့တဲ့ အပိုင်းမှာ \| မြန်မာ့ မြောက်ဘက် အစွန်က \| ကျောက်စိမ်းကို \| လိုက်ကြည့်ခဲ့ပါတယ်။ \| Lintner ထောက်ပြခဲ့သလို \| အဲဒီက သူပုန်တွေဟာ \| ကျောက်စိမ်းနဲ့ \| စစ်စရိတ် ရှာနိုင်ပေမဲ့ \| ရှမ်းပြည်နယ်မှာတော့ \| ငွေသား ရနိုင်တဲ့ \| တစ်ခုတည်းသော အရာက \| ဘိန်း ဖြစ်ပါတယ်။ | **Jade · *opium*** · Split screen: left, the episode 15 jade image (jadeite vase, British Museum, CC0); right, the 1989 CIA map. Source line: Lintner 2000, p.9. | ATTRIBUTED | K21 · series bridge to episode 15 |
| 95 | 13:05 | Different treasure, same pattern. Tell us in the comments, and watch the jade story next. This is Research Based Story. | ရတနာ မတူပေမဲ့ \| ပုံစံ တူပါတယ်။ \| သင့် အမြင်ကို \| မှတ်ချက်မှာ ပြောပြပြီး \| ကျောက်စိမ်း ဇာတ်လမ်းကို \| နောက်တစ်ပုဒ်အဖြစ် ကြည့်ပါ။ \| ဒါက Research Based Story ပါ။ | **Next: *The Price of Green*** · End screen: episode 15, "The Price of Green" · playlist "Myanmar and the World" · RBS logo. | OPINION (first sentence) | Series link (episodes/15-price-of-green) |
### Optional cuts, if the rendered voice runs long

Production applies these only if the voice render runs over the owner's limit. They sit on both sides of the reveal,
so it stays at about 60–62%.

| Cut | Words | Saves | Effect |
|---|---|---|---|
| Scene 67 (Khun Sa's convoys also carried merchants' opium) | 26 | about 10 s | Loses one "system" detail. Since the script-stage fix it rests on Lintner 2000, pp.10–11, not on D03. Scene 86 still makes the point. |
| Scene 75 (region's share down to about 5% by 2007) | 17 | about 6 s | Scene 74 ("the trade moved next door") flows straight into methamphetamine. |
| Scene 58 (the Lao general bombed both sides) | 13 | about 5 s | Scene 57 ends on the attack; the "three armies" detail is lost. |
| Scene 49 (Nixon announced his visit to China) | 11 | about 4 s | Scene 50 follows scene 48 without a gap. |

Do not cut scene 43 or 44 alone: the two views of the CIA must stay together.

After the script-stage fixes the narration is 1,925 words, 25 over the 1,900 target. Cutting scenes 75 and 58 together
(30 words) brings it to 1,895; cutting scene 67 alone brings it to 1,899. None of these is applied yet: the owner decides.

---

## Shorts: cut list (3, each 45–70 s)

The same three files go to YouTube Shorts, TikTok, Instagram Reels and Facebook Reels. Each stands alone, opens with a
hook in the first 2 s, explains where Myanmar is, and ends with its own question. Durations are spoken-form words at
2.5 words/s, divided by the voice speed.

| Short | Built from documentary scenes | Uses the reveal? | Length (voice speed 1.13 / 1.0) |
|---|---|---|---|
| 1. "Why Is It Called the Golden Triangle?" | 11, 14, 16, 47–51 (rewritten to stand alone; line 5 quotes Lintner 2000, which the documentary shows on screen only) | No | about 58 s / 66 s |
| 2. "How the Cold War Changed Myanmar's Borderlands" | 26–38 (lines 5 and 7 are scenes 33 and 36 word for word) | No (stops before 1963) | about 63 s / 71 s |
| 3. "Three Countries, One Complicated Border" | 2, 11, 22, 73, 80, 82–83, plus the 2011 Mekong killings (L07), which the documentary shows only as an on-screen chip | No | about 65 s / 74 s |

**Posting order.** Short 1 and Short 2 can go out before the documentary as trailers; neither gives away the reveal.
Short 3 is best after it, because it uses the 2026 figures and the sanction. Short 2 at speed 1.0 is 71 s: production
should keep the voice at 1.1 or faster for this Short, or drop line 6's "or leave" clause (no meaning lost). Short 3 is
now 74 s at speed 1.0, because the script-stage fix made line 5 three sentences: keep its voice at 1.1 or faster too
(about 67 s at 1.1).

**Visual safety for the Shorts.** Short 3 line 7 (the 2011 killings) is shown with a river map and a date card only:
no bodies, no boats, no images of the men later executed (FACTCHECK §4).

### Short 1: "Why Is It Called the Golden Triangle?" (165 spoken words: about 58 s at voice speed 1.13, 66 s at 1.0)

- **On screen at 0 s, with the first spoken words:** Named after *gold*?
- **Ending card:** A Cold War *name*
- **When to post:** Any time. It uses the Chapter 4 name twist, not the main reveal.

| # | Section | English narration | Burmese subtitle | Evidence label | Source |
|---|---|---|---|---|---|
| 1 | Hook (0–2 s) | Why is a drug region named after gold? | မူးယစ်ဆေး ဒေသ တစ်ခုကို \| ဘာကြောင့် \| ရွှေ နာမည် ပေးထားတာလဲ။ | — | G06 |
| 2 | Context | This is the Golden Triangle, where Myanmar, Laos and Thailand meet, in Southeast Asia. | ဒါက အရှေ့တောင်အာရှမှာ \| မြန်မာ၊ လာအိုနဲ့ ထိုင်း \| ဆုံကြတဲ့ \| ရွှေတြိဂံ ပါ။ | ESTABLISHED | G01 |
| 3 | Mystery | For decades, it was one of the world's biggest sources of opium. | ဆယ်စုနှစ်ချီ \| ဒီဒေသဟာ \| ကမ္ဘာ့ အဓိက \| ဘိန်း ရင်းမြစ်တွေထဲက \| တစ်ခု ဖြစ်ခဲ့ပါတယ်။ | ESTABLISHED | P02 |
| 4 | Mystery | The popular answer: opium here was paid for in gold. | လူသိများတဲ့ အဖြေကတော့ \| ဒီမှာ ဘိန်းဖိုးကို \| ရွှေနဲ့ ပေးချေခဲ့ကြလို့ \| ဆိုတာပါ။ | DISPUTED | G06 |
| 5 | Evidence | In 2000, the journalist Bertil Lintner wrote that the opium was exchanged 'for bars of pure gold, hence the area's nickname'.<br>*say:* "In two thousand, the journalist Bertil Lint-ner wrote that the opium was exchanged for bars of pure gold, hence the area's nickname." | ၂၀၀၀ ခုနှစ်မှာ \| သတင်းစာဆရာ \| Bertil Lintner က \| ဘိန်းကို “ရွှေချောင်း အစစ်တွေနဲ့ \| လဲလှယ်ခဲ့လို့ \| ဒီဒေသရဲ့ နာမည်ပြောင် \| ဖြစ်လာတာ” လို့ \| ရေးခဲ့ပါတယ်။ | ATTRIBUTED | G06 (Lintner 2000, p.11) |
| 6 | Evidence | But the name came into use in July 1971, and it is credited to Marshall Green, a senior US diplomat for East Asia.<br>*say:* "But the name came into use in July nineteen seventy-one, and it is credited to Marshall Green, a senior U.S. diplomat for East Asia." | ဒါပေမဲ့ ဒီနာမည်ဟာ \| ၁၉၇၁ ဇူလိုင်မှာ \| စတင် သုံးစွဲလာခဲ့ပြီး \| အရှေ့အာရှဆိုင်ရာ \| အမေရိကန် အကြီးတန်း သံတမန် \| Marshall Green က \| ပေးခဲ့တဲ့ နာမည်လို့ \| ယူဆကြပါတယ်။ | ESTABLISHED | G03, G04 |
| 7 | Evidence | According to Lintner, Green was pointing out that most of the region's opium was not grown in China.<br>*say:* "According to Lint-ner, Green was pointing out that most of the region's opium was not grown in China." | Lintner ရဲ့ အဆိုအရ \| Green က \| ဒီဒေသရဲ့ ဘိန်း အများစုဟာ \| တရုတ်မှာ စိုက်တာ မဟုတ်ဘူး \| ဆိုတာကို ထောက်ပြနေတာပါ။ | ATTRIBUTED | G05 |
| 8 | What researchers know | In 2022, Lintner corrected his own story: gold was used to pay for opium, but it 'was not how and why the area got its name'.<br>*say:* "In twenty twenty-two, Lint-ner corrected his own story: gold was used to pay for opium, but it was not how and why the area got its name." | ၂၀၂၂ မှာ Lintner က \| သူ့ ကိုယ်ပိုင် ဇာတ်လမ်းကို \| ပြင်ဆင်ခဲ့ပါတယ်၊ \| ဘိန်းဖိုးကို ရွှေနဲ့ ပေးခဲ့ပေမဲ့ \| အဲဒါဟာ “ဒီဒေသ နာမည်ရလာတဲ့ \| ပုံနဲ့ အကြောင်းရင်း မဟုတ်ဘူး” \| လို့ ဆိုပါတယ်။ | DISPUTED | G06 · FC fix 10 |
| 9 | Payoff | In our view, it was a Cold War name for a problem the Cold War helped to build. | ကျွန်တော်တို့ အမြင်မှာတော့ \| ဒါဟာ စစ်အေးခေတ်က \| တည်ဆောက်ပေးခဲ့တဲ့ \| ပြဿနာ တစ်ခုအတွက် \| စစ်အေးခေတ် နာမည် တစ်ခုပါ။ | OPINION | G03–G05; K05 |
| 10 | Ending question | Which famous place name has a surprising origin? Full story on RBS. | ဘယ် နာမည်ကြီး နေရာ အမည်မှာ \| အံ့ဩစရာ မူလ ဇာစ်မြစ် \| ရှိသလဲ။ \| ဇာတ်လမ်း အပြည့်အစုံကို \| RBS မှာ ကြည့်ပါ။ | — | — |

### Short 2: "How the Cold War Changed Myanmar's Borderlands" (177 spoken words: about 63 s at voice speed 1.13, 71 s at 1.0)

- **On screen at 0 s, with the first spoken words:** A *secret* war
- **Ending card:** Criminals, or the *Cold War*?
- **When to post:** Any time. It covers Chapter 3 and keeps the 1963 reveal back.

| # | Section | English narration | Burmese subtitle | Evidence label | Source |
|---|---|---|---|---|---|
| 1 | Hook (0–2 s) | What happens when a superpower's secret war arrives in someone else's hills? | စူပါပါဝါ တစ်ခုရဲ့ \| လျှို့ဝှက် စစ်ပွဲက \| တခြားသူရဲ့ တောင်တန်းတွေထဲ \| ရောက်လာရင် ဘာဖြစ်မလဲ။ | — | K05 |
| 2 | Context | Around the start of 1950, Chinese Nationalist soldiers who had just lost China's civil war crossed into Shan State, in eastern Myanmar, in Southeast Asia.<br>*say:* "Around the start of nineteen fifty, Chinese Nationalist soldiers who had just lost China's civil war crossed into Shan State, in eastern Myanmar, in Southeast Asia." | ၁၉၅၀ အစပိုင်းလောက်မှာ \| တရုတ် ပြည်တွင်းစစ်မှာ \| ရှုံးနိမ့်ခဲ့တဲ့ \| တရုတ် အမျိုးသားရေးဝါဒီ \| စစ်သားတွေဟာ \| အရှေ့တောင်အာရှ၊ \| မြန်မာ့ အရှေ့ပိုင်းက \| ရှမ်းပြည်နယ်ထဲ \| ဖြတ်ဝင်လာခဲ့ကြပါတယ်။ | ESTABLISHED | K01 |
| 3 | Mystery | The United States supplied them in secret. The CIA flew in weapons through Thailand, hoping they would draw Chinese troops away from the Korean War.<br>*say:* "The United States supplied them in secret. The C.I.A. flew in weapons through Thailand, hoping they would draw Chinese troops away from the Korean War." | အမေရိကန်က သူတို့ကို \| လျှို့ဝှက်စွာ ထောက်ပံ့ခဲ့ပါတယ်။ \| CIA က ထိုင်းကနေတစ်ဆင့် \| လက်နက်တွေ \| လေကြောင်းနဲ့ ပို့ပေးပြီး \| တရုတ် တပ်တွေကို \| ကိုရီးယား စစ်ပွဲကနေ \| လွှဲထုတ်ပေးဖို့ \| မျှော်လင့်ခဲ့ပါတယ်။ | ESTABLISHED | K05, K06 |
| 4 | Evidence | Historians say they taxed opium, and production rose several-fold. | သူတို့ဟာ ဘိန်းကို \| အခွန်ကောက်ခဲ့ပြီး \| ထုတ်လုပ်မှုဟာ \| အဆများစွာ တိုးလာခဲ့တယ်လို့ \| သမိုင်းပညာရှင်တွေက ဆိုပါတယ်။ | ATTRIBUTED · ESTIMATE | K07 |
| 5 | Evidence | *(= scene 33)* In 1967, one of their generals told a British newspaper that 'to buy guns you must have money. In these mountains, the only money is opium.'<br>*say:* "In nineteen sixty-seven, one of their generals told a British newspaper that to buy guns you must have money. In these mountains, the only money is opium." | ၁၉၆၇ မှာ သူတို့ရဲ့ \| ဗိုလ်ချုပ် တစ်ဦးက \| ဗြိတိသျှ သတင်းစာ တစ်စောင်ကို \| “သေနတ် ဝယ်ဖို့ ငွေ ရှိရမယ်။ \| ဒီ တောင်တန်းတွေမှာ \| တစ်ခုတည်းသော ငွေက \| ဘိန်းပဲ” လို့ ပြောခဲ့ပါတယ်။ | ESTABLISHED (quote) | K09 |
| 6 | Evidence | In 1953, Burma took the problem to the United Nations, which voted 59 to 0 that the foreign forces must be disarmed and interned, or leave.<br>*say:* "In nineteen fifty-three, Burma took the problem to the United Nations, which voted fifty-nine to nothing that the foreign forces must be disarmed and interned, or leave." | ၁၉၅၃ မှာ \| မြန်မာက ဒီပြဿနာကို \| ကုလသမဂ္ဂဆီ တင်ပြခဲ့ပြီး \| ကုလသမဂ္ဂက \| ထောက်ခံ ၅၉ မဲ၊ ကန့်ကွက် ၀ မဲနဲ့ \| နိုင်ငံခြား တပ်တွေကို \| လက်နက်သိမ်းပြီး \| ထိန်းသိမ်းထားရမယ်၊ \| ဒါမှမဟုတ် ထွက်ခွာရမယ်လို့ \| ဆုံးဖြတ်ခဲ့ပါတယ်။ | ESTABLISHED | K11 |
| 7 | Evidence | *(= scene 36)* Thousands of soldiers were flown out to Taiwan in 1953 and 1954. But thousands more stayed.<br>*say:* "Thousands of soldiers were flown out to Taiwan in nineteen fifty-three and nineteen fifty-four. But thousands more stayed." | ၁၉၅၃ နဲ့ ၁၉၅၄ မှာ \| စစ်သား ထောင်ချီကို \| ထိုင်ဝမ်ကို လေကြောင်းနဲ့ \| ပြန်ပို့ခဲ့ပါတယ်။ \| ဒါပေမဲ့ နောက်ထပ် ထောင်ချီက \| ကျန်ခဲ့ကြပါတယ်။ | ESTABLISHED | K13 |
| 8 | What researchers know | Historians such as Alfred McCoy link the first big expansion of opium here to that foreign army. | ဒီဒေသမှာ ဘိန်း ပထမဆုံး \| အကြီးအကျယ် တိုးချဲ့လာတာကို \| အဲဒီ နိုင်ငံခြား တပ်နဲ့ \| Alfred McCoy လို \| သမိုင်းပညာရှင်တွေက \| ဆက်စပ်ပြကြပါတယ်။ | ATTRIBUTED | FC fix 18 |
| 9 | Ending question | So who really built the Golden Triangle: criminals, or the Cold War? Full story on RBS. | ဒါဆို ရွှေတြိဂံကို \| တကယ် တည်ဆောက်ခဲ့တာ \| ရာဇဝတ်သားတွေလား၊ \| စစ်အေးလား။ \| ဇာတ်လမ်း အပြည့်အစုံကို \| RBS မှာ ကြည့်ပါ။ | — | — |

### Short 3: "Three Countries, One Complicated Border" (184 spoken words: about 65 s at voice speed 1.13, 74 s at 1.0)

- **On screen at 0 s, with the first spoken words:** *3* countries · 1 river
- **Ending card:** Can one country *fix* it?
- **When to post:** After the documentary is better (it uses the 2026 numbers and the casino-zone sanction), but it does not give away the reveal.

| # | Section | English narration | Burmese subtitle | Evidence label | Source |
|---|---|---|---|---|---|
| 1 | Hook (0–2 s) | Three countries share this river bend. They took very different paths. | နိုင်ငံ သုံးနိုင်ငံက \| ဒီ မြစ်ကွေ့ကို \| မျှဝေထားကြပါတယ်။ \| သူတို့ ရွေးခဲ့တဲ့ လမ်းတွေကတော့ \| အရမ်း ကွာခြားပါတယ်။ | — | G01 |
| 2 | Context | This is the Golden Triangle, where Myanmar, Laos and Thailand meet on the Mekong, in Southeast Asia, in hills long known for opium.<br>*say:* "This is the Golden Triangle, where Myanmar, Laos and Thailand meet on the May-kong, in Southeast Asia, in hills long known for opium." | ဒါက အရှေ့တောင်အာရှမှာ \| မြန်မာ၊ လာအိုနဲ့ ထိုင်း \| မဲခေါင်မြစ်ပေါ်မှာ ဆုံကြတဲ့ \| ဘိန်းနဲ့ နာမည်ကြီးခဲ့တဲ့ \| တောင်တန်းဒေသ \| ရွှေတြိဂံ ပါ။ | ESTABLISHED | G01, P02 |
| 3 | Evidence: Thailand | Thailand banned opium smoking in 1958. Today, after crop-replacement projects, enforcement and economic growth, UN surveys find very little poppy there.<br>*say:* "Thailand banned opium smoking in nineteen fifty-eight. Today, after crop-replacement projects, enforcement and economic growth, U.N. surveys find very little poppy there." | ထိုင်းက ၁၉၅၈ မှာ \| ဘိန်းသောက်မှုကို \| ပိတ်ပင်ခဲ့ပါတယ်။ \| အစားထိုး သီးနှံ စီမံကိန်းတွေ၊ \| ဥပဒေ စိုးမိုးရေးနဲ့ \| စီးပွားရေး တိုးတက်မှုတွေ ပြီးနောက် \| ဒီနေ့ ကုလသမဂ္ဂ စစ်တမ်းတွေက \| အဲဒီမှာ ဘိန်းပင် \| အလွန်နည်းနည်းပဲ တွေ့ပါတယ်။ | ESTABLISHED | H15 · FC fix 17 |
| 4 | Evidence: Laos | Laos was once part of French Indochina, where opium supplied about a quarter of the colony's budget in the early 1900s.<br>*say:* "Laos was once part of French Indochina, where opium supplied about a quarter of the colony's budget in the early nineteen hundreds." | လာအိုဟာ တစ်ချိန်က \| ပြင်သစ် အင်ဒိုချိုင်းနားရဲ့ \| အစိတ်အပိုင်း ဖြစ်ခဲ့ပြီး \| ၂၀ ရာစု အစောပိုင်းမှာ \| ကိုလိုနီ ဘတ်ဂျက်ရဲ့ \| လေးပုံ တစ်ပုံလောက်ကို \| ဘိန်းက ရှာပေးခဲ့ပါတယ်။ | ESTABLISHED | H07 · FC fix 7 |
| 5 | Evidence: Laos | Today, a casino zone on its riverbank is leased to a Hong Kong-registered company. In 2018, the US Treasury sanctioned it over alleged drug, human and wildlife trafficking. The company has rejected the allegations.<br>*say:* "Today, a casino zone on its riverbank is leased to a Hong Kong-registered company. In twenty eighteen, the U.S. Treasury sanctioned it over alleged drug, human and wildlife trafficking. The company has rejected the allegations." | ဒီနေ့ သူ့ မြစ်ကမ်းပေါ်က \| ကာစီနို ဇုန် တစ်ခုကို \| ဟောင်ကောင်မှာ \| မှတ်ပုံတင်ထားတဲ့ \| ကုမ္ပဏီ တစ်ခုကို \| ငှားရမ်းထားပါတယ်။ \| အဲဒီ ကုမ္ပဏီကို \| အမေရိကန် ဘဏ္ဍာရေး ဌာနက \| ၂၀၁၈ မှာ \| မူးယစ်ဆေး၊ လူကုန်ကူးမှုနဲ့ \| တောရိုင်းတိရစ္ဆာန် ကုန်ကူးမှု \| စွပ်စွဲချက်တွေနဲ့ \| ပိတ်ဆို့ အရေးယူခဲ့ပါတယ်။ \| ကုမ္ပဏီကတော့ \| စွပ်စွဲချက်တွေကို \| ငြင်းပယ်ခဲ့ပါတယ်။ | ATTRIBUTED | G10, L05 · owner default 2 · FC script fix 11 |
| 6 | Evidence: Myanmar | In Myanmar, where fighting has spread since the military seized power in 2021, the UN found the largest area of poppy in more than twenty years in 2026.<br>*say:* "In Myanmar, where fighting has spread since the military seized power in twenty twenty-one, the U.N. found the largest area of poppy in more than twenty years in twenty twenty-six." | ၂၀၂၁ မှာ \| စစ်တပ်က အာဏာသိမ်းပြီးနောက် \| တိုက်ပွဲတွေ ပြန့်ပွားလာတဲ့ \| မြန်မာမှာတော့ \| ၂၀၂၆ မှာ \| နှစ် နှစ်ဆယ်ကျော်အတွင်း \| အကျယ်ဆုံး ဘိန်းစိုက်မြေကို \| ကုလသမဂ္ဂက \| တွေ့ရှိခဲ့ပါတယ်။ | ESTIMATE | M07 · FC script fix 12 |
| 7 | What researchers know | And China has a stake. In 2011, thirteen Chinese sailors were killed on this river. Since then, four countries have patrolled it together.<br>*say:* "And China has a stake. In twenty eleven, thirteen Chinese sailors were killed on this river. Since then, four countries have patrolled it together." | တရုတ်မှာလည်း \| အကျိုးစီးပွား ရှိပါတယ်။ \| ၂၀၁၁ မှာ \| ဒီ မြစ်ပေါ်မှာ \| တရုတ် သင်္ဘောသား ၁၃ ဦး \| အသတ်ခံခဲ့ရပါတယ်။ \| အဲဒီကတည်းက \| နိုင်ငံ လေးနိုင်ငံက \| မြစ်ကို ပူးတွဲ \| ကင်းလှည့်လာကြပါတယ်။ | ESTABLISHED | L07 |
| 8 | Ending question | One river, four governments, one trade. Can any one country fix it alone? Full story on RBS. | မြစ် တစ်စင်း၊ \| အစိုးရ လေးရပ်၊ \| ကုန်သွယ်မှု တစ်ခု။ \| ဘယ်နိုင်ငံမဆို \| တစ်နိုင်ငံတည်း \| ဖြေရှင်းနိုင်ပါ့မလား။ \| ဇာတ်လမ်း အပြည့်အစုံကို \| RBS မှာ ကြည့်ပါ။ | — | — |
---

## Instagram carousel (8 slides, 1080×1350, small RBS mark on each)

Post after the documentary (slide 4 shows the 1963 reveal). English on the slides; a Burmese caption can be added from
the subtitle lines if the owner wants it.

| Slide | Headline | Body text | Visual |
|---|---|---|---|
| 1 · Cover | **Who built the Golden Triangle?** | Not one cartel. Seventy years of war, states and markets. | River panorama (Golden Triangle 2.jpg, CC BY 4.0) |
| 2 · Where | **Three countries, one river** | Where Myanmar, Laos and Thailand meet on the Mekong, in Southeast Asia. The borders of "the Golden Triangle" are not fixed; definitions vary. | Locator map: Southeast Asia → the tripoint |
| 3 · Facts | **Opium was once legal, and taxed** | 1800s: colonial governments and kings sold opium through monopolies. Early 1900s: opium paid for about a quarter of French Indochina's budget. 1950: defeated Chinese Nationalist soldiers cross into Burma. 1951: the CIA starts supplying them in secret. 1953: the UN votes 59–0–1 that they must be disarmed and interned, or leave. The one abstention: their own government. | Patna lithograph (c. 1850), small; vote tally graphic |
| 4 · Timeline | **How it was built** | 1839–42 First Opium War · 1950 the lost army arrives · 1951 secret US supply · **1963 Burma's government lets militias move opium on its roads** · 1971 the name "Golden Triangle" · 1989 ceasefires · 2021 coup · 2023–2025 Myanmar ranked largest opium producer | Horizontal timeline, 1963 highlighted |
| 5 · The system | **Not one cartel** | Colonial states · Cold War governments · armies · militias · traders · farmers · foreign intelligence agencies. Most of the profit went to armed groups, traders and financiers, researchers say. Farmers earned little. | System map: seven icons in a ring, no centre (Illustration) |
| 6 · The numbers | **2026: a split picture** | Land under poppy: Myanmar 58,100 ha, Afghanistan just over 43,000 ha. Estimated opium: Myanmar about 980 t, Afghanistan about 1,466 t. Methamphetamine **seized** in East and Southeast Asia in 2025: a record 349 t. *All estimates or seizure figures, not total production.* | Two bar pairs; ESTIMATE tag |
| 7 · Sources | **Sources** | UNODC Myanmar Opium Survey 2026 · UNODC Afghanistan Opium Survey 2026 · UNODC Synthetic Drugs in East and Southeast Asia 2026 · UN General Assembly Resolution 707 (VII), 1953 · A. McCoy, *The Politics of Heroin* · B. Lintner, *The Golden Triangle Opium Trade* (2000) and GIJN (2022) · V. Kaufman, *The China Quarterly* 166 (2001) · International Crisis Group, *Fire and Ice* (2019) | Plain text card |
| 8 · Save / share | **An empire without an emperor** | Can a drug economy built by war ever end while the war goes on? Tell us in the comments. Save this, and share it with someone who thinks this story is only about criminals. Full documentary on Research Based Story. | Panorama, colour-graded; RBS logo |

---

## Facebook discussion post

> From the 1950s to the 2000s, the hills where Myanmar, Laos and Thailand meet were one of the world's biggest
> sources of opium. Researchers trace the trade's growth not to one cartel, but to colonial monopolies, a Cold War
> army supplied in secret by the United States, and, from 1963, a Burmese government that let its own militias move
> opium on government roads. In 2026, the UN still found more land under poppy in Myanmar than in Afghanistan.
>
> **Can a drug economy built by war and by governments ever end while the war goes on? What would have to change first?**

(Moderation note: the question is about systems. Remove comments that name or accuse private individuals.)

---

## Terms for owner approval

The owner approved the draft on 27 Dec 2026 and decided the rows marked **Decided**. The other rows went through with the
approved draft.

| English | Burmese | Where it comes from | Note |
|---|---|---|---|
| opium | **ဘိန်း** | Episode 15 lines; everyday word | |
| heroin | **ဘိန်းဖြူ** | Everyday word ("white opium") | Used in scenes 14, 43, 66 |
| poppy fields | **ဘိန်းခင်း** | Everyday word | Scene 5 |
| methamphetamine | **စိတ်ကြွဆေး** | Episode 15 lines | The everyday street word for meth pills is **ယာဘ**; I did not use it in narration because it is slang and names only the pill form. Owner may prefer it in the Shorts. |
| Golden Triangle | **ရွှေတြိဂံ** | A direct translation, widely used in Burmese news | **Decided: owner approved ရွှေတြိဂံ (27 Dec 2026).** |
| militia (government) | **ပြည်သူ့စစ်** | Everyday word | Ka Kwe Ye is on screen only, in English. Its Burmese original is ကာကွယ်ရေး ("defence"); I have not used it, because the subtitle should say what the militias were, not their acronym. |
| Shan princes | **စော်ဘွား** | Standard term | |
| Kuomintang | **Kuomintang** (Latin letters) | No sourced Burmese spelling in the repo | **Decided: the owner keeps Latin letters (27 Dec 2026).** The older Burmese name for these troops ("White Chinese") is not used in any subtitle line. Scene 26 only. |
| Siam | **ဆီယမ်** | Transliteration | **Decided: owner approved ဆီယမ် (27 Dec 2026).** Scene 21. |
| Khun Sa | **Khun Sa** (Latin letters inside the Burmese line) | Owner decision | **Decided (27 Dec 2026).** Replaces ခွန်ဆာ in scenes 57, 59, 66 and 67, with the particle after a space ("Khun Sa ကို"), as for the other Latin names. |
| Lo Hsing Han | **Lo Hsing Han** (Latin letters inside the Burmese line) | Owner decision | **Decided (27 Dec 2026).** Replaces လော်စစ်ဟန် in scene 60 ("Lo Hsing Han ကို"). |

---

## Burmese lines for the owner to check

1. **Scene 54, 2,004 px.** "မြန်မာ့နည်းမြန်မာ့ဟန် ဆိုရှယ်လစ်စနစ်" is 4 px over the 2,000 px line. It is one term, so I
   did not break it. Options: keep it and let production set this one line at 124 px; or break it after
   မြန်မာ့နည်းမြန်မာ့ဟန် (breaks the term, not recommended); or use the official name ဆိုရှယ်လစ်စနစ်သို့ ချီတက်ရာ
   မြန်မာ့လမ်းစဉ် split in two phrases (the owner should confirm which form viewers know best).
2. **Names in Latin letters**, because I found no sourced Burmese spelling: CIA, Kuomintang, Harry Truman, Air America,
   Alfred McCoy, William Leary, Bertil Lintner (and Lintner), Marshall Green (and Green), Mao (scene 26, added by the
   script-stage fix), Nixon, International Crisis Group, Research Based Story / RBS.
3. **Khun Sa and Lo Hsing Han** are now in Latin letters inside the Burmese lines (owner decision, 27 Dec 2026), in
   scenes 57, 59, 60, 66 and 67. Every changed phrase was re-measured with the Latin part at full size (Inter Bold at
   125 px, or the Myanmar font's fallback box if wider), although production draws Latin at 0.64 scale
   (`subtitle_my_latin_scale`). The widest is "Khun Sa ကို ဖမ်းဆီးခဲ့ပါတယ်။" at 1,678 px (scene 59).
4. **Quotes.** Burmese quotation marks (“ ”) in scenes 33, 43, 44, 45, 50, 70, 78 and 89, and in Short 1 lines 5
   and 8, contain our translation of English words, not words the speaker said in Burmese. That is the house practice in
   episode 15; on screen, the English quote card carries the exact words.
5. **Numbers** are written in Burmese digits (၁၉၆၃, ၅၉ မဲ). Vote tally (scene 34): "ထောက်ခံ ၅၉ မဲ၊ ကန့်ကွက် ၀ မဲ၊ ကြားနေ ၁ မဲ".
6. **Scene 91** renders "masterminds" as ကြိုးကိုင်သူ ("those who pull the strings") and "near and far" as အနီးအဝေး.
7. **Scene 13** has one Burmese sentence for one English sentence; the Burmese puts Shan State at the end, which is
   natural Burmese order.

---

## Blueprint script checklist (BLUEPRINT §5), ticked honestly

- [x] **The opening asks a global or human question, with no Myanmar term in the first sentence.**
  - The first sentence is the owner's hook. "Myanmar" first appears in scene 11 (0:59) and is explained in scene 12.
  - All three Short hooks open without a Myanmar term.
- [x] **Every term is explained at first mention; no more than about 3 new terms per minute.**
  - Myanmar/Burma, Shan State, opium, heroin, methamphetamine, the East India Company, Siam (today's Thailand),
    French Indochina (including Laos), protectorates and Shan princes, the Kuomintang (China's Nationalist party),
    Yunnan, the CIA (America's foreign intelligence agency), Air America (an airline the CIA secretly owned), the
    Burmese Way to Socialism, the Communist Party of Burma (a communist insurgency with its own army), militias, the
    International Crisis Group (a conflict research organisation), a special economic zone (on-screen chip).
  - **Densest stretch:** 0:59–1:39 brings in Myanmar, Shan State, opium, heroin and methamphetamine. Each has its own
    map step or card, and opium and heroin are everyday words. 2:59–3:37 brings in the Kuomintang, Yunnan and the CIA,
    with a map step for each.
  - Every place gets a locator map at first appearance.
- [ ] **Clear international English, averaging 15–20 words per sentence; never over 30.**
  - **Not met on the average: 13.9 words.** The longest sentence is 30 (scene 66), so the hard limit holds.
  - The short sentences are deliberate turns and questions ("First, where are we?", "It adapted."). If the owner
    wants the average raised, I can merge about 15 of them without changing any fact.
  - Abbreviations are spelled out (CIA, UN, US); "say" forms are given for every year and large number.
- [x] **The strongest fact is held back and paid off; the title's promise is delivered.**
  - Reveal at 60% (scene 63), teased in the promise (scene 9) and set up as a mystery (scenes 56–62).
  - The title's "empire" is answered in scene 90 and turned into the line to remember in scene 92.
- [x] **Facts, disputed interpretations and opinions are separated in the words.**
  - "Historians say", "according to", "researchers say", "by one estimate", "it seems", "In our view".
  - The CIA chapter separates documented, disputed and "no reliable evidence" (FACTCHECK fix 20).
  - OPINION tags on scenes 51, 65 (second sentence), 90–92 and 95; ATTRIBUTED wherever a single named source carries a claim.
- [x] **Counterarguments where they really exist, with no false equivalence.**
  - McCoy and Leary side by side, then the CIA inspector general's own finding labelled as the agency's own finding.
  - The gold story: the same author's 2000 claim and his 2022 correction.
  - "Estimates differ" on the size of the 1950s expansion (C3).
  - Opium in Kokang and the Wa hills before the army arrived (F4, on screen).
  - Thailand's success credited to several causes, not one (FACTCHECK fix 17).
- [x] **No invented quotes, scenes or statistics; every claim has a source row.**
  - Quotes are word for word from FACTCHECK-verified wording (K09, K27, K28, G06, P04, M02, M03). The scam-centre
    quote was dropped rather than paraphrased.
  - Lines that rely on rows outside FACTCHECK's verified wording are listed in the handoff below.
- [x] **Suffering is not sensationalised.**
  - No violence on screen. The 1988 crackdown is a date card. The 2011 killings (Short 3 only) are a map and a date.
  - No farmers' faces; no ethnic group blamed; Wa and Kokang appear only as places on screen.
- [x] **The owner's rule: never one criminal organisation.**
  - Scenes 6, 67, 85–87, 90 and 92; carousel slide 5. The film names the states before it names any trafficker.
- [x] **Living people.** No living private person is named as a criminal. Khun Sa (died 2007) and Lo Hsing Han (died
  2013) are named with their dated charges. The casino zone's company and its owner are not named (default 2).
- [ ] **Current-government line (BLUEPRINT §1 table).** Not used: the film mentions the 2021 coup (scene 77) but not
  the government since April 2026. If the owner wants it, the BLUEPRINT wording would go after scene 77 (about 38
  words, about 15 s). It would also need a re-check before use, as the table requires.
- [x] **Burmese.** Every narrated line, with the same number of sentences, ကျွန်တော် for first person (scenes 7, 10, 62, 91,
  94; Short 1 line 9), no English in brackets, no dashes, phrase widths measured with PIL. One exception noted
  (scene 54, 2,004 px). Latin letters only for names, including Khun Sa and Lo Hsing Han (owner decision, 27 Dec 2026).

---

## FACTCHECK fixes applied

| Fix | What FACTCHECK required | Where |
|---|---|---|
| 1 | Myanmar 2026 production about 980 t, not the research figure | Scene 80; carousel slide 6 |
| 2 | The 19%→61% figure is households, not farmers | Not used |
| 3 | 2026 wording: "largest 2023–2025", then a split picture | Scenes 79–80; Short 3 line 6 |
| 4 | Kingpin Act designation, not DEA | Not used (the UWSA line was cut for length) |
| 5 | Khun Sa indicted December 1989 (made public March 1990) | Scene 66 and its card |
| 6 | 2020 seizure dates | Not used |
| 7 | Opium "about a quarter" of French Indochina's budget | Scene 22; Short 3 line 4; carousel slide 3 |
| 8 | Sources for the CIA supply: Kaufman, *The China Quarterly* 166 (2001), and P.D. Scott | Scene 30 source line |
| 9 | The name is "credited to" Marshall Green; July 1971 | Scene 47; Short 1 line 6 |
| 10 | Lintner corrected his own gold explanation in 2022 | Scene 50; Short 1 lines 5 and 8 |
| 14 | Siam: early 1850s | Scene 21 |
| 15 | US aim: harass south-west China, draw troops from Korea | Scene 31; Short 2 line 3 |
| 16 | "A poverty economy" is a UN drugs official's phrase | Scene 89 |
| 17 | Thailand: several causes; neutral wording | Scene 73; Short 3 line 3 |
| 18 | "First big expansion came with a foreign army", attributed | Scene 37; Short 2 line 8 |
| 20 | CIA: documented / contested / unsupported; IG "nothing to substantiate" | Scenes 41–46 |
| 22 | 1990: Southeast Asia more than half of world illicit opium | Scene 72 |
| 24 | 349 t is seizures, not production | Scene 81; carousel slide 6 |
| 26 | Scam-centre quote must be paraphrased | Dropped instead (cut for length) |
| 27 | No birth year for Lo Hsing Han | Scene 60 card |
| 30 | First-mention wording for the KMT and the CPB | Scenes 26, 55 |
| §4–§5 | Rejected images; no Naw Kham or execution imagery; confirmed image list only | All visual notes |

## Script-stage fixes applied (27 Dec 2026)

The script-stage fact-check (FACTCHECK.md, "Script stage") gave FAIL with 15 exact replacements. All 15 are in, word for
word in English, `say` and Burmese, in this file and in `lines.py`. The owner's Burmese decisions of 27 Dec 2026 are in
too. **Only these lines need the re-check:**

| Line | What changed | FC script fix |
|---|---|---|
| Scene 64 | "official permission" → "the government's unofficial permission, even though the law banned it" (EN, say, MY) | 1 (❌) |
| Scene 65 | "had begun as commanders" → "had commanded"; "For the government, it seems, the opium itself was not the problem" (EN, MY); badge "commanded a government militia" | 2 (❌) |
| Scene 5 | "in the hills nearby" (EN, MY) | 3 |
| Scene 18 | "and traders shipped it to China" (EN, say, MY) | 4 |
| Scene 26 | Burmese only: "Mao ရဲ့" restored | 5 |
| Scene 67 | Refinery-owner line replaced with fix 6, from Lintner 2000, pp.10–11 (EN, say, MY; Khun Sa in Latin letters); chain visual merchants → militia convoys → Thai border; tag ATTRIBUTED. Kept, not cut. | 6 |
| Scene 70 | "given unofficial permission to do 'any kind of business'" (EN, new say, MY) | 7 |
| Scene 76 | No quotation: "had grown far bigger than the area's formal economy" (EN, say, MY); card title "Bigger than the *economy*" | 8 |
| Scene 83 | "The company has rejected the allegations" (EN, say, MY); card "The company rejected the allegations (RFA, 5 Feb 2018)"; title "Sanctioned · *rejected*" | 9 |
| Scene 89 | "the UN said many families grew poppy to pay for food, medical costs and debts, as conflict drove people from their homes" (EN, say, MY); icons food · medicine · debt · displacement | 10 |
| Short 3, line 5 | Three sentences; the allegations are named before the rejection (EN, say, MY) | 11 |
| Short 3, line 6 | "where fighting has spread since the military seized power in 2021" (EN, say, MY) | 12 |
| Carousel slide 3 | "must be disarmed and interned, or leave" | 13 |
| Carousel slide 4 | "1839–42 First Opium War" | 14 |
| FB post, sentence 1 | "From the 1950s to the 2000s" | 15 |
| Scenes 57, 59, 60, 66 | Burmese only: Khun Sa and Lo Hsing Han in Latin letters (owner decision); no other word changed | — |
| Scene 72 | Visual note only: "Golden Crescent" dropped (not explained anywhere, and a new term) | optional |
| Prose (not narrated) | "The reveal" section, hook table, structure notes: "official permission" → "unofficial permission"; "licence/licensed" removed; "began as" → "had commanded" | optional |

**Not applied (optional in FACTCHECK, not requested):** "set up" for "created" in scene 63; a "grand jury" gloss in
scene 66; ATTRIBUTED for scenes 73–74 and Short 3 line 3.

**Effects:** the documentary is now 1,925 words (1,979 spoken), about 13:13 at speed 1.0 and 11:42 at voice speed 1.13.
The reveal stays at 7:59 (60%). Short 3 is 184 spoken words (about 65 s at 1.13, 74 s at 1.0). Every changed Burmese
phrase is within 2,000 px (widest 1,865 px, scene 76, "International Crisis Group", with Latin measured at full size), and
the ။ count matches the English sentence count on all 122 entries.

**For the Creative Director (`story.py`, not edited here):** its card titles and notes for scenes 65 (badge), 67 (chain
and source), 72 (Golden Crescent), 76 ("Dwarfs" title), 83 ("denied" title, card and tag) and 89 (icons) still show the
old wording. The narration itself comes from `lines.py`.

---

## Handoff to the Fact-checking agent (script stage, first pass; answered in FACTCHECK.md)

Please check the final wording of every line. These are the lines I am least sure are fully supported as worded:

### Documentary

| Scene | Line (short) | Why I am unsure |
|---|---|---|
| 5 | "in the mountains around it, poppy fields are spreading again" | M07 supports +9% in 2026 in Shan State; the casino is on the Lao bank, so "around it" is loose geography. Alternative: "And in the hills nearby, poppy fields are spreading again." |
| 13 | Shan State, "Myanmar's largest state" | From the first-mention table, not a FACTCHECK row. |
| 28 | "independent for only two years"; "drove them away from the border" | K02 wording; the timing (Jan 1948 → 1950) is my arithmetic. |
| 41 | "Some of America's allies in the region traded opium. That much is documented." | My compression of fix 20's "documented" row. |
| 49 | "That same month, President Nixon announced that he would visit China." | The date is solid (15 July 1971); the link to the name is Lintner's (G05) and is left implicit. |
| 53 | "the same year the Shan princes gave up their powers" | K18; please confirm 1959 for the saophas' surrender of powers. |
| 61 | "two famous opium traders" | A description, not a charge; both men are dead. |
| 65 | "The opium alone, it seems, was not the problem." | Our inference from D01, D04 and K23, tagged OPINION. |
| 67 | Refinery owners from Bangkok, Hong Kong and Taiwan paid Khun Sa's army | D03, single source (Lintner). First optional cut. |
| 71 | "that inevitably meant opium production" | Paraphrase of Lintner 2000, pp.16–17. |
| 76 | ICG: meth business "dwarfs the area's formal economy" | Please confirm the exact words (M11). |
| 81 | "authorities ... seized a record 349 tonnes ... up almost 50 percent" | M13; I wrote "authorities" for "police and customs". |
| 88 | Profit to armed groups, traders and financiers; farmers earned little | U06 and U01, attributed to "researchers". |
| 89 | 2026 survey links poppy growing to "food shortages, medical costs, debt and conflict" | My summary of the M07 drivers; the households figure (fix 2) is not used. |
| 94 | Lintner: jade could fund war in the north; in Shan State "the one thing that could bring in cash was opium" | K21; paraphrase of Lintner 2000, p.9. |
| Visuals | Scene 3 caption "often called 'opium weights'" | FACTCHECK C14. |

### Shorts

| Short, line | Line (short) | Why I am unsure |
|---|---|---|
| 1, 5 | Lintner 2000: "for bars of pure gold, hence the area's nickname" | Please check the exact quoted words against p.11. |
| 2, 2 | "crossed into Shan State, in eastern Myanmar" | Shan State is in the east; "Myanmar" was "Burma" then (the line says "Myanmar" for clarity). |
| 2, 6 | "voted 59 to 0" with the abstention omitted | Shortened for the Short; the full tally is in scene 34. |
| 3, 3 | "Thailand banned opium smoking in 1958" | The proclamation came at the end of 1958; pipes were burned in 1959 (H15). |
| 3, 6 | "conflict has gone on since a 2021 coup"; largest poppy area in more than twenty years in 2026 | M07. |
| 3, 7 | 2011: thirteen Chinese sailors killed; four countries patrol together since then | L07. |

### Notes for the check

- No current-government line is used (see the checklist).
- The Kokang/Wa "opium already grown" note (F4) and the Shan nationalist quote (scene 54, optional, OPINION) are on
  screen only.
- `lines.py` and `story.py` are generated from this draft; after any fix, regenerate them from this file.
