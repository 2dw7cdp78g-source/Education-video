"""Shared by Episode 12 (long video) and Shorts pack 06 (two Shorts): the secret mineral behind the AI revolution.

Tin: the solder that holds every AI server together, the Wa State mine that moved world prices, the supply chain through
Yunnan, and the environmental cost in Wa State and Tanintharyi. Every claim is checked in RESEARCH.md.

A slide is one scene with one narration line.
  k      photo key (images/c_<k>.jpg) or "world" for a map
  sh     which Shorts use it: "1" = the secret mineral (AI -> tin -> Myanmar), "2" = the hidden cost (environment)
  only   "long" keeps it out of the Shorts' cut even if sh is set; "short" keeps it out of the long video
"""

SAY = {
    # longest first wins; changes only what the voice says, never the subtitles
    "United Wa State Army": "United Wah State Army", "Wa State": "Wah State", "Wa hills": "Wah hills", "Wa tin": "Wah tin",
    "Wa authorities": "Wah authorities", "Wa leaders": "Wah leaders", "the Wa mine": "the Wah mine",
    "Tanintharyi": "Ta-nin-tha-ree", "Man Maw": "Mahn Maw", "Dawei": "Da-way", "Ranong": "Ra-nong", "Yunnan": "Yoon-nan",
    "cassiterite": "ka-sitter-ite", "Heinda": "Hayn-da", "Fastmarkets": "Fast markets", "Kawthaung": "Kaw-thoung",
}


def say(text):
    for a in sorted(SAY, key=len, reverse=True):
        text = text.replace(a, SAY[a])
    return text


# map positions (lon, lat). Wa State: around Pangkham, its capital (the mine's exact site is not marked).
WA, GEJIU, TAIWAN, RANONG = (99.17, 22.17), (103.15, 23.36), (120.97, 24.80), (98.64, 9.96)
DAWEI, SHENZHEN, VIRGINIA = (98.20, 14.08), (114.06, 22.54), (-77.49, 39.04)


def W(**kw):
    """A world-map slide."""
    d = {"k": "world"}
    d.update(kw)
    return d


def P(k, kicker, title, en, my, sp=None, sh="", only=None, pos=None, value=None, pos_v=None):
    """A full-screen photo slide."""
    d = {"k": k, "kicker": kicker, "title": title, "en": en, "my": my, "sh": sh}
    for a, b in (("sp", sp), ("only", only), ("pos", pos), ("value", value), ("pos_v", pos_v)):
        if b:
            d[a] = b
    return d


