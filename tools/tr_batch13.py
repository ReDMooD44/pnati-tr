# -*- coding: utf-8 -*-
"""Parti 13: Silah, moonlighting, Force-A-Nature dialoglari."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH13 = {
    '{sarcastic1}Yeah, I had to tear it off the wrist{Default1} of a real bastard.': "{sarcastic1>Evet, gerçek bir kocabaşının bileğinden kırpmak zorunda kaldım{Default1}.",
    '{confused1}Tycho, is there a lot of criminal activity in the Pacific Northwest?': '{confused1>Tycho, Pasifik Kuzeybatısında çok suç etkinliği var mı?',
    "Same as anywhere else, I suppose. It has its douchers, sure, but there aren't any real villains.": "Her yerde olduğu gibi zannederim. Doucher'leri var tabii, ama gerçek kötü adam yok.",
    "{happy1}That's alright, Sam and I can subsist on a limitless supply of two-bit hoodlums.": "{havy1>Tamamdır, Sam ve ben sınırsız iki-bit cesetle kıvranabiliriz.",
    'Oh, or if you know of just one cabal of greedy corporate monsters, hell-bent on blanketing an entire generation in a deep, exploitative sadness that would do.': 'Ah, veya bilmediğiniz bir corporation怪物 grubu varsa, hele bir nesili sömüren, zalim bir üzüntüye kaplamak isterlerse.',
    "{confused1}Oh, so {Default1}chains of used videogame resellers? Yeah, we've got those.": "{confused1>Oh, o zaman {Default1>kullanılmış video oyun tekrar satıcıları zinciri? Evet, onları var.",
    '{happy1}Mr. Weapons, how do you like your line of work?': '{havy1>Efendi Silahlar, mesleğinizden hoşlanıyor musunuz?',
    'It is good.  {intimidating1}There are many benefits.': 'İyi.  {intimidating1>Çok fazla fayda var.',
    '{happy1}Like a free pass to snuff out bad guys or a waffle bar in the commissary?': '{havy1>Kötü adamları söndürmek için ücretsiz geçiş veya komiserlikte gofre barsı gibi?',
    '{intimidating1}Both. {pleased1}And full dental.': '{intimidating1>İkisi.  {pleased1>Ve tam diş bakımı.',
    '{aloof1}Mr. Weapons, do you have any interest in moonlighting?': '{aloof1>Efendi Silahlar, moonlighter olmakla ilgili bir ilginiz var mı?',
    "{furious1}[Offended, no one knows why] WHAT?! I AM NOT MOONLIGHTER!": "{furious1>[İlmelenen, sebebi bilinmiyor] NEDIR?! BEN MOONLIGHTER DEĞİLİM!",
    "{confused1}I'm just talking about a little work on the side!  {sarcastic1}Maybe hang out with Sam and I two nights a week and beat up goons.": "{confused1>Sadece bir yana biraz işten bahsetmiyorum!  {sarcastic1>Belki haftada iki gece Sam ve benimle buluşup goonları dövelim.",
    '{thinking1}Oh.  {stumped1}I can not do this.': '{thinking1>Oh.  {stumped1>Bunu yapamıyorum.',
    "{sarcastic1}Come on, it's fun! And free!": "{sarcastic1>Haydi, eğlenceli! Ve ücretsiz!",
    '{upset1}No, I am sure it is.': '{upset1>Hayır, eminim ki öyle.',
    "{confused1}Then what's the problem?": "{confused1>O zaman sorun ne?",
    '{upset1}I have non-compete.': '{upset1>Non-compete sözleşmem var.',
    "{incredulous1}[Realizing] Ahh...": "{incredulous1>[Anlayışla] Ahh...",
    "Mr. Weapons! {aloof1}I'm in the market for a new firearm.": "Efendi Silahlar! {aloof1>Yeni bir ateşli silah için pazarı arıyorum.",
    '{happy1}Something classy and understated to supplement my daily driver.': '{havy1>Günlük kullanıcımı tamamlamak için sınıflı ve görünmez bişey.',
    '{thinking1}Hmm, for you I would not recommend mini-gun then.': '{thinking1>Hmm, size mini-gun tavsiye etmem.',
    '{default1}You know,{angry1} there is this fast baby man who annoys me greatly with shotgun.': '{default1>Biliyorsun,{angry1>beni बड़ी bir şekilde rahatsız eden bir shotgun ile hızlı küçük adam var.',
    "{happy1}Ooh! Ooh! What are the available options? I'll spring for leather!": "{havy1>Uuuh! Uuuh! Seçenekler neler? Deri için harcarım!",
    'Yes, this is good for you.  {pleased1}I suggest Force-A-Nature.': 'Evet, bu size iyi.  {pleased1>Force-A-Nature öneririm.',
    "{happy1}Excellent! I'll head down to the dealership tomorrow and tell them Heavy Weapons Guy sent me.": "{havy1>Mükemmel! Yarın bayiya gideceğim ve Heavy Weapons Guy gönderdiğini söyleyeceğim.",
    'There is no need.  I know guy.': 'İhtiyaç yok.  Adama tanıyorum.',
    'I will make hat from you, little bunny.': 'Senden bir şapka yaparım, küçük tavşan.',
    '{sarcastic1}How about I just sit on your head and shoot guys?': '{sarcastic1>Sadece kafana oturup adamları vurayım mı?',
    '{thinking1}[Thoughtful] This is good idea.': '{thinking1>[Düşünceli] Bu iyi bir fikir.',
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH13.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 13: %d cumleye ceviri uygulandi." % applied)
