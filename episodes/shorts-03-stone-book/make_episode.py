"""Shorts pack 03: three Shorts about the world's largest book (Kuthodaw Pagoda, Mandalay). Builds episode.json.

They are a companion to Episode 09 and reuse its photos and citations
(episodes/09-world-largest-book: images/, stone.py, RESEARCH.md).
Build with:  python3 pipeline/build.py episodes/shorts-03-stone-book --only shorts

Every Short follows the formula (research/shorts-ideas/FORMULA.md): 0-3 s unexpected question, 3-15 s the mystery,
15-40 s the evidence, 40-60 s what researchers know, then a question to end on.

1. A book you can walk inside
2. Where did the gold go?
3. Is it really the largest? (Sandamuni)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
EP9 = HERE.parent / "09-world-largest-book"
sys.path.insert(0, str(EP9))
from stone import REF, say  # noqa: E402

C = json.loads((EP9 / "images" / "credits.json").read_text())


def bg(k, dim=.45, pos=None):
    c = C[k]
    b = {"src": f"../09-world-largest-book/images/{k}.jpg", "credit": c["short"] + " (Wikimedia Commons)", "credit_full": c["full"], "dim": dim}
    if pos:
        b["pos"] = pos
    return b


def L(en, my, spoken=None):
    d = {"en": en, "my": my}
    s = say(spoken or en)
    if s != en:
        d["say"] = s
    return d


def story(beats, k, lines, dim=.55, pos=None, **kw):
    d = {"type": "story", "reveal": True, "items": beats, "bg": bg(k, round(dim * .7, 2), pos), "lines": lines}
    d.update(kw)
    return d


NEW = []


def add(name, scene):
    NEW.append((name, scene))


PARTS = ("q", "mystery", "evidence", "known", "end")


def short(prefix, **sections):
    """Add the scenes of one Short in formula order. Each section is a scene dict or a list of scene dicts."""
    names = []
    for part in PARTS:
        scs = sections[part] if isinstance(sections[part], list) else [sections[part]]
        for n, sc in enumerate(scs):
            name = f"{prefix}_{part}{n or ''}"
            sc["part"] = part
            add(name, sc)
            names.append(name)
    return names


IMG = "../09-world-largest-book/images/"

# ------------------------------------------------------------------ 1. A book you can walk inside
P1 = short("walk",
    q=story([{"big": "Can you walk *inside* a book?"}], "corridor", [
        L("Can you walk inside a book?", "စာအုပ်တစ်အုပ်ထဲကို လမ်းလျှောက် ဝင်လို့ရမလား။")], .5),
    mystery=story([
        {"big": "729 white *shrines*"},
        {"big": "One *stone* in each"},
    ], "aerial", [
        L("At the foot of Mandalay Hill, 729 small white shrines stand in perfect rows.",
          "မန္တလေးတောင်ခြေမှာ ဖြူဖွေးတဲ့ ကျောက်စာဂူလေး ၇၂၉ ဆူ တန်းစီနေပါတယ်။",
          "At the foot of Mandalay Hill, seven hundred and twenty-nine small white shrines stand in perfect rows."),
        L("Inside each one stands a single slab of marble.",
          "ဂူတစ်ဆူစီထဲမှာ စကျင်ကျောက်ပြား တစ်ချပ်စီ ရှိပါတယ်။"),
    ], .5),
    evidence=story([
        {"img": IMG + "slab.jpg", "title": "One page: *1.5\u00a0m* tall"},
        {"value": "8 years", "label": "of carving, 1860 – 1868"},
        {"big": "Every letter filled with *gold*"},
    ], "rows_blue", [
        L("Each slab is one page of a book, one and a half metres tall and carved on both sides.",
          "ကျောက်ပြား တစ်ချပ်စီဟာ စာအုပ်ရဲ့ စာမျက်နှာ တစ်မျက်နှာပါ။ အမြင့် တစ်မီတာခွဲရှိပြီး နှစ်ဖက်လုံးမှာ ထွင်းထားပါတယ်။"),
        L("King Mindon's scribes and stonemasons worked for nearly eight years, from 1860 to 1868.",
          "မင်းတုန်းမင်းရဲ့ စာရေးတွေနဲ့ ကျောက်ဆစ်ဆရာတွေဟာ ၁၈၆၀ ကနေ ၁၈၆၈ အထိ ရှစ်နှစ်နီးပါး လုပ်ခဲ့ကြပါတယ်။",
          "King Mindon's scribes and stonemasons worked for nearly eight years, from eighteen sixty to eighteen sixty-eight."),
        L("And every letter was filled with gold ink.",
          "စာလုံးတိုင်းကိုလည်း ရွှေမင်နဲ့ ဖြည့်ခဲ့ပါတယ်။"),
    ], .55),
    known=story([
        {"big": "The whole *Tipitaka*"},
        {"big": "UNESCO, *2013*", "ref": REF["unesco"]},
    ], "stupa_gold", [
        L("Together the stones hold the Tipitaka, the entire Pali canon of Theravada Buddhism.",
          "ကျောက်စာ အားလုံးပေါင်းလိုက်ရင် ထေရဝါဒ ဗုဒ္ဓဘာသာရဲ့ ပါဠိကျမ်း အပြည့်အစုံဖြစ်တဲ့ ပိဋကတ်သုံးပုံ ဖြစ်ပါတယ်။"),
        L("In 2013, UNESCO added them to its Memory of the World register. People call it the world's largest book.",
          "၂၀၁၃ မှာ ယူနက်စကိုက ကမ္ဘာ့မှတ်ဉာဏ် မှတ်တမ်းမှာ ထည့်သွင်းခဲ့ပါတယ်။ လူတွေက ကမ္ဘာ့အကြီးဆုံး စာအုပ်လို့ ခေါ်ကြပါတယ်။",
          "In twenty thirteen, UNESCO added them to its Memory of the World register. People call it the world's largest book."),
    ], .55),
    end=story([{"big": "Which book would *you* carve in stone?"}], "aerial2", [
        L("If you could carve just one book in stone, which would it be?",
          "စာအုပ်တစ်အုပ်တည်းကို ကျောက်ပေါ်မှာ ထွင်းခွင့်ရရင် ဘယ်စာအုပ်ကို ထွင်းမလဲ။")], .5),
)

# ------------------------------------------------------------------ 2. Where did the gold go?
P2 = short("gold",
    q=story([{"big": "Where did the *gold* go?"}], "rows_dusk", [
        L("These letters were once filled with gold. So where did it go?",
          "ဒီစာလုံးတွေထဲမှာ တစ်ချိန်က ရွှေတွေ ပြည့်နေခဲ့တယ်။ ဒါဆို ရွှေတွေ ဘယ်ရောက်သွားလဲ။")], .5),
    mystery=story([
        {"big": "729 pages of *gold* letters"},
        {"big": "Today: *black* ink"},
    ], "corridor", [
        L("In the 1860s, King Mindon had 729 marble slabs carved with Buddhist scripture, every letter filled with gold.",
          "၁၈၆၀ ပြည့်လွန်နှစ်တွေမှာ မင်းတုန်းမင်းက စကျင်ကျောက်ပြား ၇၂၉ ချပ်ပေါ်မှာ ပိဋကတ်ကို ထွင်းခဲ့ပြီး စာလုံးတိုင်းကို ရွှေနဲ့ ဖြည့်ခဲ့ပါတယ်။",
          "In the eighteen sixties, King Mindon had seven hundred and twenty-nine marble slabs carved with Buddhist scripture, every letter filled with gold."),
        L("But today, the letters are black.",
          "ဒါပေမဲ့ ဒီနေ့ စာလုံးတွေက အနက်ရောင် ဖြစ်နေပါတယ်။"),
    ], .5),
    evidence=story([
        {"big": "1885: Mandalay *falls*"},
        {"big": "A plea to *Queen Victoria*", "ref": REF["kuthodaw"]},
        {"big": "The *gold* was gone"},
    ], "mandalay_palace", [
        L("In 1885, the British took Mandalay. Troops were quartered in the pagodas around Mandalay Hill.",
          "၁၈၈၅ မှာ ဗြိတိသျှတွေ မန္တလေးကို သိမ်းယူခဲ့ပါတယ်။ မန္တလေးတောင်ပတ်ဝန်းကျင်က ဘုရားတွေမှာ စစ်သားတွေ စခန်းချခဲ့ပါတယ်။",
          "In eighteen eighty-five, the British took Mandalay. Troops were quartered in the pagodas around Mandalay Hill."),
        L("Local accounts say a Burmese surveyor appealed to Queen Victoria, and around 1890 the troops left.",
          "ဒေသခံ မှတ်တမ်းတွေအရ မြန်မာ မြေတိုင်းဝန်ထမ်း တစ်ယောက်က ဗစ်တိုးရီးယား ဘုရင်မကြီးဆီ လျှောက်ထားခဲ့ပြီး ၁၈၉၀ ဝန်းကျင်မှာ စစ်တပ်တွေ ထွက်သွားခဲ့ပါတယ်။",
          "Local accounts say a Burmese surveyor appealed to Queen Victoria, and around eighteen ninety the troops left."),
        L("When people returned, the gold ink had vanished from the letters, along with the bells and gems.",
          "လူတွေ ပြန်ရောက်လာတော့ စာလုံးတွေထဲက ရွှေမင်တွေ ပျောက်နေပြီ။ ဆည်းလည်းတွေနဲ့ ရတနာတွေလည်း မရှိတော့ပါဘူး။"),
    ], .6),
    known=story([
        {"big": "1892: *restored*"},
        {"big": "Soot, shellac, *straw ash*", "ref": REF["tablets"]},
    ], "rows_tree", [
        L("From 1892, monks, royal family members and former royal officers restored the pagoda.",
          "၁၈၉၂ ကစပြီး ဆရာတော်တွေ၊ မင်းမိသားစုဝင်တွေနဲ့ မင်းမှုထမ်းဟောင်းတွေက ဘုရားကို ပြန်လည် ပြုပြင်ခဲ့ကြပါတယ်။",
          "From eighteen ninety-two, monks, royal family members and former royal officers restored the pagoda."),
        L("They re-inked the letters in black: shellac, soot from oil lamps and straw ash. And black turned out easier to read.",
          "စာလုံးတွေကို ချိပ်၊ မီးခွက် မီးခိုးမှုန့်နဲ့ ကောက်ရိုးပြာ ရောတဲ့ မင်နက်နဲ့ ပြန်ဖြည့်ခဲ့ပါတယ်။ အနက်ရောင်က ဖတ်ရတာ ပိုလွယ်ပါတယ်။"),
    ], .55),
    end=story([{"big": "Gold or *black*?"}], "corridor", [
        L("Would you bring back the gold, or keep the letters black and easy to read?",
          "ရွှေရောင် ပြန်ထားမလား၊ ဖတ်ရလွယ်တဲ့ အနက်ရောင်ပဲ ထားမလား။")], .5),
)

# ------------------------------------------------------------------ 3. Is it really the largest?
P3 = short("largest",
    q=story([{"big": "The world's largest book?"}], "aerial", [
        L("They call this the world's largest book. But is it really?",
          "ဒါကို ကမ္ဘာ့အကြီးဆုံး စာအုပ်လို့ ခေါ်ကြတယ်။ ဒါပေမဲ့ တကယ် ဟုတ်ရဲ့လား။")], .5),
    mystery=story([
        {"big": "729 *stone* pages"},
        {"big": "No *Guinness* record", "ref": REF["nickname"]},
    ], "corridor", [
        L("Kuthodaw Pagoda in Mandalay holds 729 marble pages of Buddhist scripture.",
          "မန္တလေး ကုသိုလ်တော်ဘုရားမှာ ပိဋကတ် ကျမ်းစာ စကျင်ကျောက် စာမျက်နှာ ၇၂၉ ချပ် ရှိပါတယ်။",
          "Kuthodaw Pagoda in Mandalay holds seven hundred and twenty-nine marble pages of Buddhist scripture."),
        L("But there's no official record. 'World's largest book' is a nickname.",
          "ဒါပေမဲ့ တရားဝင် မှတ်တမ်း မရှိပါဘူး။ 'ကမ္ဘာ့အကြီးဆုံး စာအုပ်' ဆိုတာ ချစ်စနိုး အမည်တစ်ခုပါ။"),
    ], .5),
    evidence=story([
        {"big": "Next door: *Sandamuni*"},
        {"big": "1913: the hermit *U Khandi*"},
        {"value": "1,774", "label": "stone slabs", "ref": REF["khandi"]},
    ], "sandamuni_rows", [
        L("A short walk away stands the Sandamuni Pagoda.",
          "ခြေလျင် ခဏလေး လျှောက်ရုံနဲ့ စန္ဒာမုနိဘုရားကို ရောက်ပါတယ်။"),
        L("In 1913, a hermit named U Khandi led the carving of the commentaries on the scriptures there.",
          "၁၉၁၃ မှာ ဦးခန္တီ ဆိုတဲ့ ရသေ့ကြီးက အဲဒီမှာ အဋ္ဌကထာ ကျမ်းတွေကို ကျောက်စာ ထွင်းဖို့ ဦးဆောင်ခဲ့ပါတယ်။",
          "In nineteen thirteen, a hermit named U Khandi led the carving of the commentaries on the scriptures there."),
        L("About 1,774 slabs. More than twice as many stones.",
          "ကျောက်ပြား ၁,၇၇၄ ချပ်ခန့် ရှိပါတယ်။ နှစ်ဆကျော် များပါတယ်။",
          "About one thousand seven hundred and seventy-four slabs. More than twice as many stones."),
    ], .55),
    known=story([
        {"big": "Kuthodaw came *first*", "ref": REF["jpts"]},
        {"big": "*45\u00a0years* earlier"},
    ], "stupa_gold", [
        L("Researchers Wiles, Clark, Ditrich and Allon say Kuthodaw inspired later stone scriptures, in Myanmar and abroad.",
          "သုတေသီ Wiles, Clark, Ditrich နဲ့ Allon တို့က ကုသိုလ်တော်ဟာ နောက်ပိုင်း ပြည်တွင်းပြည်ပက ကျောက်စာ ကျမ်းတွေကို လှုံ့ဆော်ပေးခဲ့တယ်လို့ ဆိုပါတယ်။"),
        L("It was finished in 1868, forty-five years before Sandamuni's stones were begun.",
          "ကုသိုလ်တော်ကို ၁၈၆၈ မှာ ပြီးစီးခဲ့ပြီး စန္ဒာမုနိ ကျောက်စာတွေ မစခင် ၄၅ နှစ် စောပါတယ်။",
          "It was finished in eighteen sixty-eight, forty-five years before Sandamuni's stones were begun."),
    ], .55),
    end=story([{"big": "Bigger, or *first*?"}], "sandamuni_hill", [
        L("So which deserves the title: the bigger book, or the first one?",
          "ဒါဆို ဘယ်ဟာက ခေါင်းစဉ်နဲ့ ထိုက်တန်လဲ။ ပိုကြီးတဲ့ စာအုပ်လား၊ အရင်ဆုံး စာအုပ်လား။")], .5),
)

S = [sc for _, sc in NEW]
IDX = {n: i for i, (n, _) in enumerate(NEW)}

SHORTS = [
    {"id": "short-01-walk-inside", "parts": P1, "hook": "A book you can *walk inside*",
     "endcard_title": "The world's largest book",
     "caption": "729 marble pages, each 1.5 m tall, carved for King Mindon from 1860 to 1868. The Kuthodaw Pagoda in Mandalay holds the whole Tipitaka in stone. Full video on the channel.",
     "hashtags": ["#Myanmar", "#Mandalay", "#History", "#Buddhism", "#DidYouKnow"]},
    {"id": "short-02-gold", "parts": P2, "hook": "Where did the *gold* go?",
     "endcard_title": "The world's largest book",
     "caption": "Every letter of Mandalay's stone book was once filled with gold. After 1885 the gold vanished, and the letters were re-inked in black: shellac, lamp soot and straw ash. Full video on the channel.",
     "hashtags": ["#Myanmar", "#Mandalay", "#History", "#Burma", "#DidYouKnow"]},
    {"id": "short-03-largest", "parts": P3, "hook": "Really the *largest*?",
     "endcard_title": "The world's largest book",
     "caption": "Kuthodaw has 729 stone pages. A short walk away, Sandamuni has about 1,774. So which is the world's largest book? Full video on the channel.",
     "hashtags": ["#Myanmar", "#Mandalay", "#History", "#Buddhism", "#DidYouKnow"]},
]

ep = {
    "id": "shorts-03-stone-book",
    "title": "Shorts pack 03: the stone book",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "theme": "punch",
    "subtitle_en_chunk": 30,
    "subtitle_chunk": 22,
    "subtitle_my_bold": True,
    "subtitle_pop": True,            # fast zoom in and out on every phrase
    "author_intro": False,
    "short_endcard_kicker": "Follow for more",
    "standard_outro": False,
    "music": {"style": "pulse", "level_lufs": -27},
    "subtitle_scale": 1.3,
    "subtitle_my_scale": 3.0,
    "subtitle_v_margins": [670, 400],
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.06,
                 "gap_scale": 0.8, "lead": 0.15,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": [{"id": s["id"], "hook": s["hook"], "scenes": [IDX[p] for p in s["parts"]], "caption": s["caption"],
                "hashtags": s["hashtags"], "endcard_title": s["endcard_title"]} for s in SHORTS],
    "sources": ["See episodes/09-world-largest-book/RESEARCH.md for every claim and its source.",
                "Photos: Wikimedia Commons (see episodes/09-world-largest-book/images/CREDITS.md)."],
    "upload": {"titles": ["Shorts pack 03"], "description": "Three standalone Shorts. See the Shorts section for each caption.",
               "footer": "Narration: AI voice. Music: original. Visuals: openly licensed photos and original animations.",
               "tags": [], "hashtags": ["#Myanmar"]},
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
SC = dict(NEW)
for sh in SHORTS:
    per = {pt: sum(len(l["en"].split()) for p in sh["parts"] if SC[p]["part"] == pt for l in SC[p]["lines"]) for pt in PARTS}
    print(sh["id"], sum(per.values()), "words", per)
