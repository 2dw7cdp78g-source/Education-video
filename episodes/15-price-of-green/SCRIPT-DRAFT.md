# Script draft: THE PRICE OF GREEN (episode 15)

Storytelling agent (`rbs-storytelling`) · 26 Dec 2026 · inputs: `RESEARCH.md` and `FACTCHECK.md` (first pass and final script pass, 26 Dec 2026),
`docs/BLUEPRINT.md`, `docs/BRAND.md`, `docs/FORMAT.md`, `docs/ENGINE.md`, `analytics/LEARNINGS.md`.

**Status: ENGLISH APPROVED BY THE OWNER (26 Dec 2026). Owner decisions applied; Burmese lines written. The final
fact-check (FAIL, 17 required fixes) is now applied: B1–B17, Burmese flags E1–E5 and E7, and the optional scene 27
wording (D2).** Nothing here is produced yet.
- The owner's decisions are listed in "Owner decisions" near the end, and applied throughout.
- Next: the Fact-checking agent re-checks only the changed lines, listed in "Handoff to the Fact-checking agent
  (re-check after the final pass)" at the end. If they match FACTCHECK §B, the verdict becomes PASS. Then the lines go
  into `make_episode.py`.
- `make_episode.py` is not written yet.

| | |
|---|---|
| Documentary narration | **1,938 words** (target 1,650–1,950), including the government line (scene 93a, 38 words). The final-pass fixes added 16 words, mostly the 2003 ban (scene 51). |
| Estimated runtime | **about 13:00** from written words at 2.5 words/s, plus 4.5 s of planned silence. **About 13:27** when numbers and years are counted as spoken (about 2,006 words). Production confirms the real length after the voice render (speed 1.1–1.16), and applies the optional cuts below only if the render runs over 13:00 (owner decision 7). |
| Sentences | 126; average **15.4 words**; longest 28 (limit 30) |
| Main reveal | Scenes 80–82, at **9:38 (74%)** |
| Second strong beat | Scene 67, at **8:02 (62%)** |
| First Myanmar term | Scene 20, at 2:14. The cold open and Chapter 1 use none. |
| Series | Myanmar and the World. The end screen points to Episode 12, "The secret mineral behind the AI revolution". |
| Burmese | Every narrated line: 105 documentary lines, the new Short lines, TikTok hooks and body, IG Reel, FB Reel. **845 subtitle phrases, 1,834 space-separated Burmese words; widest phrase 1,990 px** (limit 2,000), re-measured after the final-pass fixes. See the Burmese item in the Blueprint checklist, and "Burmese lines for the owner to check". |

**Burmese in the tables.** Phrase breaks are written `\|` inside tables, because a bare `|` would end the Markdown
cell. When the lines go into `make_episode.py`, copy them into `my_split` as plain `|`.

