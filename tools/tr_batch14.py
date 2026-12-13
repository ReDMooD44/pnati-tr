# -*- coding: utf-8 -*-
"""Parti 14: Masa konusmasi, kart dagitimi, flop/turn dialoglari."""
import sys, io, json
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

BATCH14 = {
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
    'A four of hearts on the turn.': "Turn’da dört kupa.",
}

dst = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(dst, encoding="utf-8"))

applied = 0
for k, v in BATCH14.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1

with open(dst, "w", encoding="utf-8") as fh:
    json.dump(tr, fh, ensure_ascii=False, indent=1)

print("Parti 14: %d cumleye ceviri uygulandi." % applied)
