"""Episode 05: Overshadowed and Underfunded (op-ed by Maung Yel Hkawng, YCU Research Institute). Builds episode.json."""
import json
from pathlib import Path

HERE = Path(__file__).parent
C = json.loads((HERE / "images" / "credits.json").read_text())


def bg(k, dim=.45, pos=None):
    c = C[k]
    b = {"src": f"images/{k}.jpg", "credit": c["short"] + " (Wikimedia Commons)", "credit_full": c["full"], "dim": dim}
    if pos:
        b["pos"] = pos
    return b


def L(en, my, say=None):
    d = {"en": en, "my": my}
    if say:
        d["say"] = say
    return d


# Photos (Wikimedia Commons)
MAE_LA = "r1_00"        # Mae La refugee camp, 2025
UM_PIAM = "r1_02"       # Karen refugees, Um Piam camp
MAE_SOT = "r1_14"       # Mae Sot, Thai-Myanmar border town
MOEI = "r1_17"          # Moei River, Thai side looking at Myanmar
MYAWADDY = "r1_18"      # Myanmar-Thailand border, Myawaddy
BRIDGE = "r1_22"        # Thai-Myanmar Friendship Bridge
MOEI2 = "r1_23"         # Moei River at Myawaddy
CLASS = "r1_26"         # children, Ban Tractor camp (Thai/Myanmar border)
KIDS = "r1_27"          # children, Ban Tractor camp
USAID = "r1_34"         # USAID entrance sign, Washington, Feb 2025
FAMILY = "r2_10"        # Karen refugee family resettled in Colorado, 2012

# Nine camps (approximate locations, for illustration)
CAMPS = [(97.87, 19.27), (97.93, 18.86), (97.67, 17.95), (97.75, 17.67), (98.38, 17.12),
         (98.73, 16.60), (98.73, 15.95), (98.48, 15.22), (99.27, 13.55)]
DOTS = [{"name": "", "lon": lo, "lat": la, "r": 10} for lo, la in CAMPS]
HOOK_MAP = {"labels": False, "countries": False, "country_hl": {"Thailand": "teal"}, "country_opacity": .7,
            "markers": DOTS, "focus": (95.4, 12.6, 102.2, 20.8)}

S = []
IDX = {}


def add(name, scene):
    IDX[name] = len(S)
    S.append(scene)


# ------------------------------------------------------------------ cold open
add("open", {"type": "hook", "brand": False, "kicker": "Thailand–Myanmar border", "map": HOOK_MAP,
             "big": "A hospital closed *overnight*. 108,000 refugees. The world *looked away*.",
             "sub": "How the US-Iran war is deepening Myanmar's forgotten refugee crisis", "size": 96, "size_v": 80,
             "lines": [
                 L("A man falls from a roof and badly injures his head. The camp hospital that should have treated him closed the night before.",
                   "အမိုးပေါ်မှ ပြုတ်ကျပြီး ခေါင်းကို ပြင်းထန်စွာ ဒဏ်ရာရသူ တစ်ဦး။ သူ့ကို ကုသပေးရမယ့် စခန်းဆေးရုံက တစ်ညတည်းနဲ့ ပိတ်သွားခဲ့ပြီ။"),
                 L("Across nine camps on the Thai-Myanmar border, 108,000 refugees are losing their hospitals, their food, and their hope.",
                   "ထိုင်း-မြန်မာ နယ်စပ်ရှိ စခန်း ၉ ခုမှာ ဒုက္ခသည် ၁၀၈,၀၀၀ ဟာ ဆေးရုံ၊ စားနပ်ရိက္ခာနဲ့ မျှော်လင့်ချက်တွေကို ဆုံးရှုံးနေကြတယ်။",
                   say="Across nine camps on the Thai-Myanmar border, one hundred and eight thousand refugees are losing their hospitals, their food, and their hope."),
                 L("And now, a war in the Middle East is making sure almost nobody is watching.",
                   "အခု အရှေ့အလယ်ပိုင်းက စစ်ပွဲကြောင့် သူတို့ကို ကြည့်နေသူ မရှိသလောက် ဖြစ်သွားပြီ။"),
             ]})

add("title", {"type": "title", "kicker": "Op-ed · YCU Research Institute", "title": "Overshadowed and Underfunded",
              "subtitle": "How the US-Iran war is accelerating the erasure of Myanmar's political refugees in Thailand",
              "byline": "By Maung Yel Hkawng · Myanmar Community Researcher", "brand": False, "bg": bg(MAE_LA, .55),
              "lines": [L("Overshadowed and underfunded: how the US-Iran war is accelerating the erasure of Myanmar's political refugees in Thailand.",
                          "လွှမ်းမိုးခံရပြီး ရန်ပုံငွေပြတ်လပ်ခြင်း - အမေရိကန်-အီရန် စစ်ပွဲက ထိုင်းနိုင်ငံရှိ မြန်မာနိုင်ငံရေးဒုက္ခသည်များကို မေ့ပျောက်ခံရမှု ပိုမိုမြန်ဆန်စေပုံ။")]})

add("article", {"type": "shot", "wide": True, "src": "images/article.jpg", "kicker": "The research",
                "heading": "Published by YCU Research Institute",
                "caption": "An op-ed by Maung Yel Hkawng, drawing on Human Rights Watch, the UN, CFR, Refugees International and others.",
                "lines": [
                    L("This video is based on an op-ed by Maung Yel Hkawng, published by the YCU Research Institute in Bangkok.",
                      "ဤဗီဒီယိုသည် ဘန်ကောက်အခြေစိုက် YCU Research Institute မှ ထုတ်ဝေသော Maung Yel Hkawng ၏ ဆောင်းပါးကို အခြေခံထားပါသည်။"),
                    L("It draws on reporting from Human Rights Watch, the United Nations, the Council on Foreign Relations and Refugees International.",
                      "Human Rights Watch၊ ကုလသမဂ္ဂ၊ Council on Foreign Relations နှင့် Refugees International တို့၏ အစီရင်ခံစာများကို ကိုးကားထားပါသည်။"),
                ]})

