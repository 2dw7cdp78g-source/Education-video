"""Episode 16 package: key art, the three thumbnails, the 8-slide carousel, the source list and the upload text
(VISUALS 10.0, 10.1, 10.3; slide texts from SCRIPT-DRAFT "Instagram carousel"). Imported by make_episode.py."""
from story import CREDITS, WORDING, MM, LA, TH, RIVER, TRIPOINT, OPIUM, METH


def package(HERE, IMGS, C, swap):
    def P(key):
        return swap(IMGS + f"c_{key}.jpg")

    def _credit_lines(C):
        """One line per photo in images/credits.json (the Marshall Green portrait is listed by the build already)."""
        out = []
        for k in sorted(C):
            key = k[2:] if k.startswith("c_") else k
            if key in ("green", "coffee"):
                continue
            full = C[k].get("full", "")
            name = full.split(" by ")[0].rsplit(".", 1)[0] if " by " in full else key
            url = full[full.find("https://"):] if "https://" in full else ""
            out.append(f"- {name}: {WORDING.get(key) or C[k].get('short', '')}, {url}\n")
        return out

    def cred(key, prefix="Photo: "):
        c = WORDING.get(key) or C.get(f"c_{key}", {}).get("short") or CREDITS[key]
        return prefix + c + (" (Wikimedia Commons)" if prefix else "")

    art = str(HERE / "art") + "/"
    return {
        "key_art": {"photo": P("pano"), "pos": "38% 50%", "icon": "triangle",
                    "title": "Who built the|Golden *Triangle*?", "line": "Not one cartel. Seventy years of war, states and markets.",
                    "credit": cred("pano")},
        "thumbnail": {"layout": "key_art", "title": "Who|*built* it?", "size": 132, "pos": "34% 50%", "bgsize": "auto 112%",
                      "credit": cred("pano"), "variants": [
            {"file": "thumbnail-b.jpg", "photo": P("ciamap"), "pos": "90.7% 52.5%", "bgsize": "auto 420%", "side": "right",
             "title": "Not one|*cartel*", "size": 132, "credit": "US CIA map, 1989 · Library of Congress (public domain)"},
            {"file": "thumbnail-c.jpg", "photo": P("siammap"), "pos": "55% 30%", "bgsize": "160% auto",
             "title": "Named|after *gold*?", "size": 124, "credit": "Encyclopaedia Britannica map, 1890s (public domain)"}]},
        "carousel": {"series": "The Golden Triangle", "slides": [
            {"layout": "cover", "size": 116, "fit": False},
            {"layout": "map", "title": "Three countries, *one river*", "size": 80,
             "map": {"focus": [97.4, 18.6, 102.8, 22.8], "highlight": {"Shan": MM}, "labels": ["Shan"],
                     "country_hl": {"Laos": LA, "Thailand": TH}, "rivers": ["Mekong"], "river_color": RIVER,
                     "markers": [{"lon": TRIPOINT[0], "lat": TRIPOINT[1], "name": "Golden Triangle", "color": "gold"},
                                 {"lon": 99.2, "lat": 21.6, "name": "Myanmar", "color": "white", "r": 7},
                                 {"lon": 101.2, "lat": 21.2, "name": "Laos", "color": "white", "r": 7},
                                 {"lon": 99.9, "lat": 19.3, "name": "Thailand", "color": "white", "r": 7}]},
             "caption": "Where *Myanmar*, *Laos* and *Thailand* meet on the Mekong, in Southeast Asia. "
                        "The borders of “the Golden Triangle” are not fixed; definitions vary.",
             "evidence": "ESTABLISHED", "source": "Map: RBS · borders: Natural Earth"},
            {"layout": "fact", "photo": P("patna"), "pos": "40% 45%", "photo_h": 380,
             "credit": cred("patna", "") + "", "title": "Opium was once *legal*, and taxed", "size": 70, "fs": 30,
             "points": ["*1800s:* colonial governments and kings sold opium through monopolies.",
                        "*Early 1900s:* opium paid for about a quarter of French Indochina's budget.",
                        "*1950:* defeated Chinese Nationalist soldiers cross into Burma.",
                        "*1951:* the CIA starts supplying them in secret.",
                        "*1953:* the UN votes 59–0–1 that they must be disarmed and interned, or leave. "
                        "The one abstention: their own government."],
             "evidence": "ESTABLISHED", "source": "Lintner 2000 · Kaufman 2001 · UN record 669592"},
            {"layout": "timeline", "title": "How it was *built*", "size": 80, "fs": 30, "top": 250, "events": [
                {"date": "1839–42", "text": "First Opium War"},
                {"date": "1950", "text": "The lost army arrives"},
                {"date": "1951", "text": "Secret US supply"},
                {"date": "1963", "text": "*Burma's government lets militias move opium on its roads*"},
                {"date": "1971", "text": "The name “Golden Triangle”"},
                {"date": "1989", "text": "Ceasefires"},
                {"date": "2021", "text": "Coup"},
                {"date": "2023–2025", "text": "Myanmar ranked largest opium producer"}],
             "evidence": "ESTABLISHED", "source": "Lintner 2000 · McCoy 1972 · UNODC"},
            {"layout": "fact", "photo": art + "system_ring.svg", "fit": True, "photo_h": 720, "reconstruction": "illustration",
             "title": "Not one *cartel*", "size": 84, "fs": 32,
             "body": "Most of the profit went to armed groups, traders and financiers, researchers say. *Farmers earned little.*",
             "evidence": "ATTRIBUTED", "source": "Lintner 2000 · McCoy 1972"},
            {"layout": "numbers", "title": "2026: a *split* picture", "size": 80, "fs": 54, "top": 250, "rows": [
                {"value": "58,100 ha", "label": "Myanmar · land under poppy, 2026", "tag": "ESTIMATE"},
                {"value": "just over 43,000 ha", "label": "Afghanistan · land under poppy, 2026", "tag": "ESTIMATE"},
                {"value": "≈ 980 t", "label": "Myanmar · estimated opium, 2026", "tag": "ESTIMATE"},
                {"value": "≈ 1,466 t", "label": "Afghanistan · estimated opium, 2026", "tag": "ESTIMATE"},
                {"value": "349 t", "label": "Methamphetamine seized, East and Southeast Asia, 2025 (a record)", "tag": "ESTABLISHED"}],
             "conclusion": {"text": "All estimates or *seizure* figures, not total production"},
             "source": "UNODC Myanmar and Afghanistan Opium Surveys 2026 · UNODC Synthetic Drugs 2026"},
            {"layout": "sources", "items": [
                "UNODC, *Myanmar Opium Survey 2026*", "UNODC, *Afghanistan Opium Survey 2026*",
                "UNODC, *Synthetic Drugs in East and Southeast Asia* (2026)",
                "UN General Assembly Resolution 707 (VII), 1953",
                "A. McCoy, *The Politics of Heroin* (1972; 2003)",
                "B. Lintner, *The Golden Triangle Opium Trade* (2000) and GIJN (2022)",
                "V. Kaufman, *The China Quarterly* 166 (2001)",
                "International Crisis Group, *Fire and Ice* (2019)"],
             "note": "Full list in the video description.", "fs": 31},
            {"layout": "end", "size": 80,
             "question": "An empire without an *emperor*. Can a drug economy built by war ever end while the war goes on?",
             "actions": ["Tell us in the comments", "Save this, and share it with someone who thinks this story is only about criminals",
                         "Full documentary on Research Based Story"],
             "icons": ["comment", "save", "watch"]}]},
        "sources": [
            "UNODC, Myanmar Opium Survey 2026 (Dec 2026); Afghanistan Opium Survey 2026 (Oct 2026); World Drug Report 2026; "
            "Synthetic Drugs in East and Southeast Asia (June 2026); Myanmar Opium Survey 2022 (Jan 2023) and 2023.",
            "B. Lintner, The Golden Triangle Opium Trade: An Overview (2000); Lintner, GIJN (2022), on the name.",
            "A. McCoy, The Politics of Heroin in Southeast Asia (1972) and The Politics of Heroin (2003).",
            "V. Kaufman, \"Trouble in the Golden Triangle\", The China Quarterly 166 (2001); P.D. Scott, on Operation Paper.",
            "UN Digital Library, record 669592 (General Assembly vote of 23 April 1953); FRUS 1952–54, vol. XII.",
            "W. Leary, Studies in Intelligence (1999); CIA Inspector General report (1972), CIA Reading Room.",
            "International Crisis Group, Fire and Ice: Conflict and Drugs in Myanmar's Shan State (2019).",
            "Mannheim Pro-Government Militias Database; Tarling, Journal of the Siam Society (1962); "
            "Bulletin de la Société des Études Indochinoises (budgets, 1902–05).",
            "US Treasury press release sm0272 (30 Jan 2018); RFA (5 Feb 2018); Reuters, AP, VOA, New York Times, Bangkok Post (dates on screen).",
            "Full claim-by-claim fact check: episodes/16-golden-triangle/FACTCHECK.md in the project files.",
            "Photos and archival maps: Wikimedia Commons, each with its author and licence. Maps and drawings: RBS.",
        ],
        "upload": {
            "titles": ["The Golden Triangle: Who Really Built It?"],
            "description": ("Where Myanmar, Laos and Thailand meet on the Mekong lies one of the world's most notorious drug-producing "
                            "regions. Who built it? We follow one crop through colonial monopolies, a Cold War army supplied in secret, "
                            "a government decision in 1963, and the numbers of 2026.\n\n"
                            "On screen, every claim carries its evidence label (ESTABLISHED, DISPUTED, ESTIMATE, OPINION, ATTRIBUTED) "
                            "and its source. Drawings are labelled 'Illustration'. No AI-generated images are used.\n\n"
                            "English narration · မြန်မာစာတန်းထိုး (Burmese subtitles)"),
            "footer": ("Other photo credits\n" + "".join(_credit_lines(C)) + "\n"
                       "Narration: AI voice. Music: original. Photos: Wikimedia Commons, each with its author and licence. "
                       "Maps and drawings: RBS."),
            "tags": ["Golden Triangle", "Myanmar", "Burma", "Laos", "Thailand", "Mekong", "opium", "Shan State", "Cold War",
                     "Kuomintang", "CIA", "documentary", "history", "UNODC"],
            "hashtags": ["#GoldenTriangle", "#Myanmar", "#Documentary", "#History", "#ResearchBasedStory"],
        },
    }
