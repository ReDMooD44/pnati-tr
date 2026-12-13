# -*- coding: utf-8 -*-
"""Parti 18: Heavy daha fazla kart ve bahis dialoglari."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH18 = {
    '{thinking1}Too many cards in this hand.': '{thinking1>Bu elde çok fazla kart var.',
    "{thinking1}I can't crush all of you with these cards,{stumped1} I don't think.": "{thinking1>Bu kartlarla hepsini ezemem,{stumped1> sanmıyorum.",
    '{angry1}I do not like to be pushed out by big man bet.': '{angry1>Büyük adam bahsıyla dışarı itilmediğimi sevmem.',
    'Too rich for blood. [Quiet to himself, distracted by a memory] So much blood...': 'Kan için çok pahalı. [Kendine sessiz, bir anıyla dikkatini kaybolmuş] Çok kan...',
    'Ohh no no no. That is like [counts in his head] many, many bullets. I fold.': 'Ohh hayır hayır hayır. O [başında sayar] çok, çok mermi gibi. Pas.',
    'If I bet that much, Sasha will go hungry.': 'O kadar bahis yatsam, Sasha aç kalır.',
    '{scheming1}Is Sasha your pomeranian or something?': '{scheming1>Sasha pomeranian müdürü veya bir şey mi?',
    '{angry1}She is my gun.  For killing.': '{angry1>O benim silahım.  Öldürmek için.',
    '{thinking1}OOOK...': '{thinking1>OOOK...',
    'You can have it. {angry1}This time.': 'Sana verebilirim. {angry1>Bu sefer.',
    'Take the money.  {thinking1}But next time you will not be so lucky, tiny man.': 'Parayı al.  {thinking1>Ama bir sonraki sefer bu kadar şanslı olamayacaksın, küçük adam.',
    '{stumped1}[Sigh] You can have the point.': '{stumped1>[Nefes al] Sen puanı alabilirsin.',
    'It is yours.': 'Sena ait.',
    'I check.': 'Geçiyorum.',
    '{thinking1}Ok, I check.': '{thinking1>Tamam, geçiyorum.',
    'All right, I check.': 'Tamam, geçiyorum.',
    'Yes, check.': 'Evet, geç.',
    'I check this.': 'Bunu geçiyorum.',
    'These are check.': 'Bu geç.',
    'I am not betting. {intimidating1}But I do not quit.': 'Bahis yapmıyorum. {intimidating1>Ama çıkıyorum değilim.',
    '{thinking1}I check, too.': '{thinking1>Ben de geçiyorum.',
    'It is free.': 'Ücretsiz.',
    'All check.': 'Hepsi geç.',
    'I call.': 'Eşliyorum.',
    'I am call.': 'Eşliyorum.',
    '{thinking1}Ok.  I call.': '{thinking1>Tamam.  Eşliyorum.',
    'Yes, call.': 'Evet, eşle.',
    'I am going to play this one.': 'Bu oynamaya devam edeceğim.',
    'In.': 'İçerideyim.',
    'I am in and {intimidating1}ready to crush baby men!': 'İçerideyim ve {intimidating1>bebek adamları ezmeye hazırım!',
    '{thinking1}I will play.': '{thinking1>Oynayacağım.',
    '{intimidating1}I call this baby bet.': '{intimidating1>Bu bebek bahsını eşliyorum.',
    '{pleased1}This is not much.': '{pleased1>Bu çok değil.',
    '{ecstatic1}[Laugh] Hahaha, TINY bet! Did you find chips in your diaper? I call!': '{ecstatic1>[Gülüş] Hahaha, ÇOK KÜÇÜK bahis! Bebeğin bezinde mi chips buldun? Eşliyorum!',
    '{happy1}I can call your bet AND buy sandvich.': '{havy1>Senin bahşini eşleyebilirim VE sandvich alabilirim.',
    '{happy1}Giant man is not afraid!': '{havy1>Dev adam korkmuyor!',
    '{intimidating1}Let us fight!': '{intimidating1>Dövüştürelim!',
    '{intimidating1}I am not even afraid of bullets; {happy1}you think I fear your bet?': '{intimidating1>Hiçbir mermiden bile korkmuyorum; {havy1>senin bahsinden korktuğunu sanıyor musun?',
    "I can't quit now.": "Şimdi çıkamam.",
    '{thinking1}I will not let you get away without showing{intimidating1} [mocking] big man cards.': '{thinking1>Seni kartları göstermeden kaçırmayacağım{intimidating1> [alaylı] büyük adam kartları.',
    '{ecstatic1}Are you ready to read cards and then cry like baby?': '{ecstatic1>Kartları okumaya ve sonra bebek gibi ağlamaya hazır mısın?',
    'I bet.': 'Bahis.',
    'I am betting.': 'Bahis yapıyorum.',
    '{happy1}Ohhh, I bet.': '{havy1>Ooh, bahis.',
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH18.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 18: %d cumleye ceviri uygulandi." % applied)
