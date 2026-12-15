"""Shared by Episode 11 (long video) and Shorts pack 05 (two Shorts): U Thant, the peacemaker from Pantanaw.

Every claim is checked in RESEARCH.md. Style: full-screen photos (the "view" scene) and full-screen world maps (the
"world" scene), a small label at the top, subtitles on the picture.

A slide is one scene with one narration line.
  k      photo key (images/c_<k>.jpg) or "world" for a map
  sh     which Shorts use it: "1" = his life story, "2" = his gift to the world
  only   "long" keeps it out of the Shorts' cut even if sh is set; "short" keeps it out of the long video
"""

SAY = {
    # longest first wins; changes only what the voice says, never the subtitles
    "Thant Myint-U": "Thant Myint Oo", "U Thant": "Oo Thant", "U Nu": "Oo Noo", "U Aung Tun": "Oo Aung Tun",
    "Pantanaw": "Pan-ta-naw", "Thilawa": "Thi-la-wa", "Po Hnit": "Po Nit", "Nan Thaung": "Nan Thoung",
    "Hammarskjöld": "Hammar-shuld", "Khrushchev": "Kroosh-choff", "Ne Win": "Nay Win", "Kyaikkasan": "Chaik-ka-san",
    "Kandawmin": "Kan-daw-min", "Shwedagon": "Shway-da-gon", "Grandslam": "Grand Slam", "UNCTAD": "unk-tad",
    "UNITAR": "you-nee-tar", "UNICEF": "you-nee-sef", "Gunnar Jahn": "Goonar Yahn", "Katanga": "Ka-tang-ga",
    "Bandung": "Ban-doong", "Ban Ki-moon": "Ban Kee-moon", "Irrawaddy": "Irra-wa-dee", "Rangoon": "Ran-goon",
    "Yangon": "Yan-gon", "Thant": "Thant",
}


def say(text):
    for a in sorted(SAY, key=len, reverse=True):
        text = text.replace(a, SAY[a])
    return text


# map positions (lon, lat)
PANTANAW, RANGOON, NEWYORK = (95.47, 16.98), (96.16, 16.80), (-74.0, 40.71)
WASHINGTON, MOSCOW, HAVANA = (-77.04, 38.90), (37.62, 55.75), (-82.38, 23.13)
BANDUNG, LEOPOLDVILLE, ELISABETHVILLE = (107.61, -6.91), (15.31, -4.32), (27.48, -11.66)

# the 28 present-day UN members admitted between 3 Nov 1961 and 31 Dec 1971 that are big enough to draw at this scale,
# plus Yemen (Democratic Yemen, 1967) and Tanzania (Tanganyika 1961, Zanzibar 1963). Tiny ones are dots (NEW_DOTS).
NEW_UN = ["United Republic of Tanzania", "Burundi", "Jamaica", "Rwanda", "Trinidad and Tobago", "Algeria", "Uganda", "Kuwait",
          "Kenya", "Malawi", "Zambia", "Gambia", "Guyana", "Botswana", "Lesotho", "eSwatini", "Equatorial Guinea", "Fiji",
          "Qatar", "Oman", "United Arab Emirates", "Bhutan", "Yemen"]