add("map", {"type": "map", "kicker": "Thailand–Myanmar border", "heading": "Nine camps, 108,000 people",
            "caption": "Camp locations are approximate. Many residents fled fighting in Myanmar decades ago.",
            "countries": True, "country_hl": {"Thailand": "teal"}, "country_opacity": .55,
            "focus": (95.6, 12.8, 101.6, 20.4), "labels": ["Kayin", "Kayah", "Mon", "Tanintharyi", "Shan"],
            "markers": [dict(d, name="Mae La" if (d["lon"], d["lat"]) == (98.38, 17.12) else "") for d in DOTS],
            "legend": [{"color": "teal", "label": "Thailand"}, {"color": "gold", "label": "Refugee camps (approx.)"}],
            "lines": [
                L("Along Thailand's mountainous border with Myanmar, nine camps hold more than 108,000 refugees.",
                  "ထိုင်းနိုင်ငံ၏ တောင်တန်းထူထပ်သော မြန်မာနယ်စပ်တလျှောက် စခန်း ၉ ခုတွင် ဒုက္ခသည် ၁၀၈,၀၀၀ ကျော် နေထိုင်ကြသည်။",
                  say="Along Thailand's mountainous border with Myanmar, nine camps hold more than one hundred and eight thousand refugees."),
                L("Many fled fighting in Myanmar decades ago. Some children here have never lived anywhere else.",
                  "အများအပြားမှာ ဆယ်စုနှစ်များစွာကတည်းက မြန်မာပြည်ရှိ တိုက်ပွဲများမှ ထွက်ပြေးလာသူများ ဖြစ်ပြီး ဤနေရာမှလွဲ၍ ဘယ်မှာမှ မနေဖူးသော ကလေးများလည်း ရှိသည်။"),
                L("The largest is Mae La, home to tens of thousands of people.",
                  "အကြီးဆုံးမှာ လူသောင်းနှင့်ချီ နေထိုင်သော မယ်လ စခန်း ဖြစ်သည်။", say="The largest is May Lah, home to tens of thousands of people."),
                L("For years, these camps survived on international aid. Then, one by one, the lifelines were cut.",
                  "နှစ်ပေါင်းများစွာ ဤစခန်းများသည် နိုင်ငံတကာအကူအညီဖြင့် ရပ်တည်ခဲ့ကြသည်။ ထို့နောက် အသက်ကယ်ကြိုးများကို တစ်ချောင်းပြီးတစ်ချောင်း ဖြတ်တောက်ခံခဲ့ရသည်။"),
            ]})

# ------------------------------------------------------------------ 1. Mahn's story
add("h1", {"type": "hook", "kicker": "Part 1 · Mae La camp", "map": HOOK_MAP,
           "big": "The hospital closed *overnight*", "size": 120, "size_v": 96,
           "lines": [L("Part one: the night the hospital closed.", "အပိုင်း ၁ - ဆေးရုံပိတ်သွားသော ညတစ်ည။")]})
add("mahn", {"type": "text", "kicker": "Mae La camp", "heading": "Mahn had nowhere to go",
             "body": "He fell from a roof and suffered a serious head injury. The free camp hospital had just shut its doors.",
             "bg": bg(MAE_LA, .5), "art": {"name": "camplights"},
             "lines": [
                 L("In Mae La camp, a man named Mahn fell from a roof and suffered a serious head injury.",
                   "မယ်လစခန်းတွင် မန်း ဆိုသူ အမျိုးသားတစ်ဦး အမိုးပေါ်မှ ပြုတ်ကျပြီး ခေါင်းကို ပြင်းထန်စွာ ဒဏ်ရာရခဲ့သည်။",
                   say="In May Lah camp, a man named Mahn fell from a roof and suffered a serious head injury."),
                 L("In normal times, the camp hospital would have treated him for free.",
                   "ပုံမှန်အချိန်ဆိုလျှင် စခန်းဆေးရုံက သူ့ကို အခမဲ့ ကုသပေးမည် ဖြစ်သည်။"),
                 L("But the hospital had just shut its doors overnight. Its American funding was cut by President Trump's executive order.",
                   "သို့သော် ထိုဆေးရုံသည် တစ်ညတည်းဖြင့် တံခါးပိတ်လိုက်ရပြီ။ သမ္မတ ထရမ့်၏ အမိန့်ဖြင့် အမေရိကန်ရန်ပုံငွေ ဖြတ်တောက်ခံရ၍ ဖြစ်သည်။"),
                 L("Mahn had nowhere to go.", "မန်းအတွက် သွားစရာနေရာ မရှိတော့ပါ။"),
             ]})
add("camps", {"type": "stat", "kicker": "Not an outlier", "value": "108,000", "label": "Myanmar refugees in nine border camps",
              "detail": "Hospitals closed · food rations cut · resettlement flights cancelled", "bg": bg(UM_PIAM, .6),
              "lines": [
                  L("His story is not an outlier.", "သူ့ဇာတ်လမ်းသည် ထူးခြားသော တစ်ခုတည်းသော ဖြစ်ရပ် မဟုတ်ပါ။"),
                  L("Across nine border camps, more than 108,000 refugees have watched hospitals close, food rations disappear, and resettlement flights get cancelled, one by one.",
                    "နယ်စပ်စခန်း ၉ ခုရှိ ဒုက္ခသည် ၁၀၈,၀၀၀ ကျော်သည် ဆေးရုံများပိတ်၊ ရိက္ခာများပျောက်ကွယ်၊ နိုင်ငံသစ်သို့ ပြောင်းရွှေ့ရေး လေယာဉ်ခရီးစဉ်များ တစ်ခုပြီးတစ်ခု ဖျက်သိမ်းခံရသည်ကို ကြုံတွေ့ခဲ့ရသည်။",
                    say="Across nine border camps, more than one hundred and eight thousand refugees have watched hospitals close, food rations disappear, and resettlement flights get cancelled, one by one."),
                  L("This slow unravelling rarely gets the attention it desperately needs.",
                    "ဤဖြည်းဖြည်းချင်း ပြိုကွဲလာမှုသည် အလွန်လိုအပ်သော နိုင်ငံတကာ၏ အာရုံစိုက်မှုကို ရခဲလှသည်။"),
              ]})
