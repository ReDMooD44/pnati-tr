# -*- coding: utf-8 -*-
"""Parti 22: Heavy daha fazla konusma, sandvich, dusman, takim, kaybetme."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH22 = {
    "Don't worry, I haven't had a salient thought since Prince put out Purple Rain.": "Endişe etme, Prince Purple Rain'ını çıkardığından beri dikkat çekici bir düşüncem olmadı.",
    '{shocked1}I know this music.  Is good. {ecstatic1}Is new, no?': '{shocked1>Bu müziği biliyorum. İyi. {ecstatic1>Yeni, değil mi?',
    '{happy1}At times like this, I like to eat sandvich.': '{havy1>Böyle vakitlerde sandvich yemeyi severim.',
    '{ecstatic1}This is just like winning battle but without laundry to wash out the blood!': '{ecstatic1>Bu bir savaşı kazanmak gibi ama kanı yıkamak için çamaşır yok!',
    '{ecstatic1}I win! {intimidating1}And now I can buy ALL the bullets.': '{ecstatic1>Kazandım! {intimidating1>Ve şimdi TÜM mermileri alabilirim.',
    'No! This is why I settle argument with GUNS,{angry1} not lucky cards.': 'Hayır! Bu yüzden tartışmayı SHOKSA,{angry1> şanslı kartlarla değil çözerim.',
    '{angry1}I lose? [Confused]{confused1} I do not understand this burning I feel.': '{angry1>Kaybettim mi? [Korku]{confused1> Hissettiğim bu yanmayı anlamıyorum.',
    'I have {intimidating1}NEW ENEMY, now.': "{intimidating1>YENI DÜŞMANIM var, şimdi.",
    "Excellent! My nemesis collection was short one Cossack and a professional killer and now I've got both!": "Mükemmel! Düşman koleksiyonum bir Kozak ve bir profesyonel katildan ekskti ve şimdi ikisini de elde ettim!",
    '{excited1}And I have new ridiculously over-priced cobra-skull shift knob for my car.': '{excited1>Ve arabam için yeni bir cobra-kafalı fişek düğmemi var.',
    "Your old enemy.  He's dead, isn't he?": "Eski düşmanın. O mü, değil mi?",
    '{pleased1}Of course he is.': '{pleased1>Tabii ki.',
    'In war, there is no such thing as luck like this.': 'Savaşta böyle şans denilmez.',
    'You are shame to team with cards like that.': 'Böyle kartlarla takımına utandırıyorsun.',
    '{furious1}[Furious]  What?!? I WILL NOT LOSE TO LUCKY COWARD. I KILL YOU!': '{furious1>[Furious] NEDIR?! ŞANSLI KAVAÇA KAYBETMEM. SENİ ÖLDÜRÜRÜM!',
    '{default1}[Grunts] Deal new hand now.': '{default1>[Ufırtı] Yeni el dağıt şimdi.',
    "{confused1}[Can't believe it] It is over? I lose?{sad1} I bring terrible loss to team.": "{confused1>[İnanamıyorum] Bitti mi? Kaybettim mi?{sad1> Takıma büyük bir kayıp getirdim.",
    '{sad1}I have no more chips.  I was outsmarted by babies!': '{sad1>Hiç fişim kalmadı. Bebekler tarafından akıllanıldım!',
    '{sad1}I am defeated. {upset1}This reminds me of famous song from motherland.  {sad1}"You must know when to hold onto your cards.  {upset1}And you must know when': '{sad1>Yenildim. {upset1>Bu bana anneme ait ünlü bir şarkıyı hatırlatıyor.  {sad1>"Kartlarını ne zaman tutacağını bilmelisin.  {upset1>Ve ne zaman',
    '{thinking1}Hmm.  Beat me once, {angry1}shame on me.  Beat me twice, {stumped1}also shame on me.  {furious1}Beat me three times, {sad1}I am sent to my death.': '{thinking1>Hmm. Bir kez beni yendin, {angry1>benim hata. İki kez beni yendin, {stumped1>de hata benim. {furious1>Üç kez beni yendin, {sad1>ölümme gönderilmişim.',
    '{sad1}[Sings funeral death march] Da da da da duh da duh da duh da...': '{sad1>[Cenaze marşı şarkısı] Da da da da duh da duh da duh da...',
    'I am stupid, stupid, stupid Heavy.': 'Aptalım, aptalım, aptal Heavy.',
    "[Sincere-ish] Don't beat yourself up, Heavy Man.": "[Sağduyulu] Kendini yıpratma, Heavy Man.",
    '[Sincere] Thank you, tiny heavy.': '[Sağduyulu] Teşekkürler, küçük Heavy.',
    "[Grunt]  Hmph.  I'm out of chips.": "[Ufırtı]  Hmph.  Hiç fişim kalmadı.",
    'Perhaps I bet this.': 'Bunu bahsederim.',
    'It is new.': 'Yeni.',
    "[It really is the most beautiful killing machine he's ever seen] It's BEAUTIFUL...": "[O真的 gördüğü en güzel öldürme makinesi] Güzel...",
    'Very good!': 'Çok iyi!',
    'Yes!': 'Evet!',
    'Horosho! [excellent!]': 'Horosho! [Mükemmel!]',
    'OK!': 'Tamam!',
    '[Disgusted] Ugh!': '[İğrenç] Uff!',
    '[Disgusted] Oh!': '[İğrenç] Oh!',
    '[Disgusted] What is this?!': '[İğrenç] Bu nedir?!',
    '[Disgusted] Very bad!': '[İğrenç] Çok kötü!',
    '[Disgusted] Ah!': '[İğrenç] Ah!',
    'Oh, you no longer fight for team!': 'Oh, artık takım için savaşmıyorsun!',
    'It is ok, baby.  You did not win but you were best at crying. Crawl back to cradle and cry some more.': 'Tamam, bebek. Kazanmadın ama en iyi ağlayan oldun. Beşa geri dön ve daha çok ağla.',
    'If it matters, I never thought you could win.': 'Önemliyorsa, senin kazanacağını hiç düşünmedim.',
    'You lose.  Do you force yourself into shamed isolation now?  Maybe live  in woods?': 'Kaybettin. Artık utançla yalıtımına zorlanıyor musun?  Belki ormanlarda yaşıyorsun?',
    '{confused1}You think you can win with these? {pleased1}This is like thinking tiny scout and lift heavy weapon!': '{confused1>Bunlarla kazanabileceğini düşünüyor musun? {pleased1>Bu küçük bir scout\'u düşünmek ve ağır bir silah kaldırmak gibi!',
    "In fairness, I'm a disgrace to others -- including women and children as well.": "Adaleten, başkalarına da, kadinlara ve çocuklara da bir utançım.",
    '{angry1}Well your tiny head is a disgrace to evolution.': '{angry1>Peki, küçük kafan evrim için bir utanç.',
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH22.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 22: %d cumleye ceviri uygulandi." % applied)
