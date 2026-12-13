# -*- coding: utf-8 -*-
"""Parti 28: Heavy, masa kurallari, buy-in, elim, taman, bandolar, purchase."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH28 = [
    ('{thinking1}Heavy Weapons Guy is taught to kill one at a time.  Too many men in this hand.',
     '{thinking1>Heavy Weapons Guy tek tek öldürülmeye eğitildi. Bu elde çok fazla adam var.'),
    ('{thinking1}I leave you men to fight with yourselves.', '{thinking1>Sizi erkekleri kendinizle dövüşmek için bırakıyorum.'),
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
    ('{sarcastic}That sounded like ten thousand dollars landing on the table, to the note.',
     '{sarcastic>Masanın üzerine on bin dolar inmesi gibi bir şey oldu, notla birlikte.'),
    ("{enthused}Perhaps our newcomer would like to set the stakes for tonight's game?",
     "{enthused>Belki yeni gelen bugün geceki bahisleri belirlemek ister?"),
    ("Oh, just because you're the manager, you get to make the rules?",
     "Oh, sadece müdür olduğun için kuralları sen mi yapıyorsun?"),
    ('{happy}That will be ten thousand. {sarcastic}I hope each of you brought your billfolds.',
     '{havy1>Bu on bin olacak. {sarcastic>Her biriniz cüzdanlarını getirdiğinizi umuyorum.'),
    ('{cocky}I just see to it that everybody has a good time.', '{cocky>Sadece herkesin iyi bir zamanda geçirdiğinden emin oluyorum.'),
    ("{happy}Tonight's stakes will be ten thousand dollars.", "{havy1>Bugün geceki bahisler on bin dolar olacak."),
    ('{sarcastic}Manager? Ha, no, I am not under the employ of The Inventory.',
     '{sarcastic>Müdür? Hayır, Inventory tarafından işe alınmamışım.'),
    ("{happy}Tonight's buy in {sarcastic}is ten thousand dollars.", "{havy1>Bugün geceki buy-in {sarcastic>on bin dolar."),
    ("{enthused}The game will be No Limit Texas Hold 'Em.", "{enthused>Oyun No Limit Texas Hold 'Em olacak."),
    ('{happy}I will periodically raise the blinds.', '{havy1>Periyodik olarak körleri yükselteceğim.'),
    ('{cocky}May the best player win!', '{cocky>En iyi oyuncu kazansın!'),
    ('{upset1}I am sorry.  I do not have this money.', '{upset1>Üzgünüm. Bu paraya sahip değilim.'),
    ('I did.  But Sasha has been very good lately.  {pleased1}And I wanted to get her gifts.',
     'Olmüştüm.  Ama Sasha son zamanlar çok iyiydi.  {pleased1>Ve ona hediye almak istedim.'),
    ('{sad1}The money is gone.  {upset1}I have no choice...', '{sad1>Para gitmiş.  {upset1>Seçimim yok...'),
    ('You gotta play!', 'Oynamalısın!'),
    ('I have no choice {pleased1}but to buy in with Sasha, {intimidating1}so I can keep honor.',
     'Seçimim yok {pleased1>ama Sasha ile buy-in yapmak dışında, {intimidating1>onurumu koruyabilmek için.'),
    ('I hope this is alright.', 'Bunun iyi olduğunu umuyorum.'),
    ('{sarcastic}Ha, I see no problem with it!', '{sarcastic>Ha, bununla bir problem görmüyorum!'),
    ("[doesnt have 10 thousand dollars to buy into the tourney] Oh... {annoyed1}uh... I couldn't fit my briefcase full of cash in these pants, on account of {Default1",
     "[Turuvaya buy-in yapmak için on bin dolara sahip değilim] Oh... {annoyed1>uh... Nakit para dolu briefcase'ını bu pantolona sığdıramadım, nedeniyle {Default1"),
    ("{happy1}[is putting glasses down as his buy in] But I do have these cool-cool-fady-shady Dangeresque glasses.  {default1}They're worth like five ten thousand do",
     "{havy1>[Buy in olarak gözlükleri koyuyor] Ama bende cool-cool-fady-shady Dangeresque gözlüklerim var.  {default1>Onların değeri gibi beş on bin dolar var."),
    ("[confirming everyone is cool with his glasses as buy in] {annoyed1}So {default1}we're good, right?  You guys bought that?",
     "[Gözlüklerinin buy-in olarak kabul edildiğini onaylar] {annoyed1>Peki {default1>iyi misiniz?  Siziniz bunu aldığınızı?"),
    ('{suspicious}If nobody else has a problem with it, {sarcastic}Strong Bad will be buying in with collateral.',
     '{suspicious>Başkası bir sorun çıkarmazsa, {sarcastic>Strong Bad teminat ile buy-in yapacak.'),
    ('Chump change, I say. {angry1}Chump change!', 'Pişmanlık deyişmi, diyorum. {angry1>Pişmanlık deyişmi!'),
    ('Here ya go!', 'İşte bu!'),
    ('I have this.', 'Bunun var.'),
    ("{happy1}It's...it's...beautiful.", "{havy1>Güzel...güzel...güzel."),
    ('{sarcastic1}Would you settle for a travel pack of tissues and a half-eaten jar of maraschino cherries?',
     '{sarcastic1>Bir seyahat paketi mendil ve yarım yenilmiş bir kiraz çimento kabul eder misin?'),
    ("{cocky}Hmm. I do relish a good cherry.  {concerned}But I'm afraid there may be an issue of parity.",
     "{cocky>Hmm. İyi bir kiraz seviririm.  {concerned>Ama eşitlik problemi olabileceğini korkuyorum."),
    ('{confused1}I don\'t have any pears, either.', '{confused1>Benim armutum da yok.'),
    ("{happy1}Oh, I've also got thirty eight to forty K in uncut diamonds.  But how about my gun and badge?",
     "{havy1>Oh, ayrıca otuz sekizten kırk bin dolara kadar kesilmemiş elmasım var.  Ama silahımı ve rozetimi nasıl görürsün?"),
    ('{sarcastic1}You know you can\'t put a price on a license to maim!', '{sarcastic1>Yaralanma lisansına fiyat koyamayacağını biliyorsun!'),
    ('Very well.', 'Çok iyi.'),
    ('{sarcastic}The player to eliminate Max from the game will receive a pistol {cocky}and a freelance police badge.',
     '{sarcastic>Oyundan Max\'i elenen oyuncu bir tabanca {cocky>ve serbest polis rozeti alacak.'),
    ('Remember kids, crime is an invitation to the crypt!', 'Hatırla çocuklar, suç kriptoya bir davettir!'),
]

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH28:
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 28: %d cumleye ceviri uygulandi." % applied)
