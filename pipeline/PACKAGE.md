# The multi-platform package: episode keys

This page lists the keys that `pipeline/build.py` reads for the full package (`docs/FORMAT.md`): evidence labels on
screen, reconstruction labels, the bar-comparison scene, timed overlays and cues, platform cuts and stills. Each key
is optional. An episode that uses none of them builds exactly as before; `shorts-09-citizen-vs-tribe` is the regression check.

Build commands:

| Command | What it builds |
|---|---|
| `python3 pipeline/build.py episodes/<id>` | everything: stills, long video, Shorts, platform pieces |
| `--only long` / `--only shorts` / `--short <id>` | one part, as before |
| `--only pieces` (`--piece tiktok-contrast`) | the platform cuts only (all, or one piece or one TikTok version) |
| `--only stills` | thumbnail, Reel cover, carousel and photo story only |
| `--out <folder>` | write somewhere other than `output/<id>/` |
| `--strict` | fail if a video is outside its platform length limit |
| `--fast` | quick preview encode |

Length limits checked after every build (`build.LIMITS`): TikTok 30–75 s, IG Reel 30–90 s, FB Reel 60–120 s, Shorts up
to 180 s. The long video is checked against `"long_length": [min, max]` (seconds) if the episode gives it.

---

## 1. Evidence tags and source lines (`pipeline/evidence.py`)

Turn the evidence rail on for the whole episode with `"evidence_style": "rail"`. The rail sits top-right in 16:9 (one
row left of the logo, y 34–90) and in a left column in 9:16 (x 34–300 from y 740, beside the watermark). It never
overlaps the subtitles, the logo or the centre watermark.

| Key | Where | Example |
|---|---|---|
| `evidence` | scene or line | `"ESTABLISHED"`, `"DISPUTED"`, `"ESTIMATE"`, `"OPINION"`, `"ATTRIBUTED"`, `"LEGEND"`, `"RECONSTRUCTION"`; a qualifier in brackets: `"ESTABLISHED (official)"` |
| `source` | scene or line | `"Global Witness 2015, p.26"` → "Source: Global Witness 2015, p.26"; `"Map: RBS"` is shown as written |
| `evidence: null` / `source: null` | line | clears the tag or source from that line on |
| `evidence_pos` | scene | `"left"`, `"right"`, `"top"` (9:16), `"top-right"`, `"top-left"` (16:9) |
| `evidence_top` | scene | rail y position in px (9:16 column; in 16:9 it moves the top rail down. 16:9 stick scenes with a title default to title_y + 150; 9:16 stick scenes put the rail in one row under the title, or at y 250 (under the hook header) with no title) |

An unknown tag stops the build with a message (e.g. a typo such as `ESTABLISED`).

```json
{"type": "view", "bg": {"src": "images/c_mine.jpg"},
 "lines": [{"en": "...", "my": "...", "evidence": "ESTIMATE (single source)", "source": "Global Witness 2015, p.26"}]}
```

## 2. Reconstruction labels

`"reconstruction": "ai"` burns in **AI reconstruction**; `"illustration"` burns in **Illustration**. The label shows for
the item's whole time on screen. It is allowed on a scene, on `scene.bg`, on each `reel` shot, on stills and on photo-story
items.

Two checks enforce it:
- the build stops if a flagged scene can't carry a label or the label is missing from the HTML;
- `render.js` samples the frames inside the label's time window. The label must be in frame, at opacity 0.9 or more,
  and the topmost visible element at its centre, or the render fails with "Reconstruction label not visible at X s".

```json
{"type": "reel", "shots": [{"src": "art/phone_live.svg", "fit": true, "reconstruction": "illustration"}]}
```

## 3. Bar comparison: `"type": "bars"` (`pipeline/bars.py`)

```json
{"type": "bars", "title": "Under *2%*", "kicker": "Jade and gems", "unit": "US$", "scale": "linear",
 "bars": [{"label": "Global Witness estimate, 2014", "value": 31e9, "display": "up to US$31bn", "tag": "DISPUTED", "color": "money", "at": 0.3},
          {"label": "Government revenue, FY2014/15", "value": 389e6, "display": "≈ US$389m", "tag": "ESTABLISHED (official)", "color": "money", "at": 0.9}],
 "callout": {"text": "under 2%", "tag": "DISPUTED", "note": "depends on Global Witness's US$31bn estimate", "bar": 1, "at": "@under two"}}
```

