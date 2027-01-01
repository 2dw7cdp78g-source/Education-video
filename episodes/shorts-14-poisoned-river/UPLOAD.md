# Upload kit: Shorts pack 14, "The Poisoned River" (3 Shorts)

Three standalone vertical Shorts (9:16) cut from Episode 19, "The Poisoned River: How Mines in Myanmar Are Linked to
Arsenic in Thailand's Rivers". Each one ends on the spoken and on-screen CTA "Subscribe for more untold stories from
Southeast Asia", and each one links back to the documentary through YouTube's Related video.

| # | File | Length | Hook (on screen and spoken at 0 s) | Hook type (for Analytics) | Release |
|---|---|---|---|---|---|
| 1 | `short-taps.mp4` | 69.1 s | "Why were the taps *turned off*?" / "Why were the taps turned off in 14 villages?" | stake (a real place, a real cut-off) | Day 1 (it may also go out before the documentary as a trailer) |
| 2 | `short-measured.mp4` | 72.4 s | "Whose *arsenic* is it?" / "This river tests positive for arsenic. But whose arsenic is it?" | question / mystery | Day 3 (it may also be a trailer) |
| 3 | `short-fingerprints.mp4` | 73.7 s | "Blamed *one* kind of mine. Fingerprints pointed *more* to another." / "Most early reports blamed one kind of mine. The latest chemical fingerprints pointed more to another." | contrast / surprise | **Day 5, only after the documentary is live** (it gives away the main reveal) |

**For every platform and every Short:**
- Subtitles: English and Burmese are burned in. On YouTube, also upload `en.srt` and `my.srt` from
  `output/shorts-14-poisoned-river/`.
- Altered or synthetic content (YouTube): **No**. An AI narrator that doesn't imitate a real person, disclosed in the
  description. No AI-generated images. The photos are real, labelled "Example image", faces lightly blurred; the drawings
  are labelled "Illustration".
- Lengths: 69.1–73.7 s, all inside FORMAT's 45–75 s, so the same files work on YouTube Shorts, TikTok, Instagram Reels
  and Facebook Reels.
- Replace `[link]` with the documentary URL once it is live.
- Cover files are not rendered (FORMAT §2: covers only when the owner asks). The cover text is given for each Short; pick
  the cover frame in each app.
- **Photos:** some photos are example images only; their exact locations are not confirmed. Licences are unknown for all
  of them (FACTCHECK §4); the owner carries the risk. Credits match the on-screen captions (VISUALS §7.1).
