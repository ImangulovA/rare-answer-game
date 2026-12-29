"""Method: Google Books Ngram, Russian corpus (ru-2019), mean relative frequency 2010-2019,
summed over the main case forms of each name (hand-written list below). Case-sensitive.
Endpoint: https://books.google.com/ngrams/json (undocumented JSON behind the public viewer).
Output: ngram_signals.json"""
import json, os, time, urllib.parse, urllib.request
import certifi; os.environ.setdefault("SSL_CERT_FILE", certifi.where())
from items import PROMPTS

FORMS = {
    "Волга": "Волга Волги Волге Волгу Волгой", "Обь": "Обь Оби Обью", "Енисей": "Енисей Енисея Енисею Енисеем Енисее",
    "Лена": "Лена Лены Лене Лену Леной", "Дон": "Дон Дона Дону Доном Доне", "Ангара": "Ангара Ангары Ангаре Ангару Ангарой",
    "Амур": "Амур Амура Амуру Амуром Амуре", "Кама": "Кама Камы Каме Каму Камой", "Ока": "Ока Оки Оке Оку Окой",
    "Нева": "Нева Невы Неве Неву Невой", "Иртыш": "Иртыш Иртыша Иртышу Иртышом Иртыше", "Урал": "Урал Урала Уралу Уралом Урале",
    "Вилюй": "Вилюй Вилюя Вилюю Вилюем Вилюе", "Индигирка": "Индигирка Индигирки Индигирке Индигирку Индигиркой",
    "Сухона": "Сухона Сухоны Сухоне Сухону Сухоной", "Мста": "Мста Мсты Мсте Мсту Мстой",
    "Ловать": "Ловать Ловати Ловатью", "Колыма": "Колыма Колымы Колыме Колыму Колымой",
    "Печора": "Печора Печоры Печоре Печору Печорой",
    "Северная Двина": "Северная Двина|Северной Двины|Северной Двине|Северную Двину",
    "Египет": "Египет Египта Египту Египтом Египте", "ЮАР": "ЮАР", "Нигерия": "Нигерия Нигерии Нигерию Нигерией",
    "Кения": "Кения Кении Кению Кенией", "Марокко": "Марокко", "Эфиопия": "Эфиопия Эфиопии Эфиопию Эфиопией",
    "Эсватини": "Эсватини Свазиленд Свазиленда Свазиленде", "Джибути": "Джибути", "Коморы": "Коморы Комор Коморах Коморским Коморских",
    "Эритрея": "Эритрея Эритреи Эритрею Эритреей", "Сан-Томе и Принсипи": "Сан-Томе и Принсипи|", "Кабо-Верде": "Кабо-Верде",
    "Мадагаскар": "Мадагаскар Мадагаскара Мадагаскару Мадагаскаром Мадагаскаре", "Буркина-Фасо": "Буркина-Фасо",
    "Лесото": "Лесото",
}

def query(terms):
    q = urllib.parse.urlencode({"content": ",".join(terms), "year_start": 2010, "year_end": 2019,
                                "corpus": "ru-2019", "smoothing": 0})
    req = urllib.request.Request("https://books.google.com/ngrams/json?" + q,
                                 headers={"User-Agent": "rare-answer-game-research/0.1"})
    return json.load(urllib.request.urlopen(req, timeout=30))

res = {}
for key, (prompt, items) in PROMPTS.items():
    rows = {}
    for ans in items:
        f = FORMS[ans]
        terms = [t for t in f.split("|") if t] if "|" in f else f.split()
        got = query(terms)
        per = {x["ngram"]: sum(x["timeseries"]) / len(x["timeseries"]) for x in got}
        rows[ans] = {"forms": per, "freq_per_million": 1e6 * sum(per.values())}
        time.sleep(1.0)
    res[key] = {"prompt": prompt, "corpus": "ru-2019", "years": "2010-2019", "rows": rows}
json.dump(res, open("ngram_signals.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for key in res:
    print(res[key]["prompt"])
    for a, r in sorted(res[key]["rows"].items(), key=lambda kv: -kv[1]["freq_per_million"]):
        print(f"  {a:22s} {r['freq_per_million']:9.3f} per million  ({len(r['forms'])} forms found)")
