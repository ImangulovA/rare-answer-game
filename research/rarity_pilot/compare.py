"""Rank of every answer under every method (1 = most familiar) + Spearman correlation of each method
with the free-list mean position. Output: compare_ranks.json"""
import json, statistics
from items import PROMPTS

wiki = json.load(open("wiki_signals.json", encoding="utf-8"))
ng = json.load(open("ngram_signals.json", encoding="utf-8"))
sv = json.load(open("llm_survey_summary.json", encoding="utf-8"))
fl = json.load(open("llm_freelist_summary.json", encoding="utf-8"))
bl = json.load(open("blend_shares.json", encoding="utf-8"))

def ranks(score):  # higher score = more familiar = rank 1; ties get the average rank
    items = sorted(score, key=lambda a: -score[a]); out = {}; i = 0
    while i < len(items):
        j = i
        while j + 1 < len(items) and score[items[j + 1]] == score[items[i]]:
            j += 1
        for k in range(i, j + 1):
            out[items[k]] = (i + j) / 2 + 1
        i = j + 1
    return out

def spearman(r1, r2):
    keys = list(r1); m1 = statistics.mean(r1[k] for k in keys); m2 = statistics.mean(r2[k] for k in keys)
    num = sum((r1[k] - m1) * (r2[k] - m2) for k in keys)
    den = (sum((r1[k] - m1) ** 2 for k in keys) * sum((r2[k] - m2) ** 2 for k in keys)) ** 0.5
    return num / den

out = {}
for pkey, (prompt, items) in PROMPTS.items():
    W = wiki[pkey]["rows"]; FR = fl[pkey]["rows"]; S = sv[pkey]["cells"]["ALL|ALL"]
    m = {
        "wiki_views_12m": {a: W[a]["views_12m"] for a in items},
        "wiki_median_month": {a: W[a]["median_month"] for a in items},
        "wiki_editions": {a: W[a]["wiki_editions"] for a in items},
        "wiki_incoming_links": {a: W[a]["incoming_links"] or 0 for a in items},
        "wiki_length": {a: W[a]["length"] for a in items},
        "ngram_ru2019": {a: ng[pkey]["rows"][a]["freq_per_million"] for a in items},
        "llm_survey_any": {a: S["any"].get(a, 0) for a in items},
        "llm_freelist_meanpos": {a: -FR[a]["mean_pos"] for a in items},
        "llm_direct_median": {a: statistics.median(float(v) for v in FR[a]["direct_pct"].values()) for a in items},
        "blend_F": {a: bl[pkey]["rows"][a]["F"] for a in items},
    }
    R = {k: ranks(v) for k, v in m.items()}
    rho = {k: spearman(R[k], R["llm_freelist_meanpos"]) for k in R}
    out[pkey] = {"prompt": prompt, "ranks": R, "spearman_vs_freelist": rho}
    print("\n##", prompt)
    print("method".ljust(22), "rho_vs_freelist", "  rank of: " + ("Ангара" if pkey == "river" else "Мадагаскар/Кабо-Верде"))
    for k in R:
        tag = R[k]["Ангара"] if pkey == "river" else f'{R[k]["Мадагаскар"]}/{R[k]["Кабо-Верде"]}'
        print(k.ljust(22), f"{rho[k]:+.2f}", "        ", tag)
json.dump(out, open("compare_ranks.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
