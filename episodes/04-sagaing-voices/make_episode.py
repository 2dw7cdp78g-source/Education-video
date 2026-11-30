"""Episode 04: The Voice of the People in Sagaing (F2Y research, 2024). Builds episode.json."""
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


def book_bg(name, dim=.35):
    return {"src": f"images/{name}.jpg", "credit": "F2Y Program report illustration", "dim": dim}


def L(en, my, say=None):
    d = {"en": en, "my": my}
    if say:
        d["say"] = say
    return d


SAG = {"Sagaing": "red"}
FOCUS = (93.0, 21.4, 97.8, 27.2)
TOWNS = [
    {"name": "Monywa", "lon": 95.13, "lat": 22.11, "dx": -1},
    {"name": "Shwebo", "lon": 95.70, "lat": 22.57},
    {"name": "Ye-U", "lon": 95.43, "lat": 22.76, "dx": -1},
    {"name": "Kale", "lon": 94.06, "lat": 23.19, "dx": -1},
    {"name": "Kanbalu", "lon": 95.52, "lat": 23.20},
    {"name": "Katha", "lon": 96.33, "lat": 24.18},
    {"name": "Myinmu", "lon": 95.58, "lat": 21.93},
]

S = []          # scenes
IDX = {}        # name -> index, for shorts


def add(name, scene):
    IDX[name] = len(S)
    S.append(scene)


# ------------------------------------------------------------------ cold open (hook in the first 3 seconds)
add("open", {"type": "hook", "brand": False, "kicker": "Sagaing Region, Myanmar",
             "big": "\"Who do we fear more: the *military*… or our *own side*?\"",
             "sub": "20 people living in Myanmar's resistance heartland speak out", "size": 104, "size_v": 84,
             "lines": [
                 L("Who should we fear more: the military, or the people who are supposed to protect us?",
                   "စစ်အာဏာရှင်ကို ကြောက်ရမှာလား၊ ကာကွယ်ပေးရမယ့်သူတွေကို ကြောက်ရမှာလား။"),
                 L("A villager in Sagaing told our researchers: \"We have to fear both sides.\"",
                   "စစ်ကိုင်းမှ ရွာသားတစ်ဦးက ပြောခဲ့တယ် - \"ကျမတို့က နှစ်ဖက်လုံးကို ကြောက်ရတယ်။\""),
                 L("This is what life is really like inside Myanmar's resistance heartland.",
                   "ဒါဟာ မြန်မာ့တော်လှန်ရေး ဗဟိုချက်မ စစ်ကိုင်းဒေသထဲက တကယ့်ဘဝ ဖြစ်ပါတယ်။"),
             ]})

add("title", {"type": "title", "kicker": "F2Y Research · 2024", "title": "The Voice of the People in Sagaing",
              "subtitle": "Ground realities, hardships and hopes for a federal future",
              "byline": "Research lead: Maung Yel Hkawng · F2Y Research Team", "brand": False, "bg": bg("p02", .5),
              "lines": [L("The voice of the people in Sagaing: a research study by the F2Y team.",
                          "စစ်ကိုင်းယူနစ်ဒေသအတွင်း လူထုအသံ - F2Y သုတေသနအဖွဲ့၏ သုတေသနလေ့လာချက်။")]})

add("book", {"type": "book", "src": "images/cover.jpg", "kicker": "The research", "heading": "20 voices from inside Sagaing",
             "reveal": True, "reveal_at": [0, 2, 3],
             "items": ["20 participants: farmers, workers, ethnic minorities", "PDF members, CDM teachers and health workers",
                       "Names replaced with codes to protect them"],
             "lines": [
                 L("In 2024, the F2Y research team interviewed twenty people living inside Sagaing Region.",
                   "၂၀၂၄ ခုနှစ်တွင် F2Y သုတေသနအဖွဲ့က စစ်ကိုင်းတိုင်းဒေသကြီးအတွင်း နေထိုင်သူ ၂၀ ဦးကို တွေ့ဆုံမေးမြန်းခဲ့သည်။"),
                 L("Fifteen men and five women, most of them young people between twenty and forty.",
                   "အမျိုးသား ၁၅ ဦးနှင့် အမျိုးသမီး ၅ ဦးဖြစ်ပြီး အများစုမှာ အသက် ၂၀ မှ ၄၀ ကြား လူငယ်များ ဖြစ်ကြသည်။"),
                 L("Farmers and workers, ethnic minorities, resistance fighters, striking teachers and health workers, and volunteers.",
                   "လယ်သမား၊ အလုပ်သမား၊ တိုင်းရင်းသားများ၊ တော်လှန်ရေးတပ်သားများ၊ CDM ဆရာ ကျန်းမာရေးဝန်ထမ်းများနှင့် စေတနာ့ဝန်ထမ်းများ ပါဝင်သည်။"),
                 L("Because of the danger, all interviews were done online, and every name was replaced with a code.",
                   "လုံခြုံရေးအန္တရာယ်ကြောင့် အင်တာဗျူးအားလုံးကို အွန်လိုင်းမှ ပြုလုပ်ခဲ့ပြီး အမည်တိုင်းကို ကုဒ်နံပါတ်ဖြင့် အစားထိုးခဲ့သည်။"),
             ]})

