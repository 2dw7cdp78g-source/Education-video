"""Shared by Episode 13 (long video) and Shorts pack 07 (two Shorts): Dr. Tun Lwin, Cyclone Nargis and the 2008 referendum.

Myanmar's best-known weatherman: who he was and why people knew him, how his department tracked and warned of Cyclone
Nargis in 2008, what reportedly happened to that warning while the junta prepared its constitutional referendum, the
storm itself, the vote that went ahead eight days later, and his later life. Every claim is checked in RESEARCH.md.
Photos of Dr. Tun Lwin (images/c_tl_*.jpg) were provided to the channel; all other photos are from Wikimedia Commons.

A slide is one scene with one narration line.
  k      photo key (images/c_<k>.jpg) or "world" for a map
  sh     which Shorts use it: "1" = the weatherman who saw it coming, "2" = the storm and the vote
  only   "long" keeps it out of the Shorts' cut even if sh is set; "short" keeps it out of the long video
"""

SAY = {
    # longest first wins; changes only what the voice says, never the subtitles
    "Dr. Tun Lwin": "Doctor Tohng Lu-in", "Tun Lwin": "Tohng Lu-in", "Nargis": "Nar-giss", "Labutta": "La-boot-ta", "Bogale": "Bo-ga-lay",
    "Than Shwe": "Than Shway", "Naypyidaw": "Nay-pyee-daw", "Ngazun": "Nga-zoon", "Myitsone": "Myit-sone",
    "Irrawaddy": "Irra-waddy", "Mocha": "Mo-ka", "Rakhine": "Ra-kine", "Ban Ki-moon": "Bahn Kee-moon", "La Niña": "La Neen-ya",
}


def say(text):
    for a in sorted(SAY, key=len, reverse=True):
        text = text.replace(a, SAY[a])
    return text


