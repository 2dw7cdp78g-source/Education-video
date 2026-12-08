"""Shared by Episode 08 and Shorts pack 02: king cards (English, Burmese, birth name) and how the AI voice should say each name.

Every card here is checked in RESEARCH.md. Change only what the voice says, never the on-screen spelling.
"""

SAY = {
    # longest first, so "Kunhsaw Kyaunghpyu" wins over "Kunhsaw"
    "Kunhsaw Kyaunghpyu": "Kun-saw Chaung-pyoo", "Zeyathura Sithu": "Zay-ya-thoo-ra See-thoo", "Maung Shwe Waing": "Maung Shway Wine",
    "Sri Tribhuvanaditya": "Shree Tri-boo-va-na-deet-ya", "Thant Myint-U": "Thant Myint Oo", "Hmannan Yazawin": "Hman-nan Ya-za-win",
    "Narapatisithu": "Na-ra-pa-tee-see-thoo", "Alaungsithu": "Ah-laung-see-thoo", "Kyansittha": "Chan-sit-tha", "Anawrahta": "Ah-naw-ra-tha",
    "Htilominlo": "Tee-lo-min-lo", "Tabinshwehti": "Ta-bin-shway-tee", "Bayinnaung": "Ba-yin-naung", "Anaukpetlun": "Ah-nauk-pet-loon",
    "Nyaungyan": "Nyaung-yan", "Alaungpaya": "Ah-laung-pa-ya", "Hsinbyushin": "Sin-byoo-shin", "Bodawpaya": "Bo-daw-pa-ya",
    "Bagyidaw": "Ba-jee-daw", "Tharrawaddy": "Tha-ra-wad-dee", "Rajakumar": "Ra-ja-koo-mar", "Myazedi": "Mya-zay-dee",
    "Shwezigon": "Shway-zee-gone", "Mingyi Nyo": "Min-jee Nyo", "Shin Thissa": "Shin Thit-sa", "Thakin Lat": "Tha-kin Lat",
    "Konbaung": "Kone-baung", "Toungoo": "Taung-oo", "Moksobo": "Mouk-so-bo", "Shwebo": "Shway-bo", "Mingun": "Min-goon",
    "Narathu": "Na-ra-thoo", "Kyaswa": "Cha-zwa", "Sawlu": "Saw-loo", "Min Saw": "Min Saw", "Ye Htut": "Yay Tut", "Aung Zeya": "Aung Zay-ya",
    "Maung Ywa": "Maung Ywa", "Maung Sein": "Maung Sane", "Maung Khin": "Maung Kin", "Maung Lwin": "Maung Lwin",
    "Maung Yay Set": "Maung Yay Set", "Thibaw": "Thee-baw", "Mindon": "Min-done", "Htain Lin": "Tane Lin", "Kunhsaw": "Kun-saw", "Pegu": "Peh-goo", "Bago": "Ba-go",
    "Nanda": "Nan-da", "Ananda": "Ah-nan-da", "Coedès": "Ko-dess", "Bagan": "Ba-gan", "U Nu": "Oo Noo", "U Thant": "Oo Thant",
    "Pha and Suu": "Pah and Soo", "Aung San Suu Kyi": "Aung San Soo Chee", "Ratnagiri": "Rat-na-giri",
}

