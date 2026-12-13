# -*- coding: utf-8 -*-
"""Parti 5: Heavy, Tycho, Max dialoglari (devam)."""
BATCH5 = {
    "{thinking1}I do not.  This is good school?": "{thinking1>Hayır. Bu iyi okul mu?",
    "{mocking1}The best.": "{mocking1>En iyisi.",
    "{happy1}I went to Soviet College of Mines Farm and Science.  {pleased1}I have PhD in Russian Literature.": "{happy1>Sovyet Maden Çiftlik ve Bilim Kolejine gittim.  {pleased1>Rus Edebiyatında doktora sahibim.",
    "{sarcastic1}Do you use that in your line of work?": "{sarcastic1>Bunu işinizde kullanıyor musunuz?",
    "{pleased1}More than you think.": "{pleased1>Düşündüğünüzden daha çok.",
    "[To Tycho] You have woman?": "[Tycho'ya] Kadın var mı?",
    "{sarcastic1}But yeah, I have woman.": "{sarcastic1>Evet, benim kadın var.",
    "Not with me, no.": "Yanımda değil, hayır.",
    "{confused1}She is pretty?": "{confused1>Güzel mi?",
    "{exuberant1}Yeah!  Cute, glasses. {sarcastic1}Red hair.": "{exuberant1>Evet!  Tatlı, gözlük. {sarcastic1>Kırmızı saç.",
    "{shocked1}[Gasp] She has the red hair?": "{shocked1>[Nefes] Kırmızı saçlı mı?",
    "{worried1}No, no, no.  Heavy.  She is not on the other team.": "{worried1>Hayır, hayır, hayır. Heavy. O diğer takımda değil.",
    "{worried1}YOU DON'T HAVE TO KILL HER.": "{worried1>ONUNU ÖLDÜRMEK ZORUNDA DEĞİLSİN.",
    "No... {ecstatic1}but I LOVE the red hair.": "Hayır... {ecstatic1>ama kırmızı saçı seviyorum.",
    "{frustrated1}Well you can't have her, either.": "{frustrated1>Peki sen de onunu alamazsın.",
    "{embarassed1}Maybe we can work something out.": "{embarassed1>Belki bir çözüm bulabiliriz.",
    "{Happy1}This is good soldier...this one is good doctor... you are demolitions  man...": "{happy1>Bu iyi askır... bu iyi doktor... sen patlama adamısın...",
    "Are you naming your chips?": "Fişlerini isimlendiriyor musun?",
    "{pleased1}[Wistful] They all fight like good friends.": "{pleased1>[Hüzünlü] Hepsi iyi arkadaşlar gibi mücadele ediyor.",
    "{sarcastic1}So how long have you been with those Team Fortress fellas? That seems like steady work.": "{sarcastic1>Peki, Team Fortress takımıyla ne zamandır uğraşıyorsun? Şöyle sabit bir iş gibi görünüyor.",
    "{confused1}I do not understand.": "{confused1>Anlamıyorum.",
    "{sarcastic1}The game's been on Steam for like three years.  I imagine there was an audition process?": "{sarcastic1>Oyun üç yıldır Steam'de.  Bir seçme süreci olduğunu sanıyorum?",
    "{ecstatic1}Ohhhh, YES, I understand. {intimidating1} I kill many men VERY quickly.": "{ecstatic1>Ohhhh, EVET, anlıyorum. {intimidating1> Çok adamı ÇOK hızlı öldürüyorum.",
    "{confused1}Excuse me?": "{confused1>Pardon?",
    "{ecstatic1}I kill record number of soldiers and {intimidating1}I am commissioned to join RED team.": "{ecstatic1>Rekor sayıda askeri öldürdüm ve {intimidating1>RED ekibine katılmaya görevlendirildim.",
    "{sarcastic1}[To Heavy] So what do you do for fun, Heavy?": "{sarcastic1>[Heavy'ye] Peki, ne eğleniyorsun, Heavy?",
    "{thinking1}Clean Sasha.  Use Sasha... {Stumped1}Clean Sasha again.": "{thinking1>Sasha'yı temizle. Sasha'yı kullan... {Stumped1>Sasha'yı tekrar temizle.",
    "Proper maintenance is crucial.": "Doğru bakım çok önemli.",
    "{pleased1}I also collect old coins--": "{pleased1>Eski paralar da topluyorum--",
    "{happy1}A fellow numismatist!": "{happy1>Bir fallsant koleksiyonçusu!",
    "{intimidating1}Which I melt down to make custom bullets.": "{intimidating1>Onları eritip özel mermiler yapıyorum.",
    "...Of course you do.": "...Tabii ki öyle.",
    "{sarcastic1}So, is there a Mrs. Weapons Guy?": "{sarcastic1>Peki, bir Hanım Silahlar Guy var mı?",
    "No. Sasha is my only love.": "Hayır. Sasha tek aşığım.",
    "Sasha kills people, I presume.": "Sasha insanları öldürür, varsayım.",
    "No. [She doesn't]": "Hayır. [Öldürmez]",
    "{confused1}Oh?": "{confused1>Oh?",
    "{intimidating1}WE kill people.": "{intimidating1>BİZ insanları öldürürüz.",
    "{embarassed1}If I needed someone snuffed out, Heavy Weapons Guy, what's your going rate?": "{embarassed1>Eğer birini söndürmem gerekiyorsa, Heavy Weapons Guy, fiyatın ne kadar?",
    "Five hundred thousand US dollars.": "Beş yüz bin ABD doları.",
}

import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH5.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 5: %d cumleye ceviri uygulandi." % applied)
