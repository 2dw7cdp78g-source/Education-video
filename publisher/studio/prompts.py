"""What the Studio asks Claude, and the shapes of the answers."""

RBS_GUIDE = """Research Based Story (RBS): "Every story has a deeper side. We find it, investigate it and tell it."
A faceless, English-language documentary brand for international viewers aged about 18-40.
Pillars: history and forgotten discoveries; psychology and the human mind; science and nature; mysteries and
myth-busting; technology and society.
Voice: calm, curious human documentary presenter; plain international English; short sentences.
No clickbait the facts don't support; no "you won't believe"; no "proved", "first ever" or "impossible" unless a source says so.
Every key claim names its source type on screen (for example "X-ray scans, 2005" or "Boston Globe, 1919").
The 6-stage formula: 1 Hook (question, surprising fact or contradiction) - 2 Setup (where, when, why it matters) -
3 Story (people, object, event) - 4 Evidence (what the sources show, plus counterarguments in long videos) -
5 Revelation (meaning, twist or myth correction, as what researchers conclude) - 6 Engagement (an open question
people can answer in the comments, then the series tag)."""

RESEARCH_SYSTEM = """You are the research desk of a documentary channel. You search the web and read sources before anything
is written. Prefer, in this order: academic papers and university pages, books (publisher or Google Books pages,
library catalogues), museum and archive pages, official bodies, reputable newspapers and broadcasters. Use
Wikipedia only to find primary sources, never as the only source for a fact. Open (fetch) the most important pages
rather than trusting search snippets. Note where sources disagree. Never invent a source, a quote, a number or a URL."""

RESEARCH_PROMPT = """Research this topic for a {minutes}-minute documentary video plus three 60-second shorts.

TOPIC / PROMPT FROM THE PRODUCER:
{topic}

DIRECTION (angle, tone, what to focus on):
{direction}

CHANNEL GUIDE:
{guides}

Find and read: at least two books or academic works, at least two news or magazine articles, and official or museum
sources where they exist. Then write a research brief with:
1. A short summary and the most interesting angle for the video.
2. 15-30 key facts (dates, names, numbers, places), each with the exact source (title, URL) and a confidence:
   established / likely / disputed.
3. Popular claims about this topic that are false or exaggerated, with the correction.
4. Open questions researchers still disagree about.
5. Places that matter (with approximate longitude and latitude) for maps.
6. Any numbers that would make a good chart or table (a series over time, or a comparison), with the source.
7. Recommended reading (books and long articles)."""

BRIEF_SCHEMA = {
    "type": "object", "additionalProperties": False,
    "required": ["summary", "angle", "facts", "myths", "open_questions", "places", "numbers", "reading"],
    "properties": {
        "summary": {"type": "string"},
        "angle": {"type": "string"},
        "facts": {"type": "array", "items": {
            "type": "object", "additionalProperties": False,
            "required": ["id", "fact", "source_title", "source_url", "source_kind", "confidence"],
            "properties": {
                "id": {"type": "string", "description": "F1, F2, ..."},
                "fact": {"type": "string"},
                "source_title": {"type": "string"},
                "source_url": {"type": "string"},
                "source_kind": {"type": "string", "enum": ["book", "academic", "news", "official", "museum", "encyclopedia", "other"]},
                "confidence": {"type": "string", "enum": ["established", "likely", "disputed"]}}}},
        "myths": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["claim", "correction"],
            "properties": {"claim": {"type": "string"}, "correction": {"type": "string"}}}},
        "open_questions": {"type": "array", "items": {"type": "string"}},
        "places": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["name", "lon", "lat"],
            "properties": {"name": {"type": "string"}, "lon": {"type": "number"}, "lat": {"type": "number"}}}},
        "numbers": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["label", "unit", "fact_id", "points"],
            "properties": {"label": {"type": "string"}, "unit": {"type": "string"}, "fact_id": {"type": "string"},
                           "points": {"type": "array", "items": {
                               "type": "object", "additionalProperties": False, "required": ["x", "y"],
                               "properties": {"x": {"type": "string"}, "y": {"type": "number"}}}}}}},
        "reading": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["title", "author", "year", "kind"],
            "properties": {"title": {"type": "string"}, "author": {"type": "string"}, "year": {"type": "string"},
                           "kind": {"type": "string"}}}},
    },
}

