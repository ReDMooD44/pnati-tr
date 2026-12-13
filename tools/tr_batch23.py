# -*- coding: utf-8 -*-
"""Parti 23: Heavy daha fazla konusma, cesaret, onur, all-in, fold, check, call, bet."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH23 = {
    '{intimidating1}You are like dumb, dumb like engineer trying to kill man with wrench.  {pleased1}You must fight with WEAPONS.': '{intimidating1>Aptal gibi, montla adam öldürmeye çalışan bir mühendis gibi.  {pleased1>SİLAHLARLA mücadele etmelisin.',
    '{confused1}Where did you learn this game?': '{confused1>Bu oyunu nerede öğrendin?',
    'Giant man not get pushed around.': 'Dev adam etrafında itilmez.',
    'Have no fear! You are killer!': 'Korkma! Sen katilsin!',
    '{angry1}Must find STRENGTH to call!': '{angry1>Güç bulmalı eşlemek için!',
    '{thinking1}It is not always so easy to be courageous without holding giant weapon,{stumped1} but you must try.': '{thinking1>Dev bir silah tutmadan cesur olmaya çalışmak her zaman kolay değil,{stumped1> ama denemelisin.',
    "I promise, {angry1}if you fight me, it will not last long.  {intimidating1}I kill quick.  {stumped1}But not cleanly.  {upset1}I'm sorry.": "Vaat ediyorum, {angry1>benceyle dövüşürsen uzun sürmez.  {intimidating1>Çabuk öldürürüm.  {stumped1>Ama temiz değil.  {upset1>Üzgünüm.",
    'Time to show your honor.  {thinking1}Can you beat me?': 'Onun gösterme zamanı.  {thinking1>Beni yene bilir misin?',
    '{shocked1}YOU would fight me?  {thinking1}It is not advisable.': '{shocked1>SEN benceyle dövüşür misin?  {thinking1>Tavsiye edilmez.',
    "{intimidating1}It won't KILL you to call.  Hehehe...": "{intimidating1>Eşlemek seni ÖLDÜRMEZ.  Hehehe...",
    '{Sad1}[Big yawn] Ohhh... you take so much time. {thinking1}I will take a quick disco nap and wake ready for blood.': '{sad1>[Büyük esneklik] Ohh... çok süre alıyorsun.  {thinking1>Hızlı bir disco kısası alıp kan hazırken uyanacağım.',
    '{furious1}[Yells] GOOOOO!': '{furious1>[Çığlık] Gİİİİİ!',
    '{confused1}Not even I take this long to run to point!': '{confused1>Bence bile bu kadar sürmez noktaya koşmak için!',
    'Sometimes you must wait in cold anticipation for your enemy.': 'Bazen soğuk beklemede düşmanını beklemelisin.',
    "Plus it gives you a wonderful opportunity to bad-mouth them while they're not listening!": "Ayrıca onlar duymadığında küfredebileceğin harika bir fırsat verir!",
    'And sometimes YOU must wait in line for bread and bluejeans.': 'Ve bazen SEN ekmek ve mavi pantolon için sıraya beklemelisin.',
    '[To Heavy] You know you could just go grab a bite to eat; instead of hatching an elaborate ploy to murder our slow friend over here.': '[Heavy\'ye] Sadece bir şeyler yeme çıkabilirsin; yavaş arkadaşımızı burada öldürmek için kapsamlı bir plan geliştirmek yerine.',
    '{confused1}You are like sleeping soldier {angry1}who just stands at base instead of running to point!': '{confused1>Uyanık bir asker gibi {angry1>nöte koşmak yerine tabanında duran!',
    '{angry1}It is your turn.  We wait.': '{angry1>Sıra sende.  Bekliyoruz.',
    'This is the last of it.': 'Sonuncusu bu.',
    '{angry1}I make final stand!': '{angry1>Son direnişimi yapıyorum!',
    'I go all in with honor!': 'Onurla hepsi buraya gidiyorum!',
    '{thinking1}Do not let last of chips fool you, tiny baby.  {intimidating1}I am still killer.': '{thinking1>Son fişleri sana aldatma, küçük bebek.  {intimidating1>Hala katilsin.',
    '{stumped1}I like this hand.  {happy1}I am all in.': '{stumped1>Bu eli seviyorum.  {havy1>Hepsi buraya.',
    'I say, make that 1000.': "Dedim, bunu 1000 yap.",
    'This is worth 500 dollars.': 'Bu 500 dolarlık.',
    'THIS [new gun] is at risk as well.': 'BU [yeni silah] da risk altında.',
    '{ecstatic1}Hahaha, let’s make this hand have more interest!': '{ecstatic1>Hahaha, bu eli daha ilginç hale getirelim!',
    'I bet this TOO.': 'Bunu da bahsediyorum.',
    'I bet THIS.': 'Bunu bahsediyorum.',
    '[Quick and quiet] Fold.': '[Hızlı ve sessiz] Pas.',
    '[Quick and quiet] I fold.': '[Hızlı ve sessiz] Pas geçiyorum.',
    '[Quick and quiet] Check.': '[Hızlı ve sessiz] Geç.',
    '[Quick and quiet] I check.': '[Hızlı ve sessiz] Geçiyorum.',
    '[Quicker, Quieter] Call.': '[Daha hızlı, daha sessiz] Eşle.',
    '[Quicker, Quieter] I call.': '[Daha hızlı, daha sessiz] Eşliyorum.',
    '[Quick, quiet] Bet.': '[Hızlı, sessiz] Bahis.',
    '[Quick, quiet] I bet.': '[Hızlı, sessiz] Bahis yapıyorum.',
    'I feel confident having put NEW WEAPON on the line.': 'YENİ SILAHI riskine attıktan sonra kendimi güvende hissediyorum.',
    '{happy1}I am all in!': '{havy1>Hepsi buradayım!',
    '{ecstatic1}Hahaha, I will put this in my box of things collected from bodies of my enemies.': '{ecstatic1>Hahaha, bunu düşmanların bodrulardan toplayadığım şeyler kutusuna koyacağım.',
    'Anyway,': 'Neyse,',
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH23.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 23: %d cumleye ceviri uygulandi." % applied)