- **The CTA, checked (FORMAT §2.2, §2.7).** All three Shorts speak "Subscribe for more untold stories from Southeast Asia"
  as the last line (after the ending question, inside the 75 s, with episode 18's approved Burmese line), show it on the
  final card and hold it for 1 s (`short_cta` in `episodes/shorts-14-poisoned-river/episode.json` is the same sentence).
  It is specific (a region and a kind of story), and true as a channel promise: RBS publishes researched stories from
  Southeast Asia. It is not "follow for part two", so nothing is promised that isn't scheduled. On YouTube the
  descriptions repeat the CTA word for word. On TikTok, Instagram and Facebook the captions say "Follow for more untold
  stories from Southeast Asia", because "Follow" is the button on those apps; the rest of the phrase is unchanged, as in
  episode 18.
- **Wording rules (FACTCHECK.md: script stage PASS, re-check PASS, publication re-check 1 Jan 2027 PASS).** Every caption
  uses checked script wording:
  - "linked to" or "suspects", never "caused by"; no company and no person named as a polluter;
  - arsenic "in the river water feeding the local plant" reached "about 30 times the safe limit"; "the government says
    more than 20,000 households live in those villages"; never "lost access to clean water" or "drank";
  - the Sai "about 25 to 30 times the limit" in November 2026; "all three rivers at times";
  - the riverbed animals had "toxins above safety limits", never "arsenic in fish";
  - Myanmar "says its own tests were within its national limits, but has not published them";
  - the fingerprints are ATTRIBUTED model estimates "for areas, not proof against any single mine"; the 2025 estimate is
    always dated; never "two rivers, two poisons";
  - chemicals: "without special controls" until 30 November 2026, never "Thailand exported the poison";
  - "as of the end of 2026" on the missing mine samples.

---

## Posting schedule (BLUEPRINT §9 rhythm; Day 0 = the documentary goes live on YouTube and Facebook)

Each Short goes out on the same day on all four platforms (BLUEPRINT §9), at the same local time each day, so Analytics
can compare like with like.

| Day | YouTube | TikTok | Instagram | Facebook |
|---|---|---|---|---|
| 0 | Documentary (public); Episode 18 pinned-comment update (optional) | (documentary link in bio) | "link in bio" teaser (optional) | Documentary (native) |
| 1 | Short 1 + set its Related video; swap the documentary's end-screen Short slot from the playlist to Short 1 | Short 1 | Reel: Short 1 | Reel: Short 1 |
| 2 | | | Carousel (slide 6 shows the reveal) | Discussion post |
| 3 | Short 2 + Related video | Short 2 | Reel: Short 2 | Reel: Short 2 |
| 5 | Short 3 + Related video | Short 3 | Reel: Short 3 | Reel: Short 3 |
| 7 | Analytics 7-day report | | | |
| 28 | Analytics 28-day report | | | |

- Short 3, the carousel and the Facebook discussion post are never posted before Day 0 on any platform: they give away
  the reveal. Day 5 gives the documentary five days first.
- Optional trailer: Short 1 or Short 2 may go out on Day −1 on YouTube Shorts only. Its Related video can only be set
  once the documentary is public, so set it on Day 0 and note the change for Analytics.
- **Time-sensitive:** Short 3's line 9 and the captions say the chemicals had no special controls "until 30 November
  2026" (true whatever happens next). The status lines ("as of the end of 2026") are dated. If any post goes out after
  31 Jan 2027, re-check the chemical controls before adding any "now" wording.

**Hook-test note for the Analytics agent (TikTok and Shorts).** The three Shorts tell three parts of one story, so this
tests hook *types*, not one body with three hooks:
- Short 1 = **stake** ("Why were the taps turned off in 14 villages?"): a real cut-off in a real town, the nearest of the
  three to the channel's best hook so far (a global stake attached to a real person, U Thant, 5.05 subscribers per 1,000
  views). It has a real place and a real event, but no named person.
- Short 2 = **question / mystery** ("This river tests positive for arsenic. But whose arsenic is it?"): the question the
  documentary's thumbnail asks.