- `scale` is one of: `"linear"` (to scale); `"log"` (`log_min`, `log_max`); or `"broken"` (`break_at`: longer bars
  are drawn cut). A scale note is always shown.
- Timing: `at` is seconds, or an `"@phrase"` cue; `at_line` is a line index, with an optional `delay`.
- 9:16 only: `rows_top` (px) moves the first bar row down, e.g. to 480 with `"evidence_pos": "top"` and
  `"evidence_top": 350`, so the evidence rail sits in one row under the title instead of the left column over the bars.
- Colours:
  - `"money"` is gold, the default for every money figure;
  - `"slate"` is for governments and official datasets;
  - `"grey"` is for unknown or unrecorded values;
  - any theme key or hex also works.
  - Red is for warnings only.
- Works in 16:9 and 9:16. Tags sit in a column clear of the watermark.

## 4. Timed overlays, caption chips and cues (`pipeline/overlays.py`, `build.resolve_cues`)

Any scene can carry `"overlays"`:

```json
"overlays": [{"kind": "text", "text": "US$27.4 million", "at": "@twenty-seven", "pos": "center", "size": 150, "color": "money"},
             {"kind": "chip", "text": "COMING UP", "at": "@official records", "out": 9.0, "pos": "low"},
             {"kind": "tag", "tag": "DISPUTED", "text": "some estimates: up to 200", "at": "@were killed", "x": 120, "y": 560},
             {"kind": "img", "src": "/abs/path/c_kingfisher.jpg", "at": "@after the bird", "x": 1150, "y": 150, "w": 600, "h": 420},
             {"kind": "stamp", "text": "delisted", "at": "@removed", "x": 1200, "y": 260},
             {"kind": "note" | "caption" | "ring", ...}]
```

- **Kinds:**
  - `text`: Lilita, with `*word*` highlighted;
  - `chip`: a Fredoka pill;
  - `note`: small text with no panel;
  - `tag`: an evidence pill plus text;
  - `caption`: the photo caption chip;
  - `img`: a framed inset photo;
  - `ring`: a circle at x, y, r;
  - `stamp`: a rotated stamp.
- **Placement:** use `pos` (`title`, `center`, `low`, `right`, `top`, `mid`) or `x`/`y` in px. Keep clear of the
  subtitle band (16:9: y > 760).
- **Caption chip (photo place · date · credit):**
  - `"caption": "Hpakant · 13 Jan 2018 · Photo: Arezarni / CC BY-SA 3.0 (Wikimedia Commons)"` on a scene, or on a
    `reel` shot;
  - it sits bottom-left (16:9: x 64, y 668; 9:16: y 1138), above the subtitles;
  - it replaces the old bottom-right credit, which sat under the subtitles in 16:9;
  - `map`, `image`, `phone` and `shot` scenes already use `caption` for their own text, so they get no chip;
  - an overlay `{"kind": "caption", "x": 64, "y": 470}` can be moved with `x`/`y` (e.g. under an inset photo).
- **Cues:** `"@phrase"`, `"@phrase+0.4"` and `"@#2"` (the start of the scene's third line) work in `at`, `out`,
  `shrink_at`, `split_at`, `draw_at` and in the `cam_t` list.
  - The build resolves each cue to seconds from the scene start, from the phrase's position in the spoken line (the `say`
    text, else the English) and the voice's speech segments.
  - A phrase that isn't in the scene's narration stops the build.

Other keys added for this:

| Key | Where | Example |
|---|---|---|
| `at` | `reel` shot | `"@mining town"`: explicit cut time |
| `zoom` | `reel` shot | `[1.16, 1.0]`: Ken Burns from/to |
| `size` | `reel` shot or `bg` | `"220%"` (`background-size`, with `pos` as the crop centre) |
| `kb` | `bg` | `"in"`, `"out"` (default) or `"none"` |
| `at` | `world` markers and arcs | e.g. `"@far west"` |
| `labels` | `world` | `[{"text", "lon", "lat", "size", "color", "at"}]` (text-only country names) |
| `crop` | `story` img beat | `{"w": 470, "h": 470, "pos": "62% 50%"}` cuts the framed picture to a box (object-fit: cover) |
| `subtitle_my_latin_scale` | episode | scale Latin words inside Burmese lines to the Burmese letter size (ep15: 0.64); off by default |
| `short_endcard_len` | episode | seconds of the end card after each Short (default 3.0; shorts-10 uses 2.0) |
| `subtitle_my_pack` | episode | max Burmese line width in px (measured with Noto Sans Myanmar Bold at the subtitle size; ep15: 1600): whole hand-broken phrases may share a line, at most 2 lines, grouping chosen so the shortest subtitle is longest; off by default |
| `subtitle_my_cross` | episode | seconds (ep15: 0.7): a Burmese subtitle under `subtitle_my_min` may borrow time from a touching neighbour across a line boundary, never moving a boundary further than this from the speech; off by default |
| `labels[].out` | `terrain` | a label fades out at this time or cue (e.g. `"out": "@#2"`), so it does not slide into the subtitles as the camera moves |
| `color` | `map` routes | e.g. `"red"` |
| `hl` | `story` beat | `"money"`: highlight colour of `*word*` |
| `calm` | `story` `value` beat | `true`: a plain fade, for casualty figures (never a pop or count-up) |
| `theme` | scene | `"doodle"`: a paper-world drawing inside a dark film |
| `music_out` | line | `true`: the music bed fades out under that line (and its pause) |
| `pause` | line | extra seconds of silence after the line |

