# Fixed format for every topic

Every topic the engine takes on produces the full package below, for every platform. This is the standard, not a
menu. Agents follow it unless the user asks for something different for one topic.

## 1. Storytelling principle: open a question, then earn the answer

**Don't reveal the most interesting information in the opening.** Give viewers a reason to stay. Then reward their
attention with evidence and a meaningful conclusion.

> **Weak opening:** "Today, we are going to discuss the history of Myanmar's jade industry."
> (It announces a topic. Nothing makes the viewer wonder.)
>
> **Stronger opening:** "China's luxury market wants this green stone. But thousands of miles away, the people
> searching for it live with an entirely different reality."
> (It creates a question in the viewer's mind: what reality?)

Rules for every script:
- **Never open with a topic announcement.** That means no "Today we…", "In this video…", "Welcome back", or a logo
  intro.
- **Open a loop:** a contrast, a mystery, a stake, or a question. The opening hints at the big reveal but doesn't
  give it away.
- **Hold back the strongest fact.** Place the biggest reveal at about 60–80% of the runtime, and tease it earlier
  ("but that's not the strangest part").
- **Reward attention with evidence:** documents, maps, numbers and quotes, each one cited.
- **End with meaning:** why it matters today and what it says about people or power. Then a question, or an
  unexpected final reveal.
- **Long videos:** the main loop opens in the first 30 s. Each chapter opens its own small loop and closes it.
- **Write 3 different hooks for every piece.** Hooks are tested (see TikTok), and winners are recorded in
  `analytics/LEARNINGS.md`.

## 2. The package for one topic

### YouTube: the anchor
- **Documentary:** 8–15 minutes, 16:9, with chapters.
- **3–5 Shorts extracted from the documentary.** Each stands alone, with its own hook, payoff and question, plus a
  "full story on the channel" link to the documentary.
- **Search-friendly titles and descriptions:** the main search phrase is early in the title and in the first two
  lines of the description.
- **Content:**
  - historical maps;
  - archival material, licensed and credited;
  - interviews: published interviews quoted with a citation, or our own interviews kept anonymous unless the
    person is a public figure and agrees;
  - citations on screen, with full sources in the description.
- **Connected playlists:** every video goes into a series playlist (e.g. "Myanmar's overlooked history",
  "Peoples of Myanmar"). End screens and pinned comments point to the next video in the series.

### TikTok
- **30–75 s.**
- **A strong opening in the first 2 seconds:** words on screen and the first line spoken at once.
- **Fast visual changes:** something new every 1–2 s.
- **Readable subtitles,** following the Burmese subtitle rules in `docs/ENGINE.md`.
- **End with a question or an unexpected revelation.**
- **Test different hooks for the same story:** 2–3 versions, with the same body and only the first 2–4 s changed.

### Instagram
- **Reels:** 30–90 s storytelling.
- **An attractive cover for every Reel:**
  - 1080×1920, with the title kept inside the centre 1080×1440 so it still reads in the profile grid;
  - strong typography and cinematic imagery.
- **Carousel for every topic:** 6–10 slides at 1080×1350:
  - cover slide with a hook;
  - historical facts, a map and a timeline;
  - a sources slide;
  - a last slide asking people to save and share.

### Facebook
- **Reels experiments:** 60–120 s.
- **Longer documentary videos:** the full documentary, uploaded natively.
- **Shareable historical photo story:** 5–10 licensed historical photos, each with a 1–3 sentence caption, as an
  album or carousel post.
- **Discussion-oriented post:**
  - a short piece of context;
  - one open question;
  - optionally a poll;
  - written to start conversation, not to sell.

### Community
- The goal is a community around overlooked history.
- Reply to good questions, and pin the best comment.
- Turn repeated questions into future topics: the Analytics agent sends them to the Discovery agent.

## 3. Who makes what

| Deliverable | Script / words | Visual plan | Built by | Packaged by |
|---|---|---|---|---|
| Documentary 8–15 min | Storytelling | Creative Director | Production | SEO & Publishing |
| 3–5 YouTube Shorts | Storytelling (cut list) | Creative Director | Production | SEO & Publishing |
| TikTok 30–75 s + 2–3 hook versions | Storytelling | Creative Director | Production | SEO & Publishing |
| IG Reel 30–90 s + cover | Storytelling | Creative Director | Production | SEO & Publishing |
| IG carousel 6–10 slides | Storytelling (slide text) | Creative Director | Production | SEO & Publishing |
| FB Reel 60–120 s | Storytelling | Creative Director | Production | SEO & Publishing |
| FB photo story, discussion post | Storytelling (captions) | Creative Director (photo choice) | Production (images) | SEO & Publishing |
| Playlists, pinned comments, community plan | n/a | n/a | n/a | SEO & Publishing |
| Hook test results | n/a | n/a | n/a | Analytics |

Every fact in every piece goes through the Fact-checking gate, carousels and captions included.

## 4. File layout

Each topic goes in `episodes/<id>/`. Finished files go in `output/<id>/`:
- `long.mp4`;
- `short-*.mp4`;
- `tiktok-<hook>.mp4`;
- `reel-ig.mp4` and `reel-ig-cover.jpg`;
- `reel-fb.mp4`;
- `carousel/01.jpg` … `carousel/10.jpg`;
- `photo-story/`;
- `upload.md`, which holds every caption, title, description, discussion post and playlist entry, by platform.