add("map", {"type": "map", "kicker": "Sagaing Region", "heading": "Heartland of the resistance",
            "caption": "Resistance forces have taken control of many villages and towns since late 2021.",
            "highlight": SAG, "focus": FOCUS, "labels": ["Sagaing", "Kachin", "Chin", "Mandalay", "Magway"],
            "markers": TOWNS, "legend": [{"color": "red", "label": "Sagaing Region"}],
            "lines": [
                L("Since the 2021 coup, Sagaing has been at the front line of the armed resistance.",
                  "၂၀၂၁ အာဏာသိမ်းမှုနောက်ပိုင်း စစ်ကိုင်းသည် လက်နက်ကိုင်တော်လှန်ရေး၏ ရှေ့တန်းတွင် ရှိခဲ့သည်။"),
                L("Resistance forces now control many villages and towns, and the military answers with airstrikes and internet blackouts.",
                  "တော်လှန်ရေးအင်အားစုများက ကျေးရွာနှင့် မြို့အများအပြားကို ထိန်းချုပ်ထားပြီး စစ်တပ်က လေကြောင်းတိုက်ခိုက်မှုနှင့် အင်တာနက်ဖြတ်တောက်မှုဖြင့် တုံ့ပြန်နေသည်။"),
                L("The junta calls areas like this \"Area 4\", and cuts them off from services and the internet.",
                  "စစ်ကောင်စီက ဤကဲ့သို့ဒေသများကို \"ဧရိယာ ၄\" ဟုသတ်မှတ်ပြီး ဝန်ဆောင်မှုနှင့် အင်တာနက်ကို ဖြတ်တောက်ထားသည်။"),
                L("The study asked a simple question: what do people on the ground actually need from a new federal constitution?",
                  "သုတေသနက ရိုးရှင်းသောမေးခွန်းတစ်ခုကို မေးခဲ့သည် - ဖက်ဒရယ်ဖွဲ့စည်းပုံအသစ်တစ်ခုထံမှ မြေပြင်ရှိ ပြည်သူများ အမှန်တကယ် ဘာလိုအပ်သလဲ။"),
            ]})

# ------------------------------------------------------------------ 1. Defence & administration
add("h1", {"type": "hook", "kicker": "Part 1 · Defence & administration",
           "big": "Who really *runs* the villages now?", "size": 120, "size_v": 96,
           "lines": [L("Part one: who really runs the villages of Sagaing now?",
                       "အပိုင်း ၁ - ယခု စစ်ကိုင်းကျေးရွာများကို တကယ်တမ်း ဘယ်သူ အုပ်ချုပ်နေသလဲ။")]})
add("teams", {"type": "flow", "kicker": "The new system", "heading": "Three teams, from township to village", "bg": bg("p07", .55),
              "reveal": True, "reveal_at": [0, 0, 1],
              "items": [{"title": "Administration", "text": "People's Administration Team (PAT)"},
                        {"title": "Defence", "text": "People's Defence Team (PDT)"},
                        {"title": "Security", "text": "People's Security Team (PST)"}],
              "lines": [
                  L("In areas it controls, the National Unity Government set up three teams: for administration, defence and security.",
                    "ထိန်းချုပ်နယ်မြေများတွင် အမျိုးသားညီညွတ်ရေးအစိုးရက ပအဖ၊ ပကဖ နှင့် ပလဖ ဟူသော အဖွဲ့သုံးဖွဲ့ကို ဖွဲ့စည်းခဲ့သည်။"),
                  L("They reach from the township all the way down to every village.", "မြို့နယ်အဆင့်မှ ကျေးရွာတိုင်းအထိ ဖွဲ့စည်းထားသည်။"),
                  L("Each village tract, of around ten villages, holds its own meetings and committees.",
                    "ကျေးရွာ ၁၀ ရွာခန့်ပါဝင်သော ကျေးရွာအုပ်စုတိုင်းတွင် ကိုယ်ပိုင်အစည်းအဝေးနှင့် ကော်မတီများ ရှိသည်။"),
                  L("In some places, people say local government now works better than before.",
                    "အချို့နေရာများတွင် ဒေသအုပ်ချုပ်ရေး ယခင်ကထက် ပိုကောင်းလာသည်ဟု ပြည်သူများက ဆိုကြသည်။"),
              ]})
add("power", {"type": "quote", "text": "When they were given a small position, power went to their heads.",
              "who": "Participant 12 · resistance fighter", "bg": bg("p05", .6), "art": {"name": "megaphone"},
              "lines": [
                  L("But many described a darker side.", "သို့သော် အများအပြားက အမှောင်ဘက်ခြမ်းကို ပြောပြခဲ့ကြသည်။"),
                  L("\"When they were given a small position, power went to their heads.\"",
                    "\"ရာထူးတာဝန်လုပ်ပိုင်ခွင့် သေးသေးလေးပေးလိုက်တဲ့အခါမှာ အာဏာအပေါ် ယစ်မူးသွားတယ်။\""),
                  L("In one case, a group harassed the official in charge and simply took over his post.",
                    "ဖြစ်ရပ်တစ်ခုတွင် အဖွဲ့တစ်ဖွဲ့က တာဝန်ခံကို နှောင့်ယှက်ပြီး ရာထူးကို သိမ်းယူခဲ့သည်။"),
                  L("Others, participants said, were only names on paper, and never did the work at all.",
                    "အချို့မှာ စာရင်းပေါ်တွင် နာမည်သာရှိပြီး လုံးဝအလုပ်မလုပ်ကြကြောင်း ပါဝင်သူများက ဆိုကြသည်။"),
                  L("Some collected money at road gates, and nobody knew where it went.",
                    "အချို့က လမ်းဂိတ်များတွင် ငွေကောက်ခံကြပြီး ထိုငွေ ဘယ်ရောက်သွားမှန်း မည်သူမျှ မသိကြပါ။"),
              ]})
