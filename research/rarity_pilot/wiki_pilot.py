"""Method 1-2: ru.wikipedia signals per answer.
- wiki_editions: Wikidata sitelinks ending in 'wiki' (language editions)
- pageviews: REST per-article, user agent, all-access, monthly 2025-12-01..2026-11-30
- length, langlinks count, incoming links (CirrusSearch doc field incoming_links)
Output: wiki_signals.json"""
import json, os, urllib.error, urllib.parse, urllib.request, time
import certifi; os.environ.setdefault("SSL_CERT_FILE", certifi.where())
from items import PROMPTS
UA = {"User-Agent": "rare-answer-game-research/0.1"}

def get(url, tries=5):
    for i in range(tries):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except urllib.error.HTTPError as e:
            if e.code != 429 or i == tries - 1:
                raise
            time.sleep(3 * (i + 1))

def pageviews(title):
    t = urllib.parse.quote(title.replace(" ", "_"), safe="")
    url = ("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/ru.wikipedia/"
           f"all-access/user/{t}/monthly/20251201/20261130")
    items = get(url)["items"]
    return [i["views"] for i in items]

def n_sitelinks(qids):
    # number of Wikipedia language editions per Wikidata item (one call for all items)
    q = urllib.parse.urlencode({"action": "wbgetentities", "format": "json", "ids": "|".join(qids),
                                "props": "sitelinks"})
    ents = get("https://www.wikidata.org/w/api.php?" + q)["entities"]
    return {k: sum(1 for s in v.get("sitelinks", {}) if s.endswith("wiki") and s not in
                   ("commonswiki", "specieswiki", "metawiki", "wikidatawiki", "mediawikiwiki", "sourceswiki"))
            for k, v in ents.items()}

def meta(titles):
    q = urllib.parse.urlencode({"action": "query", "format": "json", "titles": "|".join(titles),
        "redirects": 1, "prop": "info|pageprops|cirrusdoc", "ppprop": "wikibase_item", "cdincludes": "incoming_links"})
    r = get("https://ru.wikipedia.org/w/api.php?" + q)
    redir = {x["from"]: x["to"] for x in r["query"].get("redirects", [])}
    out = {}
    pages = list(r["query"]["pages"].values())
    sl = n_sitelinks([p["pageprops"]["wikibase_item"] for p in pages])
    for p in pages:
        cd = p.get("cirrusdoc") or [{}]
        out[p["title"]] = {"length": p.get("length"), "qid": p["pageprops"]["wikibase_item"], "wiki_editions": sl[p["pageprops"]["wikibase_item"]],
                           "incoming_links": (cd[0].get("source") or {}).get("incoming_links")}
    return redir, out

res = {}
for key, (prompt, items) in PROMPTS.items():
    redir, m = meta(list(items.values()))
    rows = {}
    for ans, title in items.items():
        canon = redir.get(title, title)
        monthly = pageviews(canon)
        med = sorted(monthly)[len(monthly) // 2]
        rows[ans] = {"title": canon, "views_12m": sum(monthly), "median_month": med,
                     "max_month": max(monthly), "monthly": monthly, **m[canon]}
        time.sleep(1.0)
    res[key] = {"prompt": prompt, "period": "2025-12..2026-11", "rows": rows}
json.dump(res, open("wiki_signals.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for key in res:
    print(res[key]["prompt"])
    for a, r in sorted(res[key]["rows"].items(), key=lambda kv: -kv[1]["views_12m"]):
        print(f"  {a:22s} views={r['views_12m']:>8} med={r['median_month']:>6} max={r['max_month']:>6} len={r['length']:>7} ed={r['wiki_editions']:>4} in={r['incoming_links']}")
