"""Episode 07: The world's most beautiful alphabet? The 2,000-year story of the Burmese script. Builds episode.json.

Edu-tainment "pop" style, as in Ep06: full-bleed photos, one kinetic idea at a time, letters that draw themselves,
letter-family cards, a map of the journey from India, two cartoons (the palm-leaf stylus, the classroom chant),
and a comment-section challenge ("search it, screenshot it, share your top three").

Facts, with sources listed in `sources` below:
- Brahmi: Ashoka's edicts, 3rd century BC.
- Brahmi spread through South India (Pallava) to Southeast Asia.
- Pyu and Mon scripts; the Pyu cities are a UNESCO World Heritage Site (2014).
- Myazedi inscription, c. 1113: four faces in Pyu, Mon, Old Burmese and Pali, made by Prince Yazakumar
  for King Kyansittha. It is the key to reading Pyu.
- Square letters became round from about the 17th century, with palm leaves and parabaik.
- 33 consonants; an abugida.
- Zawgyi vs Unicode; official switch to Unicode on 1 October 2019.
- "Most beautiful" rankings vary by list, so the claim is framed as a question.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
C = json.loads((HERE / "images" / "credits.json").read_text())

# Spoken forms (the on-screen spelling never changes)
SAY = {"Myazedi": "Mya-zay-dee", "Kyansittha": "Chan-sit-tha", "Yazakumar": "Ya-za-ku-mar", "Brahmi": "Brah-mee",
       "parabaik": "pa-ra-bike", "Zawgyi": "Zaw-jee", "Thaton": "Tha-tone", "Sri Ksetra": "Shree Kay-tra",
       "abugida": "ah-boo-gee-da", "Ka gyi": "Kah jee", "kha gwe": "kha gway", "ga nge": "ga ngay", "ga gyi": "ga jee",
       "Pallava": "Pull-ah-va", "Pyu": "Pew", "Bagan": "Ba-gan", " Mon ": " Mone ", " Mon,": " Mone,", " Mon.": " Mone.",
       "Mon or": "Mone or", "Ashoka": "A-shoka"}


def bg(k, dim=.45, pos=None):
    c = C[k]
    b = {"src": f"images/{k}.jpg", "credit": c["short"] + " (Wikimedia Commons)", "credit_full": c["full"], "dim": dim}
    if pos:
        b["pos"] = pos
    return b


def L(en, my, say=None):
    d = {"en": en, "my": my}
    s = say or en
    for a, b in SAY.items():
        s = s.replace(a, b)
    if s != en:
        d["say"] = s
    return d


def story(beats, k, lines, dim=.55, pos=None, **kw):
    d = {"type": "story", "reveal": True, "items": beats, "bg": bg(k, round(dim * .7, 2), pos), "lines": lines}
    d.update(kw)
    return d


def cart(name, kicker, heading, lines, **kw):
    d = {"type": "cartoon", "cartoon": name, "kicker": kicker, "heading": heading, "lines": lines}
    d.update(kw)
    return d


WORD = {1: "one", 2: "two", 3: "three", 4: "four"}


def chap(num, title, line, k):
    return {"type": "story", "reveal": True, "items": [{"kick": f"Part {WORD[num]}", "big": title}], "bg": bg(k, .45),
            "brand": False, "lines": [line]}


NEW = []


def add(name, scene):
    NEW.append((name, scene))


SEARCH = "most beautiful alphabets in the world"
COUSINS = [["𑀓", "NBrahmi", "Brahmi", "c. 250 BC"], ["க", "NTamil", "Tamil", "South India"], ["ก", "NThai", "Thai", "Thailand"],
           ["ក", "NKhmer", "Khmer", "Cambodia"], ["ཀ", "NTibetan", "Tibetan", "Himalaya"], ["က", "MM", "Burmese", "Myanmar"]]

# ------------------------------------------------------------------ cold open
add("open", story([
    {"glyph": "မြန်မာ", "wmul": 2.7, "gsize": 280, "base": .64, "label": "“Myanmar”, written in Burmese"},
    {"kick": "Some lists say", "big": "The world's most *beautiful* alphabet"},
    {"big": "But where did these *circles* come from?", "small": "From India to Bagan: a 2,000-year journey"},
], "palmleaf", [
    L("Look at these letters. Circles, curls and loops, as if every one was drawn with a compass.",
      "ဒီစာလုံးတွေကို ကြည့်ပါ။ စက်ဝိုင်းတွေ၊ အကွေးတွေ၊ အကွင်းတွေ၊ တစ်လုံးချင်းစီကို ကွန်ပါနဲ့ ဆွဲထားသလိုပါပဲ။"),
    L("Some online lists call Burmese the most beautiful alphabet in the world.",
      "အွန်လိုင်းစာရင်းအချို့က မြန်မာအက္ခရာကို ကမ္ဘာပေါ်မှာ အလှဆုံး အက္ခရာလို့ ခေါ်ကြပါတယ်။"),
    L("But where did these round letters come from? The answer starts in India, more than two thousand years ago.",
      "ဒါပေမဲ့ ဒီလုံးဝန်းတဲ့ စာလုံးတွေ ဘယ်ကလာတာလဲ။ အဖြေက လွန်ခဲ့တဲ့ နှစ်ပေါင်း နှစ်ထောင်ကျော်က အိန္ဒိယမှာ စတင်ပါတယ်။"),
], .5, brand=False))

add("title", {"type": "hook", "brand": False, "plain": True, "bg": bg("bagan_sunrise", .42), "kicker": "Myanmar · Burmese script",
              "big": "The world's most *beautiful* alphabet?", "sub": "The 2,000-year story of the Burmese letters",
              "size": 104, "size_v": 84,
              "lines": [L("This is the story of the Burmese alphabet: where it came from, why it is so round, and how it works.",
                          "ဒါဟာ မြန်မာအက္ခရာရဲ့ ဇာတ်လမ်းပါ။ ဘယ်ကလာသလဲ၊ ဘာကြောင့် ဒီလောက် လုံးဝန်းသလဲ၊ ဘယ်လို အလုပ်လုပ်သလဲ။")]})

add("challenge", story([
    {"kick": "Quick challenge", "big": "Try this *before* we start"},
    {"kick": "Pause and search", "search": SEARCH},
    {"big": "Remember your *number one*", "small": "We'll compare at the end"},
], "bagan_dusk", [
    L("But first, a quick challenge.", "ဒါပေမဲ့ အရင်ဆုံး စိန်ခေါ်မှုလေး တစ်ခု။"),
    L("Pause the video, open Google, and search: most beautiful alphabets in the world.",
      "ဗီဒီယိုကို ခဏရပ်ပြီး Google မှာ \"most beautiful alphabets in the world\" လို့ ရှာကြည့်ပါ။"),
    L("Remember which alphabet comes first on your screen. We will come back to it at the end.",
      "သင့်ဖန်သားပြင်ပေါ်မှာ ဘယ်အက္ခရာ ပထမ ပေါ်လာလဲ မှတ်ထားပါ။ နောက်ဆုံးမှာ ပြန်ကြည့်ကြမယ်။"),
], .55))

# ------------------------------------------------------------------ 1. The first letters
add("h1", chap(1, "The very *first* letters", L("Part one: the very first letters.", "အပိုင်း ၁ - အစောဆုံး စာလုံးများ။"), "ashoka_pillar"))
add("brahmi", story([
    {"kick": "Around 250 BC · India", "big": "Emperor *Ashoka* writes in stone"},
    {"glyph": "𑀓", "font": "NBrahmi", "title": "This is *Brahmi*", "label": "The letter “ka”, about 2,250 years ago"},
    {"glyphs": COUSINS, "lit": 5, "title": "It had many *children*"},
    {"glyphs": COUSINS, "lit": 6, "title": "Same letter: *ka*"},
], "brahmi", [
    L("Around 250 BC, the Indian emperor Ashoka carved his messages on stone pillars and rocks across his empire.",
      "ဘီစီ ၂၅၀ ခန့်တွင် အိန္ဒိယဧကရာဇ် အသောကမင်းသည် သူ၏ အင်ပါယာတစ်ဝှမ်းရှိ ကျောက်တိုင်များနှင့် ကျောက်ဆောင်များပေါ်တွင် သူ၏ သတင်းစကားများကို ထွင်းထုခဲ့သည်။",
      say="Around two hundred and fifty B C, the Indian emperor Ashoka carved his messages on stone pillars and rocks across his empire."),
    L("They were written in a script we now call Brahmi. This is how it wrote the sound \"ka\".",
      "ယင်းတို့ကို ယနေ့ ဗြဟ္မီဟု ခေါ်သော အက္ခရာဖြင့် ရေးသားခဲ့သည်။ ဤသည်မှာ \"က\" အသံကို ရေးသောပုံ ဖြစ်သည်။"),
    L("Brahmi became the ancestor of dozens of scripts across South and Southeast Asia: Tamil, Thai, Khmer, Tibetan...",
      "ဗြဟ္မီသည် တောင်အာရှနှင့် အရှေ့တောင်အာရှတစ်ဝှမ်းရှိ အက္ခရာ ဒါဇင်ပေါင်းများစွာ၏ ဘိုးဘေး ဖြစ်လာခဲ့သည်။ တမီးလ်၊ ထိုင်း၊ ခမာ၊ တိဘက်..."),
    L("...and Burmese. Look at the letter \"ka\" in each one. They are cousins, more than two thousand years apart.",
      "...နှင့် မြန်မာ။ တစ်ခုချင်းစီရှိ \"က\" ကို ကြည့်ပါ။ နှစ်ပေါင်း နှစ်ထောင်ကျော် ကွာခြားသော်လည်း ၎င်းတို့သည် ဝမ်းကွဲမောင်နှမများ ဖြစ်ကြသည်။"),
], .6, right=300))

add("map", {"type": "map", "kicker": "How the letters travelled", "heading": "From India to Myanmar",
            "caption": "Brahmi → South Indian scripts → Pyu and Mon → Burmese",
            "countries": True, "country_hl": {"India": "teal"}, "country_opacity": .5,
            "focus": (76, 8, 100, 27.5), "labels": False,
            "markers": [{"name": "Pataliputra", "lon": 85.14, "lat": 25.6, "color": "teal"},
                        {"name": "Kanchipuram", "lon": 79.7, "lat": 12.83, "color": "teal"},
                        {"name": "Sri Ksetra (Pyu)", "lon": 95.29, "lat": 18.8, "dx": -1},
                        {"name": "Thaton (Mon)", "lon": 97.37, "lat": 16.93, "dx": -1},
                        {"name": "Bagan", "lon": 94.86, "lat": 21.17, "color": "red", "dx": -1}],
            "routes": [{"from": (85.14, 25.6), "to": (79.7, 12.83), "bend": -.2},
                       {"from": (79.7, 12.83), "to": (95.29, 18.8), "bend": .25, "delay": 1.4},
                       {"from": (79.7, 12.83), "to": (97.37, 16.93), "bend": .3, "delay": 1.8},
                       {"from": (95.29, 18.8), "to": (94.86, 21.17), "bend": .2, "delay": 3.0}],
            "legend": [{"color": "teal", "label": "India"}, {"color": "gold", "label": "Pyu and Mon cities"}, {"color": "red", "label": "Bagan"}],
            "lines": [
                L("In southern India, Brahmi slowly changed into new styles, like the one used by the Pallava kings.",
                  "တောင်ပိုင်းအိန္ဒိယတွင် ဗြဟ္မီသည် ပလ္လဝဘုရင်များ အသုံးပြုခဲ့သကဲ့သို့သော ပုံစံသစ်များအဖြစ် တဖြည်းဖြည်း ပြောင်းလဲလာခဲ့သည်။"),
                L("Traders and Buddhist monks carried these letters across the Bay of Bengal.",
                  "ကုန်သည်များနှင့် ဗုဒ္ဓဘာသာ ရဟန်းတော်များက ဤစာလုံးများကို ဘင်္ဂလားပင်လယ်အော် ဖြတ်၍ သယ်ဆောင်လာခဲ့ကြသည်။"),
                L("In what is now Myanmar, two peoples adapted them for their own languages: the Pyu in the dry heartland, and the Mon in the south.",
                  "ယနေ့ မြန်မာနိုင်ငံ ဖြစ်သောနေရာတွင် လူမျိုးနှစ်မျိုးက ၎င်းတို့ကို မိမိတို့ဘာသာစကားအတွက် ပြုပြင်ယူခဲ့ကြသည်။ အလယ်ပိုင်း အပူပိုင်းဒေသရှိ ပျူနှင့် တောင်ပိုင်းရှိ မွန် ဖြစ်သည်။"),
            ]})

# ------------------------------------------------------------------ 2. Pyu, Mon and Bagan
add("h2", chap(2, "Pyu, Mon and *Bagan*", L("Part two: the Pyu, the Mon, and Bagan.", "အပိုင်း ၂ - ပျူ၊ မွန်နှင့် ပုဂံ။"), "payama"))
add("pyu", story([
    {"kick": "The Pyu city-states", "big": "Some of Myanmar's *first* cities", "small": "A UNESCO World Heritage Site since 2014"},
    {"kick": "In the south", "big": "The *Mon* were writing too"},
    {"big": "Mon or Pyu? *Still* debated", "small": "Historians disagree. Maybe both are true."},
], "srikestra", [
    L("The Pyu built some of the first cities in Myanmar. Their ruins, like Sri Ksetra, are now a UNESCO World Heritage Site.",
      "ပျူတို့သည် မြန်မာနိုင်ငံ၏ ပထမဆုံးမြို့များထဲမှ အချို့ကို တည်ဆောက်ခဲ့ကြသည်။ သရေခေတ္တရာကဲ့သို့ ၎င်းတို့၏ မြို့ဟောင်းများမှာ ယခု ယူနက်စကို ကမ္ဘာ့အမွေအနှစ် ဖြစ်သည်။"),
    L("Along the coast, the Mon also wrote their language in letters descended from Brahmi.",
      "ကမ်းရိုးတန်းတစ်လျှောက်တွင် မွန်တို့သည်လည်း ဗြဟ္မီမှ ဆင်းသက်လာသော စာလုံးများဖြင့် ၎င်းတို့၏ ဘာသာစကားကို ရေးသားခဲ့ကြသည်။"),
    L("Did the Burmese borrow their letters from the Mon, or from the Pyu? Historians still argue about it. Maybe a little of both.",
      "မြန်မာတို့သည် စာလုံးများကို မွန်ထံမှ ယူခဲ့သလား၊ ပျူထံမှ ယူခဲ့သလား။ သမိုင်းပညာရှင်များ ယခုထိ ငြင်းခုံနေကြဆဲ ဖြစ်သည်။ နှစ်မျိုးလုံး အနည်းငယ်စီ ဖြစ်နိုင်သည်။"),
], .6))

add("myazedi", story([
    {"kick": "Bagan", "big": "A stone that unlocked a *lost* language"},
    {"kick": "The Myazedi inscription", "count": 1113, "from": 1000, "label": "AD, about 900 years ago"},
    {"kick": "A son's gift", "big": "For his dying father, King *Kyansittha*"},
    {"big": "Four sides. Four *languages*.", "small": "Pyu · Mon · Old Burmese · Pali"},
    {"kick": "Myanmar's Rosetta Stone", "big": "The key to reading *Pyu*", "small": "And one of the oldest Burmese texts we have"},
], "myazedi", [
    L("Then came the kingdom of Bagan, and a stone that unlocked a lost language.",
      "ထို့နောက် ပုဂံနိုင်ငံ ပေါ်ပေါက်လာပြီး ပျောက်ဆုံးနေသော ဘာသာစကားတစ်ခုကို ဖော်ထုတ်ပေးခဲ့သည့် ကျောက်စာတစ်ချပ် ရှိလာသည်။"),
    L("It is called the Myazedi inscription, carved in about 1113.",
      "၎င်းကို မြစေတီကျောက်စာဟု ခေါ်ပြီး အေဒီ ၁၁၁၃ ခန့်တွင် ထွင်းထုခဲ့သည်။",
      say="It is called the Myazedi inscription, carved in about eleven thirteen."),
    L("Prince Yazakumar made it for his dying father, King Kyansittha.",
      "ရာဇကုမာရ်မင်းသားက သေလုမျောပါး ဖြစ်နေသော ခမည်းတော် ကျန်စစ်သားမင်းအတွက် ပြုလုပ်ခဲ့သည်။"),
    L("The same words are carved on four sides, in four languages: Pyu, Mon, Old Burmese and Pali.",
      "တူညီသော စကားများကို မျက်နှာလေးဖက်တွင် ဘာသာစကား လေးမျိုးဖြင့် ထွင်းထားသည်။ ပျူ၊ မွန်၊ မြန်မာဟောင်းနှင့် ပါဠိ ဖြစ်သည်။"),
    L("Like Egypt's Rosetta Stone, it helped scholars read the forgotten Pyu language. And it is one of the oldest Burmese texts we have.",
      "အီဂျစ်၏ ရိုဇက်တာကျောက်စာကဲ့သို့ပင် မေ့ပျောက်နေသော ပျူဘာသာကို ပညာရှင်များ ဖတ်နိုင်ရန် ကူညီခဲ့သည်။ ထို့ပြင် ကျွန်ုပ်တို့ထံ ရှိသော အဟောင်းဆုံး မြန်မာစာများထဲမှ တစ်ခုလည်း ဖြစ်သည်။"),
], .6))

# ------------------------------------------------------------------ 3. Why so round?
add("h3", chap(3, "Why so *round*?", L("Part three: why are the letters so round?", "အပိုင်း ၃ - စာလုံးတွေ ဘာကြောင့် ဒီလောက် လုံးဝန်းသလဲ။"), "palm_bundle"))
add("square", story([
    {"kick": "Here's a surprise", "big": "Early letters were more *square*"},
    {"big": "Stone loves *straight* lines", "small": "A chisel cuts them easily"},
    {"kick": "But everyday writing was on", "big": "Dried *palm leaves*"},
], "myazedi_rubbing", [
    L("Here's a surprise. Look closely at that old stone. The early Burmese letters were much more square.",
      "အံ့ဩစရာ တစ်ခုရှိပါတယ်။ အဲဒီ ကျောက်စာဟောင်းကို သေချာကြည့်ပါ။ အစောပိုင်း မြန်မာစာလုံးတွေက ပိုပြီး လေးထောင့်ဆန်ပါတယ်။"),
    L("On stone, that makes sense. A chisel cuts straight lines easily.",
      "ကျောက်ပေါ်မှာဆိုရင် အဓိပ္ပာယ်ရှိပါတယ်။ ဆောက်နဲ့ဆိုရင် မျဉ်းဖြောင့်တွေကို လွယ်လွယ်ကူကူ ထွင်းနိုင်ပါတယ်။"),
    L("But most everyday writing was not done on stone. It was done on dried palm leaves.",
      "ဒါပေမဲ့ နေ့စဉ်ရေးသားမှု အများစုကို ကျောက်ပေါ်မှာ မရေးခဲ့ပါဘူး။ အခြောက်လှန်းထားတဲ့ ပေရွက်တွေပေါ်မှာ ရေးခဲ့တာပါ။"),
], .6))

add("stylus", cart("stylus", "The palm-leaf secret", "Why the letters went round", [
    L("Writers scratched each letter into the leaf with a sharp metal stylus.",
      "စာရေးသူများသည် ချွန်ထက်သော သံကညစ်ဖြင့် စာလုံးတစ်လုံးချင်းကို ပေရွက်ပေါ်တွင် ခြစ်ရေးခဲ့ကြသည်။"),
    L("But a long, straight line runs along the leaf's veins, and it can split the leaf apart.",
      "သို့သော် ရှည်လျားသော မျဉ်းဖြောင့်တစ်ကြောင်းသည် ပေရွက်၏ အကြောများအတိုင်း ပြေးသွားပြီး ပေရွက်ကို ကွဲအက်သွားစေနိုင်သည်။"),
    L("Curves are safer. They glide across the leaf without tearing it.",
      "အကွေးများက ပိုလုံခြုံသည်။ ပေရွက်ကို မစုတ်ပြဲစေဘဲ ချောမွေ့စွာ ဖြတ်သန်းသွားနိုင်သည်။"),
    L("Then the writer rubs soot over the leaf, wipes it clean, and the dark letters appear.",
      "ထို့နောက် စာရေးသူက ပေရွက်ပေါ်တွင် မီးခိုးမှုန့်ကို ပွတ်လိမ်းပြီး သုတ်လိုက်သောအခါ မည်းနက်သော စာလုံးများ ပေါ်လာသည်။"),
    L("From around the 1600s, as palm leaves and folded paper books called parabaik spread, the round style took over.",
      "၁၆၀၀ ပြည့်နှစ်များ ဝန်းကျင်မှစ၍ ပေရွက်များနှင့် ပုရပိုက်ဟုခေါ်သော ခေါက်စာအုပ်များ ပျံ့နှံ့လာသည်နှင့်အမျှ လုံးဝန်းသော ပုံစံက နေရာယူလာခဲ့သည်။",
      say="From around the sixteen hundreds, as palm leaves and folded paper books called parabaik spread, the round style took over."),
], cap="none"))

add("books", story([
    {"kick": "Palm-leaf books", "big": "Tied with string, kept for *centuries*"},
    {"kick": "Parabaik", "big": "Folded paper *books*", "small": "Black ones were written on with a soapstone pencil"},
    {"kick": "The first libraries", "big": "*Monasteries* kept the books", "small": "and monks taught children to read"},
], "parabaik", [
    L("Palm-leaf pages were stacked, threaded on string, and kept between wooden covers. Some have survived for centuries.",
      "ပေရွက်စာမျက်နှာများကို ထပ်စီကာ ကြိုးဖြင့် သီ၍ သစ်သားအဖုံးများကြားတွင် သိမ်းဆည်းခဲ့ကြသည်။ အချို့မှာ ရာစုနှစ်ပေါင်းများစွာ ကြာအောင် ကျန်ရှိနေသည်။"),
    L("Parabaik, the folded paper books, came in black or white. On the black ones, people wrote with a soapstone pencil, like chalk on a blackboard.",
      "ခေါက်စာအုပ်ဖြစ်သော ပုရပိုက်များတွင် အမည်းနှင့် အဖြူ ရှိသည်။ ပုရပိုက်မည်းပေါ်တွင် ကျောက်ဖြူခဲတံဖြင့် ကျောက်သင်ပုန်းပေါ် မြေဖြူဖြင့် ရေးသကဲ့သို့ ရေးကြသည်။"),
    L("Monasteries kept the books, and monks were the teachers. For centuries, the monastery school is where children in Myanmar learned to read and write.",
      "ဘုန်းကြီးကျောင်းများက စာအုပ်များကို ထိန်းသိမ်းခဲ့ပြီး ဘုန်းတော်ကြီးများက ဆရာ ဖြစ်ခဲ့ကြသည်။ ရာစုနှစ်ပေါင်းများစွာ မြန်မာကလေးများ စာဖတ်၊ စာရေး သင်ယူခဲ့ရာ နေရာမှာ ဘုန်းကြီးကျောင်း ဖြစ်သည်။"),
], .6))

# ------------------------------------------------------------------ 4. How it works
add("h4", chap(4, "How it *works*", L("Part four: how the alphabet works.", "အပိုင်း ၄ - အက္ခရာ ဘယ်လို အလုပ်လုပ်သလဲ။"), "novices"))
add("works", story([
    {"kick": "The Burmese alphabet", "count": 33, "label": "basic consonant letters"},
    {"glyphs": [["က", "MM", "ka", ""], ["ခ", "MM", "kha", ""], ["ဂ", "MM", "ga", ""]], "lit": 3, "title": "Each one says *“a”*"},
    {"compose": [["က", "ka"], ["◌ိ", "+ i"], ["ကိ", "ki"]], "title": "Add a mark…"},
    {"compose": [["က", "ka"], ["◌ု", "+ u"], ["ကု", "ku"]], "title": "…the sound *changes*"},
    {"kick": "The word for this", "big": "An *abugida*", "small": "Hindi, Thai and Khmer work the same way"},
], "kamawasa", [
    L("The Burmese alphabet has 33 basic consonant letters.",
      "မြန်မာအက္ခရာတွင် အခြေခံ ဗျည်း ၃၃ လုံး ရှိသည်။", say="The Burmese alphabet has thirty-three basic consonant letters."),
    L("Each one already carries a built-in vowel sound. Ka. Kha. Ga.",
      "တစ်လုံးချင်းစီတွင် သရအသံ တစ်ခု ပါဝင်ပြီးသား ဖြစ်သည်။ က၊ ခ၊ ဂ။", say="Each one already carries a built-in vowel sound. Kah. Khah. Gah."),
    L("Add a small mark on top, and the vowel changes. Ka becomes ki.",
      "အပေါ်တွင် အမှတ်အသားလေး တစ်ခု ထည့်လိုက်လျှင် သရအသံ ပြောင်းသွားသည်။ က သည် ကိ ဖြစ်သွားသည်။",
      say="Add a small mark on top, and the vowel changes. Kah becomes kee."),
    L("Add a mark below instead, and it becomes ku.",
      "အောက်တွင် အမှတ်အသား ထည့်လိုက်လျှင်မူ ကု ဖြစ်သွားသည်။", say="Add a mark below instead, and it becomes koo."),
    L("Linguists call this kind of writing system an abugida. Hindi, Thai and Khmer work the same way, because they share the same ancestor.",
      "ဘာသာဗေဒပညာရှင်များက ဤကဲ့သို့သော ရေးသားမှုစနစ်ကို \"အဗူဂီဒါ\" ဟု ခေါ်ကြသည်။ ဟိန္ဒီ၊ ထိုင်းနှင့် ခမာတို့လည်း ဘိုးဘေးတူ ဖြစ်သောကြောင့် ထိုနည်းအတိုင်း အလုပ်လုပ်ကြသည်။"),
], .62))

add("chant", cart("chant", "Every classroom in Myanmar", "Ka gyi, kha gwe…", [
    L("Children in Myanmar learn the letters by chanting their names out loud.",
      "မြန်မာကလေးများသည် အက္ခရာများကို ၎င်းတို့၏ အမည်များအတိုင်း အသံကျယ်ကျယ် ရွတ်ဆို၍ သင်ယူကြသည်။"),
    L("Ka gyi, kha gwe, ga nge, ga gyi, nga.",
      "ကကြီး၊ ခခွေး၊ ဂငယ်၊ ဃကြီး၊ င။"),
    L("Many names describe the letter itself. Ka gyi means big ka, and ga nge means small ga.",
      "အမည်အများစုသည် စာလုံးကိုယ်တိုင်ကို ဖော်ပြသည်။ ကကြီး ဆိုသည်မှာ ကအကြီး၊ ဂငယ် ဆိုသည်မှာ ဂအငယ် ဟု အဓိပ္ပာယ်ရသည်။"),
], cap="tl"))

add("details", story([
    {"glyphs": [["၁", "MM", "1", ""], ["၂", "MM", "2", ""], ["၃", "MM", "3", ""], ["၉", "MM", "9", ""]], "lit": 4, "title": "Its own *numbers*"},
    {"glyphs": [["။", "MM", "full stop", ""], ["၊", "MM", "comma", ""]], "lit": 2, "title": "Lines, not *dots*"},
    {"big": "No spaces between *words*", "small": "Spaces separate phrases instead"},
    {"glyph": "ဗုဒ္ဓ", "wmul": 1.8, "gsize": 250, "base": .5, "title": "Letters that *stack*", "label": "“Buddha”, a word from Pali"},
    {"glyphs": [["မာ", "MM", "ma", "low"], ["မ", "MM", "ma", "creaky"], ["မား", "MM", "ma", "high"]], "lit": 3, "title": "Same sound, different *tone*"},
], "gubyaukgyi", [
    L("A few more surprises. Burmese has its own digits, from zero to nine.",
      "အံ့ဩစရာ နောက်ထပ် အနည်းငယ် ရှိသေးသည်။ မြန်မာစာတွင် သုညမှ ကိုးအထိ ကိုယ်ပိုင် ဂဏန်းများ ရှိသည်။"),
    L("A sentence ends with two short vertical lines instead of a dot. One line works like a comma.",
      "ဝါကျတစ်ကြောင်းကို အစက်အစား မျဉ်းဒေါင်းတို နှစ်ချောင်းဖြင့် အဆုံးသတ်သည်။ မျဉ်းတစ်ချောင်းက ကော်မာကဲ့သို့ အလုပ်လုပ်သည်။"),
    L("There are usually no spaces between words. Spaces separate phrases instead.",
      "စကားလုံးများကြားတွင် ပုံမှန်အားဖြင့် ကွက်လပ် မထားပါ။ ယင်းအစား စကားစုများကြားတွင် ကွက်လပ် ခြားသည်။"),
    L("Some words from Pali stack one letter on top of another, like in the word Buddha.",
      "ပါဠိမှ လာသော စကားလုံးအချို့တွင် ဗုဒ္ဓ ဟူသော စကားလုံးကဲ့သို့ စာလုံးတစ်လုံးပေါ်တွင် တစ်လုံး ဆင့်ရေးသည်။"),
    L("And Burmese is a tonal language. The same syllable, ma, can be said in different tones, and the spelling shows you which one.",
      "ထို့ပြင် မြန်မာဘာသာသည် အသံအနိမ့်အမြင့်ရှိသော ဘာသာစကား ဖြစ်သည်။ \"မ\" ဟူသော အသံတစ်ခုတည်းကို အသံအမျိုးမျိုးဖြင့် ထွက်နိုင်ပြီး စာလုံးပေါင်းက မည်သည့်အသံကို ထွက်ရမည်ကို ပြသည်။",
      say="And Burmese is a tonal language. The same syllable, mah, can be said in different tones, and the spelling shows you which one."),
], .6))

add("modern", story([
    {"kick": "One script, many languages", "big": "Mon, Shan, Karen and *Pali*"},
    {"big": "From palm leaf to *smartphone*"},
], "novice_smile", [
    L("Today, versions of this script are used to write Mon, Shan, Karen and other languages, as well as the sacred Pali texts of Buddhism.",
      "ယနေ့တွင် ဤအက္ခရာ၏ ပုံစံမျိုးစုံကို မွန်၊ ရှမ်း၊ ကရင်နှင့် အခြားဘာသာစကားများ အပြင် ဗုဒ္ဓဘာသာ၏ မြင့်မြတ်သော ပါဠိကျမ်းများကို ရေးသားရန် အသုံးပြုကြသည်။"),
    L("And it made a giant leap, from palm leaf to smartphone. But not without a fight.",
      "ထို့ပြင် ပေရွက်မှ စမတ်ဖုန်းအထိ ခုန်ပျံကျော်လွှားခဲ့သည်။ သို့သော် လွယ်လွယ်ကူကူ မဟုတ်ခဲ့ပါ။"),
], .55))

add("phone", {"type": "phone", "kicker": "The font war", "heading": "Zawgyi vs Unicode",
              "caption": "Two ways to type Burmese, and they could not read each other", "bg": bg("bagan_dusk", .6),
              "reveal": True, "reveal_at": [1, 2, 3],
              "messages": [{"text": "မင်္ဂလာပါ", "me": True}, {"text": "□□□ ?? □□"}, {"text": "Unicode ✓ မင်္ဂလာပါ"}],
              "lines": [
                  L("For years, many phones in Myanmar used a popular font called Zawgyi, which did not follow the international Unicode standard.",
                    "နှစ်ပေါင်းများစွာ မြန်မာနိုင်ငံရှိ ဖုန်းအများအပြားသည် နိုင်ငံတကာ ယူနီကုဒ်စံနှုန်းကို မလိုက်နာသော ဇော်ဂျီဖောင့်ကို အသုံးပြုခဲ့ကြသည်။"),
                  L("Send a message from one system to the other, and it turned into a jumble of broken letters.",
                    "စနစ်တစ်ခုမှ အခြားတစ်ခုသို့ မက်ဆေ့ချ်ပို့လိုက်လျှင် ကျိုးပဲ့နေသော စာလုံးများ ရောထွေးသွားသည်။"),
                  L("In 2019, Myanmar officially began switching to Unicode, so that everyone can read the same letters.",
                    "၂၀၁၉ ခုနှစ်တွင် လူတိုင်း တူညီသော စာလုံးများကို ဖတ်နိုင်စေရန် မြန်မာနိုင်ငံသည် ယူနီကုဒ်သို့ တရားဝင် စတင်ပြောင်းလဲခဲ့သည်။",
                    say="In twenty nineteen, Myanmar officially began switching to Unicode, so that everyone can read the same letters."),
              ]})

# ------------------------------------------------------------------ the verdict + comment challenge
add("end", story([
    {"kick": "So, is it number one?", "big": "Different lists, different *winners*"},
    {"kick": "Your turn", "search": SEARCH, "small": "Screenshot it and share it in the comments, or type your top 3"},
    {"big": "Your favourite Burmese *letter*?", "small": "Try writing your name in Burmese below"},
    {"big": "See you in the *comments*"},
], "bagan_sunrise", [
    L("So, is Burmese really the most beautiful alphabet in the world? Different lists crown different winners.",
      "ဒါဆို မြန်မာအက္ခရာဟာ တကယ်ပဲ ကမ္ဘာပေါ်မှာ အလှဆုံးလား။ စာရင်းအမျိုးမျိုးက အနိုင်ရသူ အမျိုးမျိုးကို ရွေးကြပါတယ်။"),
    L("Search: most beautiful alphabets in the world. Screenshot your results and share them in the comments, or just type your top three.",
      "\"most beautiful alphabets in the world\" လို့ ရှာပါ။ ရလဒ်ကို screenshot ရိုက်ပြီး comment မှာ မျှဝေပါ၊ ဒါမှမဟုတ် သင့်ရဲ့ ထိပ်ဆုံး သုံးခုကို ရေးပေးပါ။"),
    L("Which Burmese letter is your favourite? Try writing your name in Burmese.",
      "သင် အကြိုက်ဆုံး မြန်မာစာလုံးက ဘယ်ဟာလဲ။ သင့်နာမည်ကို မြန်မာလို ရေးကြည့်ပါ။"),
    L("See you in the comments.", "comment မှာ တွေ့ကြမယ်။"),
], .5))

S = [sc for _, sc in NEW]
IDX = {n: i for i, (n, _) in enumerate(NEW)}

SHORTS = [
    {"id": "short-01-why-round", "parts": ["square", "stylus", "end"],
     "hook": "Why is Burmese so *round*?",
     "caption": "Burmese letters used to be square. Then palm leaves changed everything. Search 'most beautiful alphabets in the world' and share your top 3!",
     "hashtags": ["#Myanmar", "#Burmese", "#Alphabet", "#Languages", "#History"]},
    {"id": "short-02-from-india", "parts": ["brahmi", "map", "end"],
     "hook": "Burmese letters from *India*?",
     "caption": "The Burmese alphabet has a 2,000-year-old ancestor: Brahmi, carved in stone by Emperor Ashoka. Search 'most beautiful alphabets in the world' and share your top 3!",
     "hashtags": ["#Myanmar", "#Burmese", "#Alphabet", "#Brahmi", "#History"]},
]

ep = {
    "id": "07-beautiful-alphabet",
    "title": "The world's most beautiful alphabet?",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "short_endcard_title": "The world's most beautiful alphabet?",
    "theme": "pop",
    "author_intro": False,  # no author photo or bio in this episode
    "music": {"style": "pulse", "level_lufs": -27},
    "subtitle_scale": 1.15,
    "subtitle_my_scale": 1.33,
    "subtitle_v_margins": [560, 330],
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.06,
                 "gap_scale": 0.8, "lead": 0.15,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": [{"id": s["id"], "hook": s["hook"], "scenes": [IDX[p] for p in s["parts"]], "caption": s["caption"],
                "hashtags": s["hashtags"]} for s in SHORTS],
    "thumbnail": {"kicker": "Is it #1?", "text": "Most beautiful|alphabet?", "size": 140, "letters": "မြန်မာ",
                  "letter_size": 260, "bg": bg("palmleaf", .3)},
    "sources": [
        "Wikipedia. \"Burmese alphabet.\" https://en.wikipedia.org/wiki/Burmese_alphabet",
        "Wikipedia. \"Mon–Burmese script.\" https://en.wikipedia.org/wiki/Mon%E2%80%93Burmese_script",
        "Wikipedia. \"Brahmi script.\" https://en.wikipedia.org/wiki/Brahmi_script",
        "Wikipedia. \"Myazedi inscription.\" https://en.wikipedia.org/wiki/Myazedi_inscription",
        "Wikipedia. \"Pyu script.\" https://en.wikipedia.org/wiki/Pyu_script",
        "UNESCO World Heritage Centre. \"Pyu Ancient Cities\" (inscribed 2014). https://whc.unesco.org/en/list/1444",
        "The Unicode Standard, chapter 16: Myanmar. https://www.unicode.org/versions/latest/",
        "Matador Network. \"The most beautiful alphabets in the world\" (one of several online rankings).",
        "Southeast Asia Globe / seasia.co. \"Why is Myanmar's alphabet so round?\"",
        "TechCrunch and 9to5Google, on Myanmar's official switch from Zawgyi to Unicode (October 2019).",
        "Photos: Wikimedia Commons (see images/CREDITS.md). Cartoons and music: original. Map data: Natural Earth (public domain).",
    ],
    "upload": {
        "titles": [
            "The World's Most Beautiful Alphabet? The 2,000-Year Story of Burmese Letters",
            "Why Are Burmese Letters So Round? The History of the Myanmar Alphabet",
            "From India to Bagan: How the Burmese Alphabet Was Born",
        ],
        "description": ("Some lists call Burmese the most beautiful alphabet in the world. But where did these round letters come from?\n\n"
                        "From Emperor Ashoka's Brahmi script around 250 BC, through South India, the Pyu and the Mon, to the Myazedi "
                        "inscription of Bagan (c. 1113 AD), and from square letters on stone to round letters on palm leaves. Plus: how the "
                        "alphabet works, why children chant \"ka gyi, kha gwe\", and the Zawgyi vs Unicode font war.\n\n"
                        "YOUR TURN: search \"most beautiful alphabets in the world\" and share a screenshot of your results in the comments, "
                        "or type your top 3. Which Burmese letter is your favourite?\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": ("Narration: AI voice. Music: original. Visuals: openly licensed photos (Wikimedia Commons) and original animations."),
        "tags": ["Burmese alphabet", "Myanmar alphabet", "Burmese script", "most beautiful alphabet", "most beautiful alphabets in the world",
                 "Myanmar language", "Burmese language", "Brahmi script", "Myazedi inscription", "Pyu", "Mon", "Bagan", "palm leaf manuscript",
                 "abugida", "writing systems", "history of writing", "Zawgyi", "Unicode", "Myanmar history"],
        "hashtags": ["#Myanmar", "#Burmese", "#Alphabet", "#Languages", "#History"],
    },
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(l["en"].split()) for s in S for l in s["lines"])
print(f"{len(S)} scenes, {words} words")
for sh in SHORTS:
    print(sh["id"], sum(len(l["en"].split()) for p in sh["parts"] for l in dict(NEW)[p]["lines"]), "words")