add("spotlight", {"type": "text", "kicker": "February 2026", "heading": "Then the world looked away",
                  "body": "When the US and Israel struck Iran, every screen turned to the Middle East.", "art": {"name": "spotlight"},
                  "lines": [
                      L("Then, in February 2026, the United States and Israel launched military strikes against Iran.",
                        "ထို့နောက် ၂၀၂၆ ဖေဖော်ဝါရီလတွင် အမေရိကန်နှင့် အစ္စရေးတို့က အီရန်ကို စစ်ရေးအရ တိုက်ခိုက်ခဲ့ကြသည်။"),
                      L("The world's attention snapped to the Middle East. Television screens filled with missile strikes and diplomatic summits.",
                        "ကမ္ဘာ့အာရုံသည် အရှေ့အလယ်ပိုင်းသို့ ချက်ချင်း ရောက်သွားသည်။ ရုပ်မြင်သံကြားများတွင် ဒုံးကျည်တိုက်ခိုက်မှုများနှင့် သံတမန်ထိပ်သီးဆွေးနွေးပွဲများ ပြည့်နှက်နေသည်။"),
                      L("But in the border camps, a catastrophe that was already unfolding became even harder to see.",
                        "သို့သော် နယ်စပ်စခန်းများတွင်မူ ဖြစ်ပေါ်နေပြီးသော ဘေးဒုက္ခကြီးကို မြင်ရန် ပို၍ ခက်ခဲလာသည်။"),
                      L("This is a story about the world letting the lifelines of these refugees collapse, one by one, while looking somewhere else.",
                        "ဤသည်မှာ ကမ္ဘာကြီးက အခြားတစ်နေရာကို ကြည့်နေစဉ် ဤဒုက္ခသည်များ၏ အသက်ရှင်ရေး အထောက်အပံ့များကို တစ်ခုပြီးတစ်ခု ပြိုလဲခွင့်ပြုခဲ့ပုံ ဇာတ်လမ်း ဖြစ်သည်။"),
                  ]})

# ------------------------------------------------------------------ 2. The aid collapse
add("h2", {"type": "hook", "kicker": "Part 2 · The aid collapse", "map": HOOK_MAP,
           "big": "It started *before* the war", "size": 120, "size_v": 96,
           "lines": [L("Part two: the collapse started before the war.", "အပိုင်း ၂ - ပြိုလဲမှုသည် စစ်ပွဲမတိုင်မီကတည်းက စတင်ခဲ့သည်။")]})
add("usaid", {"type": "text", "kicker": "Early 2025", "heading": "USAID gutted: $14 billion → $4 billion",
              "body": "US humanitarian spending fell by more than two thirds, almost overnight.", "bg": bg(USAID, .55),
              "art": {"name": "budget"},
              "lines": [
                  L("When the Trump administration gutted USAID in early 2025, US humanitarian spending fell from fourteen billion dollars to four billion, almost overnight.",
                    "၂၀၂၅ အစောပိုင်းတွင် ထရမ့်အစိုးရက USAID ကို ဖြိုဖျက်လိုက်သောအခါ အမေရိကန်၏ လူသားချင်းစာနာမှု အသုံးစရိတ်သည် ဒေါ်လာ ၁၄ ဘီလီယံမှ ၄ ဘီလီယံသို့ ရုတ်တရက် ကျဆင်းသွားခဲ့သည်။"),
                  L("That is a cut of more than two thirds.", "သုံးပုံနှစ်ပုံကျော် လျှော့ချလိုက်ခြင်း ဖြစ်သည်။"),
              ]})
add("impacts", {"type": "points", "kicker": "In the camps", "heading": "What disappeared", "bg": bg(UM_PIAM, .55),
                "reveal": True, "reveal_at": [1, 2, 3],
                "items": ["Camp hospitals closed", "Resettlement flights cancelled",
                          "A pregnant woman crossed back into Myanmar just to give birth"],
                "lines": [
                    L("In the camps, the effects were immediate.", "စခန်းများတွင် အကျိုးဆက်များကို ချက်ချင်း ခံစားခဲ့ရသည်။"),
                    L("Camp hospitals closed.", "စခန်းဆေးရုံများ ပိတ်သွားသည်။"),
                    L("Resettlement flights to new countries were cancelled.",
                      "နိုင်ငံသစ်များသို့ ပြောင်းရွှေ့နေထိုင်ရေး လေယာဉ်ခရီးစဉ်များ ဖျက်သိမ်းခံရသည်။"),
                    L("One pregnant woman, stripped of her health coverage, crossed illegally back into Myanmar just to give birth.",
                      "ကျန်းမာရေးစောင့်ရှောက်မှု ဆုံးရှုံးသွားသော ကိုယ်ဝန်ဆောင် အမျိုးသမီးတစ်ဦးသည် ကလေးမွေးရန်အတွက်သာ မြန်မာပြည်ဘက်သို့ တရားမဝင် ပြန်ဖြတ်ကူးခဲ့ရသည်။"),
                ]})
add("resettle", {"type": "image", "kicker": "Resettlement", "caption": "The door to a new life, closed",
                 "detail": "A Karen refugee family resettled in Colorado, USA (2012).", "bg": bg(FAMILY, .25, "center 30%"),
                 "lines": [
                     L("For years, resettlement offered a way out. Thousands of Karen refugees built new lives abroad, like this family in Colorado.",
                       "နှစ်ပေါင်းများစွာ နိုင်ငံသစ်သို့ ပြောင်းရွှေ့နေထိုင်ခွင့်သည် ထွက်ပေါက်တစ်ခု ဖြစ်ခဲ့သည်။ ကရင်ဒုက္ခသည် ထောင်ပေါင်းများစွာသည် ကော်လိုရာဒိုရှိ ဤမိသားစုကဲ့သို့ နိုင်ငံရပ်ခြားတွင် ဘဝသစ် တည်ဆောက်ခဲ့ကြသည်။"),
                     L("In 2025, that door closed too.", "၂၀၂၅ တွင် ထိုတံခါးလည်း ပိတ်သွားခဲ့သည်။"),
                 ]})
add("food", {"type": "stat", "kicker": "A month's food for one adult", "value": "฿77", "label": "about $2.30, for a whole month",
             "detail": "From 31 July 2025, food aid was suspended for over 80% of camp families (HRW, 2025)", "bg": bg(KIDS, .7),
             "lines": [
                 L("By July thirty-first, 2025, The Border Consortium and the International Rescue Committee had suspended food aid for over eighty percent of camp families.",
                   "၂၀၂၅ ဇူလိုင် ၃၁ ရက်နေ့တွင် The Border Consortium နှင့် International Rescue Committee တို့က စခန်းမိသားစု ၈၀ ရာခိုင်နှုန်းကျော်အတွက် စားနပ်ရိက္ခာအကူအညီကို ရပ်ဆိုင်းခဲ့ကြသည်။"),
                 L("Even before that, the monthly food allowance for one adult had been slashed to seventy-seven baht. About two dollars thirty.",
                   "ထိုမတိုင်မီကပင် လူကြီးတစ်ဦးအတွက် လစဉ်စားနပ်ရိက္ခာငွေကို ဘတ် ၇၇ (ဒေါ်လာ ၂.၃၀ ခန့်) အထိ လျှော့ချထားပြီး ဖြစ်သည်။"),
                 L("For a whole month.", "တစ်လလုံးအတွက် ဖြစ်သည်။"),
             ]})
