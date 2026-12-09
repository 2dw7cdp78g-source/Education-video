"""200 YouTube Shorts ideas for the channel, scored and ranked. Run: python3 ideas.py  ->  ideas.json + SHORTS-IDEAS.md

Scores are editorial estimates (1-10), not platform data:
  demand  = how many people already want this (search interest, diaspora size, news spikes, global curiosity)
  share   = how likely a viewer sends it on (protects someone, proves identity, sparks debate, surprises)
  rank    = sorted by 0.55*demand + 0.45*share, ties broken by ad safety then share
ads: "safe" = advertiser-friendly as written; "care" = news/conflict topic: keep it non-graphic and educational, expect limited ads sometimes.
ep: an existing episode the Short can be cut from or linked to (cheaper to make, feeds the long video).
"""
import json
from pathlib import Path

FORMATS = {
    "QUOTE": ("Cold-open quote", "A real line, spoken first, then the context. Works because a human voice beats any statistic in second one."),
    "COUNT": ("Number reveal", "One shocking number counts up on screen, then three beats explain it. Loops well: the number is the thumbnail."),
    "EXPLAIN": ("60-second explainer", "Question in the hook, answer in 3 kinetic beats, payoff line. The workhorse format for search traffic."),
    "MYTH": ("Myth vs fact", "State the belief, stamp it, show the evidence. Triggers comments from both sides."),
    "MAP": ("Map in motion", "An animated map makes geography instant. Strong for 'where' and 'who controls' questions."),
    "THENNOW": ("Then vs now", "Split screen or wipe between two years. Nostalgia plus shock in one cut."),
    "CARTOON": ("Illustrated true story", "Anonymous real story as a cartoon: safe for sources, no graphic footage, high empathy."),
    "PHONE": ("Phone screen", "Messages appear like a real chat. Instantly familiar, so viewers lean in."),
    "QUIZ": ("Guess / quiz", "Ask, pause, reveal. The pause drives replays and the comments fill with answers."),
    "TIMELINE": ("Timeline sprint", "Years or decades in 45 seconds with a ticking date. Satisfying, rewatchable."),
    "WORD": ("Word explained", "One Burmese word or name, its meaning and story. Bilingual by nature, made for this channel."),
    "REDFLAG": ("Red-flag checklist", "3-5 warning signs, numbered. The most saved and forwarded format: it protects someone."),
    "ASK": ("Viewer question", "Answer a real comment on screen. Rewards commenters and tells the algorithm people talk here."),
}
TRIGGERS = {
    "Protection": "I must send this to someone before they get hurt.",
    "Injustice": "This is wrong and people need to know.",
    "Empathy": "I feel what this person feels.",
    "Curiosity": "I didn't know that, and I need the answer.",
    "Surprise": "Wait, really? (rewatch)",
    "Pride": "This is who we are. Sharing it says something about me.",
    "Belonging": "Only our people get this.",
    "Hope": "People are fighting back and winning small things.",
    "Nostalgia": "I remember this, or I wish I did.",
    "Awe": "This is bigger or older or stranger than I imagined.",
    "Humour": "This is so true it's funny.",
}

IDEAS = []


def I(pillar, hook, fmt, trig, demand, share, ads, why, ep=None):
    IDEAS.append({"pillar": pillar, "hook": hook, "format": fmt, "trigger": trig, "demand": demand, "share": share,
                  "ads": ads, "ep": ep, "why": why})


# ---------------------------------------------------------------- News explained (2026)
P = "News explained"
I(P, "A world court just used the word: genocide", "EXPLAIN", "Injustice", 10, 9, "care",
  "The ICJ's 19 November 2026 Gambia v. Myanmar judgment is the first time a state was held responsible for genocide. Search interest is high worldwide, and a calm 60-second explainer from a Myanmar researcher has authority that general news channels lack.")
I(P, "What the genocide ruling changes, and what it doesn't", "MYTH", "Curiosity", 9, 8, "care",
  "After a big ruling people half-understand the headline. Clearing up 'Does this arrest anyone?' and 'Can Myanmar appeal?' answers the questions people are already typing.")
I(P, "Why some people in Myanmar protested the genocide ruling", "EXPLAIN", "Curiosity", 8, 8, "care",
  "Nationalist protests in Bago surprised outside viewers. Explaining the 'why' without taking cheap shots draws comments from every side, and comment volume pushes Shorts.")
I(P, "The general who became president", "TIMELINE", "Injustice", 9, 8, "care",
  "In April 2026 Min Aung Hlaing went from coup leader to president through a pro-military parliament. A five-year sprint from coup to presidency is a clean story with a twist ending.")
I(P, "An election with no real opposition: how it worked", "EXPLAIN", "Injustice", 8, 7, "care",
  "Foreign viewers assume an election means a choice. Showing the mechanics (parties dissolved, areas left out, 25% army seats) turns abstract outrage into understanding.")
I(P, "Why air power became the junta's main weapon", "EXPLAIN", "Injustice", 8, 7, "care",
  "Airstrikes keep making the news, including dozens of deaths in late November 2026. Explain the strategy with maps and numbers, never footage of victims, so the Short stays educational and monetisable.")
I(P, "Arsenic in the rivers flowing into Thailand", "MAP", "Protection", 8, 9, "safe",
  "Thai tests found arsenic far above safe limits in rivers coming from Myanmar's mining areas. It is a health story that Thai and Burmese audiences both forward to family, and it links mining, war and everyday water.")
I(P, "The rare earths in your phone may come from here", "MAP", "Surprise", 9, 9, "safe",
  "Global viewers feel implicated ('my phone?'). Kachin rare-earth mining feeds world supply chains, which makes a local story global and lifts reach outside the diaspora.")
I(P, "Mine risk: 5 signs that save lives", "REDFLAG", "Protection", 7, 9, "care",
  "Myanmar is now among the deadliest countries for landmines. Mine-risk education is standard humanitarian content, and it is forwarded to relatives in conflict areas. Base it on UNICEF or ICRC guidance.")
I(P, "Scam compounds are moving. Here's where", "MAP", "Protection", 9, 9, "safe",
  "Raids push compounds into new areas of Karen State and beyond. A map that updates the threat is useful, timely and forwarded by families of migrants.", "03-scam-economy")
