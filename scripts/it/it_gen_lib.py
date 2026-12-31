"""Shared helpers for the IT Edition day generators (scripts/it/gen_it_day<N>.py).

Same logic as the helpers of scripts/gen_day12.py (answer line format, share rescale, golden, en_block), with:
- `P(...)` builds one rare prompt (RU base + EN layer) from one answer block and one table of reject reasons;
- the standard judge-hint sentences are appended automatically;
- an alias/canonical collision between two answers is a hard error here, before add_en.py / verify run.

Answer line: Ru | ru aliases | share | En | en aliases   (share may be empty -> default tail share).
"""
import json
import math
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

HINT_RU = " Названия по-русски и по-английски засчитываются одинаково."
HINT_EN = " Russian and English names count the same."


def norm(s):
    s = s.lower().replace("ё", "е")
    s = re.sub(r"[-‐‑–—_]", " ", s)
    s = re.sub(r"[^\w\s]", "", s)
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
        out.append({
            "c": p[0],
            "a": [a.strip().lower() for a in p[1].split(",") if a.strip()],
            "s": float(p[2]) if p[2] else default,
            "en": p[3],
            "en_a": [a.strip().lower() for a in p[4].split(",") if a.strip()],
        })
    return out


def P(pid, text, note, en_text, en_note, strip, en_strip, block, rows, hint, en_hint, golden, default=0.0005):
    """rows: (key, ru_reason, en_reason) or (ru_key, ru_reason, en_key, en_reason)."""
    ans = parse(block, default)
    seen, owner, answers = set(), {}, []
    for a in ans:
        nc = norm(a["c"])
        if nc in seen:
            raise SystemExit(f"{pid}: duplicate canonical {a['c']}")
        seen.add(nc)
        mine = {nc}
        keep = []
        for x in a["a"]:
            if norm(x) not in mine:
                mine.add(norm(x))
                keep.append(x)
        for f in mine | {norm(a["en"]) if a["en"] else nc} | {norm(x) for x in a["en_a"]}:
            if f in owner and owner[f] != a["c"]:
                raise SystemExit(f"{pid}: form «{f}» of «{a['c']}» collides with «{owner[f]}»")
            owner[f] = a["c"]
        answers.append({"c": a["c"], "a": keep, "s": a["s"]})
    tot = sum(a["s"] for a in answers)
    if tot > 0.93:
        f = 0.93 / tot
        for a in answers:
            a["s"] = float(f"{a['s'] * f:.3g}")
    bands = [0, 0, 0, 0]
    for a in answers:
        st = step(a["s"])
        bands[0 if st <= 3 else 1 if st <= 8 else 2 if st <= 12 else 3] += 1
    lead = max(answers, key=lambda a: a["s"])
    gc, gru, gen = golden
    g = next(a for a in answers if a["c"] == gc)
    if step(g["s"]) < 13:
        raise SystemExit(f"{pid}: golden «{gc}» step {step(g['s'])} < 13")
    print(pid, len(answers), f"sum {tot:.3f}", "bands", bands, "lead", lead["c"], lead["s"], f"golden {gc} step {step(g['s'])}")
    reject, why, en_reject, en_why = [], {}, [], {}
    for r in rows:
        if len(r) == 3:
            k, ru, en = r
            ek = k
        else:
            k, ru, ek, en = r
        reject.append(k)
        why[k] = ru
        if norm(ek) != norm(k):
            en_reject.append(ek)
        en_why[ek] = en
    p = {"id": pid, "text": text, "note": note, "strip": strip, "answers": answers, "reject": reject,
         "golden": {"c": gc, "why": gru}, "judgeHint": hint + HINT_RU, "rejectWhy": why}
    en = {"text": en_text, "note": en_note, "hint": en_hint + HINT_EN, "strip": ", ".join(en_strip),
          "reject": ", ".join(en_reject), "why": en_why, "golden": gen}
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


def write_day(day, rare, out, en_out, generator):
    for p, _, _ in rare:
        for k, v in p.items():
            if "\u2014" in json.dumps(v, ensure_ascii=False):
                raise SystemExit(f"{p['id']}: em-dash in {k}")
    data = {"day": day, "rare": [p for p, _, _ in rare], "common": []}
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    with open(en_out, "w", encoding="utf-8", newline="\n") as f:
        f.write(f"# English layer for content/it/days/day{day}.json (written by scripts/it/{generator}; format: see content/en/day0_en.txt).\n\n")
        f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare))
        f.write("\n")
    print("written", out, en_out)