add("clash", {"type": "points", "kicker": "What participants reported", "heading": "Where the system breaks down",
              "art": {"name": "scales"}, "reveal": True, "reveal_at": [0, 1, 2, 3],
              "items": ["Duties never explained to the public", "Defence and administration roles mixed up",
                        "Leaders acting like \"local lords\"", "Clashes with local defence forces"],
              "reveal_at": [0, 1, 2, 4],
              "lines": [
                  L("The teams rarely explain their duties to the public.", "အဖွဲ့များက ၎င်းတို့၏တာဝန်များကို ပြည်သူများအား ရှင်းပြခဲလှသည်။"),
                  L("Defence and administration roles get mixed up, and they argue over who decides.",
                    "ကာကွယ်ရေးနှင့် အုပ်ချုပ်ရေးတာဝန်များ ရောထွေးနေပြီး မည်သူဆုံးဖြတ်မည်ကို အငြင်းပွားကြသည်။"),
                  L("Some leaders behave like local lords, and villagers dare not complain.",
                    "အချို့ခေါင်းဆောင်များက ဒေသခံဘုရင်ကလေးများကဲ့သို့ ပြုမူကြပြီး ရွာသားများက မတိုင်ကြားရဲကြပါ။"),
                  L("\"When people don't know the rules, it becomes like the old system, where the man at the top acts like a big boss.\"",
                    "\"မသိတဲ့အခါကျ သူတို့အုပ်ချုပ်ပုံက ဟိုးအရင်တုန်းက သူကြီးအုပ်ချုပ်သလို ဖြစ်နေတယ်။\""),
                  L("One local fighter said: \"Even to carry refugees to safety, we have to ask them for permission.\"",
                    "ဒေသခံတပ်သားတစ်ဦးက - \"စစ်ရှောင်တွေကို ထမ်းကျွေးဖို့တောင် သူတို့ဆီက ခွင့်ပြုချက်ယူနေရတယ်။\""),
              ]})

# ------------------------------------------------------------------ 2. Healthcare
add("h2", {"type": "hook", "kicker": "Part 2 · Healthcare", "big": "They die from wounds that *could be treated*",
           "size": 104, "size_v": 86,
           "lines": [L("Part two: in Sagaing, people are dying from wounds that could be treated.",
                       "အပိုင်း ၂ - စစ်ကိုင်းတွင် ကုသနိုင်သော ဒဏ်ရာများဖြင့် လူများ သေဆုံးနေကြသည်။")]})
add("clinics", {"type": "text", "kicker": "Healthcare", "heading": "Clinics run by striking doctors and volunteers",
                "body": "Township hospitals, village clinics and volunteer medics, set up by health workers who joined the strike.",
                "bg": book_bg("illus_clinic", .25), "art": {"name": "clinic"},
                "lines": [
                    L("Health workers were the first to join the strike against the coup in 2021.",
                      "၂၀၂၁ တွင် အာဏာဖီဆန်ရေးလှုပ်ရှားမှုကို ပထမဆုံး စတင်ခဲ့သူများမှာ ကျန်းမာရေးဝန်ထမ်းများ ဖြစ်သည်။"),
                    L("Now they run township hospitals, village clinics and volunteer medical teams in resistance areas.",
                      "ယခု တော်လှန်ရေးနယ်မြေများတွင် မြို့နယ်ဆေးရုံ၊ ကျေးရွာဆေးခန်းနှင့် စေတနာ့ဆေးအဖွဲ့များကို လည်ပတ်နေကြသည်။"),
                    L("In the north, one participant said, people no longer go to town hospitals. They go to the NUG's clinics instead.",
                      "မြောက်ဘက်ခြမ်းတွင် မြို့ဆေးရုံများသို့ မသွားကြတော့ဘဲ NUG ၏ ဆေးခန်းများသို့သာ သွားကြကြောင်း ပါဝင်သူတစ်ဦးက ပြောသည်။"),
                ]})
add("doctors", {"type": "stat", "kicker": "One township's reality", "value": "1 doctor", "label": "for about 10 villages",
                "detail": "Only 2 striking doctors · an X-ray machine, but no ultrasound", "bg": bg("p08", .55),
                "lines": [
                    L("In one township, there were only two doctors, and each looked after about ten villages with volunteers.",
                      "မြို့နယ်တစ်ခုတွင် CDM ဆရာဝန် နှစ်ဦးသာရှိပြီး ရွာ ၁၀ ရွာလောက်ကို ဆရာဝန်တစ်ယောက်နဲ့ volunteer တွေက ဆေးကုသပေးနေရသည်။"),
                    L("Treatment is free, and the medicines are donated and collected by the villages themselves.",
                      "ကုသမှုမှာ အခမဲ့ဖြစ်ပြီး လိုအပ်သောဆေးဝါးများကို ရပ်ရွာမှ အလှူခံ စုဆောင်းကြသည်။"),
                    L("There is an X-ray machine, but no ultrasound, and never enough medicine.",
                      "ဓာတ်မှန်ရိုက်စက်ရှိသော်လည်း Ultra Sound မရှိပါ။ ဆေးဝါးလည်း ဘယ်တော့မှ မလုံလောက်ပါ။"),
                ]})
