"""Shared by Episode 09 and Shorts pack 03: how the AI voice says each name, and the citation chips.

Every claim is checked in RESEARCH.md. Change only what the voice says, never the on-screen spelling.
"""

SAY = {
    # longest first, so "Kuthodaw Pagoda" wins over "Kuthodaw"
    "Mandalay Hill": "Man-da-lay Hill", "Kuthodaw": "Koo-tho-daw", "Sandamuni": "San-da-moo-nee", "Tipitaka": "Tee-pee-ta-ka",
    "U Aung Ban": "Oo Aung Ban", "U Khandi": "Oo Kan-dee", "Sagyin": "Sa-jin", "Mindon": "Min-done", "Thibaw": "Thee-baw",
    "Theravada": "Teh-ra-vah-da", "Pali": "Pah-lee", "Ditrich": "Dit-rich", "Allon": "Al-lon",
}

REF = {
    "kuthodaw": "Wikipedia: _Kuthodaw Pagoda_",
    "tablets": "Wikipedia: _Tripiṭaka tablets at Kuthodaw Pagoda_",
    "mindon": "Wikipedia: _Mindon Min_",
    "fifth": "Wikipedia: _Fifth Buddhist council_",
    "unesco": "UNESCO Memory of the World: _Kuthodaw Inscription Shrines_ (2013)",
    "jpts": "Wiles, Clark, Ditrich & Allon, _Journal of the Pali Text Society_ 34 (2021)",
    "allon": "M. Allon & T. Ditrich, _Kuthodaw Pagoda Inscriptions_, University of Sydney (Open Context, 2017)",
    "khandi": "Wikipedia: _U Khandi_; University of Sydney, _Pali texts_ project",
    "ripley": "P. H. Ripley, Hanthawaddy Press, Rangoon (1900), via Wikipedia",
    "nickname": "No Guinness World Records entry found: the title is a popular nickname",
}


def say(text):
    for a in sorted(SAY, key=len, reverse=True):
        text = text.replace(a, SAY[a])
    return text
