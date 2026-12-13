# -*- coding: utf-8 -*-
"""Parti 25: Strong Bad, Heavy daha fazla konusma, all-in, reraise, fold, check, call, bet, raise."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH25 = {
    "{frustrated1}Sometimes, in order to deal with an aggressive man, one must respond with {pissed1}unspeakable aggression.  {default1}In this instance, I actually ": "{frustrated1>Bazen, saldırgan bir adamla başa çıkmak için {pissed1>söylenemez saldırıyla yanıt vermelisin.  {default1>Bu durumda, aslında ",
    "I'm going to throw a little more on that.": "Bunun üzerine biraz daha ekleyeceğim.",
    '{mocking1}That bet needs a little company. I raise.': '{mocking1>Bu bahşe biraz arkadaş lazım. Yükseltiyorum.',
    "{mocking1}Hell, I'll raise.": "{mocking1>Aman, yükselteceğim.",
    "{mocking1}I'm raising a few more pogs.": "{mocking1>Birkaç pog daha yükseltiyorum.",
    "[Big raise] Raise.  {mocking1}That's no moon, **********ers.": "[Büyük yükseltme] Yükselt.  {mocking1>O bir ay değil, **********ler.",
    '{mocking1}[Big raise] Time to make a fortitude check.': '{mocking1>[Büyük yükseltme] Dayanıklılık kontrolü yapma zamanı.',
    '{mocking1}Your party enters the Chamber of Futility.': '{mocking1>Grubun Sessizlik Salonuna giriyor.',
    '{mocking1}This raise should be indicative of the strength of my cards.  Which is to say, very strong.': '{mocking1>Bu yükseltme kartlarımın gücünü göstermelidir. Yani çok güçlü.',
    '{confused1}[Disgusted] Ugh!': '{confused1>[İğrenç] Uff!',
    '{upset1}[Disgusted] Oh!': '{upset1>[İğrenç] Oh!',
    '{confused1}[Disgusted] What is this?!': '{confused1>[İğrenç] Bu nedir?!',
    '{upset1}[Disgusted] Very bad!': '{upset1>[İğrenç] Çok kötü!',
    '{upset1}[Disgusted] Ah!': '{upset1>[İğrenç] Ah!',
    '{happy1}Very good!': '{havy1>Çok iyi!',
    '{happy1}Yes!': '{havy1>Evet!',
    '{ecstatic1}Hah!': '{ecstatic1>Hah!',
    '{ecstatic1}Horosho! [excellent!]': '{ecstatic1>Horosho! [Mükemmel!]',
    '{happy1}Good!': '{havy1>İyi!',
    '{happy1}OK!': '{havy1>Tamam!',
    "{mocking1}I'm just gonna put this out there: {sarcastic1}Strong Bad.  Just grab an arm, and start pullin'.": "{mocking1>Bunu sadece şöyle söyleyeyim: {sarcastic1>Strong Bad. Sadece bir kolu tutup çekmeye başla.",
    '{angry1}[responding to threat to tear his arms off] Good luck trying to separate me from these guns.': '{angry1>[Kollarını koparmak tehdidine yanıt] Bu silahları benden ayırmak için iyi şanslar.',
    "{furious1}These cards make me want to rip off man's arms!": "{furious1>Bu kartlar bir adamın kolunu koparmamı istiyor!",
    '{happy1}[If he wins gun] It’s...it’s...BEAUTIFUL.': '{havy1>[Silah kazanırsa] Güzel...güzel...GÜZEL.',
    '{happy1}[If he wins gun] I suppose I can find uses for this that aren’t limited to murder.': '{havy1>[Silah kazanırsa] Bunu cinayete sınırlı olmayan kullanımlar bulabileceğimi sanıyorum.',
    '{happy1}[If he wins gun] I’ll put this on the wall next to my chainsaw Lancer replica.': '{havy1>[Silah kazanırsa] Bunu duvara motorlu testere Lancer replağının yanına koyacağım.',
    '[wins gear]Maybe I’ll use this to bribe The Cheat into doing something {happy1}hilariously illegal.': '[Ekipman kazanır] Bunu The Cheat\'a {havy1>hilarious bir yasa dışı şey yapmaya teşvik etmek için kullanabilirim.',
    'AHHHHHHHH!': 'AAAAAAAA!',
    '{happy1}': '{havy1>',
    '{sarcastic1}Really?  I heard that there was shame.': '{sarcastic1>Gerçekten? Utanç olduğunu duymuştum.',
    '{thinking1}In Russia it is no shame to try and fail.': '{thinking1>Rusya’da çalışmak ve başarısız olmak utanç verici değil.',
    '{pleased1}Can feel no shame if dead.': '{pleased1>Öldüğümde utanç hissetmiyorum.',
    '{thinking1}Once, I see Red Doctor walk up to me.': '{thinking1>Bir kez, Kırmızı Doktor’un karşıma gelmesini gördüm.',
    'Yes.  {intimidating1}But I pull trigger and kill him with many bullets.': 'Evet.  {intimidating1>Ama tetiği çekip onu birçok mermiyle öldürürüm.',
    '{confused1}You do this a lot.  Why would you do that to a friend?': '{confused1>Bunu çok yapıyorsun. Neden bunu bir arkadaşa yaparsın?',
    '{pleased1}He was not Doctor.  He was {intimidating1}[emphasis] BLUFFING.': '{pleased1>O Doktor değildi. O {intimidating1}[vurgulu] BLUFFING.',
    '{sad1}I am stupid, stupid, stupid Heavy.': '{sad1>Aptalım, aptalım, aptal Heavy.',
    "[Sincere-ish] Don't beat yourself up, Heavyman.  {Annoyed1}I don't think you'd survive.": "[Sağduyulu] Kendini yıpratma, Heavyman.  {Annoyed1>Hayatta kalacağını sanmıyorum.",
    '{pleased1}[Sincere] Thank you, tiny heavy.': '{pleased1>[Sağduyulu] Teşekkürler, küçük Heavy.',
    "[commenting on Heavy considering his hand]Don't hurt yourself there Comrade Smart-insky...lov.": "[Heavy’nin elini düşünürken yorum yapar] Kendini zorlama Comrade Smart-insky...sevgili.",
    '{angry1}Come on... Come on....': '{angry1>Haydi... haydi....',
    '{sarcastic1}What do you think I am, made of money?': '{sarcastic1>Sen beni ne sanıyorsun, para mı yapılmışım?',
    'No, you are made of fur and rabbit.': 'Hayır, sen kıvrımak ve tavşandan yapılmışsın.',
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH25.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 25: %d cumleye ceviri uygulandi." % applied)
