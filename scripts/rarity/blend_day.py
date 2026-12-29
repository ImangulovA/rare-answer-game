"""Step 3: blend free lists + wiki into shares (research/rarity_methods_2026-12-21.md § 4а-4б).
  mentions / mean_pos from <out>/freelists_raw.json (absent = 16);  l = (16 - mean_pos) / 15
  w = (log V - log Vmin) / (log Vmax - log Vmin) over answers with a wiki title; F = (w + l) / 2, or F = l without wiki
  S_TOP = median of the 3 models' direct % for the best-mean_pos answer (<out>/direct.json, asked once; common capped at 0.40)
  log10 s_raw = log10 S_MIN + F * (log10 S_TOP - log10 S_MIN), S_MIN = 0.0005;  s = s_raw * min(1, CAP / sum s_raw), CAP = 0.93
  F is divided by the prompt's max F, so the best answer gets exactly S_TOP (the pilot had F = 1 there by construction)
  common prompts only: the floor S_MIN is raised (bisection, log scale) until the sum is CAP * coverage, coverage = share
  of lists whose FIRST item is a listed answer; order and the leader's S_TOP stay. Rare prompts: S_MIN fixed, CAP only.
  golden candidate (rare): 0 mentions AND wiki median below the prompt's lower quartile AND step >= 13
Usage: python blend_day.py <day.json> <outdir>   Output: <outdir>/shares.json, blend_table.txt, others.txt"""
import json, math, os, re, statistics, sys
from collections import defaultdict, Counter
import common as C

S_MIN, CAP, COMMON_TOP_MAX = 0.0005, 0.93, 0.40
step = lambda s: min(15, max(1, math.floor(-5 * math.log10(s))))
day = json.load(open(sys.argv[1], encoding="utf-8")); out = sys.argv[2]
raw = [r for r in json.load(open(os.path.join(out, "freelists_raw.json"), encoding="utf-8")) if not r["text"].startswith("ERROR")]
wiki = json.load(open(os.path.join(out, "wiki.json"), encoding="utf-8")) if os.path.exists(os.path.join(out, "wiki.json")) else {}
DPATH = os.path.join(out, "direct.json")
direct = json.load(open(DPATH, encoding="utf-8")) if os.path.exists(DPATH) else {}

def direct_user(p, items):
    return (f"В онлайн-викторине русскоязычным взрослым игрокам дают задание «{C.task_text(p)}» и 30 секунд; "
            "каждый пишет один ответ, первый, что приходит в голову. Оцени, какая доля игроков (в процентах) "
            "напишет каждый из ответов ниже; остальные проценты уйдут на ответы не из списка. "
            "Верни только JSON-объект {ответ: процент}.\nОтветы: " + ", ".join(items))