add("wounds", {"type": "quote", "text": "Fighters and civilians are hit by heavy weapons, mines and drones. Some die who should not have died.",
               "who": "Participant 14", "bg": bg("p03", .7),
               "lines": [
                   L("\"Fighters and civilians are hit by heavy weapons, mines and drones.\"",
                     "\"တိုက်ခိုက်ရေးသမားဖြစ်ဖြစ်၊ ပြည်သူတွေဖြစ်ဖြစ် လက်နက်ကြီးထိလို့၊ မိုင်းနင်းမိလို့၊ ဒရုန်းထိလို့\""),
                   L("\"Without medicine and surgical equipment, some die who should not have died.\"",
                     "\"ဆေးဝါးနဲ့ ခွဲစိတ်ပစ္စည်းမရှိလို့ မသေသင့်ဘဲ သေဆုံးလိုက်ရတာတွေ ရှိတယ်။\""),
                   L("For major surgery, patients must travel all the way to India or Myitkyina.",
                     "ခွဲစိတ်မှုကြီးများအတွက် လူနာများမှာ အိန္ဒိယ သို့မဟုတ် မြစ်ကြီးနားအထိ သွားရောက်ကုသရသည်။"),
               ]})
add("healthrec", {"type": "points", "kicker": "What people need", "heading": "Health: the recommendations",
                  "art": {"name": "clinic"}, "reveal": True, "reveal_at": [0, 1, 2],
                  "items": ["Medicines and surgical equipment, urgently", "Trained staff for major operations",
                            "Health services that reach every village"], "reveal_at": [0, 1, 3],
                  "lines": [
                      L("Participants asked the NUG's health ministry for medicines and surgical equipment, urgently.",
                        "ပါဝင်သူများက NUG ကျန်းမာရေးဝန်ကြီးဌာနထံ ဆေးဝါးနှင့် ခွဲစိတ်ပစ္စည်းများကို အလျင်အမြန် တောင်းဆိုခဲ့ကြသည်။"),
                      L("Trained staff who can carry out major operations.", "ခွဲစိတ်မှုကြီးများ ပြုလုပ်နိုင်သော လေ့ကျင့်ထားသည့် ဝန်ထမ်းများ။"),
                      L("Help must reach the front lines fast, because casualties will rise as the fighting grows.",
                        "တိုက်ပွဲများ ပြင်းထန်လာသည်နှင့်အမျှ ထိခိုက်သေဆုံးမှုများ များလာမည်ဖြစ်၍ ရှေ့တန်းဒေသများသို့ အကူအညီ အမြန်ရောက်ရမည်။"),
                      L("And health services that reach every corner of Sagaing.", "စစ်ကိုင်းတစ်ခွင်လုံး ရောက်ရှိနိုင်သော ကျန်းမာရေးဝန်ဆောင်မှုများ။"),
                  ]})

# ------------------------------------------------------------------ 3. Education
add("h3", {"type": "hook", "kicker": "Part 3 · Education", "big": "School *closes* whenever the army comes",
           "size": 108, "size_v": 90,
           "lines": [L("Part three: in Sagaing, school closes whenever the army comes.",
                       "အပိုင်း ၃ - စစ်ကိုင်းတွင် စစ်ကြောင်းလာတိုင်း ကျောင်းပိတ်ရသည်။")]})
add("classes", {"type": "text", "kicker": "Education", "heading": "Classes in houses, monasteries and forests",
                "body": "More than 90% of teachers and students joined the strike. Today they teach wherever it is safe.",
                "bg": bg("p09", .55), "art": {"name": "school"},
                "lines": [
                    L("More than ninety percent of teachers and students joined the strike after the coup.",
                      "အာဏာသိမ်းပြီးနောက် ဆရာ၊ ကျောင်းသား ၉၀ ရာခိုင်နှုန်းကျော် CDM လှုပ်ရှားမှုတွင် ပါဝင်ခဲ့ကြသည်။"),
                    L("Today, classes run in houses, monasteries, forests and fields, wherever it is safe.",
                      "ယနေ့ အိမ်များ၊ ဘုန်းကြီးကျောင်းများ၊ တောထဲနှင့် လယ်ကွင်းများတွင် လုံခြုံသည့်နေရာတိုင်း၌ စာသင်ကြသည်။"),
                    L("Where there are not enough teachers, young volunteers, and even fighters from the camps, teach the children.",
                      "ဆရာ/ဆရာမ အင်အားမလုံလောက်သည့်နေရာများတွင် စေတနာ့ဝန်ထမ်းလူငယ်များနှင့် စခန်းများမှ တပ်သားများပင် ကလေးများကို စာသင်ပေးကြသည်။"),
                ]})