New stick props: `mule` (`"stone": true` puts a glinting stone in the pannier), `stone`, `phone` (with a LIVE badge).

Theme `"jade"` (episode 15): ink green-black. The accent key `gold` is **jade green** (`#34C38F`). The money colour is
`money` (`#F2B52E`); `slate`, `grey`, `ivory` and `red` are for warnings. Lilita titles, Fredoka labels, Caveat notes;
testimony quotes are in Fredoka.

## 5. Platform cuts: `"pieces"`

Each piece is a vertical video with **its own narration and scenes**. It keeps the logo, the watermark and the
episode's vertical subtitle style (`subtitle_my_top`, `subtitle_my_pop: false`, `subtitle_my_box: false`).

```json
"pieces": [
  {"id": "tiktok", "hook": "Who gets the *money*?",
   "versions": {"contrast": [hook scenes...], "number": [hook scenes...], "mystery": {"scenes": [...], "hook": "Mountains that *disappear*"}},
   "scenes": [shared body scenes...], "endcard_len": 1.5},
  {"id": "reel-ig", "scenes": [...], "endcard": {"title": "The price of green", "cta": "Full story on RBS"}},
  {"id": "reel-fb", "scenes": [...], "subtitles": {"subtitle_my_scale": 2.2}, "length": [60, 120]}]
```

- **Output files:** `tiktok-<version>.mp4` (each version = its hook scenes + the shared body), `reel-ig.mp4` and
  `reel-fb.mp4`.
- **Narration and subtitles:** each piece gets its own TTS, cached as `<name>_narration_ai.wav`. Its subtitles go to
  `subs/<name>.en.srt` and `subs/<name>.my.srt`.
- `endcard`: `false` drops it; `endcard_len` defaults to 3 s.
- `length` overrides the platform limit.

## 6. Stills (`pipeline/stills.py`)

| Key | Output | Size |
|---|---|---|
| `key_art` | one design shared by the three below | — |
| `cover` | `reel-ig-cover.jpg` (title inside the centre 1080×1440) | 1080×1920 |
| `thumbnail` with `"layout": "key_art"` | `thumbnail.jpg` | 1280×720 |
| `carousel` | `carousel/NN.jpg`; layouts `cover`, `fact`, `map`, `timeline`, `numbers`, `sources`, `end` | 1080×1350 |
| `photo_story` | `photo-story/NN.jpg`, captioned or clean | 1080×1350 |

- Every still carries the small RBS mark.
- Any slide can carry `evidence`, `source` and `reconstruction`. The label check runs on stills too.
- A `thumbnail` without `layout` keeps the original 1920×1080 renderer.

```json
"key_art": {"photo": "images/c_cabochon.jpg", "kicker": "Research Based Story", "title": "The price of *green*",
            "line": "Who really benefits from the world's finest jade?", "credit": "Photo: Joe Mabel / CC BY-SA 3.0"},
"cover": true, "thumbnail": {"layout": "key_art", "title": "The price|of *green*"},
"carousel": {"series": "The price of green", "slides": [{"layout": "cover"},
             {"layout": "fact", "photo": "images/c_rough.jpg", "kicker": "Two stones", "title": "Jade is *two* stones",
              "text": "...", "evidence": "ESTABLISHED", "source": "GIA"}, {"layout": "end"}]},
"photo_story": {"captioned": true, "items": [{"photo": "images/c_vase.jpg", "caption": "...", "credit": "..."}]}
```
