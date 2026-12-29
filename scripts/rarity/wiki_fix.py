"""Step 2b: manual title fixes after eyeballing wiki.json (wrong automatic matches). For each listed answer the first
existing non-disambiguation title among the candidates is used; none existing = no wiki signal (title None).
Usage: python wiki_fix.py <outdir>   (edits <outdir>/wiki.json in place)"""
import json, sys, time
src = open(__file__.replace("wiki_fix.py", "wiki.py"), encoding="utf-8").read()
exec(src[:src.index("day = json.load")])
FIX = {
    "d1r4": {"Адыгейский": ["Адыгейский сыр"], "Голландский": [], "Костромской": ["Костромской сыр"],
             "Пошехонский": ["Пошехонский сыр"], "Сыр с плесенью": ["Сыр с плесенью", "Плесневые сыры"],
             "Дружба": ["Дружба (сыр)", "Дружба (плавленый сыр)", "Дружба (сырок)"], "Осетинский": ["Осетинский сыр"], "Сент-Мор": ["Сент-Мор-де-Турен (сыр)"]},
    "d1r3": {"Ракета": ["Ракета (Marvel Comics)", "Ракета (персонаж)", "Енот Ракета"]},
    "d1r6": {"Херта Мюллер": ["Мюллер, Герта", "Герта Мюллер"]},
    "d1r7": {"Самара": ["Самара (приток Волги)", "Самара (река)"], "Медведица": ["Медведица (приток Дона)", "Медведица (приток Волги)"],
             "Десна": ["Десна (приток Днепра)", "Десна (река)"], "Сунжа": ["Сунжа (приток Терека)", "Сунжа (река)"],
             "Вага": ["Вага (приток Северной Двины)", "Вага (река)"], "Сетунь": ["Сетунь (река)", "Сетунь (приток Москвы)"]},
}
out = sys.argv[1]; path = out + "/wiki.json"
w = json.load(open(path, encoding="utf-8"))
for pid, fx in FIX.items():
    for ans, cands in fx.items():
        ok = existing(cands); time.sleep(0.5)
        t = next((ok[c] for c in cands if c in ok), None)
        m, tot = views(t) if t else (None, None)
        old = w[pid].get(ans, {}).get("title")
        w[pid][ans] = {"title": t, "median_month": m, "views_12m": tot}
        print(f"{pid} {ans}: {old} -> {t} median={m}"); time.sleep(0.5)
json.dump(w, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
