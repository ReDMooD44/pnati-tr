# -*- coding: utf-8 -*-
"""Parti 20: Heavy daha fazla konusma, Rusca ifadeler, sandvich."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH20 = {
    'I am bet!': 'Ben bahis!',
    'Yes, I bet.': 'Evet, bahis.',
    'Why not? {intimidating1}Sometimes Giant Man sneaky like dirty spy.': 'Neden olmasın? {intimidating1>Bazen Dev Adam kirli casus gibi gizli davranır.',
    '[Thoughtful] This is good idea.': '[Düşünceli] Bu iyi bir fikir.',
    'All of my chips! {angry1}They are coming for you!!!': 'Tüm fişlerim! {angry1>Onlar senin için geliyorlar!!!',
    'Ok...': 'Tamam...',
    'Interesting...': 'İlginç...',
    'Why play baby diaper cards?': 'Neden bebek bez kartları oynuyorsun?',
    'Ooooh.  This is good idea.  Crush little man like bug!': 'Ooh... Bu iyi bir fikir.  Küçük adamı böylecek gibi ez!',
    'You are disgrace to self with cards like this!': 'Böyle kartlarla kendine şerefsizlik ettin!',
    'Do svidaniya!': 'Görüşürüz!',
    '[Sarcastic] No shame in fold.  Hehe...': '[Alaylı] Pas geçmek utanç verici değil.  Hehe...',
    'Is this how cowards play? [Sympathetic] Is ok.': 'Kavgacılar bu mu oynar? [Samimiyetle] Tamamdır.',
    'In motherland, we quit when we are dead!': 'Vatanımda ölürsek çıkıyoruz!',
    'Check? This is ok.': 'Geç? Bu tamam.',
    'I check once. It not so much fun.': 'Bir kez geçiyorum. Çok eğlenceli değil.',
    '[Singing] Check check check..on my sandvich.': '[Şarkı] Geç geç geç... sandviçim üzerinde.',
    'Is GOOD check.': 'İYİ geç.',
    'Ya v osádke! [shocked: "i am in the sediment"]': 'Ya v osádke! [şok: "çöküntüsün"]',
    'OH!': 'OH!',
    'Whoa!': 'Vay!',
    'THIS IS BIG BET!': 'BU BÜYÜK BAHİŞ!',
    'You are no baby!': 'Sen bebek değilsin!',
    'You raise own bet? [Mad] Why do you do this?': 'Kendi bahşini yükseltir misin? [Kızgın] Neden bu yapıyorsun?',
    'Haha, that is play of killer.': 'Haha, bu katilin oynuyışı.',
    'So...much...money! Haha...': 'Çok...para... Haha...',
    'Pot is friend! Big  friend!': 'Pot arkadaş! Büyük arkadaş!',
    'You have these big man cards?': 'Bunları büyük adam kartlarına sahipsin?',
    '[Mad] Who gives you these cards?!': '[Kızgın] Kim sana bu kartları veriyor?!',
    'You are credit to your team!': 'Ekinci ekiine bir kredi!',
    'Xopowo! [Horrosho!]': 'Khorosho! [İyi!]',
    'How can little baby play giant man cards?': 'Küçük bebek nasıl dev adam kartları oynayabilir?',
    'Hahaha! You are real killer! You can fight with me, now!': 'Hahaha! Gerçek katilsin! Artık benle dövüşebilirsin!',
    'You are strong like Heavy and sneaky like dirty Spy! I commend you!': 'Heavy gibi güçlü ve kirli Spy gibi gizlisin! Seni övüyorum!',
    "[Chuckles] I underestimate you.  You outsmart me but I don't want to kill you because of this.  You are good player.": "[Çıngıraklı] Seni altılarmışım.  Beni akılladın ama bunun için seni öldürmek istemiyorum.  İyi bir oyuncusun.",
    '{thinking1}[Thinking] Hmm...': '{thinking1>[Düşünüyor] Hmm...',
    '{stumped1}[Thinking] I do not know...': '{stumped1>[Düşünüyor] Bilmiyorum...',
    '{stumped1}[Thinking] Well...': '{stumped1>[Düşünüyor] Peki...',
    '{thinking1}[Thinking] Ehh...': '{thinking1>[Düşünüyor] Ehh...',
    '{thinking1}Hmm... {Stumped1}Let me think.': '{thinking1>Hmm... {stumped1>Düşünelim.',
    "Don't crush your grape, Comrade Genius.": "Üzümü ezme, Komple Genius.",
    '{thinking1}Hmm... {stumped1}must think about this.': '{thinking1>Hmm... {stumped1>bunu düşünmem lazım.',
    "Hey, Mr. Weapons Guy, I didn't take you  for the thinking type.": "Hey, Efendi Silahlar Guy, seni düşünen tip olarak görmedim.",
    '{confused1}[Defensive] I think very much.': '{confused1>[Savunma] Çok düşünüyorum.',
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH20.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 20: %d cumleye ceviri uygulandi." % applied)