# map positions (lon, lat)
NGAZUN, MANDALAY, TALLAHASSEE = (95.72, 21.63), (96.08, 21.97), (-84.28, 30.44)
YANGON, NPT, LABUTTA, BOGALE = (96.16, 16.80), (96.13, 19.76), (94.76, 16.15), (95.40, 16.29)
DELHI, BAY, DELTA = (77.21, 28.61), (88.0, 13.0), (95.0, 16.0)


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
        P("tl_portrait", "Myanmar · May 2008", "The storm he *saw coming*",
          "May 2008. A cyclone is racing toward Myanmar's rice bowl, the Irrawaddy Delta. One man has been watching it for days: the country's best-known weatherman, Dr. Tun Lwin.",
          "၂၀၀၈ မေလ။ ဆိုင်ကလုန်း မုန်တိုင်းတစ်ခုဟာ မြန်မာ့ ဆန်စပါးကျီ ဖြစ်တဲ့ ဧရာဝတီ မြစ်ဝကျွန်းပေါ်ဆီ အရှိန်နဲ့ ဦးတည်လာနေပါတယ်။ လူတစ်ယောက်ကတော့ ရက်ပေါင်းများစွာ စောင့်ကြည့်နေခဲ့ပါတယ်၊ နိုင်ငံရဲ့ အကျော်ကြားဆုံး မိုးလေဝသ ပညာရှင် ဒေါက်တာ ထွန်းလွင် ပါ။"),
        P("sat0502", "Cyclone Nargis", "A warning and a *vote*",
          "This is the story of his warning, a storm that left more than 138,000 people dead or missing, and a government with something else on its mind: a vote on its new constitution.",
          "ဒါဟာ သူ့ရဲ့ သတိပေးချက်၊ လူ ၁၃၈,၀၀၀ ကျော် သေဆုံး ပျောက်ဆုံးခဲ့တဲ့ မုန်တိုင်းနဲ့ အခြားကိစ္စကိုသာ ဦးစားပေးခဲ့တဲ့ အစိုးရရဲ့ ဇာတ်လမ်း ဖြစ်ပါတယ်။ အဲဒီကိစ္စကတော့ ဖွဲ့စည်းပုံ အခြေခံဥပဒေသစ်အတွက် ဆန္ဒခံယူပွဲ ပါ။",
          sp="This is the story of his warning, a storm that left more than a hundred and thirty-eight thousand people dead or missing, and a government with something else on its mind: a vote on its new constitution."),
    ]),
    ("The people's weatherman", [
        W(kicker="Born 1948", title="From a village near *Mandalay*", focus=(91, 14, 102, 27), focus_v=(92, 12, 101, 28), zoom=1.06,
          highlight={"Myanmar": "#62789a"}, regions={"Mandalay": "gold"},
          markers=[{"lon": NGAZUN[0], "lat": NGAZUN[1], "label": "Ngazun", "dx": -18, "color": "red"},
                   {"lon": MANDALAY[0], "lat": MANDALAY[1], "label": "Mandalay", "dx": 18}],
          en="Tun Lwin was born in 1948 in a small village in Ngazun township, south-west of Mandalay.",
          my="ထွန်းလွင်ဟာ ၁၉၄၈ ခုနှစ်မှာ မန္တလေးရဲ့ အနောက်တောင်ဘက် ငါန်းဇွန် မြို့နယ်က ရွာလေး တစ်ရွာမှာ မွေးဖွားခဲ့ပါတယ်။",
          only="long"),
        P("mandalay", "1965 · age 17", "A life with the *weather*",
          "He grew up in the royal city of Mandalay. In 1965, at just seventeen, he joined the Department of Meteorology and Hydrology. He would stay for forty-four years.",
          "မန္တလေး ရွှေမြို့တော်မှာ ကြီးပြင်းခဲ့ပါတယ်။ ၁၉၆၅ ခုနှစ်၊ အသက် ၁၇ နှစ်မှာပဲ မိုးလေဝသနှင့် ဇလဗေဒ ညွှန်ကြားမှု ဦးစီးဌာနမှာ စတင် အလုပ်ဝင်ခဲ့ပါတယ်။ အဲဒီမှာ နှစ်ပေါင်း ၄၄ နှစ် တာဝန်ထမ်းဆောင်ခဲ့ပါတယ်။",
          only="long"),
        W(kicker="Florida State University", title="Trained in *America*", focus=(-130, -10, 130, 62), focus_v=(-100, -20, 110, 65), zoom=1.03,
          highlight={"Myanmar": "red", "United States of America": "gold"},
          markers=[{"lon": TALLAHASSEE[0], "lat": TALLAHASSEE[1], "label": "Florida", "dx": 18},
                   {"lon": 96.0, "lat": 20.0, "label": "Myanmar", "dx": -18, "color": "red"}],
          arcs=[{"from": [96.0, 20.0], "to": list(TALLAHASSEE), "color": "white"}],
          en="He earned a master's degree in meteorology at Florida State University in the United States, and rose to lead his department as Director-General.",
          my="အမေရိကန်နိုင်ငံ ဖလော်ရီဒါ ပြည်နယ် တက္ကသိုလ်မှာ မိုးလေဝသ ပညာနဲ့ မဟာဘွဲ့ ရခဲ့ပြီး နောက်ပိုင်းမှာ ဌာနရဲ့ ညွှန်ကြားရေးမှူးချုပ် ဖြစ်လာခဲ့ပါတယ်။",
          only="long"),
        P("tl_smile", "Every night on TV", "The face of the *weather*",
          "For millions of people, he was the face of the weather. His forecasts ran on state television every night, just before the evening movie. Some viewers grumbled, but everyone knew him.",
          "လူ သန်းပေါင်းများစွာအတွက် သူဟာ မိုးလေဝသရဲ့ မျက်နှာ ဖြစ်ခဲ့ပါတယ်။ ညစဉ် ရုပ်ရှင် မပြခင်မှာ နိုင်ငံပိုင် ရုပ်မြင်သံကြားကနေ မိုးလေဝသ ခန့်မှန်းချက်တွေ ထုတ်ပြန်ခဲ့ပါတယ်။ တချို့ ကြည့်ရှုသူတွေ ညည်းညူကြပေမယ့် သူ့ကို လူတိုင်း သိကြပါတယ်။",
          sh="1"),
        P("village", "Books for everyone", "Science in plain *Burmese*",
          "He also wrote books that explained science in plain Burmese. One, The Girl Called La Niña, won a national literary award for science in 2007.",
          "သိပ္ပံပညာကို နားလည်လွယ်တဲ့ မြန်မာစကားနဲ့ ရှင်းပြတဲ့ စာအုပ်တွေကိုလည်း ရေးသားခဲ့ပါတယ်။ လာနီညာ လို့ခေါ်တဲ့ မိန်းကလေး စာအုပ်ဟာ ၂၀၀၇ မှာ သုတစွယ်စုံ စာပေဆုရဲ့ သိပ္ပံဆုကို ရရှိခဲ့ပါတယ်။",
          only="long"),
    ]),
    ("The storm forms", [
        P("sat0501", "27 April 2008", "A storm *is born*",
          "On the twenty-seventh of April 2008, a storm formed in the Bay of Bengal. It was named Nargis.",
          "၂၀၀၈ ဧပြီ ၂၇ ရက်နေ့မှာ ဘင်္ဂလားပင်လယ်အော်ထဲမှာ မုန်တိုင်းတစ်ခု ဖြစ်ပေါ်လာခဲ့ပါတယ်။ အဲဒီ မုန်တိုင်းကို နာဂစ် လို့ အမည်ပေးခဲ့ပါတယ်။",
          only="long"),
        W(kicker="Bay of Bengal", title="Turning toward *Myanmar*", focus=(78, 5, 102, 26), focus_v=(81, 0, 103, 27), zoom=1.05,
          highlight={"Myanmar": "red", "India": "#3a4d66", "Bangladesh": "#3a4d66"},
          markers=[{"lon": BAY[0], "lat": BAY[1], "label": "Bay of Bengal", "dy": 30},
                   {"lon": DELTA[0], "lat": DELTA[1], "label": "Irrawaddy Delta", "dy": 44, "dx": -10, "color": "red"}],
          arcs=[{"from": list(BAY), "to": list(DELTA), "color": "white"}],
          en="At first it drifted north. Then it turned east, straight toward Myanmar, and on the first of May it grew rapidly stronger.",
          my="အစပိုင်းမှာ မြောက်ဘက်ကို ဖြည်းဖြည်း ရွေ့လာပါတယ်။ ပြီးတော့ အရှေ့ဘက် မြန်မာနိုင်ငံဆီ တည့်တည့် လှည့်လာပြီး မေလ ၁ ရက်နေ့မှာ အရှိန်အဟုန်နဲ့ ပြင်းထန်လာခဲ့ပါတယ်။"),
        P("envisat", "Very severe cyclone", "Ferocious *winds*",
          "By the time it reached the coast, the US Joint Typhoon Warning Center estimated its winds at about 215 kilometres an hour.",
          "ကမ်းရိုးတန်းကို ရောက်ချိန်မှာ အမေရိကန် ပူးတွဲ တိုင်ဖွန်း သတိပေးရေး စင်တာက လေတိုက်နှုန်းကို တစ်နာရီ ကီလိုမီတာ ၂၁၅ လောက်လို့ ခန့်မှန်းခဲ့ပါတယ်။",
          sp="By the time it reached the coast, the US Joint Typhoon Warning Center estimated its winds at about two hundred and fifteen kilometres an hour.",
          value="215 km/h", only="long"),
    ]),
    ("The warning", [
        P("tl_white", "Satellite images", "Watching *every 30 minutes*",
          "Tun Lwin's team was tracking it closely. In his memoir he wrote that they received satellite images every thirty minutes from a regional weather centre in Singapore.",
          "ထွန်းလွင်ရဲ့ အဖွဲ့ဟာ မုန်တိုင်းကို အနီးကပ် စောင့်ကြည့်နေခဲ့ပါတယ်။ စင်္ကာပူက ဒေသဆိုင်ရာ မိုးလေဝသ စင်တာကနေ မိနစ် ၃၀ တိုင်း ဂြိုဟ်တုဓာတ်ပုံတွေ ရရှိခဲ့တယ်လို့ သူ့ အမှတ်တရ စာအုပ်မှာ ရေးသားခဲ့ပါတယ်။",
          only="long"),
        P("screen", "Six days ahead", "The warnings *went out*",
          "According to the World Meteorological Organization, his department began sending out warnings about six days before the storm hit land.",
          "ကမ္ဘာ့ မိုးလေဝသ အဖွဲ့ရဲ့ အဆိုအရ သူ့ ဌာနဟာ မုန်တိုင်း ကုန်းတွင်းကို မဝင်ခင် ခြောက်ရက်လောက်ကတည်းက သတိပေးချက်တွေ စတင် ထုတ်ပြန်ခဲ့ပါတယ်။",
          sh="1", value="6 days"),
        W(kicker="India's warning", title="*48 hours* notice", focus=(68, 3, 106, 38), focus_v=(70, -2, 108, 36), zoom=1.04,
          highlight={"India": "gold", "Myanmar": "red"},
          markers=[{"lon": DELHI[0], "lat": DELHI[1], "label": "New Delhi", "dx": 18},
                   {"lon": NPT[0], "lat": NPT[1], "label": "Naypyidaw", "dx": -18, "dy": 44, "color": "red"}],
          arcs=[{"from": list(DELHI), "to": list(NPT), "color": "white"}],
          en="India's weather service says it also gave Myanmar forty-eight hours' warning of where the cyclone would come ashore.",
          my="အိန္ဒိယ မိုးလေဝသ ဌာနကလည်း မုန်တိုင်း ဘယ်နေရာ ကမ်းတက်မလဲဆိုတာကို မြန်မာနိုင်ငံကို ၄၈ နာရီ ကြိုတင် သတိပေးခဲ့တယ်လို့ ဆိုပါတယ်။",
          only="long"),
        P("hluttaw", "Naypyidaw", "Eyes on the *referendum*",
          "But in Naypyidaw, the generals' new capital, attention was elsewhere. Eight days after the storm, the country was due to vote on a new constitution written under military rule.",
          "ဒါပေမဲ့ စစ်ခေါင်းဆောင်တွေရဲ့ မြို့တော်သစ် နေပြည်တော်မှာတော့ အာရုံက တခြားဆီ ရောက်နေပါတယ်။ မုန်တိုင်း ဝင်ပြီး ရှစ်ရက်အကြာမှာ စစ်အုပ်ချုပ်ရေးအောက် ရေးဆွဲထားတဲ့ ဖွဲ့စည်းပုံ အခြေခံဥပဒေသစ်အတွက် ဆန္ဒမဲ ပေးရမှာ ဖြစ်ပါတယ်။",
          only="long"),
        P("tl_portrait", "Reported by the Irrawaddy", "\"Don't create *panic*\"",
          "According to sources quoted by the Irrawaddy news magazine, Tun Lwin suggested that state media carry the warning more widely. His superiors reportedly told him: don't create public panic ahead of the referendum.",
          "ဧရာဝတီ သတင်းမဂ္ဂဇင်းက ကိုးကားတဲ့ သတင်းရင်းမြစ်တွေအရ ထွန်းလွင်က သတိပေးချက်ကို နိုင်ငံပိုင် မီဒီယာမှာ ပိုကျယ်ကျယ်ပြန့်ပြန့် ထုတ်ပြန်ဖို့ အကြံပြုခဲ့ပါတယ်။ အထက်လူကြီးတွေက ဆန္ဒခံယူပွဲ မတိုင်ခင် ပြည်သူတွေ ထိတ်လန့်အောင် မလုပ်နဲ့ လို့ ပြောခဲ့တယ်လို့ ဆိုပါတယ်။",
          sh="1"),
        P("laputta", "Page 15", "A warning *buried*",
          "On the day the storm hit, the warning in the state newspaper, the New Light of Myanmar, appeared on page fifteen. In the delta, it was largely ignored, by local people and by the authorities.",
          "မုန်တိုင်း ဝင်တဲ့နေ့မှာ နိုင်ငံပိုင် မြန်မာ့အလင်း သတင်းစာရဲ့ သတိပေးချက်ဟာ စာမျက်နှာ ၁၅ မှာ ပါခဲ့ပါတယ်။ မြစ်ဝကျွန်းပေါ်မှာတော့ ဒေသခံတွေရော အာဏာပိုင်တွေကပါ အလေးအနက် မထားခဲ့ကြပါဘူး။",
          sh="1", pos_v="30% center"),
    ]),
    ("Landfall", [
        W(kicker="2 May 2008", title="Landfall in the *delta*", focus=(92, 14, 99.5, 20), focus_v=(92.5, 10.5, 99.5, 20.5), zoom=1.05,
          highlight={"Myanmar": "#62789a"}, regions={"Ayeyarwady": "red", "Yangon": "gold"},
          markers=[{"lon": LABUTTA[0], "lat": LABUTTA[1], "label": "Labutta", "dx": -18},
                   {"lon": BOGALE[0], "lat": BOGALE[1], "label": "Bogale", "dy": 34},
                   {"lon": YANGON[0], "lat": YANGON[1], "label": "Yangon", "dx": 18}],
          en="On the second of May, Nargis came ashore in the Irrawaddy Delta at full strength, then swept east toward Yangon.",
          my="မေလ ၂ ရက်နေ့မှာ နာဂစ်ဟာ အပြင်းထန်ဆုံး အခြေအနေနဲ့ ဧရာဝတီ မြစ်ဝကျွန်းပေါ်ကို ဝင်ရောက်ပြီး ရန်ကုန်ဘက်ကို ဖြတ်တိုက်ခဲ့ပါတယ်။",
          only="long"),
        P("palms", "Storm surge", "A wall of *seawater*",
          "The wind was only part of it. A storm surge, seawater pushed ashore by the storm, rose up to about five metres and swept some forty kilometres up the delta.",
          "လေပြင်းက တစ်စိတ်တစ်ပိုင်းသာ ဖြစ်ပါတယ်။ မုန်တိုင်းက တွန်းပို့လိုက်တဲ့ ပင်လယ်ရေ လှိုင်းလုံးကြီးဟာ ငါးမီတာလောက်အထိ မြင့်တက်ပြီး မြစ်ဝကျွန်းပေါ်ထဲ ကီလိုမီတာ ၄၀ လောက်အထိ ဝင်ရောက်ခဲ့ပါတယ်။",
          only="long"),
        P("flood1", "Low and flat", "Nowhere to *run*",
          "The delta is flat and low, cut by hundreds of rivers and creeks. For many villages, there was nowhere higher to go.",
          "မြစ်ဝကျွန်းပေါ်ဟာ နိမ့်ပြီး ပြန့်ပြူးပါတယ်။ မြစ်ချောင်း ရာပေါင်းများစွာ ဖြတ်စီးနေပါတယ်။ ရွာအများအပြားအတွက် ပိုမြင့်တဲ့ နေရာ ဆိုတာ မရှိခဲ့ပါဘူး။",
          only="long"),
        P("flood2", "Labutta and Bogale", "Towns *flattened*",
          "In Labutta, state television said three quarters of the buildings collapsed. In Bogale alone, at least ten thousand people were reported dead.",
          "လပွတ္တာမှာ အဆောက်အအုံ လေးပုံသုံးပုံ ပြိုကျခဲ့တယ်လို့ နိုင်ငံပိုင် ရုပ်မြင်သံကြားက ဖော်ပြခဲ့ပါတယ်။ ဘိုကလေး တစ်မြို့တည်းမှာတင် အနည်းဆုံး လူ တစ်သောင်း သေဆုံးခဲ့တယ်လို့ သတင်းရရှိခဲ့ပါတယ်။",
          only="long"),
        P("deltasat", "The toll", "Dead or *missing*",
          "The official count: 84,537 dead and 53,836 missing. The United Nations said one and a half million people were severely affected.",
          "တရားဝင် စာရင်းအရ လူ ၈၄,၅၃၇ ဦး သေဆုံးပြီး ၅၃,၈၃၆ ဦး ပျောက်ဆုံးခဲ့ပါတယ်။ လူ သန်း ၁.၅ သန်း ပြင်းပြင်းထန်ထန် ထိခိုက်ခဲ့တယ်လို့ ကုလသမဂ္ဂက ဆိုပါတယ်။",
          sp="The official count: eighty-four thousand five hundred and thirty-seven dead, and fifty-three thousand eight hundred and thirty-six missing. The United Nations said one and a half million people were severely affected.",
          sh="12", value="138,373"),
        P("malteser", "Millions homeless", "The worst in *17 years*",
          "Foreign aid workers estimated that two to three million people lost their homes. It was the deadliest cyclone in the northern Indian Ocean since the Bangladesh cyclone of 1991.",
          "အိုးအိမ်မဲ့ ဖြစ်သွားသူ နှစ်သန်းကနေ သုံးသန်းအထိ ရှိတယ်လို့ နိုင်ငံခြား ကယ်ဆယ်ရေး ဝန်ထမ်းတွေက ခန့်မှန်းခဲ့ကြပါတယ်။ ၁၉၉၁ ဘင်္ဂလားဒေ့ရှ် ဆိုင်ကလုန်းပြီးနောက် အိန္ဒိယ သမုဒ္ဒရာ မြောက်ပိုင်းမှာ အသေအပျောက် အများဆုံး ဆိုင်ကလုန်း ဖြစ်ခဲ့ပါတယ်။",
          only="long"),
    ]),
    ("The vote goes on", [
        P("aidtruck", "7 May 2008", "Relief, *slowly*",
          "Relief was let in slowly. Flights carrying UN supplies from Italy were allowed to land on the seventh of May, five days after the storm. Meanwhile, state television kept showing Senior General Than Shwe ceremonially handing out relief supplies.",
          "ကယ်ဆယ်ရေးကို ဖြည်းဖြည်းချင်းသာ ခွင့်ပြုခဲ့ပါတယ်။ အီတလီကနေ ကုလသမဂ္ဂ ပစ္စည်းတွေ တင်ဆောင်လာတဲ့ လေယာဉ်တွေကို မုန်တိုင်း ဝင်ပြီး ငါးရက်အကြာ မေလ ၇ ရက်နေ့မှာ ဆင်းသက်ခွင့် ပေးခဲ့ပါတယ်။ အဲဒီအချိန်မှာ နိုင်ငံပိုင် ရုပ်မြင်သံကြားက ဗိုလ်ချုပ်မှူးကြီး သန်းရွှေ ကယ်ဆယ်ရေး ပစ္စည်းတွေ အခမ်းအနားနဲ့ ပေးအပ်နေတဲ့ ပုံတွေကို အဆက်မပြတ် ပြသနေခဲ့ပါတယ်။",
          only="long"),
        P("pathein", "1947 · 1974 · 2008", "A *third* constitution",
          "Myanmar had two constitutions before: one at independence in 1947, and one in 1974. Both were suspended after military coups. This third one had been drafted under military rule.",
          "မြန်မာနိုင်ငံမှာ အရင်က ဖွဲ့စည်းပုံ အခြေခံဥပဒေ နှစ်ခု ရှိခဲ့ပါတယ်။ ၁၉၄၇ လွတ်လပ်ရေး ရချိန်က တစ်ခုနဲ့ ၁၉၇၄ က တစ်ခု ဖြစ်ပါတယ်။ နှစ်ခုစလုံးကို စစ်အာဏာသိမ်းမှုတွေ အပြီးမှာ ဆိုင်းငံ့ခဲ့ပါတယ်။ ဒီ တတိယ အခြေခံဥပဒေကိုတော့ စစ်အုပ်ချုပ်ရေးအောက်မှာ ရေးဆွဲခဲ့တာပါ။",
          only="long"),
        P("carry", "10 May 2008", "The vote *goes ahead*",
          "And the referendum? The junta went ahead with it on the tenth of May, just eight days after the storm.",
          "ဒါဆိုရင် ဆန္ဒခံယူပွဲကော။ စစ်အစိုးရဟာ မုန်တိုင်း ဝင်ပြီး ရှစ်ရက်အကြာ မေလ ၁၀ ရက်နေ့မှာ ဆက်လက် ကျင်းပခဲ့ပါတယ်။",
          sh="2"),
        W(kicker="Postponed to 24 May", title="Only the *worst-hit* areas", focus=(92, 14, 99.5, 21), focus_v=(92.5, 11, 99.5, 21.5), zoom=1.05,
          highlight={"Myanmar": "#62789a"}, regions={"Ayeyarwady": "red", "Yangon": "gold"},
          markers=[{"lon": YANGON[0], "lat": YANGON[1], "label": "Yangon", "dx": 18},
                   {"lon": 94.9, "lat": 17.2, "label": "Ayeyarwady", "dx": -18, "color": "red"}],
          en="It delayed the vote only in the worst-hit areas: forty-seven townships in the Yangon and Irrawaddy divisions voted two weeks later, on the twenty-fourth of May.",
          my="အဆိုးဆုံး ထိခိုက်ခဲ့တဲ့ နေရာတွေမှာသာ ရွှေ့ဆိုင်းခဲ့ပါတယ်။ ရန်ကုန်နဲ့ ဧရာဝတီ တိုင်းက မြို့နယ် ၄၇ မြို့နယ်ဟာ နှစ်ပတ်အကြာ မေလ ၂၄ ရက်နေ့မှာ ဆန္ဒမဲ ပေးခဲ့ကြပါတယ်။",
          sh="2"),
        P("heli", "United Nations", "\"Postpone it\" · *No*",
          "UN Secretary-General Ban Ki-moon asked the junta to postpone the whole vote and focus on the national tragedy. It refused.",
          "ကုလသမဂ္ဂ အတွင်းရေးမှူးချုပ် ဘန်ကီမွန်က ဆန္ဒခံယူပွဲ တစ်ခုလုံးကို ရွှေ့ဆိုင်းပြီး အမျိုးသား ဘေးအန္တရာယ်ကို အာရုံစိုက်ဖို့ တောင်းဆိုခဲ့ပါတယ်။ စစ်အစိုးရက ငြင်းပယ်ခဲ့ပါတယ်။",
          sh="2"),
        P("tents", "Survivors waiting", "Aid *held back*",
          "Nine days after the cyclone, the generals were still refusing visas to most foreign aid workers. Critics said the vote also pulled resources away from relief, and that in some places survivors sheltering in schools were moved out to make way for polling stations.",
          "မုန်တိုင်း ဝင်ပြီး ကိုးရက်အကြာမှာတောင် စစ်ခေါင်းဆောင်တွေက နိုင်ငံခြား ကယ်ဆယ်ရေး ဝန်ထမ်း အများစုကို ဗီဇာ ငြင်းဆန်နေဆဲ ဖြစ်ပါတယ်။ ဆန္ဒခံယူပွဲက ကယ်ဆယ်ရေး အရင်းအမြစ်တွေကို လွှဲယူသွားတယ်၊ တချို့နေရာတွေမှာ စာသင်ကျောင်းတွေမှာ ခိုလှုံနေတဲ့ ဘေးသင့်သူတွေကို မဲရုံအတွက် ဖယ်ရှားခဲ့တယ်လို့ ဝေဖန်သူတွေက ဆိုပါတယ်။",
          only="long"),
        P("wfptent", "15 May 2008", "Voted *yes*",
          "On the fifteenth of May, while many survivors were still waiting for help, the junta announced that 92.4 per cent had voted yes. Opponents alleged fraud, including ballots marked in advance.",
          "မေလ ၁၅ ရက်နေ့၊ ဘေးသင့်သူ အများအပြား အကူအညီကို စောင့်နေဆဲ အချိန်မှာ ထောက်ခံမဲ ၉၂.၄ ရာခိုင်နှုန်း ရရှိတယ်လို့ စစ်အစိုးရက ကြေညာခဲ့ပါတယ်။ ကြိုတင် အမှတ်ခြစ်ထားတဲ့ မဲစာရွက်တွေ အပါအဝင် မဲလိမ်မှုတွေ ရှိတယ်လို့ အတိုက်အခံတွေက စွပ်စွဲခဲ့ကြပါတယ်။",
          sp="On the fifteenth of May, while many survivors were still waiting for help, the junta announced that ninety-two point four per cent had voted yes. Opponents alleged fraud, including ballots marked in advance.",
          sh="2", value="92.4%"),
        P("wfpheli", "End of May", "The *final* count",
          "When the final count was announced at the end of May, the official result was 93.82 per cent yes, on a turnout of 98 per cent.",
          "မေလကုန်မှာ နောက်ဆုံး ရလဒ်ကို ကြေညာတဲ့အခါ တရားဝင် ရလဒ်က ထောက်ခံမဲ ၉၃.၈၂ ရာခိုင်နှုန်း၊ မဲပေးသူ ၉၈ ရာခိုင်နှုန်း ဖြစ်ပါတယ်။",
          sp="When the final count was announced at the end of May, the official result was ninety-three point eight two per cent yes, on a turnout of ninety-eight per cent.",
          only="long", value="93.82%"),
        P("hluttaw", "The 2008 constitution", "Seats for the *army*",
          "The new constitution reserved a quarter of the seats in parliament for serving military officers, and put the ministries of defence, home affairs and border affairs under the army's control.",
          "ဖွဲ့စည်းပုံ အခြေခံဥပဒေသစ်က လွှတ်တော် ကိုယ်စားလှယ် နေရာ လေးပုံတစ်ပုံကို တပ်မတော် အရာရှိတွေအတွက် ချန်ထားပြီး ကာကွယ်ရေး ပြည်ထဲရေး နယ်ခြားရေးရာ ဝန်ကြီးဌာနတွေကို စစ်တပ်ရဲ့ ထိန်းချုပ်မှုအောက် ထားခဲ့ပါတယ်။",
          sh="2", value="25%", pos_v="left center"),
        P("thanshwe", "23 May 2008", "Help *finally* allowed in",
          "Only on the twenty-third of May, after Ban Ki-moon met the junta leader, Senior General Than Shwe, did the generals agree to let in aid workers of every nationality.",
          "မေလ ၂၃ ရက်နေ့၊ ဘန်ကီမွန်နဲ့ စစ်ခေါင်းဆောင် ဗိုလ်ချုပ်မှူးကြီး သန်းရွှေ တွေ့ဆုံပြီးမှသာ နိုင်ငံအားလုံးက ကယ်ဆယ်ရေး ဝန်ထမ်းတွေကို ဝင်ခွင့်ပြုဖို့ စစ်ခေါင်းဆောင်တွေ သဘောတူခဲ့ပါတယ်။",
          only="long"),
    ]),
    ("After the storm", [
        P("tl_white", "Criticised, then commended", "Judged *fairly*",
          "Tun Lwin was criticised at first. Later he was commended for his forecast and his fast warning, given the limited resources and political bureaucracy he worked under.",
          "ထွန်းလွင်ဟာ အစပိုင်းမှာ ဝေဖန်ခံခဲ့ရပါတယ်။ နောက်ပိုင်းမှာတော့ အရင်းအမြစ် နည်းပါးမှုနဲ့ နိုင်ငံရေး ဗျူရိုကရေစီ အခက်အခဲတွေကြားက သူ့ရဲ့ ခန့်မှန်းချက်နဲ့ မြန်ဆန်တဲ့ သတိပေးချက်အတွက် ချီးကျူးခံခဲ့ရပါတယ်။",
          only="long"),
        P("farmer", "After 2009", "Still *warning*",
          "He retired in 2009, but kept working: as an adviser to a regional early-warning system based in Thailand, and to the Myanmar Red Cross and aid agencies.",
          "၂၀၀၉ မှာ အငြိမ်းစား ယူခဲ့ပေမယ့် ဆက်လက် လုပ်ဆောင်ခဲ့ပါတယ်။ ထိုင်းနိုင်ငံ အခြေစိုက် ဒေသဆိုင်ရာ ဘေးအန္တရာယ် ကြိုတင်သတိပေးရေး စနစ်နဲ့ မြန်မာနိုင်ငံ ကြက်ခြေနီ အသင်း၊ ကူညီရေး အဖွဲ့တွေရဲ့ အကြံပေး အဖြစ် ဆောင်ရွက်ခဲ့ပါတယ်။",
          only="long"),
        P("tl_smile", "Free on Facebook", "The *people's* weatherman",
          "Through Myanmar Climate Change Watch, he posted free forecasts on Facebook for anyone to read. That is why many called him the people's weatherman.",
          "မြန်မာ့ ရာသီဥတု ပြောင်းလဲမှု စောင့်ကြည့်ရေး အဖွဲ့ကနေ ဖေ့စ်ဘွတ်ခ်ပေါ်မှာ မိုးလေဝသ ခန့်မှန်းချက်တွေကို အခမဲ့ တင်ပေးခဲ့ပါတယ်။ ဒါကြောင့် လူအများက သူ့ကို ပြည်သူ့ မိုးလေဝသ ဆရာ လို့ ခေါ်ကြပါတယ်။",
          only="long"),
        P("green", "2011", "Giving *back*",
          "In 2011 he set up the Tun Lwin Foundation. He kept giving talks, writing for newspapers and speaking on radio and television, to help people understand the weather and the climate.",
          "၂၀၁၁ မှာ ထွန်းလွင် ဖောင်ဒေးရှင်းကို တည်ထောင်ခဲ့ပါတယ်။ ပြည်သူတွေ မိုးလေဝသနဲ့ ရာသီဥတုကို နားလည်အောင် ဟောပြောပွဲတွေ၊ သတင်းစာ ဆောင်းပါးတွေ၊ ရေဒီယိုနဲ့ ရုပ်မြင်သံကြား အစီအစဉ်တွေကနေ ဆက်လက် ပညာပေးခဲ့ပါတယ်။",
          only="long"),
        P("cart", "2015", "*Nargis* and I",
          "In 2015 he published a memoir, Nargis and I. Its message was simple: learn from what went wrong.",
          "၂၀၁၅ မှာ နာဂစ်နဲ့ ကျွန်တော် ဆိုတဲ့ အမှတ်တရ စာအုပ်ကို ထုတ်ဝေခဲ့ပါတယ်။ စာအုပ်ရဲ့ သတင်းစကားက ရိုးရှင်းပါတယ်၊ မှားယွင်းခဲ့တာတွေကနေ သင်ခန်းစာ ယူပါ။",
          only="long"),
        P("myitsone", "Myitsone", "A voice for the *river*",
          "He spoke up for nature too. Of the Myitsone dam, planned where the Irrawaddy begins, he said in 2017: I cannot accept any dam project on the Irrawaddy River.",
          "သဘာဝ ပတ်ဝန်းကျင်အတွက်လည်း ထုတ်ဖော် ပြောဆိုခဲ့ပါတယ်။ ဧရာဝတီမြစ် စတင်ရာ မြစ်ဆုံမှာ ဆောက်မယ့် ဆည်စီမံကိန်းအကြောင်း ၂၀၁၇ မှာ ဧရာဝတီမြစ်ပေါ်က ဘယ်ဆည် စီမံကိန်းကိုမှ လက်မခံနိုင်ဘူး လို့ ပြောခဲ့ပါတယ်။",
          only="long"),
        P("yu", "2018 · 2019", "A doctor *at seventy*",
          "In 2018, at seventy, he earned a PhD from Yangon University. He died in Yangon on the fourth of November 2019, aged seventy-one.",
          "၂၀၁၈ ခုနှစ်၊ အသက် ၇၀ မှာ ရန်ကုန် တက္ကသိုလ်က ပါရဂူဘွဲ့ ရရှိခဲ့ပါတယ်။ ၂၀၁၉ နိုဝင်ဘာ ၄ ရက်နေ့မှာ အသက် ၇၁ နှစ်အရွယ်နဲ့ ရန်ကုန်မှာ ကွယ်လွန်ခဲ့ပါတယ်။",
          only="long"),
    ]),
    ("The lesson", [
        P("village", "May 2023", "Storms *still come*",
          "Fifteen years later, in May 2023, Cyclone Mocha struck Rakhine State. The storms have not stopped, and neither has the need for warnings that people can hear and act on.",
          "ဆယ့်ငါးနှစ်အကြာ ၂၀၂၃ မေလမှာ မိုခါ ဆိုင်ကလုန်းက ရခိုင်ပြည်နယ်ကို တိုက်ခတ်ခဲ့ပါတယ်။ မုန်တိုင်းတွေ မရပ်သေးသလို ပြည်သူတွေ ကြားသိပြီး လိုက်နာ ဆောင်ရွက်နိုင်တဲ့ သတိပေးချက်တွေရဲ့ လိုအပ်ချက်လည်း မရပ်သေးပါဘူး။",
          only="long"),
        P("tl_portrait", "The lesson", "A warning must *reach people*",
          "Dr. Tun Lwin saw the storm coming. But a forecast only saves lives if it reaches the people in its path, and if those in power let it.",
          "ဒေါက်တာ ထွန်းလွင်ဟာ မုန်တိုင်း လာမယ်ဆိုတာ မြင်ခဲ့ပါတယ်။ ဒါပေမဲ့ ခန့်မှန်းချက်တစ်ခုဟာ ဘေးကြုံမယ့် ပြည်သူတွေဆီ ရောက်မှ၊ အာဏာရှိသူတွေက ရောက်ခွင့်ပေးမှသာ အသက်တွေကို ကယ်တင်နိုင်ပါတယ်။",
          only="long"),
    ]),
]