NEW_DOTS = [(73.5, 4.2), (103.82, 1.35), (14.51, 35.9), (-59.6, 13.1), (57.55, -20.2), (50.58, 26.07)]  # Maldives, Singapore, Malta, Barbados, Mauritius, Bahrain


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
        P("t1963", "1962", "The quiet man between *two superpowers*",
          "In October 1962, the world came closer to nuclear war than ever before. Between Washington and Moscow stood a quiet former schoolteacher from Burma.",
          "၁၉၆၂ အောက်တိုဘာလမှာ ကမ္ဘာကြီးဟာ နျူကလီးယားစစ်ပွဲနဲ့ အနီးကပ်ဆုံး ရောက်ခဲ့ပါတယ်။ ဝါရှင်တန်နဲ့ မော်စကိုကြားမှာ မြန်မာပြည်က ကျောင်းဆရာဟောင်း တစ်ယောက် ရပ်တည်နေခဲ့ပါတယ်။"),
        P("swearing", "1961–1971", "The first Asian to lead the *UN*",
          "His name was U Thant: the first Asian to lead the United Nations, and for ten years, the world's chief peacemaker.",
          "သူ့နာမည်က ဦးသန့် ဖြစ်ပါတယ် — ကုလသမဂ္ဂကို ဦးဆောင်ခဲ့တဲ့ ပထမဆုံး အာရှသား၊ ဆယ်နှစ်တာ ကမ္ဘာ့ ငြိမ်းချမ်းရေး ဖန်တီးသူ။"),
    ]),
    ("The Philosopher of Pantanaw", [
        W(kicker="22 January 1909", title="Born in *Pantanaw*", focus=(88, 8, 104, 26), focus_v=(91, 4, 101, 28), zoom=1.12,
          highlight={"Myanmar": "gold"}, markers=[{"lon": PANTANAW[0], "lat": PANTANAW[1], "label": "Pantanaw", "dx": -20}],
          en="He was born on 22 January 1909 in Pantanaw, a small town in the Irrawaddy Delta.",
          my="သူဟာ ၁၉၀၉ ခုနှစ် ဇန်နဝါရီ ၂၂ ရက်နေ့မှာ ဧရာဝတီ မြစ်ဝကျွန်းပေါ်က မြို့ငယ်လေး ပန်းတနော်မှာ မွေးဖွားခဲ့ပါတယ်။", sh="1"),
        P("pantanaw", "Pantanaw", "\"The *Philosopher*\"",
          "His father, Po Hnit, filled the house with English books. Thant read so much that his school friends called him The Philosopher.",
          "ဖခင် ဦးဖိုးနှစ်က အိမ်မှာ အင်္ဂလိပ်စာအုပ်တွေ အပြည့် စုထားခဲ့ပါတယ်။ မောင်သန့်ဟာ စာအရမ်းဖတ်လို့ ကျောင်းနေဖက်တွေက \"ဒဿနပညာရှင်\" လို့ နာမည်ပြောင် ပေးခဲ့ကြပါတယ်။"),
        P("rangoon_college", "Age 11", "A *rebel* at eleven",
          "At eleven he joined student strikes against the University Act of 1920, and he dreamed of becoming a journalist.",
          "အသက် ၁၁ နှစ်မှာ ၁၉၂၀ တက္ကသိုလ် အက်ဥပဒေကို ဆန့်ကျင်တဲ့ ကျောင်းသား သပိတ်တွေမှာ ပါဝင်ခဲ့ပြီး သတင်းစာဆရာ ဖြစ်ဖို့ အိပ်မက်ခဲ့ပါတယ်။",
          only="long"),
        P("mom", "Age 14", "The *eldest son*",
          "When he was fourteen, his father died and the family fell on hard times. As the eldest son, he chose a short teaching course to support his mother.",
          "အသက် ၁၄ နှစ်မှာ ဖခင် ကွယ်လွန်ပြီး မိသားစု အခက်အခဲ ကြုံခဲ့ပါတယ်။ သားအကြီးဆုံး ဖြစ်တဲ့အတွက် မိခင်ကို ထောက်ပံ့နိုင်ဖို့ ကာလတိုတဲ့ ဆရာဖြစ်သင်တန်းကို ရွေးခဲ့ပါတယ်။", sh="1"),
        P("rangoon_college", "Rangoon University", "A friend for *life*",
          "At Rangoon University he met a lifelong friend: Nu, who would become Burma's first prime minister.",
          "ရန်ကုန်တက္ကသိုလ်မှာ တစ်သက်တာ မိတ်ဆွေ ဖြစ်လာမယ့် ဦးနု — နောင်မှာ မြန်မာ့ ပထမဆုံး ဝန်ကြီးချုပ် — နဲ့ တွေ့ခဲ့ပါတယ်။", only="long"),
        P("y1927", "1931–1934", "Headmaster at *25*",
          "Back home he taught at Pantanaw's National High School. In 1931 he came first in the All Burma Teachership Examination, and at twenty-five he became headmaster.",
          "ပန်းတနော် အမျိုးသား အထက်တန်းကျောင်းမှာ ပြန်လည် စာသင်ခဲ့ပါတယ်။ ၁၉၃၁ မှာ တစ်ပြည်လုံး ဆရာဖြစ် စာမေးပွဲမှာ ပထမ ရခဲ့ပြီး အသက် ၂၅ နှစ်မှာ ကျောင်းအုပ်ကြီး ဖြစ်လာပါတယ်။", sh="1"),
        P("p1948", "Pen name", "Writing as *Thilawa*",
          "He wrote for newspapers under the pen name Thilawa, and translated books, including one on the League of Nations. Among his heroes were Gandhi and Sun Yat-sen.",
          "\"သီလဝ\" ဆိုတဲ့ ကလောင်အမည်နဲ့ သတင်းစာတွေမှာ ရေးသားခဲ့ပြီး နိုင်ငံပေါင်းချုပ်အဖွဲ့ (League of Nations) အကြောင်း စာအုပ် အပါအဝင် စာအုပ်တွေကို ဘာသာပြန်ခဲ့ပါတယ်။ သူ လေးစားတဲ့သူတွေထဲမှာ ဂန္ဒီနဲ့ ဆွန်ယက်ဆင် ပါပါတယ်။",
          only="long"),
        P("p1948", "1942–1945", "He said *no*",
          "During the Japanese occupation, he defied orders to make Japanese compulsory in Pantanaw's schools.",
          "ဂျပန်ခေတ်မှာ ပန်းတနော်ကျောင်းတွေမှာ ဂျပန်စာကို မဖြစ်မနေ သင်ရမယ်ဆိုတဲ့ အမိန့်ကို သူ ဆန့်ကျင်ခဲ့ပါတယ်။",
          only="long", pos="center 20%"),
    ]),
    ("Serving a new nation", [
        P("unu", "1948", "At the side of *U Nu*",
          "After independence in 1948, U Nu became prime minister and called Thant to Rangoon: first to run national broadcasting, then as his secretary, writing his speeches.",
          "၁၉၄၈ လွတ်လပ်ရေး ရပြီးနောက် ဝန်ကြီးချုပ် ဖြစ်လာတဲ့ ဦးနုက ဦးသန့်ကို ရန်ကုန်ကို ခေါ်ခဲ့ပါတယ် — အရင်ဆုံး အသံလွှင့်ဌာန ညွှန်ကြားရေးမှူး၊ ပြီးတော့ မိန့်ခွန်းတွေ ရေးပေးတဲ့ အတွင်းရေးမှူး အဖြစ်ပါ။", sh="1"),
        P("family57", "1949", "Peace at a *price*",
          "When civil war broke out, he risked his life to visit Karen camps and negotiate peace. The talks failed, and in 1949 his hometown, and his own house, were burned.",
          "ပြည်တွင်းစစ် ဖြစ်တော့ ငြိမ်းချမ်းရေး ညှိနှိုင်းဖို့ အသက်စွန့်ပြီး ကရင်စခန်းတွေဆီ သွားခဲ့ပါတယ်။ ဆွေးနွေးပွဲ မအောင်မြင်ခဲ့ဘဲ ၁၉၄၉ မှာ သူ့ဇာတိမြို့နဲ့ သူ့အိမ်ပါ မီးလောင်ခဲ့ပါတယ်။",
          only="long"),
        P("bandung", "1955", "The *Bandung* Conference",
          "In 1955 he was secretary of the Bandung Conference in Indonesia, where Asian and African nations met. It gave birth to the Non-Aligned Movement.",
          "၁၉၅၅ မှာ အာရှနဲ့ အာဖရိက နိုင်ငံတွေ တွေ့ဆုံခဲ့တဲ့ အင်ဒိုနီးရှားက ဘန်ဒုန်းညီလာခံရဲ့ အတွင်းရေးမှူး ဖြစ်ခဲ့ပါတယ်။ ဒီညီလာခံကနေ ဘက်မလိုက် လှုပ်ရှားမှု ပေါ်ပေါက်လာခဲ့ပါတယ်။"),
        W(kicker="1957", title="From Rangoon to *New York*", focus=(-95, -5, 125, 62), focus_v=(-90, -15, 112, 66),
          markers=[{"lon": RANGOON[0], "lat": RANGOON[1], "label": "Rangoon", "dx": -18}, {"lon": NEWYORK[0], "lat": NEWYORK[1], "label": "New York"}],
          arcs=[{"from": list(RANGOON), "to": list(NEWYORK)}],
          en="In 1957 he flew to New York as Burma's ambassador to the United Nations.",
          my="၁၉၅၇ မှာ ကုလသမဂ္ဂဆိုင်ရာ မြန်မာ့ အမြဲတမ်း ကိုယ်စားလှယ် အဖြစ် နယူးယောက်ကို ထွက်ခွာခဲ့ပါတယ်။", sh="1"),
    ]),
    ("Secretary-General", [
        P("hammarskjold", "September 1961", "A sudden *vacancy*",
          "In September 1961, UN Secretary-General Dag Hammarskjöld was killed in a plane crash on his way to the Congo.",
          "၁၉၆၁ စက်တင်ဘာမှာ ကုလ အတွင်းရေးမှူးချုပ် ဒက်ဂ် ဟမ်မာရှိုးဟာ ကွန်ဂိုကို သွားရင်း လေယာဉ်ပျက်ကျပြီး ကွယ်လွန်ခဲ့ပါတယ်။", only="long"),
        P("swearing", "3 November 1961", "Chosen by *both sides*",
          "The Americans and the Soviets agreed on almost nothing, but they agreed on Thant. On 3 November 1961, the General Assembly appointed him, unanimously.",
          "အမေရိကန်နဲ့ ဆိုဗီယက်ဟာ ဘာကိုမှ သဘောတူလေ့ မရှိပေမဲ့ ဦးသန့်ကိုတော့ သဘောတူခဲ့ကြပါတယ်။ ၁၉၆၁ နိုဝင်ဘာ ၃ ရက်မှာ အထွေထွေညီလာခံက တညီတညွတ်တည်း ခန့်အပ်ခဲ့ပါတယ်။", sh="1", pos_v="40% 55%"),
        P("gahall", "Record", "10 years and *1 month*",
          "He would serve for ten years and one month, a record for the job.",
          "ဒီရာထူးမှာ ဆယ်နှစ်နဲ့ တစ်လ — စံချိန်တင် ကာလ — တာဝန်ထမ်းဆောင်ခဲ့ပါတယ်။"),
        P("gahall", "1961–1971", "*Two terms*, ten years",
          "In 1966 he was re-appointed, unanimously, and served until the end of 1971: the first Secretary-General to complete a second term.",
          "၁၉၆၆ မှာ တညီတညွတ်တည်း ထပ်မံ ခန့်အပ်ခံရပြီး ၁၉၇၁ နှစ်ကုန်အထိ တာဝန်ထမ်းဆောင်ခဲ့ပါတယ်။ ဒုတိယ သက်တမ်းကို အဆုံးထိ ထမ်းဆောင်ခဲ့တဲ့ ပထမဆုံး အတွင်းရေးမှူးချုပ်ပါ။",
          sh="1", only="short"),
    ]),
    ("October 1962", [
        W(kicker="October 1962", title="Missiles in *Cuba*", focus=(-132, 5, 78, 68), focus_v=(-116, 4, 52, 64), zoom=1.04,
          highlight={"United States of America": "blue", "Russia": "red", "Cuba": "gold"},
          markers=[{"lon": WASHINGTON[0], "lat": WASHINGTON[1], "label": "Washington", "dx": -18},
                   {"lon": MOSCOW[0], "lat": MOSCOW[1], "label": "Moscow", "dx": -18}, {"lon": HAVANA[0], "lat": HAVANA[1], "label": "Havana", "dy": 40}],
          en="In October 1962, the United States found Soviet nuclear missiles in Cuba, right on its doorstep.",
          my="၁၉၆၂ အောက်တိုဘာမှာ အမေရိကန်ဟာ သူ့အိမ်တံခါးဝ အနီးက ကျူးဘားကျွန်းမှာ ဆိုဗီယက် နျူကလီးယား ဒုံးကျည်တွေကို တွေ့ရှိခဲ့ပါတယ်။", sh="2"),
        P("u2", "20 October 1962", "The *spy-plane* photos",
          "On the twentieth, two days before the world knew, President Kennedy showed Thant the spy-plane photographs.",
          "အောက်တိုဘာ ၂၀ ရက် — ကမ္ဘာက မသိခင် နှစ်ရက်အလိုမှာ — သမ္မတ ကနေဒီက ဦးသန့်ကို ကင်းထောက်လေယာဉ် ဓာတ်ပုံတွေ ပြခဲ့ပါတယ်။", only="long"),
        P("stevenson", "The blockade", "One wrong move",
          "Kennedy ordered a naval blockade, and Soviet ships sailed toward it. One wrong move could start a nuclear war.",
          "ကနေဒီက ရေကြောင်း ပိတ်ဆို့မှု အမိန့်ပေးခဲ့ပြီး ဆိုဗီယက် သင်္ဘောတွေက အဲဒီဘက်ကို ဦးတည် ရွက်လာခဲ့ကြပါတယ်။ အမှားတစ်ခုက နျူကလီးယားစစ်ကို စတင်စေနိုင်ပါတယ်။", only="long"),
        P("letter", "Letters to both leaders", "The U Thant *formula*",
          "Thant wrote to both leaders. His idea: the Soviets take the missiles out, and the Americans promise never to invade Cuba. Khrushchev welcomed it.",
          "ဦးသန့်က ခေါင်းဆောင် နှစ်ဦးစလုံးဆီ စာရေးခဲ့ပါတယ်။ သူ့အကြံက — ဆိုဗီယက်က ဒုံးကျည်တွေ ပြန်ရုပ်၊ အမေရိကန်က ကျူးဘားကို ဘယ်တော့မှ မကျူးကျော်ဖို့ ကတိပေး။ ခရူးရှော့ဗ်က လက်ခံကြိုဆိုခဲ့ပါတယ်။", sh="2"),
        P("jfk", "Kennedy", "\"We have *U Thant*\"",
          "When his generals pushed for an attack, Kennedy told them he did not want to sink a ship while U Thant was arranging for the Russians to stay out.",
          "စစ်ဗိုလ်ချုပ်တွေက တိုက်ခိုက်ဖို့ ဖိအားပေးတဲ့အခါ ဦးသန့်က ရုရှားတွေကို ဝေးဝေးနေအောင် စီစဉ်နေချိန်မှာ သင်္ဘောကို မနှစ်မြှုပ်ချင်ဘူးလို့ ကနေဒီက ပြောခဲ့ပါတယ်။", sh="2"),
        P("t1962", "28 October 1962", "The world *steps back*",
          "The deal held. The missiles were removed, Cuba was not invaded, and a war between the superpowers was avoided.",
          "သဘောတူညီချက် အောင်မြင်ခဲ့ပါတယ်။ ဒုံးကျည်တွေ ဖယ်ရှားခဲ့ပြီး ကျူးဘားကို မကျူးကျော်ခဲ့ဘဲ အင်အားကြီး နိုင်ငံတွေကြား စစ်ပွဲကို ရှောင်လွှဲနိုင်ခဲ့ပါတယ်။", sh="2"),
        W(kicker="Havana", title="Face to face with *Castro*", focus=(-95, 8, -62, 32), focus_v=(-90, 6, -70, 34), zoom=1.1,
          highlight={"Cuba": "gold"}, markers=[{"lon": HAVANA[0], "lat": HAVANA[1], "label": "Havana", "dy": -30}],
          en="He then flew to Havana to meet Fidel Castro. Castro refused UN inspectors, but agreed to return the body of an American pilot shot down over Cuba.",
          my="ပြီးတော့ ဟာဗားနားကို ပျံသန်းပြီး ဖီဒယ် ကက်စထရိုနဲ့ တွေ့ဆုံခဲ့ပါတယ်။ ကက်စထရိုက ကုလ စစ်ဆေးရေးမှူးတွေကို ငြင်းပယ်ခဲ့ပေမဲ့ ကျူးဘားပေါ်မှာ ပစ်ချခံရတဲ့ အမေရိကန် လေယာဉ်မှူးရဲ့ ရုပ်အလောင်းကိုတော့ ပြန်ပေးဖို့ သဘောတူခဲ့ပါတယ်။",
          only="long"),
    ]),
    ("A voice for the new world", [
        W(kicker="December 1962", title="Ending the *Katanga* secession", focus=(-5, -20, 50, 12), focus_v=(5, -22, 40, 12), zoom=1.1,
          highlight={"Democratic Republic of the Congo": "teal"},
          markers=[{"lon": LEOPOLDVILLE[0], "lat": LEOPOLDVILLE[1], "label": "Léopoldville", "dx": -18},
                   {"lon": ELISABETHVILLE[0], "lat": ELISABETHVILLE[1], "label": "Katanga"}],
          en="In the Congo, a breakaway province kept attacking UN peacekeepers. Thant, a devout Buddhist, ordered a decisive operation, and by January 1963 the secession was over.",
          my="ကွန်ဂိုမှာ ခွဲထွက်ရေး ပြည်နယ်တစ်ခုက ကုလ ငြိမ်းချမ်းရေး တပ်တွေကို ထပ်ခါထပ်ခါ တိုက်ခိုက်ခဲ့ပါတယ်။ ကိုင်းရှိုင်းတဲ့ ဗုဒ္ဓဘာသာဝင် ဦးသန့်က ပြတ်သားတဲ့ စစ်ဆင်ရေး အမိန့်ပေးခဲ့ပြီး ၁၉၆၃ ဇန်နဝါရီမှာ ခွဲထွက်ရေး အဆုံးသတ်သွားပါတယ်။",
          only="long"),
        P("t1962", "1966", "Not a *glorified clerk*",
          "In 1966 he said he would not serve again, but agreed to a second term once the Security Council assured him he would not be a glorified clerk. He was re-appointed unanimously, and in 1971 he became the first Secretary-General to complete a second term.",
          "၁၉၆၆ မှာ ထပ်မံ တာဝန်မယူတော့ဘူးလို့ ပြောခဲ့ပေမဲ့ လုံခြုံရေးကောင်စီက သူ့ကို \"ဂုဏ်ထူးဆောင် စာရေး\" သက်သက် မဖြစ်စေရဘူးလို့ အာမခံတဲ့အခါ ဒုတိယ သက်တမ်းကို လက်ခံခဲ့ပါတယ်။ တညီတညွတ်တည်း ပြန်လည် ခန့်အပ်ခံခဲ့ရပြီး ၁၉၇၁ မှာ ဒုတိယ သက်တမ်းကို အဆုံးထိ ထမ်းဆောင်ခဲ့တဲ့ ပထမဆုံး အတွင်းရေးမှူးချုပ် ဖြစ်လာပါတယ်။",
          only="long"),
        W(kicker="1961–1971", value="30", title="nations joined the *UN*", focus=(-100, -40, 150, 50), focus_v=(-66, -38, 78, 40),
          highlight={n: "gold" for n in NEW_UN}, mstagger=.08,
          markers=[{"lon": x, "lat": y, "r": 8} for x, y in NEW_DOTS],
          en="During his decade, thirty nations joined the UN, most of them newly independent, from Africa, Asia and the Caribbean. Thant welcomed them, and firmly opposed apartheid.",
          my="သူ့ ဆယ်စုနှစ်အတွင်း နိုင်ငံ ၃၀ ကုလသမဂ္ဂကို ဝင်ရောက်ခဲ့ပါတယ် — အများစုဟာ အာဖရိက၊ အာရှ နဲ့ ကာရစ်ဘီယံက လွတ်လပ်ရေး ရခါစ နိုင်ငံတွေ ဖြစ်ပါတယ်။ ဦးသန့်က သူတို့ကို ကြိုဆိုခဲ့ပြီး လူမျိုးခွဲခြားရေးဝါဒကို ပြတ်ပြတ်သားသား ဆန့်ကျင်ခဲ့ပါတယ်။",
          sh="2"),
        P("lky", "1967", "Singapore at the *UN*",
          "Singapore was one of them. Here its leaders, including Lee Kuan Yew, meet Thant at the UN in 1967.",
          "စင်္ကာပူလည်း အဲဒီထဲမှာ ပါပါတယ်။ ဒီပုံမှာ လီကွမ်ယု အပါအဝင် စင်္ကာပူ ခေါင်းဆောင်တွေ ၁၉၆၇ မှာ ကုလသမဂ္ဂမှာ ဦးသန့်နဲ့ တွေ့ဆုံနေပါတယ်။", only="long"),
        P("gahall", "1964–1965", "Help for *poorer nations*",
          "He built up the UN's work for poorer nations: the trade conference UNCTAD in 1964, the UN Development Programme in 1965, and the training institute UNITAR.",
          "ဆင်းရဲတဲ့ နိုင်ငံတွေအတွက် ကုလရဲ့ လုပ်ငန်းတွေကို တည်ဆောက်ခဲ့ပါတယ် — ၁၉၆၄ မှာ ကုန်သွယ်ရေးညီလာခံ UNCTAD၊ ၁၉၆၅ မှာ ကုလ ဖွံ့ဖြိုးရေး အစီအစဉ် UNDP နဲ့ လေ့ကျင့်ရေး အင်စတီကျု UNITAR။",
          only="long"),
        P("marble", "1969–1971", "Our *Spaceship Earth*",
          "He proposed a United Nations University, and in 1971 signed an Earth Day proclamation, wishing peaceful and cheerful Earth Days for our beautiful Spaceship Earth.",
          "ကုလသမဂ္ဂ တက္ကသိုလ် တည်ထောင်ဖို့ အဆိုပြုခဲ့ပြီး ၁၉၇၁ မှာ ကမ္ဘာမြေနေ့ ကြေညာစာကို လက်မှတ်ထိုးခဲ့ပါတယ် — \"လှပတဲ့ ကမ္ဘာမြေ အာကာသယာဉ်ကြီး\" အတွက် ငြိမ်းချမ်း ပျော်ရွှင်တဲ့ ကမ္ဘာမြေနေ့တွေ ဆုတောင်းခဲ့ပါတယ်။",
          only="long"),
        P("bell", "Every March", "The *Peace Bell*",
          "Every March, the UN still marks Earth Day by ringing its Japanese Peace Bell.",
          "ယနေ့ထိ မတ်လတိုင်းမှာ ကုလသမဂ္ဂက ဂျပန် ငြိမ်းချမ်းရေး ခေါင်းလောင်းကို တီးပြီး ကမ္ဘာမြေနေ့ကို ကျင်းပဆဲ ဖြစ်ပါတယ်။", only="long"),
        P("press", "Vietnam", "Speaking *truth to power*",
          "He publicly criticised America's conduct of the Vietnam War, and secretly tried to start peace talks between Washington and Hanoi. The Johnson administration turned them down.",
          "ဗီယက်နမ်စစ်ပွဲမှာ အမေရိကန်ရဲ့ လုပ်ရပ်တွေကို လူသိရှင်ကြား ဝေဖန်ခဲ့ပြီး ဝါရှင်တန်နဲ့ ဟနွိုင်းကြား ငြိမ်းချမ်းရေး ဆွေးနွေးပွဲတွေကို လျှို့ဝှက်စွာ စီစဉ်ဖို့ ကြိုးစားခဲ့ပါတယ်။ ဂျွန်ဆင် အစိုးရက ငြင်းပယ်ခဲ့ပါတယ်။",
          only="long"),
        W(kicker="1967–1971", title="A *stormy* decade", focus=(0, 5, 100, 60), focus_v=(4, 0, 106, 60), zoom=1.04,
          highlight={"Israel": "gold", "Czechia": "red", "Bangladesh": "teal"},
          markers=[{"lon": 35.2, "lat": 31.6, "label": "Six-Day War", "dy": 46}, {"lon": 14.4, "lat": 50.1, "label": "Prague"},
                   {"lon": 90.4, "lat": 23.8, "label": "Bangladesh", "dx": -18, "dy": 46}],
          en="His second term also saw the Six-Day War, the Soviet invasion of Czechoslovakia, and the 1971 war that gave birth to Bangladesh.",
          my="သူ့ ဒုတိယ သက်တမ်းမှာ ခြောက်ရက်စစ်ပွဲ၊ ချက်ကိုစလိုဗားကီးယားကို ဆိုဗီယက် ကျူးကျော်မှု နဲ့ ဘင်္ဂလားဒေ့ရှ် နိုင်ငံ ပေါ်ပေါက်စေခဲ့တဲ့ ၁၉၇၁ စစ်ပွဲတို့ ဖြစ်ပွားခဲ့ပါတယ်။",
          only="long"),
        P("flags", "1967", "Not every call was *praised*",
          "Not every decision won praise. In 1967 he withdrew UN peacekeepers from Sinai at Egypt's request, and was criticised in the United States and Israel.",
          "ဆုံးဖြတ်ချက်တိုင်း ချီးကျူးခံရတာ မဟုတ်ပါဘူး။ ၁၉၆၇ မှာ အီဂျစ်ရဲ့ တောင်းဆိုချက်အရ ဆိုင်းနိုင်းက ကုလ ငြိမ်းချမ်းရေးတပ်တွေကို ရုပ်သိမ်းခဲ့လို့ အမေရိကန်နဲ့ အစ္စရေးမှာ ဝေဖန်ခံခဲ့ရပါတယ်။",
          only="long"),
    ]),
    ("The Nobel he never got", [
        P("t1963", "1965", "The *Nobel* that never came",
          "For Cuba and his peace work, the Nobel committee was set to give him the 1965 Peace Prize. But its chairman blocked it, and the prize went to UNICEF.",
          "ကျူးဘားနဲ့ ငြိမ်းချမ်းရေး လုပ်ငန်းတွေအတွက် ၁၉၆၅ နိုဘယ် ငြိမ်းချမ်းရေးဆုကို ပေးဖို့ ပြင်ဆင်ထားခဲ့ပါတယ်။ ဒါပေမဲ့ ကော်မတီ ဥက္ကဋ္ဌက ပိတ်ပင်ခဲ့လို့ ဆုက ယူနီဆက်ဆီ ရောက်သွားပါတယ်။",
          sh="2"),
        P("thant2", "His answer", "\"Merely doing his *job*\"",
          "Thant's reply: Is not the Secretary-General merely doing his job when he works for peace?",
          "ဦးသန့်ရဲ့ အဖြေက — \"အတွင်းရေးမှူးချုပ်က ငြိမ်းချမ်းရေးအတွက် လုပ်တာဟာ သူ့တာဝန်ကို ထမ်းဆောင်ရုံ မဟုတ်ဘူးလား\"", sh="2"),
        P("unu", "1961", "No time for *medals*",
          "He never chased honours. In 1961 he had even declined one of Burma's highest awards, offered by U Nu's government.",
          "သူဟာ ဂုဏ်ထူးတွေကို ဘယ်တော့မှ မလိုက်စားခဲ့ပါဘူး။ ၁၉၆၁ မှာ ဦးနု အစိုးရက ချီးမြှင့်တဲ့ မြန်မာ့ အမြင့်ဆုံး ဘွဲ့ထူးတွေထဲက တစ်ခုကိုတောင် ငြင်းပယ်ခဲ့ပါတယ်။",
          only="long"),
        P("unhq", "1971", "Leaving on *good terms*",
          "In 1971 he refused a third term. He left on speaking terms with all the great powers, something neither of his predecessors managed.",
          "၁၉၇၁ မှာ တတိယ သက်တမ်းကို ငြင်းဆိုခဲ့ပါတယ်။ အင်အားကြီး နိုင်ငံ အားလုံးနဲ့ ဆက်ဆံရေး ကောင်းကောင်းနဲ့ ထွက်ခွာခဲ့တာဟာ သူ့ရှေ့က အတွင်းရေးမှူးချုပ် နှစ်ဦးလုံး မလုပ်နိုင်ခဲ့တဲ့ အရာ ဖြစ်ပါတယ်။",
          only="long"),
    ]),
    ("Coming home", [
        P("family64", "25 November 1974", "*No honours*",
          "U Thant died of lung cancer in New York on 25 November 1974. By then Burma was under military rule, and General Ne Win's government refused him any honours.",
          "ဦးသန့်ဟာ ၁၉၇၄ နိုဝင်ဘာ ၂၅ ရက်မှာ နယူးယောက်မှာ အဆုတ်ကင်ဆာနဲ့ ကွယ်လွန်ခဲ့ပါတယ်။ အဲဒီအချိန် မြန်မာပြည်ဟာ စစ်အုပ်ချုပ်ရေးအောက် ရောက်နေပြီး ဗိုလ်ချုပ်နေဝင်းရဲ့ အစိုးရက ဘာဂုဏ်ပြုမှုမှ မပေးခဲ့ပါဘူး။",
          only="long"),
        P("convocation", "1 December 1974", "A quiet *homecoming*",
          "When his coffin landed in Rangoon, no honour guard and no ministers were waiting. Only a deputy education minister came, and he was later dismissed.",
          "ရုပ်ကလာပ် ရန်ကုန်ကို ရောက်လာတဲ့အခါ ဂုဏ်ပြုတပ်ဖွဲ့လည်း မရှိ၊ ဝန်ကြီးတွေလည်း မရှိခဲ့ပါဘူး။ ပညာရေး ဒုဝန်ကြီး တစ်ဦးသာ လာခဲ့ပြီး နောက်ပိုင်း ရာထူးက ဖယ်ရှားခံခဲ့ရပါတယ်။",
          only="long"),
        P("rangoon_college", "5 December 1974", "*50,000* came to say goodbye",
          "About fifty thousand people gathered at Kyaikkasan grounds for his funeral. The government had planned a plain grave in an ordinary cemetery.",
          "ကျိုက္ကဆံ ကွင်းမှာ လူ ငါးသောင်းခန့် စုရုံး ဂါရဝပြုခဲ့ကြပါတယ်။ အစိုးရကတော့ သာမန် သင်္ချိုင်းမှာ ရိုးရိုး မြှုပ်နှံဖို့ စီစဉ်ထားခဲ့ပါတယ်။",
          only="long"),
        P("convocation", "The students", "\"A burial fit for him\"",
          "Students took his coffin to Rangoon University and demanded a burial and a mausoleum worthy of him.",
          "ကျောင်းသားတွေက ရုပ်ကလာပ်ကို ရန်ကုန်တက္ကသိုလ်ကို ယူဆောင်သွားပြီး သူ့ဂုဏ်နဲ့ ထိုက်တန်တဲ့ ဈာပနနဲ့ ဗိမာန် တောင်းဆိုခဲ့ကြပါတယ်။",
          only="long"),
        P("rusu", "Students' Union site", "Where the *Union* once stood",
          "They buried him on the site of the Rangoon University Students' Union building, which the military government had blown up in 1962.",
          "၁၉၆၂ မှာ စစ်အစိုးရက ဖောက်ခွဲ ဖြိုဖျက်ခဲ့တဲ့ ရန်ကုန်တက္ကသိုလ် ကျောင်းသားသမဂ္ဂ အဆောက်အဦး နေရာမှာ သူ့ကို မြှုပ်နှံခဲ့ကြပါတယ်။",
          only="long"),
        P("kandawmin", "December 1974", "The *U Thant crisis*",
          "Days later, troops stormed the campus, took the coffin, and buried him at Kandawmin near the Shwedagon. Riots followed and martial law was declared. Officially at least eighteen people died; unofficial counts are much higher, and thousands were arrested.",
          "ရက်ပိုင်းအကြာမှာ စစ်တပ်က တက္ကသိုလ်ကို ဝင်စီးပြီး ရုပ်ကလာပ်ကို ယူဆောင်ကာ ရွှေတိဂုံ အနီး ကန္ဒော်မင်းမှာ မြှုပ်နှံခဲ့ပါတယ်။ အဓိကရုဏ်းတွေ ဖြစ်ပွားပြီး စစ်အုပ်ချုပ်ရေး ကြေညာခဲ့ပါတယ်။ တရားဝင် စာရင်းအရ အနည်းဆုံး ၁၈ ဦး သေဆုံးခဲ့ပြီး တရားဝင်မဟုတ်တဲ့ ကိန်းဂဏန်းတွေက အများကြီး ပိုများပါတယ်။ ထောင်နဲ့ချီ ဖမ်းဆီးခံခဲ့ရပါတယ်။",
          only="long"),
        P("tomb", "Yangon", "Resting by the *Shwedagon*",
          "Today he rests in a mausoleum beside the Shwedagon Pagoda. In 2012, UN Secretary-General Ban Ki-moon came to pay his respects.",
          "ယနေ့ သူဟာ ရွှေတိဂုံဘုရား ဘေးက ဗိမာန်မှာ အနားယူလျက် ရှိပါတယ်။ ၂၀၁၂ မှာ ကုလ အတွင်းရေးမှူးချုပ် ဘန်ကီမွန်က လာရောက် ဂါရဝပြုခဲ့ပါတယ်။",
          only="long"),
        P("unhq", "His name lives on", "*U Thant* Island",
          "His name lives on: U Thant Island in New York's East River, facing UN headquarters, and U Thant Road in Kuala Lumpur.",
          "သူ့နာမည်ဟာ ယနေ့ထိ ရှင်သန်နေဆဲပါ — ကုလ ဌာနချုပ်နဲ့ မျက်နှာချင်းဆိုင် နယူးယောက် အရှေ့မြစ်ထဲက ဦးသန့်ကျွန်း၊ ကွာလာလမ်ပူက ဦးသန့်လမ်း။",
          only="long"),
        P("house", "Yangon", "His home, a *museum*",
          "In 2013 his family began turning his Yangon home into a museum, and in 2025 his grandson, the historian Thant Myint-U, published a new biography: Peacemaker.",
          "၂၀၁၃ မှာ သူ့မိသားစုက ရန်ကုန်က သူ့နေအိမ်ကို ပြတိုက်အဖြစ် ပြောင်းလဲဖို့ စတင်ခဲ့ပြီး ၂၀၂၅ မှာ မြေး ဖြစ်သူ သမိုင်းပညာရှင် သန့်မြင့်ဦးက \"Peacemaker\" အမည်ရှိ အတ္ထုပ္ပတ္တိ စာအုပ်သစ်ကို ထုတ်ဝေခဲ့ပါတယ်။", only="long"),
        P("convocation", "December 1974", "The *U Thant crisis*",
          "He died in 1974. Burma's military government refused him a state funeral, so students seized his coffin. Troops took it back, and riots and martial law followed.",
          "၁၉၇၄ မှာ ကွယ်လွန်ခဲ့ပါတယ်။ မြန်မာ့ စစ်အစိုးရက နိုင်ငံတော် ဈာပန မပေးခဲ့လို့ ကျောင်းသားတွေက ရုပ်ကလာပ်ကို ယူဆောင်သွားခဲ့ကြပါတယ်။ စစ်တပ်က ပြန်သိမ်းယူခဲ့ပြီး အဓိကရုဏ်းတွေနဲ့ စစ်အုပ်ချုပ်ရေး ဖြစ်ပေါ်လာခဲ့ပါတယ်။",
          sh="1", only="short"),
    ]),
]

