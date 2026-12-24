"""Shared by Episode 14 (long video) and Shorts pack 08 (three Shorts): Myanmar's 135 "national races".

The eight major races and their groups, shown with photos of traditional dress and a 3D relief map; where the number
135 came from and why it is disputed; and who was left off the list (Gurkhas, Panthay, Pashu, most people of Indian and
Chinese descent, and the Rohingya). Every claim is checked in RESEARCH.md. Photos: Wikimedia Commons (images/).

New visual style for this episode (pipeline/motion.py): fast photo reels, a tilted relief map with a flying camera,
135 dots that split into eight races, and citizenship cards.

A slide is one scene with one narration line (dots and terrain slides can hold two).
  sh     which Shorts use it: "1" = 135 races in a minute, "2" = where 135 came from, "3" = left off the list
  only   "long" keeps it out of the Shorts; "short" keeps it out of the long video
"""
from pathlib import Path

HERE = Path(__file__).resolve().parent
MAP = str(HERE / "map")

SAY = {
    # longest first wins; changes only what the voice says, never the subtitles
    "taingyintha": "tine-yin-tha", "Taingyintha": "Tine-yin-tha", "Jinghpaw": "Jing-paw", "Rawang": "Ra-wang",
    "Kayah": "Ka-yah", "Kayan": "Ka-yan", "Padaung": "Pa-daung", "Kayin": "Ka-yin", "Sgaw": "S-gaw", "Pwo": "Pwo",
    "Bamar": "Ba-mar", "Dawei": "Da-way", "Beik": "Bake", "Kadu": "Ka-doo", "Rakhine": "Ra-kine", "Kamein": "Ka-main",
    "Mro": "Mro", "Thet": "Thet", "Daingnet": "Dyne-net", "Mrauk U": "Mrauk Oo", "Intha": "In-tha", "Inle": "In-lay",
    "Pa-O": "Pa-oh", "Danu": "Da-noo", "Palaung": "Pa-laung", "Lahu": "La-hoo", "Akha": "Ah-ka", "Kokang": "Ko-kang",
    "Lushay": "Loo-shay", "Lyente": "Lyen-tay", "Gamanii": "Ga-ma-nee", "Gurkhas": "Gurkas", "Gurkha": "Gurka",
    "Pyin Oo Lwin": "Pyin Oo Lu-in", "Mogok": "Mo-gok", "Myitkyina": "Myit-chee-na", "Suk Bahadur": "Sook Ba-ha-door",
    "Panthay": "Pan-thay", "Pashu": "Pa-shoo", "Kawthaung": "Kaw-thaung", "Rohingya": "Ro-hing-ya", "Manau": "Ma-now",
    "Myanmar's": "Myan-mar's", "Hkakabo": "Ka-ka-bo",
}


def say(text):
    for a in sorted(SAY, key=len, reverse=True):
        text = text.replace(a, SAY[a])
    return text


# map positions (lon, lat)
MYITKYINA, LOIKAW, HPAAN, HAKHA = (97.39, 25.38), (97.21, 19.67), (97.63, 16.89), (93.61, 22.64)
MANDALAY, YANGON, MAWLAMYINE, SITTWE, MRAUKU = (96.08, 21.97), (96.16, 16.80), (97.63, 16.49), (92.90, 20.15), (93.19, 20.59)
TAUNGGYI, INLE, LASHIO, KENGTUNG = (97.04, 20.79), (96.91, 20.55), (97.75, 22.93), (99.60, 21.29)
PYINOOLWIN, MOGOK, KAWTHAUNG, MAUNGDAW, COXS = (96.47, 22.03), (96.50, 22.92), (98.55, 9.98), (92.37, 20.82), (91.98, 21.43)
DAWEI, MYEIK = (98.20, 14.08), (98.60, 12.44)

RACES = {  # name: (Burmese, groups, colour, label position)
    "Kachin": ("ကချင်", 12, "#e03b4f", (97.4, 26.2)), "Kayah": ("ကယား", 9, "#f08a24", (97.25, 19.3)),
    "Kayin": ("ကရင်", 11, "#19b39c", (97.75, 17.2)), "Chin": ("ချင်း", 53, "#f4b324", (93.55, 22.0)),
    "Bamar": ("ဗမာ", 9, "#9b6bd6", (95.6, 20.6)), "Mon": ("မွန်", 1, "#3f86e0", (97.55, 16.0)),
    "Rakhine": ("ရခိုင်", 7, "#e05fa0", (93.7, 19.6)), "Shan": ("ရှမ်း", 33, "#7cc242", (98.3, 21.8)),
}
# label anchors for the whole-country overview (labels point east or west so they don't pile up)
OVER = {"Kachin": (97.6, 26.0), "Shan": (98.6, 21.8), "Kayah": (97.3, 19.4), "Kayin": (97.9, 17.3), "Mon": (97.75, 15.6),
        "Chin": (93.5, 22.4), "Rakhine": (93.6, 19.9), "Bamar": (95.4, 17.8)}
STATE_OF = {"Kachin": ["Kachin"], "Kayah": ["Kayah"], "Kayin": ["Kayin"], "Chin": ["Chin"], "Mon": ["Mon"],
            "Rakhine": ["Rakhine"], "Shan": ["Shan"],
            "Bamar": ["Mandalay", "Magway", "Sagaing", "Bago", "Yangon", "Ayeyarwady", "Tanintharyi"]}

# The 135 names as published (English), in list order: used for the name walls (no Burmese spellings invented)
LIST = {
    "Kachin": ["Kachin", "Trone", "Dalaung", "Jinghpaw", "Guari", "Hkahku", "Duleng", "Maru (Lawgore)", "Rawang", "Lashi (La Chit)",
               "Atsi", "Lisu"],
    "Kayah": ["Kayah", "Zayein", "Ka-Yun (Padaung)", "Gheko", "Kebar", "Bre (Ka-Yaw)", "Manu Manaw", "Yin Talai", "Yin Baw"],
    "Kayin": ["Kayin", "Kayinpyu", "Pa-Le-Chi", "Mon Kayin (Sarpyu)", "Sgaw", "Ta-Lay-Pwa", "Paku", "Bwe", "Monnepwa", "Monpwa",
              "Shu (Pwo)"],
    "Chin": ["Chin", "Meithei (Kathe)", "Saline", "Ka-Lin-Kaw (Lushay)", "Khami", "Awa Khami", "Khawno", "Kaungso",
             "Kaung Saing Chin", "Kwelshin", "Kwangli (Sim)", "Gunte (Lyente)", "Gwete", "Ngorn", "Zizan", "Sentang", "Saing Zan",
             "Za-How", "Zotung", "Zo-Pe", "Zo", "Zahnyet (Zanniet)", "Tapong", "Tiddim (Hai-Dim)", "Tay-Zan", "Taishon", "Thado",
             "Torr", "Dim", "Dai (Yindu)", "Naga", "Tangkhul", "Malin", "Panun", "Magun", "Matu", "Miram (Mara)", "Mi-er", "Mgan",
             "Lushei (Lushay)", "Laymyo", "Lyente", "Lawhtu", "Lai", "Laizao", "Wakim (Mro)", "Haulngo", "Anu", "Anun", "Oo-Pu",
             "Lhinbu", "Asho (Plain)", "Rongtu"],
    "Bamar": ["Bamar", "Dawei", "Beik", "Yaw", "Yabein", "Kadu", "Ganan", "Salon", "Hpon"],
    "Mon": ["Mon"],
    "Rakhine": ["Rakhine", "Kamein", "Kwe Myi", "Daingnet", "Maramagyi", "Mro", "Thet"],
    "Shan": ["Shan", "Yun (Lao)", "Kwi", "Pyin", "Yao", "Danaw", "Pale", "En", "Son", "Khamu", "Kaw (Akha-E-Kaw)", "Kokang",
             "Khamti Shan", "Hkun", "Taungyo", "Danu", "Palaung", "Man Zi", "Yin Kya", "Yin Net", "Shan Gale", "Shan Gyi", "Lahu",
             "Intha", "Eik-swair", "Pa-O", "Tai-Loi", "Tai-Lem", "Tai-Lon", "Tai-Lay", "Maingtha", "Maw Shan", "Wa"],
}
assert sum(len(v) for v in LIST.values()) == 135


