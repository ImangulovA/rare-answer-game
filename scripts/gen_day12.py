"""Generate content/days/day12.json and content/en/day12_en.txt (game day 12, 2027-01-01, New Year's Day).

Usage (from the project folder):
    python scripts/gen_day12.py content/days/day12.json content/en/day12_en.txt
    python scripts/add_en.py content/days/day12.json content/en/day12_en.txt
    python scripts/verify_day.py content/days/day12.json

Prompts: docs/PLAN_DAYS_3_12.md § "Day 12" (no draft; answer lists and golden designed here).
Rules: docs/CATEGORIES.md § 7 (mixed order, 1 ОПЫТ + 2 КУЛЬТУРА in «Самый частый»), DESIGN § 3.6 (common leader <= 40%).
New Year prompts (2): d12c1 «что делают 1 января» (ОПЫТ), d12c7 «что остаётся после праздника» (БЫТ).

Order in the file (plan slot in brackets), no two prompts of one category in a row:
  rare:   d12r1 ЕДА коктейль [R4] | d12r2 МИР полуостров [R1] | d12r3 КУЛЬТУРА сказка Андерсена [R3] |
          d12r4 ТРИВИА небесное тело [R6] | d12r5 СЛОВО тюркизм [R2] | d12r6 СПОРТ хоккеист [R7] |
          d12r7 ТО ЧТО бывает новым [R5]
  common: d12c1 ОПЫТ 1 января [C1] | d12c2 КУЛЬТУРА кинорежиссёр [C2] | d12c3 ЕДА каша [C5] |
          d12c4 ТО ЧТО липкое [C6] | d12c5 КУЛЬТУРА стихотворение наизусть [C3] |
          d12c6 РОССИЯ в каждом российском городе [C7] | d12c7 БЫТ после праздника [C4]

Answer line: Ru | ru aliases | share | En | en aliases. Share may be empty -> block default.
Shares are eyeball estimates (unverified), as on days 0-2: the start screen says robot judges estimate them.
Golden facts were checked against Wikipedia on 2026-12-21 (URL above each rare prompt).
"""
import json
import math
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
OUT, EN_OUT = sys.argv[1], sys.argv[2]


