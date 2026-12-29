"""Merge the English layer content/en/day<N>_en.txt into content/days/day<N>.json (DESIGN § 3.5).

Usage (from the project folder):
    python scripts/add_en.py content/days/day1.json content/en/day1_en.txt

Amal 2026-12-20: one answer list and one set of shares for both languages, English answers also count in the
Russian edition. So the English layer only adds:
- prompt["en"] = {"text", "note", "hint", "golden", "rejectWhy"} (display texts for the English edition);
- answer["en"] = English display form;
- English aliases appended to answer["a"]; English service words to prompt["strip"]; English rejects to
  prompt["reject"].
Manual aliases that collide with another answer or a reject are errors; automatic ones (transliteration,
singular/plural, display without the bracketed part) are dropped silently on a collision.
Idempotent: running it again on a merged file gives the same file.
"""
import json
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")

TRANSLIT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "ж": "zh", "з": "z", "и": "i", "й": "y", "к": "k",
    "л": "l", "м": "m", "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u", "ф": "f",
    "х": "kh", "ц": "ts", "ч": "ch", "ш": "sh", "щ": "shch", "ъ": "", "ы": "y", "ь": "", "э": "e", "ю": "yu",
    "я": "ya", "ё": "yo",
}
VOWELS = set("аеёиоуыэюяьъ")


