# -*- coding: utf-8 -*-
"""Parti 17: Heavy kart oyunlari ve sandwich dialoglari."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH17 = {
    'What do you do then?': 'O zaman ne yapıyorsun?',
    'I eat sandwich.': 'Sandviç yerim.',
    'You ate a goddam snack?': 'Tanrı kızı bir atıştırmalık yedin mi?',
    'Sandvich give me strength.': 'Sandvich bana güç verir.',
    'They give me gas.': 'Onlar bana gaz verir.',
    'Hahahaha, you FUNNY rabbit!': 'Hahahaha, sen EĞLENCElİ bir tavşansın!',
    'Then what happened?': 'O zaman ne oldu?',
    'I hunt down filthy spy and kill him.': 'Kirli casusu avlayıp öldürürüm.',
    '[Huge smile}': '[Büyük gülümseme]',
    'With filthy spy, sometimes he stab you before you kill him. That is how I got scar.': 'Kirli casusla, bazen seni öldürmeden önce bıçaklar. İşte yara izimi böyle aldım.',
    'I will fold.': 'Pas geçeceğim.',
    '{thinking1}[Thoughtful] I... fold.': '{thinking1>[Düşünceli] Ben... Pas.',
    'These are fold.': 'Bu Pas.',
    '{upset1}I am out.': '{upset1>Çıktım.',
    'These cards': 'Bu kartlar',
    'I can do nothing with these.': 'Bunlarla hiçbir şey yapamam.',
    'I cannot sqaush a man with garbage.': 'Çöplerle bir adamı ezemezim.',
    '[Yell]{furious1} These cards are weak like BLU baby team!': '[Çığlık]{furious1> Bu kartlar BLU bebek takımı gibi zayıf!',
    '{furious1}[YELL] Where are you spy?! I know you sabotage cards! {upset1}I never get good hand.': '{furious1>[ÇIĞLIK] Neredesin casus?! Kartları sabote ettiğini biliyorum! {upset1>Hiç iyi el almıyorum.',
    '{angry1}These cards keep making me angry {intimidating1}like spinning minigun of killing.': '{angry1>Bu kartlar beni kızdırıyor {intimidating1>ölüm causası dönen minigun gibi.',
    'May I recommend Strongbad?': 'Strongbad\'ı önerir miyim?',
    "These cards make me want to rip off man's arms!": "Bu kartlar bir adamın kolunu koparmamı istiyor!",
    'Good luck trying to separate me from these guns.': 'Bu silahları benden ayırmak için iyi şanslar.',
    '{upset1}Why? {sad1}Why must all cards be so weak?': '{upset1>Neden? {sad1>Tüm kartlar neden bu kadar zayıf olmalı?',
    'Man needs BULLETS for his weapon!  {angry1}Not worthless rags!': 'Bir adam silahına MERMİ gerekiyor!  {angry1>Değersiz parçalar değil!',
    'Lucky for you, {angry1}not even I can destroy you with these.': 'Senin için şanslı, {angry1>hatta ben de bunlarla seni yok edemem.',
    '{Stumped1}Strong cards would be nice.': '{stumped1>Güçlü kartlar iyi olurdu.',
    '[Yell-Shocking] {furious1}I GET BABY CARDS!': '[Çığlık-Şok] {furious1>BEBEK KARTLARI ALIYORUM!',
    '{sad1}[Scared] Ahh!': '{sad1>[Korkuyorum] Ahh!',
    '{thinking1}[Small, very thoughtful] These are not good cards.': '{thinking1>[Küçük, çok düşünceli] Bu iyi kartlar değil.',
    '{angry1}I will not disgrace myself by playing cards made for tiny, little man.': '{angry1>Küçük küçük adamlar için yapılan kartlar oynamayla kendimi utandırmayacağım.',
    'That flop has ruined my plans to give you pain.': 'O flop size acı vermek için planlarımı bozdu.',
    '{angry1}The cards flop worse than spy with dead-ringer!': '{angry1>Kartlar, dead-ringer casusundan daha kötü floplu!',
    'What is this? {angry1}What is flop?  Phooey!': 'Bu nedir? {angry1>Flop nedir?  Psht!',
    'The flop turn big scary hand into{stumped1} crying baby hand.': 'Flop büyük korkunç eli{stumped1> ağlayan bebek eli yapıyor.',
    '{angry1}I hate the flop!': '{angry1>Floptan nefret ediyorum!',
    '{upset1}AHH, it was going SO well! Fourth card is worst card.': '{upset1>AHH, çok iyi gidiyordu! Dördüncü kart en kötü kart.',
    'Can feel no shame if dead.': 'Öldüğümde utanç hissetmiyorum.',
    'In Russia it is no shame to try and fail.': 'Rusya\'da çalışmak ve başarısız olmak utanç verici değil.',
    'I was under an impression of the contrary.': "Bunun tersi olduğuna inanıyordum.",
    '{upset1}I can push this hand no further.': '{upset1>Bu eli daha sonra zorlayamam.',
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH17.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 17: %d cumleye ceviri uygulandi." % applied)