OUTRO = [
    P("tl_smile", "Myanmar · Nargis", "Remember the *weatherman*",
      "Remember Dr. Tun Lwin, the people's weatherman. And remember Nargis: a warning is only as strong as the freedom to hear it.",
      "ပြည်သူ့ မိုးလေဝသ ဆရာ ဒေါက်တာ ထွန်းလွင်ကို သတိရပါ။ နာဂစ်ကိုလည်း သတိရပါ၊ သတိပေးချက်တစ်ခုရဲ့ အစွမ်းဟာ ကြားသိခွင့် လွတ်လပ်မှုအပေါ်မှာ မူတည်ပါတယ်။"),
]

# Shorts: hooks and endings that only the Shorts use
SHORTS = [
    {"id": "short-01-tun-lwin-weatherman", "sh": "1", "hook": "He *saw Nargis coming*",
     "intro": P("sat0502", "Myanmar · 2008", "He saw it *coming*",
                "In 2008, Myanmar's best-known weatherman saw a deadly cyclone coming. Here is what happened to his warning.",
                "၂၀၀၈ မှာ မြန်မာ့ အကျော်ကြားဆုံး မိုးလေဝသ ပညာရှင်က သေစေနိုင်တဲ့ မုန်တိုင်း လာမယ်ဆိုတာ မြင်ခဲ့ပါတယ်။ သူ့ သတိပေးချက် ဘာဖြစ်သွားလဲ ကြည့်ရအောင်။"),
     "end": P("tl_portrait", "Dr. Tun Lwin", "The *people's* weatherman",
              "Dr. Tun Lwin saw the storm coming. A warning only saves lives if it is allowed to reach people.",
              "ဒေါက်တာ ထွန်းလွင်ဟာ မုန်တိုင်း လာမယ်ဆိုတာ မြင်ခဲ့ပါတယ်။ သတိပေးချက်ဟာ ပြည်သူတွေဆီ ရောက်ခွင့်ရမှသာ အသက်တွေကို ကယ်နိုင်ပါတယ်။"),
     "endcard_title": "The weatherman who saw Nargis coming",
     "caption": "Dr. Tun Lwin, Myanmar's best-known weatherman, warned of Cyclone Nargis days ahead. Here is what reportedly happened to his warning.",
     "hashtags": ["#Myanmar", "#Nargis", "#TunLwin", "#Weather", "#History"]},
    {"id": "short-02-nargis-and-the-vote", "sh": "2", "hook": "The *storm* and the vote",
     "intro": P("flood1", "Myanmar · May 2008", "A storm, then a *vote*",
                "A cyclone left more than 138,000 people dead or missing. Eight days later, the generals held a vote anyway.",
                "မုန်တိုင်းတစ်ခုကြောင့် လူ ၁၃၈,၀၀၀ ကျော် သေဆုံး ပျောက်ဆုံးခဲ့ပါတယ်။ ရှစ်ရက်အကြာမှာ စစ်ခေါင်းဆောင်တွေက ဆန္ဒခံယူပွဲကို ဆက်ကျင်းပခဲ့ပါတယ်။",
                sp="A cyclone left more than a hundred and thirty-eight thousand people dead or missing. Eight days later, the generals held a vote anyway."),
     "end": P("tents", "Nargis · 2008", "The storm and the *vote*",
              "While the delta was still waiting for help, the generals got the constitution they wanted.",
              "မြစ်ဝကျွန်းပေါ်က အကူအညီကို စောင့်နေဆဲ အချိန်မှာ စစ်ခေါင်းဆောင်တွေကတော့ သူတို့ လိုချင်တဲ့ ဖွဲ့စည်းပုံ အခြေခံဥပဒေကို ရယူသွားခဲ့ပါတယ်။"),
     "endcard_title": "Cyclone Nargis and the 2008 vote",
     "caption": "Cyclone Nargis left 138,373 people dead or missing. Eight days later the junta held its constitutional referendum anyway, and announced 92.4% yes.",
     "hashtags": ["#Myanmar", "#Nargis", "#2008Constitution", "#History", "#Burma"]},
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
    if k.startswith("tl_") or (mode == "long" and a < 1.15):
        bg["fit"] = True          # portraits, old square photos and the small photos of Dr. Tun Lwin: show all of it          # portraits and old square photos: show all of it, blurred copy at the sides
    elif mode == "short" and sl.get("pos_v"):
        bg["pos"] = sl["pos_v"]   # wide photo, but hold on one spot instead of panning
    elif mode == "short" and a > 0.95:
        bg["pan"] = True          # wide photos in a tall frame: pan across
    elif sl.get("pos"):
        bg["pos"] = sl["pos"]
    c = credits.get(f"c_{k}")
    if c:
        bg.update(credit=c["short"] + ("" if c.get("own") else " (Wikimedia Commons)"), credit_full=c["full"])
    d = {"type": "view", "kicker": sl["kicker"], "title": sl["title"], "bg": bg, "lines": [line]}
    if sl.get("value"):
        d["value"] = sl["value"]
    return d