shares, table, others_txt = {}, [], []
for mode, p in C.prompts(day):
    pid = p["id"]; fm = C.forms(p)
    rows = [r for r in raw if r["pid"] == pid]; N = len(rows)
    pos = defaultdict(list); others = Counter(); first_hit = 0
    for r in rows:
        seq = []
        for part in re.split(r"[,\n;]", r["text"]):
            if part.strip():
                c = C.match(part, p, fm)
                if c and c not in seq:
                    seq.append(c)
        first_hit += bool(seq) and not seq[0].startswith("other:")
        for i, c in enumerate(seq[:15], 1):
            (others.update([c[6:]]) if c.startswith("other:") else pos[c].append(i))
    mp = {a["c"]: (sum(pos[a["c"]]) + 16 * (N - len(pos[a["c"]]))) / N for a in p["answers"]}
    ranked = sorted(mp, key=mp.get)
    if pid not in direct:
        direct[pid] = {}
        for m in C.MODELS:
            text, _ = C.call(m, "Ты аккуратный аналитик.", direct_user(p, ranked[:10]), max_tokens=400, temperature=0)
            mm = re.search(r"\{.*\}", text, re.S)
            try:
                direct[pid][m] = json.loads(mm.group(0)) if mm else None
            except Exception:
                direct[pid][m] = None
        json.dump(direct, open(DPATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    top = ranked[0]
    ests = [float(v) for d in direct[pid].values() if d for k, v in d.items() if C.norm(k) == C.norm(top) and v is not None]
    s_top = statistics.median(ests) / 100 if ests else 0.25
    if mode == "common":
        s_top = min(s_top, COMMON_TOP_MAX)
    W = {c: v["median_month"] for c, v in wiki.get(pid, {}).items() if v["title"] and v["median_month"]}
    lo, hi = (math.log10(min(W.values())), math.log10(max(W.values()))) if W else (0, 1)
    q1 = sorted(W.values())[len(W) // 4] if W else None
    res = {}
    for a in p["answers"]:
        c = a["c"]; l = (16 - mp[c]) / 15
        w = (math.log10(W[c]) - lo) / (hi - lo) if c in W and hi > lo else None
        F = (w + l) / 2 if w is not None else l
        res[c] = {"mentions": len(pos[c]), "mean_pos": mp[c], "l": l, "w": w, "views": W.get(c), "F": F,
                  "s_raw": 10 ** (math.log10(S_MIN) + F * (math.log10(s_top) - math.log10(S_MIN)))}
    fmax = max(r["F"] for r in res.values())
    for r in res.values():
        r["F"] /= fmax
    cov = first_hit / N
    shape = lambda floor: {c: 10 ** (math.log10(floor) + r["F"] * (math.log10(s_top) - math.log10(floor))) for c, r in res.items()}
    raw_s = shape(S_MIN)
    if mode == "common" and sum(raw_s.values()) < CAP * cov:
        lo_f, hi_f = math.log10(S_MIN), math.log10(s_top)
        for _ in range(60):
            mid = (lo_f + hi_f) / 2
            if sum(shape(10 ** mid).values()) < CAP * cov:
                lo_f = mid
            else:
                hi_f = mid
        raw_s = shape(10 ** lo_f)
    for c in res:
        res[c]["s_raw"] = raw_s[c]
    tot = sum(raw_s.values()); k = min(1.0, CAP / tot)
    for c, r in res.items():
        r["s"] = float(f"{r['s_raw'] * k:.3g}"); r["step"] = step(r["s"])
        r["golden_cand"] = mode == "rare" and r["mentions"] == 0 and q1 is not None and c in W and W[c] < q1 and r["step"] >= 13
    shares[pid] = {c: r["s"] for c, r in res.items()}
    bands = [sum(1 for r in res.values() if lo_ <= r["step"] <= hi_) for lo_, hi_ in ((1, 3), (4, 8), (9, 12), (13, 15))]
    g = (p.get("golden") or {}).get("c")
    table.append(f"\n## {pid} {p['text']}  lists={N} S_TOP={s_top:.3f} ({top}) sum_raw={tot:.3f} coverage1={cov:.2f} scale={k:.3f} sum={sum(r["s"] for r in res.values()):.3f} bands={bands}"
                 + (f" golden={g} step={res[g]['step']} mentions={res[g]['mentions']} cand={res[g]['golden_cand']}" if g in res else ""))
    for c, r in sorted(res.items(), key=lambda kv: -kv[1]["F"]):
        table.append(f"{c[:24]:24s} ment={r['mentions']:>3} pos={r['mean_pos']:5.2f} w={'  - ' if r['w'] is None else f'{r[chr(119)]:.2f}'}"
                     f" views={r['views'] or '-':>6} F={r['F']:.2f} s={100 * r['s']:7.3f}% step={r['step']:>2}" + ("  GOLDEN?" if r["golden_cand"] else ""))
    others_txt.append(f"\n## {pid} {p['text']}  lists={N}\n" + ", ".join(f"{o} {n}" for o, n in others.most_common(40)))
json.dump(shares, open(os.path.join(out, "shares.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
open(os.path.join(out, "blend_table.txt"), "w", encoding="utf-8").write("\n".join(table) + "\n")
open(os.path.join(out, "others.txt"), "w", encoding="utf-8").write("\n".join(others_txt) + "\n")
print("\n".join(l for l in table if l.startswith("\n##")))
print(f"direct spent ${C.spent[0]:.4f}")