I(P, "Operation 1027: three years later", "THENNOW", "Curiosity", 7, 7, "care",
  "The 27 October anniversary brings a yearly search spike. A before-and-after control map rewards viewers who followed the 2023 offensive.", "02-civil-war-explained")
I(P, "Six years since the coup in six numbers", "COUNT", "Injustice", 9, 9, "care",
  "Post it on 1 February 2027. Anniversary Shorts ride hashtag spikes, and six counted-up numbers make a crisp, quotable recap.", "02-civil-war-explained")
I(P, "Myanmar passport rules changed again: what to know", "EXPLAIN", "Protection", 10, 10, "safe",
  "Millions abroad depend on passports, and rules keep changing (suspensions, Nay Pyi Taw approval). Practical, urgent information is the most forwarded content in the diaspora. Update it each time the rules change.", "06-illegal-by-force")
I(P, "Stopped by Thai police? Know your rights", "REDFLAG", "Protection", 9, 10, "safe",
  "Fear of deportation is constant for Myanmar nationals in Thailand. A rights card checked with a legal-aid group gets saved, screenshotted and shared in worker groups.", "06-illegal-by-force")
I(P, "The earthquake the war tried to hide", "CARTOON", "Empathy", 8, 8, "safe",
  "The magnitude 7.7 Sagaing earthquake of 28 March 2025 got less coverage than its scale deserved. Posting near the anniversary uses the 'overshadowed' angle that has worked for this channel.", "05-overshadowed-refugees")
I(P, "China's role in Myanmar in 60 seconds", "MAP", "Curiosity", 8, 7, "care",
  "One of the most-asked Myanmar questions abroad. Beijing's 2026 congratulations and Belt and Road pledges give a fresh news peg.")
I(P, "Why the kyat keeps falling", "COUNT", "Curiosity", 9, 8, "safe",
  "Every family feels the currency. An animated exchange-rate line across five years is instantly relatable and pulls in viewers who don't follow politics.")
I(P, "Bus crashes, broken roads: why travel got so dangerous", "EXPLAIN", "Protection", 7, 8, "safe",
  "After deadly crashes reported in 2026, viewers want to know why (checkpoints, fuel, roads, fatigue). It is practical and shared with travelling relatives.")

# ---------------------------------------------------------------- Scams & safety
P = "Scams & safety"
I(P, "This job ad is a trap: 5 red flags", "REDFLAG", "Protection", 10, 10, "safe",
  "Fake jobs in Thailand and on the border lure thousands into scam compounds. A red-flag list is the single most forwardable format: one share can save a cousin.", "03-scam-economy")
I(P, "A real scam chat, line by line", "PHONE", "Protection", 9, 9, "safe",
  "Viewers recognise the chat layout instantly, and watching the trap close is suspenseful. Use anonymised or recreated messages.", "03-scam-economy")
I(P, "How 'pig butchering' works in 50 seconds", "EXPLAIN", "Surprise", 9, 9, "safe",
  "The term is globally searched, and Myanmar's compounds are at the centre of it. It reaches far beyond the diaspora into US and European audiences.", "03-scam-economy")
I(P, "Inside a scam compound: the daily schedule", "CARTOON", "Empathy", 9, 9, "safe",
  "A clock-based cartoon (quotas, guards, debts) shows the hidden world without graphic footage. Curiosity plus empathy gives high completion.", "03-scam-economy")
I(P, "They took his passport on day one", "QUOTE", "Empathy", 8, 9, "safe",
  "An anonymous survivor line in the hook. Losing your documents is everyone's nightmare, so it connects instantly.", "03-scam-economy")
I(P, "Job offer on Telegram? Check these 3 things first", "REDFLAG", "Protection", 9, 10, "safe",
  "Recruitment has moved to Telegram and Facebook. Three quick checks are easy to remember, so the Short gets saved, then shared in group chats.")
I(P, "Rigged online casinos: why you can't win", "EXPLAIN", "Surprise", 8, 8, "safe",
  "Online gambling is widespread among young men in the region. Showing the rigging is both a 'gotcha' and a warning.", "03-scam-economy")
I(P, "Who protects the scam bosses?", "MAP", "Injustice", 8, 8, "care",
  "Follow-the-money stories (armed groups, officials, investors) satisfy anger at the system and draw long comment threads.", "03-scam-economy")
I(P, "A friend is trapped in a scam compound. Do this", "REDFLAG", "Protection", 9, 10, "safe",
  "Families search for exactly this, desperately. Give verified steps (document, contact embassy or IJM-type groups, don't pay brokers). It is saved and forwarded at very high rates.")
I(P, "Fake visa agents in Mae Sot: how the trick works", "CARTOON", "Protection", 8, 9, "safe",
  "Broker fraud costs migrants months of wages. Showing the trick step by step lets viewers spot it in their own lives.", "06-illegal-by-force")
I(P, "The 'work permit' that turned out to be fake", "QUOTE", "Protection", 9, 10, "safe",
  "Human Rights Watch documented fake pink cards. Workers who paid for one urgently want to know how to check theirs.", "06-illegal-by-force")
I(P, "Romance scam scripts: the exact first messages", "PHONE", "Protection", 8, 9, "safe",
  "Seeing the script ('Hi, wrong number…') makes viewers realise they have received it. The 'that happened to me!' reaction drives comments.")
I(P, "Scam workers: victims or criminals?", "MYTH", "Empathy", 7, 8, "care",
  "A debate-friendly question with a nuanced answer (trafficking versus willing work). It provokes comments, and comments rank Shorts.")
I(P, "That crypto 'investment group' is a set", "PHONE", "Protection", 8, 8, "safe",
  "WhatsApp and Telegram groups where every 'member' is a scammer. The reveal is a satisfying twist.")
I(P, "Fake donation pages: spot them in 10 seconds", "REDFLAG", "Protection", 7, 8, "safe",
  "Scammers exploit appeals after disasters and airstrikes. This protects your audience and builds trust in the channel.")
I(P, "Your mother's voice asking for money? It may be AI", "PHONE", "Protection", 8, 9, "safe",
  "Voice-clone scams are rising worldwide. Grounding a global fear in Myanmar's scam networks reaches a broad audience.")
I(P, "'Like videos, earn money': the task-job trap", "PHONE", "Protection", 8, 9, "safe",
  "The Joom-style task scam hits students and job-seekers. It is very common, so recognition is very high.", "03-scam-economy")
