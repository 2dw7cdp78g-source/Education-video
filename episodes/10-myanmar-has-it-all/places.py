"""Shared by Episode 10 (long video) and Shorts pack 04 (one Short per state or region).

"Myanmar has everything": a tourism and culture tour of the 8 major ethnic homelands, north to south.
No politics: places, dress, dance, food and natural treasures only. Every claim is checked in RESEARCH.md.

Photos: keys starting "u_" are the channel owner's own uploads (low resolution, so they are shown as a framed card over a
blurred copy of themselves; credited as a group in the intro). Keys starting "c_" are Wikimedia Commons photos, shown
full screen with their author and licence.

A slide is one scene: one beat, one narration line. only="short" or only="long" limits where it appears.
"""

SAY = {
    # longest first wins; change only what the voice says, never the on-screen spelling
    "Hkakabo Razi": "Kah-kah-bo Rah-zee", "Indawgyi": "In-daw-jee", "Myitkyina": "Mitch-chee-nah", "Hpakant": "Pah-kant",
    "Jinghpaw": "Jing-paw", "Manau": "Ma-now", "Shat Jam": "Shat Jum", "Nat Ma Taung": "Nut Ma Toung", "Rih Lake": "Ree Lake",
    "Mindat": "Min-dat", "sabuti": "sa-boo-tee", "Inle": "In-lay", "Intha": "In-tha", "Kakku": "Kak-koo", "Pa-O": "Pa-oh",
    "Pindaya": "Pin-da-ya", "Taunggyi": "Toung-jee", "Tazaungdaing": "Ta-zoung-dine", "Kaunghmudaw": "Koung-moo-daw",
    "Mahamuni": "Ma-ha-moo-nee", "U Bein": "Oo Bane", "Pyin Oo Lwin": "Pyin Oo Lwin", "Shwemawdaw": "Shway-maw-daw",
    "Shwedagon": "Shway-da-gon", "Bayinnaung": "Ba-yin-noung", "Bayintnaung": "Ba-yin-noung", "Kanbawzathadi": "Kan-baw-za-ta-dee",
    "mohinga": "mo-hing-ga", "Pathein": "Pa-thane", "halawa": "ha-la-wa", "Ayeyarwady": "Ay-yar-wa-dee",
    "Tanintharyi": "Ta-nin-tha-ree", "Myeik": "Mate", "Lampi": "Lam-pee", "Ngapali": "Nga-pa-lee", "Mrauk U": "Mrouk Oo",
    "mont di": "mont dee", "Loikaw": "Loy-kaw", "Taung Kwe": "Toung Kway", "Kayan Lahwi": "Ka-yan La-hwee", "Karenni": "Ka-ren-nee",
    "Kay Htoe Boe": "Kay Toe Bo", "Hpa-An": "Pa-an", "Kyauk Kalat": "Chouk Ka-lat", "Zwegabin": "Zway-ga-bin", "Saddan": "Sad-dan",
    "Pyatho": "Pya-tho", "Kyaiktiyo": "Chaik-tee-yo", "Mudon": "Moo-don", "Win Sein Taw Ya": "Win Sane Taw Ya", "Thingyan": "Thin-jan",
    "Sagaing": "Sa-gaing", "Magway": "Mag-way", "Kayah": "Ka-yah", "Kayin": "Ka-yin", "Sule": "Soo-lay", "Karaweik": "Ka-ra-wake",
    "Kandawgyi": "Kan-daw-jee", "Bagan": "Ba-gan", "Bago": "Ba-go", "Rakhine": "Ra-kine", "Mawlamyine": "Maw-la-myine",
}


def say(text):
    for a in sorted(SAY, key=len, reverse=True):
        text = text.replace(a, SAY[a])
    return text


W = "Wikipedia: "
REF = {
    "hkakabo": W + "_Hkakabo Razi_", "indawgyi": W + "_Indawgyi Lake_", "rih": W + "_Rihli_", "natmataung": "Lonely Planet; " + W + "_Nat Ma Taung_",
    "kakku": W + "_Kekku Pagodas_", "inle": W + "_Inle Lake_; _Intha people_", "shanstate": W + "_Shan State_",
    "ubein": W + "_U Bein Bridge_", "bagan": "UNESCO World Heritage: _Bagan_ (2019)", "shwedagon": W + "_Shwedagon Pagoda_",
    "yangon": W + "_Yangon_", "myeik": W + "_Mergui Archipelago_", "lampi": "Lonely Planet: _Lampi Marine National Park_",
    "mrauku": W + "_Mrauk U_", "montdi": W + "_Mont di_", "taungkwe": W + "_Taung Kwe Pagoda_", "kayahstate": W + "_Kayah State_",
    "kayhtoeboe": W + "_Kay Htoe Boe_", "zwegabin": W + "_Mount Zwegabin_", "saddan": W + "_Saddan Cave_",
    "don": "The Star (2024); Karen New Year sources", "karenny": W + "_Karen New Year_", "kyaiktiyo": W + "_Kyaiktiyo Pagoda_",
    "winsein": W + "_Win Sein Tawya_", "thingyanrice": W + "_Thingyan rice_", "mon": W + "_Mon people_; _Mon State_",
    "palace": W + "_Mandalay Palace_", "kanbawza": W + "_Kanbawzathadi Palace_", "pindaya": W + "_Pindaya Caves_",
    "balloon": W + "_Taunggyi Hot Air Balloon Festival_", "pol": W + "_Pyin Oo Lwin_", "mdyhill": W + "_Mandalay Hill_",
    "kaunghmudaw": W + "_Kaunghmudaw Pagoda_", "mahamuni": W + "_Mahamuni Buddha Temple_", "hpakant": W + "_Hpakant_",
    "kachinfood": W + "_Kachin cuisine_", "chinfood": W + "_Chin people_", "mohinga": W + "_Mohinga_", "lahpet": W + "_Lahpet_",
    "shwemawdaw": W + "_Shwemawdaw Pagoda_",
    "kachinpeople": W + "_Kachin peoples_", "rakhinestate": W + "_Rakhine State_", "umbrella": "The Irrawaddy: _Pathein parasols_",
    "danu": W + "_Danu people_; _Pa'O people_; _Intha people_", "monstate": W + "_Mon State_", "kyaikkhami": W + "_Kyaikkhami_", "mohingamon": W + "_Mohinga_",
}


def S(k, beat, en, my, sp=None, only=None, ref=None, img_h=None, pos=None):
    d = {"k": k, "b": dict(beat), "en": en, "my": my}
    if sp:
        d["sp"] = sp
    if only:
        d["only"] = only
    if ref:
        d["b"]["ref"] = REF[ref]
    if img_h:
        d["img_h"] = img_h
    if pos:
        d["pos"] = pos
    return d


HOOK_EN = "Myanmar has everything."
HOOK_MY = "မြန်မာနိုင်ငံမှာ အရာအားလုံး ရှိပါတယ်။"
END = S(None, {"big": "Which would *you* visit first?"}, "So, which would you visit first?",
        "ဒါဆို ဘယ်နေရာကို အရင်ဆုံး သွားချင်လဲ။", only="short")

