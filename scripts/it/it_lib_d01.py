"""Shared helpers for scripts/it/gen_it_day0.py and gen_it_day1.py (copied from scripts/gen_day12.py, rare only).
Prompt texts come from content/it/candidates_days0-6.json (text_ru/note_ru = base layer, text/note = EN layer)."""
import json
import math
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
CAND = {}
for _c in json.load(open("content/it/candidates_days0-6.json", encoding="utf-8")):
    CAND[_c["id"]] = _c


def norm(s):
    s = s.lower().replace("ё", "е")
    s = re.sub(r"[-‐‑–—]", " ", s)
    s = re.sub(r"[«»\"'`.,()\[\]!?:;/&]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def step(s):
    return max(1, min(15, math.floor(-5 * math.log10(s) + 1e-9)))


def parse(block, default):
    out = []
    for line in block.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = [x.strip() for x in line.split("|")]
        while len(p) < 5:
            p.append("")
        out.append({"c": p[0], "a": [a.strip().lower() for a in p[1].split(",") if a.strip()],
                    "s": float(p[2]) if p[2] else default, "en": p[3] or p[0],
                    "en_a": [a.strip().lower() for a in p[4].split(",") if a.strip()]})
    return out


def P(pid, strip, block, reject_ru, golden, hint, en_hint, en_strip, reject_en, default=0.0005):
    """reject_ru / reject_en: dict reject -> reason. golden: dict c, why, en."""
    c = CAND[pid]
    ans = parse(block, default)
    seen, answers = set(), []
    for a in ans:
        nc = norm(a["c"])
        if nc in seen:
            raise SystemExit(f"{pid}: duplicate canonical {a['c']}")
        seen.add(nc)
        mine, keep = {nc}, []
        for x in a["a"]:
            if norm(x) not in mine:
                mine.add(norm(x))
                keep.append(x)
        answers.append({"c": a["c"], "a": keep, "s": a["s"]})
    tot = sum(a["s"] for a in answers)
    if tot > 0.93:
        top = max(answers, key=lambda a: a["s"])  # keep the leader, scale the rest (leader must stay > 0.158)
        f = (0.93 - top["s"]) / (tot - top["s"])
        for a in answers:
            if a is not top:
                a["s"] = float(f"{a['s'] * f:.3g}")
    bands = [0, 0, 0, 0]
    for a in answers:
        st = step(a["s"])
        bands[0 if st <= 3 else 1 if st <= 8 else 2 if st <= 12 else 3] += 1
    lead = max(answers, key=lambda a: a["s"])
    g = next(a for a in answers if a["c"] == golden["c"])
    print(pid, len(answers), f"sum {tot:.3f}", "bands", bands, "lead", lead["c"], lead["s"],
          "golden", golden["c"], "step", step(g["s"]))
    p = {"id": pid, "text": c["text_ru"], "note": c["note_ru"], "strip": strip, "answers": answers,
         "reject": list(reject_ru), "golden": {"c": golden["c"], "why": golden["why"]}, "judgeHint": hint,
         "rejectWhy": dict(reject_ru)}
    en = {"text": c["text"], "note": c["note"], "hint": en_hint, "strip": en_strip,
          "reject": ", ".join(reject_en), "why": reject_en, "golden": golden["en"]}
    return p, ans, en


def en_block(pid, ans, en):
    lines = [f"## {pid}", f"text: {en['text']}"]
    for k in ("note", "hint", "strip", "reject"):
        if en.get(k):
            lines.append(f"{k}: {en[k]}")
    for k, v in (en.get("why") or {}).items():
        lines.append(f"why: {k} = {v}")
    if en.get("golden"):
        lines.append(f"golden: {en['golden']}")
    for a in ans:
        lines.append(f"{a['c']} | {a['en']} | {', '.join(a['en_a'])}")
    return "\n".join(lines)


def write(day, rare, out, en_out):
    for p, _, _ in rare:
        assert "\u2014" not in json.dumps(p, ensure_ascii=False)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"day": day, "rare": [p for p, _, _ in rare], "common": []}, f, ensure_ascii=False, indent=1)
        f.write("\n")
    with open(en_out, "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# English layer for content/it/days/day{day}.json (written by scripts/it/gen_it_day{day}.py).\n\n")
        f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare))
        f.write("\n")
    print("written", out, en_out)
