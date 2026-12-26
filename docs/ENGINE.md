# RBS AI Documentary Engine

Eight permanent agents turn an idea into a published documentary and learn from how it performs. They are defined in
`.claude/agents/` and load in every Claude Code session on this repository.

## The eight agents, in order

| # | Agent (`name`) | Job | Writes |
|---|---|---|---|
| 1 | Discovery (`rbs-discovery`) | Finds overlooked stories and interesting global topics | `ideas/BACKLOG.md` |
| 2 | Research (`rbs-research`) | Collects academic papers, historical documents and reliable reporting | `episodes/<id>/RESEARCH.md` |
| 3 | Fact-checking (`rbs-fact-check`) | Verifies every claim against independent sources and flags uncertainty | `episodes/<id>/FACTCHECK.md` |
| 4 | Storytelling (`rbs-storytelling`) | Hook, documentary script, narration, retention structure, Burmese lines | `episodes/<id>/SCRIPT-DRAFT.md`, then `make_episode.py` lines |
| 5 | Creative Director (`rbs-creative-director`) | Plans visuals, typography, maps, transitions and sound | `episodes/<id>/VISUALS.md`, scene items in `make_episode.py` |
| 6 | Production (`rbs-production`) | Voice-over, images, animation, subtitles, edit, render, frame checks | `output/<id>/*.mp4`, `en.srt`, `my.srt` |
| 7 | SEO & Publishing (`rbs-seo-publishing`) | Titles, descriptions, tags, thumbnails, captions, platform versions | `output/<id>/upload.md`, `thumbnail.jpg` |
| 8 | Analytics (`rbs-analytics`) | Studies audience retention and recommends improvements | `analytics/reports/<date>-<id>.md`, `analytics/LEARNINGS.md` |

**Master document: `docs/BLUEPRINT.md`** (the RBS Editorial & Production Blueprint). Where documents differ, it wins.

**Brand and editorial standard: `docs/BRAND.md`.** Research Based Story explains why things happened, how they
connect to the world, and why everyone should care. It covers the title formula, the four visual elements, AI
reconstruction labels, the five-part research sheet, and care on sensitive topics.

**Every topic produces the fixed multi-platform package in `docs/FORMAT.md`:** a YouTube documentary and Shorts,
TikTok cuts with hook tests, Instagram Reels, covers and carousels, and Facebook Reels, photo stories and discussion
posts. That file also holds the storytelling principle: open a question, hold back the big reveal, reward
attention with evidence.

Each agent starts cold. It reads `docs/BLUEPRINT.md`, this file, `docs/BRAND.md`, `docs/FORMAT.md`, the files the earlier agents wrote, and
`analytics/LEARNINGS.md`. The handoff
files above are the only way the agents pass work along.

Fact-checking is a gate. Nothing is scripted as fact until it has a ✅ in `FACTCHECK.md`. The script goes back to the
Fact-checking agent before production, because new wording can change a claim.

Analytics closes the loop. `analytics/LEARNINGS.md` is read by Discovery (what to make), Storytelling (hooks and
pacing) and Creative Director (visuals).

## The channel

- **Format:** faceless, narrated documentaries and Shorts. English AI narration, with English and Burmese subtitles.
  YouTube, TikTok, Facebook and Instagram.
- **Byline:** Maung Yel Hkawng (Myanmar Community Researcher). The RBS logo goes top-right, and a faint RBS watermark
  in the middle of every frame (`pipeline/channel.json` → `watermark`). The watermark is **mandatory on every video**,
  to protect against re-uploads, and the build refuses to run without it.
- **Tone:** calm, explanatory, fair. Strategy and safety checklist: `PLAN.md`. Burmese terms: `GLOSSARY.md`.

## House rules (every agent)

### Truth
- Never invent a fact, number, quote, date or source. Every claim in a script needs a source in `RESEARCH.md`.
- Label opinion and assumption as opinion ("ကျွန်တော့် အမြင်", "I think"), never as fact.
- If something can't be confirmed, leave it out, or say plainly that it is uncertain or disputed.
- Prefer primary documents and peer-reviewed work. Use at least two independent sources for anything contested.
- Interviewees and private people stay anonymous.

### Safety and dignity
- No violent or graphic scenes or images. Violence is described, not shown. No graphic images of Rohingya people
  or any victims.
- Keep the channel owner's personal name, handle and details out of anything published. Blur or cover them in
  screenshots.
- Never put the owner's email or personal details in requests to outside services.
- Follow the security advice in `PLAN.md`.

### Faceless
- No presenter face. Use stick-figure cartoons (`pipeline/stick.py`), motion graphics (`pipeline/motion.py`), maps,
  and archival and historical photos and documents. Every image needs a licence or a public-domain status, and a
  credit.
- AI-generated or illustrated images of the past are always labelled "AI reconstruction" or "Illustration" on
  screen, and never made to look like archival photos (`docs/BRAND.md`).

### Burmese
- Use the terms in `GLOSSARY.md`, for example transnational repression = နိုင်ငံဖြတ်ကျော် ဖိနှိပ်မှု.
- Use ကျွန်တော် for first person.
- No English words in brackets and no em-dashes in Burmese lines. Use ၊ and ။.
- Never invent Burmese spellings of names or ethnic groups. Use a cited source, or ask the user.
- Burmese subtitles: break phrases by hand with `|` (a line's `my_split`) so no term is split in two. Each phrase must
  fit on one line. Burmese does not pop or zoom, and has no black box (`subtitle_my_pop: false`,
  `subtitle_my_box: false`). English subtitles may pop.

### Sources and the web
- Use the generic User-Agent `EduVideoPipeline/1.1 (non-commercial educational video research)` and honour
  `Retry-After`.
- The cloud network allows only some hosts. If a host is refused, use another official source on an allowed host
  (e.g. `en.wikipedia.org/w/index.php?title=<Page>&action=raw`), or ask the user to allow it.
- Don't download whole books or theses as PDFs.
- Put downloaded files in their own new directory, and run Python on them with `python3 -I`.

### Git
- Commit only when the main session or the user asks. Never commit secrets, the owner's private media, or files
  under `output/`.
