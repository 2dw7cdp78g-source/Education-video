"""Shorts pack 01: the top five ideas from research/shorts-ideas (ranks 1-5). Builds episode.json.

Standalone vertical Shorts in the "pop" style, with English narration and Burmese subtitles.
Build with:  python3 pipeline/build.py episodes/shorts-01-top-five --only shorts

Every Short follows the formula: 0-3 s unexpected question, 3-15 s the mystery, 15-40 s the evidence,
40-60 s what researchers know, then an interesting question to end on.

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


# ------------------------------------------------------------------ Shorts formula (every Short follows it)
#   0-3 s    an unexpected question
#   3-15 s   introduce the mystery
#   15-40 s  reveal the evidence
#   40-60 s  explain what researchers know
#   ending   leave the audience with an interesting question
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


# ------------------------------------------------------------------ 1. Passport rules changed again
P1 = short("pp",
    q=story([{"big": "Can a passport become *useless* overnight?"}], "chiangmai_gate", [
        L("Can a passport become useless overnight?", "နိုင်ငံကူးလက်မှတ်တစ်ခုဟာ တစ်ညတည်းနဲ့ အသုံးမဝင်တော့ဘဲ ဖြစ်သွားနိုင်သလား။")], .55),
    mystery=story([
        {"big": "Renewals *stuck*"},
        {"big": "Some types *paused*"},
        {"big": "So what *changed*?"},
    ], "chiangmai_gate", [
        L("This year, many Myanmar workers abroad found their passport renewals stuck.",
          "ဒီနှစ်မှာ ပြည်ပရောက် မြန်မာအလုပ်သမား အများအပြားရဲ့ နိုင်ငံကူးလက်မှတ် သက်တမ်းတိုးခြင်းတွေ ပိတ်မိနေခဲ့ပါတယ်။"),
        L("Some types were paused. Others suddenly needed approval from Nay Pyi Taw.",
          "အမျိုးအစားအချို့ကို ရပ်ဆိုင်းထားပြီး အချို့မှာ ရုတ်တရက် နေပြည်တော်ရဲ့ ခွင့်ပြုချက် လိုအပ်လာပါတယ်။"),
        L("So what changed?", "ဒါဆို ဘာတွေ ပြောင်းသွားတာလဲ။"),
    ], .6),
    evidence=story([
        {"big": "March 2026: a *new law*"},
        {"big": "Approve, refuse, *cancel*"},
        {"big": "*Digital ID* required"},
        {"count": 25, "suf": "%", "label": "of your salary, sent home"},
    ], "border_post", [
        L("First, a new Passport Law, passed in March 2026, replaced the old law from 1920.",
          "ပထမအချက်က ၂၀၂၆ မတ်လမှာ ပြဋ္ဌာန်းခဲ့တဲ့ နိုင်ငံကူးလက်မှတ်ဥပဒေ အသစ်က ၁၉၂၀ ပြည့်နှစ် ဥပဒေဟောင်းကို အစားထိုးခဲ့ပါတယ်။",
          say="First, a new Passport Law, passed in March twenty twenty-six, replaced the old law from nineteen twenty."),
        L("A central board can now approve, refuse, restrict or cancel passports.",
          "ဗဟိုအဖွဲ့တစ်ခုက နိုင်ငံကူးလက်မှတ်တွေကို ခွင့်ပြု၊ ငြင်းပယ်၊ ကန့်သတ် ဒါမှမဟုတ် ပယ်ဖျက်နိုင်ပါပြီ။"),
        L("Applicants also need a number from the new digital ID system.",
          "လျှောက်ထားသူတွေဟာ ဒစ်ဂျစ်တယ် မှတ်ပုံတင်စနစ်သစ်က နံပါတ်တစ်ခုလည်း လိုအပ်ပါတယ်။"),
        L("And some embassies ask workers renewing a job passport to prove they sent a quarter of their salary home, through approved banks.",
          "သံရုံးအချို့က အလုပ်သမား နိုင်ငံကူးလက်မှတ် သက်တမ်းတိုးသူတွေကို လစာရဲ့ လေးပုံတစ်ပုံကို ခွင့်ပြုထားတဲ့ ဘဏ်တွေကနေ အိမ်ကို ပို့ခဲ့ကြောင်း သက်သေပြခိုင်းပါတယ်။"),
    ], .8),
    known=story([
        {"big": "More *control* over people abroad"},
        {"big": "Rules change *overnight*"},
        {"big": "Never pay a *broker*"},
    ], "maesot_border", [
        L("Rights monitors say the new rules give the junta more control over people abroad: who can travel, who can work, and who can be tracked.",
          "လူ့အခွင့်အရေး စောင့်ကြည့်သူတွေက စည်းမျဉ်းသစ်တွေဟာ ပြည်ပရောက်သူတွေအပေါ် စစ်ကောင်စီကို ထိန်းချုပ်မှု ပိုပေးတယ်လို့ ဆိုပါတယ်။ ဘယ်သူ ခရီးသွားနိုင်မလဲ၊ ဘယ်သူ အလုပ်လုပ်နိုင်မလဲ၊ ဘယ်သူ့ကို ခြေရာခံနိုင်မလဲ ဆိုတာပါ။"),
        L("And the rules can change again overnight. Always check your embassy's latest notice.",
          "စည်းမျဉ်းတွေက တစ်ညတည်းနဲ့ ထပ်ပြောင်းနိုင်ပါတယ်။ သံရုံးရဲ့ နောက်ဆုံးထုတ်ပြန်ချက်ကို အမြဲ စစ်ဆေးပါ။"),
        L("And never pay a broker who promises a shortcut.",
          "အမြန်လမ်း ကတိပေးတဲ့ ပွဲစားကို ဘယ်တော့မှ ငွေမပေးပါနဲ့။"),
    ], .62),
    end=story([{"big": "A *right*, or a privilege?"}], "border_post", [
        L("So here's the question: should a passport be a right, or a privilege? Tell me in the comments.",
          "ဒါဆို မေးခွန်းက - နိုင်ငံကူးလက်မှတ်ဟာ အခွင့်အရေးလား၊ အထူးခံစားခွင့်လား။ Comment မှာ ပြောပြပါ။")], .7),
)

# ------------------------------------------------------------------ 2. This job ad is a trap
P2 = short("job",
    q={"type": "phone", "kicker": "Too good to be true", "heading": "A job ad", "bg": bg("scam_13", .5),
       "reveal": True, "reveal_at": [0, 0, 0],
       "messages": [{"text": "$1,500 a month. No experience!"}, {"text": "Free flight. Start next week."}, {"text": "Telegram only."}],
       "lines": [L("Would you take a job that pays this much?", "ဒီလောက် လစာပေးတဲ့ အလုပ်ကို သင် လက်ခံမလား။")]},
    mystery=story([
        {"big": "It looks like a *dream*"},
        {"big": "Thousands said *yes*"},
        {"big": "Locked *inside*. How?"},
    ], "scam_13", [
        L("It looks like a dream: fifteen hundred dollars a month, no experience, and a free flight.",
          "အိပ်မက်လိုပါပဲ။ တစ်လ ဒေါ်လာ ၁,၅၀၀၊ အတွေ့အကြုံ မလို၊ လေယာဉ်လက်မှတ် အခမဲ့။"),
        L("Thousands of people said yes to ads like this.", "ဒီလိုကြော်ငြာတွေကို လူထောင်ပေါင်းများစွာ လက်ခံခဲ့ကြပါတယ်။"),
        L("Many ended up locked inside guarded compounds. How does that happen?",
          "အများအပြားဟာ အစောင့်အကြပ်ထားတဲ့ ခြံဝင်းတွေထဲမှာ ပိတ်မိသွားခဲ့ကြပါတယ်။ ဒါ ဘယ်လိုဖြစ်တာလဲ။"),
    ], .62),
    evidence=story([
        {"big": "Hundreds of *thousands* trafficked"},
        {"big": "Recruited by *fake ads*"},
        {"big": "Even *fake* interviews"},
        {"big": "Passports *taken*"},
    ], "scam_16", [
        L("UN investigators say criminal gangs have trafficked hundreds of thousands of people into online scam centres in Southeast Asia, including on the Myanmar border.",
          "ရာဇဝတ်ဂိုဏ်းတွေဟာ မြန်မာနယ်စပ် အပါအဝင် အရှေ့တောင်အာရှရှိ အွန်လိုင်းလိမ်လည်ရေး စင်တာတွေထဲကို လူ သိန်းပေါင်းများစွာ လူကုန်ကူးခဲ့တယ်လို့ ကုလသမဂ္ဂ စုံစမ်းစစ်ဆေးသူတွေက ဆိုပါတယ်။"),
        L("Most were recruited through fake job ads on social media.",
          "အများစုကို ဆိုရှယ်မီဒီယာပေါ်က အလုပ်ကြော်ငြာအတုတွေကနေ စည်းရုံးခေါ်ယူခဲ့ပါတယ်။"),
        L("Some even went through several online interviews, to make the job look real.",
          "အချို့ဆိုရင် အလုပ်က အစစ်လို့ ထင်အောင် အွန်လိုင်း အင်တာဗျူး အကြိမ်ကြိမ်တောင် ဖြေခဲ့ရပါတယ်။"),
        L("Then their passports were taken, and they were forced to scam others.",
          "ပြီးတော့ သူတို့ရဲ့ နိုင်ငံကူးလက်မှတ်တွေကို သိမ်းယူပြီး အခြားသူတွေကို အတင်းအကျပ် လိမ်လည်ခိုင်းခဲ့ပါတယ်။"),
    ], .62),
    known=story([
        {"big": "Big pay, *no* experience"},
        {"big": "Chat apps *only*"},
        {"big": "Free flight. Leave *now*."},
        {"big": "They keep your *passport*"},
    ], "scam_16", [
        L("Researchers see the same red flags again and again. Big pay, with no experience needed.",
          "သုတေသီတွေဟာ တူညီတဲ့ သတိပေးလက္ခဏာတွေကို ထပ်ခါထပ်ခါ တွေ့ရပါတယ်။ လစာများပြီး အတွေ့အကြုံ မလိုခြင်း။"),
        L("Contact through chat apps only, with no real office and no contract.",
          "Chat app တွေကနေသာ ဆက်သွယ်ပြီး ရုံးအစစ် မရှိ၊ စာချုပ် မရှိခြင်း။"),
        L("A free flight, and pressure to leave fast, to a place that changes at the border.",
          "လေယာဉ်လက်မှတ် အခမဲ့ပေးပြီး မြန်မြန်ထွက်ဖို့ ဖိအားပေးခြင်း၊ နယ်စပ်ရောက်မှ နေရာပြောင်းသွားခြင်း။"),
        L("And anyone who wants to keep your passport.",
          "ပြီးတော့ သင့်နိုင်ငံကူးလက်မှတ်ကို သိမ်းထားချင်သူ မည်သူမဆို။"),
    ], .66),
    end=story([{"big": "Would *you* spot the trap?"}], "scam_13", [
        L("If a friend sent you this ad, would you spot the trap? Share this with someone job hunting.",
          "သူငယ်ချင်းတစ်ယောက်က ဒီကြော်ငြာကို ပို့လာရင် ထောင်ချောက်ကို သင် သိနိုင်မလား။ အလုပ်ရှာနေသူ တစ်ယောက်ယောက်ကို ဒါကို မျှဝေပေးပါ။")], .7),
)

# ------------------------------------------------------------------ 3. Passport, CI or pink card
P3 = short("doc",
    q=story([{"big": "Legal *and* illegal at once?"}], "maesot_town", [
        L("Can you be legal and illegal at the same time?", "တစ်ချိန်တည်းမှာ တရားဝင်ရော တရားမဝင်ရော ဖြစ်နိုင်သလား။")], .55),
    mystery=story([
        {"big": "Papers, and still *arrested*"},
        {"big": "Or no papers at *all*"},
        {"big": "*Three* documents"},
    ], "maesot_town", [
        L("Many Myanmar workers in Thailand carry papers, and still get arrested.",
          "ထိုင်းရှိ မြန်မာအလုပ်သမား အများအပြားဟာ စာရွက်စာတမ်း ကိုင်ထားပေမယ့် အဖမ်းခံရဆဲပါ။"),
        L("Others can't get papers at all.", "အချို့ကတော့ စာရွက်စာတမ်း လုံးဝ မရနိုင်ကြပါဘူး။"),
        L("The confusion starts with three documents: a passport, a CI, and a pink card.",
          "ရှုပ်ထွေးမှုက စာရွက်စာတမ်း သုံးမျိုးကနေ စပါတယ်။ နိုင်ငံကူးလက်မှတ်၊ CI နဲ့ ပန်းရောင်ကတ်။"),
    ], .62),
    evidence=[
        story([{"big": "*Passport*: from Myanmar"}], "chiangmai_gate", [
            L("A passport comes from the Myanmar government. You need it for a visa, and to travel.",
              "နိုင်ငံကူးလက်မှတ်ကို မြန်မာအစိုးရက ထုတ်ပေးပါတယ်။ ဗီဇာရဖို့နဲ့ ခရီးသွားဖို့ လိုအပ်ပါတယ်။")], .6),
        {"type": "cartoon", "cartoon": "cicentre", "kicker": "CI", "heading": "Certificate of Identity", "lines": [
            L("A CI, or Certificate of Identity, is issued by the Myanmar embassy, at CI centres in Thailand.",
              "CI ခေါ် Certificate of Identity ကို ထိုင်းနိုင်ငံရှိ CI စင်တာတွေမှာ မြန်မာသံရုံးက ထုတ်ပေးပါတယ်။")]},
        story([{"big": "*Pink card*: a Thai card"}, {"big": "*Two* governments. Three papers."}], "maesot_border", [
            L("And a pink card is a Thai registration card, tied to a work permit, mainly for manual jobs.",
              "ပန်းရောင်ကတ်ကတော့ အလုပ်လုပ်ခွင့်နဲ့ ချိတ်ဆက်ထားတဲ့ ထိုင်းမှတ်ပုံတင်ကတ် ဖြစ်ပြီး အဓိကအားဖြင့် ကာယလုပ်ငန်းတွေအတွက် ဖြစ်ပါတယ်။"),
            L("That's three papers, from two different governments, each with its own rules.",
              "ဒါဟာ မတူညီတဲ့ အစိုးရနှစ်ခုက ထုတ်ပေးတဲ့ စာရွက်စာတမ်း သုံးမျိုးဖြစ်ပြီး တစ်ခုချင်းစီမှာ ကိုယ်ပိုင်စည်းမျဉ်းတွေ ရှိပါတယ်။")], .6),
    ],
    known=story([
        {"big": "Many cards were *fake*"},
        {"big": "Checked against *databases*"},
        {"big": "Ask *legal aid*, not a broker"},
    ], "maesot_border", [
        L("Human Rights Watch found that many cards Myanmar workers paid for turned out to be fake.",
          "မြန်မာအလုပ်သမားတွေ ငွေပေးပြီး ရခဲ့တဲ့ ကတ်အများအပြားဟာ အတုဖြစ်နေတာကို Human Rights Watch က တွေ့ရှိခဲ့ပါတယ်။"),
        L("CI applicants are checked against the junta's databases, so many activists can't get one.",
          "CI လျှောက်ထားသူတွေကို စစ်ကောင်စီရဲ့ ဒေတာဘေ့စ်တွေနဲ့ စစ်ဆေးတဲ့အတွက် လှုပ်ရှားသူ အများအပြား မရနိုင်ကြပါဘူး။"),
        L("So before you pay anyone, ask a trusted legal aid group, not a broker.",
          "ဒါကြောင့် ဘယ်သူ့ကိုမဆို ငွေမပေးခင် ပွဲစားကို မမေးဘဲ ယုံကြည်ရတဲ့ ဥပဒေအကူအညီအဖွဲ့ကို မေးပါ။"),
    ], .66),
    end=story([{"big": "Which was *hardest* to get?"}], "maesot_town", [
        L("Which of these three was hardest for you, or someone you know, to get? Tell me below.",
          "ဒီသုံးမျိုးထဲက ဘယ်ဟာက သင် ဒါမှမဟုတ် သင်သိတဲ့သူအတွက် ရဖို့ အခက်ဆုံးလဲ။ အောက်မှာ ပြောပြပါ။")], .7),
)

# ------------------------------------------------------------------ 4. Burma or Myanmar?
P4 = short("name",
    q=story([{"big": "Did Myanmar *change* its name?"}], "bagan_sunrise", [
        L("Did Myanmar really change its name?", "မြန်မာနိုင်ငံက နာမည် တကယ် ပြောင်းခဲ့တာလား။")], .5),
    mystery=story([
        {"big": "1989: the world says *Myanmar*"},
        {"big": "Some *refused*"},
        {"big": "So which is *right*?"},
    ], "bagan_sunrise", [
        L("In 1989, the world started saying Myanmar instead of Burma.",
          "၁၉၈၉ မှာ ကမ္ဘာက Burma အစား Myanmar လို့ စခေါ်လာခဲ့ပါတယ်။",
          say="In nineteen eighty-nine, the world started saying Myanmar instead of Burma."),
        L("Some countries refused. Even today, people argue about it.",
          "နိုင်ငံအချို့က ငြင်းဆန်ခဲ့ကြပါတယ်။ ယနေ့ထိ လူတွေ ငြင်းခုံနေကြဆဲပါ။"),
        L("So which name is right?", "ဒါဆို ဘယ်နာမည်က မှန်တာလဲ။"),
    ], .55),
    evidence=story([
        {"big": "Here's the *twist*"},
        {"big": "*Both* names are old"},
        {"big": "Both mean the *Bamar*"},
        {"big": "Only the *English* name changed"},
        {"big": "Rangoon → *Yangon*"},
    ], "p02", [
        L("Here's the twist.", "ဒီမှာ ထူးခြားချက် ရှိပါတယ်။"),
        L("In Burmese, both names are old. Myanma is the formal, written name. Bama is how people say it in everyday speech.",
          "မြန်မာဘာသာမှာ နာမည်နှစ်ခုလုံး ရှေးကတည်းက ရှိပါတယ်။ မြန်မာ က စာပေသုံး တရားဝင်နာမည်ဖြစ်ပြီး ဗမာ က နေ့စဉ်ပြောဆိုရာမှာ သုံးတဲ့နာမည် ဖြစ်ပါတယ်။"),
        L("And both words originally referred to the Bamar, the country's largest ethnic group.",
          "နာမည်နှစ်ခုလုံးဟာ မူလက နိုင်ငံရဲ့ အကြီးဆုံး လူမျိုးစုဖြစ်တဲ့ ဗမာလူမျိုးကို ရည်ညွှန်းခဲ့ပါတယ်။"),
        L("In 1989, the military government only changed the English name, from the Union of Burma to the Union of Myanmar.",
          "၁၉၈၉ မှာ စစ်အစိုးရက အင်္ဂလိပ်အမည်ကိုသာ Union of Burma ကနေ Union of Myanmar သို့ ပြောင်းခဲ့တာပါ။",
          say="In nineteen eighty-nine, the military government only changed the English name, from the Union of Burma to the Union of Myanmar."),
        L("The same law turned Rangoon into Yangon.", "အဲဒီဥပဒေကပဲ Rangoon ကို Yangon အဖြစ် ပြောင်းခဲ့ပါတယ်။"),
    ], .55),
    known=story([
        {"big": "More *inclusive*?"},
        {"big": "Or no *right* to rename?"},
        {"big": "The UN says *Myanmar*"},
    ], "p02", [
        L("The government said Myanmar was more inclusive of ethnic minorities.",
          "မြန်မာ ဆိုတဲ့နာမည်က တိုင်းရင်းသားလူနည်းစုတွေကို ပိုပြီး အကျုံးဝင်တယ်လို့ အစိုးရက ပြောပါတယ်။"),
        L("Critics said the military had no right to rename the country without asking the people.",
          "ပြည်သူတွေကို မမေးဘဲ နိုင်ငံနာမည် ပြောင်းပိုင်ခွင့် စစ်တပ်မှာ မရှိဘူးလို့ ဝေဖန်သူတွေက ပြောပါတယ်။"),
        L("The United Nations accepted the change. Some opposition groups and foreign governments kept saying Burma.",
          "ကုလသမဂ္ဂက အပြောင်းအလဲကို လက်ခံခဲ့ပါတယ်။ အတိုက်အခံအဖွဲ့အချို့နဲ့ နိုင်ငံခြားအစိုးရအချို့ကတော့ Burma လို့ ဆက်ခေါ်ခဲ့ကြပါတယ်။"),
    ], .55),
    end=story([{"big": "Which do *you* say?"}], "bagan_sunrise", [
        L("So both are correct. The real question is: which one do you say, and why?",
          "ဒါကြောင့် နှစ်ခုလုံး မှန်ပါတယ်။ တကယ့်မေးခွန်းကတော့ - သင် ဘယ်ဟာကို ခေါ်လဲ၊ ဘာကြောင့်လဲ။")], .5),
)

# ------------------------------------------------------------------ 5. No surnames
MON = [["က", "MM", "ka", ""], ["ခ", "MM", "kha", ""], ["ဂ", "MM", "ga", ""], ["ဃ", "MM", "ga", ""], ["င", "MM", "nga", ""]]
SAT = [["တ", "MM", "ta", ""], ["ထ", "MM", "hta", ""], ["ဒ", "MM", "da", ""], ["ဓ", "MM", "da", ""], ["န", "MM", "na", ""]]
P5 = short("sur",
    q=story([{"big": "What if you had no *family name*?"}], "p11", [
        L("What if you had no family name?", "သင့်မှာ မိသားစုအမည် မရှိဘူးဆိုရင် ဘယ်လိုလဲ။")], .55),
    mystery=story([
        {"big": "No *surnames*. None."},
        {"big": "Parents, children: *different* names"},
        {"big": "So who's *who*?"},
    ], "p11", [
        L("In Myanmar, most people have no surname at all.", "မြန်မာနိုင်ငံမှာ လူအများစုဟာ မျိုးရိုးအမည် လုံးဝ မရှိပါဘူး။"),
        L("Parents and children can have completely different names.",
          "မိဘနဲ့ သားသမီးတွေဟာ လုံးဝ မတူညီတဲ့ နာမည်တွေ ရှိနိုင်ပါတယ်။"),
        L("So how do people know who belongs to which family?", "ဒါဆို ဘယ်သူက ဘယ်မိသားစုလဲဆိုတာ ဘယ်လိုသိကြလဲ။"),
    ], .55),
    evidence=story([
        {"big": "Each name is *chosen* alone"},
        {"big": "Women *keep* their name"},
        {"big": "Your *birthday* picks the letter"},
        {"glyphs": MON, "lit": 5, "title": "Born on a *Monday*?"},
        {"glyphs": SAT, "lit": 5, "title": "Born on a *Saturday*?"},
        {"big": "Brothers, *different* letters"},
    ], "novices", [
        L("A child's name is chosen on its own.", "ကလေးရဲ့ နာမည်ကို သီးခြား ရွေးချယ်ပါတယ်။"),
        L("A woman keeps her own name when she marries.", "အမျိုးသမီးတွေ လက်ထပ်တဲ့အခါ ကိုယ့်နာမည်ကိုယ် ဆက်သုံးပါတယ်။"),
        L("Many parents pick the first letter from the day of the week the baby was born.",
          "မိဘအများအပြားက ကလေးမွေးတဲ့ နေ့နံကို ကြည့်ပြီး နာမည်ရဲ့ ပထမစာလုံးကို ရွေးကြပါတယ်။"),
        L("Born on a Monday? Your name might start with ka, kha, ga, or nga.",
          "တနင်္လာနေ့ မွေးသလား။ သင့်နာမည်က က၊ ခ၊ ဂ၊ ဃ ဒါမှမဟုတ် င နဲ့ စနိုင်ပါတယ်။",
          say="Born on a Monday? Your name might start with kah, khah, gah, or ngah."),
        L("Each weekday has its own letters. Born on a Saturday? Your name might start with ta, hta, da, or na.",
          "နေ့တိုင်းမှာ ကိုယ်ပိုင်စာလုံးတွေ ရှိပါတယ်။ စနေနေ့ မွေးသလား။ သင့်နာမည်က တ၊ ထ၊ ဒ၊ ဓ ဒါမှမဟုတ် န နဲ့ စနိုင်ပါတယ်။",
          say="Each weekday has its own letters. Born on a Saturday? Your name might start with tah, htah, dah, or nah."),
        L("So two brothers born on different days can have names that look nothing alike.",
          "ဒါကြောင့် မတူညီတဲ့နေ့တွေမှာ မွေးတဲ့ ညီအစ်ကိုနှစ်ယောက်ဟာ လုံးဝမတူတဲ့ နာမည်တွေ ရှိနိုင်ပါတယ်။"),
    ], .6),
    known=story([
        {"big": "U · Daw · Ko · Ma · *Maung*"},
        {"big": "Aung San + Suu + *Kyi*"},
    ], "novice_smile", [
        L("Instead of surnames, Burmese uses titles that change with age. U for older men, Daw for older women, Ko and Ma for younger adults, and Maung for boys.",
          "မျိုးရိုးအမည်အစား မြန်မာတွေဟာ အသက်အလိုက် ပြောင်းလဲတဲ့ ရှေ့ဆက်တွေကို သုံးပါတယ်။ အသက်ကြီးသူ အမျိုးသားတွေအတွက် ဦး၊ အသက်ကြီးသူ အမျိုးသမီးတွေအတွက် ဒေါ်၊ လူငယ်တွေအတွက် ကို နဲ့ မ၊ ကောင်လေးတွေအတွက် မောင် ဖြစ်ပါတယ်။",
          say="Instead of surnames, Burmese uses titles that change with age. Oo for older men, Daw for older women, Ko and Mah for younger adults, and Maung for boys."),
        L("But some names still honour family. Aung San Suu Kyi's name combines her father's name, her grandmother's, and her mother's.",
          "ဒါပေမဲ့ နာမည်အချို့က မိသားစုကို ဂုဏ်ပြုဆဲပါ။ အောင်ဆန်းစုကြည်ရဲ့ နာမည်မှာ ဖခင်၊ အဖွားနဲ့ မိခင်တို့ရဲ့ နာမည်တွေ ပေါင်းစပ်ပါဝင်ပါတယ်။"),
    ], .55),
    end=story([{"big": "Does *your* name match?"}], "p11", [
        L("So, which day were you born, and does your name match? Tell me in the comments.",
          "ဒါဆို သင် ဘယ်နေ့ မွေးသလဲ၊ သင့်နာမည်နဲ့ ကိုက်ညီလား။ Comment မှာ ပြောပြပါ။")], .55),
)

S = [sc for _, sc in NEW]
IDX = {n: i for i, (n, _) in enumerate(NEW)}

SHORTS = [
    {"id": "short-01-passport-rules", "parts": P1, "hook": "Passport rules *changed* again",
     "endcard_title": "Myanmar passport rules: 2026",
     "caption": "Myanmar passport rules changed again in 2026: a new Passport Law, Nay Pyi Taw approvals, and remittance proof for job passports. Always check your embassy's latest notice.",
     "hashtags": ["#Myanmar", "#Passport", "#MigrantWorkers", "#Thailand", "#Burma"]},
    {"id": "short-02-job-ad-trap", "parts": P2, "hook": "This job ad is a *trap*",
     "endcard_title": "5 red flags in a job ad",
     "caption": "5 red flags that a job abroad is a scam-compound trap. Send this to someone looking for work.",
     "hashtags": ["#ScamAlert", "#Myanmar", "#HumanTrafficking", "#JobScam", "#Thailand"]},
    {"id": "short-03-passport-ci-pink-card", "parts": P3, "hook": "Passport, CI or *pink card*?",
     "endcard_title": "Passport, CI or pink card?",
     "caption": "Passport, CI or pink card: the three documents Myanmar workers in Thailand hear about, explained in under a minute.",
     "hashtags": ["#Myanmar", "#Thailand", "#PinkCard", "#MigrantWorkers", "#Passport"]},
    {"id": "short-04-burma-or-myanmar", "parts": P4, "hook": "Burma or *Myanmar*?",
     "endcard_title": "Burma or Myanmar?",
     "caption": "Burma or Myanmar: which name is right? Both are old Burmese names, but in English the choice became political. Which do you say?",
     "hashtags": ["#Myanmar", "#Burma", "#History", "#Language", "#DidYouKnow"]},
    {"id": "short-05-no-surnames", "parts": P5, "hook": "No *surnames* in Myanmar?",
     "endcard_title": "Why Myanmar has no surnames",
     "caption": "Most people in Myanmar have no surname. Here's how Burmese names work, from birthday letters to U, Daw, Ko and Ma.",
     "hashtags": ["#Myanmar", "#Burmese", "#Names", "#Culture", "#DidYouKnow"]},
]

ep = {
    "id": "shorts-01-top-five",
    "title": "Shorts pack 01: top five ideas",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "theme": "punch",
    "subtitle_en_chunk": 30,         # short English phrase above the Burmese one
    "subtitle_chunk": 22,            # one short phrase at a time
    "subtitle_my_bold": True,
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
SC = dict(NEW)
for sh in SHORTS:
    per = {pt: sum(len(l["en"].split()) for p in sh["parts"] if SC[p]["part"] == pt for l in SC[p]["lines"]) for pt in PARTS}
    print(sh["id"], sum(per.values()), "words", per)
