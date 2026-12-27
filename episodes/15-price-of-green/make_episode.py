"""Episode 15: THE PRICE OF GREEN. Builds episode.json for the long documentary (16:9, about 13 minutes).

Why is jade so valuable; how Myanmar became the source of the world's finest jadeite; Hpakant and its landscape; the
Chinese market and the sanctions gap; the jade pickers and the 2020 Wai Khar collapse; who really benefits (the
reveal: official revenue was under 2% of Global Witness's estimate); and why it matters to the world.

Narration and Burmese: lines.py (generated from the fact-checked SCRIPT-DRAFT.md). Visuals: story.py (from VISUALS.md).
Photos: images/ (Wikimedia Commons, credits.json). Drawings: art/ (RBS illustrations, labelled on screen).

Build with:  python3 pipeline/build.py episodes/15-price-of-green          (add --fast for a quick preview)
SAMPLE=a-b builds only scenes a..b (1-based, inclusive) for a style check.
"""
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from story import SCENES  # noqa: E402

S = json.loads(json.dumps(SCENES))
if os.environ.get("SAMPLE"):
    a, b = (int(x) for x in os.environ["SAMPLE"].split("-"))
    S = S[a - 1:b]

IMGS = str(HERE / "images") + "/"
cf = HERE / "images" / "credits.json"
C = json.loads(cf.read_text()) if cf.exists() else {}