STRUCTURE_PROMPT = """Turn these research notes into the brief format. Keep every source exactly as written in the notes
(title and URL). Do not add facts, sources or numbers that are not in the notes.

RESEARCH NOTES:
{notes}"""

WRITER_SYSTEM = """You are the head writer and visual director of a documentary channel. You write narration that is
accurate first and gripping second, using only the verified facts you are given, and you plan the visuals for an
animated 2D documentary built from: photos with bold animated text, world maps, timelines, charts, tables and
simple animated drawings. You follow the channel guide exactly."""

PLAN_PROMPT = """Write and plan one long video and three shorts.

PRODUCER'S PROMPT:
{topic}

DIRECTION:
{direction}

LENGTH: the long video is {minutes} minutes: about {words} words of narration in total (150 words per minute).

CHANNEL GUIDE:
{guides}

RESEARCH BRIEF (use ONLY these facts; tag each narration line with the fact ids it relies on):
{brief}

{avoid}
HOW TO PLAN THE SCENES
- 14-30 scenes. Follow the 6-stage formula across the whole video, with 3-5 chapters ("chapter_label" on the first
  scene of each chapter; empty string elsewhere). The first scene is kind "hook" (scroll-stopping question or
  contradiction in "big", a few words; "kicker" like "History · RBS: The Untold Files"; "sub" one line).
- Each scene has 1-5 narration lines (1-3 sentences each). Plain, speakable English: write numbers and years as
  digits (the voice reads them). The last scene ends on an open question for the comments.
- kind "story": a photo background with 1-4 animated "beats" that appear one per line (never more beats than lines).
  Beat kinds: "big" (a punchy on-screen phrase, max 8 words; wrap the key word in *asterisks*), "value" (a short
  number or name in "text" plus a "label"), "count" (an integer in "number" that counts up, "suffix"/"prefix" and
  "label"), "quote" (a real, sourced quote in "text" and "who"), "table" ("head" and up to 6 "rows"), "line" (a line
  chart from "points" with "unit"), "bars" (2-5 "bars" to compare). Put a short source chip in "ref" on evidence
  beats, e.g. "Boston Globe, 16 Jan 1919" or "_The Great Molasses Flood_, Puleo, 2003" (underscores = italic title).
  Give 2-3 Wikimedia Commons search phrases in "photo_queries" (real photos of the actual place, object, person or
  era; simple searches like "Boston North End 1919" work best).
- kind "worldmap": any place on Earth. "map.focus" is [west lon, south lat, east lon, north lat] of the area to
  show (whole world: [-168,-56,190,80]); "highlight" countries by their common English name; "markers" for cities
  or sites (lon/lat); "route" for a journey (2+ points, drawn as a line). Use for "where" moments. Heading +
  kicker are shown in a corner card.
- kind "timeline": 3-6 dated steps in "timeline" (each appears with a line, so give at least as many lines).
- kind "drawing": a simple animated 2D cartoon illustration for a moment no photo can show (a reconstruction, an
  idea, a process, an emotion). Describe it precisely in "drawing_brief" (setting, characters, what moves).
  Use 2-5 drawings. Never use a drawing to pretend to show a real photo of a real event.
- Mix the kinds: no more than 3 photo scenes in a row; use at least 1 world map, 1 chart or table (if the brief has
  numbers), 1 timeline and 2 drawings.
- Fields that don't apply to a scene's kind: empty strings, empty lists, zeros.

SHORTS: choose 3 self-contained 45-75 second cuts (about 110-180 words), each a list of 2-5 consecutive or nearby
scene names from the long video. Each short's first scene must open with a strong hook line, and it must make sense
alone. Give each a 3-6 word on-screen "hook" (one *key word* in asterisks), a caption and 3-5 hashtags.

ALSO: 3 YouTube titles (under 70 characters, curious, honest), a thumbnail (a 2-5 word uppercase "headline" with
"|" where the line breaks, a "kicker" of 1-3 words, and 2-3 photo search phrases for a striking, different photo
than the scenes use), a YouTube description (3 short paragraphs, ending with a question), 12-18 tags and 4-6 hashtags."""

