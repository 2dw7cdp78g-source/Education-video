# Visual plan: THE LOST CIVILIZATION OF MYANMAR (episode 17, the Pyu city-states)

Creative Director agent (`rbs-creative-director`) · 29 Dec 2026 · stage 5 of the Blueprint workflow.

**Inputs:** `docs/BLUEPRINT.md`, `docs/BRAND.md`, `docs/FORMAT.md`, `docs/ENGINE.md`, `pipeline/PACKAGE.md`,
`SCRIPT-DRAFT.md` (approved by the owner; script-stage fact-check PASS), `lines.py` (113 documentary lines, 34 Shorts lines),
`RESEARCH.md` (facts table, "Visual sources" A–D, the Sri Ksetra phase feature list), `FACTCHECK.md` (§4a owner-photo
captions, §4b Commons licences, §6.2 credits), the owner's crops in `images/o_*.jpg`, and the pipeline (`scenes.py`,
`motion.py`, `stick.py`, `overlays.py`, `evidence.py`, `build.py`, `music.py`). Model: `episodes/16-golden-triangle/VISUALS.md`
and its `story.py`.

**Status: PLAN.** `story.py` is written and checked: every `"@phrase"` cue matches its scene's spoken words, every `"@#k"`
is in range, every evidence tag parses, all 113 + 34 lines are used once and in order, and every map and world scene
renders as SVG. `make_episode.py` is not written (Production).

**Owner decisions applied:** Halin = ဟန်လင်း in Burmese; Nanzhao, Chang'an, Angkor, Tang, Tircul, Brahmi and Hari Vikrama stay
in Latin letters; Siam = ဆီယမ် (not used in this script); Shorts up to 75 s; the owner's photos used with the exact
FACTCHECK §4a captions; `tripadvisor_stupas` and `stargardt_maps` never on screen (not copied into `images/`).

| | |
|---|---|
| Documentary scenes planned | **113** (one per narration line), 16:9. `story.py`: **89 scene entries** (maps, the growth diagram and the reveal board carry 2–5 lines each so they keep moving with no fade) |
| Runtime | about 12:27 at 2.75 words/s (spoken forms, with the pauses); Production re-times every cue from `timing.json`. Times below are those estimates |
| Shorts | 3 vertical: S1 about 71 s (11 entries), S2 about 73 s (11), S3 about 74 s (12). Built from a new folder `episodes/shorts-12-pyu-cities/` importing this `story.py` |
| Stills | YouTube thumbnail A "Before *Angkor*…" + variants B and C (1280×720); key art; 8 carousel slides (1080×1350) |
| Owner photos used | **14 of 16** (`collage_tr` and `collage_bl` not used: site unconfirmed and nothing in the script needs them) |
| Commons files | **0 used today.** 18 wanted, all "needs licence check" (FACTCHECK §4b: Commons returned HTTP 429). Each has a gated slot (`LICENSED` set) and a working fallback |
| Our own maps | 7 map systems (§5), all drawn by RBS (Natural Earth borders and rivers, AWS terrain) + the Sri Ksetra site diagram (an original RBS diagram, §5 map S) |
| Drawn illustrations | 17, each with a burned-in "Illustration" label. **No AI reconstructions, no fake age, no invented script** |
| Pipeline gaps | 16 (§11). `story.py` builds today with fallbacks (its `SIMPLIFIED` list) once the `art/` files exist |

---

## How to read this plan

- **Times** are estimates (spoken forms at 2.75 words/s, with pauses). Every entry is cued to a word, so nothing depends on
  the voice speed.
- **Entry cues** are written as (“anchor”). In `story.py` they are `"@anchor"` cues or `"@#k"` (the start of the scene's
  k-th line). A changed anchor word stops the build with "Cue … phrase not found" (a safe failure).
- **Group** means several narration lines share one scene entry.
- **Type → function**: `reel` → `motion.scene_reel`; `view` → `scenes.scene_view`; `story` → `scenes.scene_story`;
  `map` → `scenes.map_svg`; `world` → `scenes.world_svg`; `terrain` → `motion.scene_terrain`; `versus` → `motion.scene_versus`;
  `bars` → `bars.py`; `stick` → `stick.py`; `endcard`.
- Evidence tags: ESTABLISHED, DISPUTED, OPINION, ESTIMATE, ATTRIBUTED (BLUEPRINT §5). LEGEND and RECONSTRUCTION are not
  needed. Drawn scenes carry `"reconstruction": "illustration"`, which burns in **Illustration** while they are on screen.
- Photo keys: `o_<key>` = the owner's crops (§7.1); `c_<key>` = Commons files awaiting a licence check (§7.2). Art keys
  (`art/<name>.svg`) are in §8 and §11.

---

## 1. Findings that change the draft's visual notes (for Storytelling, Fact-checking and the owner)

None changes a spoken claim. They change captions, crops and image choices.

1. **The Cambridge phase maps become an original RBS diagram, not a redraw.** The brief asked me to "redraw Stargardt &
   Amable's four Sri Ksetra phase maps". Tracing their figures (even restyled) would copy their drawing. Instead, map S is
   **our own diagram**: our generalised geometry (a near-circle, a few blocks for tanks, dots for monuments), our symbols
   and colours, built only from RESEARCH's *text* list of features and compass relations (RESEARCH part C). I never
   opened `stargardt_maps.png`. Credit on screen: **"Phases after Stargardt & Amable, University of Cambridge · diagram:
   RBS (simplified, not their figure)"** with an **ATTRIBUTED** tag. The four phase dates are theirs and are cited; the
   shapes are not. Phase 4's straight east wall is "our reading" in RESEARCH, so the diagram does **not** draw it as a
   labelled feature: phase 4 only pales the East Tank and adds no new claim.
2. **The owner's crops are small.** They are phone screenshots, 1170 px wide (the four collage crops only **581×386**).
   Full-bleed on a 1920×1080 frame would be 1.6× (2.0× for heritage_stone width) and 3.3× for the collage crops. So every
   owner photo is **contained** at about 1:1 over a blurred fill of itself (`fit: True` + `size`), with a slow push of at
   most 4–6%. The collage crops are held at about 1.85× and pushed to at most 2×. No owner photo is ever full-bleed.
3. **Thumbnails need a better photo.** At 1280×720, `o_behance_stupa` is fine (1.09×) but `o_collage_br` (variant C) is
   2.2×. Variant C is usable but soft; the Hałun Sri Ksetra photo (Commons) is the upgrade once cleared (§10.1).
4. **The "Pyu kingdom" never appears as an area.** The cities are always gold dots. The one time the word "empire" is on a
   map (14), it is a grey halo labelled "one empire?" and is crossed out with "not one empire". Bagan's later kingdom gets a
   loose lavender halo marked "approximate, not a boundary", and the Pyu cities stay dots inside it.
5. **No Pyu or Chinese script is drawn by us.** Where a Commons rubbing or plate would go and is not cleared, the
   fallback is typography ("A *silent* language", "Now in *London*") or a pillar drawing whose faces are blank with
   typeset language labels. We never invent letters.
6. **Urns are always closed; no remains.** The "464 urns" card is an icon grid; the royal urns are closed drawings until the
   Commons photos are cleared (closed urns only). The Halin "graveyard" photo and any jawbone image are rejected.
7. **"802" is a bookmark, not a link.** Line 22 asks the viewer to keep 802 in mind; a small "802" chip sits under the
   logo from scene 23 to scene 85, and the versus card (86–87) closes it with "A coincidence of *dates*, not a link"
   (OPINION).
8. **Sri Lanka has no outline in the flat map data.** Every map that needs Sri Lanka (75–77) is a `world` map, which has
   it. The flat neighbour set (Bangladesh, Cambodia, China, India, Laos, Malaysia, Myanmar, Thailand, Vietnam) is used only
   for Southeast Asia (19–23, 47).
9. **Caption certainty follows FACTCHECK §4a word for word.** "probably Payama or Payagyi", "probably the Bebe temple",
   "probably at Halin", "(site unconfirmed)". The monastery model is "Museum display: the monastic complex at Oeintaung,
   Beikthano": never labelled KKG2, and the museum is not named.

---

## 2. Design system for this episode

### 2.1 Two visual worlds