ep = {
    "id": "15-price-of-green",
    "title": "The Price of Green: who really benefits from the world's finest jade?",
    "channel_html": "Research Based Story <b>· RBS</b>",
    "theme": "jade",
    "evidence_style": "rail",
    "author_intro": False,
    "standard_outro": False,
    "music": {"style": "default", "level_lufs": -30},
    "burn_english_long": True,
    "subtitle_pop": True,
    "subtitle_my_bold": True,
    "subtitle_my_pop": False,     # Burmese still: no pop, no zoom
    "subtitle_my_box": False,     # no black box: dark outline around the letters
    "subtitle_chunk": 30,
    "subtitle_en_chunk": 30,
    "subtitle_my_min": 2.0, "subtitle_my_cross": 0.7, "subtitle_my_pack": 1600, "subtitle_my_latin_scale": 0.64,
    "subtitle_scale": 1.2,
    "subtitle_my_scale": 1.6,
    "long_length": [780, 815],    # target 13:00-13:35
    "ai_voice": {"voice": "soft", "blend": {"am_michael": 0.6, "am_onyx": 0.4}, "lang": "en-us", "speed": 1.0,
                 "gap_scale": 0.85, "lead": 0.3,
                 "fx": "highpass=f=70,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=2"},
    "people": {},
    "scenes": S,
    "shorts": [],
    # ---- stills (pipeline/stills.py): VISUALS 10.0 shared design, UPLOAD.md thumbnail texts, SCRIPT-DRAFT carousel (B17 applied)
    "key_art": {"photo": "images/c_vase.jpg", "pos": "50% 42%", "photo2": "images/c_companymine.jpg", "pos2": "55% 60%",
                "title": "The price|of *green*",
                "credit": "Photos: Vassil / CC0 (British Museum) · Arezarni / CC BY-SA 3.0 (Wikimedia Commons)"},
    "thumbnail": {"layout": "key_art", "title": "The price|of *green*", "size": 124, "variants": [
        {"file": "thumbnail-b.jpg", "photo": "images/c_hkpreview.jpg", "pos": "42% 3%", "bgsize": "auto 175%", "title": "Who really|*benefits*?", "size": 112,
         "credit": "Photos: WiOOlcuielld / CC BY-SA 4.0 · Arezarni / CC BY-SA 3.0 (Wikimedia Commons)"},
        {"file": "thumbnail-c.jpg", "photo": "images/c_rough.jpg", "pos": "22% 25%", "bgsize": "auto 125%", "title": "Who gets|the *money*?", "size": 112,
         "credit": "Photos: 丘崈 / CC0 · Arezarni / CC BY-SA 3.0 (Wikimedia Commons)"}]},
    "carousel": {"series": "The price of green", "slides": [
        {"layout": "cover", "size": 128, "fit": True, "title_dy": -40, "line": "This stone sells for millions. Who really benefits?"},
        {"layout": "fact", "photos": [{"photo": IMGS + "c_nephrite.jpg", "pos": "50% 40%", "label": "Nephrite", "credit": "Photo: John Hill / CC BY-SA 3.0 (Hotan Museum, Wikimedia Commons)"},
                                      {"photo": IMGS + "c_rough.jpg", "pos": "30% 45%", "label": "Jadeite", "credit": "Photo: 丘崈 / CC0 (Wikimedia Commons)"}],
         "photo_h": 600, "title": "\u201cJade\u201d is *two stones*", "size": 88, "fs": 40,
         "points": ["*Nephrite:* the jade of ancient China.", "*Jadeite:* rarer, harder, and the green that sets records.",
                    "Imperial jade gets its intense green from tiny traces of *chromium*."],
         "evidence": "ESTABLISHED", "source": "GIA; Global Witness 2015"},
        {"layout": "fact", "photo": IMGS + "c_hkpreview.jpg", "pos": "50% 10%", "photo_h": 560,
         "credit": "Christie's preview, Hong Kong, 2018 (not the 2014 sale) · Photo: WiOOlcuielld / CC BY-SA 4.0 (Wikimedia Commons)",
         "big": "US$27.4 million", "big_size": 124, "title": "One *necklace*", "size": 76, "fs": 42,
         "body": "A jadeite necklace sold at Sotheby's Hong Kong, April 2014: a world record for jade jewellery.",
         "evidence": "ESTABLISHED", "source": "Guinness World Records; GIA"},
        {"layout": "map", "title": "Where the *green* comes from", "size": 80,
         "map": {"highlight": {"Kachin": "#34C38F"}, "focus": (91.0, 15.0, 102.6, 28.9), "labels": ["Kachin"],
                 "markers": [{"lon": 96.31, "lat": 25.61, "name": "Hpakant", "dx": -1},
                             {"lon": 96.93, "lat": 25.30, "name": "Mogaung", "color": "muted", "r": 9},
                             {"lon": 97.85, "lat": 24.02, "name": "Ruili (China)", "color": "#E9E4D4"},
                             {"lon": 96.08, "lat": 21.97, "name": "Mandalay", "color": "muted", "r": 9}]},
         "caption": "Myanmar (also called Burma) lies between India, China and Thailand. *Hpakant*, the jade-mining town, is in Kachin State, the northernmost region.",
         "evidence": "ESTABLISHED", "source": "Map: RBS"},
        {"layout": "timeline", "title": "300 years of *jade*", "size": 80, "fs": 28, "top": 240, "events": [
            {"date": "1700s", "text": "Burmese jadeite reaches China; a Qing court fashion by the late 1700s"},
            {"date": "1885", "text": "Britain conquers upper Burma, then takes over the jade quarries"},
            {"date": "1962", "text": "Army coup; gem mining is later nationalised"},
            {"date": "1994", "text": "Kachin ceasefire; concessions to military-linked companies"},
            {"date": "2015 / 2020", "text": "Waste-heap collapses (2020: at least 170 dead)"},
            {"date": "2021", "text": "Coup; US, UK and EU sanction the state gem company"},
            {"date": "2024", "text": "EITI delists Myanmar; the Kachin army takes mines"},
            {"date": "Dec 2026", "text": "Control contested"}],
         "evidence": "ESTABLISHED", "source": "Hansard 1887 · Global Witness · EITI"},
        {"layout": "numbers", "title": "Worth *how much*?", "size": 84, "fs": 58, "rows": [
            {"value": "≈ US$3.5bn", "label": "Official 2014 auction sales", "tag": "ESTABLISHED (official)", "num": 3.5e9},
            {"value": "≈ US$8bn", "label": "Harvard estimate, 2011", "tag": "ESTIMATE", "num": 8e9},
            {"value": "up to US$31bn", "label": "Global Witness estimate, 2014", "tag": "DISPUTED", "num": 31e9},
            {"value": "≈ US$389m", "label": "Government revenue from jade and gems (MEITI FY2014/15)", "tag": "ESTABLISHED (official)",
             "num": 389e6, "color": "#6B7A90"}],
         "conclusion": {"text": "Under *2%* of Global Witness's estimate", "tag": "DISPUTED"},
         "source": "MEITI FY2014/15 (via NRGI); Harvard Ash Center via Reuters; Global Witness 2015"},
        {"layout": "sources", "items": ["Global Witness (2015), *Jade: Myanmar's \"Big State Secret\"*",
            "Lin et al. (2021), *ISPRS Journal of Photogrammetry and Remote Sensing* 177",
            "UN Independent International Fact-Finding Mission on Myanmar (2019), A/HRC/42/CRP.3",
            "Myanmar EITI report FY2014/15 (via NRGI)", "Dai Yingcong (2004), *Modern Asian Studies*", "GIA, *Jade*",
            "Guinness World Records", "Xinhua (2020)", "Reuters (2013)"],
         "note": "Full list in the video description.", "fs": 31},
        {"layout": "end", "question": "Who should benefit first from a country's *natural wealth*?",
         "actions": ["Save this for later", "Share it with someone who loves history", "Full documentary on RBS"]}]},
    "sources": [
        "Global Witness, Jade: Myanmar's \"Big State Secret\" (October 2015).",
        "Global Witness, Jade and Conflict (June 2021).",
        "UN Independent International Fact-Finding Mission on Myanmar, The economic interests of the Myanmar military, A/HRC/42/CRP.3 (5 August 2019).",
        "Myanmar EITI, report for FY2014/15 (via the Natural Resource Governance Institute); EITI Board decisions, 2021 and 29 February 2024.",
        "Lin et al., ISPRS Journal of Photogrammetry and Remote Sensing 177 (2021), on the 2 July 2020 Wai Khar landslide.",
        "Silver, Nature (news), 29 June 2021: \"Deadly Myanmar mine disaster caused by poor planning, say data sleuths\".",
        "Dai Yingcong, Modern Asian Studies (2004), on the Qing-Burma war of 1765-1769.",
        "Hansard, House of Commons, 23 August 1887 (Open Parliament Licence v3.0).",
        "GIA (Gemological Institute of America), on jadeite and nephrite; Royal Collection Trust; R. Hughes, Lotus Gemology.",
        "Reuters, AP, AFP, BBC, The Irrawaddy, Xinhua, China Daily, NPR, TIME, International Crisis Group (dates on screen).",
        "US Public Laws 108-61 and 110-286; Executive Order 13742; US Treasury, UK OFSI and Council of the EU sanctions notices (2021).",
        "Full claim-by-claim fact check: episodes/15-price-of-green/FACTCHECK.md in the project files.",
        "Photos: Wikimedia Commons, each with its author and licence; satellite image: contains modified Copernicus Sentinel data 2020.",
    ],
    "upload": {
        "titles": [
            "The Price of Green: Who Really Benefits from the World's Finest Jade?",
            "Why China's Luxury Market Depends on Myanmar's Jade",
        ],
        "description": ("A single jadeite necklace sold for US$27.4 million. Most of the world's finest jadeite comes from one mining "
                        "area in northern Myanmar. We follow the stone from an emperor's court to the mines of Hpakant and the "
                        "livestream screens where it sells today, and ask one question: who really benefits?\n\n"
                        "On screen, every claim carries its evidence label (ESTABLISHED, DISPUTED, ESTIMATE, OPINION, ATTRIBUTED) "
                        "and its source. Drawings are labelled 'Illustration'. No AI-generated images are used.\n\n"
                        "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
        "footer": "Narration: AI voice. Music: original. Photos: Wikimedia Commons, each with its author and licence. Drawings: RBS.",
        "tags": ["jade", "jadeite", "Myanmar", "Burma", "Hpakant", "Kachin", "China", "resource curse", "Global Witness",
                 "documentary", "gemstones", "sanctions", "mining", "Wai Khar landslide", "EITI"],
        "hashtags": ["#Jade", "#Myanmar", "#Documentary", "#ResourceCurse", "#ResearchBasedStory"],
    },
}

(HERE / "episode.json").write_text(json.dumps(ep, ensure_ascii=False, indent=1))
words = sum(len(l["en"].split()) for s in S for l in s["lines"])
print(f"{len(S)} scenes, {sum(len(s['lines']) for s in S)} lines, {words} words (about {words / 150:.1f} min of speech)")