OUTRO = [
    P("swearing", "U Thant · 1909–1974", "A teacher who *kept the peace*",
      "A teacher from a small delta town helped keep the peace for the whole world. Remember U Thant.",
      "မြစ်ဝကျွန်းပေါ် မြို့ငယ်လေးက ကျောင်းဆရာ တစ်ယောက်ဟာ ကမ္ဘာတစ်ခုလုံးရဲ့ ငြိမ်းချမ်းရေးကို ထိန်းသိမ်းပေးခဲ့ပါတယ်။ ဦးသန့်ကို အမြဲ သတိရကြပါစို့။"),
]

# Shorts: hooks and endings that only the Shorts use
SHORTS = [
    {"id": "short-01-u-thant-life", "sh": "1", "hook": "From *Pantanaw* to the UN",
     "intro": P("y1927", "U Thant · 1909–1974", "From teacher to *UN chief*",
                "How did a schoolteacher from a small Burmese town become the leader of the United Nations?",
                "မြန်မာပြည် မြို့ငယ်လေးက ကျောင်းဆရာ တစ်ယောက်ဟာ ကုလသမဂ္ဂ ခေါင်းဆောင် ဘယ်လို ဖြစ်လာခဲ့သလဲ။"),
     "end": P("tomb", "U Thant · 1909–1974", "Remember *U Thant*",
              "A teacher from Pantanaw who led the world's peacekeepers. Remember U Thant.",
              "ကမ္ဘာ့ ငြိမ်းချမ်းရေးကို ဦးဆောင်ခဲ့တဲ့ ပန်းတနော်က ကျောင်းဆရာ။ ဦးသန့်ကို အမြဲ သတိရကြပါစို့။"),
     "endcard_title": "U Thant: from Pantanaw to the UN",
     "caption": "A schoolteacher from Pantanaw became the first Asian Secretary-General of the United Nations. U Thant's life, 1909–1974.",
     "hashtags": ["#UThant", "#Myanmar", "#Burma", "#UnitedNations", "#History"]},
    {"id": "short-02-u-thant-world", "sh": "2", "hook": "Burma's *peacemaker*",
     "intro": P("t1963", "October 1962", "He helped *stop a nuclear war*",
                "In 1962 the world stood at the edge of nuclear war. A Burmese diplomat helped pull it back.",
                "၁၉၆၂ မှာ ကမ္ဘာကြီးဟာ နျူကလီးယားစစ်ရဲ့ အစွန်းမှာ ရပ်နေခဲ့ပါတယ်။ မြန်မာ သံတမန် တစ်ဦးက ပြန်ဆွဲခေါ်ပေးခဲ့ပါတယ်။"),
     "end": P("press", "U Thant · 1909–1974", "Remember *U Thant*",
              "A Burmese teacher who helped keep the world at peace. Remember U Thant.",
              "ကမ္ဘာကြီး ငြိမ်းချမ်းအောင် ကူညီထိန်းသိမ်းပေးခဲ့တဲ့ မြန်မာ ကျောင်းဆရာ။ ဦးသန့်ကို အမြဲ သတိရကြပါစို့။"),
     "endcard_title": "U Thant: his gift to the world",
     "caption": "The Cuban Missile Crisis, 30 new nations at the UN, and the Nobel Peace Prize he never got. U Thant's gift to the world.",
     "hashtags": ["#UThant", "#Myanmar", "#UnitedNations", "#CubanMissileCrisis", "#Peace"]},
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
