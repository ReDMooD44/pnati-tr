# -*- coding: utf-8 -*-
import os, sys, glob, json, re, shutil
sys.path.insert(0, r"C:\Users\harun\dev\pnati-tr\tools")
from landb import LangDB

ui_path = r"work\ui_tr.json"
ui = json.load(open(ui_path, encoding="utf-8-sig"))

arch = r"C:\Program Files (x86)\Steam\steamapps\common\Poker Night at the Inventory Remastered\Archives"
scan_dir = os.path.join(arch, "backup_english") if os.path.exists(os.path.join(arch, "backup_english")) else r"work\tr_clean_yedek"

# 1) "DEAL NEXT HAND" ve "mega-twat" satirlarini orijinal .landb dosyalarindan bul ve ekle
found_special = 0
deal_in_non_ui = False
for f in sorted(glob.glob(os.path.join(scan_dir, "*.landb"))):
    n = os.path.basename(f)
    db = LangDB(open(f, "rb").read())
    for st in db.strings:
        low = st.text.lower()
        if "deal next hand" in low:
            ui[st.text] = "SONRAKİ ELİ DAĞIT"
            print("[BULUNDU] %s (%s): %r" % (n, st.kind, st.text))
            found_special += 1
            if not n.startswith("ui_") and st.kind == "speaker":
                deal_in_non_ui = True
        elif "mega-twat" in low:
            tags = re.findall(r"\{[^}]+\}", st.text)
            t1 = tags[0] if len(tags) > 0 else ""
            t2 = tags[1] if len(tags) > 1 else ""
            ui[st.text] = "%sBu kartları hak etmek için ne yaptım bilmiyorum. %sBelki de dün o kadına mega-sürtük dememin karmik bir etkisi olmuştur." % (t1, t2)
            print("[BULUNDU] %s (%s): %r" % (n, st.kind, st.text))
            found_special += 1

# Eger "DEAL NEXT HAND" ui_ disinda bir dosyada speaker olarak geciyorsa derleyiciye izin ekle
if deal_in_non_ui and os.path.exists(r"tools\apply_tr_remaster.py"):
    ap = open(r"tools\apply_tr_remaster.py", encoding="utf-8").read()
    if "DEAL NEXT HAND" not in ap:
        ap = ap.replace(
            "if not is_ui or st.text.strip().upper() in SPEAKER_IDS:",
            "if (not is_ui and st.text.strip().upper() != 'DEAL NEXT HAND') or st.text.strip().upper() in SPEAKER_IDS:"
        )
        open(r"tools\apply_tr_remaster.py", "w", encoding="utf-8").write(ap)

# 2) "sık-" kokunden tureyen tum kelimeleri (sıkıcı, sıkılmış, sıkıntı, sıkı, sıkışmış vb.) dogal es anlamlilariyla degistir
rules = [
    (r"\b([Cc])an([ıiuü]m?[ıiuü]?n?)\s+sıkıl([a-zçğıöşü]*)\b", r"\1an\2 bozul\3"),
    (r"\b([Cc])an([ıiuü]m?[ıiuü]?n?)\s+sık([a-zçğıöşü]*)\b", r"\1an\2 boz\3"),
    (r"\bSıkıl([a-zçğıöşü]*)\b", r"Bunal\1"),
    (r"\bsıkıl([a-zçğıöşü]*)\b", r"bunal\1"),
    (r"\bSıkıcı([a-zçğıöşü]*)\b", r"Bunaltıcı\1"),
    (r"\bsıkıcı([a-zçğıöşü]*)\b", r"bunaltıcı\1"),
    (r"\bSıkıntı\s+(yok|değil|degil)\b", r"Sorun \1"),
    (r"\bsıkıntı\s+(yok|değil|degil)\b", r"sorun \1"),
    (r"\bSıkıntı([a-zçğıöşü]*)\b", r"Dert\1"),
    (r"\bsıkıntı([a-zçğıöşü]*)\b", r"dert\1"),
    (r"\bSımsıkı([a-zçğıöşü]*)\b", r"Sapasağlam\1"),
    (r"\bsımsıkı([a-zçğıöşü]*)\b", r"sapasağlam\1"),
    (r"\bSıkıca\b", "Sağlamca"),
    (r"\bsıkıca\b", "sağlamca"),
    (r"\bSıkı([a-zçğıöşü]*)\b", r"Sağlam\1"),
    (r"\bsıkı([a-zçğıöşü]*)\b", r"sağlam\1"),
    (r"\bSıkış([a-zçğıöşü]*)\b", r"Kıstırıl\1"),
    (r"\bsıkış([a-zçğıöşü]*)\b", r"kıstırıl\1"),
    (r"\bSıkkın([a-zçğıöşü]*)\b", r"Bozuk\1"),
    (r"\bsıkkın([a-zçğıöşü]*)\b", r"bozuk\1"),
    (r"\bSıkm([a-zçğıöşü]*)\b", r"Bunaltm\1"),
    (r"\bsıkm([a-zçğıöşü]*)\b", r"bunaltm\1"),
    (r"\bSıkıyor([a-zçğıöşü]*)\b", r"Bunaltıyor\1"),
    (r"\bsıkıyor([a-zçğıöşü]*)\b", r"bunaltıyor\1"),
    (r"\bSıktı([a-zçğıöşü]*)\b", r"Bunalttı\1"),
    (r"\bsıktı([a-zçğıöşü]*)\b", r"bunalttı\1"),
]

degisen = 0
for k, v in list(ui.items()):
    if k.startswith("_"):
        continue
    nv = v.replace("varoluş'un", "varoluşun").replace("varolus'un", "varolusun")
    for pat, rep in rules:
        nv = re.sub(pat, rep, nv)
    if nv != v:
        ui[k] = nv
        degisen += 1

json.dump(ui, open(ui_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

kalan_sik = [v for k, v in ui.items() if not k.startswith("_") and re.search(r"sık", v, re.I)]
print("Ozel satir eslesmesi: %d | Duzeltilen 'sık-' satiri: %d | Kalan 'sık': %d" % (found_special, degisen, len(kalan_sik)))

# 3) 27 .landb dosyasini yeniden derle, aktif oyuna kopyala ve v1.0 ZIP paketini yenile
os.system(r"python tools\apply_tr_remaster.py")

if os.path.exists(arch):
    for f in glob.glob(r"work\tr_clean\*.landb"):
        shutil.copy2(f, os.path.join(arch, os.path.basename(f)))

if os.path.exists(r"tools\build_release.py"):
    os.system(r"python tools\build_release.py")

print("\nTAMAM! Tum duzeltmeler islendi ve PokerNightRemastered_TR_v1.0.zip guncellendi.")
