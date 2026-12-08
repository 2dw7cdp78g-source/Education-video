"""Episode 08: No surnames since Bagan. Builds episode.json.

A curiosity-led history episode, a follow-up to the "No surnames" Short that did well on Instagram.
It follows three great dynasties father to son (Bagan, Toungoo, Konbaung) down to the last king, Thibaw,
and shows that not one of them had a family name. Kings were known by titles, not birth names.

Every claim is checked in RESEARCH.md, and every piece of evidence names its source on screen (a citation chip).
The three formula Shorts live in episodes/shorts-02-no-surnames and reuse these photos and name cards.

Build with:  python3 pipeline/build.py episodes/08-no-surnames-bagan
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from names import REF, say, tree  # noqa: E402

C = json.loads((HERE / "images" / "credits.json").read_text())


def bg(k, dim=.45, pos=None):
    c = C[k]
    b = {"src": f"images/{k}.jpg", "credit": c["short"] + " (Wikimedia Commons)", "credit_full": c["full"], "dim": dim}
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


def chap(title, line, k, pos=None):
    return {"type": "story", "reveal": True, "items": [{"big": title}], "bg": bg(k, .42, pos), "brand": False, "lines": [line]}


NEW = []


def add(name, scene):
    NEW.append((name, scene))


# ------------------------------------------------------------------ cold open: the "what if" question
add("open", story([
    {"big": "What if you had *no surname*?"},
    {"big": "Not you. Not your *father*."},
    {"big": "Not even the *kings*."},
], "bagan_dusk", [
    L("What if you had no surname? No family name at all.",
      "သင့်မှာ မျိုးရိုးအမည် မရှိဘူးဆိုရင် ဘယ်လိုလဲ။ မိသားစုအမည် လုံးဝ မရှိဘူး။"),
    L("Not you, not your father, not your grandfather.",
      "သင်လည်း မရှိ၊ သင့်အဖေလည်း မရှိ၊ သင့်အဘိုးလည်း မရှိ။"),
    L("In Myanmar, that is normal. And the strangest part? Even the kings had no family name. Not for almost a thousand years.",
      "မြန်မာနိုင်ငံမှာ ဒါဟာ ပုံမှန်ပါပဲ။ အထူးဆန်းဆုံးကတော့ ဘုရင်တွေမှာတောင် မျိုးရိုးအမည် မရှိခဲ့ပါဘူး။ နှစ်ပေါင်း တစ်ထောင်နီးပါး ကြာခဲ့ပါပြီ။"),
], .5, brand=False))

add("title", {"type": "hook", "brand": False, "plain": True, "bg": bg("bagan_sunrise", .42), "kicker": "Myanmar · History",
              "big": "No surnames since *Bagan*", "sub": "Kings, titles and the names that were never passed down",
              "size": 112, "size_v": 88,
              "lines": [L("Today we test that claim, king by king, from Bagan to the very last king of Myanmar.",
                          "ဒီနေ့ ဒီအဆိုကို ပုဂံကနေ မြန်မာ့နောက်ဆုံးဘုရင်အထိ ဘုရင်တစ်ပါးချင်း စစ်ဆေးကြည့်ကြမယ်။")]})

add("setup", story([
    {"big": "Kings *everywhere* had family names"},
    {"big": "Thailand: surnames. Myanmar: *never*", "ref": REF["names"]},
    {"big": "Bagan → Toungoo → *Konbaung*"},
    {"big": "Stones, chronicles, *historians*"},
], "parabaik", [
    L("Think about royal families around the world. In Europe, kings belonged to families with names, like Tudor, Habsburg or Windsor.",
      "ကမ္ဘာ့ တော်ဝင်မိသားစုတွေကို စဉ်းစားကြည့်ပါ။ ဥရောပမှာ ဘုရင်တွေဟာ ကိုယ်ပိုင် မိသားစုအမည်ရှိတဲ့ မင်းဆက်တွေမှာ ပါဝင်ကြပါတယ်။"),
    L("Even Myanmar's neighbours changed. Thailand, Laos and Cambodia brought in surnames in the early twentieth century. Myanmar never did.",
      "မြန်မာ့အိမ်နီးချင်းတွေတောင် ပြောင်းလဲခဲ့ကြပါတယ်။ ထိုင်း၊ လာအိုနဲ့ ကမ္ဘောဒီးယားတို့ဟာ ၂၀ ရာစု အစောပိုင်းမှာ မျိုးရိုးအမည်တွေကို စတင်သုံးစွဲခဲ့ကြပါတယ်။ မြန်မာကတော့ ဘယ်တုန်းကမှ မသုံးခဲ့ပါဘူး။"),
    L("So if anyone in Myanmar had a family name, it would be the kings. Let's follow three great dynasties, Bagan, Toungoo and Konbaung, father to son.",
      "ဒါကြောင့် မြန်မာနိုင်ငံမှာ မိသားစုအမည် ရှိခဲ့ရင် ဘုရင်တွေမှာ ရှိမှာပေါ့။ ပုဂံ၊ တောင်ငူနဲ့ ကုန်းဘောင် ဆိုတဲ့ မင်းဆက်ကြီး သုံးခုကို ဖခင်ကနေ သားဆီ လိုက်ကြည့်ကြရအောင်။"),
    L("Our evidence comes from stone inscriptions, the royal chronicles, and the work of historians.",
      "ကျွန်တော်တို့ရဲ့ အထောက်အထားတွေဟာ ကျောက်စာတွေ၊ မင်းဆက်ရာဇဝင်တွေနဲ့ သမိုင်းပညာရှင်တွေရဲ့ လက်ရာတွေက လာပါတယ်။"),
], .5))

# ------------------------------------------------------------------ part 1: Bagan
add("h1", chap("Bagan: the *first* empire", L("Part one: Bagan, the first Burmese empire.", "အပိုင်း ၁ - ပုဂံ၊ ပထမ မြန်မာအင်ပါယာ။"),
               "bagan_sunrise"))

add("bagan_empire", story([
    {"img": "images/map_pagan.png", "years": "AD 1044 – 1287", "title": "The *Bagan* Empire", "ref": REF["map_pagan"]},
], "bagan_dusk", [
    L("The Bagan Empire lasted from AD 1044 to 1287. It was the first kingdom to unite most of the lands of today's Myanmar.",
      "ပုဂံအင်ပါယာဟာ အေဒီ ၁၀၄၄ ကနေ ၁၂၈၇ အထိ တည်ရှိခဲ့ပါတယ်။ ယနေ့ မြန်မာနိုင်ငံရဲ့ နယ်မြေအများစုကို ပထမဆုံး စုစည်းခဲ့တဲ့ နိုင်ငံ ဖြစ်ပါတယ်။",
      "The Bagan Empire lasted from A.D. ten forty-four to twelve eighty-seven. It was the first kingdom to unite most of the lands of today's Myanmar."),
], .35, right=120))

add("bagan_heritage", story([
    {"value": "3,595", "label": "monuments still standing in Bagan", "ref": REF["unesco_bagan"]},
    {"big": "UNESCO World Heritage · *2019*"},
], "bagan_sunrise", [
    L("Its capital left us 3,595 monuments, temples and stupas that still stand more than seven hundred years later.",
      "ယင်းရဲ့ မြို့တော်က ဘုရား၊ စေတီ၊ ဂူဘုရား စတဲ့ အဆောက်အအုံ ၃,၅၉၅ ခုကို ချန်ထားခဲ့ပါတယ်။ နှစ်ပေါင်း ခုနစ်ရာကျော် ကြာတဲ့အထိ ရပ်တည်နေဆဲပါ။",
      "Its capital left us three thousand, five hundred and ninety-five monuments, temples and stupas that still stand more than seven hundred years later."),
    L("In 2019, UNESCO made Bagan a World Heritage Site.", "၂၀၁၉ ခုနှစ်မှာ UNESCO က ပုဂံကို ကမ္ဘာ့အမွေအနှစ်နေရာအဖြစ် သတ်မှတ်ခဲ့ပါတယ်။",
      "In twenty nineteen, UNESCO made Bagan a World Heritage Site."),
], .5))

add("anawrahta", story([
    {"big": "1044: a prince called *Min Saw*", "ref": REF["chron"]},
    tree(["kunhsaw", "anawrahta"], title="Father → son"),
    tree(["kunhsaw", "anawrahta", "sawlu"], title="Father → son → *son*"),
], "shwezigon", [
    L("Our story starts in 1044. A prince named Min Saw takes the throne of Bagan.",
      "ကျွန်တော်တို့ ဇာတ်လမ်းက ၁၀၄၄ ခုနှစ်မှာ စတင်ပါတယ်။ မင်းစော လို့ အမည်ရတဲ့ မင်းသားတစ်ပါး ပုဂံထီးနန်းကို ရယူပါတယ်။",
      "Our story starts in ten forty-four. A prince named Min Saw takes the throne of Bagan."),
    L("You know him as Anawrahta. That is the name history remembers, not his birth name. His father was King Kunhsaw Kyaunghpyu. Min Saw and Kunhsaw: no shared family name.",
      "သူ့ကို အနော်ရထာ လို့ သိကြပါတယ်။ ဒါဟာ သမိုင်းက မှတ်မိတဲ့ နာမည်ပါ၊ မွေးချင်းအမည် မဟုတ်ပါဘူး။ သူ့ဖခင်က ကွမ်းဆော်ကြောင်းဖြူမင်း ပါ။ မင်းစောနဲ့ ကွမ်းဆော် - မျှဝေတဲ့ မိသားစုအမည် မရှိပါဘူး။"),
    L("When Anawrahta died in 1077, his son Sawlu became king. A different name again.",
      "၁၀၇၇ ခုနှစ်မှာ အနော်ရထာ ကွယ်လွန်တော့ သူ့သား စောလူး ဘုရင်ဖြစ်လာပါတယ်။ နာမည် ထပ်ပြီး မတူပြန်ပါဘူး။",
      "When Anawrahta died in ten seventy-seven, his son Sawlu became king. A different name again."),
], .55))

add("kyansittha", story([
    {"big": "Kyansittha: a *title*, not a name", "ref": REF["kyansittha"]},
    {"big": "Even his *father* is debated", "ref": REF["hmannan"]},
], "ananda", [
    L("Then comes one of Bagan's most famous kings: Kyansittha, builder of the Ananda Temple. But his own inscriptions at the Shwezigon Pagoda say that Kyansittha was a title, given to him by Anawrahta.",
      "နောက်တော့ အာနန္ဒာဘုရားကို တည်ခဲ့တဲ့ ပုဂံရဲ့ အကျော်ကြားဆုံး ဘုရင်တစ်ပါး ကျန်စစ်သား ရောက်လာပါတယ်။ ဒါပေမဲ့ ရွှေစည်းခုံဘုရားမှာရှိတဲ့ သူကိုယ်တိုင်ရဲ့ ကျောက်စာတွေအရ ကျန်စစ်သား ဆိုတာ အနော်ရထာ ပေးအပ်ခဲ့တဲ့ ဘွဲ့အမည်တစ်ခုပါ။"),
    L("And here is a twist: the chronicles even doubt whether Anawrahta was his real father. By customary law he was Anawrahta's son, and that was enough.",
      "ဒီမှာ အံ့ဩစရာ တစ်ခုရှိပါတယ်။ အနော်ရထာဟာ သူ့ရဲ့ အရင်း ဖခင် ဟုတ်မဟုတ်ကို ရာဇဝင်တွေကတောင် သံသယ ရှိကြပါတယ်။ ဓလေ့ထုံးတမ်းဥပဒေအရတော့ သူဟာ အနော်ရထာရဲ့ သားပါ၊ ဒါနဲ့ လုံလောက်ခဲ့ပါတယ်။"),
], .55))

add("myazedi", story([
    {"big": "The proof is *written in stone*"},
    tree(["kyansittha", "rajakumar"], title="1113 · the *Myazedi* inscription", ref=REF["unesco"]),
    {"big": "Four languages. *Zero* shared names."},
], "myazedi_rubbing", [
    L("The best proof is literally written in stone.", "အကောင်းဆုံး အထောက်အထားကတော့ ကျောက်ပေါ်မှာ တကယ်ကို ရေးထိုးထားပါတယ်။"),
    L("In 1113, Prince Rajakumar carved the Myazedi inscription in honour of his father, King Kyansittha. UNESCO lists it as world documentary heritage.",
      "၁၁၁၃ ခုနှစ်မှာ ရာဇကုမာရ်မင်းသားဟာ သူ့ဖခင် ကျန်စစ်သားမင်းကို ဂုဏ်ပြုပြီး မြစေတီကျောက်စာကို ရေးထိုးခဲ့ပါတယ်။ UNESCO က ဒါကို ကမ္ဘာ့မှတ်တမ်းအမွေအနှစ်အဖြစ် သတ်မှတ်ထားပါတယ်။",
      "In eleven thirteen, Prince Rajakumar carved the Myazedi inscription in honour of his father, King Kyansittha. UNESCO lists it as world documentary heritage."),
    L("Four languages, one father, one son, and not a single shared name.",
      "ဘာသာစကား လေးမျိုး၊ ဖခင်တစ်ယောက်၊ သားတစ်ယောက်၊ မျှဝေတဲ့ နာမည် တစ်လုံးမှ မပါပါဘူး။"),
], .55))

add("later_bagan", story([
    tree(["kyansittha", "alaungsithu", "narathu"], rels=["grandson", "son"], ref=REF["zata"]),
    tree(["narapatisithu", "htilominlo", "kyaswa"], title="Three kings in a *row*"),
    {"big": "A temple with his *own name*"},
], "htilominlo", [
    L("Kyansittha's grandson was born Zeyathura Sithu. History calls him Alaungsithu. His son was Narathu.",
      "ကျန်စစ်သားရဲ့ မြေးကို ဇေယျသူရ စည်သူ လို့ နာမည်ပေးခဲ့ပါတယ်။ သမိုင်းက သူ့ကို အလောင်းစည်သူ လို့ ခေါ်ပါတယ်။ သူ့သားကတော့ နရသူ ပါ။"),
    L("Later came three kings in a row, father to son: Narapatisithu, Htilominlo, and Kyaswa.",
      "နောက်ပိုင်းမှာ ဖခင်ကနေ သားဆီ ဆက်တိုက် ဘုရင်သုံးပါး ရှိခဲ့ပါတယ် - နရပတိစည်သူ၊ ထီးလိုမင်းလို နဲ့ ကျစွာ။"),
    L("Htilominlo even built a temple named after himself. It still stands in Bagan today. But his son did not inherit the name. He was simply Kyaswa.",
      "ထီးလိုမင်းလိုဟာ သူ့နာမည်နဲ့ ဘုရားတစ်ဆူတောင် တည်ခဲ့ပါတယ်။ ဒီနေ့အထိ ပုဂံမှာ ရှိနေဆဲပါ။ ဒါပေမဲ့ သူ့သားက အဲဒီနာမည်ကို အမွေမဆက်ခံပါဘူး။ ကျစွာ လို့သာ ခေါ်ပါတယ်။"),
], .55))

add("tribhuvana", story([
    {"big": "Wait… some kings *shared* a name?"},
    {"value": "Sri Tribhuvanaditya", "label": "“Sun of the three worlds”", "ref": REF["styles"]},
    {"big": "A *title*, like “Your Majesty”"},
], "bagan_dusk", [
    L("Wait. Some Bagan kings did share a few words.", "ခဏနေပါဦး။ ပုဂံဘုရင်အချို့ဟာ စကားလုံးအချို့ကို မျှဝေသုံးစွဲခဲ့ကြပါတယ်။"),
    L("Kyansittha, Kyaswa and others used the royal style Sri Tribhuvanaditya, meaning sun of the three worlds.",
      "ကျန်စစ်သား၊ ကျစွာ နဲ့ အခြားဘုရင်တွေဟာ \"သုံးလောကရဲ့ နေမင်း\" လို့ အဓိပ္ပာယ်ရတဲ့ သီရိတြိဘုဝနာဒိတျ ဆိုတဲ့ ဘွဲ့တော်ကို သုံးခဲ့ကြပါတယ်။"),
    L("But that was a title of office, like Your Majesty, used by king after king. It was never a family name for their children.",
      "ဒါပေမဲ့ ဒါဟာ \"အရှင်မင်းကြီး\" လိုမျိုး ဘုရင်တစ်ပါးပြီး တစ်ပါး သုံးခဲ့တဲ့ ရာထူးဘွဲ့ပါ။ သူတို့ရဲ့ သားသမီးတွေအတွက် မိသားစုအမည် ဘယ်တော့မှ မဖြစ်ခဲ့ပါဘူး။"),
], .5))

# ------------------------------------------------------------------ part 2: Toungoo
add("h2", chap("Toungoo: the *brother* king", L("Part two: Toungoo.", "အပိုင်း ၂ - တောင်ငူ။"), "kanbawzathadi"))

add("toungoo_empire", story([
    {"img": "images/map_toungoo.png", "years": "AD 1510 – 1752", "title": "The *Toungoo* Empire", "ref": REF["map_toungoo"]},
], "kanbawzathadi", [
    L("The Toungoo dynasty ruled from AD 1510 to 1752. Under a king you will meet in a moment, it became one of the largest empires in Southeast Asian history.",
      "တောင်ငူမင်းဆက်ဟာ အေဒီ ၁၅၁၀ ကနေ ၁၇၅၂ အထိ အုပ်ချုပ်ခဲ့ပါတယ်။ ခဏနေရင် တွေ့ရမယ့် ဘုရင်တစ်ပါး လက်ထက်မှာ အရှေ့တောင်အာရှသမိုင်းရဲ့ အကြီးဆုံး အင်ပါယာတွေထဲက တစ်ခု ဖြစ်လာခဲ့ပါတယ်။",
      "The Toungoo dynasty ruled from A.D. fifteen ten to seventeen fifty-two. Under a king you will meet in a moment, it became one of the largest empires in Southeast Asian history."),
], .3, right=120))

add("toungoo_palace", story([
    {"big": "Kanbawzathadi *Palace*, Bago", "ref": REF["kanbawza"]},
    {"big": "Built *1556* · rebuilt *1992*"},
], "kanbawzathadi", [
    L("Its capital moved to Pegu, today's Bago. There, in 1556, the king built the Kanbawzathadi Palace.",
      "မြို့တော်ကို ယနေ့ ပဲခူးမြို့ ဖြစ်တဲ့ ဟံသာဝတီကို ရွှေ့ခဲ့ပါတယ်။ အဲဒီမှာ ၁၅၅၆ ခုနှစ်မှာ ဘုရင်က ကမ္ဘောဇသာဒီ နန်းတော်ကို တည်ဆောက်ခဲ့ပါတယ်။",
      "Its capital moved to Pegu, today's Bago. There, in fifteen fifty-six, the king built the Kanbaw-za-tha-dee Palace."),
    L("It burned down in 1599. Archaeologists later found its old teak pillars, and it was rebuilt on the original site in 1992. You can visit it today.",
      "၁၅၉၉ ခုနှစ်မှာ မီးလောင်ပျက်စီးခဲ့ပါတယ်။ နောက်ပိုင်း ရှေးဟောင်းသုတေသီတွေက မူလ ကျွန်းတိုင်တွေကို တူးဖော်တွေ့ရှိခဲ့ပြီး ၁၉၉၂ ခုနှစ်မှာ မူလနေရာမှာပဲ ပြန်လည်တည်ဆောက်ခဲ့ပါတယ်။ ဒီနေ့ သွားရောက်လည်ပတ်နိုင်ပါတယ်။",
      "It burned down in fifteen ninety-nine. Archaeologists later found its old teak pillars, and it was rebuilt on the original site in nineteen ninety-two. You can visit it today."),
], .5))

add("toungoo", story([
    tree(["mingyinyo", "tabinshwehti"], title="1530 · Toungoo", ref=REF["mahayaza"]),
    {"big": "His best friend: *Ye Htut*"},
    {"value": "Bayinnaung", "label": "= “King's Elder Brother”", "ref": REF["harvey"]},
    {"big": "A famous name that is a *relationship*"},
], "kanbawzathadi", [
    L("Fast forward to 1530. In Toungoo, King Mingyi Nyo dies, and his son Tabinshwehti takes the throne. Again, father and son share nothing.",
      "၁၅၃၀ ခုနှစ်ကို ကျော်သွားကြရအောင်။ တောင်ငူမှာ မင်းကြီးညို ကွယ်လွန်ပြီး သူ့သား တပင်ရွှေထီး နန်းတက်ပါတယ်။ ဖခင်နဲ့ သား ထပ်ပြီး ဘာမှ မတူပါဘူး။",
      "Fast forward to fifteen thirty. In Toungoo, King Mingyi Nyo dies, and his son Tabinshwehti takes the throne. Again, father and son share nothing."),
    L("Tabinshwehti grew up with a boy named Ye Htut. Ye Htut married the king's sister and became his greatest general.",
      "တပင်ရွှေထီးဟာ ရဲထွတ် လို့ခေါ်တဲ့ ကောင်လေးတစ်ယောက်နဲ့ အတူ ကြီးပြင်းခဲ့ပါတယ်။ ရဲထွတ်ဟာ ဘုရင့်နှမနဲ့ လက်ထပ်ပြီး သူ့ရဲ့ အကြီးမြတ်ဆုံး စစ်သူကြီး ဖြစ်လာပါတယ်။"),
    L("The king gave him a new name: Bayinnaung, which means the King's Elder Brother.",
      "ဘုရင်က သူ့ကို နာမည်သစ်တစ်ခု ပေးပါတယ် - ဘုရင့်နောင်၊ ဆိုလိုတာက ဘုရင့်အစ်ကို ပါ။"),
    L("So one of the most famous names in Myanmar's history is not a family name at all. It describes a relationship.",
      "ဒါကြောင့် မြန်မာ့သမိုင်းမှာ အကျော်ကြားဆုံး နာမည်တစ်ခုဟာ မိသားစုအမည် လုံးဝ မဟုတ်ပါဘူး။ ဆက်ဆံရေး တစ်ခုကို ဖော်ပြတာပါ။"),
], .55))

add("toungoo2", story([
    tree(["bayinnaung", "nanda"], ref=REF["hmannan"]),
    tree(["bayinnaung", "nyaungyan", "anaukpetlun"]),
    {"big": "Ye Htut → Shin Thissa → *Thakin Lat*"},
], "kanbawzathadi", [
    L("Bayinnaung's son Nanda became the next king.", "ဘုရင့်နောင်ရဲ့ သား နန္ဒ ဟာ နောက်ဘုရင် ဖြစ်လာပါတယ်။"),
    L("Another son, born Shin Thissa, became King Nyaungyan. And his son, born Thakin Lat, became King Anaukpetlun.",
      "ရှင်သစ္စာ လို့ နာမည်ပေးခံရတဲ့ နောက်ထပ်သားတစ်ပါးက ညောင်ရမ်းမင်း ဖြစ်လာပါတယ်။ သူ့သား သခင်လတ် ကတော့ အနောက်ဖက်လွန်မင်း ဖြစ်လာပါတယ်။"),
    L("Three generations: Ye Htut, Shin Thissa, Thakin Lat. Three kings, three royal names, and no family name.",
      "မျိုးဆက်သုံးဆက် - ရဲထွတ်၊ ရှင်သစ္စာ၊ သခင်လတ်။ ဘုရင်သုံးပါး၊ ဘွဲ့အမည် သုံးမျိုး၊ မိသားစုအမည် မရှိပါဘူး။"),
], .6, pos="center 30%"))

# ------------------------------------------------------------------ part 3: Konbaung
add("h3", chap("Konbaung: the *last* dynasty", L("Part three: Konbaung, the last dynasty.", "အပိုင်း ၃ - ကုန်းဘောင်၊ နောက်ဆုံး မင်းဆက်။"),
               "shwebo_palace"))

add("konbaung_empire", story([
    # the Konbaung map (Commons) stayed rate-limited, so this card uses Shwebo Palace, Alaungpaya's first capital
    {"big": "*AD 1752–1885*: the Konbaung Empire", "small": "11 kings · 133 years", "ref": "Wikipedia: _Konbaung dynasty_ · Photo: Shwebo Palace, Alaungpaya's first capital"},
], "shwebo_palace", [
    L("The Konbaung dynasty, Myanmar's last, ruled from AD 1752 to 1885: eleven kings in 133 years.",
      "မြန်မာ့နောက်ဆုံး မင်းဆက်ဖြစ်တဲ့ ကုန်းဘောင်မင်းဆက်ဟာ အေဒီ ၁၇၅၂ ကနေ ၁၈၈၅ အထိ အုပ်ချုပ်ခဲ့ပါတယ်။ နှစ်ပေါင်း ၁၃၃ နှစ်အတွင်း ဘုရင် ၁၁ ပါး ရှိခဲ့ပါတယ်။",
      "The Konbaung dynasty, Myanmar's last, ruled from A.D. seventeen fifty-two to eighteen eighty-five: eleven kings in a hundred and thirty-three years."),
], .3))

add("mandalay", story([
    {"big": "Mandalay *Palace*", "ref": REF["mandalay"]},
    {"big": "Built *1857* · rebuilt in the *1990s*"},
], "mandalay_palace", [
    L("Its last great capital was Mandalay. King Mindon began building the city and its palace in 1857.",
      "နောက်ဆုံး မြို့တော်ကြီးကတော့ မန္တလေး ဖြစ်ပါတယ်။ မင်းတုန်းမင်းက ၁၈၅၇ ခုနှစ်မှာ မြို့တော်နဲ့ နန်းတော်ကို စတင်တည်ဆောက်ခဲ့ပါတယ်။",
      "Its last great capital was Mandalay. King Mindon began building the city and its palace in eighteen fifty-seven."),
    L("The palace was destroyed in World War Two and rebuilt in the 1990s. Its walls and moat still surround the heart of the city today.",
      "နန်းတော်ဟာ ဒုတိယကမ္ဘာစစ်အတွင်း ပျက်စီးခဲ့ပြီး ၁၉၉၀ ပြည့်လွန်နှစ်တွေမှာ ပြန်လည်တည်ဆောက်ခဲ့ပါတယ်။ မြို့ရိုးနဲ့ ကျုံးတွေက ဒီနေ့အထိ မြို့ရဲ့ အလယ်ဗဟိုကို ဝန်းရံထားဆဲပါ။",
      "The palace was destroyed in World War Two and rebuilt in the nineteen nineties. Its walls and moat still surround the heart of the city today."),
], .5))

add("alaungpaya", story([
    {"big": "1752: a village headman, *Aung Zeya*", "ref": REF["brit_alaung"]},
    {"value": "Alaungpaya", "label": "= “future Buddha”"},
    tree(["alaungpaya", "hsinbyushin"]),
    {"value": "Hsinbyushin", "label": "= “Lord of the White Elephant”"},
], "shwebo_palace", [
    L("In 1752, a village headman named Aung Zeya, from Moksobo, today's Shwebo, rose up and founded a new dynasty.",
      "၁၇၅၂ ခုနှစ်မှာ ယနေ့ ရွှေဘိုမြို့ ဖြစ်တဲ့ မုဆိုးဘိုရွာက ရွာသူကြီး အောင်ဇေယျ ဟာ ထကြွပြီး မင်းဆက်သစ်တစ်ခုကို တည်ထောင်ခဲ့ပါတယ်။",
      "In seventeen fifty-two, a village headman named Aung Zeya, from Moksobo, today's Shwebo, rose up and founded a new dynasty."),
    L("He took the name Alaungpaya, often translated as future Buddha.",
      "သူဟာ အလောင်းဘုရား ဆိုတဲ့ အမည်ကို ခံယူခဲ့ပါတယ်။ \"ဘုရားလောင်း\" လို့ မကြာခဏ ဘာသာပြန်ကြပါတယ်။"),
    L("His son, born Maung Ywa, became King Hsinbyushin.", "မောင်ရွ လို့ နာမည်ပေးခံရတဲ့ သူ့သားက ဆင်ဖြူရှင်မင်း ဖြစ်လာပါတယ်။"),
    L("Hsinbyushin means Lord of the White Elephant. Even the kings' names were titles.",
      "ဆင်ဖြူရှင် ဆိုတာ ဆင်ဖြူတော်ရဲ့ အရှင် လို့ အဓိပ္ပာယ်ရပါတယ်။ ဘုရင်တွေရဲ့ နာမည်တွေတောင် ဘွဲ့တွေပါပဲ။"),
], .55))

add("grandpa", story([
    {"big": "A king remembered as *Grandpa*"},
    {"value": "Bodawpaya", "label": "= “Royal Grandfather”", "ref": REF["quest"]},
    tree(["bodawpaya", "bagyidaw"], rels=["grandson"]),
    {"big": "Named after *family roles*"},
], "mingun", [
    L("Now my favourite. Alaungpaya's son Maung Shwe Waing, who began the giant Mingun Pagoda, is remembered as Bodawpaya.",
      "အခု ကျွန်တော် အကြိုက်ဆုံး တစ်ခု။ မင်းကွန်းဘုရားကြီးကို စတင်တည်ခဲ့တဲ့ အလောင်းဘုရားရဲ့ သား မောင်ရွှေဝိုင်း ကို ဘိုးတော်ဘုရား လို့ မှတ်မိကြပါတယ်။"),
    L("Bodawpaya means royal grandfather.", "ဘိုးတော်ဘုရား ဆိုတာ တော်ဝင်အဘိုး လို့ အဓိပ္ပာယ်ရပါတယ်။"),
    L("Why grandfather? Because the next king, Bagyidaw, was his grandson. And Bagyidaw means royal elder uncle, because he was the uncle of a later king, Mindon.",
      "ဘာကြောင့် အဘိုးလဲ။ နောက်ဘုရင် ဘကြီးတော် ဟာ သူ့မြေး ဖြစ်လို့ပါ။ ဘကြီးတော် ဆိုတာကလည်း တော်ဝင်ဦးကြီး လို့ အဓိပ္ပာယ်ရပါတယ်။ နောက်ပိုင်းဘုရင် မင်းတုန်းရဲ့ ဦးလေး ဖြစ်လို့ပါ။"),
    L("Imagine being remembered in history as Grandpa. No surname needed.",
      "သမိုင်းမှာ \"အဘိုး\" လို့ မှတ်မိခံရတာကို စိတ်ကူးကြည့်ပါ။ မျိုးရိုးအမည် မလိုပါဘူး။"),
], .55))

add("last_three", story([
    tree(["tharrawaddy", "mindon", "thibaw"], lit=1, title="The *last* three kings", ref=REF["konbaungset"]),
    tree(["tharrawaddy", "mindon", "thibaw"], lit=2, title="The *last* three kings", ref=REF["konbaungset"]),
    tree(["tharrawaddy", "mindon", "thibaw"], lit=3, title="The *last* three kings", ref=REF["konbaungset"]),
    {"big": "Khin. Lwin. *Yay Set.*"},
], "mandalay_palace", [
    L("And now, the last three kings, father to son. Tharrawaddy was born Maung Khin.",
      "အခု နောက်ဆုံးဘုရင် သုံးပါး၊ ဖခင်ကနေ သားဆီ။ သာယာဝတီမင်းရဲ့ မွေးချင်းအမည်က မောင်ခင် ပါ။"),
    L("His son Mindon was born Maung Lwin.", "သူ့သား မင်းတုန်းမင်းရဲ့ မွေးချင်းအမည်က မောင်လွင် ပါ။"),
    L("And Mindon's son, the last king of Myanmar, Thibaw, was born Maung Yay Set.",
      "မင်းတုန်းရဲ့ သား၊ မြန်မာ့နောက်ဆုံးဘုရင် သီပေါမင်းရဲ့ မွေးချင်းအမည်ကတော့ မောင်ရေစက် ပါ။"),
    L("Khin, Lwin, Yay Set. Three generations, and still no family name.",
      "ခင်၊ လွင်၊ ရေစက်။ မျိုးဆက်သုံးဆက်၊ မိသားစုအမည် မရှိသေးပါဘူး။"),
], .6))

add("exile", story([
    {"big": "1885: the *last* king", "ref": REF["brit_thibaw"]},
    {"count": 841, "suf": " years", "label": "1044 → 1885 · zero family names"},
], "thibaw", [
    L("In 1885, the British took Mandalay. Thibaw was sent into exile in Ratnagiri, India, where he died in 1916.",
      "၁၈၈၅ ခုနှစ်မှာ ဗြိတိသျှတွေ မန္တလေးကို သိမ်းယူခဲ့ပါတယ်။ သီပေါမင်းကို အိန္ဒိယနိုင်ငံ ရတနာဂီရိကို ပြည်နှင်ခဲ့ပြီး ၁၉၁၆ ခုနှစ်မှာ အဲဒီမှာပဲ ကွယ်လွန်ခဲ့ပါတယ်။",
      "In eighteen eighty-five, the British took Mandalay. Thibaw was sent into exile in Ratnagiri, India, where he died in nineteen sixteen."),
    L("From Anawrahta in 1044 to Thibaw in 1885: more than eight hundred and forty years, three great dynasties, and not one family name.",
      "၁၀၄၄ ခုနှစ် အနော်ရထာကနေ ၁၈၈၅ ခုနှစ် သီပေါအထိ - နှစ်ပေါင်း ရှစ်ရာ လေးဆယ်ကျော်၊ မင်းဆက်ကြီး သုံးဆက်၊ မိသားစုအမည် တစ်ခုမှ မရှိပါဘူး။",
      "From Anawrahta in ten forty-four to Thibaw in eighteen eighty-five: more than eight hundred and forty years, three great dynasties, and not one family name."),
], .5, pos="72% 30%"))

# ------------------------------------------------------------------ what historians say
add("historians", story([
    {"big": "Titles, yes. Surnames, *no*.", "ref": REF["tmu"]},
    {"big": "1885: the titles *vanished*"},
    {"value": "U Nu · U Thant", "label": "short, one-syllable names", "ref": REF["houghton"]},
    {"big": "Then names grew *longer*", "ref": REF["tmu"]},
], "mandalay_palace", [
    L("So what do historians say? Historian Thant Myint-U, in his 2001 book The Making of Modern Burma, explains that the Burmese cared a lot about names and titles, but had no surname system.",
      "ဒါဆို သမိုင်းပညာရှင်တွေက ဘာပြောလဲ။ သမိုင်းပညာရှင် သန့်မြင့်ဦး ရဲ့ ၂၀၀၁ ခုနှစ်ထုတ် The Making of Modern Burma စာအုပ်မှာ မြန်မာတွေဟာ နာမည်နဲ့ ဘွဲ့တွေကို အလေးထားကြပေမဲ့ မျိုးရိုးအမည်စနစ် မရှိခဲ့ဘူးလို့ ရှင်းပြထားပါတယ်။",
      "So what do historians say? Historian Thant Myint-U, in his two thousand and one book The Making of Modern Burma, explains that the Burmese cared a lot about names and titles, but had no surname system."),
    L("Under the kings, your title told people who you were. When the monarchy fell in 1885, that whole system of royal titles disappeared.",
      "ဘုရင်တွေလက်ထက်မှာ သင့်ရဲ့ ဘွဲ့က သင် ဘယ်သူလဲဆိုတာ ပြောပြပါတယ်။ ၁၈၈၅ ခုနှစ်မှာ ဘုရင်စနစ် ပြိုလဲသွားတော့ တော်ဝင်ဘွဲ့စနစ် တစ်ခုလုံး ပျောက်ကွယ်သွားပါတယ်။",
      "Under the kings, your title told people who you were. When the monarchy fell in eighteen eighty-five, that whole system of royal titles disappeared."),
    L("Most people were left with short, one-syllable names, like U Nu and U Thant.",
      "လူအများစုမှာ ဦးနု၊ ဦးသန့် လိုမျိုး တစ်လုံးတည်းသော တိုတောင်းတဲ့ နာမည်တွေသာ ကျန်ခဲ့ပါတယ်။"),
    L("Thant Myint-U argues that this is one reason Burmese names grew longer in the twentieth century.",
      "ဒါဟာ မြန်မာနာမည်တွေ ၂၀ ရာစုမှာ ပိုရှည်လာရတဲ့ အကြောင်းရင်း တစ်ခုလို့ သန့်မြင့်ဦးက ဆိုပါတယ်။"),
], .55))

add("aungsan", story([
    tree(["phasuu", "aungsan", "suukyi"], rels=["son", "daughter"], ref=REF["names"]),
    {"big": "A parent's name, but *not* a surname"},
], "aung_san", [
    L("Look at Aung San, the father of Myanmar's independence. His parents were simply Pha and Suu. He was born Htain Lin, and later chose the name Aung San.",
      "မြန်မာ့လွတ်လပ်ရေးဖခင် အောင်ဆန်းကို ကြည့်ပါ။ သူ့မိဘတွေရဲ့ နာမည်က ဖာ နဲ့ စု ပဲ ဖြစ်ပါတယ်။ သူ့မွေးချင်းအမည်က ထိန်လင်း ဖြစ်ပြီး နောက်မှ အောင်ဆန်း ဆိုတဲ့ နာမည်ကို ရွေးချယ်ခဲ့ပါတယ်။"),
    L("His daughter Aung San Suu Kyi carries her father's name, her grandmother's and her mother's. Many families do this today. But it is still a personal name, not a surname.",
      "သူ့သမီး အောင်ဆန်းစုကြည် ရဲ့ နာမည်မှာ ဖခင်၊ အဖွားနဲ့ မိခင်တို့ရဲ့ နာမည်တွေ ပါဝင်ပါတယ်။ ဒီနေ့ မိသားစု အများအပြား ဒီလိုလုပ်ကြပါတယ်။ ဒါပေမဲ့ ဒါဟာ ကိုယ်ပိုင်နာမည်သာ ဖြစ်ပြီး မျိုးရိုးအမည် မဟုတ်ပါဘူး။"),
], .6, pos="center 25%"))

# ------------------------------------------------------------------ the question to end on
add("end", story([
    {"big": "Nearly *1,000 years*. No surnames."},
    {"big": "If you had to *pick* one…"},
    {"big": "What would *yours* be?"},
], "bagan_sunrise", [
    L("So almost a thousand years after Anawrahta, most people in Myanmar still have no surname. And for many, that is part of who they are.",
      "ဒါကြောင့် အနော်ရထာ နောက်ပိုင်း နှစ်ပေါင်း တစ်ထောင်နီးပါး ကြာတဲ့အထိ မြန်မာလူအများစုမှာ မျိုးရိုးအမည် မရှိသေးပါဘူး။ လူအများအတွက်တော့ ဒါဟာ သူတို့ရဲ့ ဝိသေသ တစ်စိတ်တစ်ပိုင်း ဖြစ်ပါတယ်။"),
    L("But here's my question. If Myanmar made everyone choose a surname tomorrow, what would yours be?",
      "ဒါပေမဲ့ ကျွန်တော့်မေးခွန်းက ဒါပါ။ မနက်ဖြန်ကစပြီး မြန်မာနိုင်ငံက လူတိုင်းကို မျိုးရိုးအမည် ရွေးခိုင်းရင် သင့်မျိုးရိုးအမည်က ဘာဖြစ်မလဲ။"),
    L("A king's name? Your village? Your grandmother's name? Tell me in the comments.",
      "ဘုရင့်နာမည်လား။ သင့်ရွာလား။ သင့်အဖွားရဲ့ နာမည်လား။ comment မှာ ပြောပြပါ။"),
], .5))

S = [sc for _, sc in NEW]
IDX = {n: i for i, (n, _) in enumerate(NEW)}
for nm, label in [("open", "What if you had no surname?"), ("h1", "Bagan"), ("myazedi", "Proof in stone: the Myazedi inscription"),
                  ("h2", "Toungoo"), ("h3", "Konbaung"), ("mandalay", "Mandalay Palace"), ("last_three", "The last king, Thibaw"), ("historians", "What historians say"),
                  ("end", "Your turn")]:
    S[IDX[nm]]["chapter_label"] = label

ep = {
    "id": "08-no-surnames-bagan",
    "title": "No surnames since Bagan",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "short_endcard_title": "No surnames since Bagan",
    "theme": "punch",
    "author_intro": False,
    "music": {"style": "pulse", "level_lufs": -27},
    "burn_english_long": True,
    # Shorts-style subtitles everywhere: one short phrase at a time, English above big bold Burmese, fast zoom in and out
    "subtitle_pop": True,
    "subtitle_my_bold": True,
    "subtitle_chunk": 30,
    "subtitle_en_chunk": 42,
    "subtitle_scale": 1.25,
    "subtitle_my_scale": 1.9,
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.06,
                 "gap_scale": 0.8, "lead": 0.15,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": [],
    "thumbnail": {"form": True, "bg": bg("thibaw", .1), "photo_pos": "92% 22%", "photo_size": "205% auto", "caption": "King Thibaw, 1885", "headline": "No surname|for 1,000 years?",
                  "form_rows": [["Name", "King Thibaw"], ["Born as", "Maung Yay Set"], ["Father", "King Mindon"]],
                  "form_title": "Royal register · 1878", "stamp": "NONE", "stamp_my": "မရှိ"},
    "sources": [
        "Thant Myint-U, The Making of Modern Burma (Cambridge University Press, 2001).",
        "UNESCO Memory of the World: Myazedi Quadrilingual Stone Inscription (Myanmar nomination, 2014). https://media.unesco.org/sites/default/files/webform/mow001/myanmar_myazedi_quadrilingual_stone_inscription_en.pdf",
        "G. Coedès, The Making of South East Asia (1966): Kyansittha's name as a title in his Shwezigon inscriptions.",
        "G. E. Harvey, History of Burma (1925).",
        "U Thein Tin & Nyo Mya, The Quest for Konbaung (2003).",
        "Royal chronicles: Zatadawbon Yazawin; U Kala, Maha Yazawin (1724); Hmannan Yazawin (1832); U Maung Maung Tin, Konbaung Set Maha Yazawin (1905).",
        "B. Houghton, Journal of the Royal Asiatic Society (July 1897), on one- and two-syllable Burmese names.",
        "Encyclopaedia Britannica: \"Alaungpaya\", \"Thibaw\". https://www.britannica.com/biography/Thibaw",
        "Wikipedia: \"Burmese names\", \"Anawrahta\", \"Kyansittha\", \"Alaungsithu\", \"Htilominlo\", \"Bayinnaung\", \"Nyaungyan Min\", \"Bodawpaya\", \"Bagyidaw\", \"Mindon Min\", \"Thibaw Min\" (with the chronicle and historian citations listed there). https://en.wikipedia.org/wiki/Burmese_names",
        "Full claim-by-claim fact check: RESEARCH.md in the project files.",
        "Photos: Wikimedia Commons (see images/CREDITS.md). Animations and music: original.",
    ],
    "upload": {
        "titles": [
            "No Surnames for 1,000 Years: The Burmese Kings Who Had No Family Name",
            "Why Myanmar Has No Surnames: From Bagan to the Last King, Thibaw",
            "What If You Had No Surname? 1,000 Years of Burmese Kings",
        ],
        "description": ("What if you had no surname? In Myanmar that's normal, and it was normal even for the kings.\n\n"
                        "We follow three great dynasties, Bagan, Toungoo and Konbaung, father to son, from Anawrahta (born Min Saw) "
                        "in 1044 to the last king, Thibaw (born Maung Yay Set), in 1885. Evidence: the 1113 Myazedi inscription, the "
                        "royal chronicles, and historians including Thant Myint-U, G. Coedès and G. E. Harvey. Plus: why Bayinnaung means "
                        "\"King's Elder Brother\", and the king remembered as \"Grandpa\".\n\n"
                        "YOUR TURN: if Myanmar made everyone choose a surname tomorrow, what would yours be? Tell us in the comments.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": "Narration: AI voice. Music: original. Visuals: openly licensed photos (Wikimedia Commons) and original animations.",
        "tags": ["Burmese names", "Myanmar names", "no surname", "Burmese kings", "Myanmar history", "Bagan", "Pagan dynasty",
                 "Toungoo dynasty", "Konbaung dynasty", "King Thibaw", "Anawrahta", "Bayinnaung", "Kyansittha", "Myazedi inscription",
                 "Burmese history", "Myanmar culture", "Burma history", "why Burmese have no surname"],
        "hashtags": ["#Myanmar", "#Burma", "#History", "#Names", "#DidYouKnow"],
    },
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(l["en"].split()) for s in S for l in s["lines"])
print(f"{len(S)} scenes, {words} words (about {words / 150:.1f} min)")
for s in S:  # every reveal beat needs a narration line
    if len(s.get("items", [])) > len(s["lines"]):
        print("  WARNING: more beats than lines in a scene:", s["items"][0])

# photo credits list, regenerated from credits.json every run
used = sorted({s["bg"]["src"].split("/")[-1].rsplit(".", 1)[0] for s in S if s.get("bg")} |
              {it["img"].split("/")[-1].rsplit(".", 1)[0] for s in S for it in s.get("items", []) if isinstance(it, dict) and it.get("img")} |
              {"thibaw"})
rows = [f"| {k} | {C[k]['full']} |" for k in used if k in C]
(HERE / "images" / "CREDITS.md").write_text(
    "# Image credits (Episode 08 and Shorts pack 02)\n\nAll images come from Wikimedia Commons and are used under the licences shown. "
    "Photos were resized and darkened behind on-screen text. The maps are shown unaltered, in a frame.\n\n| File | Credit |\n|---|---|\n"
    + "\n".join(rows) + "\n", encoding="utf-8")
