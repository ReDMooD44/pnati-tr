# -*- coding: utf-8 -*-
"""Parti 21: Heavy daha fazla konuşma, Doctor, BLUFFING, kazanma."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH21 = {
    '{happy1}[Talking to his chips] What should we do, my little comrades?': '{havy1>[Fişlere konuşuyor] Ne yapmalıyız, küçük dostlarım?',
    '{angry1}It is my nature to bet in order to kill.  {stumped1}But maybe I check in order to be sneaky?': '{angry1>Öldürmek için bahis yapmak doğamdır.  {stumped1>Ama gizli olmak için geçebilirim?',
    '{confused1}Bet or call... {default1}with Doctor behind me it would be no question.': '{confused1>Bahis veya eşle... {default1>Arkamda Doktor varsa tartışılmaz olur.',
    '{intimidating1}Look at all the money.  {thinking1}Hmm...': '{intimidating1>Hepsi bu para.  {thinking1>Hmm...',
    '{angry1}This is not a baby move.  {furious1}What are you hiding over there?': '{angry1>Bu bebek hareketi değil.  {furious1>Burada ne saklıyorsun?',
    'Hmm... are you dangerous like Heavy or coward like Scout?': 'Hmm... Heavy gibi tehlikeli misin yoksa Scout gibi korkak mı?',
    '{angry1}Chips, {intimidating1}it might be time to send you all to war.': '{angry1>Fişler, {intimidating1>onun tümünü savaşa gönderebilirim.',
    'One time, I see Red Doctor walk up to me.': 'Bir kez, Kırmızı Doktor\'u karşıma gelirken gördüm.',
    'A friend of yours?': 'Arkadaşın mı?',
    'Yes.  But I pull trigger and kill him with many bullets.': 'Evet.  Ama tetiği çekip onu birçok mermiyle öldürdüm.',
    'Jesus! Why would you do that?': 'İsa! Neden bunu yaptın?',
    'He was not Doctor.  He was [emphasis] BLUFFING.': 'O Doktor değildi.  O [vurgulu] BLUFFING.',
    '{pleased1}There is a saying we have.  "Sometimes the most dangerous gun is the one without bullets."': '{pleased1>Bazı şunları deriz.  "Bazen en tehlikeli silah, mermisi olmayan budur."',
    '{angry1}You think it takes more than one of you to fight me?': '{angry1>Beni kırmak için tek birinden daha fazlasına ihtiyacın olduğunu düşünüyor musun?',
    '{ecstatic1}Hahaha, I love this game!': '{ecstatic1>Hahaha, bu oyunu seviyorum!',
    '{ecstatic1}[Singing] Wiiiiinning....wiiiining....wiiiining....is almost as fun as kiiiiiiiillling.': '{ecstatic1>[Şarkı] Kazanıyorum....kazanıyorum....kazanıyorum....neredeyse öldürmek kadar eğlenceli.',
    '{intimidating1}I am always winner!': '{intimidating1>Her zaman kazananım!',
    '{ecstatic1}Hohoho...{inimidating1}you thought you could beat me.  This is cute.': '{ecstatic1>Hohoho...{intimidating1>beni yendiğini düşündün.  Bu tatlı.',
    '{intimidating1}I will never let my chips be captured!': '{intimidating1>Hiçbir zaman fişlerimi yakalanamazam!',
    '{intimidating1}Did you think I was out of ammunition?  Even then, I would just crush your tiny head in my hands.': '{intimidating1>Mermim bittiğini düşündün mü?  O zaman bile, küçük kafanı ellerimle ezerdim.',
    '{intimidating1}These cards make your cards look like sad, tiny babies.': '{intimidating1>Bu kartlar senin kartlarını üzgün, küçük bebekler gibi görünüyor.',
    'It is mine.': 'Benim.',
    '{pleased1}I will take this one too.': '{pleased1>Bunuda alacağım.',
    '{intimidating1}Haha, this is easy game.': '{intimidating1>Haha, bu kolay oyun.',
    "My cards are better than yours. Don't cry! {intimidating1}It is better to just hide in shame.": "Kartlarım seninkinden iyi. Ağlama! {intimidating1>Vergona gizlenmek daha iyi.",
    '{upset1}Maybe you feel better if we play for less money? {intimidating1}Or sweets?': '{upset1>Daha az para için oynarsak daha iyi hissedebilirsin? {intimidating1>Veya tatlı?',
    '{confused1}Finally, {happy1}Heavy Weapons Guy is best!': '{confused1>Sonunda, {havy1>Heavy Weapons Guy en iyisi!',
    '{intimidating1}This is just the beginning of my domination.': '{intimidating1>Bu chỉ egemenliğimin başlangıcı.',
    '{ecstatic1}Haha, NOW I win.': '{ecstatic1>Haha, ŞİMDİ kazanıyorum.',
    "{thinking1}But...but don't you ultimately lose {pleased1}because you are so tiny?": "{thinking1>Ama...ama sonunda kaybetmiyor musun {pleased1>çünkü çok küçük olduğun için?",
    '{thinking1}Hmm.  I will take my half but next time {angry1}I want it all.': '{thinking1>Hmm.  Yarımını alacağım ama bir sonraki sefer {angry1>hepsini isterim.',
    '{shocked1}Oh that is very good hand.': '{shocked1>Oh çok iyi bir el.',
    '{shocked1}We are BOTH killers!': '{shocked1>İKİMİZ de katiliz!',
    '{angry1}This is whole table of babies!': '{angry1>Bu masa tamamen bebekler! dolu!',
    '{upset1}I forget how scary I am, sometimes.': '{upset1>Bazen kaçırmak derecede olduğunu unutuyorum.',
    "{intimidating1}Haha, you didn't have to just GIVE me the money.": "{intimidating1>Haha, para bana vermene gerek kalmadı.",
    '{stumped1}Best strategy when fighting Heavy Weapons Guy {thinking1}is not to fight {intimidating1}Heavy Weapons Guy.': '{stumped1>Heavy Weapons Guy ile savaşırken en iyi strateji {thinking1>savaşmamak {intimidating1>Heavy Weapons Guy ile.',
    "{confused1}I win? I don't even remember cards.": "{confused1>Kazandım mı? Kartları hatırlamıyorum hatta.",
    '{ecstatic1}[Laughs maniacally] Hahahaha! Yesss! Hahahaha!': '{ecstatic1>[Maniğen gülüyor] Hahahaha! Evet! Hahahaha!',
    '{shocked1}[Gasps] I am greatest killer {ecstatic1}and poker player in the world!!!': '{shocked1>[Nefes al] Dünya\'nin en büyük katilim {ecstatic1>ve poker oyuncusuyum!!!',
    "{ecstatic1}I have everyone's chips! {intimidating1}They all want to fight for Red Team with Heavy Weapons Guy!": "{ecstatic1>Herkesin fişleri benim! {intimidating1>Hepsi Red Team ile Heavy Weapons Guy için dövüşmek istiyor!",
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH21.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 21: %d cumleye ceviri uygulandi." % applied)