def norm(s):
    s = s.lower().replace("ё", "е")
    s = re.sub(r"[-‐‑–—]", " ", s)
    s = re.sub(r"[«»\"'`.,()\[\]!?:;/&]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def step(s):
    return max(1, min(15, math.floor(-5 * math.log10(s) + 1e-9)))


def parse(block, default):
    out = []
    for line in block.strip().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = [x.strip() for x in line.split("|")]
        while len(p) < 5:
            p.append("")
        out.append({
            "c": p[0],
            "a": [a.strip().lower() for a in p[1].split(",") if a.strip()],
            "s": float(p[2]) if p[2] else default,
            "en": p[3],
            "en_a": [a.strip().lower() for a in p[4].split(",") if a.strip()],
        })
    return out


def prompt(pid, text, note, strip, block, default, reject, golden=None, hint="", why=None, en=None):
    ans = parse(block, default)
    seen = set()
    answers = []
    for a in ans:
        nc = norm(a["c"])
        if nc in seen:
            raise SystemExit(f"{pid}: duplicate canonical {a['c']}")
        seen.add(nc)
        mine = {nc}
        keep = []
        for x in a["a"]:
            if norm(x) not in mine:
                mine.add(norm(x))
                keep.append(x)
        answers.append({"c": a["c"], "a": keep, "s": a["s"]})
    tot = sum(a["s"] for a in answers)
    if tot > 0.93:
        f = 0.93 / tot
        for a in answers:
            a["s"] = float(f"{a['s'] * f:.3g}")
    bands = [0, 0, 0, 0]
    for a in answers:
        st = step(a["s"])
        bands[0 if st <= 3 else 1 if st <= 8 else 2 if st <= 12 else 3] += 1
    lead = max(answers, key=lambda a: a["s"])
    gold = ""
    if golden:
        g = next(a for a in answers if a["c"] == golden["c"])
        gold = f" golden {golden['c']} step {step(g['s'])}"
    print(pid, len(answers), f"sum {tot:.3f}", "bands", bands, "lead", lead["c"], lead["s"], gold)
    p = {"id": pid, "text": text, "note": note, "strip": strip, "answers": answers, "reject": reject,
         "golden": golden, "judgeHint": hint, "rejectWhy": why or {}}
    return p, ans, en


def en_block(pid, ans, en):
    lines = [f"## {pid}", f"text: {en['text']}"]
    for k in ("note", "hint", "strip", "reject"):
        if en.get(k):
            lines.append(f"{k}: {en[k]}")
    for k, v in (en.get("why") or {}).items():
        lines.append(f"why: {k} = {v}")
    if en.get("golden"):
        lines.append(f"golden: {en['golden']}")
    for a in ans:
        lines.append(f"{a['c']} | {a['en']} | {', '.join(a['en_a'])}")
    return "\n".join(lines)


# ---------------- d12r1 cocktail (ЕДА) ----------------
# Golden: en.wikipedia.org/wiki/Sazerac § "Official cocktail of New Orleans" (read 2026-12-21): "on June 23, 2008,
# the Louisiana Legislature agreed to proclaim the Sazerac as New Orleans' official cocktail".
R1 = """
Мохито | мохита | 0.18 | Mojito |
Маргарита | | 0.1 | Margarita |
Пина колада | пинаколада | 0.08 | Piña colada | pina colada
Кровавая Мэри | кровавая мери | 0.07 | Bloody Mary |
Космополитен | космо | 0.05 | Cosmopolitan | cosmo
Лонг-Айленд | лонг айленд айс ти, лонг айленд айс чай | 0.04 | Long Island Iced Tea | long island
Б-52 | б52, би 52 | 0.04 | B-52 | b52
Секс на пляже | | 0.03 | Sex on the Beach |
Голубая лагуна | | 0.03 | Blue Lagoon |
Текила санрайз | | 0.03 | Tequila Sunrise |
Апероль шприц | апероль, шприц, спритц | 0.025 | Aperol Spritz | spritz, aperol
Сухой мартини | мартини, драй мартини | 0.025 | Dry Martini | martini
Молочный коктейль | милкшейк | 0.02 | Milkshake | milk shake
Дайкири | дайкири клубничный | 0.02 | Daiquiri |
Белый русский | | 0.015 | White Russian |
Куба либре | ром кола | 0.015 | Cuba Libre | rum and coke
Отвёртка | отвертка | 0.015 | Screwdriver |
Джин-тоник | джин с тоником | 0.012 | Gin and tonic | gin tonic, g and t
Ёрш | ерш | 0.01 | Yorsh | beer and vodka
Негрони | | 0.01 | Negroni |
Глинтвейн | | 0.01 | Mulled wine | gluhwein, glühwein
Олд фэшн | олд фешен, олд фэшнд, олд фешн | 0.008 | Old Fashioned |
Манхэттен | манхеттен | 0.008 | Manhattan |
Виски-кола | виски с колой | 0.008 | Whiskey and Coke | whisky cola, whiskey coke
Мимоза | | 0.008 | Mimosa |
Пунш | | 0.006 | Punch |
Сангрия | | 0.006 | Sangria |
Кайпиринья | кайпиринья | 0.006 | Caipirinha |
Северное сияние | | 0.006 | Northern Lights (vodka and champagne) | northern lights
Московский мул | | 0.006 | Moscow Mule |
Май тай | майтай | 0.005 | Mai Tai |
Виски сауэр | виски сауер | 0.004 | Whiskey Sour | whisky sour
Эспрессо мартини | | 0.004 | Espresso Martini |
Чёрный русский | черный русский | 0.004 | Black Russian |
Беллини | | 0.004 | Bellini |
Боярский | | 0.004 | Boyarsky (shot) | boyarsky
Грог | | 0.004 | Grog |
Хиросима | | 0.003 | Hiroshima (shot) | hiroshima
Кир рояль | кир | 0.003 | Kir Royal | kir
Зомби | | 0.003 | Zombie |
Голубые Гавайи | | 0.003 | Blue Hawaii | blue hawaiian
Писко сауэр | писко сауер | 0.003 | Pisco Sour |
Эгног | гоголь моголь, эгг ног | 0.003 | Eggnog | egg nog
Камикадзе | | 0.002 | Kamikaze |
Текила бум | | 0.002 | Tequila Slammer | tequila boom
Зелёный мексиканец | зеленый мексиканец | 0.002 | Green Mexican |
Американо | | 0.002 | Americano |
Хуго | хьюго | 0.002 | Hugo |
Джин физз | джин физ | 0.0015 | Gin Fizz |
Том Коллинз | | 0.0015 | Tom Collins |
Мятный джулеп | джулеп | 0.0015 | Mint Julep | julep
Сингапурский слинг | | 0.001 | Singapore Sling |
Сайдкар | | 0.001 | Sidecar |
Френч 75 | френч семьдесят пять | 0.001 | French 75 |
Александр | бренди александр | 0.001 | Alexander | brandy alexander
Гимлет | | 0.0008 | Gimlet |
Сазерак | сазерак | 0.0006 | Sazerac |
Бульвардье | | 0.0005 | Boulevardier |
Белая леди | | 0.0005 | White Lady |
Авиация | | 0.0005 | Aviation |
Тёмный и бурный | dark n stormy | 0.0004 | Dark 'n' Stormy | dark and stormy
Мартинес | | 0.0004 | Martinez |
"""

# ---------------- d12r2 peninsula (МИР) ----------------
# Golden: ru.wikipedia.org/wiki/Пелопоннес (read 2026-12-21): "Благодаря постройке Коринфского канала стал, по сути,
# островом"; en.wikipedia.org/wiki/Peloponnese: "The name Peloponnesos means Island or Peninsula ... of Pelops".
R2 = """
Крым | крымский | 0.22 | Crimea | crimean peninsula
Камчатка | камчатский | 0.13 | Kamchatka |
Апеннинский | апеннины, апеннинский полуостров | 0.07 | Apennine Peninsula | italian peninsula, apennine
Кольский | | 0.05 | Kola Peninsula | kola
Скандинавский | скандинавия | 0.05 | Scandinavian Peninsula | scandinavia
Аравийский | аравия | 0.04 | Arabian Peninsula | arabia
Балканский | балканы | 0.04 | Balkan Peninsula | balkans
Пиренейский | иберийский | 0.04 | Iberian Peninsula | iberia, pyrenean peninsula
Таймыр | таймырский | 0.03 | Taymyr Peninsula | taimyr
Ямал | | 0.03 | Yamal Peninsula | yamal
Аляска | | 0.03 | Alaska Peninsula | alaska
Индостан | индийский полуостров | 0.025 | Indian subcontinent | hindustan, indian peninsula
Чукотка | чукотский | 0.02 | Chukotka Peninsula | chukchi peninsula
Флорида | | 0.02 | Florida Peninsula | florida
Корейский | корея | 0.015 | Korean Peninsula | korea
Калифорния | калифорнийский, нижняя калифорния | 0.01 | Baja California | lower california, california peninsula
Синайский | синай | 0.01 | Sinai Peninsula | sinai
Индокитай | | 0.01 | Indochina | indochinese peninsula
Малаккский | малакка | 0.008 | Malay Peninsula | malacca, malaya
Ютландия | ютландский | 0.008 | Jutland |
Юкатан | | 0.008 | Yucatán | yucatan
Малая Азия | анатолия | 0.008 | Anatolia | asia minor
Сомали | сомалийский, африканский рог | 0.006 | Horn of Africa | somali peninsula
Лабрадор | | 0.006 | Labrador Peninsula | labrador
Пелопоннес | морея | 0.005 | Peloponnese | peloponnesus, morea
Тамань | таманский | 0.004 | Taman Peninsula | taman
Апшерон | апшеронский | 0.003 | Absheron Peninsula | absheron, apsheron
Керченский | | 0.003 | Kerch Peninsula |
Халкидики | | 0.003 | Chalkidiki | halkidiki
Канин | канин нос | 0.002 | Kanin Peninsula | kanin
Гыданский | гыда | 0.002 | Gydan Peninsula | gydan
Мангышлак | | 0.002 | Mangyshlak Peninsula | mangyshlak
Бретань | | 0.002 | Brittany |
Истрия | | 0.002 | Istria |
Катар | | 0.002 | Qatar Peninsula |
Галлиполи | гелиболу | 0.002 | Gallipoli |
Антарктический | антарктический полуостров | 0.002 | Antarctic Peninsula |
Рыбачий | | 0.001 | Rybachy Peninsula | rybachy
Кейп-Код | | 0.001 | Cape Cod |
Аттика | | 0.001 | Attica |
Капский | | 0.0008 | Cape Peninsula |
Новая Шотландия | | 0.0005 | Nova Scotia |
Корнуолл | | 0.0005 | Cornwall |
Котантен | | 0.0005 | Cotentin |
Гаспе | гаспези | 0.0005 | Gaspé Peninsula | gaspe
Онежский | | 0.0005 | Onega Peninsula |
Шаньдун | | 0.0005 | Shandong Peninsula |
Ляодун | | 0.0005 | Liaodong Peninsula |
Мани | | 0.0003 | Mani Peninsula |
Ла-Гуахира | гуахира | 0.0003 | La Guajira Peninsula | guajira
"""

# ---------------- d12r3 Andersen fairy tale (КУЛЬТУРА) ----------------
# Golden: en.wikipedia.org/wiki/The_Shadow_(fairy_tale) § Adaptations (read 2026-12-21): "The Shadow became the
# first text of some considerable length to be published in Esperanto ... the 1888 Dua Libro ... by ... Zamenhof".
R3 = """
Снежная королева | | 0.2 | The Snow Queen |
Русалочка | | 0.14 | The Little Mermaid |
Гадкий утёнок | гадкий утенок | 0.12 | The Ugly Duckling |
Дюймовочка | | 0.1 | Thumbelina |
Принцесса на горошине | | 0.06 | The Princess and the Pea |
Стойкий оловянный солдатик | оловянный солдатик | 0.06 | The Steadfast Tin Soldier | tin soldier
Новое платье короля | голый король | 0.05 | The Emperor's New Clothes |
Огниво | | 0.04 | The Tinderbox |
Дикие лебеди | | 0.03 | The Wild Swans |
Девочка со спичками | | 0.03 | The Little Match Girl | the little match seller
Свинопас | | 0.02 | The Swineherd |
Оле-Лукойе | оле лукойе | 0.015 | Ole Lukøje | the sandman, ole lukoie
Соловей | | 0.01 | The Nightingale |
Ель | елка | 0.008 | The Fir-Tree | the fir tree
Пастушка и трубочист | | 0.006 | The Shepherdess and the Chimney Sweep |
Красные башмачки | красные башмаки | 0.006 | The Red Shoes |
Тень | | 0.004 | The Shadow |
Калоши счастья | галоши счастья | 0.004 | The Galoshes of Fortune |
Штопальная игла | | 0.004 | The Darning Needle |
Маленький Клаус и Большой Клаус | большой клаус и маленький клаус | 0.004 | Little Claus and Big Claus |
Сундук-самолёт | летающий сундук, сундук самолет | 0.004 | The Flying Trunk |
Снеговик | | 0.004 | The Snowman |
Цветы маленькой Иды | | 0.003 | Little Ida's Flowers |
Дорожный товарищ | попутчик | 0.002 | The Travelling Companion |
Аисты | | 0.002 | The Storks |
Ганс Чурбан | | 0.002 | Clod-Hans | jack the dullard
Бузинная матушка | | 0.002 | The Elder-Tree Mother |
Пятеро из одного стручка | пять горошин | 0.0015 | Five Peas from a Pod |
Лён | лен | 0.0015 | The Flax |
Старый дом | | 0.0015 | The Old House |
Капля воды | | 0.0015 | A Drop of Water |
Воротничок | | 0.0015 | The Shirt Collar |
Ромашка | | 0.0015 | The Daisy |
Эльф розового куста | | 0.001 | The Elf of the Rose |
Улитка и розовый куст | | 0.001 | The Snail and the Rosebush |
Чайник | | 0.001 | The Teapot |
Что муж ни сделает, то и хорошо | | 0.001 | What the Old Man Does Is Always Right |
Навозный жук | | 0.001 | The Dung Beetle |
Прыгуны | | 0.001 | The Jumpers | the leaping match
Иб и Христиночка | | 0.0008 | Ib and Little Christina |
Райский сад | | 0.0008 | The Garden of Paradise |
Старый уличный фонарь | | 0.0008 | The Old Street Lamp |
Девочка, которая наступила на хлеб | девочка наступившая на хлеб | 0.0008 | The Girl Who Trod on the Loaf |
Дочь болотного царя | | 0.0008 | The Marsh King's Daughter |
Ледяная дева | | 0.0008 | The Ice Maiden |
Колокол | | 0.0005 | The Bell |
Счастливое семейство | | 0.0005 | The Happy Family |
Бутылочное горлышко | | 0.0005 | The Bottle Neck |
Блоха и профессор | | 0.0005 | The Flea and the Professor |
Тётушка Зубная боль | тетушка зубная боль | 0.0005 | Auntie Toothache |
Под ивой | | 0.0005 | Under the Willow Tree |
Последний сон старого дуба | | 0.0005 | The Last Dream of the Old Oak |
Эльфийский холм | холм лесных духов | 0.0003 | The Elf Mound | the elfin hill
Дриада | | 0.0003 | The Dryad |
Серебряная монетка | | 0.0003 | The Silver Shilling |
Свинья-копилка | | 0.0003 | The Money Pig |
Психея | | 0.0003 | The Psyche |
Всему своё место | всему свое место | 0.0003 | Everything in Its Right Place |
"""

# ---------------- d12r4 Solar System body (ТРИВИА) ----------------
# Golden: en.wikipedia.org/wiki/Haumea § Rotation (read 2026-12-21): "a rotational period of 3.9 hours ... faster than
# any other known equilibrium body in the Solar System"; lead line: "Dwarf planet with a ring and two moons".
R4 = """
Луна | | 0.17 | The Moon | moon
Марс | | 0.13 | Mars |
Сатурн | | 0.09 | Saturn |
Юпитер | | 0.08 | Jupiter |
Венера | | 0.06 | Venus |
Земля | | 0.06 | Earth | the earth
Плутон | | 0.05 | Pluto |
Солнце | | 0.04 | The Sun | sun
Нептун | | 0.03 | Neptune |
Уран | | 0.03 | Uranus |
Меркурий | | 0.03 | Mercury |
Комета Галлея | галлея | 0.025 | Halley's Comet | halley, comet halley
Фобос | | 0.012 | Phobos |
Церера | | 0.008 | Ceres |
Европа | | 0.008 | Europa |
Ганимед | | 0.008 | Ganymede |
Титан | | 0.008 | Titan |
Ио | | 0.006 | Io |
Деймос | | 0.006 | Deimos |
Каллисто | | 0.005 | Callisto |
Тритон | | 0.004 | Triton |
Эрида | эрис | 0.003 | Eris |
Энцелад | | 0.003 | Enceladus |
Харон | | 0.003 | Charon |
Веста | | 0.002 | Vesta |
Комета Хейла-Боппа | хейла боппа | 0.002 | Comet Hale-Bopp | hale-bopp, hale bopp
Комета Чурюмова-Герасименко | чурюмова герасименко | 0.002 | Comet Churyumov-Gerasimenko | 67p, churyumov-gerasimenko
Макемаке | | 0.001 | Makemake |
Седна | | 0.001 | Sedna |
Паллада | | 0.001 | Pallas |
Миранда | | 0.0008 | Miranda |
Титания | | 0.0008 | Titania |
Оберон | | 0.0008 | Oberon |
Мимас | | 0.0008 | Mimas |
Рея | | 0.0008 | Rhea |
Япет | | 0.0008 | Iapetus |
Юнона | | 0.0008 | Juno |
Апофис | | 0.0008 | Apophis |
Комета Шумейкеров-Леви 9 | шумейкеров леви | 0.0008 | Comet Shoemaker-Levy 9 | shoemaker-levy 9, shoemaker levy
Диона | | 0.0006 | Dione |
Хаумеа | | 0.0005 | Haumea |
Ариэль | ариель | 0.0005 | Ariel |
Тефия | | 0.0005 | Tethys |
Эрос | | 0.0005 | Eros |
Комета Энке | энке | 0.0005 | Comet Encke | encke
Умбриэль | умбриель | 0.0004 | Umbriel |
Гиперион | | 0.0004 | Hyperion |
Феба | | 0.0004 | Phoebe |
Амальтея | | 0.0004 | Amalthea |
Нереида | | 0.0003 | Nereid |
Протей | | 0.0003 | Proteus |
Квавар | | 0.0003 | Quaoar |
Аррокот | | 0.0003 | Arrokoth |
Гигея | гигия | 0.0003 | Hygiea |
Комета Свифта-Таттла | свифта таттла | 0.0003 | Comet Swift-Tuttle | swift-tuttle
"""

# ---------------- d12r5 word from Turkic languages (СЛОВО) ----------------
# Golden: ru.wikipedia.org/wiki/Таможня § «Происхождение слова» (read 2026-12-21): «таможня» from Mongolian and Turkic
# «тамга» (brand mark of ownership); «В Древней Руси в период Золотой Орды тамгой именовалась торговая пошлина».
# Etymologies of the other answers: from memory of Vasmer's dictionary (unverified as a list; the judge hint lets
# the judge check doubtful ones).
R5 = """
Карандаш | | 0.18 | Karandash (pencil) | pencil
Деньги | деньга | 0.06 | Dengi (money) | money
Сарай | | 0.05 | Saray (shed) | shed
Богатырь | | 0.05 | Bogatyr (epic hero) | bogatyr, epic hero
Базар | | 0.04 | Bazar (market) | bazaar, market
Арбуз | | 0.04 | Arbuz (watermelon) | watermelon
Изюм | | 0.03 | Izyum (raisins) | raisins, raisin
Утюг | | 0.03 | Utyug (iron) | iron, clothes iron
Башмак | | 0.03 | Bashmak (shoe) | shoe
Сундук | | 0.03 | Sunduk (chest) | chest, trunk
Казна | | 0.02 | Kazna (treasury) | treasury
Кирпич | | 0.02 | Kirpich (brick) | brick
Караул | | 0.02 | Karaul (guard) | guard
Шашлык | | 0.02 | Shashlik | shashlyk, kebab
Чулан | | 0.015 | Chulan (storeroom) | storeroom, pantry
Товар | | 0.015 | Tovar (goods) | goods
Кафтан | | 0.015 | Kaftan | caftan
Халат | | 0.012 | Khalat (robe) | robe, dressing gown
Штаны | | 0.01 | Shtany (trousers) | trousers, pants
Колпак | | 0.01 | Kolpak (cap) | cap
Хан | | 0.008 | Khan |
Казак | | 0.008 | Kazak (Cossack) | cossack
Курган | | 0.008 | Kurgan (burial mound) | burial mound, barrow
Чулок | чулки | 0.008 | Chulok (stocking) | stocking, stockings
Каблук | | 0.008 | Kabluk (heel) | heel
Чемодан | | 0.008 | Chemodan (suitcase) | suitcase
Тулуп | | 0.006 | Tulup (sheepskin coat) | sheepskin coat
Сарафан | | 0.006 | Sarafan |
Табун | | 0.006 | Tabun (herd of horses) | herd of horses
Буран | | 0.006 | Buran (snowstorm) | snowstorm, blizzard
Туман | | 0.006 | Tuman (fog) | fog
Аул | | 0.006 | Aul (village) |
Кабан | | 0.006 | Kaban (wild boar) | wild boar, boar
Атаман | | 0.006 | Ataman |
Кумыс | | 0.006 | Kumis | koumiss, kumys
Айран | | 0.006 | Ayran |
Лапша | | 0.006 | Lapsha (noodles) | noodles
Бардак | | 0.006 | Bardak (mess) | mess
Ярлык | | 0.005 | Yarlyk (label) | label, yarlik
Барсук | | 0.005 | Barsuk (badger) | badger
Ишак | | 0.005 | Ishak (donkey) | donkey
Кушак | | 0.005 | Kushak (sash) | sash
Балаган | | 0.005 | Balagan (farce) | farce, booth
Ямщик | | 0.004 | Yamshchik (coachman) | coachman
Кишлак | | 0.004 | Kishlak (village) |
Беркут | | 0.004 | Berkut (golden eagle) | golden eagle
Алтын | | 0.004 | Altyn (coin) | altyn
Казан | | 0.004 | Kazan (cauldron) | cauldron
Ералаш | | 0.004 | Yeralash (jumble) | jumble
Шайтан | | 0.004 | Shaitan (devil) | shaitan, devil
Шалаш | | 0.004 | Shalash (hut) | hut, shelter
Кинжал | | 0.004 | Kinzhal (dagger) | dagger
Алмаз | | 0.004 | Almaz (diamond) | diamond
Хозяин | | 0.004 | Khozyain (master) | master, host
Есаул | | 0.003 | Yesaul (Cossack officer) | esaul
Таможня | | 0.003 | Tamozhnya (customs) | customs, customs house
Сурок | | 0.003 | Surok (marmot) | marmot
Балык | | 0.003 | Balyk (cured fish) | cured fish
Бахча | | 0.003 | Bakhcha (melon field) | melon field
Урюк | | 0.003 | Uryuk (dried apricots) | dried apricots
Кишмиш | | 0.003 | Kishmish (sultanas) | sultanas
Кавардак | | 0.003 | Kavardak (mess) | chaos
Очаг | | 0.003 | Ochag (hearth) | hearth
Тюфяк | | 0.003 | Tyufyak (mattress) | mattress
Колчан | | 0.003 | Kolchan (quiver) | quiver
Булат | | 0.003 | Bulat (damask steel) | damask steel
Жемчуг | | 0.003 | Zhemchug (pearls) | pearls, pearl
Чугун | | 0.003 | Chugun (cast iron) | cast iron
Барс | | 0.003 | Bars (snow leopard) | snow leopard
Сабантуй | | 0.003 | Sabantuy |
Караван | | 0.003 | Karavan (caravan) | caravan
Тамга | | 0.002 | Tamga |
Тушканчик | | 0.002 | Tushkanchik (jerboa) | jerboa
Кистень | | 0.002 | Kisten (flail) | flail
Чердак | | 0.002 | Cherdak (attic) | attic, loft
Чабан | | 0.002 | Chaban (shepherd) | shepherd
Кабала | | 0.002 | Kabala (bondage) | bondage
Аргамак | | 0.001 | Argamak (horse) |
Кумач | | 0.001 | Kumach (red calico) | red calico
"""

# ---------------- d12r6 ice hockey player (СПОРТ) ----------------
# Golden: en.wikipedia.org/wiki/Manon_Rhéaume (read 2026-12-21): "the first woman to play in an exhibition game in any
# of the major North American pro-sports leagues ... In 1992, Rhéaume signed a contract with the Tampa Bay Lightning
# of the National Hockey League (NHL), appearing in preseason exhibition games in 1992 and 1993".
R6 = """
Овечкин | александр овечкин, ови | 0.22 | Ovechkin | alexander ovechkin, ovi
Третьяк | владислав третьяк | 0.1 | Tretiak | vladislav tretiak, tretyak
Харламов | валерий харламов | 0.09 | Kharlamov | valeri kharlamov
Малкин | евгений малкин | 0.06 | Malkin | evgeni malkin
Гретцки | уэйн гретцки, гретски | 0.05 | Gretzky | wayne gretzky
Ковальчук | илья ковальчук | 0.04 | Kovalchuk | ilya kovalchuk
Дацюк | павел дацюк | 0.03 | Datsyuk | pavel datsyuk
Фетисов | вячеслав фетисов | 0.03 | Fetisov | viacheslav fetisov
Кросби | сидни кросби | 0.025 | Crosby | sidney crosby
Буре | павел буре | 0.025 | Bure | pavel bure
Кучеров | никита кучеров | 0.02 | Kucherov | nikita kucherov
Бобров | всеволод бобров | 0.015 | Bobrov | vsevolod bobrov
Михайлов | борис михайлов | 0.015 | Mikhailov | boris mikhailov
Панарин | артемий панарин | 0.015 | Panarin | artemi panarin
Капризов | кирилл капризов | 0.015 | Kaprizov | kirill kaprizov
Бобровский | сергей бобровский | 0.012 | Bobrovsky | sergei bobrovsky
Василевский | андрей василевский | 0.01 | Vasilevskiy | andrei vasilevskiy
Тарасенко | владимир тарасенко | 0.01 | Tarasenko | vladimir tarasenko
Ягр | яромир ягр | 0.01 | Jágr | jaromir jagr, jagr
Ларионов | игорь ларионов | 0.01 | Larionov | igor larionov
Фёдоров | сергей федоров, федоров | 0.008 | Fedorov | sergei fedorov
Мальцев | александр мальцев | 0.006 | Maltsev | alexander maltsev
Владимир Петров | петров | 0.006 | Vladimir Petrov | petrov
Макаров | сергей макаров | 0.006 | Makarov | sergei makarov
Макдэвид | коннор макдэвид, макдевид | 0.006 | McDavid | connor mcdavid
Касатонов | алексей касатонов | 0.005 | Kasatonov | alexei kasatonov
Лемье | марио лемье | 0.005 | Lemieux | mario lemieux
Крутов | владимир крутов | 0.004 | Krutov | vladimir krutov
Якушев | александр якушев | 0.004 | Yakushev | alexander yakushev
Могильный | александр могильный | 0.004 | Mogilny | alexander mogilny
Тарасов | анатолий тарасов | 0.004 | Tarasov | anatoli tarasov
Бобби Орр | орр | 0.004 | Bobby Orr | orr
Горди Хоу | хоу | 0.004 | Gordie Howe | howe
Рагулин | александр рагулин | 0.003 | Ragulin | alexander ragulin
Мессье | марк мессье | 0.003 | Messier | mark messier
Мозякин | сергей мозякин | 0.003 | Mozyakin | sergei mozyakin
Радулов | александр радулов | 0.003 | Radulov | alexander radulov
Сёмин | александр семин, семин | 0.003 | Semin | alexander semin
Шестёркин | игорь шестеркин, шестеркин | 0.003 | Shesterkin | igor shesterkin
Евгений Кузнецов | кузнецов | 0.003 | Evgeny Kuznetsov | kuznetsov
Хашек | доминик гашек, гашек | 0.003 | Hašek | dominik hasek, hasek
Валерий Каменский | каменский | 0.002 | Valeri Kamensky | kamensky
Андрей Марков | марков | 0.002 | Andrei Markov | markov
Александр Гусев | гусев | 0.002 | Alexander Gusev | gusev
Виктор Тихонов | тихонов | 0.002 | Viktor Tikhonov | tikhonov
Свечников | андрей свечников | 0.002 | Svechnikov | andrei svechnikov
Мичков | матвей мичков | 0.002 | Michkov | matvei michkov
Остон Мэттьюс | мэттьюс | 0.002 | Auston Matthews | matthews
Ткачук | | 0.002 | Tkachuk | matthew tkachuk, brady tkachuk, keith tkachuk
Теему Селянне | селянне | 0.002 | Teemu Selänne | selanne, teemu selanne
Никлас Лидстрём | лидстрем | 0.002 | Nicklas Lidström | lidstrom
Старшинов | вячеслав старшинов | 0.0015 | Starshinov | vyacheslav starshinov
Сергей Гончар | гончар | 0.0015 | Sergei Gonchar | gonchar
Матс Сундин | сундин | 0.0015 | Mats Sundin | sundin
Петер Форсберг | форсберг | 0.0015 | Peter Forsberg | forsberg
Жлуктов | виктор жлуктов | 0.001 | Zhluktov | viktor zhluktov
Мышкин | владимир мышкин | 0.001 | Myshkin | vladimir myshkin
Натан Маккиннон | маккиннон | 0.001 | Nathan MacKinnon | mackinnon
Патрик Кейн | | 0.001 | Patrick Kane |
Коноваленко | виктор коноваленко | 0.0005 | Konovalenko | viktor konovalenko
Сергей Ломанов | ломанов | 0.0005 | Sergei Lomanov | lomanov
Манон Реом | реом, манон реаум | 0.0005 | Manon Rhéaume | rheaume, manon rheaume
Хейли Уикенхайзер | уикенхайзер | 0.0005 | Hayley Wickenheiser | wickenheiser
Хилари Найт | | 0.0003 | Hilary Knight |
Ия Гаврилова | гаврилова | 0.0003 | Iya Gavrilova | gavrilova
"""

# ---------------- d12r7 something that can be new (ТО ЧТО) ----------------
# Golden: ru.wikipedia.org/wiki/Новая_звезда (read 2026-12-21): «Новые звёзды ... звёзды, светимость которых внезапно
# увеличивается в ~10^3-10^6 раз»; the flare is accretion onto a white dwarf in a close binary system.
R7 = """
Год | новый год | 0.26 | Year | new year
Жизнь | новая жизнь | 0.08 | Life | new life
Телефон | смартфон | 0.05 | Phone | smartphone
Друг | друзья, новый друг | 0.04 | Friend | friends
Одежда | вещи | 0.04 | Clothes | clothing
Машина | автомобиль | 0.03 | Car |
Квартира | | 0.03 | Flat | apartment
Работа | | 0.03 | Job | work
Платье | | 0.02 | Dress |
Дом | | 0.02 | House | home
Русский | новый русский, новые русские | 0.02 | New Russian | new russians
День | | 0.015 | Day |
Луна | новолуние | 0.015 | Moon | new moon
Знакомство | знакомый, знакомые | 0.015 | Acquaintance | new acquaintance
Начало | | 0.01 | Beginning | start
Сезон | | 0.01 | Season |
Песня | | 0.01 | Song |
Фильм | | 0.01 | Film | movie
Книга | | 0.01 | Book |
Обувь | ботинки, туфли | 0.01 | Shoes |
Игрушка | | 0.008 | Toy |
Время | | 0.006 | Time | times
Мир | новый мир | 0.006 | World | new world
Рекорд | | 0.006 | Record |
Ученик | новенький, новичок | 0.006 | Pupil | new kid, newcomer
Идея | | 0.006 | Idea |
Новости | новость | 0.006 | News |
Любовь | | 0.006 | Love |
Неделя | | 0.005 | Week |
Месяц | | 0.005 | Month |
Свет | новый свет | 0.004 | New World (the Americas) | the americas
Завет | новый завет | 0.004 | New Testament | testament
Зеландия | новая зеландия | 0.004 | New Zealand | zealand
Закон | | 0.004 | Law |
Сотрудник | коллега | 0.004 | Colleague | new employee
Мебель | | 0.004 | Furniture |
Технологии | технология | 0.004 | Technology |
Отношения | | 0.004 | Relationship |
Купюра | банкнота | 0.004 | Banknote | note, bill
Йорк | нью йорк | 0.003 | New York | york
Земля | новая земля | 0.003 | Novaya Zemlya | new land
Эра | новая эра | 0.003 | Era |
Ремонт | | 0.003 | Renovation |
Мода | | 0.003 | Fashion |
Версия | обновление | 0.003 | Version | update
Модель | | 0.003 | Model |
Сериал | | 0.003 | Series | tv series
Страница | | 0.003 | Page | new page
Звезда | новая звезда | 0.003 | Star | nova
Город | | 0.003 | Town | city
Чувства | | 0.003 | Feelings |
Сапоги | | 0.003 | Boots |
Орлеан | новый орлеан | 0.002 | New Orleans | orleans
Волна | новая волна | 0.002 | Wave | new wave
Правительство | | 0.002 | Government |
Альбом | | 0.002 | Album |
Глава | | 0.002 | Chapter |
Тренд | | 0.002 | Trend |
Лист | чистый лист | 0.002 | Leaf | clean sheet, fresh start
Метла | новая метла | 0.0015 | Broom | new broom
Ворота | новые ворота | 0.001 | Gate |
Гвинея | новая гвинея | 0.001 | New Guinea | guinea
Каледония | новая каледония | 0.001 | New Caledonia | caledonia
Арбат | новый арбат | 0.001 | Novy Arbat | new arbat
"""

# ---------------- common ----------------
C1 = """
Спят | спать, отсыпаются, отсыпаться, сон, высыпаются | 0.3 | Sleep | sleeping, sleep in, oversleep
Доедают салаты | доедать, едят оливье, доедают оливье, едят, едят салаты, доедают | 0.15 | Eat leftover salads | leftovers, eat leftovers, eat
Смотрят телевизор | телевизор, смотреть телевизор, смотрят фильмы, смотрят кино | 0.08 | Watch TV | tv, watch films, watch movies
Отдыхают | отдыхать, отдых, ничего не делают, ленятся, лежат на диване | 0.06 | Rest | relax, do nothing, lie on the sofa
Гуляют | гулять, прогулка | 0.05 | Go for a walk | walk
Убирают | уборка, убираются, убираться | 0.05 | Tidy up | clean up, cleaning
Моют посуду | мыть посуду, посуда | 0.04 | Wash up | do the dishes, dishes
Опохмеляются | похмелье, опохмел, лечат похмелье, болеет голова | 0.04 | Cure a hangover | hangover, hair of the dog
Ходят в гости | в гости, гости, едут в гости | 0.03 | Visit people | visit friends, visit family, visiting
Смотрят «Иронию судьбы» | ирония судьбы, смотрят иронию судьбы | 0.02 | Watch The Irony of Fate | the irony of fate
Звонят родным | звонят, звонки, поздравляют, звонят маме | 0.02 | Call relatives | call family, phone calls
Катаются на коньках | каток, коньки, катаются на лыжах, лыжи | 0.015 | Go skating | skating, skiing, go skiing
Катаются с горки | горка, санки, ватрушка | 0.015 | Go sledging | sledding, sledging
Пьют | пьют шампанское, выпивают, допивают | 0.015 | Drink | drink champagne
Распаковывают подарки | подарки, открывают подарки | 0.01 | Open presents | presents, gifts
Играют в настольные игры | настолки, играют | 0.01 | Play board games | board games, games
Лепят снеговика | снеговик | 0.01 | Build a snowman | snowman
Едят мандарины | мандарины | 0.008 | Eat tangerines | tangerines, mandarins
Пишут планы на год | планы, ставят цели, цели | 0.008 | Write plans for the year | goals, resolutions, set goals
Начинают новую жизнь | новая жизнь, с понедельника | 0.006 | Start a new life | fresh start
Идут в спортзал | спортзал, бегают, тренировка, спорт | 0.006 | Go to the gym | gym, workout, go running
Садятся на диету | диета, худеют | 0.006 | Start a diet | diet
Пьют рассол | рассол | 0.005 | Drink pickle brine | brine, pickle juice
Читают | книга, читать | 0.005 | Read | reading
Работают | работа | 0.005 | Work |
Выносят мусор | мусор | 0.005 | Take out the rubbish | take out the trash, rubbish, trash
Ходят в кино | кино | 0.005 | Go to the cinema | cinema
Смотрят «Голубой огонёк» | голубой огонек, огонек, новогодний концерт | 0.004 | Watch the New Year concert | new year concert
Фотографируются | фото, листают фото | 0.004 | Take photos | photos
Гуляют с собакой | собака | 0.004 | Walk the dog | dog
Запускают фейерверки | фейерверк, салют, петарды | 0.004 | Set off fireworks | fireworks
Ходят в баню | баня | 0.003 | Go to the bathhouse | sauna, banya
Купаются в проруби | прорубь, моржуют | 0.003 | Ice swimming | winter swimming
Принимают таблетку | таблетки, аспирин | 0.003 | Take a painkiller | aspirin, painkiller
Едут на дачу | дача | 0.003 | Go to the dacha | dacha
Встречают рассвет | рассвет | 0.003 | Watch the sunrise | sunrise
Обнимаются | обнимашки | 0.002 | Hug | hugs
Отвечают на поздравления | отвечают на сообщения, сообщения | 0.002 | Answer greetings | reply to messages, messages
Смотрят «Один дома» | один дома | 0.002 | Watch Home Alone | home alone
Скучают | скука | 0.002 | Get bored | boredom
Ссорятся | ссора | 0.001 | Argue | quarrel
"""

C2 = """
Эльдар Рязанов | рязанов | 0.18 | Eldar Ryazanov | ryazanov
Квентин Тарантино | тарантино | 0.12 | Quentin Tarantino | tarantino
Леонид Гайдай | гайдай | 0.08 | Leonid Gaidai | gaidai
Никита Михалков | михалков | 0.07 | Nikita Mikhalkov | mikhalkov
Стивен Спилберг | спилберг | 0.06 | Steven Spielberg | spielberg
Андрей Тарковский | тарковский | 0.05 | Andrei Tarkovsky | tarkovsky
Кристофер Нолан | нолан | 0.05 | Christopher Nolan | nolan
Джеймс Кэмерон | кэмерон, камерон | 0.04 | James Cameron | cameron
Фёдор Бондарчук | бондарчук, федор бондарчук | 0.03 | Fyodor Bondarchuk | bondarchuk
Алексей Балабанов | балабанов | 0.025 | Aleksei Balabanov | balabanov
Георгий Данелия | данелия | 0.02 | Georgiy Daneliya | daneliya, danelia
Альфред Хичкок | хичкок | 0.02 | Alfred Hitchcock | hitchcock
Стэнли Кубрик | кубрик | 0.015 | Stanley Kubrick | kubrick
Мартин Скорсезе | скорсезе | 0.015 | Martin Scorsese | scorsese
Сергей Эйзенштейн | эйзенштейн | 0.012 | Sergei Eisenstein | eisenstein
Владимир Меньшов | меньшов | 0.012 | Vladimir Menshov | menshov
Тим Бёртон | бертон, тим бертон | 0.012 | Tim Burton | burton
Андрей Звягинцев | звягинцев | 0.01 | Andrey Zvyagintsev | zvyagintsev
Чарли Чаплин | чаплин | 0.01 | Charlie Chaplin | chaplin
Гай Ричи | | 0.01 | Guy Ritchie | ritchie
Джордж Лукас | лукас | 0.008 | George Lucas | lucas
Фрэнсис Форд Коппола | коппола | 0.008 | Francis Ford Coppola | coppola
Сергей Бондарчук | | 0.008 | Sergei Bondarchuk |
Федерико Феллини | феллини | 0.008 | Federico Fellini | fellini
Станислав Говорухин | говорухин | 0.006 | Stanislav Govorukhin | govorukhin
Андрей Кончаловский | кончаловский | 0.006 | Andrei Konchalovsky | konchalovsky
Тимур Бекмамбетов | бекмамбетов | 0.006 | Timur Bekmambetov | bekmambetov
Питер Джексон | | 0.006 | Peter Jackson |
Ридли Скотт | | 0.006 | Ridley Scott |
Хаяо Миядзаки | миядзаки | 0.006 | Hayao Miyazaki | miyazaki
Вуди Аллен | | 0.005 | Woody Allen |
Дэвид Линч | линч | 0.005 | David Lynch | lynch
Уэс Андерсон | | 0.005 | Wes Anderson |
Дэвид Финчер | финчер | 0.005 | David Fincher | fincher
Люк Бессон | бессон | 0.005 | Luc Besson | besson
Ларс фон Триер | фон триер, триер | 0.004 | Lars von Trier | von trier
Акира Куросава | куросава | 0.004 | Akira Kurosawa | kurosawa
Педро Альмодовар | альмодовар | 0.004 | Pedro Almodóvar | almodovar
Гильермо дель Торо | дель торо | 0.004 | Guillermo del Toro | del toro
Дени Вильнёв | вильнев, дени вильнев | 0.004 | Denis Villeneuve | villeneuve
Эмир Кустурица | кустурица | 0.004 | Emir Kusturica | kusturica
Карен Шахназаров | шахназаров | 0.004 | Karen Shakhnazarov | shakhnazarov
Валерий Тодоровский | тодоровский | 0.003 | Valery Todorovsky | todorovsky
Алексей Герман | герман | 0.003 | Aleksei German | german
Кира Муратова | муратова | 0.003 | Kira Muratova | muratova
Лариса Шепитько | шепитько | 0.003 | Larisa Shepitko | shepitko
Татьяна Лиознова | лиознова | 0.003 | Tatyana Lioznova | lioznova
Марк Захаров | | 0.003 | Mark Zakharov |
Василий Шукшин | шукшин | 0.003 | Vasily Shukshin | shukshin
Ингмар Бергман | бергман | 0.003 | Ingmar Bergman | bergman
Грета Гервиг | гервиг | 0.003 | Greta Gerwig | gerwig
Александр Сокуров | сокуров | 0.002 | Alexander Sokurov | sokurov
Павел Лунгин | лунгин | 0.002 | Pavel Lungin | lungin
Рената Литвинова | литвинова | 0.002 | Renata Litvinova | litvinova
Валерия Гай Германика | гай германика, германика | 0.002 | Valeria Gai Germanika | germanika
София Коппола | | 0.002 | Sofia Coppola |
Кэтрин Бигелоу | бигелоу | 0.002 | Kathryn Bigelow | bigelow
Жан-Люк Годар | годар | 0.002 | Jean-Luc Godard | godard
Анна Меликян | меликян | 0.0015 | Anna Melikian | melikian
Хлоя Чжао | чжао | 0.001 | Chloé Zhao | chloe zhao
"""

C3 = """
Гречневая | гречка, гречневая каша | 0.3 | Buckwheat | buckwheat porridge, kasha
Овсяная | овсянка, геркулес, овсяная каша | 0.22 | Porridge (oats) | oatmeal, oats, porridge
Манная | манка, манная каша | 0.14 | Semolina | semolina porridge, cream of wheat
Рисовая | рисовая каша, рис | 0.07 | Rice porridge | rice pudding, congee
Пшённая | пшенная, пшено | 0.06 | Millet porridge | millet
Перловая | перловка, перлотка | 0.03 | Pearl barley | barley porridge
Кукурузная | кукурузная каша | 0.015 | Cornmeal porridge | grits
Ячневая | ячка, ячменная | 0.012 | Barley grits | barley
Гурьевская | гурьевская каша | 0.01 | Guryev porridge | guriev porridge
Тыквенная | с тыквой, тыква | 0.008 | Pumpkin porridge | pumpkin
Пшеничная | артек, полтавская | 0.008 | Wheat porridge | wheat
Каша из топора | | 0.006 | Axe porridge | stone soup
Молочная | молочная каша | 0.006 | Milk porridge |
Дружба | каша дружба | 0.005 | Druzhba (rice and millet) | druzhba
Булгур | | 0.004 | Bulgur |
Мамалыга | | 0.004 | Mamaliga | mamaliga
Полента | | 0.003 | Polenta |
Кутья | | 0.003 | Kutia | kutya
Киноа | | 0.003 | Quinoa |
Полбяная | полба | 0.003 | Spelt porridge | spelt
Кускус | кус кус | 0.003 | Couscous |
Гороховая | горох, гороховое пюре | 0.003 | Pea porridge | pease pudding
Чечевичная | чечевица | 0.002 | Lentil porridge | lentils
Льняная | лен | 0.002 | Flaxseed porridge | flaxseed
Толокно | | 0.002 | Tolokno (oat flour) | tolokno
Кулеш | | 0.002 | Kulesh |
Солдатская | с тушенкой, каша с тушенкой | 0.002 | Soldier's porridge | porridge with stewed meat
Берёзовая каша | березовая каша | 0.001 | Birch porridge (a flogging) | birch porridge
Амарантовая | амарант | 0.001 | Amaranth porridge | amaranth
Саламата | | 0.0005 | Salamata |
"""

C4 = """
Скотч | клейкая лента, липкая лента, изолента | 0.2 | Sticky tape | tape, sellotape, duct tape
Мёд | мед | 0.18 | Honey |
Клей | | 0.15 | Glue |
Жвачка | жевательная резинка, жевачка | 0.08 | Chewing gum | gum
Руки | пальцы, липкие руки | 0.05 | Hands | fingers, sticky fingers
Варенье | джем | 0.03 | Jam |
Конфета | леденец, карамель, ириска | 0.03 | Sweet | candy, lollipop, toffee
Сироп | | 0.025 | Syrup |
Пластырь | | 0.02 | Plaster | band-aid, sticking plaster
Лента от мух | липучка для мух, мухоловка | 0.02 | Flypaper | fly tape
Смола | живица | 0.02 | Resin | sap, tar
Слайм | лизун | 0.015 | Slime |
Сгущёнка | сгущенка, сгущенное молоко | 0.015 | Condensed milk |
Наклейка | стикер, стикеры | 0.015 | Sticker | stickers, post-it
Тесто | | 0.012 | Dough |
Липучка | велкро | 0.01 | Velcro |
Пот | | 0.01 | Sweat |
Паутина | | 0.01 | Cobweb | spider web
Сахарная вата | сладкая вата | 0.008 | Candy floss | cotton candy
Пол | липкий пол | 0.008 | Floor | sticky floor
Стол | | 0.006 | Table |
Сок | | 0.006 | Juice |
Блеск для губ | блеск | 0.006 | Lip gloss |
Кола | газировка, лимонад | 0.006 | Cola | fizzy drink, soda
Пластилин | | 0.005 | Plasticine |
Сопли | | 0.005 | Snot |
Рис | клейкий рис | 0.004 | Rice | sticky rice
Клейстер | | 0.004 | Paste | wallpaper paste
Ловушка для насекомых | ловушка | 0.003 | Insect trap | glue trap
Нектар | | 0.003 | Nectar |
Росянка | | 0.003 | Sundew |
Пиво | | 0.003 | Beer |
Финики | | 0.003 | Dates |
Крем | | 0.003 | Cream |
Слизь | улитка | 0.003 | Slime (snail) | mucus
Грязь | | 0.003 | Mud |
Лак | | 0.002 | Varnish | nail polish
Страх | липкий страх | 0.002 | Fear |
Взгляд | | 0.001 | Gaze | stare
Лист | клейкие листочки | 0.001 | Leaf | young leaves
"""

C5 = """
У лукоморья дуб зелёный | у лукоморья, лукоморье, руслан и людмила, у лукоморья дуб зеленый | 0.22 | By the curved seashore an oak stands green | lukomorye, ruslan and ludmila
Я помню чудное мгновенье | к керн | 0.14 | I remember a wonderful moment | to kern
Бородино | скажи ка дядя | 0.08 | Borodino |
Зимнее утро | мороз и солнце, мороз и солнце день чудесный | 0.07 | Winter Morning | frost and sun
Наша Таня громко плачет | мячик | 0.05 | Our Tanya is crying loudly | the ball
В лесу родилась ёлочка | ёлочка, елочка, в лесу родилась елочка | 0.04 | A little fir tree was born in the forest | the little fir tree
Белая берёза | береза, белая береза под моим окном | 0.04 | White birch | the birch, birch
Мой дядя самых честных правил | евгений онегин | 0.035 | My uncle, man of firm convictions | eugene onegin
Парус | белеет парус одинокий | 0.03 | The Sail | a lonely sail is gleaming white
Я вас любил | я вас любил любовь еще быть может | 0.03 | I loved you | i loved you once
Умом Россию не понять | | 0.025 | Russia cannot be understood with the mind |
Весенняя гроза | люблю грозу в начале мая | 0.025 | Spring Thunderstorm | i love a storm in early may
Зимний вечер | буря мглою небо кроет | 0.02 | Winter Evening | a storm covers the sky with darkness
Идёт бычок, качается | бычок, идет бычок качается | 0.02 | The little bull walks swaying | the bull
Ночь, улица, фонарь, аптека | ночь улица фонарь аптека | 0.02 | Night, street, lamp, drugstore | night street lamp pharmacy
Жди меня | | 0.015 | Wait for Me |
Письмо Татьяны | я к вам пишу | 0.015 | Tatyana's Letter | i write to you
Уронили мишку на пол | мишка | 0.015 | They dropped the teddy on the floor | the teddy bear
Зайку бросила хозяйка | зайка | 0.012 | The bunny was left by its owner | the bunny
Мне нравится, что вы больны не мной | мне нравится что вы больны не мной | 0.012 | I like that you are not obsessed with me |
Письмо матери | ты жива еще моя старушка | 0.012 | Letter to Mother |
Зимняя ночь | мело мело по всей земле, свеча горела на столе | 0.01 | Winter Night | a candle burned on the table
Что такое хорошо и что такое плохо | что такое хорошо | 0.01 | What Is Good and What Is Bad |
Утёс | ночевала тучка золотая, утес | 0.008 | The Cliff |
Узник | сижу за решеткой в темнице сырой | 0.008 | The Prisoner |
Стихи о советском паспорте | | 0.008 | Verses about the Soviet Passport |
Я памятник себе воздвиг нерукотворный | памятник, exegi monumentum | 0.008 | I have raised a monument not made by hands | exegi monumentum
Дядя Стёпа | дядя степа | 0.008 | Uncle Styopa |
Мойдодыр | | 0.008 | Moidodyr |
Телефон | у меня зазвонил телефон | 0.006 | The Telephone |
Тучи | тучки небесные вечные странники | 0.006 | Clouds |
Смерть поэта | погиб поэт невольник чести | 0.006 | Death of the Poet |
Однажды в студёную зимнюю пору | мужичок с ноготок, однажды в студеную зимнюю пору | 0.006 | Once in the Freezing Winter Season | little man the size of a fingernail
Выхожу один я на дорогу | | 0.006 | Alone I Set Out on the Road |
Не жалею, не зову, не плачу | не жалею не зову не плачу | 0.006 | I Do Not Regret, I Do Not Call, I Do Not Cry |
Шаганэ ты моя, Шаганэ | шаганэ | 0.005 | Shagane, My Shagane | shagane
Зима! Крестьянин, торжествуя | зима крестьянин торжествуя | 0.005 | Winter! The peasant, triumphant |
Послушайте! | послушайте ведь если звезды зажигают | 0.005 | Listen! |
Есть женщины в русских селеньях | коня на скаку остановит | 0.005 | There Are Women in Russian Villages |
Железная дорога | | 0.004 | The Railway |
Незнакомка | | 0.004 | The Stranger |
Я встретил вас | | 0.004 | I Met You |
Сероглазый король | | 0.003 | The Grey-Eyed King |
Я убит подо Ржевом | | 0.003 | I Was Killed near Rzhev |
Не выходи из комнаты | | 0.003 | Don't Leave the Room |
Быть знаменитым некрасиво | | 0.003 | It Is Not Becoming to Be Famous |
Пророк | | 0.003 | The Prophet |
Анчар | | 0.002 | The Upas Tree |
Silentium! | силенциум, молчи скрывайся и таи | 0.002 | Silentium! |
Детство | вот моя деревня | 0.002 | Childhood (Here Is My Village) | here is my village
Весна | травка зеленеет солнышко блестит | 0.002 | Spring (The Grass Is Turning Green) | the grass is turning green
Я пришёл к тебе с приветом | я пришел к тебе с приветом | 0.002 | I Came to You with Greetings |
Шёпот, робкое дыханье | шепот робкое дыханье | 0.002 | Whisper, Timid Breathing |
Если | если ты спокоен | 0.002 | If (Kipling) | if
Ворон | | 0.002 | The Raven |
Сонет 66 | зову я смерть | 0.001 | Sonnet 66 |
Гамлет | гул затих | 0.001 | Hamlet (Pasternak) | the hum died down
"""

C6 = """
Памятник Ленину | ленин, памятник ленина | 0.25 | Lenin statue | lenin, lenin monument
Улица Ленина | | 0.15 | Lenin Street |
Пятёрочка | пятерочка | 0.05 | Pyaterochka (supermarket) | pyaterochka
Сбербанк | сбер, отделение сбербанка | 0.04 | Sberbank | sber
Администрация | мэрия, горсовет | 0.04 | Town hall | city hall, administration
Вечный огонь | | 0.03 | Eternal flame |
Ямы на дорогах | ямы, плохие дороги, дороги | 0.03 | Potholes | bad roads
Школа | | 0.03 | School |
Больница | поликлиника | 0.03 | Hospital | clinic
Почта | почта россии | 0.03 | Post office | russian post
Церковь | храм, собор | 0.03 | Church | cathedral
Вокзал | автовокзал, автостанция | 0.025 | Station | railway station, bus station
Парк | парк культуры и отдыха | 0.025 | Park |
Магнит | | 0.025 | Magnit (supermarket) | magnit
Пункт выдачи | вайлдберриз, wildberries, озон, ozon | 0.02 | Parcel pickup point | wildberries, ozon
Аптека | | 0.02 | Pharmacy | chemist
Полиция | отделение полиции | 0.02 | Police station | police
Дом культуры | дк | 0.02 | House of Culture | culture house
Торговый центр | тц | 0.02 | Shopping centre | mall, shopping mall
Хрущёвки | хрущевки, панельки, панельные дома | 0.015 | Khrushchyovkas | khrushchyovka, prefab blocks
Шаурма | шаверма | 0.015 | Shawarma |
Красное и Белое | красное белое | 0.015 | Krasnoe & Beloe (liquor store) | krasnoe i beloe
Центральная площадь | площадь ленина, площадь | 0.015 | Central square | main square, lenin square
Улица Мира | | 0.012 | Mira Street | peace street
Улица Гагарина | | 0.012 | Gagarin Street |
Советская улица | улица советская | 0.012 | Sovetskaya Street | soviet street
Улица Пушкина | | 0.01 | Pushkin Street |
Суши | роллы, суши бар | 0.01 | Sushi bar | sushi
ЗАГС | загс | 0.01 | Registry office | registry
Рынок | базар | 0.01 | Market |
МФЦ | | 0.01 | One-stop public service centre | mfc
Военкомат | | 0.008 | Military enlistment office | draft office
Fix Price | фикс прайс | 0.008 | Fix Price |
Кинотеатр | кино | 0.008 | Cinema |
Стадион | | 0.008 | Stadium |
Кладбище | | 0.008 | Cemetery |
Библиотека | | 0.006 | Library |
Детский сад | садик | 0.006 | Kindergarten |
Вкусно и точка | макдоналдс | 0.006 | Vkusno i tochka (former McDonald's) | mcdonald's
Бабушки у подъезда | бабушки на лавочке | 0.005 | Grannies on the bench | grannies
Голуби | | 0.005 | Pigeons |
Бродячие собаки | собаки | 0.005 | Stray dogs |
Пробки | | 0.005 | Traffic jams |
Гаражи | | 0.004 | Garages |
Гопники | гопота | 0.004 | Gopniks |
Мэр | глава города | 0.004 | Mayor |
Доска почёта | доска почета | 0.003 | Board of honour |
Ларёк | ларек | 0.003 | Kiosk |
Лужи | | 0.003 | Puddles |
Набережная | | 0.002 | Embankment |
"""

C7 = """
Грязная посуда | посуда | 0.25 | Dirty dishes | dishes, washing up
Салаты | еда, остатки еды, оливье, объедки | 0.18 | Leftover salads | leftovers, food
Мусор | | 0.12 | Rubbish | trash, garbage
Пустые бутылки | бутылки, тара | 0.06 | Empty bottles | bottles
Похмелье | головная боль | 0.06 | Hangover | headache
Воспоминания | память | 0.05 | Memories | memory
Фотографии | фото, видео | 0.04 | Photos | pictures, videos
Конфетти | | 0.03 | Confetti |
Подарки | | 0.03 | Presents | gifts
Воздушные шары | шарики, шары | 0.02 | Balloons |
Усталость | | 0.02 | Tiredness | fatigue, exhaustion
Беспорядок | бардак | 0.02 | Mess |
Ёлка | елка | 0.015 | Christmas tree | tree
Лишний вес | лишние килограммы | 0.015 | Extra weight | extra pounds
Мишура | | 0.01 | Tinsel |
Торт | кусок торта | 0.01 | Cake |
Долги | | 0.01 | Debts |
Пустой кошелёк | пустой кошелек, нет денег | 0.01 | Empty wallet | no money
Цветы | букет | 0.01 | Flowers | bouquet
Мандариновые корки | корки | 0.01 | Tangerine peel | peel
Обёрточная бумага | оберточная бумага, упаковка | 0.01 | Wrapping paper | packaging
Серпантин | | 0.008 | Streamers |
Пятна на скатерти | пятна | 0.008 | Stains on the tablecloth | stains
Недопитое шампанское | шампанское, алкоголь | 0.008 | Leftover champagne | champagne
Конфеты | | 0.006 | Sweets | candy
Грусть | пустота | 0.005 | Sadness | emptiness
Гости | спящие гости | 0.005 | Guests | sleeping guests
Окурки | | 0.005 | Cigarette butts |
Хлопушки | | 0.005 | Party poppers |
Гильзы от петард | петарды, фейерверки | 0.005 | Spent fireworks | firecrackers
Открытки | | 0.005 | Cards | greeting cards
Свечи | огарки | 0.004 | Candles |
Пластиковые стаканы | одноразовая посуда, стаканчики | 0.004 | Plastic cups | paper plates
Тишина | | 0.004 | Silence | quiet
Стыд | | 0.003 | Shame | embarrassment
Новые знакомства | знакомства | 0.003 | New acquaintances | new friends
Синяки | | 0.002 | Bruises |
Колпаки | праздничные колпаки | 0.002 | Party hats |
Хлеб | | 0.002 | Bread |
Злые соседи | соседи | 0.002 | Angry neighbours | neighbours
"""

# ---------------- rejects ----------------
COCKTAIL_WHY = {
    "коктейль молотова": "это зажигательная смесь, а не напиток",
    "шампанское": "это вино, а не смесь",
    "водка": "это крепкий напиток, а не коктейль",
    "виски": "это крепкий напиток, а не коктейль",
    "ром": "это крепкий напиток, а не коктейль",
    "джин": "это крепкий напиток; джин-тоник засчитывается",
    "текила": "это крепкий напиток; текила санрайз засчитывается",
    "абсент": "это крепкий напиток, а не коктейль",
    "пиво": "это напиток, а не смесь; ёрш засчитывается",
    "смузи": "это пюре из фруктов, а не коктейль",
}
EN_COCKTAIL_WHY = {
    "molotov cocktail": "it is an incendiary weapon, not a drink",
    "champagne": "it is a wine, not a mixed drink",
    "vodka": "it is a spirit, not a cocktail",
    "whiskey": "it is a spirit, not a cocktail",
    "rum": "it is a spirit, not a cocktail",
    "gin": "it is a spirit; gin and tonic counts",
    "tequila": "it is a spirit; tequila sunrise counts",
    "absinthe": "it is a spirit, not a cocktail",
    "beer": "it is a drink, not a mix; yorsh counts",
    "smoothie": "it is blended fruit, not a cocktail",
}
PEN_WHY = {
    "крит": "это остров",
    "сахалин": "это остров",
    "гренландия": "это остров",
    "мадагаскар": "это остров",
    "новая земля": "это архипелаг",
    "австралия": "это материк",
    "кавказ": "это горы и перешеек между морями, а не полуостров",
    "карельский перешеек": "это перешеек",
    "италия": "это страна; полуостров называется Апеннинским",
    "испания": "это страна; полуостров называется Пиренейским",
}
EN_PEN_WHY = {
    "crete": "it is an island", "sakhalin": "it is an island", "greenland": "it is an island",
    "madagascar": "it is an island", "australia": "it is a continent",
    "caucasus": "it is a mountain range and an isthmus, not a peninsula",
    "karelian isthmus": "it is an isthmus",
    "italy": "it is a country; the peninsula is the Apennine Peninsula",
    "spain": "it is a country; the peninsula is the Iberian Peninsula",
}
TALE_WHY = {
    "золушка": "это сказка Шарля Перро",
    "красная шапочка": "это сказка Шарля Перро",
    "спящая красавица": "это сказка Шарля Перро",
    "кот в сапогах": "это сказка Шарля Перро",
    "мальчик с пальчик": "это сказка Шарля Перро",
    "белоснежка": "это сказка братьев Гримм",
    "бременские музыканты": "это сказка братьев Гримм",
    "гензель и гретель": "это сказка братьев Гримм",
    "рапунцель": "это сказка братьев Гримм",
    "щелкунчик": "это сказка Гофмана",
    "карлсон": "это повесть Астрид Линдгрен",
    "маленький принц": "это сказка Антуана де Сент-Экзюпери",
    "двенадцать месяцев": "это сказка Самуила Маршака",
    "морозко": "это русская народная сказка",
    "холодное сердце": "это мультфильм Disney по мотивам «Снежной королевы»",
}
EN_TALE_WHY = {
    "cinderella": "a Charles Perrault tale", "little red riding hood": "a Charles Perrault tale",
    "sleeping beauty": "a Charles Perrault tale", "puss in boots": "a Charles Perrault tale",
    "snow white": "a Brothers Grimm tale", "the bremen town musicians": "a Brothers Grimm tale",
    "hansel and gretel": "a Brothers Grimm tale", "rapunzel": "a Brothers Grimm tale",
    "the nutcracker": "a tale by E. T. A. Hoffmann", "karlsson-on-the-roof": "a book by Astrid Lindgren",
    "the little prince": "a book by Antoine de Saint-Exupéry",
    "frozen": "a Disney film loosely based on The Snow Queen",
}
SKY_WHY = {
    "сириус": "звезда за пределами Солнечной системы",
    "полярная звезда": "звезда за пределами Солнечной системы",
    "альфа центавра": "звезда за пределами Солнечной системы",
    "проксима центавра": "звезда за пределами Солнечной системы",
    "млечный путь": "это галактика, а не тело Солнечной системы",
    "андромеда": "это галактика или созвездие",
    "большая медведица": "это созвездие",
    "нибиру": "такой планеты нет",
    "оумуамуа": "межзвёздный объект, пролетел через Солнечную систему",
}
EN_SKY_WHY = {
    "sirius": "a star outside the Solar System", "polaris": "a star outside the Solar System",
    "alpha centauri": "a star outside the Solar System", "proxima centauri": "a star outside the Solar System",
    "milky way": "it is a galaxy, not a Solar System body", "andromeda": "a galaxy or a constellation",
    "big dipper": "it is an asterism, not a body", "great bear": "it is a constellation",
    "nibiru": "there is no such planet", "oumuamua": "an interstellar object that passed through the Solar System",
}
TURK_WHY = {
    "чай": "пришло из китайского",
    "кофе": "пришло через голландский или английский",
    "тамада": "пришло из грузинского",
    "шоколад": "пришло через европейские языки из языка ацтеков",
    "кефир": "происхождение спорное: чаще выводят из осетинского",
    "кимоно": "это японское слово",
}
EN_TURK_WHY = {
    "chai": "from Chinese", "tea": "from Chinese",
    "coffee": "came through Dutch or English",
    "tamada": "from Georgian",
    "chocolate": "came through European languages from Nahuatl",
    "kimono": "a Japanese word",
}
HOCKEY_WHY = {
    "аршавин": "футболист",
    "лев яшин": "известен как футбольный вратарь",
    "николай озеров": "спортивный комментатор, а не хоккеист",
    "озеров": "спортивный комментатор, а не хоккеист",
    "ирина роднина": "фигуристка",
    "шайба": "это снаряд, а не хоккеист",
}
EN_HOCKEY_WHY = {
    "arshavin": "a footballer", "lev yashin": "known as a football goalkeeper",
    "nikolai ozerov": "a sports commentator, not a player", "irina rodnina": "a figure skater",
    "puck": "it is the puck, not a player",
}
NEW_WHY = {"старое": "это противоположность", "старый": "это противоположность", "новое": "нужно назвать то, что бывает новым"}
EN_NEW_WHY = {"old": "that is the opposite", "something old": "that is the opposite", "new": "name a thing that can be new"}

rare = [
    prompt("d12r1", "Назовите коктейль", "Смешанный напиток", ["коктейль"], R1, 0.0005,
           list(COCKTAIL_WHY),
           {"c": "Сазерак", "why": "в 2008 году законодатели Луизианы объявили его официальным коктейлем Нового Орлеана"},
           hint="Засчитывать смешанные напитки: классические и авторские алкогольные коктейли, шоты (Б-52, Боярский), горячие (глинтвейн, грог, пунш) и безалкогольные (молочный коктейль). Чистые напитки (водка, виски, шампанское, пиво) и коктейль Молотова не засчитывать.",
           why=COCKTAIL_WHY,
           en={"text": "Name a cocktail", "note": "A mixed drink",
               "hint": "Count mixed drinks: classic and modern cocktails, shots (B-52), hot ones (mulled wine, grog, punch) and alcohol-free ones (milkshake). Plain drinks (vodka, whiskey, champagne, beer) and the Molotov cocktail do not count.",
               "strip": "cocktail, the, a", "reject": ", ".join(EN_COCKTAIL_WHY), "why": EN_COCKTAIL_WHY,
               "golden": "in 2008 the Louisiana Legislature proclaimed it the official cocktail of New Orleans"}),
    prompt("d12r2", "Назовите полуостров", "", ["полуостров", "п-ов"], R2, 0.0005,
           list(PEN_WHY),
           {"c": "Пелопоннес", "why": "его имя значит «остров Пелопа», и после постройки Коринфского канала он и правда стал, по сути, островом"},
           hint="Засчитывать полуострова любой части света, крупные и малые (Крым, Апеннинский, Кейп-Код). Острова, архипелаги, материки и перешейки не засчитывать. Страну засчитывать, только если так же называется полуостров (Корея, Катар, Аляска).",
           why=PEN_WHY,
           en={"text": "Name a peninsula",
               "hint": "Count peninsulas anywhere, large or small (Crimea, Apennine, Cape Cod). Islands, archipelagos, continents and isthmuses do not count. A country counts only when the peninsula has the same name (Korea, Qatar, Alaska).",
               "strip": "peninsula, the", "reject": ", ".join(EN_PEN_WHY), "why": EN_PEN_WHY,
               "golden": "its name means \"island of Pelops\", and since the Corinth Canal was dug it has in effect become an island"}),
    prompt("d12r3", "Назовите сказку Андерсена", "Ханс Кристиан Андерсен", ["сказка", "андерсен"], R3, 0.0005,
           list(TALE_WHY),
           {"c": "Тень", "why": "это первый большой текст, напечатанный на эсперанто: в 1888 году его поместил во «Вторую книгу» сам создатель языка Заменгоф"},
           hint="Засчитывать сказки и истории Ханса Кристиана Андерсена под любым из русских переводов названия (Новое платье короля = Голый король). Сказки Перро, братьев Гримм, Гофмана, Пушкина и народные не засчитывать.",
           why=TALE_WHY,
           en={"text": "Name a fairy tale by Hans Christian Andersen", "note": "Hans Christian Andersen",
               "hint": "Count tales and stories by Hans Christian Andersen under any common translation of the title. Tales by Perrault, the Brothers Grimm, Hoffmann or folk tales do not count.",
               "strip": "tale, fairy tale, andersen, the", "reject": ", ".join(EN_TALE_WHY), "why": EN_TALE_WHY,
               "golden": "it became the first text of real length published in Esperanto: the language's creator Zamenhof included it in his 1888 Second Book"}),
    prompt("d12r4", "Назовите небесное тело Солнечной системы (планету, спутник, карликовую планету, комету)", "Звёзды других систем и созвездия не подходят",
           ["планета", "спутник", "карликовая планета", "комета", "астероид"], R4, 0.0005,
           list(SKY_WHY),
           {"c": "Хаумеа", "why": "делает оборот вокруг оси за 3,9 часа: быстрее всех известных тел Солнечной системы, которые собственная гравитация сделала округлыми; и у неё есть кольцо"},
           hint="Засчитывать планеты, спутники, карликовые планеты, кометы и астероиды Солнечной системы, а также Солнце. Звёзды других систем (Сириус), галактики, созвездия и выдуманные планеты (Нибиру) не засчитывать.",
           why=SKY_WHY,
           en={"text": "Name a body of the Solar System (a planet, moon, dwarf planet or comet)", "note": "Stars of other systems and constellations do not count",
               "hint": "Count planets, moons, dwarf planets, comets and asteroids of the Solar System, and the Sun. Stars of other systems (Sirius), galaxies, constellations and made-up planets (Nibiru) do not count.",
               "strip": "planet, moon, dwarf planet, comet, asteroid, the", "reject": ", ".join(EN_SKY_WHY), "why": EN_SKY_WHY,
               "golden": "it spins once every 3.9 hours, faster than any other known Solar System body rounded by its own gravity; and it has a ring"}),
    prompt("d12r5", "Назовите слово, которое пришло в русский язык из тюркских языков", "Татарский, турецкий, казахский и другие",
           ["слово"], R5, 0.0005,
           list(TURK_WHY),
           {"c": "Таможня", "why": "от тюркского и монгольского «тамга»: так звали клеймо, а во времена Золотой Орды торговую пошлину"},
           hint="Засчитывать русские слова, заимствованные из тюркских языков (по этимологическим словарям Фасмера, Черных), в том числе слова персидского или арабского корня, пришедшие через тюркские (базар, сарай, чемодан). Слова, пришедшие другим путём (чай, кофе, тамада), не засчитывать. В английской версии засчитывать русское слово или его перевод.",
           why=TURK_WHY,
           en={"text": "Name a Russian word borrowed from the Turkic languages", "note": "In Russian or as its English translation",
               "hint": "Count Russian words borrowed from Turkic languages (Vasmer's etymological dictionary), including words with Persian or Arabic roots that came through Turkic (bazar, saray, chemodan). Accept the Russian word or its English translation. Words that came another way (chai, kofe, tamada) do not count.",
               "strip": "word, the", "reject": ", ".join(EN_TURK_WHY), "why": EN_TURK_WHY,
               "golden": "from the Turkic and Mongolian \"tamga\": a brand mark, and in the Golden Horde a trade duty"}),
    prompt("d12r6", "Назовите хоккеиста или хоккеистку", "Любой страны и эпохи", ["хоккеист", "хоккеистка"], R6, 0.0005,
           list(HOCKEY_WHY),
           {"c": "Манон Реом", "why": "первая женщина, сыгравшая в матче одной из главных профессиональных лиг Северной Америки: в 1992 году она стояла в воротах «Тампа-Бэй» в предсезонной игре НХЛ"},
           hint="Засчитывать реальных хоккеистов и хоккеисток любой страны и эпохи (хоккей с шайбой, также с мячом). Фамилию без имени засчитывать, если она однозначно указывает на хоккеиста. Тренеров засчитывать, если они сами играли (Тарасов, Тихонов). Футболистов, фигуристов и комментаторов не засчитывать.",
           why=HOCKEY_WHY,
           en={"text": "Name an ice hockey player", "note": "Any country, any era",
               "hint": "Count real hockey players of any country and era (ice hockey, also bandy). A surname alone counts when it clearly points to a hockey player. Coaches count if they played themselves. Footballers, figure skaters and commentators do not count.",
               "strip": "hockey player, player, the", "reject": ", ".join(EN_HOCKEY_WHY), "why": EN_HOCKEY_WHY,
               "golden": "the first woman to play in a game of a major North American pro league: in 1992 she kept goal for Tampa Bay in an NHL preseason game"}),
    prompt("d12r7", "Назовите то, что бывает новым", "", ["новый", "новая", "новое", "новые"], R7, 0.0005,
           list(NEW_WHY),
           {"c": "Звезда", "why": "новыми астрономы зовут давно существующие звёзды: белый карлик в тесной паре вдруг вспыхивает в тысячи и миллионы раз ярче"},
           hint="Засчитывать всё, что можно назвать новым: вещи, события, люди, устойчивые выражения и названия (новый русский, Новый Завет, Новая Зеландия, новолуние).",
           why=NEW_WHY,
           en={"text": "Name something that can be new",
               "hint": "Count anything that can be called new: things, events, people, set phrases and names (New Testament, New Zealand, new moon).",
               "strip": "new, the, a", "reject": ", ".join(EN_NEW_WHY), "why": EN_NEW_WHY,
               "golden": "a nova is an old star, not a new one: a white dwarf in a close pair suddenly flares up thousands to millions of times brighter"}),
]

common = [
    prompt("d12c1", "Назовите то, что делают 1 января", "", [], C1, 0.002, [],
           en={"text": "Name something people do on 1 January"}),
    prompt("d12c2", "Назовите кинорежиссёра или кинорежиссёрку", "", ["режиссер", "кинорежиссер"], C2, 0.002,
           ["пушкин", "никулин"],
           hint="Засчитывать режиссёров игрового и анимационного кино любой страны, в том числе актёров, которые сами снимали фильмы (Чаплин, Михалков, Шукшин).",
           why={"пушкин": "писатель, а не режиссёр", "никулин": "актёр, а не режиссёр"},
           en={"text": "Name a film director", "strip": "director, film director, the",
               "hint": "Count directors of feature and animated films from any country, including actors who directed films themselves (Chaplin, Mikhalkov).",
               "reject": "brad pitt", "why": {"brad pitt": "an actor, not a director"}}),
    prompt("d12c3", "Назовите кашу", "", ["каша"], C3, 0.002, ["ризотто", "мюсли", "плов"],
           why={"ризотто": "это итальянское блюдо из риса, а не каша", "мюсли": "это хлопья, а не каша", "плов": "это блюдо из риса, а не каша"},
           en={"text": "Name a kind of porridge", "strip": "porridge, the",
               "reject": "risotto, muesli, pilaf",
               "why": {"risotto": "an Italian rice dish, not porridge", "muesli": "cereal, not porridge", "pilaf": "a rice dish, not porridge"}}),
    prompt("d12c4", "Назовите то, что бывает липким", "", [], C4, 0.002, [],
           en={"text": "Name something that can be sticky"}),
    prompt("d12c5", "Назовите стихотворение, которое многие знают наизусть", "Название или первая строка", ["стихотворение", "стих"], C5, 0.002,
           ["евгений онегин целиком", "песня"],
           hint="Засчитывать стихотворения любых поэтов, в том числе детские (Барто, Чуковский, Маршак) и отрывки, которые учат как отдельное стихотворение (вступление к «Руслану и Людмиле», письмо Татьяны). Можно назвать по первой строке.",
           why={"евгений онегин целиком": "роман в стихах целиком наизусть не знают; засчитывается отрывок", "песня": "нужно назвать конкретное стихотворение"},
           en={"text": "Name a poem many people know by heart", "note": "Title or first line", "strip": "poem, verse, the",
               "hint": "Count poems by any poet, including children's poems and excerpts learnt as separate poems (the Lukomorye prologue, Tatyana's letter). A first line is fine."}),
    prompt("d12c6", "Назовите то, что есть в каждом российском городе", "", [], C6, 0.002, ["кремль", "метро"],
           why={"кремль": "кремль есть далеко не в каждом городе", "метро": "метро есть только в нескольких городах"},
           en={"text": "Name something every Russian town has", "reject": "kremlin, metro, underground",
               "why": {"kremlin": "far from every town has a kremlin", "metro": "only a few cities have a metro",
                       "underground": "only a few cities have a metro"}}),
    prompt("d12c7", "Назовите то, что остаётся после праздника", "", [], C7, 0.002, [],
           en={"text": "Name something left over after a party"}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 12, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day12.json (written by scripts/gen_day12.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
