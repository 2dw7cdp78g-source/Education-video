# Visual plan: THE PRICE OF GREEN (episode 15)

Creative Director agent (`rbs-creative-director`) · 26 Dec 2026 · stage 6 of the Blueprint workflow.

**Inputs:** `docs/BLUEPRINT.md`, `docs/BRAND.md`, `docs/FORMAT.md`, `docs/ENGINE.md`, `analytics/LEARNINGS.md`,
`SCRIPT-DRAFT.md` (English approved by the owner on 26 Dec 2026; final fact-check fixes B1–B17 applied; Burmese written; 105 scenes including 93a),
`RESEARCH.md` (visual sources) and `FACTCHECK.md` (first pass and final script pass). I also read the pipeline: `scenes.py`, `motion.py`,
`stick.py`, `art.py`, `relief.py`, `music.py`, `build.py`, and episodes 12 and 14.

**Status: PLAN.** Nothing is built. `make_episode.py` and `story.py` come after the final fact-check, as agreed.

| | |
|---|---|
| Documentary scenes planned | **105** (scenes 1–104 plus 93a), 16:9, about 13:27 at 2.5 words/s plus planned silences (draft: about 13:00–13:27) |
| Shorts | 4 (vertical), plus 1 TikTok story with 3 hooks, 1 IG Reel with a cover, 1 FB Reel |
| Stills | 8 carousel slides (1080×1350), 6 FB photo-story images, 1 thumbnail, 1 Reel cover |
| Commons photos | 18 used, 6 alternates. **Every licence checked through the Commons API on 26 Dec 2026** (§7) |
| Drawn illustrations | 7, each labelled "Illustration" on screen |
| AI reconstructions | 0 in the default plan. 2 optional ones, for the owner to supply (§8) |
| Pipeline gaps | 16, each with a short build spec (§11) |

---

## How to read this plan

- **Times** come from the script draft (spoken words ÷ 2.5, plus planned silences). After the voice render,
  Production re-times every cue from `output/15-price-of-green/timing.json`.
- **Entry cues** are written as `“word” +x.x s`: the item enters when the narrator says that word, x.x seconds after
  the scene starts (estimated from the `say` text). Build these as split lines or as timed overlays (§11, G1).
- **Split line** means the narration line is cut into two subtitle lines at the point shown, so a new visual can enter
  on the second half. This is the pipeline's own way of timing a visual to a word. It needs no new code.
- **Scene type → function** names the pipeline function, e.g. `view` → `scenes.scene_view`.
- **Group** means consecutive lines share one scene (the `group` key in `story.py`), so a map or chart stays on
  screen and keeps moving across lines.
- Evidence tags are the BLUEPRINT §5 set: **ESTABLISHED, DISPUTED, OPINION, ESTIMATE, LEGEND, RECONSTRUCTION** and
  **ATTRIBUTED** (a full on-screen tag since the final fact-check pass: a claim reported by a named source and not
  independently verified, always shown with its source chip).

---

## 1. Findings that change the draft (for Storytelling and Fact-checking)

I found these while checking the images against the final draft. None changes a spoken claim; they set captions and crops.

1. **The Sentinel-2 image: date and description.** I agree with the final fact-check fix B1: the picture is the
   Sentinel-2 view of **3 August 2020** (its burned-in header reads "Sentinel-2, 3 August 2020"; the "5 August 2020" on
   Commons is only the upload date). The on-screen line everywhere is "Sentinel-2 satellite image · 3 Aug 2020 · Contains
   modified Copernicus Sentinel data 2020", with the note "the first cloud-free view after the 2 July collapse" in 64.
   - The file's own Commons description says the landslide was "triggered by heavy rain" and gives "at least 162"
     deaths. **Never copy that description into captions.** Use our checked wording (FC 14a, 14c).
2. **The satellite image has two labels burned in by its publisher: "Hwehka Village" and "landslide area".** The
   narration says "Wai Khar". RESEARCH lists "Hweka/Wai Khar" as one mining area.
   - In the cold open (scene 5), crop to the mines on the right, so no place name shows before Chapter 2.
   - In scene 64, show the full frame and add our own label "Wai Khar (also written Hwehka)". **Fact-checking: please
     confirm the two spellings name the same site.** If not confirmed, crop the label out.
3. **The Hong Kong auction-preview photo is from Christie's, not Sotheby's.** It shows a Qing jadeite brush washer
   ("Chilong" lotus-leaf form, 18th century) with its Christie's lot card (sale of 28 Nov 2018).
   - Crop the lot card out in scene 2, so nothing on it can be confused with the 2014 record.
   - The caption must say: "Christie's auction preview, Hong Kong, Nov 2018 (not the 2014 sale)". The record necklace
     itself is never shown (no licensed photo exists).
