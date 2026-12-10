"""Episode 09: The world's largest book is made of stone. Builds episode.json.

A curiosity-led history episode about the Kuthodaw Pagoda in Mandalay: King Mindon's 729 marble pages of the Tipitaka
(carved 1860-1868), the 1871 Fifth Buddhist Council, the gold ink that vanished after 1885, the 1900 printed edition,
the Sixth Council (1954-56), and the twist next door: Sandamuni's 1,774 slabs.

Every claim is checked in RESEARCH.md, and every piece of evidence names its source on screen (a citation chip).
The three formula Shorts live in episodes/shorts-03-stone-book and reuse these photos and citations.

Build with:  python3 pipeline/build.py episodes/09-world-largest-book
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from stone import REF, say  # noqa: E402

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


# ------------------------------------------------------------------ cold open
add("open", story([
    {"big": "A book you can *walk inside*"},
    {"value": "1.5 m", "label": "the height of one page"},
    {"value": "729", "label": "pages, every one of them marble"},
], "corridor", [
    L("What if a book was so big that you could walk inside it?",
      "စာအုပ်တစ်အုပ်က အရမ်းကြီးလို့ အထဲကို လမ်းလျှောက်ဝင်လို့ရရင် ဘယ်လိုနေမလဲ။"),
    L("Its pages are not paper. Each page is a slab of marble, one and a half metres tall.",
      "သူ့စာမျက်နှာတွေက စက္ကူ မဟုတ်ပါဘူး။ စာမျက်နှာ တစ်ခုစီဟာ အမြင့် တစ်မီတာခွဲရှိတဲ့ စကျင်ကျောက်ပြား တစ်ချပ်ပါ။"),
    L("And there are 729 of them. It stands in Mandalay, and people call it the world's largest book.",
      "အဲဒီလို ကျောက်ပြား ၇၂၉ ချပ် ရှိပါတယ်။ မန္တလေးမှာ ရှိပြီး လူတွေက ကမ္ဘာ့အကြီးဆုံး စာအုပ်လို့ ခေါ်ကြပါတယ်။",
      "And there are seven hundred and twenty-nine of them. It stands in Mandalay, and people call it the world's largest book."),
], .5, brand=False))

add("title", {"type": "hook", "brand": False, "plain": True, "bg": bg("aerial", .42), "kicker": "Myanmar · History",
              "big": "The world's largest book is made of *stone*", "sub": "King Mindon's 729 marble pages, Mandalay",
              "size": 104, "size_v": 84,
              "lines": [L("Today: who carved it, how long it took, where its gold went, and why it might not even be the biggest.",
                          "ဒီနေ့ - ဘယ်သူ ထွင်းခဲ့သလဲ၊ ဘယ်လောက် ကြာခဲ့သလဲ၊ ရွှေတွေ ဘယ်ရောက်သွားသလဲ၊ ပြီးတော့ ဒါဟာ အကြီးဆုံး ဟုတ်ချင်မှ ဟုတ်မယ်ဆိုတာ ကြည့်ကြမယ်။")]})

add("setup", story([
    {"big": "Kuthodaw Pagoda, *Mandalay*"},
    {"big": "729 white shrines, *one stone* in each"},
    {"big": "The whole *Tipitaka*", "ref": REF["kuthodaw"]},
], "aerial2", [
    L("This is the Kuthodaw Pagoda, at the foot of Mandalay Hill.",
      "ဒါကတော့ မန္တလေးတောင်ခြေက ကုသိုလ်တော်ဘုရားပါ။"),
    L("Around a golden stupa stand 729 small white shrines in neat rows. Inside each one is a single stone page.",
      "ရွှေစေတီတော်ကို ဝန်းရံပြီး ဖြူဖွေးတဲ့ ကျောက်စာဂူလေး ၇၂၉ ဆူ တန်းစီနေပါတယ်။ ဂူတစ်ဆူစီထဲမှာ ကျောက်စာမျက်နှာ တစ်ချပ်စီ ရှိပါတယ်။",
      "Around a golden stupa stand seven hundred and twenty-nine small white shrines in neat rows. Inside each one is a single stone page."),
    L("Together they hold the Tipitaka, the entire Pali canon of Theravada Buddhism.",
      "အားလုံးပေါင်းလိုက်ရင် ထေရဝါဒ ဗုဒ္ဓဘာသာရဲ့ ပါဠိကျမ်းဂန် အပြည့်အစုံဖြစ်တဲ့ ပိဋကတ်သုံးပုံ ဖြစ်ပါတယ်။"),
], .5))

# ------------------------------------------------------------------ part 1: why carve a book in stone?
add("h1", chap("Why carve a book in *stone*?", L("Part one: why would a king carve a book in stone?",
                                                  "အပိုင်း ၁ - ဘုရင်တစ်ပါးက စာအုပ်ကို ဘာကြောင့် ကျောက်ပေါ်မှာ ထွင်းခဲ့တာလဲ။"), "stupa_gold"))

add("why", story([
    {"img": "images/mindon.jpg", "years": "AD 1853 – 1878", "title": "King *Mindon*", "ref": REF["mindon"]},
    {"big": "1852: the British take *Lower Burma*"},
    {"img": "images/palmleaf.jpg", "title": "Palm leaves: *insects*, heat, copying errors"},
    {"value": "5,000", "label": "years: how long it was meant to last"},
], "rows_blue", [
    L("The king was Mindon, who ruled from 1853 to 1878. In 1857 he founded a new royal capital: Mandalay.",
      "အဲဒီဘုရင်ကတော့ ၁၈၅၃ ကနေ ၁၈၇၈ အထိ စိုးစံခဲ့တဲ့ မင်းတုန်းမင်းပါ။ ၁၈၅၇ မှာ မန္တလေးကို နေပြည်တော်သစ်အဖြစ် တည်ထောင်ခဲ့ပါတယ်။",
      "The king was Mindon, who ruled from eighteen fifty-three to eighteen seventy-eight. In eighteen fifty-seven he founded a new royal capital: Mandalay."),
    L("But the British had already taken Lower Burma in 1852, and Mindon feared for the Buddha's teachings.",
      "ဒါပေမဲ့ ၁၈၅၂ မှာ အောက်မြန်မာပြည်ကို ဗြိတိသျှတွေ သိမ်းယူပြီး ဖြစ်နေပါပြီ။ မင်းတုန်းမင်းဟာ ဗုဒ္ဓရဲ့ ဒေသနာတော်တွေအတွက် စိုးရိမ်ခဲ့ပါတယ်။",
      "But the British had already taken Lower Burma in eighteen fifty-two, and Mindon feared for the Buddha's teachings."),
    L("Books in Burma were written on palm leaves. Heat and insects slowly destroy them, and every hand copy can add small errors.",
      "အဲဒီခေတ်က မြန်မာစာအုပ်တွေကို ပေရွက်ပေါ်မှာ ရေးကြပါတယ်။ အပူနဲ့ ပိုးမွှားတွေက ပေရွက်ကို တဖြည်းဖြည်း ဖျက်ဆီးပြီး လက်နဲ့ ကူးရေးတိုင်း အမှားလေးတွေ ဝင်လာနိုင်ပါတယ်။"),
    L("So Mindon chose stone. His goal was a text that would last five thousand years after the Buddha.",
      "ဒါကြောင့် မင်းတုန်းမင်းက ကျောက်ကို ရွေးခဲ့ပါတယ်။ သူ့ရည်မှန်းချက်ကတော့ ဘုရားရှင် ပရိနိဗ္ဗာန်စံပြီး နှစ်ငါးထောင် တည်တံ့မယ့် ကျမ်းစာ ဖြစ်ပါတယ်။"),
], .55))

# ------------------------------------------------------------------ part 2: how do you carve a book?
add("h2", chap("How do you carve a *book*?", L("Part two: how do you carve a book?",
                                                "အပိုင်း ၂ - စာအုပ်တစ်အုပ်ကို ဘယ်လို ထွင်းကြသလဲ။"), "rows_tree"))

add("marble", story([
    {"value": "51 km", "label": "marble from Sagyin Hill, carried by river"},
    {"big": "14 October *1860*: carving begins"},
    {"big": "Monks *checked* every line", "ref": REF["tablets"]},
], "rows_blue", [
    L("The marble came from Sagyin Hill, about 51 kilometres north of Mandalay, and travelled to the city by river.",
      "စကျင်ကျောက်တွေကို မန္တလေးရဲ့ မြောက်ဘက် ကီလိုမီတာ ၅၀ ကျော်အကွာက စကျင်တောင်ကနေ ယူပြီး မြစ်ကြောင်းကနေ သယ်လာခဲ့ပါတယ်။",
      "The marble came from Sagyin Hill, about fifty-one kilometres north of Mandalay, and travelled to the city by river."),
    L("Work began on the fourteenth of October 1860, in a large shed near the palace.",
      "၁၈၆၀ ပြည့်နှစ် အောက်တိုဘာလ ၁၄ ရက်နေ့မှာ နန်းတော်အနီးက တဲကြီးတစ်ခုထဲမှာ စတင် လုပ်ကိုင်ခဲ့ပါတယ်။",
      "Work began on the fourteenth of October, eighteen sixty, in a large shed near the palace."),
    L("First, senior monks and royal officials checked the text against the palm-leaf copies in the royal libraries.",
      "ပထမဆုံး ဆရာတော်ကြီးတွေနဲ့ မင်းမှုထမ်းတွေက ကျမ်းစာကို တော်ဝင်စာကြည့်တိုက်က ပေစာမူတွေနဲ့ တိုက်ဆိုင် စစ်ဆေးခဲ့ကြပါတယ်။"),
], .55))

add("carve", story([
    {"img": "images/slab.jpg", "years": "1.53 m × 1.07 m × 13 cm", "title": "One page: *3 days* for a scribe"},
    {"value": "16", "label": "lines a day, at most, for one stonemason"},
    {"big": "Every letter filled with *gold*"},
], "rows_dusk", [
    L("Then a scribe copied the text onto the stone. One slab, both sides, took a scribe about three days.",
      "ပြီးတော့ စာရေးဆရာက ကျမ်းစာကို ကျောက်ပေါ် ကူးရေးပါတယ်။ ကျောက်ပြား တစ်ချပ်ရဲ့ နှစ်ဖက်လုံးကို ကူးဖို့ သုံးရက်လောက် ကြာပါတယ်။"),
    L("A stonemason could carve at most sixteen lines a day, and each side holds eighty to a hundred lines.",
      "ကျောက်ဆစ်ဆရာ တစ်ယောက်က တစ်ရက်ကို အများဆုံး စာကြောင်း ၁၆ ကြောင်းပဲ ထွင်းနိုင်ပြီး တစ်ဖက်မှာ စာကြောင်း ၈၀ ကနေ ၁၀၀ အထိ ရှိပါတယ်။"),
    L("Finally, every letter was filled with gold ink.",
      "နောက်ဆုံးမှာ စာလုံးတိုင်းကို ရွှေမင်နဲ့ ဖြည့်ခဲ့ပါတယ်။"),
], .55))

add("opened", story([
    {"big": "4 May *1868*: the book opens"},
    {"big": "42 + 168 + 519 = *729*"},
    {"big": "Stone *730*: how it was made"},
], "aerial", [
    L("On the fourth of May 1868, nearly eight years later, all the stones were opened to the public.",
      "နှစ်ပေါင်း ရှစ်နှစ်နီးပါးကြာပြီး ၁၈၆၈ ခုနှစ် မေလ ၄ ရက်နေ့မှာ ကျောက်စာ အားလုံးကို လူထုအတွက် ဖွင့်လှစ်ခဲ့ပါတယ်။",
      "On the fourth of May, eighteen sixty-eight, nearly eight years later, all the stones were opened to the public."),
    L("They stand in three rings: 42, then 168, then 519. That makes 729.",
      "ကျောက်စာတွေကို အဝိုင်းသုံးထပ်နဲ့ စီထားပါတယ်။ ၄၂၊ ၁၆၈၊ ပြီးတော့ ၅၁၉။ စုစုပေါင်း ၇၂၉ ချပ် ဖြစ်ပါတယ်။",
      "They stand in three rings: forty-two, then a hundred and sixty-eight, then five hundred and nineteen. That makes seven hundred and twenty-nine."),
    L("And one more stone, number 730, records how the whole book was made.",
      "နောက်ထပ် ကျောက်စာ တစ်ချပ်ဖြစ်တဲ့ နံပါတ် ၇၃၀ ကတော့ ဒီစာအုပ်ကြီး ဘယ်လို ဖြစ်လာသလဲဆိုတာကို မှတ်တမ်းတင်ထားပါတယ်။",
      "And one more stone, number seven hundred and thirty, records how the whole book was made."),
], .5))

add("council", story([
    {"big": "1871: the *Fifth* Buddhist Council"},
    {"value": "2,400", "label": "monks reciting together for five months", "ref": REF["fifth"]},
], "stupa_gold", [
    L("Three years later, in 1871, Mindon called the Fifth Buddhist Council in Mandalay.",
      "သုံးနှစ်အကြာ ၁၈၇၁ ခုနှစ်မှာ မင်းတုန်းမင်းက မန္တလေးမှာ ပဉ္စမ သင်္ဂါယနာကို ကျင်းပခဲ့ပါတယ်။",
      "Three years later, in eighteen seventy-one, Mindon called the Fifth Buddhist Council in Mandalay."),
    L("About 2,400 monks recited the teachings together, and the recitation lasted five months.",
      "သံဃာတော် ၂,၄၀၀ ခန့်က ဒေသနာတော်တွေကို အတူတကွ ရွတ်ဆိုခဲ့ကြပြီး ငါးလကြာ ရွတ်ဆိုခဲ့ကြပါတယ်။",
      "About two thousand four hundred monks recited the teachings together, and the recitation lasted five months."),
], .5))

# ------------------------------------------------------------------ part 3: where did the gold go?
add("h3", chap("Where did the *gold* go?", L("Part three: where did the gold go?",
                                              "အပိုင်း ၃ - ရွှေတွေ ဘယ်ရောက်သွားသလဲ။"), "rows_dusk"))

add("gold", story([
    {"big": "1885: Mandalay *falls*"},
    {"big": "Pagodas turned into *barracks*"},
    {"big": "A plea to *Queen Victoria*", "ref": REF["kuthodaw"]},
    {"big": "The *gold* was gone"},
], "mandalay_palace", [
    L("In 1885, the British took Mandalay, and the last king, Thibaw, was sent into exile.",
      "၁၈၈၅ မှာ ဗြိတိသျှတွေက မန္တလေးကို သိမ်းယူပြီး နောက်ဆုံးဘုရင် သီပေါမင်းကို ပြည်နှင်ဒဏ် ပေးခဲ့ပါတယ်။",
      "In eighteen eighty-five, the British took Mandalay, and the last king, Thibaw, was sent into exile."),
    L("Troops were quartered in the monasteries and pagodas around Mandalay Hill, and Burmese people could no longer visit them.",
      "မန္တလေးတောင်ပတ်ဝန်းကျင်က ဘုန်းကြီးကျောင်းတွေ၊ ဘုရားတွေမှာ စစ်သားတွေ စခန်းချခဲ့ပြီး မြန်မာတွေ ဝင်ခွင့် မရတော့ပါဘူး။"),
    L("According to local accounts, a surveyor named U Aung Ban appealed directly to Queen Victoria, and around 1890 the troops left the religious sites.",
      "ဒေသခံ မှတ်တမ်းတွေအရ ဦးအောင်ဗန်း ဆိုတဲ့ မြေတိုင်းဝန်ထမ်း တစ်ယောက်က ဗစ်တိုးရီးယား ဘုရင်မကြီးဆီ တိုက်ရိုက် လျှောက်ထားခဲ့ပြီး ၁၈၉၀ ဝန်းကျင်မှာ စစ်တပ်တွေ ဘာသာရေး နေရာတွေကနေ ထွက်ခွာသွားခဲ့ပါတယ်။",
      "According to local accounts, a surveyor named U Aung Ban appealed directly to Queen Victoria, and around eighteen ninety the troops left the religious sites."),
    L("But when people came back, the gold ink had vanished from the letters. So had the bells and most of the gems.",
      "ဒါပေမဲ့ လူတွေ ပြန်ရောက်လာတော့ စာလုံးတွေထဲက ရွှေမင်တွေ ပျောက်ကွယ်နေပါပြီ။ ဆည်းလည်းတွေနဲ့ ရတနာ အများစုလည်း မရှိတော့ပါဘူး။"),
], .6))

add("restore", story([
    {"big": "1892: *restoration* begins"},
    {"big": "Gold → *black* ink"},
    {"big": "Star flower trees between the *rows*"},
], "rows_tree", [
    L("In 1892, senior monks, members of the royal family and former royal officers began to restore the pagoda.",
      "၁၈၉၂ မှာ ဆရာတော်ကြီးတွေ၊ မင်းမိသားစုဝင်တွေနဲ့ မင်းမှုထမ်းဟောင်းတွေက ဘုရားကို ပြန်လည် ပြုပြင်ခဲ့ကြပါတယ်။",
      "In eighteen ninety-two, senior monks, members of the royal family and former royal officers began to restore the pagoda."),
    L("The letters were re-inked in black, a mix of shellac, soot from oil lamps and straw ash. And black was easier to read.",
      "စာလုံးတွေကို ချိပ်၊ ရေနံဆီမီးခွက်က မီးခိုးမှုန့်နဲ့ ကောက်ရိုးပြာ ရောထားတဲ့ မင်နက်နဲ့ ပြန်ဖြည့်ခဲ့ပါတယ်။ အနက်ရောင်က ဖတ်ရတာလည်း ပိုလွယ်ပါတယ်။"),
    L("They also planted star flower trees between the rows. Their scent still fills the pagoda today.",
      "ကျောက်စာဂူ အတန်းတွေကြားမှာ ခရေပင်တွေကိုလည်း စိုက်ခဲ့ကြပါတယ်။ ခရေပန်း ရနံ့က ဒီနေ့အထိ ဘုရားဝင်းထဲမှာ မွှေးနေဆဲပါ။"),
], .55))

# ------------------------------------------------------------------ part 4: the stone book becomes a paper book
add("h4", chap("From stone back to *paper*", L("Part four: the stone book becomes a paper book again.",
                                                "အပိုင်း ၄ - ကျောက်စာအုပ်ကြီး စက္ကူစာအုပ် ပြန်ဖြစ်လာခြင်း။"), "palmleaf"))

add("print", story([
    {"big": "1900: *38* printed volumes"},
    {"big": "The printer: Thibaw's *classmate*"},
    {"big": "Proofs checked against the *stones*", "ref": REF["ripley"]},
], "corridor", [
    L("In 1900, Philip Ripley of the Hanthawaddy Press in Rangoon printed the stone text as 38 volumes, about 400 pages each.",
      "၁၉၀၀ ပြည့်နှစ်မှာ ရန်ကုန်က ဟံသာဝတီ ပုံနှိပ်တိုက်ရဲ့ ဖိလစ် ရစ်ပလေက ကျောက်စာတွေကို စာမျက်နှာ ၄၀၀ ခန့်စီပါတဲ့ စာအုပ် ၃၈ အုပ် အဖြစ် ပုံနှိပ်ခဲ့ပါတယ်။",
      "In nineteen hundred, Philip Ripley of the Hanthawaddy Press in Rangoon printed the stone text as thirty-eight volumes, about four hundred pages each."),
    L("Ripley had grown up at Mindon's court and went to school with the royal princes, including Thibaw, the last king.",
      "ရစ်ပလေဟာ မင်းတုန်းမင်းရဲ့ နန်းတွင်းမှာ ကြီးပြင်းခဲ့ပြီး နောက်ဆုံးဘုရင် သီပေါမင်း အပါအဝင် မင်းသားတွေနဲ့ အတူ ကျောင်းနေခဲ့ပါတယ်။"),
    L("He had his proofs checked against the stones themselves.",
      "သူ့ရဲ့ ပုံနှိပ်မူကြမ်းတွေကို ကျောက်စာတွေနဲ့ တိုက်ရိုက် တိုက်စစ်ခဲ့ပါတယ်။"),
], .55))

add("sixth", story([
    {"img": "images/council6.jpg", "years": "1954 – 1956", "title": "The *Sixth* Council, Yangon"},
    {"big": "Its starting point: the *stones*", "ref": REF["jpts"]},
    {"big": "Still shaping the texts *today*"},
], "aerial2", [
    L("In 1954, Burma hosted the Sixth Buddhist Council in Yangon, with monks from many countries.",
      "၁၉၅၄ မှာ မြန်မာနိုင်ငံက နိုင်ငံပေါင်းများစွာက သံဃာတော်တွေ တက်ရောက်တဲ့ ဆဋ္ဌ သင်္ဂါယနာကို ရန်ကုန်မှာ ကျင်းပခဲ့ပါတယ်။",
      "In nineteen fifty-four, Burma hosted the Sixth Buddhist Council in Yangon, with monks from many countries."),
    L("According to a 2021 study by Wiles, Clark, Ditrich and Allon, that council took the Kuthodaw text as its starting point.",
      "Wiles, Clark, Ditrich နဲ့ Allon တို့ရဲ့ ၂၀၂၁ လေ့လာချက်အရ အဲဒီ သင်္ဂါယနာက ကုသိုလ်တော် ကျောက်စာ ကျမ်းကို အခြေခံ စမှတ်အဖြစ် ယူခဲ့ပါတယ်။",
      "According to a twenty twenty-one study by Wiles, Clark, Ditrich and Allon, that council took the Kuthodaw text as its starting point."),
    L("So a book carved in the 1860s still helps shape the Pali scriptures that many Buddhists use today.",
      "ဒါကြောင့် ၁၈၆၀ ပြည့်လွန်နှစ်တွေမှာ ထွင်းခဲ့တဲ့ စာအုပ်ကြီးဟာ ဒီနေ့ ဗုဒ္ဓဘာသာဝင် အများအပြား သုံးနေတဲ့ ပါဠိကျမ်းတွေကို ပုံဖော်ပေးနေဆဲ ဖြစ်ပါတယ်။",
      "So a book carved in the eighteen sixties still helps shape the Pali scriptures that many Buddhists use today."),
], .55))

add("unesco", story([
    {"big": "2013: UNESCO *Memory of the World*", "ref": REF["unesco"]},
    {"big": "Every page *photographed*", "ref": REF["allon"]},
], "unesco_plaque", [
    L("In 2013, UNESCO added the Kuthodaw inscriptions to its Memory of the World register.",
      "၂၀၁၃ မှာ ယူနက်စကိုက ကုသိုလ်တော် ကျောက်စာတွေကို ကမ္ဘာ့မှတ်ဉာဏ် မှတ်တမ်း စာရင်းမှာ ထည့်သွင်းခဲ့ပါတယ်။",
      "In twenty thirteen, UNESCO added the Kuthodaw inscriptions to its Memory of the World register."),
    L("And a University of Sydney team led by Mark Allon photographed every stone, so scholars anywhere can read them online.",
      "ပြီးတော့ Mark Allon ဦးဆောင်တဲ့ ဆစ်ဒနီ တက္ကသိုလ်အဖွဲ့က ကျောက်စာ တစ်ချပ်ချင်းစီကို ဓာတ်ပုံရိုက်ခဲ့လို့ ဘယ်နေရာက ပညာရှင်မဆို အွန်လိုင်းမှာ ဖတ်လို့ရပါပြီ။"),
], .5, pos="center 60%"))

# ------------------------------------------------------------------ part 5: the twist
add("h5", chap("The *plot twist*", L("Part five: the plot twist.", "အပိုင်း ၅ - မထင်မှတ်ထားတဲ့ အလှည့်အပြောင်း။"), "sandamuni_hill"))

add("sandamuni", story([
    {"big": "A short walk away: *Sandamuni*"},
    {"big": "1913: the hermit *U Khandi*"},
    {"value": "1,774", "label": "stone slabs: more than twice as many", "ref": REF["khandi"]},
], "sandamuni_rows", [
    L("Just a short walk away stands the Sandamuni Pagoda.",
      "ဒီကနေ ခြေလျင် ခဏလေး လျှောက်ရုံနဲ့ စန္ဒာမုနိဘုရားကို ရောက်ပါတယ်။"),
    L("In 1913, a hermit named U Khandi led a project to carve the commentaries on the Tipitaka in stone there.",
      "၁၉၁၃ မှာ ဦးခန္တီ ဆိုတဲ့ ရသေ့ကြီးက ပိဋကတ်ရဲ့ အဋ္ဌကထာ ကျမ်းတွေကို အဲဒီမှာ ကျောက်စာအဖြစ် ထွင်းဖို့ ဦးဆောင်ခဲ့ပါတယ်။",
      "In nineteen thirteen, a hermit named U Khandi led a project to carve the commentaries on the Tipitaka in stone there."),
    L("The result: about 1,774 slabs. More than twice as many stones as Kuthodaw.",
      "ရလဒ်ကတော့ ကျောက်ပြား ၁,၇၇၄ ချပ်ခန့်ပါ။ ကုသိုလ်တော်ထက် နှစ်ဆကျော် များပါတယ်။",
      "The result: about one thousand seven hundred and seventy-four slabs. More than twice as many stones as Kuthodaw."),
], .55))

add("nickname", story([
    {"big": "No *Guinness* record", "ref": REF["nickname"]},
    {"big": "But Kuthodaw came *first*", "ref": REF["jpts"]},
], "corridor", [
    L("So is Kuthodaw really the world's largest book? There is no official record. 'World's largest book' is a popular nickname.",
      "ဒါဆို ကုသိုလ်တော်ဟာ တကယ်ပဲ ကမ္ဘာ့အကြီးဆုံး စာအုပ်လား။ တရားဝင် မှတ်တမ်း မရှိပါဘူး။ 'ကမ္ဘာ့အကြီးဆုံး စာအုပ်' ဆိုတာ လူကြိုက်များတဲ့ ချစ်စနိုး အမည်တစ်ခုပါ။"),
    L("But Kuthodaw came first. Researchers say it inspired later stone scriptures, in Myanmar and abroad.",
      "ဒါပေမဲ့ ကုသိုလ်တော်က အရင်ဆုံးပါ။ နောက်ပိုင်း မြန်မာပြည်တွင်းနဲ့ ပြည်ပက ကျောက်စာ ကျမ်းတွေကို ကုသိုလ်တော်က လှုံ့ဆော်ပေးခဲ့တယ်လို့ သုတေသီတွေက ဆိုပါတယ်။"),
], .5))

# ------------------------------------------------------------------ the question to end on
add("end", story([
    {"big": "Built to last *5,000* years"},
    {"big": "Which book would *you* carve in stone?"},
], "aerial", [
    L("A king wanted his book to last five thousand years. It has already survived war, looting and the end of his kingdom.",
      "ဘုရင်တစ်ပါးက သူ့စာအုပ်ကို နှစ်ငါးထောင် တည်တံ့စေချင်ခဲ့ပါတယ်။ စစ်ပွဲ၊ လုယက်မှုနဲ့ သူ့နိုင်ငံတော် ပြိုလဲမှုတွေကို ကျော်ဖြတ်ပြီး အခုထိ ရှိနေဆဲပါ။"),
    L("So here's my question. If you could save just one book for five thousand years, which would you carve in stone? Tell me in the comments.",
      "ဒါဆို ကျွန်တော့်မေးခွန်းက ဒါပါ။ စာအုပ်တစ်အုပ်တည်းကို နှစ်ငါးထောင် ထိန်းသိမ်းခွင့်ရရင် ဘယ်စာအုပ်ကို ကျောက်ပေါ်မှာ ထွင်းမလဲ။ comment မှာ ပြောပြပါ။"),
], .5))

S = [sc for _, sc in NEW]
IDX = {n: i for i, (n, _) in enumerate(NEW)}
for nm, label in [("open", "A book you can walk inside"), ("h1", "Why carve a book in stone?"), ("h2", "How do you carve a book?"),
                  ("council", "The Fifth Buddhist Council, 1871"), ("h3", "Where did the gold go?"), ("h4", "From stone back to paper"),
                  ("unesco", "UNESCO and the Sydney project"), ("h5", "The plot twist: Sandamuni"), ("end", "Your turn")]:
    S[IDX[nm]]["chapter_label"] = label

ep = {
    "id": "09-world-largest-book",
    "title": "The world's largest book is made of stone",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "short_endcard_title": "The world's largest book",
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
    # new thumbnail style: "page vs you", a stone page beside a human silhouette with a height marker
    "thumbnail": {"measure": True, "bg": bg("aerial", .1), "photo": "images/slab.jpg",
                  "headline": "729 pages|made of stone", "kicker": "The world's largest book?",
                  "tag": "Page 1 of 729", "mark": "1.5 m", "you": "You"},
    "sources": [
        "Wiles, Clark, Ditrich & Allon, \"The Pāli Tipiṭaka Recension Carved on the Kuthodaw Pagoda Stelae and Its Relation to Other Burmese Versions\", Journal of the Pali Text Society 34 (2021), pp. 155–226. https://hasp.ub.uni-heidelberg.de/journals/jpts/article/view/27893",
        "M. Allon & T. Ditrich, Kuthodaw Pagoda Inscriptions (photographic dataset, University of Sydney; Open Context, 2017). https://opencontext.org/projects/b6de18c6-bba8-4b53-9d9e-3eea4b794268",
        "UNESCO Memory of the World: Maha Lawkamarazein or Kuthodaw Inscription Shrines (inscribed 2013). https://media.unesco.org/sites/default/files/webform/mow001/myanmar_kuthodaw.pdf",
        "Wikipedia: \"Kuthodaw Pagoda\", \"Tripiṭaka tablets at Kuthodaw Pagoda\", \"Fifth Buddhist council\", \"Mindon Min\", \"U Khandi\" (with the sources listed there). https://en.wikipedia.org/wiki/Kuthodaw_Pagoda",
        "Full claim-by-claim fact check: RESEARCH.md in the project files.",
        "Photos: Wikimedia Commons (see images/CREDITS.md). Animations and music: original.",
    ],
    "upload": {
        "titles": [
            "The World's Largest Book Is Made of Stone (729 Marble Pages in Mandalay)",
            "A Book You Can Walk Inside: King Mindon's 729 Stone Pages",
            "Where Did the Gold Go? The Stone Book of Mandalay",
        ],
        "description": ("What if a book was so big you could walk inside it? In Mandalay, King Mindon had the entire Tipitaka carved on "
                        "729 marble slabs, each one and a half metres tall (1860–1868). We follow how it was made, the 1871 Fifth Buddhist "
                        "Council, the gold ink that vanished after 1885, the 1900 printed edition, the Sixth Council (1954–56), and the twist "
                        "next door at Sandamuni.\n\n"
                        "YOUR TURN: if you could save one book for 5,000 years, which would you carve in stone? Tell us in the comments.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": "Narration: AI voice. Music: original. Visuals: openly licensed photos (Wikimedia Commons) and original animations.",
        "tags": ["Kuthodaw Pagoda", "world's largest book", "Mandalay", "King Mindon", "Tipitaka", "Pali canon", "Fifth Buddhist Council",
                 "Sixth Buddhist Council", "Sandamuni Pagoda", "Myanmar history", "Burma history", "Buddhism", "UNESCO Memory of the World",
                 "Burmese culture", "stone inscriptions"],
        "hashtags": ["#Myanmar", "#Mandalay", "#History", "#Buddhism", "#DidYouKnow"],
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
              {"slab", "aerial"})
rows = [f"| {k} | {C[k]['full']} |" for k in used if k in C]
(HERE / "images" / "CREDITS.md").write_text(
    "# Image credits (Episode 09 and Shorts pack 03)\n\nAll images come from Wikimedia Commons and are used under the licences shown. "
    "Photos were resized and darkened behind on-screen text.\n\n| File | Credit |\n|---|---|\n"
    + "\n".join(rows) + "\n", encoding="utf-8")