def R(shots, en, my, sp=None, sh="", only=None, **kw):
    """A fast photo reel: shots = photo keys (images/c_<k>.jpg), or ("pair", k1, k2, label1, label2), or (k, label, sub)."""
    d = {"k": "reel", "shots": shots, "en": en, "my": my, "sh": sh}
    d.update(kw)
    for a, b in (("sp", sp), ("only", only)):
        if b:
            d[a] = b
    return d


def T(en, my, sp=None, sh="", only=None, **kw):
    """A 3D relief-map slide (scene_terrain)."""
    d = {"k": "terrain", "en": en, "my": my, "sh": sh}
    d.update(kw)
    for a, b in (("sp", sp), ("only", only)):
        if b:
            d[a] = b
    return d


def X(kind, en, my, sp=None, sh="", only=None, **kw):
    """Any other motion slide: dots, cards, names."""
    d = {"k": kind, "en": en, "my": my, "sh": sh}
    d.update(kw)
    for a, b in (("sp", sp), ("only", only)):
        if b:
            d[a] = b
    return d


def race_map(name, en, my, sp=None, sh="", only=None, cam_from=None, **kw):
    """Fly from the whole country into one race's state(s); draw its border and stand its name up on the map."""
    my_name, n, col, (lx, ly) = RACES[name]
    z = 0.62 if name != "Bamar" else 0.42
    start = cam_from or [96.5, 19.5, 0.27, 0, 0]
    labels = [{"lon": lx, "lat": ly, "text": name, "my": my_name, "at": 1.6, "kind": "big", "color": col}] + kw.pop("towns", [])
    return T(en, my, sp=sp, sh=sh, only=only, cam=[start, [lx, ly - 1.2, z, 46, -6]], states={s: col for s in STATE_OF[name]},
             draw_at=1.0, draw_step=.12, labels=labels, title=kw.pop("title", f"{n} group{'s' if n > 1 else ''}"), kicker=kw.pop("kicker", None), **kw)


def town(p, text, at=2.6, k=.75):
    return {"lon": p[0], "lat": p[1], "text": text, "kind": "town", "at": at, "k": k}


def reel_title(name):
    my_name, n, col, _ = RACES[name]
    return {"name": name, "name_my": my_name, "count": f"{n} group{'s' if n > 1 else ''}", "color": col}


