# -*- coding: utf-8 -*-
"""Parti 29: Masa kurallari, buy-in, devam, The Inventory kurucu, fold, check."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH29 = [
    ('Is classic.', 'Klasik.'),
    ('Hey, Heavy Weapons Guy. I just finished this Russian fantasy novel called The Dirge of the Moskva.  Ever read it?',
     'Hey, Heavy Weapons Guy. Sadece bitirdim Rus fantasy romanı olan The Dirge of the Moskva\'yı.  Okudun mu?'),
    ("Oh.  Well what's your favorite book?", "Oh. Peki en sevdiğin kitap ne?"),
    ('Ah, War and Peace.  Tolstoy. Nice.', 'Ah, Savaş ve Barış.  Tolstoy. İyi.'),
    ('Sun Tszu?', 'Sun Tszu?'),
    ('{sad1}I am defeated. {upset1}This reminds me of famous song from motherland.  {sad1}"You must know when to hold onto your cards.  {upset1}And you must know when',
     '{sad1>Yenildim. {upset1>Bu bana anneme ait ünlü bir şarkıyı hatırlatıyor.  {sad1>"Kartlarını ne zaman tutacağını bilmelisin.  {upset1>Ve ne zaman'),
    ("{frustrated1}Sometimes, in order to deal with an aggressive man, one must respond with {pissed1}unspeakable aggression.  {default1}In this instance, I actually ",
     "{frustrated1>Bazen, saldırgan bir adamla başa çıkmak için {pissed1>söylenemez saldırıyla yanıt vermelisin.  {default1>Bu durumda, aslında "),
    ("[Remember that part of him IS actually made of money] {confused1}Actually, my small intestine {happy1}IS clogged with a roll of Sacajawea dollars I wanted to sm",
     "[Onun bir kısmının aslında para olduğuna hatırla] {confused1>Aslında, ince bağırságım {havy1>Sacajawea dolarlarından bir ruloyla tıkanıyor, onu satmak istiyordum"),
    ("{embarassed1}Well this is embarassing.  I generally walk around with large bricks of money {sarcastic1}with which to buy into back-room card games, but I'm a li",
     "{embarassed1>Peki bu端 yarmayan. Genelde büyük para tuğlalarıyla dolaşırım {sarcastic1>arka oda kart oyununa girmek için, ama bir..."),
    ("{cocky}Very well.  In concordance with the house rules of the Inventory,{happy} set forth by Mr. Kent upon the club's founding, {cocky}any congregation of five ",
     "{cocky>Çok iyi. Inventory'ın ev kurallarıyla paralel olarak,{havy1> Mr. Kent tarafından kulübün kuruluşunda belirlenen, {cocky>beş kişinin bir araya gelmesi..."),
    ("[doesnt have 10 thousand dollars to buy into the tourney] Oh... {annoyed1}uh... I couldn't fit my briefcase full of cash in these pants, on account of {Default1",
     "[Turuvaya buy-in yapmak için on bin dolara sahip değilim] Oh... {annoyed1>uh... Nakit para dolu briefcase'ını bu pantolona sığdıramadım, nedeniyle {Default1"),
    ("{happy1}[is putting glasses down as his buy in] But I do have these cool-cool-fady-shady Dangeresque glasses.  {default1}They're worth like five ten thousand do",
     "{havy1>[Buy in olarak gözlükleri koyuyor] Ama bende cool-cool-fady-shady Dangeresque gözlüklerim var.  {default1>Onların değeri gibi beş on bin dolar var."),
    ('Congratulations, you are truly a world class cardsman with an icy cold stare!',
     'Tebrikler, gerçekten dünya sınıfında bir kart oyuncususun ve buz gibi soğuk bir bakışın var!'),
    ('You have managed to best each of your opponents.  This is--',
     'Her bir rakibini yendin. Bu--'),
    ('Oh no.', 'Hayır olsun.'),
    ('Back, stand back!', 'Geri, geri durun!'),
    ('Excuse me!', 'Affedersiniz!'),
    ('It appears there has been a murrrder!', 'Bir cinayet olduğunu görüyor gibi görünüyor!'),
    ('Just goes to show that ANYTHING can happen... at the INVENTORY!', 'Öyleyse her şeyin OLABİLECEĞİNI gösteriyor... INVENTORY\'DA!'),
    ("Uh, you know there's an actual dead guy here?", "Üş, burada gerçekten bir ölü var biliyor musun?"),
    ('{surprised}Oh, {happy}hello there!  {sarcastic}Another enthusiast, I presume?',
     '{surprised>Oh, {havy1>merhaba buradaki!  {sarcastic>Başka bir meraklısınız, sanırım?'),
    ('{cocky}How good it is to see a fresh face {happy}here at The Inventory!',
     '{cocky>The Inventory\'de taze bir yüz görmek ne kadar iyi!'),
    ("I imagine you're here for the card game with the fellows downstairs?",
     "Aşağıda bulunanlar ile kart oyunu için buradasın, sanırım?"),
    ('{sarcastic}Let me lead you down there.', '{sarcastic>Sizi aşağıya götüreyeyim.'),
    ("A first timer, hmm? {cocky}I'm a bit more familiar with the...benefactions of the club.",
     "İlk kez, hmm? {cocky>Kulübün ...yararlarıyla biraz daha yakından tanışıyorum."),
    ('{sarcastic}That key in your pocket is a real egg in one\'s beer, friend!',
     '{sarcastic>Cebindeki anahtar gerçekten bir yumurta bir cerve bir, arkadaş!'),
    ('{happy}The club was founded in 1919 in response to an early draft of the 18th Amendment.',
     '{havy1>Kulüp 18. Değişikliğin erken taslağına yanıt olarak 1919\'de kuruldu.'),
    ('Through...{concerned}back channels, it was learned that this {stern}vile piece of legislation would not only outlaw libations, but games and amusements that cou',
     'Yoluyla...{concerned>arka kanallar, bu {stern>kötü parça Yasası içkiyi yanı sıra oyunları ve eğlenceleri de yasaklayacağını öğrenildi ki...'),
    ('{sarcastic}Nevertheless, this club has been here in secret ever since, just in case {stern}those "in charge," get another bee in their bonnet.',
     '{sarcastic>Buna karşın, bu kulüp o zamandan beri gizlice burada, sadece {stern>sorumluların tekrar bir arıya kaçması durumunda.'),
    ('{happy}So, welcome, {sarcastic}and enjoy yourself.', '{havy1>Evet, hoş geldin, {sarcastic>ve keyfini çıkar.'),
    ('Ah, your table!', 'Ah, masan!'),
    ('{sarcastic}Here is your game.', '{sarcastic>İşte oyunun.'),
    ('{worried1}The die has been cast.', '{worried1>Zar atılmış.'),
    ('{concerned} Not to be confused with Bahamian Stud or Albequrque High-Low.',
     '{concerned>Bahamian Stud veya Albequrque High-Low ile karıştırılmaması gerekiyor.'),
    ("I'm gonna fold.", 'Pas geçeceğim.'),
    ("[Thoughtful] I... fold.", '[Düşünceli] Ben... Pas.'),
    ("{sarcastic1}I don't think so.", "{sarcastic1>Sanmıyorum."),
    ("{happy1}Ok,{aloof1} I fold.", "{havy1>Tamam,{aloof1>Pas geçiyorum."),
    ("{aloof1}Yeah, fold.", "{aloof1>Evet, pas."),
    ("{happy1}I'm folding!", "{havy1>Pas geçiyorum!"),
    ("Ok, I check.", "Tamam, geçiyorum."),
    ("I am not betting. But I do not quit.", "Bahis yapmıyorum. Ama çıkıyorum değilim."),
    ("{confused1}All right, {happy1}I check.", "{confused1>Tamam, {havy1>geçiyorum."),
    ("I'm gonna check.", "Geçeceğim."),
    ("{aloof1}I'll check that.", "{aloof1>Onu geçerim."),
    ("Checking.", "Geçiyorum."),
]

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH29:
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 29: %d cumleye ceviri uygulandi." % applied)
