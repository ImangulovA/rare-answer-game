"""Shared helpers for the rarity pipeline (method: research/rarity_methods_2026-12-21.md § 4)."""
import json, os, re, threading, time, urllib.error, urllib.request
import certifi; os.environ.setdefault("SSL_CERT_FILE", certifi.where())

MODELS = ["qwen/qwen3.8-flash", "deepseek/deepseek-v4.1-flash", "google/gemini-3.1-flash-lite"]
KEYFILE = "G:/My Drive/personal_projects/secrets/openrouter_dev_key.textClipping"

def norm(s):
    s = s.lower().replace("ё", "е")
    s = re.sub(r"[-‐‑–—]", " ", s)
    s = re.sub(r"[«»\"'`.,()\[\]!?:;/*]", "", s)
    return re.sub(r"\s+", " ", s).strip()

def prompts(day):
    return [("rare", p) for p in day["rare"]] + [("common", p) for p in day["common"]]

def task_text(p):
    return p["text"] + (f" ({p['note']})" if p.get("note") else "")

import snowballstemmer
_st = snowballstemmer.stemmer("russian")
STOP = {"в", "на", "с", "и", "по", "из", "за", "до", "от", "у", "о", "the", "a", "of"}

def stems(n):
    return frozenset(_st.stemWords([w for w in n.split() if w not in STOP]))

def forms(p):
    """(exact: normalized form -> canonical, by_stems: [(stem set, canonical)]) over canonical + every alias,
    with and without the prompt's strip words."""
    strip = {norm(w) for w in p.get("strip", [])}
    exact, by_stems = {}, []
    for a in p["answers"]:
        for f in [a["c"], *a.get("a", [])]:
            n = norm(f)
            for v in (n, " ".join(w for w in n.split() if w not in strip)):
                if v:
                    exact.setdefault(v, a["c"])
                    if stems(v):
                        by_stems.append((stems(v), a["c"]))
    return exact, by_stems

def match(item, p, fm):
    """exact form first; else the answer whose form's word stems are all in the item (most words wins; a tie
    between two answers = no match). Unmatched -> 'other:<form>'."""
    exact, by_stems = fm
    strip = {norm(w) for w in p.get("strip", [])}
    n = norm(re.sub(r"^\s*\d+[.)]\s*", "", item))
    n = re.sub(r"\s*\(.*$", "", n).strip()
    n2 = " ".join(w for w in n.split() if w not in strip)
    for v in (n, n2):
        if v in exact:
            return exact[v]
    if not n2:
        return None
    st = stems(n2)
    hits = [(len(fs), c) for fs, c in by_stems if fs and fs <= st]
    if hits:
        best = max(h[0] for h in hits)
        cs = {c for k, c in hits if k == best}
        if len(cs) == 1:
            return cs.pop()
    return "other:" + n2

lock = threading.Lock()
spent = [0.0]
_key = [None]

def call(model, sys_msg, user, max_tokens=200, temperature=1.0):
    if _key[0] is None:
        _key[0] = re.search(rb"sk-or-[A-Za-z0-9_\-]+", open(KEYFILE, "rb").read()).group(0).decode()
    body = {"model": model, "messages": [{"role": "system", "content": sys_msg}, {"role": "user", "content": user}],
            "temperature": temperature, "max_tokens": max_tokens, "reasoning": {"effort": "none"}, "usage": {"include": True}}
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {_key[0]}", "Content-Type": "application/json", "X-Title": "rare-answer-game-research"})
    err = ""
    for i in range(3):
        try:
            d = json.load(urllib.request.urlopen(req, timeout=60))
            cost = float((d.get("usage") or {}).get("cost") or 0)
            with lock:
                spent[0] += cost
            return (d["choices"][0]["message"].get("content") or "").strip(), cost
        except urllib.error.HTTPError as e:
            err = f"HTTP {e.code}: {e.read()[:200]!r}"
            if e.code in (400, 401, 402, 403, 404):
                return "ERROR " + err, 0.0
            time.sleep(2 * (i + 1))
        except Exception as e:
            err = repr(e); time.sleep(2 * (i + 1))
    return "ERROR " + err, 0.0
