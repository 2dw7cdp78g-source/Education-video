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
- **Write 3 different hooks for every piece.** Hooks are tested across the Shorts and platforms, and winners are recorded in
  `analytics/LEARNINGS.md`.

## 2. The standard package for one topic (owner decision, 27 December 2026)

Every topic produces exactly this package. Anything else (TikTok hook versions, separate Reels, a Facebook photo
story, Reel covers) is made only when the owner asks for it.

| # | Deliverable | Spec |
|---|---|---|
| 1 | **Long documentary** | 8–15 min, 16:9 (1920×1080), with chapters |
| 2 | **3 Shorts** | 45–75 s each, 9:16 (1080×1920), cut from the documentary |
| 3 | **YouTube thumbnail** for the long video | 1280×720, under 2 MB, plus 2 variants for A/B testing |
| 4 | **Instagram carousel post** | 5–8 slides, 1080×1350 |
| 5 | **Upload kit** | captions, descriptions and hashtags, written separately for each platform, plus YouTube tags |

All videos carry the English narration, English and Burmese subtitles, the RBS logo and the mandatory centre
watermark. Every fact in every piece, captions and slides included, passes the Fact-checking gate.

### 2.1 Long documentary
- 8–15 minutes, with chapters.
- Search-friendly title: the main search phrase early in the title and in the first two lines of the description.
- Historical maps; archival material, licensed and credited; citations and evidence tags on screen, full sources in
  the description.
- Interviews: published interviews quoted with a citation, or our own interviews kept anonymous unless the person
  is a public figure and agrees.
- Posted natively on **YouTube** and **Facebook**. Not on TikTok or Instagram (too long for their formats): those
  platforms get the Shorts and the carousel, with the documentary link in the bio.
- Every video goes into a series playlist. End screens and pinned comments point to the next video in the series.

### 2.2 The 3 Shorts
- 45–75 seconds each (owner, 29 Dec 2026: up to 75 s so the Burmese subtitles stay readable; never speed the voice past 1.13 to fit). Each stands alone: a hook in the first 2 seconds (words on screen and the first line spoken at
  once), the mystery, the evidence, what researchers know, then an ending question and a **specific call to
  action**, spoken as the last line and shown on the end card (set `short_cta` in `make_episode.py`), e.g.
  "Subscribe for more untold stories from Southeast Asia." Not a generic "Full story on RBS" or "please subscribe";
  the documentary link goes in the Related video and the description (§2.5). The CTA fits inside the 75 s and has
  its Burmese line. Say "Follow to see part two" only when part two is scripted and scheduled. (Studio advice,
  Dec 2026; see `analytics/LEARNINGS.md`.)
- Something new on screen every 1–2 seconds. Readable subtitles, following the Burmese rules in `docs/ENGINE.md`.
- The same 3 files are posted on **YouTube Shorts, TikTok, Instagram Reels and Facebook Reels**, each with its own
  caption and hashtags.
- A Short that gives away the documentary's reveal is posted only after the documentary.

### 2.3 YouTube thumbnail
- 1280×720, readable on a phone at 160 px wide: 1–3 words where possible (4 at most), a real credited photo, high
  contrast. The owner's own chosen text always wins.
- Keep the bottom-right corner clear (YouTube's timestamp). Small RBS mark in a corner.
- No misleading arrows, shocked faces or claims beyond the script. AI images only if labelled.
- Make the main thumbnail plus 2 variants (different words or image) for A/B testing.

### 2.4 Instagram carousel post
- 5–8 slides at 1080×1350, with consistent layout and typography and the RBS mark on every slide:
  - slide 1: cover with a hook (matches the thumbnail design);
  - fact slides: key facts, a map and/or timeline, each with its evidence tag and source line;
  - a sources slide;
  - last slide: the question, plus "save", "share" and "full documentary on RBS".
- About 25 words per slide at most. Photo credits on photo slides; "Illustration" labels where needed.

### 2.5 Upload kit
Written separately for each platform, never one block copied everywhere:
- **YouTube (long):** 3 title options; full description (hook, what you will learn, chapters, sources, photo
  credits, evidence-label note, subtitle note); **tags** (under 500 characters); 3–5 hashtags; pinned comment;
  thumbnail text options; end-screen suggestion.
- **Facebook (long):** story-first post ending in a discussion question; sources and credits; hashtags.
- **Instagram:** carousel caption with hashtags and alt text per slide; a "link in bio" line for the documentary.
- **Each Short, per platform:**
  - YouTube Shorts: title, short description with the documentary link, hashtags including #Shorts; a **Related
    video** instruction naming the matching documentary (YouTube Studio → the Short's details → Related video;
    the documentary must already be public); a **pinned comment** that asks one question about the story;
  - TikTok: caption under 150 characters, 3–6 hashtags, cover text;
  - Instagram Reels: caption with a save/share prompt, 5–10 hashtags, alt text, cover text;
  - Facebook Reels: caption ending in a question, 3–5 hashtags.
- A Burmese line where it helps Burmese viewers; a posting schedule; the release order.

### 2.6 Community
- The goal is a community around overlooked history.
- Reply to good questions, and pin the best comment.
- Turn repeated questions into future topics: the Analytics agent sends them to the Discovery agent.

### 2.7 Tracking
- For every video, the Analytics agent records **subscribers gained per 1,000 views** (subscribers gained ÷ views ×
  1,000), by topic, format (long or Short), hook type and CTA, in `analytics/LEARNINGS.md`. Export: YouTube Studio →
  Analytics → Advanced mode → Content, with the metrics Views and Subscribers gained.

## 3. Who makes what

| Deliverable | Script / words | Visual plan | Built by | Packaged by |
|---|---|---|---|---|
| Documentary 8–15 min | Storytelling | Creative Director | Production | SEO & Publishing |
| 3 Shorts, 45–75 s | Storytelling (cut list) | Creative Director | Production | SEO & Publishing |
| YouTube thumbnail + 2 variants | SEO & Publishing (text options) | Creative Director | Production | SEO & Publishing |
| Instagram carousel, 5–8 slides | Storytelling (slide text) | Creative Director | Production | SEO & Publishing |
| Upload kit (captions, descriptions, hashtags, YouTube tags) | n/a | n/a | n/a | SEO & Publishing |
| Playlists, pinned comments, community plan | n/a | n/a | n/a | SEO & Publishing |

Every fact in every piece goes through the Fact-checking gate, carousels and captions included.

## 4. File layout

Each topic goes in `episodes/<id>/` (Shorts may use `episodes/shorts-NN-<topic>/`). Finished files go in
`output/<id>/`:
- `long.mp4`;
- `short-*.mp4` (3 files);
- `thumbnail.jpg`, `thumbnail-b.jpg`, `thumbnail-c.jpg`;
- `carousel/01.jpg` … `carousel/08.jpg` (5–8 slides);
- `upload.md`, which holds every caption, title, description, hashtag and tag, by platform. A copy is committed as
  `episodes/<id>/UPLOAD.md`.