add("closed", {"type": "quote", "text": "When a military column comes, the schools in the whole township have to close.",
               "who": "Participant 05 · striking teacher", "bg": bg("p10", .6),
               "lines": [
                   L("A striking teacher said: \"When a military column comes, the schools in the whole township have to close.\"",
                     "CDM ဆရာမတစ်ဦးက - \"စစ်ကြောင်းရှိရင် တစ်မြို့နယ်လုံးမှာရှိတဲ့ ကျောင်းတွေ ခဏနားထားရတယ်။\""),
                   L("\"When things calm down, the schools open again.\"", "\"စစ်ရေးအခြေအနေ အေးဆေးသွားရင် ကျောင်းပြန်ဖွင့်တယ်။\""),
                   L("Airstrikes and drones mean that children run with their parents, and some lose hope in their future.",
                     "လေကြောင်းတိုက်ခိုက်မှုနှင့် ဒရုန်းများကြောင့် ကလေးများ မိဘများနှင့်အတူ ထွက်ပြေးရပြီး အချို့မှာ အနာဂတ်အပေါ် မျှော်လင့်ချက် ဆုံးရှုံးကြသည်။"),
               ]})
add("funds", {"type": "stat", "kicker": "The money problem", "value": "10%", "label": "of township funds go to education",
              "detail": "Only enough to pay teachers for about half a year", "bg": bg("p04", .6),
              "lines": [
                  L("Townships can spend ten percent of their funds on education, but it pays teachers for only about half a year.",
                    "မြို့နယ်များက ရန်ပုံငွေ၏ ၁၀ ရာခိုင်နှုန်းကို ပညာရေးအတွက် သုံးခွင့်ရှိသော်လည်း ဆရာများကို နှစ်ဝက်ခန့်သာ ထောက်ပံ့နိုင်သည်။"),
                  L("So villagers collect money themselves, and buy textbooks from town at double the price.",
                    "ထို့ကြောင့် ရွာသားများကိုယ်တိုင် ငွေစုကြပြီး ပြဋ္ဌာန်းစာအုပ်များကို မြို့မှ ဈေးနှစ်ဆဖြင့် ဝယ်ကြရသည်။"),
              ]})
add("edurec", {"type": "points", "kicker": "What people need", "heading": "Education: the recommendations",
               "art": {"name": "school"}, "reveal": True, "reveal_at": [0, 1, 2, 3],
               "items": ["Dropouts rising: a generation at risk", "Teach in children's mother tongues",
                         "A recognised education policy", "Welcome back every student"],
               "lines": [
                   L("Dropouts are rising, and participants fear a whole educated generation could be lost.",
                     "ကျောင်းထွက်နှုန်းများ မြင့်တက်လာပြီး ပညာတတ်မျိုးဆက်တစ်ဆက် ပျောက်ဆုံးသွားမည်ကို ပါဝင်သူများက စိုးရိမ်ကြသည်။"),
                   L("They call for teaching in children's own mother tongues.", "ကလေးများ၏ မိခင်ဘာသာစကားဖြင့် သင်ကြားရန် တောင်းဆိုကြသည်။"),
                   L("An education policy the state recognises.", "နိုင်ငံတော်က အသိအမှတ်ပြုသော ပညာရေးမူဝါဒ။"),
                   L("And welcoming back every student, even those who studied in junta schools.",
                     "စစ်ကောင်စီကျောင်းများတွင် တက်ခဲ့သူများ အပါအဝင် ကျောင်းသားတိုင်းကို ပြန်လည်လက်ခံရန်။"),
               ]})

# ------------------------------------------------------------------ 4. Human rights & justice
add("h4", {"type": "hook", "kicker": "Part 4 · Human rights & justice",
           "big": "Abuses by the junta, and by *some on their own side*", "size": 96, "size_v": 80,
           "lines": [L("Part four: participants described abuses by the junta, and by some on their own side.",
                       "အပိုင်း ၄ - ပါဝင်သူများက စစ်ကောင်စီ၏ ချိုးဖောက်မှုများနှင့် ကိုယ့်ဘက်မှ အချို့၏ ချိုးဖောက်မှုများကို ပြောပြခဲ့ကြသည်။")]})
add("courts", {"type": "flow", "kicker": "Interim justice", "heading": "A new justice system, built in wartime",
               "reveal": True, "reveal_at": [0, 1, 1], "art": {"name": "scales"},
               "items": [{"title": "Security teams", "text": "Local policing"}, {"title": "People's courts", "text": "Township courts and judges"},
                         {"title": "Military courts", "text": "For crimes by armed members"}],
               "lines": [
                   L("The NUG is building a justice system: local security teams, township courts and judges who joined the strike.",
                     "NUG က လုံခြုံရေးအဖွဲ့များ၊ မြို့နယ်တရားရုံးများနှင့် CDM တရားသူကြီးများဖြင့် တရားစီရင်ရေးစနစ်ကို တည်ဆောက်နေသည်။"),
                   L("Punishments include fines, detention and prison.", "ပြစ်ဒဏ်များတွင် ဒဏ်ငွေ၊ ချုပ်နှောင်ခြင်းနှင့် ထောင်ဒဏ်တို့ ပါဝင်သည်။"),
                   L("Crimes by armed members are meant to go to military courts.", "လက်နက်ကိုင်အဖွဲ့ဝင်များ၏ ပြစ်မှုများကို စစ်ခုံရုံးသို့ တင်ပို့ရမည် ဖြစ်သည်။"),
                   L("But participants said: \"Justice must be an independent institution.\"",
                     "သို့သော် ပါဝင်သူများက - \"တရားစီရင်ရေးက လွတ်လပ်ပြီး အမှီအခိုကင်းတဲ့ Institution တစ်ခုဖြစ်ရမယ်။\""),
               ]})
