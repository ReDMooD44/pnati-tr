# Merge translations from work/translations.json into dialog_tr.json,
# filling only currently-empty entries. Pure ASCII source (no Turkish chars).
import json

tr_path = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
trans_path = r"C:\Users\harun\dev\pnati-tr\work\translations.json"

tr = json.load(open(tr_path, encoding="utf-8"))
trans = json.load(open(trans_path, encoding="utf-8"))

applied = 0
skipped = 0
for k, v in trans.items():
    if k in tr and tr[k] == "":
        tr[k] = v
        applied += 1
    else:
        skipped += 1

json.dump(tr, open(tr_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("applied:", applied, "skipped(non-empty-or-missing):", skipped)