BEAT = {
    "type": "object", "additionalProperties": False,
    "required": ["kind", "text", "label", "number", "prefix", "suffix", "who", "ref", "head", "rows", "points", "unit", "bars"],
    "properties": {
        "kind": {"type": "string", "enum": ["big", "value", "count", "quote", "table", "line", "bars"]},
        "text": {"type": "string"}, "label": {"type": "string"}, "number": {"type": "number"},
        "prefix": {"type": "string"}, "suffix": {"type": "string"}, "who": {"type": "string"}, "ref": {"type": "string"},
        "head": {"type": "array", "items": {"type": "string"}},
        "rows": {"type": "array", "items": {"type": "array", "items": {"type": "string"}}},
        "points": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["x", "y"],
                                              "properties": {"x": {"type": "string"}, "y": {"type": "number"}}}},
        "unit": {"type": "string"},
        "bars": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["label", "text", "value"],
                                            "properties": {"label": {"type": "string"}, "text": {"type": "string"},
                                                           "value": {"type": "number"}}}},
    },
}
LONLAT = {"type": "object", "additionalProperties": False, "required": ["lon", "lat"],
          "properties": {"lon": {"type": "number"}, "lat": {"type": "number"}}}
SCENE = {
    "type": "object", "additionalProperties": False,
    "required": ["name", "kind", "chapter_label", "kicker", "heading", "big", "sub", "photo_queries", "beats", "map",
                 "timeline", "drawing_brief", "lines"],
    "properties": {
        "name": {"type": "string", "description": "short unique id, e.g. 'flood_wave'"},
        "kind": {"type": "string", "enum": ["hook", "story", "worldmap", "timeline", "drawing"]},
        "chapter_label": {"type": "string"}, "kicker": {"type": "string"}, "heading": {"type": "string"},
        "big": {"type": "string"}, "sub": {"type": "string"},
        "photo_queries": {"type": "array", "items": {"type": "string"}},
        "beats": {"type": "array", "items": BEAT},
        "map": {"type": "object", "additionalProperties": False, "required": ["focus", "highlight", "markers", "route"],
                "properties": {
                    "focus": {"type": "array", "items": {"type": "number"}},
                    "highlight": {"type": "array", "items": {
                        "type": "object", "additionalProperties": False, "required": ["country", "color"],
                        "properties": {"country": {"type": "string"},
                                       "color": {"type": "string", "enum": ["gold", "red", "blue", "green", "teal"]}}}},
                    "markers": {"type": "array", "items": {
                        "type": "object", "additionalProperties": False, "required": ["lon", "lat", "label"],
                        "properties": {"lon": {"type": "number"}, "lat": {"type": "number"}, "label": {"type": "string"}}}},
                    "route": {"type": "array", "items": LONLAT}}},
        "timeline": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["date", "text"],
                                                "properties": {"date": {"type": "string"}, "text": {"type": "string"}}}},
        "drawing_brief": {"type": "string"},
        "lines": {"type": "array", "items": {"type": "object", "additionalProperties": False, "required": ["en", "facts"],
                                             "properties": {"en": {"type": "string"},
                                                            "facts": {"type": "array", "items": {"type": "string"}}}}},
    },
}
PLAN_SCHEMA = {
    "type": "object", "additionalProperties": False,
    "required": ["title", "titles", "thumbnail", "scenes", "shorts", "description", "tags", "hashtags"],
    "properties": {
        "title": {"type": "string"},
        "titles": {"type": "array", "items": {"type": "string"}},
        "thumbnail": {"type": "object", "additionalProperties": False, "required": ["headline", "kicker", "photo_queries"],
                      "properties": {"headline": {"type": "string"}, "kicker": {"type": "string"},
                                     "photo_queries": {"type": "array", "items": {"type": "string"}}}},
        "scenes": {"type": "array", "items": SCENE},
        "shorts": {"type": "array", "items": {
            "type": "object", "additionalProperties": False, "required": ["hook", "scenes", "caption", "hashtags"],
            "properties": {"hook": {"type": "string"}, "scenes": {"type": "array", "items": {"type": "string"}},
                           "caption": {"type": "string"}, "hashtags": {"type": "array", "items": {"type": "string"}}}}},
        "description": {"type": "string"},
        "tags": {"type": "array", "items": {"type": "string"}},
        "hashtags": {"type": "array", "items": {"type": "string"}},
    },
}

