# Visual plan: THE RIVER THAT CONNECTS SIX COUNTRIES (episode 18, Who Controls the Mekong?)

Creative Director agent (`rbs-creative-director`) · 30 Dec 2026 · stage 5 of the Blueprint workflow.

**Inputs:**
- Docs: `docs/BLUEPRINT.md`, `docs/BRAND.md`, `docs/FORMAT.md`, `docs/ENGINE.md`, `pipeline/PACKAGE.md`.
- Episode: `SCRIPT-DRAFT.md` (final, 30 Dec 2026; re-check 2 PASS), `lines.py` (108 documentary lines, 32 Shorts lines),
  `RESEARCH.md`, `FACTCHECK.md` (§4a Commons, §4b owner-photo captions, the visual conditions of re-check 2), `BRIEF.md`,
  the owner's crops in `images/o_*.jpg`.
- Owner direction of 30 Dec 2026 (the YouTube Studio analysis: Shorts bring 89% of new subscribers; long-form average view
  duration is 2:01 and click-through 3.15%).
- Pipeline: `scenes.py`, `motion.py`, `stick.py`, `overlays.py`, `bars.py`, `evidence.py`, `stills.py`, `build.py`.
- Model: `episodes/17-pyu-cities/VISUALS.md` and its `story.py`.

**Status: PLAN.** `story.py` is written and checked in a scratch validator that uses `build.resolve_cues`:
- every cue resolves against its scene's spoken words;
- every evidence tag parses;
- all 108 + 32 lines are used once and in order;
- all 25 map and world scenes render as SVG.

Nothing has been rendered or committed. `make_episode.py` (ep18) and `episodes/shorts-13-mekong/` are Production (G13, G14).

| | |
|---|---|
| Documentary | **108 lines → 92 scene entries** in `story.py`, 16:9. Maps, boards and the reveal carry 2–3 lines each |
| Runtime | **about 14:28** at voice speed 1.12, including the pauses. The reveal (scene 68) is at **about 10:28 (72%)**. Production re-times from `timing.json`; every entry is cued to a word |
| Shorts | 3 vertical Shorts, about 72–77 s each including the 2 s subscribe card. Folder `episodes/shorts-13-mekong/` imports `SHORTS` and `SHORT_END` from this `story.py` |
| Stills | Thumbnails A "WHO CONTROLS IT?", B "ONLY 4 SIGNED", C "UPSTREAM POWER" (1280×720); key art; 8 carousel slides; a Facebook photo story (10 photos, owner to confirm the rights) |
| Owner photos | **14 of 14 used.** Two are used only as derivatives: `fish_trader_boat` with the faces blurred, and `delta_cracked_field` cropped below the face |
| Commons / NASA | 6 wanted (licences ✅, FACTCHECK §4a); none downloaded yet. Each slot is gated by `have()` and has a working fallback |
| Drawn art | 42 files to draw (G8), each a plain RBS drawing; illustrations carry a burned-in "Illustration" label. **No AI images, no fake age** |
| Pipeline gaps | 18 (§11). `story.py` builds once the `art/` files and the two face derivatives exist |

---

## How to read this plan

- **Times** are estimates (spoken forms at 2.8 words/s, plus 0.25 s gaps and the scripted pauses).
- **Entry cues** are written as ("anchor"). In `story.py` they are `"@anchor"` cues, or `"@#k"` for the start of the
  scene's k-th line.
- **Robustness (owner direction):** `story.py` never refers to a line by its number. Each scene finds its narration by its
  opening words.
  - The cold open, the closing CTA lines and each Short's first and last lines are assembled from whatever `lines.py`
    holds, in its order.
  - A line no rule recognises gets a safe fallback visual.
  - A cue whose word was re-written falls back to its line start.
  - Both cases print a warning (`python3 episodes/18-mekong/story.py`); the build does not stop. Today: **no warnings**.
- **#** below is the `story.py` scene entry. **L** is the narration line number in `lines.py`.

---

## 1. Findings that change the draft's visual notes (for Storytelling, Fact-checking and the owner)

1. **Faces (faceless channel).**
   - `fish_trader_boat` is used **wide, with both faces blurred**: the woman at x 105–225, y 290–400 of `o_fish_trader_boat.jpg`,
     and the small boatman at x 990–1055, y 355–415. Derivative `images/o_fish_trader_boat_fb.jpg` (G7).
   - `delta_cracked_field` is used **cropped**: rows y ≥ 230 only (hands, stalks, feet, cracked soil), 1170×582. The face sits at
     x 630–750, y 55–150. Derivative `images/o_delta_cracked_field_crop.jpg` (G7).
   - Both originals are in `NOT_ON_SCREEN`. `own()` refuses them, so the build cannot fall back to the original.
2. **The cracked field moves to scene 57 (L65, salt water and drought).** The draft had it near the Bến Tre quote (L66).
   It now sits beside the dry canal, as a small framed inset. **No photo of a person appears on any quote card**, and the
   voice at L66 is a drawn silhouette.
3. **The children** in `floating_village` and `tonlesap_stilts` are only ever shown wide: the push is capped at 1.03
   (enforced in `own()`), with no crop-in and no zoom target on a child.
4. **The twin river shots** (`river_high`, `river_low_sandbars`) are similar views, but not pixel-aligned: `river_low` is
   tighter, with a lower horizon.
   - A dissolve would ghost, so they are shown as a **labelled split** ("High water" | "Seasonal low water", or
     "Wet season" | "Dry season").
   - They are never placed right after the word "upstream" or next to a dam, so the cut cannot read as a dam effect.
   - Caption: "seasonal low water"; never a date, never "same year".
5. **Dam captions** use the caller's wording, which differs slightly from FACTCHECK §4b. There is no change of claim;
   Fact-check confirms at lock.
   - `china_dam_aerial`: "A hydropower dam on the upper Mekong (Lancang), China"
   - `dam_laos_aerial`: "A hydropower dam on the Mekong in Laos" (probably Xayaburi, unconfirmed, so not named)
   - `xayaburi_dam`: "Xayaburi dam, Laos"
6. **`delta_cracked_field` credit:** FACTCHECK does not name the site; the screenshot shows only "vietnam…".
   - The caption carries the blocking placeholder "Photo via [owner to supply: full site name]", and `check_files` stops the
     build on "[owner to" (G18).
   - Owner: supply the site, or approve "Photographer unknown".
7. **The NASA blue-river pair (fact-check condition 1):** every time it is shown, its caption reads "Landsat 8 images,
   27 Jan 2015 and 25 Jan 2020, near Huay Xai, Laos · Lauren Dauphin, NASA Earth Observatory, using USGS Landsat data"
   (`NASA_CAP`). The split labels are "27 Jan 2015" | "25 Jan 2020".
   - The narration's "late 2019" is never the image date.
   - Short 2's first line no longer carries a date; its "late 2019" chip sits on the map (S2-2), never on the photos.
