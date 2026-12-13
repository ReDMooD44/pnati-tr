# -*- coding: utf-8 -*-
"""Parti 30: The Inventory kurucu, fold, check, call, bet, raise, all-in."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH30 = [
    ("{cocky}Very well.  In concordance with the house rules of the Inventory,{happy} set forth by Mr. Kent upon the club's founding, {cocky}any congregation of five ",
     "{cocky>Çok iyi. Inventory'ın ev kurallarıyla paralel olarak,{havy1> Mr. Kent tarafından kulübün kuruluşunda belirlenen, {cocky>beş kişinin bir araya gelmesi..."),
    ("[doesnt have 10 thousand dollars to buy into the tourney] Oh... {annoyed1}uh... I couldn't fit my briefcase full of cash in these pants, on account of {Default1",
     "[Turuvaya buy-in yapmak için on bin dolara sahip değilim] Oh... {annoyed1>uh... Nakit para dolu briefcase'ını bu pantolona sığdıramadım, nedeniyle {Default1"),
    ("{happy1}[is putting glasses down as his buy in] But I do have these cool-cool-fady-shady Dangeresque glasses.  {default1}They're worth like five ten thousand do",
     "{havy1>[Buy in olarak gözlükleri koyuyor] Ama bende cool-cool-fady-shady Dangeresque gözlüklerim var.  {default1>Onların değeri gibi beş on bin dolar var."),
    ('Through...{concerned}back channels, it was learned that this {stern}vile piece of legislation would not only outlaw libations, but games and amusements that cou',
     'Yoluyla...{concerned>arka kanallar, bu {stern>kötü parça Yasası içkiyi yanı sıra oyunları ve eğlenceleri de yasaklayacağını öğrenildi ki...'),
    ('{worried1}Oooh, check.', '{worried1>Uuuh, geç.'),
    ('Ok.  I call.', 'Tamam.  Eşliyorum.'),
    ("I'm gonna call.", 'Eşleyeceğim.'),
    ("{happy1}Ok, I call.", "{havy1>Tamam, eşliyorum."),
    ("I'll call.", 'Eşleyeceğim.'),
    ("I'll call that.", 'Bunu eşleyeceğim.'),
    ('Ohhh, I bet.', 'Ooh, bahis.'),
    ('I bet!', 'Bahis!'),
    ("{sarcastic1}Oh, I bet.", "{sarcastic1>Oh, bahis."),
    ("I'm gonna bet!", 'Bahsediyorum!'),
    ('Ok, I bet.', 'Tamam, bahis.'),
    ('Raising!', 'Yükseliyorum!'),
    ('Oh, I raise.', 'Oh, yükseliyorum.'),
    ("I'm all in.", 'Hepsi buradayım.'),
    ('I bet all of it.', 'Tümünü bahsediyorum.'),
    ('Yes, I am all in.', 'Evet, hepsi buradayım.'),
    ('Heavy goes all in.', 'Heavy hepsi buraya gidiyor.'),
    ('I go all in.', 'Hepsi buraya gidiyorum.'),
    ("{happy1}All in.", "{havy1>Hepsi buraya."),
    ("{happy1}I'm betting it all.", "{havy1>Tümünü bahsediyorum."),
    ("{sarcastic1}Okie dokie smokey, I'm all in.", "{sarcastic1>Tamam tamam, hepsi buraya."),
    ("{aloof1}Time to go all in.", "{aloof1>Hepsi buraya zamanı."),
    ("{devilish1}I'm doing it. All in!", "{devilish1>Bunu yapıyorum. Hepsi buraya!"),
    ("{devilish1}Watch out, I'm all in!", "{devilish1>Dikkat et, hepsi buraya!"),
    ("{sarcastic1}[Sassy]  I'm alllllllllll in. {happy1} I'm also all lagomorph.  {incredulous1}Mostly.",
     "{sarcastic1}[Sıcak]  Tümünü koyuyorum. {havy1> Ben de tüm lagomorfum.  {incredulous1>Çoğunlukla."),
    ('Max:', 'Max:'),
    ('{Stern1}Yuck!', '{Stern1>Iğrenç!'),
    ("{devilish1}Since I can't choose between all the horrific things I want to do to these cards, {happy1}I suppose I'll just fold.",
     "{devilish1>Bu kartlara yapmak istediğim tüm korkunç şeyler arasından seçemediğim için, {havy1>sadece pas geçeceğimi sanıyorum."),
    ('{stern1}At least real garbage has the potential to contain corndog scraps or incriminating DNA. {happy1}Sometimes a combination of both!',
     '{stern1>En azından gerçek çöp mısır köpeği atıkları veya cezalandırıcı DNA içerebilen potansiyele sahip. {havy1>Bazen birleşim!'),
    ("Maybe I'll just shoot these cards.", 'Belki bu kartları ateş edeceğim.'),
    ("Didn't they make you check your gun at the door?", 'Kapıda silahını teslim etmedi mi seni?'),
    ("My gun's impossible to find and I'm an over-enthusiastic frisk-ee.",
     'Silahımı bulmak imkansız ve aşırı heycanlı bir arama-yapanıyım.'),
    ('{stern1}Phhhhhbt. [Makes a raspberry/fart noise]', '{stern1>Phhhhhbt. [Pırtlama/peştilme sesi çıkarıyor]'),
    ("{sarcastic1}There's something about the rotting, acrid smell of bad hole cards that makes me want to bet huge.  {aloof1}But I'll fold.",
     "{sarcastic1>Kötü kapalı kartların çürümüş, acı koku duymak beni büyük bahse götürüyor.  {aloof1}Ama pas geçeceğim."),
    ('Flint Paper once told me, and I quote, {sarcastic1}"bad cards are no reason to get beaten up by a bunch\'a humps."',
     'Flint Paper bana şöyle dedi, ve alıntılıyorum, {sarcastic1>"Kötü kartlar bir araya humps tarafından dövülme sebebi değil."'),
    ("{devilish1}I raise! I raise it all! {worried1}No wait, this is a gruesome hand. {happy1}I fold.",
     "{devilish1>Yükseliyorum! Tümünü yükseliyorum! {worried1>Hayır bekle, bu bir korkunç el. {havy1>Pas geçiyorum."),
    ("{Stern1}What a depressing run of bad cards.  It's enough to make me gorge myself on pub cheese or commit a federal offense.",
     "{Stern1>Ne kıskıvrık kötü kart serisi. Bana pub peyniri tüketmeye veya federal suç işlemeye yeterli."),
    ("I'd be bored to tears from getting unplayble hands {sarcastic1}if I didn't blackout every couple of minutes and forget why I was here.",
     'Oynanamayan kartlarla yaşanmazdan zehirlenirdim {sarcastic1>eğer her iki dakikada bir beyazlaşıp burada olduğumu unutmasaydım."),
]

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH30:
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 30: %d cumleye ceviri uygulandi." % applied)
