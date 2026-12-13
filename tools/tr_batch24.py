# -*- coding: utf-8 -*-
"""Parti 24: Farkli karakterler (Strong Bad vb), all-in, reraise, fold, check, call, bet, raise."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH24 = {
    'As someone who has eaten a box of orange cream bars before noon, bad hole cards hardly lead my registry of personal disgraces.': 'Öğleden önce portakal krem çubuklarının bir kutusunu yemiş bir kişi olarak, kötü kapalı kartlar kişisel utanç kaydımın başında gelmez.',
    'So I was saying,': 'Dediğim gibi,',
    'Where was I? Oh!': 'Neredeydim? Oh!',
    'So anyway,': 'Neyse,',
    'Back to what I was saying.': 'Dediğim açıdan devam.',
    'Oh, so,': 'Ah, o zaman,',
    'Anyway, I was saying...': 'Neyse ki dediğim...',
    'What was I saying? Oh, right.': 'Ne dediğim? Oh, doğru.',
    'Anyway, back to me.': 'Neyse ki bana geri dön.',
    '{stumped1}Where was I? {shocked1}Oh!': '{stumped1>Neredeydim? {shocked1>Oh!',
    '{thinking1}So anyway,': '{thinking1>Neyse ki,',
    '{stumped1}Oh, so,': '{stumped1>Ah, o zaman,',
    '{thinking1}Anyway, I was saying...': '{thinking1>Neyse ki dediğim...',
    '{stumped1}What was I saying? Oh,{default1} right.': '{stumped1>Ne dediğim? Oh,{default1} doğru.',
    'Goodbye, my love.': 'Hoşça kal, aşkım.',
    '{pleased1}I am putting you all-in.': '{pleased1>Seni hepsi buraya koyuyorum.',
    '{intimidating1}You must bet the rest of your chips to match this.': '{intimidating1>Bunu eşlemek için kalan tüm fişlerini bahsetmelisin.',
    '{sad0}[Scared] Ahh!': '{sad0>[Korkuyorum] Ahh!',
    '[Quieter, quick] I bet.': '[Daha sessiz, hızlı] Bahis yapıyorum.',
    '{pissed1}THIS BET IS REAL!': '{pissed1>BU BAHİŞ GERÇEK!',
    "{frustrated1}Alright, this bet isn't ****ing around. {mocking1}It refuses to **** around. {happy1}****ing around is simply not in its nature.": "{frustrated1>Tamam, bu bahş **** etmiyor. {mocking1>**** etmek reddediyor. {havy1>**** etmek doğasında bulunmuyor.",
    'I apologize for dropping dollars as though they were hot.': 'Dolarları sıcak gibi düşürdüğüm için özür dilerim.',
    "{exuberant1}It's on, like...": "{exuberant1>Şimdi başlıyor, gibi...",
    'These cards is **** hot.  {frustrated1}And I will bet accordingly.': 'Bu kartlar **** sıcak.  {frustrated1>Ve buna göre bahsediyorum.',
    "I've got five on it.  And by five {frustrated1}I mean a modest sum.": "Bende beş var.  Ve beş dediğinde {frustrated1>dost bir miktar kastediyorum.",
    "{sarcastic1}I'll stoke some action.": "{sarcastic1>Biraz hareket sağlayayım.",
    "These chips are made for betting, {pissed1}and that's just what they'll do.": "Bu fişler bahis yapmak için yapıldı, {pissed1>ve işte tam da ne yapacaklar.",
    "I'll open it up.": "Bunu açacağım.",
    '{mocking1}No need to get crazy, {frustrated1}despite what Seal might say.': '{mocking1>Delikleşmeye gerek yok, {frustrated1>Ne desinler diye Seal.',
    "I'm betting.": "Bahsediyorum.",
    "I'll bet.": "Bahsediyorum.",
    'Betting.': 'Bahsediyorum.',
    '[Quieter, quick] I raise.': '[Daha sessiz, hızlı] Yükseliyorum.',
    "{mocking1}I'll reraise.": "{mocking1>Yeniden yükselteceğim.",
    'You raise?  {mocking1}I am also capable of this action.  Where is your God now?': 'Yükselirsin?  {mocking1>Bu eylemi yapabilirim.  Şu an tanrın nerede?',
    '{frustrated1}Sometimes, in order to deal with an aggressive man, one must respond with {pissed1}unspeakable aggression.  {default1}In this instance, I actually ': '{frustrated1>Bazen, saldırgan bir adamla başa çıkmak için {pissed1>söylenemez saldırıyla yanıt vermelisin.  {default1>Bu durumda, aslında ',
    "{mocking1}I'm gon' reraise your FACE.": "{mocking1>Yüzünü yeniden yükselteceğim.",
    "I'm putting you all-in.": "Seni hepsi buraya koyuyorum.",
    "How much do you have left?  Actually, don't even bother.": "Kaçın var?  Aslında, zırt demedin bile.",
    "I'm raising.": "Yükseliyorum.",
    "{mocking1}Yeah, I'll raise.": "{mocking1>Evet, yükselteceğim.",
    'Ok, I raise.': 'Tamam, yükseliyorum.',
    '{mocking1}Raising it up.': '{mocking1>Yukarı çıkıyorum.',
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH24.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 24: %d cumleye ceviri uygulandi." % applied)