CHAPTERS = [
    ("Intro", [
        P("dc", "Myanmar · AI", "The *secret mineral* behind AI",
          "The technology powering your AI might have a hidden environmental cost in Myanmar.",
          "သင်သုံးနေတဲ့ AI နောက်ကွယ်က နည်းပညာမှာ မြန်မာပြည်ရဲ့ မမြင်ရတဲ့ သဘာဝပတ်ဝန်းကျင် ကုန်ကျစရိတ် ရှိနေနိုင်ပါတယ်။"),
        P("pcb", "Inside every server", "A metal you never *see*",
          "Every question you ask an AI is answered by servers in a data centre. And every server is held together by a metal few people think about: tin.",
          "AI ကို မေးတဲ့ မေးခွန်းတိုင်းကို ဒေတာစင်တာထဲက ဆာဗာတွေက ဖြေပေးပါတယ်။ ဆာဗာတိုင်းကို လူအများ သတိမထားမိတဲ့ သတ္တုတစ်မျိုးက ဆက်ကပ်ထားပါတယ် — အဲဒါကတော့ သံဖြူ ဖြစ်ပါတယ်။"),
    ]),
    ("Tin and AI", [
        P("bronze", "3000 BC", "An *ancient* metal",
          "People have used tin for five thousand years. Mixed with copper, it made bronze. Today its most important job is inside electronics.",
          "လူတွေဟာ သံဖြူကို နှစ်ပေါင်း ငါးထောင်လောက် သုံးခဲ့ကြပါပြီ။ ကြေးနီနဲ့ ရောပြီး ကြေးဝါ (bronze) ကို ပြုလုပ်ခဲ့ကြပါတယ်။ ဒီနေ့မှာတော့ သံဖြူရဲ့ အရေးအကြီးဆုံး အလုပ်က အီလက်ထရောနစ် ပစ္စည်းတွေထဲမှာ ဖြစ်ပါတယ်။",
          only="long"),
        P("solder", "Solder", "The *glue* of electronics",
          "Tin melts at just 232 degrees Celsius. Mixed into solder, it joins chips and parts to circuit boards. About half of all the tin produced goes into solder.",
          "သံဖြူဟာ ၂၃၂ ဒီဂရီ စင်တီဂရိတ်မှာတင် အရည်ပျော်ပါတယ်။ ဂဟေအဖြစ် ရောစပ်ပြီး ချစ်ပ်တွေနဲ့ အစိတ်အပိုင်းတွေကို ဆားကစ်ဘုတ်ပေါ် ဆက်ပေးပါတယ်။ ထုတ်လုပ်သမျှ သံဖြူရဲ့ တစ်ဝက်လောက်ကို ဂဟေအတွက် သုံးပါတယ်။",
          sp="Tin melts at just two hundred and thirty-two degrees Celsius. Mixed into solder, it joins chips and parts to circuit boards. About half of all the tin produced goes into solder.",
          sh="1"),
        P("rack", "Data centres", "AI's growing *appetite*",
          "AI runs in data centres, and they are growing fast. The International Energy Agency expects their electricity use to roughly double between 2024 and 2030, driven mostly by AI.",
          "AI ဟာ ဒေတာစင်တာတွေထဲမှာ အလုပ်လုပ်ပြီး ဒေတာစင်တာတွေဟာ မြန်မြန်ဆန်ဆန် ကြီးထွားနေပါတယ်။ နိုင်ငံတကာ စွမ်းအင်အေဂျင်စီ (IEA) က ၂၀၂၄ ကနေ ၂၀၃၀ ကြား သူတို့ရဲ့ လျှပ်စစ်သုံးစွဲမှုဟာ နှစ်ဆလောက် တိုးလာမယ်လို့ ခန့်မှန်းပါတယ်၊ အဓိက AI ကြောင့်ပါ။"),
        P("dc2", "2024", "A *country-sized* demand",
          "In 2024, data centres used about 415 terawatt-hours of electricity, around one and a half per cent of the world's total. Most of the growth is in the United States and China.",
          "၂၀၂၄ မှာ ဒေတာစင်တာတွေဟာ လျှပ်စစ် တီရာဝပ်နာရီ ၄၁၅ လောက် — ကမ္ဘာ့ စုစုပေါင်းရဲ့ ၁.၅ ရာခိုင်နှုန်းလောက် — သုံးခဲ့ပါတယ်။ တိုးလာမှု အများစုက အမေရိကန်နဲ့ တရုတ်မှာ ဖြစ်ပါတယ်။",
          sp="In 2024, data centres used about four hundred and fifteen terawatt-hours of electricity, around one and a half per cent of the world's total. Most of the growth is in the United States and China.",
          only="long", value="415 TWh"),
        P("gpu", "AI servers", "More *tin* per machine",
          "AI servers pack more chips onto denser boards. Analysts at Fastmarkets expect AI to use about one in ten tonnes of solder tin by 2030, up from about one in twenty in 2026.",
          "AI ဆာဗာတွေဟာ ပိုသိပ်သည်းတဲ့ ဘုတ်တွေပေါ်မှာ ချစ်ပ်တွေ ပိုများများ တပ်ဆင်ထားပါတယ်။ Fastmarkets က ၂၀၂၆ မှာ ဂဟေသုံး သံဖြူ ၂၀ တန်မှာ ၁ တန်လောက်ကနေ ၂၀၃၀ မှာ ၁၀ တန်မှာ ၁ တန်လောက်အထိ AI က သုံးလာမယ်လို့ ခန့်မှန်းပါတယ်။",
          sh="1"),
        P("cass", "Cassiterite", "Where tin *begins*",
          "All that tin starts as rock: a dark, heavy ore called cassiterite, mined mostly in a handful of countries.",
          "အဲဒီ သံဖြူအားလုံးဟာ ကျောက်တုံးကနေ စတင်ပါတယ် — ကက်ဆီတရိုက်လို့ ခေါ်တဲ့ အရောင်ရင့်ပြီး လေးလံတဲ့ သတ္တုရိုင်းပါ။ အဓိကအားဖြင့် နိုင်ငံ အနည်းငယ်မှာ တူးဖော်ပါတယ်။"),
        W(kicker="Tin producers", title="One of the *biggest*", focus=(70, -12, 130, 42), focus_v=(88, -12, 122, 40), zoom=1.05,
          highlight={"China": "gold", "Indonesia": "gold", "Myanmar": "red"},
          markers=[{"lon": 104, "lat": 30, "label": "China"}, {"lon": 113, "lat": -1.5, "label": "Indonesia"},
                   {"lon": 96.5, "lat": 20.5, "label": "Myanmar", "dx": -20, "color": "red"}],
          en="At its peak, Myanmar was the world's third-largest tin producer, after only China and Indonesia.",
          my="အထွတ်အထိပ် ကာလမှာ မြန်မာဟာ တရုတ်နဲ့ အင်ဒိုနီးရှားပြီးရင် ကမ္ဘာ့ တတိယ အကြီးဆုံး သံဖြူထုတ်လုပ်သူ ဖြစ်ခဲ့ပါတယ်။",
          sh="1"),
    ]),
    ("One mine in the Wa hills", [
        W(kicker="Wa State", title="On the *Chinese border*", focus=(91, 9, 106, 29), focus_v=(92, 8, 104, 29), zoom=1.06,
          highlight={"China": "gold"}, regions={},
          markers=[{"lon": WA[0], "lat": WA[1], "label": "Wa State", "dx": -18, "color": "red", "r": 16}],
          en="Most of Myanmar's tin comes from the Wa hills, on the Chinese border, a region run by the United Wa State Army, an armed group with its own government.",
          my="မြန်မာ့ သံဖြူ အများစုဟာ တရုတ်နယ်စပ်က ဝ တောင်တန်းတွေကနေ လာပါတယ်။ အဲဒီဒေသကို ကိုယ်ပိုင် အုပ်ချုပ်ရေး ရှိတဲ့ လက်နက်ကိုင်အဖွဲ့ ဝ ပြည်သွေးစည်းညီညွတ်ရေးတပ်မတော် (UWSA) က အုပ်ချုပ်ပါတယ်။"),
        P("wa", "Man Maw", "The *mega mine*",
          "Nearly all of it came from a single mine: Man Maw. In 2016, Reuters reported that the mine belonged to the Wa authorities and was worked by companies linked to the armed group's leaders.",
          "အဲဒီ သံဖြူ အားလုံးနီးပါးဟာ မန်မော် ဆိုတဲ့ သတ္တုတွင်း တစ်ခုတည်းကနေ ထွက်ခဲ့ပါတယ်။ ၂၀၁၆ မှာ ရိုက်တာ သတင်းဌာနက အဲဒီ သတ္တုတွင်းဟာ ဝ အာဏာပိုင်တွေ ပိုင်ဆိုင်ပြီး လက်နက်ကိုင်အဖွဲ့ ခေါင်းဆောင်တွေနဲ့ ဆက်စပ်တဲ့ ကုမ္ပဏီတွေက လုပ်ကိုင်တယ်လို့ ဖော်ပြခဲ့ပါတယ်။",
          sh="1"),
        P("wa2", "Sanctions", "A *sanctioned* supplier",
          "In 2003, the United States sanctioned the United Wa State Army over alleged drug trafficking. Wa leaders dismissed the Reuters report as political slander.",
          "၂၀၀၃ မှာ အမေရိကန်က မူးယစ်ဆေးဝါး ရောင်းဝယ်မှု စွပ်စွဲချက်နဲ့ UWSA ကို ပိတ်ဆို့အရေးယူခဲ့ပါတယ်။ ဝ ခေါင်းဆောင်တွေကတော့ ရိုက်တာ သတင်းကို နိုင်ငံရေး အသရေဖျက်မှုလို့ ပယ်ချခဲ့ပါတယ်။",
          only="long"),
    ]),
    ("From the Wa hills to your phone", [
        W(kicker="The supply chain", title="Into *China*", focus=(92, 12, 126, 32), focus_v=(94, 6, 124, 36), zoom=1.05,
          highlight={"Myanmar": "red", "China": "gold"},
          arcs=[{"from": list(WA), "to": list(GEJIU), "color": "white"}, {"from": list(GEJIU), "to": list(TAIWAN), "color": "white"}],
          markers=[{"lon": WA[0], "lat": WA[1], "label": "Wa State", "dy": 46, "color": "red"},
                   {"lon": GEJIU[0], "lat": GEJIU[1], "label": "Yunnan smelters", "dy": 46},
                   {"lon": TAIWAN[0], "lat": TAIWAN[1], "label": "Solder makers", "dx": -18, "dy": 50}],
          en="The ore crosses into China's Yunnan province, where smelters buy most of it. In its peak years, Myanmar supplied more than ninety per cent of China's tin ore imports.",
          my="သတ္တုရိုင်းတွေဟာ တရုတ်ပြည် ယူနန်ပြည်နယ်ထဲ ဖြတ်ကျော် ရောက်ရှိပြီး အများစုကို ကျိုချက်စက်ရုံတွေက ဝယ်ယူပါတယ်။ အထွတ်အထိပ် နှစ်တွေမှာ တရုတ်ရဲ့ သံဖြူသတ္တုရိုင်း တင်သွင်းမှု ၉၀ ရာခိုင်နှုန်းကျော်ကို မြန်မာက ပေးသွင်းခဲ့ပါတယ်။",
          sh="1"),
        P("smelter", "Yunnan Tin", "The world's biggest *producer*",
          "In 2016, Yunnan Tin, the world's largest tin producer, estimated that about a third of the tin it used came from the Wa mine: at least sixteen thousand five hundred tonnes a year.",
          "၂၀၁၆ မှာ ကမ္ဘာ့ အကြီးဆုံး သံဖြူထုတ်လုပ်သူ Yunnan Tin က သူတို့သုံးတဲ့ သံဖြူရဲ့ သုံးပုံတစ်ပုံလောက် — တစ်နှစ်ကို အနည်းဆုံး တန်ချိန် ၁၆,၅၀၀ — ဟာ ဝ သတ္တုတွင်းကနေ လာတယ်လို့ ခန့်မှန်းခဲ့ပါတယ်။",
          only="long"),
        P("ingot", "Mixed and melted", "Impossible to *trace*",
          "There, Wa tin is mixed with metal from other mines and cast into ingots. After that, no one can say which shipment came from Myanmar.",
          "အဲဒီမှာ ဝ သံဖြူကို တခြား သတ္တုတွင်းတွေက သတ္တုနဲ့ ရောပြီး အချောင်းတွေ သွန်းလုပ်ပါတယ်။ အဲဒီနောက်မှာတော့ ဘယ်ကုန်တင်ပို့မှုက မြန်မာက လာသလဲဆိုတာ ဘယ်သူမှ မပြောနိုင်တော့ပါဘူး။"),
        P("solderwire", "2016", "More than *500 companies*",
          "Reuters found more than five hundred US-listed companies whose suppliers were linked to the mine, including suppliers listed by Apple. Apple said suppliers that break its rules are removed.",
          "ရိုက်တာက အဲဒီ သတ္တုတွင်းနဲ့ ချိတ်ဆက်နေတဲ့ ပေးသွင်းသူတွေ ရှိတဲ့ အမေရိကန် စတော့ဈေးကွက်ဝင် ကုမ္ပဏီ ၅၀၀ ကျော်ကို တွေ့ခဲ့ပါတယ် — Apple စာရင်းထဲက ပေးသွင်းသူတွေလည်း ပါပါတယ်။ စည်းမျဉ်း ချိုးဖောက်တဲ့ ပေးသွင်းသူတွေကို ဖယ်ရှားတယ်လို့ Apple က ပြောပါတယ်။",
          only="long", value="500+"),
        P("chip", "Today", "Inside the *AI boom*",
          "No one can say how much Myanmar tin is inside any one AI server. But the chain runs from these hills, through smelters and solder makers, to the factories that build the world's electronics.",
          "AI ဆာဗာ တစ်လုံးထဲမှာ မြန်မာ သံဖြူ ဘယ်လောက် ပါလဲဆိုတာ ဘယ်သူမှ မပြောနိုင်ပါဘူး။ ဒါပေမဲ့ ကွင်းဆက်ဟာ ဒီတောင်တန်းတွေကနေ ကျိုချက်စက်ရုံ၊ ဂဟေထုတ်လုပ်သူတွေကို ဖြတ်ပြီး ကမ္ဘာ့ အီလက်ထရောနစ် စက်ရုံတွေအထိ ရောက်ပါတယ်။"),
    ]),
    ("One mine moved the world", [
        P("ingot", "April 2023", "A price *jump*",
          "In April 2023, the Wa authorities announced they would stop all mining from August. On the news, the price of tin jumped by as much as eleven per cent.",
          "၂၀၂၃ ဧပြီလမှာ ဩဂုတ်လကစပြီး သတ္တုတူးဖော်ရေး အားလုံး ရပ်မယ်လို့ ဝ အာဏာပိုင်တွေ ကြေညာခဲ့ပါတယ်။ ဒီသတင်းကြောင့် သံဖြူဈေးဟာ ၁၁ ရာခိုင်နှုန်းအထိ ခုန်တက်သွားခဲ့ပါတယ်။",
          only="long", value="+11%"),
        P("wa", "1 August 2023", "The mine *stops*",
          "In August 2023, the Wa authorities halted all mining. They said years of wasteful mining had to end, to protect what was left and the environment.",
          "၂၀၂၃ ဩဂုတ်လမှာ ဝ အာဏာပိုင်တွေက သတ္တုတူးဖော်ရေး အားလုံးကို ရပ်ဆိုင်းခဲ့ပါတယ်။ နှစ်ပေါင်းများစွာ ဖြုန်းတီးခဲ့တဲ့ တူးဖော်မှုကို အဆုံးသတ်ပြီး ကျန်ရှိတဲ့ သယံဇာတနဲ့ သဘာဝပတ်ဝန်းကျင်ကို ကာကွယ်ဖို့ လို့ ဆိုပါတယ်။",
          sh="1"),
        W(kicker="Global shock", title="A tenth of world *supply*", focus=(-170, -50, 190, 72), focus_v=(60, -40, 150, 55), zoom=1.04,
          highlight={"Myanmar": "red"},
          markers=[{"lon": 97.5, "lat": 22.0, "label": "-10%", "dx": 20, "color": "red", "r": 16}],
          en="The International Tin Association estimated the halt took about a tenth of the world's tin ore supply off the market. Myanmar's shipments to China fell by about three quarters.",
          my="ဒီရပ်ဆိုင်းမှုကြောင့် ကမ္ဘာ့ သံဖြူသတ္တုရိုင်း ထောက်ပံ့မှုရဲ့ ဆယ်ပုံတစ်ပုံလောက် ဈေးကွက်ထဲက ပျောက်သွားတယ်လို့ နိုင်ငံတကာ သံဖြူအသင်းက ခန့်မှန်းပါတယ်။ မြန်မာက တရုတ်ကို တင်ပို့မှုဟာ လေးပုံသုံးပုံလောက် ကျဆင်းသွားပါတယ်။"),
        P("dc2", "January 2026", "A *record* price",
          "As AI data centres kept growing, tin hit a record of more than fifty-three thousand dollars a tonne in January 2026.",
          "AI ဒေတာစင်တာတွေ ဆက်ကြီးထွားလာတာနဲ့အမျှ ၂၀၂၆ ဇန်နဝါရီမှာ သံဖြူဈေးဟာ တစ်တန်ကို ဒေါ်လာ ၅၃,၀၀၀ ကျော်နဲ့ စံချိန်တင်ခဲ့ပါတယ်။",
          sh="1", value="$53,000"),
        P("wa", "2025–2026", "A slow *restart*",
          "Man Maw is slowly restarting. But Crisis Group reports that its deepest, richest seams have been flooded since 2023, and output is still well below what it was.",
          "မန်မော် သတ္တုတွင်း ဖြည်းဖြည်းချင်း ပြန်လည် စတင်နေပါပြီ။ ဒါပေမဲ့ အနက်ဆုံး၊ အကောင်းဆုံး သတ္တုကြောတွေဟာ ၂၀၂၃ ကတည်းက ရေလွှမ်းနေပြီး ထွက်ရှိမှုဟာ အရင်ကထက် အများကြီး နည်းနေသေးတယ်လို့ Crisis Group က ဖော်ပြပါတယ်။",
          only="long"),
    ]),
    ("The hidden cost", [
        P("mekong", "Downstream", "Into the *Mekong*",
          "Crisis Group reports that leaching at Man Maw has affected streams that feed the Mekong river system, raising alarm downstream in Thailand.",
          "မန်မော်က သတ္တုစစ်ထုတ်မှုတွေဟာ မဲခေါင်မြစ်ကို စီးဝင်တဲ့ ချောင်းတွေကို ထိခိုက်စေပြီး မြစ်အောက်ပိုင်း ထိုင်းနိုင်ငံမှာ စိုးရိမ်မှုတွေ ဖြစ်စေတယ်လို့ Crisis Group က ဖော်ပြပါတယ်။"),
        W(kicker="Tanintharyi", title="A tin *rush* in the south", focus=(91, 8, 106, 29), focus_v=(94, 7, 103, 21), zoom=1.06,
          highlight={"Myanmar": "#3a4d66"}, regions={"Tanintharyi": "red"},
          markers=[{"lon": DAWEI[0], "lat": DAWEI[1], "label": "Dawei", "dx": -18},
                   {"lon": RANONG[0], "lat": RANONG[1], "label": "Ranong (Thailand)", "dx": 18}],
          en="Far to the south, in Tanintharyi, a tin boom took hold after the 2021 military coup.",
          my="တောင်ဘက် အစွန်က တနင်္သာရီ ဒေသမှာတော့ ၂၀၂၁ စစ်အာဏာသိမ်းပြီးနောက် သံဖြူ တူးဖော်မှု အရှိန်အဟုန်နဲ့ တိုးလာခဲ့ပါတယ်။",
          sh="2"),
        P("tani", "Nearly 70 mines", "Almost none *licensed*",
          "Using satellite images and local reporting, Dawei Watch and Lighthouse Reports found nearly seventy tin mines there. Almost none of them has a licence or registration.",
          "ဂြိုဟ်တုဓာတ်ပုံတွေနဲ့ ဒေသခံ သတင်းယူမှုတွေ သုံးပြီး ထားဝယ်ဝေါ့ချ် (Dawei Watch) နဲ့ Lighthouse Reports က အဲဒီမှာ သံဖြူတွင်း ၇၀ နီးပါးကို တွေ့ရှိခဲ့ပါတယ်။ အားလုံးနီးပါးမှာ လိုင်စင်ရော မှတ်ပုံတင်ပါ မရှိပါဘူး။",
          sh="2", value="≈70"),
        P("forest", "Satellite analysis", "Forests *gone*",
          "Inside the mapped mine areas, 4,566 hectares of forest were lost between 2011 and 2025: more than six thousand football pitches. Nearly half of it went after 2021.",
          "မြေပုံဆွဲထားတဲ့ သတ္တုတွင်း နယ်မြေတွေထဲမှာ ၂၀၁၁ ကနေ ၂၀၂၅ အတွင်း သစ်တော ဟက်တာ ၄,၅၆၆ ပျောက်ဆုံးခဲ့ပါတယ် — ဘောလုံးကွင်း ၆,၀၀၀ ကျော်စာ ဖြစ်ပါတယ်။ အဲဒီထဲက တစ်ဝက်နီးပါးဟာ ၂၀၂၁ နောက်ပိုင်းမှာ ပျောက်ဆုံးခဲ့တာပါ။",
          sp="Inside the mapped mine areas, four thousand five hundred and sixty-six hectares of forest were lost between 2011 and 2025: more than six thousand football pitches. Nearly half of it went after 2021.",
          sh="2", value="4,566 ha"),
        P("tanip", "Protected forests", "Even where it is *protected*",
          "Reporters found tin mines even inside protected forests, including the proposed Tanintharyi National Park, home to Asian elephants, Malayan tapirs and leopards.",
          "အာရှဆင်၊ မလေး တာပီယာ (Malayan tapir) နဲ့ ကျားသစ်တွေ နေထိုင်ရာ အဆိုပြုထားတဲ့ တနင်္သာရီ အမျိုးသား ဥယျာဉ် အပါအဝင် ကာကွယ်ထားတဲ့ သစ်တောတွေထဲမှာတောင် သံဖြူတွင်းတွေကို သတင်းထောက်တွေ တွေ့ခဲ့ပါတယ်။",
          sh="2"),
        P("river", "Rivers", "Fewer *fish*",
          "Fishers and farmers told Dawei Watch that fish catches, soil quality and wildlife have all fallen as the mines spread, and the rivers carry the damage on into Thailand.",
          "သတ္တုတွင်းတွေ ပြန့်ပွားလာတာနဲ့အမျှ ငါးဖမ်းရမှု၊ မြေဆီလွှာ အရည်အသွေးနဲ့ တောရိုင်းတိရစ္ဆာန်တွေ လျော့နည်းလာတယ်လို့ တံငါသည်တွေ၊ လယ်သမားတွေက ထားဝယ်ဝေါ့ချ်ကို ပြောပါတယ်။ ထိခိုက်မှုတွေကို မြစ်တွေက ထိုင်းနိုင်ငံအထိ သယ်ဆောင်သွားပါတယ်။",
          sh="2"),
        P("river", "Local people", "Not just a *market*",
          "For the people who live here, tin is not a price on a screen. It is the river they fish in and the land they farm.",
          "ဒီမှာ နေထိုင်တဲ့ လူတွေအတွက် သံဖြူဆိုတာ ဖန်သားပြင်ပေါ်က ဈေးနှုန်း တစ်ခု မဟုတ်ပါဘူး။ သူတို့ ငါးဖမ်းတဲ့ မြစ်၊ သူတို့ စိုက်ပျိုးတဲ့ မြေ ဖြစ်ပါတယ်။",
          only="long"),
        P("river2", "Heinda mine, 2017", "No *clean water*",
          "It is not new. In 2017, a Thai human rights panel visiting the Heinda tin mine found more than five hundred villagers without clean, safe water, which they blamed on waste from the mine.",
          "ဒါဟာ အသစ်မဟုတ်ပါဘူး။ ၂၀၁၇ မှာ ဟိန္ဒါ သံဖြူတွင်းကို သွားရောက်ခဲ့တဲ့ ထိုင်း လူ့အခွင့်အရေး ကော်မရှင် အဖွဲ့က ရွာသား ၅၀၀ ကျော် သန့်ရှင်းဘေးကင်းတဲ့ ရေ မရနိုင်တာကို တွေ့ခဲ့ပါတယ်။ ရွာသားတွေက သတ္တုတွင်းက စွန့်ပစ်ပစ္စည်းတွေကို အပြစ်တင်ကြပါတယ်။",
          only="long"),
        P("ranong", "Ranong", "Through *Thailand*",
          "The ore leaves through Thailand. Thai companies bring it in through private ports in Ranong and help arrange the paperwork, before it is shipped on to China.",
          "သတ္တုရိုင်းတွေဟာ ထိုင်းနိုင်ငံကို ဖြတ်ပြီး ထွက်သွားပါတယ်။ ထိုင်း ကုမ္ပဏီတွေက ရနောင်းက ပုဂ္ဂလိက ဆိပ်ကမ်းတွေကနေ တင်သွင်းပြီး စာရွက်စာတမ်းတွေ စီစဉ်ပေးကာ တရုတ်ကို ဆက်ပို့ပါတယ်။",
          sh="2"),
        P("ranong2", "2026", "Speeding *up*",
          "And the trade is speeding up. In the first nine months of 2026 alone, the ore crossing three checkpoints next to Tanintharyi made up almost a third of all the tin ore Thailand has imported from southern Myanmar since the coup.",
          "ဒီကုန်သွယ်မှုဟာ ပိုမြန်လာနေပါတယ်။ ၂၀၂၆ ပထမ ကိုးလတည်းမှာပဲ တနင်္သာရီနဲ့ ကပ်လျက် ဂိတ် သုံးခုကို ဖြတ်ခဲ့တဲ့ သတ္တုရိုင်းဟာ အာဏာသိမ်းပြီးကတည်းက ထိုင်းက မြန်မာ တောင်ပိုင်းကနေ တင်သွင်းခဲ့သမျှ သံဖြူသတ္တုရိုင်းရဲ့ သုံးပုံတစ်ပုံနီးပါး ရှိခဲ့ပါတယ်။",
          only="long"),
        P("forest2", "A war economy", "Who *profits*",
          "The mines sit in areas held by different armed groups, and each of them seeks to profit by taxing the mines and the trucks that carry the ore.",
          "သတ္တုတွင်းတွေဟာ လက်နက်ကိုင်အဖွဲ့ အမျိုးမျိုး ထိန်းချုပ်တဲ့ နယ်မြေတွေထဲမှာ ရှိပြီး အဖွဲ့တိုင်းက သတ္တုတွင်းတွေနဲ့ သတ္တုရိုင်း သယ်တဲ့ ကားတွေဆီက အခွန်ကောက်ပြီး အကျိုးအမြတ် ရှာကြပါတယ်။"),
    ]),
    ("Who is responsible?", [
        P("wa", "Not only tin", "Minerals and *war*",
          "Tin is only one piece. Crisis Group says gold, jade and rare earths also give Myanmar's military and armed groups money and power, tying the civil war to global supply chains.",
          "သံဖြူဟာ တစ်စိတ်တစ်ပိုင်းသာ ဖြစ်ပါတယ်။ ရွှေ၊ ကျောက်စိမ်းနဲ့ ရှားပါးမြေသတ္တုတွေကလည်း မြန်မာ့ စစ်တပ်နဲ့ လက်နက်ကိုင်အဖွဲ့တွေကို ငွေနဲ့ အာဏာ ပေးပြီး ပြည်တွင်းစစ်ကို ကမ္ဘာ့ ထောက်ပံ့ရေး ကွင်းဆက်တွေနဲ့ ချိတ်ဆက်ပေးနေတယ်လို့ Crisis Group က ဆိုပါတယ်။",
          only="long"),
        P("pcb2", "The rules", "Gaps in the *rules*",
          "Europe's conflict-minerals rules cover raw metal, not finished goods like phones or servers. China's guidelines are voluntary. Thailand has proposed an origin rule from January 2027.",
          "ဥရောပရဲ့ ပဋိပက္ခ သတ္တု စည်းမျဉ်းတွေဟာ သတ္တုကုန်ကြမ်းကိုပဲ ထိန်းချုပ်ပြီး ဖုန်း၊ ဆာဗာလို ကုန်ချောတွေကို မထိန်းချုပ်ပါဘူး။ တရုတ်ရဲ့ လမ်းညွှန်ချက်တွေက မဖြစ်မနေ လိုက်နာရတာ မဟုတ်ပါဘူး။ ထိုင်းက ၂၀၂၇ ဇန်နဝါရီကစပြီး မူလအရင်းအမြစ် စည်းမျဉ်း တစ်ခု အဆိုပြုထားပါတယ်။",
          sh="2"),
        P("smelter", "A small step", "Asking *questions*",
          "Some Chinese smelters have started asking for papers showing where ore comes from and how it was mined.",
          "တရုတ် ကျိုချက်စက်ရုံ တချို့က သတ္တုရိုင်း ဘယ်ကလာလဲ၊ ဘယ်လို တူးဖော်ခဲ့လဲဆိုတဲ့ စာရွက်စာတမ်းတွေ တောင်းဆိုလာကြပါပြီ။",
          only="long"),
        P("dc", "Your turn", "The cost of a *question*",
          "AI can do a lot of good. But it is built from real materials, dug from real places, and the people who live there pay part of the price.",
          "AI ဟာ ကောင်းကျိုး အများကြီး ပေးနိုင်ပါတယ်။ ဒါပေမဲ့ အဲဒါကို တကယ့် နေရာတွေကနေ တူးဖော်ထားတဲ့ တကယ့် ပစ္စည်းတွေနဲ့ တည်ဆောက်ထားပြီး အဲဒီမှာ နေထိုင်တဲ့ လူတွေက ကုန်ကျစရိတ်ရဲ့ တစ်စိတ်တစ်ပိုင်းကို ပေးဆပ်နေရပါတယ်။"),
    ]),
]

