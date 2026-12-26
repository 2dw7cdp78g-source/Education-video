# RBS AI Documentary Engine

This repository makes the RBS faceless documentary channel: long videos and Shorts with English AI narration and
English and Burmese subtitles, for YouTube, TikTok, Facebook and Instagram.

**Read `docs/BLUEPRINT.md` first.** It is the master operating system: identity, brand voice, English standards,
research standards, topic scorecard, script templates, visual direction, AI tools, SEO and publishing workflow.
The golden rule: never assume viewers know Myanmar, and always open with the wider human or global question
before any Myanmar-specific term.

Then read `docs/ENGINE.md`, `docs/BRAND.md` and `docs/FORMAT.md`. BRAND is the Research Based Story identity
(positioning, titles, visuals, research sheet, sensitive topics). FORMAT is the fixed multi-platform package every topic
produces, plus the open-a-question storytelling rule. It describes the eight permanent agents, their handoff files, and the house rules
(truth, safety, faceless style, Burmese rules, web rules) that apply to all work here.

## Agents (`.claude/agents/`)
Delegate each stage to its agent, in this order:

1. `rbs-discovery`: overlooked stories and topics → `ideas/BACKLOG.md`
2. `rbs-research`: papers, documents, reporting → `episodes/<id>/RESEARCH.md`
3. `rbs-fact-check`: independent verification, the PASS/FAIL gate → `episodes/<id>/FACTCHECK.md`
4. `rbs-storytelling`: hook, script, narration, Burmese lines → `SCRIPT-DRAFT.md`, `make_episode.py`
5. `rbs-creative-director`: visuals, typography, maps, transitions, sound → `VISUALS.md`
6. `rbs-production`: voice, animation, subtitles, render, frame checks → `output/<id>/`
7. `rbs-seo-publishing`: titles, descriptions, tags, thumbnails, captions → `output/<id>/upload.md`
8. `rbs-analytics`: retention and performance lessons → `analytics/reports/`, `analytics/LEARNINGS.md`

Show the user the script draft (and the visual plan, for long videos) before production. Fact-check again after any
script change.

## Pipeline quick reference
- Build: `python3 pipeline/build.py episodes/<id>` (`--only shorts`, `--short <id>`, `--fast`).
- Scene engines: `pipeline/stick.py` (cartoons), `pipeline/motion.py` and `pipeline/scenes.py` (motion graphics), and
  `pipeline/channel.json` (byline, logo, watermark, pronunciations).
- Example of a finished Short: `episodes/shorts-09-citizen-vs-tribe/`.
