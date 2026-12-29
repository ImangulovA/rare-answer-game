"""Proposed procedure: share s for every listed answer + golden-answer candidates.
Inputs: wiki_signals.json (median monthly ru.wiki views), llm_freelist_summary.json (mean position
in 15-item recall lists, absent = 16; direct % estimates for the top answer).
  w = (log V - log Vmin) / (log Vmax - log Vmin)        # wiki familiarity, 0..1
  l = (16 - meanpos) / 15                               # recall depth, 0..1
  F = (w + l) / 2
  log10 s_raw = log10 S_MIN + F * (log10 S_TOP - log10 S_MIN)
  S_TOP = median of the 3 models' direct % for the answer with the best mean position; S_MIN = 0.0005
  s = s_raw * min(1, 0.95 / sum(s_raw))                 # listed shares sum to <= 0.95
Golden candidates: 0 mentions in the free lists AND wiki median views in the bottom quartile of the list.
Output: blend_shares.json"""
import json, math, statistics

S_MIN = 0.0005
STEPS = [(0.40, 1), (0.25, 2), (0.16, 3), (0.10, 4), (0.063, 5), (0.04, 6), (0.025, 7), (0.016, 8),
         (0.01, 9), (0.0063, 10), (0.004, 11), (0.0025, 12), (0.0016, 13), (0.001, 14)]  # DESIGN.md § 3.2

def step(s):
    for lo, st in STEPS:
        if s >= lo:
            return st
    return 15

wiki = json.load(open("wiki_signals.json", encoding="utf-8"))
fl = json.load(open("llm_freelist_summary.json", encoding="utf-8"))
out = {}
for pkey in wiki:
    W = {a: r["median_month"] for a, r in wiki[pkey]["rows"].items()}
    R = fl[pkey]["rows"]
    lo, hi = math.log10(min(W.values())), math.log10(max(W.values()))
    top = min(R, key=lambda a: R[a]["mean_pos"])
    s_top = statistics.median(float(v) for v in R[top]["direct_pct"].values() if v is not None) / 100
    rows = {}
    for a in W:
        w = (math.log10(W[a]) - lo) / (hi - lo)
        l = (16 - R[a]["mean_pos"]) / 15
        F = (w + l) / 2
        rows[a] = {"views_median_month": W[a], "w": w, "mean_pos": R[a]["mean_pos"], "l": l, "F": F,
                   "s_raw": 10 ** (math.log10(S_MIN) + F * (math.log10(s_top) - math.log10(S_MIN)))}
    tot = sum(r["s_raw"] for r in rows.values())
    k = min(1.0, 0.95 / tot)
    q1 = sorted(W.values())[len(W) // 4]
    for a, r in rows.items():
        r["s"] = r["s_raw"] * k
        r["step"] = step(r["s"])
        r["golden_candidate"] = R[a]["mentions"] == 0 and W[a] < q1
    out[pkey] = {"prompt": wiki[pkey]["prompt"], "top": top, "s_top": s_top, "sum_raw": tot, "scale": k,
                 "wiki_q1_cutoff": q1, "rows": rows}
json.dump(out, open("blend_shares.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for pkey, d in out.items():
    print(f"\n## {d['prompt']}  S_TOP={d['s_top']:.3f} ({d['top']})  sum_raw={d['sum_raw']:.3f}  scale={d['scale']:.3f}  q1={d['wiki_q1_cutoff']}")
    for a, r in sorted(d["rows"].items(), key=lambda kv: -kv[1]["F"]):
        print(f"{a:21s} w={r['w']:.2f} l={r['l']:.2f} F={r['F']:.2f} s_raw={100*r['s_raw']:7.3f}% s={100*r['s']:7.3f}% step={r['step']:>2}"
              + ("  GOLDEN?" if r["golden_candidate"] else ""))