STATES = [
    # ------------------------------------------------------------------ 1 Kachin
    {"id": "kachin", "name": "*Kachin* State", "my": "ကချင်ပြည်နယ်", "map": ["Kachin"], "hook_k": "c_hkakabo",
     "hook_en": "Myanmar has everything. Let's start in the far north.",
     "hook_my": "မြန်မာနိုင်ငံမှာ အရာအားလုံး ရှိပါတယ်။ မြောက်ဘက်အစွန်ဆုံးကနေ စကြည့်ရအောင်။",
     "title_k": "c_kachin_dress",
     "title_en": "Kachin State, where Myanmar meets the Himalayas.",
     "title_my": "ဟိမဝန္တာ တောင်တန်းနဲ့ ထိစပ်နေတဲ့ ကချင်ပြည်နယ်။",
     "slides": [
         S("c_hkakabo", {"value": "5,881 m", "label": "Hkakabo Razi, the roof of Southeast Asia"},
           "Hkakabo Razi rises 5,881 metres: the highest mountain in Southeast Asia.",
           "ခါကာဘိုရာဇီ တောင်ဟာ မီတာ ၅,၈၈၁ မြင့်ပြီး အရှေ့တောင်အာရှရဲ့ အမြင့်ဆုံး တောင်ပါ။",
           sp="Hkakabo Razi rises five thousand, eight hundred and eighty-one metres: the highest mountain in Southeast Asia.",
           ref="hkakabo", pos="center 22%"),
         S("c_kachin_dress", {"big": "Six *peoples*, one name"},
           "Kachin is a family of peoples: Jinghpaw, Zaiwa, Lachid, Lhaovo, Rawang and Lisu.",
           "ကချင်ဆိုတာ လူမျိုးစု မိသားစုတစ်ခုပါ — ဂျိန်းဖော့၊ ဇိုင်ဝါး၊ လချိတ်၊ လော်ဝေါ်၊ ရဝမ် နဲ့ လီဆူ။",
           sp="Kachin is a family of peoples: Jing-paw, Zai-wa, La-chid, Lhao-vo, Ra-wang and Lee-soo.",
           ref="kachinpeople", only="long", pos="center 30%"),
         S("u_snow_village", {"img": "u_snow_village", "title": "Imagine *skiing* here"},
           "Yes, snow in Southeast Asia. Imagine hiking here, or even skiing.",
           "ဟုတ်ပါတယ်၊ အရှေ့တောင်အာရှမှာ နှင်းကျပါတယ်။ ဒီမှာ တောင်တက်ဖို့၊ စကီးစီးဖို့တောင် စိတ်ကူးကြည့်ပါ။"),
         S("c_indawgyi", {"big": "Myanmar's *largest* lake"},
           "Indawgyi is the largest lake entirely within Myanmar, with a golden pagoda standing in the water.",
           "အင်းတော်ကြီးဟာ မြန်မာနိုင်ငံတွင်းမှာ အကြီးဆုံး ရေကန်ဖြစ်ပြီး ရေလယ်မှာ ရွှေရောင် ဘုရားတစ်ဆူ ရှိပါတယ်။",
           ref="indawgyi"),
         S("u_indawgyi", {"img": "u_indawgyi", "title": "*Gulls* over the pagoda"},
           "In the cool season, flocks of gulls circle the lake.",
           "ဆောင်းရာသီမှာ ဇင်ယော်ငှက် အုပ်တွေ ကန်ပေါ်မှာ ဝဲပျံကြပါတယ်။", only="long"),
         S("c_hkakabo", {"big": "*Jade*. Gold. Rare earth."},
           "Beneath these hills lie treasures: jade from Hpakant, gold, and rare earths.",
           "ဒီတောင်တန်းတွေ အောက်မှာ ဖားကန့် ကျောက်စိမ်း၊ ရွှေ နဲ့ ရှားပါးမြေတွေလို ရတနာတွေ ရှိပါတယ်။",
           ref="hpakant", pos="center 20%"),
         S("u_kachin_outfit", {"img": "u_kachin_outfit", "title": "Red, black and *silver*"},
           "Jinghpaw women wear red woven skirts and black jackets covered in silver discs.",
           "ဂျိန်းဖော့ အမျိုးသမီးတွေဟာ အနီရောင် ယက်ကန်း ထဘီ နဲ့ ငွေပြားတွေ တပ်ထားတဲ့ အနက်ရောင် အင်္ကျီကို ဝတ်ဆင်ကြပါတယ်။",
           img_h=600),
         S("u_kachin_manau", {"img": "u_kachin_manau", "title": "The *Manau* dance"},
           "At the Manau festival in Myitkyina, crowds dance together around tall painted poles.",
           "မြစ်ကြီးနား မနောပွဲတော်မှာ ဆေးရောင်ခြယ်ထားတဲ့ မနောတိုင်တွေကို ပတ်ပြီး လူအုပ်ကြီး အတူတူ ကကြပါတယ်။"),
         S("c_manau_post", {"big": "Every *January*"},
           "The festival is held at the start of January, and it draws visitors from far and wide.",
           "ပွဲတော်ကို ဇန်နဝါရီလ အစမှာ ကျင်းပပြီး အဝေးကပါ ဧည့်သည်တွေ လာရောက်ကြပါတယ်။", only="long"),
         S("c_indawgyi", {"big": "Taste *Shat Jam*"},
           "And taste Shat Jam, a Kachin rice dish with beans, mushrooms and fried onions.",
           "ပြီးတော့ ပဲ၊ မှို နဲ့ ကြက်သွန်ကြော်တွေ ရောထားတဲ့ ကချင် ထမင်းဟင်းလျာ 'ရှပ်ဂျမ်' ကို မြည်းကြည့်ပါ။",
           ref="kachinfood", pos="center 60%"),
     ]},
    # ------------------------------------------------------------------ 2 Chin
    {"id": "chin", "name": "*Chin* State", "my": "ချင်းပြည်နယ်", "map": ["Chin"], "hook_k": "u_chin_mountains",
     "hook_en": "Myanmar has everything. Now, west, to the mountains.",
     "hook_my": "မြန်မာနိုင်ငံမှာ အရာအားလုံး ရှိပါတယ်။ အခု အနောက်ဘက်က တောင်တန်းတွေဆီ သွားရအောင်။",
     "title_k": "c_natmataung",
     "title_en": "Chin State: high mountains on the border with India.",
     "title_my": "အိန္ဒိယ နယ်စပ်က တောင်မြင့်တွေရဲ့ ချင်းပြည်နယ်။",
     "slides": [
         S("c_natmataung", {"value": "3,053 m", "label": "Mount Victoria · Nat Ma Taung"},
           "Mount Victoria, Nat Ma Taung, rises 3,053 metres, the highest peak in Chin State.",
           "နတ်မတောင် (ဗစ်တိုးရီးယားတောင်) ဟာ မီတာ ၃,၀၅၃ မြင့်ပြီး ချင်းပြည်နယ်ရဲ့ အမြင့်ဆုံး တောင်ထိပ်ပါ။",
           sp="Mount Victoria, Nat Ma Taung, rises three thousand and fifty-three metres, the highest peak in Chin State.",
           ref="natmataung"),
         S("u_chin_mountains", {"img": "u_chin_mountains", "title": "Above the *clouds*"},
           "Here, mornings begin above the clouds.",
           "ဒီမှာ မနက်ခင်းတွေဟာ တိမ်တွေအထက်မှာ စတင်ပါတယ်။"),
         S("u_rih_lake", {"img": "u_rih_lake", "title": "A lake shaped like a *heart*"},
           "Rih Lake is naturally shaped like a heart. In Chin tradition, souls pass through it on their way to the afterlife.",
           "ရိဒ်ကန်ဟာ သဘာဝအတိုင်း နှလုံးသားပုံ ဖြစ်ပါတယ်။ ချင်းရိုးရာ ယုံကြည်မှုအရ ဝိညာဉ်တွေဟာ ဒီကန်ကို ဖြတ်ပြီး နောင်ဘဝကို သွားကြတယ်လို့ ဆိုပါတယ်။",
           ref="rih"),
         S("u_chin_couple", {"img": "u_chin_couple", "title": "Hand-*woven* pride"},
           "Chin dress is hand-woven, and each tribe has its own colours and patterns.",
           "ချင်းရိုးရာ ဝတ်စုံတွေဟာ လက်ယက် ဖြစ်ပြီး မျိုးနွယ်စု တစ်ခုချင်းစီမှာ ကိုယ်ပိုင် အရောင်နဲ့ ဒီဇိုင်း ရှိပါတယ်။",
           img_h=600),
         S("u_chin_elder", {"img": "u_chin_elder", "title": "Living *heritage*"},
           "Around Mindat, a few elder women still carry facial tattoos and play the nose flute, traditions that are fading.",
           "မင်းတပ် ဒေသမှာ အသက်ကြီးတဲ့ အမျိုးသမီး အနည်းငယ်ဟာ မျက်နှာ ဆေးမင်ကြောင် ရှိနေဆဲဖြစ်ပြီး နှာခေါင်းနဲ့ မှုတ်တဲ့ ပလွေကို တီးကြပါတယ်။ ပျောက်ကွယ်လုနီးပါး ရိုးရာတွေပါ။"),
         S("c_natmataung", {"big": "The *bamboo* dance"},
           "In the bamboo dance, men clap the poles and women dance between them. Miss a step, and the bamboo catches your ankle.",
           "ဝါးကအကမှာ အမျိုးသားတွေက ဝါးလုံးတွေကို ခေါက်ပေးပြီး အမျိုးသမီးတွေက ဝါးလုံးကြားမှာ ကကြပါတယ်။ ခြေလှမ်းလွဲရင် ဝါးက ခြေကျင်းဝတ်ကို ညှပ်မိပါလိမ့်မယ်။",
           pos="center 40%"),
         S("u_chin_mountains", {"big": "Hot *sabuti*"},
           "And on Chin National Day, families serve sabuti, a hearty corn soup.",
           "ချင်းအမျိုးသားနေ့မှာ ပြောင်းဆန်နဲ့ ချက်တဲ့ 'ဆာဗူးတီ' ဟင်းချိုကို ကျွေးမွေးကြပါတယ်။", ref="chinfood"),
     ]},
    # ------------------------------------------------------------------ 3 Shan
    {"id": "shan", "name": "*Shan* State", "my": "ရှမ်းပြည်နယ်", "map": ["Shan"], "hook_k": "c_inle_net",
     "hook_en": "Myanmar has everything. Now, east, to the Shan Hills.",
     "hook_my": "မြန်မာနိုင်ငံမှာ အရာအားလုံး ရှိပါတယ်။ အခု အရှေ့ဘက်က ရှမ်းတောင်တန်းတွေဆီ သွားရအောင်။",
     "title_k": "c_kakku",
     "title_en": "Shan State: the largest state of all, almost a quarter of Myanmar.",
     "title_my": "မြန်မာနိုင်ငံရဲ့ လေးပုံတစ်ပုံနီးပါး ကျယ်ဝန်းတဲ့ အကြီးဆုံး ပြည်နယ် ရှမ်းပြည်နယ်။",
     "title_ref": "shanstate",
     "slides": [
         S("u_inle_rowers", {"img": "u_inle_rowers", "title": "They row with their *legs*"},
           "On Inle Lake, Intha fishermen stand on one leg and row with the other.",
           "အင်းလေးကန်မှာ အင်းသား တံငါသည်တွေဟာ ခြေတစ်ဖက်နဲ့ ရပ်ပြီး ကျန်တစ်ဖက်နဲ့ လှော်ကြပါတယ်။", ref="inle"),
         S("c_shan_dancer", {"big": "Many *peoples*"},
           "Shan State is home to many peoples: the Shan, the Pa-O, the Intha of the lake, the Danu of Pindaya, and more.",
           "ရှမ်းပြည်နယ်မှာ လူမျိုးစု အများအပြား နေထိုင်ကြပါတယ် — ရှမ်း၊ ပအိုဝ်း၊ ကန်ပေါ်က အင်းသား၊ ပင်းတယက ဓနု နဲ့ တခြား လူမျိုးတွေ။",
           ref="danu", only="long"),
         S("c_kakku", {"value": "2,478", "label": "stupas at Kakku"},
           "At Kakku, 2,478 stupas stand together, cared for by the Pa-O people.",
           "ကက္ကူမှာ စေတီ ၂,၄၇၈ ဆူ စုစည်း တည်ရှိပြီး ပအိုဝ်း လူမျိုးတွေက စောင့်ရှောက်ထားကြပါတယ်။",
           sp="At Kakku, two thousand, four hundred and seventy-eight stupas stand together, cared for by the Pa-O people.",
           ref="kakku"),
         S("u_pao_women", {"img": "u_pao_women", "title": "*Pa-O* style"},
           "Pa-O women dress in dark indigo, crowned with bright turbans.",
           "ပအိုဝ်း အမျိုးသမီးတွေဟာ အပြာရင့်ရောင် ဝတ်စုံနဲ့ အရောင်တောက်တောက် ခေါင်းပေါင်းတွေ ပေါင်းကြပါတယ်။"),
         S("u_pindaya", {"img": "u_pindaya", "title": "The *spider* cave"},
           "At Pindaya, legend says a prince shot a giant spider to free seven princesses from this cave.",
           "ပင်းတယမှာ မင်းသားတစ်ပါးက ဒီဂူထဲ ပိတ်မိနေတဲ့ မင်းသမီး ခုနစ်ပါးကို ကယ်ဖို့ ပင့်ကူကြီးကို လေးနဲ့ ပစ်ခဲ့တယ်လို့ ဒဏ္ဍာရီ ရှိပါတယ်။",
           ref="pindaya"),
         S("c_pindaya_in", {"big": "Thousands of *golden* Buddhas"},
           "Inside, thousands of golden Buddha images fill the cave.",
           "ဂူထဲမှာတော့ ရွှေရောင် ဆင်းတုတော် ထောင်ပေါင်းများစွာ ရှိပါတယ်။"),
         S("u_taunggyi_balloon", {"img": "u_taunggyi_balloon", "title": "*Fire* balloons"},
           "Every Tazaungdaing full moon, Taunggyi launches fire balloons into the night sky.",
           "တန်ဆောင်တိုင် လပြည့်နေ့တိုင်း တောင်ကြီးမှာ မီးပုံးပျံတွေကို ညကောင်းကင်ထဲ လွှတ်တင်ကြပါတယ်။",
           ref="balloon", img_h=600),
         S("c_cherry", {"big": "*Cherry* blossoms"},
           "In the cool season, cherry trees bloom pink across the hills.",
           "ဆောင်းရာသီမှာ ချယ်ရီပန်းတွေ တောင်တန်းတစ်လျှောက် ပန်းရောင် ပွင့်ကြပါတယ်။"),
         S("c_harr_falls", {"big": "Hidden *waterfalls*"},
           "Waterfalls hide in the forests, like this one near Pinlaung.",
           "ပင်လောင်း အနီးကလို ရေတံခွန်တွေ တောအုပ်ထဲမှာ ပုန်းနေပါတယ်။", only="long"),
         S("c_lahpet", {"big": "Tea. *Coffee*. Wine."},
           "The Shan Hills grow tea, coffee, and even wine, from vineyards near Inle.",
           "ရှမ်းတောင်တန်းတွေမှာ လက်ဖက်၊ ကော်ဖီ နဲ့ အင်းလေးအနီးက စပျစ်ခြံတွေက ဝိုင်အထိ ထွက်ပါတယ်။"),
         S("c_shan_noodle", {"big": "*Shan* noodles"},
           "And of course, Shan noodles.",
           "ပြီးတော့ ရှမ်းခေါက်ဆွဲကိုလည်း မမေ့ပါနဲ့။"),
     ]},
    # ------------------------------------------------------------------ 4 Bamar regions
    {"id": "bamar", "name": "The *Bamar* Regions", "my": "တိုင်းဒေသကြီးများ",
     "map": ["Sagaing", "Mandalay", "Magway", "Bago", "Yangon", "Ayeyarwady", "Tanintharyi"], "hook_k": "c_bagan",
     "hook_en": "Myanmar has everything. Now, down the Irrawaddy, through the Bamar heartland.",
     "hook_my": "မြန်မာနိုင်ငံမှာ အရာအားလုံး ရှိပါတယ်။ အခု ဧရာဝတီမြစ်အတိုင်း ဗမာ့ နှလုံးသား ဒေသတွေကို ဖြတ်သွားရအောင်။",
     "title_k": "c_ubein",
     "title_en": "Seven regions, north to south: Sagaing, Mandalay, Magway, Bago, Yangon, Ayeyarwady and Tanintharyi.",
     "title_my": "မြောက်မှ တောင်သို့ တိုင်းဒေသကြီး ခုနစ်ခု — စစ်ကိုင်း၊ မန္တလေး၊ မကွေး၊ ပဲခူး၊ ရန်ကုန်၊ ဧရာဝတီ နဲ့ တနင်္သာရီ။",
     "slides": [
         S("u_bamar_dress", {"img": "u_bamar_dress", "title": "Silk and *gold*"},
           "Bamar women wear the htamein, a wrapped skirt; men wear the longyi and a gaung baung headwrap.",
           "ဗမာ အမျိုးသမီးတွေက ထဘီ၊ အမျိုးသားတွေက လုံချည် နဲ့ ခေါင်းပေါင်း ဝတ်ဆင်ကြပါတယ်။",
           sp="Bamar women wear the h-ta-main, a wrapped skirt; men wear the long-yee and a goung-boung headwrap.", img_h=600),
         S("u_kaunghmudaw", {"img": "u_kaunghmudaw", "title": "Sagaing: a *dome* of white"},
           "In Sagaing, the Kaunghmudaw Pagoda rises like a giant white dome.",
           "စစ်ကိုင်းမှာ ကောင်းမှုတော်ဘုရားဟာ ဖြူဖွေးတဲ့ အမိုးခုံးကြီးလို မြင့်မားနေပါတယ်။", ref="kaunghmudaw"),
         S("u_mandalay_moat", {"img": "u_mandalay_moat", "title": "Mandalay: the last *royal* palace"},
           "Mandalay Palace, built from 1857 to 1859, was the last royal palace of the Burmese kings.",
           "၁၈၅၇ ကနေ ၁၈၅၉ အထိ တည်ဆောက်ခဲ့တဲ့ မန္တလေး နန်းတော်ဟာ မြန်မာဘုရင်တွေရဲ့ နောက်ဆုံး နန်းတော်ပါ။",
           sp="Mandalay Palace, built from eighteen fifty-seven to eighteen fifty-nine, was the last royal palace of the Burmese kings.",
           ref="palace"),
         S("c_mdy_hill", {"big": "*240 m* of pagodas"},
           "Mandalay Hill, 240 metres high, is covered in pagodas, with a view over the whole city.",
           "အမြင့် မီတာ ၂၄၀ ရှိတဲ့ မန္တလေးတောင်ပေါ်မှာ ဘုရားတွေ ပြည့်နေပြီး မြို့တစ်မြို့လုံးကို မြင်ရပါတယ်။",
           ref="mdyhill", only="long"),
         S("u_mahamuni", {"img": "u_mahamuni", "title": "The *Mahamuni* Buddha"},
           "The Mahamuni Buddha, brought from Rakhine, is one of the most revered images in Myanmar.",
           "ရခိုင်ကနေ ပင့်ဆောင်လာခဲ့တဲ့ မဟာမုနိ ဘုရားဟာ မြန်မာနိုင်ငံမှာ အကြည်ညိုရဆုံး ဆင်းတုတော်တစ်ဆူပါ။",
           ref="mahamuni", only="long"),
         S("c_ubein", {"value": "1.2 km", "label": "of teak · U Bein Bridge, about 1850"},
           "U Bein Bridge: 1.2 kilometres of teak, built around 1850, and believed to be the longest teak bridge in the world.",
           "ဦးပိန်တံတားဟာ ၁၈၅၀ ဝန်းကျင်က ကျွန်းသစ်နဲ့ ဆောက်ခဲ့တဲ့ ၁.၂ ကီလိုမီတာ ရှည်တဲ့ တံတားပါ။ ကမ္ဘာ့အရှည်ဆုံး ကျွန်းတံတားလို့ ယုံကြည်ကြပါတယ်။",
           sp="U Bein Bridge: one point two kilometres of teak, built around eighteen fifty, and believed to be the longest teak bridge in the world.",
           ref="ubein"),
         S("c_bagan", {"value": "3,595", "label": "monuments on the plain of Bagan"},
           "And Bagan: 3,595 monuments on one plain, a UNESCO World Heritage Site since 2019.",
           "ပုဂံ — လွင်ပြင်တစ်ခုတည်းပေါ်မှာ အဆောက်အအုံ ၃,၅၉၅ ခု ရှိပြီး ၂၀၁၉ ကစပြီး ယူနက်စကို ကမ္ဘာ့အမွေအနှစ် ဖြစ်ပါတယ်။",
           sp="And Bagan: three thousand, five hundred and ninety-five monuments on one plain, a UNESCO World Heritage Site since twenty nineteen.",
           ref="bagan"),
         S("u_pol_carriage", {"img": "u_pol_carriage", "title": "Pyin Oo Lwin: *City of Flowers*"},
           "Pyin Oo Lwin, the old British hill station, still has its colonial houses, horse carriages and flower gardens.",
           "အင်္ဂလိပ်ခေတ် တောင်ပေါ်စခန်းမြို့ဟောင်း ပြင်ဦးလွင်မှာ ကိုလိုနီခေတ် အိမ်တွေ၊ မြင်းလှည်းတွေ နဲ့ ပန်းဥယျာဉ်တွေ ရှိနေဆဲပါ။",
           ref="pol"),
         S("c_pol_clock", {"big": "A British *clock tower*"},
           "Its clock tower still stands at the centre of town.",
           "မြို့လယ်မှာ နာရီစင်က အခုထိ ရပ်တည်နေဆဲပါ။", only="long"),
         S("u_shwemawdaw", {"img": "u_shwemawdaw", "title": "Bago: *Shwemawdaw*"},
           "In Bago, the Shwemawdaw Pagoda stands even taller than the Shwedagon.",
           "ပဲခူးမှာ ရွှေမော်ဓော ဘုရားဟာ ရွှေတိဂုံထက်တောင် ပိုမြင့်ပါတယ်။", ref="shwemawdaw"),
         S("u_kanbawzathadi", {"img": "u_kanbawzathadi", "title": "King Bayinnaung's *palace*"},
           "Nearby, King Bayinnaung's golden palace, first built in 1556, was rebuilt to its old design in the 1990s.",
           "အနီးမှာ ၁၅၅၆ မှာ စတင်ဆောက်ခဲ့တဲ့ ဘုရင့်နောင်ရဲ့ ကမ္ဘောဇသာဒီ ရွှေနန်းတော်ကို ၁၉၉၀ ပြည့်လွန်နှစ်တွေမှာ မူလပုံစံအတိုင်း ပြန်ဆောက်ခဲ့ပါတယ်။",
           sp="Nearby, King Bayinnaung's golden palace, first built in fifteen fifty-six, was rebuilt to its old design in the nineteen nineties.",
           ref="kanbawza", only="long"),
         S("u_shwedagon", {"img": "u_shwedagon", "title": "Yangon: *112 m* of gold"},
           "In Yangon, the Shwedagon Pagoda: 112 metres of gold, and the most sacred pagoda in Myanmar.",
           "ရန်ကုန်မှာ ရွှေတိဂုံဘုရား — အမြင့် ၁၁၂ မီတာ ရှိပြီး မြန်မာနိုင်ငံရဲ့ အမြင့်မြတ်ဆုံး စေတီတော်ပါ။",
           sp="In Yangon, the Shwedagon Pagoda: a hundred and twelve metres of gold, and the most sacred pagoda in Myanmar.",
           ref="shwedagon"),
         S("u_sule", {"img": "u_sule", "title": "*Sule*, the heart of downtown"},
           "Downtown grows around the Sule Pagoda, which legend says is even older than the Shwedagon.",
           "မြို့လယ်ဟာ ဆူးလေဘုရားကို ဗဟိုပြုထားပြီး ဒဏ္ဍာရီအရ ရွှေတိဂုံထက်တောင် ပိုသက်တမ်းရင့်တယ်လို့ ဆိုပါတယ်။",
           only="long"),
         S("c_secretariat", {"big": "Southeast Asia's most *colonial* city"},
           "Yangon has more colonial-era buildings than any other city in Southeast Asia.",
           "ရန်ကုန်မှာ ကိုလိုနီခေတ် အဆောက်အအုံတွေ အရှေ့တောင်အာရှမှာ အများဆုံး ရှိပါတယ်။", ref="yangon"),
         S("u_karaweik", {"img": "u_karaweik", "title": "*Karaweik* at sunset"},
           "On Kandawgyi Lake, Karaweik Hall glows at sunset, shaped like a royal barge.",
           "ကန်တော်ကြီးပေါ်မှာ ဘုရင့်လှေတော် ပုံသဏ္ဌာန် ကရဝိက် ဆောင်ဟာ နေဝင်ချိန်မှာ ထိန်ထိန်လင်း နေပါတယ်။", only="long"),
         S("c_mohinga", {"big": "*Mohinga* for breakfast"},
           "Start the day with mohinga: fish soup with rice noodles, Myanmar's national dish.",
           "မနက်ခင်းကို ငါးဟင်းရည်နဲ့ မုန့်ဖတ်ပါတဲ့ မြန်မာ့ အမျိုးသား အစားအစာ မုန့်ဟင်းခါးနဲ့ စလိုက်ပါ။", ref="mohinga"),
         S("c_streetfood", {"big": "A city of *street food*"},
           "And Yangon's streets are one long food market, from tea shops to noodle stalls.",
           "ရန်ကုန်လမ်းတွေကတော့ လက်ဖက်ရည်ဆိုင်ကနေ ခေါက်ဆွဲဆိုင်အထိ အစားအသောက် ဈေးတန်းရှည်ကြီး တစ်ခုပါပဲ။", only="long"),
         S("u_pathein_umbrellas", {"img": "u_pathein_umbrellas", "title": "Pathein *umbrellas*"},
           "In the Ayeyarwady delta, Pathein is famous for hand-painted umbrellas, and for its sweet halawa.",
           "ဧရာဝတီ မြစ်ဝကျွန်းပေါ်က ပုသိမ်မြို့ဟာ လက်ရေးပန်းချီ ထီးတွေ နဲ့ ချိုမြိန်တဲ့ ပုသိမ်ဟလဝါ ကြောင့် နာမည်ကြီးပါတယ်။"),
         S("c_umbrella_make", {"big": "Made by *hand*"},
           "Each one is made by hand, on a bamboo frame, a craft passed down for more than a hundred years.",
           "ထီးတစ်လက်ချင်းစီကို ဝါးဘောင်ပေါ်မှာ လက်နဲ့ ပြုလုပ်ကြပြီး နှစ်တစ်ရာကျော် လက်ဆင့်ကမ်းလာတဲ့ လက်မှုပညာပါ။",
           ref="umbrella", only="long"),
         S("u_islands", {"img": "u_islands", "title": "About *800* islands"},
           "Far south, the Myeik Archipelago: about 800 islands in the Andaman Sea.",
           "တောင်ဘက်စွန်းက မြိတ်ကျွန်းစုမှာ ကပ္ပလီပင်လယ်ထဲက ကျွန်း ၈၀၀ ခန့် ရှိပါတယ်။", ref="myeik"),
         S("u_cuttlefish", {"img": "u_cuttlefish", "title": "Imagine *scuba diving*"},
           "Imagine scuba diving here. Lampi Island is Myanmar's only marine national park.",
           "ဒီမှာ ရေငုပ်ဖို့ စိတ်ကူးကြည့်ပါ။ လန်ပိကျွန်းဟာ မြန်မာနိုင်ငံရဲ့ တစ်ခုတည်းသော ပင်လယ် အမျိုးသားဥယျာဉ် ဖြစ်ပါတယ်။",
           ref="lampi"),
         S("u_lagoon", {"big": "Cape *Bayintnaung*: the very end"},
           "And at Cape Bayintnaung, Myanmar ends at its southern tip.",
           "ဘုရင့်နောင်အငူမှာတော့ မြန်မာနိုင်ငံရဲ့ တောင်ဘက် အစွန်ဆုံးကို ရောက်ပါပြီ။"),
     ]},
    # ------------------------------------------------------------------ 5 Rakhine
    {"id": "rakhine", "name": "*Rakhine* State", "my": "ရခိုင်ပြည်နယ်", "map": ["Rakhine"], "hook_k": "c_ngapali2",
     "hook_en": "Myanmar has everything. Now, west, over the Rakhine mountains to the sea.",
     "hook_my": "မြန်မာနိုင်ငံမှာ အရာအားလုံး ရှိပါတယ်။ အခု ရခိုင်ရိုးမကို ကျော်ပြီး ပင်လယ်ဆီ သွားရအောင်။",
     "title_k": "c_mrauku_mist",
     "title_en": "Rakhine State, on the Bay of Bengal.",
     "title_my": "ဘင်္ဂလားပင်လယ်အော် ကမ်းစပ်က ရခိုင်ပြည်နယ်။",
     "slides": [
         S("c_ngapali2", {"big": "*Ngapali* Beach"},
           "Ngapali, Myanmar's best-known beach: kilometres of white sand on the Bay of Bengal.",
           "မြန်မာနိုင်ငံရဲ့ အကျော်ကြားဆုံး ကမ်းခြေ ငပလီ — ဘင်္ဂလားပင်လယ်အော် ကမ်းစပ်မှာ သဲဖြူဖြူ ကီလိုမီတာ ချီ ရှည်ပါတယ်။"),
         S("c_mrauku", {"value": "1430–1785", "label": "Mrauk U, the royal capital"},
           "Mrauk U was the capital of the Rakhine kingdom from 1430 to 1785.",
           "မြောက်ဦးဟာ ၁၄၃၀ ကနေ ၁၇၈၅ အထိ ရခိုင်ဘုရင့်နိုင်ငံရဲ့ မြို့တော် ဖြစ်ခဲ့ပါတယ်။",
           sp="Mrauk U was the capital of the Rakhine kingdom from fourteen thirty to seventeen eighty-five.", ref="mrauku"),
         S("c_mrauku", {"big": "The *greatest* Rakhine kingdom"},
           "At its height, it was the largest and most powerful Rakhine kingdom in history.",
           "အထွတ်အထိပ် ရောက်ချိန်မှာ သမိုင်းတစ်လျှောက် အကြီးဆုံးနဲ့ အင်အားအကြီးဆုံး ရခိုင်ဘုရင့်နိုင်ငံ ဖြစ်ခဲ့ပါတယ်။",
           ref="mrauku", only="long", pos="center 30%"),
         S("c_mrauku_mist", {"big": "Stone temples in the *mist*"},
           "Its stone temples still rise from the morning mist.",
           "ကျောက်ဘုရားတွေဟာ မနက်ခင်း မြူခိုးတွေကြားမှာ အခုထိ ထီးထီးမားမား ရှိနေဆဲပါ။"),
         S("c_shittaung", {"big": "Shittaung: *80,000* images"},
           "Its name, Shittaung, means eighty thousand, for the Buddha images said to be inside.",
           "ရှစ်သောင်း ဆိုတဲ့ နာမည်ဟာ အထဲမှာ ရှိတယ်ဆိုတဲ့ ဆင်းတုတော် ရှစ်သောင်းကို ရည်ညွှန်းပါတယ်။", only="long"),
         S("c_ngapali2", {"big": "Natural *gas* offshore"},
           "Off the coast lie fields of natural gas.",
           "ကမ်းလွန် ပင်လယ်ပြင်မှာ သဘာဝဓာတ်ငွေ့ သိုက်တွေ ရှိပါတယ်။"),
         S("c_ngapali2", {"big": "*Islands* off the coast"},
           "Off the coast lie large islands too, like Ramree and Cheduba.",
           "ကမ်းလွန်မှာ ရမ်းဗြဲ၊ မာန်အောင် လို ကျွန်းကြီးတွေလည်း ရှိပါတယ်။",
           sp="Off the coast lie large islands too, like Ram-ree and Che-du-ba.", ref="rakhinestate", only="long", pos="center 80%"),
         S("c_montdi", {"big": "Rakhine *mont di*"},
           "And Rakhine mont di: rice noodles in a fiery fish broth, the most popular mont di in Myanmar.",
           "ပြီးတော့ စပ်ရှိန်းရှိန်း ငါးဟင်းရည်နဲ့ ရခိုင်မုန့်တီ — မြန်မာနိုင်ငံမှာ လူကြိုက်အများဆုံး မုန့်တီ ဖြစ်ပါတယ်။",
           ref="montdi"),
     ]},
    # ------------------------------------------------------------------ 6 Kayah
    {"id": "kayah", "name": "*Kayah* State", "my": "ကယားပြည်နယ်", "map": ["Kayah"], "hook_k": "c_taungkwe",
     "hook_en": "Myanmar has everything. Now, east again, to the smallest state.",
     "hook_my": "မြန်မာနိုင်ငံမှာ အရာအားလုံး ရှိပါတယ်။ အခု အရှေ့ဘက် အသေးဆုံး ပြည်နယ်ဆီ သွားရအောင်။",
     "title_k": "c_loikaw",
     "title_en": "Kayah State, home of the Karenni, the smallest of Myanmar's seven states by population.",
     "title_my": "မြန်မာ့ ပြည်နယ် ခုနစ်ခုထဲမှာ လူဦးရေ အနည်းဆုံးဖြစ်တဲ့ ကရင်နီ လူမျိုးတွေရဲ့ ကယားပြည်နယ်။",
     "title_ref": "kayahstate",
     "slides": [
         S("c_taungkwe", {"big": "The *broken* mountain"},
           "In Loikaw, Taung Kwe means broken mountain: twelve pagodas on nine rocky peaks.",
           "လွိုင်ကော်မှာ 'တောင်ကွဲ' လို့ အဓိပ္ပာယ်ရတဲ့ တောင်ကွဲစေတီ — ကျောက်တောင်ထိပ် ကိုးခုပေါ်မှာ စေတီ ဆယ့်နှစ်ဆူ ရှိပါတယ်။",
           ref="taungkwe"),
         S("u_kayan_women", {"img": "u_kayan_women", "title": "Rings of *brass*"},
           "Kayan Lahwi women are known for their brass neck coils.",
           "ကယန်း လဟွီ အမျိုးသမီးတွေဟာ ကြေးဝါ လည်ပင်းကွင်းတွေကြောင့် လူသိများပါတယ်။"),
         S("u_kayan_women", {"img": "u_kayan_women", "title": "*Kayan* heritage"},
           "The Kayan are a subgroup of the Karenni, and their villages keep their own songs, crafts and dress.",
           "ကယန်းဟာ ကရင်နီ လူမျိုးရဲ့ မျိုးနွယ်စုခွဲ တစ်ခုဖြစ်ပြီး ရွာတွေမှာ ကိုယ်ပိုင် သီချင်း၊ လက်မှုပညာ နဲ့ ဝတ်စုံတွေကို ထိန်းသိမ်းထားကြပါတယ်။",
           only="long"),
         S("c_loikaw", {"big": "Kayah *red*"},
           "And Kayah dress is bright red: red cloaks, white shawls and silver jewellery.",
           "ကယားရိုးရာ ဝတ်စုံကတော့ အနီရောင် တောက်တောက်ပါ — အနီရောင် ဝတ်ရုံ၊ ပုဝါဖြူ နဲ့ ငွေထည် လက်ဝတ်ရတနာတွေ။"),
         S("c_taungkwe", {"big": "*Kay Htoe Boe*"},
           "Each spring, the Kay Htoe Boe festival raises a sacred pole, praying for a good harvest, good weather and peace.",
           "နွေဦးတိုင်း ကေ့ထျိုးဘိုး ပွဲတော်မှာ ကောက်ပဲသီးနှံ ဖြစ်ထွန်းဖို့၊ ရာသီဥတု မျှတဖို့ နဲ့ ငြိမ်းချမ်းဖို့ ဆုတောင်းပြီး တံခွန်တိုင်ကို စိုက်ထူကြပါတယ်။",
           ref="kayhtoeboe", pos="center 30%"),
         S("c_taungkwe", {"big": "Kayah *sausage*"},
           "And taste Kayah sausage, spiced with Sichuan pepper.",
           "ပြီးတော့ မက်ခါ (ဆီချွမ် ငရုတ်ကောင်း) နဲ့ အရသာ ဖော်ထားတဲ့ ကယားဝက်အူချောင်းကို မြည်းကြည့်ပါ။", pos="center 70%"),
     ]},
    # ------------------------------------------------------------------ 7 Kayin
    {"id": "kayin", "name": "*Kayin* State", "my": "ကရင်ပြည်နယ်", "map": ["Kayin"], "hook_k": "c_kyaukkalat",
     "hook_en": "Myanmar has everything. Now, south, to the limestone mountains of Hpa-An.",
     "hook_my": "မြန်မာနိုင်ငံမှာ အရာအားလုံး ရှိပါတယ်။ အခု တောင်ဘက်က ဘားအံ ထုံးကျောက်တောင်တွေဆီ သွားရအောင်။",
     "title_k": "c_zwegabin",
     "title_en": "Kayin State, the homeland of the Karen.",
     "title_my": "ကရင်လူမျိုးတွေရဲ့ ဇာတိမြေ ကရင်ပြည်နယ်။",
     "slides": [
         S("c_kyaukkalat", {"big": "A pagoda on a *rock*"},
           "Kyauk Kalat: a pagoda perched on a pillar of rock, in the middle of a lake.",
           "ကျောက်ကလပ် — ရေကန်အလယ်က ကျောက်တိုင်ထိပ်မှာ တည်ထားတဲ့ ဘုရား။"),
         S("c_zwegabin", {"value": "722 m", "label": "Mount Zwegabin"},
           "Mount Zwegabin rises 722 metres above Hpa-An.",
           "ဇွဲကပင်တောင်ဟာ ဘားအံမြို့အထက် မီတာ ၇၂၂ မြင့်ပါတယ်။",
           sp="Mount Zwegabin rises seven hundred and twenty-two metres above Hpa-An.", ref="zwegabin"),
         S("c_saddan", {"big": "Saddan *Cave*"},
           "Saddan Cave runs 107 metres through the mountain, full of Buddha images, and opens onto a hidden lake.",
           "ဆဒ္ဒန်ဂူဟာ တောင်ကို ဖြတ်ပြီး မီတာ ၁၀၇ ရှည်ပါတယ်။ ဂူထဲမှာ ဆင်းတုတော်တွေ ရှိပြီး ထွက်ပေါက်မှာ ရေကန်တစ်ခု ရှိပါတယ်။",
           sp="Saddan Cave runs a hundred and seven metres through the mountain, full of Buddha images, and opens onto a hidden lake.",
           ref="saddan"),
         S("c_saddan", {"big": "The *elephant* king"},
           "It is named after Saddan, the king of elephants, who legend says lived nearby.",
           "ဒဏ္ဍာရီအရ အနီးမှာ နေထိုင်ခဲ့တဲ့ ဆင်မင်း ဆဒ္ဒန် ရဲ့ အမည်ကို မှည့်ထားတာပါ။", ref="saddan", only="long", pos="center 70%"),
         S("c_karen_white", {"big": "White for the *unmarried*"},
           "Unmarried Karen women wear long white dresses; men often wear red shirts.",
           "အိမ်ထောင်မပြုရသေးတဲ့ ကရင်အမျိုးသမီးတွေက ဝတ်ရုံရှည် အဖြူ ဝတ်ကြပြီး အမျိုးသားတွေက အနီရောင် အင်္ကျီ ဝတ်လေ့ ရှိပါတယ်။",
           ref="karenny"),
         S("c_don", {"big": "The *Don* dance"},
           "The Don dance means agreement: dancers move as one, and a UNESCO listing is being sought for it.",
           "'ဒုံး' ဆိုတာ သဘောတူညီမှု လို့ အဓိပ္ပာယ်ရပါတယ်။ ကချေသည်တွေ တစ်သားတည်း ကကြပြီး ယူနက်စကို အမွေအနှစ် စာရင်းဝင်ဖို့ ကြိုးစားနေပါတယ်။",
           ref="don"),
         S("c_karen_kids_dance", {"big": "Karen *New Year*"},
           "Karen New Year falls on the first day of Pyatho, when the rice harvest ends.",
           "ကရင်နှစ်သစ်ကူးဟာ ပြာသိုလဆန်း ၁ ရက်နေ့ ဖြစ်ပြီး စပါးရိတ်သိမ်းချိန် ပြီးဆုံးတာကို ကျင်းပကြပါတယ်။", ref="karenny"),
     ]},
    # ------------------------------------------------------------------ 8 Mon
    {"id": "mon", "name": "*Mon* State", "my": "မွန်ပြည်နယ်", "map": ["Mon"], "hook_k": "c_goldenrock",
     "hook_en": "Myanmar has everything. And finally, Mon State.",
     "hook_my": "မြန်မာနိုင်ငံမှာ အရာအားလုံး ရှိပါတယ်။ နောက်ဆုံးအနေနဲ့ မွန်ပြည်နယ်။",
     "title_k": "c_winsein",
     "title_en": "Mon State, home of the Mon, who helped spread Theravada Buddhism across mainland Southeast Asia.",
     "title_my": "အရှေ့တောင်အာရှ ကုန်းမြေပေါ် ထေရဝါဒ ဗုဒ္ဓဘာသာ ပြန့်ပွားစေခဲ့တဲ့ မွန်လူမျိုးတွေရဲ့ မွန်ပြည်နယ်။",
     "title_ref": "mon",
     "slides": [
         S("c_goldenrock", {"big": "The rock that *never falls*"},
           "The Golden Rock looks ready to roll off the cliff. Legend says a single hair of the Buddha holds it in place.",
           "ကျိုက်ထီးရိုး ကျောက်တုံးကြီးဟာ ချောက်ကမ်းပါးက လိမ့်ကျတော့မလိုပါ။ ဒဏ္ဍာရီအရ ဗုဒ္ဓရဲ့ ဆံတော်တစ်ချောင်းက ထိန်းထားတယ်လို့ ဆိုပါတယ်။",
           ref="kyaiktiyo"),
         S("c_winsein", {"value": "180 m", "label": "the world's largest reclining Buddha"},
           "Near Mudon, Win Sein Taw Ya: a reclining Buddha 180 metres long, the largest in the world.",
           "မုဒုံအနီးက ဝင်းစိန်တောရမှာ အရှည် မီတာ ၁၈၀ ရှိတဲ့ ကမ္ဘာ့အကြီးဆုံး လျောင်းတော်မူ ဆင်းတုတော် ရှိပါတယ်။",
           sp="Near Mudon, Win Sein Taw Ya: a reclining Buddha a hundred and eighty metres long, the largest in the world.",
           ref="winsein"),
         S("c_winsein_face", {"big": "You can walk *inside*"},
           "And you can walk inside: its floors hold scenes from the life of the Buddha.",
           "အထဲကိုလည်း ဝင်လို့ရပါတယ် — အထပ်တွေမှာ ဗုဒ္ဓဝင် ပုံတွေ ရှိပါတယ်။", ref="winsein", only="long"),
         S("c_mon_girls", {"big": "Mon *dress*"},
           "Mon dress is worn with pride at every festival.",
           "မွန်ရိုးရာ ဝတ်စုံကို ပွဲတော်တိုင်းမှာ ဂုဏ်ယူစွာ ဝတ်ဆင်ကြပါတယ်။", pos="center 30%"),
         S("c_yele", {"big": "A pagoda in the *sea*"},
           "Mon State has 566 kilometres of Andaman coast. At Kyaikkhami, the Yele Pagoda stands out in the sea.",
           "မွန်ပြည်နယ်မှာ ကပ္ပလီပင်လယ် ကမ်းရိုးတန်း ကီလိုမီတာ ၅၆၆ ရှည်ပါတယ်။ ကျိုက္ခမီမှာတော့ ရေလယ်ဘုရားဟာ ပင်လယ်ထဲမှာ တည်ရှိနေပါတယ်။",
           sp="Mon State has five hundred and sixty-six kilometres of Andaman coast. At Chaik-kah-mee, the Yay-lay Pagoda stands out in the sea.",
           ref="kyaikkhami", only="long"),
         S("c_goldenrock3", {"big": "*Thingyan* rice"},
           "At New Year, the Mon serve Thingyan rice: rice in candle-scented water, with fried dried fish.",
           "သင်္ကြန်မှာ မွန်လူမျိုးတွေက ဖယောင်းတိုင် ရနံ့သင်းတဲ့ ရေထဲမှာ စိမ်ထားတဲ့ ထမင်းကို ငါးခြောက်ကြော်နဲ့ တွဲပြီး ကျွေးကြပါတယ်။",
           ref="thingyanrice", pos="center 70%"),
         S("c_goldenrock3", {"big": "Mohinga, the *Mon* way"},
           "And in Mawlamyine, mohinga comes the Mon way, with a thinner broth, peas and green beans.",
           "မော်လမြိုင်မှာတော့ ပဲစေ့၊ ပဲတောင့်ရှည်တွေ ပါတဲ့ အရည်ကျဲကျဲ မွန်စတိုင် မုန့်ဟင်းခါး ရှိပါတယ်။",
           ref="mohingamon", only="long", pos="center 30%"),
     ]},
]


