"""Validate a day file of «Krillioner? IT Edition» (rare only).

Usage (from the project folder):
    python scripts/it/verify_it_day.py content/it/days/day1.json

Checks (docs/BUILD_SPEC.md section 1, docs/DESIGN.md sections 3.2, 5.1, 6):
- schema: top-level keys, 7 rare + 7 common prompts, prompt keys and types;
- id pattern d<day><r|c><n>, matching the file's day and mode, unique;
- shares in (0, 1], sum per prompt <= 0.95;
- rare prompts: at least one answer in each step band 1-3, 4-8, 9-12, 13-15,
  step = clamp(floor(-5 * log10(s)), 1, 15);
- rare golden present in answers; common golden is null;
- aliases lower case; no alias/canonical collision between different answers
  of one prompt after normalisation;
- no reject entry equal to any answer or alias after normalisation;
- warnings: pairs of forms of different answers within the Levenshtein
  tolerance of DESIGN 5.1 (<= 4 chars: 0, 5..8: 1, >= 9: 2), common-mode
  leader share above 0.40, normalised length outside 2..60.

Exit code 1 if any error.
"""
import json
import math
import re
import sys

PROMPT_KEYS = {"id", "text", "note", "strip", "answers", "reject", "golden", "judgeHint", "rejectWhy"}
ANSWER_KEYS = {"c", "a", "s", "en"}
EN_KEYS = {"text", "note", "hint", "golden", "rejectWhy"}
BANDS = [(1, 3), (4, 8), (9, 12), (13, 15)]
SUM_CAP = 0.95
COMMON_LEADER_TARGET = 0.40


def normalise(s):
    """DESIGN 5.1 step 1 without the strip words: lower case, ё->е, punctuation out, spaces collapsed."""
    s = s.lower().replace("ё", "е")
    s = re.sub(r"[-\u2010\u2011\u2012\u2013\u2014]", " ", s)
    s = re.sub(r"[^\w\s]", "", s)
    s = s.replace("_", " ")
    return re.sub(r"\s+", " ", s).strip()


def step(share):
    return max(1, min(15, math.floor(-5 * math.log10(share) + 1e-9)))


def tolerance(length):
    if length <= 4:
        return 0
    if length <= 8:
        return 1
    return 2


def levenshtein(a, b, limit):
    """Distance, or limit + 1 once it is certain to exceed limit."""
    if abs(len(a) - len(b)) > limit:
        return limit + 1
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i] + [0] * len(b)
        best = cur[0]
        for j, cb in enumerate(b, 1):
            cur[j] = min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb))
            best = min(best, cur[j])
        if best > limit:
            return limit + 1
        prev = cur
    return prev[-1]