add("rumours", {"type": "text", "kicker": "2022 · The hunt for \"informers\"", "heading": "Killed on rumours, without evidence",
                "body": "The report also records serious crimes, including killings and sexual violence, by some members of local teams.",
                "bg": book_bg("illus_family", .45),
                "lines": [
                    L("In 2022, during the hunt for so-called informers, many civilians were killed on rumours, without evidence.",
                      "၂၀၂၂ ခုနှစ် ဒလန်ရှင်းလင်းရေးကာလအတွင်း သက်သေအထောက်အထားမရှိဘဲ ကောလဟာလဖြင့် အရပ်သားများစွာ အသတ်ခံခဲ့ရသည်။"),
                    L("The report also records serious crimes, including killings and sexual violence, by some members of local teams.",
                      "ဒေသအဖွဲ့ဝင်အချို့၏ လူသတ်မှုနှင့် လိင်ပိုင်းဆိုင်ရာ အကြမ်းဖက်မှု အပါအဝင် ပြင်းထန်သောရာဇဝတ်မှုများကိုလည်း အစီရင်ခံစာက မှတ်တမ်းတင်ထားသည်။"),
                    L("Some were reported to the armed groups by neighbours, simply because of a personal grudge.",
                      "အချို့ကို ကိုယ်ရေးကိုယ်တာ မကျေနပ်မှုကြောင့်သာ အိမ်နီးချင်းများက လက်နက်ကိုင်အဖွဲ့ထံ သတင်းပေးခဲ့ကြသည်။"),
                    L("Unarmed villagers say they now fear both the military and armed men on their own side.",
                      "လက်နက်မဲ့ရွာသားများက ယခု စစ်တပ်ရော ကိုယ့်ဘက်မှ လက်နက်ကိုင်များကိုပါ ကြောက်နေရကြောင်း ဆိုကြသည်။"),
                ]})
add("rights", {"type": "quote", "text": "Basic rights have been lost. The right to speak freely has been lost.",
               "who": "Participant 07 · Ye-U", "bg": bg("p06", .6),
               "lines": [
                   L("\"Basic rights have been lost. The right to speak freely has been lost.\"",
                     "\"အခြေခံရပိုင်ခွင့်တွေ ဆုံးရှုံးတယ်။ လွတ်လပ်စွာ ပြောဆိုပိုင်ခွင့်တွေ ပျောက်ဆုံးတယ်။\""),
                   L("Their recommendation: the law must stand above every armed group, with real ways to make complaints.",
                     "၎င်းတို့၏ အကြံပြုချက် - တရားဥပဒေသည် လက်နက်ကိုင်အဖွဲ့တိုင်း၏ အထက်တွင် ရှိရမည်ဖြစ်ပြီး တိုင်ကြားနိုင်သည့် လမ်းကြောင်းများ ရှိရမည်။"),
                   L("And respect for every ethnic group: Bamar, Shanni, Chin, Kadu, Naga, Kachin and more.",
                     "ဗမာ၊ ရှမ်းနီ၊ ချင်း၊ ကတူး၊ နာဂ၊ ကချင် စသည့် တိုင်းရင်းသားတိုင်းကို လေးစားရမည်။"),
               ]})

# ------------------------------------------------------------------ 5. The voice of the people (recommendations)
add("h5", {"type": "hook", "kicker": "Part 5 · The voice of the people", "big": "\"People's voices are *not being heard*\"",
           "size": 108, "size_v": 88,
           "lines": [L("Part five: after three years of revolution, what do the people of Sagaing want?",
                       "အပိုင်း ၅ - တော်လှန်ရေး သုံးနှစ်အကြာတွင် စစ်ကိုင်းပြည်သူများ ဘာကိုလိုချင်ကြသလဲ။")]})
add("tired", {"type": "quote", "text": "People's voices are not being heard. After three years, they are exhausted.",
              "who": "Participant 11 · Kadu youth group", "bg": bg("p11", .6),
              "lines": [
                  L("\"People's voices are not being heard. After three years of revolution, they are exhausted.\"",
                    "\"လူထုအသံကို မကြားကြဘူး။ တော်လှန်ရေး သုံးနှစ်ကြာလာတော့ လူထုက ပင်ပန်းလာပြီ။\""),
                  L("\"They have faced raids, running away, and homes burned. They are struggling just to eat.\"",
                    "\"စစ်ကြောင်းထိုးခံရ၊ ပြေးလွှားရ၊ နေအိမ်မီးရှို့ခံရနဲ့ စားဝတ်နေရေးအတွက်ပဲ ရုန်းကန်နေရတယ်။\""),
                  L("Another asked: \"How long will this revolution take? And what will the interim government do to meet people's needs?\"",
                    "အခြားတစ်ဦးက - \"လက်ရှိတော်လှန်ရေးကြီးကို ဘယ်လောက်အထိ အချိန်ယူမလဲ? ကြားကာလအစိုးရအနေနဲ့ လူထုအခက်အခဲကို ဘယ်လိုကျော်လွှားမလဲ?\""),
                  L("\"Help the refugees as much as you can.\"",
                    "\"စစ်ရှောင်တွေအတွက်လည်း ထိထိမိမိ ကူညီဆောင်ရွက်ပေးစေချင်တယ်။\""),
              ]})