**How to read the evidence labels.** These are the on-screen tags. BLUEPRINT §5 lists ESTABLISHED, DISPUTED,
OPINION, RECONSTRUCTION, ESTIMATE, LEGEND and ATTRIBUTED. FACTCHECK's condition 1 requires every Global Witness number
to carry DISPUTED or ESTIMATE. **LEGEND** is used for the 1888 legend (FC 7). **The owner approved ESTIMATE and
LEGEND** (decision 6). **ATTRIBUTED** is now a full on-screen tag (FACTCHECK final pass, B5 and B9): a claim reported by
a named source and not independently verified. It is spoken with its source ("according to…", "Global Witness
found…") and shown with a source line. It was added to the BLUEPRINT §5 tag list on 26 Dec 2026.

**Source column.** "F##" refers to the facts table in `RESEARCH.md`, "C#" to its counterarguments, and "FC ##" to the
row in `FACTCHECK.md` whose script-safe wording is used.

---

## Title options (Curiosity + Specific Subject + Unexpected Connection)

**Chosen by the owner (decision 1): option 1.** Options 2 and 3 stay as alternates (for A/B title tests or the Shorts).

1. **Why China's Luxury Market Depends on Myanmar's Jade** (**CHOSEN**; the owner's BACKLOG title).
   - Promise delivered in Chapter 1 (the Qing court and the record), Chapter 4 (customs and state media) and Chapter 6 (who benefits).
2. *Alternate:* **How China's Love of Green Jade Reshaped Myanmar's Mountains.**
   - Strong image. The risk is that it reads as blaming "China", so the narration keeps shoppers, traders, companies and the state separate (C6).
3. *Alternate:* **The World's Finest Jade, and Who Really Profits From It.**
   - Leads with the global question. "Myanmar" moves to the description and tags.

Search phrases go in the description and tags, not the title: what is jadeite, imperial jade, Hpakant jade mine,
Hpakant landslide 2020, jade trade China, Myanmar jade Global Witness, resource curse.

---

## Hook options for the documentary cold open

Each must create a question and keep the answer back. The answer is "who benefits", and the reveal is the official
revenue figure.

| | Type | Hook (first 10–15 s) | Question it opens | What it keeps back |
|---|---|---|---|---|
| **A (chosen)** | Contrast | "China's luxury market wants this green stone. In April 2014, one necklace made of it sold at auction in Hong Kong for 27.4 million US dollars. But far from the auction rooms, the people who search for this stone live in an entirely different reality." | What reality? Who gets the money? | Where the stone comes from, the conditions there, and the revenue figure |
| B | Question + number | "Why would anyone pay 27 million dollars for a necklace of green stones? And when a stone is worth that much, who actually gets the money?" | Why is it so valuable, and who profits? | Both answers. Chapter 1 answers the first; the reveal answers the second. |
| C | Mystery + place | "There is a place where, one jade businessman says, whole hills are dug away in days, by machines searching for one green stone. The stone ends up in auction rooms and on shopping livestreams. The question is where the money ends up." (On screen, the source of "in days": "a jade businessman, Global Witness 2015".) | Where is this place? Where does the money go? | The place (named in Chapter 2) and the money (the reveal) |

**Why A.** It adapts the owner's model opening, keeps the record price as the hook's "stake", and asks the main
question in the first 35 seconds, with no Myanmar term at all.
- **One change to the owner's line:** "thousands of miles away" became "far from the auction rooms". **The owner
  approved keeping it** (decision 10).
- Hong Kong to Hpakant is about 1,850 km (about 1,150 miles) in a straight line, and Beijing to Hpakant about 2,450 km.
  "Thousands of miles" would be untrue.
- Computed from the coordinates used in FACTCHECK D1.

**Hook check (FORMAT §1).**
- A: question ✓, answer held ✓.
- B: question ✓, answer held ✓.
- C: question ✓, answer held ✓.
- None announces a topic. None starts with "Today we…".

---

## The reveal: what it is, where it lands, and why

**The reveal (scenes 80–82, at 9:38, 74% of runtime).** The narration uses FACTCHECK 20a word for word:
> "Myanmar's own transparency reports show the government collected only a few hundred million dollars from jade and
> gems. Against Global Witness's estimate, that is under two percent."

On screen, it appears in two parts:
- "≈ US$389 million" (MEITI, FY2014/15, via NRGI), tagged **ESTABLISHED (official)**, with the note "MEITI says the figure may be overstated";
- "under 2%", tagged **DISPUTED**, with the note "depends on Global Witness's US$31bn estimate".

**Why this one.**
1. **It pays off the main question** ("who really benefits?") directly. The film's title and hook promise exactly this.
2. **Its weight rests on the solid half.** The official, independent MEITI figure carries the punch: "only a few
   hundred million". The disputed half, "under 2%", is spoken as Global Witness's comparison and tagged DISPUTED.
3. **The film earns it fairly.** In the turn (scenes 74–79), the viewer has just seen the honest range of estimates:
   - about US$3.5bn in official 2014 auction sales;
   - about US$8bn (Harvard, 2011);
   - up to US$31bn (Global Witness, disputed), with Global Witness's own caveat that its figures are only estimates, and the Harvard researcher's "possible though not certain".

   So the viewer can judge the reveal for themselves.
4. **It sets up the real answer.** Straight after the reveal, "So where did the rest of the money go?" leads to the
   attributed evidence on who holds the licences: the UN fact-finding mission, Global Witness and Crisis Group. That
   answers "who benefits" without RBS asserting it.

**Second strong beat (scene 67, at 8:02, 62%).** The fully verified finding of the peer-reviewed satellite study:
> "A satellite study later found the rain that year had been normal or lighter than usual. The pit walls were too steep, and the slope had been moving for months." (FC 14c)

- The heavy rain in the days before, and the authorities' warning, are said first, as FACTCHECK asks.
- The rainfall numbers (FC 14d) and the slogan "It wasn't the rain" are not used.
- Its own small loop: "Early reports blamed the rain" → the study.

**Smaller turns, one per chapter.**
- **Chapter 1:** the jade many people think of as deeply Chinese became fashionable there only about 250–300 years
  ago (FC 3a, §4 (4)).
- **Chapter 2:** "China went to war for jade" is a dealers' claim that historians don't support (FC 9a).
- **Chapter 4:** China recorded imports weighing less than a third of Myanmar's declared production. This is Global
  Witness's comparison, and "the rest vanished" is never said (FC 18b).

---

## Structure at a glance

| Part | Time | Owner's part | Loop opened → closed |
|---|---|---|---|
| Cold open | 0:00–0:38 | — | Main loop: who really benefits? |
| Promise | 0:38–0:59 | — | "One number at the end… experts argue about it" |
| Ch. 1 A stone worth millions | 0:59–2:14 | 1. Why jade is valuable | Why so valuable? → rarity, colour, royal prestige |
| Ch. 2 Where the green comes from | 2:14–4:04 | 2. How Myanmar became the source | Where from? → Hpakant, a market town on the road to China (Mogaung, map only), empires, the state auction |
| Ch. 3 The mountains that disappear | 4:04–5:20 | 3. Hpakant and its landscape | What has demand done to the land? → machines, waste, the 2015 collapse ("not the deadliest") |
| Ch. 4 The market across the border | 5:20–6:59 | 4. Chinese market and world demand | Who buys, can anyone stop it? → China, livestreams, sanctions miss the main buyer; paper-trail gap |
| Ch. 5 The unwashed | 6:59–8:43 | 5. People and communities | Who is closest to the stone? → jade pickers, 2 July 2020, **the satellite study (62%)** |
| Ch. 6 Who really benefits? | 8:43–12:03 | 6. Power, governance, environment; 7. Who benefits | **Turn** (estimates, livelihoods dilemma) → **REVEAL (74%)** → where the rest went → 2022–2026, including today's government |
| Ch. 7 Why it matters | 12:03–13:00 | 7. (global meaning) | Why should anyone care? → the resource curse (OPINION), world links, line to remember |
| Ending | 13:00–13:27 | — | Open question for the comments; next video |

---

## Pronunciation (`say`) notes

The AI voice reads the `say` form. Spelling on screen and in subtitles stays the same. **The owner approved six
pronunciations (decision 4); they are now in `pipeline/channel.json` → `pronunciations` and in `GLOSSARY.md`.** The
build applies them to every line automatically, so the `say` forms below still work, and the plain spelling is safe
too. Note that the rule for "Kachin" applies to every episode, not only this one.

| Written | `say` | Status |
|---|---|---|
| Hpakant | "Pah-kant" | ✅ approved, in `channel.json` (Burmese ဖားကန့်, aspirated *hp*) |
| Kachin | "Kuh-chin" | ✅ approved, in `channel.json` |
| Mogaung | "Moh-gowng" | ✅ approved, in `channel.json` (now map only; not narrated, decision 9) |
| fei cui (翡翠) | "fay tsway" | ✅ approved, in `channel.json` |
| Wai Khar | "Why Kah" | ✅ approved, in `channel.json` |
| Ruili | "Ray-lee" | ✅ approved, in `channel.json` |
| Uyu (Uru) River | "Oo-yoo" | **not used in narration** (FC 6b: name not settled); on-screen map label only, if sourced |
| Yunnan | "Yoon-nahn" | map label only in this draft |
| KIA | "K. I. A." | so the voice doesn't say the car brand "Kia" |
| UN / EITI | "U.N." / "E. I. T. I." | — |
| Myanma Gems Enterprise | "Myan-mah Gems Enterprise" | still suggested: not in the owner's approved list, so it stays in scene 53's `say` only ("Myanma" is the official spelling, not a typo) |
| Aung San Suu Kyi | "Aung San Soo Chee" | already in `channel.json` |
| Min Aung Hlaing | "Min Aung Lai" | already in `channel.json` (scene 93a) |
| UN (scenes 85, 93a), US (scene 2) | "U.N.", "U.S." | written into the `say` |
| Years and numbers | "twenty fourteen", "seventeen hundreds", "nineteen sixty-two", "twenty-seven point four million U.S. dollars", "one hundred and seventy" | written into each line's `say` |

---

## The documentary, scene by scene

Times are scene start times (spoken words ÷ 2.5, plus planned silences). One idea per scene, with a new turn about
every 20–40 s. No image is held for more than 5 s. The logo sits top-right and the centre watermark is on every frame
(BLUEPRINT §6).

### Cold open: the global question

*Loop:* Main loop opens: when one stone can be worth millions, who really benefits? Paid off at the reveal (Chapter 6).

| # | Time | English narration | Burmese subtitle | On screen | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 1 | 0:00 | China's luxury market wants this green stone. | တရုတ်ရဲ့ ဇိမ်ခံပစ္စည်း ဈေးကွက်က \| ဒီ အစိမ်းရောင် ကျောက်ကို \| လိုချင်ပါတယ်။ | Macro push-in on polished jadeite (Burke Museum cabochon, Joe Mabel, CC BY-SA 3.0). No place names yet. Title type fades in: THE PRICE OF *GREEN*. | — | F61, F76 (demand from China) |
| 2 | 0:03 | In April 2014, one necklace made of it sold at auction in Hong Kong for 27.4 million US dollars, a world record for jade jewellery.<br>*say:* "In April twenty fourteen, one necklace made of it sold at auction in Hong Kong for twenty-seven point four million U.S. dollars, a world record for jade jewellery." | ၂၀၁၄ ဧပြီလမှာ \| ဒီကျောက်နဲ့ လုပ်ထားတဲ့ \| ဆွဲကြိုး တစ်ကုံးဟာ \| ဟောင်ကောင် လေလံပွဲမှာ \| အမေရိကန်ဒေါ်လာ ၂၇.၄ သန်းနဲ့ \| ရောင်းရပြီး \| ကျောက်စိမ်း လက်ဝတ်ရတနာအတွက် \| ကမ္ဘာ့စံချိန် ဖြစ်ခဲ့ပါတယ်။ | Hong Kong auction-preview photo (Nov 2018, CC BY-SA 4.0), caption "Auction preview, Hong Kong, 2018 (not the 2014 sale)". Big number: US$27.4 MILLION. Source line: Sotheby's Hong Kong, April 2014 · Guinness World Records. | ESTABLISHED | F13 · FC 4 |
| 3 | 0:14 | But far from the auction rooms, the people who search for this stone live in an entirely different reality. | ဒါပေမဲ့ လေလံခန်းမတွေနဲ့ \| ဝေးတဲ့နေရာမှာ \| ဒီကျောက်ကို ရှာဖွေနေသူတွေကတော့ \| လုံးဝ ကွဲပြားတဲ့ ဘဝ တစ်ခုမှာ \| နေထိုင်နေကြပါတယ်။ | Hard cut: wide photo of a company jade mine (Arezarni, Jan 2018, CC BY-SA 3.0). Date stamp "2018" only; the place is named in Chapter 2. Slow drift, nothing held over 5 s. | — | F53, F79 |
| 4 | 0:22 | Some dig through mountains of mining waste by hand, hoping to find a piece the big machines missed. | တချို့က စက်ကြီးတွေ လွတ်သွားတဲ့ \| ကျောက်တစ်တုံး တွေ့မလားဆိုပြီး \| တောင်လို ပုံနေတဲ့ မိုင်းမြေစာတွေကို \| လက်နဲ့ တူးရှာကြပါတယ်။ | Rubble-slope photo "Jade Mine 2" (Yin Min Tun, Mar 2018, CC BY-SA 3.0), date stamp. Crop or blur any identifiable face. | ESTABLISHED | F53, F79–F81 · FC 14b, 16a |
| 5 | 0:29 | Around them, whole hills have been dug away. | သူတို့ ပတ်ဝန်းကျင်မှာ \| တောင်ကုန်း တစ်ခုလုံးတွေ \| တူးဖော်ခံရလို့ ပျောက်ကုန်ပါပြီ။ | Sentinel-2 satellite image, 3 August 2020 · Contains modified Copernicus Sentinel data 2020. Slow zoom out. | ESTABLISHED | F48, F109 · FC 12a |
| 6 | 0:32 | So when one stone can be worth millions, who really benefits from it? | ဒါဆို ကျောက် တစ်တုံးက \| သန်းချီ တန်ဖိုးရှိနိုင်တဲ့အခါ \| တကယ် အကျိုးခံစားရသူက \| ဘယ်သူလဲ။ | Black frame. Large type: Who really *benefits*? One second of silence, then the theme enters. | — | (the question; paid off at the reveal) |

### Promise

*Loop:* Promises one number at the end, and warns that experts argue about it. Does not give it away.

| # | Time | English narration | Burmese subtitle | On screen | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 7 | 0:38 | To find out, we'll follow this stone from an emperor's palace, to a mining town caught in a war, to the phone screens where it sells today. | အဖြေရှာဖို့ ကျွန်တော်တို့ ဒီကျောက်ကို \| ဧကရာဇ်ရဲ့ နန်းတော်ကနေ \| စစ်ပွဲကြားက မိုင်းမြို့ တစ်မြို့၊ \| ဒီနေ့ ရောင်းနေတဲ့ \| ဖုန်းမျက်နှာပြင်တွေအထိ \| လိုက်ကြည့်သွားပါမယ်။ | Three-panel strip builds with dates: Qing jadeite vase, 1700s → mine, 2018 → phone outline with a livestream icon (motion graphic). | — | F10 · F103 · F67 (FC 3a, 24a, 25a) |
| 8 | 0:49 | At the end, we'll reach one number that answers the question. It comes from official records, and experts still argue about what it means. | နောက်ဆုံးမှာ \| ဒီမေးခွန်းကို ဖြေပေးမယ့် \| ဂဏန်း တစ်ခုဆီ ရောက်လာပါမယ်။ \| အဲဒီ ဂဏန်းက တရားဝင် \| မှတ်တမ်းတွေက လာပြီး \| ဘာကို ဆိုလိုသလဲဆိုတာ \| ကျွမ်းကျင်သူတွေ အခုထိ \| ငြင်းခုံနေကြဆဲပါ။ | Blurred number card "US$ ???" with tag COMING UP. Paper-rustle effect. | — | F92 · FC 20a (held back to the reveal) |

### Chapter 1: A stone worth millions (owner part 1: why is jade so valuable?)

*Loop:* Small loop: why is this green stone worth so much? Closed at the end of the chapter (rarity, colour, royal prestige), which opens the next loop: where does it come from?

| # | Time | English narration | Burmese subtitle | On screen | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 9 | 0:59 | The first surprise is that 'jade' is really two different stones. | ပထမ အံ့ဩစရာကတော့ \| ကျောက်စိမ်း လို့ ခေါ်တာဟာ \| တကယ်တော့ \| မတူတဲ့ ကျောက် နှစ်မျိုး \| ဖြစ်နေတာပါ။ | Chapter card "1 · A stone worth *millions*". British Museum boulders of nephrite and jadeite (Andres Rueda, CC BY 2.0), caption "Two stones called jade". | ESTABLISHED | F01 · FC 1a |
| 10 | 1:03 | One is nephrite, the stone Chinese artists carved for thousands of years. | တစ်မျိုးက nephrite ဖြစ်ပြီး \| တရုတ် အနုပညာရှင်တွေ \| နှစ်ထောင်ချီ ထွင်းခဲ့တဲ့ ကျောက်ပါ။ | "Mutton-fat" nephrite, Hotan Cultural Museum (John Hill, CC BY-SA 3.0). Label: NEPHRITE. | ESTABLISHED | F07 · FC §4 (4) |
| 11 | 1:08 | The other is a rarer, harder stone called jadeite, and that is the stone in the record-breaking necklace. | နောက်တစ်မျိုးကတော့ \| ပိုရှားပြီး ပိုမာတဲ့ \| jadeite ကျောက်ဖြစ်ပြီး \| စံချိန်တင် ဆွဲကြိုးက \| ဒီကျောက်ပါ။ | Raw jadeite (Dave Dyet, public domain) beside the polished cabochon. Label: JADEITE · rarer · harder. | ESTABLISHED | F01, F03, F13 · FC 1a, 4 |
| 12 | 1:15 | The most valuable kind, 'imperial' jade, gets its intense green from tiny traces of chromium. | အဖိုးအတန်ဆုံး အမျိုးအစားဖြစ်တဲ့ \| ဧကရာဇ် ကျောက်စိမ်းက \| ခရိုမီယမ် အနည်းငယ် ပါလို့ \| စိမ်းရင့်တဲ့ အရောင် ရပါတယ်။ | Polished green jadeite: the Burke Museum cabochon from scene 1, a new close crop (Joe Mabel, CC BY-SA 3.0). Element tile "Cr · chromium" slides in. (If the James St. John "chromian jade" photo is ever used here instead, caption it "Chromium-rich jade rock (maw sit sit), Kachin State · not imperial jade".) | ESTABLISHED | F04 · FC 2 |
| 13 | 1:21 | Yet for most of China's history, the most prized jade was white nephrite, much of it carried from the far west of today's China. | ဒါပေမဲ့ တရုတ် သမိုင်းရဲ့ အများစုမှာ \| အမြတ်နိုးဆုံး ကျောက်က \| အဖြူရောင် nephrite ဖြစ်ပြီး \| အများအပြားကို ဒီနေ့ တရုတ်ရဲ့ \| အနောက်ဘက် အစွန်ကနေ \| သယ်လာခဲ့တာပါ။ | Map of China: arrow from Khotan (today Hotan, Xinjiang) east towards the capital. Timeline bar "thousands of years" (no start date on screen). | ESTABLISHED | F07 · FC §4 (4) · final pass B3 |
| 14 | 1:31 | Then, in the 1700s, a brighter green stone began to arrive from the south-west, from a neighbouring kingdom.<br>*say:* "Then, in the seventeen hundreds, a brighter green stone began to arrive from the south-west, from a neighbouring kingdom." | ပြီးတော့ ၁၈ ရာစုမှာ \| ပိုတောက်တဲ့ အစိမ်းရောင် \| ကျောက်တစ်မျိုး \| အနောက်တောင်ဘက်က \| အိမ်နီးချင်း ဘုရင့်နိုင်ငံ တစ်ခုကနေ \| စရောက်လာပါတယ်။ | Same map: a second arrow enters Yunnan from the south-west. The country it comes from is shaded with a "?" (held until Chapter 2). | ESTABLISHED | F10 · FC 3a |
| 15 | 1:38 | The Chinese called it fei cui, the word for kingfisher, after the bird's bright green-blue feathers.<br>*say:* "The Chinese called it fay tsway, the word for kingfisher, after the bird's bright green-blue feathers." | တရုတ်တွေက ဒါကို \| ပိန်ညင်းငှက် လို့ အဓိပ္ပာယ်ရတဲ့ \| fei cui လို့ ခေါ်ပြီး \| ဒီငှက်ရဲ့ တောက်ပတဲ့ \| အစိမ်းပြာရောင် အမွေးကို \| အစွဲပြုထားတာပါ။ | Big type 翡翠 *fei cui* = kingfisher. Kingfisher drawing labelled "Illustration". | ESTABLISHED | F10 · FC 3d |
| 16 | 1:45 | By the end of that century, it had become a fashion at the court of China's last imperial dynasty. | အဲဒီ ရာစု ကုန်ခါနီးမှာ \| တရုတ်ရဲ့ နောက်ဆုံး \| ဧကရာဇ် မင်းဆက်ရဲ့ \| နန်းတွင်းမှာ \| ခေတ်စားလာခဲ့ပါတယ်။ | Jadeite arrow vase, China, 1700s, British Museum (Vassil, CC0), on-screen text "Qing dynasty". Then the Jadeite Cabbage, National Palace Museum, Taipei (NPM, OGDL-Taiwan 1.0), caption only, not narrated. | ESTABLISHED | F10, F12 · FC 3a, 3b |
| 17 | 1:52 | So the green jade many people now think of as deeply Chinese became fashionable in China only about 250 to 300 years ago.<br>*say:* "So the green jade many people now think of as deeply Chinese became fashionable in China only about two hundred and fifty to three hundred years ago." | ဒါကြောင့် လူအများက \| အလွန် တရုတ်ဆန်တယ်လို့ ထင်ကြတဲ့ \| အစိမ်းရောင် ကျောက်စိမ်းဟာ \| တရုတ်မှာ ခေတ်စားလာတာ \| နှစ် ၂၅၀ ကနေ ၃၀၀ လောက်ပဲ \| ရှိသေးတာပါ။ | Timeline: long grey bar "nephrite: thousands of years", short green bar "jadeite: about 250–300 years". | ESTABLISHED | F07, F10 · FC 3a, §4 (4) |
| 18 | 2:03 | Rarity, colour and royal prestige help explain why a string of green beads can sell for millions. | ရှားပါးမှု၊ အရောင်နဲ့ \| ဘုရင့် ဂုဏ်သိက္ခာက \| အစိမ်းရောင် ပုတီး တစ်ကုံး \| သန်းချီ ရောင်းရတာကို ရှင်းပြရာမှာ \| အထောက်အကူ ဖြစ်ပါတယ်။ | Three words stack: RARITY · COLOUR · PRESTIGE. Back to the necklace number. | — | Summary of this chapter (F01, F04, F10, F13) |
| 19 | 2:10 | But where does the world's finest jadeite actually come from? | ဒါပေမဲ့ ကမ္ဘာ့ အကောင်းဆုံး \| ကျောက်စိမ်းက တကယ်တော့ \| ဘယ်ကလာတာလဲ။ | The "?" country on the map pulses. | — | (loop to Chapter 2) |

### Chapter 2: Where the green comes from (owner part 2: how Myanmar became the source)

*Loop:* Small loop: where does it come from, and how did it reach China? Closed at the end of the chapter.

| # | Time | English narration | Burmese subtitle | On screen | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 20 | 2:14 | Jadeite is found in a few places, from Guatemala to Japan, but most of the world's finest jadeite comes from northern Myanmar. | jadeite ကျောက်ကို \| Guatemala ကနေ ဂျပန်အထိ \| နေရာ အနည်းငယ်မှာ တွေ့ရပေမဲ့ \| ကမ္ဘာ့ အကောင်းဆုံး jadeite \| အများစုက \| မြန်မာနိုင်ငံ မြောက်ပိုင်းက \| လာပါတယ်။ | Chapter card "2 · Where the *green* comes from". World map with dots: Guatemala, California, Russia, Japan, Myanmar (redrawn by RBS; source line "GIA"). The Myanmar dot grows; the "?" from Chapter 1 resolves. No percentage (FC 1c). | ESTABLISHED | F05, F06 · FC 1b, 1c |
| 21 | 2:23 | Myanmar, also called Burma, is a country in Southeast Asia, between India, China and Thailand. | ဗမာပြည် လို့လည်း ခေါ်တဲ့ မြန်မာဟာ \| အိန္ဒိယ၊ တရုတ်နဲ့ ထိုင်းကြားက \| အရှေ့တောင်အာရှ နိုင်ငံ တစ်ခုပါ။ | LOCATOR MAP (first mention): Southeast Asia, Myanmar highlighted; India, China and Thailand labelled. | ESTABLISHED | BLUEPRINT §1 first mention |
| 22 | 2:29 | Its northernmost region, Kachin State, borders China and is home to the Kachin, a group of related peoples, most of them Christian.<br>*say:* "Its northernmost region, Kuh-chin State, borders China and is home to the Kuh-chin, a group of related peoples, most of them Christian." | မြောက်ဘက် အစွန်ဆုံး ဒေသဖြစ်တဲ့ \| ကချင်ပြည်နယ်ဟာ \| တရုတ်နဲ့ နယ်ချင်း ထိစပ်နေပြီး \| အချင်းချင်း ဆက်နွယ်တဲ့ \| လူမျိုးစုတွေဖြစ်တဲ့ \| ကချင်လူမျိုးတွေ နေထိုင်ရာ ဖြစ်ပြီး \| သူတို့ အများစုက ခရစ်ယာန်တွေပါ။ | Map zooms to Kachin State; the China border is traced in a bright line. Label "Kachin: a group of related peoples". No photos of people. | ESTABLISHED | F84 · FC 6a, 6d, §3 |
| 23 | 2:37 | In its western hills lies Hpakant, the mining town at the heart of Myanmar's jade industry.<br>*say:* "In its western hills lies Pah-kant, the mining town at the heart of Myanmar's jade industry." | ပြည်နယ်ရဲ့ အနောက်ဘက် \| တောင်တန်းတွေထဲမှာ \| မြန်မာ့ ကျောက်စိမ်း လုပ်ငန်းရဲ့ \| ဗဟိုချက်ဖြစ်တဲ့ \| ဖားကန့် မိုင်းမြို့ ရှိပါတယ်။ | Pin at Hpakant (≈25.61°N, 96.31°E, FC D1); Myitkyina and Mandalay labelled on the map only; scale note "≈400 km to Mandalay, straight line". Hpakant town photo, Jan 2018 (Arezarni, CC BY-SA 3.0). No river name (FC 6b). | ESTABLISHED | F19, F20 · FC 6a, 6c, 6d, D1 |
| 24 | 2:44 | A legend, written down by a British official in 1888, says a trader from China picked up a stone to balance the load on his mule.<br>*say:* "A legend, written down by a British official in eighteen eighty-eight, says a trader from China picked up a stone to balance the load on his mule." | ၁၈၈၈ မှာ ဗြိတိသျှ အရာရှိ တစ်ဦး \| မှတ်တမ်းတင်ခဲ့တဲ့ ဒဏ္ဍာရီ တစ်ခုအရ \| တရုတ်က ကုန်သည် တစ်ဦးဟာ \| သူ့ လားပေါ်က ဝန်ကို ညီအောင် \| ကျောက်တစ်တုံး \| ကောက်ယူခဲ့တယ် ဆိုပါတယ်။ | Stick-figure trader and mule, burned-in labels "Illustration" and "LEGEND". No date for the legend's events on screen. The illustration then folds away like paper (paper sound). | LEGEND · RECONSTRUCTION (illustration) | F22 · FC 7 |
| 25 | 2:55 | Some jade dealers claim that China once went to war for this stone. | ကျောက်စိမ်း ကုန်သည် တချို့က \| တရုတ်ဟာ ဒီကျောက်အတွက် \| တစ်ချိန်က စစ်ဖြစ်ခဲ့တယ်လို့ \| ဆိုကြပါတယ်။ | Claim card, tag DISPUTED: "Claim: China went to war for jade · Source: a gem dealer's book". | DISPUTED (unsupported) | F26, C2 · FC 9a |
| 26 | 3:00 | Historians find no evidence of that. China did fight the Burmese kingdom in the 1760s, but over control of the border states.<br>*say:* "Historians find no evidence of that. China did fight the Burmese kingdom in the seventeen sixties, but over control of the border states." | သမိုင်းပညာရှင်တွေက \| အဲဒီအတွက် အထောက်အထား \| မတွေ့ပါဘူး။ \| တရုတ်က ၁၇၆၀ ပြည့်လွန်နှစ်တွေမှာ \| မြန်မာ ဘုရင့်နိုင်ငံနဲ့ \| တကယ် စစ်ဖြစ်ခဲ့ပေမဲ့ \| နယ်စပ်က ပြည်နယ်ငယ်တွေကို \| ထိန်းချုပ်ဖို့ ဖြစ်ပါတယ်။ | War map with simple arrows (Bhamo, Ava), dates 1765–1769. Source line: Dai Yingcong, Modern Asian Studies, 2004. Tag ESTABLISHED. | ESTABLISHED | F25 · FC 9a |
| 27 | 3:09 | What the records do show is a trade route. For centuries, the jade passed through a market town on the road to China, where Burmese rulers taxed it. | မှတ်တမ်းတွေက \| တကယ် ပြတာကတော့ \| ကုန်သွယ်ရေး လမ်းကြောင်း တစ်ခုပါ။ \| ရာစုနှစ်ချီ ကျောက်စိမ်းဟာ \| တရုတ်ပြည်ဘက် သွားတဲ့ လမ်းပေါ်က \| ဈေးမြို့ တစ်မြို့ကို \| ဖြတ်သွားပြီး \| အဲဒီမှာ မြန်မာ ဘုရင်တွေက \| အခွန် ကောက်ခဲ့ပါတယ်။ | Animated route map: Hpakant → **Mogaung (pin and label on the map only; not narrated, owner decision 9)** → Bhamo → Yunnan. Source line: Hansard 1887; Chang 2004. | ESTABLISHED | F24 · FC 8a · final pass D2 |
| 28 | 3:21 | Then mule caravans carried it over the mountains into China. | ပြီးတော့ လားကုန်သည် တန်းတွေက \| တောင်တန်းတွေကို ကျော်ပြီး \| တရုတ်ပြည်ထဲ \| သယ်ဆောင်သွားပါတယ်။ | Mule caravan in the hills, burned-in label "AI reconstruction" (no sepia, no fake age). The route line continues into China; map label "Yunnan, China" (on screen only, not narrated). | RECONSTRUCTION | F24 · FC 8a |
| 29 | 3:25 | After Britain conquered upper Burma in 1885, its officials took over the jade quarries and leased them out.<br>*say:* "After Britain conquered upper Burma in eighteen eighty-five, its officials took over the jade quarries and leased them out." | ၁၈၈၅ မှာ ဗြိတိန်က \| အထက်မြန်မာပြည်ကို \| သိမ်းပိုက်ပြီးနောက် \| ဗြိတိသျှ အရာရှိတွေက \| ကျောက်စိမ်း တွင်းတွေကို \| ထိန်းချုပ်ပြီး \| ငှားရမ်းပေးခဲ့ပါတယ်။ | Document close-up: Hansard, House of Commons, 23 Aug 1887, typeset by RBS, key line highlighted ("jade quarries … in the Mogaung District"). Date stamp. | ESTABLISHED | F31 · FC 10a |
| 30 | 3:32 | After the country's army seized power in 1962, it nationalised gem mining, and much of the trade went underground.<br>*say:* "After the country's army seized power in nineteen sixty-two, it nationalised gem mining, and much of the trade went underground." | ၁၉၆၂ မှာ နိုင်ငံရဲ့ စစ်တပ်က \| အာဏာသိမ်းပြီးနောက် \| ကျောက်မျက် တူးဖော်ရေးကို \| နိုင်ငံပိုင် သိမ်းယူခဲ့ပြီး \| ကုန်သွယ်မှု အများအပြားက \| မှောင်ခို ဖြစ်သွားပါတယ်။ | Timeline bar: 1885 British rule · 1962 army takes power. Map arrows go faint ("underground"). | ESTABLISHED | F34 · FC 10c |
| 31 | 3:40 | The government has sold jade at its own auctions since the mid-1960s.<br>*say:* "The government has sold jade at its own auctions since the mid nineteen sixties." | အစိုးရက ၁၉၆၀ ပြည့်လွန်နှစ် \| အလယ်ပိုင်းကတည်းက \| ကိုယ်ပိုင် လေလံပွဲတွေမှာ \| ကျောက်စိမ်း ရောင်းချခဲ့ပါတယ်။ | Photo: inspecting jade, Mandalay, 21 Feb 2019 (Etan J. Tal, CC BY-SA 4.0); caption says it is a market, not the state auction. | ESTABLISHED | F35 · FC 10d |
| 32 | 3:46 | Global Witness, a British research and campaign group, studied one of those sales. | ဗြိတိန် အခြေစိုက် သုတေသနနဲ့ \| လှုပ်ရှားမှု အဖွဲ့ဖြစ်တဲ့ \| Global Witness က \| အဲဒီ ရောင်းပွဲ တစ်ခုကို \| လေ့လာခဲ့ပါတယ်။ | Text card: "Global Witness (UK) · investigates natural-resource corruption · report, Oct 2015". No report photos (copyright). | — | GW2015 · FC §3 (first mention) |
| 33 | 3:51 | It found that at the government's 2014 sale, some jade sold for almost 2.9 million dollars a kilo.<br>*say:* "It found that at the government's twenty fourteen sale, some jade sold for almost two point nine million dollars a kilo." | အစိုးရရဲ့ ၂၀၁၄ ရောင်းပွဲမှာ \| ကျောက်စိမ်း တချို့ကို တစ်ကီလိုကို \| ဒေါ်လာ ၂.၉ သန်းနီးပါးအထိ \| ရောင်းခဲ့တယ်လို့ \| အဲဒီအဖွဲ့က တွေ့ရှိခဲ့ပါတယ်။ | Number card "up to US$2.89 million per kg", tag ESTIMATE, source line "Global Witness 2015, p.26 · single source". Not called a record. **Kept by owner decision 5:** attributed in the narration ("It found…", i.e. Global Witness) and on screen. | ESTIMATE (single source) | F14 · FC 5 · final pass B4 (GW p.26: US$2.89m) |
| 34 | 3:59 | So what has all this demand done to the land itself? | ဒါဆို ဒီ ဝယ်လိုအားတွေက \| မြေကြီးကို ဘာတွေ ဖြစ်စေခဲ့သလဲ။ | Map pulls back to the Hpakant pin; transition to landscape. | — | (closes Chapter 2; opens Chapter 3) |

### Chapter 3: The mountains that disappear (owner part 3: Hpakant and its landscape)

*Loop:* Small loop: what has the demand done to the land? Closed with the 2015 collapse, and a tease ("it would not be the deadliest") carried to Chapter 5.

| # | Time | English narration | Burmese subtitle | On screen | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 35 | 4:04 | In these hills, jade has also paid for a war. | ဒီ တောင်တန်းတွေမှာ \| ကျောက်စိမ်းက \| စစ်ပွဲ တစ်ခုအတွက်လည်း \| ငွေ ထောက်ပံ့ပေးခဲ့ပါတယ်။ | Chapter card "3 · The mountains that *disappear*". | — | F39, F101 |
| 36 | 4:08 | Since 1961, the Kachin Independence Army, or KIA, has fought Myanmar's military here on and off.<br>*say:* "Since nineteen sixty-one, the Kuh-chin Independence Army, or K. I. A., has fought Myanmar's military here on and off." | ၁၉၆၁ ကတည်းက \| ကချင်လွတ်လပ်ရေးတပ်မတော်၊ \| ဒါမှမဟုတ် KIA က \| ဒီမှာ မြန်မာ့ စစ်တပ်နဲ့ \| ရပ်လိုက် တိုက်လိုက် \| ဖြစ်နေခဲ့ပါတယ်။ | Map of Kachin State, label "Kachin Independence Army (KIA), formed 5 Feb 1961". | ESTABLISHED | F38 · FC 11a, §3 |
| 37 | 4:15 | Jade has long been the Kachin army's main source of money.<br>*say:* "Jade has long been the Kuh-chin army's main source of money." | ကျောက်စိမ်းဟာ ကာလ ကြာမြင့်စွာ \| KIA ရဲ့ အဓိက \| ငွေရင်းမြစ် ဖြစ်ခဲ့ပါတယ်။ | Source line: Global Witness 2015, p.14 · The Irrawaddy, 2022. | ESTABLISHED | F39, F101 · FC 11b |
| 38 | 4:20 | The military pushed into the jade mines, and Global Witness believes losing them was a key reason the Kachin army signed a ceasefire in 1994.<br>*say:* "The military pushed into the jade mines, and Global Witness believes losing them was a key reason the Kuh-chin army signed a ceasefire in nineteen ninety-four." | စစ်တပ်က ကျောက်စိမ်း မိုင်းတွေထဲ \| ထိုးဖောက် ဝင်ရောက်ခဲ့ပြီး \| မိုင်းတွေ ဆုံးရှုံးသွားတာက \| ၁၉၉၄ မှာ KIA \| အပစ်အခတ်ရပ်စဲရေး \| လက်မှတ်ထိုးရတဲ့ \| အဓိက အကြောင်းရင်း ဖြစ်တယ်လို့ \| Global Witness က ယူဆပါတယ်။ | Date card "Ceasefire · 24 Feb 1994" (ESTABLISHED). The motive line is tagged OPINION: "Global Witness's assessment". | ESTABLISHED (ceasefire) · OPINION (motive, Global Witness) | F39 · FC 11c, 11d |
| 39 | 4:30 | After the ceasefire, the government handed mining concessions to companies, many of them linked to the military. | အပစ်အခတ်ရပ်ပြီးနောက် \| အစိုးရက မိုင်းလုပ်ကွက်တွေကို \| ကုမ္ပဏီတွေဆီ ပေးခဲ့ပြီး \| အများအပြားက စစ်တပ်နဲ့ \| ဆက်စပ်နေပါတယ်။ | The mining tract fills with concession blocks (schematic, labelled "Illustration"). Photo: large company mine, Hpakant, Jan 2018 (Arezarni, CC BY-SA 3.0). | ESTABLISHED | F40 · FC 11d |
| 40 | 4:37 | Giant machines dig the hills away, and the waste is piled into unstable mountains of rubble and mud. | စက်ကြီးတွေက တောင်ကုန်းတွေကို \| တူးဖျက်ပြီး \| မြေစာတွေကို \| မတည်ငြိမ်တဲ့ ကျောက်စရစ်နဲ့ ရွှံ့ \| တောင်ပုံကြီးတွေအဖြစ် \| ပုံထားပါတယ်။ | Pan across rubble slopes ("Jade Mine 4", Yin Min Tun, 2018). Simple motion graphic of a waste heap rising. | ESTABLISHED | F46–F48 · FC 12a |
| 41 | 4:44 | 'Now jade mountains disappear in just a few days,' a jade businessman told Global Witness in 2015.<br>*say:* "Now jade mountains disappear in just a few days, a jade businessman told Global Witness in twenty fifteen." | “အခုဆို ကျောက်စိမ်း တောင်တွေဟာ \| ရက်အနည်းငယ်အတွင်း \| ပျောက်သွားပါတယ်” လို့ \| ကျောက်စိမ်း စီးပွားရေးသမား \| တစ်ဦးက ၂၀၁၅ မှာ \| Global Witness ကို \| ပြောခဲ့ပါတယ်။ | Quote card, word for word, source line "Jade businessman (anonymous), Global Witness 2015, p.6". | ESTABLISHED (quote verified) | F45 · FC 12b |
| 42 | 4:51 | From above, the damage is plain: craters, polluted lakes and streams, and forests cut down. | အပေါ်စီးက ကြည့်ရင် \| ကျင်းကြီးတွေ၊ ညစ်ညမ်းတဲ့ \| ကန်နဲ့ ချောင်းတွေ၊ \| ခုတ်ထွင်ခံရတဲ့ သစ်တောတွေနဲ့ \| ပျက်စီးမှုကို ရှင်းရှင်း မြင်ရပါတယ်။ | Before/after: US Defense Mapping Agency chart, 1990 (public domain, label "map, 1990") → "Sentinel-2 satellite image, 3 August 2020 · Contains modified Copernicus Sentinel data 2020". A map and a satellite image are different kinds of picture: no like-for-like photo comparison is implied. | ESTABLISHED | F59, F109 |
| 43 | 4:57 | Some of those waste heaps have collapsed. On 21 November 2015, one gave way onto people living beside it, and more than 100 people were killed.<br>*say:* "Some of those waste heaps have collapsed. On the twenty-first of November, twenty fifteen, one gave way onto people living beside it, and more than one hundred people were killed." | အဲဒီ မြေစာပုံ တချို့ \| ပြိုကျခဲ့ပါတယ်။ \| ၂၀၁၅ နိုဝင်ဘာ ၂၁ ရက်မှာ \| မြေစာပုံ တစ်ခု \| ဘေးမှာ နေထိုင်သူတွေပေါ် ပြိုကျလို့ \| လူ ၁၀၀ ကျော် သေဆုံးခဲ့ပါတယ်။ | Map pin and date card only. Music drops out. No images of victims or rescue. | ESTABLISHED | F49 · FC 13a, 13b |
| 44 | 5:09 | Many more were missing. It would not be the deadliest collapse. | နောက်ထပ် အများအပြား \| ပျောက်ဆုံးခဲ့ပါတယ်။ \| ဒါဟာ အသေအပျောက် အများဆုံး \| ပြိုကျမှု မဟုတ်သေးပါဘူး။ | Silence for one beat, then the route line runs from Hpakant east to the Chinese border. | ESTABLISHED | F49 · FC 13b; tease of 2 July 2020 |
| 45 | 5:15 | To see why the digging goes on, follow the stone to its buyers. | တူးဖော်မှု ဘာကြောင့် ဆက်ဖြစ်နေလဲ \| သိချင်ရင် \| ကျောက်ကို ဝယ်သူတွေဆီ \| လိုက်ကြည့်ရအောင်။ | Route line reaches the border. | — | (loop to Chapter 4) |

### Chapter 4: The market across the border (owner part 4: Chinese luxury market and world demand)

*Loop:* Small loop: who buys it, and can anyone stop the trade? Closed with the sanctions gap; a bigger question (how much is it worth?) is carried to the turn in Chapter 6.

| # | Time | English narration | Burmese subtitle | On screen | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 46 | 5:20 | Much of the demand for this jade comes from China. | ဒီ ကျောက်စိမ်းအတွက် \| ဝယ်လိုအား အများအပြားက \| တရုတ်က လာပါတယ်။ | Chapter card "4 · The market across the *border*". | ESTABLISHED | F76 · FC 22d |
| 47 | 5:24 | China's own customs records show about 12 billion dollars of jade and other gems imported from Myanmar in 2014.<br>*say:* "China's own customs records show about twelve billion dollars of jade and other gems imported from Myanmar in twenty fourteen." | ၂၀၁၄ မှာ မြန်မာကနေ \| ဒေါ်လာ ၁၂ ဘီလီယံလောက်ရှိတဲ့ \| ကျောက်စိမ်းနဲ့ တခြား \| ကျောက်မျက်တွေ \| တင်သွင်းခဲ့တယ်လို့ \| တရုတ်ရဲ့ ကိုယ်ပိုင် \| အကောက်ခွန် မှတ်တမ်းက \| ပြပါတယ်။ | Number card "≈ US$12.3 billion · 2014". Source line: Chinese customs data, via Global Witness 2015. | ESTABLISHED (official data) | F61 · FC 18a |
| 48 | 5:32 | Chinese state media say about nine-tenths of the jade sold in China comes from Myanmar. | တရုတ်မှာ ရောင်းတဲ့ ကျောက်စိမ်းရဲ့ \| ဆယ်ပုံ ကိုးပုံလောက်က \| မြန်မာက လာတယ်လို့ \| တရုတ် နိုင်ငံပိုင် မီဒီယာက ဆိုပါတယ်။ | Icon row: 9 of 10 stones green, source line "China Daily, 2016 and 2019 (attributed)". | ATTRIBUTED (source line) | F66 · FC 25c |
| 49 | 5:38 | The way it is sold has changed, too. In Ruili, a Chinese town on the Myanmar border, one jade market alone reported selling 1.6 billion yuan of jade through livestreams in 2018.<br>*say:* "The way it is sold has changed, too. In Ray-lee, a Chinese town on the Myanmar border, one jade market alone reported selling one point six billion yuan of jade through livestreams in twenty eighteen." | ရောင်းချပုံလည်း \| ပြောင်းလဲလာပါတယ်။ \| မြန်မာ နယ်စပ်က တရုတ်မြို့ ရွှေလီမှာ \| ကျောက်စိမ်းဈေး တစ်ခုတည်းကပဲ \| ၂၀၁၈ မှာ \| အွန်လိုင်း တိုက်ရိုက်ထုတ်လွှင့်ပြီး \| ယွမ် ၁.၆ ဘီလီယံဖိုး \| ရောင်းခဲ့တယ်လို့ ဆိုပါတယ်။ | Map pin: Ruili on the border. Phone-frame motion graphic (no real streamer). Source line: "Xinhua, 17 Jan 2020, citing the market's manager". | ATTRIBUTED | F67 · FC 25a · final pass B5 |
| 50 | 5:51 | Chinese shoppers, traders, companies and the Chinese state play very different roles in this story. | တရုတ် ဝယ်သူတွေ၊ ကုန်သည်တွေ၊ \| ကုမ္ပဏီတွေနဲ့ တရုတ် နိုင်ငံတော်ဟာ \| ဒီဇာတ်လမ်းမှာ \| အလွန် ကွဲပြားတဲ့ \| အခန်းကဏ္ဍတွေ ရှိပါတယ်။ | Four separate icons: shopper · trader · company · state. No national stereotypes. | — | C6 |
| 51 | 5:57 | The United States banned imports from Burma in 2003, extended the ban in 2008 to Burmese jade that came through other countries, and lifted it in 2016.<br>*say:* "The United States banned imports from Burma in two thousand three, extended the ban in two thousand eight to Burmese jade that came through other countries, and lifted it in twenty sixteen." | အမေရိကန်က ၂၀၀၃ မှာ \| မြန်မာက ကုန်ပစ္စည်း တင်သွင်းမှုကို \| ပိတ်ပင်ခဲ့ပြီး \| ၂၀၀၈ မှာ တခြား နိုင်ငံတွေကနေ \| ဖြတ်လာတဲ့ မြန်မာ ကျောက်စိမ်းကိုပါ \| ပိတ်ပင်မှု တိုးချဲ့ခဲ့ကာ \| ၂၀၁၆ မှာ \| ရုပ်သိမ်းခဲ့ပါတယ်။ | First card "2003 · Burmese Freedom and Democracy Act: import ban" → document card "JADE Act, Public Law 110-286, 29 July 2008" (closes the third-country route) → date card "7 Oct 2016 · ban lifted (Executive Order 13742)". | ESTABLISHED | F71, F72 · FC 22a, 22b (lifted, not repealed) · final pass B6 (HRW, 29 Jul 2008; GIA JADE Act FAQ) |
| 52 | 6:10 | Then, in February 2021, Myanmar's military seized power from the elected government.<br>*say:* "Then, in February twenty twenty-one, Myanmar's military seized power from the elected government." | ပြီးတော့ ၂၀၂၁ ဖေဖော်ဝါရီမှာ \| မြန်မာ့ စစ်တပ်က \| ရွေးကောက်တင်မြှောက်ခံ အစိုးရဆီက \| အာဏာ သိမ်းယူခဲ့ပါတယ်။ | Date card "1 February 2021 · coup". Map of Myanmar. | ESTABLISHED | BLUEPRINT §1 first mention |
| 53 | 6:15 | Within months, the United States, Britain and the European Union sanctioned Myanma Gems Enterprise, the state company that controls and sells Myanmar's gems.<br>*say:* "Within months, the United States, Britain and the European Union sanctioned Myan-mah Gems Enterprise, the state company that controls and sells Myanmar's gems." | လ အနည်းငယ်အတွင်း \| အမေရိကန်၊ ဗြိတိန်နဲ့ ဥရောပ သမဂ္ဂက \| မြန်မာ့ ကျောက်မျက်တွေကို \| ထိန်းချုပ် ရောင်းချတဲ့ \| နိုင်ငံပိုင် ကုမ္ပဏီ \| Myanma Gems Enterprise ကို \| ပိတ်ဆို့ အရေးယူခဲ့ပါတယ်။ | Three dated cards: US 8 Apr 2021 · UK 17 May 2021 · EU 21 Jun 2021. | ESTABLISHED | F73–F75 · FC 22c, D4 |
| 54 | 6:24 | But analysts point out a problem: China, the biggest buyer, never joined these sanctions. | ဒါပေမဲ့ အကြီးဆုံး ဝယ်သူ တရုတ်က \| ဒီ ပိတ်ဆို့မှုတွေမှာ \| ဘယ်တုန်းကမှ မပါဝင်ခဲ့ဘူး ဆိုတဲ့ \| ပြဿနာကို လေ့လာသူတွေက \| ထောက်ပြကြပါတယ်။ | Map: sanction lines around the West; the route to China stays open. Source line: Egreteau 2011 (East-West Center). | ESTABLISHED (fact) · analysis attributed | F76 · FC 22d |
| 55 | 6:30 | Global Witness also compared the two sets of official figures. | Global Witness က \| တရားဝင် ကိန်းဂဏန်း နှစ်စုံကိုလည်း \| နှိုင်းယှဉ်ခဲ့ပါတယ်။ | Two document icons: "China customs, 2014" and "Myanmar declared production, 2014". | — | F62 · FC 18b |
| 56 | 6:34 | China recorded jade imports weighing less than a third of what Myanmar said it had mined that year. | အဲဒီနှစ်မှာ တရုတ်က \| မှတ်တမ်းတင်ခဲ့တဲ့ \| ကျောက်စိမ်း တင်သွင်းမှု \| အလေးချိန်ဟာ \| မြန်မာက တူးဖော်ခဲ့တယ်လို့ ပြောတဲ့ \| ပမာဏရဲ့ သုံးပုံ တစ်ပုံတောင် \| မပြည့်ပါဘူး။ | Two weight bars: 5.4 million kg vs 16.7 million kg. Tag ESTIMATE · "Global Witness analysis of official data". | ESTIMATE (attributed) | F62 · FC 18b |
| 57 | 6:41 | Part of the gap may be stones kept in storage. But industry insiders told Global Witness that most jade, perhaps 50 to 80 percent, is smuggled straight across the border.<br>*say:* "Part of the gap may be stones kept in storage. But industry insiders told Global Witness that most jade, perhaps fifty to eighty percent, is smuggled straight across the border." | ကွာဟချက် တစ်စိတ်တစ်ပိုင်းက \| သိုလှောင်ထားတဲ့ \| ကျောက်တွေ ဖြစ်နိုင်ပါတယ်။ \| ဒါပေမဲ့ ကျောက်စိမ်း အများစု၊ \| ၅၀ ကနေ ၈၀ ရာခိုင်နှုန်းလောက်ကို \| နယ်စပ်ဖြတ်ပြီး တိုက်ရိုက် \| မှောင်ခိုတင်ပို့တယ်လို့ \| လုပ်ငန်းတွင်း သိသူတွေက \| Global Witness ကို ပြောပါတယ်။ | The gap in the bar shades grey: "stored? smuggled?" Tag DISPUTED · "industry sources via Global Witness". Never "vanished". | DISPUTED | F62 · FC 18b, 18c |
| 58 | 6:53 | So how much is this trade really worth, and where does the money go? | ဒါဆို ဒီ ကုန်သွယ်မှုက \| တကယ် ဘယ်လောက် တန်ဖိုးရှိပြီး \| ငွေတွေ ဘယ်ကို ရောက်သွားသလဲ။ | Main-loop card returns: Who really *benefits*? | — | (main loop restated) |

### Chapter 5: The unwashed (owner part 5: the people and communities)

*Loop:* Small loop: who are the people closest to the stone, and what happened on 2 July 2020? Second strong beat: the satellite-study finding.

| # | Time | English narration | Burmese subtitle | On screen | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 59 | 6:59 | Back in Hpakant, independent jade pickers, known locally as 'the unwashed', search the waste of the big mines for stones.<br>*say:* "Back in Pah-kant, independent jade pickers, known locally as the unwashed, search the waste of the big mines for stones." | ဖားကန့်မှာတော့ \| ကိုယ်ပိုင် ကျောက်ရှာသူတွေက \| မိုင်းကြီးတွေရဲ့ မြေစာထဲမှာ \| ကျောက်စိမ်းကို လက်နဲ့ \| ရှာဖွေကြပါတယ်။ | Chapter card "5 · The *unwashed*". Wide landscape; people only as distant, unidentifiable figures. Type: "the unwashed" (English only; no Burmese spelling, FC 16b). | ESTABLISHED | F79, F81 · FC 16b |
| 60 | 7:07 | Government estimates put the number of hand-pickers as high as 400,000; journalists' estimates are closer to 300,000.<br>*say:* "Government estimates put the number of hand-pickers as high as four hundred thousand; journalists' estimates are closer to three hundred thousand." | လက်နဲ့ ရှာသူ အရေအတွက်ကို \| အစိုးရက ၄ သိန်းအထိ ခန့်မှန်းပြီး \| သတင်းထောက်တွေရဲ့ \| ခန့်မှန်းချက်ကတော့ \| ၃ သိန်းနားမှာ ရှိပါတယ်။ | Range bar 300,000–400,000, tag ESTIMATE. Source line: Ministry estimate via IGC 2019 · TIME 2017, AFP. | ESTIMATE (range) | F79 · FC 16a |
| 61 | 7:15 | Most of them are migrants from other parts of Myanmar. | သူတို့ အများစုက \| မြန်မာနိုင်ငံ တခြား ဒေသတွေကနေ \| ပြောင်းရွှေ့ လာသူတွေပါ။ | Map of Myanmar: arrows from other regions converge on Hpakant (schematic). | ESTABLISHED | F80 · FC 14b, 16a |
| 62 | 7:19 | In the mining camps, heroin and methamphetamine use is widespread, many reports say, and some link it to the pain of the work. | မိုင်း စခန်းတွေမှာ \| ဘိန်းဖြူနဲ့ စိတ်ကြွဆေး သုံးစွဲမှု \| ကျယ်ကျယ်ပြန့်ပြန့် ရှိတယ်လို့ \| သတင်း အများအပြားက ဆိုပြီး \| တချို့က အလုပ်ရဲ့ နာကျင်မှုနဲ့ \| ဆက်စပ်ပြကြပါတယ်။ | Text card only: no images of drug use or of identifiable people. Source lines: Global Witness 2015 · BBC 2019 · NBC News · VOA. No percentage (FC 17b). | ESTABLISHED (pattern) | F82 · FC 17a, 17b |
| 63 | 7:28 | Then came the morning of 2 July 2020.<br>*say:* "Then came the morning of the second of July, twenty twenty." | ပြီးတော့ ၂၀၂၀ ဇူလိုင် ၂ ရက် \| မနက်ခင်း ရောက်လာပါတယ်။ | Date card on black. Music out. Silence after the line. | ESTABLISHED | F51 · FC 14a |
| 64 | 7:34 | At a site called Wai Khar, a huge heap of mining waste collapsed into a lake, and a wave of mud and water swept over the people below.<br>*say:* "At a site called Why Kah, a huge heap of mining waste collapsed into a lake, and a wave of mud and water swept over the people below." | Wai Khar လို့ ခေါ်တဲ့ နေရာမှာ \| မိုင်းမြေစာပုံ အကြီးကြီး တစ်ခု \| ကန်ထဲ ပြိုကျပြီး \| ရွှံ့နဲ့ ရေ လှိုင်းက \| အောက်က လူတွေကို \| ဖုံးလွှမ်း သွားပါတယ်။ | "Sentinel-2 satellite image, 3 August 2020 · Contains modified Copernicus Sentinel data 2020", with the note "the first cloud-free view after the 2 July collapse". Map pin. No reconstruction of the disaster and no footage of victims (FC §6). | ESTABLISHED | F51 · FC 14a |
| 65 | 7:45 | At least 170 people were killed, and most of them were independent jade pickers.<br>*say:* "At least one hundred and seventy people were killed, and most of them were independent jade pickers." | အနည်းဆုံး လူ ၁၇၀ သေဆုံးခဲ့ပြီး \| အများစုက \| ကိုယ်ပိုင် ကျောက်ရှာသူတွေ \| ဖြစ်ပါတယ်။ | Type: "At least 170" ESTABLISHED. Small line: "Some estimates: up to 200 (DISPUTED)". | ESTABLISHED | F52, F53 · FC 14a, 14b |
| 66 | 7:52 | Heavy rain had fallen in the days before, and the authorities had warned against mining there the day before. Early reports blamed the rain. | မတိုင်ခင် ရက်တွေမှာ \| မိုး သည်းထန်စွာ ရွာခဲ့ပြီး \| တစ်ရက် အလိုမှာ အာဏာပိုင်တွေက \| အဲဒီမှာ မတူးဖို့ သတိပေးခဲ့ပါတယ်။ \| အစောပိုင်း သတင်းတွေက \| မိုးကို အပြစ်ပုံခဲ့ကြပါတယ်။ | Calendar strip of the days before 2 July with rain icons. Source lines: BBC; Red Cross; Reuters ("heavy rains triggered the collapse"). | ESTABLISHED | F51 · FC 14c (note) |
| 67 | 8:02 | But a satellite study later found the rain that year had been normal or lighter than usual. | ဒါပေမဲ့ နောက်ပိုင်း \| ဂြိုဟ်တု လေ့လာမှု တစ်ခုက \| အဲဒီနှစ်ရဲ့ မိုးရေချိန်ဟာ \| ပုံမှန် ဒါမှမဟုတ် \| ပုံမှန်ထက် နည်းခဲ့တာကို \| တွေ့ရှိခဲ့ပါတယ်။ | Study card: Lin et al., ISPRS Journal of Photogrammetry and Remote Sensing, 2021 (peer-reviewed). Tag ESTABLISHED. No rainfall numbers (FC 14d). | ESTABLISHED | F54 · FC 14c |
| 68 | 8:09 | The pit walls were too steep, and the slope had been moving for months. | တွင်း နံရံတွေက \| မတ်လွန်းနေပြီး \| မြေစောင်းက လနဲ့ချီ \| ရွေ့နေခဲ့တာပါ။ | Slope diagram labelled "Illustration"; arrow "moving since early 2020". | ESTABLISHED | F54 · FC 14c |
| 69 | 8:14 | As the journal Nature put it in a headline, the disaster was 'caused by poor planning, say data sleuths'. | Nature သိပ္ပံဂျာနယ်ရဲ့ \| ခေါင်းစဉ် တစ်ခုအရ \| ဒီ ဘေးအန္တရာယ်ဟာ \| “စီမံကိန်း ညံ့ဖျင်းမှုကြောင့် \| ဖြစ်တယ်လို့ \| ဒေတာ စုံစမ်းသူတွေ ဆိုပါတယ်”။ | Headline card: "Deadly Myanmar mine disaster caused by poor planning, say data sleuths" · Nature 595, 2021. | ESTABLISHED | NATURE2021 · FC 14c |
| 70 | 8:22 | The minister leading the government inquiry said the victims had died 'because of their greed', a remark that angered miners. | အစိုးရ စုံစမ်းရေးကို \| ဦးဆောင်တဲ့ ဝန်ကြီးက \| သေဆုံးသူတွေဟာ \| သူတို့ရဲ့ လောဘကြောင့် \| သေတာလို့ ပြောခဲ့ပြီး \| ဒီစကားက မိုင်းလုပ်သားတွေကို \| ဒေါသထွက်စေခဲ့ပါတယ်။ | Quote card with the English quote as published, note "Reported remark, translated from English report" · The Irrawaddy; BBC, 2020. The Burmese subtitle uses reported speech, with no quotation marks. Shown after the study, not beside it as an equal (FC §6, C5). | ATTRIBUTED (statement) | F57 · FC 15b |
| 71 | 8:30 | Aung San Suu Kyi, then the leader of the elected government, blamed unemployment. | အဲဒီတုန်းက \| ရွေးကောက်တင်မြှောက်ခံ အစိုးရရဲ့ \| ခေါင်းဆောင်ဖြစ်တဲ့ \| ဒေါ်အောင်ဆန်းစုကြည်ကတော့ \| အလုပ်လက်မဲ့ ဖြစ်မှုကို \| အကြောင်းရင်းအဖြစ် ပြောခဲ့ပါတယ်။ | Text card with source line: AP, 4 Jul 2020. No photo needed. | ATTRIBUTED (statement) | F57 · FC 15b · final pass B7 (State Counsellor, the de facto leader) |
| 72 | 8:35 | And according to the BBC, families were paid compensation only if a body was found. | BBC ရဲ့ သတင်းအရ \| အလောင်း တွေ့မှသာ \| မိသားစုတွေကို \| လျော်ကြေး ပေးခဲ့ပါတယ်။ | Text card, source line "BBC, 4 Aug 2020". No amount on screen. | ATTRIBUTED | F55 · FC 15a |
| 73 | 8:41 | So who profits from these mines? | ဒါဆို ဒီ မိုင်းတွေကနေ \| ဘယ်သူ အမြတ် ရနေလဲ။ | Main-loop card: Who really *benefits*? | — | (loop to Chapter 6) |

### Chapter 6: Who really benefits? (owner parts 6 and 7: political power, resource governance, and the question)

*Loop:* Small loop: how much is the jade worth, and where does the money go? The turn (competing estimates and the livelihoods dilemma) comes first; the reveal pays off the main loop; then the answer to "where did the rest go?" (who holds the licences); then the story is brought up to date.

| # | Time | English narration | Burmese subtitle | On screen | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 74 | 8:43 | To answer that, start with the money. How much is all this jade worth? Here, the evidence divides. | အဲဒါကို ဖြေဖို့ \| ငွေကနေ စကြည့်ရအောင်။ \| ဒီ ကျောက်စိမ်း အားလုံးက \| ဘယ်လောက် တန်ဖိုးရှိလဲ။ \| ဒီနေရာမှာ အထောက်အထားတွေ \| ကွဲပြားသွားပါတယ်။ | Chapter card "6 · Who really *benefits*?". THE TURN. Empty range chart: "How much is Myanmar's jade worth?" | — | C1 |
| 75 | 8:51 | Official sales at the government's 2014 auctions came to about 3.5 billion dollars.<br>*say:* "Official sales at the government's twenty fourteen auctions came to about three and a half billion dollars." | အစိုးရရဲ့ ၂၀၁၄ လေလံပွဲတွေမှာ \| တရားဝင် ရောင်းရငွေက \| ဒေါ်လာ ၃.၅ ဘီလီယံလောက် \| ရှိပါတယ်။ | Bar 1: "Official auction sales, 2014: ≈ US$3.5bn" · ESTABLISHED (official) · MEITI; Global Witness table of official data. | ESTABLISHED (official) | F63 as corrected · FC 19a |
| 76 | 8:57 | Harvard researchers estimated about 8 billion dollars in 2011.<br>*say:* "Harvard researchers estimated about eight billion dollars in twenty eleven." | ဟားဗတ် သုတေသီတွေက \| ၂၀၁၁ မှာ \| ဒေါ်လာ ၈ ဘီလီယံလောက်လို့ \| ခန့်မှန်းခဲ့ပါတယ်။ | Bar 2: "Harvard Ash Center, 2011: ≈ US$8bn" · ESTIMATE · Reuters 2013. | ESTIMATE | F96 · FC 19b |
| 77 | 9:01 | And Global Witness estimated that the jade officially produced in 2014 was worth as much as 31 billion dollars. That is a sum equal to almost half of Myanmar's official economic output.<br>*say:* "And Global Witness estimated that the jade officially produced in twenty fourteen was worth as much as thirty-one billion dollars. That is a sum equal to almost half of Myanmar's official economic output." | Global Witness ကတော့ \| ၂၀၁၄ မှာ တရားဝင် \| ထုတ်လုပ်ခဲ့တဲ့ ကျောက်စိမ်းဟာ \| ဒေါ်လာ ၃၁ ဘီလီယံအထိ \| တန်ဖိုးရှိတယ်လို့ ခန့်မှန်းခဲ့ပါတယ်။ \| ဒါဟာ မြန်မာ့ တရားဝင် \| စီးပွားရေး ထုတ်လုပ်မှုရဲ့ \| ထက်ဝက်နီးပါးနဲ့ ညီမျှတဲ့ \| ငွေပမာဏ ဖြစ်ပါတယ်။ | Bar 3 grows tall: "Global Witness, 2014: up to US$31bn" · tag DISPUTED. Note under it: "≈ 48% of official GDP (a comparison, not a share of the economy)". | DISPUTED | F90 · FC 19d, 19e (never "half the economy") |
| 78 | 9:15 | Global Witness itself says its figures are only estimates, and one of the Harvard researchers called this one 'possible though not certain'. | Global Witness ကိုယ်တိုင်က \| သူတို့ ကိန်းဂဏန်းတွေဟာ \| ခန့်မှန်းချက်တွေသာ \| ဖြစ်တယ်လို့ ဆိုပြီး \| ဟားဗတ် သုတေသီ တစ်ဦးကတော့ \| ဒီကိန်းဂဏန်းကို \| “ဖြစ်နိုင်ပေမဲ့ မသေချာဘူး” လို့ \| ပြောခဲ့ပါတယ်။ | Two notes under bar 3, each with its source line: "All of these estimates are just that – estimates" (Global Witness 2015, p.26) · "possible though not certain" (David Dapice, Harvard Ash Center, via AP, Oct 2015). | DISPUTED | C1b · FC 19d · final pass B8 |
| 79 | 9:24 | There is also a real dilemma. Hundreds of thousands of people make a living from jade, so any ban or sanction risks hurting the poorest first. | တကယ့် အကျပ်အတည်း တစ်ခုလည်း \| ရှိပါတယ်။ \| လူ သိန်းချီက ကျောက်စိမ်းနဲ့ \| အသက်မွေးနေကြလို့ \| ပိတ်ပင်မှု ဒါမှမဟုတ် \| ပိတ်ဆို့မှု မှန်သမျှက \| အဆင်းရဲဆုံး လူတွေကို \| အရင်ဆုံး ထိခိုက်စေနိုင်ပါတယ်။ | Scales graphic: "livelihoods" vs "safety and fairness". Tag: competing views. | OPINION (competing views, C4) | C4; F79, F102 |
| 80 | 9:34 | But one figure comes from Myanmar's own records. | ဒါပေမဲ့ ကိန်းဂဏန်း တစ်ခုကတော့ \| မြန်မာ့ ကိုယ်ပိုင် မှတ်တမ်းတွေက \| လာတာပါ။ | Music drops to a single low note. The blurred "US$ ???" card from the promise returns. | — | (reveal set-up) |
| 81 | 9:38 | Myanmar's own transparency reports show the government collected only a few hundred million dollars from jade and gems. | မြန်မာ့ ကိုယ်ပိုင် \| ပွင့်လင်းမြင်သာမှု အစီရင်ခံစာအရ \| အစိုးရဟာ ကျောက်စိမ်းနဲ့ \| ကျောက်မျက်တွေကနေ \| ဒေါ်လာ သန်းရာချီလောက်ပဲ \| ကောက်ခံ ရရှိခဲ့ပါတယ်။ | **THE REVEAL.** The number unblurs: "≈ US$389 million" · government revenue from jade and gems, FY2014/15 · Myanmar EITI report (via NRGI) · small note "MEITI says the figure may be overstated" · tag ESTABLISHED (official). | ESTABLISHED (official) | F92 · FC 20a |
| 82 | 9:45 | Against Global Witness's estimate, that is under two percent. | Global Witness ရဲ့ \| ခန့်မှန်းချက်နဲ့ ယှဉ်ရင် \| ဒါဟာ ၂ ရာခိုင်နှုန်းတောင် \| မပြည့်ပါဘူး။ | The US$31bn bar returns; a sliver at its base lights up: "under 2%". Tag DISPUTED · "depends on Global Witness's US$31bn estimate". Two seconds of silence. | DISPUTED | F92 · FC 20a |
| 83 | 9:50 | By Global Witness's calculation, the most expensive kilo of jade sold at the 2014 auction could have paid for 147 health clinics in Kachin State for a year.<br>*say:* "By Global Witness's calculation, the most expensive kilo of jade sold at the twenty fourteen auction could have paid for one hundred and forty-seven health clinics in Kuh-chin State for a year." | Global Witness တွက်ချက်မှုအရ \| ၂၀၁၄ လေလံပွဲမှာ ရောင်းခဲ့တဲ့ \| အဈေးအကြီးဆုံး \| ကျောက်စိမ်း တစ်ကီလိုနဲ့ \| ကချင်ပြည်နယ်က \| ဆေးခန်း ၁၄၇ ခုကို \| တစ်နှစ်လုံး \| ငွေ ထောက်ပံ့နိုင်ခဲ့မှာပါ။ | 147 small clinic icons fill the frame. Tag ESTIMATE · Global Witness 2015, p.27 · clinic cost: Physicians for Human Rights. **Kept by owner decision 5:** attributed in the narration and on screen. | ESTIMATE (attributed) | F94 · FC 20b |
| 84 | 10:03 | So where did the rest of the money go? | ဒါဆို ကျန်တဲ့ ငွေတွေက \| ဘယ်ကို ရောက်သွားသလဲ။ | The 31bn bar dims; arrows lead away from it, unlabelled for now. | — | (answers the main loop: who benefits) |
| 85 | 10:07 | A UN fact-finding mission found that the military's own companies held many jade-mining licences.<br>*say:* "A U.N. fact-finding mission found that the military's own companies held many jade-mining licences." | ကုလသမဂ္ဂရဲ့ \| အချက်အလက် ရှာဖွေရေး မစ်ရှင်က \| စစ်တပ်ရဲ့ ကိုယ်ပိုင် ကုမ္ပဏီတွေဟာ \| ကျောက်စိမ်း တူးဖော်ခွင့် လိုင်စင် \| အများအပြားကို ကိုင်ထားတာ \| တွေ့ရှိခဲ့ပါတယ်။ | Document close-up: UN Independent International Fact-Finding Mission on Myanmar, A/HRC/42/CRP.3, 5 Aug 2019, key line highlighted. | ESTABLISHED | FC 21a (UN FFM 2019) |
| 86 | 10:12 | Global Witness found that one of them held more than anyone else. | အဲဒီထဲက ကုမ္ပဏီ တစ်ခုက \| ဘယ်သူ့ထက်မဆို \| ပိုများများ ကိုင်ထားတယ်လို့ \| Global Witness က \| တွေ့ရှိခဲ့ပါတယ်။ | Bar-chart icon, unnamed. **Not named, by owner decision 2.** Source line: Global Witness, Jade and Conflict, 2021. | ATTRIBUTED (single investigation) | F99 · FC 21a |
| 87 | 10:17 | Global Witness also reported that companies linked to military leaders' families and other powerful figures recorded hundreds of millions of dollars in jade sales at the 2014 auction.<br>*say:* "Global Witness also reported that companies linked to military leaders' families and other powerful figures recorded hundreds of millions of dollars in jade sales at the twenty fourteen auction." | စစ်ခေါင်းဆောင်တွေရဲ့ မိသားစုတွေနဲ့ \| တခြား ဩဇာကြီးသူတွေနဲ့ \| ဆက်စပ်တဲ့ ကုမ္ပဏီတွေက \| ၂၀၁၄ လေလံပွဲမှာ \| ကျောက်စိမ်း ရောင်းရငွေ \| ဒေါ်လာ သန်းရာချီ \| မှတ်တမ်းတင်ခဲ့တယ်လို့ \| Global Witness က \| အစီရင်ခံခဲ့ပါတယ်။ | Text card, no names or logos. **Not named, by owner decision 2:** the attributed wording stays. Source line: Global Witness 2015. | ATTRIBUTED (allegation) | F97 · FC §5 |
| 88 | 10:29 | Global Witness and the International Crisis Group, a conflict research organisation, report that the warring sides also share jade profits. | Global Witness နဲ့ \| ပဋိပက္ခ သုတေသန အဖွဲ့ \| International Crisis Group \| နှစ်ဖွဲ့လုံးက \| တိုက်ခိုက်နေတဲ့ နှစ်ဖက်စလုံး \| ကျောက်စိမ်း အမြတ်ကိုလည်း \| ခွဲဝေ ယူကြတယ်လို့ ဆိုပါတယ်။ | Two arrows from opposite sides meeting at one jade stone (motion graphic). Source lines: Global Witness 2021 · International Crisis Group. | ATTRIBUTED | F100, F102 · FC 21b |
| 89 | 10:37 | But the scale is not equal: Global Witness found that the state's gem company and military-owned companies held stakes in most of the large jade mines. | ဒါပေမဲ့ အတိုင်းအတာချင်း မတူပါဘူး၊ \| ကြီးမားတဲ့ ကျောက်စိမ်းမိုင်း \| အများစုမှာ \| နိုင်ငံပိုင် ကျောက်မျက် ကုမ္ပဏီနဲ့ \| စစ်တပ်ပိုင် ကုမ္ပဏီတွေက \| အစုရှယ်ယာ ပါဝင်ခဲ့တယ်လို့ \| Global Witness က \| တွေ့ရှိခဲ့ပါတယ်။ | Proportion graphic: large block "state and military companies: stakes in most large mines", small block "armed-group taxes" (schematic, no numbers). Source line: "Global Witness 2015, p.27 · UN Fact-Finding Mission 2019". | ATTRIBUTED | C7; F40, F95, F99 · FC 21b (proportion note) · final pass B9 |
| 90 | 10:47 | As one jade businessman told Global Witness: 'The tree is in our garden, but we are not allowed to eat the fruit.' | ကျောက်စိမ်း စီးပွားရေးသမား \| တစ်ဦးက \| Global Witness ကို ပြောခဲ့သလိုပဲ၊ \| “သစ်ပင်က ကျွန်တော်တို့ \| ခြံထဲမှာ ရှိပေမဲ့ \| အသီးကို စားခွင့် မရှိပါဘူး”။ | Quote card, word for word. Source line: "Jade businessman, Global Witness 2015, p.74". Not called a proverb. | ATTRIBUTED (quote verified) | F85 · FC 27 |
| 91 | 10:56 | Meanwhile, the mines themselves became a prize in the war. In 2022, the military government, then called the State Administration Council, announced a halt to jade mining around Hpakant, citing safety and the environment.<br>*say:* "Meanwhile, the mines themselves became a prize in the war. In twenty twenty-two, the military government, then called the State Administration Council, announced a halt to jade mining around Pah-kant, citing safety and the environment." | တစ်ချိန်တည်းမှာ \| မိုင်းတွေ ကိုယ်တိုင်က \| စစ်ပွဲမှာ လုယူကြတဲ့ \| ဆုလာဘ် ဖြစ်လာပါတယ်။ \| ၂၀၂၂ မှာ အဲဒီတုန်းက \| နိုင်ငံတော်စီမံအုပ်ချုပ်ရေးကောင်စီလို့ \| ခေါ်တဲ့ စစ်အစိုးရက \| လုံခြုံရေးနဲ့ သဘာဝပတ်ဝန်းကျင်ကို \| အကြောင်းပြပြီး \| ဖားကန့် တဝိုက် \| ကျောက်စိမ်း တူးဖော်မှုကို \| ရပ်ဆိုင်းကြောင်း ကြေညာခဲ့ပါတယ်။ | Date card "31 Mar 2022", label "military government (then the State Administration Council)". | ATTRIBUTED (announcement) | F102 · FC 23, §3 |
| 92 | 11:10 | The Kachin army said the order was aimed at its funding, and warned that it 'will only hurt the people'.<br>*say:* "The Kuh-chin army said the order was aimed at its funding, and warned that it will only hurt the people." | KIA ကတော့ ဒီအမိန့်က \| သူတို့ ရန်ပုံငွေကို \| ပစ်မှတ်ထားတာပါလို့ ပြောပြီး \| ပြည်သူတွေကိုပဲ \| ထိခိုက်စေမှာပါလို့ \| သတိပေးခဲ့ပါတယ်။ | Quote card with the English quote as published, "will only hurt the people" · KIA spokesman, The Irrawaddy, 5 Apr 2022 · note "translated from English report". The Burmese subtitle uses reported speech, with no quotation marks. | ATTRIBUTED | F102 · FC 23 · final pass B10 |
| 93 | 11:18 | In 2024, the Kachin army and its allies captured positions and mines around Hpakant. As of December 2026, control of the mines is split and fought over.<br>*say:* "In twenty twenty-four, the Kuh-chin army and its allies captured positions and mines around Pah-kant. As of December twenty twenty-six, control of the mines is split and fought over." | ၂၀၂၄ မှာ KIA နဲ့ မဟာမိတ်တွေက \| ဖားကန့် တဝိုက်က \| စခန်းတွေနဲ့ မိုင်းတွေကို \| သိမ်းယူခဲ့ပါတယ်။ \| ၂၀၂၆ ဒီဇင်ဘာ အထိ \| မိုင်းတွေရဲ့ ထိန်းချုပ်မှုဟာ \| အပိုင်းပိုင်း ကွဲနေပြီး \| အပြန်အလှန် လုယူ \| တိုက်ခိုက်နေကြဆဲပါ။ | Map: KIA gains 2024 (hatched), then split and contested zones with date stamp "as of Dec 2026". **[RE-CHECK IN THE WEEK OF SCRIPT LOCK, FC 24b.]** | ESTABLISHED (2024) · DISPUTED (current control, date-stamped) | F103 · FC 24a, 24b |
| 93a | 11:30 | In 2025 and 2026, the military held elections that UN human rights officials and Human Rights Watch had said beforehand could not be free or fair. In April 2026, the former coup leader, Min Aung Hlaing, became president.<br>*say:* "In twenty twenty-five and twenty twenty-six, the military held elections that U.N. human rights officials and Human Rights Watch had said beforehand could not be free or fair. In April twenty twenty-six, the former coup leader, Min Aung Hlaing, became president." | ၂၀၂၅ နဲ့ ၂၀၂၆ မှာ \| စစ်တပ်က ရွေးကောက်ပွဲ ကျင်းပခဲ့ပြီး \| အဲဒီ ရွေးကောက်ပွဲတွေဟာ \| လွတ်လပ်မှုလည်း ရှိနိုင်မှာ မဟုတ်၊ \| တရားမျှတမှုလည်း \| ရှိနိုင်မှာ မဟုတ်ဘူးလို့ \| ကုလသမဂ္ဂ လူ့အခွင့်အရေး \| အရာရှိတွေနဲ့ \| Human Rights Watch က \| ကြိုပြီး ပြောခဲ့ကြပါတယ်။ \| ၂၀၂၆ ဧပြီမှာ \| အာဏာသိမ်း ခေါင်းဆောင်ဟောင်း \| မင်းအောင်လှိုင်က \| သမ္မတ ဖြစ်လာပါတယ်။ | **Restored by owner decision 8 (BLUEPRINT §1 first-mention wording, shortened).** Text cards only: "2025–26 · elections held by the military" with a source line for the warnings beforehand ("UN Special Rapporteur Tom Andrews · UN High Commissioner Volker Türk · Human Rights Watch, Oct–Nov 2025"); then "April 2026 · Min Aung Hlaing, former coup leader, becomes president" (sworn in 10 Apr 2026; Al Jazeera, AP, Anadolu). No portrait needed. **[RE-CHECK AT SCRIPT LOCK, as BLUEPRINT §1 requires before each use.]** | ESTABLISHED (elections held; presidency) · ATTRIBUTED (the warnings beforehand that they could not be free or fair) | BLUEPRINT §1 (current government) · FC §3 (military government now) · final pass B11, D1 |
| 94 | 11:45 | Even the system that produced that official figure has stopped. The EITI, an international scheme that asks countries to publish what they earn from mining, suspended Myanmar after the 2021 coup.<br>*say:* "Even the system that produced that official figure has stopped. The E. I. T. I., an international scheme that asks countries to publish what they earn from mining, suspended Myanmar after the twenty twenty-one coup." | အဲဒီ တရားဝင် ကိန်းဂဏန်းကို \| ထုတ်ပေးခဲ့တဲ့ စနစ်တောင် \| ရပ်သွားပါပြီ။ \| တူးဖော်ရေးကနေ ရတဲ့ ဝင်ငွေကို \| ထုတ်ပြန်ဖို့ နိုင်ငံတွေကို တောင်းဆိုတဲ့ \| နိုင်ငံတကာ အစီအစဉ်ဖြစ်တဲ့ EITI က \| ၂၀၂၁ အာဏာသိမ်းပြီးနောက် \| မြန်မာကို ဆိုင်းငံ့ခဲ့ပါတယ်။ | EITI text card (no logo unless licensed): "Suspended 2021". | ESTABLISHED | F108 · FC 26a, §3 · final pass B12 (the MEITI reports still exist; the reporting process stopped) |
| 95 | 12:00 | In 2024, it removed Myanmar from its list.<br>*say:* "In twenty twenty-four, it removed Myanmar from its list." | ၂၀၂၄ မှာတော့ \| မြန်မာကို စာရင်းထဲက \| ပယ်ဖျက်လိုက်ပါတယ်။ | Date card "29 Feb 2024 · delisted". | ESTABLISHED | F108 · FC 26a |

### Chapter 7: Why it matters to the world

*Loop:* Answers BRAND's third question: why should people everywhere care? Ends on the line to remember.

| # | Time | English narration | Burmese subtitle | On screen | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 96 | 12:03 | Why should this matter to someone who has never been to Myanmar? | မြန်မာကို တစ်ခါမှ မရောက်ဖူးသူ \| တစ်ယောက်အတွက် \| ဒါက ဘာကြောင့် \| အရေးပါသင့်သလဲ။ | Chapter card "7 · Why it *matters*". Globe slowly turning; Myanmar small. | — | BRAND positioning |
| 97 | 12:08 | In our view, jade is one of the clearest examples of what economists call the 'resource curse'. | ကျွန်တော်တို့ အမြင်မှာတော့ \| ကျောက်စိမ်းဟာ \| စီးပွားရေး ပညာရှင်တွေ \| သယံဇာတ ကျိန်စာ လို့ ခေါ်တဲ့ အရာရဲ့ \| အထင်ရှားဆုံး ဥပမာတွေထဲက \| တစ်ခုပါ။ | Type: RESOURCE CURSE, tag OPINION. | OPINION | GW2015 p.95 ("resource curse"); RESEARCH, Global connection |
| 98 | 12:15 | It describes a pattern: when something precious is found in a poor, contested place, the people who live on top of it often pay the price. | ဆင်းရဲပြီး အငြင်းပွားနေတဲ့ \| နေရာ တစ်ခုမှာ \| အဖိုးတန် တစ်ခုခု တွေ့တဲ့အခါ \| အဲဒီ မြေပေါ်မှာ နေတဲ့ လူတွေက \| မကြာခဏ ဒဏ်ခံရတတ်တယ် \| ဆိုတဲ့ ပုံစံကို ဖော်ပြတာပါ။ | Simple flow diagram: stone → border → showroom; the money arrow leaves the hills. | OPINION | RESEARCH, story in one paragraph; Global connection |
| 99 | 12:25 | And this story runs through the whole world: auction houses in Hong Kong, heavy machines from international manufacturers, Western sanctions, and livestream shoppers. | ဟောင်ကောင်က လေလံအိမ်တွေ၊ \| နိုင်ငံတကာ ထုတ်လုပ်သူတွေရဲ့ \| စက်ကြီးတွေ၊ \| အနောက်နိုင်ငံ ပိတ်ဆို့မှုတွေနဲ့ \| အွန်လိုင်း တိုက်ရိုက် ဝယ်သူတွေအထိ \| ဒီဇာတ်လမ်းက ကမ္ဘာတစ်ဝှမ်းလုံးကို \| ဖြတ်သန်းနေပါတယ်။ | Fast montage of earlier visuals, one per phrase (auction preview · company mine · sanction cards · phone frame). Source line for the machines: Swedwatch 2020, via Reuters. | ESTABLISHED | F13, F47, F71–F75, F67 |
| 100 | 12:34 | A jade businessman described the trade to Global Witness as Myanmar's 'big state secret'. When so much jade crosses borders without records, a buyer far away has little way of knowing who was paid along the way. | ကျောက်စိမ်း စီးပွားရေးသမား \| တစ်ဦးက Global Witness ကို \| ဒီ ကုန်သွယ်မှုဟာ မြန်မာ့ \| “နိုင်ငံတော် လျှို့ဝှက်ချက်ကြီး” \| ဖြစ်တယ်လို့ ပြောခဲ့ပါတယ်။ \| ကျောက်စိမ်း အများကြီး \| မှတ်တမ်းမဲ့ နယ်စပ်ဖြတ်နေတဲ့အခါ \| ဝေးလံတဲ့ ဝယ်သူ တစ်ယောက်အနေနဲ့ \| လမ်းတစ်လျှောက် ဘယ်သူ ငွေရခဲ့လဲ \| သိဖို့ ခက်ပါတယ်။ | "Report title: Jade: Myanmar's 'Big State Secret' (Global Witness, 2015)". Then a single green bead on white; the trail behind it fades. Tag OPINION on the second sentence. | ATTRIBUTED (quote, a jade businessman via Global Witness) · OPINION (second sentence) | GW2015 (intro and endnote 2: interview with a jade businessman, 2014); F62 · final pass B13 |
| 101 | 12:49 | So the real price of green is not only what a buyer pays in a showroom. Much of it is paid in the hills where the stone is dug. | ဒါကြောင့် အစိမ်းရောင်အတွက် \| တကယ် ပေးရတဲ့ တန်ဖိုးဟာ \| အရောင်းဆိုင်မှာ ဝယ်သူ ပေးတဲ့ \| ဈေးနှုန်း တစ်ခုတည်း မဟုတ်ပါဘူး။ \| အများအပြားကို ကျောက်တူးတဲ့ \| တောင်တန်းတွေမှာ \| ပေးဆပ်နေရတာပါ။ | THE LINE TO REMEMBER, in large type over the Hpakant landscape. | OPINION | Summary of Chapters 3, 5 and 6 |

### Ending

*Loop:* One line to remember (above), an open question, and where to watch next. RBS takes no side.

| # | Time | English narration | Burmese subtitle | On screen | Evidence label | Source (research row) |
|---|---|---|---|---|---|---|
| 102 | 13:00 | Jade has been treasured for centuries, but the question it leaves is hard. | ကျောက်စိမ်းကို ရာစုနှစ်ချီ \| အမြတ်တနိုး ထားခဲ့ကြပေမဲ့ \| သူ ချန်ထားခဲ့တဲ့ မေးခွန်းကတော့ \| ခက်ခဲပါတယ်။ | The jadeite arrow vase returns, then fades to the landscape. | — | F10 |
| 103 | 13:05 | When a country's natural wealth is worth billions, who should benefit first? The state, the people who live on the land, or the miners who dig it? | နိုင်ငံ တစ်ခုရဲ့ သဘာဝ ကြွယ်ဝမှုက \| ဘီလီယံချီ တန်တဲ့အခါ \| ဘယ်သူ အရင် \| အကျိုးခံစားသင့်သလဲ။ \| နိုင်ငံတော်လား၊ \| အဲဒီ မြေပေါ်မှာ နေသူတွေလား၊ \| ဒါမှမဟုတ် တူးဖော်တဲ့ \| မိုင်းလုပ်သားတွေလား။ | Three options appear as a comment prompt. | — | (open question) |
| 104 | 13:16 | Tell us what you think in the comments. Next, see how another mineral from Myanmar ends up inside the world's newest technology. This is Research Based Story. | သင့် အမြင်ကို \| မှတ်ချက်မှာ ပြောပြပေးပါ။ \| နောက်တစ်ပုဒ်မှာ မြန်မာက \| နောက်ထပ် သတ္တု တစ်မျိုး \| ကမ္ဘာ့ နောက်ဆုံးပေါ် နည်းပညာထဲ \| ဘယ်လို ရောက်သွားလဲ ကြည့်ပါ။ \| ဒါက Research Based Story ပါ။ | End screen: Episode 12, "The secret mineral behind the AI revolution" · playlist "Myanmar and the World" · RBS logo. | — | Series link (episodes/12-tin-and-ai) |

### Optional cuts, if the rendered voice runs over 13:00

**Owner decision 7:** production applies these only if the rendered voice runs over 13:00, in the order listed,
and stops as soon as the film is under 13:00. The restored government line (scene 93a) is not a cut candidate.

| Cut | Saves | Cost |
|---|---|---|
| Scene 48 (Chinese state media, "nine-tenths") | about 6 s | Weakens the title's "depends on" a little. It's an attributed claim (FC 25c). |
| Scenes 25–26 (the "war for jade" myth) | about 14 s | Loses a myth-check beat that shows the research voice. Could move to a Short instead. |
| Scene 99 (world montage line) | about 10 s | Chapter 7 still makes the global case in scenes 97–98 and 100. |
| Scene 18 (Chapter 1 summary) | about 7 s | Chapter 1's loop closes less explicitly. |

---

## YouTube Shorts: cut list (4)

Each Short:
- stands alone;
- follows `research/shorts-ideas/FORMULA.md`: an unexpected question (0–3 s), the mystery, the evidence, what
  researchers know, then a question;
- ends with "Full story on RBS", linked to the documentary;
- has its new lines written below. Everything else is lifted word for word from the numbered documentary scenes.

Release Shorts 3 and 4 after the documentary, because they use the reveal.

### Short 1: "The newcomer jade" (about 55 s)
| Section | Content |
|---|---|
| Hook (new, 0–3 s) | "China's favourite green jade is a newcomer." On screen: A *newcomer*? |
| Mystery | Scenes 9, 10, 11, 13. New bridge: "So where did the green one come from?" |
| Evidence | Scenes 14, 15, 16, 17 |
| What researchers know | Scene 20, then new: "Myanmar is a country in Southeast Asia, between India, China and Thailand." (locator map), then scene 2 (the record) |
| Payoff (new) | "A stone from a neighbouring kingdom became a symbol of Chinese luxury." |
| Ending question (new) | "Which 'traditional' things in your culture actually came from somewhere else? Full story on RBS." |

**Burmese for Short 1's new lines** (the documentary scenes use their Burmese from the tables above):

| Line | English | Burmese subtitle (`\|` = phrase break) |
|---|---|---|
| Hook | China's favourite green jade is a newcomer. | တရုတ်ရဲ့ အကြိုက်ဆုံး \| အစိမ်းရောင် ကျောက်စိမ်းဟာ \| ရောက်လာတာ \| မကြာသေးတဲ့ ကျောက်ပါ။ |
| Bridge | So where did the green one come from? | ဒါဆို အစိမ်းရောင် ကျောက်က \| ဘယ်က လာတာလဲ။ |
| Context | Myanmar is a country in Southeast Asia, between India, China and Thailand. | မြန်မာဟာ အိန္ဒိယ၊ \| တရုတ်နဲ့ ထိုင်းကြားက \| အရှေ့တောင်အာရှ နိုင်ငံ တစ်ခုပါ။ |
| Payoff | A stone from a neighbouring kingdom became a symbol of Chinese luxury. | အိမ်နီးချင်း ဘုရင့်နိုင်ငံက \| ကျောက်တစ်မျိုးဟာ \| တရုတ် ဇိမ်ခံမှုရဲ့ \| သင်္ကေတ ဖြစ်လာခဲ့ပါတယ်။ |
| Ending | Which 'traditional' things in your culture actually came from somewhere else? Full story on RBS. | သင့် ယဉ်ကျေးမှုထဲက \| ရိုးရာလို့ ထင်ရတဲ့ ဘယ်အရာတွေက \| တကယ်တော့ \| တခြားနေရာက လာတာလဲ။ \| ဇာတ်လမ်း အပြည့်အစုံကို \| RBS မှာ ကြည့်ပါ။ |

### Short 2: "What the satellites saw" (about 70 s)
**Dignity rules.**
- No music under the casualty lines.
- Use the Sentinel-2 image, maps and type only.
- No reconstruction and no victims.
- The on-screen title is the question, never a slogan.

| Section | Content |
|---|---|
| Hook (new, 0–3 s) | "Heavy rain was blamed for a mine collapse that killed at least 170 people. A satellite study told a different story." On screen: What the *satellites* saw |
| Context (new) | "It happened near Hpakant, a jade-mining town in northern Myanmar, in Southeast Asia." Locator map. |
| Mystery | Scenes 59, 63, 64 |
| Evidence | Scenes 66, 67, 68 |
| What researchers know / payoff | Scene 69 (the *Nature* headline) |
| Ending question (new) | "When a disaster comes from how a mine is run, who should answer for it? Full story on RBS." |

**Burmese for Short 2's new lines:**

| Line | English | Burmese subtitle (`\|` = phrase break) |
|---|---|---|
| Hook | Heavy rain was blamed for a mine collapse that killed at least 170 people. A satellite study told a different story. | အနည်းဆုံး လူ ၁၇၀ သေဆုံးခဲ့တဲ့ \| မိုင်း ပြိုကျမှုအတွက် \| မိုးသည်းထန်မှုကို \| အပြစ်ပုံခဲ့ကြပါတယ်။ \| ဂြိုဟ်တု လေ့လာမှု တစ်ခုကတော့ \| တခြား ဇာတ်လမ်းကို \| ပြောပြပါတယ်။ |
| Context | It happened near Hpakant, a jade-mining town in northern Myanmar, in Southeast Asia. | ဒါဟာ အရှေ့တောင်အာရှ၊ \| မြန်မာနိုင်ငံ မြောက်ပိုင်းက \| ကျောက်စိမ်း မိုင်းမြို့ ဖားကန့် အနီးမှာ \| ဖြစ်ခဲ့တာပါ။ |
| Ending | When a disaster comes from how a mine is run, who should answer for it? Full story on RBS. | ဘေးအန္တရာယ် တစ်ခုက \| မိုင်း လည်ပတ်ပုံကြောင့် ဖြစ်လာရင် \| ဘယ်သူ တာဝန်ယူသင့်သလဲ။ \| ဇာတ်လမ်း အပြည့်အစုံကို \| RBS မှာ ကြည့်ပါ။ |

### Short 3: "The number nobody agrees on" (about 65 s; after the documentary)
| Section | Content |
|---|---|
| Hook (new, 0–3 s) | "How much is a country's jade worth? Nobody agrees." On screen: Worth *how much*? |
| Context | Scene 20, plus the locator map line from Short 1; then scene 47 |
| Evidence | Scenes 75, 76, 77, 78, with every tag on screen (ESTABLISHED / ESTIMATE / DISPUTED) |
| Payoff | Scenes 80, 81, 82, then scene 90 (the tree quote) |
| Ending question (new) | "Who should benefit first from a country's natural wealth: the state, the people on the land, or the miners? Full story on RBS." |

**Burmese for Short 3's new lines** (the locator-map line is Short 1's "Context" line):

| Line | English | Burmese subtitle (`\|` = phrase break) |
|---|---|---|
| Hook | How much is a country's jade worth? Nobody agrees. | နိုင်ငံ တစ်ခုရဲ့ ကျောက်စိမ်းက \| ဘယ်လောက် တန်ဖိုးရှိလဲ။ \| ဘယ်သူမှ သဘောမတူကြပါဘူး။ |
| Ending | Who should benefit first from a country's natural wealth: the state, the people on the land, or the miners? Full story on RBS. | နိုင်ငံ တစ်ခုရဲ့ သဘာဝ ကြွယ်ဝမှုကနေ \| နိုင်ငံတော်၊ မြေပေါ်က လူတွေ၊ \| ဒါမှမဟုတ် မိုင်းလုပ်သားတွေထဲက \| ဘယ်သူ အရင် \| အကျိုးခံစားသင့်သလဲ။ \| ဇာတ်လမ်း အပြည့်အစုံကို \| RBS မှာ ကြည့်ပါ။ |

### Short 4: "The sanctions gap" (about 55 s; after the documentary)
| Section | Content |
|---|---|
| Hook (new, 0–3 s) | "What happens when the West sanctions a gem, but its biggest buyer doesn't?" On screen: The sanctions *gap* |
| Context | Scene 20 and the locator map line; scene 46 |
| Evidence | Scenes 51, 52, 53, 54 |
| What researchers know | Scenes 55, 56, 57 (ESTIMATE / DISPUTED tags) |
| Payoff (new, OPINION) | "In our view, sanctions can hit the state company, but not stones that cross the border without a record." (C8, RESEARCH's own synthesis.) On screen: tag OPINION. |
| Ending question (new) | "Can sanctions work if the biggest buyer stays out? Full story on RBS." |

**Burmese for Short 4's new lines** (the locator-map line is Short 1's "Context" line):

| Line | English | Burmese subtitle (`\|` = phrase break) |
|---|---|---|
| Hook | What happens when the West sanctions a gem, but its biggest buyer doesn't? | အနောက်နိုင်ငံတွေက \| ကျောက်မျက် တစ်မျိုးကို \| ပိတ်ဆို့ပေမဲ့ \| အကြီးဆုံး ဝယ်သူက မပိတ်ဆို့ရင် \| ဘာဖြစ်မလဲ။ |
| Payoff | In our view, sanctions can hit the state company, but not stones that cross the border without a record. | ကျွန်တော်တို့ အမြင်မှာတော့ \| ပိတ်ဆို့မှုတွေက နိုင်ငံပိုင် ကုမ္ပဏီကို \| ထိခိုက်နိုင်ပေမဲ့ \| မှတ်တမ်းမဲ့ နယ်စပ်ဖြတ်တဲ့ \| ကျောက်တွေကိုတော့ \| မထိနိုင်ပါဘူး။ |
| Ending | Can sanctions work if the biggest buyer stays out? Full story on RBS. | အကြီးဆုံး ဝယ်သူက မပါရင် \| ပိတ်ဆို့မှုတွေ အလုပ်ဖြစ်နိုင်သလား။ \| ဇာတ်လမ်း အပြည့်အစုံကို \| RBS မှာ ကြည့်ပါ။ |

---

## TikTok: one story (about 55–60 s) with three hook versions

Same body each time. Only the first 2–4 s change. On screen and spoken at once. Something new appears every 1–2 s.
Post one version a day, Days 1–3, and record the winner in `analytics/LEARNINGS.md`.

| Version | Hook (first 2–4 s) | On screen |
|---|---|---|
| **T1, contrast** | "This green stone sells for millions. So who gets the money?" | Who gets the *money*? |
| **T2, number** | "Why would anyone pay more than 27 million dollars for green beads?" | US$27.4 *million*? |
| **T3, mystery** | "There's a place where, one jade businessman says, mountains disappear in days." | Mountains that *disappear*. Source line: "a jade businessman, Global Witness 2015" |

**Burmese for the hooks:**

| Line | English | Burmese subtitle (`\|` = phrase break) |
|---|---|---|
| T1 | This green stone sells for millions. So who gets the money? | ဒီ အစိမ်းရောင် ကျောက်က \| သန်းချီ ရောင်းရပါတယ်။ \| ဒါဆို ငွေကို ဘယ်သူ ရလဲ။ |
| T2 | Why would anyone pay more than 27 million dollars for green beads? | အစိမ်းရောင် ပုတီးတွေအတွက် \| ဒေါ်လာ ၂၇ သန်းကျော် \| ဘာကြောင့် ပေးကြမှာလဲ။ |
| T3 | There's a place where, one jade businessman says, mountains disappear in days. | ကျောက်စိမ်း စီးပွားရေးသမား \| တစ်ဦးရဲ့ ပြောစကားအရ \| တောင်တွေ ရက်ပိုင်းအတွင်း \| ပျောက်သွားတဲ့ \| နေရာ တစ်ခု ရှိပါတယ်။ |

**Body (130 words, about 52 s; with the hook about 56 s):**
> A necklace of this green stone, jadeite, sold in Hong Kong in 2014 for 27.4 million US dollars. Most of the
> world's finest jadeite comes from northern Myanmar, a country in Southeast Asia. There, around a mining town called
> Hpakant, giant machines dig whole hills away. Hundreds of thousands of people search the waste by hand. In 2020,
> one waste heap collapsed, and at least 170 people were killed. Official auction sales in 2014 came to about 3.5
> billion dollars. Global Witness, a British campaign group, estimated the jade officially produced that year was
> worth up to 31 billion, a disputed figure. But Myanmar's own transparency reports show the government collected only
> a few hundred million dollars from jade and gems. So who gets the rest? Full story on RBS.

Sources: FC 4, 1b, 12a, 16a, 14a, 19a, 19d, 20a.

**Burmese for the body, sentence by sentence:**

| # | English | Burmese subtitle (`\|` = phrase break) |
|---|---|---|
| 1 | A necklace of this green stone, jadeite, sold in Hong Kong in 2014 for 27.4 million US dollars. | ဒီ အစိမ်းရောင် ကျောက်စိမ်းနဲ့ လုပ်တဲ့ \| ဆွဲကြိုး တစ်ကုံးကို \| ၂၀၁၄ မှာ ဟောင်ကောင်မှာ \| အမေရိကန်ဒေါ်လာ ၂၇.၄ သန်းနဲ့ \| ရောင်းခဲ့ပါတယ်။ |
| 2 | Most of the world's finest jadeite comes from northern Myanmar, a country in Southeast Asia. | ကမ္ဘာ့ အကောင်းဆုံး ကျောက်စိမ်း \| အများစုက \| အရှေ့တောင်အာရှ နိုင်ငံ တစ်ခုဖြစ်တဲ့ \| မြန်မာ့ မြောက်ပိုင်းက လာပါတယ်။ |
| 3 | There, around a mining town called Hpakant, giant machines dig whole hills away. | အဲဒီမှာ ဖားကန့် လို့ ခေါ်တဲ့ \| မိုင်းမြို့ တဝိုက်မှာ \| စက်ကြီးတွေက \| တောင်ကုန်း တစ်ခုလုံးတွေကို \| တူးဖျက်ပစ်ပါတယ်။ |
| 4 | Hundreds of thousands of people search the waste by hand. | လူ သိန်းချီက \| မြေစာထဲမှာ \| လက်နဲ့ ရှာဖွေကြပါတယ်။ |
| 5 | In 2020, one waste heap collapsed, and at least 170 people were killed. | ၂၀၂၀ မှာ မြေစာပုံ တစ်ခု ပြိုကျပြီး \| အနည်းဆုံး လူ ၁၇၀ \| သေဆုံးခဲ့ပါတယ်။ |
| 6 | Official auction sales in 2014 came to about 3.5 billion dollars. | ၂၀၁၄ မှာ \| တရားဝင် လေလံ ရောင်းရငွေက \| ဒေါ်လာ ၃.၅ ဘီလီယံလောက် \| ရှိပါတယ်။ |
| 7 | Global Witness, a British campaign group, estimated the jade officially produced that year was worth up to 31 billion, a disputed figure. | ဗြိတိန် လှုပ်ရှားမှု အဖွဲ့ \| Global Witness ကတော့ \| အဲဒီနှစ် တရားဝင် \| ထုတ်လုပ်တဲ့ ကျောက်စိမ်းဟာ \| ဒေါ်လာ ၃၁ ဘီလီယံအထိ တန်တယ်လို့ \| ခန့်မှန်းခဲ့ပေမဲ့ \| ဒီကိန်းဂဏန်းက အငြင်းပွားဆဲပါ။ |
| 8 | But Myanmar's own transparency reports show the government collected only a few hundred million dollars from jade and gems. | ဒါပေမဲ့ မြန်မာ့ ကိုယ်ပိုင် \| ပွင့်လင်းမြင်သာမှု အစီရင်ခံစာအရ \| အစိုးရဟာ ကျောက်စိမ်းနဲ့ \| ကျောက်မျက်တွေကနေ \| ဒေါ်လာ သန်းရာချီလောက်ပဲ \| ကောက်ခံ ရရှိခဲ့ပါတယ်။ |
| 9 | So who gets the rest? | ဒါဆို ကျန်တာကို \| ဘယ်သူ ရလဲ။ |
| 10 | Full story on RBS. | ဇာတ်လမ်း အပြည့်အစုံကို \| RBS မှာ ကြည့်ပါ။ |

On-screen tags:
- ESTABLISHED: 170 and 3.5bn;
- DISPUTED: 31bn;
- ESTABLISHED (official): "a few hundred million".

---

## Instagram Reel (about 70 s) and cover

**Cover (1080×1920, title inside the centre 1080×1440).**
- Image: macro of polished jadeite.
- Title: **THE PRICE OF *GREEN***.
- Small line: "Who really benefits from the world's finest jade?"
- Small RBS mark.
- The same design as the thumbnail and carousel slide 1.

**Narration (175 words):**
> In the 1700s, a bright green stone began arriving in China from a neighbouring kingdom. The Chinese called it fei
> cui, kingfisher, and by the end of that century it was the fashion at the imperial court. In 2014, one necklace of
> it sold in Hong Kong for 27.4 million US dollars. Most of the world's finest jadeite comes from northern Myanmar, a
> country in Southeast Asia. Around the mining town of Hpakant, giant machines dig whole hills away, and hundreds of
> thousands of people search the waste by hand. In July 2020, a waste heap collapsed into a lake, and at least 170
> people were killed. A satellite study later found the rain that year had been normal or lighter than usual. The pit
> walls were too steep. Myanmar's own transparency reports show the government collected only a few hundred million
> dollars from jade and gems. Against a Global Witness estimate of up to 31 billion dollars, a disputed figure, that
> is under two percent. So who really benefits from the world's finest jade?

Sources: FC 3a, 3d, 4, 1b, 12a, 16a, 14a, 14c, 20a, 19d. Tags on screen as in the documentary.

**Burmese, sentence by sentence:**

| # | English | Burmese subtitle (`\|` = phrase break) |
|---|---|---|
| 1 | In the 1700s, a bright green stone began arriving in China from a neighbouring kingdom. | ၁၈ ရာစုမှာ တောက်ပတဲ့ \| အစိမ်းရောင် ကျောက်တစ်မျိုး \| အိမ်နီးချင်း ဘုရင့်နိုင်ငံ တစ်ခုကနေ \| တရုတ်ကို စရောက်လာပါတယ်။ |
| 2 | The Chinese called it fei cui, kingfisher, and by the end of that century it was the fashion at the imperial court. | တရုတ်တွေက ဒါကို \| ပိန်ညင်းငှက် လို့ အဓိပ္ပာယ်ရတဲ့ \| fei cui လို့ ခေါ်ပြီး \| အဲဒီ ရာစု ကုန်ခါနီးမှာ \| ဧကရာဇ် နန်းတွင်းမှာ \| ခေတ်စားနေပါပြီ။ |
| 3 | In 2014, one necklace of it sold in Hong Kong for 27.4 million US dollars. | ၂၀၁၄ မှာ \| ဒီကျောက်နဲ့ လုပ်တဲ့ \| ဆွဲကြိုး တစ်ကုံးကို \| ဟောင်ကောင်မှာ \| အမေရိကန်ဒေါ်လာ ၂၇.၄ သန်းနဲ့ \| ရောင်းခဲ့ပါတယ်။ |
| 4 | Most of the world's finest jadeite comes from northern Myanmar, a country in Southeast Asia. | ကမ္ဘာ့ အကောင်းဆုံး ကျောက်စိမ်း \| အများစုက \| အရှေ့တောင်အာရှ နိုင်ငံ တစ်ခုဖြစ်တဲ့ \| မြန်မာ့ မြောက်ပိုင်းက လာပါတယ်။ |
| 5 | Around the mining town of Hpakant, giant machines dig whole hills away, and hundreds of thousands of people search the waste by hand. | ဖားကန့် မိုင်းမြို့ တဝိုက်မှာ \| စက်ကြီးတွေက \| တောင်ကုန်း တစ်ခုလုံးတွေကို \| တူးဖျက်ပြီး \| လူ သိန်းချီက \| မြေစာထဲမှာ လက်နဲ့ ရှာဖွေကြပါတယ်။ |
| 6 | In July 2020, a waste heap collapsed into a lake, and at least 170 people were killed. | ၂၀၂၀ ဇူလိုင်မှာ \| မြေစာပုံ တစ်ခု ကန်ထဲ ပြိုကျပြီး \| အနည်းဆုံး လူ ၁၇၀ \| သေဆုံးခဲ့ပါတယ်။ |
| 7 | A satellite study later found the rain that year had been normal or lighter than usual. | နောက်ပိုင်း \| ဂြိုဟ်တု လေ့လာမှု တစ်ခုက \| အဲဒီနှစ်ရဲ့ မိုးရေချိန်ဟာ \| ပုံမှန် ဒါမှမဟုတ် \| ပုံမှန်ထက် နည်းခဲ့တာကို \| တွေ့ရှိခဲ့ပါတယ်။ |
| 8 | The pit walls were too steep. | တွင်း နံရံတွေက \| မတ်လွန်းနေခဲ့ပါတယ်။ |
| 9 | Myanmar's own transparency reports show the government collected only a few hundred million dollars from jade and gems. | မြန်မာ့ ကိုယ်ပိုင် \| ပွင့်လင်းမြင်သာမှု အစီရင်ခံစာအရ \| အစိုးရဟာ ကျောက်စိမ်းနဲ့ \| ကျောက်မျက်တွေကနေ \| ဒေါ်လာ သန်းရာချီလောက်ပဲ \| ကောက်ခံ ရရှိခဲ့ပါတယ်။ |
| 10 | Against a Global Witness estimate of up to 31 billion dollars, a disputed figure, that is under two percent. | ဒေါ်လာ ၃၁ ဘီလီယံအထိ ဆိုတဲ့ \| Global Witness ရဲ့ အငြင်းပွားဖွယ် \| ခန့်မှန်းချက်နဲ့ ယှဉ်ရင် \| ဒါဟာ ၂ ရာခိုင်နှုန်းတောင် \| မပြည့်ပါဘူး။ |
| 11 | So who really benefits from the world's finest jade? | ဒါဆို ကမ္ဘာ့ အကောင်းဆုံး \| ကျောက်စိမ်းကနေ \| တကယ် အကျိုးခံစားရသူက \| ဘယ်သူလဲ။ |

---

## Facebook Reel (about 115 s)

**Narration (about 285 words):**
> China's luxury market wants this green stone. But far from the auction rooms, the people who search for it live in
> an entirely different reality. The stone is jadeite, the rarer of the two minerals we call jade. In 2014, one
> necklace of it sold in Hong Kong for 27.4 million US dollars. For most of China's history, the prized jade was white
> nephrite. Burmese jadeite began to reach China in the 1700s, and by the end of that century it was a fashion at the
> court of China's last imperial dynasty. Today, most of the world's finest jadeite comes from northern Myanmar, also
> called Burma, a country in Southeast Asia. Around Hpakant, a mining town in the far north, giant machines dig the
> hills away. Government estimates put the number of hand-pickers searching the waste as high as 400,000; journalists'
> estimates are closer to 300,000. On 2 July 2020, a waste heap collapsed into a lake, and at least 170 people were
> killed, most of them independent jade pickers. A satellite study later found the rain that year had been normal or
> lighter than usual. The pit walls were too steep. So who benefits? Official auction sales in 2014 came to about 3.5
> billion dollars. The British campaign group Global Witness estimated the jade officially produced that year was worth
> up to 31 billion, a disputed figure. But Myanmar's own transparency reports show the government collected only a
> few hundred million dollars from jade and gems. There is a real dilemma, too: hundreds of thousands of people depend
> on this work. When a country's natural wealth is worth billions, who should benefit first? Tell us in the comments.
> Full documentary on RBS.

Sources: FC 1a, 4, 3a, §4 (4), 1b, 12a, 16a, 14a, 14b, 14c, 19a, 19d, 20a; C4.

**Burmese, sentence by sentence:**

| # | English | Burmese subtitle (`\|` = phrase break) |
|---|---|---|
| 1 | China's luxury market wants this green stone. | တရုတ်ရဲ့ ဇိမ်ခံပစ္စည်း ဈေးကွက်က \| ဒီ အစိမ်းရောင် ကျောက်ကို \| လိုချင်ပါတယ်။ |
| 2 | But far from the auction rooms, the people who search for it live in an entirely different reality. | ဒါပေမဲ့ လေလံခန်းမတွေနဲ့ \| ဝေးတဲ့နေရာမှာ \| ဒီကျောက်ကို ရှာဖွေနေသူတွေကတော့ \| လုံးဝ ကွဲပြားတဲ့ ဘဝ တစ်ခုမှာ \| နေထိုင်နေကြပါတယ်။ |
| 3 | The stone is jadeite, the rarer of the two minerals we call jade. | ဒီကျောက်က \| ကျွန်တော်တို့ ကျောက်စိမ်း လို့ ခေါ်တဲ့ \| သတ္တုဓာတ် နှစ်မျိုးထဲက \| ပိုရှားတဲ့ jadeite ပါ။ |
| 4 | In 2014, one necklace of it sold in Hong Kong for 27.4 million US dollars. | ၂၀၁၄ မှာ \| ဒီကျောက်နဲ့ လုပ်တဲ့ \| ဆွဲကြိုး တစ်ကုံးကို \| ဟောင်ကောင်မှာ \| အမေရိကန်ဒေါ်လာ ၂၇.၄ သန်းနဲ့ \| ရောင်းခဲ့ပါတယ်။ |
| 5 | For most of China's history, the prized jade was white nephrite. | တရုတ် သမိုင်းရဲ့ အများစုမှာ \| အမြတ်နိုးတဲ့ ကျောက်က \| အဖြူရောင် nephrite ပါ။ |
| 6 | Burmese jadeite began to reach China in the 1700s, and by the end of that century it was a fashion at the court of China's last imperial dynasty. | မြန်မာ ကျောက်စိမ်းဟာ ၁၈ ရာစုမှာ \| တရုတ်ကို စရောက်လာပြီး \| အဲဒီ ရာစု ကုန်ခါနီးမှာ \| တရုတ်ရဲ့ နောက်ဆုံး \| ဧကရာဇ် မင်းဆက်ရဲ့ \| နန်းတွင်းမှာ ခေတ်စားနေပါပြီ။ |
| 7 | Today, most of the world's finest jadeite comes from northern Myanmar, also called Burma, a country in Southeast Asia. | ဒီနေ့ ကမ္ဘာ့ အကောင်းဆုံး ကျောက်စိမ်း \| အများစုက \| ဗမာပြည် လို့လည်း ခေါ်တဲ့ \| အရှေ့တောင်အာရှ နိုင်ငံ \| မြန်မာ့ မြောက်ပိုင်းက လာပါတယ်။ |
| 8 | Around Hpakant, a mining town in the far north, giant machines dig the hills away. | မြောက်ဘက် အစွန်က မိုင်းမြို့ \| ဖားကန့် တဝိုက်မှာ \| စက်ကြီးတွေက \| တောင်ကုန်းတွေကို \| တူးဖျက်ပစ်ပါတယ်။ |
| 9 | Government estimates put the number of hand-pickers searching the waste as high as 400,000; journalists' estimates are closer to 300,000. | မြေစာထဲမှာ လက်နဲ့ \| ရှာသူ အရေအတွက်ကို \| အစိုးရက ၄ သိန်းအထိ ခန့်မှန်းပြီး \| သတင်းထောက်တွေရဲ့ \| ခန့်မှန်းချက်ကတော့ \| ၃ သိန်းနားမှာ ရှိပါတယ်။ |
| 10 | On 2 July 2020, a waste heap collapsed into a lake, and at least 170 people were killed, most of them independent jade pickers. | ၂၀၂၀ ဇူလိုင် ၂ ရက်မှာ \| မြေစာပုံ တစ်ခု ကန်ထဲ ပြိုကျပြီး \| အနည်းဆုံး လူ ၁၇၀ သေဆုံးခဲ့ရာ \| အများစုက \| ကိုယ်ပိုင် ကျောက်ရှာသူတွေပါ။ |
| 11 | A satellite study later found the rain that year had been normal or lighter than usual. | နောက်ပိုင်း \| ဂြိုဟ်တု လေ့လာမှု တစ်ခုက \| အဲဒီနှစ်ရဲ့ မိုးရေချိန်ဟာ \| ပုံမှန် ဒါမှမဟုတ် \| ပုံမှန်ထက် နည်းခဲ့တာကို \| တွေ့ရှိခဲ့ပါတယ်။ |
| 12 | The pit walls were too steep. | တွင်း နံရံတွေက \| မတ်လွန်းနေခဲ့ပါတယ်။ |
| 13 | So who benefits? | ဒါဆို ဘယ်သူ အကျိုးခံစားရလဲ။ |
| 14 | Official auction sales in 2014 came to about 3.5 billion dollars. | ၂၀၁၄ မှာ \| တရားဝင် လေလံ ရောင်းရငွေက \| ဒေါ်လာ ၃.၅ ဘီလီယံလောက် \| ရှိပါတယ်။ |
| 15 | The British campaign group Global Witness estimated the jade officially produced that year was worth up to 31 billion, a disputed figure. | ဗြိတိန် လှုပ်ရှားမှု အဖွဲ့ \| Global Witness ကတော့ \| အဲဒီနှစ် တရားဝင် \| ထုတ်လုပ်တဲ့ ကျောက်စိမ်းဟာ \| ဒေါ်လာ ၃၁ ဘီလီယံအထိ တန်တယ်လို့ \| ခန့်မှန်းခဲ့ပေမဲ့ \| ဒီကိန်းဂဏန်းက အငြင်းပွားဆဲပါ။ |
| 16 | But Myanmar's own transparency reports show the government collected only a few hundred million dollars from jade and gems. | ဒါပေမဲ့ မြန်မာ့ ကိုယ်ပိုင် \| ပွင့်လင်းမြင်သာမှု အစီရင်ခံစာအရ \| အစိုးရဟာ ကျောက်စိမ်းနဲ့ \| ကျောက်မျက်တွေကနေ \| ဒေါ်လာ သန်းရာချီလောက်ပဲ \| ကောက်ခံ ရရှိခဲ့ပါတယ်။ |
| 17 | There is a real dilemma, too: hundreds of thousands of people depend on this work. | လူ သိန်းချီက ဒီအလုပ်ကို \| မှီခိုနေကြတာမို့ \| တကယ့် အကျပ်အတည်း \| တစ်ခုလည်း ရှိပါတယ်။ |
| 18 | When a country's natural wealth is worth billions, who should benefit first? | နိုင်ငံ တစ်ခုရဲ့ သဘာဝ ကြွယ်ဝမှုက \| ဘီလီယံချီ တန်တဲ့အခါ \| ဘယ်သူ အရင် \| အကျိုးခံစားသင့်သလဲ။ |
| 19 | Tell us in the comments. | မှတ်ချက်မှာ ပြောပြပေးပါ။ |
| 20 | Full documentary on RBS. | မှတ်တမ်းရုပ်ရှင် အပြည့်အစုံကို \| RBS မှာ ကြည့်ပါ။ |

---

## Instagram carousel (8 slides, 1080×1350, small RBS mark on each)

| # | Slide | Text |
|---|---|---|
| 1 | Cover (hook) | **THE PRICE OF *GREEN*** · "This stone sells for millions. Who really benefits?" (jadeite macro; same design as the Reel cover) |
| 2 | Fact | **"Jade" is two stones.** Nephrite: the jade of ancient China. Jadeite: rarer, harder, and the green that sets records. Imperial jade gets its intense green from tiny traces of chromium. *ESTABLISHED · GIA; Global Witness 2015* |
| 3 | Fact | **US$27.4 million.** A jadeite necklace sold at Sotheby's Hong Kong, April 2014: a world record for jade jewellery. Most of the world's finest jadeite comes from northern Myanmar. *ESTABLISHED · Guinness World Records; GIA* |
| 4 | Map | Myanmar (also called Burma), between India, China and Thailand → Kachin State, the northernmost region, which borders China → **Hpakant**, the jade-mining town (about 400 km north of Mandalay, in a straight line). Also marked: Mogaung (the old jade tax town) and Ruili (a Chinese border market). *Map: RBS* |
| 5 | Timeline | **1700s** Burmese jadeite reaches China; a Qing court fashion by the late 1700s · **1885** Britain conquers upper Burma, then takes over the jade quarries · **1962** army coup; gem mining is later nationalised · **1994** Kachin ceasefire; concessions to military-linked companies · **2015 / 2020** waste-heap collapses (2020: at least 170 dead) · **2021** coup; US, UK and EU sanction the state gem company · **2024** EITI delists Myanmar; the Kachin army takes mines · **Dec 2026** control contested |
| 6 | The money | **Worth how much?** Official 2014 auction sales ≈ US$3.5bn *(official)* · Harvard, 2011 ≈ US$8bn *(ESTIMATE)* · Global Witness, 2014: up to US$31bn *(DISPUTED)* · Government revenue from jade and gems ≈ US$389m *(official, MEITI FY2014/15)* → **under 2% of Global Witness's estimate** *(DISPUTED)* |
| 7 | Sources | Global Witness (2015), *Jade: Myanmar's "Big State Secret"* · Lin et al. (2021), *ISPRS Journal of Photogrammetry and Remote Sensing* 177 · UN Independent International Fact-Finding Mission on Myanmar (2019), A/HRC/42/CRP.3 · Myanmar EITI report FY2014/15 (via NRGI) · Dai Yingcong (2004), *Modern Asian Studies* · GIA, *Jade* · Guinness World Records · Xinhua (2020) · Reuters (2013). Full list in the video description. |
| 8 | Save / share | **Who should benefit first from a country's natural wealth?** Save this for later · Share it with someone who loves history · Full documentary on RBS |

---

## Facebook photo story (6 photos, from RESEARCH's visual sources)

Album title: "The Price of Green: a jade story in six images". Each caption carries the credit and licence.
The Commons licences are re-checked in the final fact-check pass (FACTCHECK §6).

| # | Photo | Caption |
|---|---|---|
| 1 | Jadeite arrow vase, China, 1700s (British Museum; photo Vassil, CC0) | In the 1700s, a bright green stone from a neighbouring kingdom began to reach China. The Chinese called it *fei cui*, "kingfisher". This jadeite vase was made in that century. |
| 2 | Jadeite Cabbage, Qing dynasty (National Palace Museum, Taipei; OGDL-Taiwan 1.0) | Carved from a single stone that is half white and half green, the Jadeite Cabbage probably came to the Forbidden City in 1889, as part of an imperial consort's dowry. Today it is in the National Palace Museum in Taipei. |
| 3 | Empress Dowager Cixi with attendants, Summer Palace, Beijing, c. 1903–05 (Xunling; Freer Gallery of Art and Arthur M. Sackler Gallery Archives; public domain) | Empress Dowager Cixi, who ruled China in the late 1800s, was famous for her love of jadeite, according to gem historians. |
| 4 | Inspecting jade, Mandalay, 21 Feb 2019 (Etan J. Tal, CC BY-SA 4.0) | Traders inspect jade in Mandalay, Myanmar, in 2019. Most of the world's finest jadeite comes from the country's far north. |
| 5 | Company jade mine, Hpakant, Jan 2018 (Arezarni, CC BY-SA 3.0) | Hpakant, a mining town in Kachin State, Myanmar's northernmost region. Giant machines dig the hills away, and the waste is piled into unstable mountains of rubble and mud. |
| 6 | Satellite image of the landslide site near Hpakant, 3 August 2020, the first cloud-free view after the 2 July collapse (European Union, 'Contains modified Copernicus Sentinel data 2020') | On 2 July 2020, a heap of mining waste collapsed into a lake near Hpakant, and at least 170 people were killed. A satellite study later found the rain that year had been normal or lighter than usual. |

Alternates: raw jadeite from northern Myanmar (Dave Dyet, public domain); Hong Kong auction preview, 2018 (CC BY-SA 4.0).

---

## Facebook discussion post

> A single jadeite necklace sold for 27.4 million US dollars in Hong Kong in 2014. Most of the world's finest jadeite
> comes from northern Myanmar. There, hundreds of thousands of people search mining waste by hand, and in 2020 a
> waste heap collapsed, killing at least 170 people.
>
> How much is the trade worth? Official 2014 auction sales came to about 3.5 billion dollars. The campaign group
> Global Witness estimated up to 31 billion, a disputed figure. Myanmar's own transparency reports show the
> government collected only a few hundred million dollars from jade and gems.
>
> **Our question for you: when a country's natural wealth is worth billions, who should benefit first?**
>
> Poll (optional): The national government · The people who live on the land · The miners who dig it · Something
> else (tell us)
>
> Sources and the full documentary: [link]

---

## Blueprint script checklist (BLUEPRINT §5), ticked honestly

- [x] **The opening asks a global or human question, with no Myanmar term in the first sentence.**
  - The first sentence is "China's luxury market wants this green stone."
  - The first Myanmar term ("Myanmar, also called Burma…") comes at 2:14, after Chapter 1's global history.
  - All three hook options, all four Short hooks and all three TikTok hooks open without Myanmar terms.
- [x] **Every Myanmar term is explained at first mention, and there are no more than about 3 new terms per minute.**
  - Every term has its plain first mention:
    - Myanmar, Kachin State and the Kachin, Hpakant, the KIA;
    - Myanma Gems Enterprise, the 2021 coup, "the unwashed";
    - the State Administration Council, Min Aung Hlaing ("the former coup leader"), the EITI, Global Witness, the
      International Crisis Group.
  - **Chapter 2 is no longer dense.** By owner decision 9, Mogaung is shown on the map only, and the narration says
    "a market town on the road to China" (FACTCHECK D2). 2:23–3:11 brings in three terms (Myanmar/Burma, Kachin,
    Hpakant) in about 45 s, each with its own map step. Yunnan was already map-only.
  - **One stretch to watch, 11:18–12:00:** the government line (scene 93a) adds UN human rights officials, Human
    Rights Watch and Min Aung Hlaing just before the EITI (scene 94). Only Min Aung Hlaing is Myanmar-specific, and he
    is described in plain words ("the former coup leader"); the others are well-known international bodies named as
    sources. If the render runs long, this is still not a cut candidate (owner decision 8).
- [x] **Clear international English, averaging 15–20 words per sentence.**
  - Average 15.4 words; longest 28 (scenes 64, 83 and 87). After the final-pass fixes, scene 51 is 27 words and scenes
    89 and 93a are 26.
  - Plain words; abbreviations are spelled out (KIA, UN, EITI).
- [x] **The strongest fact is held back and paid off, and the title's promise is delivered.**
  - The reveal lands at 9:38 (74%); the promise teases it ("one number… experts argue"); scene 84 turns it into the answer
    to "who benefits".
  - The chosen title (option 1) and both alternates are delivered in Chapters 1, 4 and 6.
- [x] **Facts, disputed interpretations and opinions are separated in the words.**
  - Global Witness figures are always spoken with "Global Witness estimated / found / reported" and tagged ESTIMATE
    or DISPUTED.
  - Opinions are signalled: "In our view" (scene 97 and the Short 4 payoff), "Global Witness believes" (scene 38),
    "analysts point out" (scene 54).
  - Single-source claims say who says so, and are tagged ATTRIBUTED: the Ruili livestream figure (scene 49, the
    market's own figure via Xinhua), the stakes in most large mines (scene 89, Global Witness), "big state secret"
    (scene 100, a jade businessman via Global Witness), and "mountains disappear in days" in TikTok hook T3 and hook C.
- [x] **Counterarguments are included where they really exist, with no false equivalence.**
  - Competing estimates, with Global Witness's own caveat ("just that – estimates") and the Harvard researcher's
    "possible though not certain" (C1, C1b). No unnamed "most analysts".
  - The dealers' war myth, flagged as unsupported (C2).
  - The livelihoods dilemma (C4).
  - The government's statements: the 2022 halt, and the minister's "greed" remark shown after the peer-reviewed study,
    not as its equal (C5).
  - Chinese actors kept separate (C6).
  - Both armed sides profit, but "the scale is not equal" (C7), now attributed to Global Witness's finding on stakes in
    the large mines (FACTCHECK B9).
  - The limits of sanctions (C8).
- [x] **No invented quotes, scenes or statistics, and every claim has a source row.**
  - Quotes are word for word from verified sources (FC 12b, 15b, 27; F102; the *Nature* title). "Big state secret"
    is credited to the jade businessman who said it, not to Global Witness (B13); the KIA line paraphrases The
    Irrawaddy's wording (B10); the 2.89 figure is not rounded up (B4).
  - No reconstruction of real events; the caravan and the legend are labelled.
  - Lines that rely on rows outside FACTCHECK's 27 groups are listed for the final pass below.
- [x] **Suffering is not sensationalised.**
  - The 2015 and 2020 collapses are shown with dates, maps, a satellite image (correctly dated 3 August 2020) and
    silence.
  - Drug use: words only, no percentages, no images.
  - Private people stay anonymous.
  - No music under casualty lines.
- [x] **The ending explains why it matters globally and asks an open question.**
  - The resource curse (labelled OPINION), the world links and the line to remember come first.
  - Then "who should benefit first?", with no side taken.
- [x] **The Burmese lines match the English, following the rules in `ENGINE.md`.** (Written; a person still reviews
  meaning and spelling, BLUEPRINT §7.)
  - Every narrated line has Burmese: the documentary (105 lines, including 93a), the new lines of Shorts 1–4, the
    three TikTok hooks and body, the IG Reel and the FB Reel. The carousel, photo story and FB post are not translated
    at this stage (owner's instruction).
  - **Same number of sentences (။) as the English in every line**, checked by script. The build relies on this to
    time each Burmese sentence to its English sentence.
  - Natural spoken Burmese (ပါတယ် register); ကျွန်တော် / ကျွန်တော်တို့ for first person ("we", "in our view").
  - No English words in brackets, no em-dashes, no brackets of any kind (checked by script). English letters are used
    only for names with no sourced Burmese spelling (Global Witness, International Crisis Group, Human Rights Watch,
    EITI, BBC, *Nature*, Wai Khar, Guatemala, Myanma Gems Enterprise, Research Based Story, RBS), the
    abbreviation KIA after its Burmese first mention, *fei cui*, and the mineral names *nephrite* and *jadeite*
    (scene 20 now says jadeite, as in scenes 10–11: FACTCHECK E1).
  - **Quotation marks only for quotes whose original is English** (scenes 41, 69, 78, 90, 100). Scenes 70 and 92 use
    reported speech (…လို့ ပြောခဲ့ပြီး, …လို့ သတိပေးခဲ့ပါတယ်), because no sourced original Burmese wording is available
    (FACTCHECK E5).
  - GLOSSARY terms: ကျောက်စိမ်း (jade, ✅). "The unwashed" has no Burmese name: the subtitles describe the pickers
    (ကိုယ်ပိုင် ကျောက်ရှာသူ, "self-employed stone searchers", searching the mine waste by hand), as the owner decided.
  - Sourced Burmese spellings only (RESEARCH, "Key people and places"): ဖားကန့်, ကချင်ပြည်နယ်, ကချင်လူမျိုး,
    ကချင်လွတ်လပ်ရေးတပ်မတော်, ရွှေလီ. Mogaung is not narrated, so it needs none. Wai Khar has no sourced spelling and
    stays in English letters. Standard Burmese country names are used (တရုတ်, အိန္ဒိယ, ထိုင်း, ဂျပန်, ဟောင်ကောင်,
    အမေရိကန်, ဗြိတိန်, ဥရောပ သမဂ္ဂ), as in earlier episodes.
  - Years and numbers in Burmese digits (၂၀၁၄, ၁၇၀, ဒေါ်လာ ၃.၅ ဘီလီယံ; ၄ သိန်း for 400,000).
  - **Every phrase measured:** 845 phrases, each ≤ 2,000 px with PIL (`font.getlength`, Noto Sans Myanmar Bold,
    size 125); widest 1,990 px (IG Reel line 5, unchanged). Re-run over the whole file after the final-pass fixes:
    every phrase within width, ။ counts equal to the English sentence counts, no brackets, no em- or en-dashes. No break inside a term. The font is `pipeline/fonts/NotoSansMyanmar-Bold.ttf` (the
    `/usr/share/fonts/...` copy is not installed here; same font).
  - Lines the owner should look at are listed in "Burmese lines for the owner to check".

**FACTCHECK conditions applied.**
- Every ⚠️ wording follows FC §1 and §5. Nothing on the drop list is used:
  - no 350 km;
  - no "near the border with China" for Hpakant;
  - no official 0.75–1.4bn range;
  - no city-wide 1.6bn yuan figure;
  - no 393/475 mm rainfall figures;
  - no "It wasn't the rain";
  - no "around 1800";
  - no drug percentages;
  - no "half the economy";
  - no Qianlong quotation;
  - no "vanished";
  - no "old Kachin proverb";
  - no Burmese *yemase*;
  - no "at least 116";
  - no "repealed".
- The governing body is named for the time described: "then called the State Administration Council" (2022).
- Hpakant's control is date-stamped and flagged for re-check.
- Today's government uses the BLUEPRINT §1 first-mention wording (scene 93a), shortened, and is flagged for re-check
  at script lock. It now names UN human rights officials and Human Rights Watch only, as BLUEPRINT §1 does (B11).
- **FACTCHECK final pass (B1–B17) applied in full**, in English, Burmese and on screen. See the handoff at the end.

---

## Owner decisions (26 Dec 2026), applied in this draft

1. **Title:** option 1, "Why China's Luxury Market Depends on Myanmar's Jade". Options 2 and 3 stay as alternates.
2. **Naming:** no accused individuals or companies are named. The attributed wording stays ("companies linked to
   military leaders' families…, according to Global Witness"). Scenes 86–87 are marked "Not named, by owner
   decision"; the Swedwatch machinery brands (scene 99) also stay unnamed.
3. **Burmese for "jade": ကျောက်စိမ်း**, added to `GLOSSARY.md` as ✅.
   - "The unwashed" (*yemase*) gets no Burmese spelling: the subtitles describe the pickers in plain Burmese (also
     recorded in `GLOSSARY.md`).
   - Place names are in Burmese only where RESEARCH gives a sourced spelling; otherwise English letters or a
     description.
4. **Pronunciations approved:** Hpakant "Pah-kant", Kachin "Kuh-chin", Mogaung "Moh-gowng", fei cui "fay tsway",
   Wai Khar "Why Kah", Ruili "Ray-lee". Added to `pipeline/channel.json` → `pronunciations` and to `GLOSSARY.md`.
   ("Myan-mah" for Myanma Gems Enterprise was not in the approved list, so it stays in scene 53's `say` only.)
5. **Both single-source Global Witness beats are kept** (almost US$2.9m a kilo, on screen US$2.89m, scene 33; 147
   clinics, scene 83), attributed in the narration and on screen, tagged ESTIMATE.
6. **ESTIMATE and LEGEND tags approved**, alongside ESTABLISHED, DISPUTED, OPINION and RECONSTRUCTION. Added to the
   tag list in `docs/BLUEPRINT.md` §5 (Script format).
7. **Optional cuts:** production applies them only if the rendered voice runs over 13:00. They stay listed.
8. **The current-government line is back** (scene 93a), in the BLUEPRINT §1 first-mention wording, shortened.
   Marked to re-check at script lock. It adds about 16 s. Its first sentence now follows FACTCHECK B11 (UN human
   rights officials and Human Rights Watch, "said beforehand could not be free or fair").
9. **Mogaung is on the map only.** The narration (scene 27) now says "a market town on the road to China"
   (FACTCHECK D2's more precise wording, replacing "a market town nearby"). The term-density checklist item is
   updated.
10. **"Far from the auction rooms"** stays in the cold open.

### Still open (not decisions for now)
- **Who controls Hpakant now (scene 93):** the Fact-checking agent re-checks this in the week of script lock (FC 24b).
- **The government line (scene 93a):** re-check before use, as BLUEPRINT §1 requires.

## Burmese lines for the owner to check

I'm confident of the meaning of every line, but these choices are mine, not from a glossary or a source. Please
check them, or tell me the term you prefer.

1. **Scene 53, Myanma Gems Enterprise.** RESEARCH's sourced Burmese name (မြန်မာ့ကျောက်မျက်ရတနာ ရောင်းဝယ်ရေး
   လုပ်ငန်း, from Wikipedia) is about 2,800 px wide, too wide for one subtitle line, and can't be broken without
   splitting the name. The subtitle therefore uses the English letters "Myanma Gems Enterprise", after the Burmese
   description "the state company that controls and sells Myanmar's gems". If you prefer the Burmese name across two
   lines, say so. Please also confirm the Burmese name itself: I could not check that it matches the enterprise's own
   usage.
2. **Scenes 10, 11, 13, 20 and FB Reel lines 3 and 5: *nephrite* and *jadeite*** are left in English letters,
   because Burmese has no glossary word that separates the two minerals (ကျောက်စိမ်း covers both). Scene 20 now says
   jadeite ကျောက် (FACTCHECK E1), because nephrite is found widely and "jade is found in only a few places" was wrong.
   Elsewhere, "jadeite" is simply ကျောက်စိမ်း.
3. **Scene 12, "imperial" jade → ဧကရာဇ် ကျောက်စိမ်း** (a literal translation). If Burmese jade traders use another
   name for the top grade, it may read better, but only with a source.
4. **Scenes 59 and 65, "independent jade pickers" → ကိုယ်ပိုင် ကျောက်ရှာသူ.** Scene 59 drops "known locally as 'the
   unwashed'" from the Burmese, as decided; the English nickname is still on screen.
5. **Translated quotes (scenes 41, 69, 78, 90, 100).** The Burmese quotes are translations of English originals, so
   they keep quotation marks. **Scenes 70 (the minister) and 92 (the KIA)** were probably said in Burmese first, and
   no sourced original Burmese wording is available, so the Burmese now uses reported speech with no quotation marks
   (FACTCHECK E5). If a source gives the original Burmese words, they can go back in quotation marks.
6. **Scene 15, kingfisher → ပိန်ညင်းငှက်**; **scene 62, methamphetamine → စိတ်ကြွဆေး** (the general word for
   stimulants, often used for methamphetamine); **scene 97, "resource curse" → သယံဇာတ ကျိန်စာ** (common in Burmese
   writing; it could go into `GLOSSARY.md` if you approve).
7. **Scene 21, "also called Burma" → ဗမာပြည် လို့လည်း ခေါ်တဲ့.**
8. **Scene 93a, "could not be free or fair" → လွတ်လပ်မှုလည်း ရှိနိုင်မှာ မဟုတ်၊ တရားမျှတမှုလည်း ရှိနိုင်မှာ
   မဟုတ်ဘူး**, and **"UN human rights officials" → ကုလသမဂ္ဂ လူ့အခွင့်အရေး အရာရှိတွေ** (FACTCHECK E7). The phrase
   is too wide for one line, so it breaks after လူ့အခွင့်အရေး; "human rights" itself is never split.
9. **Scene 100, "described the trade … as Myanmar's 'big state secret'"** is written as "told Global Witness that
   this trade is Myanmar's 'big state secret'" (…ဒီ ကုန်သွယ်မှုဟာ မြန်မာ့ “နိုင်ငံတော် လျှို့ဝှက်ချက်ကြီး”
   ဖြစ်တယ်လို့ ပြောခဲ့ပါတယ်), because FACTCHECK's suggested word order was too wide for the subtitle line. The
   meaning and the attribution (a jade businessman, to Global Witness) are unchanged.
10. **Scene 36, "on and off" → ရပ်လိုက် တိုက်လိုက်.**
11. **Names not in RESEARCH's table, written as in earlier RBS episodes:** ဒေါ်အောင်ဆန်းစုကြည် (scene 71),
    မင်းအောင်လှိုင် (scene 93a), နိုင်ငံတော်စီမံအုပ်ချုပ်ရေးကောင်စီ (scene 91), and ဟားဗတ် for Harvard. Guatemala stays in
    English letters.
12. **Final-pass Burmese (FACTCHECK §B suggestions, used with these changes):**
    - Scene 13: "much of it" → အများအပြားကို, not FACTCHECK's အများစုကို ("most of it"), for the same reason as E2.
    - Scene 83 (E4): "could have paid for" → ထောက်ပံ့နိုင်ခဲ့မှာပါ ("would have been able to fund"). FACTCHECK's
      ထောက်ပံ့နိုင်ခဲ့ပါတယ် can read as "was able to fund", which loses the hypothetical.
    - Scenes 18, 20, 33, 78, 89, 93a and TikTok T3: FACTCHECK's wording, with the phrase breaks moved so every
      phrase fits 2,000 px. Scene 100: see item 9.
    - Scenes 30, 46 and 101 (E2): အများစု → အများအပြား. Scene 18 (E3): …ရှင်းပြရာမှာ အထောက်အကူ ဖြစ်ပါတယ်.

---

## Handoff to the Fact-checking agent (re-check after the final pass)

The final pass (FACTCHECK "Final script pass", 26 Dec 2026) returned FAIL with fixes B1–B17 and Burmese flags E1–E9.
All are applied below. As FACTCHECK §A asks, please re-check **only these changed lines**. Nothing else in the package
changed, apart from scene start times (see the last item).

Key: **EN** English narration · **say** voice form · **MY** Burmese subtitle · **OS** on screen · **Tag** evidence
label · **Src** source column.

### Documentary
| Scene | Fix | Piece | Changed to |
|---|---|---|---|
| 5 | B1 | OS | "Sentinel-2 satellite image, 3 August 2020 · Contains modified Copernicus Sentinel data 2020" |
| 12 | B2 | OS | Image swapped to the polished Burke Museum jadeite cabochon (new crop). Fallback caption for the St. John photo, if ever used: "Chromium-rich jade rock (maw sit sit), Kachin State · not imperial jade" |
| 13 | B3 | EN, MY, Src | "…much of it carried from the far west of today's China." MY: FACTCHECK's line, except "much of it" = အများအပြားကို (not အများစုကို) |
| 18 | E3 | MY | Last two phrases: …ရှင်းပြရာမှာ \| အထောက်အကူ ဖြစ်ပါတယ်။ ("help explain") |
| 20 | E1 | MY | jadeite ကျောက်ကို … and ကမ္ဘာ့ အကောင်းဆုံး jadeite \| အများစုက … (jadeite, not jade in general) |
| 27 | D2 (optional, applied) | EN, MY, Src | "For centuries, the jade passed through a market town on the road to China, where Burmese rulers taxed it." MY: တရုတ်ပြည်ဘက် သွားတဲ့ လမ်းပေါ်က \| ဈေးမြို့ တစ်မြို့ကို |
| 30 | E2 | MY | ကုန်သွယ်မှု အများအပြားက ("much of the trade") |
| 33 | B4 | EN, say, MY, OS, Src | "…some jade sold for almost 2.9 million dollars a kilo." *say:* "…for almost two point nine million dollars a kilo." MY: ဒေါ်လာ ၂.၉ သန်းနီးပါးအထိ. OS: "up to US$2.89 million per kg" |
| 42 | B1 (and §H3) | OS | "map, 1990" → "Sentinel-2 satellite image, 3 August 2020 · Contains modified Copernicus Sentinel data 2020", with a note that no like-for-like photo comparison is implied |
| 46 | E2 | MY | ဝယ်လိုအား အများအပြားက ("much of the demand") |
| 49 | B5 | EN, say, MY, OS, Tag, Src | "…one jade market alone reported selling 1.6 billion yuan of jade through livestreams in 2018." MY ends …ရောင်းခဲ့တယ်လို့ ဆိုပါတယ်။ Source line "Xinhua, 17 Jan 2020, citing the market's manager". Tag ATTRIBUTED |
| 51 | B6 | EN, say, MY, OS, Src | "The United States banned imports from Burma in 2003, extended the ban in 2008 to Burmese jade that came through other countries, and lifted it in 2016." *say:* "…in two thousand three, … in two thousand eight … in twenty sixteen." MY: FACTCHECK's line. OS: new first card "2003 · Burmese Freedom and Democracy Act: import ban" |
| 64 | B1 | OS | "Sentinel-2 satellite image, 3 August 2020 · Contains modified Copernicus Sentinel data 2020", note "the first cloud-free view after the 2 July collapse" |
| 70 | E5 | MY, OS | Quotation marks dropped (reported speech: …သူတို့ရဲ့ လောဘကြောင့် \| သေတာလို့ ပြောခဲ့ပြီး). Card note: "Reported remark, translated from English report" |
| 71 | B7 | EN, Src | "Aung San Suu Kyi, then the leader of the elected government, blamed unemployment." MY unchanged (ခေါင်းဆောင်) |
| 78 | B8 | EN, MY, OS, Src | "Global Witness itself says its figures are only estimates, and one of the Harvard researchers called this one 'possible though not certain'." Tag DISPUTED kept. OS source lines: "Global Witness 2015, p.26 ('All of these estimates are just that – estimates')" · "David Dapice, Harvard Ash Center, via AP, Oct 2015" |
| 83 | E4 | MY | Ends ငွေ ထောက်ပံ့နိုင်ခဲ့မှာပါ။ ("could have paid for"; hypothetical kept) |
| 89 | B9 | EN, MY, OS, Tag, Src | "But the scale is not equal: Global Witness found that the state's gem company and military-owned companies held stakes in most of the large jade mines." Tag ATTRIBUTED. Source line "Global Witness 2015, p.27 · UN Fact-Finding Mission 2019". Graphic label: "state and military companies: stakes in most large mines" |
| 92 | B10, E5 | EN, say, MY, OS, Src | "The Kachin army said the order was aimed at its funding, and warned that it 'will only hurt the people'." *say:* "The Kuh-chin army said the order was aimed at its funding, and warned that it will only hurt the people." MY: FACTCHECK's line, reported speech, no quotation marks. Card: English quote with "KIA spokesman, The Irrawaddy, 5 Apr 2022 · translated from English report" |
| 93a | B11, E7 | EN (first sentence), say, MY (first sentence), OS, Tag, Src | "In 2025 and 2026, the military held elections that UN human rights officials and Human Rights Watch had said beforehand could not be free or fair." *say:* "…that U.N. human rights officials and Human Rights Watch had said beforehand could not be free or fair." MY: FACTCHECK's line (ကုလသမဂ္ဂ လူ့အခွင့်အရေး \| အရာရှိတွေနဲ့). Source line: "UN Special Rapporteur Tom Andrews · UN High Commissioner Volker Türk · Human Rights Watch, Oct–Nov 2025". Second sentence unchanged |
| 94 | B12 | EN (first sentence), say, MY (first sentence), Src | "Even the system that produced that official figure has stopped." MY: အဲဒီ တရားဝင် ကိန်းဂဏန်းကို \| ထုတ်ပေးခဲ့တဲ့ စနစ်တောင် \| ရပ်သွားပါပြီ။ |
| 100 | B13 | EN (first sentence), MY (first sentence), OS, Tag, Src | "A jade businessman described the trade to Global Witness as Myanmar's 'big state secret'." MY: …တစ်ဦးက Global Witness ကို \| ဒီ ကုန်သွယ်မှုဟာ မြန်မာ့ \| “နိုင်ငံတော် လျှို့ဝှက်ချက်ကြီး” \| ဖြစ်တယ်လို့ ပြောခဲ့ပါတယ်။ OS: "Report title: Jade: Myanmar's 'Big State Secret' (Global Witness, 2015)". Second sentence unchanged, still OPINION |
| 101 | E2 | MY (second sentence) | အများအပြားကို ("much of it") |

### Other pieces
| Piece | Fix | Changed to |
|---|---|---|
| Hook option C | B15 | "There is a place where, one jade businessman says, whole hills are dug away in days, by machines searching for one green stone." (not chosen; on-screen source line unchanged) |
| Alternate title 3 | B16 | "The World's Finest Jade, and Who Really Profits From It" |
| Short 1, 3, 4 | B6, B8, E1 | No new lines. They reuse scenes 20 (Short 1, 3, 4), 51 (Short 4) and 78 (Short 3), so they carry those fixes |
| Short 4 payoff, EN and MY | B14 | "In our view, sanctions can hit the state company, but not stones that cross the border without a record." Tag OPINION. MY: ကျွန်တော်တို့ အမြင်မှာတော့ \| … \| မထိနိုင်ပါဘူး။ |
| TikTok hook T3, EN and MY | B15 | "There's a place where, one jade businessman says, mountains disappear in days." MY: ကျောက်စိမ်း စီးပွားရေးသမား \| တစ်ဦးရဲ့ ပြောစကားအရ \| … |
| IG Reel line 11 (narration block and table), EN and MY | B16 | "So who really benefits from the world's finest jade?" MY: ဒါဆို ကမ္ဘာ့ အကောင်းဆုံး \| ကျောက်စိမ်းကနေ \| … IG narration is now 175 words |
| Carousel slide 5 | B17 | "**1885** Britain conquers upper Burma, then takes over the jade quarries · **1962** army coup; gem mining is later nationalised" |
| FB photo 6 (photo line) | B1 | "Satellite image of the landslide site near Hpakant, 3 August 2020, the first cloud-free view after the 2 July collapse (European Union, 'Contains modified Copernicus Sentinel data 2020')". Caption text unchanged |

### Notes for the re-check
- **ATTRIBUTED** is now a full on-screen tag, with this definition in `docs/BLUEPRINT.md` §5: a claim reported by a
  named source and not independently verified. It is used on scenes 49 and 89 (new) and on the existing attributed
  lines (48, 70–72, 86–88, 90–92, 93a warnings, 100).
- **E5:** no sourced original Burmese wording was available for scenes 70 and 92, so both use reported speech.
- **E7:** ကုလသမဂ္ဂ လူ့အခွင့်အရေး အရာရှိတွေ is used, as FACTCHECK suggests (owner to confirm).
- **Two deliberate changes to FACTCHECK's suggested Burmese:** scene 13 (အများအပြားကို, not အများစုကို) and scene 83
  (ထောက်ပံ့နိုင်ခဲ့မှာပါ, not ထောက်ပံ့နိုင်ခဲ့ပါတယ်). Reasons are in "Burmese lines for the owner to check", item 12.
- **Not changed (not required):** the optional §H items other than H3 (scene 42 labels) and the D2 wording. The scene 29
  Hansard card, scene 54's source line, scene 69's "Nature (news), 29 June 2021" and the scene 93a "the general who
  led the 2021 coup" wording are left for the Creative Director and the owner.
- **Timing:** the narration grew by 16 written words (1,938 in all), so scene start times from scene 28 onwards moved
  by 1–7 s. The reveal is now at 9:38 (74%) and the second beat at 8:02 (62%).
- **Checks re-run over the whole file** (PIL, Noto Sans Myanmar Bold 125, ≤ 2,000 px): 845 phrases, widest 1,990 px;
  every ။ count equals the English sentence count; no brackets and no em- or en-dashes in any Burmese line.
- **Still to re-check at script lock:** scenes 93 and 93a, and the MGE sanctions status (FACTCHECK §D3).