4. **No captions may name Myanmar or Kachin before scene 20.** Chapter 1 keeps the country as "?" until 2:14, but
   two Commons file names include it ("Jadeite cabochon from Myanmar" and "密支那產輝玉料", that is,
   Myitkyina). On screen in Chapter 1, caption them without the place ("Polished jadeite · Burke Museum,
   Seattle"). The full credit goes in the description.
5. **Scene 9's British Museum photo doesn't show which boulder is nephrite and which is jadeite.** Both cut faces look
   green and white. I moved it to Chapter 2 (scene 33) as "Jade boulders, cut open" and use a side-by-side of two labelled stones in
   scene 9.
6. **Dave Dyet's raw jadeite is only 637×543 px**, too small to fill a frame. I use the CC0 rough jadeite photo
   (4096×3072) in scene 11 and keep Dave Dyet as a framed inset or an alternate.
7. **Scene 39's "concession blocks" overlay is dropped.** Drawing blocks on a real photo would look like an altered
   photograph, and we have no concession map to draw them from. The scene uses the photo plus a text line.
8. **The St. John "chromian jade" photo is maw sit sit, not imperial jade** (final pass B2). It is dropped from the
   film; scene 12 uses a new crop of the polished Burke Museum cabochon, as the draft now says.
9. **No "before" picture in scene 42.** The 1990 map is dropped (B1, H3); the scene uses the satellite image alone, with
   the note "no like-for-like comparison implied".
10. **Casualty numbers never count up.** The count-up animation the pipeline uses for numbers would turn "At least 170"
   into a spectacle. Casualty figures fade in, static, in white, never red (BLUEPRINT §2, no sensational framing).

---

## 2. Design system for this episode

### 2.1 Two visual worlds (the episode's grammar)
- **The evidence world (dark):** photos, maps, documents, numbers. Ink-green near-black background. This is most of
  the film.
- **The explainer world (paper):** stick-figure doodles on cream paper (`stick.py`, "doodle" theme), always labelled
  "Illustration". Used only for the legend (24), the caravan (28), the four kinds of actor (50), and in the Shorts.
- Moving between the two worlds always uses the same paper sound, so the viewer learns that "paper = explanation,
  not evidence".

### 2.2 Theme "jade" (new; a small variant of the existing "punch" theme)
Fonts are those of the house style: **Lilita One** for titles (3–6 words, one highlighted word), **Fredoka** for
labels, chips and source lines, **Caveat** only for handwritten notes (the legend, "Chapter 1"), and **Noto Sans
Myanmar** for all Burmese. No Anton, Playfair or Inter Display in this episode.

| Key | Colour | Meaning (fixed for the whole video and every spin-off) |
|---|---|---|
| `bg` | `#0B1411` | background, ink green-black |
| `panel` | `#13201B` | cards and chips |
| `text` | `#F4F1EA` | all body text |
| accent (pipeline key `gold`) | **`#34C38F` jade green** | the stone itself, Myanmar's jade tract, Hpakant pins, and the highlighted word in every title |
| `money` | **`#F2B52E` gold** | every money figure, bar and arrow (auction prices, revenue, estimates) |
| `slate` | `#6B7A90` slate | governments and official datasets: sanctions (53–54), customs and production weights (55–56), headcount estimates (60). Deliberately muted, so it can't be confused with the bright-blue ESTIMATE pill |
| `grey` | `#8C98A4` | unknown or unrecorded: the weight gap, "stored? smuggled?" |
| `red` | `#E5484D` | warnings only: the war arrows (26), the collapse pin outline (43, 64). **Never** for casualty numbers |
| nephrite | `#E9E4D4` ivory | nephrite and the old white-jade route (13, 17) |

Rule: **jade green never means money, and gold never means jade.** The record necklace price is gold; the stone
behind it is green.

### 2.3 Evidence tags (one component everywhere: `pipeline/evidence.py`)
Another agent is building the shared evidence module now (`pipeline/evidence.py`, uncommitted on 26 Dec 2026). This
plan **uses its pills, colours and placement**, so every episode looks the same:
- bright pills with dark text;
- written as `scene["evidence"]` or `line["evidence"]`, with a qualifier in brackets, e.g. "ESTABLISHED (official)";
- the "evidence rail" sits top-right in 16:9 (y 34–90, just left of the logo) and in a left column in 9:16 (x 34–300,
  from y 740).

A tag qualifies the figure or line on screen at that moment, so change it per line (`line["evidence"]`) and clear it
(null) when the figure leaves.

| Tag | Pill (evidence.py) | Used for |
|---|---|---|
| ESTABLISHED | green `#22C493` | verified facts, official data ("ESTABLISHED (official)") |
| DISPUTED | orange `#FF9A2E` | the US$31bn, "under 2%", 50–80% smuggled, current control of Hpakant |
| ESTIMATE | blue `#5AA8FF` | NGO and official estimates: 2.89m/kg, Harvard 8bn, 300,000–400,000, 147 clinics, 5.4 vs 16.7m kg |
| OPINION | violet `#B48CFF` | "In our view", Global Witness's assessment (38), competing views (79), Chapter 7, Short 4 payoff |
| ATTRIBUTED | **missing from evidence.py:** add it (proposed: grey `#B8C2CC` pill, dark text), or the build stops at scene 48 | claims and remarks reported by a named source: 48, 49, 70–72, 86–92, 93a (the warnings), 100 |
| LEGEND | pink `#FF7AB8` | the 1888 mule legend (24) |
| RECONSTRUCTION | ivory `#ECE6DA`; `scene["reconstruction"]` = "illustration" or "ai" burns in "Illustration" / "AI reconstruction" for the whole time on screen (the render fails if it isn't visible) | 24, 28, 50, 68, 100 (bead), and R1–R2 if supplied |

**Colour note.** The ESTABLISHED pill green is close to the episode's jade accent. This is acceptable: a pill always
carries its word, and jade is never used as a pill fill. Don't add a second green to the theme.

### 2.4 Research credibility on screen
- **Source line:** "Source: Organisation or author, year", in the evidence rail (`scene["source"]` and
  `line["source"]`, evidence.py). One per fact, changed per line so it appears with the fact it supports. Where §4 says
  "source chip", this is what it means.
- **Caption chip (photos):** one line, bottom-left, y 670–720: "PLACE · DATE · Photo: Author / Licence (Wikimedia
  Commons)".
  This is the date stamp and the credit together. In Chapter 1, no place names (finding 4).
- **Document close-ups** (29, 51, 85, 100): typeset by RBS from the verified text, key line highlighted with a jade
  marker sweep, date stamp, and the document's own reference number (build: G4).
- **Schematic notes:** any drawn map element that is not survey data says so in small type: "Schematic" or
  "Directions only, not exact routes".

### 2.5 Safe zones
**Long video, 1920×1080** (English and Burmese both burned in, as in episodes 12 and 14):

| Zone | Pixels | What goes there |
|---|---|---|
| Logo | x 1794–1898, y 22–126 | RBS logo (added by the build). Keep x > 1740, y < 160 empty |
| Title zone | x 64–1300, y 80–330 | kicker (Caveat or Fredoka) and title (Lilita 64–96 px) |
| Action zone | y 160–740 | photos' subject, maps' focus, charts, numbers |
| Watermark | x 770–1150, y 350–730 (ghost, 16%) | nothing small and important exactly here; big numbers may pass over it |
| Evidence rail | top-right, y 34–90, ending left of the logo | tags and source line (evidence.py) |
| Caption chip | x 64–1200, y 670–720 | photo place · date · credit, bottom-left, above the subtitles |
| Subtitles | y 770–1060 | English above, Burmese below. Nothing else here |

**Vertical, 1080×1920** (Shorts, Reels, TikTok):

| Zone | Pixels | What goes there |
|---|---|---|
| Hook header | y 100–200 | the Short's hook line (`hook`) |
| Logo | x 966–1062, y 18–114 | RBS logo. Keep the top-right 140×140 empty |
| Title zone | y 210–520 | titles, kicker |
| Action zone | y 520–1140 (ground line for doodles at 1110) | the visual |
| Watermark | x 310–770, y 730–1190 | no small text here; tags sit to the left or right of it |
| English subtitles | about y 1250 | |
| Burmese subtitles | hang from y 1282 down (`subtitle_my_top: 1282`, no box, no pop) | |
| Evidence rail | x 34–300, from y 740 (left of the watermark) | tags and source line (evidence.py) |
| Caption chip | y 1140–1190, left-aligned | photo place · date · credit |

### 2.6 Motion and transitions
- **Something moves every 2–3 s; no still held more than 5 s.** Every photo has a Ken Burns drift. Scenes longer than
  5 s change shot or add an element at least every 3 s (checked in §12).
- **Transition vocabulary** (keep to these five):
  1. **Cut** between photos inside a scene (`reel` cuts: zoom, wipe, rise; no whip-pans in sad passages).
  2. **Fade from black** (0.5 s, the pipeline's default scene entry) between scenes.
  3. **Continue:** the same map or chart carries on across lines with no fade (grouped scenes; G5 for the rest).
  4. **Paper fold** into and out of the doodle world (cream fade plus the paper sound; G9).
  5. **Hard cut to black** for the two silence beats (6 and 63).
- **Dignity passages** (43–44, 62–72): no zoom-ins, no shakes, no flashes, slow drifts only.

---

## 3. Sound design

One original music bed for the whole film (BLUEPRINT: one bed, ducked under the voice at about −27 dB), written in
seven sections that share one motif: a four-note "jade" figure on a soft plucked tone. The pipeline today makes one
uniform bed per episode, so the sections, drop-outs and effects need G11.

| Section | Scenes and time | Mood | Bed |
|---|---|---|---|
| Cold open | 1–6 · 0:00–0:38 | hush, then question | a single sustained pad; drops lower on "But" (scene 3); **stops** for the silence after scene 6 |
| Promise and Ch. 1 | 7–19 · 0:38–2:14 | curious, courtly | the jade motif enters on scene 7, then a light pentatonic pluck (no imitation "Chinese" clichés: no gongs) |
| Ch. 2 | 20–34 · 2:14–4:04 | travelling | a soft, steady pulse under the maps; hoof-like clicks under the legend and the caravan |
| Ch. 3 | 35–45 · 4:04–5:20 | heavy, earthen | low drone; a faint low rumble under the machines (39–40); **music out** for 43–44 |
| Ch. 4 | 46–58 · 5:20–6:59 | brighter, market | lighter pulse, a little more rhythm; city hum very low |
| Ch. 5 | 59–73 · 6:59–8:43 | intimate | sparse piano (the `sorrow` voicing); **no music at all from 7:28 to 8:02** (scenes 63–66); one sustained note returns on the study (67) |
| Ch. 6 | 74–95 · 8:43–12:03 | ledger, tension | a soft tick-like pulse through the turn (74–79); drops to **one low note** (80); **2 s of silence** after "under two percent" (82); sober pad after; a news-like pulse for 91–95 |
| Ch. 7 and ending | 96–104 · 12:03–13:27 | horizon | the jade motif returns, fuller, and resolves on "This is Research Based Story" |

**Silence beats** (voice only, or nothing at all):

| # | Where | Length | How |
|---|---|---|---|
| S1 | after scene 6, "…who really benefits from it?" | 1.0 s total silence | `pause: 1.0` on the line; bed cut |
| S2 | scene 43 (2015 collapse) | music out for the scene | bed drop-out 4:57–5:09 |
| S3 | after scene 44, "…not be the deadliest collapse." | 1.0 s | `pause: 1.0` |
| S4 | scenes 63–66 (2 July 2020) | music out 7:28–8:02; 1.0 s total silence after scene 63 | drop-out plus `pause: 1.0` |
| S5 | after scene 82, "…under two percent." | 2.0 s | `pause: 2.0`; bed holds one low note at −34 dB, then out |

**Effects** (all synthesised by the pipeline, no library sounds; about −30 dB, never over a casualty line; G11):

| Effect | Where |
|---|---|
| glass "ting" (a high bell partial) | title in scene 1; the reveal number in scene 81 |
| paper rustle | scenes 8 and 80 (the "US$ ???" card), entry and exit of every doodle scene (24, 28, 50) |
| soft stamp (low thud) | the DISPUTED stamp in 25; "suspended" (94) and "delisted" (95) |
| hoof clicks | scenes 24 and 28 only |
| wind | scenes 3–5 and 34 (very low) |
| two notification blips | scene 49 (LIVE phone) |
| one low piano note | scene 80 |

---
## 4. The documentary, scene by scene (16:9)

Photo keys (`c_…`) are listed with their files and licences in §7. "Caption chip" and "source chip" follow §2.4.

### Cold open · 0:00–0:38 · the global question (no Myanmar term on screen)

| # · time | Purpose | Type → function | Layout and items (entry on the narration word) | Evidence on screen | Transition · sound |
|---|---|---|---|---|---|
| 1 · 0:00–0:03 | The striking image; the stone before any place | `view` → `scenes.scene_view`, bg `c_cabochon` (`fit`, blurred fill) | Polished jadeite centred, push-in 1.00→1.12. Title top-left, Lilita 96: THE PRICE OF *GREEN* (“green stone” +2.0 s). Caption chip: "Polished jadeite · Burke Museum, Seattle · Photo: Joe Mabel / CC BY-SA 3.0" | none (no claim) | open from black · pad fades in; glass ting on the title |
| 2 · 0:03–0:14 | The stake: a record price | `reel` → `motion.scene_reel`, 2 shots + `big` | Shot A (0–5 s) `c_hkpreview`, cropped to the jadeite object, **lot card cropped out**. Shot B (5–11 s) `c_hksamples`, slow drift. Big number US$27.4 MILLION (gold, letters pop) on “twenty-seven point four” +6.4 s; sub "jadeite necklace · Sotheby's Hong Kong · April 2014". Caption chip on A: "Christie's auction preview, Hong Kong, Nov 2018 (not the 2014 sale)". **Hong Kong locator inset** (globe-to-coast mini map, x 1380–1700, y 170–400, clear of the logo) on “Hong Kong” +5.2 s: a dot labelled "Hong Kong, China" | ESTABLISHED beside the number; source chip "Sotheby's Hong Kong, Apr 2014 · Guinness World Records" on “world record” +9.2 s | cut A→B (zoom) · bed holds |
| 3 · 0:14–0:22 | The contrast: the other reality | `reel`, 2 shots | Hard cut on “But” +0.0 s to `c_companymine` wide (0–4 s, slow pull-out), then a closer crop of the same photo on the terraces and dump trucks (4–8 s). Caption chip "2018" only (place named in Ch. 2) | none | hard cut · bed drops lower; wind enters, very low |
| 4 · 0:22–0:29 | Hand-pickers, without faces | `reel`, 1 shot | `c_mine2` (camp and rubble slope; pickers are small and mostly turned away). Crop to the upper two-thirds and drift **away** from the people, never into a face; if any face still reads at 1080p, crop tighter (no blur boxes). Caption chip "2018" | ESTABLISHED; source chip "Reuters 2020 · IGC 2019" | cut · wind |
| 5 · 0:29–0:32 | Whole hills gone, seen from above | `view`, bg `c_sentinel` (crop: the mines on the right, **burned-in labels cropped out**) | Slow zoom out 1.15→1.0. Caption chip "Sentinel-2 satellite image · 3 Aug 2020 · Contains modified Copernicus Sentinel data 2020" | ESTABLISHED | cut · wind |
| 6 · 0:32–0:38 | Open the main loop | `story` → `scenes.scene_story`, one `big` beat on black | Lilita 120, centred in the action zone: "Who really *benefits*?" Words pop with the voice from “who really benefits” +3.2 s | none | hard cut to black · **S1: 1.0 s total silence**, then the jade motif enters |

### Promise · 0:38–0:59

| # · time | Purpose | Type → function | Layout and items | Evidence on screen | Transition · sound |
|---|---|---|---|---|---|
| 7 · 0:38–0:49 | The journey ahead, in three places | `reel`, 3 weighted shots with chips | Shot 1 `c_vase` on “emperor's palace” +3.6 s, chip "1700s · an emperor's court"; shot 2 `c_companymine` on “mining town” +5.2 s, chip "2018 · a mining town"; shot 3 phone graphic (drawn, G9: phone with a LIVE badge, no real streamer) on “phone screens” +8.4 s, chip "today · livestream shopping" | none | rise cuts · jade motif |
| 8 · 0:49–0:59 | Promise one number, keep it hidden | `story`, `value` beat "US$ ???" (literally "???", not a blurred real number, so nothing leaks on pause) | Card on “one number” +2.0 s; chip "COMING UP" on “official records” +5.6 s; second chip "experts disagree" on “experts still argue” +6.8 s | none | fade · **paper rustle** on the card |

### Chapter 1 · A stone worth millions · 0:59–2:14 · no place names on screen

| # · time | Purpose | Type → function | Layout and items | Evidence on screen | Transition · sound |
|---|---|---|---|---|---|
| 9 · 0:59–1:03 | Chapter card; two stones | `reel` with `title` (kicker "Chapter 1", title "A stone worth *millions*", shrinks at 1.6 s) and one `pair` shot | Pair: left `c_nephrite`, right `c_rough`; labels "JADE no. 1" / "JADE no. 2" on “two different stones” +3.2 s | ESTABLISHED; source chip "GIA, *Jade*" | fade · pluck motif |
| 10 · 1:03–1:08 | Nephrite | `reel`, 1 shot `c_nephrite` (`fit`) | Chip NEPHRITE on “nephrite” +0.8 s; small line "the jade of ancient China". Caption chip "Hotan Cultural Museum · Photo: John Hill / CC BY-SA 3.0" | ESTABLISHED | cut (wipe) |
| 11 · 1:08–1:15 | Jadeite: rarer, harder | `reel`, `pair`: `c_rough` / `c_cabochon` | Labels "raw" / "polished"; chip JADEITE · rarer · harder on “jadeite” +3.2 s; small line "the stone of the record necklace" on “record-breaking” +6.4 s. No place in captions | ESTABLISHED; source chip "GIA" | cut |
| 12 · 1:15–1:21 | What makes "imperial" green | `view`, bg `c_cabochon`, **new crop** (macro on the most intense green; final pass B2) | Kicker "imperial jade"; big value "Cr" (jade green) and title "traces of *chromium*" on “chromium” +5.6 s. Caption chip "Polished jadeite · Burke Museum, Seattle · Photo: Joe Mabel / CC BY-SA 3.0" | ESTABLISHED; source chip "GIA buyer's guide" | cut |
| 13 · 1:21–1:31 | China's old jade came from the far west | `world` → `scenes.scene_world`, focus China (73, 15, 135, 46). **Group 13–14 and 19** | China in a light neutral fill. Marker "Khotan (today Hotan)" on “far west” +7.6 s; ivory arc Hotan → Beijing on “carried” +6.4 s, labelled "white nephrite · thousands of years"; marker "Qing capital (Beijing)". **No start date** | ESTABLISHED; source chip "Royal Collection Trust · R. Hughes" | fade (first), then continue |
| 14 · 1:31–1:38 | A new green from the south-west | `world`, same scene (split line after "…from the south-west,") | Jade-green arc from the jade tract (25.6°N, 96.3°E) into Yunnan and on to Beijing on “brighter green stone” +2.4 s; the country it comes from fills grey with a pulsing "?" marker on “neighbouring kingdom” +6.8 s. No name | ESTABLISHED | continue (G5/G6) |
| 15 · 1:38–1:45 | The name: kingfisher | `story`, 2 beats (split line after "…the word for kingfisher,") | Beat 1: 翡翠 drawn stroke by stroke (`glyph` beat, WenQuanYi Zen Hei, G16), label "fei cui" on “fay tsway” +1.6 s; label "= kingfisher" on “kingfisher” +3.6 s. Beat 2: framed photo `c_kingfisher` (public domain, a real bird, so no label needed) with "the bird's green-blue feathers" | ESTABLISHED; source chip "Chinese dictionary meaning · GIA" | cut |
| 16 · 1:45–1:52 | Court fashion | `reel`, 2 shots | `c_vase` (`fit`, 0–4 s), caption chip "Jadeite vase · China, 1700s (Qing dynasty) · British Museum · Photo: Vassil / CC0"; then `c_cabbage` (4–7 s), caption chip "Jadeite Cabbage · Qing dynasty · National Palace Museum, Taipei (OGDL-Taiwan 1.0)". Title "China's last *imperial* dynasty" on “imperial dynasty” +6.8 s | ESTABLISHED; source chip "British Museum · Royal Collection Trust" | zoom cut |
| 17 · 1:52–2:03 | The twist: only 250–300 years | `story`, `bars` beat | Bar 1 (ivory, full width, with a broken-axis zigzag) "Nephrite in China: thousands of years" on “deeply Chinese” +4.0 s; bar 2 (jade, short) "Green jadeite: about 250–300 years" on “two hundred and fifty” +7.2 s. Small note "not to scale" | ESTABLISHED; source chip "Royal Collection Trust · Lotus Gemology (R. Hughes)" | fade |
| 18 · 2:03–2:10 | Close the small loop | `reel`, 3 shots of about 2 s, each with a `label` chip | RARITY on `c_rough` (“Rarity” +0.0 s); COLOUR on `c_cabochon` (a third crop, glowing edge) (“colour” +0.4 s); PRESTIGE on `c_cixi` (“royal prestige” +1.2 s), caption chip "Empress Dowager Cixi (ruled China in the late 1800s) · Summer Palace, Beijing, c. 1903–05 · Photo: Xunling, Freer and Sackler Archives / public domain". Then `big` overlay "US$27.4m" (gold, small) on “millions” +6.4 s | none (summary); Cixi's jade taste is not claimed in narration, so no tag | rise cuts |
| 19 · 2:10–2:14 | Open the next loop | `world`, back to the scene 13–14 map (group) | The grey "?" country pulses; title "Where does it come *from*?" on “where does” +0.4 s | none | continue · a two-note rising figure |

### Chapter 2 · Where the green comes from · 2:14–4:04 · the locator sequence

| # · time | Purpose | Type → function | Layout and items | Evidence on screen | Transition · sound |
|---|---|---|---|---|---|
| 20 · 2:14–2:23 | **World locator**: where jadeite is found | `world`, focus whole world (−170, −50, 190, 72); title "Where the *green* comes from", kicker "Chapter 2" (split line after "…from Guatemala to Japan,") | Line 1: dots (white) for Guatemala (Motagua valley), California, Russia, Japan, on “a few places” +1.6 s. Line 2: the Myanmar dot grows (jade, r 22, pulse) on “northern Myanmar” +8.0 s; the "?" from Ch. 1 resolves to this dot. Note "dots show regions, not mine sites". **No percentage** | ESTABLISHED; source chip "GIA · redrawn by RBS" | fade · pulse enters |
| 21 · 2:23–2:29 | **Regional locator**: Myanmar in Southeast Asia | `terrain` → `motion.scene_terrain` (episode 14's relief, z8, plus its wide context layer). **Group 21–23a** | Camera high and flat over Southeast Asia (lon 98, lat 19). Myanmar lit, neighbours dimmed. Big label MYANMAR (BURMA) on “Myanmar” +0.0 s; INDIA on “India” +4.4 s; CHINA on “China” +4.8 s; THAILAND on “Thailand” +5.6 s; small "SOUTHEAST ASIA" over the sea | ESTABLISHED (no chip needed) | continue |
| 22 · 2:29–2:37 | **State locator**: Kachin State, on China's border | `terrain`, same scene | Camera flies north and tilts to 40°. Kachin State fills jade on “northernmost region” +0.4 s; the Kachin–China border draws on as a bright line on “borders China” +2.0 s (G7). Label KACHIN STATE; Fredoka line "home to the Kachin, a group of related peoples" on “group of related peoples” +5.6 s. No photos of people | ESTABLISHED; small "Map: RBS · elevation: AWS Terrain Tiles" | continue |
| 23 · 2:37–2:44 | **Town locator**: Hpakant (split line after "…lies Hpakant,") | `terrain` (first half), then `view` bg `c_hpakanttown` | Line 1: camera closes on Hpakant (25.61°N, 96.31°E): big label HPAKANT (jade) on “Pah-kant” +2.0 s; town labels Myitkyina and Mandalay (white); a thin dashed line Hpakant → Mandalay with "≈ 400 km, straight line" (G7). **No river name.** Optional: "≈ 112 km west of Myitkyina". Line 2: `c_hpakanttown` (cover, pos "center 62%" so town and hills show), caption chip "Hpakant · 13 Jan 2018 · Photo: Arezarni / CC BY-SA 3.0" | ESTABLISHED; source chip "Coordinates: FACTCHECK D1" | continue, then fade |
| 24 · 2:44–2:55 | The legend, clearly marked | `stick` → `stick.scene_stick` ("doodle" theme, `sky: dusk`) | Hills prop behind. A trader (stick figure, `walk`, hat) leads a **mule** (G9) in from the left on “trader from China” +5.2 s; he picks up a **stone** (G9) on “picked up a stone” +6.4 s, sets it in the pannier on “balance the load” +8.4 s; the stone glints green. Caveat note "a legend, written down in 1888" on “eighteen eighty-eight” +3.6 s. No date for the story's events | **"Illustration"** chip and **LEGEND** chip, burned in top-left for the whole scene; source chip "Recorded by a British consular official, 1888 · via R. Hughes" | paper fold in and out · paper rustle; hoof clicks |
| 25 · 2:55–3:00 | A popular claim, flagged | `story`, `big` beat | Kicker "A claim"; big "China went to war *for jade*"; small "Source: a gem dealer's book". DISPUTED stamps on at “went to war” +2.8 s with the note "no evidence (historians)" | DISPUTED | fade · soft stamp |
| 26 · 3:00–3:09 | What historians actually found | `map` → `scenes.scene_map` (flat), focus (94, 20.5, 101.5, 26.8) | Left column: kicker "1765–1769", heading "The Qing–Burma war", caption "about control of the border states" on “border states” +8.4 s. Map: markers Bhamo and Ava ("Ava, royal capital"); two red arrows from Yunnan, "directions only, not exact routes" | ESTABLISHED; source chip "Dai Yingcong, *Modern Asian Studies*, 2004" | fade |
| 27 · 3:09–3:21 | The real trade route | `map` (flat), focus (95.4, 23.6, 99.3, 26.4) | Left: kicker "For centuries", heading "The jade *road*". Map: Hpakant (jade); **Mogaung** pin and label "Mogaung · trading town, jade taxed here" on “market town on the road” +6.4 s (map only, not narrated); Bhamo; animated gold-dashed route Hpakant → Mogaung → Bhamo → into Yunnan on “trade route” +2.8 s; label "Yunnan, China" at the end | ESTABLISHED; source chip "Hansard, 23 Aug 1887 · Chang 2004" | fade |
| 28 · 3:21–3:25 | Caravans over the mountains | **Default:** `stick` (doodle) caravan. **Optional:** owner-supplied AI reconstruction (§8, R1) as `view` | Doodle: two drivers and three mules walk a hill path left to right on “mule caravans” +0.4 s. If the AI image is used: slow pan, no sepia, no grain | **"Illustration"** (or **"AI reconstruction"**) chip, burned in, whole scene | paper fold · hoof clicks, one distant bell |
| 29 · 3:25–3:32 | Britain takes the quarries (document) | `doc` (G4) | Typeset page "House of Commons · 23 August 1887 · Hansard vol. 319, cols 1520–1"; date stamp; the key words highlighted on “took over the jade quarries” +4.0 s. **Show only verbatim words** copied from api.parliament.uk; everything else is a labelled paraphrase | ESTABLISHED; licence line "Contains Parliamentary information licensed under the Open Parliament Licence v3.0" | fade · paper |
| 30 · 3:32–3:40 | 1962: nationalised, then underground | `timeline` → `scenes.scene_timeline` | Items: 1885 "Britain takes the quarries"; 1962 "army takes power · gem mining nationalised" (on “nineteen sixty-two” +2.8 s); "much of the trade goes underground" fades in grey on “underground” +7.6 s | ESTABLISHED; source chip "W-MGE · Griffith Asia Institute" | fade |
| 31 · 3:40–3:46 | The state's own auctions | `view`, bg `c_mandalay` | Title "Sold at *state auctions*" on “own auctions” +2.8 s; value "since the mid-1960s" (small). Caption chip "Jade market, Mandalay · 21 Feb 2019 · a market, not the state auction · Photo: Etan J. Tal / CC BY-SA 4.0" | ESTABLISHED; source chip "Myanmar state media · Oxford Business Group 2014" | cut |
| 32 · 3:46–3:51 | Introduce Global Witness | `story`, `big` beat | Big "Global *Witness*"; small "a British research and campaign group that investigates natural-resource corruption"; ref "*Jade: Myanmar's 'Big State Secret'*, Oct 2015". No report cover (copyright) | none | fade |
| 33 · 3:51–3:59 | One kilo, millions of dollars | `reel`, 1 shot `c_boulders` (slow drift) + `big` overlay | Caption chip "Jade boulders, cut open · British Museum · Photo: Andres Rueda / CC BY 2.0". Big "up to US$2.89 million per kg" (gold) on “two point nine” +5.6 s, sub "some jade, at the government's 2014 sale". Never the word "record" | ESTIMATE; source chip "Global Witness 2015, p.26 · single source" | cut |
| 34 · 3:59–4:04 | Back to the land | `terrain` (same relief), short push-in on Hpakant | Title "What has demand done to the *land*?" on “demand” +2.0 s | none | fade · wind rises |

### Chapter 3 · The mountains that disappear · 4:04–5:20

| # · time | Purpose | Type → function | Layout and items | Evidence on screen | Transition · sound |
|---|---|---|---|---|---|
| 35 · 4:04–4:08 | Chapter card | `reel` with `title` ("Chapter 3", "The mountains that *disappear*"), 1 shot `c_companymine` (a third crop: the far terraces) | Title shrinks at 1.6 s | none | fade · low drone |
| 36 · 4:08–4:15 | Introduce the KIA | `map` (flat), Kachin State | Label "Kachin Independence Army (KIA) · formed 5 Feb 1961" on “Independence Army” +2.0 s; "Myanmar's military" label in steel grey on “military” +5.6 s. No territory drawn | ESTABLISHED; source chip "UCDP · Kachinland News" | fade |
| 37 · 4:15–4:20 | Jade pays for the war | `story`, `big` beat | Kicker "Kachin Independence Army"; big "Jade: its main source of *money*" (money in gold, not jade) on “main source” +2.8 s | ESTABLISHED; source chip "Global Witness 2015, p.14 · The Irrawaddy, 2022" | cut |
| 38 · 4:20–4:30 | The 1994 ceasefire and why (split line after "…into the jade mines,") | `map` (flat) beat, then `story` `value` beat | Line 1: a steel-grey arrow pushes into the mining area on “pushed into” +0.8 s, "schematic". Line 2: "24 Feb 1994 · ceasefire" on “ceasefire” +8.8 s; under it "A key reason? *Global Witness's assessment*" | ESTABLISHED (ceasefire date); OPINION beside the motive line; source chip "UCDP · Global Witness 2015, p.87" | fade |
| 39 · 4:30–4:37 | Concessions to companies | `reel`, 2 crops of `c_companymine` | Title "Concessions to *companies*" on “mining concessions” +2.4 s; line "many linked to the military" on “linked to the military” +5.2 s. Caption chip "Company jade mine, Hpakant · 13 Jan 2018 · Photo: Arezarni / CC BY-SA 3.0" | ESTABLISHED; source chip "Global Witness 2015, p.87 · Crisis Group" | cut |
| 40 · 4:37–4:44 | Machines and waste | `reel`, 2 shots | `c_mine4` **left 45% crop only** (camp and valley; the climber in the centre stays out of frame) then `c_mine1` (wide, upper half); chip "unstable mountains of rubble and mud" on “unstable mountains” +4.8 s | ESTABLISHED; source chip "NPR 2020 · Lin et al. 2021" | wipe cut · faint low rumble |
| 41 · 4:44–4:51 | A businessman's words | `story`, `quote` beat (quote text in Fredoka, G2), bg `c_companymine` blurred | "Now jade mountains disappear in just a few days." (marker on *disappear*); who: "a jade businessman (anonymous), to Global Witness, 2015" | source chip "Global Witness 2015, p.6 · verbatim" | fade |
| 42 · 4:51–4:57 | Seen from above | `view`, bg `c_sentinel`, a wider crop than scene 5 (still no burned-in labels), slow pan left to right | Three RBS labels with thin leader lines: "craters" on “craters” +2.4 s, "polluted lakes" on “polluted lakes” +2.8 s, "forest cut" on “forests” +4.8 s. Caption chip "Sentinel-2 satellite image · 3 Aug 2020 · Contains modified Copernicus Sentinel data 2020"; note "no like-for-like comparison implied" (final pass B1, H3). No 1990 map | ESTABLISHED; source chip "Lin et al. 2021 · NPR 2020" | fade |
| 43 · 4:57–5:09 | The 2015 collapse, with dignity | `map` (flat), close on Hpakant, plus overlays | Steady pin with a thin red outline (no pulsing). Date card "21 November 2015" on “twenty-first of November” +3.6 s; white text "more than 100 killed" on “more than one hundred” +9.2 s (static fade, no count-up). **No victims, no rescue images** | ESTABLISHED; source chip "AP · Reuters · Al Jazeera, Nov 2015" | fade · **S2: music out** |
| 44 · 5:09–5:15 | A tease (split line after "…not be the deadliest collapse.") | `map`, same | "many more missing" on “missing” +1.2 s; **S3, 1 s silence**; then a gold route line draws from Hpakant east towards the border | ESTABLISHED | continue · pulse re-enters with the route |
| 45 · 5:15–5:20 | Follow the stone | `map`, same (group 44–45) | The route reaches the border; label "China" on “buyers” +4.8 s | none | continue |

### Chapter 4 · The market across the border · 5:20–6:59

| # · time | Purpose | Type → function | Layout and items | Evidence on screen | Transition · sound |
|---|---|---|---|---|---|
| 46 · 5:20–5:24 | Chapter card | `reel` with `title` ("Chapter 4", "The market across the *border*"), 1 shot `c_hksamples` | Title shrinks at 1.6 s | ESTABLISHED; source chip "Egreteau 2011 · Global Witness 2015" | fade · market pulse |
| 47 · 5:24–5:32 | China's own customs records | `story`, `value` beat over a faint world map | "US$12.3bn" (gold) on “twelve billion” +2.4 s; label "jade and other gems imported from Myanmar, 2014"; kicker "China's customs records" | ESTABLISHED · OFFICIAL; source chip "Chinese customs data, via Global Witness 2015" | fade |
| 48 · 5:32–5:38 | Nine in ten | `story`, `dots` beat (stone icons, G10) | 10 stones, 9 jade ("from Myanmar") and 1 grey ("elsewhere") on “nine-tenths” +2.0 s; title "9 in *10*" | ATTRIBUTED; source chip "China Daily, 2016 and 2019 (Chinese state media)" | cut |
| 49 · 5:38–5:51 | Ruili and the livestream (split after "…too." and after "…border,") | `terrain` beat, `view` beat, `story` `value` beat | Line 1: Ruili pin (24.02°N, 97.85°E) on the border, label "Ruili, China". Line 2: `c_ruilibridge`, caption chip "Jiegao bridge, Ruili · 23 Jun 2018 · Photo: 瑞丽江的河水 / CC BY-SA 4.0". Line 3: drawn phone with LIVE badge and a jade bangle (G9, no real streamer); value "¥1.6 billion" (gold) on “one point six billion” +9.2 s, label "one market's reported livestream sales, 2018" | ATTRIBUTED; source chip "Xinhua, 17 Jan 2020, citing the market's manager" | cut · two notification blips |
| 50 · 5:51–5:57 | Four different actors | `stick` (doodle) | Four identical plain stick figures with neutral colours, each with a chip, entering on the words: "shoppers" “shoppers” +0.4 s, "traders" “traders” +0.8 s, "companies" (a plain building prop) “companies” +1.2 s, "the state" (a plain capitol prop) “Chinese state” +2.4 s. **No national costume, no flags, no stereotypes** | "Illustration" chip | paper fold · paper |
| 51 · 5:57–6:10 | The US bans and their lifting | `doc` (G4) carrying three cards in turn | Card 1 "2003 · Burmese Freedom and Democracy Act: import ban" on “two thousand three” +3.2 s; card 2, document "JADE Act · Public Law 110-286 · 29 July 2008" with the line "closes the route through other countries" on “two thousand eight” +6.0 s; card 3 "7 Oct 2016 · ban lifted (Executive Order 13742)" on “lifted” +10.8 s, small "lifted, not repealed" | ESTABLISHED; source chip "Pub. L. 108-61 · Pub. L. 110-286 · EO 13742 · HRW 2008" | fade |
| 52 · 6:10–6:15 | The 2021 coup | `map` (flat), Myanmar whole | Date card "1 February 2021" on “February” +0.8 s; caption "the military seized power from the elected government" | ESTABLISHED | fade |
| 53 · 6:15–6:24 | Three sanctions | `timeline` | Heading "Sanctions on *Myanma Gems Enterprise*"; items US 8 Apr 2021 · UK 17 May 2021 · EU 21 Jun 2021, in slate, entering staggered from “United States” +1.2 s | ESTABLISHED; source chip "US Treasury · UK OFSI · Council of the EU" | fade |
| 54 · 6:24–6:30 | The biggest buyer stays out | `world`, focus Asia–Europe–US | US, UK and the 27 EU states fill slate; Myanmar jade; China in a light neutral fill; a jade arc Myanmar → China stays lit on “China” +2.4 s; title "China never *joined*" | ESTABLISHED (China did not join); source chip "Analysts: Egreteau 2011 (East-West Center)" | fade |
| 55 · 6:30–6:34 | Two official datasets | `bars` (G3), state 1 (**group 55–57**) | Two empty slate tracks: "China's recorded imports, 2014" and "Myanmar's declared production, 2014" | none | fade |
| 56 · 6:34–6:41 | Less than a third | `bars`, state 2 | Bars fill: 5.4 million kg on “recorded jade imports” +0.4 s; 16.7 million kg on “said it had mined” +4.8 s; note "5.4 ÷ 16.7 = 32%" | ESTIMATE ("Global Witness analysis of official data"); source chip "Global Witness 2015, p.102" | continue |
| 57 · 6:41–6:53 | Where's the rest? (never "vanished") | `bars`, state 3 | The 11.3m kg difference shades grey with "stored?" on “storage” +3.6 s; then "smuggled?" with "industry insiders: 50–80%" on “smuggled” +10.0 s | DISPUTED ("industry sources, via Global Witness"); source chip "Global Witness 2015, p.24" | continue |
| 58 · 6:53–6:59 | Restate the main loop | `story`, `big` beat (same design as scene 6) | Kicker "How much is it worth?"; "Who really *benefits*?" on “where does the money go” +3.6 s | none | fade |

### Chapter 5 · The unwashed · 6:59–8:43 · dignity rules apply

| # · time | Purpose | Type → function | Layout and items | Evidence on screen | Transition · sound |
|---|---|---|---|---|---|
| 59 · 6:59–7:07 | The pickers, from a distance | `reel` with `title` ("Chapter 5", "The *unwashed*"), 1 shot `c_mine1` | Slow pull-out from the upper middle; people only as distant figures; **no zoom into the foreground**. Fredoka line "what independent jade pickers are called locally" on “known locally” +2.4 s. Caption chip "Jade mining, Kachin State · 7 Apr 2018 · Photo: Yin Min Tun / CC BY-SA 3.0" | ESTABLISHED; source chip "AFP 2020 · Pulitzer Center" | fade · sparse piano |
| 60 · 7:07–7:15 | How many? | `story`, `bars` beat | "Journalists' estimates ≈ 300,000" (light slate) and "Government estimate: up to 400,000" (slate) on “four hundred thousand” +4.0 s and “three hundred thousand” +7.2 s | ESTIMATE; source chip "Ministry estimate via IGC 2019 · TIME 2017 · AFP" | fade |
| 61 · 7:15–7:19 | Migrants | `map` (flat), Myanmar | Thin gold arrows from Mandalay, Sagaing, Magway, Bago, Ayeyarwady and Rakhine converge on Hpakant on “migrants” +1.6 s; "schematic: not counted flows" | ESTABLISHED; source chip "Reuters · RFA · AFP" | fade |
| 62 · 7:19–7:28 | Drug use: words only | `story`, `big` beat, dark | "Heroin and methamphetamine use: *widespread* in the camps" (small: "many reports say"); four source chips enter one by one, about every 2 s. **No images of drug use or of any person. No percentage** | ESTABLISHED (pattern); source chips "Global Witness 2015 · BBC 2019 · NBC News · VOA" | fade · bed very thin |
| 63 · 7:28–7:34 | 2 July 2020 | `story`, `value` beat on black | "2 July 2020" (white Lilita), static | ESTABLISHED | hard cut to black · **S4: music out; 1 s silence after the line** |
| 64 · 7:34–7:45 | What happened, from space | `view`, bg `c_sentinel` (full frame, its own labels visible) | Slow push towards the lake. Our label "Wai Khar (also written Hwehka)" (if confirmed, finding 2); a thin white ring on the lake on “collapsed into a lake” +4.8 s. Small inset locator (top-left) with the Hpakant pin. Caption chip "Sentinel-2 satellite image · 3 Aug 2020 · Contains modified Copernicus Sentinel data 2020 · the first cloud-free view after the 2 July collapse". **No reconstruction, no victims** | ESTABLISHED; source chip "Lin et al. 2021" | fade · silence |
| 65 · 7:45–7:52 | At least 170 | `story`, `value` beat, static | "At least 170" (white) on “at least one hundred and seventy” +0.0 s, **no count-up**; small "some estimates: up to 200" with a DISPUTED chip; then "most were independent jade pickers" on “independent jade pickers” +5.6 s | ESTABLISHED; DISPUTED on "up to 200"; source chip "Lin et al. 2021 · AFP · AP" | fade · silence |
| 66 · 7:52–8:02 | What early reports said | `story`, a calendar strip ("late June → 1 July") with **one** rain icon across it (no daily amounts), then chips | "1 July: authorities warned against mining there" on “warned against mining” +4.8 s; "Early reports blamed the rain" on “Early reports” +7.6 s, with the Reuters line "heavy rains triggered the collapse" as a quoted chip | ESTABLISHED; source chips "BBC · Red Cross · Reuters" | fade · silence |
| 67 · 8:02–8:09 | **Second strong beat**: the satellite study | `story`, `big` beat styled as a study card | Kicker "Peer-reviewed satellite study"; big "Rain that year: *normal* or lighter than usual" on “normal or lighter” +4.8 s. **No rainfall numbers** | ESTABLISHED; source chip "Lin et al., *ISPRS Journal of Photogrammetry and Remote Sensing* 177, 2021" | fade · one sustained low note returns |
| 68 · 8:09–8:14 | Why it failed | `story` + new art `slope` (G10) | Cross-section: a too-steep pit wall, a waste heap, the lake; an arrow "moving since early 2020" on “moving for months” +4.4 s | "Illustration" chip; source chip "Lin et al. 2021" | cut |
| 69 · 8:14–8:22 | Nature's headline | `headlines` → `scenes.scene_headlines`, 1 card | Outlet "Nature (news)", date "29 June 2021", text "Deadly Myanmar mine disaster caused by poor planning, say data sleuths" (verbatim) on “caused by poor planning” +5.2 s | ESTABLISHED; source chip "Silver, *Nature* 595, 2021" | fade |
| 70 · 8:22–8:30 | The minister's remark (smaller than the study) | `story`, `quote` beat at 64 px in a grey frame, entering after the study (67–69), never beside it | The English quote as published ("…because of their greed"); who: "the minister leading the government inquiry, 2020"; note "Reported remark, translated from English report"; "a remark that angered miners" on “angered miners” +7.2 s | ATTRIBUTED; source chip "The Irrawaddy · BBC, 2020" | fade |
| 71 · 8:30–8:35 | Another official view | `story`, `big` beat, text only | "Aung San Suu Kyi, then leader of the elected government, blamed *unemployment*" on “unemployment” +4.8 s. No photo | ATTRIBUTED; source chip "AP, 4 Jul 2020" | cut |
| 72 · 8:35–8:41 | Compensation | `story`, `big` beat | "Compensation only if a body was found" on “body was found” +4.8 s. No amount | ATTRIBUTED; source chip "BBC, 4 Aug 2020" | fade · silence held |
| 73 · 8:41–8:43 | Loop to Ch. 6 | `story`, `big` (scene 6 design) | "Who really *benefits*?" on “profits” +0.8 s | none | cut |

### Chapter 6 · Who really benefits? · 8:43–12:03 · the turn and the reveal

| # · time | Purpose | Type → function | Layout and items | Evidence on screen | Transition · sound |
|---|---|---|---|---|---|
| 74 · 8:43–8:51 | Chapter card; THE TURN | `bars` (G3), state 0 (**group 74–78, 80–82, 84**) | Kicker "Chapter 6"; title "Who really *benefits*?"; then an empty chart "How much is Myanmar's jade worth?" on “start with the money” +1.2 s | none | fade · tick-like pulse |
| 75 · 8:51–8:57 | Official sales | `bars`, state 1 | Bar 1 grows: "Official auction sales, 2014 ≈ US$3.5bn" on “three and a half billion” +4.4 s | ESTABLISHED · OFFICIAL; source chip "MEITI · Global Witness table of official data" | continue |
| 76 · 8:57–9:01 | Harvard's estimate | `bars`, state 2 | Bar 2: "Harvard Ash Center, 2011 ≈ US$8bn" on “eight billion” +1.6 s | ESTIMATE; source chip "Reuters 2013" | continue |
| 77 · 9:01–9:15 | Global Witness's estimate | `bars`, state 3 | The axis rescales as bar 3 grows long: "Global Witness, 2014: up to US$31bn" on “thirty-one billion” +6.8 s; note "≈ 48% of official GDP: a comparison, not a share of the economy" on “almost half” +10.4 s | DISPUTED; source chip "Global Witness 2015, p.6 · IMF GDP FY2014/15" | continue |
| 78 · 9:15–9:24 | Both views, fairly | `bars`, state 4 | Two quoted notes under bar 3, each with its source chip: "All of these estimates are just that – estimates" (Global Witness 2015, p.26) on “only estimates” +2.8 s; "possible though not certain" (David Dapice, Harvard Ash Center, via AP, Oct 2015) on “possible though not certain” +7.6 s | DISPUTED stays on the bar | continue |
| 79 · 9:24–9:34 | The real dilemma | `text` → `scenes.scene_text` with art `scales` (dark, side) | Heading "A real *dilemma*"; labels "livelihoods" on “make a living” +4.4 s and "safety and fairness" on “hurting the poorest” +8.8 s | OPINION chip "competing views" | fade |
| 80 · 9:34–9:38 | Set up the reveal | `bars`, state 5: the "US$ ???" card from scene 8 returns | Slow push-in on the card on “own records” +2.4 s | none | fade · **one low piano note**; paper rustle |
| 81 · 9:38–9:45 | **THE REVEAL** | `bars`, state 6 (§9.3) | "???" dissolves into "≈ US$389 million" (gold, Lilita 200) on “few hundred million” +4.0 s; label "government revenue from jade and gems, FY2014/15"; source chip on “transparency reports” +0.8 s; small note "MEITI says the figure may be overstated" | ESTABLISHED · OFFICIAL; source chip "Myanmar EITI report FY2014/15 (via NRGI)" | continue · glass ting on the number |
| 82 · 9:45–9:50 | Under two percent | `bars`, state 7 (§9.3) | The US$31bn bar returns; a gold sliver lights at its base; bracket "under 2%" on “under two percent” +2.4 s; held still for **S5 (2 s)** with a slow camera push | DISPUTED, note "depends on Global Witness's US$31bn estimate" | continue · **S5: 2 s silence** |
| 83 · 9:50–10:03 | One kilo, 147 clinics | `story`, `dots` beat with a clinic-cross icon (G10) | 147 icons fill in about 3 s from “one hundred and forty-seven” +8.0 s; title "the most expensive kilo = *147 clinics* for a year" | ESTIMATE; source chip "Global Witness 2015, p.27 · clinic cost: Physicians for Human Rights" | fade |
| 84 · 10:03–10:07 | Where did the rest go? | `bars`, state 8 | The 31bn bar dims; three gold arrows leave it, unlabelled, on “rest of the money” +1.6 s | none | fade back to the chart |
| 85 · 10:07–10:12 | The UN mission's finding | `doc` (G4) | "UN Independent International Fact-Finding Mission on Myanmar · *The economic interests of the Myanmar military* · A/HRC/42/CRP.3 · 5 Aug 2019"; highlight the verbatim fragment "numerous licenses for jade and ruby mining in Kachin and Shan States" on “jade-mining licences” +4.8 s. **No company names shown** (owner decision 2) | ESTABLISHED; source chip "UN IIFFMM, 2019" | fade · paper |
| 86 · 10:12–10:17 | One holder above all (unnamed) | `story`, `bars` beat with unlabelled bars, one much longer | Title "The biggest *permit holder*"; small "one of the military's own companies". **Not named, no logo** (owner decision 2) | ATTRIBUTED; source chip "Global Witness, *Jade and Conflict*, 2021" | cut |
| 87 · 10:17–10:29 | Who else profited (unnamed; split after "…powerful figures") | `story`, `big` beat, then `value` | Line 1: "companies linked to military leaders' families and other powerful figures". Line 2: "hundreds of millions of dollars in jade sales · 2014 auction" (gold). No names, no logos | ATTRIBUTED (allegation); source chip "Global Witness 2015" | fade |
| 88 · 10:29–10:37 | Both sides share profits | `flow` converge layout (G13) | Boxes "military-linked companies" → **jade** ← "armed groups' taxes", meeting on “share jade profits” +6.8 s | ATTRIBUTED; source chips "Global Witness 2021 · International Crisis Group" | fade |
| 89 · 10:37–10:47 | But not equally | `story`, proportion graphic (two blocks, schematic, no numbers) | Large block "state and military companies: stakes in most large mines" on “held stakes” +6.8 s; small block "armed-group taxes"; note "schematic" | ATTRIBUTED; source chip "Global Witness 2015, p.27 · UN Fact-Finding Mission 2019" | fade |
| 90 · 10:47–10:56 | The tree and the fruit | `story`, `quote` beat over blurred `c_hpakanttown` | "The tree is in our garden, but we are not allowed to eat the fruit." who: "a jade businessman, to Global Witness (2015, p.74)". Not called a proverb | ATTRIBUTED (quote verified); source chip "Global Witness 2015, p.74" | fade |
| 91 · 10:56–11:10 | The mines become a prize; the 2022 halt (split after "…prize in the war.") | `terrain` beat, then `story` `value` | Line 1: camera low over Hpakant, its outline pulses slowly. Line 2: date card "31 Mar 2022"; label "military government (then called the State Administration Council)"; "announced: halt to jade mining · reason given: safety, environment" | ATTRIBUTED (announcement); source chip "The Irrawaddy, 5 Apr 2022" | fade · news pulse |
| 92 · 11:10–11:18 | The KIA's reply | `story`, `quote` beat | Line "aimed at its funding" (small) on “aimed at its funding” +2.8 s; then the English quote as published, "…will only hurt the people" (marker on *only hurt the people*) on “only hurt the people” +6.4 s; who: "KIA spokesman, The Irrawaddy, 5 Apr 2022"; note "translated from English report". Spokesman not named on screen | ATTRIBUTED | fade |
| 93 · 11:18–11:30 | Control today, date-stamped | `terrain` (Hpakant area) | "2024: KIA and allies capture positions and mines" as a hatched halo round Hpakant labelled "schematic" on “captured positions” +3.6 s; then a split two-colour pin and "as of Dec 2026: control split and contested" on “split and fought over” +10.0 s. **No front lines drawn.** Re-check at script lock (FC 24b) | ESTABLISHED (2024); DISPUTED (current control); source chip "The Irrawaddy · DMG · Crisis Group, 2024–26" | fade |
| 93a · 11:30–11:45 | Today's government | `story`, 2 `big` beats (split after "…could not be free or fair.") | Line 1: "2025–26 · elections held by the military" (ESTABLISHED); under it "warned beforehand: could not be free or fair" with ATTRIBUTED and the source chip "UN Special Rapporteur Tom Andrews · UN High Commissioner Volker Türk · Human Rights Watch, Oct–Nov 2025", arriving on “human rights officials” +4.8 s. Line 2: "April 2026 · Min Aung Hlaing, the former coup leader, becomes president" on “became president” +15.6 s. Text only, no photo | ESTABLISHED (elections held; presidency) · ATTRIBUTED (the warnings); re-check at script lock | fade |
| 94 · 11:45–12:00 | Even the reporting system stopped (split after "…has stopped.") | `bars` state 9, then `story` | Line 1: the "≈ US$389 million" card returns small with its source chip "Myanmar EITI report FY2014/15"; a thin reporting line running into it from "MEITI reports" draws, then cuts off and greys on “has stopped” +3.2 s (the reports still exist; the process stopped, B12). Line 2: card "EITI · the Extractive Industries Transparency Initiative · asks countries to publish what they earn from mining" (no logo); stamp "suspended · 2021" on “suspended” +11.2 s | ESTABLISHED; source chip "EITI Board decision, 2021" | continue, then fade · soft stamp |
| 95 · 12:00–12:03 | Delisted | `story`, `value` | "29 Feb 2024 · delisted" stamp on “removed” +1.6 s | ESTABLISHED; source chip "EITI, 29 Feb 2024" | cut · soft stamp |

### Chapter 7 · Why it matters to the world · 12:03–13:00

| # · time | Purpose | Type → function | Layout and items | Evidence on screen | Transition · sound |
|---|---|---|---|---|---|
| 96 · 12:03–12:08 | Chapter card; the world | `world`, whole world, slow zoom 1.0→1.06 | Kicker "Chapter 7"; title "Why it *matters*"; Myanmar a small jade dot | none | fade · jade motif returns |
| 97 · 12:08–12:15 | The resource curse | `story`, `big` beat | Big "the *resource curse*" on “resource curse” +6.4 s; small "In our view" | OPINION; source chip "term used by Global Witness 2015, p.95" | cut |
| 98 · 12:15–12:25 | The pattern | `flow` (3 boxes) + a gold arrow overlay | "the hills (Hpakant)" → "the border" → "the showroom" on “something precious” +2.0 s; a gold "money" arrow travels right, away from the hills, on “pay the price” +9.2 s | OPINION | fade |
| 99 · 12:25–12:34 | The world in this story | `reel`, 4 fast shots, one per phrase | `c_hkpreview` on “auction houses” +3.2 s; `c_companymine` crop of the dump trucks on “heavy machines” +5.2 s (**no machine brand legible**, owner decision 2); the sanctions timeline still on “Western sanctions” +7.2 s; the LIVE phone on “livestream” +8.4 s | ESTABLISHED; source chip for the machines "Swedwatch 2020, via Reuters" | zoom/rise cuts |
| 100 · 12:34–12:49 | "Big state secret" | `doc` title card, then new art `bead` (G10) on a light frame | Line 1: report title *Jade: Myanmar's "Big State Secret"* (Global Witness, 2015) with "a jade businessman's words, to Global Witness" under it, on “big state secret” +4.8 s. Line 2 (split after "…'big state secret'."): one green bead moves right on white, its dotted trail fading behind it | ATTRIBUTED on line 1; "Illustration" chip on the bead; OPINION on the second sentence from “When so much jade” +5.6 s | fade |
| 101 · 12:49–13:00 | **The line to remember** | `view`, bg `c_companymine` (warm wide crop), slow push-in | Lilita 88: "The real price of *green*" on “real price of green” +0.8 s; then "…is paid in the hills where the stone is dug" on “paid in the hills” +8.0 s | OPINION (small) | fade · theme swells slightly |

### Ending · 13:00–13:27

| # · time | Purpose | Type → function | Layout and items | Evidence on screen | Transition · sound |
|---|---|---|---|---|---|
| 102 · 13:00–13:05 | Return to the object | `reel`, 2 shots | `c_vase` (`fit`), then cross-cut to `c_companymine` | none | zoom cut |
| 103 · 13:05–13:16 | The open question (split after "…benefit first?") | `story`, `big` beat, then 3 options | Title "Who should benefit *first*?"; options "the state" “The state” +4.8 s, "the people who live on the land" “people who live on the land” +6.0 s, "the miners who dig it" “miners who dig” +9.2 s, each with a comment icon | none | fade |
| 104 · 13:16–13:27 | Where to watch next | `endcard` (customised: G14) | Left: an empty 16:9 frame where YouTube's end-screen video element sits (Episode 12, "The secret mineral behind the AI revolution"); right: playlist frame "Myanmar and the World"; centre-bottom: RBS logo pops on “Research Based Story” +9.6 s. Keep the frames empty of text that the clickable elements would cover | none | fade · motif resolves |

Build notes for the whole film: `author_intro: False` and `standard_outro: False` (scene 104 is the ending). Use
`theme: "jade"` (G2), `burn_english_long: True`, `subtitle_my_scale` about 1.6 so the subtitle band stays below
y 770.

---
## 5. The locator system (BLUEPRINT §6: every place shown in context the first time)

The ladder runs in one continuous camera move where the pipeline allows it (scenes 20 → 21 → 22 → 23), so the viewer
never loses where they are: **world → Southeast Asia → Myanmar → Kachin State → Hpakant**.

| Place | First on screen | How it is located | Coordinates (WGS84) |
|---|---|---|---|
| Hong Kong | scene 2 | mini inset; `world` has no Hong Kong polygon, so a marker on the China coast | 22.30°N, 114.17°E |
| Hotan (Khotan) | scene 13 | `world` marker in far-west China | 37.11°N, 79.92°E |
| Beijing (Qing capital) | scene 13 | `world` marker | 39.90°N, 116.40°E |
| Jadeite regions (Guatemala, California, Russia, Japan) | scene 20 | `world` dots, "regions, not mine sites" | Motagua valley 15.0°N, 89.6°W · Clear Creek, California 36.40°N, 120.75°W · Itoigawa, Japan 37.04°N, 137.86°E · Russia: **Fact-checking to confirm the region the GIA names (Polar Urals or Sayan) before drawing it**; until then fill no point, write "Russia" beside the country |
| Myanmar (Burma) | scene 20 (dot), 21 (country) | `world` dot, then the `terrain` country with India, China and Thailand labelled | centroid ≈ 21.0°N, 96.0°E |
| Kachin State | scene 22 | `terrain` state fill (from `myanmar_regions`) plus the China border line | — |
| Hpakant | scene 23 | `terrain` big label | **25.61°N, 96.31°E** (FACTCHECK D1) |
| Myitkyina, Mandalay | scene 23 | `terrain` town labels | 25.38°N, 97.39°E · 21.97°N, 96.08°E |
| Hpakant → Mandalay | scene 23 | dashed line "≈ 400 km, straight line" | ≈ 404 km great-circle (FC 6c) |
| Bhamo, Ava (Inwa) | scene 26 | flat `map` markers | 24.27°N, 97.23°E · 21.86°N, 95.98°E |
| Yunnan, China | scene 26 | text label east of the border; **no province line** (no data in the repo; G7 adds one) | label ≈ 25.0°N, 99.5°E |
| Mogaung | scene 27 | flat `map` pin, map only, not narrated (owner decision 9) | 25.30°N, 96.93°E |
| Ruili, China | scene 49 | `terrain` pin on the border | 24.02°N, 97.85°E |
| Origin regions of migrants | scene 61 | flat `map`, region labels from `myanmar_regions` | — |
| Wai Khar (Hwehka) | scene 64 | label on the satellite image (finding 2) | from the image, not plotted |

**Map accuracy rules for this episode**
- Borders from `pipeline/data` (Natural Earth). No disputed borders occur in this region's frames except the
  China–India line, which stays out of frame (scenes 21–22 crop at 94°E west).
- **Rivers:** the current relief data (rivers of rank ≤ 6) has no Uru (Uyu) or Chindwin, so **no river near Hpakant is
  labelled** (FC 6b). The Irrawaddy may be labelled at Myitkyina and Mandalay because it is in the data.
- **Distances:** only the two checked figures appear: ≈ 400 km Hpakant–Mandalay (straight line) and "≈ 112 km west of
  Myitkyina" (scene 23, if room). No "near the border" wording; Hpakant is ≈ 150–200 km from China (FC 6d).
- **Arrows** for wars, migration and smuggling are labelled "directions only" or "schematic". None pretends to be a
  measured route.
- **Control maps (93):** a date stamp ("as of Dec 2026") and no front lines.
- Spellings follow `RESEARCH.md`: Hpakant, Myitkyina, Mogaung, Bhamo, Ruili, Kachin, Hotan (Khotan).

---

## 6. Typography

- **Titles:** Lilita One, 3–6 words, one highlighted word in jade green (`*word*` in `story.py`). Long video 64–96 px,
  vertical 96–120 px. Always in the title zone.
- **Kickers and labels:** Fredoka 30–40 px (long), 40–48 px (vertical), sentence case.
- **Handwritten notes:** Caveat, only for the legend (24), chapter numbers and the illustration notes.
- **Numbers:** Lilita, tabular, with the unit small (`US$` and `m`, `bn` in Fredoka at 50%). Money is always gold.
- **Burmese:** Noto Sans Myanmar in the subtitles; Burmese on-screen titles only in the Burmese-led stills (§10.6).
- **Chinese:** 翡翠 in WenQuanYi Zen Hei (bundled by G16), scenes 15 and Short 1 only.

### 6.1 Chapter cards (one design, seven times)
Kicker "Chapter N" in Caveat (jade green), title in Lilita on one line, a thin jade rule underneath. The title sits for
1.6 s centre-left, then shrinks to the top-left corner and stays as a running header while the scene continues (the
existing `reel` `title` overlay does this).

| Card | Scene | Title (highlight in jade) |
|---|---|---|
| Chapter 1 | 9 | A stone worth *millions* |
| Chapter 2 | 20 | Where the *green* comes from |
| Chapter 3 | 35 | The mountains that *disappear* |
| Chapter 4 | 46 | The market across the *border* |
| Chapter 5 | 59 | The *unwashed* |
| Chapter 6 | 74 | Who really *benefits*? |
| Chapter 7 | 96 | Why it *matters* |

YouTube chapter timestamps (for SEO): 0:00 cold open · 0:59 · 2:14 · 4:04 · 5:20 · 6:59 · 8:43 · 12:03. Production
confirms them from timing.json.

---

## 7. Photographs: Wikimedia Commons, licences checked through the API (26 Dec 2026)

Every file below was queried through the Commons API (`imageinfo` and `extmetadata`) on 26 Dec 2026, with the agreed
User-Agent. I recorded the licence, author and date and looked at the previews I could download (the rate limit
blocked a few). **No Global Witness, Crisis Group or KDNG photos** (copyrighted). The record necklace isn't shown, because
no licensed photo of it exists.

**Credit formats** (put them in `episodes/15-price-of-green/credits.json` as `{"short", "full"}`, as in episodes 12 and
14):
- On screen: "Photo: Author / Licence (Wikimedia Commons)".
- In the description: "File:Name by Author, Licence, URL".
- CC BY-SA files: say "cropped" in the description credit when cropped.

| Key | Commons file | Author / source | Licence (API) | Date · place | Scenes | Checked |
|---|---|---|---|---|---|---|
| `c_cabochon` | Jadeite cabochon from Myanmar - Burke Museum.jpg | Joe Mabel | CC BY-SA 3.0 | 14 Dec 2019 · Burke Museum, Seattle | 1, 11, 12 (new crop), 18; IG cover; thumbnail; carousel 1 | licence ✓, preview not seen (rate limit) |
| `c_hkpreview` | HK Wan Chai North HKCEC Christie's Auction 預展 preview exhibit November 2018 SSG 08.jpg | WiOOlcuielld | CC BY-SA 4.0 | 26 Nov 2018 · HKCEC, Hong Kong | 2, 99 | ✓ seen; **crop the lot card** |
| `c_hksamples` | HK 翡翠 Jade 玉石 samples with numbers December 2018 SSG 01.jpg | Jaudeoml Vome | CC BY-SA 4.0 | 8 Dec 2018 · Hong Kong | 2, 46 | ✓ seen |
| `c_companymine` | A large company Jade Mine in Hpakant 2018 January .jpg | Arezarni | CC BY-SA 3.0 | 13 Jan 2018 · Hpakant | 3, 7, 35, 39, 99, 101, 102; FB 5 | ✓ seen; no identifiable people; **no machine brand legible** in any crop |
| `c_mine1` | Jade Mine.jpg | Yin Min Tun (Yin_Min_Tun) | CC BY-SA 3.0 | 7 Apr 2018 · Hpakant area | 40, 59 | ✓ seen; distant crowds only; no push into the foreground |
| `c_mine2` | Jade Mine 2.jpg | Yin Min Tun | CC BY-SA 3.0 | 26 Mar 2018 · Hpakant area | 4 | ✓ seen; small figures, mostly turned away; crop to the upper two-thirds |
| `c_mine4` | Jade Mine 4.jpg | Yin Min Tun | CC BY-SA 3.0 | 25 Mar 2018 · Hpakant area | 40 (left 45% crop only) | ✓ seen; **one climber in the centre could be identified**, so he stays out of frame |
| `c_sentinel` | Deadly landslide in jade mine - Hpakant, Kachin State, Myanmar.jpg | European Union, Copernicus Sentinel-2 imagery (processed by DEFIS) | Attribution ("Contains modified Copernicus Sentinel data") | **3 Aug 2020** (image header; uploaded 5 Aug) · Hpakant | 5, 42, 64; Short 2; FB 6 | ✓ seen; finding 1 and 2; never reuse the Commons description text |
| `c_vase` | British Museum China Jadeite 1700s Arrow vase 11022019 1669.jpg | Vassil | CC0 | 1700s object; photo 11 Feb 2019 · British Museum | 7, 16, 102; FB 1 | ✓ seen |
| `c_cabbage` | Jadeite Cabbage, National Palace Museum.jpg | National Palace Museum, Taipei | OGDL-Taiwan 1.0 (attribution) | Qing dynasty · Taipei | 16; FB 2 | licence ✓; preview downloaded |
| `c_cixi` | FS-FSA A.13 SC-GR-275 Empress Dowager Cixi … (Freer and Sackler Archives) | Xunling (John Yu Shuinling) | public domain | c. 1903–05 · Summer Palace, Beijing | 18; FB 3 | licence ✓ (Smithsonian PD); caption "c. 1903–05" (FC) |
| `c_nephrite` | Large mutton fat jade … Hotan Cultural Museum lobby.jpg | John Hill | CC BY-SA 3.0 | 2011 · Hotan | 9, 10 | licence ✓; **check the frame shows only nephrite** |
| `c_rough` | 密支那產輝玉料.jpg | 丘崈 | CC0 | 13 Sep 2026 · output of Myitkyina area | 9, 11, 18; carousel 2 | licence ✓; no place in Chapter 1 captions |
| `c_kingfisher` | Common kingfisher in Japan, January 2019 - 谷崎7303.jpg | 谷崎かおる | public domain | Jan 2019 · Japan | 15 | licence ✓ (alternate: Andreas Trepte's, CC BY-SA 2.5) |
| `c_mandalay` | MandalayJadeInspection.jpg | Etan J. Tal | CC BY-SA 4.0 | 21 Feb 2019 · Mandalay Jade Market | 31; FB 4 | licence ✓; **preview blocked by the rate limit: Production checks for identifiable faces and crops to hands, torch and stone if needed** |
| `c_hpakanttown` | Hpakant City in January 2018.jpg | Arezarni | CC BY-SA 3.0 | 13 Jan 2018 · Hpakant | 23, 90; Shorts (portrait) | ✓ seen; people distant |
| `c_ruilibridge` | 瑞丽市-姐告大桥.jpg | 瑞丽江的河水 | CC BY-SA 4.0 | 23 Jun 2018 · Jiegao, Ruili | 49 | licence ✓ |
| `c_boulders` | Boulders of Jade (Nephrite and Jadeite) - British Museum.jpg | Andres Rueda | CC BY 2.0 | 2012 · British Museum | 33 | ✓ seen; captioned as "jade boulders", not as a nephrite/jadeite comparison (finding 5) |

**Alternates (checked, not used by default):** Chromian jade (Hpakan-Tawmaw Jade Tract …) 3 (15063941889).jpg (James St. John, CC BY 2.0; **maw sit sit, not imperial jade**, so only with the caption "Chromium-rich jade rock (maw sit sit), Kachin State · not imperial jade", final pass B2); Jadeite Sodium aluminum silicate Burma 3025.jpg (Dave Dyet, public
domain, 2007; only 637×543, framed inset only); Jade cabbage closeup.jpg (Peellden, public domain, 2005); Jadeite brush
holder with recluses, Qing, Metropolitan Museum of Art.JPG (Wmpearl, CC0); Mogaung, Myanmar (Burma) - panoramio (2).jpg
(mohigan, CC BY-SA 3.0, 2015); Common Kingfisher Alcedo atthis.jpg (Andreas Trepte, CC BY-SA 2.5).

**Not used:** Txu-pclmaps-oclc-22834566 h-10c.jpg (US Defense Mapping Agency TPC H-10C, 1990, public domain; dropped with the before/after, B1 and H3); Mapa Localització Jadeïta.jpg (redrawn instead, as RESEARCH asks); Olmec mask at Met.jpg (weak attribution,
off-topic); Raw jadeite jade - Burke Museum - 01.jpg (Californian stone, would mislead); Unfinished Jadeite rock with jade
Buddha.jpg (Chinese stone); Mogaung entrance.jpg (512 px, a statue of a political figure, off-topic).

**Photo safety rules applied:** no landslide victims, rescue or body images anywhere; no identifiable private miners in
close-up; drug use is words only (62); no machine brand readable (owner decision 2); the satellite image's burned-in
labels are handled by finding 2; the satellite date is always "3 Aug 2020".

---

## 8. Illustrations and AI reconstructions

**Nothing in this plan is AI-generated.** All the "drawn" visuals are made by the pipeline (stick figures, art
icons, typeset documents) and carry a burned-in **"Illustration"** chip, top-left, for their whole time on screen.

| # | Illustration | Scene | Engine | Label |
|---|---|---|---|---|
| I1 | The trader, the mule and the stone (the 1888 legend) | 24 | `stick`, doodle | Illustration + LEGEND |
| I2 | Mule caravan over the hills | 28 | `stick`, doodle | Illustration |
| I3 | The four kinds of actor in China's jade market | 50 | `stick`, doodle | Illustration |
| I4 | Phone with LIVE badge and a jade bangle | 7, 49, 99, TikTok | new art (G10) | Illustration |
| I5 | Slope cross-section (too-steep wall, waste heap, lake) | 68 | new art (G10) | Illustration · "based on Lin et al. 2021" |
| I6 | The green bead leaving on white | 100 | new art (G10) | Illustration |
| I7 | Scales: livelihoods against safety and fairness | 79 | existing art `scales` | (icon, no label needed) |

**Optional AI reconstructions, for the owner to supply (none can be generated here):**

| # | Subject | Scene | If supplied | If not |
|---|---|---|---|---|
| R1 | A mule caravan crossing forested hills from the jade tract towards Yunnan, 19th century, wide shot, no faces | 28 | `view`, slow pan; burned-in **"AI reconstruction"** chip top-left for the whole shot; natural colour, **no sepia, no scratches, no grain, no fake photo border**; described in the video description as AI-generated | doodle I2 (default) |
| R2 | A Qing palace workshop carving green jadeite, late 1700s, hands and tools only | 16 (as a third shot) | same rules | the two museum photos already cover it |

Never reconstruct (from RESEARCH): the 2015 or 2020 collapses, victims, rescues, any named person, the 2014 auction,
drug use, or any armed clash.

---

## 9. Numbers and the reveal

### 9.1 Number cards (all the big figures in the film)

| Scene | Figure | Colour | Tag | Animation |
|---|---|---|---|---|
| 2 | US$27.4 million | gold | ESTABLISHED | letters pop |
| 17 | 250–300 years vs thousands | ivory and jade bars | ESTABLISHED | bars grow |
| 33 | up to US$2.89 million per kg | gold | ESTIMATE | fade up |
| 43 | more than 100 | white | ESTABLISHED | static fade (no count) |
| 47 | US$12.3bn | gold | ESTABLISHED · OFFICIAL | count-up |
| 48 | 9 in 10 | jade and grey stone icons | ATTRIBUTED | icons fill |
| 49 | ¥1.6 billion | gold | ATTRIBUTED (one market, reported) | count-up |
| 56 | 5.4m kg vs 16.7m kg | slate | ESTIMATE | bars grow |
| 60 | ≈300,000 · up to 400,000 | slate | ESTIMATE | bars grow |
| 65 | at least 170 | white | ESTABLISHED | static fade (no count) |
| 75–77 | US$3.5bn · US$8bn · up to US$31bn | gold | ESTABLISHED · ESTIMATE · DISPUTED | bars grow (`bars`, G3) |
| 81 | ≈ US$389 million | gold | ESTABLISHED · OFFICIAL | "???" dissolves (G3) |
| 82 | under 2% | gold sliver | DISPUTED | bracket draws (G3) |
| 83 | 147 clinics | jade icons | ESTIMATE | icons fill |

### 9.2 The money chart (scenes 74–84, one continuous chart)
A horizontal bar chart in the action zone, x 120–1500, y 260–700. All money bars are gold, including the official-revenue bar (it is money too); the tags, not the colours, say how
far each figure can be trusted. **Never red for a money bar** (red means warning in this film). Each bar has its tag at the right end (the `bars` scene keeps tags in a column clear of the watermark) and its
source in the evidence rail. The axis is linear, labelled in US$ billions. The chart **rescales live** when the US$31bn bar
arrives (77): the earlier bars shrink, which shows the size of the jump.

### 9.3 The reveal, frame by frame (scenes 80–82, about 9:34–9:50)
1. **80 · "own records":** the chart dims to 20%. The "US$ ???" card from scene 8 slides in (same design, so the
   viewer remembers the promise). Paper rustle; one low piano note; the bed falls to a single held tone.
2. **81 · "few hundred million":** the "???" dissolves into **≈ US$389 million** (Lilita 200, gold), with a glass ting.
   Tag ESTABLISHED · OFFICIAL appears at once. Label: "government revenue from jade and gems, FY2014/15". Source chip
   on "transparency reports": "Myanmar EITI report FY2014/15 (via NRGI)". Small note: "MEITI says the figure may be
   overstated".
3. **82 · "under two percent":** the number shrinks into a bar; the US$31bn bar slides back in beside it. At this
   scale the US$389m bar is a gold sliver about 17 px wide against about 1,380 px (1.25%). The sliver glows, a bracket
   draws "**under 2%**", and the DISPUTED chip appears with "depends on Global Witness's US$31bn estimate".
4. **Silence S5 (2 s):** nothing new enters; a very slow push-in (1.00→1.03) keeps it alive. Then the chart fades and
   scene 83 enters.

---
## 10. Platform pieces

### 10.0 One shared design: cover, thumbnail and carousel slide 1
One image system, so the topic is recognisable everywhere (BLUEPRINT §6):
- **Split frame:** polished jadeite (`c_cabochon`, macro, jade glow) on one side and the company mine (`c_companymine`,
  terraces) on the other, joined by a jagged jade-green seam.
- **Lockup:** THE PRICE OF *GREEN* (Lilita, *GREEN* in jade green), with a small gold line under it.
- **Colours:** the ink-green background `#0B1411`; nothing else.
- **RBS mark:** the small logo, bottom-right, 6% of the width, 85% opacity, on every still. Videos keep the corner logo
  and the 16% centre watermark, which the build adds and refuses to skip.

| Piece | Size | Layout |
|---|---|---|
| YouTube thumbnail | 1280×720 | stone left (0–640), mine right; title right-aligned over the mine, 3 lines max; no small text; "US$27.4m" in gold top-right of the stone half |
| IG Reel cover | 1080×1920 | stone top (y 0–900), mine bottom (y 1020–1920), seam at about y 960; **the title and line sit inside the centre 1080×1440 (y 240–1680)**, centred at y 900–1100; "Who really benefits from the world's finest jade?" under it |
| Carousel slide 1 | 1080×1350 | as the cover, cropped: stone y 0–620, mine y 730–1350; title at y 560–760 |

Never write "Myanmar" in giant type on the thumbnail (BRAND: a curiosity title, not a keyword).

### 10.1 YouTube Shorts (4), vertical 1080×1920
Shorts 1–4 contain new lines, so they're built from a **separate episode folder, `episodes/shorts-10-price-of-green/`**,
which imports scene builders from the long video's `story.py` (as `episodes/shorts-06-tin-and-ai` does). Vertical
settings as in `shorts-09-citizen-vs-tribe`: `subtitle_my_top: 1282`, `subtitle_my_pop: false`, `subtitle_my_box: false`.
Every Short:
- puts words on screen in the first second;
- uses the `hook` header, plus the locator map line, "Myanmar is a country in Southeast Asia, between India, China
  and Thailand", over a vertical `terrain` zoom;
- ends on a 2 s card "Full story on RBS" with the cover lockup.

| Short | Hook frame (0–3 s) | Visual run (in order) | Notes |
|---|---|---|---|
| 1 "The newcomer jade" (≈55 s) | Title "A *newcomer*?" over `c_vase` | 9 pair (stacked vertically) → 10 → 11 → 13 world (China, vertical crop) → bridge line over the grey "?" → 14 arc → 15 翡翠 glyph and kingfisher → 16 vase and cabbage → 17 bars → 20 world dots → locator terrain → 2 big number → payoff over `c_cabbage` → ending question card | culture-curious viewers; no war content |
| 2 "What the satellites saw" (≈70 s) | Title "What the *satellites* saw" over `c_sentinel` (cropped, no labels) | context line over vertical terrain zoom to Hpakant → 59 → 63 date card on black → 64 satellite (vertical crop on the lake) → 66 → 67 study card → 68 cross-section → 69 *Nature* card → ending question | **no music under the hook and the 63–65 lines**; satellite stamp "Sentinel-2 · 3 Aug 2020"; no victims |
| 3 "The number nobody agrees on" (≈65 s) | Title "Worth *how much*?" over `c_hksamples` | 20 → locator → 47 → money chart 75–78 (bars stacked vertically) → 80–82 reveal (S5 shortened to 1.5 s) → 90 quote → ending question card with three options | release after the documentary; every tag visible |
| 4 "The sanctions gap" (≈55 s) | Title "The sanctions *gap*" over a world map (vertical crop) | 20 → locator → 46 → 51 cards (2003, 2008, 2016) → 52 → 53 timeline → 54 world → 55–57 weight bars → payoff over the Ruili bridge, **tagged OPINION** ("In our view…", B14) → ending question | release after the documentary |

### 10.2 TikTok: one story, three hooks, a new visual every 1–2 s
Same body each time (130 words, about 52 s). The hooks change only the first 2–4 s (spoken and on screen at once).

| Hook | 0–3 s visual |
|---|---|
| T1 contrast | split: stone top, mine bottom, the seam draws; "Who gets the *money*?" |
| T2 number | "US$27.4 *million*?" counting up over `c_hkpreview` (lot card cropped) |
| T3 mystery | `c_companymine` terraces, slow pull-out; "Mountains that *disappear*." + ATTRIBUTED chip and source "a jade businessman, Global Witness 2015" (the line now says "one jade businessman says", B15) |

| Body sentence | Visual beats (one every 1–2 s) |
|---|---|
| 1 necklace, 27.4m | `c_cabochon` macro → "US$27.4m" pops → Hong Kong dot on a mini globe |
| 2 northern Myanmar | world dot → terrain swoop to Myanmar with India / China / Thailand labels → Kachin fills |
| 3 Hpakant, machines | Hpakant label → `c_companymine` → crop on trucks |
| 4 hand-pickers | `c_mine2` (crop) → "hundreds of thousands" chip (ESTIMATE) |
| 5 2020, at least 170 | black "2020" → `c_sentinel` ("3 Aug 2020" stamp) → "at least 170" white, static. **Music out** |
| 6 3.5bn | bar grows, ESTABLISHED |
| 7 up to 31bn | long bar, DISPUTED chip, "Global Witness, British campaign group" |
| 8 few hundred million | the gold sliver lights, "≈ US$389m · official" |
| 9 who gets the rest? | three unlabelled gold arrows leave the bar; question in Lilita |
| 10 Full story on RBS | cover lockup, 1.5 s |

TikTok safe areas: keep captions and tags out of the right-hand 140 px (TikTok's buttons) and the bottom 320 px is
the subtitle band.

### 10.3 Instagram Reel (≈70 s) and cover
- **Cover:** §10.0.
- **Visual run, one line at a time:**
  1. vase;
  2. 翡翠 and the kingfisher;
  3. the cabbage;
  4. "US$27.4m";
  5. locator terrain;
  6. the mine and the pickers;
  7. 2 July 2020, the satellite image and "at least 170", with **music out**;
  8. the study card;
  9. the slope;
  10. the money sliver;
  11. the question.
- Same tags as the documentary. Burmese at y 1282, no box.
- **Date care:** the IG narration says "In July 2020", which is right for the collapse, but the satellite image on
  screen with it is stamped "Sentinel-2 · 3 Aug 2020". Never stamp the image "July".
- **Line 11** is now "So who really benefits from the world's finest jade?" (B16): the last card uses that wording.

### 10.4 Facebook Reel (≈115 s)
- **Visuals:** the documentary scenes, in story order: 1 → 2 → 10/11 → 13/16 → 20 → 21–23 → 3–4 → 60 → 63–65 → 67 →
  68 → 75–77 → 81–82 → 79 → 103.
- Square-safe framing (FB crops to 4:5 in the feed), so titles stay in y 420–1500.
- Ends on the question card with "Tell us in the comments".

### 10.5 Instagram carousel: 8 slides, 1080×1350 (texts from SCRIPT-DRAFT)
One grid for every slide:
- a 64 px margin;
- a header band (y 64–220) holding a Caveat kicker and a Lilita title;
- a body (y 240–1150);
- a source band (y 1180–1260) in Fredoka 26 px;
- the RBS mark bottom-right;
- a slide counter "n/8" bottom-left;
- ink-green background throughout.

| # | Visual |
|---|---|
| 1 | shared cover design (§10.0) |
| 2 | two stones side by side (`c_nephrite`, `c_rough`) with NEPHRITE / JADEITE chips; "Cr" in jade; ESTABLISHED chip |
| 3 | "US$27.4 million" in gold over a darkened `c_hkpreview`; ESTABLISHED chip; credit |
| 4 | the locator ladder as three stacked panels: Southeast Asia → Kachin State → Hpakant (with Mogaung and Ruili pins); "Map: RBS" |
| 5 | vertical timeline with the final-pass text (B17: "1885 Britain conquers upper Burma, then takes over the jade quarries · 1962 army coup; gem mining is later nationalised"); jade dots, warning years (2015/2020) with a thin red ring, "Dec 2026: control contested" with a DISPUTED chip |
| 6 | the money chart in miniature, with all four tags; the gold sliver; "under 2%" |
| 7 | sources list in Fredoka on a panel; no photo |
| 8 | the question in Lilita, then three small icons (save, share, play) |

### 10.6 Facebook photo story: 6 images, 1080×1350
Each image:
- the photo, full bleed in the top 1000 px;
- a caption band below in Fredoka;
- the credit line;
- the RBS mark.

Use the captions and photo lines from SCRIPT-DRAFT (final pass), with these production notes:

| # | Photo key | Change |
|---|---|---|
| 1 | `c_vase` | none |
| 2 | `c_cabbage` | none |
| 3 | `c_cixi` | none (public domain; "c. 1903–05") |
| 4 | `c_mandalay` | Production checks the faces first (§7) |
| 5 | `c_companymine` | none |
| 6 | `c_sentinel` | photo line as in the draft (B1): "Satellite image of the landslide site near Hpakant, 3 August 2020, the first cloud-free view after the 2 July collapse (European Union, 'Contains modified Copernicus Sentinel data 2020')". Crop out the burned-in labels or keep them only with finding 2 resolved |

---

## 11. Pipeline gaps to build (Production or Engine work, before the render)

Ordered by importance. Each one is small and reusable for later episodes.

**Already being built by another agent (uncommitted on 26 Dec 2026):**
- `pipeline/evidence.py` covers most of G2's tags, the source-line placement in G12, and the reconstruction labels;
- `pipeline/bars.py`, the `bars` scene, covers most of G3;
- `pipeline/stills.py` covers G15.

The rows below say only what this episode still needs from them.

| # | Gap | Spec |
|---|---|---|
| G1 | **Timed overlays in any scene** | A shared `overlays: [{kind, text, at, out, pos, style}]` list rendered by one helper in `scenes.py`, appended to every page. Kinds: `chip`, `tag`, `caption`, `source`, `text`, `label`, `inset`. `at` and `out` in seconds from the scene start (Production fills them from timing.json). Also `at` on `map` markers and routes and on `reel` shot labels. This is what makes every "on the word" cue in §4 buildable without splitting lines |
| G2 | **Theme "jade"; ATTRIBUTED tag; quote font** | Add `jade` to the themes, copied from `punch`, with the colours in §2.2 (accent key `gold` = `#34C38F`, plus `money`, `slate`, `grey`, `red`). **Add ATTRIBUTED to `evidence.TAGS`** (BLUEPRINT §5 now lists it; without it the build stops at scene 48). Add `quote_font: "fredoka"` for testimony quotes (41, 90, 92): the default quote beat is Caveat, which suits notes, not testimony |
| G3 | **Extend `bars` for the reveal** | `bars` already has timed bars, tags, callout ("under 2%"), linear, log and broken scales and a scale note. Still needed for 74–84 and 94: grouped states so one chart runs across lines 74–84 without a fade; a live rescale when a longer bar arrives (77); a `mystery` card "US$ ???" (8, 80) and `reveal: {from, to, at}` cross-dissolve, not a count-up (81); a `sliver` glow on the tiny bar (82); `dim` and three unlabelled `arrows` leaving a bar (84); `greyout` of a source line (94); a grey "gap" segment for the weight bars (55–57). Money bars use colour `gold`, never `red` (the module's docstring example uses red for the GW bar) |
| G4 | **`doc` scene: document close-up** | Typeset page on paper texture (no fake age): header (issuing body, date, reference no.), 3–6 lines of **verbatim** text, a jade marker sweep across `highlight` at `at`; date stamp chip; `licence` line. Scenes 29 (Hansard 1887), 51 (JADE Act), 85 (UN A/HRC/42/CRP.3), 100 (Global Witness title) |
| G5 | **Scene entry types** | `enter: "fade"` (default) / `"cut"` / `"continue"` (no fade, the next scene's first frame matches) / `"black"` (hard cut to black for S1 and S4). Done in `build.py` where the 0.5 s fade from black is applied |
| G6 | **`world` labels, timed arcs, insets** | `labels: [{text, lon, lat, size}]` for country names (there is no text layer today); `at` on arcs and markers so 14 can add the jade arc mid-scene; a `pulse` marker style; a reusable mini `inset` (world → point) for 2 and 64 |
| G7 | **Terrain lines and Yunnan** | `lines: [{coords or border: ["Kachin", "China"], style: solid or dash, label, at}]`. The border is computed as the shared edge of the Kachin polygon (`myanmar_regions`) and China (`world.geojson`), snapped within 2 km. Add `pipeline/data/yunnan.geojson` from Natural Earth admin-1 (public domain) for the Yunnan label and a faint outline |
| G8 | **relief.py bbox parameter** | `--bbox lon0,lat0,lon1,lat1` (the BBOX constant is fixed today) to build a z10 Hpakant inset (96.0–96.7°E, 25.3–25.9°N) for scenes 34, 91 and 93. The z8 map of episode 14 is reused for 21–23 |
| G9 | **Stick props and the paper transition** | Props `mule` (with panniers), `stone` (a rounded boulder with a green glint and a `glint` animation), `phone` (with a LIVE badge and a bangle on screen). Doodle scenes enter and leave with a cream `#F3EBDD` fade plus the paper sound, instead of the black fade |
| G10 | **Art and dot icons** | New `art.py` drawings: `slope` (cross-section: pit wall, waste heap, lake, arrow), `bead` (one green bead and a dotted trail), `clinic` (a small cross icon). `dots` beat option `icon: "clinic" or "stone"`, so 48 and 83 use icons, not circles |
| G11 | **Chaptered music, drop-outs and effects** | `music.py`: `sections: [{start, end, style, level}]` with 2 s crossfades, `dropouts: [[t0, t1]]` (fade 0.8 s) and `hold: [{t, note, dur}]`, all keyed to scene ids and resolved from timing.json. New `pipeline/sfx.py`: synthesised `ting`, `paper`, `stamp`, `hooves`, `wind`, `blip`, `lownote` (sine/noise recipes, no samples), placed by per-line `sfx: [{name, at}]` and mixed at −30 dB. Ducking stays at about −27 dB under the voice |
| G12 | **Photo caption chip** | Source lines now go in the evidence rail (evidence.py). What's still missing is a `caption` key on `view` and `reel` shots: one chip "place · date · Photo: author / licence" at x 64, y 670–720 (16:9) and y 1140–1190 (9:16), replacing today's bottom-right credit, which sits under the subtitles in 16:9 |
| G13 | **`flow` converge layout** | `layout: "converge"`: two boxes with arrows into a centre box (scene 88). The default left-to-right flow is used for 98 |
| G14 | **End card slots** | `endcard` option `slots: [{kind: "video" or "playlist", box}]` that draws empty, framed 16:9 areas where YouTube's end-screen elements go, plus the logo pop. No text under the slots |
| G15 | **Stills: split key art** | `stills.py` provides `key_art`, the cover (title in the centre 1080×1440), the thumbnail, carousel layouts and the photo story, each with the RBS mark. Still needed: a two-photo split (`photo` + `photo2`, seam angle, seam colour jade) for the shared design in §10.0, or a pre-composed split image as the `photo`. Carousel slide 4 needs the three-panel locator image (render the three `terrain` frames as stills and stack them) |
| G16 | **Bundled CJK font** | Copy a CJK font into `pipeline/fonts/` so 翡翠 renders on any machine. Prefer a 2-glyph subset of Noto Sans SC (OFL); if it isn't available, the installed WenQuanYi Zen Hei (GPL with font-embedding exception) subset to 翡翠. Record the licence in `pipeline/fonts/` |

Not a gap, but required: `episodes/15-price-of-green/credits.json` (§7) and `episodes/shorts-10-price-of-green/`
(§10.1).

---

## 12. Frame checklist for Production

Check these frames from the render (`--fast` first, then full), in addition to the standard checks.

**Brand and safe zones (every scene)**
- [ ] The logo is visible top-right on every frame, and no title, chip or map label touches it (x > 1740, y < 160 in 16:9).
- [ ] The centre watermark is present on every frame at 16%. No small text sits exactly under it.
- [ ] No overlay enters the subtitle band (16:9: y > 760; vertical: y 1230–1700). English and Burmese never collide.
- [ ] Burmese subtitles are still (no pop, no box) and broken at the `|` phrase marks.

**Evidence**
- [ ] Every fact in §4 that has a source chip shows it within 1 s of the fact being spoken.
- [ ] The tags in 33, 48, 49, 56, 57, 60, 65, 70–72, 75–78, 81–83, 86–93a and 100 match §4 exactly (pills as in §2.3,
  ATTRIBUTED always with its source line).
- [ ] Every photo has its caption chip with place, date and credit, and Chapter 1 captions name no country (finding 4).
- [ ] Scenes 24, 28, 50, 68 and 100 show the "Illustration" chip for their whole duration. Scene 24 also shows LEGEND.
- [ ] Scene 29's highlighted words and scene 85's fragment match the source text word for word.

**Truth and safety**
- [ ] 2: the Christie's lot card isn't readable; the caption says "not the 2014 sale".
- [ ] 4, 40, 59: no identifiable face at full resolution (pause and zoom); the climber in Jade Mine 4 is out of frame.
- [ ] 12 and 18 use the cabochon, never the St. John maw sit sit photo; 42 shows no 1990 map.
- [ ] 5 and 42: the satellite labels are cropped out; 64: our label is "Wai Khar (also written Hwehka)", or no label if
  Fact-checking hasn't confirmed it.
- [ ] 5, 42, 64, Short 2, TikTok, FB 6: the satellite date stamp reads **3 Aug 2020** (never July, never 5 Aug).
- [ ] 43 and 65: casualty figures are white, static, with no count-up and no red. Music is out (S2, S4).
- [ ] 62: no image of any person; no percentage.
- [ ] 86, 87, 99: no person or company named, no logo, no machine brand readable.
- [ ] 93: no front lines; the date stamp "as of Dec 2026" is visible.
- [ ] 23: no river labelled near Hpakant; the distance reads "≈ 400 km, straight line".

**Motion**
- [ ] No photo or card is held still longer than 5 s. Check especially 2, 7, 17, 43, 49, 57, 77, 83, 91, 93a, 94 and
  100, which run 10–16 s. Each needs a new element or shot at least every 3 s.
- [ ] Scenes 21 → 22 → 23 are one continuous camera move with no fade.
- [ ] The reveal: "???" dissolves on "few hundred million" (81); the sliver and bracket arrive on "under two percent"
  (82); then 2 s of silence with a slow push.

**Sound**
- [ ] One bed, ducked to about −27 dB under the voice; sections change at the chapter cards.
- [ ] The silences S1–S5 are where §3 says they are and last that long.
- [ ] No effect plays over a casualty line.

**Platform stills**
- [ ] IG cover: the title is inside y 240–1680; the cover, thumbnail and carousel slide 1 share the same design.
- [ ] Every still has the small RBS mark. The carousel is 8 slides at 1080×1350; the FB photo story is 6 images.
- [ ] The thumbnail stays readable at 168×94 (YouTube's small size): title and stone only.

---

## 13. Decisions for the owner

1. **AI reconstructions R1 (caravan) and R2 (Qing workshop).** Will you supply them? The default plan doesn't need
   them: the doodle and the museum photos cover both. If supplied, each carries a burned-in "AI reconstruction" label,
   has no fake age, and is listed in the description.
2. **English subtitles in the long video:** burn both English and Burmese in, as in episodes 12 and 14 (this plan
   assumes so), or Burmese only with English as YouTube captions, which frees about 110 px of the frame.
3. **Kingfisher in scene 15:** a real photo (public domain, Japan, so the bird isn't from Myanmar; it is the species
   that matters) or a drawn kingfisher. The plan uses the photo.
4. **The Hwehka label in scene 64.** The satellite image has the publisher's own label "Hwehka Village". If
   Fact-checking confirms it is the same site as Wai Khar, we add "Wai Khar (also written Hwehka)"; if not, the label is
   cropped out. Either way, no decision is needed from you unless you know the local spelling.

---
