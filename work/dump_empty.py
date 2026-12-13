import json
tr_path = r"C:\Users\harun\dev\pnati-tr\work\dialog_tr.json"
out_path = r"C:\Users\harun\dev\pnati-tr\work\empty_keys.json"
tr = json.load(open(tr_path, encoding="utf-8"))
empty = [k for k, v in tr.items() if v == ""]
json.dump(empty, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("empty:", len(empty))
