# RBS strategy: filling in the gaps

The pasted blueprint lost its tables and prompt boxes. This file restores those sections. It also flags facts in the 30-day calendar that need fixing before they go on air.

## 1. Content pillars (editorial targets)

| Pillar | Share | Series name | Calendar days |
|---|---|---|---|
| History and forgotten discoveries | 30% | RBS: The Untold Files | 1, 2, 5, 7, 15–18, 20, 21 |
| Psychology and the human mind | 25% | RBS: Inside the Human Mind | 6, 8–14 |
| Science and nature | 20% | RBS: Beyond the Unknown | 3, 4, 22, 23, 28 |
| Mysteries and myth-busting | 10% | RBS: Beyond the Unknown | 10, 19 |
| Technology and society | 15% | RBS: Behind the System | 24–27, 29 |

## 2. The 6-stage formula, completed

| Stage | Time in a 60 s short | Job |
|---|---|---|
| 1. Hook | 0–3 s | Ask a question, state a surprising fact or show a contradiction. Put it on screen from the first frame. |
| 2. Setup | 3–12 s | Say where and when, and why it matters. |
| 3. Story | 12–25 s | Introduce the people, the object or the event. |
| 4. Evidence | 25–42 s | Say what the sources show. Name at least one source on screen, such as "X-ray scans, 2005". |
| 5. Revelation | 42–52 s | Give the meaning, the twist or the correction to a myth. Present it as what researchers conclude, not as hype. |
| 6. Engagement | 52–60 s | End on an open question that people can answer in the comments, then add a series tag. |

Long-form (days 7, 14, 21 and 30, at 8–15 min) uses the same six stages. The difference is that stage 4 becomes 2–3 lines of evidence plus the counterarguments.

## 3. Publishing mix (the source said "22 / 6 2", which was garbled)

Days 7, 14 and 21 are investigations and day 30 is a compilation, so the month works out to **26 shorts (45–75 s) plus 4 long-form videos**. Cut 2–3 extra shorts from each long-form video to fill gaps.

## 4. Tool stack (check current prices before paying)

| Job | Tool |
|---|---|
| Research | Google Scholar, official sites (NASA, NOAA, Smithsonian), Wikipedia only as a map to primary sources |
| Script | ChatGPT or Claude using Prompts 1, 2 and 4 below |
| Visuals | Higgsfield (AI reconstructions, labelled), Wikimedia Commons and museum images (real objects) |
| Voice | ElevenLabs or a similar tool, with one fixed voice for the brand |
| Editing | CapCut (shorts), DaVinci Resolve (long-form) |
| Thumbnails | Canva, or `rbs/render_thumb.js` |

## 5. The four standard prompts

Paste the topic where it says `[TOPIC]`.

**Prompt 1: Research assistant**
```
You are a research assistant for a documentary channel. Topic: [TOPIC].
1. List the 8–12 key facts a 60-second video needs (dates, names, numbers).
2. For each fact give: the best primary or institutional source, a URL, and a confidence
   rating (established / likely / disputed).
3. List popular claims about this topic that are FALSE or exaggerated, and the correction.
4. List open questions that researchers still disagree about.
Do not invent sources. If you are unsure a source exists, say "unverified".
```

**Prompt 2: Viral documentary scriptwriter**
```
Write a 150–170 word narration (about 60–70 seconds) about [TOPIC] using ONLY the
verified facts below. Structure: Hook (one sentence, under 15 words) → Setup → Story →
Evidence (name the source type) → Revelation → Engagement (an open question).
Style: calm, curious human documentary presenter; plain international English; short
sentences; no clickbait claims the facts do not support; no "you won't believe".
Also give: 3 alternative hooks, on-screen text for each sentence (max 5 words),
and a list of every factual claim with the fact number it relies on.
VERIFIED FACTS: [paste RESEARCH.md fact table]
```

**Prompt 3: Higgsfield visual director**
```
Turn this narration into 8–12 vertical 9:16 shots, one per 4–7 seconds. For each shot:
shot number, timecode, narration line, shot type (establishing / reconstruction /
close-up / diagram / archival), and a Higgsfield prompt. Visual style for every prompt: cinematic
documentary, muted palette of deep navy #172536, beige #D2C4AA and charcoal, soft
volumetric light, film grain, no text in image. Mark which shots MUST use a real
photograph instead of AI (anything showing a real surviving object, person or document).
NARRATION: [paste]
```

