import json
tr_path = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
tr = json.load(open(tr_path, encoding="utf-8"))
translations = {
    "Whatever, {scheming1}in like five years when everybody listens to them and they've {excited1}crowned me offical tour sloppy-seconds haver, {scheming1}you guys are gonna be begging me for a back-stage pass. Just beggin'.": "Pekala, {scheming1>bes yilde herkes onları dinledigi ve onlar beni resmi tur sloppy-seconds sahibi oldurdugunda, {scheming1>siz benim icin bastan sahn vejetariyona yalvaracaksiniz. Sadece yalvarin.",
    "When I see that many chips in one place I want to coat my slick fur in cooking grease and roll around in them!": "Bu kadar fis bir yerde gorunce silkinli tulumumu pisirme yagi ile kaplayip onlarda yuvarlanmak isterim!",
    "It's been said.": "Bunu soylemistim.",
    "What my hands may lack in trogoldytic brutishness, they make up for in dexterity.": "Ellerim troglodytic basirette eksik olabilir, cevriyetle tamamliyor."
}
applied = 0
for k, v in translations.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1
    else:
        print("SKIPPED:", repr(k[:60]))
json.dump(tr, open(tr_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("applied:", applied)
