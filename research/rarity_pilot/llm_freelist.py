"""Two more LLM methods (reuses call() and the key handling from llm_survey.py):
A) free listing: one call = one simulated person listing 15 answers in recall order (temp 1.0,
   plain and persona variants). Category-norm style: mention rate + mean position.
B) direct estimate (baseline = today's way): the model sees the candidate list and estimates
   the share of players naming each one first (temp 0, one call per model).
Usage: python llm_freelist.py <n_per_cell> model ...   Output: llm_freelist_raw.json, llm_direct_raw.json"""
import json, random, sys
from concurrent.futures import ThreadPoolExecutor
import llm_survey as S
from items import PROMPTS

def build_list(prompt, variant, rng):
    sys_msg = S.SYS_BASE if variant == "plain" else S.persona(rng) + " " + S.SYS_BASE
    user = (f"Задание: «{prompt}». Перечисли 15 ответов через запятую в том порядке, в каком они "
            "приходят тебе в голову. Только названия, без нумерации и пояснений.")
    return sys_msg, user

def main():
    n = int(sys.argv[1]); models = sys.argv[2:]
    jobs = []
    for model in models:
        for pkey, (prompt, _) in PROMPTS.items():
            for variant in ("plain", "persona"):
                for k in range(n):
                    rng = random.Random(f"list|{model}|{pkey}|{variant}|{k}")
                    jobs.append((model, pkey, variant, k) + build_list(prompt, variant, rng))
    def run(j):
        if S.spent[0] > S.BUDGET:
            return None
        text, cost = S.call(j[0], j[4], j[5], max_tokens=200)
        return {"model": j[0], "prompt": j[1], "variant": j[2], "k": j[3], "system": j[4], "text": text, "cost": cost}
    with ThreadPoolExecutor(8) as ex:
        res = [r for r in ex.map(run, jobs) if r]
    json.dump(res, open("llm_freelist_raw.json", "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    dres = []
    for model in models:
        for pkey, (prompt, items) in PROMPTS.items():
            text, cost = S.call(model, "Ты аккуратный аналитик.", direct_user(prompt, items), max_tokens=400, temperature=0)
            dres.append({"model": model, "prompt": pkey, "text": text, "cost": cost})
    json.dump(dres, open("llm_direct_raw.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"list calls={len(res)} errors={sum(r['text'].startswith('ERROR') for r in res)} "
          f"direct calls={len(dres)} spent_this_run=${S.spent[0]:.4f}")
    print(res[0]["text"][:300]); print(dres[0]["text"][:400])

def direct_user(prompt, items):
    return (f"В онлайн-викторине русскоязычным взрослым игрокам дают задание «{prompt}» и 30 секунд; "
            "каждый пишет один ответ, первый, что приходит в голову. Оцени, какая доля игроков (в процентах) "
            "напишет каждый из ответов ниже; остальные проценты уйдут на ответы не из списка. "
            "Верни только JSON-объект {ответ: процент}.\nОтветы: " + ", ".join(items))

if __name__ == "__main__":
    main()
