# Upload kit: Shorts pack 13, "Who Controls the Mekong?" (3 Shorts)

Three standalone vertical Shorts (9:16) cut from Episode 18, "Who Controls the Mekong?". Each one ends on the spoken and
on-screen CTA "Subscribe for more untold stories from Southeast Asia", and each one links back to the documentary through
YouTube's Related video.

| # | File | Length | Hook (on screen and spoken at 0 s) | Hook type (for Analytics) | Release |
|---|---|---|---|---|---|
| 1 | `short-backwards.mp4` | 71.7 s | "This river flows *backwards*" / "Every year, this river stops, and flows backwards." | natural mystery, bold statement | Day 1 (it may also go out before the documentary as a trailer) |
| 2 | `short-blue.mp4` | 72.8 s | "A muddy river turned *blue*" / "A muddy river in Asia turned blue." | visual mystery | Day 3 (it may also be a trailer) |
| 3 | `short-four-signed.mp4` | 71.9 s | "*6* countries · only *4* signed" / "Six countries share this river. Only four of them signed the rules for sharing it." | number contrast (a rules gap) | **Day 5, only after the documentary is live** (it gives away the main reveal) |

**For every platform and every Short:**
- Subtitles: English and Burmese are burned in. On YouTube, also upload `en.srt` and `my.srt` from
  `output/shorts-13-mekong/`.