- **The evidence world** (dark ink panels, the owner's photos, maps, diagrams, quote cards): everything that is a record or
  a measurement. Fredoka source lines, evidence rail at the top.
- **The drawn world** (cream paper, doodle line): stick figures, the musicians, the drawings of things nobody photographed
  (moats in use, salt springs, white cloth, the reliquary). Always labelled **Illustration**, never aged, never mixed into
  a photo.

### 2.2 Theme "pyu" (new, G1; fallback "triangle")

| Meaning | Colour | Used for |
|---|---|---|
| Accent · the Pyu cities | `#E3B04B` PYU gold | city dots, highlighted words, "802", the bars |
| Water | `#6FC3DF` | the Irrawaddy, tanks, canals, moats, Andaman Sea label |
| Brick | `#C8643B` | city walls in the diagram |
| Field | `#9DBF6A` | farmland rings, the network links between cities |
| India | `#E58FB0` rose | India fill, India arrows (Buddhism, Sanskrit, Pali, writing) |
| China / Tang | `#8FA3D9` | China fill, Chang'an |
| Nanzhao | `#F08A3C` amber | Nanzhao marker after "raiders", the raid routes |
| Bagan | `#B9A3E8` lavender | Bagan's dot, its later kingdom halo, the merged dots |
| Angkor / Khmer | `#5FB3A1` | Angkor marker, Cambodia fill |
| Other early centres | `#A7B3BF` | Óc Eo, Dvāravatī, Sri Lanka |
| Modern reference | `#8C98A4` grey | Pyay, today's neighbours, "one empire?", unknowns |
| "No" | `#E5484D` red | only the "not one empire" stamp |
| Myanmar on world maps | `#C9A66B` sand | the country fill on every world map |

Fixed meanings: **gold = Pyu, always dots**; **lavender = Bagan**; **amber = Nanzhao**. A Pyu dot never turns another
colour except in 105, where the gold dots become lavender (the merge).

### 2.3 Evidence on screen (`"evidence_style": "rail"`)

The tag and its source line sit in the top rail (y 34–90), clear of the logo and the subtitles. Each fact's tag appears
within 1 s of the fact. Sources name organisation or author and year; no research-row codes (A04, C12…) on screen. Quote
cards carry the speaker and year under the quote, Fredoka. The map credit is in every map's source line: "Map: RBS ·
borders: Natural Earth (today's borders)".

### 2.4 Safe zones

| Zone | 16:9 (1920×1080) | 9:16 (1080×1920) |
|---|---|---|
| Logo (keep clear) | x > 1740, y < 160 | x > 900, y < 180 |
| 802 bookmark | chip at x 1772, y 176 (under the logo) | not used |
| Titles | x 64–1300, y 80–330 | hook header y 100–200; titles y 210–520 |
| Action zone | y 160–740 | y 520–1140 |
| Watermark (keep readable) | centre x 770–1150, y 350–730 | centre |
| Caption chip | x 64, y 668 | y 1138 |
| Subtitles | y 770–1060 | English about y 1250; Burmese from y 1282 |

Owner photos are contained; their caption chip sits at y 668. On `o_stones_shed` the photo sits high (`pos "50% 10%"`) so
**Thiha the Traveller's watermark (bottom-right of the photo) stays visible above the subtitle band.**

### 2.5 Motion and transitions

- Something moves every 2–3 s: pushes of 3–6% on photos, cue-timed chips, map draw-ons, camera flights.
- No still image longer than 5 s without a new element.
- Transitions: cut inside a chapter; fade between chapters; **paper fold** into and out of doodle scenes (G13);
  **cut to black** for the reveal (72).
- Map draw-ons: rivers draw from source to sea; routes travel at walking speed (1.2–2.0 s); city dots pop in north to
  south (Halin, Beikthano, Sri Ksetra).

---

## 3. Sound design

**One original bed, orchestral mystery** (owner's direction: "cinematic, atmospheric, mysterious, orchestral"). New
`music.py` style `"orchestral"` (G11): low strings (cello and bass drone in D minor), a slow 5-note harp motif (D–F–A–G–E),
soft timpani swells on chapter cards, no percussion loop. Fallback today: `"sorrow"` (piano and bowed strings). Level
−30 LUFS for the bed, ducked under the voice (about −27 dB under speech).

| Section | Scenes | Bed |
|---|---|---|
| Cold open and promise | 1–8 | drone + harp motif once; motif rises on "Lost? Or *changed*?" |
| Ch 1 · A forgotten world | 9–23 | strings open out on the locator flight; wind on the dry zone |
| Ch 2 · Cities before their time | 24–39 | harp ostinato, light |
| Ch 3 · How did they live? | 40–54 | warmer: pizzicato over the drone |
| Ch 4 · Religion and civilization | 55–68 | sustained choir-like pad (synth strings), bells far back |
| Ch 5 · Connections | 69–88 | the reveal (held note, silence, bell); then a brighter harp for the journey to Chang'an (82–85) |
| Ch 6 · What happened | 89–113 | music out at 88 and 90; returns quietly at 92; resolves on the motif at 109; outro full |

**Silences**
- S1: after 4 ("really lost") 1.0 s; the drone holds, harp stops.
- S2: 68 `pause: 1.5` on "? km²".
- S3: 72 `pause: 2.0` after the attribution, with one bell.
- `music_out` on 88 (Nanzhao turns amber) and 90 (832, the captives): no music under the raid.
- S4: 109 `pause: 1.0` after "almost forgotten".

**Effects (G11, at about −30 dB, synthesised):** paper on doodle scenes (82–84, Short 1); wind on the dry-zone flight
(12, 40); a soft trowel scrape on the excavation (26); a stone tap on each pillar face (103); one bell on the reveal (72)
and on "1113" (102); a low hum under the urn grid (52). No battle sounds anywhere.

---

## 4. The documentary, scene by scene (16:9)

### Cold open · 0:00–0:32 · the global question (no Pyu term on screen until 5)

| # · time | Purpose | Type → function | Layout and items (entry on the beat) | Evidence on screen | Transition · sound |
|---|---|---|---|---|---|
| 1 · 0:00–0:10 | Hook in words at 0 s | `reel`, 1 shot `o_collage_br` (contained, `auto 66%`, push 1.00→1.06) | Title Lilita 76 at 0 s: "Long *before* the famous temples?" Caption chip: "Bawbawgyi stupa, Sri Ksetra. About 46 m high; Pyu period" (+ photographer when supplied) | none (a question) | open from black · drone, harp motif |
| 2 · 0:10–0:17 | What they built | `reel`, 4 shots | `o_brick_curve` at 0; `art/moat_tank` on “Moats” (**Illustration**); `o_monastery_model` on “Monasteries”; `o_collage_tl` on “brick towers”. Right side: `art/height_46m` (a schematic: stupa outline beside a 10-storey block) on “taller than”, note "schematic · our arithmetic" | ESTIMATE; "Height: c. 46 m (Sri Ksetra site records) · our arithmetic: 10 storeys ≈ 30–35 m" | cuts on each noun · harp plucks |
| 3 · 0:17–0:20 | A language nobody fully reads | `story` big "A *silent* language" (fallback). With `c_rubbing_pyu` cleared: `reel`, crop on the Pyu rubbing | ESTABLISHED; "Blagden 1911 · Miyake 2021" | cut |
| 4 · 0:20–0:26 | The question | `reel` `o_heritage_stone` (full height, `auto 100%`) | "Lost? Or *changed*?" Lilita 110 on “really lost” | none | **S1: 1.0 s silence** |
| 5 · 0:26–0:32 | The central question | `story` big "Flourish · Connect · *Transform*" | three chips on “flourish”, “connect”, “something new” | none | fade |

### Promise · 0:32–0:55

| # · time | Purpose | Type | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 6 · 0:32–0:42 | What's ahead | `story` big "What's *ahead*" + icons | `icon_3dots` + chip "3 cities" (“three of its cities”); `icon_journey` + "1 journey" (“follow its musicians”); `icon_pillar` + "4 languages" (“four languages”) | none | cut · plucks |
| 7 · 0:42–0:47 | Plant the measurement | `story` value "? km²" | `art/tape` (a surveyor's tape unrolling) on “measure” | none | cut |
| 8 · 0:47–0:55 | The tease quote | `story` quote, Fredoka 90 | "“…the end of their *people*”" · "a ninth-century Chinese text, in translation · the full source in Chapter 6" | none | fade |

### Chapter 1 · A Forgotten World · 0:55–2:31 · the locator sequence (map L, map N, map R)

| # · time | Purpose | Type → function | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 9 · 0:55–0:57 | Chapter card on the world | `world`, whole globe, Myanmar sand | Kicker "Chapter 1", title "A Forgotten *World*" | none | fade · timpani swell |
| 10–12 · 0:57–1:16 | Locator: Southeast Asia → Myanmar → river → dry zone | `terrain` (ep14 relief), **group 10–12**, camera keys on “Myanmar, also”, “between India”, line 11, line 12 | Chip "Southeast Asia · today's borders" (“Southeast Asia”). Label "Myanmar (Burma)" (“Myanmar, also”). India rose and China periwinkle fills (“between India”); Thailand grey; labels India, China, Thailand on their words. 11: the Irrawaddy draws north→south (“runs the Irrawaddy”), label "Irrawaddy River"; "Andaman Sea" (“Andaman Sea”). 12: camera tilts to 30°, the dry-zone halo (sand, r 170 km) on “dry zone”, label "the dry zone", chip "hot · dry · little rain" (“hot, dry”), note "approximate, not a boundary" | ESTABLISHED; "Map: RBS · borders: Natural Earth (today's borders)" → "rivers: Natural Earth · elevation: AWS Terrain Tiles" → "UNESCO 2014" | continuous flight · wind |
| 13–15 · 1:16–1:35 | Network, not empire | `map` (flat, Irrawaddy, dry zone), **group 13–15** | 13: three gold dots pop north→south on “the Pyu”, title "The *Pyu*", note "about 2,000 years ago · walled cities". 14: title "Not *one* empire"; grey halo "one empire?" (“one empire”), red stamp "not one empire" (“not one empire”), both gone at line 15. 15: title "A network of *city-states*"; dashed field-green links Halin–Beikthano–Sri Ksetra (“network”); green farmland rings (“their farmland”); note "each city ruled itself and its farmland"; inset `art/greece_inset` (Athens and Sparta as two dots) on “ancient Greece”, note "for comparison · not to scale" | ESTABLISHED; "Hudson 2018 · UNESCO 2014" → "UNESCO 2014 (‘Pyu Kingdoms’, plural) · Aung-Thwin 2005" | cut · harp |
| 16 · 1:35–1:42 | World Heritage | `reel` `o_heritage_stone` (crop on the stone) | Title "Myanmar's *first* World Heritage site" (“first World Heritage”); chip "2014 · Halin · Beikthano · Sri Ksetra" (“three of them”); chip "UNESCO: the United Nations' cultural agency" (“cultural agency”) | ESTABLISHED; "UNESCO World Heritage Committee, 22 June 2014" | cut |
| 17 · 1:42–1:50 | UNESCO's dates, quoted | `story` quote (Fredoka 70) | "“the Pyu Kingdoms … flourished for over *1,000* years between 200 BC and AD 900”" · UNESCO 2014; note "BCE / CE = before / after year 1 (BC / AD)" (“two hundred B.C.E.”) | ATTRIBUTED; "UNESCO, Pyu Ancient Cities, 2014" | cut |
| 18 · 1:50–1:59 | Radiocarbon is more careful | `story` big "Working by the early centuries *CE*" + timeline art | `tl_dashed` (200 BCE–1 CE, dashed) on “Radiocarbon”, DISPUTED tag "c. 200 BCE: UNESCO's start date"; `tl_solid` (1st c. CE onward) on “already working”, chip "radiocarbon: from the 1st century CE" | ESTABLISHED; "Hudson 2018 · UNESCO 2014" | fade |
| 19–23 · 1:59–2:31 | Southeast Asia's other early centres; plant 802 | `map` (flat, Southeast Asia), **group 19–23**; Cambodia teal, Vietnam grey-blue | Gold Pyu dots at 0. 19: title "Not *alone*"; Óc Eo marker "a port of Funan" (“trading port”); chip "southern Vietnam · active by the 1st–2nd century CE". 20: "Among the *earliest*", note "not the only ones". 21: "And *Angkor*?"; Angkor marker (“And Angkor”); chip "802 CE · conventional start of the Khmer empire" (“eight hundred and two”). 22: "802" Lilita 150 gold (“Keep that year”), then it shrinks to the bookmark (G5). 23: "What were they *like*?" | ESTABLISHED; "Manguin · Yamagata: Óc Eo" → "Hudson 2018 · Manguin" → "Higham · Coedès (the 802 convention)" | cut · harp motif on "802" |

### Chapter 2 · Cities Before Their Time · 2:31–3:59 (terrain stops at each city; owner's photos)

| # · time | Purpose | Type | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 24 · 2:31–2:33 | Chapter card, fly to Halin | `terrain`, camera to Halin (“at Halin”) | Kicker "Chapter 2", title "Cities Before Their *Time*"; labels "Halin", "Mu valley" | none | fade · timpani |
| 25 · 2:33–2:39 | Salt | `reel` `art/salt_spring` (**Illustration**: a steaming spring, salt pans, no people's faces) | chips "salty hot springs" (“salty hot springs”), "salt → wealth? (archaeologists think)" (“salt helped”) | ATTRIBUTED; "Hudson 2005" | cut |
| 26 · 2:39–2:46 | New science | `reel` `o_excavation` | "*94* new dates" Lilita 110 (“ninety-four”); chip "French archaeological mission · 2017–2020" (“French”) | ESTABLISHED; "Pryce et al., *Antiquity*, 2024" | cut · trowel |
| 27 · 2:46–2:53 | 4,000 years | `story` value "c. 4,000 years" | label "of people at Halin", small "from the Stone Age to about 1,000 years ago"; `tl_halin` bar (“four thousand”) | ESTABLISHED; "Pryce et al. 2024" | cut |
| 28 · 2:53–3:00 | Standing stones | `reel` `o_stones_shed` (`auto 66%`, `pos 50% 10%`) | chip "an older tradition of standing stones (archaeologists)" (“older tradition”). Caption: "Standing stones under a shelter, probably at Halin · Photo: Thiha the Traveller". **Watermark visible; no date** | ATTRIBUTED; "Becker, *Myanmar Times*, 2014" | cut |
| 29 · 3:00–3:05 | Fly south to Beikthano | `terrain`, camera on “Beikthano” | labels "Halin" (small), "Beikthano", "“Vishnu City”" (“Vishnu City”) | ESTABLISHED; "Aung Thaw 1968" | flight |
| 30 · 3:05–3:08 | Excavation | `reel` `o_brick_field`, `o_brick_rows` on “oldest” | chip "first systematic dig: 1959 – early 1960s" (“excavated”). Captions "(site unconfirmed)" | ATTRIBUTED; "Aung Thaw 1968 · Moore 2004" | cut |
| 31 · 3:08–3:16 | The hall of urns | `reel` `art/hall_urns` (**Illustration**, simplified plan, urns closed) | "c. 1st–4th century *CE*" (“radiocarbon”); note "simplified plan · urns closed" | ESTABLISHED; "Aung Thaw 1968, via Moore 2004" | cut |
| 32 · 3:16–3:22 | A monastery like India's | `reel` `o_monastery_model` (+ `c_kg2` plan on “a plan like”, when cleared) | inset `art/india_nagarjunakonda` (small India map, dot at Nagarjunakonda) on “south-east India”, caption "Nagarjunakonda, south-east India · Map: RBS" | ESTABLISHED; "Moore 2004 (‘resemblance … in the form of the monastic building’)" | cut |
| 33 · 3:22–3:27 | Fly to Sri Ksetra | `terrain`, camera on “Sri Ksetra” | labels "Beikthano", "Sri Ksetra"; grey "Pyay (modern town)"; chip "the largest of the three" (“largest”) | ESTABLISHED; "Moore 2004 · Aung-Thwin 2005" | flight |
| 34 · 3:27–3:31 | The name | `reel` `o_heritage_stone` | "Śrī Kṣetra = ‘Field of *Glory*’" (“Field of Glory”); chip "Sanskrit, an ancient language of India" (“ancient language”) | ESTABLISHED; "Htin Aung 1967 · the site's World Heritage marker" | cut |
| 35 · 3:31–3:36 | Almost round, curved gates | `view` bg `art/sk_base` + `sk_p2_walls` (map S, walls only) | Title "An almost *round* city"; `art/three_shapes` (two rough rectangles and a near-circle, unlabelled scale) on “almost round”, note "Halin and Beikthano: roughly rectangular · Sri Ksetra: almost round"; `art/gate_inturned` (or `c_rahatha_gate` when cleared) on “gates curve” | ESTABLISHED; "UNESCO nomination · Moore 2004 · Phases after Stargardt & Amable…" | cut |
| 36 · 3:36–3:41 | Stupa | `reel` `o_behance_stupa` (`auto 56%`) | "*Stupa*" Lilita 96 (“great stupas”); chip "a solid Buddhist monument built to hold sacred relics" | ESTABLISHED; "Moore 2004 · Aung-Thwin 2005" | cut |
| 37 · 3:41–3:49 | 46 m, 1,500 years | `reel` `o_collage_br` | chips "c. 46 m" (“forty-six metres”), "c. 1,500 years (estimate)" (“by most estimates”) | ESTIMATE; "Moore 2004 · Sri Ksetra site records" | cut |
| 38 · 3:49–3:53 | Inside the walls? | `reel` `art/sk_plan` (push 1.0→1.25 into the centre), `o_ruins_dry` on “inside them” | none | none | cut |
| 39 · 3:53–3:59 | Hold the question | `story` value "? km²" | `tape` (out on “measure it”); chip "Hold that question" | none | fade · harp motif |

### Chapter 3 · How Did They Live? · 3:59–5:39

| # · time | Purpose | Type | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 40 · 3:59–4:03 | Chapter card: dry land | `reel` `art/dry_earth` (**Illustration**: cracked earth, a far line of palms) | Kicker "Chapter 3", "How Did They *Live*?"; chip "the dry zone: little rain" (“rain is scarce”) | ESTABLISHED; "UNESCO 2014" | fade · wind |
| 41 · 4:03–4:08 | Catch the rain | `story` big "Catch the *rain*" | icons + chips: tanks (“tanks”), canals (“canals”), moats (“moats”), in water blue | ESTABLISHED; "UNESCO 2014 · Stargardt 2012" | cut |
| 42–44 · 4:08–4:30 | **Sri Ksetra grows (map S)** | `view` bg `sk_base`, layers, **group 42–44** | Title "Sri Ksetra *grows*"; note "a Cambridge reconstruction, simplified"; `phase_strip` (4 dated ticks) on “four phases”. 42→43: Phase 1 chip "c. 3rd–1st century BCE" (line 43), `sk_p1` on “small settlement”, note "settlement · iron working · two tanks". 43: Phase 2 chip "c. 1st–5th century CE", `sk_p2` on “walls and moats”, note "walls · moats · gateways · palace · a huge east tank". 44: Phase 3 chip "c. 6th–8th century CE", `sk_p3` on “later, fields”, note "fields inside the walls". **No area figure yet** (note "no area shown yet") | ATTRIBUTED; "Phases after Stargardt & Amable, University of Cambridge · diagram: RBS (simplified, not their figure)" | layers fade in · harp |
| 45 · 4:30–4:37 | Water still used | `view` bg `sk_plan` + `sk_water` (glow) on “canals and tanks” (or `c_pond` when cleared) | chip "UNESCO, 2014: some ancient canals and tanks still used for farming" (“still in use”); note "diagram: RBS" | ESTABLISHED; "UNESCO 2014" | cut |
| 46 · 4:37–4:46 | Iron, beads, coins | `reel` `art/coin_rising_sun` (**Illustration**) or `c_coins` | chips "iron", "beads of semi-precious stones", "silver coins" on their words; ring on the sun symbol (“rising sun”) | ESTABLISHED; "UNESCO 2014 · Moore 2004 · Gutman 1978" | cut |
| 47 · 4:46–4:52 | Coins across the region | `map` (flat SE Asia), 4 white find-area dots | kicker "Rising-sun coins", heading "Found across the region"; caption "find areas, approximate · no arrows: who made them first is debated"; DISPUTED tag "who made them first" (“still debated”) | DISPUTED; "Cooler 2002 · Cribb 1981" | cut |
| 48 · 4:52–4:59 | Finger-marked bricks | `reel` `art/brick_fingers` (**Illustration**), `o_brick_circle` on “pressed in” | chip "finger lines, pressed into soft clay" (“fingers”) | ESTABLISHED; "Moore 2004, pp. 1–3" | cut |
| 49 · 4:59–5:07 | Moore's memory | `story` quote (70) | "“the immediate and intimate *memory* obtained when the middle fingers are placed in the imprints of a finger-marked brick”" · Elizabeth Moore, archaeologist, 2004 | ATTRIBUTED; "Moore 2004, p. 3" | cut |
| 50 · 5:07–5:16 | White cloth | `reel` `art/white_cloth` (**Illustration**: figures from behind, cotton cloth) | chip "a Chinese account, in translation"; note "Fan Chuo, *Man Shu*, c. 863 · trans. G.H. Luce" | ATTRIBUTED; "Fan Chuo… (via Moore 2004)" | cut |
| 51 · 5:16–5:23 | Urns | `reel` `art/urn_closed` (**Illustration**) or `c_urn_suriya` (closed) | chips "pottery urns" (“urns of pottery”), "stone urns, for royalty" (“for royalty”) | ESTABLISHED; "Stargardt 1990 · Moore 2004" | cut |
| 52 · 5:23–5:28 | 464 | `story` value "464" (calm) | label "urns in one excavated cemetery at Sri Ksetra"; `urn_grid` (464 small closed-urn icons) | ESTABLISHED; "State Party report to UNESCO" | cut · low hum |
| 53 · 5:28–5:34 | Royal names | `reel` `urn_closed` or `c_urn_hari` (closed) | chips "four royal stone urns · found 1911" (“found in”), "names such as Hari Vikrama" (“Hari Vikrama”) | ESTABLISHED; "Blagden 1917 · Moore 2012" | cut |
| 54 · 5:34–5:39 | Four things | `story` big "Water · Iron · Trade · *Faith*" | four icons on their words; three fade on “last of these”; note "outlived the cities" (“outlive”) | none | fade |

### Chapter 4 · Religion and Civilization · 5:39–7:20

| # · time | Purpose | Type | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 55 · 5:39–5:44 | Chapter card | `reel` `o_collage_tl` | Kicker "Chapter 4", "Religion and *Civilization*"; chip "Buddhism: by c. 4th century CE" (“fourth century”) | ESTABLISHED; "Moore 2004 · Stargardt et al. 2015" | fade · pad |
| 56 · 5:44–5:50 | Early date | `story` value "before the 5th century CE" | label "evidence of Indian religions at Sri Ksetra", small "Cambridge excavations" | ATTRIBUTED; "Stargardt et al., *Antiquity*, 2015" | cut |
| 57 · 5:50–5:56 | Foothold | `story` quote (90) | "“first permanent *foothold* in Southeast Asia”" · UNESCO criterion (ii), 2014 | ATTRIBUTED; "UNESCO 2014" | cut |
| 58 · 5:56–6:04 | Hindu gods too | `story` big "Hindu gods *too*", small "sculptures of Vishnu found at Sri Ksetra" (or `c_vishnu`) | none | ESTABLISHED; "Aung-Thwin 2005 · site literature" | cut |
| 59 · 6:04–6:09 | Khin Ba | `view` `sk_plan` + `sk_khinba` marker (“relic chamber”) | Title "A relic chamber"; "1926–27" gold Lilita 120 (“nineteen twenty-six”); note "the Khin Ba mound · diagram: RBS" | ESTABLISHED; "Archaeological Survey of Burma, 1926–27" | cut |
| 60 · 6:09–6:16 | Reliquary, gold leaves | `reel` `art/reliquary_leaves` (**Illustration**) | chips "a great silver reliquary", "a book of gold leaves · Pali texts"; note "simplified drawing, not a record of the objects" | ESTABLISHED; "ASB 1926–27 · Stargardt 1995" | cut |
| 61 · 6:16–6:25 | Pali | `story` big "*Pali*" | small "the ancient Indian language of the Theravada scriptures, still used in Myanmar"; chip "Theravada = the main form of Buddhism in Myanmar" | ESTABLISHED; "Moore 2004 · Galloway 2010" (**Fact-check: confirm**) | cut |
| 62 · 6:25–6:35 | Date debate | `versus` (no VS, grey heads) | "Some scholars: *5th–6th* century" / "Others: *later*"; question "Either way: among the oldest surviving *Pali* texts" (“Either way”) | DISPUTED; "Stargardt 1995 · others" | cut |
| 63 · 6:35–6:42 | In London | `story` big "Now in *London*" (+ `c_goldplates` when cleared) | small "gold plates with Pali verses, from Maunggun near Sri Ksetra · British Library, Or.5340" | ESTABLISHED; "British Library, Or.5340/A–B" | cut |
| 64 · 6:42–6:50 | No taking of life | `story` quote (80) | "“Within the city there is absolutely no taking of *life*.”" · Fan Chuo, c. 863, trans. Luce | ATTRIBUTED | cut |
| 65 · 6:50–6:56 | Outsider's picture; walls | `view` `sk_plan` + `sk_walls_glow` (“thick walls”) | OPINION tag "one outsider's picture, in translation" (“one outsider”); "Walls *2–5 m* thick"; note "Pyu walls in general · diagram: RBS" | ESTABLISHED; "Moore 2004, p. 3" | cut |
| 66 · 6:56–7:05 | Forerunners of Bagan | `reel` `o_small_stupa`, `o_collage_tl` on “solid stupas” | `art/bagan_temple` (**Illustration**, line drawing) right on “temples of Bagan”; chip "forerunners? (historians)" | ATTRIBUTED; "Aung-Thwin 2005" | cut |
| 67 · 7:05–7:12 | Bagan introduced | `map` (flat), gold dots named + lavender Bagan dot (“Bagan is”) | kicker "From the 11th century", heading "Bagan", caption "the kingdom famous today for its thousands of temples" | ESTABLISHED; "Aung-Thwin 2005 · Map: RBS" | cut |
| 68 · 7:12–7:20 | How big? | `view` `sk_base` + `sk_p3`, then `sk_p4` (“water, wealth”) | Title "How *big*?"; chip "latest phase · c. 9th century CE"; `tape` (“how big”); "? km²" gold Lilita 150 (“greatest city”) | source line "Phases after Stargardt & Amable…" | **S2: pause 1.5** · held note |

### Chapter 5 · Connections Beyond Myanmar · 7:20–9:37 · the reveal (§9.1), map T, map C

| # · time | Purpose | Type | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 69–72 · 7:20–7:44 | **The reveal** | `view` bg `art/compare_base`, **group 69–72** | 69: kicker "Chapter 5", "Connections Beyond *Myanmar*"; `sk_circuit` (the walls as one outline), `sk_tape` on “measuring”. 70: "c. *15–19* km²" Lilita 110 (“fifteen”), note "depending on the survey". 71: one lavender square on “walled city of Bagan”, note "the walled city of Bagan · same scale"; ten squares tile in 0.18 s apart on “ten times”, "× 10+" gold; small note "Bagan's walled city drawn as a square of the same area (≈ 1.2 km²)". 72: black overlay at line 72 start; "The largest city *before Angkor*?" Lilita 84 and "according to the Cambridge archaeologist who led the excavations" Fredoka 52 (“according to”), **same visual weight**; note "J. Stargardt et al., University of Cambridge · *Antiquity*, 2015" | 70 ESTIMATE; 71 ESTABLISHED "Moore 2004 (Bagan: 104 ha) · Aung-Thwin 2005 (140 ha)"; 72 ATTRIBUTED | **S3: pause 2.0, bell** |
| 73 · 7:44–7:52 | Other Pyu cities | `bars` | Title "Far *smaller*", kicker "Walled areas of Pyu cities measured so far"; Sri Ksetra (lowest) 1,477 "1,477–1,857 ha"; Halin (highest) "208–664 ha · figures differ"; Beikthano "c. 292 ha"; Maingmaw "c. 222 ha", all gold; callout "No full ranking of the region's early cities exists" (“No one has ranked”); note "Sri Ksetra at its lowest figure, the others at their highest" | ESTABLISHED; "Moore 2004, table (after Aung Myint 1998) · Aung-Thwin 2005 · Myanmar Times 2014" | cut |
| 74 · 7:52–7:59 | Long before Angkor | `reel` `o_collage_br`, `o_terrace_steps` on “already stood” | "Long *before*" Lilita 110 | ESTABLISHED; "Hudson 2018 · Higham" | fade |
| 75–77 · 7:59–8:17 | Trade and ideas (map T) | `world`, focus 74–114°E, 3–36°N; India rose, China periwinkle, Sri Lanka grey-blue, Myanmar sand; **group 75–77** | 75: arcs from Sri Ksetra to Andhra (rose), Sri Lanka, Dvāravatī, Óc Eo (grey-blue), 0.4 s apart (“where it stood”); Yunnan marker (“and China”); note "links shown by finds and shared forms · directions only". 76: "An overland *route*"; Manipur → Halin → Yunnan arcs (“overland”). 77: "From *India*"; chips "Buddhism", "Sanskrit · Pali", "new ways of writing" on their words, with rose arcs into Beikthano and Sri Ksetra | 75 OPINION; 76–77 ESTABLISHED (**Fact-check: the Sri Lanka, Dvāravatī and Óc Eo labels, rows R06, R07, C02, C11**) | cut |
| 78 · 8:17–8:25 | A script from India | `story` big "A script from *India*", small "descended from Brahmi writing" (or `c_alphabet`) | chip "royal names: Vikrama · Varman" (“Indian-style names”) | ESTABLISHED; "Blagden 1911 · Aung-Thwin 2005" | cut |
| 79 · 8:25–8:30 | Not copies | `story` quote (70) (+ `c_bronze` beside it when cleared) | "“…would rarely confuse a Pyu, Mon or Dvāravatī image with an *Indian* image”" · Charlotte Galloway, 2010 | ATTRIBUTED; "Galloway 2010, pp. 72–73" | cut |
| 80 · 8:30–8:39 | China knew them | `story` big "China knew the *Pyu*" | chips "late 4th century: first Chinese mention", "Xuanzang (c. 648) · Yijing (c. 675+)", note "they knew Sri Ksetra by name; neither visited" | ESTABLISHED; "Galloway 2010 (after Sun Laichen 1997) · Coedès 1968" | cut |
| 81 · 8:39–8:47 | 802, Chang'an | `world` (map C) | kicker "Early 802", "To *Chang'an*"; marker "Chang'an (today Xi'an)" (“Chang'an”); chip "the capital of Tang China"; the corner "802" lights gold (“eight hundred and two”) | ESTABLISHED; "New Tang History (1060), via Twitchett & Christie 1959" | cut · harp |
| 82–84 · 8:47–9:01 | **The musicians** | `stick` doodle, **group 82–84**, scene **Illustration** | Title "*35* musicians"; 35 gold stick figures walk on in 5 rows (“thirty-five”); chip "led by a royal envoy" (“royal envoy”); chip "12 songs · Buddhist themes · an Indian language" (“twelve songs”); `art/harp` right (“arched harps”), note "an arched harp (drawing, not a copy of a Pyu instrument)" | ESTABLISHED; "New Tang History, via Twitchett & Christie 1959" | **paper fold** in · paper, footsteps |
| 85 · 9:01–9:13 | The distance | `world` (map C) | white straight arc (“straight line”); gold route Sri Ksetra → Nanzhao → Chang'an (“through Nanzhao”); "*2,000+* km"; note "about 2,200 km in a straight line"; ATTRIBUTED tag "Chinese records say: through Nanzhao"; note "route approximate" | ESTABLISHED; "Map: RBS (distance) · Moore 2004 (via Nanzhao)" | paper fold out |
| 86–87 · 9:13–9:31 | 802, twice | `versus` (no VS), **group** | "802 · Chang'an: Pyu musicians at the *Tang* court" / "802 · Angkor: conventional start of the *Khmer* empire"; cards dim (“not connected”); question "A coincidence of *dates*, not a link" | 86 ESTABLISHED; 87 OPINION "our juxtaposition, not a cause" | bookmark leaves · fade |
| 88 · 9:31–9:37 | Nanzhao turns | `map` (flat, wider), Nanzhao grey → amber (“send raiders”) | kicker "Thirty years later", heading "A kingdom turns" | ESTABLISHED; "Fan Chuo… (via Moore 2004)" | **music out** |

### Chapter 6 · What Happened to the Pyu? · 9:37–12:27

| # · time | Purpose | Type | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 89–91 · 9:37–9:55 | The raids | `terrain`, **group 89–91** | Kicker "Chapter 6", "What Happened to the *Pyu*?"; label Nanzhao amber; dashed amber routes Nanzhao → Halin and → Beikthano (“raids into”), chip "750s–760s · raids begin (Chinese records)". 90: chip "832 · more than 3,000 people taken"; a plain white line from the Pyu area toward Zhedong (“carried off”); **no figures, no fire**. 91: "Halin ?" (“Perhaps Halin”), "Sri Ksetra ?" (“still debated”), DISPUTED tag "which city?" | 89 ATTRIBUTED; 90 ESTABLISHED (**music out**); 91 DISPUTED "Luce (Halin) · Wheatley (a southern city)" | fade |
| 92 · 9:55–10:02 | c. 863 | `story` value "c. 863" | label "a Chinese official: the captives' descendants still in exile in Yunnan" | ATTRIBUTED | music returns softly |
| 93–94 · 10:02–10:10 | The quote, and its limit | `story` quote (90), **group** | "“Such is the end of their *people*.”" · Fan Chuo, c. 863, trans. Luce; note "“their people” = the captives and their descendants" (“For those captives”); "Not the Pyu *world*" (“not for the Pyu”) | 93 ATTRIBUTED; 94 ESTABLISHED "Moore 2004 · Pryce et al. 2024" | cut |
| 95–97 · 10:10–10:32 | Still lived in | `map` (flat), named gold dots, **group 95–97** | kicker "After 832", heading "Still lived in"; chips "Halin: lived in long after the raid", "Sri Ksetra: later buildings and donations", "Bagan: lived in c. 650–830 (radiocarbon)" with the lavender Bagan dot (“living at Bagan”). `c_hanlin` beside it when cleared | ESTABLISHED / ATTRIBUTED (96, Moore 2004) / ESTABLISHED (97, Hudson et al. 2001) | cut |
| 98 · 10:32–10:40 | When did Burmese speakers arrive? | `versus` (no VS, grey) | "Mainstream view: moved in during the *9th* century" (Luce and others) / "Alternative view: may have been there *earlier*" (Aung-Thwin · Htin Aung) | DISPUTED | cut |
| 99–100 · 10:40–10:55 | Bagan inherits | `map` (flat), **group** | kicker "1044", heading "Anawrahta"; lavender halo "Bagan's kingdom (approx.)" (“built a kingdom”), note "approximate, not a boundary"; Pyu cities stay gold dots; green farmland rings (“farmland”); chips "Pyu farmland and irrigation, reused", "Pyu histories and legends, adopted" | 99 ESTABLISHED; 100 ATTRIBUTED | cut |
| 101 · 10:55–11:05 | Tircul | `story` big "*Tircul*", small "= Pyu (probably their own name)" | chip "c. 1102 · a Bagan king's inscription names Pyu dancers"; note "the same inscription also mentions Burmese and Mon dancing" | ESTABLISHED; "Kyanzittha's palace inscription, c. 1102" | cut |
| 102 · 11:05–11:11 | 1113 | `reel` `art/pillar` (**Illustration**) or `c_myazedi` | "1113" gold 150 (“eleven thirteen”) + bell; note "ME 474 = 1112/13"; chip "a stone in four languages" | ESTABLISHED; "Coedès · Myazedi inscription (UNESCO Memory of the World, 2015)" | cut · bell |
| 103 · 11:11–11:18 | Four faces | `reel` `art/pillar_faces` (**Illustration**, blank faces) or the four `c_face_*` photos (all four needed) | chips "Burmese", "Pali", "Mon", "Pyu" (gold, larger) on their words, each with a stone tap; note "Mon: another people of the region, with their own language"; chip "in memory of King Kyansittha" | ESTABLISHED; "Myazedi inscription, 1113 (Coedès; Blagden)" | cut · 4 taps |
| 104 · 11:18–11:29 | The key | `reel` `pillar` or `c_rubbing_pyu` | "*Pyu*" Lilita 130; chips "found in the 1880s", "the key to reading Pyu", "still only partly understood" | ESTABLISHED; "Forchhammer 1886–87 · Blagden 1911 · Miyake 2021" | cut |
| 105 · 11:29–11:36 | Merged | `map` (flat), lavender halo at 0 | gold dots fade, lavender dots in their places (“merged”); kicker "By the 13th century", heading "Merged, not vanished", caption "the dots change colour; they do not disappear" | ATTRIBUTED; "Myint-U 2006 · Galloway 2010" | cut |
| 106 · 11:36–11:39 | Lost? | `story` big "*Lost*?" 160 | "Not quite." (“Not quite”) | none | cut |
| 107 · 11:39–11:49 | The calendar | `story` value "22 March 638" | label "the start of the calendar Myanmar still uses"; `calendar_page` (**art**, a typeset page); ATTRIBUTED tag "scholars credit the Pyu with starting it" | ESTABLISHED; "Luce · Than Tun · Frasch 2024" | cut |
| 108 · 11:49–11:53 | The year now | `story` value "ME 1388" | label "the Myanmar year, by that count", small "until Myanmar New Year, mid-April 2027" (**re-check if published after April 2027**) | ESTABLISHED | cut |
| 109 · 11:53–12:00 | Absorbed, renamed | `reel` `o_collage_br` | "Absorbed" (“absorbed”), "Renamed" (“renamed”), "*Almost* forgotten" (“almost forgotten”), stacked | OPINION "our reading of the evidence in this film" | **S4: pause 1.0** · motif resolves |
| 110 · 12:00–12:07 | Lost to whom | `world`, globe, one gold dot | "“Lost”?" (“lost”); note "they become part of someone else's story" | OPINION | cut |
| 111 · 12:07–12:13 | The question | `story` big "Lost to *whom*?" | none | OPINION | cut |
| 112 · 12:13–12:21 | Comment prompt | `story` big "Which “lost” civilization changed its *name*?" | chip "Tell us in the comments" | none | cut |
| 113 · 12:21–12:27 | End card | `endcard`, slots (G14) | kicker "Watch next on Research Based Story"; video slot "No Surnames Since *Bagan*" (episode 8); playlist "Myanmar's Overlooked History"; CTA "The kingdom that inherited the Pyu world" | none | full motif to the end |

---

## 5. The maps (all drawn by RBS)

| Map | Scenes | Kind | Content | Credit line |
|---|---|---|---|---|
| **L · Locator** | 10–12, 24, 29, 33; S1-2, S2-2, S3-4 | `terrain` (ep14 relief, z8) | Southeast Asia → Myanmar → the Irrawaddy to the Andaman Sea → dry zone (approximate halo, r 170 km) → each city | "Map: RBS · borders: Natural Earth (today's borders) · rivers: Natural Earth · elevation: AWS Terrain Tiles" |
| **N · The network** | 13–15, 67, 95–97, 99–100, 105; S2-6, S3-3; carousel 2 | `map` (flat) | Three gold dots (Halin, Beikthano, Sri Ksetra) on the Irrawaddy; dashed green links; farmland rings; "one empire?" crossed out (14); Bagan lavender; the merge (105) | "Map: RBS · borders and rivers: Natural Earth" |
| **R · The region** | 19–23, 47; S3-2, S3-3 | `map` (flat, neighbours) | Óc Eo (Funan), Angkor, Pyu dots; coin find areas (no arrows) | "Map: RBS" + the facts' sources |
| **T · Trade and ideas** | 75–77 | `world` (hex) | Arcs to Andhra, Sri Lanka, Dvāravatī, Óc Eo, Yunnan; overland Manipur → Halin → Yunnan; India arrows. "directions only" | "Map: RBS · links: Aung-Thwin 2005, Moore 2004" |
| **C · To Chang'an** | 81, 85; S1-1, S1-3, S1-4 | `world` (hex) | Sri Ksetra → Nanzhao → Chang'an (route approximate), straight line about 2,200 km | "Map: RBS (distance) · route: Chinese records via Moore 2004" |
| **Z · Nanzhao** | 88, 89–91 | `map` then `terrain` | Nanzhao amber; dashed raid routes; the captives' line to Zhedong; "?" on Halin and Sri Ksetra | "Map: RBS · Chinese records (Fan Chuo)" |
| **W · World** | 9, 110 | `world` | globe, Myanmar sand; one gold dot | "Map: RBS" |
| **S · Sri Ksetra site diagram (original)** | 35, 38, 42–45, 59, 65, 68, 69–72; S3-5–S3-8; carousel 4 | layered SVGs on a `view` (G2) | see below | "Phases after Stargardt & Amable, University of Cambridge · diagram: RBS (simplified, not their figure)" + ATTRIBUTED |

**Map S, layer by layer** (one viewBox, 1000×1000, 0–4 km scale; all layers placed in the same box: 16:9 x 1080, y 110,
w 640, clear of the logo corner; 9:16 x 240, y 520, w 600; Short 3's comparison x 30, y 600, w 500). Built from RESEARCH part C's *feature list and compass relations only*. **Scale:** the viewBox spans 5.5 km (about 182 units/km); the wall circuit is about 4.6 km across (about 840 units, 16.7 km², "outline simplified; 15–19 km² depending on survey"); `bagan_square` is 1.1 km a side (200 units = 0.2 of the box, ≈ 1.2 km²), which is why `story.py` draws it at 0.2 × the box width.

| Layer | Content (our symbols) |
|---|---|
| `sk_base` | parchment-free ink ground; Myinbhahu Hills as soft contour hatching to the south-west; drainage arrows to the north-east; scale bar 0–4 km; north arrow |
| `sk_p1` | Phase 1 (c. 3rd–1st c. BCE): a small nucleus blob; an anvil icon to the north-west (iron working); two small water blocks (North and South tanks); a short earth-wall arc; burial-terrace ticks to the south-east |
| `sk_p2` / `sk_p2_walls` | Phase 2 (c. 1st–5th c. CE): the near-circular wall (brick) with gate gaps; a moat ring (water); a palace square at the centre; the East Tank enlarged; dots for Payagyi (NW), Payama (NE), Khin Ba and Mathegya (S), Yahanda (SW), Bawbawgyi (S, outside the wall). `sk_p2_walls` = wall and moat only |
| `sk_p3` | Phase 3 (c. 6th–8th c. CE): the Great East Tank; field hatching (green) inside the walls; more monument dots |
| `sk_p4` | Phase 4 (c. 9th c. CE): East Tank paled. **No new walls drawn** (RESEARCH's east-wall line is "our reading") |
| `sk_water`, `sk_walls_glow`, `sk_khinba` | water glow; wall glow; a ringed Khin Ba dot |
| `sk_plan` | composite (p3 state) for re-use as a background |
| `sk_circuit`, `sk_tape` | the wall line alone (for the reveal); a tape across the diameter with "about 4–5 km" |
| `sk_palace`, `sk_monuments`, `sk_tanks`, `sk_canals`, `sk_fields` | separate layers for Short 3 (S3-6) |

### 5.1 Locator table (approximate, from standard gazetteers; Fact-check confirms)

| Place | Lon, lat | Shown as |
|---|---|---|
| Sri Ksetra | 95.29, 18.80 | gold dot |
| Pyay (modern) | 95.22, 18.82 | grey label only |
| Beikthano | 95.38, 20.00 | gold dot |
| Halin | 95.80, 22.47 (RESEARCH: 22°28′N 95°48′E) | gold dot |
| Bagan | 94.86, 21.17 | lavender dot |
| Dry zone (centre of halo) | 95.45, 21.0, r 170 km | sand halo "approximate" |
| Andaman Sea label | 95.6, 14.4 | water label |
| Óc Eo | 105.15, 10.25 | grey-blue dot |
| Angkor | 103.87, 13.41 | teal dot |
| Dvāravatī (Nakhon Pathom) | 100.06, 13.82 | grey-blue dot |
| Rising-sun coin areas | Thailand 99.93, 14.37; Cambodia 104.98, 10.99; Vietnam = Óc Eo | white dots |
| Andhra (India) | 80.0, 16.5 | rose dot |
| Sri Lanka (Anuradhapura) | 80.40, 8.31 | grey-blue dot |
| Manipur (Imphal) | 93.94, 24.82 | route point |
| Nanzhao (Dali) | 100.23, 25.61 | grey → amber |
| Zhedong area (Kunming) | 102.71, 25.04 | end of the captives' line |
| Chang'an (Xi'an) | 108.94, 34.26 | periwinkle dot |

Pyay → Xi'an is about 2,190 km great-circle, which supports "about 2,200 km in a straight line" and the spoken "more than
two thousand kilometres".

---

## 6. Typography

One family everywhere: **Lilita One** for titles (3–6 words, one `*highlighted*` word in PYU gold), **Fredoka** for labels,
chips, quotes and sources, **Caveat** for handwritten notes on doodle scenes only, **Noto Sans Myanmar** for Burmese.
Titles at least 64 px on 16:9 (96+ for one-word cards), 84+ on 9:16. Dates and numbers in Lilita gold when they are the
point of the scene ("802", "1113", "464"). Diacritics kept where the script has them: Śrī Kṣetra (34 only), Dvāravatī,
Óc Eo; elsewhere "Sri Ksetra".

### 6.1 Chapter cards (one design, six times)

Kicker "Chapter n" (Fredoka 30, gold), title Lilita 72 with one highlighted word, shrinking to the top-left at 1.6 s.

1. A Forgotten *World* (9, world)
2. Cities Before Their *Time* (24, terrain)
3. How Did They *Live*? (40, dry earth)
4. Religion and *Civilization* (55, `o_collage_tl`)
5. Connections Beyond *Myanmar* (69, the reveal board)
6. What Happened to the *Pyu*? (89, terrain)

---

## 7. Photographs and archival images

### 7.1 Used: the owner's crops (`images/o_<key>.jpg`; captions FACTCHECK §4a, word for word)

| Key | Size | Caption on screen | Used in | Display |
|---|---|---|---|---|
| `o_collage_br` | 581×386 | "Bawbawgyi stupa, Sri Ksetra. About 46 m high; Pyu period" | 1, 37, 74, 109; Short 3 #1; thumbnail C | contained `auto 66%`, push ≤ 1.06 |
| `o_collage_tl` | 581×386 | "A great Pyu-period stupa at Sri Ksetra (probably Payama or Payagyi)" | 2 (shot 4), 55, 66 (shot 2) | contained `auto 66%` |
| `o_behance_stupa` | 1170×584 | same as collage_tl | 36; Short 1 #7; thumbnail A; key art; carousel 1 | contained `auto 56%` |
| `o_small_stupa` | 1170×780 | "Early brick shrine at Sri Ksetra, probably the Bebe temple" | 66; thumbnail B | `auto 74%` |
| `o_monastery_model` | 1170×780 | "Museum display: the monastic complex at Oeintaung, Beikthano" | 2 (shot 3), 32 | `auto 74%` |
| `o_stones_shed` | 1170×780 | "Standing stones under a shelter, probably at Halin · Photo: Thiha the Traveller" (no date) | 28 | `auto 66%`, `pos 50% 10%`; **watermark visible** |
| `o_heritage_stone` | 1170×2532 | "World Heritage marker, Sri Ksetra" | 4, 16, 34; carousel 8 | 4: full height; 16, 34: crop `auto 240%` |
| `o_brick_curve` | 1170×878 | "Excavated brick walls (site unconfirmed)" | 2 (shot 1) | `auto 82%` |
| `o_excavation` | 1170×878 | "An archaeological trench exposing an old brick wall (site unconfirmed)" | 26 | `auto 82%` |
| `o_brick_field`, `o_brick_rows` | 1170×780 | "Excavated brick foundations (site unconfirmed)" | 30 | `auto 74%` |
| `o_brick_circle` | 1170×780 | same | 48 (shot 2) | `auto 74%` |
| `o_ruins_dry` | 1170×778 | "Terraced brick monument (site unconfirmed)" | 38 (shot 2) | `auto 74%` |
| `o_terrace_steps` | 1170×780 | same | 74 (shot 2) | `auto 74%` |

**Not used:** `o_collage_tr` (Buddha reliefs, site unconfirmed) and `o_collage_bl` (vaulted interior, site and date
unconfirmed): nothing in the script needs them. **Never on screen:** `tripadvisor_stupas`, `stargardt_maps` (not in
`images/`).

**Credits:** only `stones_shed` has a known photographer. The owner must supply the other photographers' credits
(FACTCHECK §6.2) before the final render; `story.py` adds "· Photo: <name>" automatically from `OCREDIT` or
`images/credits.json` (`o_<key>.short`). Thumbnails and the carousel show "[owner to supply]" until then, which fails the
frame check on purpose.

### 7.2 Needs licence check (gated in `story.py` by `LICENSED`; fallback in brackets)

All from RESEARCH's Commons list; FACTCHECK §4b could not re-read the licences (HTTP 429). Production: open each Commons
page, confirm licence and author, download full resolution to `images/c_<key>.jpg` with `python3 -I`, log in
`images/credits.json`, then add the key to `LICENSED`.

| Key | Commons file | Author / licence (as RESEARCH lists, unverified) | Scene (fallback) |
|---|---|---|---|
| `c_rubbing_pyu` | Rubbing of Pyu inscription on Myazedi pillar A.jpg | unknown / CC BY 4.0 | 3, 104 (typography; pillar drawing) |
| `c_pond` | 20160810 Sri Ksetra 9216.jpg | Jakub Hałun / CC BY-SA 4.0 | 45 (diagram water glow) |
| `c_coins` | Pyu silver coins displaying in the musium of Beikthano.jpg | Yarzaryeni / CC0 | 46 (coin drawing) |
| `c_urn_suriya`, `c_urn_hari` | Burial urn of King Suriya / Hari Vikrama.jpg | Ninjastrikers / CC BY-SA 4.0 | 51, 53 (closed-urn drawing). **Closed urns only** |
| `c_rahatha_gate` | Rahatha Gate.jpg | Ninjastrikers / CC BY-SA 4.0 | 35 (gate drawing) |
| `c_kg2` | Pyu kg2.png | Udimu / CC BY-SA 3.0 | 32 (none; the model photo alone) |
| `c_vishnu` | Statue of Vishnu and Lakshmi.jpg | Es7864 / CC BY-SA 4.0 | 58 (typography) |
| `c_relief` | Stone bas-relief of stupa.jpg | Es7864 / CC BY-SA 4.0 | 59 (none) |
| `c_goldplates` | TipitakaGoldPlates.jpg | British Library / public domain | 63 (typography) |
| `c_alphabet` | Pyu Alphabets.jpg | Ninjastrikers / CC BY-SA 4.0 | 78 (typography) |
| `c_bronze` | Myanmar, bodhisattva maitreya seduto, periodo pyu…jpg | Sailko / CC BY 3.0 | 79 (quote alone) |
| `c_hanlin` | HanLin.jpg | Ko Ko Chit Chit / CC BY-SA 4.0 | 95–97 (map alone) |
| `c_myazedi` | Myazedi pillar A.jpg | James Miles / CC BY 4.0 | 102; Short 2 #1 (pillar drawing) |
| `c_face_burmese/pali/mon/pyu` | Myazedi-Inscription-*.JPG | Hybernator / public domain | 103 (blank-face drawing; all four or none) |
| (thumbnail upgrade) | 20160810 Sri Ksetra 9252.jpg | Jakub Hałun / CC BY-SA 4.0 | thumbnail C |

### 7.3 Rejected

- "Graveyard at Hanlin…" (skeletons) and any jawbone or burial-remains image: content rule.
- Any open urn showing contents.
- Any aged, sepia or "scratched" treatment of drawings.
- `tripadvisor_stupas`, `stargardt_maps`: owner's decision; the Cambridge figures are never shown or traced (finding 1).

---

## 8. Illustrations (drawn by RBS; no AI images; each labelled "Illustration")

Doodle line on cream or ink line on the dark panel; flat colours from §2.2; no faces (figures from behind or as stick
figures); no grain, no sepia.

| Art file | Scene | Content and limits |
|---|---|---|
| `moat_tank` | 2 | a wall, a moat and a tank with water, morning light; no people |
| `height_46m` | 2 | schematic (not an illustration): stupa outline beside a 10-storey block, both to scale; note "schematic · our arithmetic" |
| `salt_spring` | 25 | steaming spring, white salt crust, clay pans |
| `hall_urns` | 31 | simplified hall plan with rows of **closed** urns |
| `dry_earth` | 40 | cracked earth, palms on the horizon |
| `coin_rising_sun` | 46 | a generic rising-sun coin face (sun and rays only; **no script**) |
| `brick_fingers` | 48 | a brick with three finger lines, a hand outline above it (no face) |
| `white_cloth` | 50 | three figures from behind in plain white cotton; no faces |
| `urn_closed`, `urn_grid` | 51, 53; 52 | a closed stone urn with a lid; 464 tiny closed-urn icons |
| `reliquary_leaves` | 60; carousel 5 | a cylindrical silver reliquary and a stack of blank gold leaves; note "simplified drawing, not a record of the objects" |
| `bagan_temple` | 66 | a generic Bagan-style temple silhouette (line drawing) |
| musicians (`stick`) | 82–84; Short 1 #5 | 35 / 18 stick figures in gold; no instruments in hand (G9) |
| `harp` | 82–84; Short 1 #6 | a generic arched harp; note "not a copy of a Pyu instrument" |
| `bronzes` | Short 1 #7 | five small silhouettes of musicians and a dancer; note "silhouettes, not the actual figures" |
| `pillar`, `pillar_faces` | 102–104; Short 2 | a four-sided pillar, faces **blank**; language names are typeset chips |
| `calendar_page` | 107 | a typeset page "ME 0 · 22 March 638 CE"; no Burmese script imitation |

Graphics (not illustrations; no label): `tape`, `icon_*`, `greece_inset`, `three_shapes`, `gate_inturned`, `tl_*`,
`phase_strip`, `india_nagarjunakonda`, `compare_base`, `bagan_square`, `network_card`, `compare_card`, the `sk_*` layers.

---

## 9. Numbers

| On screen | Scene | Spoken | Source | Tag |
|---|---|---|---|---|
| c. 46 m | 2, 37 | "forty-six metres" | site records; Moore 2004 | ESTIMATE |
| 2014 | 16 | "twenty fourteen" | UNESCO decision 38 COM 8B.28 | ESTABLISHED |
| 200 BCE – 900 CE | 17 | quoted | UNESCO 2014 | ATTRIBUTED |
| 94 dates | 26 | "ninety-four" | Pryce et al. 2024 | ESTABLISHED |
| c. 4,000 years | 27 | "four thousand" | Pryce et al. 2024 | ESTABLISHED |
| c. 1,500 years | 37 | estimate | Moore 2004 | ESTIMATE |
| 464 urns | 52 | "four hundred and sixty-four" | State Party report | ESTABLISHED |
| c. 15–19 km² | 70; S3-7 | "fifteen to nineteen square kilometres" | Aung Myint 1998 (1,477 ha); Cambridge (~1,857 ha) | ESTIMATE |
| × 10+ | 71; S3-8 | "more than ten times" | Bagan 104 ha (Moore) / 140 ha (Aung-Thwin): 1,477 / 140 = 10.6 | ESTABLISHED |
| bars | 73; S3-10 | — | Moore table; Aung-Thwin; Myanmar Times | ESTABLISHED |
| 35 musicians, 12 songs | 82–84 | — | New Tang History | ESTABLISHED |
| 2,000+ km / about 2,200 km | 85; S1-3 | "more than two thousand kilometres" | our great-circle measure | ESTABLISHED |
| 832 · 3,000+ | 90 | — | Fan Chuo | ESTABLISHED |
| 22 March 638 · ME 1388 | 107–108 | — | Frasch 2024; calendar | ESTABLISHED |

### 9.1 The reveal, frame by frame (scenes 69–72, about 7:20–7:44)

1. **69, 0 s:** chapter card; the Sri Ksetra wall line (`sk_circuit`) on the right at 0.3 s; a tape unrolls across it on
   "measuring". No number on screen.
2. **70, "fifteen":** "c. *15–19* km²" Lilita 110 left; "depending on the survey" under it; ESTIMATE in the rail.
3. **71, "walled city of Bagan":** one lavender square, drawn **to the same scale** as the circle (about 1.2 km²; side = 0.2 × the
   diagram box width: 128 px in 16:9, 100 px in 9:16), with "the walled city of Bagan · same scale".
4. **71, "ten times":** nine more squares tile in, 0.18 s apart (2 rows of 5), then "× 10+" in gold; the honest note
   "Bagan's walled city drawn as a square of the same area (≈ 1.2 km²)". The squares are side by side, **not packed
   inside the circle** (ten squares cannot be packed inside it, and pretending would mislead).
5. **72, line start:** cut to black (overlay `black`, 0.6 s fade). Held note.
6. **72, +0.3 s:** "The largest city *before Angkor*?" Lilita 84.
7. **72, "according to" +0.4 s:** "according to the Cambridge archaeologist who led the excavations" Fredoka 52, the same
   visual weight as the claim (it is never small print); "J. Stargardt et al., University of Cambridge · *Antiquity*,
   2015"; ATTRIBUTED in the rail.
8. **pause 2.0 s**, one bell. Then 73's bars.

---

## 10. Platform pieces

### 10.0 One shared design

Thumbnail A, the key art and carousel slide 1 share one design: the same stupa photo (`o_behance_stupa`) on the dark ink
panel, the same title "Before *Angkor*…" in Lilita with "Angkor" in PYU gold, the RBS mark, and a credit line. The topic
is recognisable on every platform.

### 10.1 YouTube thumbnail (1280×720, 2–4 words, a real credited photo; bottom-right kept clear)

| Variant | Photo | Text | Notes |
|---|---|---|---|
| **A** (owner's) | `o_behance_stupa` (1170×584 → 1.09× at 1280 wide) | "Before / *Angkor*…" 150 px, left | ancient city + mystery: the ellipsis is the question; credit line small bottom-left |
| **B** | `o_small_stupa` (1.09×) | "Who built / *this*?" 140 px, right | the question |
| **C** | `o_collage_br` (2.2×, soft) | "*Lost*, or / renamed?" 132 px | upgrade to `20160810 Sri Ksetra 9252.jpg` (Hałun, CC BY-SA 4.0) once cleared |

A low-resolution photo should sit in a band (`photo_band`, G8) rather than full-bleed; until G8 exists, C is soft.

### 10.2 The 3 Shorts (vertical 1080×1920, 45–75 s), folder `episodes/shorts-12-pyu-cities/`

Each Short has words on screen in the first 2 s (the hook title at 0 s), a visual change every 1–2 s, and a locator
(Southeast Asia → Myanmar) before any Myanmar-only term. `story.py` exports `SHORT1`, `SHORT2`, `SHORT3` and `SHORTS`
(id, title, hook).

**Short 1 · "The Orchestra That Crossed Asia" (about 71 s)**

| Line | Visual | Evidence |
|---|---|---|
| S1-1 | world: gold arc Sri Ksetra → Chang'an; "*35* musicians · 802" at 0 s | none |
| S1-2 | terrain locator: Southeast Asia chip, Myanmar, India, China; "a Pyu city" | ESTABLISHED |
| S1-3 | world: Chang'an; "the capital of Tang China"; "*2,000+* km", "in a straight line" | ESTABLISHED |
| S1-4 | world: route via Nanzhao; "Chinese records say"; "route approximate" | ATTRIBUTED |
| S1-5 | stick: 18 musicians; chip "Buddhist themes · an Indian language"; title "*12* songs" | ESTABLISHED · Illustration |
| S1-6 | harp drawing; chip "arched harps" | ESTABLISHED · Illustration |
| S1-7 | `o_behance_stupa` → `bronzes` silhouettes; "5 small bronze figures" | ESTABLISHED · Illustration (shot 2) |
| S1-8 | "Pyu *or* Mon performers?" "one scholar's idea (G.H. Luce) · not proven" | OPINION |
| S1-9 | versus "802 · Chang'an" / "802 · Angkor" | ESTABLISHED |
| S1-10 | "A coincidence of *dates*", "not a link" | OPINION |
| S1-11 | "A song *1,200* years old" + "Full story on RBS" | none |

**Short 2 · "The Stone That Speaks Four Languages" (about 73 s)**

| Line | Visual | Evidence |
|---|---|---|
| S2-1 | pillar (drawing or `c_myazedi`); "1 stone · *4* languages" at 0 s | none |
| S2-2 | terrain: Southeast Asia → Myanmar → Bagan; "famous for its thousands of temples" | ESTABLISHED |
| S2-3 | pillar faces; "1113"; Burmese / Pali / Mon / Pyu chips | ESTABLISHED · Illustration |
| S2-4 | pillar; "in memory of King Kyansittha" | ESTABLISHED |
| S2-5 | faces; "found in the 1880s"; "Burmese ✓ · Pali ✓ · Pyu ?" | ESTABLISHED |
| S2-6 | network map: gold dots, dashed links | ESTABLISHED |
| S2-7 | "A translation *key*"; "from 1911: C.O. Blagden starts reading Pyu" | ESTABLISHED |
| S2-8 | "tå · hni · *ho*" = 1 · 2 · 3 (Luce) | ATTRIBUTED |
| S2-9 | "Still only *partly* understood" | ESTABLISHED |
| S2-10 | "2015 · UNESCO Memory of the World Register" | ESTABLISHED |
| S2-11 | "Which language would *you* save?" | none |

**Short 3 · "The City Before Angkor" (about 74 s; post after the documentary, it gives away the reveal)**

| Line | Visual | Evidence |
|---|---|---|
| S3-1 | `o_collage_br`; "Before *Angkor*?" at 0 s | none |
| S3-2 | SE Asia map, Angkor teal; "802 · conventional start" | ESTABLISHED |
| S3-3 | + Pyu dots and links; "Southeast Asia" chip; "Centuries earlier" | ESTABLISHED |
| S3-4 | terrain to Sri Ksetra; the Irrawaddy draws | ESTABLISHED |
| S3-5 | diagram walls; gate; "Almost *round*" | ESTABLISHED |
| S3-6 | diagram layers: palace, monuments, tanks, canals, fields, on their words | ATTRIBUTED |
| S3-7 | circuit + tape; "c. *15–19* km²" | ESTIMATE |
| S3-8 | circle left (w 500); 10 Bagan squares in a 2×5 column to its right, same scale; "× 10+" | ESTABLISHED |
| S3-9 | "The largest city *before Angkor*?" + the attribution at the same weight; pause 0.8 | ATTRIBUTED |
| S3-10 | bars (3 cities, rows from y 480) | ESTABLISHED |
| S3-11 | "Centuries before *802*", "radiocarbon dates" | ESTABLISHED |
| S3-12 | "Remembered, or *forgotten*?" | none |

### 10.3 Instagram carousel: 8 slides, 1080×1350 (texts from SCRIPT-DRAFT; `stills.py` layouts)

| # | Layout | Content |
|---|---|---|
| 1 | cover | `o_behance_stupa`; "Before *Angkor*…"; "The ancient cities history almost forgot." (shared design) |
| 2 | map | map N: three gold dots, Irrawaddy, dry zone; "Three cities, one *dry plain*" |
| 3 | fact | `network_card` (three dots, dashed links, "not one empire"); "A network, not an *empire*" · ATTRIBUTED |
| 4 | fact | `compare_card` (circle + 10 squares, same scale); "The city *before Angkor*" · ESTIMATE, the claim attributed |
| 5 | fact | `reliquary_leaves` (Illustration); "Scripture in *gold*" · the date disputed |
| 6 | timeline | early centuries CE · 638 · 802 · 832 · 1113 |
| 7 | sources | nine sources + the map S credit |
| 8 | end | `o_heritage_stone`; "Lost, or *renamed*?" + save / share / watch |

Every slide carries the RBS mark; slides 1 and 8 carry photo credits.

---

## 11. Pipeline gaps to build (Production or Engine)

`story.py` builds once `art/` exists. Without the gaps below it uses the fallbacks listed in its `SIMPLIFIED` list.
Ordered by value.

| # | Gap | Spec |
|---|---|---|
| G1 | **Theme "pyu"** | Copy `THEMES["triangle"]` in `scenes.py`; accent `#E3B04B`; colour keys from §2.2 (`water`, `brick`, `field`, `india`, `china`, `nanzhao`, `bagan`, `angkor`, `other`, `grey`, `red`) |
| G2 | **Site-diagram layers (map S)** | Draw `art/sk_*.svg` (§5 table) in one 1000×1000 viewBox from RESEARCH part C's text only. Optional: a `draw_on: true` option for `img` overlays (stroke-dashoffset animation) so the walls draw themselves |
| G3 | **Art files** | all of §8 plus the graphics (`tape`, icons, `greece_inset`, `three_shapes`, `gate_inturned`, `tl_*`, `phase_strip`, `india_nagarjunakonda`, `compare_base`, `bagan_square`, `network_card`, `compare_card`). 57 SVG files; the validator's ART list is the checklist |
| G4 | **Commons licence pass** | §7.2: re-read each licence, download, log in `credits.json`, add to `LICENSED` |
| G5 | **802 bookmark flight** | in 22, the "802" text shrinks and flies into the corner chip (x 1772, y 176); today a plain chip appears on 23–85 |
| G6 | **Contained photo pan** | reel shots with `fit` + `pan: [a, b]` inside the contained frame (slow lateral drift for the owner crops), never beyond 1:1 |
| G7 | **Cut from black on scene 1** | `first_trans: "black"`: the hook title is visible at frame 0 with no fade |
| G8 | **Stills `photo_band`** | `key_art`/thumbnail/cover option: a low-resolution photo shown at native size in a band over the ink panel, title beside it, so nothing is upscaled past 1.2× |
| G9 | **Stick props** | `harp` (arched harp), `drum` reuse, a `lute`; man accessory `instrument` so the 35 musicians carry instruments |
| G10 | **World-map vertical framing** | `world` scenes in 9:16 (Short 1 #1, #3, #4) with the focus box fitted to the action zone y 520–1140 |
| G11 | **Music "orchestral" + effects** | `music.compose_orchestral`: cello/bass drone, a 5-note harp motif, timpani swells, sections per §3 with 2 s crossfades; `sfx.py`: paper, wind, footsteps, trowel, stone tap, bell, hum at −30 dB |
| G12 | **River draw direction** | check the Irrawaddy draws north → south (source to sea) in `terrain` and `map`; reverse the coordinate order if not |
| G13 | **Paper fold transition** | as episode 15/16: cream `#FBF5EA` fade with the paper sound into and out of 82–84 and Short 1 #5 |
| G14 | **End-card slots** | as episode 16: framed areas for YouTube's video and playlist elements (113) |
| G15 | **Bars in 9:16** | check `bars` with `rows_top` 480 and `evidence_pos: "top"` in Short 3 #10; long display strings ("1,477–1,857 ha") must fit |
| G16 | **Shorts folder** | `episodes/shorts-12-pyu-cities/make_episode.py` importing `SHORT1–3` from this `story.py` (pattern of `shorts-11-golden-triangle`) |

Required non-code files: `art/` (G2, G3); `images/credits.json` with the owner's photographer credits; the `c_*.jpg` files
after G4.

---

## 12. Frame checklist for Production

Check on the `--fast` render first, then the full render.

**Brand and safe zones**
- [ ] Logo top-right on every frame; nothing at x > 1740, y < 160 except the 802 chip at y 176 (23–85).
- [ ] Centre watermark readable on every frame; no title over it for more than 2 s.
- [ ] No overlay in the subtitle band (16:9 y > 760; 9:16 y 1230–1700). English and Burmese never collide.
- [ ] Burmese: still, broken at `|`; **ဟန်လင်း for Halin**; Nanzhao, Chang'an, Angkor, Tang, Tircul, Brahmi, Hari Vikrama in
      Latin letters.

**The owner's photos**
- [ ] Every owner photo is contained over its blurred fill, never full-bleed; the collage crops never look softer than
      about 2× (1, 2, 37, 55, 66, 74, 109; Short 3 #1).
- [ ] Captions exactly as §7.1 (FACTCHECK §4a), including "probably" and "(site unconfirmed)".
- [ ] 28: **Thiha the Traveller's watermark visible**; caption "· Photo: Thiha the Traveller"; no date.
- [ ] 32 and 2: the model caption never says KKG2 and never names the museum.
- [ ] No "[owner to supply]" left in any caption, thumbnail or slide on the final render.
- [ ] `o_collage_tr`, `o_collage_bl`, tripadvisor and Cambridge images appear nowhere.

**Evidence and truth**
- [ ] Every fact's tag and source line appear within 1 s of the fact.
- [ ] 42–44, 68, 35, S3-5/6: the map S credit "Phases after Stargardt & Amable, University of Cambridge · diagram: RBS
      (simplified, not their figure)" and ATTRIBUTED are visible; the diagram looks like ours (circle, blocks, dots), not
      like their figure.
- [ ] The Pyu are always dots: 13–15, 67, 95–100, 105; never a shaded Pyu kingdom, never "capital".
- [ ] 14: "one empire?" is grey and crossed by "not one empire".
- [ ] 72: the claim and "according to the Cambridge archaeologist…" are on screen together at comparable size.
- [ ] 71: the note "Bagan's walled city drawn as a square of the same area" is readable; squares beside the circle.
- [ ] 73: Sri Ksetra at its lowest figure, the others at their highest; "figures differ" on Halin.
- [ ] 85, S1-4: "Chinese records say" and "route approximate" visible.
- [ ] 86–87: "A coincidence of *dates*, not a link"; the bookmark disappears after 85.
- [ ] 108: "until Myanmar New Year, mid-April 2027".

**Safety**
- [ ] Urns closed everywhere (31, 51–53); no remains, no skeletons.
- [ ] 89–91: no figures, fire or violence; the captives are a line on a map; music out on 88 and 90.
- [ ] Every drawing in §8 carries "Illustration" for its whole time on screen; no sepia, grain or scratches.
- [ ] No invented Pyu, Chinese or Burmese script on the pillar, coin or calendar drawings.

**Shorts and stills**
- [ ] Each Short: words on screen at 0 s; a locator before any Myanmar-only term; 45–75 s; voice no faster than 1.13.
- [ ] Short 3 posted after the documentary.
- [ ] Thumbnails A/B/C: 2–4 words, readable at 160 px wide, bottom-right clear, credit present.
- [ ] Carousel: 8 slides, same type and layout, RBS mark on each; slide 1 matches thumbnail A.

---

## 13. Decisions for the owner

1. **Photographer credits** for the owner's crops other than stones_shed (blocks the final render).
2. **Map S approach:** an original RBS diagram credited "Phases after Stargardt & Amable", instead of a redraw of their
   figures (finding 1). If the owner wants a closer likeness, written permission from the authors is the safe route.
3. **Thumbnail C photo:** keep `o_collage_br` (soft) or wait for the Hałun photo's licence check.
4. **Commons files:** approve the licence pass (§7.2); until then the fallbacks are used and the film is complete without
   them.
5. **Short 3 timing:** post after the documentary (it gives away the reveal).
