# Visual plan: THE GOLDEN TRIANGLE (episode 16)

Creative Director agent (`rbs-creative-director`) · 27 Dec 2026 · stage 6 of the Blueprint workflow.

**Inputs:** `docs/BLUEPRINT.md`, `docs/BRAND.md`, `docs/FORMAT.md`, `docs/ENGINE.md`, `analytics/LEARNINGS.md`,
`SCRIPT-DRAFT.md` (English approved by the owner, 27 Dec 2026, with the 15 script-stage fact-check fixes of commit 5a7cc88; 95 scenes, 3 Shorts, 8-slide carousel), `RESEARCH.md`
("Visual sources" and the facts table), `FACTCHECK.md` (research stage; §4 safety, §5 image licences), `lines.py`, and
the pipeline: `pipeline/PACKAGE.md`, `scenes.py`, `motion.py`, `stick.py`, `bars.py`, `overlays.py`, `evidence.py`,
`stills.py`, `relief.py`, `build.py`. Model: `episodes/15-price-of-green/VISUALS.md` and its `story.py`.

**Status: PLAN**, matched to the fact-checked script (commit 5a7cc88: scenes 5, 18, 64, 65, 67, 70, 76, 83, 89 and Short 3
lines 5–6 changed; all on-screen text below follows the new wording). The plan is still written **by beat, not by exact words**: every entry cue names the beat and an anchor word. If the fact-check changes an
anchor word, the build stops with "Cue … phrase not found" (a safe failure); Production moves the cue to the new word.

**Owner decisions applied:** Khun Sa, Lo Hsing Han and Kuomintang stay in Latin letters in the Burmese subtitles;
Siam = ဆီယမ်; Golden Triangle = ရွှေတြိဂံ. The owner's 8 screenshots are **reference only** and appear nowhere on screen.

| | |
|---|---|
| Documentary scenes planned | **95** (scenes 1–95), 16:9. `story.py`: **83 scene entries** (some maps and charts carry 2–4 narration lines so they keep moving without a fade) |
| Runtime | about 13:13 at voice speed 1.0; **plan for voice speed 1.10–1.13: about 11:42–12:00**, inside the owner's 10–13 min range. Times below are the script's speed-1.0 estimates (multiply by about 0.88); Production re-times every cue from `timing.json` |
| Shorts | 3 (vertical), built from a separate folder `episodes/shorts-11-golden-triangle/` |
| Stills | YouTube thumbnail + 2 variants (1280×720); 8 carousel slides (1080×1350) |
| Photos and archival images | **11 from the brief's list** (all FACTCHECK §5 ✅) + **3 more FACTCHECK §5 ✅ files** (owner to confirm, §13) |
| Our own maps | 9 map systems (§5), all drawn by RBS from Natural Earth borders and AWS terrain; UNODC data redrawn with "Data: UNODC" |
| Drawn illustrations | 7, each with a burned-in "Illustration" label. **No AI reconstructions** |
| Pipeline gaps | 16, each with a short spec (§11). `story.py` builds today with fallbacks (its `SIMPLIFIED` list) |

---

## How to read this plan

- **Times** are the script draft's start times (2.5 words/s, speed 1.0). At the planned voice speed of 1.10–1.13, multiply by
  about 0.88–0.91. All entries are cued to words, so nothing in this plan depends on the speed.
- **Entry cues** are written as *beat* (“anchor”): the item enters when the narrator reaches that beat, on the anchor
  word. In `story.py` they are `"@anchor"` cues, or `"@#k"` (the start of the scene's k-th line), which survive any
  rewording.
- **Group** means several narration lines share one scene, so a map or chart keeps moving across them with no fade.
- **Type → function**: the pipeline scene type and its function, e.g. `terrain` → `motion.scene_terrain`.
- Evidence tags are BLUEPRINT §5's: ESTABLISHED, DISPUTED, OPINION, ESTIMATE, ATTRIBUTED (all exist in
  `evidence.TAGS`). LEGEND and RECONSTRUCTION are not needed: nothing is re-enacted. Drawn scenes carry
  `"reconstruction": "illustration"`, which burns in **Illustration** for the whole time on screen.

---

## 1. Findings that change the draft's visual notes (for Storytelling, Fact-checking and the owner)

None changes a spoken claim. They change captions, crops and image choices.

1. **The Air America cap belongs to 1960s Laos only.** The 1951 airlift to the Nationalists was flown by another
   CIA-owned airline (Civil Air Transport, RESEARCH C). Scene 7's draft puts the cap on "a secret airlift". I keep it
   there, but its caption says "Air America, the CIA's airline in Laos, 1960s", and the cap **never** appears with the
   1951 airlift (scenes 30, 38, Short 2). The 1951 airlift is a map only.
2. **The "opium weights" photo is not from the museum the narration means.** Scene 3 says tourists come "for a museum
   about a drug" (the Hall of Opium at Sop Ruak, G09). The weights photo is from the Mekong Basin Civilization Museum,
   Chiang Rai. The caption names the real museum, and the narration's museum is named only as type: "Hall of Opium ·
   opened 2003". No caption implies the weights are in the Hall of Opium.
3. **No poppy photo anywhere.** The approved list has no poppy image, and every candidate needs a licence check or
   is rejected (latex harvesting). Scene 14's "whole dried capsule" becomes a labelled drawing (I3). Scene 5's
   "poppy fields spreading" is a terrain map of the hills with Shan State lighting up in the opium colour, labelled
   "Map: RBS · Data: UNODC 2026" (the field locations are not drawn, because we have not read UNODC's map).
4. **No US Army Map Service sheet as a base (scene 27).** The Kengtung sheet is public domain but not in FACTCHECK §5,
   so it is "needs licence check". The 1950 retreat is drawn on our own relief map instead (§5, map K).
5. **Scene 76's "two blocks" must be visibly unscaled.** The narration now says "far bigger" (no quotation). A small
   "formal economy" block beside a much larger "methamphetamine business" block is fine only with the note "schematic ·
   not to scale" (no source gives a ratio). Until the blocks exist (G16), the scene is a type card "Bigger than the
   *economy*".
6. **Scene 79's "production lines 2021–2025" are cut to the one pair we can source.** RESEARCH has Myanmar's figures
   for 2021–2026 but Afghanistan's only for 2023 (about 330 t), 2025 (296 t, FACTCHECK §1) and 2026 (about 1,466 t). A
   line chart would need invented points. Scene 79 shows the 2023 pair (1,080 t against about 330 t) and a bracket
   "ranked largest 2023–2025". Research can add the missing Afghanistan years later; then the chart can return.
7. **Scene 94's jade side is a map, not the ep15 vase.** The vase photo (CC0) was licence-checked for episode 15, not in
   this episode's FACTCHECK. A Myanmar map with Kachin State in ep15's jade green and Shan State in opium is clearer
   anyway (north versus east). Owner may approve the vase (§13).
8. **Maejantai 02 may show people.** FACTCHECK §4 lists 02 among the "faceless" frames; RESEARCH says 02 shows people.
   Production looks at the full-resolution file and crops to the coffee only; if a face is still readable, scene 73
   uses a tight crop of the drying racks or drops the photo (fallback in §4). Frames 04, 05 and 06 are "needs licence
   check" (§7).
9. **Marshall Green.png is 128×175 px.** It is shown no larger than 2× (256×350) inside a frame, never full screen.
10. **Lo Hsing Han and Khun Sa get no portrait.** "Khun Sa 1974.jpg" is rejected (FACTCHECK §5). Both men appear as
    typeset name frames with dates only.
11. **Owner decision on Latin names is not yet in `lines.py`.** Scenes 57, 59, 60, 66 and 67 (and any Short line naming
    them) still have ခွန်ဆာ / လော်စစ်ဟန် in the Burmese. Storytelling regenerates `lines.py`; nothing in this plan
    depends on it.
12. **A pipeline note from episode 15 (for Production).** A `story` scene with several beats and several lines needs
    `"reveal": true`; without it the last beat shows from the start (`scenes.scene_story`, `state is None`). In
    episode 15, scenes 80–81 show "≈ US$389 million" during line 80. Every multi-beat story scene in this episode sets
    `reveal`.

---

## 2. Design system for this episode

### 2.1 Two visual worlds
- **The evidence world (dark):** photos, maps, documents, numbers, on an ink-blue night background. Most of the film.
- **The explainer world (paper):** stick-figure doodles on cream paper (`stick.py`, "doodle" theme), always labelled
  "Illustration". Used for the caravan (32), the "who gets paid" chain (67) and the system map (86, 88, 90), and in the
  Shorts. The 1950s soldiers and the poppy fields, which no licensed photo shows, live only in this world or on maps.
- Every move between the worlds uses the same paper sound, so viewers learn: paper = explanation, not evidence.

### 2.2 Theme "triangle" (new; a colour variant of ep15's "jade" theme, G1)
Fonts as the house style: **Lilita One** titles (3–6 words, one highlighted word), **Fredoka** labels, chips and source
lines, **Caveat** only for handwritten notes (chapter numbers, doodle notes), **Noto Sans Myanmar** for Burmese.

| Key | Colour | Meaning (fixed for the whole video, the Shorts, the thumbnail and the carousel) |
|---|---|---|
| `bg` | `#0E1218` | background, ink blue-black (night river) |
| `panel` | `#171D26` | cards and chips |
| `text` | `#F3EFE6` | body text |
| accent (pipeline key `gold`) | **`#E9B949` gold** | the highlighted word in every title; the Golden Triangle itself (the tripoint pin, the "no fixed border" outline) |
| `opium` | `#E8875B` terracotta | opium and poppy: cultivation fills, opium bars, caravans and opium routes |
| `meth` | `#C9D3DD` silver | methamphetamine (bars and type only) |
| `kmt` | `#5B8DEF` blue | the Nationalist (Kuomintang) soldiers, their routes and icons |
| `us` | `#F3EFE6` white, **dashed** | US and CIA supply: air routes are always white and dashed |
| `state` | `#8E9AAF` slate | Burma's government, army and its militias; government roads; official tallies (the UN vote) |
| `armed` | `#B3A369` khaki | non-state armed groups: the Communist Party of Burma, the 1989 ceasefire groups, Khun Sa's army in doodles |
| country fills (locator maps only) | Myanmar `#3FB8AF` teal · Thailand `#E58FB0` rose · Laos `#A991F2` violet · China `#7D8796` grey | the three countries and their big neighbour, the same in every map |
| `river` | `#8FD8FF` pale cyan, thin | the Mekong and other rivers |
| `jade` | `#34C38F` | scene 94 only: Kachin State, the link to episode 15 |
| `grey` | `#8C98A4` | "the rest", unknown or unrecorded (e.g. "rest of Myanmar: 11%") |
| `red` | `#E5484D` | **"no" marks only**: the strike-through on "drug trafficking" and "drugs" (59–61). Never for people, deaths or a country |

Rules: **gold never means money or drugs**; it means the place and the highlighted idea. **Opium is never red.** The
evidence pills keep their own colours (evidence.py); a pill always carries its word, so the near-matches (violet Laos
and the OPINION pill, rose Thailand and LEGEND) are acceptable. Don't add more colours.

### 2.3 Evidence on screen (`evidence.py`, episode key `"evidence_style": "rail"`)
- **Rail** top-right in 16:9 (y 34–90, left of the logo): the pill and "Source: …". One per fact, changed per line,
  cleared (`null`) when the fact leaves.
- **Source wording** names an organisation or author and a year, never a research row code (the draft's "G01", "K23"
  are replaced by real names in `story.py`).
- **Caption chip** (photos, bottom-left, x 64, y 668): "Place · date · Photo: Author / Licence (Wikimedia Commons)".
  This is the date stamp and the credit together. Archival maps: "Title · maker, year · Library of Congress (public
  domain)".