OUTRO = [
    P("pcb", "Myanmar · AI", "Remember where it *comes from*",
      "Next time you ask an AI a question, remember the path: a data centre, a circuit board, a drop of solder, and perhaps a hillside in Myanmar.",
      "နောက်တစ်ခါ AI ကို မေးခွန်း မေးတဲ့အခါ ဒီလမ်းကြောင်းကို သတိရပါ — ဒေတာစင်တာ၊ ဆားကစ်ဘုတ်၊ ဂဟေ တစ်စက်နဲ့ မြန်မာပြည်က တောင်စောင်း တစ်ခု ဖြစ်နိုင်ပါတယ်။"),
]

# Shorts: hooks and endings that only the Shorts use
SHORTS = [
    {"id": "short-01-tin-secret-mineral", "sh": "1", "hook": "The *secret mineral* behind AI",
     "intro": P("dc", "Myanmar · AI", "Your AI has a *secret*",
                "The technology powering your AI might have a hidden environmental cost in Myanmar.",
                "သင်သုံးနေတဲ့ AI နောက်ကွယ်က နည်းပညာမှာ မြန်မာပြည်ရဲ့ မမြင်ရတဲ့ သဘာဝပတ်ဝန်းကျင် ကုန်ကျစရိတ် ရှိနေနိုင်ပါတယ်။"),
     "end": P("pcb", "Myanmar · AI", "Remember the *tin*",
              "A data centre, a circuit board, a drop of solder, and perhaps a hillside in Myanmar.",
              "ဒေတာစင်တာ၊ ဆားကစ်ဘုတ်၊ ဂဟေ တစ်စက်နဲ့ မြန်မာပြည်က တောင်စောင်း တစ်ခု ဖြစ်နိုင်ပါတယ်။"),
     "endcard_title": "The secret mineral behind AI",
     "caption": "Every AI server is held together by tin solder, and one mine in Myanmar's Wa hills once moved the world tin price. The secret mineral behind the AI revolution.",
     "hashtags": ["#Myanmar", "#AI", "#Tin", "#DataCenters", "#SupplyChain"]},
    {"id": "short-02-tin-hidden-cost", "sh": "2", "hook": "The *hidden cost* of AI",
     "intro": P("forest", "Tanintharyi, Myanmar", "Dug up for *AI*",
                "These forests in southern Myanmar are being dug up for tin: the metal that holds every AI server together.",
                "မြန်မာနိုင်ငံ တောင်ပိုင်းက ဒီသစ်တောတွေကို AI ဆာဗာတိုင်းကို ဆက်ကပ်ထားတဲ့ သတ္တု — သံဖြူ — အတွက် တူးဖော်နေကြပါတယ်။"),
     "end": P("tani", "Myanmar · AI", "The *hidden cost*",
              "AI is built from real places. In Myanmar, rivers and forests are paying the price.",
              "AI ကို တကယ့် နေရာတွေကနေ တည်ဆောက်ထားပါတယ်။ မြန်မာပြည်မှာတော့ မြစ်တွေ၊ သစ်တောတွေက ကုန်ကျစရိတ်ကို ပေးဆပ်နေရပါတယ်။"),
     "endcard_title": "The hidden cost of AI in Myanmar",
     "caption": "Nearly 70 unlicensed tin mines, 4,566 hectares of lost forest, and rivers flowing into Thailand. The hidden cost of AI's favourite metal in Myanmar.",
     "hashtags": ["#Myanmar", "#Tanintharyi", "#Tin", "#AI", "#Environment"]},
]