**Prompt 4: Final quality control**
```
Act as a strict fact-checker and editor. Compare this script to the research brief.
Flag: any claim not in the brief; numbers or dates that differ; words that overstate
certainty ("proved", "first ever", "impossible"); AI visuals that could be mistaken for
real photos of real things; missing on-screen source credit. Then give a pass/fail and
the minimum edits needed.
SCRIPT: [paste]  BRIEF: [paste]
```

## 6. Performance dashboard (review every 7 days)

| Metric | Healthy target for shorts | What to change if it's low |
|---|---|---|
| 3-second hold / swipe-away | 70% or more stay | Change the hook and the first frame |
| Average % viewed | 60% or more | Make the setup shorter. Cut to the story sooner. |
| Completion rate | 35% or more | Tighten the evidence and make the revelation sharper |
| Shares per 1,000 views | 5 or more | Use more "send this to someone" topics |
| Saves per 1,000 views | 5 or more | Add more useful, explanatory content |
| Comments per 1,000 views | 2 or more | Make the closing question more specific |
| Follows per 1,000 views | Use the series trend | Use series branding and add a "Part 2" hook |

These are starting benchmarks. Compare yourself with your own 4-week average, not with other channels.

## 7. Example thumbnail headlines
- BUILT 2,000 YEARS AGO
- A WAVE OF SYRUP
- YOUR MEMORY LIES
- THE 10% MYTH
- WHO BURNED IT?
- LIFE WITHOUT SUN

## 8. Fact-check flags for the 30-day calendar

Fix these before recording.

| Day | Problem in the draft | Fix |
|---|---|---|
| 01 | "In 1901, divers… discovered" | Sponge divers found the wreck in **1900**. Salvage ran from 1900 to 1901, and the gears were first noticed in **1902**. (Already fixed in the pilot.) |
| 02 | No numbers given | Date: 15 Jan 1919. About 2.3 million US gallons (8.7 million litres). **21 people killed, about 150 injured.** |
| 03 | "A day longer than a year" | This is true for the *sidereal* rotation (243 days, against a 225-day year). But sunrise to sunrise on Venus (the solar day) is about **117 Earth days**, which is *shorter* than its year. Say "Venus takes longer to spin once than to orbit the Sun". |
| 04 | "only a fraction" mapped | Seabed 2030 reports roughly a quarter of the seafloor mapped at high resolution. Quote the latest Seabed 2030 figure with its year. |
| 05 | Patent date | US Patent 2,292,387 was granted on **11 Aug 1942**. She received the EFF Pioneer Award in 1997, so say "recognised only late in life". |
| 06 | Milgram | Mention Gina Perry's archival critique (2012) so the "criticism" line has a source. |
| 07 | Library of Alexandria | Keep the "no single fire" angle. Caesar's fire (48 BC), Aurelian (270s AD) and the Serapeum (391 AD) were separate events. The story of the Caliph Omar burning it is a later legend. |
| 12 | Asch | The commonly cited result is that about 75% conformed *at least once*. Overall conformity was about 1/3 of critical trials. Don't mix these two up. |
| 19 | Bermuda Triangle | NOAA *and* the US Navy say it isn't a recognised danger zone. Lloyd's of London doesn't charge extra premiums there. Check that claim before using it. |
| 27 | Jobs | As the draft says, keep "tasks exposed to automation" separate from "jobs lost". |
| 28 | Moon | Say "tides would be roughly a third as strong as today's (from the Sun alone)". Axial-tilt stability is long-term modelling (Laskar 1993), so present it as modelling, not as certainty. |

## 9. Posting windows (Thailand time, ICT)
Test 12:00–14:00 and 18:00–22:00 for two weeks, then switch to each platform's audience-activity data. Note: 20:00 ICT is 08:00 New York time and 13:00 London time. For international reach, also test **21:00–23:00 ICT**, which catches Europe in the afternoon.