- Short 3 = **contrast / surprise** ("Most early reports blamed one kind of mine. The latest chemical fingerprints
  pointed more to another."): withholds the answer for about 35 s.

Record 2-second hold, 3-second hold, completion and "stayed to watch" (Studio target 65%+) for each in
`analytics/LEARNINGS.md`. One confound: Short 3 always goes out after the documentary, so some viewers may already know
the answer. A second: Shorts 1 and 2 both open on the same face-blurred sampling photo within the first 2 s.

**Tracking line (FORMAT §2.7).** For each Short, on each platform where the numbers exist, record **subscribers (or
followers) gained per 1,000 views** = gained ÷ views × 1,000, against the benchmark of **5.05 per 1,000** (the U Thant
Short, vHr-iDBElC0). Export: YouTube Studio → Analytics → Advanced mode → Content, metrics Views and Subscribers gained.

| Short | Platform | Hook type | CTA (spoken + end card) | Views | Subscribers gained | Per 1,000 views | vs 5.05 |
|---|---|---|---|---|---|---|---|
| 1 Taps | YouTube Shorts | stake | "Subscribe for more untold stories from Southeast Asia" | | | | |
| 2 Measured | YouTube Shorts | question / mystery | same | | | | |
| 3 Fingerprints | YouTube Shorts | contrast / surprise (after the documentary) | same | | | | |
| 1–3 | TikTok, Instagram, Facebook | as above | captions: "Follow for more untold stories from Southeast Asia" | | followers gained | | |

This is the second pack with a spoken, specific CTA (after shorts-13). Compare it with shorts-13 and with shorts-10, 11 and
12 (an on-screen "Full documentary on YouTube", never spoken).

---

## Short 1: "Why Were the Taps Turned Off?" (`short-taps.mp4`, 69.1 s)

Photographs (each labelled "Example image" and captioned on screen): officials sampling river water · Photo via Thai PBS
(faces lightly blurred); fishers on a river in Thailand · Photographer unknown (faces lightly blurred). Drawings labelled
"Illustration": the tap with the OFF mark, the Sai as the border, the water truck and tap, the riverbed animals. Maps:
RBS; Natural Earth.

### YouTube Shorts
**Title:** Why Were the Taps Turned Off? (29 characters)

**Description**
```
Why were the taps turned off in 14 villages? It happened in November 2026 in Mae Sai, a town in northern Thailand, on the border with Myanmar, also called Burma. Arsenic in the river water feeding the local plant had reached about 30 times the safe limit. The government says more than 20,000 households live in those villages. The river is the Sai: it is the border itself, and it rises in the hills of Myanmar's Shan State. Water trucks filled the gaps, and much of the supply was back within days. But the tests kept coming back high. In November, the Sai carried about 25 to 30 times the limit. On the nearby Kok River, ten kinds of riverbed animals, like prawns and snails, had toxins above safety limits. Thailand suspects mines across the border, and has listed 33 suspected sites. Myanmar says its own tests were within its national limits, but has not published them. Officials have not linked any illness to the rivers so far.

If the source of your water lies in another country, who should protect it?

Subscribe for more untold stories from Southeast Asia.
Full documentary, "The Poisoned River": [link]
မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

Sources: Thai government, via Reuters/AFP and Al Jazeera (18 Nov 2026); The Nation (Nov 2026); Chiang Rai Times; Thai Department of Fisheries (23 Nov 2026); Thai government report on 33 suspected sites (Reuters, 29 Dec 2026); Myanmar's delegation (The Nation; The Star, 30 Nov 2026); Thai Ministry of Public Health (19 Nov 2026).
Some photos are example images only; their exact locations are not confirmed. Photos: officials sampling river water · Photo via Thai PBS; fishers on a river in Thailand · Photographer unknown. Faces lightly blurred. Maps: RBS; Natural Earth. Drawings are labelled "Illustration".
Narration: AI voice. Research Based Story (RBS).

#Shorts #Arsenic #Thailand
```

**Tags** (12; 184 characters)
```
taps turned off, arsenic in water, water pollution, Mae Sai, Thailand arsenic, Sai River, Kok River, Thailand Myanmar border, transboundary pollution, Shan State, Southeast Asia, Burma
```

**Related video (set it on Day 1; the documentary must already be public):** YouTube Studio → Content → **Shorts** tab →
click "Why Were the Taps Turned Off?" to open its details → in the **Related video** field, choose **"The Poisoned River:
How Mines in Myanmar Are Linked to Arsenic in Thailand's Rivers"** (Episode 19, the long documentary; search by title if
it isn't listed) → **Save**. Then add the Short to the playlist "Myanmar and the World".

**Pinned comment** (the script's question; post it from the channel account, then pin it; links in Shorts comments aren't
clickable, so point to the related-video link instead):
```
If the river that feeds your taps starts in another country, who should have to prove it is safe?

The full documentary, "The Poisoned River", is the related video linked on this Short.
```

### TikTok
**Caption** (138 characters before the hashtags)
```
Why were the taps turned off? If your water starts in another country, who protects it? Follow for more untold stories from Southeast Asia #arsenic #thailand #water #environment #southeastasia
```
**Burmese line** (post as the first comment, so the caption stays short):
ရွာ ၁၄ ရွာမှာ ပိုက်ရေကို ဘာလို့ ပိတ်လိုက်ရတာလဲ။ ကိုယ့် ရေရဲ့ ရင်းမြစ်က တခြား နိုင်ငံမှာ ရှိနေရင် ဘယ်သူက ကာကွယ်ပေးသင့်သလဲ။ မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

**Cover text:** TAPS TURNED OFF (highlight: OFF), over the tap drawing (the "Illustration" label stays visible). It matches
the documentary's thumbnail B.

### Instagram Reels
**Caption**
```
Why were the taps turned off in 14 villages?

It happened in November 2026 in Mae Sai, a town in northern Thailand, on the border with Myanmar (Burma).
Arsenic in the river water feeding the local plant had reached about 30 times the safe limit.
The government says more than 20,000 households live in those villages.
The river, the Sai, is the border itself. It rises in the hills of Myanmar's Shan State.
Thailand suspects mines across the border and has listed 33 suspected sites. Myanmar says its own tests were within its national limits, but has not published them.
Officials have not linked any illness to the rivers so far.

If the source of your water lies in another country, who should protect it? Tell us below.

Save this, and share it with someone who has never wondered where their tap water starts.
Follow for more untold stories from Southeast Asia.
Full documentary: link in bio.
မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

Some photos are example images only; their exact locations are not confirmed. Photos: officials sampling river water · Photo via Thai PBS; fishers on a river in Thailand · Photographer unknown (faces lightly blurred). Maps and drawings: RBS. Narration: AI voice.

#Arsenic #Thailand #WaterPollution #Rivers #Environment #SoutheastAsia #Myanmar #ResearchBasedStory
```
**Alt text:** A drawn tap with an OFF mark, labelled "Illustration", under "Why were the taps turned off?"; officials
sampling brown river water from a boat, faces blurred, labelled "Example image", with "about 30 times the limit: river
water at the plant, not tap water"; a map of northern Thailand with Mae Sai on the border with Myanmar (Burma); "20,000+
households, government figure"; the Sai drawn as the border itself; a water truck, then taps back on; bars showing the
Sai at about 25–30 times the 0.01 mg/L limit in November 2026; fishers in a longboat, faces blurred, then drawn riverbed
animals with "10 riverbed kinds: toxins above safety limits, toxin not named"; two cards, "Thailand: 33 suspected sites"
and "Myanmar: tests within limits, not published"; "Illness linked: none so far"; and the end card with "Subscribe for
more untold stories from Southeast Asia".

**Cover text:** TAPS TURNED OFF / small line: "A town on Thailand's border" (keep the title inside the centre 1080×1440).

### Facebook Reels
**Caption**
```
In November 2026, the taps were turned off in 14 villages in Mae Sai, a Thai town on the border with Myanmar (Burma). Arsenic in the river water feeding the local plant had reached about 30 times the safe limit, and the government says more than 20,000 households live in those villages. Water trucks filled the gaps, but the tests on the border river kept coming back high. Thailand suspects mines across the border; Myanmar says its own tests were within its national limits, but has not published them.

Follow for more untold stories from Southeast Asia. Full documentary: [link]

ကိုယ့် ရေရဲ့ ရင်းမြစ်က တခြား နိုင်ငံမှာ ရှိနေရင် ဘယ်သူက ကာကွယ်ပေးသင့်သလဲ။

If the source of your water lies in another country, who should protect it?
#Arsenic #Thailand #WaterPollution #SoutheastAsia
```

---

## Short 2: "Measured, Suspected, Unknown: A Poisoned River" (`short-measured.mp4`, 72.4 s)

Photographs (each labelled "Example image" and captioned on screen): officials sampling river water · Photo via Thai PBS
(faces lightly blurred); satellite view of a mining camp beside a river · Image via Shan Herald Agency for News · Google
imagery; researchers sampling riverbed mud · Photographer unknown (faces lightly blurred). Drawings labelled
"Illustration": the two kinds of mine, the well. Maps: RBS; Natural Earth; elevation: AWS Terrain Tiles.

### YouTube Shorts
**Title:** Measured, Suspected, Unknown: A Poisoned River (46 characters)

**Description**
```
This river tests positive for arsenic. But whose arsenic is it? Three small rivers, the Kok, the Sai and the Ruak, flow from Shan State in Myanmar, also called Burma, into northern Thailand and the Mekong. Here is what has been measured, what is suspected, and what nobody knows yet. Measured: Thai tests have found arsenic above the limit in all three rivers at times, up to about 30 times the limit in the Sai. In 2026, arsenic in the Mekong's riverbed mud near Chiang Saen reached about nine times the danger level for river life. Suspected: Thailand links the arsenic to mining upstream, and has listed 33 suspected mining sites in Myanmar. Researchers and reporters point to rare-earth and gold mines in those hills. Unknown: which individual mines are responsible. As of the end of 2026, no one had published samples from the mines themselves. Arsenic also occurs naturally in some northern Thai well water. And Myanmar says its own tests were within its national limits, but has not published them.

When a river crosses a border, who should have to prove where the poison came from?

Subscribe for more untold stories from Southeast Asia.
Full documentary, "The Poisoned River": [link]
မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

Sources: Thai Pollution Control Department (2025–26, via The Nation and Reuters); Reuters/AFP and Al Jazeera (Nov 2026); Mongabay (May 2026) and AFP (16 Jun 2026) on the Mekong sediment; Thai government report on 33 suspected sites (Reuters, 29 Dec 2026); Shan Human Rights Foundation (2025); Reuters (June 2025); Thai Department of Groundwater Resources (Nov 2026); Myanmar's delegation (The Nation; The Star, 30 Nov 2026).
Some photos are example images only; their exact locations are not confirmed. Photos: officials sampling river water · Photo via Thai PBS; satellite view of a mining camp beside a river · Image via Shan Herald Agency for News · Google imagery; researchers sampling riverbed mud · Photographer unknown. Faces lightly blurred. Maps: RBS; Natural Earth; AWS Terrain Tiles. Drawings are labelled "Illustration".
Narration: AI voice. Research Based Story (RBS).

#Shorts #Arsenic #Mekong
```

**Tags** (12; 185 characters)
```
arsenic in water, arsenic in rivers, water pollution, Mekong River, Kok River, Sai River, Ruak River, rare earth mining, gold mining, transboundary pollution, Shan State, Southeast Asia
```

**Related video (set it on Day 3):** YouTube Studio → Content → **Shorts** tab → click "Measured, Suspected, Unknown: A
Poisoned River" to open its details → in the **Related video** field, choose **"The Poisoned River: How Mines in Myanmar
Are Linked to Arsenic in Thailand's Rivers"** (Episode 19) → **Save**. Then add the Short to the playlist "Myanmar and
the World".

**Pinned comment** (the script's question)
```
Which matters more to you here: what was measured, or who is to blame?

The full documentary, "The Poisoned River", is the related video linked on this Short.
```

### TikTok
**Caption** (144 characters before the hashtags)
```
This river tests positive for arsenic. But whose arsenic is it? Measured, suspected, unknown. Follow for more untold stories from Southeast Asia #arsenic #rivers #mekong #environment #southeastasia
```
**Burmese line** (first comment):
ဒီမြစ်မှာ အာဆင်းနစ် တွေ့ပါတယ်။ ဒါပေမဲ့ ဘယ်သူ့ အာဆင်းနစ်လဲ။ မြစ်က နယ်စပ်ကို ဖြတ်လာရင် အဆိပ် ဘယ်က လာသလဲ ဆိုတာ ဘယ်သူက သက်သေပြရမလဲ။ မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

**Cover text:** WHOSE ARSENIC? (highlight: ARSENIC), over the satellite view (the "Example image" label stays visible). It
matches the documentary's thumbnail A and the carousel cover.

### Instagram Reels
**Caption**
```
This river tests positive for arsenic. But whose arsenic is it?

Three small rivers, the Kok, the Sai and the Ruak, flow from Myanmar's Shan State into northern Thailand and the Mekong.

Measured: Thai tests have found arsenic above the limit in all three at times, up to about 30 times the limit in the Sai. Mekong mud near Chiang Saen: about nine times the danger level for river life.
Suspected: Thailand links the arsenic to mining upstream and has listed 33 suspected sites. Researchers and reporters point to rare-earth and gold mines.
Unknown: which individual mines are responsible. As of the end of 2026, no one had published samples from the mines themselves.

When a river crosses a border, who should have to prove where the poison came from? Tell us below.

Save this, and share it with someone who likes to see the evidence first.
Follow for more untold stories from Southeast Asia.
Full documentary: link in bio.
မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

Some photos are example images only; their exact locations are not confirmed. Photos: officials sampling river water · Photo via Thai PBS; satellite view of a mining camp · Image via Shan Herald Agency for News · Google imagery; researchers sampling riverbed mud · Photographer unknown (faces lightly blurred). Maps and drawings: RBS. Narration: AI voice.

#Arsenic #Rivers #Mekong #WaterPollution #Environment #Science #SoutheastAsia #ResearchBasedStory
```
**Alt text:** Officials sampling brown river water from a boat, faces blurred, then a satellite view of a mining camp
beside a river, labelled "Example image", under "Whose arsenic is it?"; a terrain map of Shan State with the Kok, the
Sai and the Ruak; a board, "Three kinds: what has been measured, what is suspected, what nobody knows yet"; bars headed
"Measured" showing arsenic against the 0.01 mg/L limit, the Sai highest in November 2026; researchers lowering a
sediment sampler from a boat, faces blurred, with "about 9 times the danger level for river life, Mekong mud near Chiang
Saen"; the satellite view with "Suspected: 33 sites"; a drawing of two kinds of mine, "Rare earths · gold"; "Which mines?
Unknown"; a drawn well, "Natural in some wells", with "Myanmar: own tests within limits, not published"; and the end card
with "Subscribe for more untold stories from Southeast Asia".

**Cover text:** WHOSE ARSENIC? / small line: "Measured, suspected, unknown".

### Facebook Reels
**Caption**
```
Three small rivers flow from Myanmar's Shan State into northern Thailand and the Mekong, and Thai tests have found arsenic above the limit in all three at times, up to about 30 times the limit in the Sai. Thailand links it to mining upstream and has listed 33 suspected sites. But which individual mines are responsible is still unknown: as of the end of 2026, no one had published samples from the mines themselves, and Myanmar says its own tests were within its national limits, without publishing them.

Follow for more untold stories from Southeast Asia. Full documentary: [link]

မြစ်က နယ်စပ်ကို ဖြတ်လာရင် အဆိပ် ဘယ်က လာသလဲ ဆိုတာ ဘယ်သူက သက်သေပြရမလဲ။

When a river crosses a border, who should have to prove where the poison came from?
#Arsenic #Rivers #Mekong #SoutheastAsia
```

---

## Short 3: "Not Only Rare Earths: What the Arsenic Fingerprints Showed" (`short-fingerprints.mp4`, 73.7 s). Release after the documentary.

Photographs: one, satellite view of a mining camp beside a river · Image via Shan Herald Agency for News · Google imagery
(labelled "Example image"). Drawings labelled "Illustration": the sealed envelope, the two kinds of mine, the sample jars
("Arsenic alone"), the four chemical cards. The two bars are model estimates, labelled "share of the extra arsenic ·
model estimate". Maps: RBS; Natural Earth; elevation: AWS Terrain Tiles. No site, pin or company is shown.

### YouTube Shorts
**Title:** Not Only Rare Earths: What the Arsenic Fingerprints Showed (58 characters)

**Description**
```
Most early reports blamed one kind of mine. The latest chemical fingerprints pointed more to another. Since 2025, Thai tests have found arsenic above the limit in rivers flowing from Shan State in Myanmar, also called Burma, into northern Thailand. Reports point to two kinds of mines upstream: rare earths, used in magnets for electric cars and wind turbines, and gold. Most early reports focused on rare earths. A first estimate, in 2025, linked most of the Kok River's pollution to them. Then, in late 2026, Thai researchers compared old and new river samples, looking at arsenic alone. In the Sai, about two-thirds of the extra arsenic matched gold or sulphide-ore mining. In the Kok, the gold signal was about half or more. These are estimates for areas, not proof against any single mine. The researchers recommended inspecting two gold-mining areas first. And Thailand was part of the chain too. Until 30 November 2026, four chemicals used to leach rare earths could be sent from Thai border districts without special controls.

When minerals cross so many borders, who should answer for the water they leave behind?

Subscribe for more untold stories from Southeast Asia.
Full documentary, "The Poisoned River": [link]
မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

Sources: Thai government-commissioned arsenic-fingerprint research (Thailand Science Research and Innovation), Nov 2026, via The Nation and Thai Examiner (6 Dec 2026), a model estimate, not peer-reviewed; Naresuan University first estimate (2025, via SBS and The Diplomat); Thai Pollution Control Department (2025–26); Mekong River Commission (2025); Reuters (June 2025); Shan Human Rights Foundation (2025); The Nation and The Star (1 Dec 2026) on the chemical controls.
Some photos are example images only; their exact locations are not confirmed. Photo: satellite view of a mining camp beside a river · Image via Shan Herald Agency for News · Google imagery. Maps: RBS; Natural Earth; AWS Terrain Tiles. Drawings are labelled "Illustration".
Narration: AI voice. Research Based Story (RBS).

#Shorts #Arsenic #RareEarths
```

**Tags** (12; 190 characters)
```
rare earth mining, gold mining, arsenic fingerprints, arsenic in rivers, water pollution, rare earths, sulphide ore, Kok River, Sai River, Thailand arsenic, Shan State mining, Southeast Asia
```

**Related video (set it on Day 5):** YouTube Studio → Content → **Shorts** tab → click "Not Only Rare Earths: What the
Arsenic Fingerprints Showed" to open its details → in the **Related video** field, choose **"The Poisoned River: How
Mines in Myanmar Are Linked to Arsenic in Thailand's Rivers"** (Episode 19) → **Save**. Then add the Short to the
playlist "Myanmar and the World".

**Pinned comment** (the script's question)
```
Did you expect gold, not electric-car metals, to be the bigger suspect? Why or why not?

The full documentary, "The Poisoned River", is the related video linked on this Short.
```

### TikTok
**Caption** (144 characters before the hashtags)
```
Most early reports blamed one kind of mine. The arsenic fingerprints pointed more to another. Follow for more untold stories from Southeast Asia #arsenic #rareearths #gold #environment #southeastasia
```
**Burmese line** (first comment):
အစောပိုင်း သတင်း အများစုက သတ္တုတွင်း တစ်မျိုးကို အပြစ်တင်ခဲ့ကြတယ်။ နောက်ဆုံး ဓာတုဗေဒ လက်ဗွေရာက တခြား တစ်မျိုးကို ပိုပြီး ညွှန်ပြတယ်။ သတ္တုတွေက နယ်စပ် အများကြီးကို ဖြတ်သွားရင် ကျန်ခဲ့တဲ့ ရေအတွက် ဘယ်သူ တာဝန်ယူသင့်သလဲ။ မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

**Cover text:** NOT ONLY RARE EARTHS (highlight: RARE EARTHS), over the sealed envelope drawing ("Illustration" label
visible). It names no metal as the answer.

### Instagram Reels
**Caption**
```
Most early reports blamed one kind of mine. The latest chemical fingerprints pointed more to another.

Since 2025, Thai tests have found arsenic above the limit in rivers flowing from Myanmar's Shan State into northern Thailand.
Reports point to two kinds of mines upstream: rare earths, used in electric-car and wind-turbine magnets, and gold.
A first estimate, in 2025, linked most of the Kok River's pollution to rare earths.
In late 2026, Thai researchers compared old and new river samples, looking at arsenic alone.
In the Sai, about two-thirds of the extra arsenic matched gold or sulphide-ore mining. In the Kok, about half or more.
These are estimates for areas, not proof against any single mine.
And until 30 November 2026, four chemicals used to leach rare earths could be sent from Thai border districts without special controls.

When minerals cross so many borders, who should answer for the water they leave behind? Tell us below.

Save this, and share it with someone who thinks they know the rare-earths story.
Follow for more untold stories from Southeast Asia.
Full documentary: link in bio.
မြန်မာစာတန်းထိုး ပါဝင်ပါတယ်။

Some photos are example images only; their exact locations are not confirmed. Photo: satellite view of a mining camp · Image via Shan Herald Agency for News · Google imagery. Maps and drawings: RBS. Narration: AI voice.

#Arsenic #RareEarths #Gold #Mining #WaterPollution #Environment #SoutheastAsia #ResearchBasedStory
```
**Alt text:** A drawn sealed envelope, labelled "Illustration", then a satellite view of a mining camp beside a river,
labelled "Example image", under "Blamed one kind of mine. Fingerprints pointed more to another."; a terrain map of Shan
State with rivers marked "above the limit"; a drawing of two kinds of mine, "Rare earths · gold"; two sample jars, old
and new, "Arsenic alone"; a bar headed "Sai: about two-thirds gold", showing the share of the extra arsenic matched to
gold or sulphide ore and to rare earths, marked "model estimate"; a second bar, "Kok: half or more"; "areas, not single
mines"; four chemical cards under "Thailand in the chain": ammonium sulphate, oxalic acid, ammonium nitrate, sulphuric
acid; and the end card with "Subscribe for more untold stories from Southeast Asia".

**Cover text:** NOT ONLY RARE EARTHS / small line: "What the fingerprints showed".

### Facebook Reels
**Caption**
```
Most early reports about arsenic in the rivers flowing from Myanmar's Shan State into northern Thailand focused on rare-earth mines. Then, in late 2026, Thai researchers compared old and new river samples, looking at arsenic alone. In the Sai, about two-thirds of the extra arsenic matched gold or sulphide-ore mining; in the Kok, about half or more. These are estimates for areas, not proof against any single mine. And until 30 November 2026, four chemicals used to leach rare earths could be sent from Thai border districts without special controls.

Follow for more untold stories from Southeast Asia. Full documentary: [link]

သတ္တုတွေက နယ်စပ် အများကြီးကို ဖြတ်သွားရင် ကျန်ခဲ့တဲ့ ရေအတွက် ဘယ်သူ တာဝန်ယူသင့်သလဲ။

When minerals cross so many borders, who should answer for the water they leave behind?
#Arsenic #RareEarths #Mining #SoutheastAsia
```

---

## Community (all three Shorts)
- **Pinned comments:** each Short's question, as given above, on YouTube; on Facebook, the Reel's closing question is the
  pin. On TikTok the Burmese line is the first comment; pin the best English answer later. After a day, pin the best
  viewer answer beside your own.
- **Burmese for the pinned questions:** the three YouTube pinned questions come from the script and have no approved
  Burmese version yet. The Burmese lines used elsewhere in this kit are the Shorts' own spoken lines (approved with the
  script). If the owner wants a Burmese pinned question, use the Short's spoken ending question in Burmese, as above.
- **Reply prompts** (use when a thread needs a nudge):
  1. Short 1: "The river that fed these taps starts in another country. Do you know where your own tap water starts?"
  2. Short 2: "Arsenic also occurs naturally in some northern Thai well water. How would you tell natural arsenic from
     arsenic released upstream?"
  3. Short 3: "These are estimates for areas, not single mines. What should happen next: samples from the mines
     themselves, or a halt first?"
- **Moderation:** remove comments that attack the people of any country or ethnic group. Keep threads on evidence. Don't
  name, confirm or speculate about any company, group or person as the polluter; if a comment does, reply with the
  evidence levels (estimates for areas, not proof against any single mine; no published samples from the mines as of the
  end of 2026). The United Wa State Army is mentioned only "according to" Reuters' sources or the Shan Human Rights
  Foundation.
- **Where to point viewers next:** the documentary on every platform (the Related video on YouTube, the bio link
  elsewhere), then Episode 18, "Who Controls the Mekong?", in the playlist "Myanmar and the World".
- Send repeated questions to the Analytics agent for the next topic list.
- The owner reviews and posts. Agents never post.
