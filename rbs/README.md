# Research Based Story (RBS)

*Every story has a deeper side. We find it, investigate it and tell it.*

This is a faceless, English-language documentary brand for international viewers aged about 18–40. Its stories cover history, psychology, science, mysteries and technology, and it publishes on Reels, Shorts, TikTok and YouTube.

| File | What it is |
|---|---|
| [STRATEGY.md](STRATEGY.md) | Fills the gaps in the 30-day blueprint: pillars, the 6-stage formula, the 4 production prompts, the dashboard, and fact-check flags for every day |
| [day-01-antikythera/](day-01-antikythera/) | **Pilot episode** and the template for the other 29 |

## Episode folder template (copy for each day)
```
day-NN-slug/
  RESEARCH.md    verified brief: facts, sources, disputes, corrections
  SCRIPT.md      hooks, final narration (6-stage formula), on-screen text
  SCENES.md      shot list + Higgsfield prompts + real archival images to use
  PRODUCTION.md  voice direction, edit timeline, sound, thumbnail, upload copy, QC
  thumbnail.html source for the thumbnail (render with render_thumb.js)
```
Render thumbnails with `node rbs/render_thumb.js rbs/day-NN-slug`. This writes `thumbnail-16x9.png` and `cover-9x16.png`.
