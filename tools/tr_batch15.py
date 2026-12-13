# -*- coding: utf-8 -*-
"""Parti 15: Kart oyunu, showdown, scar, banter devam."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH15 = {
    "And a Jack of diamonds on the river.": "Ve River'de macera kopa." ,
    'I raise!': 'Yükseliyorum!',
    'A show of cards.  Mr. Brahe has a pair of nines.  Max has a straight, King high.': 'Kart gösterimi.  Mr. Brahe\'nin dokuz çifti var.  Max\'in As yüksek bir kenti var.',
    "Hey, Mr. Weapons, how'd you get that disgustingly cool scar?": "Hey, Efendi Silahlar, bu şaşırtıcı kadar soğuk yara izini nasıl aldın?",
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH15.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 15: %d cumleye ceviri uygulandi." % applied)
