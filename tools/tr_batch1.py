# -*- coding: utf-8 -*-
"""Parti 1: Kisa poker eylemleri ve yaygın tek/iki kelimelik ifadelerin Turkce karsiliklari."""
BATCH1 = {
    # Tek kelime / cok kisa
    "Fold.": "Pas.",
    "Fold": "Pas",
    "Check.": "Geç.",
    "Check": "Geç",
    "Bet.": "Bahis.",
    "Bet": "Bahis",
    "Call.": "Eşle.",
    "Call": "Eşle",
    "Raise.": "Yükselt.",
    "Raise": "Yükselt",
    "All in.": "Hepsi buraya.",
    "All in": "Hepsi buraya",
    "I fold.": "Katlıyorum.",
    "I'll fold.": "Katlarım.",
    "I am folding.": "Katlıyorum.",
    "I fold": "Katlıyorum",
    "I'm folding": "Katlıyorum",
    "Folding.": "Pas geçiyorum.",
    "I am out.": "Çıktım.",
    "I'm out.": "Çıktım.",
    "I am out": "Çıktım",
    "No.": "Hayır.",
    "No": "Hayır",
    "Yes.": "Evet.",
    "Yes": "Evet",
    "Yeah!": "Evet!",
    "Yeah": "Evet",
    "Nope.": "Yok.",
    "Nope": "Yok",
    "Nope!": "Yok!",
    "Ok.": "Tamam.",
    "Ok": "Tamam",
    "Okay.": "Tamam.",
    "Alright.": "Tamam.",
    "All right!": "Tamam!",
    "Maybe.": "Belki.",
    "Maybe": "Belki",
    "Hmm.": "Hmm.",
    "Hmm...": "Hmm...",
    "Ugh.": "Uff.",
    "Hah!": "Ha!",
    "Heh.": "Heh.",
    "Hmph.": "Hıı.",
    "Blech.": "İğnes.",
    "Grim.": "Kötü.",
    "Good!": "İyi!",
    "Good": "İyi",
    "Sweet!": "Harika!",
    "Sweet.": "Harika.",
    "Savory.": "Lezzetli.",
    "Juicy.": "Sıcak.",
    "Lame!": "Zayıf!",
    "Damn!": "Kafayı!",
    "Shit!": "Eşek!",
    "Fuck.": "Oşp.",
    "Aw, FUCK.": "Ah, OŞP.",
    "Hell no.": "Kesinlikle hayır.",
    "Who, me?": "Ben mi?",
    "Wow!": "Vay!",
    "Ooh!": "Uaa!",
    "Oooh.": "Uuu.",
    "Ooooh!": "Uuuuh!",
    "Oooooh.": "Uuuuuh.",
    "Yow!": "Vay canına!",
    "Yowza!": "Vay!",
    "Woohoo!": "Ürere!",
    "Wahoo!": "Evet sheer!",
    "Hip hip!": "Hep beraber!",
    "Coooool.": "Harikaaa.",
    "HOHOHO!": "HO HO HO!",
    "ARRRRG!": "AAAARGH!",
    "WHAT?!": "NE?!"
}

import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH1.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 1: %d cumleye ceviri uygulandi." % applied)