CHECK_SYSTEM = """You are a strict fact-checker and editor for a documentary channel. You compare a script with its
research brief and fix every problem with the smallest possible edit."""

CHECK_PROMPT = """Check this script against the research brief. Flag and fix:
- any claim not supported by the brief, or supported only by a "disputed" fact without saying it is disputed;
- numbers, dates or names that differ from the brief;
- words that overstate certainty ("proved", "first ever", "impossible", "always") beyond the sources;
- quotes that are not in the brief word for word;
- on-screen text (beats) with the same problems, or a missing source chip on an evidence beat;
- drawings that could be mistaken for real photos of real events.
For each problem give the exact replacement text (for a narration line: the whole corrected line; for a beat: the
corrected beat text). Use target "line" or "beat" with the scene name and the 0-based index.
The verdict is "pass" if nothing needed fixing, "fixed" if every problem has a fix, "fail" if the script needs a rewrite.

RESEARCH BRIEF:
{brief}

SCRIPT:
{script}"""

CHECK_SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["verdict", "summary", "issues"],
    "properties": {
        "verdict": {"type": "string", "enum": ["pass", "fixed", "fail"]},
        "summary": {"type": "string"},
        "issues": {"type": "array", "items": {
            "type": "object", "additionalProperties": False,
            "required": ["scene", "target", "index", "problem", "severity", "original", "fixed"],
            "properties": {"scene": {"type": "string"}, "target": {"type": "string", "enum": ["line", "beat"]},
                           "index": {"type": "integer"}, "problem": {"type": "string"},
                           "severity": {"type": "string", "enum": ["high", "medium", "low"]},
                           "original": {"type": "string"}, "fixed": {"type": "string"}}}},
    },
}

TRANSLATE_SYSTEM = """You translate English documentary narration into natural, modern spoken Burmese (Myanmar language,
Unicode) for subtitles. Keep names recognisable (use the usual Burmese spelling, or keep the English name when there
is none), keep every number and year, and keep the meaning exact. Subtitles are read quickly: prefer short, clear
sentences that people actually say."""

TRANSLATE_PROMPT = """Translate each line into Burmese. Return every id exactly once.

{lines}"""

TRANSLATE_SCHEMA = {
    "type": "object", "additionalProperties": False, "required": ["lines"],
    "properties": {"lines": {"type": "array", "items": {
        "type": "object", "additionalProperties": False, "required": ["id", "my"],
        "properties": {"id": {"type": "string"}, "my": {"type": "string"}}}}},
}

DRAW_SYSTEM = """You are an illustrator who draws simple, charming flat 2D cartoon scenes as SVG, animated with CSS,
for a calm documentary channel. Palette: deep navy #172536, darker navy #0f1a27, warm beige #d2c4aa, gold #e2bd7f,
muted red #d1675b, teal #7fb6b0, charcoal #2b2f36, off-white #f4efe6. Rounded shapes, soft shadows, no outlines
thicker than 6px, no text or letters anywhere in the picture."""

DRAW_PROMPT = """Draw this scene as ONE self-contained SVG:
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080"> ... </svg>

Scene: {brief}
(Context, do not draw any text: "{context}")

Rules:
- Fill the whole 1920x1080 frame with a background (sky, room, landscape...). Keep the important action in the
  middle band (x 300-1620, y 180-820): captions cover the bottom 220 px, a title card may cover the top-left corner.
- Animate with a <style> block inside the SVG: 2-5 gentle CSS @keyframes animations (things move, sway, float,
  grow, flow, blink, drift) lasting 3-8 s, most of them infinite. Use transform-box: fill-box and
  transform-origin for rotations. No JavaScript, no external images or fonts, no <text>, no <foreignObject>.
- Under 25 KB. Return only the SVG, nothing else."""