def check_prompt(p, mode, day, errors, warnings, seen_ids):
    pid = p.get("id", "?") if isinstance(p, dict) else "?"
    where = f"{mode}/{pid}"
    if not isinstance(p, dict):
        errors.append(f"{where}: prompt is not an object")
        return
    keys = set(p)
    if "en" in keys:
        en = p["en"]
        if not isinstance(en, dict) or not isinstance(en.get("text"), str) or not en["text"]:
            errors.append(f"{where}: en.text missing")
        elif set(en) - EN_KEYS:
            errors.append(f"{where}: en has extra keys {sorted(set(en) - EN_KEYS)}")
        if p.get("golden") and not en.get("golden"):
            errors.append(f"{where}: en.golden missing")
        keys = keys - {"en"}
    else:
        errors.append(f"{where}: no English layer (scripts/add_en.py)")
    if keys != PROMPT_KEYS:
        errors.append(f"{where}: keys differ from spec: missing {sorted(PROMPT_KEYS - keys)}, extra {sorted(keys - PROMPT_KEYS)}")
    why = p.get("rejectWhy", {})
    if not isinstance(why, dict) or any(k not in p.get("reject", []) or not isinstance(v, str) or not v for k, v in why.items()):
        errors.append(f"{where}: rejectWhy must map entries of reject to non-empty text")
    m = re.fullmatch(r"i(\d+)([rc])([1-9]\d*)", str(pid))
    if not m:
        errors.append(f"{where}: id does not match i<day><r|c><n>")
    else:
        if int(m.group(1)) != day:
            errors.append(f"{where}: id day {m.group(1)} != file day {day}")
        if m.group(2) != mode[0]:
            errors.append(f"{where}: id mode letter {m.group(2)} does not match mode {mode}")
    if pid in seen_ids:
        errors.append(f"{where}: duplicate id")
    seen_ids.add(pid)

    for k in ("text", "note", "judgeHint"):
        if not isinstance(p.get(k), str):
            errors.append(f"{where}: {k} must be a string")
    if not p.get("text"):
        errors.append(f"{where}: empty text")
    for k in ("strip", "reject"):
        v = p.get(k)
        if not isinstance(v, list) or not all(isinstance(x, str) for x in v):
            errors.append(f"{where}: {k} must be a list of strings")
    if "\u2014" in json.dumps(p, ensure_ascii=False):
        errors.append(f"{where}: contains an em-dash")

    answers = p.get("answers")
    if not isinstance(answers, list) or not answers:
        errors.append(f"{where}: answers must be a non-empty list")
        return

    total = 0.0
    owner = {}  # normalised form -> answer index
    forms = []  # (normalised form, answer index)
    steps = []
    for i, a in enumerate(answers):
        aw = f"{where} answer #{i}"
        if not isinstance(a, dict) or set(a) != ANSWER_KEYS:
            errors.append(f"{aw}: answer keys must be exactly c, a, s, en")
            continue
        c, al, s = a["c"], a["a"], a["s"]
        aw = f"{where} «{c}»"
        if not isinstance(c, str) or not c.strip():
            errors.append(f"{aw}: empty canonical form")
            continue
        if not isinstance(al, list) or not all(isinstance(x, str) for x in al):
            errors.append(f"{aw}: aliases must be a list of strings")
            al = []
        if not isinstance(s, (int, float)) or isinstance(s, bool) or not (0 < s <= 1):
            errors.append(f"{aw}: share {s!r} not in (0, 1]")
            continue
        total += s
        steps.append(step(s))
        for x in al:
            if x != x.lower():
                errors.append(f"{aw}: alias «{x}» is not lower case")
        for f in [c] + al:
            n = normalise(f)
            if not 2 <= len(n) <= 60:
                warnings.append(f"{aw}: form «{f}» normalises to length {len(n)} (outside 2..60)")
            if n in owner and owner[n] != i:
                errors.append(f"{aw}: form «{f}» collides with «{answers[owner[n]]['c']}»")
            elif n not in owner:
                owner[n] = i
                forms.append((n, i))

    if total > SUM_CAP + 1e-9:
        errors.append(f"{where}: share sum {total:.4f} > {SUM_CAP}")

    if mode == "rare":
        for lo, hi in BANDS:
            if not any(lo <= st <= hi for st in steps):
                errors.append(f"{where}: no answer in step band {lo}-{hi}")
        g = p.get("golden")
        if not isinstance(g, dict) or set(g) != {"c", "why"} or not all(isinstance(g.get(k), str) and g.get(k) for k in ("c", "why")):
            errors.append(f"{where}: golden must be {{c, why}} with non-empty strings")
        elif normalise(g["c"]) not in owner:
            errors.append(f"{where}: golden «{g['c']}» is not among the answers")
    else:
        if p.get("golden") is not None:
            errors.append(f"{where}: golden must be null in common mode")
        shares = [a["s"] for a in answers if isinstance(a, dict) and isinstance(a.get("s"), (int, float))]
        if shares and max(shares) > COMMON_LEADER_TARGET:
            warnings.append(f"{where}: leader share {max(shares)} > target {COMMON_LEADER_TARGET} (DESIGN 3.6, not a gate)")

    for r in p.get("reject", []) if isinstance(p.get("reject"), list) else []:
        n = normalise(r)
        if n in owner:
            errors.append(f"{where}: reject «{r}» equals a form of «{answers[owner[n]]['c']}»")

    for x in range(len(forms)):
        nx, ix = forms[x]
        for y in range(x + 1, len(forms)):
            ny, iy = forms[y]
            if ix == iy:
                continue
            tol = tolerance(max(len(nx), len(ny)))
            if tol and levenshtein(nx, ny, tol) <= tol:
                warnings.append(f"{where}: «{nx}» ({answers[ix]['c']}) and «{ny}» ({answers[iy]['c']}) within Levenshtein {tol}")


def main(path):
    errors, warnings = [], []
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    if not isinstance(data, dict) or set(data) != {"day", "rare", "common"}:
        print("ERROR: top level must have exactly the keys day, rare, common")
        return 1
    day = data["day"]
    if not isinstance(day, int) or isinstance(day, bool) or day < 0:
        errors.append("day must be a non-negative integer")
        day = -1
    seen = set()
    counts = {}
    for mode in ("rare", "common"):
        prompts = data[mode]
        need = 7 if mode == "rare" else 0
        if not isinstance(prompts, list) or len(prompts) != need:
            errors.append(f"{mode}: must be a list of {need} prompts")
            prompts = prompts if isinstance(prompts, list) else []
        for p in prompts:
            check_prompt(p, mode, day, errors, warnings, seen)
            if isinstance(p, dict):
                counts[p.get("id")] = len(p.get("answers") or [])
        nums = sorted(int(re.sub(r"^i\d+[rc]", "", p["id"])) for p in prompts
                      if isinstance(p, dict) and re.fullmatch(r"i\d+[rc]\d+", str(p.get("id"))))
        if nums and nums != list(range(1, len(prompts) + 1)):
            errors.append(f"{mode}: prompt numbers {nums} are not 1..{len(prompts)}")

    print(f"{path}: day {data.get('day')}")
    print("answers per prompt: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
    for w in warnings:
        print("WARNING:", w)
    for e in errors:
        print("ERROR:", e)
    print(f"{len(errors)} error(s), {len(warnings)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