add("quote", {"type": "quote", "text": "The cash decreased and prices went up. You can't buy anything with that.",
              "who": "A camp refugee, to Human Rights Watch (2025)", "bg": bg(MYAWADDY, .65),
              "lines": [
                  L("One refugee told Human Rights Watch:", "ဒုက္ခသည်တစ်ဦးက Human Rights Watch ကို ပြောခဲ့သည် -"),
                  L("\"The cash decreased and prices went up. You can't buy anything with that.\"",
                    "\"ငွေက လျော့သွားတယ်၊ ဈေးတွေက တက်လာတယ်။ အဲဒီငွေနဲ့ ဘာမှ ဝယ်လို့မရဘူး။\""),
              ]})

# ------------------------------------------------------------------ 3. The war effect
add("h3", {"type": "hook", "kicker": "Part 3 · The war effect", "map": HOOK_MAP,
           "big": "Then the *Iran war* made it worse", "size": 112, "size_v": 92,
           "lines": [L("Part three: how the Iran war made everything worse.", "အပိုင်း ၃ - အီရန်စစ်ပွဲက အရာအားလုံးကို ပိုဆိုးစေခဲ့ပုံ။")]})
add("timeline", {"type": "timeline", "kicker": "How it unravelled", "heading": "Eighteen months, one lifeline at a time",
                 "reveal": True, "reveal_at": [1, 2, 3, 4],
                 "items": [{"date": "Early 2025", "text": "USAID gutted, camp hospitals close"},
                           {"date": "Jul 2025", "text": "Food aid stops for over 80% of families"},
                           {"date": "Jan 2026", "text": "Thailand lets some refugees work, to fill a labour shortage"},
                           {"date": "Feb 2026", "text": "US and Israel strike Iran; attention moves on"}],
                 "lines": [
                     L("Let's put the timeline together.", "အချိန်ဇယားကို စုစည်းကြည့်ကြရအောင်။"),
                     L("Early 2025: USAID is gutted, and camp hospitals close.",
                       "၂၀၂၅ အစောပိုင်း - USAID ကို ဖြိုဖျက်လိုက်ပြီး စခန်းဆေးရုံများ ပိတ်သွားသည်။",
                       say="Early twenty twenty-five: USAID is gutted, and camp hospitals close."),
                     L("July 2025: food aid stops for most camp families.", "၂၀၂၅ ဇူလိုင် - စခန်းမိသားစု အများစုအတွက် စားနပ်ရိက္ခာအကူအညီ ရပ်သွားသည်။",
                       say="July twenty twenty-five: food aid stops for most camp families."),
                     L("By January 2026, Thailand lets some refugees work, because it needs the workers.",
                       "၂၀၂၆ ဇန်နဝါရီတွင် ထိုင်းနိုင်ငံက အလုပ်သမားလိုအပ်၍ ဒုက္ခသည်အချို့ကို အလုပ်လုပ်ခွင့် ပြုသည်။",
                       say="By January twenty twenty-six, Thailand lets some refugees work, because it needs the workers."),
                     L("And in February 2026, the US and Israel strike Iran, and the world's attention moves on.",
                       "၂၀၂၆ ဖေဖော်ဝါရီတွင် အမေရိကန်နှင့် အစ္စရေးတို့က အီရန်ကို တိုက်ခိုက်ပြီး ကမ္ဘာ့အာရုံသည် အခြားဆီသို့ ရွေ့သွားသည်။",
                       say="And in February twenty twenty-six, the US and Israel strike Iran, and the world's attention moves on."),
                 ]})
add("oil", {"type": "flow", "kicker": "Specific and measurable", "heading": "Three ways the war deepened the damage",
            "art": {"name": "oil"}, "reveal": True, "reveal_at": [1, 2, 3],
            "items": [{"title": "Oil prices up", "text": "Delivering aid costs more"},
                      {"title": "Shipping delays", "text": "Aid supply chains across Asia slow down"},
                      {"title": "Budgets frozen", "text": "Restoring aid becomes politically harder"}],
            "lines": [
                L("About a year later, the US-Iran war arrived, and the damage sped up in ways that are specific and measurable.",
                  "တစ်နှစ်ခန့်အကြာတွင် အမေရိကန်-အီရန် စစ်ပွဲ ရောက်လာပြီး ပျက်စီးမှုကို တိကျစွာ တိုင်းတာနိုင်သော နည်းလမ်းများဖြင့် ပိုမိုမြန်ဆန်စေခဲ့သည်။"),
                L("First, higher oil prices raised the cost of delivering whatever aid remains.",
                  "ပထမ - ရေနံဈေး မြင့်တက်လာခြင်းကြောင့် ကျန်ရှိနေသေးသော အကူအညီများကို ပို့ဆောင်ရန် ကုန်ကျစရိတ် မြင့်တက်လာသည်။"),
                L("Second, shipping delays are slowing humanitarian supply chains across Asia.",
                  "ဒုတိယ - သင်္ဘောပို့ဆောင်ရေး နှောင့်နှေးမှုများကြောင့် အာရှတစ်ခွင်ရှိ လူသားချင်းစာနာမှု ထောက်ပံ့ရေးကွင်းဆက်များ နှေးကွေးလာသည်။"),
                L("And third, the war has made it politically harder to bring aid budgets back.",
                  "တတိယ - စစ်ပွဲကြောင့် အကူအညီဘတ်ဂျက်များ ပြန်လည်ရရှိရန် နိုင်ငံရေးအရ ပိုခက်ခဲလာသည်။"),
            ]})
add("money", {"type": "stat", "kicker": "Where the money went", "value": "$37 billion",
              "label": "spent by the US in the first months of the Iran war",
              "detail": "…while billions in State Department humanitarian funds sit unspent (CFR, 2026)",
              "lines": [
                  L("The United States has spent an estimated thirty-seven billion dollars in the first months of the Iran war.",
                    "အီရန်စစ်ပွဲ၏ ပထမလများအတွင်း အမေရိကန်သည် ဒေါ်လာ ဘီလီယံ ၃၇ ခန့် သုံးစွဲခဲ့သည်ဟု ခန့်မှန်းရသည်။"),
                  L("Meanwhile, billions in State Department humanitarian funds sit unspent and unallocated.",
                    "တစ်ချိန်တည်းမှာပင် နိုင်ငံခြားရေးဌာန၏ လူသားချင်းစာနာမှု ရန်ပုံငွေ ဘီလီယံနှင့်ချီ မသုံးစွဲရသေး၊ ခွဲဝေမပေးရသေးဘဲ ကျန်နေသည်။"),
                  L("And European donors, already cutting their own aid, now point to a louder emergency as a reason to stay the course.",
                    "မိမိတို့အကူအညီကို လျှော့ချနေပြီဖြစ်သော ဥရောပအလှူရှင်များကလည်း ပိုမိုဆူညံသော အရေးပေါ်အခြေအနေကို အကြောင်းပြကာ လက်ရှိလမ်းကြောင်းအတိုင်း ဆက်သွားနေကြသည်။"),
              ]})