CHAPTERS = [
    ("Intro", [
        R(["kac_0", "kac_6", "kyn_41", "kyn_8", "chn_0*2"],
          "Red and silver in the far north. Brass coils in the eastern hills. Tattooed faces in the western mountains.",
          "မြောက်ဖျားဒေသက အနီနဲ့ ငွေရောင် ဝတ်စုံတွေ။ အရှေ့ဘက် တောင်တန်းက ကြေးကွင်းတွေ။ အနောက်ဘက် တောင်တန်းက မျက်နှာ ဆေးမင်ကြောင်တွေ။",
          sh="1", only="long", first_trans=False),
        X("dots", "Myanmar officially counts one hundred and thirty-five national races. But who made that list? Where did the number come from? And who was left off it?",
          "မြန်မာနိုင်ငံမှာ တရားဝင် တိုင်းရင်းသား ၁၃၅ မျိုး ရှိတယ်လို့ သတ်မှတ်ထားပါတယ်။ ဒါပေမဲ့ ဒီစာရင်းကို ဘယ်သူ ပြုစုခဲ့တာလဲ။ ဒီဂဏန်း ဘယ်က လာတာလဲ။ စာရင်းထဲ မပါခဲ့သူတွေကရော ဘယ်သူတွေလဲ။",
          group="dots", split_at=-8.5),
        X("dots", "In Burmese they are called taingyintha. Officially there are one hundred and thirty-five groups, sorted into eight major races.",
          "မြန်မာလို တိုင်းရင်းသား လို့ ခေါ်ပါတယ်။ တရားဝင်အားဖြင့် လူမျိုးစု ၁၃၅ စု ရှိပြီး အဓိက တိုင်းရင်းသား ၈ မျိုး အောက်မှာ ခွဲထားပါတယ်။",
          sh="1", group="dots"),
    ]),
    ("Eight races", [
        T("Seven of them have a state named after them: Kachin, Kayah, Kayin, Chin, Mon, Rakhine and Shan. The eighth, the Bamar, are the largest group, living mostly in the central plains.",
          "အဲဒီထဲက ခုနစ်မျိုးမှာ သူတို့ နာမည်နဲ့ ပြည်နယ် ရှိပါတယ်။ ကချင်၊ ကယား၊ ကရင်၊ ချင်း၊ မွန်၊ ရခိုင် နဲ့ ရှမ်း ပါ။ အဋ္ဌမ ဖြစ်တဲ့ ဗမာကတော့ လူဦးရေ အများဆုံး ဖြစ်ပြီး အလယ်ပိုင်း လွင်ပြင်တွေမှာ အများဆုံး နေထိုင်ကြပါတယ်။",
          cam=[[96.3, 20.6, 0.235, 0, 0], [96.3, 19.6, 0.265, 22, 0]],
          states={k: RACES[k][2] for k in ["Kachin", "Kayah", "Kayin", "Chin", "Mon", "Rakhine", "Shan"]}, draw_at=.8, draw_step=.9,
          labels=[{"lon": OVER[k][0], "lat": OVER[k][1], "text": k, "my": RACES[k][0], "color": RACES[k][2], "at": 1.0 + i * .9,
                   "kind": "side" if OVER[k][0] > 96 else "sidel", "k": 1.0}
                  for i, k in enumerate(["Kachin", "Kayah", "Kayin", "Chin", "Mon", "Rakhine", "Shan", "Bamar"])],
          title="The *eight* national races", dim_others=False),
    ]),
    ("Kachin", [
        race_map("Kachin", "Kachin. Twelve groups in the far north, where Myanmar's highest mountains rise.",
                 "ကချင်။ မြန်မာနိုင်ငံရဲ့ အမြင့်ဆုံး တောင်တွေ ရှိတဲ့ မြောက်ဖျားဒေသမှာ လူမျိုးစု ၁၂ စု ရှိပါတယ်။",
                 towns=[town(MYITKYINA, "Myitkyina")]),
        R(["kac_0", "kac_6", ("lis_3", "Jinghpaw · Lisu · Rawang", ""), ("kac_13", "Manau posts", "Myitkyina")],
          "The largest group is the Jinghpaw, and the Lisu and Rawang are on the list too. At the Manau festival, Kachin dancers circle the painted Manau posts.",
          "အကြီးဆုံး လူမျိုးစုကတော့ ဂျိန်းဖော ဖြစ်ပြီး လီဆူ၊ ရဝမ် တို့လည်း စာရင်းထဲ ပါဝင်ပါတယ်။ မနောပွဲမှာတော့ ကချင်တွေက ဆေးရောင်ခြယ်ထားတဲ့ မနောတိုင်တွေကို ဝိုင်းပြီး ကကြပါတယ်။",
          **reel_title("Kachin")),
    ]),
    ("Kayah", [
        race_map("Kayah", "Kayah. Nine groups in Myanmar's smallest state, on the Thai border.",
                 "ကယား။ ထိုင်းနယ်စပ်က မြန်မာ့ အသေးဆုံး ပြည်နယ်မှာ လူမျိုးစု ၉ စု ရှိပါတယ်။",
                 towns=[town(LOIKAW, "Loikaw")]),
        R([("pair", "kyh_5", "kyh_4", "Kayah", "Kayan Lahta"), "kyn_41", "kyn_8"],
          "The Kayah are the largest, followed by the Kayan, sometimes called Padaung. Some Kayan women wear brass coils around their necks.",
          "ကယား လူမျိုးက အများဆုံး ဖြစ်ပြီး ပဒေါင် လို့လည်း ခေါ်တတ်တဲ့ ကယန်း လူမျိုးက ဒုတိယ ဖြစ်ပါတယ်။ ကယန်း အမျိုးသမီး အချို့က လည်ပင်းမှာ ကြေးကွင်းတွေ ဝတ်ဆင်ကြပါတယ်။",
          **reel_title("Kayah")),
    ]),
    ("Kayin", [
        race_map("Kayin", "Kayin, or Karen. Eleven groups, from the eastern hills down to the Irrawaddy Delta. They are the third-largest people in Myanmar.",
                 "ကရင်။ အရှေ့ဘက် တောင်တန်းတွေကနေ ဧရာဝတီ မြစ်ဝကျွန်းပေါ်အထိ လူမျိုးစု ၁၁ စု ရှိပြီး မြန်မာနိုင်ငံမှာ လူဦးရေ တတိယ အများဆုံး လူမျိုး ဖြစ်ပါတယ်။",
                 towns=[town(HPAAN, "Hpa-an")]),
        R([("kyn_35", "Karen wedding", ""), ("kyn_7", "Yangon", ""), "kyn_36", ("kyn_25", "Karen New Year", "")],
          "The two largest Karen groups are the Sgaw and the Pwo, each with its own language.",
          "ကရင် လူမျိုးစုတွေထဲမှာ အကြီးဆုံး နှစ်စုကတော့ ကိုယ်ပိုင် ဘာသာစကား ကိုယ်စီ ရှိကြတဲ့ စကော နဲ့ ပိုး ကရင်တွေ ဖြစ်ပါတယ်။",
          **reel_title("Kayin")),
    ]),
    ("Chin", [
        race_map("Chin", "Chin. Fifty-three groups, by far the longest list, in the western mountains along the border with India.",
                 "ချင်း။ အိန္ဒိယ နယ်စပ်တလျှောက် အနောက်ဘက် တောင်တန်းတွေမှာ လူမျိုးစု ၅၃ စု ရှိပြီး စာရင်းထဲမှာ အရှည်ဆုံး ဖြစ်ပါတယ်။",
                 towns=[town(HAKHA, "Hakha")]),
        R(["chn_0", ("chn_20", "Siyin Chin men", "colonial era"), ("chn_1", "Chin National Day", "Indianapolis, USA"), "chn_6"],
          "In some Chin groups, older women still carry face tattoos, a custom few young people follow today.",
          "ချင်း လူမျိုးစု အချို့မှာ အသက်ကြီးတဲ့ အမျိုးသမီးတွေက မျက်နှာမှာ ဆေးမင်ကြောင် ထိုးထားဆဲပါ။ ဒီဓလေ့ကို ယနေ့ လူငယ်တွေ မလိုက်နာကြတော့ပါဘူး။",
          **reel_title("Chin")),
    ]),
    ("Bamar", [
        race_map("Bamar", "Bamar. Nine groups, from the central plains to the far south, including the Dawei, the Beik, the Yaw and the Kadu.",
                 "ဗမာ။ အလယ်ပိုင်း လွင်ပြင်တွေကနေ တောင်ဖျားအထိ ထားဝယ်၊ ဘိတ်၊ ယော၊ ကဒူး အပါအဝင် လူမျိုးစု ၉ စု ရှိပါတယ်။",
                 towns=[town(MANDALAY, "Mandalay"), town(DAWEI, "Dawei", 3.0)], cam_from=[96.5, 18.5, 0.27, 0, 0]),
        R([("pair", "cl_47", "cl_46", "Men", "Women"), "bmr_2", "cl_12", "bmr_9", "cl_35"],
          "Men wear a longyi and a gaung baung headwrap, women a htamein, often with thanaka on their cheeks.",
          "အမျိုးသားတွေက လုံချည်နဲ့ ခေါင်းပေါင်း၊ အမျိုးသမီးတွေက ထဘီ ဝတ်ဆင်ကြပြီး ပါးပြင်မှာ သနပ်ခါး လိမ်းလေ့ ရှိကြပါတယ်။",
          **reel_title("Bamar")),
    ]),
    ("Mon", [
        race_map("Mon", "Mon. Just one group on the list: the Mon themselves, on the coast east of Yangon.",
                 "မွန်။ စာရင်းထဲမှာ လူမျိုးစု တစ်စုတည်း ပါပါတယ်။ ရန်ကုန်ရဲ့ အရှေ့ဘက် ကမ်းရိုးတန်းက မွန် လူမျိုးတွေ ကိုယ်တိုင်ပါ။",
                 towns=[town(MAWLAMYINE, "Mawlamyine")]),
        R(["mon_0", "mon_1*1.5"],
          "Their culture and script shaped the Bamar for centuries.",
          "မွန် ယဉ်ကျေးမှုနဲ့ စာပေဟာ ဗမာ လူမျိုးအပေါ် ရာစုနှစ်ပေါင်းများစွာ လွှမ်းမိုးခဲ့ပါတယ်။",
          **reel_title("Mon")),
    ]),
    ("Rakhine", [
        race_map("Rakhine", "Rakhine. Seven groups on the western coast, facing the Bay of Bengal.",
                 "ရခိုင်။ ဘင်္ဂလား ပင်လယ်အော်ကို မျက်နှာမူထားတဲ့ အနောက်ဘက် ကမ်းရိုးတန်းမှာ လူမျိုးစု ၇ စု ရှိပါတယ်။",
                 towns=[town(SITTWE, "Sittwe"), town(MRAUKU, "Mrauk U", 3.0)]),
        R([("rkh_3", "Water festival", ""), "rkh_13", "rkh_14", "rkh_5"],
          "They include the Kamein, a Muslim people who are on the list, and the Mro, the Thet and the Daingnet. The Rakhine once had their own kingdom, coins and script, centred on Mrauk U.",
          "ကမန်၊ မြို၊ သက် နဲ့ ဒိုင်းနက် လူမျိုးတွေ ပါဝင်ပါတယ်။ ကမန် တွေဟာ စာရင်းဝင် မွတ်စလင် လူမျိုးစု ဖြစ်ပါတယ်။ ရခိုင်တွေဟာ မြောက်ဦးကို ဗဟိုပြုပြီး ကိုယ်ပိုင် နိုင်ငံတော်၊ ဒင်္ဂါးနဲ့ စာပေ ရှိခဲ့ပါတယ်။",
          **reel_title("Rakhine")),
    ]),
    ("Shan", [
        race_map("Shan", "Shan. Thirty-three groups across the largest state, on the eastern plateau. The Shan are Myanmar's largest minority.",
                 "ရှမ်း။ အကျယ်ဆုံး ပြည်နယ် ဖြစ်တဲ့ အရှေ့ဘက် ကုန်းပြင်မြင့်မှာ လူမျိုးစု ၃၃ စု ရှိပြီး ရှမ်းဟာ မြန်မာ့ အကြီးဆုံး လူနည်းစု ဖြစ်ပါတယ်။",
                 towns=[town(TAUNGGYI, "Taunggyi"), town(LASHIO, "Lashio", 2.9), town(KENGTUNG, "Kengtung", 3.2)]),
        R([("int_5", "Intha", "Inle Lake"), ("pao_12", "Pa-O", ""), ("dan_0", "Danu", "Pindaya"), ("pal_8", "Palaung", "")],
          "The list includes the Intha of Inle Lake, who row with one leg, as well as the Pa-O, the Danu and the Palaung.",
          "ခြေထောက် တစ်ဖက်နဲ့ လှေလှော်တဲ့ အင်းလေးကန်က အင်းသား၊ ပအိုဝ်း၊ ဓနု နဲ့ ပလောင် တို့ ပါဝင်ပါတယ်။",
          **reel_title("Shan")),
        R([("wa_0", "Wa", ""), ("wa_9", "Wa headman", ""), ("akh_1", "Akha", "")],
          "Also the Wa, the Lahu and the Akha, and the Kokang, who are ethnic Chinese.",
          "ဝ၊ လားဟူ၊ အာခါ နဲ့ တရုတ် လူမျိုးနွယ် ဖြစ်တဲ့ ကိုးကန့် တို့လည်း ပါဝင်ပါတယ်။",
          only="long"),
    ]),
    ("Where 135 came from", [
        R(["cl_13", "shn_15", "pal_2", "cl_47", "cl_46"],
          "So where does the number come from? Its roots are colonial. British censuses sorted people mainly by language. But the 1931 census listed only about twenty groups.",
          "ဒါဆိုရင် ဒီဂဏန်း ဘယ်က လာတာလဲ။ အမြစ်က ကိုလိုနီခေတ်ပါ။ ဗြိတိသျှ သန်းခေါင်စာရင်းတွေက လူတွေကို ဘာသာစကားအလိုက် အဓိက ခွဲခြားခဲ့ပါတယ်။ ဒါပေမဲ့ ၁၉၃၁ သန်းခေါင်စာရင်းမှာ လူမျိုးစု အုပ်စု နှစ်ဆယ်ခန့်သာ ပါခဲ့ပါတယ်။",
          sp="So where does the number come from? Its roots are colonial. British censuses sorted people mainly by language. But the nineteen thirty-one census listed only about twenty groups.",
          sh="2", big="1931", big_sub="about 20 groups listed"),
        R(["bmr_1", "dan_0", "pan_5", "chn_20"],
          "In 1982, a new citizenship law named eight races, plus groups settled in the country before 1823, the year before the first war with Britain.",
          "၁၉၈၂ ခုနှစ်မှာ နိုင်ငံသား ဥပဒေ အသစ်က တိုင်းရင်းသား ၈ မျိုးနဲ့ ၁၈၂၃ ခုနှစ် မတိုင်ခင်ကတည်းက အခြေချ နေထိုင်ခဲ့တဲ့ လူမျိုးစုတွေကို သတ်မှတ်ခဲ့ပါတယ်။ ၁၈၂၃ ဟာ ပထမ အင်္ဂလိပ် မြန်မာ စစ်ပွဲ မတိုင်မီ တစ်နှစ် ဖြစ်ပါတယ်။",
          sp="In nineteen eighty-two, a new citizenship law named eight races, plus groups settled in the country before eighteen twenty-three, the year before the first war with Britain.",
          sh="2", big="1823", big_sub="the 1982 law's cut-off year"),
        R(["kyn_18", "kyn_11", "pao_37", "cl_41", "akh_1"],
          "The number one hundred and thirty-five appeared only in the early 1990s, under the military junta. For years, no full list of names was published.",
          "၁၃၅ ဆိုတဲ့ ဂဏန်းကတော့ ၁၉၉၀ ပြည့်လွန်နှစ် အစောပိုင်း စစ်အစိုးရ လက်ထက်မှာမှ ပေါ်လာတာပါ။ နှစ်ပေါင်းများစွာ အမည်စာရင်း အပြည့်အစုံကို ထုတ်ပြန်ခြင်း မရှိခဲ့ပါဘူး။",
          sp="The number one hundred and thirty-five appeared only in the early nineteen-nineties, under the military junta. For years, no full list of names was published.",
          sh="2", big="135", big_sub="first heard in the early 1990s"),
        R(["kyh_3", "kyn_25", "wa_0", "rkh_3"],
          "Some analysts noted that one plus three plus five makes nine, a number the generals were said to consider lucky.",
          "သုံးသပ်သူ အချို့ကတော့ ၁ ပေါင်း ၃ ပေါင်း ၅ ဟာ ၉ ဖြစ်ပြီး စစ်ခေါင်းဆောင်တွေ ကံကောင်းတယ်လို့ ယူဆကြတဲ့ ဂဏန်း ဖြစ်တယ်လို့ ထောက်ပြကြပါတယ်။",
          sh="2", big="1+3+5=9", big_sub="a lucky number?"),
        X("names", "And the list has problems. Lushay appears twice in the Chin list. So does Lyente. And the Mro are counted under both Chin and Rakhine.",
          "စာရင်းမှာ ပြဿနာတွေလည်း ရှိပါတယ်။ ချင်း စာရင်းထဲမှာ နာမည် တစ်ခု နှစ်ကြိမ် ပါနေတာ နှစ်ခု ရှိပါတယ်။ မြို လူမျိုးကိုတော့ ချင်းနဲ့ ရခိုင် နှစ်ခုလုံးမှာ ထည့်တွက်ထားပါတယ်။",
          sh="2", names=LIST["Chin"], first=33, dups=[[3, 39], [11, 41], [45]], title="The *Chin* list: 53 names", color="#f4b324",
          span=3.0, dup_at=3.4, photo="chn_6"),
        R(["chn_1", "chn_6", "cl_31", "pao_12", "int_5", "kyn_7"],
          "One researcher, Gamanii, writing in the Shan Herald, found that only fifty-nine of the hundred and thirty-five could be verified as distinct groups. Critics say many Chin entries are clans or dialects, not separate peoples.",
          "ရှမ်းဟဲရယ် သတင်းစာမှာ ရေးသားခဲ့တဲ့ သုတေသီ တစ်ဦးရဲ့ အဆိုအရ ၁၃၅ ထဲက ၅၉ စုကိုသာ သီးခြား လူမျိုးစုအဖြစ် အတည်ပြုနိုင်ပါတယ်။ ချင်း စာရင်းထဲက အများအပြားဟာ သီးခြား လူမျိုးတွေ မဟုတ်ဘဲ မျိုးနွယ်စုတွေ၊ ဒေသိယ စကားတွေ ဖြစ်တယ်လို့ ဝေဖန်သူတွေက ဆိုပါတယ်။",
          sh="2", big="59", big_sub="of 135 could be verified, one researcher found"),
        R(["kyn_36", "rkh_13", "cl_12"],
          "Even the 2014 census, which used the list, withheld its results on ethnicity.",
          "စာရင်းကို အသုံးပြုခဲ့တဲ့ ၂၀၁၄ သန်းခေါင်စာရင်းကတောင် လူမျိုးဆိုင်ရာ ရလဒ်တွေကို ထုတ်ပြန်ခြင်း မပြုဘဲ ထိန်းထားခဲ့ပါတယ်။",
          sp="Even the twenty fourteen census, which used the list, withheld its results on ethnicity.",
          sh="2", title="2014 census: *ethnicity results withheld*", only="long"),
    ]),
    ("Left off the list", [
        X("cards", "Why does the list matter? Because the 1982 law created three kinds of citizen. In practice, being on the list is the easiest road to the top tier, the pink card.",
          "ဒီစာရင်း ဘာကြောင့် အရေးကြီးသလဲ။ ၁၉၈၂ ဥပဒေက နိုင်ငံသား သုံးမျိုး ခွဲခြားခဲ့လို့ပါ။ လက်တွေ့မှာ စာရင်းဝင် ဖြစ်တာဟာ အမြင့်ဆုံး အဆင့် ဖြစ်တဲ့ ပန်းရောင်ကတ်ကို ရဖို့ အလွယ်ဆုံး လမ်းပါ။",
          sp="Why does the list matter? Because the nineteen eighty-two law created three kinds of citizen. In practice, being on the list is the easiest road to the top tier, the pink card.",
          sh="3", group="cards", at=[3.6, 4.2, 4.8], focus_seq=[[8.8, 0], [13.0, 1], [14.0, 2], [15.6, None]]),
        X("cards", "Others must prove their family history to get an associate or naturalised card, with fewer rights, and the risk of losing them.",
          "ကျန်သူတွေကတော့ မိသားစု နောက်ကြောင်းကို သက်သေပြပြီး ဧည့်နိုင်ငံသား ဒါမှမဟုတ် နိုင်ငံသားပြုခွင့်ရသူ ကတ်ကို လျှောက်ရပါတယ်။ အခွင့်အရေး နည်းပြီး ပြန်လည် ရုပ်သိမ်းခံရနိုင်ပါတယ်။",
          sh="3", group="cards"),
        T("The Gurkhas are not on the list. Most arrived under British rule, many as soldiers, and settled in towns like Pyin Oo Lwin, Mogok and Myitkyina.",
          "ဂေါ်ရခါး တွေဟာ စာရင်းထဲမှာ မပါပါဘူး။ အများစုဟာ ဗြိတိသျှ အုပ်ချုပ်ချိန်မှာ စစ်သား အများအပြား အဖြစ် ရောက်လာခဲ့ကြပြီး ပြင်ဦးလွင်၊ မိုးကုတ်၊ မြစ်ကြီးနား စတဲ့ မြို့တွေမှာ အခြေချခဲ့ကြပါတယ်။",
          sh="3", cam=[[96.5, 21.0, 0.3, 10, 0], [96.8, 22.6, 0.62, 44, -4]], title="*Gurkhas*: not on the list",
          labels=[dict(town(PYINOOLWIN, "Pyin Oo Lwin", 1.4, 1), kind="town sidel"), dict(town(MOGOK, "Mogok", 2.0, 1), kind="town side"),
                  town(MYITKYINA, "Myitkyina", 2.6, 1)]),
        R([("gur_0", "Gurkhas, Burma Military Police", "c. 1900"), "gur_2", "gur_1"], "One of them, Suk Bahadur, captained Myanmar's national football team for nearly two decades. Yet Gurkha families describe years of waiting for papers.",
          "သူတို့ထဲက ဗဟာဒူး ဟာ မြန်မာ့ အမျိုးသား ဘောလုံးအသင်းကို နှစ်ပေါင်း နှစ်ဆယ်နီးပါး ခေါင်းဆောင်ခဲ့ပါတယ်။ ဒါပေမဲ့ ဂေါ်ရခါး မိသားစုတွေကတော့ စာရွက်စာတမ်း ရဖို့ နှစ်ပေါင်းများစွာ စောင့်ခဲ့ရတယ်လို့ ပြောကြပါတယ်။",
          sh="3", title="*Gurkhas*"),
        R([("pan_0", "Panthay", "1899"), ("pan_m", "Panthay mosque", "Mandalay"), ("psh_0", "Pashu", "historic photo"), ("kaw", "Kawthaung", "home of the Pashu"), ("hindu", "Yangon", "")],
          "The Panthay, Chinese Muslims from Yunnan; the Pashu, Malay Muslims around Kawthaung; and most people of Indian and Chinese descent are also off the list.",
          "ယူနန်က တရုတ် မွတ်စလင် ပန်းသေး၊ ကော့သောင်း ဝန်းကျင်က မလေး မွတ်စလင် ပသျှူး နဲ့ အိန္ဒိယ၊ တရုတ် နွယ်ဖွား အများစုလည်း စာရင်းထဲ မပါကြပါဘူး။",
          sh="3", title="Also *off the list*"),
        T("The starkest case is the Rohingya, a mostly Muslim people of northern Rakhine State. The government rejects the name, and calls them Bengali.",
          "အထင်ရှားဆုံး ဥပမာကတော့ ရခိုင်ပြည်နယ် မြောက်ပိုင်းက မွတ်စလင် အများစု ဖြစ်တဲ့ ရိုဟင်ဂျာ တွေပါ။ အစိုးရက ဒီနာမည်ကို လက်မခံဘဲ ဘင်္ဂါလီ လို့ ခေါ်ပါတယ်။",
          sh="3", cam=[[94.5, 20.0, 0.3, 10, 0], [92.6, 20.9, 0.7, 42, 0]], states={"Rakhine": "#e05fa0"}, draw_at=1.0,
          labels=[dict(town(MAUNGDAW, "Maungdaw", 2.0, 1), kind="town side"), dict(town(SITTWE, "Sittwe", 2.4, 1), kind="town side"),
                  dict(town(COXS, "Cox's Bazar", 2.8, 1), kind="town sidel")],
          title="The *Rohingya*"),
        R(["roh_school", "roh_camp"],
          "Under the 1982 law most were left without citizenship, making them one of the largest stateless groups in the world.",
          "၁၉၈၂ ဥပဒေအောက်မှာ အများစုဟာ နိုင်ငံသား ဖြစ်ခွင့် မရှိဘဲ ကျန်ခဲ့ပြီး ကမ္ဘာ့ အကြီးဆုံး နိုင်ငံမဲ့ လူအုပ်စုတွေထဲက တစ်ခု ဖြစ်လာပါတယ်။",
          sp="Under the nineteen eighty-two law most were left without citizenship, making them one of the largest stateless groups in the world.",
          sh="3"),
        R(["roh_camp2", "roh_kids", "roh_camp"],
          "In 2017, a military crackdown drove more than 700,000 across the border. Today about 1.1 million Rohingya refugees live in camps in Bangladesh.",
          "၂၀၁၇ ခုနှစ်မှာ စစ်တပ်ရဲ့ နှိမ်နင်းမှုကြောင့် လူ ၇ သိန်းကျော် နယ်စပ်ကို ဖြတ်ပြီး ထွက်ပြေးခဲ့ရပါတယ်။ ယနေ့ ဘင်္ဂလားဒေ့ရှ်က စခန်းတွေမှာ ရိုဟင်ဂျာ ဒုက္ခသည် ၁၁ သိန်းခန့် နေထိုင်နေကြပါတယ်။",
          sp="In twenty seventeen, a military crackdown drove more than seven hundred thousand across the border. Today about one point one million Rohingya refugees live in camps in Bangladesh.",
          sh="3", big="700,000+", big_sub="fled to Bangladesh in 2017"),
        # The channel author's own view, labelled as opinion (history: Burmese Gurkha and 1942 Arakan / V Force on Wikipedia)
        R(["gur_0", "gur_2", "roh_school", "roh_camp2"],
          "This is my own view, not an official explanation. Gurkhas served in the British forces that ruled Burma. And in the Second World War, the British armed Rohingya villagers in northern Rakhine against the Japanese.",
          "ဒါက ကျွန်တော့် ကိုယ်ပိုင် အမြင်ပါ။ တရားဝင် ရှင်းပြချက် မဟုတ်ပါဘူး။ ဂေါ်ရခါး တွေဟာ မြန်မာနိုင်ငံကို အုပ်ချုပ်ခဲ့တဲ့ ဗြိတိသျှ တပ်တွေမှာ အမှုထမ်းခဲ့ကြပါတယ်။ ဒုတိယ ကမ္ဘာစစ် အတွင်းမှာလည်း ဗြိတိသျှတွေက ဂျပန်ကို ခုခံဖို့ ရခိုင် မြောက်ပိုင်းက ရိုဟင်ဂျာ ရွာသားတွေကို လက်နက် တပ်ဆင်ပေးခဲ့ပါတယ်။",
          sh="3", title="*My view*"),
        R(["gur_1", "roh_kids"],
          "I believe the hatred of that past is one reason the government still refuses to call them taingyintha.",
          "အဲဒီ အတိတ်က အမုန်းတရားဟာ အစိုးရက သူတို့ကို တိုင်းရင်းသား အဖြစ် အသိအမှတ် မပြုသေးတဲ့ အကြောင်းရင်း တစ်ခု ဖြစ်တယ်လို့ ကျွန်တော် ယုံကြည်ပါတယ်။",
          sh="3", title="*My view*"),
    ]),
]