I(P, "How a $500 broker fee becomes $5,000 of debt", "COUNT", "Injustice", 8, 9, "safe",
  "A debt counter ticking upward shows debt bondage in one picture. Workers forward it to relatives planning to migrate.")
I(P, "Legal work abroad vs illegal broker: the difference", "EXPLAIN", "Protection", 9, 9, "safe",
  "People want a safe route, not just warnings. A simple comparison between the legal MOU channel and a broker is evergreen utility content.")
I(P, "5 phone settings every activist should switch on", "REDFLAG", "Protection", 8, 10, "safe",
  "Two-factor authentication, disappearing messages, SIM PIN, app locks, backups. It is practical, quick and protects people from transnational repression.", "01-tnr-in-exile")
I(P, "5 things to save before you cross the border", "REDFLAG", "Protection", 8, 10, "safe",
  "Emergency contacts, photos of documents, a family code word, an embassy number, a legal-aid hotline. A checklist people screenshot.")

# ---------------------------------------------------------------- Exile & papers
P = "Exile & papers"
I(P, "Passport, CI or pink card: which one do you need?", "EXPLAIN", "Protection", 10, 10, "safe",
  "The most confusing question in Thailand's Myanmar community. A clear comparison chart becomes the go-to Short people send to newcomers.", "06-illegal-by-force")
I(P, "What is a CI? Explained in 45 seconds", "EXPLAIN", "Curiosity", 9, 9, "safe",
  "The Certificate of Identity decides whether people can work or travel, but few understand who issues it and why it's risky.", "06-illegal-by-force")
I(P, "Why 90% of activists can't get papers", "COUNT", "Injustice", 8, 8, "care",
  "One quotable number from a former police officer turned CDM member. It is a strong hook and is cut straight from Episode 06.", "06-illegal-by-force")
I(P, "Thai wage vs Myanmar wage: the 4x gap", "COUNT", "Surprise", 9, 9, "safe",
  "About $15 a day expected in Thailand against about $3.70 at home. Racing bars explain migration in five seconds, so families argue about it in the comments.", "06-illegal-by-force")
I(P, "A day in the life of a Myanmar worker in Bangkok", "CARTOON", "Empathy", 8, 9, "safe",
  "Relatable routine content (dawn bus, construction site, video call home) earns 'this is me' comments from millions of workers.")
I(P, "Mae Sot: the town where Myanmar lives in exile", "MAP", "Curiosity", 8, 8, "safe",
  "Mae Sot is known to every exile and almost unknown to outsiders. A place-portrait Short serves both groups.", "06-illegal-by-force")
I(P, "Why Myanmar's young people are leaving, in 4 numbers", "COUNT", "Empathy", 9, 9, "safe",
  "Conscription, the economy and education all push young people out. Numbers give the diaspora's own story a frame they share with pride and pain.")
I(P, "Life with a UNHCR card in Malaysia", "CARTOON", "Empathy", 7, 8, "safe",
  "A large Myanmar community lives in Malaysia with a card that is not legal status. This underserved audience will share content that finally speaks to them.")
I(P, "Japan and Korea: the new dream, and the traps", "EXPLAIN", "Protection", 8, 8, "safe",
  "Language-school and worker routes to Japan and Korea are booming among young people. Both the hope and the debt traps are high-interest.")
I(P, "Hundi: how money really gets home", "EXPLAIN", "Curiosity", 9, 9, "safe",
  "Almost every migrant family uses informal transfers. Explain how the system works and its risks (not how to evade rules); it has very wide relevance.")
I(P, "What 'punishment by proxy' means", "WORD", "Injustice", 7, 8, "care",
  "A named concept makes an injustice shareable. Viewers tag friends whose families were targeted.", "06-illegal-by-force")
I(P, "4 ways a regime reaches you abroad", "REDFLAG", "Protection", 8, 8, "care",
  "Transnational repression explained as a list: surveillance, threats, families and documents. It suits exiles from many countries, not just Myanmar.", "01-tnr-in-exile")
I(P, "Students who fled: where they study now", "CARTOON", "Hope", 7, 8, "safe",
  "Online universities and border schools are hope stories, which balance the channel's tone and lift shares among students.")
I(P, "A school running on almost nothing", "COUNT", "Empathy", 7, 8, "safe",
  "Refugee-camp education budgets, counted up, give a concrete picture of what aid cuts mean.", "05-overshadowed-refugees")
I(P, "Ration cuts: what a family eats on this much", "COUNT", "Empathy", 8, 8, "safe",
  "Cuts to food aid are concrete and personal. Showing one plate turns an abstract budget into a meal.", "05-overshadowed-refugees")
I(P, "Why Thailand never signed the Refugee Convention", "MYTH", "Curiosity", 7, 7, "safe",
  "Outsiders assume refugees have legal status everywhere. Correcting that is a 'today I learned' moment.", "06-illegal-by-force")
I(P, "Born in exile: is my child stateless?", "EXPLAIN", "Protection", 8, 9, "safe",
  "Parents abroad worry about birth registration. It is urgent and personal, and they share it with other parents.")
I(P, "Deported: what waits on the other side", "CARTOON", "Empathy", 8, 8, "care",
  "Forced returns lead to conscription or detention. A symbolic cartoon, not violence, gives empathy and urgency.", "06-illegal-by-force")
I(P, "Exiled journalists: how the news still gets out", "CARTOON", "Hope", 7, 8, "safe",
  "Behind-the-scenes media stories attract journalists and media students, who amplify them.")
I(P, "The family left behind: a video call across a war", "CARTOON", "Empathy", 8, 9, "safe",
  "Almost every viewer abroad lives this. A cartoon of a bad-signal call home is quietly devastating and very shareable.")
I(P, "Myanmar's brain drain: doctors, nurses, engineers", "COUNT", "Empathy", 8, 8, "safe",
  "Professionals abroad recognise themselves. The 'who will rebuild?' question invites debate.")
I(P, "5 Thai phrases every new arrival needs", "WORD", "Protection", 8, 10, "safe",
  "Bilingual on-screen text (Thai, Burmese, English) is perfect for this channel's subtitle format. Newcomers save it and long-time workers send it on.")
I(P, "Your employer kept your passport. Is that legal?", "ASK", "Protection", 9, 10, "safe",
  "Document confiscation is common and often unlawful. Check the answer with a legal-aid organisation. It protects workers and spreads through worker groups.")