add("window", {"type": "text", "kicker": "The real damage", "heading": "Not stolen attention, but a closing window",
               "body": "The war did not create this crisis. It is shutting down the chance to reverse it.", "bg": bg(MOEI2, .55),
               "lines": [
                   L("This is not to say the Iran war simply stole attention from Myanmar's refugees. It is one of the most consequential events of the decade in its own right.",
                     "အီရန်စစ်ပွဲက မြန်မာဒုက္ခသည်များထံမှ အာရုံစိုက်မှုကို ခိုးယူသွားသည်ဟု ဆိုလိုခြင်း မဟုတ်ပါ။ ၎င်းကိုယ်တိုင်က ဤဆယ်စုနှစ်၏ အကျိုးသက်ရောက်မှု အကြီးမားဆုံး ဖြစ်ရပ်များထဲမှ တစ်ခု ဖြစ်သည်။"),
                   L("What it really did was crush the remaining chances of restoring the support these refugees desperately need.",
                     "၎င်းက အမှန်တကယ် လုပ်ခဲ့သည်မှာ ဤဒုက္ခသည်များ အလွန်လိုအပ်နေသော ထောက်ပံ့မှုများကို ပြန်လည်ရရှိနိုင်မည့် ကျန်ရှိနေသော အခွင့်အလမ်းများကို ချေမှုန်းလိုက်ခြင်း ဖြစ်သည်။"),
               ]})
add("already", {"type": "points", "kicker": "The counter-argument", "heading": "Wasn't it already a crisis? Yes. But…",
                "bg": bg(MOEI, .55), "reveal": True, "reveal_at": [1, 3, 4],
                "items": ["Without the war: still no food, no doctors", "Advocacy could still pressure donors",
                          "Exiled journalists could keep the story alive"],
                "lines": [
                    L("Some will argue these refugees would be in serious trouble even without the Iran war. And that is true.",
                      "အီရန်စစ်ပွဲ မရှိလျှင်တောင် ဤဒုက္ခသည်များ ဒုက္ခကြီးကြီး ရောက်နေမည်ဟု အချို့က ငြင်းကြလိမ့်မည်။ ထိုအချက်မှာ မှန်ပါသည်။"),
                    L("The USAID collapse alone had already ended food aid, closed hospitals, and shut the resettlement program.",
                      "USAID ပြိုလဲမှု တစ်ခုတည်းကပင် စားနပ်ရိက္ခာအကူအညီကို ရပ်စေ၊ ဆေးရုံများကို ပိတ်စေ၊ ပြောင်းရွှေ့နေထိုင်ရေး အစီအစဉ်ကို ရပ်ဆိုင်းစေခဲ့ပြီ။"),
                    L("But without the war, the chance of reversing some of that damage was still alive.",
                      "သို့သော် စစ်ပွဲသာ မရှိခဲ့လျှင် ထိုပျက်စီးမှုအချို့ကို ပြန်လည်ပြုပြင်နိုင်မည့် အခွင့်အလမ်း ရှိနေသေးသည်။"),
                    L("Advocacy could have pressured donors.", "ထောက်ခံအားပေးမှုများက အလှူရှင်များကို ဖိအားပေးနိုင်ခဲ့သည်။"),
                    L("And journalists in Chiang Mai, already losing their own funding, could have kept the story moving.",
                      "ကိုယ်ပိုင်ရန်ပုံငွေ ဆုံးရှုံးနေကြပြီဖြစ်သော ချင်းမိုင်ရှိ သတင်းထောက်များကလည်း ဤဇာတ်လမ်းကို ဆက်လက် ဖော်ပြနိုင်ခဲ့မည် ဖြစ်သည်။"),
                ]})

# ------------------------------------------------------------------ 4. Trapped
add("h4", {"type": "hook", "kicker": "Part 4 · Trapped", "map": HOOK_MAP,
           "big": "*Nowhere* to go", "size": 140, "size_v": 110,
           "lines": [L("Part four: trapped, with nowhere to go.", "အပိုင်း ၄ - သွားစရာနေရာမရှိဘဲ ပိတ်မိနေခြင်း။")]})
add("nolegal", {"type": "text", "kicker": "In Thailand", "heading": "Not refugees in the eyes of the law",
                "body": "Thailand does not recognise them under the 1951 Refugee Convention. It classifies them as illegal migrants.",
                "bg": bg(BRIDGE, .55),
                "lines": [
                    L("In Thailand, they are not recognised as legal refugees under the 1951 Refugee Convention.",
                      "ထိုင်းနိုင်ငံတွင် ၎င်းတို့ကို ၁၉၅၁ ဒုက္ခသည်ဆိုင်ရာ ကွန်ဗင်းရှင်းအရ တရားဝင် ဒုက္ခသည်များအဖြစ် အသိအမှတ်မပြုပါ။",
                      say="In Thailand, they are not recognised as legal refugees under the nineteen fifty-one Refugee Convention."),
                    L("Instead, they are classified as illegal migrants.", "ယင်းအစား တရားမဝင် ရွှေ့ပြောင်းနေထိုင်သူများအဖြစ် သတ်မှတ်ထားသည်။"),
                ]})
add("noreturn", {"type": "stat", "kicker": "Since the 2021 coup", "value": "6,231+",
                 "label": "civilians killed by Myanmar's military",
                 "detail": "The military still bombs civilian areas (UN Human Rights Office, 2025)",
                 "lines": [
                     L("But they cannot go home either.", "သို့သော် ၎င်းတို့ အိမ်ပြန်လည်း မပြန်နိုင်ပါ။"),
                     L("Since the 2021 coup, Myanmar's military has killed at least 6,231 civilians, and it still bombs civilian areas.",
                       "၂၀၂၁ အာဏာသိမ်းမှုနောက်ပိုင်း မြန်မာစစ်တပ်သည် အရပ်သား အနည်းဆုံး ၆,၂၃၁ ဦးကို သတ်ဖြတ်ခဲ့ပြီး အရပ်သားနေထိုင်ရာ ဒေသများကို ယခုထိ ဗုံးကြဲနေဆဲ ဖြစ်သည်။",
                       say="Since the twenty twenty-one coup, Myanmar's military has killed at least six thousand, two hundred and thirty-one civilians, and it still bombs civilian areas."),
                 ]})