add("asks", {"type": "points", "kicker": "Recommendations to the NUG", "heading": "What Sagaing is asking for",
             "art": {"name": "voices"}, "reveal": True, "reveal_at": [0, 1, 2, 3, 4],
             "items": ["Come down to the ground and listen", "Decide by the views of the majority",
                       "Fix the chain of command", "Support every group equally", "Work with ethnic armed groups"],
             "lines": [
                 L("Come down to the ground, and listen.", "မြေပြင်သို့ ဆင်းလာပြီး နားထောင်ပါ။"),
                 L("Make decisions based on the views of the majority.", "ပြည်သူအများစု၏ သဘောဆန္ဒအတိုင်း ဆုံးဖြတ်ပါ။"),
                 L("Fix the chain of command, so that leaders are chosen on the ground, not only from above.",
                   "အထက်မှ ခန့်အပ်ရုံသာမက မြေပြင်မှ ရွေးချယ်နိုင်ရန် Chain of Command ကို ပြင်ဆင်ပါ။"),
                 L("Support every resistance group equally, whether or not it is under the NUG.",
                   "NUG လက်အောက်ရှိ မရှိ မခွဲခြားဘဲ တော်လှန်ရေးအဖွဲ့တိုင်းကို တန်းတူ ထောက်ပံ့ပါ။"),
                 L("And work closely with ethnic armed organisations, with clear plans for the future.", "အနာဂတ်အတွက် ရှင်းလင်းသော အစီအစဉ်ဖြင့် တိုင်းရင်းသားလက်နက်ကိုင်အဖွဲ့အစည်းများနှင့် နီးကပ်စွာ ပူးပေါင်းဆောင်ရွက်ပါ။"),
                 L("One participant summed it up: \"It is time for the NUG's people to come in person.\"",
                   "ပါဝင်သူတစ်ဦးက အနှစ်ချုပ်ပြောခဲ့သည် - \"မြေပြင်ကို ရောက်သင့်တဲ့ကာလလို့ ထင်ပါတယ်။\""),
             ]})
add("village", {"type": "quote", "text": "If the NUG wants to succeed, it must manage things carefully, right down to the village.",
                "who": "Participant 14 · local resistance group", "bg": bg("p00", .55),
                "lines": [
                    L("\"If the NUG wants to succeed, it must manage things carefully, right down to the village.\"",
                      "\"NUG ကိုဖြစ်စေချင်တာက ရပ်ကျေးတွေထဲထိ သေသေချာချာလေး စီစစ်ဆောင်ရွက်ပေးစေချင်ပါတယ်။\""),
                    L("\"And support every group in Sagaing equally, without dividing them into 'ours' and 'not ours'.\"",
                      "\"စစ်ကိုင်းတိုင်းထဲက အဖွဲ့အစည်းတွေ အားလုံးကို မခွဲခြားဘဲ မျှမျှတတ ကူညီထောက်ပံ့ပေးစေချင်ပါတယ်။\""),
                ]})
add("end", {"type": "text", "kicker": "Conclusion", "heading": "A federal future must start by listening",
            "body": "The people of Sagaing are not only fighting a dictatorship. They are asking to be heard by the people who will govern them next.",
            "bg": bg("p01", .55),
            "lines": [
                L("The people of Sagaing are not only fighting a dictatorship.", "စစ်ကိုင်းပြည်သူများသည် အာဏာရှင်စနစ်ကိုသာ တိုက်နေကြသည် မဟုတ်ပါ။"),
                L("They have organised schools, clinics, courts and local government under constant attack.",
                  "အဆက်မပြတ် တိုက်ခိုက်ခံနေရချိန်တွင်ပင် ကျောင်း၊ ဆေးခန်း၊ တရားရုံးနှင့် ဒေသအုပ်ချုပ်ရေးကို စီစဉ်ဖွဲ့စည်းခဲ့ကြသည်။"),
                L("They are asking to be heard by those who will govern them next.",
                  "နောင်တွင် ၎င်းတို့ကို အုပ်ချုပ်မည့်သူများက ၎င်းတို့၏အသံကို နားထောင်ရန် တောင်းဆိုနေကြခြင်း ဖြစ်သည်။"),
                L("This research was written to inform the committee drafting Sagaing's interim federal constitution.",
                  "ဤသုတေသနကို စစ်ကိုင်းကြားကာလဖက်ဒရယ်ဖွဲ့စည်းပုံ ရေးဆွဲရေးကော်မတီထံ အကြံပြုရန် ရည်ရွယ်ရေးသားခဲ့သည်။"),
                L("A federal future, they say, has to start with listening.", "ဖက်ဒရယ်အနာဂတ်သည် နားထောင်ခြင်းဖြင့် စတင်ရမည်ဟု ၎င်းတို့က ဆိုကြသည်။"),
            ]})