# ---------------------------------------------------------------- Youth & conscription
P = "Youth & conscription"
I(P, "The conscription law in 60 seconds", "EXPLAIN", "Protection", 10, 9, "care",
  "The 2024 activation reshaped every young family's plans. A clear explainer remains one of the most searched Myanmar topics.")
I(P, "Who can be drafted? The age chart", "COUNT", "Protection", 9, 10, "care",
  "A simple chart of ages, exemptions and women lets families check their own sons and daughters. It is screenshot-friendly.")
I(P, "Why villages are running out of young men", "CARTOON", "Empathy", 8, 8, "care",
  "Flight from the draft is changing villages. Show empty tea shops and mothers waiting, not soldiers.")
I(P, "The price of escaping the draft", "COUNT", "Injustice", 8, 9, "care",
  "Reported bribes and fees make the injustice measurable. Outrage plus numbers drives shares (cite reports).")
I(P, "Can women be drafted? What the law says", "MYTH", "Curiosity", 8, 8, "care",
  "A common confusion. A myth-versus-fact card answers it clearly and invites tagging.")
I(P, "Gen Z vs the generals", "TIMELINE", "Pride", 9, 9, "care",
  "A generation's identity story: protest art, memes, the CDM and resistance. Young viewers share what defines them.")
I(P, "The three-finger salute: where it came from", "EXPLAIN", "Curiosity", 8, 9, "safe",
  "From The Hunger Games to Thai and Myanmar streets. A pop-culture origin is irresistible to global viewers.")
I(P, "8pm pots and pans: the protest that started it all", "THENNOW", "Nostalgia", 8, 9, "safe",
  "The banging of pots in February 2021 is a shared memory. Its sound makes a natural audio hook.")
I(P, "The Milk Tea Alliance in 45 seconds", "MAP", "Belonging", 8, 9, "safe",
  "A regional online movement (Thailand, Hong Kong, Taiwan, Myanmar). Cross-border audiences share alliance content.")
I(P, "5 protest images from 2021, redrawn", "CARTOON", "Pride", 7, 8, "safe",
  "Iconic moments recreated as art avoid copyright and graphic footage while keeping the emotion.")

# ---------------------------------------------------------------- Justice & Rohingya
P = "Justice & Rohingya"
I(P, "Who are the Rohingya? 60 seconds, no myths", "MYTH", "Empathy", 9, 8, "care",
  "The ICJ ruling sends new viewers searching for basics. A respectful, sourced explainer from a Myanmar voice is rare and valuable.")
I(P, "How a small country took on a genocide case", "TIMELINE", "Awe", 9, 9, "care",
  "The Gambia versus Myanmar is a David-and-Goliath story with a 2026 verdict, and underdog arcs are highly shareable.")
I(P, "Cox's Bazar: one of the world's largest refugee camps", "COUNT", "Empathy", 8, 8, "care",
  "Scale numbers (people, area, years) stun global viewers.")
I(P, "The 1982 citizenship law: how a law erased people", "EXPLAIN", "Injustice", 8, 8, "care",
  "The root cause most viewers never heard of. It is an 'aha' explainer that deepens understanding of the ruling.")
I(P, "Genocide vs ethnic cleansing: what's the difference?", "EXPLAIN", "Curiosity", 8, 8, "care",
  "A definitional question spiking after the ruling. It is evergreen for students and debate-heavy in the comments.")
I(P, "After the ruling: what compensation could mean", "EXPLAIN", "Hope", 7, 7, "care",
  "A forward-looking angle few cover. Rohingya and legal audiences will share it.")
I(P, "ICC vs ICJ: two courts, two cases", "EXPLAIN", "Curiosity", 8, 8, "safe",
  "People confuse the two courts. A simple comparison is a reliable search magnet now and evergreen later.")
I(P, "What the UN found about Facebook and hate speech", "EXPLAIN", "Injustice", 8, 9, "care",
  "A tech-accountability angle with global reach. Viewers forward it to friends who work in tech.")

# ---------------------------------------------------------------- History
P = "History"
I(P, "Burma or Myanmar? Which name is right?", "MYTH", "Curiosity", 10, 10, "safe",
  "The most asked question about the country. It is evergreen and endlessly debated, and debate keeps the Short in feeds for years.")
I(P, "The 8888 uprising in 60 seconds", "TIMELINE", "Pride", 9, 9, "care",
  "Post it on 8 August each year. The date itself is the hashtag, and older viewers share it with their children.")
I(P, "The Saffron Revolution: monks against the regime", "TIMELINE", "Awe", 8, 9, "care",
  "Monks marching in 2007 is a striking visual story with strong global recall.")
I(P, "Martyrs' Day: the morning Aung San was killed", "TIMELINE", "Nostalgia", 8, 8, "safe",
  "On 19 July the 10:37 a.m. sirens are a national memory. Post it on the day for a reliable spike.")
I(P, "The Panglong promise: a union of equals", "EXPLAIN", "Pride", 8, 8, "safe",
  "The 1947 agreement underpins today's federal debate. Ethnic communities share their history.")
I(P, "1962: the coup that started everything", "TIMELINE", "Injustice", 8, 8, "safe",
  "Connects 1962 to 2021 in one arc. It reframes current events and gives viewers a 'now I get it' moment.")
I(P, "Why the capital moved overnight to Nay Pyi Taw", "EXPLAIN", "Surprise", 9, 9, "safe",
  "In 2005 a government relocated in secret, reportedly on astrological advice. It is a bizarre, true and highly shareable story.")
I(P, "The 45 and 90 kyat notes: a lucky-number disaster", "EXPLAIN", "Surprise", 9, 10, "safe",
  "The 1987 demonetisation replaced money with notes divisible by 9 and wiped out savings overnight. It is a 'can't be real' fact with strong rewatch value.")
I(P, "Why Myanmar drives on the right in right-hand cars", "MYTH", "Surprise", 9, 10, "safe",
  "The 1970 switch combined with Japanese imports. It is a weird everyday fact that tourists and locals share.")
I(P, "Cyclone Nargis: the storm and the closed doors", "CARTOON", "Empathy", 8, 8, "care",
  "The 2008 disaster, aid blocked, the constitution vote a week later. Strong 'they did what?' energy.")
I(P, "When Burma fed Asia: the rice bowl years", "THENNOW", "Nostalgia", 8, 9, "safe",
  "Once one of the world's top rice exporters. Pride and loss in one cut.")