OUTRO = [
    R(["kac_0", "kyh_4", "kyn_35", "chn_0", "bmr_9", "mon_0", "rkh_3", "pao_12", "pan_0", "roh_kids"],
      "A list decides who counts as a national race. But the people on it, and the people left off it, are more than a number.",
      "စာရင်း တစ်ခုက ဘယ်သူ တိုင်းရင်းသား ဖြစ်တယ်ဆိုတာ ဆုံးဖြတ်ပါတယ်။ ဒါပေမဲ့ စာရင်းထဲ ပါသူရော၊ မပါသူရော ဂဏန်း တစ်ခုထက် ပိုပါတယ်။",
      title="More than a *number*"),
    R(["kyn_25", "mon_1", "chn_1"],
      "Which group is your family from? Tell us in the comments.",
      "သင့် မိသားစုက ဘယ် လူမျိုးစု ကလဲ။ မှတ်ချက်မှာ ပြောပြပေးပါ။", title="Which group is *your family*?"),
]

# Short 1: one quick line per race, between the dots and the ending
QUICK = [
    R(["kac_0", "kac_6"], "Kachin: twelve groups in the far north.", "ကချင်။ မြောက်ဖျားဒေသမှာ လူမျိုးစု ၁၂ စု။", **reel_title("Kachin")),
    R([("pair", "kyh_5", "kyh_4", "Kayah", "Kayan Lahta"), "kyn_41"], "Kayah: nine groups, including the Kayan.",
      "ကယား။ ကယန်း အပါအဝင် လူမျိုးစု ၉ စု။", **reel_title("Kayah")),
    R(["kyn_35", "kyn_7"], "Kayin, or Karen: eleven groups.", "ကရင်။ လူမျိုးစု ၁၁ စု။", **reel_title("Kayin")),
    R(["chn_0", "chn_20"], "Chin: fifty-three, the longest list.", "ချင်း။ အရှည်ဆုံး စာရင်း ဖြစ်တဲ့ လူမျိုးစု ၅၃ စု။", **reel_title("Chin")),
    R([("pair", "cl_47", "cl_46", "Men", "Women"), "cl_12"], "Bamar: nine groups, the largest race.",
      "ဗမာ။ လူဦးရေ အများဆုံး ဖြစ်ပြီး လူမျိုးစု ၉ စု။", **reel_title("Bamar")),
    R(["mon_0", "mon_1"], "Mon: just one.", "မွန်။ တစ်စုတည်း။", **reel_title("Mon")),
    R(["rkh_3", "rkh_13"], "Rakhine: seven groups on the western coast.", "ရခိုင်။ အနောက်ဘက် ကမ်းရိုးတန်းမှာ လူမျိုးစု ၇ စု။", **reel_title("Rakhine")),
    R(["int_5", "pao_12", "pal_8"], "And Shan: thirty-three groups, from the Intha of Inle Lake to the Wa.",
      "ရှမ်း။ အင်းလေးက အင်းသား ကနေ ဝ လူမျိုးအထိ လူမျိုးစု ၃၃ စု။", **reel_title("Shan")),
]