def norm(s):
    """Same as verify_day.normalise: lower case, ё->е, hyphens to spaces, punctuation out."""
    s = s.lower().replace("ё", "е")
    s = re.sub(r"[-\u2010\u2011\u2012\u2013\u2014_/]", " ", s)
    s = re.sub(r"[^\w\s]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def translit_word(w):
    low = w.lower()
    out = []
    for i, ch in enumerate(low):
        prev = low[i - 1] if i > 0 else ""
        nxt = low[i + 1] if i + 1 < len(low) else ""
        if ch == "е":
            out.append("ye" if (i == 0 or prev in VOWELS) else "e")
        elif ch == "ь" and nxt == "и":
            out.append("y")
        elif ch in ("и", "ы") and nxt == "й" and i + 2 == len(low):
            out.append("y")  # -ий / -ый at the end -> -y (Kamensk-Uralsky)
        elif ch == "й" and prev in ("и", "ы") and i + 1 == len(low):
            out.append("")
        elif ch in TRANSLIT:
            out.append(TRANSLIT[ch])
        else:
            out.append(ch)
    res = "".join(out)
    if w[:1].isupper():
        res = res[:1].upper() + res[1:]
    return res


def translit(s):
    return re.sub(r"[А-Яа-яЁё]+", lambda m: translit_word(m.group(0)), s)


def loose(s):
    """A second spelling players often use: kh->h, yu->iu, ya->ia, yo->e, ye->e, shch->sch, -y ending -> -iy."""
    t = s.lower()
    for a, b in (("shch", "sch"), ("kh", "h"), ("yu", "iu"), ("ya", "ia"), ("yo", "e"), ("ye", "e")):
        t = t.replace(a, b)
    return t


def ending_variants(s):
    t = s.lower()
    out = []
    if re.search(r"[^aeiou]y\b", t):
        out.append(re.sub(r"([^aeiou])y\b", r"\1iy", t))
        out.append(re.sub(r"([^aeiou])y\b", r"\1yy", t))
    return out


def plural_variant(s):
    words = s.lower().split(" ")
    w = words[-1]
    if not w.isalpha():
        return None
    if w.endswith("ies"):
        w2 = w[:-3] + "y"
    elif w.endswith(("ches", "shes", "xes", "sses")):
        w2 = w[:-2]
    elif w.endswith("s") and not w.endswith("ss"):
        w2 = w[:-1]
    elif w.endswith("y") and len(w) > 1 and w[-2] not in "aeiou":
        w2 = w[:-1] + "ies"
    elif w.endswith(("ch", "sh", "x", "s")):
        w2 = w + "es"
    else:
        w2 = w + "s"
    return " ".join(words[:-1] + [w2])


def parse(path):
    blocks = {}
    cur = None
    for raw in open(path, encoding="utf-8"):
        line = raw.rstrip("\n")
        if line.startswith("## "):
            cur = {"answers": {}, "why": {}, "strip": [], "reject": [], "auto": "", "plural": False}
            blocks[line[3:].strip()] = cur
            continue
        if not line.strip() or line.startswith("#"):
            continue
        m = re.match(r"^(text|note|hint|golden|strip|reject|why|auto|plural):\s*(.*)$", line)
        if m and "|" not in line:
            key, val = m.group(1), m.group(2).strip()
            if key in ("strip", "reject"):
                cur[key] += [x.strip().lower() for x in val.split(",") if x.strip()]
            elif key == "why":
                k, v = val.split("=", 1)
                cur["why"][k.strip().lower()] = v.strip()
            elif key == "plural":
                cur["plural"] = val == "yes"
            else:
                cur[key] = val
            continue
        parts = [p.strip() for p in line.split("|")]
        if len(parts) != 3:
            raise SystemExit(f"bad line: {line}")
        ru, en, al = parts
        if ru in cur["answers"]:
            raise SystemExit(f"duplicate answer line: {ru}")
        cur["answers"][ru] = (en, [a.strip().lower() for a in al.split(",") if a.strip()])
    return blocks


def merge(day, blocks):
    errors = []
    for mode in ("rare", "common"):
        for p in day[mode]:
            b = blocks.get(p["id"])
            if b is None:
                errors.append(f"{p['id']}: no English block")
                continue
            if not b.get("text"):
                errors.append(f"{p['id']}: no English text")
            en = {"text": b.get("text", "")}
            for k in ("note", "hint"):
                if b.get(k):
                    en[k] = b[k]
            if p.get("golden"):
                if not b.get("golden"):
                    errors.append(f"{p['id']}: golden has no English why")
                en["golden"] = b.get("golden", "")
            if b["why"]:
                en["rejectWhy"] = b["why"]
            p["en"] = en
            for w in b["strip"]:
                if w not in p["strip"]:
                    p["strip"].append(w)
            owner = {}
            for i, a in enumerate(p["answers"]):
                for f in [a["c"]] + a["a"]:
                    owner.setdefault(norm(f), i)
            rejects = {norm(r) for r in p["reject"]}
            for r in b["reject"]:
                if norm(r) in owner:
                    errors.append(f"{p['id']}: English reject '{r}' equals an answer")
                elif norm(r) not in rejects:
                    p["reject"].append(r)
                    rejects.add(norm(r))
            known = {a["c"] for a in p["answers"]}
            for ru in b["answers"]:
                if ru not in known:
                    errors.append(f"{p['id']}: '{ru}' is not an answer of the prompt")

            def add(i, form, manual):
                k = norm(form)
                if not k:
                    return
                if k in rejects:
                    if manual:
                        errors.append(f"{p['id']}: alias '{form}' is a reject")
                    return
                if k in owner and owner[k] != i:
                    if manual:
                        errors.append(f"{p['id']}: alias '{form}' of {p['answers'][i]['c']} "
                                      f"belongs to {p['answers'][owner[k]]['c']}")
                    return
                if k not in owner:
                    owner[k] = i
                    p["answers"][i]["a"].append(form.lower())

            for i, a in enumerate(p["answers"]):
                line = b["answers"].get(a["c"])
                if line is None and b["auto"] != "translit" and re.search(r"[А-Яа-яЁё]", a["c"]):
                    errors.append(f"{p['id']}: no English line for '{a['c']}'")
                tr = translit(a["c"])
                display = line[0] if line and line[0] else tr
                a["en"] = display
                add(i, display, False)
                for al in (line[1] if line else []):
                    add(i, al, True)
                short = re.sub(r"\s*\(.*?\)\s*", " ", display).strip()
                for auto in [short, tr, loose(tr), loose(short)] + ending_variants(tr):
                    add(i, auto, False)
                if b["plural"]:
                    pv = plural_variant(norm(short))
                    if pv:
                        add(i, pv, False)
    return errors


def main():
    day_path, en_path = sys.argv[1], sys.argv[2]
    day = json.load(open(day_path, encoding="utf-8"))
    errors = merge(day, parse(en_path))
    if errors:
        print("\n".join(errors))
        raise SystemExit(1)
    with open(day_path, "w", encoding="utf-8", newline="\n") as f:
        json.dump(day, f, ensure_ascii=False, indent=1)
        f.write("\n")
    n = sum(len(p["answers"]) for m in ("rare", "common") for p in day[m])
    print(f"ok: {n} answers have an English form")


if __name__ == "__main__":
    main()
