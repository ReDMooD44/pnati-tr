# -*- coding: utf-8 -*-
"""Parti 3: Daha fazla dialog (Heavy, Tycho, Max, Strongbad vb.)."""
BATCH3 = {
    "{devilish1}Destroying wave after wave of the undead.": "{devilish1>Ölüleri dal dal yok ediyorum.",
    "{psycho1}Word UP. How do you roll?": "{psycho1>Kelime YUKARI. Nasıl oynuyorsun?",
    "{aloof1}With my trusty side-arm, of course.": "{aloof1>Tabii ki güvenli yan silahımla.",
    "{psycho1}I'm more of an auto-shotgun guy.": "{psycho1>Ben daha çok otomatik av tüfeki tipiyim.",
    "{incredulous1}Oooh.": "{incredulous1>Uuuh.",
    "{thinking1}[To Player] This is good weapon, no?": "{thinking1>[Oyuncuya] Bu iyi silah, değil mi?",
    "Sam and I had to limit ourselves to pistols when our cleaning bills started going {happy1}through the roof.": "Sam ve ben tüfeklere sınırladık çünkü temizleme faturalarımız {happy1>çatıya çıkmaya başladığında.",
    "{sarcastic1}Tell me about it.  It's like, {mocking1}Ichor?  Oxyclean ain't cutting it.": "{sarcastic1>Bana anlat. Gibi, {mocking1>Ichor? Oxyclean işe yaramıyor.",
    "{aloof1}This pelt is dry clean only.": "{aloof1>BuDeri sadece kuru temizlenebilir.",
    "{confused1}[Observing, casual] You have hands like young girl.": "{confused1>[Gözlemleme, samimi] Eller genç kızınkiler gibi.",
    "I got a regimen, yo.  {psycho1}I keep them ****s MOIST.": "Bir düzenim var, ya.  {psycho1>Bunları ****s NEMli tutuyorum.",
    "{confused1}So you are more of sneaky, stabbing type.": "{confused1>Yani daha çok susturucu, bıçaklayıcı tip misin.",
    "In an extreme circumstance maybe; {sarcastic1}or if someone is being a huge ***hole.": "Aşırı bir durumda belki; {sarcastic1>veya biri büyük bir **** deliğindeyse.",
    "{angry1}I keep my eyes on you.": "{angry1>Gözlerimin altında tutuyorum seni.",
    "{embarassed1}No, no.  I wasn't implying...": "{embarassed1>Hayır, hayır. Kastım buydu...",
    "[Gives murderous stare]": "[Öldürücü bir bakış atıyor]",
    "{dejected1}****.": "{dejected1>****.",
    "{confused1}You wear BLU sweater.": "{confused1>BLU süter giydin.",
    "Yep, pretty much all the time.  {sarcastic1}And I mean ALL the time.": "Evet, neredeyse her zaman.  {sarcastic1>Ve kastediyorum TAMAM HER ZAMAN.",
    "Ask the wife.": "Eşine sor.",
    "{angry1}What ARE you?": "{angry1>Sen NESIN?",
    "Haven't we been over this?  {sarcastic1}I know your head is the size of a grapefruit, but come on.": "Bunu aşamadık mı?  {sarcastic1>Kafanın.greyfurt büyüklüğünde olduğunu biliyorum, ama haydi.",
    "{confused1}You are not scout. {thinking1}Maybe very tricky BLU spy. {Stumped1} Maybe... new class?": "{confused1>Sen scout değilsin. {thinking1>Belki çok tricky BLU casus. {Stumped1> Belki... yeni sınıf?",
    "{psycho1}Yes, I'm a new class.  I have a technical prowess beyond your wildest imagination.": "{psycho1>Evet, ben yeni bir sınıf.  Hayallerinin ötesinde teknik beceriye sahibim.",
    "{shocked1}This is true?": "{shocked1>Bu doğru?",
    "{psycho1}I can use a keyboard to sabotage your team, steal your intelligence and mail order your sister to my goddamn doorstep": "{psycho1>Klavye kullanarak ekibini sabote edebilir, zekanı çalabilir ve kızını mağaza yoluyla afet kapıma sipariş edebilirim",
    "Tycho, {confused1}this sweater is special equipment?": "Tycho, {confused1>bu süter özel ekipman mı?",
    "No, it's standard issue.  Since 1998.": "Hayır, standart donanım.  1998'den beri.",
    "{confused1}You have no class-specific headgear?": "{confused1>Sınıf özel başlığın yok mu?",
    "{sarcastic1}I've got a motorcycle helmet that gives me 100% defense against flesh-searing UV rays.": "{sarcastic1>100% et çarası UV ışınlarına karşı savunan bir motorsiklet kaskım var.",
}

import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH3.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 3: %d cumleye ceviri uygulandi." % applied)
