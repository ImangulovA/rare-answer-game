"""Step 1: free lists. Per prompt: 3 models x 2 variants (plain, persona) x N calls; one call = one simulated
player listing 15 answers in recall order (temp 1.0). Plus one direct % estimate per model (temp 0) for the
10 answers with the best mean position (gives S_TOP). Resumable: keeps done calls in <out>/freelists_raw.json.
Usage: python freelists.py <day.json> <outdir> [N=40] [budget_usd=0.60]"""
import json, os, random, sys
from concurrent.futures import ThreadPoolExecutor
import common as C
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../research/rarity_pilot"))
from llm_survey import persona, SYS_BASE  # same personas as the pilot

day = json.load(open(sys.argv[1], encoding="utf-8")); out = sys.argv[2]
N = int(sys.argv[3]) if len(sys.argv) > 3 else 40
BUDGET = float(sys.argv[4]) if len(sys.argv) > 4 else 0.60
os.makedirs(out, exist_ok=True)
RAW = os.path.join(out, "freelists_raw.json")
done = json.load(open(RAW, encoding="utf-8")) if os.path.exists(RAW) else []
have = {(r["model"], r["pid"], r["variant"], r["k"]) for r in done if not r["text"].startswith("ERROR")}
done = [r for r in done if not r["text"].startswith("ERROR")]

def user_msg(p):
    return (f"Задание: «{C.task_text(p)}». Перечисли 15 ответов через запятую в том порядке, в каком они "
            "приходят тебе в голову. Только названия, без нумерации и пояснений.")

jobs = []
for _, p in C.prompts(day):
    for m in C.MODELS:
        for v in ("plain", "persona"):
            for k in range(N):
                if (m, p["id"], v, k) in have:
                    continue
                rng = random.Random(f"list|{m}|{p['id']}|{v}|{k}")
                sysm = SYS_BASE if v == "plain" else persona(rng) + " " + SYS_BASE
                jobs.append((m, p["id"], v, k, sysm, user_msg(p)))
total = len(jobs); n_done = [0]

def run(j):
    if C.spent[0] > BUDGET:
        return None
    text, cost = C.call(j[0], j[4], j[5])
    with C.lock:
        n_done[0] += 1
        if n_done[0] % 50 == 0 or n_done[0] == total:
            print(f"PROGRESS {n_done[0]}/{total} ${C.spent[0]:.3f}", flush=True)
    return {"model": j[0], "pid": j[1], "variant": j[2], "k": j[3], "text": text, "cost": cost}

with ThreadPoolExecutor(12) as ex:
    res = [r for r in ex.map(run, jobs) if r]
done += res
json.dump(done, open(RAW, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
errs = sum(r["text"].startswith("ERROR") for r in res)
print(f"list calls this run={len(res)} errors={errs} spent=${C.spent[0]:.4f} budget_hit={C.spent[0] > BUDGET}")
