"""Shorts pack 01: the top five ideas from research/shorts-ideas (ranks 1-5). Builds episode.json.

Standalone vertical Shorts in the "pop" style, with English narration and Burmese subtitles.
Build with:  python3 pipeline/build.py episodes/shorts-01-top-five --only shorts

1. Myanmar passport rules changed again (2026)
2. This job ad is a trap: 5 red flags
3. Passport, CI or pink card: what's the difference?
4. Burma or Myanmar?
5. Why Myanmar people have no surnames

Sources are listed in `sources`. The rules change often, so short 1 tells viewers to check the official notice.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
C = json.loads((HERE / "images" / "credits.json").read_text())

SAY = {"Nay Pyi Taw": "Nay Pyi Daw", " CI ": " C I ", " CI,": " C I,", " CI.": " C I.", "Myanma ": "Myan-mah ", "Myanma,": "Myan-mah,",
       "Bama": "Bah-mah", "Daw ": "Daw ", "Aung San Suu Kyi": "Aung San Soo Chee", "Myawaddy": "Mya-wad-dy"}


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


NEW = []


def add(name, scene):
    NEW.append((name, scene))


# ------------------------------------------------------------------ 1. Passport rules changed again
add("pp1", story([
    {"kick": "2026 update", "big": "Myanmar passport rules *changed*"},
    {"kick": "March 2026", "big": "A new *Passport Law*", "small": "It replaces the old law from 1920"},
    {"big": "Approve, refuse, *cancel*", "small": "A central board now decides"},
    {"big": "You need a *digital ID* number", "small": "From the new national ID system"},
], "chiangmai_gate", [
    L("If you hold a Myanmar passport, the rules changed again this year. Here's what to know.",
      "မြန်မာနိုင်ငံကူးလက်မှတ် ကိုင်ဆောင်ထားသူဆိုရင် ဒီနှစ်မှာ စည်းမျဉ်းတွေ ထပ်ပြောင်းသွားပြန်ပါပြီ။ သိထားသင့်တာတွေကို ပြောပြပါမယ်။"),
    L("In March 2026, a new Passport Law replaced the old law from 1920.",
      "၂၀၂၆ မတ်လမှာ နိုင်ငံကူးလက်မှတ်ဥပဒေ အသစ်က ၁၉၂၀ ပြည့်နှစ် ဥပဒေဟောင်းကို အစားထိုးခဲ့ပါတယ်။",
      say="In March twenty twenty-six, a new Passport Law replaced the old law from nineteen twenty."),
    L("A central board can now approve, refuse, restrict or cancel passports.",
      "ဗဟိုအဖွဲ့တစ်ခုက နိုင်ငံကူးလက်မှတ်တွေကို ခွင့်ပြုခြင်း၊ ငြင်းပယ်ခြင်း၊ ကန့်သတ်ခြင်း ဒါမှမဟုတ် ပယ်ဖျက်ခြင်း ပြုလုပ်နိုင်ပါပြီ။"),
    L("Applicants also need a number from the new digital ID system.",
      "လျှောက်ထားသူတွေဟာ ဒစ်ဂျစ်တယ် မှတ်ပုံတင်စနစ်သစ်က နံပါတ်တစ်ခုလည်း လိုအပ်ပါတယ်။"),
], .6))
add("pp2", story([
    {"kick": "Since late August", "big": "Some cases need *Nay Pyi Taw* approval"},
    {"kick": "Job passports, some embassies", "count": 25, "suf": "%", "label": "of your salary sent home, with receipts"},
    {"big": "Check the *official* notice first", "small": "Never pay a broker for a shortcut"},
    {"big": "Send this to someone *abroad*"},
], "border_post", [
    L("Since late August, some applications at embassies, including in Thailand, need clearance from Nay Pyi Taw first. Some types were paused.",
      "သြဂုတ်လနှောင်းပိုင်းကစပြီး ထိုင်းအပါအဝင် သံရုံးတွေမှာ လျှောက်လွှာအချို့အတွက် နေပြည်တော်ရဲ့ ခွင့်ပြုချက်ကို အရင်ယူရပါတယ်။ အမျိုးအစားအချို့ကို ရပ်ဆိုင်းထားပါတယ်။"),
    L("Some embassies also ask workers renewing a job passport to prove they sent a quarter of their salary home through approved banks, and paid tax.",
      "သံရုံးအချို့က အလုပ်သမား နိုင်ငံကူးလက်မှတ် သက်တမ်းတိုးသူတွေကို လစာရဲ့ လေးပုံတစ်ပုံကို ခွင့်ပြုထားတဲ့ ဘဏ်တွေကနေ အိမ်ကို ပို့ခဲ့ကြောင်းနဲ့ အခွန်ဆောင်ခဲ့ကြောင်း သက်သေပြခိုင်းပါတယ်။"),
    L("Rules can change overnight. Check your embassy's latest notice before you apply, and never pay a broker who promises a shortcut.",
      "စည်းမျဉ်းတွေက တစ်ညတည်းနဲ့ ပြောင်းသွားနိုင်ပါတယ်။ မလျှောက်ခင် သံရုံးရဲ့ နောက်ဆုံးထုတ်ပြန်ချက်ကို စစ်ဆေးပါ။ အမြန်လမ်း ကတိပေးတဲ့ ပွဲစားကို ဘယ်တော့မှ ငွေမပေးပါနဲ့။"),
    L("Send this to someone abroad who needs to know.",
      "သိဖို့လိုတဲ့ ပြည်ပရောက် တစ်ယောက်ယောက်ဆီ ဒါကို ပို့ပေးပါ။"),
], .8))

# ------------------------------------------------------------------ 2. This job ad is a trap
add("ad", {"type": "phone", "kicker": "Too good to be true", "heading": "A job ad like this one",
           "caption": "Scam gangs use ads like this to recruit", "bg": bg("scam_13", .5),
           "reveal": True, "reveal_at": [1, 2, 3],
           "messages": [{"text": "HIRING NOW: customer service job in Thailand. $1,500 a month. No experience needed!"},
                        {"text": "Free flight and visa. Start next week."},
                        {"text": "Message us on Telegram only."}],
           "lines": [
               L("This job ad looks perfect. That's the problem.",
                 "ဒီအလုပ်ကြော်ငြာက ပြီးပြည့်စုံနေသလိုပဲ။ ပြဿနာက အဲဒါပါပဲ။"),
               L("Scam gangs use ads like this to lure people into compounds, on the Myanmar border and across Southeast Asia, where they are forced to scam others.",
                 "လိမ်လည်ရေးဂိုဏ်းတွေဟာ ဒီလိုကြော်ငြာတွေနဲ့ လူတွေကို မြန်မာနယ်စပ်နဲ့ အရှေ့တောင်အာရှတစ်ဝှမ်းက ခြံဝင်းတွေထဲ မက်လုံးပေးခေါ်ယူပြီး အခြားသူတွေကို အတင်းအကျပ် လိမ်လည်ခိုင်းပါတယ်။"),
               L("Here are five red flags.", "သတိထားရမယ့် အချက် ငါးချက် ရှိပါတယ်။"),
           ]})
add("flags", story([
    {"kick": "Red flag 1", "big": "Big pay, *no* experience"},
    {"kick": "Red flag 2", "big": "Chat apps *only*", "small": "No office, no contract"},
    {"kick": "Red flag 3", "big": "Free flight. Leave *now*."},
    {"kick": "Red flag 4", "big": "The location *changes*", "small": "Thailand… then a border crossing"},
    {"kick": "Red flag 5", "big": "They keep your *passport*"},
    {"big": "Send this to someone *job hunting*"},
], "scam_16", [
    L("One: big pay, and no experience needed. If it sounds too good to be true, it probably is.",
      "တစ်: လစာများပြီး အတွေ့အကြုံ မလိုဘူး။ ယုံရခက်လောက်အောင် ကောင်းနေရင် အများအားဖြင့် လိမ်တာပါ။"),
    L("Two: the only contact is Facebook, Telegram, or a friend of a friend. No real office, and no contract.",
      "နှစ်: ဆက်သွယ်ဖို့ Facebook၊ Telegram ဒါမှမဟုတ် သူငယ်ချင်းရဲ့ သူငယ်ချင်းပဲ ရှိတယ်။ ရုံးအစစ်မရှိ၊ စာချုပ်မရှိ။"),
    L("Three: they pay for your flight and visa, and want you to leave fast.",
      "သုံး: လေယာဉ်လက်မှတ်နဲ့ ဗီဇာကို သူတို့ကပေးပြီး မြန်မြန်ထွက်လာခိုင်းတယ်။"),
    L("Four: the job is supposed to be in Thailand, but the trip ends with a border crossing.",
      "လေး: အလုပ်က ထိုင်းမှာလို့ ပြောပေမယ့် ခရီးစဉ်က နယ်စပ်ဖြတ်ကူးခြင်းနဲ့ အဆုံးသတ်တယ်။"),
    L("Five: someone asks to keep your passport. That is never normal.",
      "ငါး: တစ်ယောက်ယောက်က သင့်နိုင်ငံကူးလက်မှတ်ကို သိမ်းထားမယ်လို့ ပြောတယ်။ ဒါဟာ ဘယ်တော့မှ ပုံမှန်မဟုတ်ပါဘူး။"),
    L("Send this to anyone looking for work abroad. One share can save someone.",
      "ပြည်ပမှာ အလုပ်ရှာနေသူ မည်သူ့ထံမဆို ဒါကို ပို့ပေးပါ။ မျှဝေမှုတစ်ခုက တစ်ယောက်ယောက်ကို ကယ်တင်နိုင်ပါတယ်။"),
], .6))

# ------------------------------------------------------------------ 3. Passport, CI or pink card
add("docs1", story([
    {"big": "Three *documents*", "small": "Passport · CI · Pink card"},
    {"kick": "1 · Passport", "big": "Issued by *Myanmar*", "small": "Needed for a visa, and to travel"},
], "maesot_town", [
    L("Passport, CI, or pink card? Here's the difference, in under a minute.",
      "နိုင်ငံကူးလက်မှတ်၊ CI ဒါမှမဟုတ် ပန်းရောင်ကတ်။ ကွာခြားချက်ကို တစ်မိနစ်အတွင်း ပြောပြပါမယ်။"),
    L("A passport is issued by the Myanmar government. You need it to get a visa, and to travel.",
      "နိုင်ငံကူးလက်မှတ်ကို မြန်မာအစိုးရက ထုတ်ပေးပါတယ်။ ဗီဇာရဖို့နဲ့ ခရီးသွားဖို့ လိုအပ်ပါတယ်။"),
], .6))
add("docs2", {"type": "cartoon", "cartoon": "cicentre", "kicker": "2 · CI", "heading": "Certificate of Identity", "lines": [
    L("A CI, or Certificate of Identity, is issued by the Myanmar embassy at CI centres in Thailand. Without one, many workers can't work or travel legally.",
      "CI ခေါ် Certificate of Identity ကို ထိုင်းနိုင်ငံရှိ CI စင်တာတွေမှာ မြန်မာသံရုံးက ထုတ်ပေးပါတယ်။ မရှိရင် အလုပ်သမား အများအပြား တရားဝင် အလုပ်မလုပ်နိုင်၊ ခရီးမသွားနိုင်ပါဘူး။"),
    L("But applicants are checked against the junta's databases, so many activists can't get one.",
      "ဒါပေမဲ့ လျှောက်ထားသူတွေကို စစ်ကောင်စီရဲ့ ဒေတာဘေ့စ်တွေနဲ့ စစ်ဆေးတဲ့အတွက် လှုပ်ရှားသူ အများအပြား မရနိုင်ကြပါဘူး။"),
]})
add("docs3", story([
    {"kick": "3 · Pink card", "big": "A *Thai* registration card", "small": "Tied to a work permit, mainly for manual jobs"},
    {"kick": "Human Rights Watch, 2025", "big": "Watch out for *fakes*", "small": "Ask a trusted legal aid group, not a broker"},
    {"big": "Share with someone *new* in Thailand"},
], "maesot_border", [
    L("A pink card is a Thai registration card, tied to a work permit. It's mainly for manual jobs.",
      "ပန်းရောင်ကတ်ဆိုတာ အလုပ်လုပ်ခွင့်နဲ့ ချိတ်ဆက်ထားတဲ့ ထိုင်းမှတ်ပုံတင်ကတ် ဖြစ်ပါတယ်။ အဓိကအားဖြင့် ကာယလုပ်ငန်းတွေအတွက် ဖြစ်ပါတယ်။"),
    L("Human Rights Watch warns that many cards Myanmar workers get turn out to be fake. Ask a trusted legal aid group, not a broker.",
      "မြန်မာအလုပ်သမားတွေ ရတဲ့ ကတ်အများအပြားဟာ အတုဖြစ်နေတတ်တယ်လို့ Human Rights Watch က သတိပေးပါတယ်။ ပွဲစားကို မမေးဘဲ ယုံကြည်ရတဲ့ ဥပဒေအကူအညီအဖွဲ့ကို မေးပါ။"),
    L("Save this, and share it with someone new in Thailand.",
      "ဒါကို သိမ်းထားပြီး ထိုင်းကို ရောက်ခါစ တစ်ယောက်ယောက်ကို မျှဝေပေးပါ။"),
], .6))

# ------------------------------------------------------------------ 4. Burma or Myanmar?
add("name1", story([
    {"big": "Burma or *Myanmar*?"},
    {"kick": "In Burmese", "big": "*Both* names are old", "small": "Myanma: formal and written · Bama: everyday speech"},
    {"kick": "June 1989", "big": "Burma becomes *Myanmar*", "small": "The English name only"},
    {"big": "Rangoon → *Yangon*", "small": "The same law renamed cities too"},
], "bagan_sunrise", [
    L("Burma or Myanmar? Which name is right?", "ဗမာလား၊ မြန်မာလား။ ဘယ်နာမည်က မှန်တာလဲ။"),
    L("In Burmese, both names are old. Myanma is the formal, written name. Bama is how people say it in everyday speech.",
      "မြန်မာဘာသာမှာ နာမည်နှစ်ခုလုံး ရှေးကတည်းက ရှိပါတယ်။ မြန်မာ က စာပေသုံး တရားဝင်နာမည်ဖြစ်ပြီး ဗမာ က နေ့စဉ်ပြောဆိုရာမှာ သုံးတဲ့နာမည် ဖြစ်ပါတယ်။"),
    L("In 1989, the military government changed the English name, from the Union of Burma to the Union of Myanmar.",
      "၁၉၈၉ ခုနှစ်မှာ စစ်အစိုးရက အင်္ဂလိပ်အမည်ကို Union of Burma ကနေ Union of Myanmar သို့ ပြောင်းခဲ့ပါတယ်။",
      say="In nineteen eighty-nine, the military government changed the English name, from the Union of Burma to the Union of Myanmar."),
    L("The same law renamed cities too. Rangoon became Yangon.",
      "အဲဒီဥပဒေကပဲ မြို့တွေကိုလည်း နာမည်ပြောင်းခဲ့ပါတယ်။ Rangoon က Yangon ဖြစ်သွားပါတယ်။"),
], .55))
add("name2", story([
    {"kick": "The argument", "big": "More *inclusive*? Or no right to rename?"},
    {"big": "The UN says *Myanmar*", "small": "Some opposition groups and governments kept “Burma”"},
    {"big": "Which one do *you* say?", "small": "Comment: Burma or Myanmar"},
], "p02", [
    L("The government said Myanmar was more inclusive of ethnic minorities. Critics said the military had no right to rename the country without asking the people.",
      "မြန်မာ ဆိုတဲ့နာမည်က တိုင်းရင်းသားလူနည်းစုတွေကို ပိုပြီး အကျုံးဝင်တယ်လို့ အစိုးရက ပြောပါတယ်။ ပြည်သူတွေကို မမေးဘဲ နိုင်ငံနာမည်ပြောင်းပိုင်ခွင့် စစ်တပ်မှာ မရှိဘူးလို့ ဝေဖန်သူတွေက ပြောပါတယ်။"),
    L("The United Nations accepted the change. Some opposition groups and foreign governments kept saying Burma.",
      "ကုလသမဂ္ဂက အပြောင်းအလဲကို လက်ခံခဲ့ပါတယ်။ အတိုက်အခံအဖွဲ့အချို့နဲ့ နိုင်ငံခြားအစိုးရအချို့ကတော့ Burma လို့ ဆက်ခေါ်ခဲ့ကြပါတယ်။"),
    L("So both are correct. In English, the choice became political. Which one do you say? Tell me in the comments.",
      "ဒါကြောင့် နှစ်ခုလုံး မှန်ပါတယ်။ အင်္ဂလိပ်လိုမှာတော့ ရွေးချယ်မှုက နိုင်ငံရေးဆန်လာခဲ့ပါတယ်။ သင်ကတော့ ဘယ်လိုခေါ်လဲ။ Comment မှာ ပြောပြပါ။"),
], .55))

# ------------------------------------------------------------------ 5. No surnames
MON = [["က", "MM", "ka", ""], ["ခ", "MM", "kha", ""], ["ဂ", "MM", "ga", ""], ["ဃ", "MM", "ga", ""], ["င", "MM", "nga", ""]]
add("sur1", story([
    {"big": "No *surnames*. None.", "small": "Most people in Myanmar don't have one"},
    {"big": "No *family* name", "small": "And a woman keeps her own name when she marries"},
    {"big": "Your *birthday* picks the letter", "small": "The day of the week you were born"},
    {"glyphs": MON, "lit": 5, "title": "Born on a *Monday*?"},
], "p11", [
    L("In Myanmar, most people have no surname. None at all.",
      "မြန်မာနိုင်ငံမှာ လူအများစုဟာ မျိုးရိုးအမည် မရှိပါဘူး။ လုံးဝ မရှိပါဘူး။"),
    L("A child's name is chosen on its own. Parents and children don't share a family name, and a woman keeps her own name when she marries.",
      "ကလေးရဲ့နာမည်ကို သီးခြားရွေးပါတယ်။ မိဘနဲ့ သားသမီးတွေ မိသားစုအမည် မျှဝေမသုံးကြပါဘူး။ အမျိုးသမီးတွေ လက်ထပ်တဲ့အခါလည်း ကိုယ့်နာမည်ကိုယ် ဆက်သုံးပါတယ်။"),
    L("Many parents pick the first letter from the day of the week the baby was born.",
      "မိဘအများအပြားက ကလေးမွေးတဲ့ နေ့နံကို ကြည့်ပြီး နာမည်ရဲ့ ပထမစာလုံးကို ရွေးကြပါတယ်။"),
    L("Born on a Monday? Your name might start with ka, kha, ga, or nga.",
      "တနင်္လာနေ့ မွေးသလား။ သင့်နာမည်က က၊ ခ၊ ဂ၊ ဃ ဒါမှမဟုတ် င နဲ့ စနိုင်ပါတယ်။",
      say="Born on a Monday? Your name might start with kah, khah, gah, or ngah."),
], .55))
add("sur2", story([
    {"kick": "Titles that change with age", "big": "U · Daw · Ko · Ma · *Maung*"},
    {"kick": "Even famous names", "big": "Aung San + Suu + *Kyi*", "small": "Father · grandmother · mother"},
    {"big": "What does *your* name mean?"},
], "novice_smile", [
    L("Before the name, people add a title that changes with age. U for older men, Daw for older women, Ko and Ma for younger adults, and Maung for boys.",
      "နာမည်ရှေ့မှာ အသက်အလိုက် ပြောင်းလဲတဲ့ ရှေ့ဆက်ကို ထည့်ပါတယ်။ အသက်ကြီးသူ အမျိုးသားတွေအတွက် ဦး၊ အသက်ကြီးသူ အမျိုးသမီးတွေအတွက် ဒေါ်၊ လူငယ်တွေအတွက် ကို နဲ့ မ၊ ကောင်လေးတွေအတွက် မောင် ဖြစ်ပါတယ်။",
      say="Before the name, people add a title that changes with age. Oo for older men, Daw for older women, Ko and Mah for younger adults, and Maung for boys."),
    L("Some names honour family. Aung San Suu Kyi's name mixes her father's name, her grandmother's, and her mother's.",
      "နာမည်အချို့က မိသားစုကို ဂုဏ်ပြုပါတယ်။ အောင်ဆန်းစုကြည် ရဲ့နာမည်မှာ ဖခင်၊ အဖွားနဲ့ မိခင်တို့ရဲ့ နာမည်တွေ ရောနှောပါဝင်ပါတယ်။"),
    L("What does your name mean? Tell me in the comments.",
      "သင့်နာမည်က ဘာအဓိပ္ပာယ်ရလဲ။ Comment မှာ ပြောပြပါ။"),
], .55))

S = [sc for _, sc in NEW]
IDX = {n: i for i, (n, _) in enumerate(NEW)}

SHORTS = [
    {"id": "short-01-passport-rules", "parts": ["pp1", "pp2"], "hook": "Passport rules *changed* again",
     "endcard_title": "Myanmar passport rules: 2026",
     "caption": "Myanmar passport rules changed again in 2026: a new Passport Law, Nay Pyi Taw approvals, and remittance proof for job passports. Always check your embassy's latest notice.",
     "hashtags": ["#Myanmar", "#Passport", "#MigrantWorkers", "#Thailand", "#Burma"]},
    {"id": "short-02-job-ad-trap", "parts": ["ad", "flags"], "hook": "This job ad is a *trap*",
     "endcard_title": "5 red flags in a job ad",
     "caption": "5 red flags that a job abroad is a scam-compound trap. Send this to someone looking for work.",
     "hashtags": ["#ScamAlert", "#Myanmar", "#HumanTrafficking", "#JobScam", "#Thailand"]},
    {"id": "short-03-passport-ci-pink-card", "parts": ["docs1", "docs2", "docs3"], "hook": "Passport, CI or *pink card*?",
     "endcard_title": "Passport, CI or pink card?",
     "caption": "Passport, CI or pink card: the three documents Myanmar workers in Thailand hear about, explained in under a minute.",
     "hashtags": ["#Myanmar", "#Thailand", "#PinkCard", "#MigrantWorkers", "#Passport"]},
    {"id": "short-04-burma-or-myanmar", "parts": ["name1", "name2"], "hook": "Burma or *Myanmar*?",
     "endcard_title": "Burma or Myanmar?",
     "caption": "Burma or Myanmar: which name is right? Both are old Burmese names, but in English the choice became political. Which do you say?",
     "hashtags": ["#Myanmar", "#Burma", "#History", "#Language", "#DidYouKnow"]},
    {"id": "short-05-no-surnames", "parts": ["sur1", "sur2"], "hook": "No *surnames* in Myanmar?",
     "endcard_title": "Why Myanmar has no surnames",
     "caption": "Most people in Myanmar have no surname. Here's how Burmese names work, from birthday letters to U, Daw, Ko and Ma.",
     "hashtags": ["#Myanmar", "#Burmese", "#Names", "#Culture", "#DidYouKnow"]},
]

ep = {
    "id": "shorts-01-top-five",
    "title": "Shorts pack 01: top five ideas",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "theme": "pop",
    "author_intro": False,
    "short_endcard_kicker": "Follow for more",
    "standard_outro": False,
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
                "hashtags": s["hashtags"], "endcard_title": s["endcard_title"]} for s in SHORTS],
    "sources": [
        "EU SEE / Hivos, \"Junta's new passport law imposes digital surveillance and movement controls\" (Myanmar Passport Law, 17 March 2026). https://eusee.hivos.org/alert/juntas-new-passport-law-imposes-digital-surveillance-and-movement-controls/",
        "DVB, \"Myanmar regime excluded from 49th ASEAN Summit; Embassies tighten passport renewal rules\". https://english.dvb.no/myanmar-regime-excluded-from-asean-summit-embassies-tighten-passport-renewal-rules-overseas/",
        "Myanmar Tech Press, \"Myanmar Passport Renewal Now Needs Remittance Proof\". https://en.myanmartechpress.com/embassy-remittance-passport-rules/",
        "Maung Yel Hkawng and Jesua Lynn, \"Illegal by force, not by choice\", Asia Democracy Chronicles (passport suspension, CI centres).",
        "Human Rights Watch, \"'I'll Never Feel Secure'\", July 2025 (pink cards, CI). https://www.hrw.org/report/2025/07/15/ill-never-feel-secure/undocumented-and-exploited-myanmar-nationals-in-thailand",
        "UN News, \"Hundreds of thousands trafficked into online criminality across SE Asia\" (OHCHR, 2023). https://news.un.org/en/node/1140187",
        "UNODC, \"Trapped in scam crime\". https://www.unodc.org/roseap/en/TrappedInScamCrime/article3.html",
        "Wikipedia, \"Names of Myanmar\". https://en.wikipedia.org/wiki/Names_of_Myanmar",
        "UK Government, Myanmar (Burma) factfile. https://assets.publishing.service.gov.uk/media/654d01595d60950011bec8b7/Myanmar__Burma__factfile.pdf",
        "Wikipedia, \"Burmese names\". https://en.wikipedia.org/wiki/Burmese_names",
        "Photos: Wikimedia Commons (see images/CREDITS.md). Cartoons and music: original.",
    ],
    "upload": {"titles": ["Shorts pack 01"], "description": "Five standalone Shorts. See UPLOAD.md for each title and caption.",
               "footer": "Narration: AI voice. Music: original. Visuals: openly licensed photos and original animations.",
               "tags": [], "hashtags": ["#Myanmar"]},
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
for sh in SHORTS:
    print(sh["id"], sum(len(l["en"].split()) for p in sh["parts"] for l in dict(NEW)[p]["lines"]), "words")
