# -*- coding: utf-8 -*-
"""Parti 19: Heavy all-in, raise ve bahis dialoglari devam."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH19 = {
    '{happy1}A tiny bet the size of the tiny heavy.': '{havy1>Küçük Heavy boyutunda küçük bir bahis.',
    'What are you talking about, man?': 'Neden konuşuyorsun, kardeş?',
    '{happy1}Oh, tiny heavy, you are so funny.': '{havy1>Oh, küçük Heavy, çok eğlencelisin.',
    'I bet a little.': 'Biraz bahis.',
    'It is time to push little men around.': 'Küçük adamları itmeye başlama zamanı geldi.',
    "{intimidating1}Don't be afraid, tiny men!  It is just a small wager.": "{intimidating1>Korkmayın, küçük adamlar! Sadece küçük bir bahis.",
    'It is time to bet, I think.': 'Bahis yapma zamanı geldi, sanırım.',
    '{happy1}Hohoho! We separate tiny men from not tiny men!': '{havy1>Hohoho! Küçük adamları büyük olmayanlardan ayırıyoruz!',
    '{happy1}These chips are credit to Heavy Weapons cards!': '{havy1>Bu fişler Heavy Weapons kartlarına kredi!',
    '{intimidating1}Which of you cowards will match this bet?': '{intimidating1>Sizinlerden hangi kavgacı bu bahşi eşleyecek?',
    '{angry1}These chips want BLOOD! {intimidating1}Who will give it to them?': '{angry1>Bu fişler KAN istiyor! {intimidating1>Kimi onlara verecek?',
    '{happy1}You are going to need {ecstatic1}much bigger bet, I think.': '{havy1>Çok daha büyük bir bahse ihtiyacın olacak, sanırım{ecstatic1}.',
    'HAHAHA, TINY MAN THINKS HE CAN WIN!': 'HAHAHA, KÜÇÜK ADAM KAZANACAĞINI DÜŞÜNYOR!',
    'Oh. You still want to play?': 'Oh. Henüz oynamak ister misin?',
    '{intimidating1}Bet is as dangerous as Heavy Weapons Guy!': '{intimidating1>Bahis Heavy Weapons Guy kadar tehlikeli!',
    'I am raising.': 'Yükseltiyorum.',
    'Yes, I raise.': 'Evet, yükseliyorum.',
    'All right, I raise.': 'Tamam, yükseliyorum.',
    'We raise!': 'Biz yükseliyoruz!',
    "{intimidating1}Let's make game little more interesting.": "{intimidating1>Oyunu biraz daha eğlenceli hale getirelim.",
    '{stumped1}Do you hear it? {intimidating1}Sasha is getting warm.': '{stumped1>Bunu duyor musun? {intimidating1>Sasha ısınmaya başlıyor.',
    "{upset1}This isn't enough to frighten baby,{intimidating1} is it?": "{upset1>Bunu bebeği korkutmaya yeterli değil,{intimidating1>, değil mi?",
    '{thinking1}You match tiny raise, tiny man?': '{thinking1>Küçük yüksekliği eşliyor musun, küçük adam?',
    '{happy1}I raise like flag of motherland over bloody battlefield.': '{havy1>Ana düşeine kanlı savaş sahasında bayrak gibi yükseliyorum.',
    'I raise! {upset1}Can tiny baby arms {intimidating1}lift this many chips?': 'Yükseliyorum! {upset1>Küçük bebek kolları bu kadar fişi kaldırabilir mi{intimidating1}?',
    '{intimidating1}I can fire Sasha for twelve seconds with bet!': '{intimidating1>Sasha\'yı bir bahışla on iki saniye ateşleyebilirim!',
    '{ecstatic1}HOHOHO! Big man raise! You have to do more than that.': '{ecstatic1>HOHOHO! Büyük adam yükselt! Bundan daha fazlasını yapmalısın.',
    '{happy1}I am coming for you! {ecstatic1}Raise more!': '{havy1>Senin için geliyorum! {ecstatic1>Daha yüksek yükselt!',
    'Do not have fear, {intimidating1}I just make pot even bigger.': 'Korkma, {intimidating1>sadece potu daha büyük yapıyorum.',
    '{happy1}I like you! You try to scare me! {ecstatic1}Hahaha, leetle baby act big and tough!': '{havy1>Seni seviyorum! Benden korkmaya çalışıyorsun! {ecstatic1>Hahaha, küçük bebek büyüklüklü ve kurnaz davranıyor!',
    'I am all in.': 'Hepsi buraya.',
    '{angry1}I bet all of it.': '{angry1>Hepsini bahis.',
    '{pleased1}Heavy goes all in.': '{pleased1>Heavy hepsi buraya.',
    'I bet all chips.': 'Tüm fişleri bahis.',
    '{thinking1}Yes, I am all in.': '{thinking1>Evet, hepsi buradayım.',
    '{angry1}I go all in.': '{angry1>Hepsi buraya gidiyorum.',
    '{intimidating1}[Big] Time to fight like BIG man!  All in!': '{intimidating1>[Büyük] BİRİNİK gibi dövüşme zamanı!  Hepsi buraya!',
    '{confused1}What was that tiny chips? {shocked1}You ALL want to fight with me?! {intimidating1}This is best idea!': '{confused1>O küçük fişler neydi? {shocked1>Tümünüz BENIMLE dövüşmek ister misiniz?! {intimidating1>Bu en iyi fikir!',
    'This is good soldier...this one is good doctor... you are demoltions man...': 'Bu iyi asker... bu iyi doktor... sen patlama adamısın...',
    '[Wistful] They all fight like good friends.': '[Hüzünlü] Hepsi iyi arkadaşlar gibi mücadele ediyor.',
    'How about I just sit on your head and shoot guys?': 'Sadece kafana oturup adamları vurayım mı?',
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH19.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 19: %d cumleye ceviri uygulandi." % applied)