- **Our maps** carry "Map: RBS" in the rail plus the data source ("borders: Natural Earth · elevation: AWS Terrain
  Tiles", "Data: UNODC …"). Every drawn route says "directions only" or "schematic"; every area drawn without survey
  data says "approximate, not a boundary".
- **Typeset documents** (34, 63) are labelled "typeset by RBS" or "summary by RBS, not an original document".

### 2.4 Safe zones
**Long video, 1920×1080** (English and Burmese both burned in, as in episode 15):

| Zone | Pixels | What goes there |
|---|---|---|
| Logo | x 1794–1898, y 22–126 | RBS logo (build). Keep x > 1740, y < 160 empty |
| Evidence rail | y 34–90, ending left of the logo | tag + source line |
| Title zone | x 64–1300, y 80–330 | kicker and Lilita title (64–96 px) |
| Action zone | y 160–740 | the subject of photos, map focus, charts, numbers |
| Watermark | x 770–1150, y 350–730 (ghost, 16%) | no small text exactly here; big numbers may pass over it |
| Caption chip | x 64–1200, y 668–720 | place · date · credit |
| Subtitles | y 770–1060 | English above, Burmese below. Nothing else here |

**Vertical, 1080×1920** (Shorts): hook header y 100–200; logo top-right 140×140 kept clear; titles y 210–520; action zone
y 520–1140 (doodle ground line at about y 1110–1140); watermark x 310–770, y 730–1190; English subtitles about y 1250;
Burmese hanging from y 1282 (`subtitle_my_top: 1282`, no box, no pop); evidence rail x 34–300 from y 740, or one row
under the title (`evidence_pos: "top"`); caption chip y 1138.

### 2.5 Motion and transitions
- **Something moves every 2–3 s; no still held over 5 s.** Every photo drifts (Ken Burns or a pan). Every scene over
  6 s adds an element at least every 3 s (§12 lists the long ones).
- **Transition vocabulary** (only these five):
  1. **Cut** between shots inside a scene (`reel`).
  2. **Fade from black** (0.5 s, the default) between scenes.
  3. **Continue:** a grouped map or chart carries on across lines.
  4. **Paper fold** into and out of the doodle world (cream fade + paper sound; G13, fallback the normal fade).
  5. **Hard cut to black** for the silence beats (6 and 63; G7, fallback a fade).
- **Dignity passages** (58, the 1967 bombing; 69, the 1988 crackdown; Short 3's 2011 killings): no zoom-ins, no shakes,
  no flashes, no explosion or impact graphics; type and maps only.

---

## 3. Sound design

One original bed for the whole film (`pipeline/music.py`), ducked under the voice at about −27 dB, built on one motif:
a slow three-note "river" figure (three countries) on a soft plucked tone over a low string drone. **No exotic
clichés**: no gongs, no "oriental" pentatonic runs, no temple bells used as decoration.

| Section | Scenes · time | Mood | Bed |
|---|---|---|---|
| Cold open | 1–6 · 0:00–0:38 | dawn on the river, then a question | water and wind ambience from black; a single held pad; the motif once on the title; **stops** after "who actually built it?" (S1) |
| Promise + Ch. 1 | 7–17 · 0:38–1:56 | curious, open | the motif in full; a light pulse under the locator flight (11–13) |
| Ch. 2 | 18–25 · 1:56–2:59 | archival, measured | softer pluck, slower; distant footsteps enter on "an army" (25) |
| Ch. 3 | 26–39 · 2:59–4:50 | tension, travel | low drone with a steady pulse; a faint aircraft hum under the airlift map (30, 38) |
| Ch. 4 | 40–51 · 4:50–6:32 | inquiry | a quieter, ticking pulse under the evidence board (41–46); the motif returns brightly on the name (47) |
| Ch. 5 | 52–67 · 6:32–8:50 | weight | darker drone; **drops to one low note** on 62; **2 s silence** after the reveal line (S2); the pulse returns under 64 |
| Ch. 6 | 68–84 · 8:50–11:18 | modern, cooler | a colder synth pad; a light rhythmic figure under the charts (78–81) |
| Ch. 7 + ending | 85–95 · 11:18–13:03 | resolution | the motif returns fuller; **1 s silence** after "an empire without an emperor" (S3); resolves on "This is Research Based Story" |

**Silence beats**

| # | Where | Length | How |
|---|---|---|---|
| S1 | after scene 6 ("…who actually built it?") | 1.0 s total silence | `pause: 1.0`, `music_out: true` on line 6 |
| S2 | after scene 63 (the reveal) | 2.0 s, the bed holds one low note at −34 dB, then out | `pause: 2.0` on line 63 (script: "two seconds of silence") |
| S3 | after scene 92 (the line to remember) | 1.0 s | `pause: 1.0` |
| Short 3 | line 7 (the 2011 killings) | music out for the line | `music_out: true` |

**Effects** (synthesised, about −30 dB, never over a line about deaths or violence; G11):

| Effect | Where |
|---|---|
| river water + soft wind | 1–6, 85, 92 (very low) |
| paper rustle | 9 and 62 (the "19__" card), every doodle scene's entry and exit (32, 67, 86, 88, 90) |
| soft stamp (low thud) | 59, 60 (charges), 64 ("disbanded 1973"), 83 (sanction card) |
| distant footsteps | 25 → 27 (the army arrives) |
| low aircraft hum | 30, 38 (air route), never as a dramatic fly-by |
| hoof clicks | 32 only |
| a single low piano note | 62 |
| a light bell partial ("ting") | the title in 1; the reveal year "1963" in 63; the name "July 1971" in 47 |

---

## 4. The documentary, scene by scene (16:9)

Photo keys (`p_…`) are listed with exact Commons file names and licences in §7. Art keys (`art/…`) are in §8. Map
letters (map T, K, …) refer to §5.

### Cold open · 0:00–0:38 · the global question (no Myanmar term on screen)

| # · time | Purpose | Type → function | Layout and items (entry on the beat) | Evidence on screen | Transition · sound |
|---|---|---|---|---|---|
| 1 · 0:00–0:10 | The hook in words at 0 s; the striking image | `view` → `scenes.scene_view`, bg `p_pano` (panorama, `size: "auto 100%"`). **Group 1–2** | Title top-left at 0 s, Lilita 84: "Not created by *criminals* alone?" (the hook is spoken from 0 s and the full sentence is in the subtitles). Slow pan left → right across the river (G7 `pan`; fallback Ken Burns in). Three Fredoka chips appear low-left on the three forces: "war" (“war”), "political instability" (“instability”), "power struggles" (“power struggles”). Caption chip: "30 Dec 2014 · Photo: Douglas Perkins / CC BY 4.0 (Wikimedia Commons)" (**no place name** in the cold open) | none (a question) | open from black · water and wind, pad; ting on the title |
| 2 · 0:10–0:16 | Three countries at once | same `view` (continue) | Three small unlabelled gold rings pulse, one on each bank, on *three countries* (“three countries”). **Production places them from the photo** (Thai bank in front, Myanmar beyond the Ruak, Laos beyond the Mekong); if a bank is outside the crop, drop that ring. Title changes to "*3* countries · 1 river" | ESTABLISHED; source "Tourism Authority of Thailand · Sen 1991 (*Police Journal*)" | continue |
| 3 · 0:16–0:22 | Tourists and a drug museum | `reel` → `motion.scene_reel`, 2 shots | Shot A `p_buddha` (`fit`, blurred fill), caption "A riverside Buddha statue · Nov 2003 · Photo: Doug youvan / public domain". Shot B on *museum* (“museum”): `p_weights`, slow drift, caption "Bronze weights, often called ‘opium weights’ · Mekong Basin Civilization Museum, Chiang Rai, 2021 · Photo: Chainwit. / CC BY 4.0". Title "A museum about a *drug*"; chip "Hall of Opium · opened 2003" (finding 2) | ESTABLISHED; source "NYT, 11 Sep 2007 · Mae Fah Luang Foundation" | cut (zoom) |
| 4 · 0:22–0:26 | The casino towers | `view`, bg `p_sez`, Ken Burns in | Title "Across the *water*" on *casino* (“casino”). Caption "Across the river · 25 Jul 2019 · Photo: Slleong / CC0". **No allegation, no name** | none (the photo shows it) | cut |
| 5 · 0:26–0:30 | Poppy spreading again | `terrain` → `motion.scene_terrain`, ep14 relief | Camera low over the hills (99.2°E, 21.0°N, tilt 44°), slow push. Shan State fills terracotta (`states`) on *spreading* (“spreading”). **No place labels**. Small note "schematic · not field locations" | ESTIMATE; source "Map: RBS · Data: UNODC Myanmar Opium Survey 2026" | fade |
| 6 · 0:30–0:38 | Name it; open the main loop | `view`, bg `p_pano` (same frame as 1, darker) | Title "The Golden *Triangle*" at 0 s. Chip with quotation marks "“a drug empire”" and the small note "what others have called it" on *drug empire* (“drug empire”). On *who* (“actually built”) the frame cuts to black (G7 `black`; fallback: the picture dims to 85% black) and "Who *built* it?" sits centred, Lilita 120 | none | **S1: 1.0 s silence**, then the motif |

### Promise · 0:38–0:58

| # · time | Purpose | Type → function | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 7 · 0:38–0:47 | One crop, four stops | `reel`, 4 shots with chips | Title "One crop · four *stops*". Shot 1 `p_patna` on *empire's trade* (“empire's trade”), chip "1800s · an empire's trade"; shot 2 `art/lost_army.svg` on *lost army* (“lost army”), chip "1950s · a lost army", **Illustration**; shot 3 `p_cap` on *airlift* (“airlift”), chip "a secret airline", caption "Air America cap, the CIA's airline in Laos, 1960s · CIA Museum (public domain)" (finding 1); shot 4 `art/decision_card.svg` on *decisions* (“own decisions”), chip "19__ · a government's decision" | Illustration on shot 2 only | rise cuts · four soft plucks |
| 8 · 0:47–0:52 | Even the name hides a surprise | `story` → `scenes.scene_story`, one `big` beat | "The *Golden* Triangle"; chip "why ‘golden’?" on *surprise* (“surprise”) | none | fade |
| 9 · 0:52–0:58 | Promise one decision, keep it hidden | `story`, `value` beat "19__ · ???" (literally this; nothing to read on pause) | Label "one decision"; chip "COMING UP" on *decision* (“one decision”) | none | fade · **paper rustle** |

### Chapter 1 · Three countries, one river · 0:58–1:56 · the locator sequence

| # · time | Purpose | Type → function | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 10 · 0:58–1:00 | Chapter card; the globe | `world` → `scenes.scene_world`, whole world, `zoom` 1.0→1.10 towards Southeast Asia | Kicker "Chapter 1", title "Three countries, one *river*". Myanmar (teal), Laos (violet) and Thailand (rose) glow in, staggered | none | fade |
| 11 · 1:00–1:07 | **Map T, step 1**: the tripoint | `terrain`, ep14 relief, `dim` 0.3 so Laos and Thailand stay visible. **Group 11–13**: one camera flight | Camera from high over Southeast Asia (100.5°E, 17°N, flat) down to the tripoint (100.08°E, 20.35°N, tilt 42°) by *meet* (“meet”). Labels: big "GOLDEN TRIANGLE" pin at the confluence on *Golden Triangle*; side labels "Myanmar", "Laos", "Thailand" on each bank on their names; town label "Mekong River" on the river on *Mekong*. The Mekong traced in pale cyan (G2 `rivers`; it is already drawn faintly in the relief). Chip "no fixed border · definitions vary" (G2 dashed outline; fallback chip only). **No area figure** (FACTCHECK fix 11) | ESTABLISHED; source "Tourism Authority of Thailand · Sen 1991" | fade, then continue |
| 12 · 1:07–1:13 | **Map T, step 2**: Myanmar in Asia | `terrain` (continue) | Tripoint labels leave at the line start. Camera pulls out over Myanmar (96.5°E, 19.5°N, flat). Labels: "Myanmar (Burma)" big on *Myanmar*; "India" on *India*; "China" on *China*; "Thailand" on *China and Thailand*; small "Southeast Asia" chip | ESTABLISHED (no chip) | continue |
| 13 · 1:13–1:21 | **Map T, step 3**: Shan State | `terrain` (continue) | Camera flies east and tilts (98.6°E, 21.4°N, tilt 34°). Shan State fills teal and its outline draws on *Shan State*; "Shan State" big label; "Laos" side label on *borders with*. Chip "Myanmar's largest state" | ESTABLISHED; source "Map: RBS · borders: Natural Earth · elevation: AWS Terrain Tiles" | continue |
| 14 · 1:21–1:33 | Opium and heroin, defined | `reel`, 2 shots | Shot A `p_ciamap`, crop on mainland Southeast Asia, slow push-in; caption "‘Major illicit opium cultivation areas and trafficking routes’ · US CIA, 1989 · Library of Congress (public domain)". Shot B on *dried sap* (“dried sap”): `art/poppy.svg` (a poppy plant with flower and a whole capsule; no cuts, no sap, no hands), **Illustration**, chip "opium = the dried sap of the poppy". Chip "heroin = a stronger drug made from opium" on *heroin* (“heroin”). Title "Opium · *heroin*" | ESTABLISHED; source "UNODC · Lintner 2000" | cut |
| 15 · 1:33–1:39 | Methamphetamine, as words | `story`, `big` beat | "And now *methamphetamine*" (highlight silver); small "a cheap synthetic stimulant · sold as pills or crystals". **No seizure photos, no drug images** | ATTRIBUTED; source "UNODC (via CNN, 2018) · International Crisis Group, 2019" | fade |
| 16 · 1:39–1:47 | Open the name loop | `story`, `big` beat | Kicker "A popular claim", "Paid in *gold*?"; DISPUTED tag chip "named after gold paid for opium?" on *gold* (“paid for in gold”); note "we test this in Chapter 4" on *test* (“test that”) | DISPUTED; source "a popular explanation (tested in Chapter 4)" | fade |
| 17 · 1:47–1:56 | Back to when opium was legal | `view`, bg `p_siammap` (crop on the Shan States and Siam), Ken Burns in | Title "When opium was *legal*" on *not a crime* (“not a crime”). Caption "Siam and the Shan States · Encyclopaedia Britannica map, 1890s · public domain (Wikimedia Commons)" | ESTABLISHED; source "Lintner 2000, p.1 (after McCoy 1972)" | fade · the pad softens |

### Chapter 2 · When opium was legal · 1:56–2:59

| # · time | Purpose | Type → function | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 18 · 1:56–2:03 | Chapter card; the imperial supply chain | `reel` with `title` (kicker "Chapter 2", "When opium was *legal*", shrinks at 1.6 s), 1 shot `p_patna` | Slow pan across the stacking room. Chip "British East India Company" on *East India* (“East India”). Caption "Stacking room, the opium factory at Patna, India · lithograph after W.S. Sherwill, c. 1850 · Wellcome Collection (public domain)" | ESTABLISHED; source "Lintner 2000, pp.2–3" | fade · archival pluck |
| 19 · 2:03–2:11 | The Opium War and Hong Kong | `world`, focus India–China (78–122°E, 8–35°N) | India and China in neutral fills; a white arc Patna → Canton on 0.4 s; markers "Patna" and "Hong Kong" (on *Hong Kong*); date card "Treaty of Nanjing · 29 Aug 1842 · Hong Kong ceded to Britain" on *1842* (“forty-two”) | ESTABLISHED; source "Lintner 2000, pp.2–3 (Treaty of Nanjing, 1842)" | fade |
| 20 · 2:11–2:19 | Governments sold opium | `world`, focus mainland Southeast Asia (88–125°E, −2–30°N) | Countries fill by the power that ruled them c. 1900, staggered: British (Myanmar, Malaysia), French Indochina (Vietnam, Laos, Cambodia), Dutch (Indonesia), Siam (Thailand, a kingdom). On *sold* (“They sold it”) a small "opium monopoly" chip appears on each (G4 `stamps`; fallback text labels). Note "today's borders, shown for orientation" | ESTABLISHED; source "Lintner 2000, p.1 (after McCoy 1972)" | fade |
| 21 · 2:19–2:28 | Siam's royal franchise | `view`, bg `p_siammap`, a closer crop on Siam, slow pan down | Chip "Siam (today Thailand)" on *Siam*; card "early 1850s · a royal opium franchise · run by Chinese tax farmers" on *franchise* (“royal franchise”). **Neutral wording on the monarchy**; no portrait | ESTABLISHED; source "Tarling, *Journal of the Siam Society*, 1962" | cut |
| 22 · 2:28–2:37 | French Indochina's budget | `world`, same focus as 20 | Vietnam and Cambodia violet-grey, **Laos outlined brighter violet** on *Laos*. Big "about *¼*" on *quarter* (“quarter”), note "of the colony's budget · early 1900s" | ESTABLISHED; source "Bulletin de la Société des Études Indochinoises (budgets, 1902–05)" | continue look, fade |
| 23 · 2:37–2:43 | The Shan princes | `view`, bg `p_scott` (`fit`, blurred fill), drift | Chip "protectorates: local princes kept their titles" on *protectorates*. Caption "Ministers of a trans-Salween Shan chief (saopha) · 1906 · J.G. Scott (public domain)" | ESTABLISHED; source "Lintner 2000, p.4" | cut |
| 24 · 2:43–2:51 | A small crop | `story`, `value` beat. **Group 24–25** (`reveal`) | "≈ 30 tons" (terracotta), label "of opium a year, before the Second World War"; small "one estimate · mainly east of the Salween" | ESTIMATE; source "Lintner 2000, pp.4–5 (one estimate)" | fade |
| 25 · 2:51–2:59 | Then came an army | `story`, `big` beat | "Then came an *army*" | none | continue · **distant footsteps** |

### Chapter 3 · The lost army · 2:59–4:50 · map K (the 1950 retreat) runs through it

| # · time | Purpose | Type → function | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 26 · 2:59–3:05 | Chapter card; who the Kuomintang were | `world`, focus China (73–135°E, 15–50°N) | Kicker "Chapter 3", title "The lost *army*". China in neutral grey; chip "Kuomintang (KMT) · China's Nationalist party" on *Nationalist*; a blue marker "Taiwan" and label "lost the civil war, 1949" on *civil war*; label "Yunnan" in the south-west (text only; no province outline in the data, G3) | ESTABLISHED; source "Lintner 2000 · McCoy 1972" | fade · drone + pulse |
| 27 · 3:05–3:13 | **Map K, step 1**: across the border | `map` → `scenes.scene_map` (flat), focus 97–102.6°E, 19–24.5°N. **Group 27–28**. Preferred: the same on `terrain` with G2 routes | Shan State lit teal; Thailand rose, Laos violet, China grey (`country_hl`). Kicker "Dec 1949 – Jan 1950", heading "Across the *border*". A blue route Yunnan → Kengtung → Tachileik draws (KMT blue, travelling dot); a row of small blue soldier icons follows it (G2; fallback the route only). Markers "Tachileik" (blue). Note "directions only, not exact routes" | ESTABLISHED; source "Lintner 2000, p.7 · Young 1970" | fade · footsteps end |
| 28 · 3:13–3:23 | **Map K, step 2**: a base in the hills | same `map` | Chip "Burma: independent since 4 Jan 1948" on *independent* (“independent”). A slate arrow pushes the blue marker away from the border ("driven out, mid-1950") on *drove them*; a second blue route Tachileik → Mong Hsat; marker "Mong Hsat (July 1950)" with a small runway icon and chip "an old wartime airstrip, rebuilt" on *airstrip*. Mong Hsat and Tachileik are labels only, not narrated | ESTABLISHED; source "Lintner 2000, p.7 · Young 1970" | continue |
| 29 · 3:23–3:27 | The small loop | `story`, `big` beat on black | "Who *supplied* them?" | none | hard cut · pulse holds |
| 30 · 3:27–3:37 | **Map K, step 3**: the secret airlift | `map` (flat), focus 96.5–104°E, 13–23°N | Kicker "From early 1951", heading "A secret *airlift*", caption "approved by President Truman · run by the CIA · flown in through Thailand". A **white dashed** air route Bangkok → Mong Hsat draws on *flew* (“flew in”); two small parachute icons fall at Mong Hsat (motion graphic, not a picture of a real drop). Note "schematic: supplies came from Taiwan via Thailand". **No Air America cap here** (finding 1) | ESTABLISHED; source "Kaufman, *The China Quarterly* 166 (2001) · P.D. Scott, ‘Operation Paper’" | fade · faint aircraft hum |
| 31 · 3:37–3:44 | **Map K, step 4**: a second front | `world`, focus East Asia (92–132°E, 14–45°N) | Blue arcs from Shan State into Yunnan on *harass* (“harass”), then a second arc back, labelled "driven back each time, 1951–52"; North and South Korea fill on *Korean War*, label "Korean War, 1950–53". **No force sizes; no count of attacks** | ESTABLISHED; source "Kaufman 2001 · McCoy 1991" | fade |
| 32 · 3:44–3:53 | A war paid in opium | `stick` → `stick.scene_stick`, "doodle" theme | Hills; a mule caravan walks the hill path on *taxed* (“taxed opium”); a blue-capped soldier figure stands by a "tax" sign; two grey farmer figures, small poppy plants pop up around them on *grow more* (“grow more”; G9 `poppy`; fallback chips "more poppy"); a terracotta arrow rises with the note "several-fold · estimates differ" on *several-fold*. **No faces, no weapons, no drug handling** | **Illustration**; ATTRIBUTED on the line ("historians say"); DISPUTED tag chip "size: estimates differ" | paper fold · hoof clicks |
| 33 · 3:53–4:04 | The general's words | `story`, `quote` beat (Fredoka, testimony size) | Small lead-in "“…an army must have guns, and to buy guns you must have money.”", then "In these mountains, the only money is *opium*."; who: "Gen. Duan Xiwen, KMT 5th Army, to the *Weekend Telegraph* (London), 10 Mar 1967" | ESTABLISHED (quote verified); source "Weekend Telegraph, 10 Mar 1967, quoted in Lintner 2000 and McCoy 1972" | paper out · fade |
| 34 · 4:04–4:19 | The UN vote | `bars` → `bars.scene_bars`. **Group 34–35** | Kicker "Complaint by the Union of Burma · UN General Assembly", title "*59* – 0 – 1". Three slate bars: "In favour 59" on *fifty-nine*, "Against 0", "Abstained 1" on *abstention*. Chip "23 April 1953 · General Assembly vote" on *twenty-third*; note "foreign forces: disarmed and interned, or leave" on *disarmed*. Small "typeset by RBS from the UN record" | ESTABLISHED; source "UN Digital Library, record 669592 (vote of 23 Apr 1953)" | fade · pulse |
| 35 · 4:19–4:24 | **Second strong beat**: the abstention | same `bars` (continue) | Callout on the "Abstained 1" bar: "Republic of China (Taiwan): the Nationalists' own government" on *abstention* of line 35 | ESTABLISHED; source "FRUS 1952–54, vol. XII, doc. 68" | continue · ting |
| 36 · 4:24–4:31 | Some flown out, thousands stay | `world`, focus 95–124°E, 12–30°N | A blue arc Shan State → Taiwan "flown out via Thailand, 1953–54" on *flown out*; a blue marker stays in the hills, label "thousands stayed" on *stayed*. Note "1961: a second airlift out" (on screen only). **No figure for those who stayed** | ESTABLISHED; source "FRUS 1952–54 · Lintner 2000 · Gibson 2011" | fade |
| 37 · 4:31–4:41 | The attributed finding | `story`, `big` beat | "A *foreign* army" with small "the first big expansion of opium here came with a defeated foreign army"; reference line "McCoy, *The Politics of Heroin* (1972; 2003) · Lintner, *The Golden Triangle Opium Trade* (2000)"; note "opium was already grown in Kokang and the Wa hills" on *opium here* | ATTRIBUTED; source "McCoy 1972 · Lintner 2000" | fade |
| 38 · 4:41–4:45 | Supplied in secret | `map`, the scene-30 frame | The white dashed air route pulses again; heading "Supplied in *secret*" | ESTABLISHED; source "Kaufman 2001 · P.D. Scott" | fade · hum |
| 39 · 4:45–4:50 | Why did it outlast them? | `map` (flat), Shan State | The blue markers are gone; terracotta caravan routes (hills → Thai border) stay lit; heading "Why did it *outlast* them?"; note "directions only" | none | fade |

### Chapter 4 · A secret war, and a name · 4:50–6:32

| # · time | Purpose | Type → function | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 40 · 4:50–4:59 | Chapter card; Laos, the CIA and Air America | `map` (flat), focus 99–108°E, 13.5–23°N | Kicker "Chapter 4", heading "A secret war, and a *name*", caption "Laos, 1960s: the CIA backs an anti-communist army". Laos lit violet. Framed inset `p_cap` (x 1100–1740, y 150–580) on *Air America* with caption chip under it: "Air America cap · CIA Museum collection · CIA (public domain)" | ESTABLISHED; source "McCoy 2003 · Leary 1999" | fade · ticking pulse |
| 41 · 4:59–5:04 | The evidence board, row 1 | `board` (G5). **Group 41–42**. Fallback: `story` big beats | Three rows, pills in evidence colours. Row 1 fills on *documented* (“documented”): "DOCUMENTED · the CIA armed and supplied the KMT and an army in Laos · some US allies traded opium" | ESTABLISHED; source "McCoy 1972 · Kaufman 2001" | fade |
| 42 · 5:04–5:08 | Row 2 | `board` (continue) | Row 2 fills: "DISPUTED · did Americans knowingly help to move it?"; row 3 stays empty ("?") | DISPUTED; source "McCoy 2003 · Leary 1999" | continue |
| 43 · 5:08–5:19 | One historian's view | `versus` with `vs: false, marks: false` (G6). **Group 43–44**. Fallback: two `story` quote beats | Left card, slate header "Alfred McCoy · historian": "The CIA did not handle heroin, but it did provide its drug lord allies with transport, arms, and political protection." Source line under the card: "*The Politics of Heroin* (2003), p.385" | DISPUTED (one view); source "McCoy 2003, p.385" | fade |
| 44 · 5:19–5:28 | Another view, facing it | `versus` (continue) | Right card, same size, same style: "William Leary · historian, in the CIA's journal": "American-owned airlines … ‘never knowingly transported opium’" with "quoting Joseph Westermeyer, a doctor in Laos". **Same size, same colour, no VS badge, no ✓/✗** | DISPUTED (other view); source "Leary, *Studies in Intelligence*, 1999" | continue |
| 45 · 5:28–5:36 | The CIA's own inquiry | `story`, `big` beat | Kicker "CIA Inspector General, 1972", big "“nothing to *substantiate*”", small "the agency's own finding about itself" | ATTRIBUTED; source "CIA Reading Room (Inspector General, 1972)" | fade |
| 46 · 5:36–5:46 | What the record shows | `board` (G5), all three rows | Row 3 fills: "NO RELIABLE EVIDENCE · that the CIA ran the drug trade" on *no reliable evidence*; then row 1 glows again on *on the record* | ESTABLISHED (support is on the record); source "McCoy 1972 · Kaufman 2001 · CIA IG 1972" | fade |
| 47 · 5:46–5:56 | The name: July 1971 | `story`, `img` beat | `p_green` framed, small (no larger than 2×), title "July *1971*", years "‘Golden Triangle’ comes into use"; credit beside the picture "Marshall Green, senior US diplomat for East Asia · US Government, 1965 (public domain)". The words GOLDEN TRIANGLE type on letter by letter, right side, on *came into use*. **No fake magazine cover**. "credited to", never "coined by" | ESTABLISHED; source "Lintner, GIJN, 2022" | fade · ting · the motif, brightly |
| 48 · 5:56–6:06 | Green's point | `map` (flat), focus 93–106°E, 16–27°N | Myanmar, Laos and Thailand lit; China dims to grey on *China*. A gold triangle draws over the tripoint region (three straight gold lines), label "the area the name described · schematic" | ATTRIBUTED; source "Lintner, GIJN, 2022" | fade |
| 49 · 6:06–6:11 | Nixon's announcement | `story`, `value` beat | "15 July 1971" (white), label "Nixon announces he will visit China". Text only | ESTABLISHED; source "public record, 15 Jul 1971" | cut |
| 50 · 6:11–6:27 | **Second strong beat**: the writer corrected himself | `versus` (G6) or `story` two-beat fallback | The Chapter 1 claim card returns small ("Paid in gold?") on *gold* (“And the gold”); left card "2000 · Bertil Lintner": "‘…hence the area's nickname’" on *two thousand* ; right card "2022 · the same author": "‘that was not how and why the area got its name’" on *twenty twenty-two*. Same author's name in both headers | DISPUTED (the gold story); source "Lintner 2000, p.11 · Lintner, GIJN, 2022" | fade |
| 51 · 6:27–6:32 | A Cold War name | `view`, bg `p_ciamap` (crop on Southeast Asia), Ken Burns in | Title "A Cold War *name*" settles over the map. Caption "CIA map, 1989 · Library of Congress (public domain)" | OPINION; source "our reading of Lintner 2000 and 2022" | fade |

### Chapter 5 · A state at war with itself · 6:32–8:50 · the reveal

| # · time | Purpose | Type → function | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 52 · 6:32–6:36 | Chapter card | `map` (flat), Myanmar whole | Kicker "Chapter 5", heading "A state at war with *itself*"; Shan State lit teal | none | fade · darker drone |
| 53 · 6:36–6:46 | 1959 | `view`, bg `p_scott`, dimmed 40%, drift | Big "1959" (white); chip "first battles: the army and Shan rebels" on *first battles*; chip "the Shan princes give up their powers" on *princes*. Caption "Ministers of a Shan chief, 1906 · J.G. Scott (public domain)" | ESTABLISHED; source "Lintner 2000, p.8" | cut |
| 54 · 6:46–6:56 | 1962: the coup and the black market | `story`, `big` beat | "2 March 1962 · army *coup*"; chip "the Burmese Way to Socialism" on *Burmese Way*; chip "business nationalised → a black market" on *black market*; optional OPINION tag chip: "‘delivered the economy into the hands of the opium traffickers’ · Chao Tzang Yawnghwe, Shan nationalist leader, 1987" | ESTABLISHED; OPINION on the optional quote; source "Lintner 2000, pp.8–9" | fade |
| 55 · 6:56–7:06 | China arms the Communist Party of Burma | `map` (flat), focus 96.5–101.6°E, 20.2–25.8°N | Khaki halo markers along the Yunnan border (Kokang, the Wa hills, Mong La area) and the heading "China arms the *communists*", caption "the Communist Party of Burma: a communist insurgency with its own army · backed by China from 1968". Note "approximate base area, not a boundary" (G3 `areas`; fallback markers) | ESTABLISHED; source "Lintner 2000, pp.10, 15" | fade |
| 56 · 7:06–7:12 | Two famous names | `story`, `big` beat | "Two famous *names*", with two empty, framed name boxes under it (no photos) | none | fade |
| 57 · 7:12–7:20 | Khun Sa's caravan, 1967 | `map` (flat), focus 97.8–102°E, 19.5–22.4°N. **Group 57–58** | Kicker "1967", heading "Khun Sa (1934–2007)" (name frame, text only). A terracotta route from Shan State across the Mekong into Laos on *caravan*; chip "a Shan opium caravan"; blue marker "Chinese Nationalist remnants" on *Nationalist*. **The battle site is not named** (FACTCHECK K26) | ESTABLISHED; source "McCoy 1972, pp.322–329 · Gibson 2011, ch.21" | fade |
| 58 · 7:20–7:25 | Both sides bombed | same `map` | A white ring closes over both markers on *both sides*; chip "Royal Lao Army: took the opium". **No bombs, no blasts, no fire drawn** (dignity rule) | ESTABLISHED; source as 57 | continue |
| 59 · 7:25–7:33 | Khun Sa's charge | `versus` (G6; no VS, no marks). **Group 59–61**. Fallback `story` | Left card "Khun Sa (1934–2007)": "1969 · arrested · charge: treason"; under it "drug trafficking" struck through in red (G7 `strike`; fallback "not: drug trafficking") on *not drug* | ESTABLISHED; source "Lintner 2000, p.12" | fade · soft stamp |
| 60 · 7:33–7:42 | Lo Hsing Han's charge | `versus` (continue) | Right card "Lo Hsing Han (died 2013)" (**no birth year**): "1973 · arrested in Thailand · sentenced in Burma for insurrection"; "drugs" struck through | ESTABLISHED; source "Lintner 2000, p.12 · NYT, 2013" | continue · soft stamp |
| 61 · 7:42–7:49 | Why not drugs? | `versus` (continue) | Both cards dim; the question in Lilita across the middle: "Why *not* drugs?" | none | continue |
| 62 · 7:49–7:59 | Set up the reveal | `story`, `value` beat. **Group 62–63** (`reveal`) | The promise card returns, same design: "19__ · ???", label "one decision", slow push-in | none | fade · **music drops to one low note**; paper rustle |
| 63 · 7:59–8:10 | **THE REVEAL (61%)** | `story`, `value` beat | "19__" becomes **"1963"** (gold, Lilita 220) at the line start; label "Ka Kwe Ye (‘defence’) militias"; chips in turn: "created by Burma's government" on *militias*, "may use government roads and towns to move opium" on *roads*, "in return: fight the rebels" on *rebels*. Small "summary by RBS, not an original document" | ESTABLISHED; source "Lintner 2000, pp.10, 12 · McCoy 1972 · Mannheim Pro-Government Militias Database" | continue · ting on "1963" · **S2: 2 s silence** |
| 64 · 8:10–8:18 | **Map R**: ten years of unofficial permission | `map` (flat), Shan State, focus 96.5–101.4°E, 19.6–24.6°N | Slate "government roads" (schematic lines between Lashio, Taunggyi, Kengtung and Tachileik) draw; white travelling dots move along them (opium on government roads). Kicker "1963–1973"; chip "the government's unofficial permission · the law still banned it" on *unofficial*; stamp "disbanded 1973" on *disbanded*. Note "schematic: not a road map". (The script's alternative, a 1963 → 1973 bar filling, is the fallback if the map reads badly) | ESTABLISHED; source "Lintner 2000, pp.10–12" | fade · pulse returns · soft stamp |
| 65 · 8:18–8:26 | Both men commanded government militias | `versus` (as 59–61; fallback `story`) | Title "Government *commanders*". Both name cards return; the same slate badge lands on both: "commanded a government militia" on *commanded*. OPINION tag chip "For the government, the opium itself was not the problem" on *it seems* | ESTABLISHED; OPINION on the second sentence; source "Lintner 2000, pp.12–13 · Mannheim PGMD" | fade |
| 66 · 8:26–8:40 | Never extradited | `reel`, 2 shots of `p_bridge85` (wide, then a closer crop of the bridge, **crowd only at a distance**) | Caption "Mae Sai–Tachileik bridge, Thai–Burmese border · 1985 (date as given by the photographer) · Photo: Spielvogel / CC BY-SA 3.0". Chips: "Both later freed" on *freed*; "Dec 1989 · US indictment (made public Mar 1990)" on *grand jury*; "Jan 1996 · surrender" on *surrendered*; "never sent to the US" on *never sent* | ESTABLISHED; source "AP, Mar 1990 · Lintner 2000, p.15" | fade |
| 67 · 8:40–8:50 | Not the whole system | `stick` (doodle) | Title "Not the whole *system*". A three-step chain, left to right: a house with grey merchant figures, sign "merchants · government-held towns" on *merchants*; a mule convoy with a khaki-capped figure, chip "militia convoys" on *convoys*, walking right; a border post sign "Thai border" at the right edge on *market towns*. Arrows between the steps. **No faces, no weapons, no drugs shown** (sacks only) | **Illustration**; ATTRIBUTED; source "Lintner 2000, pp.10–11" | paper fold |

### Chapter 6 · Ceasefires and pills · 8:50–11:18 · maps C and U

| # · time | Purpose | Type → function | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 68 · 8:50–8:55 | Chapter card | `reel` with `title` (kicker "Chapter 6", "Ceasefires and *pills*"), 1 shot `p_ciamap` (crop: Southeast Asia legend area), push-in | Caption "CIA map, 1989 · Library of Congress (public domain)" | none | fade · cooler pad |
| 69 · 8:55–9:04 | **Map C, step 1**: 1988 and the 1989 split | `map` (flat), focus 96.0–101.8°E, 20.6–26.6°N. **Group 69–70** | Date chip "1988 · a nationwide democracy uprising, crushed" on *uprising* (**no crackdown images**). The khaki Communist Party of Burma base (as 55) on *Communist Party*; on *mutinied* it splits into four khaki markers with labels: "UWSA (Wa)", "MNDAA (Kokang)", "NDAA (Mong La)", "NDA-K (Kachin)" (labels on screen only). Note "approximate locations, not boundaries · April 1989" | ESTABLISHED; source "Lintner 2000, p.16 · Smith 1991" | fade |
| 70 · 9:04–9:14 | **Map C, step 2**: ceasefires | same `map` | A slate ring draws round each of the four on *ceasefires*; chip "ceasefires with the military government"; quote card "“any *kind* of business”" with the note "unofficial permission" on *unofficial* | ATTRIBUTED; source "Lintner 2000, pp.16–17 · same pattern: Meehan 2011, Crisis Group 2019" | continue |
| 71 · 9:14–9:18 | That meant opium | `bars` | Title "That meant *opium*"; two terracotta bars "Burma's opium harvest, 1987: 836 t" and "1995: 2,340 t" grow at once | ATTRIBUTED (the line, Lintner's words); bar tags ESTIMATE; source "US State Department INCSR, via Lintner 2000, p.15" | fade |
| 72 · 9:18–9:28 | More than half the world | `view`, bg `p_ciamap` (the world view, Southeast Asia centred), Ken Burns in | Title "More than *half*"; a half-filled terracotta circle with "> 50% · Southeast Asia · 1990" on *more than half*; note "of the world's illicit opium · most of it in Myanmar". **No "Golden Crescent" label** (a new term the film never explains). Caption "CIA map, 1989 · Library of Congress (public domain)" | ESTIMATE; source "UNODC (figures for 1990)" | fade |
| 73 · 9:28–9:38 | Thailand's different path | `view`, bg `p_coffee` (crop to the coffee; finding 8), Ken Burns in | Chip "end of 1958: opium smoking banned" on *different path*; chip "UN surveys today: very little poppy in Thailand" on *surveys*; chip "crop replacement · enforcement · economic growth" on *Crop-replacement*. Caption "Coffee drying, Maejantai, Chiang Rai province, Thailand · 2011 · Photo: Takeaway / CC BY-SA 3.0". **Neutral wording; no royal portraits** | ESTABLISHED; source "UNODC surveys · Thai proclamation of 9 Dec 1958 · Mae Fah Luang Foundation" | fade |
| 74 · 9:38–9:40 | The trade moved next door | `map` (flat), focus 97–102°E, 18.2–22.6°N | Thailand rose; a terracotta arrow slides from northern Thailand into Shan State; heading "It moved *next door*" | ESTABLISHED; source "UNODC · Crisis Group" | cut |
| 75 · 9:40–9:48 | The region's share falls | `bars` | Title "Down to *≈ 5%*"; terracotta bars "Golden Triangle share of world opium, 1998: about one-third" (33) and "2007: about 5%" (5) | ESTIMATE; source "UNODC, via Transnational Institute 2008" | fade |
| 76 · 9:48–9:59 | Methamphetamine rises | `story`, `big` beat (G16 blocks preferred) | Kicker "International Crisis Group, 2019"; title "Bigger than the *economy*" (**no quotation marks**: the narration paraphrases); small "methamphetamine business in Shan State · formal economy". Preferred (G16): a small grey "formal economy" block and a much larger silver "methamphetamine business" block, with the note "schematic · not to scale". Note "meth from the 1990s (Lintner 2000)". **No labs, no drugs** (finding 5) | ATTRIBUTED; source "International Crisis Group, *Fire and Ice*, 2019 · Lintner 2000" | fade |
| 77 · 9:59–10:04 | The 2021 coup | `map` (flat), Myanmar whole | Kicker "1 February 2021", heading "The military seizes *power*", caption "from the elected government" | ESTABLISHED; source "BLUEPRINT first-mention wording" → on screen "Reuters · AP, Feb 2021" | fade |
| 78 · 10:04–10:19 | **Map/chart U, step 1**: after the coup | `bars` (G8 `panels`; fallback: one panel + text) | Title "+33% · nearly *×2*". Panel 1 "Land under poppy": "2021: 30,200 ha", "2022: 40,100 ha" (+33%) on *a third*; panel 2 "Estimated opium": "423 t", "790 t" (nearly ×2) on *doubled*. Then the ATTRIBUTED tag chip "‘economic, security and governance disruptions’ · Jeremy Douglas, UNODC, Jan 2023" on *disruptions* | ESTIMATE (figures); ATTRIBUTED (the cause); source "UNODC Myanmar Opium Survey 2022 (Jan 2023)" | fade · light rhythmic figure |
| 79 · 10:19–10:25 | **Chart U, step 2**: ranked largest | `bars` | Title "Largest, *2023–2025*"; "Myanmar, 2023: 1,080 t" and "Afghanistan, 2023: about 330 t"; callout "UN ranking: largest producer, 2023–2025" (finding 6) | ESTABLISHED (UNODC's assessment); source "UNODC World Drug Report 2026 · UNODC 2023 survey" | fade |
| 80 · 10:25–10:42 | **Map U, step 3**: 2026, a split picture | `map` (flat), Myanmar whole; Shan State terracotta, the rest of Myanmar grey | Heading "2026: a *split* picture"; label "Shan State: 89% of Myanmar's poppy area"; chip "58,100 ha · the most in more than 20 years" on *largest area*. On *But* (“But Afghanistan”) two side-by-side pairs slide in (G8 `panels`; fallback two text chips): "Land under poppy: Myanmar 58,100 ha · Afghanistan just over 43,000 ha" and "Estimated opium: Afghanistan ≈ 1,466 t · Myanmar ≈ 980 t". **Never "Myanmar is the largest producer"** | ESTIMATE; source "Data: UNODC Myanmar Opium Survey 2026 (Dec 2026) · UNODC Afghanistan Opium Survey 2026 (Oct 2026)" | fade |
| 81 · 10:42–10:53 | Methamphetamine seized | `bars` | Title "*349* tonnes seized"; three silver bars "2021: 171.5 t", "2024: 236 t", "2025: 349 t" (a record, +48%); label under the axis "**seized**, not produced". Optional UNODC flow map (G15, data-gated) | ESTABLISHED; source "UNODC, *Synthetic Drugs in East and Southeast Asia*, June 2026" | fade |
| 82 · 10:53–11:04 | Back at the river: the lease | `reel`, 3 shots | Shot 1 `p_sez` (the scene-4 skyline, a new crop) on *Back at the river*; shot 2 `p_kapok` on *casino towers*, caption "Casino building, Golden Triangle Special Economic Zone, Laos · 31 Oct 2024 · Photo: Millethills / CC0"; shot 3 `p_signs` on *special economic zone*, caption "Street signs in Lao, Chinese and English · Golden Triangle SEZ · 25 Jul 2019 · Photo: Slleong / CC0". Chips "leased by Laos in 2007 · 99 years · to a Hong Kong-registered company" on *ninety-nine*; "special economic zone: its own rules and low taxes for investors" on *zone*. **No company or person named** | ESTABLISHED; source "Lao government lease, 2007 (Laungaramsri 2017; Garlick 2024)" | fade |
| 83 · 11:04–11:13 | Sanctioned, and rejected, in one beat | `story`, `big` beat over `p_sez` blurred (dim .75) | Title "Sanctioned · *rejected*". Two cards of **equal size**: "30 Jan 2018 · US Treasury sanctions · an official allegation, not a court finding" on *sanctioned*; "The company rejected the allegations (RFA, 5 Feb 2018)" on *rejected*. Small chip (on screen only) "Since 2011: joint China–Laos–Myanmar–Thailand Mekong patrols" | ATTRIBUTED (official allegation; rejected by the company); source "US Treasury press release sm0272 · RFA, 5 Feb 2018" | fade · soft stamp |
| 84 · 11:13–11:18 | It adapted | `reel`, 3 fast shots (about 1.5 s each) | `p_bridge85` chip "1985"; `p_ciamap` chip "1989"; `p_sez` chip "2019"; title "It *adapted*" on *adapted* | none | rise cuts |

### Chapter 7 · Who built it? · 11:18–13:03

| # · time | Purpose | Type → function | Layout and items | Evidence | Transition · sound |
|---|---|---|---|---|---|
| 85 · 11:18–11:23 | Chapter card; answer the main loop | `view`, bg `p_pano` (the scene-1 frame), slow pan | Kicker "Chapter 7", title "Who *built* it?"; then "Not one cartel." on *cartel*, "Not one kingpin." on *kingpin* (Lilita 72, white) | ESTABLISHED (pattern); source "McCoy · Lintner · UNODC · Crisis Group" | fade · motif returns, fuller |
| 86 · 11:23–11:32 | The system | `stick` (doodle), the system ring | Seven doodle icons in a ring, joined by thin lines, **no centre**: "colonial states" (capitol), "Cold War governments" (capitol, slate), "armies" (blue-capped figure), "militias" (slate figure with badge), "traders" (grey figure with coin), "farmers" (grey figure by a poppy or a hill), "foreign intelligence agencies" (figure with tie). Each chip enters on its word | **Illustration**; ESTABLISHED (pattern); source "McCoy 1972 · Lintner 2000" | paper fold |
| 87 · 11:32–11:40 | Taxed, armed, allowed | `reel`, 3 shots | `p_patna` chip "taxed · 1800s" on *taxed*; `art/lost_army.svg` chip "armed · 1951" on *armed* (**Illustration**); `art/decision_card.svg` with "1963" chip "allowed · 1963" on *let militias* | ESTABLISHED (recap); source "Lintner 2000 · McCoy 1972 · Kaufman 2001" | rise cuts |
| 88 · 11:40–11:49 | Who got paid | `stick`, the ring again | Coins pile up beside "armed groups", "traders" and "financiers" on *profit*; the "farmers" figure gets one small coin on *earned little*. No faces, no ethnic group named | **Illustration**; ATTRIBUTED; source "Lintner 2000, pp.4, 10–11" | paper |
| 89 · 11:49–12:01 | "A poverty economy" | `story`, `quote` beat | "a *poverty* economy", who "Jeremy Douglas, UNODC, May 2021 (via VOA)". Then four icon chips in a row, on their words: "food" (*food*), "medicine" (*medical*), "debt" (*debts*), "displacement" (*drove people*) | ATTRIBUTED; source "VOA, May 2021 · UNODC Myanmar Opium Survey 2026" | fade |
| 90 · 12:01–12:14 | "Empire" taken apart | `stick`, the ring once more | A big Lilita chip "“empire”" over the ring on *drug empire*; it turns into "= a regional economy" on *regional economy*; the hook's three chips return under it: "war · political instability · power struggles" on *seventy years* | **Illustration**; OPINION | paper |
| 91 · 12:14–12:27 | Why it matters beyond these hills | `world`, whole world, slow zoom out | Thin white arcs from the tripoint to Washington, Beijing, Taipei, Bangkok, London and Paris, one every 1–2 s from *decisions*; labels on each. Note "capitals whose decisions appear in this film" | OPINION | fade |
| 92 · 12:27–12:32 | **The line to remember** | `view`, bg `p_pano` (the scene-1 frame, colour grade only, no fake age) | "An empire without an *emperor*" (Lilita 96) at 0.4 s | OPINION | fade · **S3: 1 s silence** |
| 93 · 12:32–12:41 | The open question | `story`, `big` beat | "Can it *end*?"; chip "Can a drug economy built by war end while the war goes on?"; chip "Tell us in the comments" with a comment icon | none | fade |
| 94 · 12:41–12:55 | The bridge to episode 15 | `map` (flat), Myanmar whole | Kachin State in **jade green**, label "jade · Kachin State" with the Hpakant pin on *jade*; Shan State in terracotta, label "opium · Shan State" on *Shan State*; heading "Jade · *opium*" (finding 7) | ATTRIBUTED; source "Lintner 2000, p.9" | fade |
| 95 · 12:55–13:03 | Where to watch next | `endcard` (G14 slots) | Kicker "Next on Research Based Story", title "The Price of Green", CTA "Tell us in the comments"; OPINION tag on "Different treasure, same pattern" for the first sentence only; empty 16:9 frame for YouTube's end-screen video element (episode 15) and a playlist frame "Myanmar and the World" | OPINION (first sentence) | fade · motif resolves |

Build notes: `author_intro: false`, `standard_outro: false` (95 is the ending), `theme: "triangle"` (G1; fallback
"jade" with its accent), `evidence_style: "rail"`, `burn_english_long: true`, the Burmese subtitle settings of episode 15
(`subtitle_my_pop: false`, `subtitle_my_box: false`, `subtitle_my_pack`, `subtitle_my_cross`, `subtitle_my_latin_scale`),
`long_length` from the voice render.

---

## 5. The maps (all drawn by RBS)

All maps use `pipeline/data` borders (Natural Earth, public domain) and, for `terrain`, the z8 relief of episode 14
(`episodes/14-135-races/map`, bbox 89.5–103°E, 8.6–29.2°N: it covers the tripoint, northern Thailand, western Laos and
southern Yunnan). Rivers: Natural Earth rivers (the Mekong, the Salween and the upper Mekong, "Lancang", are in the data;
the **Ruak and the Sai are not**, so they are never drawn, only the confluence pin is placed).

| Map | Scenes | Engine | What it shows | Accuracy notes |
|---|---|---|---|---|
| **T · Three countries meet at the Mekong** | 10–13; Shorts 1–3; carousel 2 | `world` card, then one `terrain` flight | world → Southeast Asia → the tripoint (Myanmar, Laos, Thailand labelled on their banks; the Mekong traced; the confluence pin) → Myanmar between India, China and Thailand → Shan State | "no fixed border; definitions vary"; no area figure; `dim` 0.3 so the neighbours read; country labels sit on the correct bank (Myanmar west of the Mekong and north of the Ruak; Laos east of the Mekong; Thailand south of the Ruak and west of the Mekong) |
| **K · The lost army, 1949–54** | 26–28, 30–31, 36, 38–39; Short 2 | `world`, flat `map` (terrain preferred with G2) | KMT route Yunnan → Kengtung → Tachileik (Dec 1949–Jan 1950); driven out of Tachileik (mid-1950) → Mong Hsat (July 1950) and its rebuilt airstrip; the white dashed CIA air route through Thailand (from early 1951); thrusts into Yunnan and back (1951–52); Korea; the 1953–54 flights out via Thailand to Taiwan | every route "directions only"; no force sizes; no count of attacks; no figure for those who stayed (FACTCHECK K13); Mong Hsat and Tachileik are labels only |
| **S · Supply routes through Thailand** | 30, 38 (air), 39 and 64 (overland opium) | flat `map` | the air route Bangkok → Mong Hsat; overland caravan routes from the Shan hills to the Thai border at Tachileik/Mae Sai | "schematic"; we draw only directions the sources describe (supply through Thailand, K05; trade to the Thai border, G06, D01); no named roads |
| **R · The reveal: government roads** | 64 | flat `map` | slate "government roads" between Lashio, Taunggyi, Kengtung and Tachileik with opium dots moving on them, 1963–1973 | "schematic: not a road map"; four towns only, all real |
| **C · 1989: the split and the ceasefire areas** | 55, 69–70 | flat `map` (G3 `areas` preferred) | the China-backed Communist Party of Burma base along the Yunnan border; in April 1989 it splits into four groups: UWSA (Wa hills, Panghsang), MNDAA (Kokang, Laukkai), NDAA (Mong La), NDA-K (north-east Kachin State); ceasefires ring each | "approximate locations, not boundaries"; labels on screen only (not narrated); organisations named, **never peoples** (FACTCHECK C7) |
| **U · The 2020s cultivation picture** | 5, 78–80; Short 3; carousel 6 | `terrain` (5), `bars` (78–79), flat `map` (80) | Shan State filled terracotta with "89% of Myanmar's poppy area, 2026"; the area 2021 → 2022 → 2026 (30,200 → 40,100 → 58,100 ha); production 2021–23; the 2026 split with Afghanistan | "Data: UNODC" with the survey name and month; the rest of Myanmar grey with no state named (RESEARCH names no other state's share); FACTCHECK fix 3 wording |
| **Colonial frame, c. 1900** | 20, 22 | `world` | who ruled where: British, French, Dutch, the kingdom of Siam | today's borders "shown for orientation" (Siam's borders changed in 1904–07) |
| **Opium War** | 19 | `world` | India → China, Hong Kong ceded 1842 | — |
| **Why it matters** | 91 | `world` | arcs from the tripoint to six capitals | "capitals whose decisions appear in this film" |

**UNODC maps redrawn (owner's rule).** The UNODC cultivation map becomes map U (state-level share only, because we have
read UNODC's numbers, not its map). The UNODC flow map (the owner's screenshot) is **not** redrawn yet: its report and
figure are unidentified (RESEARCH, "The UNODC map the owner shared"). Scene 81 can carry it as an option (G15) once
Research names the report and reads its arrows; until then, no arrows are drawn.

### 5.1 Locator table (coordinates for Production; approximate, from standard gazetteers)

FACTCHECK did not check coordinates. **Fact-checking: please confirm these (as episode 15's D1 did) before the render.**

| Place | First on screen | Lon, lat (WGS84) | Spelling source |
|---|---|---|---|
| Golden Triangle confluence (Sop Ruak, Ruak–Mekong) | 11 | 100.083°E, 20.354°N | RESEARCH G01, W-BSR |
| Tachileik (Myanmar) / Mae Sai (Thailand) | 27 / 66 | 99.88°E, 20.45°N / 99.88°E, 20.43°N | RESEARCH |
| Chiang Saen (Thailand) | Short 3 | 100.08°E, 20.27°N | RESEARCH |
| Golden Triangle SEZ (Ton Pheung, Laos) | 82 | ≈ 100.10°E, 20.37°N | RESEARCH G10 |
| Houay Xay (Laos) | not used | 100.41°E, 20.28°N | RESEARCH K22 |
| Kengtung | 27 | 99.61°E, 21.29°N | RESEARCH |
| Mong Hsat | 28 | 99.26°E, 20.53°N | RESEARCH K02 |
| Mong La | 69 | ≈ 100.09°E, 21.68°N | RESEARCH (W-Mong La) |
| Panghsang (Wa) | 69 | ≈ 99.19°E, 22.17°N | RESEARCH P03 |
| Laukkai (Kokang) | 69 | 98.75°E, 23.69°N | — (place shown as "Kokang") |
| NDA-K area (north-east Kachin) | 69 | ≈ 98.4°E, 25.9°N (marker only, "approximate") | RESEARCH P03 |
| Lashio, Taunggyi | 64 | 97.75°E, 22.94°N · 97.04°E, 20.78°N | standard |
| Yunnan (label only) | 26 | label ≈ 101.5°E, 24.5°N | — |
| Gengma (thrusts into Yunnan) | 31 | 99.40°E, 23.54°N (arrow end, not labelled) | RESEARCH K04 |
| Bangkok | 30 | 100.50°E, 13.75°N | — |
| Patna, Canton, Hong Kong | 19 | 85.14°E, 25.59°N · 113.26°E, 23.13°N · 114.17°E, 22.30°N | RESEARCH H04 |
| Taiwan (Taipei) | 26, 36 | 121.56°E, 25.03°N | — |
| Washington, Beijing, Taipei, Bangkok, London, Paris | 91 | standard | — |
| Hpakant (ep15) | 94 | 96.31°E, 25.61°N | ep15 FACTCHECK D1 |

---

## 6. Typography

- **Titles:** Lilita One, 3–6 words, one highlighted word in gold (`*word*`). Long video 64–96 px; vertical 96–120 px.
- **Labels, chips, source lines, testimony quotes:** Fredoka. **Notes in the doodle world and chapter numbers:** Caveat.
- **Numbers:** Lilita; units small ("t", "ha", "%" at 50%). Opium figures terracotta, meth figures silver, the UN tally
  slate, dates white.
- **Burmese:** Noto Sans Myanmar in the subtitles only. No Burmese on-screen labels in the long video (as episode 15).
- **No Anton, Playfair or Inter Display** in this episode. `versus` and `terrain` titles use Anton by default: the
  "triangle" theme overrides them with Lilita/Fredoka (G1), as "jade" does.

### 6.1 Chapter cards (one design, seven times)
Kicker "Chapter N" in Caveat (gold), title in Lilita on one line, a thin gold rule. The title sits 1.6 s, then shrinks to
the top-left and stays as a running header where the scene type allows (`reel` `title`).

| Card | Scene | Title |
|---|---|---|
| 1 | 10 | Three countries, one *river* |
| 2 | 18 | When opium was *legal* |
| 3 | 26 | The lost *army* |
| 4 | 40 | A secret war, and a *name* |
| 5 | 52 | A state at war with *itself* |
| 6 | 68 | Ceasefires and *pills* |
| 7 | 85 | Who *built* it? |

YouTube chapters (from the script; confirm from `timing.json`): 0:00 · 0:58 · 1:56 · 2:59 · 4:50 · 6:32 · 8:50 · 11:18.

---

## 7. Photographs and archival images

**Rule (owner, strict):** only files that FACTCHECK.md §5 confirms (✅), with the exact Commons names from RESEARCH.md.
The owner's 8 screenshots are reference only. No UN, UNODC, Reuters, AFP, Al Jazeera or GIJN images.

**Credits:** put them in `episodes/16-golden-triangle/images/credits.json` as `{"short", "full"}` (as episode 15). On
screen: "Photo: Author / Licence (Wikimedia Commons)". In the description: "File:Name by Author, Licence, URL", and say
"cropped" for CC BY and CC BY-SA files that are cropped.

### 7.1 Used: the brief's list (all FACTCHECK §5 ✅)

| Key | Exact Commons file | Author / source | Licence | Date · place | Scenes | Notes |
|---|---|---|---|---|---|---|
| `p_pano` | Golden Triangle 2.jpg | Douglas Perkins | CC BY 4.0 | 30 Dec 2014 · Sop Ruak, the three countries | 1–2, 6, 85, 92; Shorts 1, 3; thumbnail A; carousel 1, 8 | 5270×1750 panorama: pan it; credit "Douglas Perkins, CC BY 4.0" |
| `p_ciamap` | Major illicit opium cultivation areas and trafficking routes, 1989 - (world map). LOC 2010593018.jpg | US CIA (Library of Congress) | public domain | 1989 | 14, 51, 68, 72, 84; Short 1; thumbnail B | 7772×4393; crops on mainland Southeast Asia and on the world view |
| `p_siammap` | Siam (Thailand) and Shan States in 1892 Map by Britannica.jpg | *Encyclopaedia Britannica* | public domain | edition dated 1898 by the file: caption "Britannica map, 1890s" | 17, 21; thumbnail C | 4997×6853 |
| `p_patna` | A busy stacking room in the opium factory at Patna, India. L Wellcome V0019154.jpg | after W.S. Sherwill (lithograph), Wellcome Collection | public domain | c. 1850 · Patna, British India | 7, 18, 87; carousel 3 | 5950×4815 |
| `p_scott` | Ministers of Shan saopha.jpg | J.G. Scott | public domain | 1906 | 23, 53 | 2776×1700 |
| `p_bridge85` | 1985 at Mae Sai-Tachileik Bridge. Spielvogel Archiv.jpg | Spielvogel | CC BY-SA 3.0 | 1985 (as given by the photographer) | 66, 84 | crowd only at a distance; **no crop that isolates a face** |
| `p_sez` | Golden Triangle Special Economic Zone 1.jpg | Slleong | CC0 | 25 Jul 2019 · skyline from Sop Ruak | 4, 82, 83 (blurred), 84; Short 3 | 3450×1674 |
| `p_kapok` | Kapok Star Hotel - view of building.jpg | Millethills | CC0 | 31 Oct 2024 · casino building, GTSEZ | 82; Short 3 | building only; caption with no allegation |
| `p_signs` | Golden Triangle Special Economic Zone 2.jpg (alternate: … 3.jpg) | Slleong | CC0 | 25 Jul 2019 · Lao, Chinese and English street signs | 82; Short 3 | check no readable private name or phone number on a sign; crop if so |
| `p_cap` | Air America Cap - Flickr - The Central Intelligence Agency.jpg | CIA | public domain | — · CIA Museum object | 7, 40 | **1960s Laos only** (finding 1) |
| `p_coffee` | Maejantai Chiang Rai province 02.JPG | Takeaway | CC BY-SA 3.0 | 30–31 Dec 2011 · Maejantai, Chiang Rai | 73; Short 3 | 1920 px; **check for faces** (finding 8) |

### 7.2 Also used: FACTCHECK §5 ✅, outside the brief's list (owner to confirm, §13)

| Key | Exact Commons file | Author | Licence | Date | Scenes | If not approved |
|---|---|---|---|---|---|---|
| `p_buddha` | Golden Triangle Buddha.jpg | Doug youvan | public domain (self-release) | Nov 2003 | 3 | scene 3 uses `p_pano` (a new crop) + the weights only |
| `p_weights` | Opium-related items - Mekong Basin Civilization Museum (2021) - img 01.jpg | Chainwit. | CC BY 4.0 | 25 Oct 2021 | 3 | scene 3 becomes a type card "Hall of Opium · opened 2003" over `p_pano` |
| `p_green` | Marshall Green.png | US Government | public domain | 1965 | 47; Short 1 | type only: "Marshall Green, senior US diplomat for East Asia" |

### 7.3 Needs licence check (not used; listed for later)
FACTCHECK §5 did not check these; RESEARCH lists them with plausible licences. **Do not use until checked.**
- Maejantai Chiang Rai province 04.JPG / 05.JPG / 06.JPG (Takeaway, CC BY-SA 3.0): the nursery, the cherries, the valley
  (73, 75).
- Map by the US Army Map Service - F-47 K - Kengtung … txu-pclmaps-oclc-6633879-kengtung.jpg (public domain): a base for
  map K.
- Burma - Map of Frontiers, Railways, Motor Roads, and Pack Roads (UK World War II poster), circa 1941 (44268345).png
  (public domain): the caravan pack roads (39, 64).
- Narcotics growing areas and trafficking routes, 1993 - (world map). LOC 2010585496.jpg (public domain).
- Mae Sai and Tachilek Border Towns 20250118.jpg (CC BY 4.0): today's border (66, Short 3).
- Golden Triangle 1.jpg, Golden Buddha in Golden Triangle.jpg (Douglas Perkins, CC BY 4.0).
- Sop Ruak-02.jpg (three-countries sign, CC BY-SA 4.0); Ruak River 2.jpg (CC0); Chiang Saen Checkpoint Laos Crossing
  3.jpg (CC0).
- Patna EIC opium crates in museum in Hong Kong.jpg (CC0); Voyage d'exploration en Indo-Chine … v 1 111.jpg (Garnier,
  1873, public domain).
- Civil Air Transport Cigarette Lighter - Flickr - The Central Intelligence Agency.jpg (public domain): the right airline
  for 1951, if the owner wants an object in scene 30.
- 2019 01 Martyrs' Memorial Hall of the KMT Doi Mae Salong 01.jpg (CC BY-SA 4.0); Mae salong view 01.jpg.
- Opium poppies, Ipsden, Oxfordshire - geograph.org.uk - 4542120.jpg (UK field, labelled as such).
- ⚠️ in FACTCHECK: Burmese troops surveying the Burma–China border in 1954.png; Golden Triangle Monument at the Mekong
  River.jpg.

**Rejected (FACTCHECK §5):** Khun Sa 1974.jpg; the 1954 Hmong family photo; Young MTA Recruits.jpg; Kings Romans tower …
Mot Dang; Collecting the latex from the opium poppy capsules.jpg; any GTSEZ self-promotional upload.

**Photo safety rules applied:** no faces of farmers or minors; crowds only at a distance (66); no drug use, seizure,
laboratory or latex images; no images of violence or of the 2011 victims; no portrait of any living person; no company
or casino-owner name or logo readable (82: check signs).

---

## 8. Illustrations (drawn by the pipeline; no AI images)

Every drawn picture carries a burned-in **Illustration** label for its whole time on screen. None is made to look old.

| # | Illustration | Scenes | Engine | Spec |
|---|---|---|---|---|
| I1 | The lost army: four stick soldiers with peaked caps and packs on a hill path, **no weapons** | 7, 87; Short 2 | `art/lost_army.svg` (doodle style, cream paper) | KMT blue caps; no faces; a dotted path; hills |
| I2 | Caravan, soldier, farmers and poppies | 32; Short 2 | `stick`, doodle | mule caravan (existing prop), blue-capped figure, grey farmers, poppy plants (G9) |
| I3 | A poppy plant: flower and a whole capsule | 14 | `art/poppy.svg` | botanical doodle; **no cuts, no sap, no hands** |
| I4 | The opium chain: merchants in government-held towns → militia convoys → Thai border | 67 | `stick`, doodle | grey merchants by a house, a khaki-capped convoy figure with mules carrying sacks, a border-post sign; no faces |
| I5 | The system ring (seven actors, no centre) | 86, 88, 90; carousel 5 | `stick`, doodle | see 86; coins in 88; the "empire" chip in 90 |
| I6 | The "19__" decision card | 7, 87 | `art/decision_card.svg` | a plain document shape with a round seal and "19__"; no real text (not an illustration of the past, a graphic: no label needed) |
| I7 | Runway and parachute icons | 28, 30 | `art/runway.svg`, `art/parachute.svg` | small map icons inside a motion graphic (no label needed) |

**AI reconstructions: none.** The owner asked for stick figures or maps for the gaps (Shan State poppy fields, 1950s
troops). Never reconstruct: the 1967 battle, the 2011 killings, executions, laboratories, drug use, any named person.

---

## 9. Numbers

| Scene | Figure | Colour | Tag | Animation |
|---|---|---|---|---|
| 22 | about ¼ of the colony's budget | terracotta | ESTABLISHED | fade up |
| 24 | ≈ 30 tons a year | terracotta | ESTIMATE | fade up |
| 34–35 | 59 · 0 · 1 | slate | ESTABLISHED | bars grow; callout on the 1 |
| 63 | 1963 | gold | ESTABLISHED | "19__" dissolves to "1963" |
| 71 | 836 t → 2,340 t | terracotta | ESTIMATE | bars grow |
| 72 | > 50% | terracotta | ESTIMATE | fade up |
| 75 | about one-third → about 5% | terracotta | ESTIMATE | bars grow |
| 78 | 30,200 → 40,100 ha; 423 → 790 t | terracotta | ESTIMATE | bars grow |
| 79 | 1,080 t vs about 330 t | terracotta | ESTABLISHED (UNODC's ranking) | bars grow |
| 80 | 58,100 vs just over 43,000 ha; ≈ 980 vs ≈ 1,466 t | terracotta | ESTIMATE | slide in |
| 81 | 171.5 · 236 · 349 t seized | silver | ESTABLISHED | bars grow |
| Short 3 | 13 Chinese sailors killed (2011) | white | ESTABLISHED | **static fade, no count-up, music out** |

### 9.1 The reveal, frame by frame (scenes 61–64, about 7:42–8:18)
1. **61 · "Why not drugs?"**: both name cards dim to 40%; the question sits across them.
2. **62 · "the clearest answer"**: the promise card from scene 9 returns, same design ("19__ · ???"), slow push-in.
   Paper rustle; one low piano note; the bed falls to a single held tone.
3. **63 · the line start**: "19__" dissolves into **1963** (gold, Lilita 220) with a light ting. The label "Ka Kwe Ye
   (‘defence’) militias" fades in; then the three chips on *militias*, *roads* and *rebels*. ESTABLISHED appears at
   once with the three sources. Small "summary by RBS, not an original document".
4. **S2 (2 s)**: nothing new; a very slow push (1.00→1.03).
5. **64**: map R: the slate government roads draw, terracotta dots begin to move on them, "1963–1973", then the stamp
   "disbanded 1973".

---

## 10. Platform pieces

### 10.0 One shared design: thumbnail and carousel slide 1 (FORMAT §2: no Reel cover is made unless the owner asks)
- **Photo:** `p_pano`, the river bend with three countries; a warm grade only (no fake age).
- **Lockup:** title in Lilita, one word in gold; a small gold triangle icon (three lines, not drawn on the landscape)
  beside the title.
- **Colours:** ink background `#0E1218` behind the type band; gold accent; nothing else.
- **RBS mark:** small logo in a corner on every still (bottom-left on the thumbnail, so YouTube's timestamp corner stays
  clear). Videos keep the corner logo and the 16% centre watermark.

### 10.1 YouTube thumbnail (1280×720, 2–4 words, real credited photo; bottom-right clear)

| Version | Words | Image | Layout |
|---|---|---|---|
| A (main) | **Who *built* it?** (3) | `p_pano`, crop on the confluence | title left, 3 lines max, Lilita about 130 px; the gold triangle icon above the title; credit line tiny bottom-left "Photo: Douglas Perkins / CC BY 4.0" |
| B | **Not one *cartel*** (3) | `p_ciamap`, crop on mainland Southeast Asia | title right over a dark band; the map's "1989" area visible; credit "US CIA map, 1989 · Library of Congress" |
| C | **Named after *gold*?** (3) | `p_siammap`, crop on the Shan States and Siam | title left; credit "Encyclopaedia Britannica map, 1890s (public domain)" |

All three stay readable at 168×94; no arrows, no faces, no claim beyond the script. Never "Myanmar" in giant type.

### 10.2 The 3 Shorts (vertical 1080×1920, 45–70 s), folder `episodes/shorts-11-golden-triangle/`
Built like `shorts-10-price-of-green`: a separate folder whose `make_episode.py` imports the scene builders from this
episode's `story.py` (`L`, `ov`, `terrain`, `tl`, the place constants) and its own new lines from `lines.SHORT_LINES`.
Vertical settings: `subtitle_my_top: 1282`, `subtitle_my_pop: false`, `subtitle_my_box: false`; a 2 s end card "Full
story on RBS" with the shared lockup. Words on screen in the first second, a new visual every 1–2 s, the hook line as
the `hook` header.

**Short 1 · "Why Is It Called the Golden Triangle?"** (≈ 58 s; any time)

| Line | Visual (vertical) | Tag |
|---|---|---|
| 1 hook | "Named after *gold*?" at 0 s over `p_pano` (height-fit, slow pan) | — |
| 2 context | map T vertical: terrain from Southeast Asia to the tripoint; "Myanmar", "Laos", "Thailand" on their banks; chip "Southeast Asia" | ESTABLISHED |
| 3 | `p_ciamap` vertical crop on the region; caption "CIA map, 1989 · Library of Congress" | ESTABLISHED |
| 4 | big "Paid in *gold*?" with a doodle gold-bar icon (coin prop) | DISPUTED |
| 5 | quote card "…for bars of pure gold, hence the area's nickname" · "Bertil Lintner, 2000" | ATTRIBUTED |
| 6 | `p_green` framed (≤ 2×) + "July *1971*", the name typing on | ESTABLISHED |
| 7 | flat map: the gold triangle draws; China dims | ATTRIBUTED |
| 8 | two stacked cards "2000" / "2022 · the same author" | DISPUTED |
| 9 | `p_ciamap` + "A Cold War *name*" | OPINION |
| 10 | question card "Which place name surprised *you*?" + end card | — |

**Short 2 · "How the Cold War Changed Myanmar's Borderlands"** (≈ 63 s; any time; stops before 1963)

| Line | Visual | Tag |
|---|---|---|
| 1 hook | "A *secret* war" at 0 s; a white dashed air route draws across a vertical East Asia world map | — |
| 2 context | map K vertical: Yunnan → Shan State, blue route and soldier icons; chips "Shan State · eastern Myanmar" and "Southeast Asia" | ESTABLISHED |
| 3 | air route Thailand → Mong Hsat (white dashed); Korea fills, "Korean War, 1950–53" | ESTABLISHED |
| 4 | doodle I2: caravan, poppies, "several-fold · estimates differ" | ATTRIBUTED · ESTIMATE |
| 5 | quote card "In these mountains, the only money is *opium*." (Duan Xiwen, 1967) | ESTABLISHED (quote) |
| 6 | the UN tally bars, vertical: 59 · 0 · 1 (on screen the full tally) | ESTABLISHED |
| 7 | world arc to Taiwan + "thousands stayed" marker | ESTABLISHED |
| 8 | card "A *foreign* army" · "Alfred McCoy and other historians" | ATTRIBUTED |
| 9 | question "Criminals, or the *Cold War*?" + end card | — |

**Short 3 · "Three Countries, One Complicated Border"** (≈ 65 s at voice speed 1.13; post after the documentary)

| Line | Visual | Tag |
|---|---|---|
| 1 hook | "*3* countries · 1 river" at 0 s over `p_pano` (vertical pan, three rings on the banks) | — |
| 2 context | map T vertical: the tripoint with the Mekong traced; "Southeast Asia" chip | ESTABLISHED |
| 3 Thailand | `p_coffee` (crop) + chips "1958: opium smoking banned" and "very little poppy today (UN surveys)" | ESTABLISHED |
| 4 Laos | world map: French Indochina, Laos outlined; "about ¼ of the budget" | ESTABLISHED |
| 5 Laos today | `p_sez` → `p_kapok` → `p_signs`, 1.5 s each; card "2018 · sanctioned by the US Treasury · alleged drug, human and wildlife trafficking" on *sanctioned*, then "the company rejected the allegations" on *rejected*, **same size, both on screen together** | ATTRIBUTED |
| 6 Myanmar | map U vertical: chip "fighting spread after the 2021 military takeover"; Shan State terracotta, "58,100 ha · the most in 20+ years (2026)", "Data: UNODC" | ESTIMATE |
| 7 China | a flat river map with the Mekong coming down from China; date card "5 Oct 2011" (white, static); "13 Chinese sailors killed" (white, static, **no count-up, music out**); then "since Dec 2011: joint patrols · China · Laos · Myanmar · Thailand". **No boats, no victims, no executions** | ESTABLISHED |
| 8 | question "Can one country *fix* it?" with four country chips (no flags) + end card | — |

### 10.3 Instagram carousel: 8 slides, 1080×1350 (texts from SCRIPT-DRAFT; `stills.py` layouts)
One grid: 64 px margin; header band y 64–220 (Caveat kicker + Lilita title); body y 240–1150; source band y 1180–1260 in
Fredoka 26 px; RBS mark bottom-right; "n/8" bottom-left; ink background. Post after the documentary (slide 4 shows 1963).

| # | Layout | Visual |
|---|---|---|
| 1 | `cover` | the shared design (§10.0): `p_pano`, "Who built the Golden *Triangle*?", line "Not one cartel. Seventy years of war, states and markets." |
| 2 | `map` | map T as a still: Myanmar, Laos and Thailand at the Mekong (flat map with the Mekong, G3), the confluence pin; "no fixed border; definitions vary"; "Map: RBS" |
| 3 | `fact` | `p_patna` small at the top with its credit; the five dated facts (the UN line reads "must be disarmed and interned, or leave"); the UN tally "59–0–1" as a small slate bar strip; ESTABLISHED |
| 4 | `timeline` | the eight dates from the script (first: "1839–42 First Opium War"), **1963 highlighted in gold**; ESTABLISHED |
| 5 | `fact` | the system ring (I5) rendered as a still, **Illustration** label; ATTRIBUTED on the profit line |
| 6 | `numbers` | land: Myanmar 58,100 ha · Afghanistan just over 43,000 ha; opium: Myanmar ≈ 980 t · Afghanistan ≈ 1,466 t; meth **seized** 2025: 349 t; ESTIMATE / ESTABLISHED tags; the italic note "estimates or seizures, not total production" |
| 7 | `sources` | the source list from the script |
| 8 | `end` | `p_pano` graded, "An empire without an *emperor*", the question, save / share / "Full documentary on RBS" |

---

## 11. Pipeline gaps to build (Production or Engine)

`story.py` builds **today** without any of these (its `SIMPLIFIED` list says what each fallback loses). Ordered by value.

| # | Gap | Spec |
|---|---|---|
| G1 | **Theme "triangle"** | Copy `THEMES["jade"]` in `scenes.py`; colours from §2.2 (accent key `gold` = `#E9B949`; add keys `opium`, `meth`, `kmt`, `us`, `state`, `armed`, `river`, `jade`, `grey`, `red`). Override the Anton titles of `terrain` and `versus` with Lilita/Fredoka, as "jade" does for `reel` |
| G2 | **Terrain: rivers, country fills, routes, areas, outline** | In `motion.scene_terrain`: `rivers: [{name, at, color, label}]` traced from the map folder's `rivers.json` (draw-on at `at`); `countries: {name: colour}` filled from `neighbours.geojson` in relief pixels (so Laos and Thailand get their colours); `routes: [{coords: [[lon, lat], …], color, dash, at, arrow, icons}]`; `areas: [{center, r_km} or {coords}, color, hatch, label, at}]` for "approximate" halos; `outline: {coords, dash, at, note}` for the Golden Triangle's loose dashed outline. Used by 5, 11–13, 27–28 (preferred), Shorts 1–3 |
| G3 | **Flat map: rivers, cue-timed routes, arrowheads, areas** | `pipeline/data/rivers.geojson` (Natural Earth 10m rivers, public domain, lon/lat; Mekong, Lancang, Salween, Irrawaddy); `map_svg` keys `rivers: [names]`, `routes[].at` (cue) with `arrow: true`, `areas` (as G2). Optional `pipeline/data/yunnan.geojson` (Natural Earth admin-1) for a faint Yunnan outline (26–27). Used by 27–30, 39, 48, 55, 57–58, 64, 69–70, 74, 80, 94, carousel 2 |
| G4 | **World map: hex colours and stamps** | `world_svg` arcs and markers accept any hex (today only gold/red/teal/blue/white: KMT blue and white work, `#E8875B` does not); `stamps: [{lon, lat, text, at}]` small chips for scene 20 |
| G5 | **`board` scene (the evidence board)** | Three rows: `rows: [{tag, text, at}]`, pill colours from `evidence.TAGS` plus a grey "NO RELIABLE EVIDENCE" pill; `focus: [{row, at}]` to re-glow a row. Scenes 41–42, 46 |
| G6 | **`versus` without "VS" and marks; quote style** | `vs: false`, `marks: false`, `head_colors` per card, Fredoka text, optional `foot` (source line under each card), optional `badge: {text, at}` landing on both cards (65), `dim_at` (61). Scenes 43–44, 50, 59–61, 65 |
| G7 | **View pan, cut to black, strike-through** | `bg.pan: ["0% 50%", "100% 50%"]` (panorama pan across the scene); overlay kind `black` (full-frame black at `at`, text above it) for 6; overlay option `strike: true` (red line through a chip's text) for 59–60 |
| G8 | **`bars` panels** | `panels: [{title, unit, bars: […]}]`: two independent bar groups side by side, each with its own unit and scale, entering at their own `at`. Scenes 78, 80; carousel 6 |
| G9 | **Stick props** | `poppy` (plant with flower and a whole capsule; `grow` animation; no cuts), man accessory `cap` (peaked cap, KMT blue) and `pack`, `plane` (unmarked cargo plane), `crate` (with parachute). Doodle style |
| G10 | **Art files** | `art/lost_army.svg`, `art/poppy.svg`, `art/decision_card.svg`, `art/runway.svg`, `art/parachute.svg` (§8). `story.py` already points at them; the build needs them in `episodes/16-golden-triangle/art/` |
| G11 | **Chaptered music, silences, effects** | As episode 15's G11 (not built yet): `music.py` sections with 2 s crossfades, drop-outs and a held note (62–63); `sfx.py` synthesised `water`, `wind`, `paper`, `stamp`, `footsteps`, `hooves`, `hum`, `lownote`, `ting` at −30 dB; `pause` and `music_out` already exist |
| G12 | **Stills: the gold triangle icon and the panorama crop** | `key_art` option `icon: "triangle"` (three gold strokes beside the title); thumbnail variants B and C with a dark type band; carousel slide 2 needs the flat map with the Mekong (G3); slide 5 needs the ring rendered as a still |
| G13 | **Paper fold transition** | as episode 15's G9 transition: doodle scenes enter and leave with a cream `#FBF5EA` fade and the paper sound |
| G14 | **End-card slots** | as episode 15's G14: empty framed areas where YouTube's end-screen video and playlist elements go |
| G16 | **Schematic blocks (76)** | a `story` beat `blocks: [{label, size, color}]` drawing two unscaled rectangles with the fixed note "schematic · not to scale" |
| G15 | **UNODC flow map (data-gated)** | When Research names the UNODC report and figure behind the owner's screenshot, redraw its arrows on map S/U (flat map routes), "Data: UNODC [report, year] · boundaries are not authoritative". Not before |

Required files that are not code: `episodes/16-golden-triangle/images/` (the 14 keys in §7.1–7.2, downloaded at full
resolution with `python3 -I`, plus `credits.json`); `art/` (G10); `episodes/shorts-11-golden-triangle/`.

---

## 12. Frame checklist for Production

Check these frames on the `--fast` render first, then the full render.

**Brand and safe zones**
- [ ] Logo top-right on every frame; nothing at x > 1740, y < 160 (16:9). Centre watermark at 16% on every frame.
- [ ] No overlay in the subtitle band (16:9 y > 760; vertical y 1230–1700). English and Burmese never collide.
- [ ] Burmese is still (no pop, no box), broken at `|`; **Khun Sa, Lo Hsing Han and Kuomintang in Latin letters**;
      ဆီယမ် for Siam (21); ရွှေတြိဂံ for Golden Triangle.

**Evidence**
- [ ] Every fact's tag and source line appear within 1 s of the fact; no research-row codes (G01, K23…) on screen.
- [ ] 32, 67, 86, 88, 90, 7 (shot 2), 14 (shot B), 87 (shot 2): the "Illustration" label is visible the whole time.
- [ ] 34 says "typeset by RBS"; 63 says "summary by RBS, not an original document".
- [ ] 43 and 44: the two quote cards are the same size and style, side by side, both tagged DISPUTED; no VS badge,
      no tick or cross.
- [ ] 83: the sanction and the rejection are on screen together, the same size, and "an official allegation, not a court
      finding" is readable. No company or person named; no logo readable in 82.
- [ ] 79–80 and Short 3: Myanmar is never called "the largest producer" in the present; 81 says "seized".

**Truth and safety**
- [ ] 3: the weights caption names the Mekong Basin Civilization Museum, Chiang Rai (finding 2).
- [ ] 7 and 40: the Air America cap is captioned "Laos, 1960s"; it never appears in 30, 38 or Short 2 (finding 1).
- [ ] 14: no poppy photo; the drawing shows no cuts, sap or hands.
- [ ] 47: Marshall Green's photo no larger than 2×; the words say "credited to", never "coined by".
- [ ] 56–61, 65: no portrait of Khun Sa or Lo Hsing Han; Lo Hsing Han has no birth year.
- [ ] 57–58: the battle site is not named; no bombs, blasts or fire drawn.
- [ ] 66: the 1985 bridge crowd is at a distance; no face readable at 1080p.
- [ ] 69: "1988 · uprising crushed" is text only; no crackdown image.
- [ ] 73: no readable face in the Maejantai crop (finding 8).
- [ ] Every map: "directions only" / "schematic" / "approximate, not a boundary" notes where §5 asks; Laos, Thailand and
      Myanmar on their correct banks; no area figure for the Golden Triangle.
- [ ] Short 3 line 7: white static text, no count-up, music out, no boats or victims.

**Motion** (no still held over 5 s; something new every 3 s)
- [ ] Check especially 1–2 (16 s), 14, 34–35, 50, 63, 66, 76, 78, 80, 81, 82, 89, 90, 91, 94.
- [ ] 11 → 12 → 13 is one continuous camera flight, no fade.
- [ ] The reveal (§9.1): "19__" becomes "1963" at the start of line 63; then 2 s of silence with a slow push.

**Sound**
- [ ] One bed, ducked to about −27 dB; S1–S3 where §3 says; no effect over 58, 69 or Short 3 line 7.

**Stills**
- [ ] Thumbnails A, B, C: 2–4 words each, readable at 168×94, bottom-right clear, credit present, RBS mark present.
- [ ] Carousel: 8 slides at 1080×1350, RBS mark on each, slide 1 matches thumbnail A, Illustration label on slide 5.

---

## 13. Decisions for the owner

1. **Three FACTCHECK-confirmed images outside the brief's list** (§7.2): the riverside Buddha (3), the opium weights (3)
   and Marshall Green's photo (47, Short 1). All are ✅ in FACTCHECK §5. Use them? If not, the fallbacks in §7.2 apply.
2. **Scene 94:** a map (default) or episode 15's jadeite vase (licence-checked for episode 15, CC0) for the jade side?
3. **Thumbnail order for A/B testing:** A "Who built it?" (panorama) as main; B "Not one cartel" (CIA map); C "Named after
   gold?" (Britannica map). Change the main if you prefer another.
4. **Optional flow map (G15):** only if you can tell us which UNODC report your screenshot comes from (its title or
   footer line). Until then no drug-flow arrows are drawn.
