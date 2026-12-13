# -*- coding: utf-8 -*-
"""Parti 26: Showdown, blindler, kart el turleri, Strong Bad/Heavy devam."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH26 = [
    ("{frustrated1}Sometimes, in order to deal with an aggressive man, one must respond with {pissed1}unspeakable aggression.  {default1}In this instance, I actually ",
     "{frustrated1>Bazen, saldırgan bir adamla başa çıkmak için {pissed1>söylenemez saldırıyla yanıt vermelisin.  {default1>Bu durumda, aslında "),
    ("[Remember that part of him IS actually made of money] {confused1}Actually, my small intestine {happy1}IS clogged with a roll of Sacajawea dollars I wanted to sm",
     "[Onun bir kısmının aslında para olduğuna hatırla] {confused1>Aslında, ince bağırságım {havy1>Sacajawea dolarlarından bir ruloyla tıkanıyor, onu satmak istiyordum"),
    ('Some people think they can outsmart me.', 'Bazen kimseler beni aklıyla yene bilir diye düşünür.'),
    ('Maybe.  Maybe.', 'Belki.  Belki.'),
    ("I've yet to meet one that can outsmart BULLET.", "Henüz BULLET'ı aklıyla yenebilen biriyle karşılaşmadım."),
    ('AHAHAHAHAHAHAHAHA!', 'AHAHAHAHAHAHAHAHA!'),
    ('Go ahead and cry, baby!', 'Haydi ağla, bebek!'),
    ('The blinds are now 150, 250.', 'Körler şimdi 150, 250.'),
    ('The blinds are now 200, 400.', 'Körler şimdi 200, 400.'),
    ('The blinds are now 800, 1600.', 'Körler şimdi 800, 1600.'),
    ('The blinds are now 900, 1800.', 'Körler şimdi 900, 1800.'),
    ('The blinds are now 1000, 2000.', 'Körler şimdi 1000, 2000.'),
    ('The blinds are now 250, 500.', 'Körler şimdi 250, 500.'),
    ('The blinds are now 300, 600.', 'Körler şimdi 300, 600.'),
    ('The blinds are now 350, 700.', 'Körler şimdi 350, 700.'),
    ('The blinds are now 400, 800.', 'Körler şimdi 400, 800.'),
    ('The blinds are now 500, 1000.', 'Körler şimdi 500, 1000.'),
    ('The blinds are now 600, 1200.', 'Körler şimdi 600, 1200.'),
    ('The blinds are now 700, 1400.', 'Körler şimdi 700, 1400.'),
    ('Thank you for playing.', 'Oynadığınız için teşekkürler.'),
    ('Perhaps indulge yourself in a beverage or amusement at our bar.', 'Belki barımızda bir içecek veya eğlenceye başvurabilirsiniz.'),
    ('Well done! Congratulations on your victory.', 'İyi done! Zaferinize tebrikler.'),
    ("Very good! I'm most impressed with your play.", "Çok iyi! Oyununuzla çok etkilenmiştim."),
    ('Tycho has...', 'Tycho\'un...'),
    ('Max has...', 'Max\'in...'),
    ('Strong Bad has...', 'Strong Bad\'ın...'),
    ('The Player has...', 'Oyuncunun...'),
    ('The Heavy has...', 'Heavy\'nin...'),
    ('Ace high.', 'As yüksek.'),
    ('King high.', 'Papaz yüksek.'),
    ('Queen high.', 'Kız yüksek.'),
    ('Jack high.', 'Vale yüksek.'),
    ('Ten high.', 'On yüksek.'),
    ('Nine high.', 'Dokuz yüksek.'),
    ('Eight high.', 'Sekiz yüksek.'),
    ('Seven high.', 'Yedi yüksek.'),
    ('A pair of Aces.', 'As çifti.'),
    ('A pair of Kings.', 'Papaz çifti.'),
    ('A pair of Queens.', 'Kız çifti.'),
    ('A pair of Jacks.', 'Vale çifti.'),
    ('A pair of tens.', 'On çifti.'),
    ('A pair of nines.', 'Dokuz çifti.'),
    ('A pair of eights.', 'Sekiz çifti.'),
]

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH26:
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 26: %d cumleye ceviri uygulandi." % applied)
