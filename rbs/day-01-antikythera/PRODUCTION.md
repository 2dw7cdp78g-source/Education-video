# Day 01: Voice, edit, thumbnail and upload

## 1. Voiceover direction
- **Voice:** one fixed RBS voice for the whole month. It should be warm, mid-low and neutral international English. Think of a museum documentary presenter, not a horror trailer.
- **Settings (ElevenLabs or similar):** stability about 50%, similarity about 75%, style low. Generate it **section by section** so you can retake one line.
- **Pace:** about 155 wpm. Leave a 0.4 s pause before "Two years later" and before "And nothing with gearing this complex". These are the two turns.
- **Emphasis:** *two thousand*, *nobody noticed*, *a gear wheel*, *eclipses*, *more than a thousand years*.
- **Pronunciation:** Antikythera = "an-tee-KITH-er-uh". Saros isn't spoken in the short.
- **Mastering:** high-pass at 80 Hz, light compression, normalise to −14 LUFS integrated with −1 dBTP peaks.

## 2. Edit timeline (CapCut, 9:16)

| Time | Picture | Sound |
|---|---|---|
| 0:00 | Shot 1, starting **without a black frame** | A low "boom" hit with the first word |
| 0:00–0:05 | Hook text "BUILT 2,000+ YEARS AGO" in the top third | Music starts at −28 LUFS |
| 0:05–0:15 | Shots 3, 4 and 5. Use the map zoom on "Antikythera" | Waves and storm wind under shot 3, and an underwater muffle under shot 5 |
| 0:15 | Shot 6 | Metallic "tick" on "gear wheel" |
| 0:15–0:26 | Shots 6 and 7 | Soft clockwork ticking bed at −35 LUFS |
| 0:26–0:44 | Shots 8, 9, 10 and 11, cutting every 2–4 s | Scan "sweep" whoosh on shot 8 |
| 0:44 | Shot 12 | Music swells for 2 s, a riser into the revelation |
| 0:50–0:55 | Shot 13 timeline | Music dips |
| 0:55–1:05 | Shot 14, then the end card | Music resolves, and a soft hit on "Who built it?" |
| End card (1.5 s) | Navy background, RBS logo, "THE UNTOLD FILES · 01", "Follow for Day 02" | n/a |

- **Captions:** word-by-word, in the lower-middle third (outside the bottom 20%, where the platform UI sits). Make the key word muted red.
- **Labels:** put "AI reconstruction" on shots 2, 3, 5, 6, 8, 9, 10 and 12. Put a source credit on the real photos, such as "Photo: [author], CC BY, via Wikimedia Commons".
- **Platform AI disclosure:** turn on the "AI-generated content" toggle on TikTok, YouTube (the altered or synthetic toggle) and Meta.
- **Music:** use a licensed track from the CapCut, YouTube Audio Library or Artlist library. Choose a sparse piano or string ostinato. Don't use trending copyrighted songs on YouTube.

## 3. Thumbnail and cover
`thumbnail.html` holds the design. Render it with `node rbs/render_thumb.js rbs/day-01-antikythera`.
- **Headline:** "BUILT 2,000 YEARS AGO" (4 words), with "2,000" in muted red.
- **One subject:** a bronze gear wheel. For the final version, swap the drawn gear for the real Fragment A photo, which is stronger and more credible.
- **Kicker:** "THE UNTOLD FILES · 01".

## 4. Upload copy

**YouTube Shorts title:** A 2,000-Year-Old Computer Found in a Shipwreck #shorts
**TikTok / Reels caption:**
> Divers found it in 1900. It took 100 years and X-ray scans to understand it. 🌀 The Antikythera Mechanism could predict eclipses over 2,000 years ago. Who do you think built it? 👇
> #history #archaeology #ancientgreece #antikythera #science #RBS

**Description (YouTube, Facebook):**
> In 1900, Greek sponge divers found an ancient shipwreck off Antikythera. Inside a lump of corroded bronze were about 30 gears: a hand-cranked device, built more than 2,000 years ago, that tracked the Sun and Moon and predicted eclipses.
>
> Sources:
> • Smithsonian Magazine (2015): https://www.smithsonianmag.com/history/decoding-antikythera-mechanism-first-computer-180953979/
> • Freeth et al., Nature (2006): https://doi.org/10.1038/nature05357
> • Freeth et al., Scientific Reports (2021): https://doi.org/10.1038/s41598-021-84310-w
> • Computer History Museum: https://www.computerhistory.org/revolution/calculators/1/42
>
> Some scenes are AI reconstructions and are labelled on screen. The photos of the real fragments are credited.
> Spotted an error? Comment and we'll pin a correction.
> Research Based Story: curiosity meets evidence.

**Pinned comment:** "What surprised you most: the eclipses, the Olympics dial, or that nobody noticed it for 2 years? Tomorrow: the day Boston was hit by a wave of molasses."

## 5. Final QC checklist (run Prompt 4 too)
- [ ] Every sentence maps to a fact in RESEARCH.md (F1–F14)
- [ ] It says 1900 for the find and two years later for the gear, not 1901
- [ ] It says "often called… analog computer", not "the first computer" as a flat fact
- [ ] There's no AI image of the actual fragments presented as real
- [ ] "AI reconstruction" labels and the platform AI toggles are on
- [ ] The photo licences are recorded in `images/CREDITS.md`
- [ ] The first frame is not black and the hook text is visible at 0:00
- [ ] Captions are checked word by word, including the spelling of "Antikythera"
- [ ] Audio is at −14 LUFS and the music never masks the voice
- [ ] The sources are in the description