I(P, "U Thant: the Burmese man who led the UN", "EXPLAIN", "Pride", 8, 9, "safe",
  "A national-pride story most young people don't know. It is shared with 'did you know' captions.")
I(P, "The Spring Revolution: 2021–2026 timeline", "TIMELINE", "Pride", 8, 8, "care",
  "A recap anchor that is easy to update every year. It suits anniversaries and new viewers.", "02-civil-war-explained")
I(P, "1988 vs 2021: same streets, new generation", "THENNOW", "Pride", 8, 9, "care",
  "Parallel images (redrawn) of two uprisings connect generations, and families share them together.")
I(P, "25% of seats for the army: the constitution trick", "COUNT", "Injustice", 9, 8, "safe",
  "One number explains why the army never really left. Clear, quotable and debate-provoking.")
I(P, "Why are there so many armed groups?", "MAP", "Curiosity", 8, 7, "care",
  "The question every foreign viewer asks. An animated map with history beats a list of acronyms.", "02-civil-war-explained")
I(P, "Bagan: 2,000 temples on one plain", "COUNT", "Awe", 8, 9, "safe",
  "A stunning visual with an awe-inspiring number. It is the safest viral format there is, with global travel interest.")

# ---------------------------------------------------------------- Culture & identity
P = "Culture & identity"
I(P, "Thanaka: the 2,000-year-old sunscreen", "EXPLAIN", "Pride", 9, 10, "safe",
  "Global beauty audiences love it and locals share it proudly. Perfectly ad-safe, it is a gateway for new subscribers.")
I(P, "Why Myanmar people have no surnames", "MYTH", "Surprise", 10, 10, "safe",
  "A top foreign curiosity, and locals enjoy explaining it in the comments. Enormous evergreen reach.")
I(P, "Your Burmese name comes from the day you were born", "QUIZ", "Belonging", 10, 10, "safe",
  "Interactive: 'Comment your birth day and we'll tell you your letters.' Comments explode, which ranks the Short.")
I(P, "Mohinga: the breakfast of a nation", "EXPLAIN", "Pride", 8, 9, "safe",
  "Food content is universal. The diaspora gets homesick and shares it.")
I(P, "Tea shops: Myanmar's original social network", "EXPLAIN", "Nostalgia", 8, 9, "safe",
  "A clever framing (tea shop as Facebook) that is relatable and nostalgic for people abroad.")
I(P, "Longyi: why men wear what looks like a skirt", "MYTH", "Surprise", 9, 10, "safe",
  "A classic foreigner question with a pride payoff. It reliably gets 'explain to your foreign friends' shares.")
I(P, "135 ethnic groups? Where that number comes from", "MYTH", "Curiosity", 8, 8, "safe",
  "The number is famous and contested. Explaining it neutrally earns trust from many communities.")
I(P, "Chinlone: the sport where nobody loses", "EXPLAIN", "Surprise", 8, 9, "safe",
  "A sport without opponents: a hook nobody expects. Visual, positive and global.")
I(P, "Lethwei: the martial art with headbutts", "EXPLAIN", "Surprise", 9, 9, "safe",
  "Combat-sports fans are a huge global Shorts audience. Avoid gory clips and use stylised animation.")
I(P, "Thingyan: what the water festival really means", "EXPLAIN", "Nostalgia", 8, 9, "safe",
  "Post it in April. It is a seasonal spike, and people abroad miss it most and share it most.")
I(P, "Why Burmese writing is all circles", "EXPLAIN", "Curiosity", 9, 10, "safe",
  "Palm-leaf writing tore with straight lines. An elegant answer to a question millions have wondered about.")
I(P, "Betel nut: the red smile explained", "EXPLAIN", "Curiosity", 8, 8, "safe",
  "Visually striking and curious. Add the health angle for value without preaching.")
I(P, "How much gold is on Shwedagon?", "COUNT", "Awe", 9, 9, "safe",
  "A jaw-drop number plus a famous landmark. Travel and culture viewers share it widely.")
I(P, "Myanmar's week has 8 days (sort of)", "EXPLAIN", "Surprise", 9, 10, "safe",
  "In astrology Wednesday splits in two. A strange true fact that links to the birth-day naming Short as a series.")
I(P, "Learn 5 Burmese words in 30 seconds", "WORD", "Belonging", 8, 9, "safe",
  "Heritage learners (diaspora kids) and curious foreigners love it, and it works well as a recurring series.")
I(P, "Chin facial tattoos: the last generation", "CARTOON", "Awe", 8, 9, "safe",
  "A disappearing tradition with dignity and mystery. Respectful framing is essential.")
I(P, "The truth behind the 'long-neck' rings", "MYTH", "Curiosity", 9, 9, "safe",
  "A common tourist image with a complicated reality, including Thai tourist villages. Myth-busting earns authority.")
I(P, "Myanmar jade: the best stones, the deadliest mines", "COUNT", "Injustice", 9, 9, "care",
  "Global luxury meets local danger in Hpakant. A two-sided story with strong shareability.")
I(P, "Mogok rubies: what 'pigeon's blood' means", "WORD", "Awe", 8, 8, "safe",
  "Gem enthusiasts are a big niche. The colour name is a perfect hook.")
I(P, "Shiko: why children bow to their parents", "EXPLAIN", "Belonging", 7, 8, "safe",
  "A heartwarming tradition that diaspora parents share with their kids.")
I(P, "5 a.m. in Mandalay: the monks' alms walk", "EXPLAIN", "Awe", 7, 8, "safe",
  "Calm, aesthetic and meditative, it contrasts with the channel's harder topics and widens the audience.")
I(P, "Inle Lake's leg-rowing fishermen", "EXPLAIN", "Awe", 9, 9, "safe",
  "One of Asia's most iconic images. Explaining why they row with their legs is a satisfying answer.")
I(P, "Why generals listen to astrologers", "EXPLAIN", "Surprise", 9, 9, "safe",
  "Ties culture to power (the capital move, lucky numbers). A fascinating, slightly absurd real story.")
I(P, "Myanmar's World Heritage sites", "COUNT", "Pride", 7, 8, "safe",
  "Travel-list content does well and pride shares are high (Bagan, the Pyu cities).")