add("card", {"type": "quote", "text": "Having the card means we can't go anywhere, we can't apply for jobs, we can't study.",
             "who": "A teacher, 17 years in Mae La camp (HRW, 2025)", "art": {"name": "refcard"},
             "lines": [
                 L("Many have carried UN refugee cards for years, even decades. But those cards open no doors in Thailand.",
                   "အများအပြားသည် ကုလသမဂ္ဂ ဒုက္ခသည်ကတ်များကို နှစ်ပေါင်းများစွာ၊ ဆယ်စုနှစ်ချီ၍ပင် ကိုင်ဆောင်ထားကြသည်။ သို့သော် ထိုကတ်များသည် ထိုင်းနိုင်ငံတွင် မည်သည့်တံခါးကိုမျှ မဖွင့်ပေးနိုင်ပါ။"),
                 L("A teacher who has spent seventeen years in Mae La camp said:",
                   "မယ်လစခန်းတွင် ၁၇ နှစ်ကြာ နေထိုင်ခဲ့သော ဆရာတစ်ဦးက ပြောခဲ့သည် -",
                   say="A teacher who has spent seventeen years in May Lah camp said:"),
                 L("\"Having the card means we can't go anywhere, we can't apply for jobs, we can't study.\"",
                   "\"ကတ်ရှိတယ်ဆိုတာ ဘယ်မှသွားလို့မရ၊ အလုပ်လျှောက်လို့မရ၊ ကျောင်းတက်လို့မရတာပဲ။\""),
             ]})
add("work", {"type": "text", "kicker": "2026 · A new policy", "heading": "Allowed to work, but for whose benefit?",
             "body": "Thailand now lets some camp refugees work legally, because of a domestic labour shortage (Devex, 2026).",
             "bg": bg(MAE_SOT, .55),
             "lines": [
                 L("Thailand recently allowed some camp refugees to work legally for the first time.",
                   "ထိုင်းနိုင်ငံက မကြာသေးမီက စခန်းဒုက္ခသည် အချို့ကို ပထမဆုံးအကြိမ် တရားဝင် အလုပ်လုပ်ခွင့် ပြုခဲ့သည်။"),
                 L("But only because a domestic labour shortage left the government no other choice.",
                   "သို့သော် ပြည်တွင်း အလုပ်သမားရှားပါးမှုကြောင့် အစိုးရအတွက် အခြားရွေးချယ်စရာ မရှိတော့၍သာ ဖြစ်သည်။"),
                 L("It should be watched closely. But it is a labour policy, not a protection policy that puts refugees and their needs at the centre.",
                   "ဤမူဝါဒကို အနီးကပ် စောင့်ကြည့်သင့်သည်။ သို့သော် ၎င်းသည် ဒုက္ခသည်များနှင့် ၎င်းတို့၏ လိုအပ်ချက်များကို ဗဟိုပြုသော ကာကွယ်ရေးမူဝါဒ မဟုတ်ဘဲ အလုပ်သမားမူဝါဒ တစ်ခုသာ ဖြစ်သည်။"),
             ]})

# ------------------------------------------------------------------ 5. What can be done
add("h5", {"type": "hook", "kicker": "Part 5 · What can be done", "map": HOOK_MAP,
           "big": "There is still *time*", "size": 130, "size_v": 104,
           "lines": [L("Part five: there is still time to act.", "အပိုင်း ၅ - လုပ်ဆောင်ရန် အချိန်ရှိသေးသည်။")]})
add("recs", {"type": "points", "kicker": "Recommendations", "heading": "None of this needs the war to end first",
             "bg": bg(CLASS, .6), "reveal": True, "reveal_at": [0, 1, 2],
             "items": ["Donors: restore funding to border programs now",
                       "Treat the camps as a long-term commitment, not a lower priority",
                       "Thailand: expand work permits to reach the most vulnerable"],
             "lines": [
                 L("Donor governments can restore funding to border programs without waiting for the Iran war to end.",
                   "အလှူရှင်အစိုးရများသည် အီရန်စစ်ပွဲ ပြီးဆုံးရန် မစောင့်ဘဲ နယ်စပ်အစီအစဉ်များအတွက် ရန်ပုံငွေကို ပြန်လည်ပေးနိုင်သည်။"),
                 L("They can treat Myanmar's camps not as a lower-priority emergency, but as a long-running commitment that began long before this crisis.",
                   "မြန်မာစခန်းများကို ဦးစားပေးမှုနိမ့်သော အရေးပေါ်အခြေအနေအဖြစ် မဟုတ်ဘဲ ယခုအကျပ်အတည်း မတိုင်မီကတည်းက ရှိခဲ့သော ရေရှည်ကတိကဝတ်တစ်ခုအဖြစ် သဘောထားနိုင်သည်။"),
                 L("Thailand can expand its work permit policy for camp refugees, and make sure it reaches the most vulnerable.",
                   "ထိုင်းနိုင်ငံသည် စခန်းဒုက္ခသည်များအတွက် အလုပ်လုပ်ခွင့်မူဝါဒကို တိုးချဲ့ပြီး အားအနည်းဆုံးသူများထံ ရောက်ရှိစေရန် လုပ်ဆောင်နိုင်သည်။"),
                 L("None of this requires solving the Iran war first.", "ဤအရာများအနက် မည်သည့်အရာမျှ အီရန်စစ်ပွဲကို ဦးစွာ ဖြေရှင်းရန် မလိုအပ်ပါ။"),
             ]})
add("end", {"type": "text", "kicker": "Conclusion", "heading": "108,000 people are still there",
            "body": "The war did not create this catastrophe. But it made sure fewer people are watching.",
            "bg": bg(MAE_LA, .55), "art": {"name": "camplights"},
            "lines": [
                L("Mahn fell from a roof, and there was no hospital to treat him.", "မန်းသည် အမိုးပေါ်မှ ပြုတ်ကျခဲ့ပြီး သူ့ကို ကုသပေးမည့် ဆေးရုံ မရှိခဲ့ပါ။"),
                L("That was already true before a single missile was fired at Iran.",
                  "ထိုအရာမှာ အီရန်ကို ဒုံးကျည်တစ်စင်းမှ မပစ်ခင်ကတည်းက မှန်ကန်ခဲ့ပြီး ဖြစ်သည်။"),
                L("The war did not create this catastrophe. But it has made sure that fewer people are watching, fewer budgets are available, and fewer political conversations are possible.",
                  "စစ်ပွဲက ဤဘေးဒုက္ခကို ဖန်တီးခဲ့ခြင်း မဟုတ်ပါ။ သို့သော် ကြည့်ရှုသူ ပိုနည်းလာစေရန်၊ ဘတ်ဂျက် ပိုနည်းလာစေရန်နှင့် နိုင်ငံရေးဆွေးနွေးမှုများ ပိုနည်းလာစေရန် သေချာစေခဲ့သည်။"),
                L("There are still 108,000 people in those camps. It is not too late to make different choices.",
                  "ထိုစခန်းများတွင် လူ ၁၀၈,၀၀၀ ရှိနေဆဲ ဖြစ်သည်။ ကွဲပြားသော ရွေးချယ်မှုများ ပြုလုပ်ရန် နောက်မကျသေးပါ။",
                  say="There are still one hundred and eight thousand people in those camps. It is not too late to make different choices."),
            ]})

