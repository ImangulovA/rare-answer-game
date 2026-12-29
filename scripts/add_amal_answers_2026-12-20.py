"""Add answers Amal named as sure 1 000 000 answers (2026-12-20) to day 1; the judge did not know them.

- d1r6 Шалтибарщай: Lithuanian cold beetroot soup (šaltibarščiai).
- d1r7 Антимония: TV game on ТВЦ (vm.ru, «Клоны, которые играют в игры»: https://vm.ru/news/21972-klony-kotorye-igrayut-v-igry).
Share 0.0002 = step 15. Šaltibarščiai is the Lithuanian холодник, but Amal counts it as its own 1 000 000 answer,
so its forms move off Холодник. Idempotent. English forms are in content/en/day1_en.txt; run scripts/add_en.py afterwards.

Usage (from the project folder):
    python scripts/add_amal_answers_2026-12-20.py content/days/day1.json
"""
import json
import sys

sys.stdout.reconfigure(encoding="utf-8")
ADD = {
    "d1r6": {"c": "Шалтибарщай", "a": ["шалтиборщай", "шалтибарщяй", "литовский холодный борщ", "литовский свекольник"], "s": 0.0002},
    "d1r7": {"c": "Антимония", "a": [], "s": 0.0002},
}

MOVED = {"saltibarsciai", "pink soup", "pink soups"}


def main(path):
    day = json.load(open(path, encoding="utf-8"))
    for p in day["rare"]:
        for a in p["answers"]:
            if p["id"] == "d1r6" and a["c"] == "Холодник":
                a["a"] = [x for x in a["a"] if x not in MOVED]
        extra = ADD.get(p["id"])
        if extra and all(a["c"] != extra["c"] for a in p["answers"]):
            p["answers"].append(dict(extra, a=list(extra["a"])))
            print("added", extra["c"], "to", p["id"])
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(day, f, ensure_ascii=False, indent=1)
        f.write("\n")


if __name__ == "__main__":
    main(sys.argv[1])