I(P, "Golden Rock: why it doesn't fall", "EXPLAIN", "Awe", 8, 9, "safe",
  "A physics-plus-legend combination at Kyaiktiyo with an irresistible thumbnail.")
I(P, "Burmese cats all started with one cat", "EXPLAIN", "Surprise", 8, 9, "safe",
  "The breed traces back to one cat, Wong Mau. Cat content is a huge global audience.")
I(P, "Myanmar has over 100 languages", "COUNT", "Awe", 7, 8, "safe",
  "Linguistic diversity surprises foreigners, and minority communities share it with pride.")
I(P, "Things only Myanmar people understand", "QUIZ", "Humour", 9, 10, "safe",
  "Relatable humour (plastic bags of tea, the 'aww' chorus) is the highest-share category among diaspora youth.")
I(P, "Myanmar parents on exam-results day", "CARTOON", "Humour", 9, 10, "safe",
  "Matriculation-results stress is a shared trauma, and funny relatability makes people tag their friends.")

# ---------------------------------------------------------------- Daily life & economy
P = "Daily life & economy"
I(P, "What 10,000 kyat bought in 2020 vs now", "THENNOW", "Surprise", 10, 10, "safe",
  "Inflation made visible in a shopping basket. Everyone has an opinion, so it is the strongest comment driver in this list.")
I(P, "Living with 4 hours of electricity a day", "CARTOON", "Empathy", 9, 10, "safe",
  "Power cuts shape every day (generators, charging schedules). Viewers inside and outside Myanmar recognise it instantly.")
I(P, "Why everyone in Myanmar buys gold", "EXPLAIN", "Curiosity", 9, 9, "safe",
  "Gold as a safe haven is a cultural and economic habit that is practical and relatable.")
I(P, "Two exchange rates: official vs real", "COUNT", "Injustice", 9, 9, "safe",
  "A gap that explains shortages and the black market. Bars racing apart make a sharp visual.")
I(P, "Cooking oil: the kitchen inflation index", "COUNT", "Empathy", 8, 9, "safe",
  "Prices people track at the market. Concrete, local and relatable.")
I(P, "Why the petrol keeps running out", "EXPLAIN", "Curiosity", 8, 9, "safe",
  "Fuel queues are a daily frustration, and explaining the cause (dollars, imports, sanctions) satisfies.")
I(P, "Selling on TikTok: Myanmar's new hustle", "CARTOON", "Hope", 7, 8, "safe",
  "Young sellers use social commerce to survive. It is aspirational and positive.")
I(P, "Remittances: the money keeping families alive", "COUNT", "Empathy", 8, 8, "safe",
  "Workers feel seen: their money is the economy. It has pride and pressure in one number.")
I(P, "Rice prices and the war", "COUNT", "Empathy", 7, 8, "safe",
  "Rice is life. Tracking its price explains the war's reach into every kitchen.")
I(P, "Internet shutdowns: which towns are offline", "MAP", "Injustice", 8, 9, "care",
  "A map of blackouts is visual, informative and shared by digital-rights groups.")
I(P, "Your SIM card registration and what it reveals", "EXPLAIN", "Protection", 8, 9, "safe",
  "Surveillance via SIM data affects everyone with a phone. It is protective and practical.", "01-tnr-in-exile")
I(P, "Why VPNs became risky in Myanmar", "EXPLAIN", "Protection", 8, 9, "safe",
  "VPN restrictions and phone checks make this widely relevant. Explain the risk landscape, not evasion how-tos.")
I(P, "Teachers who walked out: where are they now?", "CARTOON", "Hope", 7, 8, "safe",
  "A follow-up on the CDM shows people still teaching online or in camps, and gives a hopeful payoff.")
I(P, "Hospitals without doctors", "COUNT", "Empathy", 7, 8, "care",
  "The collapse of healthcare in numbers is a powerful and sourceable story.", "04-sagaing-voices")
I(P, "Village schools in the forest", "CARTOON", "Hope", 7, 9, "safe",
  "Learning under trees and in bamboo huts is hopeful and visual, and educators share it.", "04-sagaing-voices")
I(P, "How solar panels beat the blackouts", "EXPLAIN", "Hope", 8, 9, "safe",
  "Ingenuity under pressure: solar is now everywhere. A positive and practical story.")
I(P, "Why nobody trusts the banks", "EXPLAIN", "Curiosity", 8, 8, "safe",
  "Withdrawal limits and queues after 2021. People nod along and comment their own stories.")
I(P, "Who makes your clothes? Myanmar's garment workers", "CARTOON", "Empathy", 7, 8, "safe",
  "Global brands link to local lives, which makes a far-away story personal for Western viewers.")
I(P, "Myanmar became the world's top opium producer", "COUNT", "Surprise", 9, 8, "care",
  "The 2023 UNODC finding stunned outsiders. A war-economy explanation keeps it educational.")

# ---------------------------------------------------------------- Geopolitics
P = "Geopolitics"
I(P, "Who controls what: Myanmar on one map", "MAP", "Curiosity", 9, 9, "care",
  "The most-requested visual about the war. Update it regularly with cited sources so it becomes your signature Short.", "02-civil-war-explained")
I(P, "Why China needs Myanmar: the pipeline to the sea", "MAP", "Curiosity", 8, 8, "care",
  "Kyaukphyu, the pipelines and the Bay of Bengal. 'It's all about geography' reveals are satisfying.")
I(P, "Russia's jets in Myanmar's sky", "EXPLAIN", "Injustice", 8, 8, "care",
  "Arms supply links Myanmar to the Ukraine war audience and broadens reach.")
I(P, "Do sanctions work? The Myanmar test", "MYTH", "Curiosity", 7, 7, "safe",
  "A policy debate with real stakes that attracts informed commenters.")
I(P, "Who sells weapons to Myanmar?", "MAP", "Injustice", 8, 8, "care",
  "UN rapporteur findings, mapped as arrows. Accountability content that activists share.")

# ---------------------------------------------------------------- Resilience & hope
P = "Resilience & hope"
I(P, "Women at the front of the Spring Revolution", "TIMELINE", "Pride", 8, 9, "safe",
  "Women's leadership (strikes, the htamein protest lines) is a powerful, shareable identity story, ideal for 8 March.")
I(P, "The nurse who runs a jungle clinic", "CARTOON", "Hope", 8, 9, "safe",
  "Hero stories travel. Tell it anonymously and label composites clearly.", "04-sagaing-voices")
