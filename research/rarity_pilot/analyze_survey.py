"""Aggregate llm_survey_raw.json: per model x variant, share of FIRST answers and share of
respondents MENTIONING each answer (any of up to 3). Output: llm_survey_summary.json + printed tables."""
import json, re
from collections import Counter, defaultdict
from items import PROMPTS

ALIAS = {"юар": "ЮАР", "южноафриканская республика": "ЮАР", "южная африка": "ЮАР",
         "свазиленд": "Эсватини", "коморские острова": "Коморы", "острова зеленого мыса": "Кабо-Верде",
         "сан-томе": "Сан-Томе и Принсипи"}

HOMOGLYPH = str.maketrans("aceopxyk", "асеорхук")  # Latin letters the models sometimes mix in

def norm(s):
    s = s.lower().replace("ё", "е").strip().translate(HOMOGLYPH)
    s = re.sub(r"^(река|р\.)\s+", "", s)
    s = re.sub(r"[«»\"'.!*]", "", s).strip()
    return s

def canon(s, items):
    n = norm(s)
    if n in ALIAS:
        return ALIAS[n]
    for a in items:
        if norm(a) == n:
            return a
    return "other:" + n

def main():
    raw = json.load(open("llm_survey_raw.json", encoding="utf-8"))
    out = {}
    for pkey, (prompt, items) in PROMPTS.items():
        cells = defaultdict(lambda: {"n": 0, "first": Counter(), "any": Counter()})
        for r in raw:
            if r["prompt"] != pkey or r["text"].startswith("ERROR"):
                continue
            parts = [p for p in re.split(r"[,\n;]", r["text"]) if p.strip()][:3]
            ans = []
            for p in parts:
                c = canon(p, items)
                if c not in ans:
                    ans.append(c)
            for cell in (f'{r["model"]}|{r["variant"]}', "ALL|ALL"):
                cells[cell]["n"] += 1
                if ans:
                    cells[cell]["first"][ans[0]] += 1
                for a in ans:
                    cells[cell]["any"][a] += 1
        out[pkey] = {"prompt": prompt, "cells": {k: {"n": v["n"], "first": dict(v["first"].most_common()),
                                                      "any": dict(v["any"].most_common())} for k, v in cells.items()}}
    json.dump(out, open("llm_survey_summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

    for pkey, d in out.items():
        print("\n##", d["prompt"])
        keys = sorted(d["cells"])
        print("answer".ljust(22), " | ".join(k.split("/")[-1][:22] for k in keys))
        allc = d["cells"]["ALL|ALL"]
        order = list(PROMPTS[pkey][1]) 
        order.sort(key=lambda a: -allc["any"].get(a, 0))
        for a in order:
            print(a.ljust(22), " | ".join(f'{d["cells"][k]["first"].get(a,0):>3}/{d["cells"][k]["any"].get(a,0):>3}' for k in keys))
        others = Counter()
        for a, c in allc["any"].items():
            if a.startswith("other:"):
                others[a] = c
        print("top others (any):", others.most_common(15))

if __name__ == "__main__":
    main()
