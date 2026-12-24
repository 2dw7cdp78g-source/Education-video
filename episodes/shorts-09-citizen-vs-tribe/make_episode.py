"""Shorts 09: citizen vs original tribe (indigenous peoples), in general, worldwide. One Short, 2D stick-figure cartoon.

Compares what citizenship and recognition as an original tribe / indigenous people give: rights, opportunities,
protection, privileges, then the weaknesses of each, and asks viewers for their opinion. Sources: RESEARCH.md.
Build with:  python3 pipeline/build.py episodes/shorts-09-citizen-vs-tribe --only shorts
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
G = 1140   # ground line (y px); subtitles sit below it

BLUE, GREEN, RED, GOLD, PURPLE, GREY = "#3b7de0", "#20a982", "#ef4b5a", "#ffb21e", "#8a5cd6", "#9aa3ad"
TRIBE_COLS = ["#20a982", "#f08a24", "#ef4b5a", "#8a5cd6", "#ffb21e"]


def M(x, at, pose="stand", c=BLUE, acc=("tie",), y=G, s=1.0, **kw):
    return dict(k="man", x=x, y=y, at=at, pose=pose, c=c, acc=list(acc), s=s, **kw)


def P(k, x, y, at, s=1.0, **kw):
    return dict(k=k, x=x, y=y, at=at, s=s, **kw)


def T(x, y, at, text, fs=60, **kw):
    return dict(k="text", x=x, y=y, at=at, text=text, fs=fs, **kw)


def B(x, y, at, text, my=None, **kw):
    d = dict(k="bubble", x=x, y=y, at=at, text=text, **kw)
    if my:
        d["my"] = my
    return d


def CH(x, y, at, text, my=None, c=GOLD, s=1.0, **kw):
    d = dict(k="chip", x=x, y=y, at=at, text=text, c=c, s=s, **kw)
    if my:
        d["my"] = my
    return d


def CROWD(x, at, n=3, s=0.8, acc=("sash",), cols=TRIBE_COLS, pose="stand", y=G, **kw):
    return dict(k="crowd", x=x, y=y, at=at, count=n, s=s, acc=list(acc), cols=cols, pose=pose, **kw)


SPLIT = {"left": "Citizen", "left_my": "နိုင်ငံသား", "right": "Original tribe", "right_my": "ဌာနေ လူမျိုးစု"}


K = 1.12 / 1.16   # item times were set for voice speed 1.12; the voice now runs at 1.16


def sc(en, my, title, title_my, items, sp=None, **kw):
    for it in items:
        for key in ("at", "out"):
            if isinstance(it.get(key), (int, float)):
                it[key] = round(it[key] * K, 2)
    line = {"en": en, "my": " ".join(my.replace("|", " ").split())}
    if "|" in my:
        line["my_split"] = my   # subtitle phrases, broken by hand at "|" so no term is cut in two
    if sp:
        line["say"] = sp
    d = {"type": "stick", "title": title, "title_my": title_my, "items": items, "lines": [line]}
    d.update(kw)
    return d


S = [
    # 1. hook
    sc("Many countries recognise people in two ways: as citizens, and as original tribes, or indigenous peoples. What's the difference?",
       "နိုင်ငံ အများစုက လူတွေကို | နိုင်ငံသားနဲ့ မူလ ဌာနေ လူမျိုးစု ဆိုပြီး | နှစ်မျိုး အသိအမှတ်ပြုပါတယ်။ | ဘာကွာလဲ။",
       "Citizen or *tribe*?", "နိုင်ငံသားလား၊ ဌာနေ လူမျိုးစုလား", sky="sky", ground=G, items=[
           P("sun", 940, 600, 0, .7), dict(P("cloud", 170, 560, 0, .7), loop="float", loop_d=4),
           P("hill", 760, G, 0, 1.0, z=2), P("tree", 975, G, .3, .9, z=3),
           M(220, .8, "hold", BLUE, ("tie",), s=.85, holds="passport"),
           B(250, 760, 4.6, "Citizen", "နိုင်ငံသား", fs=56),
           CROWD(700, 2.6, n=3, s=.7),
           B(720, 820, 6.0, "Original *tribe*", "ဌာနေ လူမျိုးစု", fs=56, tail="left"),
           dict(P("mark", 520, 560, 7.3, .7, m="q"), loop="pulse", loop_d=1.2),
       ]),
    # 2. what is a citizen
    sc("Citizenship is a bond between one person and a state. You get it by birth, through your parents, or by naturalising later.",
       "နိုင်ငံသားဖြစ်မှုဆိုတာ | လူတစ်ယောက်နဲ့ နိုင်ငံကြား | ဆက်နွယ်မှုပါ။ | မွေးဖွားခြင်း၊ မိဘ၊ | ဒါမှမဟုတ် နောက်မှ ခံယူခြင်းနဲ့ | ရပါတယ်။",
       "What is a *citizen*?", "နိုင်ငံသား ဆိုတာ", ground=G, items=[
           M(200, .3, "wave", BLUE, ("tie",), s=.95),
           P("capitol", 790, G, .8, 1.0), P("flag", 790, 805, 1.3, .5, c=BLUE),
           dict(P("chain", 470, 960, 2.0, .6), loop="pulse", loop_d=1.4),
           CH(190, 600, 5.0, "Birth", "မွေးဖွားခြင်း", s=.85),
           CH(540, 600, 6.0, "Parents", "မိဘ", c="#9fd3ff", s=.85),
           CH(890, 600, 6.8, "Naturalise", "ခံယူခြင်း", c="#bfe3a5", s=.85),
           P("passport", 370, 830, 7.2, .4, **{"in": "drop"}),
       ]),
    # 3. what is an original tribe
    sc("Tribal recognition is about a whole people: a group the state accepts as the first people of a land, with its own language and customs.",
       "ဌာနေ လူမျိုးစု | အသိအမှတ်ပြုမှုကတော့ | ကိုယ်ပိုင် ဘာသာစကား၊ ဓလေ့နဲ့ | ဒီမြေရဲ့ ပထမဆုံး လူတွေ အဖြစ် | နိုင်ငံက လက်ခံထားတဲ့ | လူမျိုးစု တစ်ခုလုံးအတွက်ပါ။",
       "What is an *original tribe*?", "ဌာနေ လူမျိုးစု ဆိုတာ", sky="dusk", ground=G, title_size=88, items=[
           P("hill", 540, G, 0, 1.25, z=2, c="#cfe9b5"), P("tree", 950, G, .4, .85, z=3),
           CROWD(500, 1.0, n=5, s=.6, acc=("sash", "band")),
           P("drum", 100, G, 2.4, .5, z=30),
           B(540, 850, 4.6, "The *first people* of a land", "ဒီမြေရဲ့ ပထမဆုံး လူတွေ", fs=48, w=640),
           T(790, 560, 7.1, "own *language*", 60), P("book", 930, 660, 7.2, .4, c="#ffd166"),
           T(260, 560, 7.6, "own *customs*", 60),
       ]),
    # 4. rights
    sc("Rights. Citizens get individual rights: to vote, hold a passport, work, and be equal before the law. Recognised tribes add group rights to their land, language and culture.",
       "အခွင့်အရေး။ | နိုင်ငံသားက မဲပေးခွင့်၊ | နိုင်ငံကူးလက်မှတ်၊ | အလုပ်နဲ့ ဥပဒေရှေ့ တန်းတူမှု စတဲ့ | တစ်ဦးချင်း အခွင့်အရေး ရပါတယ်။ | ဌာနေ လူမျိုးစုက | မြေ၊ ဘာသာစကား၊ | ယဉ်ကျေးမှုအပေါ် | အုပ်စု အခွင့်အရေး ထပ်ရပါတယ်။",
       "*Rights*", "အခွင့်အရေး", tag="1 / 4", split=SPLIT, ground=G, split_h=667, items=[
           M(130, .6, "cheer", BLUE, ("tie",), s=.72),
           P("ballot", 110, 765, 2.5, .42), T(110, 835, 2.7, "vote", 44),
           P("passport", 265, 765, 3.3, .38), T(265, 835, 3.5, "passport", 44),
           P("coin", 415, 765, 3.6, .45, text="$"), T(415, 835, 3.8, "work", 44),
           P("scales", 390, G, 5.2, .5), T(390, 1000, 5.4, "equal", 44),
           CROWD(810, 5.8, n=3, s=.55),
           P("house", 655, 765, 8.3, .42, c=GREEN), T(655, 835, 8.5, "land", 44),
           P("book", 815, 765, 8.9, .45, c="#ffd166"), T(815, 835, 9.1, "language", 44),
           P("drum", 965, 765, 9.5, .45), T(965, 835, 9.7, "culture", 44),
       ]),
    # 5. opportunities
    sc("Opportunities. Citizens can study, work for the government and run for office. Some countries add more for tribes. India reserves university places, jobs and seats in parliament for Scheduled Tribes.",
       "အခွင့်အလမ်း။ | နိုင်ငံသားက ပညာသင်၊ | အစိုးရ အလုပ်လုပ်၊ | ရွေးကောက်ပွဲ ဝင်နိုင်ပါတယ်။ | တချို့ နိုင်ငံက | ဌာနေ လူမျိုးစုတွေကို ပိုပေးပါတယ်။ | အိန္ဒိယက | စာရင်းဝင် လူမျိုးစုတွေအတွက် | တက္ကသိုလ်၊ အလုပ်နဲ့ | လွှတ်တော် နေရာတွေ | သီးသန့် ချန်ပေးပါတယ်။",
       "*Opportunities*", "အခွင့်အလမ်း", tag="2 / 4", split=SPLIT, ground=G, split_h=667, title_size=92, items=[
           M(120, .5, "point", BLUE, ("tie",), s=.72),
           P("school", 120, 765, 1.8, .42), T(120, 835, 2.0, "study", 44),
           P("capitol", 330, 765, 2.8, .36), T(330, 835, 3.0, "state jobs", 44),
           dict(k="sign", x=400, y=G, at=4.4, s=.85, text="Vote *me!*", fs=46),
           CH(810, 705, 7.0, "India", "အိန္ဒိယ", c="#ffd166", s=.75),
           P("seat", 810, 905, 7.6, .45, text="RESERVED", fs=22),
           T(810, 965, 8.6, "+ university places", 46), T(810, 1025, 9.4, "+ jobs", 46), T(810, 1080, 10.2, "+ seats in parliament", 46),
       ]),
    # 6. protection
    sc("Protection. A state must protect its citizens. For indigenous peoples, a 2007 UN declaration adds free, prior and informed consent before projects touch their land.",
       "အကာအကွယ်။ | နိုင်ငံက မိမိ နိုင်ငံသားကို | ကာကွယ်ရပါတယ်။ | ဌာနေ လူမျိုးစုအတွက်တော့ | ၂၀၀၇ ကုလ ကြေညာစာတမ်းက | သူတို့ မြေပေါ် စီမံကိန်း မလုပ်ခင် | လွတ်လပ်စွာ၊ ကြိုတင် အသိပေးပြီး | သဘောတူညီချက် ယူရမယ် | ဆိုပါတယ်။",
       "*Protection*", "အကာအကွယ်", tag="3 / 4", split=SPLIT, ground=G, split_h=667,
       sp="Protection. A state must protect its citizens. For indigenous peoples, a two thousand seven U.N. declaration adds free, prior and informed consent before projects touch their land.",
       items=[
           P("shield", 270, G - 10, 1.4, .95, c="#9fd3ff", z=5), M(270, .4, "stand", BLUE, ("tie",), s=.8, z=20),
           T(270, 760, 1.8, "protected", 50),
           P("scroll", 690, 800, 5.0, .38, text="UN", sub="2007"), T(690, 860, 5.3, "UN 2007", 40),
           M(660, 6.0, "hold", GREEN, ("sash", "band"), s=.62),
           dict(k="sign", x=860, y=G, at=7.6, s=.8, text="Ask *us* first", fs=40),
           dict(P("dozer", 1200, G, 8.6, .38, to=[1010, G], dur=1.6), z=5),
           P("mark", 1000, 930, 10.0, .32, m="no"),
       ]),
    # 7. privileges
    sc("Privileges. In New Zealand, Māori voters can elect their own members of parliament, in seven special seats. Norway has had a Sámi Parliament since 1989.",
       "အထူး အခွင့်အရေး။ | နယူးဇီလန်မှာ မာအိုရီ မဲဆန္ဒရှင်တွေက | သီးသန့် နေရာ ခုနစ်နေရာမှာ | ကိုယ်ပိုင် ကိုယ်စားလှယ် | ရွေးနိုင်ပါတယ်။ | နော်ဝေမှာ ၁၉၈၉ ကတည်းက | ဆာမီ လွှတ်တော် ရှိပါတယ်။",
       "*Privileges*", "အထူး အခွင့်အရေး", tag="4 / 4", ground=G,
       sp="Privileges. In New Zealand, Maori voters can elect their own members of parliament, in seven special seats. Norway has had a Sahmi Parliament since nineteen eighty-nine.",
       items=[
           CH(290, 590, 1.0, "New Zealand", "နယူးဇီလန်", c="#9fd3ff", s=.85),
           P("capitol", 290, 880, 1.8, .72),
           *[P("seat", 80 + i * 70, G, 6.0 + i * .15, .2, text="", c=RED) for i in range(7)],
           T(290, 1030, 7.0, "7 Māori *seats*", 54),
           CH(800, 590, 7.6, "Norway", "နော်ဝေ", c="#ffd166", s=.85),
           P("capitol", 800, 880, 8.0, .72),
           T(800, 970, 8.6, "Sámi *Parliament*", 54), T(800, 1045, 9.4, "since 1989", 50),
       ]),
    # 8. weaknesses of tribal recognition
    sc("But tribal recognition has weaknesses. In practice, the state often decides who counts; groups left out get nothing. The UN declaration is not legally binding. Land claims can clash with other citizens. And indigenous peoples remain among the poorest of the poor.",
       "ဒါပေမဲ့ ဌာနေ လူမျိုးစု | အသိအမှတ်ပြုမှုမှာ | အားနည်းချက် ရှိပါတယ်။ | လက်တွေ့မှာ ဘယ်သူ ပါမလဲ | နိုင်ငံက ဆုံးဖြတ်ပြီး | မပါတဲ့ အုပ်စု ဘာမှ မရပါဘူး။ | ကုလ ကြေညာစာတမ်းက | ဥပဒေအရ မဖြစ်မနေ | လိုက်နာရတာ မဟုတ်ပါဘူး။ | မြေ တောင်းဆိုမှုက | တခြား နိုင်ငံသားတွေနဲ့ | ပဋိပက္ခ ဖြစ်နိုင်ပါတယ်။ | ဌာနေ လူမျိုးစုတွေဟာ အခုထိ | အဆင်းရဲဆုံးတွေထဲမှာ ပါနေဆဲပါ။",
       "*Weaknesses*", "အားနည်းချက်", tag="Challenges", ground=G,
       sp="But tribal recognition has weaknesses. In practice, the state often decides who counts; groups left out get nothing. The U.N. declaration is not legally binding. Land claims can clash with other citizens. And indigenous peoples remain among the poorest of the poor.",
       items=[
           M(170, 2.6, "point", RED, ("tie",), s=.8, out=7.6), T(170, 700, 3.0, "the state decides", 48, out=7.6),
           CROWD(580, 3.2, n=3, s=.5, out=7.6), dict(P("mark", 580, 910, 4.2, .35, m="yes"), out=7.6),
           M(930, 4.8, "sad", GREY, ("sash",), s=.55, out=7.6), dict(P("mark", 930, 890, 5.4, .3, m="no"), out=7.6),
           P("scroll", 540, G, 7.7, .5, text="UN", sub="2007", out=9.9), T(540, 760, 8.0, "not legally *binding*", 78, out=9.9),
           P("house", 790, G, 10.0, .5, c=GREEN, out=12.6),
           M(600, 10.2, "point", GREEN, ("sash",), s=.6, out=12.6), M(980, 10.4, "point", BLUE, ("tie",), s=.6, flip=True, out=12.6),
           B(580, 860, 10.8, "*Ours!*", fs=46, out=12.6), B(990, 860, 11.1, "*Ours!*", fs=46, tail="left", out=12.6),
           T(540, 690, 10.3, "land *clash*", 72, out=12.6),
           CROWD(540, 12.8, n=4, s=.68, pose="sad"), T(540, 760, 13.8, "among the *poorest*", 80),
       ]),
    # 9. limits of citizenship alone
    sc("Citizenship alone has limits too. Treating everyone the same can let a small culture fade away. And without citizenship, a person is stateless, with few legal protections.",
       "နိုင်ငံသားဖြစ်မှု တစ်ခုတည်းမှာလည်း | ကန့်သတ်ချက် ရှိပါတယ်။ | လူတိုင်းကို အတူတူ ဆက်ဆံရင် | လူနည်းစု ယဉ်ကျေးမှု | ပျောက်သွားနိုင်ပါတယ်။ | နိုင်ငံသား မဖြစ်ရင်တော့ | နိုင်ငံမဲ့ ဖြစ်ပြီး | ဥပဒေ အကာအကွယ် နည်းပါတယ်။",
       "Citizenship has *limits*", "နိုင်ငံသားဖြစ်မှုရဲ့ ကန့်သတ်ချက်", title_size=86, ground=G, items=[
           CROWD(380, 1.2, n=5, s=.55, acc=("tie",), cols=[GREY], out=6.8), T(380, 830, 1.8, "all the same", 52, out=6.8),
           dict(k="fade", x=880, y=G, at=1.8, s=.65, c="#f08a24", acc=["sash", "band"], fade_at=2.4, out=6.8),
           T(880, 800, 4.6, "fading...", 60, c=RED, out=6.8),
           M(400, 7.0, "sad", GREY, ("tie",), s=.85),
           P("passport", 790, 930, 7.6, .45), P("mark", 850, 870, 8.1, .32, m="no"),
           T(540, 700, 8.6, "*stateless*", 104),
       ]),
    # 10. summary
    sc("In short: citizenship protects you as a person. Tribal recognition protects you as a people.",
       "အတိုချုပ်ရရင် | နိုင်ငံသားဖြစ်မှုက သင့်ကို | လူတစ်ယောက် အနေနဲ့ | ကာကွယ်ပါတယ်။ | ဌာနေ အသိအမှတ်ပြုမှုက သင့်ကို | လူမျိုး တစ်မျိုး အနေနဲ့ | ကာကွယ်ပါတယ်။",
       "In *short*", "အတိုချုပ်", split=SPLIT, ground=G, split_h=667, items=[
           P("shield", 270, G - 6, 1.4, 1.0, c="#9fd3ff", z=5), M(270, .8, "cheer", BLUE, ("tie",), s=.7, z=20),
           CH(270, 790, 2.0, "a person", "လူတစ်ယောက်", c="#9fd3ff", s=.8),
           P("shield", 810, G - 6, 3.4, 1.15, c="#bfe3a5", z=5), CROWD(810, 3.2, n=3, s=.5, pose="cheer", z=20),
           CH(810, 790, 4.3, "a people", "လူမျိုး တစ်မျိုး", c="#bfe3a5", s=.8),
       ]),
    # 11. question
    sc("Which matters more: equal citizenship for all, or special rights for original peoples? Can a country have both? Tell us in the comments.",
       "လူတိုင်း တန်းတူ နိုင်ငံသားဖြစ်မှုနဲ့ | ဌာနေ လူမျိုးစု အထူး အခွင့်အရေး၊ | ဘယ်ဟာ ပိုအရေးကြီးလဲ။ | နိုင်ငံ တစ်ခုမှာ နှစ်ခုလုံး ရှိနိုင်သလား။ | မှတ်ချက်မှာ ပြောပြပေးပါ။",
       "What do *you* think?", "သင် ဘယ်လို ထင်လဲ", sky="sky", ground=G, title_size=86, items=[
           CROWD(540, .4, n=5, s=.62, pose="think", acc=("tie",), cols=[BLUE, GREEN, RED, PURPLE, GOLD]),
           B(260, 830, 1.4, "Equal for *all*?", "လူတိုင်း တန်းတူ", fs=48),
           B(820, 830, 3.4, "Special *rights*?", "အထူး အခွင့်အရေး", fs=48, tail="left"),
           B(540, 620, 5.6, "*Both?*", "နှစ်ခုလုံး", fs=60),
           dict(P("mark", 940, 600, 6.8, .45, m="q"), loop="pulse", loop_d=1.0),
       ]),
]
OUT = [{"id": "short-citizen-vs-tribe", "hook": "Citizen *vs* tribe", "scenes": list(range(len(S))),
        "caption": "Citizen or original tribe? What each one gives: rights, opportunities, protection and privileges, and the weaknesses of each. Which matters more? Tell us in the comments.",
        "hashtags": ["#Citizenship", "#IndigenousPeoples", "#HumanRights", "#Explained", "#YourOpinion"],
        "endcard_title": "Comment your opinion"}]

w = sum(len(x["lines"][0]["en"].split()) for x in S)
print(f"{OUT[0]['id']}: {len(S)} scenes, {w} words")

ep = {
    "id": "shorts-09-citizen-vs-tribe",
    "title": "Citizen vs original tribe",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "theme": "doodle",
    "subtitle_en_chunk": 30,
    "subtitle_chunk": 22,
    "subtitle_my_min": 2.0,
    "subtitle_my_cap": 50,
    "subtitle_my_bold": True,
    "subtitle_pop": True,
    "author_intro": False,
    "short_endcard_kicker": "Follow for more",
    "standard_outro": False,
    "music": {"style": "pulse", "level_lufs": -27},
    "subtitle_scale": 1.3,
    "subtitle_my_scale": 2.4,
    "subtitle_v_margins": [670, 400],
    "subtitle_my_top": 1282,
    "subtitle_my_pop": False,   # Burmese appears still, without the zoom
    "subtitle_my_box": False,   # no black box: dark outline around the letters instead
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.16,
                 "gap_scale": 0.6, "lead": 0.15,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": OUT,
    "sources": ["See episodes/shorts-09-citizen-vs-tribe/RESEARCH.md for every claim and its source."],
    "upload": {"titles": ["Citizen vs original tribe: what's the difference?"],
               "description": "One Short. See the Shorts section for the caption.",
               "footer": "Narration: AI voice. Animation and music: original.",
               "tags": [], "hashtags": ["#Citizenship", "#IndigenousPeoples"]},
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