I(P, "Silent strike: the day a whole country stayed home", "THENNOW", "Pride", 8, 9, "safe",
  "Empty-street images are eerie and powerful. A non-violent protest makes an ad-safe pride story.")
I(P, "Flower strikes: protest with flowers", "EXPLAIN", "Hope", 7, 9, "safe",
  "Beautiful, non-violent and creative. Highly shareable, especially on Instagram and Facebook.")
I(P, "The volunteers who dug through the earthquake", "CARTOON", "Hope", 8, 9, "safe",
  "Community rescue after March 2025 is a hope story with strong local pride.")
I(P, "The charity that buries the poor for free", "EXPLAIN", "Hope", 8, 9, "safe",
  "The Free Funeral Services Society is a beloved institution. Moral-hero stories are shared across generations.")
I(P, "A teacher, a whiteboard, a tree", "CARTOON", "Hope", 7, 9, "safe",
  "A minimal, iconic image of education continuing. Teachers worldwide share it.", "04-sagaing-voices")
I(P, "The footballer who wouldn't sing the anthem", "QUOTE", "Pride", 9, 9, "safe",
  "Pyae Lyan Aung's three-finger salute in Japan in 2021 and his refugee status. Sports fans plus a pride story.")
I(P, "The beauty queen's speech that went viral", "QUOTE", "Pride", 9, 9, "safe",
  "Han Lay's 2021 Miss Grand speech in Bangkok. Pageant fandom is huge in Myanmar and Thailand, so it gets enormous shares.")
I(P, "A protest song with a borrowed melody", "EXPLAIN", "Surprise", 9, 9, "safe",
  "'Kabar Ma Kyay Bu' uses the melody of 'Dust in the Wind'. The surprise origin delights both global and local viewers (avoid playing copyrighted audio).")
I(P, "Exile musicians: songs from across the border", "CARTOON", "Hope", 7, 8, "safe",
  "Art in exile resonates with diaspora youth, and a collaboration with an artist can double reach.")
I(P, "Community kitchens on the border", "CARTOON", "Hope", 7, 8, "safe",
  "Mutual aid stories inspire donors and volunteers. Pair them with verified donation links only.")

# ---------------------------------------------------------------- Interactive & myth-busting
P = "Interactive & myths"
I(P, "3 myths foreigners believe about Myanmar", "MYTH", "Pride", 9, 9, "safe",
  "Locals love correcting outsiders and outsiders love learning, so both sides comment. A great series opener.")
I(P, "Is Myanmar safe to visit? An honest answer", "EXPLAIN", "Protection", 9, 8, "safe",
  "High travel-search demand. A balanced, sourced answer builds trust (point to official travel advisories).")
I(P, "Myanmar vs Thailand in 5 numbers", "COUNT", "Surprise", 9, 9, "safe",
  "Neighbour comparisons are a proven viral genre. Wages, prices, internet and life expectancy all spark debate.")
I(P, "Guess the price: Yangon edition", "QUIZ", "Curiosity", 8, 9, "safe",
  "The pause before the reveal drives replays and comments full of guesses.")
I(P, "True or false: Myanmar was never colonised", "QUIZ", "Curiosity", 7, 8, "safe",
  "A surprising number of people get it wrong, and the reveal teaches colonial history.")
I(P, "'Freedom' in Burmese, and the story behind the word", "WORD", "Pride", 7, 8, "safe",
  "A single-word story with emotional depth that suits the bilingual format.")
I(P, "Anade: the Burmese feeling English has no word for", "WORD", "Belonging", 10, 10, "safe",
  "'Untranslatable word' content goes viral globally, and Burmese people tag friends saying 'this is so us'. Top-tier shareability.")
I(P, "Viewer asks: can I go back if I left after the coup?", "ASK", "Protection", 9, 9, "care",
  "The question every exile carries. Answering it on screen rewards commenters and serves a huge need. Keep it general, not legal advice.")
I(P, "Viewer asks: is my Myanmar degree valid abroad?", "ASK", "Protection", 8, 9, "safe",
  "Students and professionals abroad ask this constantly. It is practical, saved and shared.")
I(P, "Fact-check: a viral claim about the war", "MYTH", "Injustice", 8, 8, "care",
  "A recurring fact-check series builds credibility and catches people sharing rumours. Pick claims with clear evidence.")
I(P, "AI or real? Spot the fake war video", "QUIZ", "Protection", 8, 9, "safe",
  "AI fakes are everywhere in 2026. Media-literacy quizzes are interactive, protective and very shareable.")
I(P, "Check a Myanmar rumour in 3 steps", "REDFLAG", "Protection", 8, 10, "safe",
  "Rumours spread fast in Myanmar Facebook groups. A simple method protects families and positions the channel as trustworthy.")
I(P, "Myanmar's 14 states and regions in 1 minute", "MAP", "Curiosity", 8, 8, "safe",
  "A geography basics Short with very long-tail search traffic, useful for students and new viewers.")
I(P, "Where are you watching from? (map pin)", "QUIZ", "Belonging", 7, 9, "safe",
  "A community-building Short: 'Comment your city' then a follow-up showing the diaspora map. It drives comments now and loyalty later.")

# ---------------------------------------------------------------- more high-value ideas
P = "Scams & safety"
I(P, "The scam that targets migrant workers' families", "PHONE", "Protection", 8, 10, "safe",
  "'Your son was arrested, send bail money' calls target parents at home. Workers send it to their parents.")
P = "Exile & papers"
I(P, "How long does a passport take now? Real timelines", "COUNT", "Protection", 9, 9, "safe",
  "Waiting time is the anxiety. Crowd-sourced, verified timelines answer a question every applicant has.", "06-illegal-by-force")
I(P, "MOU work in Thailand: the steps in 60 seconds", "TIMELINE", "Protection", 9, 9, "safe",
  "The legal migration route is complex. A step-by-step sprint is pure utility and gets saved for later.")
I(P, "Myanmar in Thailand: 4.1 million people, 41 dots", "COUNT", "Awe", 8, 8, "safe",
  "The dot-grid visual from Episode 06 works well as a standalone Short, and scale stuns viewers.", "06-illegal-by-force")
P = "Youth & conscription"
P = "Culture & identity"
I(P, "Burmese tea leaf salad: why you eat tea", "EXPLAIN", "Surprise", 8, 9, "safe",
  "Lahpet surprises food lovers ('you eat tea leaves?'). It is food-plus-culture content with global reach.")