# name cards for the family-tree beat: n = famous (royal) name, my = Burmese, born = birth name, yr = reign in AD
# (reign years from the royal chronicles as given in Wikipedia, "List of Burmese monarchs")
K = {
    "kunhsaw": {"n": "Kunhsaw Kyaunghpyu", "my": "ကွမ်းဆော်ကြောင်းဖြူ"},
    "anawrahta": {"n": "Anawrahta", "my": "အနော်ရထာ", "born": "Min Saw", "yr": "AD 1044–1077"},
    "sawlu": {"n": "Sawlu", "my": "စောလူး", "yr": "AD 1077–1084"},
    "kyansittha": {"n": "Kyansittha", "my": "ကျန်စစ်သား", "yr": "AD 1084–1112"},
    "rajakumar": {"n": "Prince Rajakumar", "my": "ရာဇကုမာရ်", "yr": "inscription · AD 1113"},
    "alaungsithu": {"n": "Alaungsithu", "my": "အလောင်းစည်သူ", "born": "Zeyathura Sithu", "yr": "AD 1113–1167"},
    "narathu": {"n": "Narathu", "my": "နရသူ", "yr": "AD 1167–1171"},
    "narapatisithu": {"n": "Narapatisithu", "my": "နရပတိစည်သူ", "yr": "AD 1174–1211"},
    "htilominlo": {"n": "Htilominlo", "my": "ထီးလိုမင်းလို", "yr": "AD 1211–1235"},
    "kyaswa": {"n": "Kyaswa", "my": "ကျစွာ", "yr": "AD 1235–1251"},
    "mingyinyo": {"n": "Mingyi Nyo", "my": "မင်းကြီးညို", "yr": "AD 1510–1530"},
    "tabinshwehti": {"n": "Tabinshwehti", "my": "တပင်ရွှေထီး", "yr": "AD 1530–1550"},
    "bayinnaung": {"n": "Bayinnaung", "my": "ဘုရင့်နောင်", "born": "Ye Htut", "yr": "AD 1550–1581"},
    "nanda": {"n": "Nanda Bayin", "my": "နန္ဒဘုရင်", "yr": "AD 1581–1599"},
    "nyaungyan": {"n": "Nyaungyan", "my": "ညောင်ရမ်းမင်း", "born": "Shin Thissa", "yr": "AD 1599–1605"},
    "anaukpetlun": {"n": "Anaukpetlun", "my": "အနောက်ဖက်လွန်", "born": "Thakin Lat", "yr": "AD 1605–1628"},
    "alaungpaya": {"n": "Alaungpaya", "my": "အလောင်းဘုရား", "born": "Aung Zeya", "yr": "AD 1752–1760"},
    "hsinbyushin": {"n": "Hsinbyushin", "my": "ဆင်ဖြူရှင်", "born": "Maung Ywa", "yr": "AD 1763–1776"},
    "bodawpaya": {"n": "Bodawpaya", "my": "ဘိုးတော်ဘုရား", "born": "Maung Shwe Waing", "yr": "AD 1782–1819"},
    "bagyidaw": {"n": "Bagyidaw", "my": "ဘကြီးတော်", "born": "Maung Sein", "yr": "AD 1819–1837"},
    "tharrawaddy": {"n": "Tharrawaddy", "my": "သာယာဝတီမင်း", "born": "Maung Khin", "yr": "AD 1837–1846"},
    "mindon": {"n": "Mindon", "my": "မင်းတုန်းမင်း", "born": "Maung Lwin", "yr": "AD 1853–1878"},
    "thibaw": {"n": "Thibaw", "my": "သီပေါမင်း", "born": "Maung Yay Set", "yr": "AD 1878–1885"},
    "phasuu": {"n": "Pha + Suu", "my": "ဖာ + စု"},
    "aungsan": {"n": "Aung San", "my": "အောင်ဆန်း", "born": "Htain Lin", "yr": "1915–1947"},
    "suukyi": {"n": "Aung San Suu Kyi", "my": "အောင်ဆန်းစုကြည်", "yr": "born 1945"},
}


def tree(keys, rels=None, lit=None, **kw):
    """A family-tree beat. rels[i] labels the arrow into card i (default 'son')."""
    cards = []
    for i, k in enumerate(keys):
        c = dict(K[k])
        if i and rels and rels[i - 1]:
            c["rel"] = rels[i - 1]
        cards.append(c)
    b = {"tree": cards}
    if lit is not None:
        b["lit"] = lit
    b.update(kw)
    return b


def say(text):
    for a in sorted(SAY, key=len, reverse=True):
        text = text.replace(a, SAY[a])
    return text


# citation chips (author, _title_, year)
REF = {
    "chron": "Royal chronicles: _Zatadawbon Yazawin_; _Hmannan Yazawin_ (1832)",
    "zata": "_Zatadawbon Yazawin_ (royal chronicle; 1960 ed.)",
    "kyansittha": "Kyansittha's Shwezigon inscriptions; G. Coedès, _The Making of South East Asia_ (1966)",
    "hmannan": "_Hmannan Yazawin_ (Glass Palace Chronicle, 1832)",
    "unesco": "UNESCO Memory of the World: _Myazedi inscription_ (Myanmar nomination, 2014)",
    "styles": "Royal styles in Bagan inscriptions, via Wikipedia: _Kyansittha_, _Kyaswa_",
    "mahayaza": "U Kala, _Maha Yazawin_ (royal chronicle, 1724)",
    "harvey": "G. E. Harvey, _History of Burma_ (1925); _Hmannan Yazawin_ (1832)",
    "brit_alaung": "_Encyclopaedia Britannica_, \"Alaungpaya\"",
    "quest": "U Thein Tin & Nyo Mya, _The Quest for Konbaung_ (2003)",
    "konbaungset": "U Maung Maung Tin, _Konbaung Set Maha Yazawin_, vol. 3 (1905; 2004 ed.)",
    "brit_thibaw": "_Encyclopaedia Britannica_, \"Thibaw\"",
    "tmu": "Thant Myint-U, _The Making of Modern Burma_ (Cambridge UP, 2001)",
    "houghton": "B. Houghton, _Journal of the Royal Asiatic Society_ (1897)",
    "names": "Wikipedia: _Burmese names_",
    "map_pagan": "Map: the empire under Sithu II (r. 1174–1211). Hybernator, CC BY-SA 3.0, Wikimedia Commons",
    "map_toungoo": "Map: the empire in 1580. Soewinhan, CC BY-SA 3.0, Wikimedia Commons",
    "map_konbaung": "Map: the empire at its height. Assaf tal4, CC BY-SA 4.0, Wikimedia Commons",
    "unesco_bagan": "UNESCO World Heritage List: _Bagan_ (inscribed 2019; 3,595 recorded monuments)",
    "kanbawza": "Bago Region Government; Wikipedia: _Kanbawzathadi Palace_",
    "mandalay": "Wikipedia: _Mandalay Palace_; _The Irrawaddy_ (2013)",
}
