"""Aggregate llm_freelist_raw.json (15-item recall lists) and llm_direct_raw.json (direct % estimates).
Per answer: mention rate (lists that contain it / all lists), mean position (absent = 16),
per-model mention counts; direct estimate per model. Output: llm_freelist_summary.json"""
import json, re
from collections import defaultdict
from items import PROMPTS
from analyze_survey import canon

raw = json.load(open("llm_freelist_raw.json", encoding="utf-8"))
direct = json.load(open("llm_direct_raw.json", encoding="utf-8"))
models = sorted({r["model"] for r in raw})
out = {}
for pkey, (prompt, items) in PROMPTS.items():
    rows = [r for r in raw if r["prompt"] == pkey and not r["text"].startswith("ERROR")]
    N = len(rows)
    pos = defaultdict(list); per_model = defaultdict(lambda: defaultdict(int)); others = defaultdict(int)
    lens = []
    for r in rows:
        seq = []
        for p in re.split(r"[,\n;]", r["text"]):
            if p.strip():
                c = canon(re.sub(r"^\d+[.)]\s*", "", p.strip()), items)
                if c not in seq:
                    seq.append(c)
        seq = seq[:15]; lens.append(len(seq))
        for i, c in enumerate(seq, 1):
            if c.startswith("other:"):
                others[c] += 1
            else:
                pos[c].append(i); per_model[c][r["model"]] += 1
    res = {}
    for a in items:
        p = pos.get(a, [])
        res[a] = {"mention_rate": len(p) / N, "mentions": len(p),
                  "mean_pos": (sum(p) + 16 * (N - len(p))) / N,
                  "by_model": {m: per_model[a].get(m, 0) for m in models}}
    est = {}
    for d in direct:
        if d["prompt"] != pkey:
            continue
        m = re.search(r"\{.*\}", d["text"], re.S)
        try:
            est[d["model"]] = json.loads(m.group(0)) if m else None
        except Exception:
            est[d["model"]] = None
    for a in items:
        res[a]["direct_pct"] = {m: (est.get(m) or {}).get(a) for m in models}
    out[pkey] = {"prompt": prompt, "n_lists": N, "mean_list_len": sum(lens) / N, "rows": res,
                 "top_others": dict(sorted(others.items(), key=lambda kv: -kv[1])[:20])}
json.dump(out, open("llm_freelist_summary.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for pkey, d in out.items():
    print(f"\n## {d['prompt']}  lists={d['n_lists']} mean_len={d['mean_list_len']:.1f}")
    print("answer".ljust(21), "ment  rate  meanpos | mentions by model (" + "/".join(m.split("/")[1] for m in models) + ") | direct % (same order)")
    for a, r in sorted(d["rows"].items(), key=lambda kv: kv[1]["mean_pos"]):
        print(a.ljust(21), f"{r['mentions']:>4} {r['mention_rate']:5.2f} {r['mean_pos']:6.2f} |",
              "/".join(str(r["by_model"][m]) for m in models), "|", "/".join(str(r["direct_pct"][m]) for m in models))
    print("others:", d["top_others"])