8. **No national flags in the cold open.** Six neutral white pins on a river line stand for the six countries (L3, L6), so
   no country is singled out before the viewer knows the map. Country tints are neutral pastels; **red is never used**.
9. **"Control over when" (L24)** is drawn as a timing dial (a clock face over a water gauge), not a tap. Fact-check
   condition 2 rules out "turned off the tap" framing for thumbnail C; this keeps the film consistent with it.

---

## 2. Design system for this episode

### 2.1 Two visual worlds

- **The river (photographs):** the owner's 14 crops, always contained at about 1:1 over a blurred fill of the same image,
  with a slow push (at most 1.06). Each carries a caption chip (what · credit).
- **The explanation (RBS graphics):** flat maps, terrain flights, boards, bars, versus cards, stick-figure doodles on paper
  for the three voices and the blame scales, and diagrams (basin, hydropower, run-of-river, flood pulse, the 82 cm ruler,
  the well).

### 2.2 Theme "mekong" (new, G1; fallback "pyu")

Same structure as "pyu": dark navy ground, gold highlight, Lilita/Fredoka. **Colour meaning is fixed for the whole film:**

| Colour | Hex | Means |
|---|---|---|
| Gold | `#E3B04B` | highlighted words; the 2026 envelope and bookmark |
| Water blue | `#6FC3DF` | the river, the lake, water arrows |
| Ochre | `#C8955A` | sediment, mud |
| Blue-green | `#5FD0C8` | the blue river of 2019 |
| Mint | `#7FD3B0` | fish |
| Yellow | `#F2C94C` | electricity, megawatts (Xayaburi's bar) |
| Rain grey-blue | `#9FB8D0` | rain, climate |
| Salt white | `#F3EEE4` | seawater, salt |
| Steel | `#A7B3BF` | dams and structures |
| Grey | `#8C98A4` | unknown; "STUDY ONLY"; not signed |

Country tints (neutral, no villain colour): China `#8FA3D9` periwinkle · Myanmar `#C9A66B` sand · Laos `#B9A3E8` lavender ·
Thailand `#E5A0B8` rose · Cambodia `#5FB3A1` teal · Vietnam `#A8C66C` olive.

### 2.3 Evidence on screen (`"evidence_style": "rail"`)

- Every factual line carries a tag and a source in the top-right rail, under the logo: ESTABLISHED, ESTIMATE, ATTRIBUTED,
  DISPUTED or OPINION.
- Our own judgements (L62, L67, L85, L97, L98, L104) are tagged OPINION, "our reading".
- In-frame tags are used for split interpretations, e.g. L61 "one study · 1981–2005 · others disagree" (DISPUTED).

### 2.4 Safe zones

- **16:9:** the text column is x 64–860; the map panel is x 900–1860, y 60–960. Nothing goes below y 730 (subtitles).
  The top-right logo and rail stay clear. The "2026" bookmark sits at x 1772, y 176, under the logo.
- **Boards** hold at most **3 rows** (rows start at y 300, 140 px each), so they end above y 730.
- **9:16:** the title or hook goes at y 250, below the hook header; the action zone is y 380–1140. English subtitles sit at
  about y 1250; Burmese is top-anchored at y 1338 (`subtitle_my_top`, as in episodes 16–17).
- The centre watermark stays readable: no big text block is centred on it.

### 2.5 Motion and transitions

- **Something changes every 2–3 s** (new shot, chip, row, marker, camera move). The longest unchanged hold is under 5 s.
- **First 3 minutes (owner direction, average view duration 2:01):** a visual change about every 1.5–3 s.
  - 0:00–0:37 cuts on the key words.
  - There are 17 scene entries (and more than 40 shot, chip or marker changes) before 2:30.
- **Cuts:** reel `whip` for contrasts, `wipe` for the twin river and the brown-to-blue ribbon, plain cut otherwise.
  There is no dissolve (G10).
- **Chapter cards are quick:** the title shrinks to the corner after **0.8 s** while the chapter's first line already
  plays. On the two terrain openers (Ch2, Ch6) the title leaves after 1.6 s. There is no separate hold.

---

## 3. Sound design

- **Music:** the episode 17 "orchestral" bed (`music.py`), at about −30 LUFS under the voice, ducked about −27 dB on the
  voice. It is original.
  - Timpani swells come before each `chapter_label`.
  - One bell rings at the end of L78, the reveal (`bell: "end"`, with the 2.0 s pause in which the five bars grow).
- **Effects** are subtle, on reveals and transitions only:
  - a paper slide on the stick-figure doodles (`paper: True`);
  - a soft water swell under the twin split (L2) and the Tonle Sap arrows (L40–41);
  - a pen tick on board rows;
  - a single envelope rustle at L8 and L79.
- **Nothing dramatic:** no alarms, no collapse sounds, no thunder. No `music_out` is needed (no violence on screen; L73–74
  are plain date cards).
- **Shorts:** the same bed, starting at full level under the hook (no fade-in), plus a short bell on the subscribe card.

---

## 4. The documentary, scene by scene (16:9)

Columns: **# · time · L** | purpose | type → layout and items (entry cue) | evidence | transition · sound.

### Cold open · 0:00–0:44 · the global question (assembled from `lines.py` by `cold_open()`)

The strongest images come first: river, dam, the reversal and the blue river all appear inside 30 s.

| # · time · L | Purpose | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|
| 1 · 0:00 · 1 | Hook on frame 0 | reel, `cut_in`. `river_high` (push 1.06) → `fisher_net` ("fishing grounds") → `floating_village` wide ("your community") → `china_dam_aerial` ("decisions made", whip). Title "Decided *upstream*?" from frame 0 | — | cut in · bed at full level |
| 2 · 0:11 · 2 | Millions; the flood rhythm | reel: **twin split** "High water" \| "Seasonal low water". Chip "the same view · two seasons"; "*Millions* of people" ("millions") | — | wipe · water swell |
| 3 · 0:16 · 3 | Six countries | story: "One river · *six* countries"; river line; six white pins pop ("Six countries", 0.18 s apart); chip "six different needs" | — | pins tick |
| 4 · 0:20 · 4 | The three tensions | reel: dam ("store water") → `tonlesap_reversal` drawing ("Downstream") → `tonlesap_stilts` → `delta_islands` ("delta is sinking", whip). Text "Runs *backwards*" | ESTABLISHED | whip |
| 5 · 0:26 · 5 | The blue river | reel: NASA pair (`NASA_CAP`), **or** the brown→blue ribbon graphic (wipe, "turned blue") labelled "graphic · not a photo". Text "Muddy → *blue*" | ESTABLISHED | wipe |
| 6 · 0:30 · 6 | Only four signed | story: "Only *4* of 6 signed"; pins 3–6 ringed ("four of"), 1–2 grey; chip "the rules for sharing it" | ESTABLISHED | ring ticks |
| 7 · 0:35 · 7 | Title card | reel `xayaburi_dam` + "WHO CONTROLS / THE *MEKONG*?" (the thumbnail typography) | — | timpani hit |
| 8 · 0:37 · 8 | **Plant the reveal** | story "A surprise in *2026*"; sealed envelope ("surprise"); chips "from the smallest share of the basin", "coming up". From here a gold "2026" chip rides under the logo until the reveal | ESTABLISHED | envelope rustle |

### Promise · 0:44–1:05

| # · time · L | Purpose | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|
| 9 · 0:44 · 9 | Source to sea; three voices | stick doodle on paper (Illustration). Three stick figures in hats appear on their words ("a fisher in Thailand", "a fisher in Cambodia", "rice farmer"), with fish and rice icons on a doodle river. Chip "names withheld · words from news reports" | ATTRIBUTED | paper slide |
| 10 · 0:58 · 10 | The blame question; **reveal promised again** | stick: scales; chips "dams?" / "rain? climate?". Gold chip "coming up · the 2026 surprise" (+0.4 s, **about 0:59**), then "coming up · why the river turned blue" | DISPUTED | — |

### Chapter 1 · The River of Six Nations · 1:05–2:38

| # · time · L | Purpose | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|
| 11 · 1:05 · 11 | Global frame: shared rivers | world map; stamps Nile, Danube, Amazon, Indus, Ganges–Brahmaputra pop 0.3 s apart ("about sixty"), then Mekong in gold ("shared by two"). "≈ *60%*" | ESTIMATE (UN-Water) | swell · chapter 1 |
| 12 · 1:16 · 12 | What is a basin | view: basin diagram (Illustration); note; chip "who decides?" | ESTABLISHED | — |
| 13 · 1:25 · 13–14 | The river, source to sea | flat map BASIN, the Mekong drawn. Markers Tibetan Plateau / the sea. Then "Lancang → *Mekong*" and six coloured country chips on their names | ESTABLISHED | — |
| 14 · 1:44 · 15 | **Locator: Myanmar** | world map, Asia: Myanmar (sand), India, China, Thailand markers on their words; chip "Southeast Asia" | ESTABLISHED | — |
| 15 · 1:48 · 16–17 | 65 million; the commission | flat LOWER, four lower countries tinted. "≈ *65 million*"; chip "most rely on the river"; then "The Mekong River *Commission*", chips "1995 · four lower countries", "share information · consult" | ESTIMATE / ESTABLISHED | — |
| 16 · 2:07 · 18 | The flood pulse | reel: twin split "Wet season" \| "Dry season" → flood-pulse diagram ("called the flood pulse"); fish, tree and rice icons on their words | ESTABLISHED | wipe |
| 17 · 2:20 · 19 | Six needs | board, 3 rows on their words (electricity, with Thailand buying, re-glowing at "Thailand buys"; fish; fresh water and mud) | ESTABLISHED | pen ticks |
| 18 · 2:30 · 20 | Myanmar's loop opened | flat NORTH; Myanmar and Shan State tinted; "And *Myanmar*?"; gold chip "we come back to it" | — | — |

### Chapter 2 · China's Upstream Advantage · 2:38–4:00

| # · time · L | Purpose | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|
| 19 · 2:38 · 21–22 | Yunnan; 12 dams | terrain flight into Yunnan (ep14 relief), the river drawn on ("the Lancang"). Chapter title leaves at 1.6 s. **12 steel dots** pop 0.15 s apart ("twelve"); only Xiaowan, Manwan and Nuozhadu are named. Note "dots: all 12, positions approximate" | ESTABLISHED (Mekong Dam Monitor) | swell · chapter 2 |
| 20 · 2:54 · 23 | Half the storage | reel: Nuozhadu (Commons) or `china_dam_aerial`; "About *half*"; chip "Xiaowan + Nuozhadu" | ESTABLISHED | — |
| 21 · 3:03 · 24 | Control over timing | story "Control over *when*"; timing dial (Illustration) | ESTABLISHED | — |
| 22 · 3:10 · 25 | Water moved between seasons | view: schematic flow chart before → after ("raised the river"); chips "dry season ↑", "wet season ↓"; "Not *less* water" | ESTABLISHED (Räsänen 2017) | — |
| 23 · 3:24 · 26 | China's view | quote card, attributed to China's foreign ministry | ATTRIBUTED | — |
| 24 · 3:32 · 27–28 | Data | board (2 rows): data all year since Oct 2020 / no routine public data on dam operation. Chips "Yunjinghong · Manan", "Stimson Center & IUCN, 2026" | ESTABLISHED / ATTRIBUTED | — |
| 25 · 3:52 · 29 | Bridge to Laos | reel: China dam → Lao dam ("downstream", whip); "A much *smaller* country" | — | whip |

### Chapter 3 · Laos, the Battery of Southeast Asia · 4:00–5:07

| # · time · L | Purpose | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|
| 26 · 4:00 · 30 | Chapter card | quick chapter reel `dam_laos_aerial`; chip "no coastline"; battery icon; chip "most of its power is exported" | ESTABLISHED | swell · chapter 3 |
| 27 · 4:09 · 31 | Hydropower | view: hydro diagram (Illustration) | ESTABLISHED | — |
| 28 · 4:13 · 32 | Xayaburi opens | reel: Commons 2011 site → `xayaburi_dam` (wipe), or the dam alone; "*First* on the lower main stream", "2019 · Xayaburi" | ESTABLISHED | wipe |
| 29 · 4:20 · 33 | Run-of-river | view: diagram; chip "no whole season stored"; fish and sediment icons; note "can still block … fish pass and flushing claimed; effects debated" | ESTABLISHED | — |
| 30 · 4:30 · 34 | Who built, financed, buys | reel `xayaburi_dam`; "*1,285* MW" in yellow; three chips on their words | ESTABLISHED | — |
| 31 · 4:41 · 35 | The grid | flat map; dashed yellow power lines travel; pylon; chips "majority-owned by China Southern Power Grid", "25-year concession"; note "lines schematic" | ESTABLISHED | — |
| 32 · 4:51 · 36 | **Voice 1 (Thailand)** | flat map with a Nong Khai marker. Quote "Please don't build any more dams. *Enough* is enough." Attribution note "a fisher, Nong Khai, northeast Thailand · Voice of America, 2021 · name withheld". Drawn silhouette labelled Illustration | ATTRIBUTED | — |
| 33 · 5:01 · 37 | Bridge to Cambodia | reel Xayaburi → `tonlesap_stilts` ("In Cambodia", whip); "Something *strange*" | — | whip |

### Chapter 4 · Cambodia: the Disappearing Fish? · 5:07–6:39

| # · time · L | Purpose | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|
| 34 · 5:07 · 38 | Chapter card | quick chapter reel on the reversal drawing; "Flows *backwards*" | ESTABLISHED | swell · chapter 4 |
| 35 · 5:11 · 39–41 | The reversal | flat LAKE. The lake halo grows (wet season, "not to scale") and shrinks. An arrow Phnom Penh → lake ("pushes water"), then lake → Phnom Penh ("flow turns"). Three titles change per line; note "drawn schematically" | ESTABLISHED | water swell |
| 36 · 5:33 · 42 | Fish matter | reel `fisher_net` → `fish_trader_boat_fb` (**faces blurred**); "≈ *3/4*" in mint | ESTIMATE | — |
| 37 · 5:42 · 43–44 | Late reversals | board (3 rows): 2019 late / 2020 late again / 2020–21 lowest inflow | ESTABLISHED | pen ticks |
| 38 · 5:54 · 45 | **Voice 2 (Cambodia)** | paraphrase card "A year earlier: about *10 kg* of fish a day. Now: about a *third* of that." Label "paraphrase"; "NPR, 9 Nov 2019 · name withheld"; silhouette (Illustration) | ATTRIBUTED | — |
| 39 · 6:07 · 46 | Why? | versus: river commission "record-low *rainfall* first" \| others "the *dams* upstream" | DISPUTED | — |
| 40 · 6:12 · 47 | Many pressures | reel: Kampong Khleang (Commons) or `floating_village` wide → `fisher_net`; five chips on their words | ESTABLISHED | — |
| 41 · 6:20 · 48 | Cambodia's pause | flat LAKE; Sambor marker in grey; "On hold · *10 years*"; chip "2020 · reaffirmed 2023 by Prime Minister Hun Manet" | ESTABLISHED | — |
| 42 · 6:31 · 49 | Honest answer | versus (grey/grey): catch figures "measured in *different* ways" \| causes "*many*" | DISPUTED | — |

### Chapter 5 · Vietnam's Sinking Delta · 6:39–8:58

| # · time · L | Purpose | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|
| 43 · 6:39 · 50 | Chapter card | quick chapter reel `delta_sunrise`; chip "delta: the flat land a river builds at the sea" | ESTABLISHED | swell · chapter 5 |
| 44 · 6:47 · 51 | Rice | reel `delta_rice_harvest`; "≈ *½* of Vietnam's rice"; chip "≈ 9 in 10 of its rice exports" | ESTABLISHED | — |
| 45 · 6:54 · 52 | 82 cm | view "Only *82 cm*"; ruler figure (Illustration) | ESTABLISHED | — |
| 46 · 7:00 · 53 | Sediment | reel `delta_islands` → sediment-flow drawing; "*Sediment*" in ochre | ESTABLISHED | — |
| 47 · 7:07 · 54 | Blue river | reel: NASA pair (`NASA_CAP`, both dates) or ribbon graphic; "Brown → *blue-green*"; chip "less sediment" | ESTABLISHED | wipe |
| 48 · 7:16 · 55 | Beautiful, a bad sign | story big | ATTRIBUTED | — |
| 49 · 7:19 · 56 | Two explanations | versus: dams \| drought | DISPUTED | — |
| 50 · 7:25 · 57 | The developer denies | quote card (company, via RFA / Bangkok Post) | ATTRIBUTED | — |
| 51 · 7:29 · 58 | Where is the mud going | story; dam, sand and storm icons pop ("several suspects") | ESTABLISHED | — |
| 52 · 7:33 · 59 | Suspect 1 | reel `dam_laos_aerial` → sediment-trap drawing ("Models suggest"); "Suspect 1: *dams*" | ESTIMATE | — |
| 53 · 7:42 · 60 | Suspect 2 | reel: sand-dredger drawing; "Suspect 2: *sand mining*" | ESTIMATE | — |
| 54 · 7:51 · 61 | Suspect 3 | reel: storm-track drawing; "Suspect 3: *storms*"; in-frame tag DISPUTED | ATTRIBUTED | — |
| 55 · 8:03 · 62 | No single villain | board, 3 rows at 0.2 / 0.5 / 0.8 s | OPINION | pen ticks |
| 56 · 8:06 · 63–64 | Sinking | view "Sinking *faster*"; well cut-away (Illustration); chips change per line (pumping ≈1 cm/yr, over 2.5 cm in places → land vs sea); note "pumping is not the only cause" | ESTIMATE / ESTABLISHED | — |
| 57 · 8:27 · 65 | Salt | flat DELTA. Salt arrows travel inland; five 2020 province markers (Kiên Giang, Bến Tre, Tiền Giang, Cà Mau, Long An). Insets: `delta_dry_canal` + **`delta_cracked_field_crop`** with captions; note "provinces as they were in 2020" | ESTABLISHED | — |
| 58 · 8:39 · 66 | **Voice 3 (Vietnam)** | quote card "“The river is *dead*.”"; "a rice farmer, Bến Tre · Al Jazeera, 22 Apr 2020 · name withheld"; silhouette (Illustration) | ATTRIBUTED | — |
| 59 · 8:47 · 67 | Three causes; turn upstream | story "Upstream · weather · the *delta itself*"; gold chip "now: back upstream" | OPINION | — |

### Chapter 6 · Myanmar's Hidden Corner · 8:58–11:29 · the reveal (§9.2)

| # · time · L | Purpose | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|
| 60 · 8:58 · 67–69 | ≈3%; the 235 km border | terrain to eastern Shan State. Chapter title leaves at 1.6 s. Myanmar, Laos, Thailand and China tinted; Shan State highlighted. "≈ *3%*", then the **border reach drawn** in sand ("two hundred") and "≈ *235 km* of border river"; labels Laos, Golden Triangle; note "approximate" | ESTABLISHED | swell · chapter 6 |
| 61 · 9:15 · 70 | Dialogue partner | Commons border photo (2025) or story "Dialogue *partner*"; chips "not a member", "since 1996, like China" | ESTABLISHED | — |
| 62 · 9:26 · 71–72 | Arsenic | flat close-up of the Golden Triangle. Kok and Sai/Ruak arrows travel; markers Chiang Rai, Mae Sai · Tachileik, a warning mark on the Mekong; tag "linked to unregulated mining upstream" (ATTRIBUTED); note "side rivers drawn approximately" | ESTABLISHED / ATTRIBUTED | — |
| 63 · 9:43 · 73 | Coup | date card "1 Feb 2021" (no portrait, no soldiers) | ESTABLISHED | — |
| 64 · 9:49 · 74 | Elections; president | date card "April 2026"; tag "warned beforehand: could not be free or fair" | ESTABLISHED + ATTRIBUTED | — |
| 65 · 10:04 · 75 | State visit | world map: an arc Naypyitaw → Vientiane; chip "July 2026 · state visit" | ESTABLISHED | — |
| 66 · 10:08 · 76 | The deal | terrain on the border reach: **the whole reach glows gold** (no site, no pin). "4 July 2026"; "A deal to *study* a dam"; note "no site chosen" | ESTABLISHED | — |
| 67 · 10:17 · 77 | 2,790 vs Xayaburi | bars (2): grey "up to 2,790 MW · STUDY ONLY"; yellow "1,285 MW · operating since 2019"; callout "more than 2×" with the note "our arithmetic: 2,790 ÷ 1,285 ≈ 2.2"; kicker "an estimate; design not yet set" | ESTABLISHED | — |
| **68 · 10:28 · 78–79** | **THE REVEAL** | see §9.2 | ATTRIBUTED / ESTABLISHED | **bell** + 2.0 s pause |
| 69 · 10:44 · 80 | "a total surprise" | quote card, Brian Eyler, Stimson Center, July 2026 | ATTRIBUTED | — |
| 70 · 10:48 · 81 | Only a study | board, kicker "planned: 34 months"; rows Site / Design / Buyer: none yet | ESTABLISHED | pen ticks |
| 71 · 10:56 · 82 | Inside / outside | versus: Laos "*inside* the rules" \| Myanmar "*outside*" | ESTABLISHED | — |
| 72 · 11:01 · 83 | Sceptics | story "“More a political *stunt*”", critics quoted by SCMP | OPINION | — |
| 73 · 11:09 · 84 | If built | flat BASIN: an ochre sediment line and a mint fish line travel from the border reach to Cambodia's lake and Vietnam's delta | ATTRIBUTED | — |
| 74 · 11:19 · 85 | The new question | flat NORTH; the border line in gold; chips "Laos: inside", "Myanmar: outside" | OPINION | — |

### Chapter 7 · The Rules and the Blame · 11:29–13:16

| # · time · L | Purpose | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|
| 75 · 11:29 · 86 | Chapter card | quick chapter reel on a treaty drawing; "“reasonable and *equitable*”" | ESTABLISHED | swell · chapter 7 |
| 76 · 11:37 · 87 | Consult, no veto | story "Consult · *no veto*"; two chips | ESTABLISHED | — |
| 77 · 11:46 · 88 | Never signed | flat BASIN; China and Myanmar grey, the four tinted; "*Never* signed" | ATTRIBUTED | — |
| 78 · 11:52 · 89 | LMC | world (SE Asia), all six tinted; chips "2016 · China + all five downstream", "Myanmar included" | ESTABLISHED | — |
| 79 · 11:59 · 90 | Two readings | versus: China "practical, *results*-oriented" \| critics "China sets the *agenda*" | OPINION | — |
| 80 · 12:05 · 91 | 2019 low | reel `river_low_sandbars`; "*2019*: the lowest levels"; note "photo: seasonal low water, not dated to 2019" | ESTABLISHED | — |
| 81 · 12:14 · 92–93 | Blame, round 1 | versus: US-funded study "dams held water *back*" \| China "drought · low rain · *El Niño*" | DISPUTED | — |
| 82 · 12:34 · 94–95 | The referees | board (3 rows): MRC "not the primary driver" / MRC climate + low rain / Stimson "the core driver" | ATTRIBUTED | — |
| 83 · 12:56 · 96–97 | Both true | stick: scales; chips "dams made dry years worse", "the rain failed", "the dams shaped the rest" | DISPUTED / OPINION | 0.8 s pause |
| 84 · 13:09 · 98 | Data | story "Without shared *data*…" | OPINION | — |

### Chapter 8 · Who Controls the Mekong? · 13:16–14:28 (the tail assembled by `tail()`)

| # · time · L | Purpose | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|
| 85 · 13:16 · 99 | Chapter card | quick chapter reel `river_high` | — | swell · chapter 8 |
| 86 · 13:18 · 100–102 | The answer | flat BASIN; five coloured chips build per line (China: stored water and information · Laos: sells power · Thailand: buys it · Cambodia and Vietnam: live with what reaches them · rules: 4 of 6, no veto) | ESTABLISHED | — |
| 87 · 13:36 · 103 | The three voices return | stick doodle: the three figures, chips with their words, "names withheld" | ATTRIBUTED | 1.0 s pause |
| 88 · 13:53 · 104 | Our view | reel `river_high` → `delta_sunrise`; "No one controls it *alone*" | OPINION | — |
| 89 · 14:01 · 105 | Back to the world | world map, the six river stamps; "All of *us*" | ESTIMATE | — |
| 90 · 14:10 · 106 | **CTA (new line)** | story "Untold stories from *Southeast Asia*"; bell icon; gold "Subscribe" chip | — | small bell |
| 91 · 14:13 · 107 | Question | story "Can six countries share *one river*?"; chip "Tell us in the comments" | — | — |
| 92 · 14:20 · 108 | **End screen** | endcard with slots. **One long video** ("The Golden Triangle", episode 16) and **one Short** ("The River That Flows Backwards"); nothing else (owner direction) | — | bed out |

---

## 5. The maps (all drawn by RBS; borders and rivers from Natural Earth; terrain from AWS Terrain Tiles)

| Map | Scenes | Kind | Notes |
|---|---|---|---|
| W · shared rivers | 11, 89 | world | Six river-name stamps; only the Mekong in gold |
| L · locator | 14 | world (Asia) | Myanmar (Burma) between India, China and Thailand: the first time Myanmar is shown |
| B · the basin | 13, 73, 77, 86 | flat, 93–110°E, 8–34°N | The Mekong in water blue; neutral tints. G3: draw source → sea |
| Y · Yunnan | 19 | terrain (ep14 relief) | 12 dam dots, 3 names. G2 wide relief for a full-river flight |
| G · grid / Nong Khai | 31, 32 | flat | Lines schematic |
| T · Tonle Sap | 35, 41 | flat | Lake halos "not to scale" until G5 brings the real lake polygon |
| D · delta | 57 | flat | Salt arrows schematic; provinces as in 2020 |
| S · Shan corner and border | 18, 60, 66, 74 | flat + terrain | Border reach as an approximate polyline (G17) |
| K · side rivers | 62 | flat | Kok, Sai and Ruak drawn approximately (G6) |

### 5.1 Locator table (approximate, from standard gazetteers; Fact-check confirms before the render)

| Place | lon, lat | Place | lon, lat |
|---|---|---|---|
| Tibetan Plateau (label) | 93.5, 33.0 | Xiaowan | 100.09, 24.70 |
| Manwan | 100.45, 24.62 | Dachaoshan | 100.37, 24.03 |
| Nuozhadu | 100.42, 22.65 | Jinghong | 100.78, 22.00 |
| China–Myanmar–Laos tripoint | 101.15, 21.14 | Golden Triangle tripoint | 100.08, 20.35 |
| Chiang Rai | 99.83, 19.91 | Mae Sai / Tachileik | 99.88, 20.43 |
| Xayaburi | 101.82, 19.25 | Vientiane | 102.60, 17.97 |
| Nong Khai | 102.74, 17.88 | Naypyitaw | 96.13, 19.76 |
| Sambor | 105.95, 12.78 | Phnom Penh | 104.92, 11.56 |
| Tonle Sap (centre) | 104.05, 12.85 | Bến Tre | 106.38, 10.24 |
| Kiên Giang / Tiền Giang / Cà Mau / Long An | 105.10, 10.00 / 106.20, 10.40 / 105.15, 9.18 / 106.20, 10.70 | River mouth (label) | 106.75, 9.65 |

- The seven northern Lancang dams (Wunonglong to Gongguoqiao) are placed approximately at 98.9–99.3°E, 25.6–27.3°N:
  snap them to the river line (G6).
- The 12 dams, north to south: Wunonglong, Lidi, Tuoba, Huangdeng, Dahuaqiao, Miaowei, Gongguoqiao, Xiaowan, Manwan,
  Dachaoshan, Nuozhadu, Jinghong (FACTCHECK C03; Ganlanba excluded).

---

## 6. Typography

- Lilita for titles, with one *highlighted* word in gold.
- Fredoka for chips and notes; Caveat for the doodle notes; Noto Sans Myanmar for Burmese.
- Big numbers ("≈ 3/4", "82 cm", "1,285 MW") go in Lilita, in their meaning colour.

### 6.1 Chapter cards (one design, eight times, quick)

The kicker "Chapter n" sits over a title of 3–6 words, on a photo or drawing. The title shrinks to the corner after
**0.8 s** while the chapter's first line already plays. Chapters 2 and 6 open on terrain: their title chips leave after
1.6 s.

| Ch. | Title | Shot |
|---|---|---|
| 1 | The River of *Six Nations* | world map (title on the map scene) |
| 2 | China's *Upstream* Advantage | terrain, Yunnan |
| 3 | Laos, the *Battery* of Southeast Asia | `dam_laos_aerial` |
| 4 | Cambodia: the Disappearing *Fish*? | the reversal drawing |
| 5 | Vietnam's Sinking *Delta* | `delta_sunrise` |
| 6 | Myanmar's Hidden *Corner* | terrain, Shan State |
| 7 | The Rules and the *Blame* | the treaty drawing |
| 8 | Who Controls the *Mekong*? | `river_high` |

---

## 7. Photographs

### 7.1 The owner's crops (`images/o_<key>.jpg`; contained at about 1:1, blurred fill, caption chip)

| Key | Caption · credit | Where |
|---|---|---|
| river_high | The Mekong at high water · Photographer unknown | 1, 2, 16 (split), 85, 88; thumbnail B; carousel end |
| river_low_sandbars | The same stretch at seasonal low water · Photo via VOV | 2, 16 (split), 80; S2 hook; thumbnail B |
| china_dam_aerial | A hydropower dam on the upper Mekong (Lancang), China · Photo via rts.ch | 1, 4, 20 (fallback), 25; key art; **thumbnail A**; carousel cover |
| dam_laos_aerial | A hydropower dam on the Mekong in Laos · Photographer unknown | 25, 26, 52 |
| xayaburi_dam | Xayaburi dam, Laos · Photo via VietNamNet | 7, 28, 30, 33; S2, S3 |
| tonlesap_stilts | Stilt houses on the Tonle Sap at low water · Photographer unknown | 4, 33; S1 (**children: wide only**) |
| floating_village | A floating home on the Tonle Sap · Photographer unknown | 1, 40; S1 (**children: wide only**) |
| fisher_net | A fisher casting a net · Photo via seasia | 1, 36, 40; S1. Never during a quote |
| fish_trader_boat → **_fb** | Carrying fish by longboat · face blurred · Photographer unknown | 36; S1 |
| delta_sunrise | A Mekong Delta river at sunrise · Photo via visitsaigon | 43, 88 |
| delta_rice_harvest | Rice harvest in the Mekong Delta · Photo via baovanhoa | 44; S2 |
| delta_islands | Islands and shrimp ponds at a river mouth, Trà Vinh (now part of Vĩnh Long province) · Photo via Vietnam News | 4, 46; S2 |
| delta_dry_canal | A nearly dry canal in the Mekong Delta · Photo via moitruong | 57 (inset) |
| delta_cracked_field → **_crop** | Drought in the Mekong Delta · Photo via [owner to supply] | 57 (inset) |

### 7.2 Commons and NASA (licences ✅; gated by `have()`: file in `images/` and logged in `credits.json`)

| Key | Caption | Scene | Fallback |
|---|---|---|---|
| c_nuozhadu | Nuozhadu Dam, Yunnan, 2024 · Photo: CaiDie / CC BY-SA 4.0 | 20 | `china_dam_aerial` |
| c_xayaburi_2011 | Xayaburi dam site, 2011 (before construction) · Prince Roy / CC BY 2.0 | 28 | Xayaburi alone |
| c_kampong_khleang | Kampong Khleang, Tonle Sap, 2023 · Radek Kucharski / CC BY 2.0 (check for faces first) | 40 | `floating_village` |
| c_border_2025 | The Mekong on the Myanmar–Laos border, 2025 · EmeraldRange / CC0. **Scene 61 only, never in the reveal** | 61 | story card |
| c_nasa_2015 + c_nasa_2020 | `NASA_CAP` (both dates, Landsat 8, near Huay Xai) | 5, 47; S2 hook | brown → blue ribbon graphic "graphic · not a photo" |

### 7.3 Never on screen

`o_fish_trader_boat.jpg` and `o_delta_cracked_field.jpg` (the originals with faces). No dramatized dam failure, flood or
disaster imagery anywhere.

---

## 8. Illustrations and graphics (drawn by RBS in `art/`, G8)

- **Illustrations** carry a burned-in "Illustration" label (`label: "illustration"` or the scene's `reconstruction`).
- **Pure graphics** carry "graphic · not a photo" where a viewer could take them for a photo (the ribbons).

**Cold open and icons:**
- `river_line`, `pin_white`, `pin_grey`, `ring_white`, `envelope_sealed`, `envelope_open`;
- `ribbon_brown`, `ribbon_blue` (the same reach, brown then blue-green; a graphic);
- `icon_fish`, `icon_rice`, `icon_tree`, `icon_sediment`, `icon_battery`, `icon_bell`, `icon_dam`, `icon_sand`, `icon_storm`, `pylon`.

**Diagrams:**
- `basin_diagram`, `hydro_diagram`, `runofriver_diagram`, `flood_pulse`;
- `flow_chart_before`, `flow_chart_after` (schematic, after Räsänen 2017);
- `timing_dial` (a clock face over a water gauge; **no tap**);
- `sediment_flow`, `sediment_trap`, `sand_dredger`, `storm_tracks`;
- `ruler_82` (a person-free gauge: 82 cm against sea level), `well_cutaway`, `treaty_doc` (a generic document, no seal copied);
- `tonlesap_reversal`, `tonlesap_reversal_out` (the arrows in and out).

**Voices:** `voice_thai`, `voice_cambodia`, `voice_vietnam`. Plain silhouettes: a hat and a net or a rice sheaf, no face,
no likeness, each labelled Illustration.

**Shorts and stills:**
- `six_pins_signed` (four pins ringed, two grey);
- `doodle_river`;
- `thumb_upstream`, for thumbnail C. Twelve dam dots glow along a dark upper river above a pale lower river.
  **No flag, no country name, no "control", no tap** (fact-check condition 2).

---

## 9. Numbers

### 9.1 Figures on screen (all as approved in FACTCHECK; rounded as in the script)

- About 60% (UN-Water, ESTIMATE) · about 65 million (MRC, ESTIMATE) · 12 dams · about half the storage.
- 1,285 MW · about 95% · about three-quarters (ESTIMATE) · about 10 kg → a third (paraphrase).
- About half the rice; 9 in 10 of rice exports · 82 cm.
- About 1 cm/yr; over 2.5 cm in places (ESTIMATE) · about 110 km · 5 provinces.
- About 3% (MRC; another table about 4%) · about 235 km · 34 months.
- Up to 2,790 MW · Sambor 2,600 · Ban Koum about 1,872 · Luang Prabang 1,460 · Xayaburi 1,285.
- "more than 2×" is our arithmetic (2,790 ÷ 1,285 ≈ 2.2) and is labelled so.

### 9.2 The reveal, frame by frame (scene 68, L78–79, about 10:28–10:44)

1. **L78 starts.** "according to *analysts*" (Lilita 60), then the claim at "larger": "Larger than any other dam *built or
   now planned* on the Mekong downstream of China", in the same weight, with no exaggeration. Note: "Bangkok Post · South
   China Morning Post · Brian Eyler, Stimson Center · July 2026". The rail shows ATTRIBUTED.
2. **End of L78 + 2.0 s pause, with one bell.** The claim text leaves. A compact one-line summary stays at the top (y 96).
   Five bars grow **to scale**, 0.25 s apart:
   - "Laos–Myanmar study, 2026" up to 2,790 MW · **STUDY ONLY** (grey)
   - "Sambor (Cambodia)" 2,600 MW · **on hold to 2030** (slate)
   - "Ban Koum (Laos–Thailand)" ≈1,872 MW · planned (slate)
   - "Luang Prabang (Laos)" 1,460 MW · under construction (slate)
   - "Xayaburi (Laos)" 1,285 MW · operating since 2019 (yellow)

   Kicker: "Mainstream dams outside China · current designs"; scale note "To scale".
3. **L79 ("So that was 2026's surprise").** The envelope opens beside the bars. A gold chip by the tallest bar reads "from
   the country with ≈3% of the basin". The "2026" bookmark under the logo ends here.

There is no dam picture, no pin on the river and no company name. Nothing suggests construction has started.

---

## 10. Platform pieces

### 10.0 One shared design

Lilita caps over a photo, with a left dark gradient and one gold word. The same design is used for the key art, thumbnail A
and carousel slide 1, so the topic is recognisable everywhere.

### 10.1 YouTube thumbnails (1280×720; 1–3 words; big, high contrast; bottom-right clear)

| | Text | Image | Credit |
|---|---|---|---|
| **A (main)** | **WHO / *CONTROLS* IT?** (170 px) | `o_china_dam_aerial` at 1.09×, pushed right so the dam fills the right half | "A hydropower dam on the upper Mekong (Lancang), China · Photo via rts.ch" |
| **B** | **ONLY / *4* SIGNED** (168 px) | split: `river_high` \| `river_low_sandbars`, title right over the low-water half | both credits |
| **C** | **UPSTREAM / *POWER*** (160 px) | RBS graphic `thumb_upstream` (dam dots glowing on the upper river). **No China flag, no "CHINA" text, no "controls" or tap framing**; asserted in `story.py` | "Graphic: RBS · dam positions after the Mekong Dam Monitor" |

`story.py` reads A, B and C from SCRIPT-DRAFT.md's thumbnail table, so a later text change carries through.

### 10.2 The 3 Shorts (1080×1920), folder `episodes/shorts-13-mekong/`

Owner direction applies to all three:
- **Frame 0** already shows a bold visual plus the hook question (`cut_in`, hook pill, no fade).
- The visual changes every 2–3 s.
- The final line plays over a question card with "Subscribe for more untold stories from Southeast Asia" and a bell.
- The pipeline end card follows, held **2.0 s**: `short_cta` = that sentence, kicker "Research Based Story", plus the RBS
  logo (`SHORT_END`).

| Short | Post | Hook (frame 0) | Scenes (start, s) |
|---|---|---|---|
| S1 "The River That Flows Backwards" | any time | "This river flows *backwards*" over the reversal drawing → stilts at 1.4 s (whip) | 0 hook · 3 Cambodia locator · 7 "wrong way" arrow · 14 lake grows · 21 out again · 26 ≈3/4 (blurred derivative) · 33 came late · 44 paraphrase card (silhouette) · 53 why? versus · 58 pressures · 64 CTA. About 72 s + 2 s |
| S2 "Why Did the Mekong Turn Blue?" | any time | "A muddy river turned *blue*" over the NASA pair (**both dates in the caption**) or the ribbon graphic → low water at 2.6 s | 0 hook · 3 basin map, chip "late 2019" · 11 brown→blue · 18 a bad sign · 22 delta, rice · 29 82 cm · 33 why blue? · 41 developer · 45 suspects · 53 storms? · 61 CTA. About 71 s + 2 s |
| S3 "Six Countries. Only Four Signed the Rules." | **after the documentary** | "*6* countries · only *4* signed" over the pins → Xayaburi at 1.6 s | 0 hook · 6 basin · 13 four signed · 22 never signed · 29 3% / 235 km terrain · 38 bars 2,790 vs Xayaburi · 49 the five bars (attributed) · 56 only a study · 62 inside/outside · 67 CTA. About 75 s + 2 s |

Burmese subtitles are top-anchored at y 1338, as in shorts-12.

### 10.3 Instagram carousel (8 slides, 1080×1350)

1. Cover (A design, dam photo).
2. Map: one river, six countries.
3. Water at other times.
4. A river that runs backwards (Illustration).
5. The delta's numbers.
6. Only 4 of 6 signed. This slide has a "before" body without the 2026 deal, for posting before the documentary.
7. Sources.
8. End question, with save, share and watch actions.

### 10.4 Facebook photo story

Ten owner crops in river order: China dam → high and low water → Xayaburi → Lao dam → Tonle Sap → fisher → rice → river
mouth → dry canal. Each is captioned and credited. The face derivatives are excluded. **Owner to confirm the rights**
(§13).

### 10.5 End screen

One long video, "The Golden Triangle", and one Short, "The River That Flows Backwards". No grid and no playlist slot.

---

## 11. Pipeline gaps to build (Production or Engine)

| # | Gap | Fallback today |
|---|---|---|
| G1 | Theme "mekong" (§2.2) in `scenes.py` | `"theme": "pyu"` |
| G2 | A wide Mekong relief: `relief.py --bbox`, z7, about 93.5–109.5°E, 8–33.5°N, for a full-river flight | ep14 relief (to 103°E): only Ch2, Ch6 and S3 use terrain |
| G3 | Reverse parts 1, 4 and 5 of the Mekong in `pipeline/data/rivers.geojson`, so the draw-on runs source → sea | it draws some parts backwards |
| G4 | Flat-map timed river draw-on, and polyline `coords` routes on flat maps | static river; from/to arcs |
| G5 | Tonle Sap lake polygon and Tonle Sap River line (Natural Earth 10 m), plus a swell/shrink animation | halos "not to scale" |
| G6 | Kok, Sai and Ruak geometry; snap the seven northern Lancang dams to the river | approximate lines and dots, labelled |
| G7 | Face derivatives: `o_fish_trader_boat_fb.jpg` (blur boxes in §1.1) and `o_delta_cracked_field_crop.jpg` (rows y ≥ 230) | none: `check_files` stops the build until they exist |
| G8 | 42 `art/` files (§8) | none: `check_files` stops the build |
| G9 | Stick props fish, boat, net, rice, dam (icons are overlaid for now) and a fixed `tip` for the scales | overlay icons; the scales oscillate |
| G10 | A reel dissolve transition; optional twin-river registration | labelled split + wipe |
| G11 | Download the Commons and NASA files with `python3 -I`, and log them in `images/credits.json`. NASA pair first | fallbacks in §7.2 |
| G12 | A rivers layer on the world map (optional) | name stamps |
| G13 | `episodes/shorts-13-mekong/make_episode.py`, copied from shorts-12: `subtitle_my_top` 1338, `short_cta` / `short_endcard_kicker` / `short_endcard_len` from `SHORT_END`, `cut_in` and `hook_pill` already in the scenes | — |
| G14 | `episodes/18-mekong/make_episode.py`, copied from ep17. Pronunciations from SCRIPT-DRAFT (Mekong, Lancang, Xayaburi, Tonle Sap, Bến Tre, Nuozhadu, Xiaowan, Aalto, Nong Khai, Hun Manet, Kok, Sai, Brian Eyler, El Niño, Yunnan). `check_files` should also refuse `NOT_ON_SCREEN` originals and catch "[owner to". It should print `story.WARN` | — |
| G15 | Check that the five-row reveal bars fit 16:9 rows y 210–720 (row height about 84) | — |
| G16 | A portrait "short" slot in `_endcard_slots`: one long video + one Short | the Short's title rides in the playlist slot |
| G17 | Double-line styling for the border reach (river + border) | a single sand/gold line |
| G18 | The owner supplies the full site name for `delta_cracked_field` | build stops on the placeholder (by design) |

---

## 12. Frame checklist for Production

1. 0:00: the title "Decided *upstream*?" and the river photo are on **frame 0** (no fade), with the logo top-right and the
   watermark at centre.
2. 0:11: the twin split is labelled "High water" | "Seasonal low water", with both credits visible and no date.
3. 0:20–0:26: the reversal drawing carries the Illustration label. If the blue river uses NASA images, the caption shows
   **27 Jan 2015 and 25 Jan 2020** and does not say "late 2019".
4. 0:37 and 0:59: the envelope and "coming up · the 2026 surprise" are on screen; the "2026" chip sits under the logo from
   0:44 to 10:28.
5. 0:44 and 13:36: the stick figures have no faces; "names withheld" is visible.
6. Count the changes between 0:00 and 3:00: no hold over 3 s without a new element.
7. Every chapter card: the title shrinks by 0.8 s (1.6 s on terrain); no long hold.
8. 1:44: the locator shows Myanmar (Burma) between India, China and Thailand.
9. 2:38: 12 dam dots, only three names, and the note "positions approximate".
10. 4:51, 5:54 and 8:39: the voice cards show drawn silhouettes labelled Illustration, **no photo**, and the outlet + date +
    "name withheld". Scene 38 is labelled "paraphrase".
11. 5:33: `fish_trader_boat_fb`: **both faces blurred** at full resolution; no unblurred frame during the push.
12. 8:27: the cracked-field inset shows no face (crop y ≥ 230); its caption credit is resolved (G18).
13. Every shot of `floating_village` and `tonlesap_stilts`: wide, push ≤ 1.03, no child centred or enlarged.
14. 10:17: the bars read "STUDY ONLY" in grey; the callout says "our arithmetic".
15. 10:28–10:44: the reveal claim says "according to analysts"; the five bars are to scale, with Sambor "on hold to 2030";
    one bell; no dam image, no pin, no company name.
16. 10:08: the whole border reach glows; there is no site marker.
17. Boards: at most 3 rows; nothing below y 730 in 16:9.
18. Maps: names match RESEARCH.md (Bến Tre, Tiền Giang, Kiên Giang, Cà Mau, Long An as of 2020; Tachileik; Chiang Rai);
    approximate features are labelled.
19. No red anywhere; country tints are pastel; no flags in the film.
20. 14:10: the subscribe card; 14:20: an end screen with exactly two slots (one long video, one Short).
21. Shorts: frame 0 shows the hook text and the image together. Check the visual changes every 2–3 s. The last line plays
    over the CTA card, then the 2.0 s end card shows "Subscribe for more untold stories from Southeast Asia" with the RBS
    logo. Burmese subtitles hang from y 1338.
22. Thumbnail C: no flag, no "CHINA", no "controls", no tap. The bottom-right of every thumbnail is clear for the duration
    badge.

---

## 13. Decisions for the owner

1. **The `delta_cracked_field` credit:** the full site name, or "Photographer unknown" (G18).
2. **Facebook photo story:** confirm that the ten owner photos may be posted as a stand-alone photo set (only "Photo via
   <site>" credits are known).
3. **Thumbnail testing order:** A (dam) first, then B (twin river split) and C (graphic). C is the only thumbnail without a
   photo; the owner may prefer to swap C's background for `river_low_sandbars`. That would still pass condition 2, since its
   caption names no country.
4. **The Short on the end screen:** S1 "The River That Flows Backwards" is proposed (it can post before the documentary).
   S3 would spoil nothing on the end screen, but it is a weaker click.