# ------------------------------------------------------------------ storybook re-cut (sad, sympathetic style)
# The narration above stays the same; scenes are regrouped into cartoons, real headlines and softened photos.
CAMP_FAMILY, AID_SACKS, MAE_LA_HILL, UM_PIAM_FENCE = "r3_01", "r3_00", "r3_02", "r3_03"
UM_PIAM_HILL, UM_PIAM_VIEW, DWELLING = "r3_05", "r3_07", "r3_09"
OLD = {n: S[i] for n, i in IDX.items()}


def take(n, **kw):
    d = dict(OLD[n])
    d.update(kw)
    return d


def ls(n, a=0, b=None):
    return OLD[n]["lines"][a:b]


def cart(name, kicker, heading, lines):
    return {"type": "cartoon", "cartoon": name, "kicker": kicker, "heading": heading, "lines": lines}


def chap(num, title, line, k):
    return {"type": "chapter", "number": str(num), "title": title, "bg": bg(k, .72), "lines": [line]}


WAR_HEADLINES = [  # real headlines, 28 February 2026 (text only, no logos)
    {"outlet": "AP News", "date": "Feb 28, 2026", "text": "What to know about the new US-Israel attacks on Iran"},
    {"outlet": "Christian Science Monitor", "date": "Feb 28, 2026", "text": "Israel and US launch strikes on Iran, pushing Middle East into new conflict"},
    {"outlet": "Semafor", "date": "Feb 28, 2026", "text": "US, Israel launch strikes on Iran as nuclear talks falter"},
    {"outlet": "The Jakarta Post", "date": "Feb 28, 2026", "text": "US and Israel launch strikes against Iran"},
    {"outlet": "Al Jazeera", "date": "Feb 28, 2026", "text": "US, Israel bomb Iran: A timeline of talks and threats leading up to attacks"},
]
REFUGEE_HEADLINES = [
    {"outlet": "Global Voices", "date": "Feb 4, 2025", "text": "Refugee hospitals on the Thai-Myanmar border affected by US aid freeze"},
    {"outlet": "Radio Free Asia", "date": "May 7, 2025", "text": "Myanmar's ethnic Karen face food shortages amid aid cuts to camps on Thai border"},
    {"outlet": "Human Rights Watch", "date": "Aug 11, 2025", "text": "Thailand: Aid Cuts Put Myanmar Refugees at Grave Risk"},
]

NEW = [
    ("open", take("open", plain=True, bg=bg(CAMP_FAMILY, .66, "70% center"), kicker="Mae La refugee camp, Thailand",
                  big="A hospital closed *overnight*. 108,000 refugees, *forgotten*.",
                  sub="Myanmar's refugees in Thailand, and the war that made the world look away", size=96, size_v=78)),
    ("title", take("title", bg=bg(MAE_LA_HILL, .55))),
    ("article", OLD["article"]),
    ("map", OLD["map"]),
    ("h1", chap(1, "The night the hospital closed", ls("h1")[0], UM_PIAM_HILL)),
    ("roof", cart("roof", "Mae La camp", "Mahn fell from a roof", ls("mahn", 0, 2))),
    ("closed", cart("closed", "That same night", "The hospital had shut its doors", ls("mahn", 2, 4))),
    ("camps", take("camps", bg=bg(UM_PIAM_VIEW, .6))),
    ("headlines", {"type": "headlines", "note": "February 2026: the world looks away", "items": WAR_HEADLINES,
                   "buried": {"outlet": "Human Rights Watch", "date": "Aug 11, 2025",
                              "text": "Thailand: Aid Cuts Put Myanmar Refugees at Grave Risk"},
                   "lines": ls("spotlight", 0, 2)}),
    ("tvwall", cart("tvwall", "Every screen, every phone", "…but not the camps", ls("spotlight", 2, 4))),
    ("h2", chap(2, "The lifelines were cut", ls("h2")[0], DWELLING)),
    ("usaid", OLD["usaid"]),
    ("balloons", dict(cart("balloons", "In the camps", "Hospitals. Food. Flights.", ls("impacts", 0, 3)), cap="tr")),
    ("river", cart("river", "No health care left", "She crossed back to give birth",
                   ls("impacts", 3) + [L("Back across the border, to the country she had fled.",
                                         "သူမ ထွက်ပြေးလာခဲ့သော နိုင်ငံဆီသို့ နယ်စပ်ကို ပြန်ဖြတ်ခဲ့ရသည်။")])),
    ("resettle", OLD["resettle"]),
    ("warnings", {"type": "headlines", "note": "The warnings were there", "items": REFUGEE_HEADLINES,
                  "lines": [L("Reporters and rights groups warned what these cuts would mean.",
                              "သတင်းထောက်များနှင့် လူ့အခွင့်အရေးအဖွဲ့များက ဤဖြတ်တောက်မှုများ၏ အကျိုးဆက်ကို သတိပေးခဲ့ကြသည်။"),
                            L("But their stories were small, and they were quickly forgotten.",
                              "သို့သော် ထိုသတင်းများမှာ သေးငယ်ပြီး မကြာမီ မေ့ပျောက်ခံခဲ့ရသည်။")]}),
    ("food", take("food", bg=bg(AID_SACKS, .62))),
    ("bowl", cart("bowl", "Human Rights Watch, 2025", "“You can't buy anything with that.”", ls("quote"))),
    ("h3", chap(3, "Then came the war", ls("h3")[0], MOEI2)),
    ("timeline", OLD["timeline"]),
    ("oil", OLD["oil"]),
    ("money", OLD["money"]),
    ("window", take("window", bg=bg(UM_PIAM_FENCE, .6))),
    ("already", OLD["already"]),
    ("h4", chap(4, "Nowhere to go", ls("h4")[0], BRIDGE)),
    ("nolegal", OLD["nolegal"]),
    ("noreturn", OLD["noreturn"]),
    ("card", OLD["card"]),
    ("work", cart("work", "2026 · A new policy", "Allowed to work, but who is left behind?", ls("work"))),
    ("h5", chap(5, "There is still time", ls("h5")[0], CLASS)),
    ("recs", take("recs", bg=bg(KIDS, .62))),
    ("end", dict(cart("hope", "Conclusion", "108,000 people are still there", ls("end")), cap="none")),
]
S = [sc for _, sc in NEW]
IDX = {n: i for i, (n, _) in enumerate(NEW)}