# ---------------------------------------------------------------- scene builders
def _line(en, my, sp=None):
    d = {"en": en, "my": my}
    s = say(sp or en)
    if s != en:
        d["say"] = s
    return d


_SIZES = {}


def _size(k):
    if k not in _SIZES:
        from PIL import Image
        from pathlib import Path
        f = Path(__file__).resolve().parent / "images" / f"c_{k}.jpg"
        if not f.exists():
            return (1600, 1000)   # not downloaded yet: treat as landscape (dry runs only)
        with Image.open(f) as im:
            _SIZES[k] = im.size
    return _SIZES[k]


def scene(sl, mode, img, credits):
    """One slide -> one scene. mode "long" (16:9) or "short" (9:16)."""
    line = _line(sl["en"], sl["my"], sl.get("sp"))
    if sl["k"] == "world":
        d = {"type": "world", "lines": [line]}
        d.update({a: b for a, b in sl.items() if a not in ("k", "en", "my", "sp", "sh", "only")})
        if "focus" in d:
            d["focus"] = list(d["focus"])
        if "focus_v" in d:
            d["focus_v"] = list(d["focus_v"])
        return d
    k = sl["k"]
    w, h = _size(k)
    a = w / h
    bg = {"src": f"{img}c_{k}.jpg", "dim": 0, "clean": True}
    if mode == "long" and a < 1.15:
        bg["fit"] = True          # portraits and old square photos: show all of it, blurred copy at the sides
    elif mode == "short" and sl.get("pos_v"):
        bg["pos"] = sl["pos_v"]   # wide photo, but hold on one spot instead of panning
    elif mode == "short" and a > 0.95:
        bg["pan"] = True          # wide photos in a tall frame: pan across
    elif sl.get("pos"):
        bg["pos"] = sl["pos"]
    c = credits.get(f"c_{k}")
    if c:
        bg.update(credit=c["short"] + " (Wikimedia Commons)", credit_full=c["full"])
    d = {"type": "view", "kicker": sl["kicker"], "title": sl["title"], "bg": bg, "lines": [line]}
    if sl.get("value"):
        d["value"] = sl["value"]
    return d
