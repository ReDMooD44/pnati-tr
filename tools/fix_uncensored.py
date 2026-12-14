# -*- coding: utf-8 -*-
import os, sys, glob, json, re, shutil
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB, norm

def nq(s):
    return (s.replace("\u2018", "'").replace("\u2019", "'")
             .replace("\u201c", '"').replace("\u201d", '"')
             .replace("\u2026", "...").replace("\u2013", "-").replace("\u2014", "-"))

ui_path = r"work\ui_tr.json"
ui = json.load(open(ui_path, encoding="utf-8-sig"))

# Sansurlu anahtarlardan wildcard regex olustur
censored_patterns = []
for k, v in ui.items():
    if k.startswith("_") or "*" not in k:
        continue
    nk = nq(norm(k)).lower()
    pat = re.escape(nk)
    pat = re.sub(r'(?:\\\*)+', r"[a-z0-9'-]+", pat)
    pat = pat.replace(r'\ ', r'[\s-]+')
    censored_patterns.append((re.compile("^" + pat + "$"), k, v))

tr_lc = {nq(norm(k)).lower(): v for k, v in ui.items() if not k.startswith("_")}
arch = r"C:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives"

added_uncensored = 0
still_missing = []

for f in sorted(glob.glob(os.path.join(arch, "backup_english", "*.landb"))):
    n = os.path.basename(f)
    db = LangDB(open(f, "rb").read())
    for st in db.strings:
        if st.kind != "text":
            continue
        nk = nq(norm(st.text)).lower()
        if nk in tr_lc:
            continue
        matched_val = None
        for rx, orig_k, orig_v in censored_patterns:
            if rx.match(nk):
                matched_val = orig_v
                break
        if matched_val is not None:
            ui[st.text] = matched_val
            tr_lc[nk] = matched_val
            added_uncensored += 1
        else:
            still_missing.append((n, st.text))

# Ekran goruntulerindeki sansursuz repliklerin dogal Turkce karsiliklari
explicit_fixes = {
    "Well, it has to do with getting fucked by a reversal of fortune. {frustrated1}Similar to this flop. {default1}I fold.":
        "Şey, talihin tersine dönmesiyle sikilmekle alakalı. {frustrated1}Tıpkı bu açılan kartlar gibi. {default1}Çekiliyorum.",
    "I'm not sure what I did to deserve these cards. {dejected1}Perhaps calling that lady a mega-twat yesterday has had some karmic impact.":
        "Bu kartları hak etmek için ne yaptım bilmiyorum. {dejected1}Belki de dün o kadına mega-sürtük dememin karmik bir etkisi olmuştur.",
    "This is like when you draw like nine mana in a fucking row. {worried1}Anybody?":
        "Bu tıpkı üst üste dokuz tane mana çekmek gibi bir şey. {worried1}Kimse yok mu?",
    "As shit flops go, that one is conclusively shit.":
        "Boktan açılışlar arasında bu kesinlikle en boktanı.",
    "So order a “sandvich,” man. Your stomach sounds like a sarlacc or some shit.":
        "O zaman bir \"sandviç\" söyle dostum. Miden sarlacc canavarı gibi falan gurulduyor.",
    "Fuck this shit.":
        "Sikerim böyle işi."
}
for k, v in explicit_fixes.items():
    ui[k] = v
    tr_lc[nq(norm(k)).lower()] = v

json.dump(ui, open(ui_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

os.system(r"python tools\apply_tr_remaster.py")
for f in glob.glob(r"work\tr_clean\*.landb"):
    shutil.copy2(f, os.path.join(arch, os.path.basename(f)))

print(f"\nTAMAM! Eklenen sansursuz karsilik: {added_uncensored}")
print(f"Hala eslesmeyen satir sayisi: {len(still_missing)}")
for fn, txt in still_missing:
    print(f"  [{fn}] {txt}")