# Shorts: hooks and endings that only the Shorts use
SHORTS = [
    {"id": "short-01-135-races", "sh": "1", "hook": "*135* races. 8 families.",
     "intro": R(["kac_0", "kyh_5", "chn_0", "kyn_41", "pao_12", "mon_0"],
                "Myanmar says it has one hundred and thirty-five national races. Here are the eight big families, in one minute.",
                "မြန်မာနိုင်ငံမှာ တိုင်းရင်းသား ၁၃၅ မျိုး ရှိတယ်လို့ ဆိုပါတယ်။ အဓိက မိသားစု ကြီး ရှစ်ခုကို တစ်မိနစ်အတွင်း ကြည့်ရအောင်။",
                first_trans=False),
     "end": R(["kyn_35", "kac_6", "int_5"],
              "Which one is your family? Tell us in the comments.",
              "သင့် မိသားစုက ဘယ် လူမျိုး ကလဲ။ မှတ်ချက်မှာ ပြောပြပေးပါ။", title="Which is *yours*?"),
     "endcard_title": "Myanmar's 135 national races",
     "caption": "Myanmar officially counts 135 national races in 8 major groups: Kachin, Kayah, Kayin, Chin, Bamar, Mon, Rakhine and Shan.",
     "hashtags": ["#Myanmar", "#Burma", "#EthnicGroups", "#TraditionalDress", "#Culture"]},
    {"id": "short-02-where-135-came-from", "sh": "2", "hook": "Where did *135* come from?",
     "intro": R(["chn_6", "kyh_5", "pao_12"],
                "Myanmar has one hundred and thirty-five official national races. But where did that number come from?",
                "မြန်မာမှာ တရားဝင် တိုင်းရင်းသား ၁၃၅ မျိုး ရှိပါတယ်။ ဒါပေမဲ့ ဒီဂဏန်း ဘယ်က လာတာလဲ။",
                big="135", big_sub="where did it come from?"),
     "end": R(["kac_0", "chn_0"],
              "A number that decides who belongs, with a history few people know.",
              "ဘယ်သူ ပိုင်ဆိုင်တယ်ဆိုတာ ဆုံးဖြတ်ပေးနေတဲ့ ဂဏန်း၊ လူသိနည်းတဲ့ နောက်ကြောင်းနဲ့ ပါ။", title="The story of *135*"),
     "endcard_title": "Where Myanmar's 135 came from",
     "caption": "The 1931 census listed about 20 groups. The number 135 appeared in the early 1990s under the junta, and one researcher found only 59 could be verified.",
     "hashtags": ["#Myanmar", "#Burma", "#History", "#Census", "#EthnicGroups"]},
    {"id": "short-03-left-off-the-list", "sh": "3", "hook": "Left *off the list*",
     "intro": R(["pan_0", "roh_kids", "kaw"],
                "Myanmar's list of one hundred and thirty-five races decides who is a full citizen most easily. Who was left off?",
                "မြန်မာရဲ့ တိုင်းရင်းသား ၁၃၅ မျိုး စာရင်းက နိုင်ငံသား အပြည့်အဝ ဖြစ်ဖို့ လမ်းကို ဆုံးဖြတ်ပေးနေပါတယ်။ ဘယ်သူတွေ မပါခဲ့လဲ။",
                title="Who was *left off*?"),
     "end": R(["roh_camp", "kac_0"],
              "On the list, or off it, they are all part of Myanmar's story.",
              "စာရင်းထဲ ပါသည်ဖြစ်စေ၊ မပါသည်ဖြစ်စေ သူတို့ အားလုံးဟာ မြန်မာ့ ဇာတ်လမ်းရဲ့ အစိတ်အပိုင်း ဖြစ်ပါတယ်။", title="Part of the *story*"),
     "endcard_title": "Left off Myanmar's 135 list",
     "caption": "Gurkhas, Panthay, Pashu, most people of Indian and Chinese descent, and the Rohingya are not among Myanmar's 135 national races.",
     "hashtags": ["#Myanmar", "#Burma", "#Citizenship", "#Rohingya", "#Gurkha"]},
    {"id": "short-04-on-or-off-the-list", "sh": "4", "hook": "On the list *vs* off the list",
     # a comparison Short that ends by asking viewers for their opinion; sources: RESEARCH.md, "Short 4"
     "intro": R(["kac_0", "kyh_5", "pan_0", "kyn_41", "roh_kids", "mon_0"],
                "Two babies are born on the same day, in the same Myanmar town. One family is on the list of one hundred and thirty-five national races. The other is not. Their lives can turn out very differently.",
                "တစ်နေ့တည်း၊ မြန်မာ မြို့တစ်မြို့တည်းမှာ ကလေး နှစ်ယောက် မွေးလာပါတယ်။ တစ်ယောက်ရဲ့ မိသားစုက တိုင်းရင်းသား ၁၃၅ မျိုး စာရင်းထဲ ပါပြီး နောက်တစ်ယောက်ကတော့ မပါပါဘူး။ သူတို့ ဘဝတွေဟာ အများကြီး ကွာခြားသွားနိုင်ပါတယ်။",
                title="Same town. *Same rights?*"),
     "body": [
        X("cards", "Myanmar's 1982 law has three kinds of citizen: full citizens with the pink card, associate citizens with blue, and naturalised citizens with green.",
          "မြန်မာ့ ၁၉၈၂ ဥပဒေမှာ နိုင်ငံသား သုံးမျိုး ရှိပါတယ်။ ပန်းရောင်ကတ်နဲ့ နိုင်ငံသား အပြည့်အဝ၊ အပြာရောင်ကတ်နဲ့ ဧည့်နိုင်ငံသား၊ အစိမ်းရောင်ကတ်နဲ့ နိုင်ငံသားပြုခွင့်ရသူ တို့ ဖြစ်ပါတယ်။",
          sp="Myanmar's nineteen eighty-two law has three kinds of citizen: full citizens with the pink card, associate citizens with blue, and naturalised citizens with green.",
          at=[1.1, 1.5, 1.9], focus_seq=[[4.9, 0], [7.1, 1], [9.3, 2], [11.4, None]]),
        X("versus", "First: becoming a citizen. A child of two national-race parents is a citizen by birth, automatically. Others must apply, with conclusive evidence that their family lived here before 1948.",
          "ပထမ၊ နိုင်ငံသား ဖြစ်ခြင်း။ တိုင်းရင်းသား မိဘ နှစ်ပါးက မွေးတဲ့ ကလေးဟာ မွေးကတည်းက အလိုအလျောက် နိုင်ငံသား ဖြစ်ပါတယ်။ ကျန်သူတွေကတော့ ၁၉၄၈ မတိုင်မီကတည်းက မိသားစု ဒီမှာ နေထိုင်ခဲ့ကြောင်း ခိုင်လုံတဲ့ အထောက်အထားနဲ့ လျှောက်ထားရပါတယ်။",
          sp="First: becoming a citizen. A child of two national-race parents is a citizen by birth, automatically. Others must apply, with conclusive evidence that their family lived here before nineteen forty-eight.",
          topic="Becoming a *citizen*", topic_my="နိုင်ငံသား ဖြစ်ခြင်း", num=1, of=5, photo="kyn_36", at=[2.0, 7.8],
          left={"head": "On the list", "my": "စာရင်းထဲ ပါသူ", "text": "Citizen by birth, automatically", "mark": "yes"},
          right={"head": "Off the list", "my": "စာရင်းထဲ မပါသူ", "text": "Must apply, with proof of family here before 1948", "mark": "warn"}),
        X("versus", "Second: can it be taken away? Citizenship by birth can never be revoked. Associate and naturalised citizenship can, for showing disloyalty by act or speech, or for some crimes with a year in jail.",
          "ဒုတိယ၊ ရုပ်သိမ်းခံရနိုင်သလား။ မွေးရာပါ နိုင်ငံသားကို ဘယ်တော့မှ ရုပ်သိမ်းလို့ မရပါဘူး။ ဧည့်နိုင်ငံသားနဲ့ နိုင်ငံသားပြုခွင့်ရသူကိုတော့ အပြုအမူ ဒါမှမဟုတ် စကားနဲ့ သစ္စာမဲ့မှု ပြရင်၊ ဒါမှမဟုတ် အချို့ ပြစ်မှုတွေနဲ့ ထောင် တစ်နှစ် ချခံရရင် ရုပ်သိမ်းနိုင်ပါတယ်။",
          topic="Can it be *taken away*?", topic_my="ရုပ်သိမ်းခံရနိုင်သလား", num=2, of=5, photo="cl_12", at=[2.6, 5.3],
          left={"head": "On the list", "my": "စာရင်းထဲ ပါသူ", "text": "Citizenship by birth can never be revoked", "mark": "yes"},
          right={"head": "Off the list", "my": "စာရင်းထဲ မပါသူ", "text": "Can be revoked for \u201cdisloyalty\u201d in act or speech", "mark": "no"}),
        X("versus", "Third: rights. On paper, associate and naturalised citizens get a citizen's rights, except any rights the state decides to withhold, from time to time.",
          "တတိယ၊ အခွင့်အရေး။ စာရွက်ပေါ်မှာတော့ ဧည့်နိုင်ငံသားနဲ့ နိုင်ငံသားပြုခွင့်ရသူတွေဟာ နိုင်ငံသား အခွင့်အရေးတွေ ရကြပါတယ်။ ဒါပေမဲ့ နိုင်ငံတော်က အခါအားလျော်စွာ ချန်လှပ်ထားတဲ့ အခွင့်အရေးတွေကတော့ မပါပါဘူး။",
          topic="*Rights*", topic_my="အခွင့်အရေး", num=3, of=5, photo="cl_41", at=[1.2, 2.9],
          left={"head": "On the list", "my": "စာရင်းထဲ ပါသူ", "text": "All of a citizen's rights", "mark": "yes"},
          right={"head": "Off the list", "my": "စာရင်းထဲ မပါသူ", "text": "A citizen's rights, minus any the state withholds", "mark": "warn"}),
        X("versus", "Fourth: politics. To run for parliament, both your parents must be citizens. To be president, both must have been born in Myanmar and be Myanmar nationals. Many families off the list cannot meet these rules for generations.",
          "စတုတ္ထ၊ နိုင်ငံရေး။ လွှတ်တော် ကိုယ်စားလှယ် ဝင်ရွေးဖို့ မိဘ နှစ်ပါးစလုံး နိုင်ငံသား ဖြစ်ရပါမယ်။ သမ္မတ ဖြစ်ဖို့ဆိုရင် မိဘ နှစ်ပါးစလုံး မြန်မာနိုင်ငံမှာ မွေးဖွားပြီး မြန်မာ နိုင်ငံသား ဖြစ်ရပါမယ်။ စာရင်းထဲ မပါတဲ့ မိသားစု အများအပြားကတော့ မျိုးဆက်ပေါင်းများစွာ ဒီစည်းကမ်းတွေနဲ့ မကိုက်ညီနိုင်ကြပါဘူး။",
          topic="*Politics*", topic_my="နိုင်ငံရေး", num=4, of=5, photo="int_5", at=[1.6, 11.8],
          left={"head": "On the list", "my": "စာရင်းထဲ ပါသူ", "text": "Parents qualify by birth: can run for any office", "mark": "yes"},
          right={"head": "Off the list", "my": "စာရင်းထဲ မပါသူ", "text": "Often blocked by their parents' status", "mark": "no"}),
        X("versus", "Fifth: protection as a group. Large enough national races get their own seats and ministers in state and region parliaments. Six have self-administered areas. And the constitution promises to develop their languages and cultures. Groups off the list get none of this.",
          "ပဉ္စမ၊ လူမျိုးစု အနေနဲ့ အကာအကွယ်။ လူဦးရေ လုံလောက်တဲ့ တိုင်းရင်းသားတွေဟာ ပြည်နယ်နဲ့ တိုင်းဒေသကြီး လွှတ်တော်တွေမှာ ကိုယ်ပိုင် ကိုယ်စားလှယ် နေရာတွေနဲ့ တိုင်းရင်းသားရေးရာ ဝန်ကြီးတွေ ရကြပါတယ်။ ခြောက်မျိုးမှာ ကိုယ်ပိုင်အုပ်ချုပ်ခွင့်ရ ဒေသ ရှိပါတယ်။ ဖွဲ့စည်းပုံ အခြေခံဥပဒေကလည်း သူတို့ရဲ့ ဘာသာစကားနဲ့ ယဉ်ကျေးမှုကို ဖွံ့ဖြိုးအောင် ကူညီမယ်လို့ ဆိုထားပါတယ်။ စာရင်းထဲ မပါတဲ့ လူမျိုးစုတွေကတော့ ဒါတွေ တစ်ခုမှ မရကြပါဘူး။",
          topic="Protection as a *group*", topic_my="လူမျိုးစု အနေနဲ့ အကာအကွယ်", num=5, of=5, photo="pao_12", at=[2.4, 15.5], size=84,
          left={"head": "On the list", "my": "စာရင်းထဲ ပါသူ", "text": "Seats, ministers, self-administered areas, help for language and culture", "mark": "yes", "text_size": 38},
          right={"head": "Off the list", "my": "စာရင်းထဲ မပါသူ", "text": "No protections as a group", "mark": "no"}),
        R(["roh_camp", "roh_school", "roh_kids"],
          "And with no citizenship at all, like most Rohingya, people face limits on travel, state education and government jobs.",
          "နိုင်ငံသား အဖြစ် လုံးဝ မရှိတဲ့ ရိုဟင်ဂျာ အများစုလို လူတွေကတော့ ခရီးသွားလာခွင့်၊ အစိုးရ ပညာရေးနဲ့ အစိုးရ အလုပ်အကိုင်တွေမှာ ကန့်သတ်ချက်တွေ ရင်ဆိုင်ရပါတယ်။",
          title="No citizenship *at all*"),
        R(["kyn_18", "pao_37", "chn_1"],
          "Yet the same constitution says the state shall not discriminate against any citizen based on race or birth.",
          "ဒါပေမဲ့ အဲဒီ ဖွဲ့စည်းပုံ အခြေခံဥပဒေကပဲ လူမျိုး ဒါမှမဟုတ် မွေးဖွားမှုကို အခြေခံပြီး ဘယ်နိုင်ငံသားကိုမှ ခွဲခြားဆက်ဆံမှာ မဟုတ်ဘူးလို့ ဆိုထားပါတယ်။",
          big="348", big_sub="2008 Constitution, section 348: no discrimination by race or birth"),
     ],
     "end": R(["kac_6", "roh_kids", "kyn_35", "int_7"],
              "So what do you think? Should your rights depend on your ancestors, or on being born here? Is a tiered citizenship fair? Tell us in the comments.",
              "ဒါဆို သင် ဘယ်လို ထင်ပါသလဲ။ အခွင့်အရေးတွေဟာ ဘိုးဘွားတွေပေါ် မူတည်သင့်သလား၊ ဒီမှာ မွေးဖွားခြင်းပေါ် မူတည်သင့်သလား။ အဆင့်ခွဲထားတဲ့ နိုင်ငံသား စနစ်က တရားမျှတပါသလား။ မှတ်ချက်မှာ ပြောပြပေးပါ။",
              title="What do *you* think?"),
     "endcard_title": "Comment your opinion",
     "caption": "On Myanmar's 135 list or off it: automatic citizenship, whether it can be revoked, rights, politics and group protections, from the 1982 Citizenship Law and the 2008 Constitution. What do you think? Tell us in the comments.",
     "hashtags": ["#Myanmar", "#Burma", "#Citizenship", "#EthnicGroups", "#YourOpinion"]},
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
        f = HERE / "images" / f"c_{k}.jpg"
        if not f.exists():
            return (1600, 1000)   # not downloaded yet: treat as landscape (dry runs only)
        with Image.open(f) as im:
            _SIZES[k] = im.size
    return _SIZES[k]


POS = {"gur_1": "50% 6%", "gur_2": "50% 15%"}   # keep faces in frame when a tall photo is cropped


def _shot(k, mode, img, credits, label="", sub=""):
    w, h = _size(k)
    d = {"src": f"{img}c_{k}.jpg"}
    if k in POS:
        d["pos"] = POS[k]
    if mode == "long" and w / h < 1.15:
        d["fit"] = True          # portraits in a wide frame: the whole photo, with a blurred copy behind
    if mode == "short" and w / h > 1.6:
        d["fit"] = True          # very wide photos in a tall frame
    c = credits.get(f"c_{k}")
    if c:
        d["credit"] = c["short"] + ("" if c.get("own") else " (Wikimedia Commons)")
    if label:
        d["label"], d["sub"] = label, sub
    return d


def scene(sl, mode, img, credits):
    """One slide -> one scene. mode "long" (16:9) or "short" (9:16)."""
    line = _line(sl["en"], sl["my"], sl.get("sp"))
    skip = ("k", "en", "my", "sp", "sh", "only", "group", "shots", "photo", "presenter_short")
    d = {a: b for a, b in sl.items() if a not in skip}
    d["lines"] = [line]
    if sl["k"] == "reel":
        shots = []
        for s in sl["shots"]:
            if isinstance(s, tuple) and s[0] == "pair":
                shots.append({"pair": [_shot(s[1], mode, img, credits), _shot(s[2], mode, img, credits)], "labels": [s[3], s[4]]})
            elif isinstance(s, tuple):
                shots.append(_shot(s[0], mode, img, credits, s[1], s[2]))
            else:
                k, _, w = s.partition("*")      # "chn_0*2": hold this shot twice as long
                shots.append(_shot(k, mode, img, credits))
                if w:
                    shots[-1]["w"] = float(w)
        d.update(type="reel", shots=shots, seed=len(sl["en"]) % 7)
        return d
    if sl["k"] == "terrain":
        d.update(type="terrain", map=MAP)
        return d
    if mode == "short":
        for key in ("at",):
            if isinstance(d.get(key), list):
                d[key] = [round(x * .93, 2) for x in d[key]]
        if d.get("focus_seq"):
            d["focus_seq"] = [[round(a * .93, 2), i] for a, i in d["focus_seq"]]
    d["type"] = sl["k"]
    if sl.get("photo"):
        d["photo"] = str((HERE / "images" / f"c_{sl['photo']}.jpg").resolve())
        c = credits.get(f"c_{sl['photo']}")
        if c and "credit" not in d:
            d["credit"] = c["short"] + ("" if c.get("own") else " (Wikimedia Commons)")
    return d


def merge_groups(scenes, slides):
    """Consecutive slides with the same "group" become one scene with several lines (the dots split, the cards, a map)."""
    out, last = [], None
    for sc, sl in zip(scenes, slides):
        g = sl.get("group")
        if g and last == g and out:
            out[-1]["lines"] += sc["lines"]
            for kk, vv in sc.items():
                if kk not in out[-1]:
                    out[-1][kk] = vv
        else:
            out.append(sc)
        last = g
    return out
