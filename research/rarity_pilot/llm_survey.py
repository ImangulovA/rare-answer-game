"""Method: LLM simulated survey. Each call = one simulated player who types up to 3 answers
in the order they come to mind. Counted: first answer (first-recall share) and any mention.
Variants: plain (no persona) and persona (random age/occupation/city, cities weighted by
rough population; weights are unverified). temperature 1.0, reasoning off.
Usage: python llm_survey.py <n_per_cell> [model ...]   Output: llm_survey_raw.json (appends)."""
import json, os, random, re, sys, time, threading
import urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor
import certifi; os.environ.setdefault("SSL_CERT_FILE", certifi.where())
from items import PROMPTS

KEYFILE = "G:/My Drive/personal_projects/secrets/openrouter_dev_key.textClipping"
KEY = re.search(rb"sk-or-[A-Za-z0-9_\-]+", open(KEYFILE, "rb").read()).group(0).decode()
BUDGET = 0.40  # USD, hard stop for this script
OUT = "llm_survey_raw.json"

CITIES = [("Москва", 13), ("Санкт-Петербург", 5.6), ("Новосибирск", 1.6), ("Екатеринбург", 1.5),
          ("Казань", 1.3), ("Нижний Новгород", 1.2), ("Красноярск", 1.2), ("Челябинск", 1.2),
          ("Самара", 1.1), ("Уфа", 1.1), ("Ростов-на-Дону", 1.1), ("Краснодар", 1.1),
          ("Омск", 1.1), ("Воронеж", 1.0), ("Пермь", 1.0), ("Волгоград", 1.0), ("Иркутск", 0.6),
          ("Хабаровск", 0.6), ("Тюмень", 0.85), ("Ярославль", 0.6), ("Вологда", 0.3),
          ("Архангельск", 0.3), ("Якутск", 0.36), ("небольшой город в средней полосе России", 8),
          ("Берлин (переехал из России)", 1.0), ("Тбилиси (переехал из России)", 0.5),
          ("Алматы", 1.0), ("Минск", 1.0), ("Израиль, Хайфа (переехал из России)", 0.7)]
JOBS = ["бухгалтер", "программист", "учитель", "менеджер по продажам", "студент", "врач",
        "инженер", "пенсионер", "дизайнер", "водитель", "юрист", "продавец", "маркетолог", "медсестра"]

def persona(rng):
    city = rng.choices([c for c, _ in CITIES], [w for _, w in CITIES])[0]
    job = rng.choice(JOBS)
    age = rng.randint(60, 75) if job == "пенсионер" else rng.randint(18, 24) if job == "студент" else rng.randint(23, 62)
    return (f"Возраст: {age}. Работа: {job}. Где живёшь: {city}. "
            "Ты любишь викторины, но ничего специально не готовил.")

SYS_BASE = ("Ты играешь в онлайн-викторину. На задание есть 30 секунд, нужно быстро напечатать ответ. "
            "Пиши то, что первым приходит в голову, без подсказок и без поиска.")

def build(prompt, variant, rng):
    sys_msg = SYS_BASE if variant == "plain" else persona(rng) + " " + SYS_BASE
    user = (f"Задание: «{prompt}». Напиши до 3 ответов через запятую, в том порядке, "
            "в каком они приходят тебе в голову. Только названия, без пояснений.")
    return sys_msg, user

lock = threading.Lock()
spent = [0.0]

def call(model, sys_msg, user, max_tokens=60, temperature=1.0):
    body = {"model": model, "messages": [{"role": "system", "content": sys_msg}, {"role": "user", "content": user}],
            "temperature": temperature, "max_tokens": max_tokens, "reasoning": {"effort": "none"}, "usage": {"include": True}}
    req = urllib.request.Request("https://openrouter.ai/api/v1/chat/completions", data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {KEY}", "Content-Type": "application/json",
                 "X-Title": "rare-answer-game-research"})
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

def main():
    n = int(sys.argv[1]); models = sys.argv[2:]
    data = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else []
    jobs = []
    for model in models:
        for pkey, (prompt, _) in PROMPTS.items():
            for variant in ("plain", "persona"):
                for k in range(n):
                    rng = random.Random(f"{model}|{pkey}|{variant}|{k}")
                    jobs.append((model, pkey, variant, k) + build(prompt, variant, rng))
    def run(j):
        if spent[0] > BUDGET:
            return None
        text, cost = call(j[0], j[4], j[5])
        return {"model": j[0], "prompt": j[1], "variant": j[2], "k": j[3], "system": j[4], "text": text, "cost": cost}
    with ThreadPoolExecutor(8) as ex:
        res = [r for r in ex.map(run, jobs) if r]
    data += res
    json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
    errs = sum(r["text"].startswith("ERROR") for r in res)
    print(f"calls={len(res)} errors={errs} spent=${spent[0]:.4f}")
    for r in res[:3] + [x for x in res if x["text"].startswith("ERROR")][:3]:
        print(r["model"], r["prompt"], r["variant"], "->", r["text"][:120])

if __name__ == "__main__":
    main()
