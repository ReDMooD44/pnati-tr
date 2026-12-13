# -*- coding: utf-8 -*-
"""Parti 27: Kart el turleri, kazananlar, elimination, blindler, masa kurallari."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH27 = [
    ('{sad1}I am defeated. {upset1}This reminds me of famous song from motherland.  {sad1}"You must know when to hold onto your cards.  {upset1}And you must know when',
     '{sad1>Yenildim. {upset1>Bu bana anneme ait ünlü bir şarkıyı hatırlatıyor.  {sad1>"Kartlarını ne zaman tutacağını bilmelisin.  {upset1>Ve ne zaman'),
    ("{frustrated1}Sometimes, in order to deal with an aggressive man, one must respond with {pissed1}unspeakable aggression.  {default1}In this instance, I actually ",
     "{frustrated1>Bazen, saldırgan bir adamla başa çıkmak için {pissed1>söylenemez saldırıyla yanıt vermelisin.  {default1>Bu durumda, aslında "),
    ("[Remember that part of him IS actually made of money] {confused1}Actually, my small intestine {happy1}IS clogged with a roll of Sacajawea dollars I wanted to sm",
     "[Onun bir kısmının aslında para olduğuna hatırla] {confused1>Aslında, ince bağırságım {havy1>Sacajawea dolarlarından bir ruloyla tıkanıyor, onu satmak istiyordum"),
    ('A pair of sevens.', 'Yedi çifti.'),
    ('A pair of sixes.', 'Altı çifti.'),
    ('A pair of fives.', 'Beş çifti.'),
    ('A pair of fours.', 'Dört çifti.'),
    ('A pair of threes.', 'Üç çifti.'),
    ('A pair of twos.', 'İki çifti.'),
    ('Two pair.', 'İki çift.'),
    ('Three of a kind.', 'Üçlü.'),
    ('A straight.', 'Kent.'),
    ('A flush!', 'Renk!'),
    ('A full house!', 'Full!'),
    ('Four of a kind!', 'Kare!'),
    ('A straight flush!', 'Renkli kent!'),
    ('A royal flush! Oh my!', 'Royal flush! Ey vay!'),
    ('Tycho wins the hand.', 'Tycho elini kazandı.'),
    ('Max wins the hand.', 'Max elini kazandı.'),
    ('The Heavy wins the hand.', 'Heavy elini kazandı.'),
    ('Strong Bad wins the hand.', 'Strong Bad elini kazandı.'),
    ('The player wins the hand.', 'Oyuncu elini kazandı.'),
    ('Max wins the tournament!', 'Max turnuvayı kazandı!'),
    ('Tycho wins the tournament!', 'Tycho turnuvayı kazandı!'),
    ('The Heavy wins the tournament!', 'Heavy turnuvayı kazandı!'),
    ('Strong Bad wins the tournament!', 'Strong Bad turnuvayı kazandı!'),
    ('The Player wins the tournament!', 'Oyuncu turnuvayı kazandı!'),
    ('Max has been eliminated from play.', 'Max oyundan elendi.'),
    ('Tycho has been eliminated from play.', 'Tycho oyundan elendi.'),
    ('Strong Bad has been eliminated from play.', 'Strong Bad oyundan elendi.'),
    ('The Heavy has been eliminated from play.', 'Heavy oyundan elendi.'),
    ('The Player has been eliminated from play.', 'Oyuncu oyundan elendi.'),
    ('The blinds are now 2000, 4000.', 'Körler şimdi 2000, 4000.'),
    ("{confused1}There's more blood though, that's somewhat renewable.",
     "{confused1>Ancak daha fazla kan var, o biraz yenilenebilir."),
    ('I do have this extremely limited edition shirt.  Limited as in one.', 'Bu\'şınır Limited Edition gömleme sahibim. Tek parça kadar sınırlı.'),
    ("{embarassed1}Well this is embarassing.  I generally walk around with large bricks of money {sarcastic1}with which to buy into back-room card games, but I'm a li",
     "{embarassed1>Peki bu端 yarmayan. Genelde büyük para tuğlalarıyla dolaşırım {sarcastic1>arka oda kart oyununa girmek için, ama bir..."),
    ('Whoever knocks me out of the tournament is the proud new owner of that slightly used garment.', 'Turnuvadan beni dışlayan o biraz kullanılmış giysinin gururlu yeni sahibi olur.'),
    ('{sarcastic1}Anyway, I think this should even it up.', '{sarcastic1>Neyse ki, bunu eşitleyeceğim diye düşünüyorum.'),
    ('{sarcastic}Ahem, Gentlemen.', '{sarcastic>Ehem, Sayınler.'),
    ('I hope there is room at the table for a fifth.', 'Masa için beşinci kişiye yer olduğunu umuyorum.'),
    ('{happy1}Fresh meat!', '{havy1>Taze et!'),
    ("{cocky}Very well.  In concordance with the house rules of the Inventory,{happy} set forth by Mr. Kent upon the club's founding, {cocky}any congregation of five ",
     "{cocky>Çok iyi. Inventory'ın ev kurallarıyla paralel olarak,{havy1> Mr. Kent tarafından kulübün kuruluşunda belirlenen, {cocky>beş kişinin bir araya gelmesi..."),
    ('This is not too much.', 'Bu çok fazla değil.'),
    ("{sarcastic}Of course, these stakes were set in 1910 and with inflation... hmm, let's see... eh, {cocky}tonight's buy-in will then be ten thousand dollars.",
     "{sarcastic>Tabii ki, bu bahisler 1910'de belirlenmiş ve enflasyonla... hmm, bakalım... eh, {cocky>gece的買 vào satın alınacaktır on bin dolar."),
]

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH27:
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 27: %d cumleye ceviri uygulandi." % applied)
