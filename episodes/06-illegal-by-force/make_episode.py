"""Episode 06: Illegal by force, not by choice (Maung Yel Hkawng & Jesua Lynn, Asia Democracy Chronicles). Builds episode.json.

Edu-tainment style ("pop" theme): full-bleed photos with one kinetic idea at a time (story scenes), animated counters,
dot grids and bars, tape-label cartoon captions, a brisk narrator and a light documentary groove.
Interviewees stay anonymous, as in the article. Nothing violent is shown; cartoons use symbols only.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
C = json.loads((HERE / "images" / "credits.json").read_text())

# Spoken forms for this episode (the on-screen spelling never changes)
SAY = {"Mae Sot": "May Sot", "Nay Pyi Taw": "Nay Pyi Daw", "Kawthaung": "Kaw Thaung", "Ranong": "Ra-nong",
       "CDM": "C D M", " CI ": " C I ", " CI.": " C I.", " CI,": " C I,"}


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


# Photos (Wikimedia Commons, see images/CREDITS.md)
MAE_SOT = "maesot_town"        # Mae Sot, Tak province
MAE_SOT_BORDER = "maesot_border"
CHIANG_MAI = "chiangmai_gate"  # Tha Phae Gate, Chiang Mai
KAWTHAUNG = "kawthaung"        # Kawthaung waterfront, across from Ranong
SAGAING = "sagaing_bridges"    # Ava and Sagaing bridges
BORDER_POST = "border_post"    # Thailand-Myanmar border crossing point, Chiang Saen
MOEI, BRIDGE, DAWNA = "r1_17", "r1_22", "r1_23"
CAMP_FAMILY, MAE_LA_HILL = "r3_01", "r3_02"


def cart(name, kicker, heading, lines, **kw):
    d = {"type": "cartoon", "cartoon": name, "kicker": kicker, "heading": heading, "lines": lines}
    d.update(kw)
    return d


WORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six"}


def chap(num, title, line, k):
    """Chapter break: handwritten 'Part one' and a big kinetic title over a photo (no numbered slide)."""
    return {"type": "story", "reveal": True, "items": [{"kick": f"Part {WORD[num]}", "big": title}], "bg": bg(k, .45),
            "brand": False, "lines": [line]}


NEW = []


def add(name, scene):
    NEW.append((name, scene))


# ------------------------------------------------------------------ cold open
add("open", {"type": "hook", "brand": False, "plain": True, "bg": bg(MAE_SOT, .66), "kicker": "Mae Sot, Thailand",
             "big": "She escaped Myanmar. She is *still* not free.",
             "sub": "Myanmar's political exiles in Thailand, and the fear that followed them", "size": 96, "size_v": 80,
             "lines": [
                 L("\"I am very scared even to go to the corner of the road,\" says a teacher who fled Myanmar.",
                   "\"လမ်းထိပ်အထိ သွားဖို့တောင် အရမ်းကြောက်တယ်\" ဟု မြန်မာပြည်မှ ထွက်ပြေးလာသော ဆရာမတစ်ဦးက ဆိုသည်။"),
                 L("She escaped the junta. She crossed the border into Thailand. But the fear crossed with her.",
                   "သူမသည် စစ်ကောင်စီလက်မှ လွတ်မြောက်ခဲ့သည်။ ထိုင်းနိုင်ငံသို့ နယ်စပ်ဖြတ်ကူးခဲ့သည်။ သို့သော် ကြောက်ရွံ့မှုကလည်း သူမနှင့်အတူ နယ်စပ်ကို ဖြတ်ကူးလာခဲ့သည်။"),
                 L("This is the story of people who are illegal by force, not by choice.",
                   "ဤသည်မှာ မိမိဆန္ဒအလျောက် မဟုတ်ဘဲ အတင်းအကျပ်ကြောင့် တရားမဝင်သူ ဖြစ်လာရသူများ၏ ဇာတ်လမ်း ဖြစ်သည်။"),
             ]})

add("title", {"type": "title", "kicker": "Analysis · Asia Democracy Chronicles", "title": "Illegal by force, not by choice",
              "subtitle": "Myanmar nationals escaping political persecution find that their ordeal continues in Thailand",
              "byline": "By Maung Yel Hkawng & Jesua Lynn", "brand": False, "bg": bg(BRIDGE, .6),
              "lines": [L("Illegal by force, not by choice. For Myanmar nationals escaping political persecution, the ordeal continues in Thailand.",
                          "အတင်းအကျပ်ကြောင့်သာ တရားမဝင်ဖြစ်ရခြင်း၊ ဆန္ဒအလျောက် မဟုတ်။ နိုင်ငံရေးဖိနှိပ်မှုမှ ထွက်ပြေးလာသော မြန်မာနိုင်ငံသားများအတွက် ဒုက္ခသည် ထိုင်းနိုင်ငံတွင်လည်း ဆက်လက်ရှိနေသည်။")]})

add("article", {"type": "shot", "src": "images/article.jpg", "scroll": 30, "kicker": "The research",
                "heading": "Published by Asia Democracy Chronicles",
                "caption": "An analysis by Maung Yel Hkawng and Jesua Lynn, based on interviews with Myanmar activists and CDM participants in Thailand.",
                "lines": [
                    L("This video is based on an analysis by Maung Yel Hkawng and Jesua Lynn, published by Asia Democracy Chronicles.",
                      "ဤဗီဒီယိုသည် Asia Democracy Chronicles တွင် ထုတ်ဝေသော Maung Yel Hkawng နှင့် Jesua Lynn တို့၏ သုံးသပ်ချက်ဆောင်းပါးကို အခြေခံထားပါသည်။"),
                    L("It draws on interviews with Myanmar activists and Civil Disobedience Movement participants now living in Thailand. Their names are withheld for their safety.",
                      "ယခု ထိုင်းနိုင်ငံတွင် နေထိုင်နေကြသော မြန်မာလှုပ်ရှားသူများနှင့် အာဏာဖီဆန်ရေးလှုပ်ရှားမှု (CDM) ပါဝင်သူများနှင့် တွေ့ဆုံမေးမြန်းချက်များကို အခြေခံထားပြီး ၎င်းတို့၏ လုံခြုံရေးအတွက် အမည်များကို ဖော်ပြမထားပါ။"),
                ]})

add("map", {"type": "map", "kicker": "Next door, but not safe", "heading": "Where the exiles live",
            "caption": "Many activists who fled the junta now live in Mae Sot and Chiang Mai.",
            "countries": True, "country_hl": {"Thailand": "teal"}, "country_opacity": .5,
            "focus": (94.2, 9.0, 102.6, 22.6), "labels": False,
            "markers": [{"name": "Nay Pyi Taw", "lon": 96.13, "lat": 19.76, "color": "red", "dx": -1},
                        {"name": "Chiang Mai", "lon": 98.98, "lat": 18.79},
                        {"name": "Mae Sot", "lon": 98.57, "lat": 16.71},
                        {"name": "Bangkok", "lon": 100.5, "lat": 13.75}],
            "routes": [{"from": (96.13, 19.76), "to": (98.57, 16.71), "bend": .25},
                       {"from": (96.13, 19.76), "to": (98.98, 18.79), "bend": .3, "delay": 1.2}],
            "legend": [{"color": "teal", "label": "Thailand"}, {"color": "red", "label": "Junta capital"}],
            "lines": [
                L("Thailand is right next door to Myanmar. Many activists who fled the junta now live in border towns like Mae Sot, or in cities like Chiang Mai.",
                  "ထိုင်းနိုင်ငံသည် မြန်မာနိုင်ငံနှင့် ကပ်လျက်ရှိသည်။ စစ်ကောင်စီလက်မှ ထွက်ပြေးလာသော လှုပ်ရှားသူအများအပြားသည် မဲဆောက်ကဲ့သို့ နယ်စပ်မြို့များ သို့မဟုတ် ချင်းမိုင်ကဲ့သို့ မြို့ကြီးများတွင် ယခု နေထိုင်ကြသည်။"),
                L("It is a different country. An arrest warrant issued by Myanmar's junta is not binding there.",
                  "၎င်းသည် အခြားနိုင်ငံတစ်ခု ဖြစ်သည်။ မြန်မာစစ်ကောင်စီက ထုတ်ပြန်သော ဖမ်းဝရမ်းသည် ထိုနိုင်ငံတွင် အကျုံးမဝင်ပါ။"),
                L("And yet, for many activists and supporters of the Civil Disobedience Movement, fear has followed them across the border.",
                  "သို့သော်လည်း လှုပ်ရှားသူများနှင့် အာဏာဖီဆန်ရေးလှုပ်ရှားမှု (CDM) ထောက်ခံသူ အများအပြားအတွက် ကြောက်ရွံ့မှုသည် နယ်စပ်ကိုဖြတ်၍ ၎င်းတို့နောက်သို့ လိုက်ပါလာခဲ့သည်။"),
            ]})

# ------------------------------------------------------------------ 1. Fear follows them
add("h1", chap(1, "The fear that crossed the border", L("Part one: the fear that crossed the border.", "အပိုင်း ၁ - နယ်စပ်ကို ဖြတ်ကူးလာသော ကြောက်ရွံ့မှု။"), MAE_SOT_BORDER))
add("reach", {"type": "text", "kicker": "Limited reach, not limited threat", "heading": "Watched from across the border",
              "body": "Activists say the junta has found ways to monitor its opponents in Mae Sot and Chiang Mai.",
              "bg": bg(MAE_SOT, .58), "art": {"name": "eye"},
              "lines": [
                  L("Limited reach, after all, does not mean limited threat.",
                    "လက်လှမ်းမီမှု အကန့်အသတ်ရှိသည်ဆိုသော်လည်း ခြိမ်းခြောက်မှု အကန့်အသတ်ရှိသည်ဟု မဆိုလိုပါ။"),
                  L("According to activists and CDM participants, the junta appears to have developed ways to monitor political opponents who have sought safety in Thailand, particularly in Mae Sot and Chiang Mai.",
                    "လှုပ်ရှားသူများနှင့် CDM ပါဝင်သူများ၏ အဆိုအရ စစ်ကောင်စီသည် ထိုင်းနိုင်ငံ၊ အထူးသဖြင့် မဲဆောက်နှင့် ချင်းမိုင်တွင် ခိုလှုံနေသော နိုင်ငံရေးပြိုင်ဘက်များကို စောင့်ကြည့်ရန် နည်းလမ်းများ ဖော်ဆောင်ထားပုံရသည်။"),
                  L("Researchers have a name for this: transnational repression.",
                    "သုတေသီများက ဤအရာကို နိုင်ငံဖြတ်ကျော် ဖိနှိပ်မှုဟု ခေါ်ကြသည်။"),
              ]})
add("ties", {"type": "text", "kicker": "Bangkok and Nay Pyi Taw", "heading": "Closer ties, deeper fear",
             "body": "After Min Aung Hlaing's visit to Thailand, many believe Thai authorities are more accommodating to the junta than ever.",
             "bg": bg(BORDER_POST, .6),
             "lines": [
                 L("Recently, Bangkok and Nay Pyi Taw seem to have improved ties, following junta leader Min Aung Hlaing's visit to Thailand.",
                   "မကြာသေးမီက စစ်ကောင်စီခေါင်းဆောင် မင်းအောင်လှိုင် ထိုင်းနိုင်ငံသို့ လာရောက်ခဲ့ပြီးနောက် ဘန်ကောက်နှင့် နေပြည်တော်တို့ ဆက်ဆံရေး တိုးတက်လာပုံရသည်။"),
                 L("Many now believe Thai authorities are more accommodating than ever to requests from their Myanmar counterparts.",
                   "ထိုင်းအာဏာပိုင်များသည် မြန်မာဘက်မှ တောင်းဆိုချက်များကို ယခင်ကထက် ပိုမို လိုက်လျောလာသည်ဟု အများအပြားက ယုံကြည်လာကြသည်။"),
                 L("And with almost no way to get legal papers, life in Thailand is complicated, and full of worry.",
                   "တရားဝင်စာရွက်စာတမ်း ရယူရန် နည်းလမ်းမရှိသလောက် ဖြစ်နေသဖြင့် ထိုင်းနိုင်ငံရှိ ဘဝသည် ရှုပ်ထွေးပြီး စိုးရိမ်ပူပန်မှုများဖြင့် ပြည့်နေသည်။"),
             ]})
add("nightmare", cart("nightmare", "A CDM participant and activist", "“I never feel free or safe”", [
    L("\"I never feel free or safe,\" a CDM participant and activist told Asia Democracy Chronicles.",
      "\"ဘယ်တော့မှ လွတ်လပ်တယ်၊ လုံခြုံတယ်လို့ မခံစားရဘူး\" ဟု CDM ပါဝင်သူ လှုပ်ရှားသူတစ်ဦးက Asia Democracy Chronicles ကို ပြောသည်။"),
    L("\"Although I escaped from Myanmar, I still have recurring nightmares about being arrested in Thailand, and deported back to Myanmar.\"",
      "\"မြန်မာပြည်က လွတ်မြောက်လာခဲ့ပေမယ့် ထိုင်းမှာ အဖမ်းခံရပြီး မြန်မာပြည်ကို ပြန်ပို့ခံရတဲ့ အိပ်မက်ဆိုးတွေကို အခုထိ ထပ်ခါထပ်ခါ မက်နေတုန်းပဲ။\""),
]))
add("corner", cart("corner", "A CDM teacher", "“Even to go to the corner of the road”", [
    L("A CDM teacher refuses to go out at all, until she has some legal document she can show the Thai police.",
      "CDM ဆရာမတစ်ဦးသည် ထိုင်းရဲကို ပြနိုင်မည့် တရားဝင်စာရွက်စာတမ်း တစ်ခုခု မရမချင်း အပြင်ကို လုံးဝ မထွက်ရဲပါ။"),
    L("\"I am very scared even to go to the corner of the road.\"",
      "\"လမ်းထိပ်အထိ သွားဖို့တောင် အရမ်းကြောက်တယ်။\""),
    L("\"I am not afraid of arrest or detention in Thailand. I am just afraid of deportation, which will lead to severe, unimaginable prosecution in Myanmar.\"",
      "\"ထိုင်းမှာ အဖမ်းခံရမှာ၊ ထိန်းသိမ်းခံရမှာကို မကြောက်ပါဘူး။ မြန်မာပြည်မှာ မတွေးဝံ့လောက်အောင် ပြင်းထန်တဲ့ အရေးယူခံရမှုဆီ ဦးတည်စေမယ့် ပြန်ပို့ခံရမှာကိုသာ ကြောက်တာပါ။\""),
], cap="tr"))

# ------------------------------------------------------------------ 2. Why so many are here
add("h2", chap(2, "Why so many are here", L("Part two: why so many have fled to Thailand.", "အပိုင်း ၂ - လူများစွာ ထိုင်းနိုင်ငံသို့ ထွက်ပြေးလာရသည့် အကြောင်း။"), DAWNA))
add("coup", {"type": "text", "kicker": "Since February 2021", "heading": "A coup, then a civil war",
             "body": "The military has used brutal force against anyone who dares to defy it, armed or not.", "bg": bg(MOEI, .58),
             "lines": [
                 L("Even before the February 2021 coup, people were fleeing into Thailand to escape fighting between Myanmar's military and ethnic armed groups.",
                   "၂၀၂၁ ဖေဖော်ဝါရီ အာဏာသိမ်းမှု မတိုင်မီကပင် မြန်မာစစ်တပ်နှင့် တိုင်းရင်းသားလက်နက်ကိုင်အဖွဲ့များကြား တိုက်ပွဲများမှ လွတ်မြောက်ရန် လူများ ထိုင်းနိုင်ငံသို့ ထွက်ပြေးခဲ့ကြသည်။",
                   say="Even before the February twenty twenty-one coup, people were fleeing into Thailand to escape fighting between Myanmar's military and ethnic armed groups."),
                 L("But the coup sparked a widespread civil war. Since then, the military has used brutal force against anyone who dares to defy it, armed or not.",
                   "သို့သော် အာဏာသိမ်းမှုက ကျယ်ပြန့်သော ပြည်တွင်းစစ်ကို မီးမောင်းထိုးပေးခဲ့သည်။ ထိုအချိန်မှစ၍ စစ်တပ်သည် လက်နက်ကိုင်သည်ဖြစ်စေ၊ မကိုင်သည်ဖြစ်စေ ၎င်းကို ဆန့်ကျင်ရဲသူမှန်သမျှအပေါ် ရက်စက်စွာ အင်အားသုံးခဲ့သည်။"),
                 L("Even more people fled. Many of them ended up in Thailand.",
                   "ထို့ကြောင့် ပိုမိုများပြားသော လူများ ထွက်ပြေးလာကြပြီး အများအပြားမှာ ထိုင်းနိုင်ငံသို့ ရောက်ရှိလာကြသည်။"),
             ]})
add("numbers", {"type": "points", "kicker": "Myanmar nationals in Thailand", "heading": "About 4.1 million people",
                "bg": bg(MAE_LA_HILL, .64), "reveal": True, "reveal_at": [1, 2, 3],
                "items": ["About 110,000 live in nine refugee camps", "About 1.7 million are registered migrant workers",
                          "The rest are undocumented"],
                "lines": [
                    L("Some 4.1 million Myanmar nationals are now in Thailand.",
                      "ယခုအခါ ထိုင်းနိုင်ငံတွင် မြန်မာနိုင်ငံသား သန်း ၄.၁ ခန့် ရှိနေသည်။",
                      say="Some four point one million Myanmar nationals are now in Thailand."),
                    L("About 110,000 are long-term residents in nine refugee camps along the border.",
                      "ယင်းတို့အနက် ၁၁၀,၀၀၀ ခန့်သည် နယ်စပ်တလျှောက်ရှိ ဒုက္ခသည်စခန်း ၉ ခုတွင် ရေရှည်နေထိုင်သူများ ဖြစ်သည်။",
                      say="About one hundred and ten thousand are long-term residents in nine refugee camps along the border."),
                    L("An estimated 1.7 million are registered as migrant workers.",
                      "ခန့်မှန်းခြေ သန်း ၁.၇ သည် မှတ်ပုံတင်ထားသော ရွှေ့ပြောင်းအလုပ်သမားများ ဖြစ်သည်။",
                      say="An estimated one point seven million are registered as migrant workers."),
                    L("The rest are undocumented, largely because they fled in haste, leaving their legal papers behind.",
                      "ကျန်သူများမှာ အလျင်အမြန် ထွက်ပြေးခဲ့ရ၍ တရားဝင်စာရွက်စာတမ်းများ ချန်ထားခဲ့ရသောကြောင့် အဓိကအားဖြင့် စာရွက်စာတမ်းမဲ့ ဖြစ်နေကြသည်။"),
                ]})
add("figures", {"type": "points", "kicker": "January – December 2025", "heading": "Fast figures on Myanmar migrants",
                "bg": bg(CAMP_FAMILY, .7, "center 30%"), "reveal": True, "reveal_at": [0, 1, 2, 3],
                "items": ["49% of short-term arrivals: no official documents", "28% of long-term arrivals: no official documents",
                          "55% of long-term arrivals came to find work", "15% left their children behind in Myanmar"],
                "lines": [
                    L("Figures for 2025, published by Asia Democracy Chronicles, show that 49 percent of short-term arrivals had no official documents.",
                      "Asia Democracy Chronicles က ဖော်ပြသော ၂၀၂၅ ခုနှစ် ကိန်းဂဏန်းများအရ ခဏတာရောက်ရှိသူများ၏ ၄၉ ရာခိုင်နှုန်းတွင် တရားဝင်စာရွက်စာတမ်း မရှိပါ။",
                      say="Figures for twenty twenty-five, published by Asia Democracy Chronicles, show that forty-nine percent of short-term arrivals had no official documents."),
                    L("Among those planning to stay a year or more, 28 percent had none.",
                      "တစ်နှစ် သို့မဟုတ် ထို့ထက်ပို နေထိုင်ရန် ရည်ရွယ်သူများအနက် ၂၈ ရာခိုင်နှုန်းတွင် မရှိပါ။",
                      say="Among those planning to stay a year or more, twenty-eight percent had none."),
                    L("More than half of the long-term arrivals came to find work.",
                      "ရေရှည်ရောက်ရှိသူ ထက်ဝက်ကျော်သည် အလုပ်ရှာရန် လာကြသည်။"),
                    L("And roughly three in every twenty left their children behind in Myanmar.",
                      "၂၀ ဦးလျှင် ၃ ဦးခန့်မှာ မိမိတို့ကလေးများကို မြန်မာပြည်တွင် ထားခဲ့ရသည်။"),
                ]})
add("wage", {"type": "stat", "kicker": "The pull of work", "value": "฿499", "label": "a day: the wage long-term migrants expect (about $15)",
             "detail": "Myanmar's minimum wage: MMK 7,800 a day (about $3.70)", "bg": bg(MAE_SOT_BORDER, .66),
             "lines": [
                 L("Those planning to stay long-term expect to earn about 499 baht a day. That is around fifteen dollars.",
                   "ရေရှည်နေထိုင်ရန် ရည်ရွယ်သူများသည် တစ်ရက်လျှင် ဘတ် ၄၉၉ ခန့် ရရှိရန် မျှော်လင့်ကြသည်။ ဒေါ်လာ ၁၅ ခန့် ဖြစ်သည်။",
                   say="Those planning to stay long-term expect to earn about four hundred and ninety-nine baht a day. That is around fifteen dollars."),
                 L("In Myanmar, the minimum wage is 7,800 kyat. About three dollars seventy.",
                   "မြန်မာနိုင်ငံတွင် အနည်းဆုံးလုပ်ခမှာ ကျပ် ၇,၈၀၀ သာ ဖြစ်ပြီး ဒေါ်လာ ၃.၇၀ ခန့်သာ ဖြစ်သည်။",
                   say="In Myanmar, the minimum wage is seven thousand, eight hundred chat. About three dollars seventy."),
                 L("But for those fleeing political persecution, the hardest part is not finding work. It is getting papers.",
                   "သို့သော် နိုင်ငံရေးဖိနှိပ်မှုမှ ထွက်ပြေးလာသူများအတွက် အခက်ခဲဆုံးမှာ အလုပ်ရှာခြင်း မဟုတ်ဘဲ စာရွက်စာတမ်း ရယူခြင်း ဖြစ်သည်။"),
             ]})

# ------------------------------------------------------------------ 3. The passport obstacle course
add("h3", chap(3, "The passport obstacle course", L("Part three: the passport obstacle course.", "အပိုင်း ၃ - နိုင်ငံကူးလက်မှတ် အတားအဆီးလမ်းကြောင်း။"), CHIANG_MAI))
add("nolegal", {"type": "text", "kicker": "No refugee status", "heading": "Without a visa, anyone can be deported",
                "body": "Thailand has not signed the 1951 Refugee Convention. Even asylum seekers registered with UNHCR can be detained and deported.",
                "bg": bg(BORDER_POST, .6),
                "lines": [
                    L("Like most countries in Southeast Asia, Thailand has not signed the 1951 Refugee Convention.",
                      "အရှေ့တောင်အာရှနိုင်ငံ အများစုကဲ့သို့ပင် ထိုင်းနိုင်ငံသည် ၁၉၅၁ ဒုက္ခသည်ဆိုင်ရာ ကွန်ဗင်းရှင်းကို လက်မှတ်မထိုးထားပါ။",
                      say="Like most countries in Southeast Asia, Thailand has not signed the nineteen fifty-one Refugee Convention."),
                    L("Any foreigner without a valid visa can be detained and deported, even someone registered as an asylum seeker with the UN Refugee Agency.",
                      "တရားဝင်ဗီဇာမရှိသော နိုင်ငံခြားသားမည်သူမဆို ထိန်းသိမ်းခံရပြီး ပြန်ပို့ခံရနိုင်သည်။ ကုလသမဂ္ဂ ဒုက္ခသည်ဆိုင်ရာ အေဂျင်စီ (UNHCR) တွင် ခိုလှုံခွင့်တောင်းခံသူအဖြစ် မှတ်ပုံတင်ထားသူပင် ဖြစ်စေ။"),
                    L("The same is true for people applying to Thailand's own National Screening Mechanism.",
                      "ထိုင်းနိုင်ငံ၏ ကိုယ်ပိုင် အမျိုးသားစိစစ်ရေးယန္တရား (NSM) သို့ လျှောက်ထားသူများအတွက်လည်း ထိုနည်းတူပင် ဖြစ်သည်။"),
                    L("And to get a visa, you first need a valid passport.",
                      "ဗီဇာရရန်အတွက် ပထမဆုံး တရားဝင်နိုင်ငံကူးလက်မှတ် လိုအပ်သည်။"),
                ]})
add("passport", cart("passport", "Since August 19", "Passports: suspended", [
    L("For people who left Myanmar for political reasons, renewing a passport, let alone getting one for the first time, can be nearly impossible.",
      "နိုင်ငံရေးအကြောင်းပြချက်ဖြင့် မြန်မာပြည်မှ ထွက်လာသူများအတွက် နိုင်ငံကူးလက်မှတ် သက်တမ်းတိုးရန်ပင် မဖြစ်နိုင်သလောက် ခက်ခဲပြီး ပထမဆုံးအကြိမ် လျှောက်ယူရန်ဆိုလျှင် ပို၍ပင် ခက်ခဲသည်။"),
    L("Since August 19, the renewal of passports for visits, and the issuing of new ones, have been suspended.",
      "သြဂုတ် ၁၉ ရက်မှစ၍ အလည်အပတ်သွား နိုင်ငံကူးလက်မှတ် သက်တမ်းတိုးခြင်းနှင့် အသစ်ထုတ်ပေးခြင်းကို ရပ်ဆိုင်းထားသည်။",
      say="Since August nineteenth, the renewal of passports for visits, and the issuing of new ones, have been suspended."),
    L("When they resume, Myanmar says passports for jobs, education and dependents will need approval from Nay Pyi Taw.",
      "ပြန်လည်စတင်သည့်အခါ အလုပ်၊ ပညာရေးနှင့် မှီခိုသူများအတွက် နိုင်ငံကူးလက်မှတ်များမှာ နေပြည်တော်၏ ခွင့်ပြုချက် လိုအပ်မည်ဟု မြန်မာဘက်က ဆိုသည်။"),
    L("A passport law already lets authorities refuse anyone considered a threat to national security or the national interest.",
      "နိုင်ငံကူးလက်မှတ်ဥပဒေအရ နိုင်ငံတော်လုံခြုံရေး သို့မဟုတ် နိုင်ငံ့အကျိုးစီးပွားကို ခြိမ်းခြောက်သည်ဟု ယူဆသူမည်သူ့ကိုမဆို အာဏာပိုင်များက ငြင်းပယ်နိုင်ပြီး ဖြစ်သည်။"),
]))
add("barriers", {"type": "points", "kicker": "More hurdles", "heading": "What applicants may be asked for",
                 "bg": bg(CHIANG_MAI, .66), "reveal": True, "reveal_at": [0, 1, 2, 3],
                 "items": ["Household registration documents", "Extra checks if relatives are civil servants",
                           "Refusal if your ID card says journalist or civil servant",
                           "In Chiang Mai: letters from police, local office, a civil servant and parents"],
                 "lines": [
                     L("Applicants may need to submit household registration documents.",
                       "လျှောက်ထားသူများသည် အိမ်ထောင်စုစာရင်း စာရွက်စာတမ်းများ တင်ပြရန် လိုအပ်နိုင်သည်။"),
                     L("Those with relatives who are civil servants can face extra scrutiny.",
                       "အစိုးရဝန်ထမ်း ဆွေမျိုးရှိသူများမှာ ထပ်မံစိစစ်ခံရနိုင်သည်။"),
                     L("If your national ID card says you are a journalist or a civil servant, you may be refused, even if you have changed jobs.",
                       "သင့်နိုင်ငံသားစိစစ်ရေးကတ်တွင် သတင်းထောက် သို့မဟုတ် အစိုးရဝန်ထမ်းဟု ဖော်ပြထားပါက အလုပ်ပြောင်းပြီးသော်လည်း ငြင်းပယ်ခံရနိုင်သည်။"),
                     L("At the Myanmar consulate in Chiang Mai, applicants may even need letters from the local police, the local administration office, a serving civil servant, and their parents.",
                       "ချင်းမိုင်ရှိ မြန်မာကောင်စစ်ဝန်ရုံးတွင် လျှောက်ထားသူများသည် ဒေသခံရဲစခန်း၊ ဒေသအုပ်ချုပ်ရေးရုံး၊ လက်ရှိအစိုးရဝန်ထမ်းတစ်ဦးနှင့် မိဘများထံမှ ထောက်ခံစာများပင် လိုအပ်နိုင်သည်။"),
                 ]})
add("smoke", {"type": "quote", "text": "I'm not that well-known.",
              "who": "A Myanmar student whose passport application was denied", "art": {"name": "eye"},
              "lines": [
                  L("Many believe the process itself is a tool to smoke out activists and critics of the junta.",
                    "ဤလုပ်ငန်းစဉ်ကိုယ်တိုင်က လှုပ်ရှားသူများနှင့် စစ်ကောင်စီကို ဝေဖန်သူများကို ဖော်ထုတ်ရန် ကိရိယာတစ်ခု ဖြစ်သည်ဟု အများအပြားက ယုံကြည်ကြသည်။"),
                  L("Staff linked to Myanmar's diplomatic missions are said to use technology and databases to identify people considered politically sensitive.",
                    "မြန်မာသံတမန်ရုံးများနှင့် ဆက်စပ်သော ဝန်ထမ်းများသည် နိုင်ငံရေးအရ ထိလွယ်ရှလွယ်ဟု ယူဆသူများကို ဖော်ထုတ်ရန် နည်းပညာနှင့် ဒေတာဘေ့စ်များကို အသုံးပြုသည်ဟု ဆိုကြသည်။"),
                  L("One student, who is not even part of the CDM, says his passport was denied because of his political posts on Facebook, and articles he wrote for news outlets.",
                    "CDM တွင်ပင် မပါဝင်သော ကျောင်းသားတစ်ဦးက Facebook ပေါ်ရှိ သူ၏ နိုင်ငံရေးပို့စ်များနှင့် သတင်းဌာနများအတွက် ရေးသားခဲ့သော ဆောင်းပါးများကြောင့် နိုင်ငံကူးလက်မှတ်လျှောက်လွှာ ငြင်းပယ်ခံရသည်ဟု ဆိုသည်။"),
                  L("An embassy staff member told him so, unofficially. \"I'm not that well-known,\" he says.",
                    "သံရုံးဝန်ထမ်းတစ်ဦးက သူ့ကို တရားမဝင် ပြောပြခဲ့သည်။ \"ကျွန်တော်က သိပ်နာမည်ကြီးတဲ့သူ မဟုတ်ပါဘူး\" ဟု သူက ဆိုသည်။"),
              ]})

# ------------------------------------------------------------------ 4. Elusive papers
add("h4", chap(4, "The papers that never come", L("Part four: the papers that never come.", "အပိုင်း ၄ - ဘယ်တော့မှ ရောက်မလာသော စာရွက်စာတမ်းများ။"), MAE_SOT_BORDER))
add("pink", {"type": "flow", "kicker": "The pink card", "heading": "A route to legal work, with traps",
             "reveal": True, "reveal_at": [0, 1, 2],
             "items": [{"title": "Pink card", "text": "Thai registration tied to a work permit"},
                       {"title": "Manual work", "text": "Meant for blue-collar, low-skilled jobs"},
                       {"title": "Often fake", "text": "Many turn out to be fraudulent (HRW, 2025)", "color": "red"}],
             "lines": [
                 L("Many Myanmar nationals try instead to get a so-called pink card: a temporary Thai registration, tied to a work permit.",
                   "မြန်မာနိုင်ငံသား အများအပြားသည် ယင်းအစား အလုပ်လုပ်ခွင့်နှင့် ချိတ်ဆက်ထားသော ထိုင်းယာယီမှတ်ပုံတင်ဖြစ်သည့် ပန်းရောင်ကတ်ကို ရယူရန် ကြိုးစားကြသည်။"),
                 L("It is meant mainly for blue-collar and low-skilled workers, and it is one of the few routes to lawful residence and work.",
                   "၎င်းကို အဓိကအားဖြင့် ကာယလုပ်သားနှင့် ကျွမ်းကျင်မှုနည်းသော အလုပ်သမားများအတွက် ရည်ရွယ်ထားပြီး တရားဝင်နေထိုင်ခွင့်နှင့် အလုပ်လုပ်ခွင့်ရရန် နည်းလမ်းအနည်းငယ်ထဲမှ တစ်ခု ဖြစ်သည်။"),
                 L("But according to Human Rights Watch, the cards Myanmar nationals obtain often turn out to be fraudulent, exposing them to arrest.",
                   "သို့သော် Human Rights Watch ၏ အဆိုအရ မြန်မာနိုင်ငံသားများ ရရှိသော ကတ်များမှာ အတုများ ဖြစ်နေတတ်ပြီး ၎င်းတို့ကို အဖမ်းခံရနိုင်သည့် အန္တရာယ်ထဲသို့ တွန်းပို့သည်။"),
             ]})
add("ci", cart("cicentre", "Certificate of Identity", "A document the junta controls", [
    L("Another critical document is the Certificate of Identity, or CI. Without it, many cannot work, travel, or avoid arrest.",
      "နောက်ထပ်အရေးကြီးသော စာရွက်စာတမ်းမှာ Certificate of Identity ခေါ် CI ဖြစ်သည်။ ၎င်းမရှိလျှင် အများအပြားသည် အလုပ်မလုပ်နိုင်၊ ခရီးမသွားနိုင်၊ အဖမ်းခံရခြင်းမှ မရှောင်နိုင်ပါ။"),
    L("The CI system is a direct collaboration between Bangkok and Nay Pyi Taw, and the Myanmar embassy issues it. That gives the junta leverage over people already out of its reach.",
      "CI စနစ်သည် ဘန်ကောက်နှင့် နေပြည်တော်တို့၏ တိုက်ရိုက်ပူးပေါင်းဆောင်ရွက်မှု ဖြစ်ပြီး မြန်မာသံရုံးက ထုတ်ပေးသည်။ ထို့ကြောင့် ၎င်း၏ လက်လှမ်းမမီတော့သူများအပေါ်ပင် စစ်ကောင်စီက ဩဇာသက်ရောက်နိုင်သည်။"),
    L("The junta's five CI centres in Thailand screen applicants against databases. Anyone on the wanted list, or connected to someone on it, can be denied.",
      "ထိုင်းနိုင်ငံရှိ စစ်ကောင်စီ၏ CI စင်တာ ၅ ခုသည် လျှောက်ထားသူများကို ဒေတာဘေ့စ်များဖြင့် စိစစ်သည်။ ဝရမ်းထုတ်စာရင်းတွင် ပါသူ သို့မဟုတ် ထိုစာရင်းဝင်သူနှင့် ဆက်စပ်သူ မည်သူမဆို ငြင်းပယ်ခံရနိုင်သည်။",
      say="The junta's five C I centres in Thailand screen applicants against databases. Anyone on the wanted list, or connected to someone on it, can be denied."),
]))
add("realname", {"type": "quote", "text": "I can't use my real name anymore, so I don't have a legal document.",
                 "who": "A former student leader, 24, on the junta's wanted list", "bg": bg(MOEI, .7),
                 "lines": [
                     L("A 24-year-old former student leader cannot even try to get one. He is on the junta's wanted list.",
                       "အသက် ၂၄ နှစ်အရွယ် ကျောင်းသားခေါင်းဆောင်ဟောင်းတစ်ဦးသည် CI လျှောက်ရန်ပင် မကြိုးစားနိုင်ပါ။ သူသည် စစ်ကောင်စီ၏ ဝရမ်းထုတ်စာရင်းတွင် ပါနေသည်။",
                       say="A twenty-four-year-old former student leader cannot even try to get one. He is on the junta's wanted list."),
                     L("\"I can't use my real name anymore,\" he says, \"so I don't have a legal document.\"",
                       "\"ကျွန်တော့်နာမည်အရင်းကို မသုံးနိုင်တော့ဘူး၊ ဒါကြောင့် တရားဝင်စာရွက်စာတမ်း မရှိဘူး\" ဟု သူက ဆိုသည်။"),
                 ]})
add("ninety", {"type": "stat", "kicker": "A former police officer, now in the CDM", "value": "90%",
               "label": "of activists cannot get a passport or CI", "detail": "“They call themselves the government…”",
               "bg": bg(BRIDGE, .7),
               "lines": [
                   L("A former police officer who defected to the Civil Disobedience Movement puts it plainly.",
                     "အာဏာဖီဆန်ရေးလှုပ်ရှားမှုသို့ ပူးပေါင်းခဲ့သော ရဲအရာရှိဟောင်းတစ်ဦးက ရှင်းရှင်းလင်းလင်း ပြောသည်။"),
                   L("\"They call themselves the government, but 90 percent of activists cannot get a passport or CI.\"",
                     "\"သူတို့ကိုယ်သူတို့ အစိုးရလို့ ခေါ်ကြတယ်၊ ဒါပေမဲ့ လှုပ်ရှားသူတွေရဲ့ ၉၀ ရာခိုင်နှုန်းက နိုင်ငံကူးလက်မှတ် ဒါမှမဟုတ် CI မရနိုင်ဘူး။\"",
                     say="\"They call themselves the government, but ninety percent of activists cannot get a passport or C I.\""),
               ]})

# ------------------------------------------------------------------ 5. Long-distance threats
add("h5", chap(5, "Threats from across the border", L("Part five: threats from across the border.", "အပိုင်း ၅ - နယ်စပ်တစ်ဖက်မှ ခြိမ်းခြောက်မှုများ။"), CHIANG_MAI))
add("watched", cart("watched", "A Myanmar activist", "“I always feel like I'm being watched”", [
    L("Many activists keep as low a profile as possible. Thai rights advocates sometimes advise them to stay away from public activities altogether.",
      "လှုပ်ရှားသူ အများအပြားသည် တတ်နိုင်သမျှ မထင်မရှား နေကြသည်။ ထိုင်းလူ့အခွင့်အရေး ထောက်ခံသူများကပင် အဖမ်းခံရခြင်းနှင့် ပြန်ပို့ခံရခြင်းမှ ရှောင်ရန် လူထုလှုပ်ရှားမှုများမှ ဝေးဝေးနေရန် တစ်ခါတစ်ရံ အကြံပေးကြသည်။"),
    L("\"I always feel like I'm being watched,\" says one activist. \"I have even forgotten what freedom means.\"",
      "\"အမြဲ စောင့်ကြည့်ခံနေရသလို ခံစားရတယ်။ လွတ်လပ်မှုဆိုတာ ဘာလဲဆိုတာတောင် မေ့နေပြီ\" ဟု လှုပ်ရှားသူတစ်ဦးက ဆိုသည်။"),
    L("But staying indoors does not keep the threats away. They arrive on social media, from vague intimidation to direct death threats.",
      "သို့သော် အိမ်ထဲတွင် နေခြင်းက ခြိမ်းခြောက်မှုများကို မကာကွယ်နိုင်ပါ။ ၎င်းတို့သည် ဝိုးတဝါး ခြိမ်းခြောက်မှုမှသည် တိုက်ရိုက် သတ်မည်ဟူသော ခြိမ်းခြောက်မှုအထိ ဆိုရှယ်မီဒီယာမှတစ်ဆင့် ရောက်ရှိလာကြသည်။"),
]))
add("threat", {"type": "phone", "kicker": "Last August", "heading": "A message to the CDM teacher",
               "caption": "Sent from an anonymous account", "bg": bg(MAE_SOT_BORDER, .82),
               "reveal": True, "reveal_at": [1, 2, 3],
               "messages": [{"text": "I know you're in Thailand. Don't think your teaching job will go well for you."},
                            {"text": "A death sentence is waiting for you."},
                            {"text": "Places like Thailand can be reached, and people arrested anytime."}],
               "lines": [
                   L("Last August, the CDM teacher received a message from an anonymous account.",
                     "ပြီးခဲ့သော သြဂုတ်လတွင် CDM ဆရာမသည် အမည်မသိ အကောင့်တစ်ခုမှ မက်ဆေ့ချ်တစ်စောင် ရရှိခဲ့သည်။"),
                   L("\"I know you're in Thailand. Don't think your teaching job will go well for you.\"",
                     "\"မင်း ထိုင်းမှာ ရှိနေတာ ငါသိတယ်။ မင်းရဲ့ ဆရာအလုပ် အဆင်ပြေမယ်လို့ မထင်နဲ့။\""),
                   L("\"A death sentence is waiting for you.\"", "\"မင်းကို သေဒဏ်က စောင့်နေတယ်။\""),
                   L("\"Places like Thailand can be reached, and people arrested anytime. Don't underestimate our military's strength.\"",
                     "\"ထိုင်းလို နေရာမျိုးကို ရောက်နိုင်တယ်၊ လူတွေကို အချိန်မရွေး ဖမ်းနိုင်တယ်။ ငါတို့ စစ်တပ်ရဲ့ အင်အားကို အထင်မသေးနဲ့။\""),
                   L("She blocked the account. Then she posted a screenshot publicly, so others could recognise the tactic too.",
                     "သူမသည် ထိုအကောင့်ကို ဘလော့ခ်လုပ်လိုက်သည်။ ထို့နောက် အခြားသူများလည်း ဤနည်းဗျူဟာကို သိရှိနိုင်ရန် screenshot ကို လူသိရှင်ကြား တင်ခဲ့သည်။"),
               ]})
add("threat2", {"type": "phone", "kicker": "A rights defender", "heading": "“Don't come back”",
                "caption": "He had spoken publicly about prisoners' rights", "reveal": True, "reveal_at": [1, 1],
                "messages": [{"text": "Don't come back to Myanmar."}, {"text": "If you do, we'll kill you."}],
                "lines": [
                    L("A rights defender who has spoken publicly about prisoners' rights received something more direct.",
                      "အကျဉ်းသားအခွင့်အရေးအကြောင်း လူသိရှင်ကြား ပြောဆိုခဲ့သော လူ့အခွင့်အရေးကာကွယ်သူတစ်ဦးက ပိုမိုတိုက်ရိုက်သော မက်ဆေ့ချ်ကို ရရှိခဲ့သည်။"),
                    L("\"Don't come back to Myanmar. If you do, we'll kill you.\"",
                      "\"မြန်မာပြည်ကို ပြန်မလာနဲ့။ ပြန်လာရင် မင်းကို သတ်မယ်။\""),
                ]})
add("proxy", cart("proxy", "Punishment by proxy", "When they can't reach you, they reach your family", [
    L("He has also been subjected to what some researchers call punishment by proxy.",
      "သူသည် သုတေသီအချို့က \"မိသားစုကို ကိုယ်စားပြစ်ဒဏ်ပေးခြင်း\" ဟု ခေါ်သော အပြုအမူကိုလည်း ခံခဲ့ရသည်။"),
    L("He spent nearly two years in prison before escaping to Mae Sot in 2023. Back home, soldiers searching for him assaulted his elderly parents.",
      "သူသည် ထောင်ထဲတွင် နှစ်နှစ်နီးပါး နေခဲ့ရပြီးနောက် ၂၀၂၃ တွင် မဲဆောက်သို့ ထွက်ပြေးလာခဲ့သည်။ နေရပ်တွင်မူ သူ့ကို ရှာဖွေနေသော စစ်သားများက သူ၏ သက်ကြီးရွယ်အို မိဘများကို ရိုက်နှက်ခဲ့ကြသည်။",
      say="He spent nearly two years in prison before escaping to May Sot in twenty twenty-three. Back home, soldiers searching for him assaulted his elderly parents."),
    L("\"My father lost hearing in one ear,\" he says. \"My mother's hip was dislocated.\"",
      "\"အဖေက နားတစ်ဖက် မကြားတော့ဘူး။ အမေရဲ့ တင်ပါးဆုံရိုး လွဲသွားတယ်\" ဟု သူက ဆိုသည်။"),
    L("His wife's relatives still face lawsuits, and threats to seize their family home.",
      "သူ့ဇနီး၏ ဆွေမျိုးများမှာ တရားစွဲဆိုခံနေရဆဲဖြစ်ပြီး မိသားစုအိမ်ကို သိမ်းယူမည်ဟု ခြိမ်းခြောက်ခံနေရသည်။"),
    L("\"If they can't catch the son, they arrest the father instead,\" says a former student union leader.",
      "\"သားကို မဖမ်းနိုင်ရင် အဖေကို အစားထိုး ဖမ်းတယ်\" ဟု ကျောင်းသားသမဂ္ဂခေါင်းဆောင်ဟောင်းတစ်ဦးက ဆိုသည်။"),
], cap="tr"))

# ------------------------------------------------------------------ 6. No warm welcome at home
add("h6", chap(6, "No warm welcome at home", L("Part six: no warm welcome at home.", "အပိုင်း ၆ - နေရပ်တွင် နွေးထွေးစွာ ကြိုဆိုမည့်သူ မရှိ။"), SAGAING))
add("frontline", {"type": "text", "kicker": "August 23 · Sagaing bridge checkpoint", "heading": "18 young men, taken into forced military service",
                  "body": "They were returning from Thailand (Progressive Voice).", "bg": bg(SAGAING, .6),
                  "lines": [
                      L("What happens if activists and perceived critics are deported back to Myanmar?",
                        "လှုပ်ရှားသူများနှင့် စစ်ကောင်စီကို ဝေဖန်သူဟု ယူဆခံရသူများ မြန်မာပြည်သို့ ပြန်ပို့ခံရလျှင် ဘာဖြစ်မည်နည်း။"),
                      L("At the very least, the young and able-bodied may end up on the frontlines, forced to fight for the very military they tried to escape.",
                        "အနည်းဆုံးအနေဖြင့် ငယ်ရွယ်ပြီး ကျန်းမာသန်စွမ်းသူများမှာ ၎င်းတို့ ထွက်ပြေးလွတ်မြောက်ရန် ကြိုးစားခဲ့သော စစ်တပ်အတွက်ပင် ရှေ့တန်းတွင် အတင်းအကျပ် တိုက်ပွဲဝင်ရနိုင်သည်။"),
                      L("According to the research group Progressive Voice, on August 23, eighteen young men returning from Thailand were pulled from a vehicle by soldiers at the Sagaing bridge checkpoint.",
                        "Progressive Voice သုတေသနအဖွဲ့၏ အဆိုအရ သြဂုတ် ၂၃ ရက်နေ့တွင် ထိုင်းမှ ပြန်လာသော လူငယ် ၁၈ ဦးကို စစ်ကိုင်းတံတား စစ်ဆေးရေးဂိတ်တွင် စစ်သားများက ယာဉ်ပေါ်မှ ဆွဲချခဲ့သည်။",
                        say="According to the research group Progressive Voice, on August twenty-third, eighteen young men returning from Thailand were pulled from a vehicle by soldiers at the Sagaing bridge checkpoint."),
                      L("They were beaten, and taken directly into forced military service.",
                        "၎င်းတို့ကို ရိုက်နှက်ပြီး အဓမ္မစစ်မှုထမ်းစေရန် တိုက်ရိုက် ခေါ်ဆောင်သွားခဲ့သည်။"),
                  ]})
add("deport", cart("deport", "Ranong to Kawthaung", "Sent back across the water", [
    L("The rights group Fortify Rights says that since early 2024, Thai authorities have worked with the Myanmar military to forcibly return Myanmar nationals.",
      "Fortify Rights လူ့အခွင့်အရေးအဖွဲ့က ၂၀၂၄ အစောပိုင်းမှစ၍ ထိုင်းအာဏာပိုင်များသည် မြန်မာစစ်တပ်နှင့် ပူးပေါင်းကာ မြန်မာနိုင်ငံသားများကို အတင်းအဓမ္မ ပြန်ပို့ခဲ့သည်ဟု ဆိုသည်။",
      say="The rights group Fortify Rights says that since early twenty twenty-four, Thai authorities have worked with the Myanmar military to forcibly return Myanmar nationals."),
    L("There, they face forced conscription, torture, and other forms of persecution.",
      "ထိုနေရာတွင် ၎င်းတို့သည် အဓမ္မစစ်သားစုဆောင်းခံရခြင်း၊ ညှဉ်းပန်းနှိပ်စက်ခံရခြင်းနှင့် အခြားဖိနှိပ်မှုများကို ရင်ဆိုင်ရသည်။"),
    L("More than 3,500 were sent back through the Ranong to Kawthaung crossing alone, between February 2024 and November 2025.",
      "၂၀၂၄ ဖေဖော်ဝါရီမှ ၂၀၂၅ နိုဝင်ဘာအထိ ရနောင်း-ကော့သောင်း ဖြတ်ကျော်ရာလမ်းကြောင်း တစ်ခုတည်းမှပင် ၃,၅၀၀ ကျော် ပြန်ပို့ခံခဲ့ရသည်။",
      say="More than three thousand five hundred were sent back through the Ranong to Kawthaung crossing alone, between February twenty twenty-four and November twenty twenty-five."),
], cap="tr"))
add("returns", {"type": "stat", "kicker": "Fortify Rights, August 2026", "value": "4,571",
                "label": "estimated forced returns from Thailand since December 2023",
                "detail": "Including at least 808 between January and 7 July 2026", "bg": bg(KAWTHAUNG, .64),
                "lines": [
                    L("And the practice has continued. From January to July 2026, at least 808 more were forced back.",
                      "ထိုအလေ့အထမှာ ဆက်လက်ဖြစ်ပွားနေဆဲ ဖြစ်သည်။ ၂၀၂၆ ဇန်နဝါရီမှ ဇူလိုင်အထိ အနည်းဆုံး နောက်ထပ် ၈၀၈ ဦး အတင်းအဓမ္မ ပြန်ပို့ခံခဲ့ရသည်။",
                      say="And the practice has continued. From January to July twenty twenty-six, at least eight hundred and eight more were forced back."),
                    L("That is an estimated 4,571 people since December 2023. Many face arbitrary detention, torture, and forced conscription.",
                      "၂၀၂၃ ဒီဇင်ဘာမှစ၍ ခန့်မှန်းခြေ ၄,၅၇၁ ဦး ရှိပြီ ဖြစ်သည်။ အများအပြားမှာ မတရားထိန်းသိမ်းခံရခြင်း၊ ညှဉ်းပန်းခံရခြင်းနှင့် အဓမ္မစစ်မှုထမ်းစေခြင်း အန္တရာယ်ကို ရင်ဆိုင်နေရသည်။",
                      say="That is an estimated four thousand, five hundred and seventy-one people since December twenty twenty-three. Many face arbitrary detention, torture, and forced conscription."),
                ]})
add("end", cart("lantern", "Conclusion", "Illegal by force, not by choice", [
    L("Being undocumented in Thailand is not always a choice.",
      "ထိုင်းနိုင်ငံတွင် စာရွက်စာတမ်းမဲ့ ဖြစ်နေခြင်းသည် အမြဲတမ်း မိမိရွေးချယ်မှု မဟုတ်ပါ။"),
    L("For far too many political exiles from Myanmar, it is the result of a system that stops them from getting the documents they need to be legally recognised.",
      "မြန်မာနိုင်ငံမှ နိုင်ငံရေးအရ ထွက်ပြေးလာသူ အများအပြားအတွက် ၎င်းသည် တရားဝင်အသိအမှတ်ပြုခံရရန် လိုအပ်သော စာရွက်စာတမ်းများ ရယူခြင်းမှ တားဆီးထားသည့် စနစ်တစ်ခု၏ ရလဒ် ဖြစ်သည်။"),
    L("They escaped the junta. But until they can live without fear of being sent back, they are not yet free.",
      "၎င်းတို့သည် စစ်ကောင်စီလက်မှ လွတ်မြောက်ခဲ့ကြသည်။ သို့သော် ပြန်ပို့ခံရမည်ကို မကြောက်ရဘဲ နေထိုင်နိုင်သည့်တိုင်အောင် ၎င်းတို့ လွတ်လပ်ခြင်း မရှိသေးပါ။"),
], cap="none"))

# ------------------------------------------------------------------ restyle: text slides become story beats (same narration)
SC = dict(NEW)


def story(name, beats, k, dim=.55, pos=None, **kw):
    d = {"type": "story", "reveal": True, "items": beats, "bg": bg(k, round(dim * .7, 2), pos), "lines": SC[name]["lines"]}
    d.update(kw)
    SC[name].clear()
    SC[name].update(d)


_tl = SC["title"]["lines"]
SC["title"].clear()
SC["title"].update({"type": "hook", "brand": False, "plain": True, "bg": bg(BRIDGE, .6), "kicker": "Asia Democracy Chronicles",
                    "big": "Illegal by *force*, not by choice", "sub": "By Maung Yel Hkawng & Jesua Lynn", "size": 104, "size_v": 84,
                    "lines": _tl})
story("reach", [
    {"big": "Limited reach does not mean limited *threat*"},
    {"kick": "Mae Sot · Chiang Mai", "big": "Exiles say the junta is *watching*",
     "small": "Activists and CDM participants describe how it monitors opponents in Thailand"},
    {"kick": "There's a name for it", "big": "Transnational *repression*", "small": "နိုင်ငံဖြတ်ကျော် ဖိနှိပ်မှု"},
], MAE_SOT, .5)
story("ties", [
    {"kick": "After Min Aung Hlaing's visit", "big": "Bangkok and Nay Pyi Taw grow *closer*"},
    {"big": "More *accommodating* than ever", "small": "That is how many exiles now see Thai authorities"},
    {"big": "No papers. *Constant* worry."},
], BORDER_POST, .55)
story("coup", [
    {"kick": "Before 2021", "big": "People were *already* fleeing", "small": "Fighting between the military and ethnic armed groups"},
    {"kick": "February 2021", "big": "A coup, then a *civil war*"},
    {"big": "Even *more* people fled", "small": "Many of them ended up in Thailand"},
], MOEI, .5)
DOTS = [[1, "teal", "Refugee camps"], [17, "gold", "Registered workers"], [23, "red", "Undocumented"]]
story("numbers", [
    {"dots": DOTS, "lit": 0, "title": "*4.1 million* in Thailand", "small": "Each dot is about 100,000 people"},
    {"dots": DOTS, "lit": 1, "title": "*110,000* in nine camps"},
    {"dots": DOTS, "lit": 2, "title": "*1.7 million* registered"},
    {"dots": DOTS, "lit": 3, "title": "The rest: *undocumented*", "small": "Many fled in a hurry and left their papers behind"},
], MAE_LA_HILL, .62)
story("figures", [
    {"kick": "2025 arrivals", "count": 49, "suf": "%", "label": "of short-term arrivals had no official documents"},
    {"kick": "Staying a year or more", "count": 28, "suf": "%", "label": "had no official documents"},
    {"kick": "Why they came", "count": 55, "suf": "%", "label": "of long-term arrivals came to find work"},
    {"kick": "Families split", "count": 15, "suf": "%", "label": "left their children behind in Myanmar"},
], CAMP_FAMILY, .62, "center 30%")
story("wage", [
    {"kick": "What long-term migrants expect", "count": 499, "from": 0, "pre": "฿", "label": "a day, about $15"},
    {"kick": "Per day", "bars": [["Expected in Thailand", "$15", 15, "gold"], ["Myanmar minimum wage", "$3.70", 3.7, "red"]]},
    {"big": "The hard part isn't work. It's *papers*."},
], MAE_SOT_BORDER, .6)
story("nolegal", [
    {"kick": "Thailand never signed", "big": "The 1951 Refugee *Convention*", "small": "Like most of Southeast Asia"},
    {"big": "No valid visa? You can be *deported*", "small": "Even if UNHCR registered you as an asylum seeker"},
    {"big": "Thailand's own screening system? *Same.*", "small": "The National Screening Mechanism"},
    {"big": "And a visa needs a *passport*"},
], BORDER_POST, .55)
story("barriers", [
    {"kick": "Hurdle 1", "big": "Household *registration* papers"},
    {"kick": "Hurdle 2", "big": "Relatives in government? *Extra* checks"},
    {"kick": "Hurdle 3", "big": "ID says journalist? *Refused*", "small": "Even if you have changed jobs"},
    {"kick": "Hurdle 4 · Chiang Mai consulate", "big": "*Four* letters of support",
     "small": "Local police, local office, a serving civil servant, and your parents"},
], CHIANG_MAI, .58)
story("smoke", [
    {"kick": "Many believe", "big": "A tool to *smoke out* critics"},
    {"kick": "Staff linked to the embassies", "big": "Technology and *databases*", "small": "to spot people seen as politically sensitive"},
    {"kick": "One student, not even in the CDM", "big": "Denied over *Facebook* posts", "small": "and articles he wrote for news outlets"},
    {"quote": "I'm not that well-known.", "who": "The student, after an embassy worker told him why, unofficially"},
], CHIANG_MAI, .7)
story("pink", [
    {"kick": "The pink card", "big": "A route to *legal* work", "small": "A temporary Thai registration, tied to a work permit"},
    {"big": "Built for *manual* jobs", "small": "One of the few routes to lawful residence and work"},
    {"kick": "Human Rights Watch, 2025", "big": "Often *fake*", "small": "which exposes holders to arrest"},
], MAE_SOT, .6)
story("realname", [
    {"kick": "A former student leader, 24", "big": "On the junta's *wanted list*"},
    {"quote": "I can't use my real name anymore, so I don't have a legal document.", "who": "Former student leader"},
], MOEI, .66)
story("ninety", [
    {"kick": "A police officer who joined the CDM", "big": "“They call themselves the *government*…”"},
    {"count": 90, "suf": "%", "label": "of activists can't get a passport or CI"},
], BRIDGE, .62)
story("frontline", [
    {"big": "What if they're *sent back*?"},
    {"kick": "At the very least", "big": "Forced to fight for the army they *fled*"},
    {"kick": "August 23 · Sagaing bridge checkpoint", "count": 18, "label": "young men returning from Thailand, pulled from a vehicle",
     "small": "Source: Progressive Voice"},
    {"big": "Taken into *forced* military service"},
], SAGAING, .55)
story("returns", [
    {"kick": "January to July 2026", "count": 808, "pre": "+", "label": "more forced back, at least"},
    {"kick": "Fortify Rights estimate, since December 2023", "value": "4,571", "label": "people forced back from Thailand",
     "small": "Many face detention, torture and conscription"},
], KAWTHAUNG, .6)

S = [sc for _, sc in NEW]
IDX = {n: i for i, (n, _) in enumerate(NEW)}

SHORTS = [
    {"id": "short-01-still-not-free", "parts": ["nightmare", "corner", "threat"],
     "hook": "She escaped. She is *still* not free",
     "caption": "She fled Myanmar's junta to Thailand. Now she is too scared to walk to the corner of the road.",
     "hashtags": ["#Myanmar", "#Thailand", "#HumanRights", "#CDM", "#TransnationalRepression"]},
    {"id": "short-02-papers-trap", "parts": ["passport", "ci", "ninety"],
     "hook": "No passport. No papers. *No way out*",
     "caption": "Why Myanmar's political exiles in Thailand can't get legal papers: suspended passports, wanted lists and junta-run CI centres.",
     "hashtags": ["#Myanmar", "#Thailand", "#Passport", "#Refugees", "#HumanRights"]},
    {"id": "short-03-punished-by-proxy", "parts": ["threat2", "proxy"],
     "hook": "They can't reach him. So they reach his *family*",
     "caption": "When Myanmar's junta can't catch an exile in Thailand, it goes after the family back home. This is punishment by proxy.",
     "hashtags": ["#Myanmar", "#Thailand", "#HumanRights", "#TransnationalRepression", "#Family"]},
    {"id": "short-04-sent-back", "parts": ["frontline", "deport", "returns"],
     "hook": "Sent back to the *frontline*",
     "caption": "Thousands of Myanmar nationals have been forced back from Thailand, where many face conscription and torture (Fortify Rights).",
     "hashtags": ["#Myanmar", "#Thailand", "#Deportation", "#Conscription", "#HumanRights"]},
]

ep = {
    "id": "06-illegal-by-force",
    "title": "Illegal by force, not by choice",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "short_endcard_title": "Illegal by force, not by choice",
    "theme": "pop",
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
    "thumbnail": {"kicker": "Myanmar exiles · Thailand", "text": "Escaped.|Still not free", "size": 150,
                  "bg": bg(MOEI, .3, "center 40%")},
    "sources": [
        "Maung Yel Hkawng and Jesua Lynn. \"Illegal by force, not by choice.\" Analysis, Asia Democracy Chronicles (adnchronicles.org).",
        "Human Rights Watch. \"'I'll Never Feel Secure': Undocumented and Exploited Myanmar Nationals in Thailand.\" July 2025. https://www.hrw.org/report/2025/07/15/ill-never-feel-secure/undocumented-and-exploited-myanmar-nationals-in-thailand",
        "Fortify Rights. Press release on forced returns from Thailand to Myanmar, 6 August 2026 (as quoted in the article).",
        "Progressive Voice. Report on the Sagaing bridge checkpoint, 23 August (as quoted in the article).",
        "Migration figures for January–December 2025 as published in the article's infographic.",
        "Interviewees are anonymous, as in the original article. Cartoons and music: original. Map data: Natural Earth (public domain).",
    ],
    "upload": {
        "titles": [
            "Escaped Myanmar, Still Not Free: The Exiles Living in Fear in Thailand",
            "Illegal by Force, Not by Choice: Myanmar's Political Exiles in Thailand",
            "\"Even to the Corner of the Road\": How Myanmar's Junta Reaches Exiles in Thailand",
        ],
        "description": ("\"I am very scared even to go to the corner of the road.\" A teacher who fled Myanmar's junta is safe in Thailand on paper, "
                        "but she cannot get the papers.\n\n"
                        "About 4.1 million Myanmar nationals now live in Thailand. For political exiles, passports are suspended or refused, "
                        "junta-run CI centres check wanted lists, pink cards are often fake, and threats arrive by phone. Families back home are punished "
                        "in their place. And thousands have been forced back across the border, where many face conscription and torture.\n\n"
                        "Based on the analysis \"Illegal by force, not by choice\" by Maung Yel Hkawng and Jesua Lynn, published by Asia Democracy Chronicles.\n\n"
                        "Read the full article: https://adnchronicles.org\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": ("Authors: Maung Yel Hkawng, Myanmar Community Researcher, and Jesua Lynn.\n"
                   "Narration: AI voice. Music: original. Visuals: openly licensed photos and original animations. Interviewees are anonymous.\n"
                   "Have a similar experience? Share it in the comments, but don't post details that could identify you."),
        "tags": ["Myanmar", "Burma", "Thailand", "Myanmar exiles", "Myanmar activists", "CDM", "Civil Disobedience Movement",
                 "transnational repression", "Mae Sot", "Chiang Mai", "passport", "Certificate of Identity", "pink card",
                 "deportation", "forced conscription", "Fortify Rights", "Human Rights Watch", "Myanmar junta", "human rights",
                 "refugees", "Maung Yel Hkawng"],
        "hashtags": ["#Myanmar", "#Thailand", "#HumanRights", "#TransnationalRepression", "#Refugees"],
    },
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(l["en"].split()) for s in S for l in s["lines"])
print(f"{len(S)} scenes, {words} words")