# ---------------------------------------------------------------- scene builders (shared by the long video and the Shorts)
def _line(en, my, sp=None):
    d = {"en": en, "my": my}
    s = say(sp or en)
    if s != en:
        d["say"] = s
    return d


_SIZES = {}


def _size(k):
    """Pixel size of a photo in this episode's images folder."""
    if k not in _SIZES:
        from PIL import Image
        from pathlib import Path
        with Image.open(Path(__file__).resolve().parent / "images" / f"{k}.jpg") as im:
            _SIZES[k] = im.size
    return _SIZES[k]


def make_scenes(st, mode, img, credits):
    """Scenes for one state. mode "short" or "long". img = path prefix of the images folder, relative to the episode."""

    def bg(k, dim, pos=None):
        if k.startswith("u_"):  # the owner's photo: a blurred copy behind its own framed card, no per-photo credit
            b = {"src": f"{img}{k}.jpg", "dim": dim}
        else:
            c = credits.get(k)
            b = {"src": f"{img}{k}.jpg", "dim": dim}
            if c:
                b.update(credit=c["short"] + " (Wikimedia Commons)", credit_full=c["full"])
        if pos:
            b["pos"] = pos
        return b

    def scene(k, beat, line, dim=.4, pos=None, **kw):
        d = {"type": "story", "reveal": True, "items": [beat], "bg": bg(k, dim, pos), "lines": [line]}
        d.update(kw)
        return d

    def view(sl, kicker):
        """A slide is the photo itself, full screen and bright, with a small place label. Subtitles sit on the photo."""
        k, b = sl["k"], sl["b"]
        src = f"{img}{k}.jpg"
        w, h = _size(k)
        a = w / h
        b2 = {"src": src, "dim": 0, "clean": True}
        if mode == "long" and a < 0.95:
            b2["fit"] = True          # portrait photo in a wide frame: show all of it
        elif mode == "short" and a > 0.95:
            b2["pan"] = True          # wide view in a tall frame: pan across it
        elif sl.get("pos"):
            b2["pos"] = sl["pos"]
        c = credits.get(k)
        if c and k.startswith("c_"):
            b2.update(credit=c["short"] + " (Wikimedia Commons)", credit_full=c["full"])
        d = {"type": "view", "kicker": kicker, "bg": b2, "lines": [_line(sl["en"], sl["my"], sl.get("sp"))]}
        if "value" in b:
            d.update(value=b["value"], title=b.get("label", ""))
        else:
            d["title"] = b.get("big") or b.get("title", "")
        return d

    out = []
    if mode == "short":
        out.append(("hook", scene(st["hook_k"], {"big": "Myanmar has *everything*."}, _line(st["hook_en"], st["hook_my"]), .18)))
    title = {"state": st["map"], "name": st["name"], "my": st["my"]}
    out.append(("title", scene(st["title_k"], title, _line(st["title_en"], st["title_my"]), .3,
                               chapter_label=st["name"].replace("*", ""))))
    kicker = st["name"].replace("*", "")
    for i, sl in enumerate(st["slides"]):
        if sl.get("only") and sl["only"] != mode:
            continue
        out.append((f"s{i}", view(sl, kicker)))
    if mode == "short":
        last = st["slides"][-1]
        out.append(("end", scene(last["k"], END["b"], _line(END["en"], END["my"]), .28, last.get("pos"))))
    return out
