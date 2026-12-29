"""Step 4: write blended shares into a day file in place (only answers[].s changes).
Usage: python apply_shares.py <day.json> <shares.json>"""
import json, sys
day = json.load(open(sys.argv[1], encoding="utf-8")); sh = json.load(open(sys.argv[2], encoding="utf-8"))
n = 0
for p in day["rare"] + day["common"]:
    for a in p["answers"]:
        if a["c"] in sh.get(p["id"], {}):
            a["s"] = sh[p["id"]][a["c"]]; n += 1
with open(sys.argv[1], "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1); f.write("\n")
print(f"shares set: {n}")
