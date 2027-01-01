# Visual plan: THE POISONED RIVER (episode 19, How Mines in Myanmar Are Linked to Arsenic in Thailand's Rivers)

Creative Director agent (`rbs-creative-director`) · 1 Jan 2027 · stage 5 of the Blueprint workflow.

**Inputs:**
- Docs: `docs/BLUEPRINT.md`, `docs/BRAND.md`, `docs/FORMAT.md`, `docs/ENGINE.md`, `analytics/LEARNINGS.md`.
- Episode: `SCRIPT-DRAFT.md` (owner approved 1 Jan 2027, all defaults), `lines.py` (108 documentary lines, 31 Shorts lines),
  `BRIEF.md` (the owner's photo decisions, binding), `RESEARCH.md`, `FACTCHECK.md` (PASS; caption and label rules), the owner's
  screenshots in `images/raw/`.
- Owner direction, 31 Dec 2026 – 1 Jan 2027: photos "are just for an example" and carry an on-screen **Example image** label;
  no stock photos; faces **lightly blurred**.
- Model: episode 18 (`episodes/18-mekong/` and `episodes/shorts-13-mekong/`), copied structure for structure.

**Status: PLAN, built.** `story.py`, `draw_art.py` (57 drawings in `art/`), `prep_photos.py` (10 photos in `images/`), the
zoom-10 relief in `map/`, `make_episode.py` → `episode.json`, and `episodes/shorts-14-poisoned-river/` are written and run.
Test renders only (silent, `--fast`, single scenes, in a scratch folder): scenes 1, 14, 15, 44, 58, 63, 75, 87, Short 1, and all
stills. Nothing is committed; the full video is not rendered.

| | |
|---|---|
| Documentary | **108 lines → 106 scene entries**, 16:9. Two bars scenes carry two lines each |
| Runtime | **about 13:30** at voice speed 1.12 (2,114 words). The reveal (scene 75, L76) is at **about 9:19 (69%)**; the envelope that promises it is on screen at **0:49**, and a gold "coming up · what the fingerprints showed" chip at **0:58** (again at 1:12) |
| Shorts | 3 vertical Shorts (`short-taps`, `short-measured`, `short-fingerprints`), 190–196 words, about 75–81 s with the 1 s end hold. Short 3 gives away the reveal: post it **after** the documentary |
| Stills | Thumbnails A "WHOSE ARSENIC?", B "TAPS TURNED OFF", C "ACROSS THE BORDER" (1280×720); key art; 8 carousel slides (1080×1350); a Facebook photo story (8 photos, only if the owner accepts the screenshot licences) |
| Owner photos | **10 used of 12.** Five only as face-blurred derivatives (`o_<key>_fb.jpg`). `river_aerial_dusk` and `open_pit_mine` are never used. Every photo shot is labelled **Example image** |
| Drawn art | 57 SVGs (`draw_art.py`), each burned-in **Illustration** when on screen. No AI images, no fake age, no skulls, no victims' faces |
| Pipeline changes | 6, all opt-in (§11). Older episodes are unaffected |

---

## How to read this plan

- **Times** are estimates (spoken forms at 2.8 words/s, plus 0.25 s gaps and the scripted pause). Production re-times from
  `timing.json`; every entry is cued to a word.
- **Entry cues** are written as ("anchor"). In `story.py` they are `"@anchor"` cues, or `"@#k"` for the start of the scene's
  k-th line (here: "line k start").
- **Robustness (as ep18):** `story.py` never refers to a line by number. Each scene finds its narration by its opening words.
  The cold open, the closing lines and each Short's first and last lines are assembled from whatever `lines.py` holds. A line no
  rule recognises gets a safe fallback visual; a re-written cue word falls back to its line start; both print a warning
  (`python3 episodes/19-poisoned-river/story.py`). Today: **no warnings**.
- **#** is the `story.py` scene entry; **L** is the line number in `lines.py`. The script's scene numbers differ slightly (for
  example, the script's "scene 64" Kachin photo is entry 63 here).

---

## 1. Findings that change the draft's visual notes

1. **Photos are examples, never evidence.** Every owner photo shot sets `reconstruction: "example"` (a new opt-in label, §11),
   so "EXAMPLE IMAGE" is burned in while the shot shows, and its caption reads "Example image: <description> · <credit>". A still
   refuses to build if the label does not render.
2. **Faces.** The five photos with people (`sampling_boat`, `riverbank_boat`, `officials_sampling`, `sediment_sampling`,
   `fishers_boat`) are used only as `o_<key>_fb.jpg` with a light elliptical blur (§7.2). The originals are in
   `NOT_ON_SCREEN`; `own()` and `check_files()` refuse them. `riverside_farm`'s worker faces away: no blur needed (checked).
3. **The Kachin photo.** `mine_valley_kachin` appears once (entry 63), as a framed inset on a flat Myanmar map with Kachin lit,
   never on a terrain map or beside the Sai schematic. `check_files()` enforces this.
4. **No control lines, no fake headlines.** Who controls the Kok headwaters is shown as two overlapping dashed halos labelled
   "shared control, per SHRF · area approximate", never as a front line. "The story most people heard" (entry 72) names the
   outlets; it does not mock up headlines.
5. **The three rivers are drawn approximately.** There is no Kok, Sai or Ruak line in `pipeline/data`. Each is a polyline
   checked against the relief and the Natural Earth border (the Sai and the lower Ruak follow the border; the Kok and the Ruak
   end on the Natural Earth Mekong). Every map with them says "drawn approximately"; sample points say "schematic".
6. **Numbers as bars, to scale.** The measurements (entry 46) use a linear × scale with a dashed 1× line (new `ref`, §11). The
   fingerprints (entry 75) use a fixed 0–100% scale (new `max`) with bar length at the middle of each reported range, and the
   range as the label.
7. **Wells are not a "side".** The groundwater result (9 of 133 wells) is a view with a note "wells, not rivers", not a bar next
   to the river readings.
8. **No world shading for 140 million.** WHO's 70+ countries are not listed in a form we can map; entry 31 shows the number
   over a neutral world map.
9. **The walkers are faceless.** The stick `crowd` prop draws faces, so the march (entry 58) uses eight `faceless` walkers.

---

## 2. Design system for this episode

### 2.1 Two visual worlds
- **Evidence world** (dark ink, theme "arsenic"): maps, bars, boards, documents, numbers. Every fact carries a tag and a source.
- **Example world**: the owner's photos, contained at about 1:1 over a blurred fill with a slow push (1.00 → 1.05), always
  labelled "Example image". The drawings (Illustration) sit between the two: flat RBS line art, never photo-like.

### 2.2 Theme "arsenic" (new, opt-in; based on "pyu") and colour meaning (fixed for the whole film)
| Meaning | Colour |
|---|---|
| Highlighted word, envelope seal, "fingerprints" bookmark | gold `#E3B04B` |
| Kok · Sai · Ruak · Mekong (one colour per river, all film) | `#6FC3DF` · `#4FD1A5` · `#A8C66C` · `#CFE3EC` |
| Cloudy water, sediment | mud `#B48A57` |
| **Above the limit** (the only use of the warning colour) | coral `#F0775E` |
| Within the limit; the 1× line | pale `#DDE6EC`, white dashed line |
| Gold mining · rare-earth mining | `#F2C94C` · `#C58CF0` |
| Chemicals · unknown / not published | `#F3EEE4` · grey `#8C98A4` |
| Countries (neutral tints, never coral) | Myanmar `#C9A66B`, Thailand `#E5A0B8`, Laos `#B9A3E8`, China `#8FA3D9` |
| Second "shared control" halo (not a flag colour) | `#9FB8D0` |

### 2.3 Evidence on screen (`"evidence_style": "rail"`)
Each line carries its tag and source in the top rail. New words (opt-in): **MEASURED** (teal, a test result) and **UNCERTAIN**
(amber, not known yet), next to ATTRIBUTED, ESTABLISHED, DISPUTED, ESTIMATE and OPINION. The pill prints the qualifier, so
"ATTRIBUTED (suspected)" and "MEASURED (known)" read as the owner's three kinds. The three-kind board (entries 85–89) is the
film's summary; a persistent three-tag rail was not built (the per-line rail already carries the tag).

### 2.4 Safe zones (16:9)
Titles top-left (y 150–300); top-right is the logo and the rail; a gold "fingerprints" bookmark chip sits at x 1690, y 176 from
entry 10 to the reveal (not on bars, boards or the stick scene). Captions at y 668–720; subtitles below y 760 (English) with
Burmese under them. The centre stays readable for the watermark.

### 2.5 Motion and transitions
A visual change every 1–3 s in the cold open, every 2–5 s after. Maps move by camera keyframes (`cam_t` on words); rivers draw
on their names; halos and dots pop one by one; bars grow on their words. Cuts between photos; wipes from a drawing to a photo;
whips only in the cold open and the Short hooks. Chapter cards are quick (the title shrinks to the corner after 0.8 s).

---

## 3. Sound design

- **Bed:** one original orchestral bed (`music.py`, `orchestral`), −30 LUFS under the voice (Shorts −29), darker from Chapter 6.
- **Accents (small, −18 to −24 dB):** water trickle when a river draws; wind on camera rises; paper rustle on drawings and
  documents; soft ticks on pins, halos, rows and chips; a low pulse under the ≈30× and ≈9× numbers; a timpani hit on the title;
  footsteps under the march.
- **The reveal:** the envelope rustle, the Sai bars grow on "two-thirds", a soft bell at the end of L76 (`bell: "end"`), then
  one beat of silence (`pause: 1.0`) before the Kok rows.
- **Silence beats** (bed dips 3 dB for about 1 s): "Owners unknown", "Exposure route not established", "Who can order it to
  stop?", "No mine confirmed stopped".
- No alarms, sirens or horror stings: the subject is poison, the tone stays calm.

---

## 4. The documentary, scene by scene (16:9)

Columns: **# · time · L** | purpose | layout and items (entry cue) | evidence | transition · sound. Generated from `story.py`
(1 Jan 2027), so the items and cues are exactly what will render.

### Cold open · the global question (assembled by `cold_open()`) · 0:00–0:55

| # · time · L | Purpose | Layout and items (entry cue) | Evidence | Transition · sound |
|---|---|---|---|---|
| 1 · 0:00 · 1 | Hook on frame 0: rivers that begin elsewhere | reel: o_river_town_aerial (Example image); text “Rivers that *begin* somewhere else” (-0.6 s); chip “millions of people” ("Millions"); chip “another country upstream” ("another country") | ESTABLISHED | cut in · bed at full level |
| 2 · 0:05 · 2 | The global question: mining, your water | reel: tap_river (Illustration); chip “minerals the world needs” ("minerals"); text “Linked to *your* water?” ("linked"); note ““linked”: not proven · arsenic: a poison” ("arsenic") | — | wipe · low drone |
| 3 · 0:13 · 3 | Locator: Mae Sai on the Thai-Myanmar border; taps off | flat map [97.0, 16.5, 102.5, 22.5]; marker Mae Sai ("Mae Sai"); chip “Nov 2026” ("November"); text “*14* villages · taps off” ("fourteen villages"); img tap_off (Illustration) ("turned off"); chip “Thailand” ("Thai town"); chip “Myanmar (Burma)” ("also called Burma"); note “Map: RBS · borders: Natural Earth” (line 1 start+1) | ESTABLISHED | map slide · tap squeak (soft) |
| 4 · 0:23 · 4 | The number: ≈30× at the waterworks | reel: o_sampling_boat_fb (Example image); text “≈ *30×* the limit” ("thirty times"); note “river water at the local waterworks, not water from the…” ("local plant") | MEASURED | cut · low pulse |
| 5 · 0:29 · 5 | Scale: 20,000+ households | story value “20,000+” (households in those villages · government figure); img icon_tap (0.4 s) | ESTABLISHED | cut · soft tick |
| 6 · 0:34 · 6 | The suspected sites upstream | reel: o_mine_satellite (Example image); chip “upstream · across the border” ("Upstream"); text “*33* suspected sites” ("thirty-three"); note “no site in this picture is marked as a polluter” ("suspected mining+0.4") | ATTRIBUTED | whip · wind |
| 7 · 0:38 · 7 | The dispute, fair to both sides | versus “Whose *arsenic*?”: Thailand / Myanmar | DISPUTED | card slide · none |
| 8 · 0:43 · 8 | Title card, then the question | reel: o_mine_satellite (Example image); text “THE POISONED *RIVER*” (0 s); text “Who is *responsible*?” ("who is responsible") | — | timpani hit · bed lifts |
| 9 · 0:49 · 9 | Plant the reveal: the sealed envelope | story big “Chemical *fingerprints*”; img envelope_sealed (Illustration) ("fingerprints"); chip “late 2026 · Thai researchers” ("Thai researchers"); chip “not the story most people had heard” ("not the story") | ATTRIBUTED | paper rustle |

### Promise · 0:57–1:16

| # · time · L | Purpose | Layout and items (entry cue) | Evidence | Transition · sound |
|---|---|---|---|---|
| 10 · 0:57 · 10 | The promise: three kinds of evidence | view “From the mines to the *taps*”; img hills_to_tap (Illustration) (0.2 s); tag MEASURED ("measured"); tag ATTRIBUTED (suspected) ("suspected"); tag UNCERTAIN (unknown) ("nobody knows"); chip “coming up · what the fingerprints showed” (line 1 start+1.0) | — | paper slide · three soft ticks |
| 11 · 1:10 · 11 | Tests real, sources not proven; reveal promised again | story big “Tests: real · Sources: not yet *proven*”; tag MEASURED ("tests are real"); tag ATTRIBUTED ("source+0.2"); tag UNCERTAIN ("not yet proven"); chip “coming up · what the fingerprints showed” (line 1 start+2.4) | UNCERTAIN | cut · gold shimmer on 'coming up' |

### Chapter 1 · The River · 1:17–2:18

| # · time · L | Purpose | Layout and items (entry cue) | Evidence | Transition · sound |
|---|---|---|---|---|
| 12 · 1:17 · 12 | Chapter 1: world locator (context ladder) | world map (hex); marker Myanmar (Burma) ("Myanmar is"); marker India ("between India"); marker China ("China"); marker Thailand ("and Thailand"); chip “Southeast Asia” ("Southeast Asia") | ESTABLISHED | swell · chapter sting |
| 13 · 1:21 · 13 | The tripoint: Mekong and the Golden Triangle | terrain z10 relief, camera (100.5, 19.0) z0.18 tilt 0 → (100.08, 20.35) z0.9 tilt 30; label Thailand (0.6 s); label Myanmar (0.8 s); label Laos (1 s); label Mekong ("the Mekong"); label Golden Triangle ("Golden Triangle") | ESTABLISHED | camera fly-in · water swell |
| 14 · 1:29 · 14 | The three rivers, drawn one by one | terrain z10 relief, camera (100.0, 20.35) z1.05 tilt 24 → (99.75, 20.35) z1.0 tilt 26; 3 river lines; label Kok ("the Kok"); label Sai ("the Sai"); label Ruak ("the Ruak"); note “Kok, Sai and Ruak drawn approximately” ("the Kok+0.5") | ESTABLISHED | river draw · water trickle |
| 15 · 1:34 · 15 | They rise in Shan State (wide relief) | terrain ep14 wide relief, camera (99.7, 20.5) z0.55 tilt 18 → (98.6, 21.3) z0.32 tilt 14; 3 river lines; label Shan State ("Shan State"); label Myanmar ("eastern Myanmar"); label Thailand (line 1 start+0.5); chip “a large region in eastern Myanmar” ("large region") | ESTABLISHED | camera pull-out · wind |
| 16 · 1:40 · 16 | The Kok through Chiang Mai and Chiang Rai | terrain z10 relief, camera (99.2, 20.5) z1.1 tilt 22 → (99.6, 20.0) z1.15 tilt 26 → (99.95, 20.1) z1.2 tilt 26; 3 river lines; label Tha Ton ("The Kok+0.8"); label Chiang Mai province ("Chiang Mai"); label Chiang Rai ("Chiang Rai"); label Mekong ("reaches the Mekong"); chip “Kok” (0.3 s); note “Kok drawn approximately · province names at their gener…” (line 1 start+1) | ESTABLISHED | camera track along the river |
| 17 · 1:46 · 17 | The Sai is the border itself | reel: sai_schematic (Illustration); text “The *border* itself” ("border itself"); chip “north bank · Tachileik, Myanmar” ("Tachileik"); chip “south bank · Mae Sai, Thailand” ("Mae Sai") | ESTABLISHED | cut · none |
| 18 · 1:56 · 18 | Sai → Ruak → Mekong (then the confluence photo) | reel: sai_schematic (Illustration) → o_confluence_aerial (Example image) at "Ruak joins", wipe; text “Sai → Ruak → *Mekong*” ("flows into") | ESTABLISHED | wipe · water |
| 19 · 2:02 · 19 | What the rivers bring: homes, fields, fish, tourism | reel: o_riverbank_boat_fb (Example image); img icon_tap ("homes"); img icon_field ("fields"); img icon_fish ("fish"); img icon_boat ("river tourism") | ESTABLISHED | cut · icon pops |
| 20 · 2:06 · 20 | Spring 2025: the Kok turns cloudy | terrain z10 relief, camera (99.55, 20.1) z1.15 tilt 26 → (99.55, 20.05) z1.2 tilt 28; 2 river lines; label Tha Ton (0.3 s); label Chiang Rai (0.5 s); chip “Spring 2025” ("spring"); note “colour change: graphic only” ("cloudy+0.5") | ESTABLISHED | colour change · low drone |
| 21 · 2:12 · 21 | What changed upstream? (camera climbs) | terrain z10 relief, camera (99.55, 20.05) z1.2 tilt 28 → (99.2, 20.6) z1.0 tilt 44; 1 river lines; text “What changed *upstream*?” (0.2 s) | — | camera rise · wind |

### Chapter 2 · The Mines · 2:14–3:01

| # · time · L | Purpose | Layout and items (entry cue) | Evidence | Transition · sound |
|---|---|---|---|---|
| 22 · 2:14 · 22 | Chapter 2: two kinds of mine | reel: hills_mines (Illustration); chapter card “The *Mines*”; chip “rare earths” ("rare earths"); chip “gold” ("and gold") | ATTRIBUTED | chapter sting |
| 23 · 2:21 · 23 | What rare earths are for | view “Rare earths → *magnets*”; img magnet_uses (Illustration) (0.3 s); chip “electric cars” ("electric cars"); chip “wind turbines” ("wind turbines") | ESTABLISHED | cut · soft ticks |
| 24 · 2:26 · 24 | Reuters: leaching pools from space | reel: o_mine_satellite (Example image); text “A *dozen+* leaching pools” ("more than a dozen"); chip “new rare-earth mines · eastern Shan State” ("new rare-earth"); note “per Reuters · no site in this picture is pinned or named” ("eastern Shan+0.4") | ATTRIBUTED | push-in · low pulse |
| 25 · 2:35 · 25 | Gold, too (ring): the seed of the reveal | view “Gold, *too*”; img hills_mines (Illustration) (0.2 s); ring ("Gold is mined"); chip “keep that in mind” ("Keep that") | ATTRIBUTED | ring tick |
| 26 · 2:42 · 26 | How many mines: 32 / 33 / 50 | board “How many *mines*?”; ATTRIBUTED ("thirty-two"); ATTRIBUTED ("to fifty+0.2"); ATTRIBUTED ("fifty mines") | UNCERTAIN | row ticks |
| 27 · 2:50 · 27 | Owners unknown | reel: o_mine_satellite (Example image); text “Owners: *unknown*” ("who owns"); note “Reuters could not independently identify them · no comp…” ("could not") | UNCERTAIN | cut · silence beat |
| 28 · 2:55 · 28 | What comes out of the hills | view “What comes *out*?”; img hills_runoff (Illustration) (0.2 s); chip “who controls these hills: later” ("later") | — | paper slide |

### Chapter 3 · The Invisible Poison · 3:01–4:36

| # · time · L | Purpose | Layout and items (entry cue) | Evidence | Transition · sound |
|---|---|---|---|---|
| 29 · 3:01 · 29 | Chapter 3: what arsenic is | view “*Arsenic* (As)”; chip “Chapter 3” (0 s); text “The Invisible *Poison*” (0 s); img glasses_two (Illustration) (0.3 s); chip “natural: in rocks and soil” ("natural element"); text “Which *one*?” ("cannot be seen") | ESTABLISHED | chapter sting |
| 30 · 3:07 · 30 | Health effects (WHO) | story big “Long-term exposure → *cancer*, skin lesions”; chip “over many years · drinking water” ("Over many years") | ESTABLISHED | cut · none |
| 31 · 3:15 · 31 | Global scale: 140 million+ | world map (hex); text “*140 million+*” ("one hundred and forty"); chip “people · in 70+ countries · above WHO's guideline” ("seventy countries") | ESTIMATE | map fade · swell |
| 32 · 3:22 · 32 | The limit: 0.01 mg/L = 1× | story value “0.01 mg/L” (the limit (1×): WHO guideline · Thai river-water standard); note “WHO calls its guideline provisional · this line is “1×”…” ("Thailand uses") | ESTABLISHED | cut · tick |
| 33 · 3:31 · 33 | River water is not tap water | view “River water ≠ *tap water*”; img river_vs_tap (Illustration) (0.3 s); chip “above the limit in a river = a warning sign” ("warning sign") | ESTABLISHED | paper slide |
| 34 · 3:37 · 34 | Both kinds of mine can release it | view “Both can release *arsenic*”; img hills_mines (Illustration) (0.1 s) | ESTABLISHED | cut |
| 35 · 3:40 · 35 | How leaching works (cutaway) | view “*Leaching*”; img leach_cutaway (Illustration) (0.2 s); chip “chemicals pumped into hillsides” ("pump chemical"); chip “polluted water can seep into rivers” ("seep back") | ESTABLISHED | paper slide · liquid |
| 36 · 3:47 · 36 | How sulphide ore releases it (cutaway) | view “*Sulphide* ore”; img sulphide_cutaway (Illustration) (0.2 s); chip “metal + sulphur (+ often arsenic)” ("sulphur"); chip “processing and waste can release it” ("Processing") | ESTABLISHED | paper slide |
| 37 · 3:59 · 37 | Spring 2025: Kok above the limits | terrain z10 relief, camera (99.55, 20.05) z1.2 tilt 26 → (99.6, 20.0) z1.25 tilt 28; 2 river lines; label Tha Ton (0.3 s); label Chiang Rai (0.4 s); chip “Kok · spring 2025” (0.3 s); text “Arsenic + lead *above* limits” ("arsenic and lead") | MEASURED | colour change · low pulse |
| 38 · 4:05 · 38 | Main river above, side streams within | terrain z10 relief, camera (99.6, 20.05) z1.25 tilt 28; 4 river lines; chip “Thailand's Pollution Control Department (PCD)” ("pollution agency"); chip “main river: above the limit” ("main river"); chip “side streams: within it” ("smaller streams"); note “side streams drawn schematically” ("smaller streams+0.6") | MEASURED | dashes draw |
| 39 · 4:14 · 39 | That pointed upstream (our reading) | terrain z10 relief, camera (99.6, 20.05) z1.25 tilt 28 → (99.35, 20.2) z1.3 tilt 30; 2 river lines; label border ("toward the border"); text “→ *upstream*” ("upstream") | OPINION | camera move · wind |
| 40 · 4:16 · 40 | Natural arsenic in wells | view “Wells: *9* of 133 above”; img well_rock (Illustration) (0.3 s); chip “groundwater · northern Thailand · 2026” ("groundwater"); chip “believed natural: from the rock” ("rock itself"); note “wells, not rivers: not a “side” equal to the river read…” ("rock itself+1") | UNCERTAIN | paper slide |
| 41 · 4:30 · 41 | Proven, not assumed | story big “Proven, not *assumed*”; tag MEASURED ("every source"); tag ATTRIBUTED ("every source+0.2"); tag UNCERTAIN ("every source+0.4") | OPINION | cut · three ticks |

### Chapter 4 · Across the Border · 4:37–6:07

| # · time · L | Purpose | Layout and items (entry cue) | Evidence | Transition · sound |
|---|---|---|---|---|
| 42 · 4:37 · 42 | Chapter 4: across the border | reel: o_officials_sampling_fb (Example image); chapter card “Across the *Border*”; chip “the testing followed it to the Mekong” ("all the way") | ESTABLISHED | chapter sting |
| 43 · 4:43 · 43 | MRC: 4 of 5 border sites above | terrain z10 relief, camera (100.1, 20.3) z1.9 tilt 30; 3 river lines; 5 halos/dots; label Golden Triangle (0.3 s); chip “Mekong River Commission (MRC) · 4 downstream countries” ("Mekong River Commission"); text “*4* of 5 sites above” ("four of five"); chip “up to 0.025 mg/L (2.5×)” ("near the border"); note “3 June 2025 · site positions schematic” ("near the border+0.5") | MEASURED | halo pops |
| 44 · 4:53 · 44 | March 2026: Kok, Sai, Mekong above | terrain z10 relief, camera (99.8, 20.02) z1.1 tilt 24; 3 river lines; 11 halos/dots; chip “March 2026” (0.3 s); chip “Kok: 4 points” ("points on the Kok"); chip “Sai: every point” ("every point"); chip “Mekong: 2 points” ("two points"); note “Kok, Sai and Ruak drawn approximately · sample points s…” (line 1 start+1) | MEASURED | halo pops, one by one |
| 45 · 5:04 · 45 | The Ruak: within, then above | terrain z10 relief, camera (100.02, 20.38) z1.9 tilt 30; 3 river lines; 4 halos/dots; label Ruak (0.2 s); chip “Ruak · Mar 2026: within” (0.3 s); chip “Aug 2026: above at some points” ("By August"); note “sample points schematic” (1 s) | MEASURED | halo colour change |
| 46 · 5:11 · 46–47 | The measurements against the limit (bars) | bars “Against the *limit*”, dashed line at 1; Kok · most tests up to ≈5× [MEASURED] ("up to about five"); Kok · worst reading ≈13× [ATTRIBUTED] ("At its worst"); Sai · Nov 2026 ≈25–30× [MEASURED] ("twenty-five"); note “Sai bar: top of the reported range” ("twenty-five+1") | MEASURED | bar grow ticks |
| 47 · 5:27 · 48 | Mekong riverbed mud ≈9× | reel: o_sediment_sampling_fb (Example image) → mud_section (Illustration) at "At its highest", wipe; chip “mud, as well as water” ("mud as well"); chip “the Mekong · near Chiang Saen” ("Chiang Saen"); note “sampled Mar 2026 · reported Apr 2026” ("April"); text “up to *296* mg/kg” ("At its highest"); chip “danger level for river life: 33 mg/kg” ("considered dangerous"); text “≈ *9×*” ("nine times") | MEASURED | wipe · low thud on '9×' |
| 48 · 5:41 · 49 | A first for the Mekong | story big “A first for the *Mekong*”; chip “Thailand's stretch of the Mekong” ("Thailand's stretch") | ATTRIBUTED | cut |
| 49 · 5:50 · 50 | Rain changes the readings | view “Rain changes the *readings*”; img rain_lines (Illustration) (0.3 s); chip “mid-2025 · after heavy rain” ("after heavy rain"); chip “Kok: less arsenic” ("less arsenic"); chip “Sai: still above” ("stayed above"); note “never “safe now”” ("stayed above+0.8") | UNCERTAIN | paper slide · rain |
| 50 · 6:01 · 51 | What, not where from | story big “What, not *where from*”; tag MEASURED ("measured"); tag ATTRIBUTED ("where it came from") | OPINION | cut · two ticks |

### Chapter 5 · The Human Cost · 6:09–7:17

| # · time · L | Purpose | Layout and items (entry cue) | Evidence | Transition · sound |
|---|---|---|---|---|
| 51 · 6:09 · 52 | Chapter 5: the human cost | reel: o_riverside_farm (Example image); chapter card “The Human *Cost*” | OPINION | chapter sting · bed softens |
| 52 · 6:13 · 53 | Taps back, trucks in | view “Taps back · *trucks* in”; img tap_off (Illustration) (0.2 s); img tap_on (Illustration) ("came back"); img icon_truck ("water trucks"); chip “Mae Sai” (0.3 s); chip “supply ≈80% back by 9 Nov” ("within days") | ESTABLISHED | cross-fade · truck (soft) |
| 53 · 6:19 · 54 | Ten riverbed animal kinds | reel: o_fishers_boat_fb (Example image) → animals_row (Illustration) at "Ten kinds", wipe; chip “Department of Fisheries · Kok” ("fisheries"); text “*10* riverbed kinds above safety limits” ("Ten kinds"); note “the reports do not name the toxin” ("toxins") | MEASURED | wipe |
| 54 · 6:32 · 55 | The advice | story big “Advice: avoid *bottom-dwellers*” | ESTABLISHED | cut |
| 55 · 6:35 · 56 | A farmer's cost (name withheld) | reel: chilli_well (Illustration) → o_riverside_farm (Example image) at "Buyers still", wipe; chip “a chilli farmer, Kok River · name withheld” ("chilli farmer"); text “≈ US$*1,180* for a well” ("one thousand"); chip “buyers still feared his crop · his price fell” ("Buyers still") | ATTRIBUTED | wipe · none |
| 56 · 6:49 · 57 | 31 of 549 above the reference level | view “*31* of 549 above”; img dot_grid (Illustration) (0.2 s); chip “above the reference level · urine tests” ("reference level"); note “after screening 6,269 people in 338 villages” ("people tested") | MEASURED | dot fill |
| 57 · 6:56 · 58 | Exposure route not established | story big “Exposure route: not *established*”; chip “illness linked to the rivers: none so far” ("not linked") | UNCERTAIN | cut · silence beat |
| 58 · 7:03 · 59 | 600+ walked for six days (faceless) | stick doodle “*600+* walked for six days”, 8 faceless walkers | ATTRIBUTED | paper slide · footsteps |
| 59 · 7:11 · 60 | Who could stop it? (camera climbs) | terrain z10 relief, camera (99.7, 20.0) z1.2 tilt 28 → (99.2, 20.6) z1.0 tilt 46; 3 river lines; text “Who controls the *hills*?” ("who controls") | — | camera rise · wind |

### Chapter 6 · The Conflict Economy · 7:17–8:41

| # · time · L | Purpose | Layout and items (entry cue) | Evidence | Transition · sound |
|---|---|---|---|---|
| 60 · 7:17 · 61 | Chapter 6: 2021 coup (calm) | story value “February 2021” (the military seizes power · a civil war follows); chip “Chapter 6” (0 s); text “The Conflict *Economy*” (0 s) | ESTABLISHED | chapter sting · bed darker |
| 61 · 7:24 · 62 | 2025-26 elections | story value “2025–26” (elections held by the military); tag ATTRIBUTED ("could not be free"); chip “April 2026: Min Aung Hlaing becomes president” ("In April") | ESTABLISHED (elections held; presidency) | cut |
| 62 · 7:39 · 63 | Not full control (Reuters quote) | flat map [90.5, 9.0, 103.5, 29.0]; text ““does not have full control over *swathes of territory*”” ("does not have"); chip “Reuters, 29 Dec 2026” ("full control"); note “no control lines are drawn: no map of them is precise e…” (line 1 start+1) | ATTRIBUTED | map fade |
| 63 · 7:45 · 64 | Kachin: the rare-earth boom (the only Kachin photo) | flat map [90.5, 9.0, 103.5, 29.0]; marker Kachin State ("Kachin State"); highlight Kachin; text “*Kachin* State · far north” ("Kachin"); note “hundreds of km from the Kok” ("far north"); img o_mine_valley_kachin ("rare-earth mining"); chip “Example image” ("rare-earth mining+0.1") | ATTRIBUTED | inset drops in · paper |
| 64 · 7:52 · 65 | The hub closes; mining moves to Shan | flat map [90.5, 9.0, 103.5, 29.0]; arrow ("spread south"); highlight Kachin, Shan; chip “late 2024: the main hub closes” ("late"); text “→ *Shan State*” ("spread south") | ESTABLISHED | arrow travel |
| 65 · 8:00 · 66 | Shared control of the Kok headwaters (SHRF) | terrain z10 relief, camera (99.3, 20.45) z0.95 tilt 30 → (99.2, 20.6) z1.15 tilt 38; 3 river lines; 2 halos/dots; label shared control, per SHRF ("shared control"); chip “Myanmar's military” ("Myanmar's military"); chip “United Wa State Army” ("United Wa"); note “area approximate · no sites, companies or people named” (line 1 start+1) | ATTRIBUTED | halos fade in |
| 66 · 8:13 · 67 | Who the UWSA is | story big “United Wa State *Army*” (UWSA · Myanmar's largest non-state armed group) | ESTABLISHED | cut |
| 67 · 8:17 · 68 | Reuters: protecting new mines | story big “Protecting new rare-earth *mines*” (according to four people familiar with the matter · Reuters…) | ATTRIBUTED | cut |
| 68 · 8:26 · 69 | Hills the state does not fully control | terrain z10 relief, camera (99.2, 20.6) z1.15 tilt 38 → (99.25, 20.55) z1.0 tilt 30; 3 river lines; 2 halos/dots; text “Does not *fully* control” ("fully control"); note “according to these sources · area approximate” ("according") | ATTRIBUTED | camera drift |
| 69 · 8:35 · 70 | Who can order it to stop? | story big “Who can order it to *stop*?” | OPINION | cut · silence beat |

### Chapter 7 · The Global Supply Chain, and the reveal (§9) · 8:40–10:23

| # · time · L | Purpose | Layout and items (entry cue) | Evidence | Transition · sound |
|---|---|---|---|---|
| 70 · 8:40 · 71 | Chapter 7: follow the minerals | flat map [94.0, 17.0, 106.0, 27.0]; arrow ("Follow"); arrow ("Follow+0.4"); chip “Chapter 7” (0 s); text “The Global Supply *Chain*” (0 s); text “Follow the *minerals*” ("Follow") | — | chapter sting · arrows travel |
| 71 · 8:43 · 72 | ≈98% of China's heavy rare-earth oxide imports | story value “≈98%” (of the heavy rare-earth OXIDES China imported · 2023); tag ESTIMATE ("heavy rare-earth") | ATTRIBUTED (estimate) | number pop |
| 72 · 8:52 · 73 | The story most people heard | story big “The story most people *heard*”; chip “rare earths → clean energy → poisoned water downstream” ("clean-energy"); note “the 2025 framing in Mongabay, NPR and Stimson reports (…” ("poisoned") | OPINION | cut |
| 73 · 8:58 · 74 | 2025: the first estimate | story big “2025 · first estimate: Kok, mostly *rare earths*”; note “heavy metals in general, not arsenic alone” ("linked most") | ATTRIBUTED | cut |
| 74 · 9:06 · 75 | Late 2026: arsenic alone, old jars, new samples | view “Late 2026: *arsenic alone*”; img envelope_sealed (Illustration) (0.2 s); img jars (Illustration) ("old river samples"); chip “Tanapon Phenrat · Thailand Science Research and Innovat…” ("lead researcher"); chip “2008–09: old” ("two thousand and eight"); chip “2025–26: new” ("with new ones"); note “thorium used as a marker” ("chemical fingerprints") | ATTRIBUTED | paper slide · envelope rustle |
| 75 · 9:19 · 76–77 | THE REVEAL: the fingerprints | bars “What the fingerprints *matched*”, scale 0–100, dashed line at 50; Sai · gold / sulphide ore ≈67–68% [ATTRIBUTED] ("two-thirds"); Sai · rare earths ≈32–33% [ATTRIBUTED] ("two-thirds+0.35"); Kok · gold / sulphide ore ≈50–61% [ATTRIBUTED] (line 2 start); Kok · rare earths ≈39–50% [ATTRIBUTED] ("Rare-earth mining"); img envelope_open (Illustration) (0.1 s); note “model estimate · Thai government-commissioned research,…” (line 1 start+0.6); chip “gold: the larger share in BOTH rivers” ("half or more") | ATTRIBUTED | envelope opens · bars · bell at end + 1 s silence |
| 76 · 9:31 · 78 | Areas, not single mines | story big “Areas, not yet individual *mines*”; note “not peer-reviewed · individual mines need site samples” ("not proof") | UNCERTAIN | cut · bed returns |
| 77 · 9:36 · 79 | Inspect the gold areas first | view “Inspect *gold* areas first”; img two_areas (Illustration) (0.2 s); chip “the researchers' recommendation” ("recommended") | ATTRIBUTED | paper slide |
| 78 · 9:40 · 80 | Where does the gold go? | view “Where does the gold *go*?”; img gold_question (Illustration) (0.2 s); chip “no reliable source traces it” ("could not find") | UNCERTAIN | cut |
| 79 · 9:45 · 81 | Twist: Thailand in the chain | flat map [94.0, 12.0, 106.0, 27.0]; arrow (0.1 s); arrow ("Thailand was also"); text “Thailand in the *chain*” ("Thailand was also") | ESTABLISHED | arrow travel |
| 80 · 9:50 · 82 | Four chemicals | view “Four *chemicals*”; img icon_chem ("four chemicals"); chip “ammonium sulphate” ("four chemicals+0.2"); chip “oxalic acid” ("four chemicals+0.5"); chip “ammonium nitrate” ("four chemicals+0.8"); chip “sulphuric acid” ("four chemicals+1.1"); note “until 30 Nov 2026: no special controls from Thai border…” ("without special") | ESTABLISHED | chip ticks |
| 81 · 9:59 · 83 | Export controls, not a ban | flat map [96.5, 13.0, 101.8, 21.2]; marker Tak · 5 ("fifteen"); marker Mae Hong Son · 4 ("fifteen+0.3"); marker Chiang Rai · 3 ("fifteen+0.6"); marker Kanchanaburi · 3 ("fifteen+0.9"); text “Controls, not a *ban*” ("export controls"); chip “15 border districts” ("fifteen"); note “from 30 Nov 2026 · reportedly until 31 Jan 2027 · marke…” ("border districts") | ESTABLISHED | marker pops |
| 82 · 10:04 · 84 | 50+ importers, re-exported to China | flat map [94.0, 10.0, 112.0, 27.0]; marker Laem Chabang port ("on to China"); arrow ("importing"); arrow ("on to China"); text “*50+* Thai-registered importers” ("more than fifty"); chip “mostly re-exported to China” ("on to China"); note “no company named · routes schematic” ("on to China+0.6") | ATTRIBUTED | arrow travel |
| 83 · 10:10 · 85 | Other minerals | view “*Other* minerals”; chip “antimony” ("others+0.0"); chip “copper” ("others+0.3"); chip “lead” ("others+0.6"); chip “manganese” ("others+0.9"); chip “tin” ("others+1.2"); chip “tungsten” ("others+1.5"); text “Not shown to come from the Kok or Sai *mines*” ("not rare earths"); note “Mongabay's list · the data may be incomplete” ("not rare earths+0.6") | ATTRIBUTED | chip ticks |
| 84 · 10:17 · 86 | An importer's paraphrase | story quote “We never learn which *mines* supply us” (paraphrase) | ATTRIBUTED | cut |

### Chapter 8 · Who Is Responsible? (the tail by `tail()`) · 10:21–13:25

| # · time · L | Purpose | Layout and items (entry cue) | Evidence | Transition · sound |
|---|---|---|---|---|
| 85 · 10:21 · 87 | Chapter 8: the evidence board, empty | board “Who is *responsible*?”; MEASURED (known) (empty); ATTRIBUTED (suspected) (empty); UNCERTAIN (unknown) (empty); chip “Chapter 8” (0 s); text “Who Is *Responsible*?” (0 s) | — | chapter sting |
| 86 · 10:24 · 88 | Row 1: measured | board “What we *know*”; MEASURED (known) ("measured"); ATTRIBUTED (suspected) (empty); UNCERTAIN (unknown) (empty) | MEASURED | row fill tick |
| 87 · 10:33 · 89 | Row 2: suspected | board “What is *suspected*”; MEASURED (known) (0 s); ATTRIBUTED (suspected) ("suspected"); UNCERTAIN (unknown) (empty) | ATTRIBUTED | row fill tick |
| 88 · 10:41 · 90 | The MRC's caution (DISPUTED) | story quote “no confirmed evidence establishing a direct link … to mining activiti…” (Mekong River Commission, 2026); chip “more cautious” ("more cautious") | DISPUTED | cut |
| 89 · 10:52 · 91 | Row 3: unknown | board “What nobody *knows*”; MEASURED (known) (0 s); ATTRIBUTED (suspected) (0 s); UNCERTAIN (unknown) ("nobody knows") | UNCERTAIN | row fill tick |
| 90 · 11:01 · 92 | The Terms of Reference | reel: tor_doc (Illustration); text “Terms of *Reference*” ("agreement"); chip “Aug 2026 · 3 years” ("three-year"); chip “joint water monitoring” ("joint water") | ESTABLISHED | paper slide |
| 91 · 11:07 · 93 | The dropped clause (struck line) | view “A plan *dropped*”; img drafts (0.2 s); img drafts_struck ("dropped"); chip “per Mongabay, which saw both drafts” ("saw both"); chip “at Myanmar's request” ("Myanmar's request") | ATTRIBUTED | strike · paper |
| 92 · 11:14 · 94 | Myanmar's position | story big “Myanmar: own tests *within* national limits” (2022–26 · data not published); note “Tachileik, 30 Nov 2026: its delegation “declined to com…” ("not published") | DISPUTED | cut |
| 93 · 11:22 · 95 | China's position (official English) | story quote “always asks Chinese enterprises overseas to abide by local laws and r…” (Guo Jiakun, PRC Foreign Ministry, 25 Nov 2026 (official Eng…); chip “experts: yes · a halt: not said” ("send experts") | ATTRIBUTED | cut |
| 94 · 11:34 · 96 | Guilin: 33 sites handed over | world map (hex); marker Guilin, China ("Guilin"); marker Thailand (0.3 s); chip “27–28 Dec 2026” ("late December"); text “*33* sites · suspend, please” ("thirty-three") | ESTABLISHED | arc travel |
| 95 · 11:45 · 97 | Review yes, halt no | view “Review *yes* · halt *no*”; img icon_check ("joint review"); chip “joint review” ("joint review"); img icon_check ("sampling"); chip “sampling at 6 sites in Myanmar” ("sampling"); img icon_cross ("not to a halt"); chip “a halt” ("not to a halt") | ESTABLISHED | icon ticks |
| 96 · 11:52 · 98 | No mine confirmed stopped | story value “none” (mines confirmed as stopped · 31 Dec 2026); note “a Thai deputy prime minister said some had stopped, wit…” ("stopped") | UNCERTAIN | cut · silence beat |
| 97 · 11:57 · 99 | The 1941 precedent: Trail Smelter | world map (hex); marker Trail, British Columbia ("smelter"); marker Canada ("Canada"); marker United States ("United States"); text “Trail Smelter case · *1941*” ("nineteen forty-one"); note “smoke from a smelter crossed the border” ("smoke") | ESTABLISHED | map fade · swell |
| 98 · 12:07 · 100 | The award's words (exact) | reel: trail_doc (Illustration); chip “serious consequence” ("serious harm"); chip “clear and convincing evidence” ("clear and convincing"); note “words quoted exactly · the page is drawn” (0.6 s) | ESTABLISHED | paper slide |
| 99 · 12:17 · 101 | Stockholm 1972, Principle 21 | reel: stockholm_doc (Illustration); chip “Stockholm · 1972 · Principle 21” ("Stockholm"); text ““jurisdiction or *control*”” ("jurisdiction"); note “a separate document from the 1941 award” (0.6 s) | ESTABLISHED | paper slide |
| 100 · 12:25 · 102 | Jurisdiction or control? (our view) | terrain z10 relief, camera (99.2, 20.6) z1.1 tilt 38; 3 river lines; 2 halos/dots; text ““jurisdiction or *control*”” (0.2 s); chip “areas the state does not fully control?” ("does not fully") | OPINION | camera drift |
| 101 · 12:33 · 103 | 1941 vs today: no agreement | versus “Who agreed to a *tribunal*?”: 1941 / Today | ESTABLISHED | card slide |
| 102 · 12:42 · 104 | The lesson | reel: sai_schematic (Illustration); text “A test shows *what*.” ("A test"); text “Proof of *where* takes longer.” ("Proving where") | OPINION | cut · bed lifts |
| 103 · 12:54 · 105 | Global close: 60% of fresh water is shared | world map (hex); stamp Nile ("sixty"); stamp Danube ("sixty+0.3"); stamp Amazon ("sixty+0.6"); stamp Indus ("sixty+0.9"); stamp Mekong ("shared by two"); text “≈ *60%* of the world's fresh water” ("sixty"); note “flows through basins shared by two or more countries · …” ("coordinates") | ATTRIBUTED (estimate) | stamps pop · swell |
| 104 · 13:07 · 106 | Question to the viewer (comments) | story big “Can a country protect its *water*?”; chip “when the pollution starts beyond its borders” (line 1 start+1.2); chip “Tell us in the comments” ("comments") | — | cut |
| 105 · 13:16 · 107 | Subscribe | story big “Untold stories from *Southeast Asia*”; img icon_bell (0.2 s); chip “Subscribe” (0.3 s) | — | bell |
| 106 · 13:19 · 108 | End screen: video + Short + playlist | end screen: video: Who Controls the Mekong?, short: Why Were the Taps Turned Off?, playlist: Myanmar and the World | — | bed out |

---

## 5. The maps (all drawn by RBS; borders from Natural Earth; terrain from AWS Terrain Tiles)

- **Close relief:** `map/` (new for this film): `python3 pipeline/relief.py episodes/19-poisoned-river/map 10 97.8,18.4,101.0,21.6`
  (the new optional bbox argument). 2330×2481 px, about 728 px per degree of longitude at camera zoom 1.
- **Wide relief:** episode 14's `map/` (zoom 8) for Shan State in context (entry 15).
- **Flat maps** (`type: map`): the locator (entry 3), Myanmar and Kachin (62–64), supply-chain arrows (70, 79, 82), Thai
  provinces (81). Routes there are schematic arrows and say so.
- **Schematic:** `art/sai_schematic.svg` (16:9) and `sai_schematic_v.svg` (9:16): Tachileik north, Mae Sai south, the bridge,
  Sai → Ruak → Mekong, "schematic map · not to scale".
- **Data-drawn flat map:** `art/rivers_map.svg` (+ `_halo`, `_v`), drawn by `draw_art.rivers_map()` from Natural Earth borders,
  Shan State (`myanmar_regions.geojson`), the Natural Earth Mekong and `story.py`'s river lines (carousel slide 2, slide 6
  "before").

### 5.1 River lines (approximate; `story.py` KOK, SAI, RUAK)
- **Kok:** 98.95,20.95 → 99.25,20.45 → 99.33,20.20 → Tha Ton 99.36,20.06 → 99.55,19.97 → Chiang Rai 99.83,19.92 → 100.05,20.15 →
  the Mekong at 100.145,20.24.
- **Sai:** 99.74,20.49 → 99.85,20.43 → along the border 99.89,20.424 → 99.955,20.415 (joins the Ruak).
- **Ruak:** 99.90,20.70 → 99.955,20.415 → along the border 100.004,20.38 → the Mekong at 100.097,20.343 (Golden Triangle).

### 5.2 Places (approximate)
Mae Sai 99.883,20.430 · Tachileik 99.878,20.452 · Chiang Rai 99.83,19.91 · Tha Ton 99.36,20.06 · Chiang Mai 98.98,18.79 ·
Chiang Saen 100.08,20.27 · tripoint 100.083,20.354 · Kok headwater halo 99.15,20.62 (r 16 km, two halos) · Kachin centre
97.4,25.9 · Guilin 110.29,25.27 · Trail BC −117.71,49.10 · Laem Chabang 100.88,13.08 · Thai province markers: Tak 98.9,16.9,
Mae Hong Son 97.97,19.3, Chiang Rai, Kanchanaburi 99.5,14.0 (markers, not boundaries: there is no Thai province geometry).

### 5.3 Sample points
Schematic only (no coordinates are published): Kok 4, Sai 3, Ruak 2, Mekong 2 (PCD March 2026); MRC 5 (June 2025). Colour =
above (coral) or within (pale). Note on screen: "sample points schematic".

---

## 6. Typography

- Lilita One for titles (one highlighted word in gold, `*word*`), Fredoka for labels and chips, Caveat for handwritten notes in
  the stick scene, Noto Sans Myanmar for Burmese.
- Titles 3–6 words; numbers as the title where the number is the point ("≈ *30×* the limit", "*31* of 549 above").
- Chapter cards: "Chapter n" chip + title (84 px), gone after 1.6 s (map and story scenes) or shrunk to the corner at 0.8 s
  (reel chapters).
- Quotes: official English only (China MFA, MRC, Reuters' words, the 1941 award), size 54–66; a paraphrase says "paraphrase".

---

## 7. Photographs

### 7.1 Use (`images/o_<key>.jpg`; same pixels as the owner's screenshots, converted to JPEG 90, no crop, watermarks kept)
| Photo | Where | Caption (after "Example image:") | Credit |
|---|---|---|---|
| river_town_aerial | 1 (hook), thumbnail A right, photo story | a river town in mainland Southeast Asia | Photo via detik |
| sampling_boat_fb | 4, Short 1–2 hooks, S1 beat | officials sampling river water | Photo via Thai PBS |
| mine_satellite | 6, 8, 24, 27; key art, thumbnail A left, carousel cover; Shorts | satellite view of a mining camp beside a river | Image via Shan Herald Agency for News · Google imagery (Google mark kept) |
| confluence_aerial | 18 | a tributary meeting a larger river | Photographer unknown (site name not legible) |
| riverbank_boat_fb | 19 | a fishing boat on a flooded river, northern Thailand | Photo via fm91 |
| officials_sampling_fb | 42 | Thai water officials taking samples | Photo via the Thai Department of Water Resources |
| sediment_sampling_fb | 47, Short 2 | researchers sampling riverbed mud | Photographer unknown (agency caption not legible) |
| riverside_farm | 51, 55 ("· Not the person quoted") | riverside vegetable plots, northern Thailand | Photo via SCMP |
| fishers_boat_fb | 53, Short 1 | fishers on a river in Thailand | Photographer unknown (agency caption not legible) |
| mine_valley_kachin | 63 only | a mine in Kachin State, Myanmar (not in the Kok basin) | Photo via AsiaNews |

### 7.2 Face blur (`prep_photos.py`; raw-pixel boxes, padded 18%, elliptical feathered mask, Gaussian blur of max(7, side/7))
- sampling_boat: (640,155,690,218), (650,225,680,260), (728,200,780,292), (1070,230,1170,318)
- fishers_boat: (585,142,655,205), (432,198,497,252)
- officials_sampling: (585,355,662,448), (698,395,788,472)
- sediment_sampling: (412,12,478,128), (488,208,608,328)
- riverbank_boat: (142,242,228,318), (342,422,415,488)

Checked on a contact sheet: nobody is identifiable, the scene still reads. The blur is light on purpose (owner).

### 7.3 Never on screen
`river_aerial_dusk` (stock-like) and `open_pit_mine` (probably a jade mine, wrong place): refused by `NEVER` in `story.py` and
`check_files()`; `prep_photos.py` deletes any stray `o_` file for them. The five originals with faces: `NOT_ON_SCREEN`.

---

## 8. Illustrations and graphics (`art/`, drawn by `draw_art.py`; 57 SVGs)

- **Explainers:** tap_river, tap_on/off (+ `tap_off_v`), hills_to_tap, hills_mines, hills_runoff, magnet_uses, glasses_two,
  river_vs_tap, leach_cutaway, sulphide_cutaway, well_rock, rain_lines, mud_section, two_areas, gold_question, dot_grid (549
  dots, 31 coral), chilli_well, animals_row (+ `_v`: prawns, snails, mussels, catfish), jars.
- **The envelope:** envelope_sealed (+ `envelope_v`), envelope_open (a card "FINGERPRINTS / arsenic only", no numbers).
- **Documents (drawn, words exact):** tor_doc, drafts and drafts_struck (the joint-investigation line struck only on the signed
  page), trail_doc (the award's words; lines quoted exactly), stockholm_doc (Principle 21, "jurisdiction or control" marked).
  Each says "the page is drawn".
- **Maps and thumbnails:** sai_schematic (+ `_v`), rivers_map (+ `_halo`, `_v`), thumb_tap, thumb_border.
- **Icons:** tap, field, fish, boat, truck, gold, rare, prawn, snail, mussel, catfish, well, bell, check, cross, question, chem.
- **Carousel pads:** car_people, car_versus, car_mines.
- Rules: no skulls, no poison symbols, no sick people, no faces; coral is only "above the limit".

---

## 9. Numbers

### 9.1 Figures on screen (as approved in FACTCHECK; rounded as in the script)
≈30× (Sai at the waterworks, Nov 2026) · 14 villages · 20,000+ households (government figure) · 33 suspected sites · 32 / 33 /
50 mines · 0.01 mg/L = 1× · 140 million+ in 70+ countries · MRC 4 of 5 sites, up to 0.025 mg/L (2.5×) · Kok up to ≈5× most
tests, ≈13× worst · Sai ≈25–30× · sediment up to 296 mg/kg vs 33 (≈9×) · 9 of 133 wells · ≈80% supply back by 9 Nov · 10
riverbed kinds · US$1,180 well · 31 of 549 (6,269 screened, 338 villages) · 600+ marchers, 6 days · ≈98% of heavy rare-earth
OXIDE imports (2023) · Sai ≈67–68% / ≈32–33% · Kok ≈50–61% / ≈39–50% · 4 chemicals, 15 districts · 50+ importers · 6 sampling
sites · 1941 · 1972 · ≈60% of fresh water.

### 9.2 The reveal, frame by frame (entry 75, L76–77, about 9:19–9:33)
1. Cut from entry 74 (sealed envelope + jars). Title "What the fingerprints *matched*", kicker "share of the extra arsenic ·
   model estimate". Empty tracks; the open envelope (Illustration) in the centre.
2. "two-thirds": the envelope fades; the Sai gold bar grows to 67.5% ("≈67–68%", value inside the bar), the dashed 50% line draws;
   +0.35 s the Sai rare-earth bar (32.5%). Rail: ATTRIBUTED · Thai government-commissioned research, Nov 2026 (via The Nation).
3. End of L76: soft bell, 1 s silence; the Sai rows hold.
4. L77 start: the Kok gold bar (55.5%, "≈50–61%"); "Rare-earth mining": the Kok rare-earth bar (44.5%, "≈39–50%").
5. "half or more": gold chip "gold: the larger share in BOTH rivers" (top right, under the rail).
6. Note under the bars throughout: "model estimate · Thai government-commissioned research, Nov 2026 (via The Nation)".
   Entry 76 follows at once: "Areas, not yet individual *mines*" (UNCERTAIN), "not peer-reviewed".

---

## 10. Platform pieces

### 10.0 One shared design
The mine-from-space photo + "Whose *arsenic*?" in Lilita is the key art, thumbnail A, the carousel cover and the Shorts' visual
thread. Gold highlight word, dark ink, coral only for "above".

### 10.1 YouTube thumbnails (1280×720; built with the stills; checked)
- **A (main) "WHOSE / *ARSENIC?*":** split: `mine_satellite` (left) | `river_town_aerial` (right), gold jagged seam at x 600 (the
  border idea), title right-aligned over the river. EXAMPLE IMAGE label top-left; both credits bottom-left. No gold or company
  named (the reveal is protected; `story.py` asserts it).
- **B "TAPS / TURNED *OFF*":** `thumb_tap` (Illustration): a tap with a coral OFF badge over a brown river.
- **C "ACROSS THE / *BORDER*":** `thumb_border`: the Sai as a band between "TACHILEIK / MYANMAR" and "MAE SAI / THAILAND";
  credit "Map: RBS · schematic, not to scale".

### 10.2 The 3 Shorts (1080×1920), folder `episodes/shorts-14-poisoned-river/`
Structure as shorts-13: the hook and a bold visual on frame 0 (`cut_in`, the title at −0.6 s), `hook_pill`, the evidence rail
placed per scene type (`place_rail`), the last line over the CTA card with a 1 s `end_hold`, no separate end card.
- **S1 "Why Were the Taps Turned Off?"** (11 scenes): hook over `tap_off_v` → whip to `sampling_boat_fb` at 1.4 s; Mae Sai
  locator; ≈30×; 20,000+; the Sai schematic; trucks and taps back; bars 1× vs Sai ≈25–30×; fishers → animals; versus (DISPUTED);
  "Illness linked: none so far" (UNCERTAIN); end "Whose water is it to *protect*?".
- **S2 "Measured, Suspected, Unknown: A Poisoned River"** (10): hook "Whose *arsenic* is it?" over `sampling_boat_fb` → whip
  `mine_satellite`; three rivers (terrain); the three-kind board; bars; ≈9× mud; 33 sites; two kinds of mine; "Which mines?
  *Unknown*"; wells (with the DISPUTED Myanmar tag); end "Who has to *prove* it?".
- **S3 "Not Only Rare Earths: What the Arsenic Fingerprints Showed"** (10; **after the documentary**): hook over `envelope_v` →
  `mine_satellite`; rivers above the limit; two kinds; 2025 first estimate; jars; Sai bars; Kok bars; areas not mines; Thailand's
  chemicals; end "Who answers for the *water*?".

### 10.3 Instagram carousel (8 slides, 1080×1350; built and checked)
1 cover (mine_satellite, "Whose *arsenic*?", Example image) · 2 map (`rivers_map.svg`, ESTABLISHED) · 3 measured numbers · 4
people (car_people, Illustration) · 5 suspected (car_versus, DISPUTED) · 6 **"Not only rare *earths*"** (the fingerprint
numbers: post the carousel after the documentary) · 7 sources, with "Some photos are examples only and may not show the exact
places described." · 8 the question and actions.
**Before the documentary:** swap slide 6 for its `"before"` dict in `story.py` ("Who can stop a *mine*?", `rivers_map_halo.svg`,
UNCERTAIN). The pipeline ignores `"before"`; the swap is manual.

### 10.4 Facebook photo story
Eight photos in story order (river town, sampling, mine from space, officials, sediment, flooded boat, farm plots, fishers), each
captioned "Example image: …" with its credit. Only if the owner accepts the screenshot licences.

### 10.5 End screen (entry 106)
"Watch next on Research Based Story": video slot "Who Controls the Mekong?" (ep18), Short slot "Why Were the Taps Turned Off?"
(portrait), playlist "Myanmar and the World". The comment card (104) and the subscribe card (105) come first.

---

## 11. Pipeline changes (all opt-in; older episodes unaffected)

1. `pipeline/evidence.py`: TAGS `MEASURED` (teal) and `UNCERTAIN` (amber); `RECON["example"] = "Example image"`.
2. `pipeline/scenes.py`: `THEMES["arsenic"]` (a copy of "pyu" with this film's colour keys).
3. `pipeline/bars.py`: `max` (fixed linear scale end); `ref` {value, label, color, at} (a dashed vertical line across the
   tracks); with `max` set, a value inside a bar sits at the bar's own end (before, it sat at the track's end, dark on dark).
4. `pipeline/overlays.py`: framed `img` overlay key `tight` (the paper frame hugs the photo; the caption wraps to its width).
5. `pipeline/relief.py`: an optional `W,S,E,N` bbox argument; rivers optional when `pyshp` is missing (prints a note).
6. New data: `episodes/19-poisoned-river/map/` (relief.jpg, relief.json, context.jpg, rivers.json empty). Tiles cached in
   `pipeline/cache/` (gitignored).

Known limits (not built): no persistent three-tag rail; no Thai province boundaries; no official Kok/Sai/Ruak geometry; a
16:9 `ref` label near the left edge collides with the scale note (so the 1× line has no label and the scale note says
"dashed line: the limit (1×)").

---

## 12. Frame checklist for Production

Build: `python3 pipeline/build.py episodes/19-poisoned-river` then `--only shorts` on `episodes/shorts-14-poisoned-river`.
Check these frames (time from `timing.json`):
1. **0:00** (entry 1): hook title on frame 0; EXAMPLE IMAGE label and caption visible; no fade-in.
2. **Entry 3:** Mae Sai marker on the border; "Myanmar (Burma)" chip; tap_off Illustration badge clear of the rail.
3. **Entry 4:** blurred faces read as blurred at 1080p; caption says "officials sampling river water"; note "not water from the tap".
4. **Entry 8:** "THE POISONED *RIVER*" then the question; credit on the satellite image; Google mark not cropped.
5. **Entry 9–11:** the envelope (0:49) and the "coming up" chip (about 0:58, entry 10; again in entry 11); the bookmark chip appears from entry 10.
6. **Entry 14:** Kok, Sai, Ruak draw on their names, labels clear of the subtitles; "drawn approximately" note.
7. **Entry 15:** Shan State lit on the wide relief.
8. **Entry 26:** board rows 32 / 33 / 50 fill on their words.
9. **Entries 37–39:** coral only on the Kok's Thai stretch; side streams pale dashed; gold dashed route to the border.
10. **Entry 44:** Kok, Sai, Mekong dots coral, Ruak pale; all dots above the subtitle band.
11. **Entry 46:** bars to scale, dashed 1× line, Sai bar labelled "≈25–30×" and the note "top of the reported range".
12. **Entry 47:** wipe to mud_section; "≈ *9×*" in coral.
13. **Entry 53:** fishers photo blurred, then animals_row; "the reports do not name the toxin".
14. **Entry 55:** riverside_farm caption ends "· Not the person quoted".
15. **Entry 58:** all walkers faceless; chips on the ground strip; no bookmark chip.
16. **Entry 63:** the Kachin inset: tight frame, EXAMPLE IMAGE chip, caption "(not in the Kok basin)"; no terrain or Sai map in
    this scene.
17. **Entry 65 / 68 / 100:** two halos only, labelled "shared control, per SHRF · area approximate"; no pins, no lines.
18. **Entry 75 (the reveal):** values readable inside the gold bars; dashed 50% line; bell + 1 s silence after L76; chip under
    the rail; envelope gone by "two-thirds".
19. **Entry 91:** drafts → drafts_struck on "dropped"; the struck line only on the signed page.
20. **Entries 98–99:** the 1941 page and the 1972 page never in one frame; "the page is drawn" note.
21. **Entry 106:** end-screen slots: video left, portrait Short right; nothing important in the bottom 20%.
22. **Shorts:** the hook readable at 0.3 s; `tap_off_v` OFF badge above the subtitles; the Sai schematic's Tachileik label clear
    of the title; "20,000+" with the comma; end hold 1 s.
23. **Stills:** thumbnail A credits legible at 1280; C labels clear of the logo; carousel slide 6 matches the posting order.

---

## 13. Decisions for the owner

1. **Licences.** All photos are screenshots with unknown licences (FACTCHECK §4, P05). They are labelled examples and credited,
   but a takedown risk remains, especially for the photo story and thumbnail A. Approve, or ask for RBS drawings instead.
2. **Missing credits.** `confluence_aerial`, `sediment_sampling` and `fishers_boat` show as "Photographer unknown" (the site or
   agency is not legible). Give the source if you know it.
3. **Thumbnail A** uses two example photos. If you prefer no photo on the thumbnail, B is ready as the main.
4. **Carousel timing:** post after the documentary (slide 6 shows the reveal), or swap in the "before" slide.
5. **Short 3** reveals the finding: post it after the documentary.
6. **Pronunciations** are kept in `make_episode.py` (SAY) for this film only, not in `channel.json`, so other episodes are not
   re-voiced. Move them to `channel.json` if you want them everywhere.