I(P, "The Myanmar 'aww' sound decoded", "WORD", "Humour", 8, 10, "safe",
  "Everyday sounds and phrases with hilarious explanations. Pure belonging humour.")
P = "History"
I(P, "The day Myanmar switched sides of the road", "TIMELINE", "Surprise", 8, 9, "safe",
  "Pairs with the right-hand-drive Short as a two-part series. Weird history keeps viewers bingeing.")
P = "Daily life & economy"
I(P, "A Myanmar street-food tour on 5,000 kyat", "COUNT", "Nostalgia", 8, 9, "safe",
  "A budget food challenge with prices counting down. Fun, nostalgic and ad-safe.")
P = "Resilience & hope"
I(P, "One good thing that happened in Myanmar this month", "EXPLAIN", "Hope", 8, 9, "safe",
  "A monthly hope roundup balances the channel's tone, and positive news shares well when people are exhausted.")
I(P, "Ordinary heroes: the motorbike taxi ambulance", "CARTOON", "Hope", 7, 9, "safe",
  "Small-scale heroism in communities is relatable and uplifting. Anonymise people and places.")
P = "Interactive & myths"
I(P, "Burmese or Thai? Guess the word", "QUIZ", "Humour", 8, 9, "safe",
  "A playful language quiz for both Thai and Burmese audiences that drives comments and duets.")
I(P, "How Myanmar people say 'I love you' (they don't)", "WORD", "Humour", 9, 10, "safe",
  "Love is shown through food and worry, not words. Funny, warm and globally relatable 'family culture' content.")
I(P, "One map, one minute: where the Myanmar diaspora lives", "MAP", "Belonging", 8, 9, "safe",
  "Thailand, Malaysia, Singapore, Japan, the US and beyond. Viewers find their own city and share it.")
I(P, "Myanmar vs Malaysia: where do workers earn more?", "COUNT", "Curiosity", 8, 9, "safe",
  "A comparison that potential migrants actively search for, with debate in the comments.")
P = "News explained"
I(P, "Myanmar in 2026: the year in 60 seconds", "TIMELINE", "Curiosity", 9, 9, "care",
  "Post it in late December. Year-in-review Shorts spike at the end of the year: presidency, ICJ ruling, airstrikes and the scam crackdown.")
I(P, "What the new 'civilian' government actually controls", "MAP", "Curiosity", 8, 8, "care",
  "After the 2026 transition people ask whether anything changed. A map compares claims with reality.")
I(P, "Myanmar refugees after US aid cuts: what changed", "COUNT", "Empathy", 8, 8, "safe",
  "Funding cuts hit camps and clinics. A numbers-driven follow-up to Episode 05.", "05-overshadowed-refugees")
I(P, "The scam crackdown: is it real this time?", "MYTH", "Curiosity", 8, 8, "care",
  "Viewers are sceptical of announced crackdowns. Evidence-based answers build authority.", "03-scam-economy")
I(P, "Sagaing: the region at the centre of everything", "MAP", "Empathy", 8, 8, "care",
  "Sagaing is central to the resistance, the earthquake and the airstrikes. A place-focused Short links several episodes.", "04-sagaing-voices")
I(P, "Why Myanmar's war gets less attention than others", "EXPLAIN", "Injustice", 9, 9, "care",
  "The 'forgotten war' framing triggers the urge to share so others notice. Proven on this channel with 'Overshadowed'.", "05-overshadowed-refugees")
I(P, "Myanmar's 2026 in one word, chosen by viewers", "ASK", "Belonging", 7, 9, "safe",
  "A community poll Short followed by a reveal. Two posts from one idea, with high comment counts.")
I(P, "How to help Myanmar from abroad (safely)", "REDFLAG", "Hope", 8, 9, "safe",
  "Viewers want to act. Verified ways to help (donate safely, amplify, volunteer) turn outrage into action and shares.")
I(P, "The CDM, five years on: what they gave up", "COUNT", "Pride", 7, 8, "care",
  "Salaries, pensions and careers lost, counted up. It honours participants, who share it widely.", "06-illegal-by-force")
I(P, "A message to the world from Myanmar's youth", "QUOTE", "Hope", 8, 9, "safe",
  "Real anonymous quotes from young people (collected safely) in their own words. Emotional and highly shareable.")


def build():
    ranked = sorted(IDEAS, key=lambda d: (-(0.55 * d["demand"] + 0.45 * d["share"]), d["ads"] != "safe", -d["share"]))
    for i, d in enumerate(ranked, 1):
        d["rank"] = i
        d["score"] = round(0.55 * d["demand"] + 0.45 * d["share"], 2)
    return ranked


if __name__ == "__main__":
    here = Path(__file__).parent
    ranked = build()
    assert len(ranked) == 200, len(ranked)
    hooks = [d["hook"] for d in ranked]
    assert len(set(hooks)) == 200, "duplicate hooks"
    (here / "ideas.json").write_text(json.dumps({"formats": {k: {"name": v[0], "how": v[1]} for k, v in FORMATS.items()},
                                                  "triggers": TRIGGERS, "ideas": ranked}, ensure_ascii=False, indent=0))
    lines = ["# 200 YouTube Shorts ideas, ranked", "",
             "Scores are editorial estimates (1–10), not platform data. Rank = 0.55 × demand + 0.45 × shareability.",
             "Ads: **safe** = advertiser-friendly; **care** = conflict or news topic, keep it non-graphic and educational.", "",
             "| # | Hook | Pillar | Format | Trigger | Demand | Share | Ads | Why it captures attention |",
             "|---|------|--------|--------|---------|--------|-------|-----|---------------------------|"]
    for d in ranked:
        ep = f" *(from Ep {d['ep'][:2]})*" if d["ep"] else ""
        lines.append(f"| {d['rank']} | {d['hook']}{ep} | {d['pillar']} | {FORMATS[d['format']][0]} | {d['trigger']} | "
                     f"{d['demand']} | {d['share']} | {d['ads']} | {d['why']} |")
    (here / "SHORTS-IDEAS.md").write_text("\n".join(lines) + "\n")
    from collections import Counter
    print(len(ranked), Counter(d["pillar"] for d in ranked))
    print(Counter(d["format"] for d in ranked))
