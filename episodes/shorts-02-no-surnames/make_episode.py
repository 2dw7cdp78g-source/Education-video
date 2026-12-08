"""Shorts pack 02: three follow-ups to the "No surnames" Short. Builds episode.json.

They are a companion to Episode 08 (No surnames since Bagan) and reuse its photos, name cards and citations
(episodes/08-no-surnames-bagan: images/, names.py, RESEARCH.md).
Build with:  python3 pipeline/build.py episodes/shorts-02-no-surnames --only shorts

Every Short follows the formula (research/shorts-ideas/FORMULA.md): 0-3 s unexpected question, 3-15 s the mystery,
15-40 s the evidence, 40-60 s what researchers know, then a question to end on.

1. Bagan's kings had no surname?
2. A king called Grandpa? (Konbaung)
3. Why Burmese names got longer (how names work today)
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
EP8 = HERE.parent / "08-no-surnames-bagan"
sys.path.insert(0, str(EP8))
from names import REF, say, tree  # noqa: E402

C = json.loads((EP8 / "images" / "credits.json").read_text())


def bg(k, dim=.45, pos=None):
    c = C[k]
    b = {"src": f"../08-no-surnames-bagan/images/{k}.jpg", "credit": c["short"] + " (Wikimedia Commons)", "credit_full": c["full"], "dim": dim}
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


# ------------------------------------------------------------------ 1. Bagan's kings
P1 = short("bagan",
    q=story([{"big": "Did Bagan's kings have a *surname*?"}], "bagan_sunrise", [
        L("Did the kings of Bagan have a family name?", "ပုဂံဘုရင်တွေမှာ မိသားစုအမည် ရှိခဲ့သလား။")], .5),
    mystery=story([
        {"big": "Europe: *Tudor*, Habsburg…"},
        {"big": "Bagan: *1,000* years ago"},
        {"big": "Their family name?"},
    ], "htilominlo", [
        L("In Europe, royal families had names, like Tudor or Habsburg.",
          "ဥရောပမှာ တော်ဝင်မိသားစုတွေဟာ Tudor ဒါမှမဟုတ် Habsburg လို အမည်တွေ ရှိခဲ့ကြပါတယ်။"),
        L("Bagan ruled Myanmar from AD 1044 to 1287, almost a thousand years ago.",
          "ပုဂံဟာ လွန်ခဲ့တဲ့ နှစ်တစ်ထောင်နီးပါးက အေဒီ ၁၀၄၄ ကနေ ၁၂၈၇ အထိ မြန်မာပြည်ကို အုပ်ချုပ်ခဲ့ပါတယ်။",
          "Bagan ruled Myanmar from A.D. ten forty-four to twelve eighty-seven, almost a thousand years ago."),
        L("So what was the family name of Bagan's kings?", "ဒါဆို ပုဂံဘုရင်တွေရဲ့ မိသားစုအမည်က ဘာလဲ။"),
    ], .55),
    evidence=[story([
        tree(["kunhsaw", "anawrahta"], ref=REF["chron"]),
        {"big": "Kyansittha = a *title*", "ref": REF["kyansittha"]},
    ], "shwezigon", [
        L("King Anawrahta was born Min Saw. His father was King Kunhsaw. No shared name.",
          "အနော်ရထာမင်းရဲ့ မွေးချင်းအမည်က မင်းစော ပါ။ သူ့ဖခင်က ကွမ်းဆော်မင်း ပါ။ မျှဝေတဲ့ နာမည် မရှိပါဘူး။"),
        L("His son Kyansittha? His own inscriptions say that name was a title, given by Anawrahta.",
          "သူ့သား ကျန်စစ်သား ကော။ သူကိုယ်တိုင်ရဲ့ ကျောက်စာတွေအရ အဲဒီနာမည်ဟာ အနော်ရထာ ပေးတဲ့ ဘွဲ့တစ်ခုပါ။"),
    ], .55), story([
        tree(["kyansittha", "rajakumar"], ref=REF["unesco"]),
        {"big": "Father. Son. *No* shared name."},
    ], "myazedi", [
        L("And in AD 1113, Prince Rajakumar carved the Myazedi stone for his father, King Kyansittha. It is still in Bagan today.",
          "အေဒီ ၁၁၁၃ ခုနှစ်မှာ ရာဇကုမာရ်မင်းသားဟာ သူ့ဖခင် ကျန်စစ်သားမင်းအတွက် မြစေတီကျောက်စာကို ရေးထိုးခဲ့ပါတယ်။ ဒီနေ့အထိ ပုဂံမှာ ရှိနေဆဲပါ။",
          "And in A.D. eleven thirteen, Prince Rajakumar carved the Myazedi stone for his father, King Kyansittha. It is still in Bagan today."),
        L("Father, son, grandson: not one shared family name.", "ဖခင်၊ သား၊ မြေး - မျှဝေတဲ့ မိသားစုအမည် တစ်ခုမှ မရှိပါဘူး။"),
    ], .55)],
    known=story([
        {"value": "Sri Tribhuvanaditya", "label": "“Sun of the three worlds”", "ref": REF["styles"]},
        {"big": "Titles, yes. Surnames, *no*.", "ref": REF["tmu"]},
    ], "bagan_dusk", [
        L("Historians do find one shared royal style: Sri Tribhuvanaditya, sun of the three worlds. But it was a title, like Your Majesty, never passed to children as a family name.",
          "သမိုင်းပညာရှင်တွေဟာ \"သုံးလောကရဲ့ နေမင်း\" ဆိုတဲ့ သီရိတြိဘုဝနာဒိတျ ဘွဲ့တော်ကို ဘုရင်အများ သုံးခဲ့တာ တွေ့ရပါတယ်။ ဒါပေမဲ့ ဒါဟာ \"အရှင်မင်းကြီး\" လို ဘွဲ့တစ်ခုသာ ဖြစ်ပြီး သားသမီးတွေဆီ မိသားစုအမည်အဖြစ် ဘယ်တော့မှ မလွှဲပေးခဲ့ပါဘူး။"),
        L("As historian Thant Myint-U writes, the Burmese cared about names and titles, but had no surname system.",
          "သမိုင်းပညာရှင် သန့်မြင့်ဦး ရေးသားထားသလို မြန်မာတွေဟာ နာမည်နဲ့ ဘွဲ့တွေကို အလေးထားကြပေမဲ့ မျိုးရိုးအမည်စနစ် မရှိခဲ့ပါဘူး။"),
    ], .5),
    end=story([{"big": "A *title* or a surname?"}], "bagan_sunrise", [
        L("So which would you rather have: a royal title, or a surname? Tell me in the comments.",
          "ဒါဆို သင် ဘာကို ပိုလိုချင်လဲ - တော်ဝင်ဘွဲ့လား၊ မျိုးရိုးအမည်လား။ comment မှာ ပြောပြပါ။")], .5),
)

# ------------------------------------------------------------------ 2. Konbaung: a king called Grandpa
P2 = short("grandpa",
    q=story([{"big": "A king called *Grandpa*?"}], "mingun", [
        L("Was a king of Myanmar really called Grandpa?", "မြန်မာဘုရင်တစ်ပါးကို တကယ်ပဲ \"အဘိုး\" လို့ ခေါ်ခဲ့သလား။")], .5),
    mystery=story([
        {"big": "Konbaung: AD *1752 – 1885*"},
        {"big": "*11* kings. *133* years."},
        {"big": "One family name? *Or not?*"},
    ], "mandalay_palace", [
        L("Myanmar's last dynasty, Konbaung, ruled from AD 1752 to 1885.",
          "မြန်မာ့နောက်ဆုံး မင်းဆက် ကုန်းဘောင်ဟာ အေဒီ ၁၇၅၂ ကနေ ၁၈၈၅ အထိ အုပ်ချုပ်ခဲ့ပါတယ်။",
          "Myanmar's last dynasty, Konbaung, ruled from A.D. seventeen fifty-two to eighteen eighty-five."),
        L("Eleven kings in a hundred and thirty-three years.", "နှစ်ပေါင်း ၁၃၃ နှစ်အတွင်း ဘုရင် ၁၁ ပါး။"),
        L("Surely they shared a family name? Or did they?", "သူတို့မှာ မိသားစုအမည် တစ်ခု ရှိမှာပေါ့။ ဒါမှမဟုတ် မရှိဘူးလား။"),
    ], .55),
    evidence=[story([
        {"value": "Bodawpaya", "label": "= “Royal Grandfather”", "ref": REF["quest"]},
        tree(["bodawpaya", "bagyidaw"], rels=["grandson"]),
        {"value": "Bagyidaw", "label": "= “Royal Elder Uncle”"},
    ], "mingun", [
        L("King Bodawpaya was born Maung Shwe Waing. Bodawpaya means royal grandfather.",
          "ဘိုးတော်ဘုရားရဲ့ မွေးချင်းအမည်က မောင်ရွှေဝိုင်း ပါ။ ဘိုးတော်ဘုရား ဆိုတာ တော်ဝင်အဘိုး လို့ အဓိပ္ပာယ်ရပါတယ်။"),
        L("Why? Because the next king was his grandson, Bagyidaw.", "ဘာကြောင့်လဲ။ နောက်ဘုရင် ဘကြီးတော် ဟာ သူ့မြေး ဖြစ်လို့ပါ။"),
        L("And Bagyidaw means royal elder uncle, because he was the uncle of a later king, Mindon.",
          "ဘကြီးတော် ဆိုတာကလည်း တော်ဝင်ဦးကြီး လို့ အဓိပ္ပာယ်ရပါတယ်။ နောက်ပိုင်းဘုရင် မင်းတုန်းရဲ့ ဦးလေး ဖြစ်လို့ပါ။"),
    ], .55), story([
        tree(["tharrawaddy", "mindon", "thibaw"], lit=1, ref=REF["konbaungset"]),
        tree(["tharrawaddy", "mindon", "thibaw"], lit=3, ref=REF["konbaungset"]),
    ], "mandalay_palace", [
        L("The last three kings, father to son: Tharrawaddy, born Maung Khin.",
          "နောက်ဆုံးဘုရင် သုံးပါး၊ ဖခင်ကနေ သားဆီ - သာယာဝတီ၊ မွေးချင်းအမည် မောင်ခင်။"),
        L("Then Mindon, born Maung Lwin. And Thibaw, born Maung Yay Set.",
          "ပြီးတော့ မင်းတုန်း၊ မွေးချင်းအမည် မောင်လွင်။ နောက် သီပေါ၊ မွေးချင်းအမည် မောင်ရေစက်။"),
    ], .6)],
    known=story([
        {"big": "Names from *family roles*", "ref": REF["quest"]},
        {"value": "Alaungpaya", "label": "= “future Buddha” · born Aung Zeya", "ref": REF["brit_alaung"]},
        {"big": "1885: the *last* king", "ref": REF["brit_thibaw"]},
    ], "thibaw", [
        L("Historians explain that these famous names come from family relationships, not from any family name.",
          "ဒီနာမည်ကျော်တွေဟာ မိသားစုအမည်ကနေ မဟုတ်ဘဲ မိသားစုဆက်ဆံရေးကနေ လာတာလို့ သမိုင်းပညာရှင်တွေက ရှင်းပြကြပါတယ်။"),
        L("Even the founder, a village headman named Aung Zeya, ruled under a title: Alaungpaya, often translated as future Buddha.",
          "မင်းဆက်တည်ထောင်သူ ရွာသူကြီး အောင်ဇေယျ ကိုယ်တိုင်တောင် ဘွဲ့အမည်နဲ့ အုပ်ချုပ်ခဲ့ပါတယ် - အလောင်းဘုရား၊ \"ဘုရားလောင်း\" လို့ မကြာခဏ ဘာသာပြန်ကြပါတယ်။"),
        L("In 1885, the British sent Thibaw into exile in India. The last king of Myanmar, and still no surname.",
          "၁၈၈၅ ခုနှစ်မှာ ဗြိတိသျှတွေက သီပေါမင်းကို အိန္ဒိယကို ပြည်နှင်ခဲ့ပါတယ်။ မြန်မာ့နောက်ဆုံးဘုရင်၊ မျိုးရိုးအမည် မရှိသေးပါဘူး။",
          "In eighteen eighty-five, the British sent Thibaw into exile in India. The last king of Myanmar, and still no surname."),
    ], .5, pos="72% 30%"),
    end=story([{"big": "What would history call *you*?"}], "mandalay_palace", [
        L("If history remembered you by a family role, like Grandpa, what would yours be?",
          "သမိုင်းက သင့်ကို \"အဘိုး\" လို မိသားစုတာဝန်တစ်ခုနဲ့ မှတ်မိမယ်ဆိုရင် သင့်အတွက် ဘာဖြစ်မလဲ။")], .5),
)

# ------------------------------------------------------------------ 3. Names today: why they got longer
P3 = short("longer",
    q=story([{"big": "Why are Burmese names *longer* now?"}], "novices", [
        L("Why are Burmese names getting longer?", "မြန်မာနာမည်တွေ ဘာကြောင့် ပိုရှည်လာတာလဲ။")], .55),
    mystery=story([
        {"big": "Aung San's parents: *Pha* and *Suu*"},
        {"big": "Aung San, born *Htain Lin*"},
        {"big": "Today: *4 or 5* syllables"},
        {"big": "What *happened*?"},
    ], "aung_san", [
        L("Aung San's parents were called Pha and Suu. One syllable each.",
          "အောင်ဆန်းရဲ့ မိဘတွေကို ဖာ နဲ့ စု လို့ ခေါ်ပါတယ်။ တစ်လုံးစီပါ။"),
        L("He himself was born Htain Lin, and chose the name Aung San later.", "သူကိုယ်တိုင်ရဲ့ မွေးချင်းအမည်က ထိန်လင်း ဖြစ်ပြီး နောက်မှ အောင်ဆန်း ဆိုတဲ့ နာမည်ကို ရွေးခဲ့ပါတယ်။"),
        L("Today, many names have four or five syllables.", "ဒီနေ့ နာမည်အများအပြားမှာ ဝဏ္ဏ လေးလုံး ငါးလုံး ရှိပါတယ်။"),
        L("So what happened?", "ဒါဆို ဘာဖြစ်ခဲ့တာလဲ။"),
    ], .6, pos="center 25%"),
    evidence=[story([
        {"big": "1897: *one or two* syllables", "ref": REF["houghton"]},
        {"value": "U Nu · U Thant", "label": "short, one-syllable names"},
    ], "parabaik", [
        L("For centuries, Burmese names were short. In 1897, a British scholar noted that Burmans used one or two syllables at most.",
          "ရာစုနှစ်ပေါင်းများစွာ မြန်မာနာမည်တွေဟာ တိုတောင်းခဲ့ပါတယ်။ ၁၈၉၇ ခုနှစ်မှာ ဗြိတိသျှ ပညာရှင်တစ်ဦးက မြန်မာတွေဟာ အများဆုံး ဝဏ္ဏ တစ်လုံး နှစ်လုံးသာ သုံးကြတယ်လို့ မှတ်သားခဲ့ပါတယ်။",
          "For centuries, Burmese names were short. In eighteen ninety-seven, a British scholar noted that Burmans used one or two syllables at most."),
        L("Think of U Nu, or U Thant.", "ဦးနု၊ ဦးသန့် တို့ကို စဉ်းစားကြည့်ပါ။"),
    ], .55), story([
        {"big": "1885: the royal titles *vanished*"},
        {"big": "Then: *2*, *3*, *4* syllables", "ref": REF["names"]},
    ], "mandalay_palace", [
        L("Then in 1885 the monarchy fell, and with it the royal titles that once showed who you were.",
          "၁၈၈၅ ခုနှစ်မှာ ဘုရင်စနစ် ပြိုလဲသွားပြီး သင် ဘယ်သူလဲဆိုတာ ပြခဲ့တဲ့ တော်ဝင်ဘွဲ့တွေလည်း ပျောက်ကွယ်သွားခဲ့ပါတယ်။",
          "Then in eighteen eighty-five the monarchy fell, and with it the royal titles that once showed who you were."),
        L("In the mid twentieth century, two-syllable names spread. Today, up to four for men and five for women is common.",
          "၂၀ ရာစု အလယ်ပိုင်းမှာ ဝဏ္ဏ နှစ်လုံးပါ နာမည်တွေ ပျံ့နှံ့လာပါတယ်။ ဒီနေ့ အမျိုးသားတွေအတွက် လေးလုံး၊ အမျိုးသမီးတွေအတွက် ငါးလုံးအထိ အဖြစ်များပါတယ်။"),
    ], .55)],
    known=story([
        {"big": "No monarchy, *no* titles", "ref": REF["tmu"]},
        {"big": "Still *no* surname"},
    ], "novice_smile", [
        L("Historian Thant Myint-U argues that the end of the monarchy and its titles is one reason Burmese names grew longer.",
          "ဘုရင်စနစ်နဲ့ ဘွဲ့တွေ ပျောက်ကွယ်သွားတာဟာ မြန်မာနာမည်တွေ ပိုရှည်လာရတဲ့ အကြောင်းရင်း တစ်ခုလို့ သမိုင်းပညာရှင် သန့်မြင့်ဦးက ဆိုပါတယ်။"),
        L("Some parents now add a father's or mother's name. But even that is not a surname. Myanmar never adopted one.",
          "အခု မိဘအချို့က ဖခင် ဒါမှမဟုတ် မိခင်ရဲ့ နာမည်ကို ထည့်ကြပါတယ်။ ဒါပေမဲ့ ဒါတောင် မျိုးရိုးအမည် မဟုတ်ပါဘူး။ မြန်မာနိုင်ငံဟာ မျိုးရိုးအမည်ကို ဘယ်တော့မှ မကျင့်သုံးခဲ့ပါဘူး။"),
    ], .55),
    end=story([{"big": "How many syllables is *yours*?"}], "novices", [
        L("So how many syllables is your name? Count them in the comments.",
          "ဒါဆို သင့်နာမည်မှာ ဝဏ္ဏ ဘယ်နှစ်လုံး ရှိလဲ။ comment မှာ ရေတွက်ပြပါ။")], .55),
)

S = [sc for _, sc in NEW]
IDX = {n: i for i, (n, _) in enumerate(NEW)}

SHORTS = [
    {"id": "short-01-bagan-kings", "parts": P1, "hook": "Bagan kings: *no surname*?",
     "endcard_title": "No surnames since Bagan",
     "caption": "Did the kings of Bagan have a family name? Anawrahta was born Min Saw, Kyansittha's name was a title, and the Myazedi stone (AD 1113) names a father and son with nothing in common. Full video on the channel.",
     "hashtags": ["#Myanmar", "#Bagan", "#History", "#Burmese", "#DidYouKnow"]},
    {"id": "short-02-king-grandpa", "parts": P2, "hook": "A king called *Grandpa*?",
     "endcard_title": "No surnames since Bagan",
     "caption": "Bodawpaya means 'royal grandfather', and Bagyidaw means 'royal elder uncle'. Myanmar's last dynasty, Konbaung (AD 1752-1885), had no family name. Full video on the channel.",
     "hashtags": ["#Myanmar", "#Konbaung", "#History", "#Burma", "#DidYouKnow"]},
    {"id": "short-03-names-longer", "parts": P3, "hook": "Why names got *longer*",
     "endcard_title": "How Burmese names work",
     "caption": "Aung San's parents were called Pha and Suu. Why are Burmese names so much longer today? Historian Thant Myint-U links it to the fall of the monarchy in 1885.",
     "hashtags": ["#Myanmar", "#Burmese", "#Names", "#Culture", "#DidYouKnow"]},
]

ep = {
    "id": "shorts-02-no-surnames",
    "title": "Shorts pack 02: no surnames",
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
    "sources": ["See episodes/08-no-surnames-bagan/RESEARCH.md for every claim and its source.",
                "Photos: Wikimedia Commons (see episodes/08-no-surnames-bagan/images/CREDITS.md)."],
    "upload": {"titles": ["Shorts pack 02"], "description": "Three standalone Shorts. See UPLOAD.md for each title and caption.",
               "footer": "Narration: AI voice. Music: original. Visuals: openly licensed photos and original animations.",
               "tags": [], "hashtags": ["#Myanmar"]},
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
SC = dict(NEW)
for sh in SHORTS:
    per = {pt: sum(len(l["en"].split()) for p in sh["parts"] if SC[p]["part"] == pt for l in SC[p]["lines"]) for pt in PARTS}
    print(sh["id"], sum(per.values()), "words", per)
