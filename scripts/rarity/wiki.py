"""Step 2: ru.wikipedia median monthly user pageviews (2025-12..2026-11) per answer of the rare prompts.
Title: first existing non-disambiguation page among <answer> + qualifier, <answer>; else the top hit of a
full-text search «<answer> <topic>» if its title contains the answer's first word. Prompts in NO_WIKI get no
wiki signal (pageviews of «арбуз» say nothing about stripes; common phrases have no articles).
Usage: python wiki.py <day.json> <outdir>   Output: <outdir>/wiki.json (title per answer is kept for eyeballing)"""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
import common as C
UA = {"User-Agent": "rare-answer-game-research/0.1"}
QUAL = {"d1r3": ["(Marvel Comics)", "(DC Comics)", "(персонаж)", "(комикс)"], "d1r4": ["(сыр)"], "d1r7": ["(река)"]}
TOPIC = {"d1r1": "страна Африка", "d1r2": "японский", "d1r3": "супергерой", "d1r4": "сыр", "d1r6": "писатель", "d1r7": "река"}
NO_WIKI = {"d1r5"}

def get(url, tries=7):
    for i in range(tries):
        try:
            return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if i == tries - 1:
                raise
            time.sleep(5 * (i + 1))

def api(**q):
    q.update(format="json", formatversion=2)
    return get("https://ru.wikipedia.org/w/api.php?" + urllib.parse.urlencode(q))

def existing(titles):
    """title -> resolved title for existing non-disambiguation pages."""
    ok = {}
    for i in range(0, len(titles), 50):
        chunk = titles[i:i + 50]
        r = api(action="query", titles="|".join(chunk), redirects=1, prop="pageprops", ppprop="disambiguation")["query"]
        norm_map = {x["from"]: x["to"] for x in r.get("normalized", [])}
        redir = {x["from"]: x["to"] for x in r.get("redirects", [])}
        good = {p["title"] for p in r["pages"] if not p.get("missing") and "disambiguation" not in (p.get("pageprops") or {})}
        for t in chunk:
            t2 = norm_map.get(t, t); t3 = redir.get(t2, t2)
            if t3 in good:
                ok[t] = t3
    return ok

def search(ans, topic):
    time.sleep(0.3)
    r = api(action="query", list="search", srsearch=f"{ans} {topic}", srlimit=1, srnamespace=0)
    hits = r["query"]["search"]
    if hits and C.norm(ans).split()[0][:5] in C.norm(hits[0]["title"]):
        return hits[0]["title"]
    return None

def views(title):
    t = urllib.parse.quote(title.replace(" ", "_"), safe="")
    d = get("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/ru.wikipedia/all-access/user/"
            f"{t}/monthly/20251201/20261130")
    v = [i["views"] for i in (d or {}).get("items", [])]
    v += [0] * (12 - len(v))
    return sorted(v)[6], sum(v)

day = json.load(open(sys.argv[1], encoding="utf-8")); out = sys.argv[2]
res = {}
for mode, p in C.prompts(day):
    if mode != "rare" or p["id"] in NO_WIKI:
        continue
    q = QUAL.get(p["id"], [])
    cands = {a["c"]: [f"{a['c']} {x}" for x in q] + [a["c"]] for a in p["answers"]}
    ok = existing([t for ts in cands.values() for t in ts])
    titles = {}
    for c, ts in cands.items():
        titles[c] = next((ok[t] for t in ts if t in ok), None) or search(c, TOPIC.get(p["id"], ""))
    vs = {}
    for c, t in titles.items():
        vs[c] = views(t) if t else (None, None)
        time.sleep(0.4)
    res[p["id"]] = {c: {"title": titles[c], "median_month": vs[c][0], "views_12m": vs[c][1]} for c in titles}
    miss = [c for c, t in titles.items() if not t]
    print(p["id"], f"titles {len(titles) - len(miss)}/{len(titles)}", "missing:", ", ".join(miss)[:300], flush=True)
json.dump(res, open(os.path.join(out, "wiki.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
