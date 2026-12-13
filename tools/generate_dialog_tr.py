# -*- coding: utf-8 -*-
"""dialog_kaynak.json'dan boş çeviri şablonu üretir (tüm stringler '')."""
import sys, io, os, json
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

src = r"C:\Users\harun\dev\pnati-tr\work\dialog_kaynak.json"
dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"

kaynak = json.load(open(src, encoding="utf-8"))

out = {
    "_not": "Poker Night at the Inventory - dialog ceviri sablonu. Sansure yok; kufur/argo ayni kalir. {happy1}, {sarcastic1} gibi ruh hali etiketleri aynen korunur. Poker terimleri: kent, renk, kare, full, korler, pot; All In, Flop, Turn, River Ingilizce kalir. Ozel isimler (karakter adlari, TF2 esya adlari, poker takma adlari) Ingilizce birakilir. Bos kalan satirler orijinde kalir."
}

total = 0
for dosya, cumleler in kaynak.items():
    for c in cumleler:
        if c not in out:
            out[c] = ""
            total += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(out, fh, ensure_ascii=False, indent=1)

print("Toplam %d benzersiz dialog satirina bos ceviri eklendi." % total)