SHORTS = [
    {"id": "short-01-defence", "title": "Who runs Sagaing's villages?", "parts": ["h1", "teams", "power", "clash"],
     "hook": "Who *really* runs Sagaing now?",
     "caption": "Inside Myanmar's resistance heartland, new teams run the villages. Here's what 20 locals told researchers.",
     "hashtags": ["#Myanmar", "#Sagaing", "#Burma", "#Federalism", "#Research"]},
    {"id": "short-02-healthcare", "title": "Healthcare", "parts": ["h2", "clinics", "doctors", "wounds", "healthrec"],
     "hook": "1 doctor for *10 villages*",
     "caption": "Clinics run by striking doctors, no ultrasound, and people dying from treatable wounds. Sagaing's health crisis.",
     "hashtags": ["#Myanmar", "#Sagaing", "#Healthcare", "#HumanRights"]},
    {"id": "short-03-education", "title": "Education", "parts": ["h3", "classes", "closed", "funds", "edurec"],
     "hook": "School in the *forest*",
     "caption": "Classes in houses, monasteries and forests, and schools that close whenever the army comes.",
     "hashtags": ["#Myanmar", "#Sagaing", "#Education", "#Burma"]},
    {"id": "short-04-human-rights", "title": "Human rights", "parts": ["h4", "courts", "rumours", "rights"],
     "hook": "\"We fear *both sides*\"",
     "caption": "Abuses by the junta, and by some on the resistance side. What Sagaing residents told researchers.",
     "hashtags": ["#Myanmar", "#Sagaing", "#HumanRights", "#Justice"]},
    {"id": "short-05-voice-of-people", "title": "The people's voice", "parts": ["h5", "tired", "asks", "village"],
     "hook": "What Sagaing *wants*",
     "caption": "After three years of revolution, the people of Sagaing have five requests for the NUG.",
     "hashtags": ["#Myanmar", "#Sagaing", "#NUG", "#Federalism", "#VoiceOfThePeople"]},
]

ep = {
    "id": "04-sagaing-voices",
    "title": "The Voice of the People in Sagaing",
    "channel_html": "Maung Yel Hkawng <b>· Myanmar Community Researcher</b>",
    "short_endcard_title": "The Voice of the People in Sagaing",
    "theme": "f2y",
    "music": {"level_lufs": -27},
    "subtitle_scale": 1.15,
    "subtitle_my_scale": 1.33,
    "ai_voice": {"voice": "george", "speed": 1.15, "gap_scale": 0.72, "lead": 0.15},
    "people": {},
    "scenes": S,
    "shorts": [{"id": s["id"], "hook": s["hook"], "scenes": [IDX[p] for p in s["parts"]], "caption": s["caption"],
                "hashtags": s["hashtags"]} for s in SHORTS],
    "thumbnail": {"kicker": "Myanmar · 2024 research", "text": "\"We fear|both sides\"", "size": 150,
                  "bg": dict(bg("p02"), pos="70% 50%")},
    "sources": [
        "F2Y Research Team (2024). The Voice of the People in the Sagaing Unit Region: ground realities, challenges and the interim federal constitution. Authors: Maung Yel Hkawng, Ma Zin. F2Y (Federalism for Youth) Program.",
        "Interviews with 20 participants living inside Sagaing Region (15 men, 5 women), conducted online in 2024. Names withheld for safety.",
        "Map data: Natural Earth (public domain). Report cover and illustrations: F2Y Program (design: Mee Nar).",
    ],
    "upload": {
        "titles": [
            "Who Do We Fear More? Life Inside Myanmar's Resistance Heartland (Sagaing Research)",
            "The Voice of the People in Sagaing: What 20 Locals Told Researchers | Myanmar 2024",
            "Inside Sagaing: Schools in Forests, Clinics Without Doctors, and a Revolution's Hard Questions",
        ],
        "description": ("\"Who do we fear more: the military, or the people who are supposed to protect us?\"\n\n"
                        "In 2024, the F2Y research team interviewed 20 people living inside Sagaing Region, the heartland of Myanmar's "
                        "armed resistance. Farmers, ethnic minorities, resistance fighters, striking teachers and health workers describe "
                        "how villages are governed, how schools and clinics survive the war, the abuses they face, and what they want from "
                        "the National Unity Government (NUG) and a new federal constitution.\n\n"
                        "Based on the research report \"The Voice of the People in the Sagaing Unit Region\" (F2Y Program, 2024). "
                        "Participants' names are withheld for their safety.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": ("Research lead and narration script: Maung Yel Hkawng, Myanmar Community Researcher.\n"
                   "Research team: Maung Yel Hkawng, Ma Zin, Ko Kadu Myo, Ko Naing Thaw (F2Y Program).\n"
                   "Narration: AI voice. Music: original. Visuals: openly licensed photos, original animations, F2Y report artwork.\n"
                   "Have a similar experience? Share it in the comments, but don't post details that could identify you."),
        "tags": ["Myanmar", "Burma", "Sagaing", "Sagaing Region", "Myanmar civil war", "NUG", "National Unity Government",
                 "People's Defence Force", "PDF", "federalism", "federal constitution", "Myanmar education", "Myanmar healthcare",
                 "human rights Myanmar", "CDM", "Myanmar revolution", "Myanmar documentary", "F2Y", "research"],
        "hashtags": ["#Myanmar", "#Sagaing", "#Burma", "#Federalism", "#HumanRights"],
    },
}
(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1), encoding="utf-8")
print("scenes", len(S), "words", sum(len(l["en"].split()) for s in S for l in s["lines"]))
for sh in SHORTS:
    print(sh["id"], sum(len(l["en"].split()) for p in sh["parts"] for l in S[IDX[p]]["lines"]), "words")