SHORTS = [
    {"id": "short-01-hospital-closed", "parts": ["roof", "closed", "camps", "usaid", "balloons", "bowl"],
     "hook": "The hospital closed *overnight*",
     "caption": "A man falls from a roof in Mae La camp. The hospital that would have treated him closed the night before. 108,000 Myanmar refugees in Thailand are losing everything.",
     "hashtags": ["#Myanmar", "#Refugees", "#Thailand", "#MaeLa", "#USAID"]},
    {"id": "short-02-world-looked-away", "parts": ["headlines", "tvwall", "card", "end"],
     "hook": "The world *looked away*",
     "caption": "When the US-Iran war began, every screen turned to the Middle East. 108,000 Myanmar refugees in Thailand were forgotten.",
     "hashtags": ["#Myanmar", "#Refugees", "#Iran", "#Thailand", "#HumanRights"]},
]

ep = {
    "id": "05-overshadowed-refugees",
    "title": "Overshadowed and Underfunded",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "short_endcard_title": "Overshadowed and Underfunded",
    "theme": "sorrow",
    "music": {"style": "sorrow", "level_lufs": -25},
    "subtitle_scale": 1.15,
    "subtitle_my_scale": 1.33,
    "subtitle_v_margins": [560, 330],
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 0.88,
                 "gap_scale": 1.15, "lead": 0.3,
                 "fx": "highpass=f=70,lowpass=f=7600,equalizer=f=200:t=q:w=1:g=2,aecho=0.8:0.5:40|75:0.12|0.07"},
    "people": {},
    "scenes": S,
    "shorts": [{"id": s["id"], "hook": s["hook"], "scenes": [IDX[p] for p in s["parts"]], "caption": s["caption"],
                "hashtags": s["hashtags"]} for s in SHORTS],
    "thumbnail": {"kicker": "Myanmar refugees · Thailand", "text": "108,000|forgotten", "size": 170, "bg": bg(CAMP_FAMILY, .3, "center 30%")},
    "sources": [
        "Maung Yel Hkawng. \"Overshadowed and underfunded: How the US-Iran War is Accelerating the Erasure of Myanmar Political Refugees in Thailand.\" Op-ed, YCU Research Institute (YRI), Bangkok. https://yri-mm.org/overshadowed-and-underfunded-how-the-us-iran-war-is-accelerating-the-erasure-of-myanmar-political-refugees-in-thailand/",
        "Alternatives Humanitaires. \"Aid Interrupted: What Myanmar's Crisis Reveals about Humanitarian System's Fragility.\" 13 Nov 2025.",
        "ASEAN Parliamentarians for Human Rights (APHR). \"Funding Cuts Endanger Thai-Myanmar Refugee Camps.\" 21 Jul 2025.",
        "Devex. \"As Aid Dries Up, Thailand Now Lets Refugees Work Legally.\" 9 Jan 2026.",
        "Human Rights Watch. \"Thailand: Aid Cuts Put Myanmar Refugees at Grave Risk.\" 11 Aug 2025.",
        "Michigan Journal of International Law. \"Disregarding Non-Refoulement: Thailand's International Law Violations Against Refugees and Asylum Seekers.\" 8 Apr 2024.",
        "Nieman Reports, Harvard University. \"Myanmar's Independent Media Innovates to Survive.\" 23 Mar 2026.",
        "OHCHR. \"Myanmar: Four Years On, Coup Leaders Ramp Up Violations to Unprecedented Levels, UN Finds.\" 31 Jan 2025.",
        "Refugees International. \"Humanitarian and Displacement Implications of the U.S./Israel-Iran War.\" 20 Mar 2026.",
        "Vigersky, Sam. \"The Iran War's Forgotten Front: Global Food Insecurity and the Limits of U.S. Aid.\" Council on Foreign Relations, 12 May 2026.",
        "Headlines shown on screen (text only): AP News, Christian Science Monitor, Semafor, The Jakarta Post, Al Jazeera (28 Feb 2026); Global Voices (4 Feb 2025), Radio Free Asia (7 May 2025), Human Rights Watch (11 Aug 2025).",
        "Map data: Natural Earth (public domain). Camp locations approximate. Cartoons and music: original.",
    ],
    "upload": {
        "titles": [
            "108,000 Refugees the World Forgot: How the Iran War Hit Myanmar's Border Camps",
            "Overshadowed and Underfunded: Myanmar Refugees in Thailand After USAID and the Iran War",
            "The Hospital Closed Overnight: Inside the Collapse of Myanmar's Refugee Camps in Thailand",
        ],
        "description": ("A man falls from a roof in Mae La refugee camp. The hospital that would have treated him for free closed the night before.\n\n"
                        "Across nine camps on the Thailand-Myanmar border, more than 108,000 Myanmar refugees have lost hospitals, food rations "
                        "and resettlement after USAID was gutted in 2025. Then the US-Iran war arrived: higher oil prices, shipping delays, "
                        "$37 billion in war spending, and a world looking elsewhere.\n\n"
                        "Based on the op-ed \"Overshadowed and underfunded\" by Maung Yel Hkawng, published by the YCU Research Institute (YRI), "
                        "drawing on Human Rights Watch, the UN, the Council on Foreign Relations, Refugees International and others.\n\n"
                        "Read the full article: https://yri-mm.org/overshadowed-and-underfunded-how-the-us-iran-war-is-accelerating-the-erasure-of-myanmar-political-refugees-in-thailand/\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": ("Author and narration script: Maung Yel Hkawng, Myanmar Community Researcher.\n"
                   "Narration: AI voice. Music: original. Visuals: openly licensed photos and original animations.\n"
                   "Have a similar experience? Share it in the comments, but don't post details that could identify you."),
        "tags": ["Myanmar", "Burma", "Myanmar refugees", "Thailand", "Mae La", "Mae La camp", "refugee camp", "Karen refugees",
                 "Thai Myanmar border", "USAID", "USAID cuts", "foreign aid cuts", "Iran war", "US Iran war", "humanitarian aid",
                 "Human Rights Watch", "The Border Consortium", "refugees", "Myanmar civil war", "human rights", "Maung Yel Hkawng"],
        "hashtags": ["#Myanmar", "#Refugees", "#Thailand", "#USAID", "#HumanRights"],
    },
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(l["en"].split()) for s in S for l in s["lines"])
print(f"{len(S)} scenes, {words} words")