- Altered or synthetic content (YouTube): **No**. An AI narrator that doesn't imitate a real person, disclosed in the
  description. No AI-generated images; the drawings (and Short 2's blue river) are labelled "Illustration".
- Lengths: 71.7–72.8 s, all inside FORMAT's 45–75 s, so the same files work on YouTube Shorts, TikTok, Instagram Reels
  and Facebook Reels.
- Replace `[link]` with the documentary URL once it is live.
- Cover files are not rendered (FORMAT §2: covers only when the owner asks). The cover text is given for each Short; pick
  the cover frame in each app.
- **The CTA, checked (FORMAT §2.2, §2.7).** All three Shorts speak "Subscribe for more untold stories from Southeast Asia"
  as the last line (after the ending question, inside the 75 s, with its Burmese line), show it on the final question
  card, and hold it on the 2.0 s end card (`short_cta` in `episodes/shorts-13-mekong/episode.json` is the same sentence).
  It is specific (a region and a kind of story), and true as a channel promise: RBS publishes researched stories from
  Southeast Asia. It is not "follow for part two", so nothing is promised that isn't scheduled. Owner decision still open
  (analytics report §6): "untold" or "overlooked". On YouTube the descriptions repeat the CTA word for word. On TikTok,
  Instagram and Facebook the captions say "Follow for more untold stories from Southeast Asia", because "Follow" is the
  button on those apps; the rest of the phrase is unchanged.
- Wording rules (FACTCHECK.md: script stage PASS, re-check PASS, re-check 2 PASS). Every caption uses checked script
  wording:
  - no "controls" or "turned off the tap" framing about any country;
  - **12 large dams** on China's stretch of the river;
  - the Laos–Myanmar dam is **a study only** ("no site, no design and no buyer yet"), and "larger than any other dam built
    or now planned on the Mekong downstream of China" is always **according to analysts**;
  - the Tonle Sap's late reversals: the river commission blamed **record-low rainfall first**; others also point to dams;
  - the blue river turned blue-green in **late 2019**; the images behind our drawing are NASA's Landsat 8 images of
    **27 Jan 2015 and 25 Jan 2020**, and Short 2's visual is an **RBS illustration**, not a satellite photo;
  - the NPR fisher is **anonymous and paraphrased**, always with "NPR, 2019".

---

## Posting schedule (BLUEPRINT §9 rhythm; Day 0 = the documentary goes live on YouTube and Facebook)

Each Short goes out on the same day on all four platforms (BLUEPRINT §9), at the same local time each day, so Analytics
can compare like with like.

| Day | YouTube | TikTok | Instagram | Facebook |
|---|---|---|---|---|
| 0 | Documentary (public) | (documentary link in bio) | "link in bio" teaser (optional) | Documentary (native) |
| 1 | Short 1 + set its Related video; swap the documentary's end-screen playlist slot to Short 1 | Short 1 | Reel: Short 1 | Reel: Short 1 |
| 2 | | | Carousel (slide 6 shows the reveal) | Discussion post |
| 3 | Short 2 + Related video | Short 2 | Reel: Short 2 | Reel: Short 2 |
| 5 | Short 3 + Related video | Short 3 | Reel: Short 3 | Reel: Short 3 |
| 7 | Analytics 7-day report | | | |
| 28 | Analytics 28-day report | | | |

- Short 3 is never posted before Day 0 on any platform; Day 5 gives the documentary five days first.
- Optional trailer: Short 1 or Short 2 may go out on Day −1 on YouTube Shorts only. Its Related video can only be set
  once the documentary is public, so set it on Day 0 and note the change for Analytics.
- Studio's advice is 4–5 Shorts and 1–2 long videos a week. This topic gives 3 Shorts in one week; the next topic's
  Shorts can fill Days 6–7 or the following week (owner's call, analytics report §6).

**Hook-test note for the Analytics agent (TikTok and Shorts).** The three Shorts tell three different stories, so this
tests hook *types*, not one body with three hooks:
- Short 1 = **natural mystery, stated boldly** ("Every year, this river stops, and flows backwards.");
- Short 2 = **visual mystery** ("A muddy river in Asia turned blue."), with the date held to line 2;
- Short 3 = **number contrast** ("Six countries share this river. Only four of them signed the rules for sharing it.").

None of the three leads with a real person, so this pack does not test the channel's best hook so far (a global stake
attached to a real person, U Thant, 5.05 subscribers per 1,000 views). It tests whether a place-and-nature hook can match
it. Record 2-second hold, 3-second hold, completion and "stayed to watch" (Studio target 65%+) for each in
`analytics/LEARNINGS.md`. One confound: Short 3 always goes out after the documentary, so some viewers may already know
the answer.

**Tracking line (FORMAT §2.7).** For each Short, on each platform where the numbers exist, record **subscribers (or
followers) gained per 1,000 views** = gained ÷ views × 1,000. Export: YouTube Studio → Analytics → Advanced mode →
Content, metrics Views and Subscribers gained.

| Short | Hook type | CTA (spoken + end card) | Views | Subscribers gained | Per 1,000 views |
|---|---|---|---|---|---|
| 1 Backwards | natural mystery | "Subscribe for more untold stories from Southeast Asia" | | | |
| 2 Blue | visual mystery | same | | | |
| 3 Four signed | number contrast | same | | | |

This is the first pack whose CTA is spoken, as well as shown. Compare it with shorts-10, 11 and 12 (an on-screen "Full
documentary on YouTube", never spoken) and with the benchmark of 5.05 per 1,000 views.

---

## Short 1: "The River That Flows Backwards" (`short-backwards.mp4`, 71.7 s)

Photographs (each captioned on screen): Stilt houses on the Tonle Sap at low water · Photographer unknown; A fisher
casting a net · Photo via seasia; Carrying fish by longboat · face blurred · Photographer unknown; A floating home on the
Tonle Sap · Photographer unknown (children shown wide only). Drawings labelled "Illustration": the river reversal and the
fisher's silhouette. Maps: RBS; Natural Earth.

### YouTube Shorts
**Title:** Why Does This River Flow Backwards Every Year? (46 characters)

**Description**
```
Every year, this river stops, and flows backwards. It is the Tonle Sap River in Cambodia, in Southeast Asia. In the rainy season the Mekong rises so high that it pushes water up this river, the wrong way, into the Tonle Sap, the largest freshwater lake in Southeast Asia. When the Mekong falls, the flow turns around and the lake drains back. A 2013 survey found that fish and other water animals give Cambodians about three-quarters of their animal protein. But in 2019 and 2020 the reversal came late, and in 2020 and 2021 the flow into the lake was the lowest the Mekong River Commission had recorded. Why? The commission blamed record-low rainfall first. Others also point to dams upstream.

If the river that fills this lake keeps changing, who should decide its future?

Subscribe for more untold stories from Southeast Asia.
Full documentary, "Who Controls the Mekong?": [link]
မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

Sources: Mekong River Commission (2005; 2020–21); 2013 survey (IFReDI, via SEAFDEC); Stimson Center (2019); Reuters (2020); NPR (9 Nov 2019; a fisher, name withheld, paraphrased); WWF; WCS; Chen et al., Ambio (2022).
Photos: Stilt houses on the Tonle Sap at low water · Photographer unknown; A fisher casting a net · Photo via seasia; Carrying fish by longboat · face blurred · Photographer unknown; A floating home on the Tonle Sap · Photographer unknown. Maps: RBS; Natural Earth. The reversal and the fisher's figure are drawings, labelled "Illustration".
Narration: AI voice. Research Based Story (RBS).

#Shorts #Mekong #Cambodia
```

**Tags** (11; 167 characters)
```
river flows backwards, Tonle Sap, Tonle Sap River, Tonle Sap lake, Mekong River, Cambodia, freshwater lake, fish and food, Mekong dams, Southeast Asia, geography facts
```

**Related video (set it on Day 1; the documentary must already be public):** YouTube Studio → Content → **Shorts** tab →
click "Why Does This River Flow Backwards Every Year?" to open its details → in the **Related video** field, choose
**"Who Controls the Mekong?"** (Episode 18, the long documentary; search by title if it isn't listed) → **Save**. Then add
the Short to the playlist "Myanmar and the World".

**Pinned comment** (post it from the channel account, then pin it; links in Shorts comments aren't clickable, so point to
the related-video link instead):
```
If the river that fills this lake keeps changing, who should decide its future?

ဒီကန်ကို ဖြည့်ပေးတဲ့ မြစ် ဆက်ပြောင်းလဲနေရင် သူ့ အနာဂတ်ကို ဘယ်သူ ဆုံးဖြတ်သင့်သလဲ။

The full documentary, "Who Controls the Mekong?", is the related video linked on this Short.
```

### TikTok
**Caption** (141 characters before the hashtags)
```
This river flows backwards every year. If it keeps changing, who should decide its future? Follow for more untold stories from Southeast Asia #mekong #cambodia #rivers #geography #southeastasia
```
**Burmese line** (post as the first comment, so the caption stays short):
နှစ်တိုင်း ဒီမြစ်ဟာ ရပ်တန့်သွားပြီး ပြောင်းပြန် စီးဆင်းပါတယ်။ ဒီကန်ကို ဖြည့်ပေးတဲ့ မြစ် ဆက်ပြောင်းလဲနေရင် သူ့ အနာဂတ်ကို ဘယ်သူ ဆုံးဖြတ်သင့်သလဲ။ မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

**Cover text:** FLOWS BACKWARDS (highlight: BACKWARDS), over the reversal drawing.

### Instagram Reels
**Caption**
```
Every year, this river stops, and flows backwards.

It is the Tonle Sap River in Cambodia.
In the rainy season, the Mekong rises so high that it pushes water up this river, the wrong way, into Southeast Asia's largest freshwater lake.
When the Mekong falls, the lake drains back.
Fish and other water animals give Cambodians about three-quarters of their animal protein (2013 survey).
In 2019 and 2020 the reversal came late. The river commission blamed record-low rainfall first; others also point to dams upstream.

If the river that fills this lake keeps changing, who should decide its future? Tell us below.

Save this, and share it with someone who loves strange rivers.
Follow for more untold stories from Southeast Asia.
Full documentary: link in bio.
မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

Photos: stilt houses on the Tonle Sap · Photographer unknown; a fisher casting a net · Photo via seasia; carrying fish by longboat (face blurred) · Photographer unknown; a floating home on the Tonle Sap · Photographer unknown. Maps and drawings: RBS. Narration: AI voice.

#Mekong #TonleSap #Cambodia #Rivers #Geography #NatureFacts #SoutheastAsia #ResearchBasedStory
```
**Alt text:** A drawn river whose flow arrow turns around, labelled "Illustration", under "This river flows backwards";
stilt houses on a lake shore; a map of the lower Mekong marking the Tonle Sap in Cambodia; an arrow from Phnom Penh up to
the lake, "The wrong way"; the lake outline swelling, "The largest lake", "not to scale"; the flow drawn turning back out;
a fisher casting a net and a longboat carrying fish, faces blurred, with "≈ 3/4 of Cambodians' animal protein"; a board,
"Came late: 2019 late, 2020 late again, 2020–21 lowest inflow on record"; a paraphrase card, "About a third of the year
before", beside a drawn silhouette; two cards, "River commission: low rainfall first" and "Others: the dams"; a floating
home with the words overfishing, dams, sand mining, climate; and the end card "A lake that fills backwards" with
"Subscribe for more untold stories from Southeast Asia".

**Cover text:** FLOWS BACKWARDS / small line: "A river in Cambodia" (keep the title inside the centre 1080×1440).

### Facebook Reels
**Caption**
```
Every year, the Tonle Sap River in Cambodia stops and flows backwards. In the rainy season the Mekong rises so high that it pushes water up the river into Southeast Asia's largest freshwater lake, and when the Mekong falls, the lake drains back. Fish and other water animals give Cambodians about three-quarters of their animal protein, a 2013 survey found. In 2019 and 2020 the reversal came late; the river commission blamed record-low rainfall first, and others also point to dams upstream.

Follow for more untold stories from Southeast Asia. Full documentary: [link]

ဒီကန်ကို ဖြည့်ပေးတဲ့ မြစ် ဆက်ပြောင်းလဲနေရင် သူ့ အနာဂတ်ကို ဘယ်သူ ဆုံးဖြတ်သင့်သလဲ။

If the river that fills this lake keeps changing, who should decide its future?
#Mekong #Cambodia #TonleSap #SoutheastAsia
```

---

## Short 2: "Why Did the Mekong Turn Blue?" (`short-blue.mp4`, 72.8 s)

Photographs (each captioned on screen): The same stretch at seasonal low water · Photo via VOV; Islands and shrimp ponds at
a river mouth, Trà Vinh (now part of Vĩnh Long province) · Photo via Vietnam News; Rice harvest in the Mekong Delta · Photo
via baovanhoa; Xayaburi dam, Laos · Photo via VietNamNet. **The blue river is an RBS illustration** (brown, then
blue-green), captioned on screen: "Illustration of the colour change in NASA's Landsat 8 images, 27 Jan 2015 and 25 Jan
2020, near Huay Xai, Laos (Lauren Dauphin, NASA Earth Observatory, using USGS Landsat data) · not a satellite photo". The
82 cm ruler is a drawing labelled "Illustration". Maps: RBS; Natural Earth.

### YouTube Shorts
**Title:** Why Did the Mekong River Turn Blue? (35 characters)

**Description**
```
A muddy river in Asia turned blue. That was the Mekong in late 2019. It flows from the Tibetan Plateau in China through six countries to the sea in Vietnam. In northern Thailand, its brown water turned blue-green, because it carried much less sediment: mud and sand. It looked beautiful. Experts warned it was a bad sign. Downstream in Vietnam, that mud builds and feeds the Mekong Delta, which grows about half of Vietnam's rice, and the delta is on average only 82 centimetres above sea level. Some blamed sediment trapped behind dams. Others pointed to the drought and low water that year. The developer of Laos's new Xayaburi dam denied any role. Over the longer term, studies point to several suspects: dams, sand mining and changing tropical storms.

When a shared river changes, who should answer for it?

Subscribe for more untold stories from Southeast Asia.
Full documentary, "Who Controls the Mekong?": [link]
မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

Sources: NASA Earth Observatory, "Mekong Turns from Brown to Blue-Green" (Landsat 8, 27 Jan 2015 and 25 Jan 2020); National Geographic (2020); RFA (26 Dec 2019); GSO; Minderhoud et al. (2019); Kondolf et al. (2014); Hackney et al. (2020); Darby et al., Nature (2016).
The blue river is an RBS illustration of the colour change in NASA's two images, not a satellite photo. Photos: The same stretch at seasonal low water · Photo via VOV; Islands and shrimp ponds at a river mouth, Trà Vinh (now part of Vĩnh Long province) · Photo via Vietnam News; Rice harvest in the Mekong Delta · Photo via baovanhoa; Xayaburi dam, Laos · Photo via VietNamNet. Maps: RBS; Natural Earth.
Narration: AI voice. Research Based Story (RBS).

#Shorts #Mekong #Rivers
```

**Tags** (12; 169 characters)
```
river turned blue, Mekong turned blue, Mekong River, sediment, river delta, Mekong Delta, rice, sand mining, Mekong dams, Xayaburi dam, Southeast Asia, environment facts
```

**Related video (set it on Day 3; the documentary must already be public):** YouTube Studio → Content → **Shorts** tab →
click "Why Did the Mekong River Turn Blue?" to open its details → in the **Related video** field, choose **"Who Controls
the Mekong?"** (Episode 18, the long documentary) → **Save**. Then add the Short to the playlist "Myanmar and the World".

**Pinned comment**
```
A beautiful river, and a warning with no single cause. When a shared river changes, who should answer for it?

လှပတဲ့ မြစ်၊ အကြောင်းရင်း တစ်ခုတည်း မရှိတဲ့ သတိပေးချက်။ မျှဝေသုံးတဲ့ မြစ် ပြောင်းရင် ဘယ်သူ တာဝန်ယူသင့်သလဲ။

The full documentary, "Who Controls the Mekong?", is the related video linked on this Short.
```

### TikTok
**Caption** (149 characters before the hashtags)
```
In late 2019 the Mekong turned blue-green. Experts called it a bad sign. Who should answer for it? Follow for more untold stories from Southeast Asia #mekong #rivers #environment #geography #southeastasia
```
**Burmese line** (first comment):
အာရှက ရွှံ့နောက်တဲ့ မြစ်တစ်စင်း အပြာရောင် ပြောင်းသွားတယ်။ မျှဝေသုံးတဲ့ မြစ် ပြောင်းရင် ဘယ်သူ တာဝန်ယူသင့်သလဲ။ မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

**Cover text:** TURNED BLUE? (highlight: BLUE), over the blue-green illustration (the "Illustration" label stays visible).

### Instagram Reels
**Caption**
```
A muddy river in Asia turned blue.

That was the Mekong in late 2019, in northern Thailand.
Its brown water turned blue-green because it carried much less sediment: mud and sand.
It looked beautiful. Experts warned it was a bad sign.
Downstream, that mud builds and feeds Vietnam's Mekong Delta, which grows about half of Vietnam's rice and sits on average only 82 cm above sea level.
Some blamed sediment trapped behind dams. Others pointed to the drought and low water that year.
Over the longer term, studies point to dams, sand mining and changing storms.

When a shared river changes, who should answer for it? Tell us below.

Save this, and share it with someone who loves rivers.
Follow for more untold stories from Southeast Asia.
Full documentary: link in bio.
မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

The blue river is an RBS illustration of NASA's Landsat 8 images (27 Jan 2015 and 25 Jan 2020), not a satellite photo. Photos: seasonal low water · Photo via VOV; a river mouth in Trà Vinh · Photo via Vietnam News; rice harvest · Photo via baovanhoa; Xayaburi dam · Photo via VietNamNet. Narration: AI voice.

#Mekong #Rivers #Environment #Geography #MekongDelta #Climate #SoutheastAsia #ResearchBasedStory
```
**Alt text:** A drawn river reach, brown and then blue-green, labelled "Illustration", under "A muddy river turned blue";
the Mekong at seasonal low water; a map of the whole river from the Tibetan Plateau to the sea, with "late 2019" and "6
countries"; the drawn river again with "less sediment: mud and sand"; the words "Beautiful. A bad sign."; islands and
shrimp ponds at a river mouth and a rice harvest, with "mud builds the delta" and "≈ ½ of the rice"; a drawn ruler,
"82 cm"; two cards, "Some: sediment trapped by dams" and "Others: drought, low water"; the Xayaburi dam, "the developer: no
role"; a board, "The suspects: dams, sand mining, tropical storms"; "Storms, not dams? one study, Nature 2016, 1981–2005,
disputed"; and the end card "Beautiful, and a warning" with "Subscribe for more untold stories from Southeast Asia".

**Cover text:** TURNED BLUE? / small line: "Why was it a bad sign?".

### Facebook Reels
**Caption**
```
In late 2019, the muddy Mekong turned blue-green in northern Thailand, because it carried much less sediment. It looked beautiful, but experts warned it was a bad sign: downstream, that mud builds and feeds Vietnam's Mekong Delta, which grows about half of Vietnam's rice and sits on average only 82 centimetres above sea level. Some blamed sediment trapped behind dams; others pointed to the drought and low water that year. Over the longer term, studies point to dams, sand mining and changing storms.

Follow for more untold stories from Southeast Asia. Full documentary: [link]

မျှဝေသုံးတဲ့ မြစ် ပြောင်းရင် ဘယ်သူ တာဝန်ယူသင့်သလဲ။

When a shared river changes, who should answer for it?
#Mekong #Rivers #MekongDelta #SoutheastAsia
```

---

## Short 3: "Six Countries. Only Four Signed the Rules." (`short-four-signed.mp4`, 71.9 s). Release after the documentary.

Photographs: one, Xayaburi dam, Laos · Photo via VietNamNet. The six-pin river is a drawing labelled "Illustration". Maps:
RBS; Natural Earth; elevation: AWS Terrain Tiles. The bars show current designs; the study bar is marked "STUDY ONLY", and
the five-bar chart carries "according to analysts". No dam site, no pin and no company name is shown.

### YouTube Shorts
**Title:** Six Countries Share This River. Only Four Signed the Rules. (59 characters)

**Description**
```
Six countries share the Mekong, which flows from the Tibetan Plateau in China to the sea in Vietnam. Only four of them signed the rules for sharing it. In 1995, Cambodia, Laos, Thailand and Vietnam signed the Mekong Agreement: dam builders must consult the others, but no one has a veto. China and Myanmar, also called Burma, never signed. China has built 12 large dams on its stretch of the river. Myanmar holds only about 3% of the basin, but for about 235 kilometres the Mekong is its border with Laos. In July 2026, companies from Laos and Myanmar signed a deal to study a dam of up to 2,790 megawatts on that border river. According to analysts, it would be larger than any other dam built or now planned on the Mekong downstream of China. It is only a study: there is no site, no design and no buyer yet. But Myanmar is not bound by the 1995 rules that Laos signed.

How do you share a river when the rules cover only part of it?

Subscribe for more untold stories from Southeast Asia.
Full documentary, "Who Controls the Mekong?": [link]
မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

Sources: the 1995 Mekong Agreement; Mekong River Commission (2005); Stimson Center, Mekong Dam Monitor; CIA World Factbook; KPL (Lao News Agency), The Star, Bangkok Post, South China Morning Post, Gridwatch and B. Eyler, Stimson Center (July 2026).
Photo: Xayaburi dam, Laos · Photo via VietNamNet. Maps: RBS; Natural Earth; AWS Terrain Tiles. The six-pin river is a drawing, labelled "Illustration".
Narration: AI voice. Research Based Story (RBS).

#Shorts #Mekong #Geopolitics
```

**Tags** (12; 187 characters)
```
shared rivers, water politics, Mekong River, Mekong Agreement 1995, Mekong River Commission, Mekong dams, Myanmar Laos dam study, Myanmar, Laos, Burma, Southeast Asia, transboundary water
```

**Related video (set it on Day 5):** YouTube Studio → Content → **Shorts** tab → click "Six Countries Share This River.
Only Four Signed the Rules." to open its details → in the **Related video** field, choose **"Who Controls the Mekong?"**
(Episode 18, the long documentary) → **Save**. Then add the Short to the playlist "Myanmar and the World".

**Pinned comment**
```
How do you share a river when the rules cover only part of it?

စည်းမျဉ်းက မြစ်ရဲ့ တစ်စိတ်တစ်ပိုင်းကိုပဲ လွှမ်းခြုံရင် မြစ်ကို ဘယ်လို မျှဝေမလဲ။

The full documentary, "Who Controls the Mekong?", is the related video linked on this Short.
```

### TikTok
**Caption** (138 characters before the hashtags)
```
Six countries share this river. Only four signed the rules. How do you share it fairly? Follow for more untold stories from Southeast Asia #mekong #geopolitics #rivers #myanmar #southeastasia
```
**Burmese line** (first comment):
နိုင်ငံ ခြောက်ခု ဒီမြစ်ကို မျှဝေသုံးပါတယ်။ စည်းမျဉ်းကိုတော့ လေးနိုင်ငံပဲ လက်မှတ်ထိုးထားပါတယ်။ စည်းမျဉ်းက မြစ်ရဲ့ တစ်စိတ်တစ်ပိုင်းကိုပဲ လွှမ်းခြုံရင် မြစ်ကို ဘယ်လို မျှဝေမလဲ။ မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

**Cover text:** ONLY 4 SIGNED (highlight: 4), over the six-pin drawing.

### Instagram Reels
**Caption**
```
Six countries share this river. Only four signed the rules for sharing it.

The Mekong flows from the Tibetan Plateau in China through six countries to the sea in Vietnam.
In 1995, Cambodia, Laos, Thailand and Vietnam signed the Mekong Agreement: consult the others, but no one has a veto.
China and Myanmar never signed. China has built 12 large dams on its stretch of the river.
For about 235 km, the Mekong is the border between Myanmar and Laos.
In July 2026, companies from the two countries signed a deal to study a dam of up to 2,790 MW there. According to analysts, it would be larger than any other dam built or now planned on the Mekong downstream of China.
It is only a study: no site, no design and no buyer yet. And Myanmar is not bound by the 1995 rules.

How do you share a river when the rules cover only part of it? Tell us below.

Save this, and share it with someone who follows world politics.
Follow for more untold stories from Southeast Asia.
Full documentary: link in bio.
မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

Photo: Xayaburi dam, Laos · Photo via VietNamNet. Maps and drawings: RBS. Narration: AI voice.

#Mekong #Geopolitics #WaterPolitics #Rivers #Myanmar #Laos #SoutheastAsia #ResearchBasedStory
```
**Alt text:** A drawn river with six pins, four ringed and two grey, labelled "Illustration", under "6 countries · only 4
signed"; the Xayaburi dam; a map of the whole river from the Tibetan Plateau to the sea; the four lower countries tinted,
"4 signed", "no veto"; China and Myanmar greyed, "Never signed", "China: 12 large dams"; a terrain view of the
Myanmar–Laos border river, "≈ 3%", "235 km border"; bars, "up to 2,790 MW · STUDY ONLY" against Xayaburi's 1,285 MW;
five bars of mainstream dams outside China under "according to analysts": the study (STUDY ONLY), Sambor 2,600 (on hold
to 2030), Ban Koum about 1,872 (planned), Luang Prabang 1,460 (building), Xayaburi 1,285 (operating); a board, "Only a
study: no site, no design, no buyer"; two cards, "The 1995 rules: Laos inside, Myanmar outside"; and the end card "Who
makes the rules for a shared river?" with "Subscribe for more untold stories from Southeast Asia".

**Cover text:** ONLY 4 SIGNED / small line: "Six countries, one river".

### Facebook Reels
**Caption**
```
Six countries share the Mekong, but only four signed the 1995 rules for sharing it, and none of them has a veto. China and Myanmar never signed. In July 2026, companies from Laos and Myanmar signed a deal to study a dam of up to 2,790 megawatts on their border river; according to analysts, it would be larger than any other dam built or now planned on the Mekong downstream of China. It is only a study, with no site, no design and no buyer yet, and Myanmar is not bound by the 1995 rules.

Follow for more untold stories from Southeast Asia. Full documentary: [link]

စည်းမျဉ်းက မြစ်ရဲ့ တစ်စိတ်တစ်ပိုင်းကိုပဲ လွှမ်းခြုံရင် မြစ်ကို ဘယ်လို မျှဝေမလဲ။

How do you share a river when the rules cover only part of it?
#Mekong #WaterPolitics #Myanmar #SoutheastAsia
```

---

## Community (all three Shorts)
- **Pinned comments:** each Short's ending question, as given above, on YouTube and Facebook. On TikTok the Burmese line
  is the first comment; pin the best English answer later. After a day, pin the best viewer answer beside your own.
- **Reply prompts** (use when a thread needs a nudge):
  1. Short 1: "The river commission put record-low rainfall first. What would you want to measure to settle the cause?"
  2. Short 2: "One study found that changing storms, not dams, explained most of the sediment drop from 1981 to 2005. Does
     that surprise you?"
  3. Short 3: "Consult, but no veto: is that the right rule for a shared river?"
- **Moderation:** remove comments that attack the people of any country or group. Keep threads on evidence. If a comment
  blames one country for every change, reply with the film's finding: failed rains were the main cause of the 2019–21 low
  flows, and the dams still made the dry years worse. Don't name or speculate about the companies in the 2026 deal.
- **Where to point viewers next:** the documentary on every platform (the Related video on YouTube, the bio link
  elsewhere), then Episode 16, "The Golden Triangle", in the playlist "Myanmar and the World".
- Send repeated questions to the Analytics agent for the next topic list.
- The owner reviews and posts. Agents never post.
