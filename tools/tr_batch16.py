# -*- coding: utf-8 -*-
"""Parti 16: Eksik kalanlar (batch 12/14 gecikmeleri) + banter devam."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH16 = {
    '{confused1}Actually...no.': '{confused1>Aslında...hayır.',
    '{confused1}No?': '{confused1>Hayır?',
    '{mocking1}I studied at Gygax Polyhedral if you catch my drift.': '{mocking1>Gygax Polyhedral de okudum, bana dogruysa.',
    '{stunned1}Steep.': '{stunned1>Dik.',
    'Cash.': 'Nakit.',
    '{confused1}And you can do this...discreetly?': '{confused1>Bu bunu yapabilirsin...gizlice?',
    "{confused1}I... hmm.  I'm afraid I don't.": "{confused1>Ben... hmm.  Sanmıyorum ki bilmiyorum.",
    '{ecstatic1}Is classic.': '{ecstatic1>Klasik.',
    '{happy1}This reminds me of the time Flint Paper beat the snot out of that poker instructor Artie Flopshark.': '{havy1>Bu bana Flint Paper\'in poker eğitmeni Artie Flopshark\'ı ezberlediği zamanı hatırlatıyor.',
    '{stern1}He was a total scammer.': '{stern1>Tam bir dolandırıcıydı.',
    "See, {suspicious1}Artie was squeezing our friend Jimmy Two Teeth for money after teaching him to play some game that didn't really exist.": "Bunu gör, {suspicious1>Artie, arkadaşımız Jimmy Two Teeth\'e para çıkartıyordu, gerçek olmayan bir oyunu öğrettikten sonra.",
    'What was the game called?': 'Oyun ne adlandı?',
    '{happy1}Did I tell you about the time Flint caught Artie Flopshark, the poker instructor, taking money from all the tenants in the building next door to our off': "{havy1>Flint'i Artie Flopshark\'ı, poker eğitmenini, yan binadaki kiracılardan para aldığım yakaladığı zamanımı anlattım mı?",
    "{sarcastic1}Well, long story short, {happy1}Flint broke both of his legs and beat him to within an inch of his life, so... he wasn't running anywhere after that": "{sarcastic1>Neyse, uzun kısası, {havy1>Flint iki bacasını kırdı ve onu ölümüne bir inç kadar dövdü, bu yüzden... bundan sonra koşmuyordu.",
    "Whatever, {scheming1}in like five years when everybody listens to them and they've {excited1}crowned me offical tour sloppy-seconds haver, {scheming1}you guys a": "Neyse, {scheming1>beş yıl sonra herkes onları dinler ve onlar beni {excited1>resmi tur sloppy-seconds sahibi ilan eder, {scheming1>siziniz a",
    '[LAUGHING HARDER] I THINK HE CRIES OUT FOR MOTHER..BUT..BUT [LAUGHING TOO HARD TO GET IT OUT] BUT WRENCH IS STUCK IN THROAT!  And it sounds like [does horrible ': '[DAHA ÇOK GÜLÜYOR] DÜŞÜNÜYORUM ANNASINI ÇAGIRDI..AMA..AMA [ÇOK GÜLÜYOR KELİMEYI ÇİKARAMAYARAK] AMA MONT BOĞAZINDA TAKILDI!  Ve sesi [korkunç bir ',
    "{angry1}[interputing] YEAH YEAH, I hate you whatever.  {excited1}I've got like like a 500cc super core Compe with like a tetra-bat of graphics and all the bells": "{angry1>[Kesintiyi kesen] EVET EVET, seni ne kadar nefret ediyorum.  {excited1>Benim gibi bir 500cc süper çekirdek Compe'im var gibi gibi bir tetra-bat grafiği ve bütün ziller",
    'Your hair looks like a greasy hedgehog (un-associated with any video game license...) that went to the barber and said, {happy1}"Just a little off the suck, ple': 'Saçın {angry1>yağlı bir kertenkele gibi (herhangi bir video oyun lisansı ile bağlantılı değil...) berberiye gidip şöyle dedi, {havy1>"Biraz çok yeşil yiyim, lüt"',
    "[context: who do you like killing?] Hmm, in WAR? Probably those Green-Helmets. You know, those guys who don't have any cool weapons or gimmicks, and come in a d": "[Bağlam: kimeyi öldürmeyi seviyorsun?] Hmm, SİVAŞTA? Muhtemelen Yeşil Kaskliler. Biliyorsun, quei childe cool silahlara veya garip şeylere sahip olmayan adamlar, ve bir d",
    '{excited1}[context: talking about Max as a Pokemon]Because I would love to see some pre-pubescent pointy-haired kid run in here and stick you inside of a baseba': '{excited1>[Bağlam: Max\'i Pokemon olarak konuşurken]Çünkü burada koşarak girip sana bir baseball',
    "{confused1}Huh? I've got some favorite sites for laying in wait for criminals and general ne'er-do-wells around the city if thats what you're asking.": "{confused1>Hıı? Şehirde suçlular ve genel aptallar için bekleme için bazı favori sitelerim var, eğer bunu sorduysanız.",
    "{shocked1}Oh! [As if reading from a script] {incredulous1}When I'm on the intern-net, I can't stay away from double u double u double u dot telltale games dot c": "{shocked1>Oh! [Senaryodan okur gibi] {incredulous1>İntern-net'te olduğumda, double u double u double u dot telltale games dot c",
    '[talking bout NYC] No, but it looks like web-comic over here is a regular vistior of New DORK City{happy1}. I bet he has a little snow-globe that says New Dork ': '[NYC hakkında konuşurken] Hayır, ama buradaki web-comic New DORK City\'nin düzenli ziyaretçisi gibi görünüyor{havy1}. Sanırım New Dork diye bir kleine globu var',
    "{scheming1}I dabble in nefarious activities.  Like the time I stole the Strongbad's Cool Game for Attractive People source-code from those {angry1}Telltale chum": "{scheming1>Kötü etkinliklerde uğraşıyorum.  Strongbad'ın Cool Game for Attractive People kaynak kodunu onlardan çaldığım zaman gibi {angry1}Telltale chum",
    "{annoyed1}[playing it cool]Oh yeah, I pulled it off without a hitch.  Got the code over to my boy's at Videlectrix {excited1}who turned the game into a triple p": "{annoyed1>[Serin davranıyor]Oh evet, bunu bir sıkıntı çıkarmadan başardım.  Kodu Videlectrix'deki arkadaşlarıma verdim {excited1>who turned the game into a triple p",
    '{thinking1}[context: you should join the RED tf2 team]Hmm... I guess I could join your team of ruthless killers and lame hat wearers and watch you get grenade-e': '{thinking1>[Bağlam: RED TF2 takımına katılmalısın]Hmm... sanırım sayısız katiller ve lame şapka giyenlerin takımına katılabilirim ve senin granat e',
    'I will play the role of team mother and lord high ragamuffin.': 'Takım annesi ve lord high ragamuffin rolünü oynayacağım.',
    '{thinking1}[Thinking] You take many bullets before dying, I think.': '{thinking1>[Düşünüyorum] Ölmeden önce birçok mermi alırsın, sanırım.',
    '{happy1}[context: You take many bullets before dying, I think.]I likes the heroically tragic direction of my character!': '{havy1>[Bağlam: Ölmeden önce birçok mermi alırsın, sanırım.]Karakterimin kahramanlık tragik yönünü beğeniyorum!',
    "So, Heavyman, they got those guys that sell bootlegged DVD's off a blanket on the corner in your country?": "Peki, Heavyman, ülkende köşede bir battaniye üzerinde kurşunsuz DVD'ler sattığı bazı adamlar var mı?",
    'I like movies, yes.': 'Filmleri severim, evet.',
    'Yeah? Like what? Fist of Knuckles? Beneath Fists of Knuckles? {happy1}Fists of Knuckles: Babies? Classics!': 'Evet? Gibi? Knuckles Deseni? Knuckles Deseni Altında? {havy1>Knuckles Deseni: Bebekler? Klasikler!',
    'No... My favorites are The Dirty Dozen and the first twenty minutes of Rocky IV.': 'Hayır... Favorilerim The Dirty Dozen ve Rocky IV\'nin ilk yirmi dakikası.',
    'Hey, Heavyman, do you think you could {annoyed1}take care of the King of Town for me?': 'Hey, Heavyman, benim için King of Town\'u {annoyed1>göreceğini düşünüyor musun?',
    'I can assassinate King. Yes.  {thinking1}Is expensive though.': 'Krallığı öldürebilirim. Evet.  {thinking1>Ama pahalı.',
    '{excited1}[context: heavy offers to kill king of town]Whoa whoa whoa! By "take care of" I meant maybe you and I sneak into his room and shave off half his musta': '{excited1>[Bağlam: heavy king of town\'u öldürmek teklif ediyor]Vay vay vay! "Görmek" ile kastediyorum belki sen ve ben odasına girişip big big maça avlayabiliriz.',
    '{stumped1}I am not best at sneaking.': '{stumped1>Sırtlanmada iyi değilim.',
    'Maybe we can confront him in a dark alley then?': 'Belki onu sonra karanlık bir sokakta karşılaşabiliriz?',
    'This is better.  {intimidating1}That way blood wash away in rain.': 'Bu daha iyi.  {intimidating1>O şekilde kan yağmurla yıkansın.',
    "{annoyed1}Oh man, you're going to totally murder the King of Town, aren't you? {excited1}Oh well!": "{annoyed1>Oh adam, King of Town'u tamamen katle edeceksin, değil mi? {excited1>Oh tamam!",
    "Hey Heavyman, what's your living sitchu-aysh?": "Hey Heavyman, yaşam durumun ne?",
    'I live in Red barracks. {happy1} Is nice.  There is foos table.': 'Red baraklarında yaşıyorum.  {havy1>İyi.  Bir foos table var.',
    'What do you say to taking a room in the house of Strong?': 'Strong evinde bir oda almak ister misin?',
    '{shocked1}There is vacancy?': '{shocked1>Boş yer var mı?',
    "[context: talking about the heavy moving in]Well, first you'll have to engage in the time honored tradition of tossing the fat hump of dump who currently occupi": "[Bağlam: Heavy'nin taşınması hakkında] Önce, şu an burada kalmış olan yoğun yağlıдамı atma geleneksel gelenekten geçmelisin.",
    'This is enemy?': 'Bu düşman mı?',
    "Strong Sad won't put up much of a fight.": "Strong Sad çok mücadele etmeyecek.",
    "[context: Strong Sad won't put up much of a fight.] He doesn't put up much of a pulse at is.": "[Bağlam: Strong Sad çok mücadele etmeyecek.] O nabız çıkarmıyor gibi.",
    'Hit him up on the twooo way... get some tips to get the money go myyy way.': 'Onu iki yönlü vurdur... para akışını benim yönde iletebilecek ipuçları al.',
    'Hey, Cheat!': 'Hey, da Cheat!',
    '{angry1}The bozo across the table is a real bluffer.  {default1}What do you recommend?': '{angry1>Masada karşıdakinin aptalı gerçek bir bluffer.  {default1>Ne önerirsiniz?',
    'Whoa! I think we should leave his sister out of this.': 'Vay! Bunu ona devam ettirmeliyiz, karısını bu işe karıştırmayalım.',
    "I don't want to start a fight and scare the other guys with my manliness.": "Bir tartışma başlatmak ve erkeklikle diğer adamları korkutmak istemiyorum.",
    "{excited1}Oh, that's much better.": "{excited1>Oh, çok daha iyi.",
    'Nothing convinces a man to play it straight like a reminder of the global economic crisis and the rising price of da Cheat litter!': 'Bir adamı düz oynamaya ikna eden bir şey yok, küresel ekonomik kriz ve da Cheat çöpünün fiyatı artışı gibi.',
    'Thanks da Cheat!': 'Teşekkürler da Cheat!',
    'Cards dealt.': 'Kartlar dağıtıldı.',
    'Bah, I fold.': 'Uf, Pas geçiyorum.',
    'Call!': 'Eşle!',
    'I will call.': 'Eşleyeceğim.',
    'The flop is a two of spades, nine of clubs, ten of clubs.': 'Flop: iki maça, dokuz kupa, on kupa.',
    'Call! Hehe.': 'Eşle! Hehe.',
    'Hmm. Call.': 'Hmm. Eşle.',
    'A four of hearts on the turn.': '"Turn’da dört kupa."',
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH16.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 16: %d cumleye ceviri uygulandi." % applied)
