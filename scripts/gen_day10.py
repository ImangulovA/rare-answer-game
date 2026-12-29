"""Generate content/days/day10.json and content/en/day10_en.txt (game day 10, 2026-12-30; country day, «Новый год близко»).

Usage (from the project folder):
    python scripts/gen_day10.py content/days/day10.json content/en/day10_en.txt
    python scripts/add_en.py content/days/day10.json content/en/day10_en.txt
    python scripts/verify_day.py content/days/day10.json

Prompts: docs/PLAN_DAYS_3_12.md § "Day 10" (no draft; answer lists and golden designed here, modelled on gen_day2.py).
Order in the file (mixed, no two prompts of one category next to each other, CATEGORIES § 7):
    Rare:   d10r1 ЕДА салат | d10r2 МИР страна или территория Океании | d10r3 ЭКРАН «Оскар» за лучший фильм |
            d10r4 СЛОВО аббревиатура | d10r5 ТРИВИА бог или богиня Древней Греции | d10r6 ТО ЧТО бывает золотым |
            d10r7 КУЛЬТУРА персонаж Шекспира
    Common: d10c1 ТО ЧТО бывает холодным | d10c2 КУЛЬТУРА персонаж «Мастера и Маргариты» | d10c3 БЫТ ящик с инструментами |
            d10c4 ОПЫТ успеть до Нового года | d10c5 КУЛЬТУРА песня из советского мультфильма | d10c6 ЕДА пекут дома |
            d10c7 СПОРТ футболист
Wording change: plan R1 «Назовите страну Океании» -> «Назовите страну или территорию Океании»: Oceania has only 14
sovereign states (en.wikipedia.org/wiki/Oceania), too few for a rare prompt; territories (Гуам, Ниуэ, Гавайи ...) are
counted as in en.wikipedia.org/wiki/List_of_Oceanian_countries_by_population. The list still has fewer than 40 answers.

Answer line: Ru | ru aliases | share | En | en aliases. Share may be empty -> block default.
Shares are eyeball estimates (unverified), as on days 0-2: the start screen says robot judges estimate them.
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


# ---------------- d10r1 salad (ЕДА) ----------------
# Golden Уолдорф: en.wikipedia.org/wiki/Waldorf_salad (read 2026-12-21): "first created for a charity ball given in
# honor of the St. Mary's Hospital for Children on March 13, 1896 ... maître d'hôtel, Oscar Tschirky ... widely
# credited with creating the salad recipe".
R1 = """
Оливье | оливье салат, столичный, зимний, ольвье | 0.3 | Olivier salad | russian salad, olivier
Цезарь | салат цезарь, цезарь с курицей, цезарь с креветками | 0.15 | Caesar salad | caesar
Селёдка под шубой | шуба, сельдь под шубой, селедка под шубой | 0.12 | Herring under a fur coat | shuba, dressed herring
Греческий | греческий салат | 0.07 | Greek salad | horiatiki
Мимоза | | 0.05 | Mimosa salad | mimosa
Винегрет | | 0.04 | Vinegret | vinaigrette salad, beetroot salad
Крабовый | крабовый салат, салат с крабовыми палочками | 0.03 | Crab stick salad | crab salad
Овощной | салат из огурцов и помидоров, летний, весенний | 0.015 | Vegetable salad | cucumber and tomato salad, summer salad
Капрезе | | 0.012 | Caprese salad | caprese, insalata caprese
Витаминный | витаминка, капустный салат, салат из капусты | 0.012 | Vitamin salad | cabbage salad, cabbage and carrot salad
Нисуаз | нисский | 0.008 | Niçoise salad | nicoise, salade nicoise
Фруктовый | фруктовый салат | 0.008 | Fruit salad |
Гранатовый браслет | | 0.008 | Pomegranate bracelet salad | pomegranate bracelet
Морковь по-корейски | морковча, корейская морковка | 0.006 | Korean carrot salad | korean carrots, morkovcha
Свекольный | свекла с чесноком, салат из свеклы | 0.006 | Beetroot and garlic salad | beet salad
Коул слоу | коулслоу | 0.005 | Coleslaw | cole slaw
Курица с ананасами | салат с курицей и ананасами | 0.004 | Chicken and pineapple salad |
Подсолнух | | 0.004 | Sunflower salad |
Морская капуста | салат из морской капусты | 0.004 | Seaweed salad | kelp salad
Картофельный | картофельный салат | 0.004 | Potato salad |
Еврейский | еврейский салат, сырный салат | 0.004 | Jewish salad | cheese and garlic salad
Шопский | шопский салат | 0.004 | Shopska salad | shopska
Табуле | | 0.004 | Tabbouleh | tabouli
Обжорка | | 0.004 | Obzhorka salad |
Тбилиси | | 0.003 | Tbilisi salad |
Красное море | | 0.003 | Red Sea salad |
Мужской каприз | | 0.003 | Man's Whim salad |
Нежность | | 0.003 | Tenderness salad |
Лесная поляна | грибная поляна, опята под шубой | 0.003 | Forest Glade salad | mushroom glade
Фунчоза | салат с фунчозой | 0.003 | Glass noodle salad | funchoza
Гнездо глухаря | | 0.002 | Capercaillie's Nest salad |
Ташкент | | 0.002 | Tashkent salad |
Чафан | | 0.002 | Chafan salad |
Ачичук | шакароб | 0.002 | Achichuk | shakarob
Деревенский | | 0.002 | Country salad | village salad
Яичный | яичный салат | 0.002 | Egg salad |
Салат с тунцом | с тунцом | 0.002 | Tuna salad |
Чука | салат чука, вакаме | 0.002 | Chuka salad | wakame salad
Уолдорф | уолдорфский, вальдорф, вальдорфский | 0.0015 | Waldorf salad | waldorf
Кобб | салат кобб | 0.0015 | Cobb salad | cobb
Фаттуш | | 0.0012 | Fattoush |
Панцанелла | | 0.0012 | Panzanella |
Пастуший | чобан салат | 0.001 | Shepherd's salad | coban salatasi
Сом там | салат из папайи | 0.0008 | Som tam | papaya salad, green papaya salad
Гадо-гадо | | 0.0005 | Gado-gado |
Ларб | лааб | 0.0005 | Larb | laab
"""

# ---------------- d10r2 Oceania (МИР) ----------------
# Golden Кирибати: en.wikipedia.org/wiki/Kiritimati (read 2026-12-21): "Kiritimati is in the world's furthest forward
# time zone, UTC+14 ... one of the first inhabited places on Earth to experience New Year's Day".
R2 = """
Австралия | | 0.4 | Australia |
Новая Зеландия | | 0.2 | New Zealand |
Фиджи | | 0.07 | Fiji |
Папуа-Новая Гвинея | папуа новая гвинея, папуа, новая гвинея | 0.05 | Papua New Guinea | png, papua, new guinea
Самоа | западное самоа | 0.03 | Samoa | western samoa
Гавайи | гавайские острова | 0.03 | Hawaii | hawaiian islands
Тонга | | 0.02 | Tonga |
Французская Полинезия | таити | 0.015 | French Polynesia | tahiti
Палау | | 0.012 | Palau |
Науру | | 0.01 | Nauru |
Вануату | | 0.008 | Vanuatu |
Соломоновы Острова | соломоновы | 0.008 | Solomon Islands | solomons
Тувалу | | 0.008 | Tuvalu |
Кирибати | | 0.006 | Kiribati |
Маршалловы Острова | маршалловы | 0.006 | Marshall Islands | marshalls
Микронезия | федеративные штаты микронезии | 0.005 | Micronesia | federated states of micronesia
Новая Каледония | | 0.005 | New Caledonia |
Гуам | | 0.005 | Guam |
Острова Кука | | 0.004 | Cook Islands |
Остров Пасхи | рапа нуи | 0.004 | Easter Island | rapa nui
Американское Самоа | | 0.002 | American Samoa |
Северные Марианские Острова | марианские острова | 0.002 | Northern Mariana Islands | mariana islands
Ниуэ | | 0.0015 | Niue |
Западная Новая Гвинея | индонезийская новая гвинея, западное папуа | 0.0012 | Western New Guinea | west papua
Токелау | | 0.001 | Tokelau |
Острова Питкэрн | питкэрн, питкерн | 0.0008 | Pitcairn Islands | pitcairn
Уоллис и Футуна | | 0.0008 | Wallis and Futuna |
Остров Норфолк | норфолк | 0.0008 | Norfolk Island | norfolk
"""

# ---------------- d10r3 Best Picture Oscar (ЭКРАН) ----------------
# Winners list: en.wikipedia.org/wiki/Academy_Award_for_Best_Picture (read 2026-12-21; most recent winner
# One Battle After Another, 98th Academy Awards). Russian release titles from memory (unverified).
# Golden Полуночный ковбой: en.wikipedia.org/wiki/Midnight_Cowboy (read 2026-12-21): "the only X-rated film
# (equivalent of the current NC-17 rating) to win Best Picture".
R3 = """
Титаник | | 0.2 | Titanic |
Форрест Гамп | | 0.1 | Forrest Gump |
Властелин колец: Возвращение короля | возвращение короля, властелин колец 3 | 0.07 | The Lord of the Rings: The Return of the King | return of the king
Крёстный отец | крестный отец 1 | 0.06 | The Godfather | godfather
Оппенгеймер | | 0.06 | Oppenheimer |
Гладиатор | | 0.05 | Gladiator |
Паразиты | | 0.04 | Parasite |
Список Шиндлера | | 0.04 | Schindler's List |
Миллионер из трущоб | | 0.03 | Slumdog Millionaire |
Зелёная книга | | 0.03 | Green Book |
Молчание ягнят | | 0.03 | The Silence of the Lambs | silence of the lambs
Пролетая над гнездом кукушки | над кукушкиным гнездом, полет над гнездом кукушки | 0.025 | One Flew Over the Cuckoo's Nest | cuckoo's nest
Форма воды | | 0.02 | The Shape of Water | shape of water
Человек дождя | | 0.02 | Rain Man |
Храброе сердце | | 0.015 | Braveheart |
Игры разума | | 0.015 | A Beautiful Mind | beautiful mind
Унесённые ветром | | 0.015 | Gone with the Wind |
Красота по-американски | американская красота | 0.012 | American Beauty |
Отступники | | 0.012 | The Departed | departed
Король говорит! | король говорит | 0.01 | The King's Speech | king's speech
Старикам тут не место | | 0.01 | No Country for Old Men |
Всё везде и сразу | | 0.008 | Everything Everywhere All at Once | everything everywhere
Анора | | 0.008 | Anora |
Битва за битвой | | 0.008 | One Battle After Another |
Чикаго | | 0.008 | Chicago |
Касабланка | | 0.008 | Casablanca |
Бен-Гур | | 0.008 | Ben-Hur | ben hur
Артист | | 0.006 | The Artist |
Крёстный отец 2 | крестный отец часть 2, крестный отец ii | 0.006 | The Godfather Part II | godfather 2, godfather part 2
Малышка на миллион | | 0.006 | Million Dollar Baby |
Амадей | | 0.006 | Amadeus |
Бёрдмэн | бердмэн, бердман | 0.005 | Birdman |
Звуки музыки | | 0.005 | The Sound of Music | sound of music
Лунный свет | | 0.005 | Moonlight |
12 лет рабства | двенадцать лет рабства | 0.005 | 12 Years a Slave | twelve years a slave
Повелитель бури | | 0.004 | The Hurt Locker | hurt locker
Операция «Арго» | арго | 0.004 | Argo |
Танцующий с волками | | 0.004 | Dances with Wolves |
Рокки | | 0.004 | Rocky |
Взвод | | 0.003 | Platoon |
Вестсайдская история | | 0.003 | West Side Story |
Влюблённый Шекспир | | 0.003 | Shakespeare in Love |
Английский пациент | | 0.003 | The English Patient | english patient
Ганди | | 0.003 | Gandhi |
Последний император | | 0.003 | The Last Emperor | last emperor
Моя прекрасная леди | | 0.003 | My Fair Lady |
Лоуренс Аравийский | | 0.003 | Lawrence of Arabia |
Земля кочевников | | 0.003 | Nomadland |
В центре внимания | | 0.003 | Spotlight |
CODA: Ребёнок глухих родителей | coda, ребенок глухих родителей | 0.002 | CODA |
Непрощённый | непрощенный | 0.002 | Unforgiven |
Столкновение | | 0.002 | Crash |
Крамер против Крамера | | 0.002 | Kramer vs. Kramer | kramer versus kramer
Охотник на оленей | | 0.002 | The Deer Hunter | deer hunter
Мост через реку Квай | | 0.002 | The Bridge on the River Kwai | bridge on the river kwai
Энни Холл | | 0.002 | Annie Hall |
Афера | | 0.0015 | The Sting | sting
Полуночный ковбой | | 0.0015 | Midnight Cowboy |
Из Африки | | 0.0015 | Out of Africa |
Шофёр мисс Дэйзи | водитель мисс дэйзи, шофер мисс дейзи | 0.0015 | Driving Miss Daisy |
На Западном фронте без перемен (1930) | на западном фронте без перемен | 0.0015 | All Quiet on the Western Front (1930) | all quiet on the western front
Французский связной | | 0.001 | The French Connection | french connection
Вокруг света за 80 дней | вокруг света за восемьдесят дней | 0.001 | Around the World in 80 Days |
Квартира | | 0.001 | The Apartment | apartment
Всё о Еве | | 0.001 | All About Eve |
Крылья | | 0.0008 | Wings |
Огненные колесницы | | 0.0008 | Chariots of Fire |
Язык нежности | | 0.0008 | Terms of Endearment |
Обыкновенные люди | | 0.0006 | Ordinary People |
Оливер! | оливер | 0.0006 | Oliver! | oliver
Душной южной ночью | полуночная жара, в разгаре ночи | 0.0006 | In the Heat of the Night |
Ребекка | | 0.0006 | Rebecca |
Это случилось однажды ночью | | 0.0006 | It Happened One Night |
В порту | | 0.0006 | On the Waterfront |
Марти | | 0.0005 | Marty |
Американец в Париже | | 0.0005 | An American in Paris |
Жижи | | 0.0005 | Gigi |
Гамлет (1948) | гамлет | 0.0005 | Hamlet (1948) | hamlet
Паттон | | 0.0005 | Patton |
Том Джонс | | 0.0004 | Tom Jones |
"""

# ---------------- d10r4 abbreviation (СЛОВО) ----------------
# Golden Лазер: en.wikipedia.org/wiki/Laser (read 2026-12-21): "The word laser originated as an acronym for light
# amplification by stimulated emission of radiation ... first laser was built in 1960 by Theodore Maiman".
R4 = """
СССР | | 0.17 | USSR | cccp, soviet union
США | | 0.1 | USA | us, united states
ООН | | 0.06 | UN | united nations
НАТО | | 0.05 | NATO |
ВУЗ | | 0.04 | VUZ (higher education institution) | vuz
МГУ | | 0.04 | MSU (Moscow State University) | msu, mgu
ГИБДД | | 0.03 | GIBDD (traffic police) | gibdd
ЖКХ | | 0.03 | ZhKKh (housing and utilities) | zhkkh
ФСБ | | 0.025 | FSB |
КГБ | | 0.025 | KGB |
МВД | | 0.02 | MVD (Interior Ministry) | mvd
РФ | | 0.02 | RF (Russian Federation) | rf
ЕГЭ | | 0.02 | EGE (Unified State Exam) | ege
ЗАГС | | 0.02 | ZAGS (registry office) | zags
ДНК | | 0.015 | DNA |
СПИД | | 0.012 | AIDS |
МЧС | | 0.012 | MChS (Emergencies Ministry) | mchs, emercom
ГАИ | | 0.012 | GAI (traffic police) | gai
НЛО | | 0.01 | UFO |
ДТП | | 0.01 | DTP (road accident) | dtp
МКАД | | 0.01 | MKAD (Moscow Ring Road) | mkad
ГОСТ | | 0.01 | GOST |
НИИ | | 0.01 | NII (research institute) | nii
ВИЧ | | 0.008 | HIV |
ОМОН | | 0.008 | OMON |
РЖД | | 0.008 | RZhD (Russian Railways) | rzhd
ГУМ | | 0.008 | GUM |
КВН | | 0.008 | KVN |
ООО | | 0.008 | OOO (limited company) | ooo, llc
ВВП | | 0.008 | GDP |
NASA | наса | 0.008 | NASA |
ФБР | | 0.006 | FBI |
ЧП | | 0.006 | ChP (emergency) | chp
ПТУ | | 0.006 | PTU (vocational school) | ptu
ВДНХ | | 0.006 | VDNKh | vdnkh
СМИ | | 0.006 | SMI (mass media) | mass media
СМС | sms, эсэмэс | 0.006 | SMS |
ЦУМ | | 0.005 | TsUM | tsum
ЦРУ | | 0.005 | CIA |
ЮНЕСКО | | 0.005 | UNESCO |
ФИФА | | 0.005 | FIFA |
ИП | | 0.004 | IP (sole trader) | ip
НДС | | 0.004 | VAT |
ПК | | 0.004 | PC |
IT | айти | 0.004 | IT |
ВОЗ | | 0.004 | WHO (World Health Organization) | world health organization
ЕС | евросоюз | 0.004 | EU | european union
НКВД | | 0.004 | NKVD |
Колхоз | | 0.004 | Kolkhoz |
ИНН | | 0.003 | INN (taxpayer number) | inn
СНИЛС | | 0.003 | SNILS |
ЭВМ | | 0.003 | EVM (computer) | evm
USB | юсб | 0.003 | USB |
ВВС | | 0.003 | VVS (air force) | vvs
ГУЛАГ | | 0.003 | Gulag |
КамАЗ | | 0.003 | KAMAZ |
ВАЗ | | 0.003 | VAZ |
ЛОР | лор врач | 0.002 | ENT doctor | lor
БОМЖ | | 0.002 | BOMZh (homeless) | bomzh
ЮНИСЕФ | | 0.002 | UNICEF |
УЕФА | | 0.002 | UEFA |
ВМФ | | 0.002 | VMF (navy) | vmf
ОМС | | 0.002 | OMS (health insurance) | oms
ВЧК | чека | 0.002 | Cheka | vecheka
НЭП | | 0.002 | NEP |
ТАСС | | 0.002 | TASS |
БАМ | | 0.002 | BAM (Baikal-Amur Mainline) | bam
Комсомол | | 0.002 | Komsomol |
ОПЕК | | 0.0015 | OPEC |
МОК | | 0.0015 | IOC |
ПВО | | 0.0015 | PVO (air defence) | pvo
ЗИЛ | | 0.0015 | ZIL |
МХАТ | | 0.0015 | MKhAT (Moscow Art Theatre) | mkhat
ЖЭК | | 0.0015 | ZhEK (housing office) | zhek
Лазер | | 0.0012 | Laser |
CEO | | 0.001 | CEO |
ОК | окей, ok | 0.001 | OK | okay
Завхоз | | 0.001 | Zavkhoz (caretaker) | zavkhoz
Спецназ | | 0.001 | Spetsnaz |
Радар | | 0.0008 | Radar |
ДОСААФ | | 0.0008 | DOSAAF |
ASAP | асап | 0.0008 | ASAP |
"""

# ---------------- d10r5 Greek gods (ТРИВИА) ----------------
# Golden Ирида: en.wikipedia.org/wiki/Iridium (read 2026-12-21): "The Greek goddess Iris, after whom iridium was named";
# Tennant chose the name "because many of the salts he obtained were strongly colored".
R5 = """
Зевс | | 0.22 | Zeus |
Афина | афина паллада, паллада | 0.1 | Athena | pallas athena, athene
Аполлон | | 0.08 | Apollo |
Посейдон | | 0.08 | Poseidon |
Афродита | | 0.07 | Aphrodite |
Гера | | 0.05 | Hera |
Аид | гадес, плутон | 0.05 | Hades | pluto, plouton
Арес | арей | 0.04 | Ares |
Гермес | | 0.04 | Hermes |
Артемида | | 0.03 | Artemis |
Дионис | вакх, бахус, дионисий | 0.03 | Dionysus | dionysos, bacchus
Гефест | | 0.02 | Hephaestus | hephaistos
Деметра | | 0.015 | Demeter |
Эрос | эрот | 0.015 | Eros |
Ника | нике | 0.012 | Nike |
Кронос | крон | 0.01 | Cronus | kronos
Гея | гайя | 0.01 | Gaia | gaea
Персефона | кора | 0.01 | Persephone | kore
Гестия | | 0.008 | Hestia |
Уран | | 0.008 | Uranus | ouranos
Гелиос | | 0.008 | Helios |
Прометей | | 0.008 | Prometheus |
Геракл | | 0.008 | Heracles | herakles
Пан | | 0.008 | Pan |
Морфей | | 0.006 | Morpheus |
Атлас | атлант | 0.005 | Atlas |
Фемида | | 0.005 | Themis |
Рея | | 0.005 | Rhea |
Селена | | 0.005 | Selene |
Немезида | | 0.005 | Nemesis |
Эос | | 0.004 | Eos |
Танатос | | 0.004 | Thanatos |
Гипнос | | 0.004 | Hypnos |
Хаос | | 0.004 | Chaos |
Геката | | 0.003 | Hecate |
Асклепий | | 0.003 | Asclepius |
Ирида | ирис | 0.003 | Iris |
Эрида | | 0.003 | Eris |
Мнемосина | | 0.002 | Mnemosyne |
Тюхе | тиха | 0.002 | Tyche |
Гименей | | 0.002 | Hymenaeus | hymen
Океан | | 0.002 | Oceanus |
Тритон | | 0.002 | Triton |
Геба | | 0.0015 | Hebe |
Тартар | | 0.0015 | Tartarus |
Никта | нюкта, никс | 0.0015 | Nyx |
Эол | | 0.0015 | Aeolus |
Зефир | | 0.0015 | Zephyrus | zephyr
Клио | | 0.0015 | Clio |
Мельпомена | | 0.0015 | Melpomene |
Терпсихора | | 0.0015 | Terpsichore |
Эреб | | 0.001 | Erebus |
Нерей | | 0.001 | Nereus |
Протей | | 0.001 | Proteus |
Борей | | 0.001 | Boreas |
Каллиопа | | 0.001 | Calliope |
Талия | | 0.001 | Thalia |
Мойры | | 0.001 | Moirai | fates
Гиперион | | 0.0008 | Hyperion |
Приап | | 0.0008 | Priapus |
Эрато | | 0.0008 | Erato |
Евтерпа | эвтерпа | 0.0006 | Euterpe |
Урания | | 0.0006 | Urania |
Полигимния | | 0.0006 | Polyhymnia |
Метида | | 0.0006 | Metis |
Эпиметей | | 0.0006 | Epimetheus |
Плутос | | 0.0006 | Plutus | ploutos
Хариты | | 0.0006 | Charites | graces
"""

# ---------------- d10r6 golden (ТО ЧТО) ----------------
# Golden Унитаз: en.wikipedia.org/wiki/America_(Cattelan) (read 2026-12-21): "made of 103 kg of 18-karat solid gold",
# "stolen in 2019 from Blenheim Palace in Oxfordshire"; en.wikipedia.org/wiki/Blenheim_Palace: "Blenheim Palace was the
# birthplace of the 1st Duke's famous descendant, Winston Churchill".
R6 = """
Кольцо | золотое кольцо, обручальное кольцо | 0.18 | Ring | gold ring, wedding ring
Медаль | золотая медаль | 0.1 | Medal | gold medal
Рыбка | золотая рыбка | 0.08 | Goldfish | golden fish
Осень | золотая осень | 0.07 | Autumn | fall, golden autumn
Середина | золотая середина | 0.04 | Middle | golden mean, happy medium
Руки | золотые руки | 0.04 | Hands | golden hands, skilled hands
Свадьба | золотая свадьба | 0.04 | Wedding anniversary | golden wedding, golden anniversary
Цепочка | цепь, золотая цепь | 0.03 | Chain | gold chain
Серьги | серёжки, сережки | 0.025 | Earrings |
Сердце | золотое сердце | 0.025 | Heart | heart of gold
Ключик | золотой ключик | 0.02 | Key | golden key
Монета | монеты, золотая монета | 0.02 | Coin | gold coin
Слиток | золотой слиток | 0.02 | Ingot | gold bar, bullion
Зуб | золотой зуб, коронка | 0.015 | Tooth | gold tooth
Часы | | 0.015 | Watch |
Украшения | ювелирные украшения | 0.015 | Jewellery | jewelry
Век | золотой век | 0.015 | Age | golden age
Солнце | солнышко | 0.012 | Sun |
Корона | | 0.012 | Crown |
Волосы | золотые волосы, локоны | 0.012 | Hair | golden hair
Листья | листва | 0.012 | Leaves | foliage
Песок | | 0.01 | Sand |
Кубок | | 0.008 | Cup | trophy
Мяч | золотой мяч | 0.008 | Ballon d'Or | golden ball
Купола | купол, золотые купола | 0.008 | Domes | dome, golden domes
Яйцо | золотое яичко, золотое яйцо | 0.006 | Egg | golden egg
Глобус | золотой глобус | 0.006 | Golden Globe | globe
Пшеница | колосья, рожь, нива | 0.006 | Wheat | ears of wheat
Закат | рассвет | 0.004 | Sunset | sunrise
Телец | золотой телец | 0.004 | Golden calf | calf
Молодёжь | золотая молодежь | 0.004 | Youth | gilded youth, golden youth
Сечение | золотое сечение | 0.004 | Golden ratio | golden section
Ворота | золотые ворота | 0.004 | Gate | golden gate
Петушок | золотой петушок | 0.004 | Cockerel | golden cockerel
Золотое кольцо России | кольцо россии | 0.004 | Golden Ring of Russia | golden ring
Руно | золотое руно | 0.003 | Golden Fleece | fleece
Правило | золотое правило | 0.003 | Rule | golden rule
Орда | золотая орда | 0.003 | Golden Horde | horde
Ретривер | золотистый ретривер, голден ретривер | 0.003 | Golden retriever | retriever
Голос | золотой голос | 0.003 | Voice | golden voice
Мёд | | 0.003 | Honey |
Дети | ребёнок, золотой ребенок | 0.003 | Child | children, golden child
Рог | золотой рог | 0.002 | Golden Horn | horn
Яблоко | золотое яблоко | 0.002 | Apple | golden apple
Пальмовая ветвь | золотая пальмовая ветвь | 0.002 | Palme d'Or | palm d'or
Граммофон | золотой граммофон | 0.002 | Golden Gramophone | gramophone
Диск | золотой диск, золотой альбом | 0.002 | Gold record | gold disc, record
Мальчик | золотой мальчик | 0.002 | Golden boy | boy
Запас | золотой запас | 0.002 | Gold reserve | reserves
Лихорадка | золотая лихорадка | 0.002 | Gold rush |
Карта | золотая карта | 0.002 | Card | gold card
Нить | золотые нити, позолота | 0.002 | Thread | golden thread, gilding
Рама | золотая рама, багет | 0.002 | Frame | picture frame
Унитаз | золотой унитаз | 0.0015 | Toilet | golden toilet, gold toilet
Маска | золотая маска | 0.0015 | Golden Mask | mask
Малина | золотая малина | 0.0015 | Golden Raspberry | razzie
Гол | золотой гол | 0.0015 | Golden goal |
Парашют | золотой парашют | 0.001 | Golden parachute | parachute
Бутса | золотая бутса | 0.001 | Golden Boot | boot
Будда | статуя будды | 0.001 | Buddha | golden buddha
Храм | золотой храм | 0.001 | Temple | golden temple
Час | золотой час | 0.001 | Golden hour |
Медведь | золотой медведь | 0.0008 | Golden Bear | bear
"""

# ---------------- d10r7 Shakespeare character (КУЛЬТУРА) ----------------
# Golden Титания: en.wikipedia.org/wiki/Titania_(moon) (read 2026-12-21): "the largest moon of Uranus ... named after
# the queen of the fairies in Shakespeare's A Midsummer Night's Dream"; en.wikipedia.org/wiki/Moons_of_Uranus: "The 27
# with names are named after characters that appear in, or are mentioned in, William Shakespeare's plays and
# Alexander Pope's poem The Rape of the Lock".
R7 = """
Гамлет | принц датский | 0.25 | Hamlet | prince of denmark
Ромео | | 0.15 | Romeo |
Джульетта | | 0.12 | Juliet |
Отелло | | 0.08 | Othello |
Король Лир | лир | 0.05 | King Lear | lear
Макбет | | 0.04 | Macbeth |
Дездемона | | 0.03 | Desdemona |
Офелия | | 0.025 | Ophelia |
Леди Макбет | | 0.02 | Lady Macbeth |
Яго | | 0.015 | Iago |
Меркуцио | | 0.01 | Mercutio |
Тибальт | | 0.008 | Tybalt |
Шейлок | | 0.008 | Shylock |
Йорик | бедный йорик | 0.008 | Yorick | poor yorick
Юлий Цезарь | цезарь | 0.008 | Julius Caesar | caesar
Ричард III | ричард третий | 0.008 | Richard III | richard the third
Фальстаф | | 0.006 | Falstaff | sir john falstaff
Полоний | | 0.006 | Polonius |
Горацио | | 0.006 | Horatio |
Брут | | 0.006 | Brutus |
Клавдий | | 0.005 | Claudius |
Гертруда | | 0.005 | Gertrude |
Лаэрт | | 0.005 | Laertes |
Клеопатра | | 0.005 | Cleopatra |
Марк Антоний | антоний | 0.004 | Mark Antony | antony
Корделия | | 0.004 | Cordelia |
Петруччо | | 0.004 | Petruchio |
Катарина | катарина строптивая, кэт | 0.004 | Katherina | kate, katherine
Ведьмы | три ведьмы | 0.004 | The Three Witches | witches, weird sisters
Призрак отца Гамлета | призрак, тень отца гамлета | 0.004 | Ghost of Hamlet's father | ghost
Просперо | | 0.003 | Prospero |
Розенкранц | | 0.003 | Rosencrantz |
Гильденстерн | | 0.003 | Guildenstern |
Кормилица | | 0.003 | The Nurse | nurse
Шут | шут короля лира | 0.003 | The Fool | fool
Калибан | | 0.002 | Caliban |
Ариэль | | 0.002 | Ariel |
Миранда | | 0.002 | Miranda |
Оберон | | 0.002 | Oberon |
Титания | | 0.002 | Titania |
Пак | робин славный малый | 0.002 | Puck | robin goodfellow
Брат Лоренцо | лоренцо | 0.002 | Friar Laurence | friar lawrence
Порция | | 0.002 | Portia |
Антонио | | 0.002 | Antonio |
Бенедикт | | 0.002 | Benedick |
Беатриче | | 0.002 | Beatrice |
Виола | | 0.002 | Viola |
Генрих V | генрих пятый | 0.002 | Henry V | henry the fifth
Мальволио | | 0.0015 | Malvolio |
Оливия | | 0.0015 | Olivia |
Розалинда | | 0.0015 | Rosalind |
Генрих VIII | генрих восьмой | 0.0015 | Henry VIII | henry the eighth
Кассио | | 0.0015 | Cassio |
Гонерилья | | 0.0015 | Goneril |
Регана | | 0.0015 | Regan |
Эмилия | | 0.001 | Emilia |
Тимон Афинский | тимон | 0.001 | Timon of Athens | timon
Кориолан | | 0.001 | Coriolanus |
Тит Андроник | | 0.001 | Titus Andronicus |
Банко | | 0.001 | Banquo |
Макдуф | | 0.001 | Macduff |
Перикл | | 0.0008 | Pericles |
Троил | | 0.0008 | Troilus |
Крессида | | 0.0008 | Cressida |
Фортинбрас | | 0.0008 | Fortinbras |
Основа | ник основа | 0.0008 | Bottom | nick bottom
Гермиона | | 0.0008 | Hermione |
Ричард II | ричард второй | 0.0008 | Richard II | richard the second
Жак | меланхолик жак | 0.0006 | Jaques |
Пердита | | 0.0005 | Perdita |
"""

# ---------------- common ----------------
C1 = """
Лёд | лед, льдинка, сосулька | 0.25 | Ice | icicle
Снег | | 0.13 | Snow |
Мороженое | пломбир | 0.12 | Ice cream |
Зима | | 0.06 | Winter |
Вода | | 0.05 | Water |
Холодильник | морозилка | 0.05 | Fridge | refrigerator, freezer
Руки | | 0.03 | Hands |
Ветер | | 0.03 | Wind |
Погода | мороз | 0.03 | Weather | frost
Пиво | | 0.02 | Beer |
Напитки | лимонад, холодный чай, газировка | 0.02 | Drinks | cold drinks, lemonade, iced tea
Ноги | | 0.015 | Feet | legs
Нос | | 0.015 | Nose |
Душ | холодный душ | 0.015 | Shower | cold shower
Окрошка | | 0.015 | Okroshka |
Холодец | студень | 0.015 | Kholodets | aspic, meat jelly
Сердце | | 0.012 | Heart |
Взгляд | | 0.01 | Look | gaze, cold stare
Человек | холодный человек, женщина, мужчина | 0.01 | Person | cold person
Камень | | 0.008 | Stone |
Металл | железо | 0.008 | Metal | iron
Ночь | | 0.008 | Night |
Война | холодная война | 0.008 | War | cold war
Север | | 0.008 | The North | north
Антарктида | антарктика, арктика, северный полюс, южный полюс | 0.008 | Antarctica | arctic, north pole, south pole
Оружие | холодное оружие | 0.006 | Bladed weapon | cold steel
Космос | | 0.006 | Space | outer space
Суп | холодный суп, гаспачо | 0.006 | Soup | cold soup, gazpacho
Море | река, озеро | 0.006 | Sea | river, lake
Квас | | 0.005 | Kvass |
Батарея | батареи | 0.005 | Radiator |
Компресс | | 0.004 | Compress | cold compress
Пол | | 0.004 | Floor |
Утро | | 0.004 | Morning |
Подъезд | квартира, дом | 0.004 | Stairwell | flat, house
Цвет | холодный цвет, оттенок | 0.004 | Colour | color, cool colour
Кофе | чай, остывший чай | 0.004 | Coffee | tea, cold coffee
Сибирь | | 0.004 | Siberia |
Осень | | 0.003 | Autumn | fall
Луна | | 0.003 | Moon |
Свет | холодный свет | 0.003 | Light | cool light
Голова | холодная голова | 0.003 | Head | cool head
Расчёт | холодный расчет | 0.003 | Calculation | cold calculation
Закуски | холодные закуски | 0.003 | Starters | cold starters, appetizers
Стекло | окно | 0.003 | Glass | window
Звонок | холодный звонок | 0.002 | Call | cold call
Ложка | | 0.002 | Spoon |
Кровь | | 0.002 | Blood | cold blood
Лягушка | рыба, змея | 0.002 | Frog | fish, snake
Плитка | кафель | 0.002 | Tiles | tile
Постель | простыня | 0.002 | Bed | sheets
Арбуз | | 0.002 | Watermelon |
"""

C2 = """
Воланд | сатана, дьявол, мессир | 0.25 | Woland | satan, the devil
Маргарита | маргарита николаевна | 0.17 | Margarita |
Мастер | | 0.12 | The Master | master
Кот Бегемот | бегемот, кот | 0.12 | Behemoth | behemoth the cat, the cat
Коровьев | фагот, коровьев фагот | 0.06 | Koroviev | fagot, korovyev
Азазелло | | 0.05 | Azazello |
Понтий Пилат | пилат, прокуратор | 0.05 | Pontius Pilate | pilate
Иешуа Га-Ноцри | иешуа, га ноцри | 0.03 | Yeshua Ha-Notsri | yeshua
Берлиоз | михаил александрович берлиоз | 0.03 | Berlioz | mikhail berlioz
Иван Бездомный | бездомный, иван понырев, иванушка | 0.02 | Ivan Bezdomny | bezdomny, ivan homeless
Гелла | | 0.02 | Hella | gella
Аннушка | аннушка чума | 0.015 | Annushka |
Левий Матвей | | 0.01 | Levi Matvei | matthew levi
Наташа | | 0.008 | Natasha |
Степан Лиходеев | лиходеев, степа лиходеев | 0.006 | Stepan Likhodeyev | likhodeev, styopa
Варенуха | | 0.006 | Varenukha |
Никанор Иванович Босой | босой, никанор иванович | 0.006 | Nikanor Ivanovich Bosoy | bosoy
Фрида | | 0.006 | Frieda | frida
Римский | григорий данилович римский | 0.005 | Rimsky |
Жорж Бенгальский | бенгальский | 0.004 | George Bengalsky | bengalsky
Абадонна | | 0.004 | Abaddon | abadonna
Иуда | иуда из кириафа | 0.004 | Judas | judas of kerioth
Афраний | | 0.003 | Aphranius | afranius
Каифа | иосиф каифа | 0.003 | Caiaphas |
Алоизий Могарыч | могарыч | 0.003 | Aloisy Mogarych | mogarych
Латунский | критик латунский | 0.003 | Latunsky |
Профессор Стравинский | стравинский | 0.003 | Professor Stravinsky | stravinsky
Николай Иванович | боров | 0.003 | Nikolai Ivanovich | the hog
Банга | | 0.002 | Banga |
Марк Крысобой | крысобой | 0.002 | Mark Ratslayer | ratslayer
Андрей Фокич Соков | соков, буфетчик | 0.002 | Andrei Sokov | sokov, the barman
Поплавский | максимилиан поплавский | 0.002 | Poplavsky |
Рюхин | | 0.0015 | Ryukhin |
Прохор Петрович | пустой костюм | 0.0015 | Prokhor Petrovich | the empty suit
Семплеяров | | 0.0015 | Sempleyarov |
Барон Майгель | майгель | 0.0015 | Baron Meigel | meigel
Низа | | 0.0015 | Niza |
Архибальд Архибальдович | | 0.0015 | Archibald Archibaldovich |
Дунчиль | | 0.001 | Dunchil |
"""

C3 = """
Молоток | | 0.28 | Hammer |
Отвёртка | отвертки, крестовая отвертка | 0.2 | Screwdriver |
Плоскогубцы | пассатижи | 0.07 | Pliers |
Гвозди | гвоздь | 0.07 | Nails | nail
Гаечный ключ | ключ, ключи, разводной ключ, разводной | 0.05 | Spanner | wrench, adjustable spanner
Шурупы | шуруп, саморезы, саморез | 0.04 | Screws | screw
Изолента | | 0.03 | Electrical tape | insulating tape
Рулетка | | 0.03 | Tape measure |
Пила | ножовка | 0.02 | Saw | hacksaw
Болты | болт | 0.02 | Bolts | bolt
Кусачки | бокорезы | 0.02 | Wire cutters | cutters
Гайки | гайка | 0.015 | Nuts | nut
Дрель | | 0.015 | Drill |
Шуруповёрт | шуруповерт | 0.015 | Cordless screwdriver | drill driver
Клещи | | 0.01 | Pincers |
Напильник | | 0.01 | File |
Уровень | строительный уровень | 0.01 | Spirit level | level
Скотч | | 0.01 | Sticky tape | scotch tape, duct tape
Шестигранник | шестигранный ключ | 0.01 | Allen key | hex key
Нож | строительный нож, канцелярский нож | 0.01 | Utility knife | knife, stanley knife
Свёрла | сверло | 0.006 | Drill bits | drill bit
Наждачная бумага | наждачка, шкурка | 0.006 | Sandpaper |
Клей | суперклей, момент | 0.006 | Glue | superglue
Карандаш | | 0.006 | Pencil |
Стамеска | долото | 0.005 | Chisel |
Шило | | 0.005 | Awl |
Перчатки | | 0.005 | Gloves |
Дюбели | дюбель | 0.005 | Wall plugs | rawlplugs, anchors
Киянка | | 0.004 | Mallet |
Паяльник | | 0.004 | Soldering iron |
Фонарик | | 0.004 | Torch | flashlight
Гвоздодёр | монтировка, гвоздодер | 0.004 | Crowbar | pry bar, nail puller
Биты | | 0.004 | Screwdriver bits | bits
Ножницы по металлу | ножницы | 0.003 | Tin snips | scissors
Зубило | | 0.003 | Cold chisel |
Индикаторная отвёртка | индикатор, индикаторная отвертка | 0.003 | Voltage tester screwdriver | voltage tester
Шайбы | шайба | 0.003 | Washers | washer
Хомуты | хомут, стяжки | 0.003 | Cable ties | zip ties, hose clamps
Проволока | | 0.003 | Wire |
Тряпка | ветошь | 0.003 | Rag |
WD-40 | вд 40, вэдэшка | 0.003 | WD-40 |
Тиски | | 0.002 | Vice | vise
Струбцина | | 0.002 | Clamp | g-clamp
Мультиметр | тестер | 0.002 | Multimeter | tester
Угольник | | 0.002 | Set square | try square
Штангенциркуль | | 0.002 | Calipers | vernier caliper
Кисточка | кисть | 0.002 | Paintbrush | brush
Пинцет | | 0.002 | Tweezers |
Герметик | | 0.001 | Sealant |
"""

C4 = """
Купить подарки | подарки, подарить подарки | 0.25 | Buy presents | presents, gifts, buy gifts
Нарядить ёлку | ёлка, елка, поставить ёлку, украсить ёлку | 0.12 | Decorate the tree | christmas tree, put up the tree
Убраться | уборка, генеральная уборка | 0.1 | Clean the house | cleaning, spring cleaning
Раздать долги | долги, вернуть долги, отдать долги | 0.06 | Pay off debts | debts
Доделать работу | закрыть проекты, сдать отчет, отчет, работа, закончить дела, завершить дела | 0.06 | Finish work | close projects, submit the report, work, finish things
Купить продукты | продукты, закупиться | 0.05 | Buy groceries | groceries, food shopping
Приготовить салаты | оливье, салаты, нарезать салаты | 0.03 | Make salads | olivier salad, salads
Купить ёлку | | 0.02 | Buy a tree | buy a christmas tree
Похудеть | | 0.02 | Lose weight |
Подстричься | стрижка, сходить в парикмахерскую, салон красоты | 0.02 | Get a haircut | haircut, hairdresser
Помириться | простить обиды, извиниться | 0.015 | Make up with someone | forgive, apologise
Выбросить старое | выкинуть хлам, разобрать вещи, расхламиться | 0.015 | Throw out old things | declutter, throw out junk
Поздравить близких | поздравить, позвонить родным, позвонить маме | 0.015 | Wish loved ones a happy new year | call family, greet
Украсить дом | гирлянды, украсить квартиру | 0.015 | Decorate the house | fairy lights, garlands
Купить наряд | купить платье, платье | 0.012 | Buy an outfit | new dress, dress
Сделать маникюр | маникюр | 0.01 | Get a manicure | manicure, nails
Встретиться с друзьями | | 0.01 | See friends | meet friends
Сделать ремонт | ремонт | 0.01 | Finish the renovation | renovation, repairs
Подвести итоги года | итоги года | 0.01 | Sum up the year | year in review
Корпоратив | сходить на корпоратив | 0.01 | Office party | christmas party
Сдать сессию | экзамены, зачеты, сессия | 0.01 | Pass exams | exams
Написать письмо Деду Морозу | письмо деду морозу | 0.008 | Write to Father Frost | letter to santa, write to santa
Купить мандарины | мандарины | 0.008 | Buy tangerines | tangerines, mandarins
Купить шампанское | шампанское | 0.008 | Buy champagne | champagne
Получить премию | премия, зарплата | 0.008 | Get the bonus | bonus, salary
Помыть окна | окна | 0.006 | Wash the windows | windows
Заплатить по счетам | счета, коммуналка, оплатить счета | 0.006 | Pay the bills | bills
Исполнить обещания | выполнить обещания, исполнить мечту, обещания | 0.006 | Keep promises | make a dream come true, promises
Составить планы на год | планы, план на год | 0.005 | Make plans for next year | plans, plans for the year
Отправить открытки | открытки | 0.005 | Send cards | cards, new year cards
Прочитать книгу | дочитать книгу, книги | 0.005 | Finish a book | read a book
Выспаться | отдохнуть | 0.005 | Get some sleep | rest
Сходить в баню | баня | 0.004 | Go to the banya | bathhouse, sauna
Испечь пирог | пирог, торт, испечь торт | 0.004 | Bake a pie | bake a cake, cake
Влюбиться | выйти замуж, жениться, найти любовь | 0.004 | Fall in love | get married, find love
Сходить к врачу | врач | 0.003 | See a doctor | doctor
Вернуть книги в библиотеку | | 0.002 | Return library books |
Купить календарь | календарь | 0.002 | Buy a calendar | calendar
"""

# Cartoon origin of «В траве сидел кузнечик» and «Если с другом вышел в путь»: from memory (unverified).
C5 = """
Песенка крокодила Гены | пусть бегут неуклюже, день рождения, песня крокодила гены, к сожалению день рождения только раз в году | 0.2 | Crocodile Gena's Song | birthday song, let them run clumsily
Голубой вагон | | 0.12 | The Blue Train Car | blue carriage, blue wagon
Чунга-Чанга | | 0.1 | Chunga-Changa |
Ничего на свете лучше нету | песенка друзей, песня бременских музыкантов | 0.1 | Nothing Is Better in the World | song of the friends, bremen town musicians song
Улыбка | от улыбки станет всем светлей, песенка крошки енота | 0.08 | A Smile | the smile, little raccoon song
Кто ходит в гости по утрам | песенка винни пуха, песня винни пуха | 0.06 | Who Goes Visiting in the Morning | winnie the pooh song
Песенка Мамонтёнка | мама для мамонтенка, песня мамонтенка, по синему морю | 0.05 | The Baby Mammoth's Song | a mother for the baby mammoth
Антошка | | 0.04 | Antoshka |
Песня Водяного | я водяной | 0.035 | The Water Spirit's Song | i am the vodyanoy
Луч солнца золотого | песня трубадура | 0.03 | A Ray of Golden Sun | troubadour's song
Если добрый ты | песенка кота леопольда, песня кота леопольда | 0.03 | If You Are Kind | leopold the cat's song
Облака | облака белогривые лошадки | 0.03 | Clouds | white-maned horses
Кабы не было зимы | | 0.03 | If There Were No Winter |
Песенка Чебурашки | я был когда то странной игрушкой безымянной, песня чебурашки | 0.025 | Cheburashka's Song |
Вот оно какое наше лето | песенка о лете | 0.02 | That's What Our Summer Is Like | song about summer
Колыбельная медведицы | ложкой снег мешая, песенка умки, колыбельная умки | 0.02 | The She-Bear's Lullaby | umka's lullaby
В траве сидел кузнечик | песенка кузнечика | 0.02 | A Grasshopper Sat in the Grass | grasshopper song
Я на солнышке лежу | песенка львенка и черепахи | 0.02 | I'm Lying in the Sun | the lion cub and the turtle song
Песенка Шапокляк | кто людям помогает тот тратит время зря, песня шапокляк | 0.015 | Shapoklyak's Song |
Куда идём мы с Пятачком | | 0.015 | Where Are Piglet and I Going |
Неприятность эту мы переживём | | 0.012 | We'll Get Over This Trouble |
Мы к вам заехали на час | песня разбойников | 0.01 | We Dropped In for an Hour | robbers' song
Ох, рано встаёт охрана | песня охраны | 0.01 | Oh, the Guards Get Up Early | guards' song
Я гениальный сыщик | песенка сыщика, песня сыщика | 0.01 | I Am a Brilliant Detective | detective's song
Если с другом вышел в путь | песенка о дружбе, песенка про дружбу | 0.008 | If You Set Out with a Friend | song about friendship
Пластилиновая ворона | а может а может | 0.008 | The Plasticine Crow |
Говорят, мы бяки-буки | песня атаманши | 0.006 | They Say We're Bogeymen | the chieftainess's song
Песня Бабок-Ёжек | бабки ежки | 0.006 | The Baba Yagas' Song |
Мы бандито гангстерито | бандито гангстерито | 0.006 | We Are Bandito Gangsterito |
Как вы яхту назовёте | песня капитана врунгеля | 0.004 | Whatever You Name Your Yacht | captain vrungel's song
Песня Полкана | | 0.003 | Polkan's Song |
"""

C6 = """
Пирог | пироги | 0.25 | Pie | pies
Пирожки | пирожок | 0.15 | Pirozhki | little pies, hand pies
Блины | блинчики | 0.12 | Blini | pancakes, crepes
Торт | | 0.08 | Cake |
Печенье | | 0.07 | Biscuits | cookies
Хлеб | | 0.05 | Bread |
Кекс | маффины, капкейки | 0.04 | Muffins | cupcakes, loaf cake
Булочки | булки, плюшки | 0.04 | Buns | rolls
Шарлотка | | 0.04 | Sharlotka | apple sponge cake
Пицца | | 0.04 | Pizza |
Оладьи | оладушки | 0.02 | Oladyi | fritters, small pancakes
Ватрушки | | 0.02 | Vatrushki | curd tarts
Пряники | имбирное печенье | 0.015 | Gingerbread | gingerbread cookies
Наполеон | | 0.015 | Napoleon cake | napoleon, mille-feuille
Медовик | | 0.01 | Honey cake | medovik
Кулич | | 0.01 | Kulich | easter bread
Запеканка | творожная запеканка | 0.01 | Bake | cottage cheese bake, casserole
Сырники | | 0.008 | Syrniki |
Чизкейк | | 0.008 | Cheesecake |
Картошка | печёная картошка, запеченный картофель | 0.008 | Potatoes | baked potatoes, jacket potatoes
Хачапури | | 0.006 | Khachapuri |
Вафли | | 0.006 | Waffles |
Брауни | | 0.005 | Brownies |
Пирожные | пирожное | 0.005 | Pastries | pastry
Рулет | | 0.005 | Swiss roll | roll cake
Безе | меренги | 0.004 | Meringues | meringue
Лепёшки | лепешки | 0.004 | Flatbreads | flatbread
Кулебяка | | 0.004 | Kulebyaka | coulibiac
Яблоки | печёные яблоки | 0.004 | Apples | baked apples
Расстегаи | | 0.003 | Rasstegai |
Курник | | 0.003 | Kurnik |
Эклеры | | 0.003 | Eclairs |
Круассаны | | 0.003 | Croissants |
Сочники | | 0.003 | Sochniki |
Штрудель | | 0.003 | Strudel |
Багет | | 0.002 | Baguette |
Тарт | | 0.002 | Tart |
Киш | киш лорен | 0.002 | Quiche | quiche lorraine
Лаваш | | 0.002 | Lavash |
Самса | | 0.002 | Samsa |
Эчпочмак | | 0.0015 | Echpochmak |
Пахлава | баклава | 0.0015 | Baklava |
"""

C7 = """
Месси | лионель месси | 0.22 | Messi | lionel messi
Криштиану Роналду | роналду, роналдо, криштиану, cr7 | 0.2 | Cristiano Ronaldo | ronaldo, cristiano
Пеле | | 0.08 | Pelé | pele
Марадона | диего марадона | 0.05 | Maradona | diego maradona
Аршавин | андрей аршавин | 0.04 | Arshavin | andrey arshavin
Акинфеев | игорь акинфеев | 0.03 | Akinfeev | igor akinfeev
Лев Яшин | яшин | 0.03 | Lev Yashin | yashin
Дзюба | артем дзюба | 0.03 | Dzyuba | artem dzyuba
Мбаппе | килиан мбаппе | 0.03 | Mbappé | mbappe, kylian mbappe
Неймар | | 0.03 | Neymar |
Холанд | эрлинг холанд, холанн | 0.02 | Haaland | erling haaland
Бекхэм | дэвид бекхэм | 0.02 | Beckham | david beckham
Зидан | зинедин зидан | 0.02 | Zidane | zinedine zidane
Роналдиньо | | 0.015 | Ronaldinho |
Роналдо Назарио | луис назарио, роналдо бразилец | 0.015 | Ronaldo Nazário | ronaldo nazario, r9, brazilian ronaldo
Левандовский | роберт левандовский | 0.015 | Lewandowski | robert lewandowski
Ламин Ямаль | ямаль | 0.01 | Lamine Yamal | yamal
Головин | александр головин | 0.01 | Golovin |
Шевченко | андрей шевченко | 0.01 | Shevchenko | andriy shevchenko
Бензема | карим бензема | 0.01 | Benzema | karim benzema
Салах | мохаммед салах | 0.01 | Salah | mohamed salah
Модрич | лука модрич | 0.01 | Modrić | modric, luka modric
Ибрагимович | златан ибрагимович | 0.01 | Ibrahimović | ibrahimovic, zlatan
Смолов | федор смолов | 0.008 | Smolov |
Кержаков | александр кержаков | 0.008 | Kerzhakov |
Блохин | олег блохин | 0.006 | Blokhin | oleg blokhin
Анри | тьерри анри | 0.006 | Henry | thierry henry
Буффон | джанлуиджи буффон | 0.006 | Buffon | gianluigi buffon
Руни | уэйн руни | 0.006 | Rooney | wayne rooney
Кака | | 0.006 | Kaká | kaka
Роберто Карлос | | 0.006 | Roberto Carlos |
Беккенбауэр | франц беккенбауэр | 0.005 | Beckenbauer | franz beckenbauer
Кройф | йохан кройф | 0.005 | Cruyff | johan cruyff
Иньеста | андрес иньеста | 0.005 | Iniesta | andres iniesta
Платини | мишель платини | 0.004 | Platini | michel platini
Тотти | франческо тотти | 0.004 | Totti | francesco totti
Дель Пьеро | | 0.004 | Del Piero | alessandro del piero
Касильяс | икер касильяс | 0.004 | Casillas | iker casillas
Хави | | 0.004 | Xavi |
Джеррард | стивен джеррард | 0.004 | Gerrard | steven gerrard
Кейн | гарри кейн | 0.004 | Kane | harry kane
Беллингем | джуд беллингем | 0.004 | Bellingham | jude bellingham
Винисиус | винисиус жуниор | 0.004 | Vinícius Júnior | vinicius, vinicius junior
Стрельцов | эдуард стрельцов | 0.004 | Streltsov | eduard streltsov
Черышев | денис черышев | 0.004 | Cheryshev |
Суарес | луис суарес | 0.004 | Suárez | suarez, luis suarez
Лампард | фрэнк лампард | 0.003 | Lampard | frank lampard
Бэйл | гарет бэйл | 0.003 | Bale | gareth bale
Гризманн | антуан гризманн | 0.003 | Griezmann | antoine griezmann
Де Брёйне | де брюйне, кевин де брейне | 0.003 | De Bruyne | kevin de bruyne
Мюллер | томас мюллер | 0.003 | Müller | muller, thomas muller
Нойер | мануэль нойер | 0.003 | Neuer | manuel neuer
Мостовой | александр мостовой | 0.003 | Mostovoi |
Карпин | валерий карпин | 0.003 | Karpin |
Жирков | юрий жирков | 0.003 | Zhirkov |
Павлюченко | роман павлюченко | 0.003 | Pavlyuchenko |
Агуэро | серхио агуэро | 0.003 | Agüero | aguero
Погба | поль погба | 0.003 | Pogba | paul pogba
Мальдини | паоло мальдини | 0.002 | Maldini | paolo maldini
Пирло | андреа пирло | 0.002 | Pirlo | andrea pirlo
Баджо | роберто баджо | 0.002 | Baggio | roberto baggio
Озил | месут озил | 0.002 | Özil | ozil, mesut ozil
Ван Бастен | марко ван бастен | 0.002 | Van Basten | marco van basten
Алекс Морган | | 0.0015 | Alex Morgan |
Марта Виейра да Силва | марта | 0.0015 | Marta | marta vieira da silva
Эйсебио | | 0.001 | Eusébio | eusebio
Пушкаш | ференц пушкаш | 0.001 | Puskás | puskas, ferenc puskas
Гарринча | | 0.001 | Garrincha |
Ди Стефано | альфредо ди стефано | 0.001 | Di Stéfano | di stefano, alfredo di stefano
Меган Рапино | рапино | 0.001 | Megan Rapinoe | rapinoe
"""

LEAF_WHY = {"айсберг": "это сорт листового салата, а имеется в виду блюдо",
            "руккола": "это листовой салат-растение, а имеется в виду блюдо",
            "латук": "это листовой салат-растение, а имеется в виду блюдо",
            "романо": "это сорт листового салата, а имеется в виду блюдо",
            "окрошка": "это холодный суп", "холодец": "это закуска, но не салат"}
EN_LEAF_WHY = {"iceberg": "a lettuce variety, not a dish", "rocket": "a salad leaf, not a dish",
               "arugula": "a salad leaf, not a dish", "lettuce": "a salad leaf, not a dish",
               "romaine": "a lettuce variety, not a dish", "okroshka": "it is a cold soup",
               "kholodets": "a cold starter, not a salad"}
OCEANIA_WHY = {"тасмания": "это штат Австралии: засчитывается Австралия",
               "индонезия": "страна Азии; к Океании относят только Западную Новую Гвинею",
               "филиппины": "страна Азии", "япония": "страна Азии", "мадагаскар": "страна Африки",
               "мальдивы": "страна Азии в Индийском океане", "шри ланка": "страна Азии",
               "восточный тимор": "его относят к Юго-Восточной Азии",
               "антарктида": "это отдельный материк", "океания": "назовите страну или территорию"}
EN_OCEANIA_WHY = {"tasmania": "a state of Australia: Australia counts",
                  "indonesia": "an Asian country; only Western New Guinea counts as Oceania",
                  "philippines": "an Asian country", "japan": "an Asian country", "madagascar": "an African country",
                  "maldives": "an Asian country in the Indian Ocean", "sri lanka": "an Asian country",
                  "east timor": "it is counted as Southeast Asia", "timor leste": "it is counted as Southeast Asia",
                  "antarctica": "a separate continent", "oceania": "name a country or territory"}
OSCAR_WHY = {
    "аватар": "проиграл «Повелителю бури»",
    "криминальное чтиво": "проиграло «Форресту Гампу»",
    "побег из шоушенка": "проиграл «Форресту Гампу»",
    "зеленая миля": "проиграла «Красоте по-американски»",
    "ла ла ленд": "в 2017 году его объявили по ошибке, а победил «Лунный свет»",
    "гражданин кейн": "проиграл фильму «Как зелена была моя долина»",
    "джокер": "проиграл «Паразитам»",
    "барби": "проиграла «Оппенгеймеру»",
    "славные парни": "проиграли «Танцующему с волками»",
    "таксист": "проиграл «Рокки»",
    "спасти рядового райана": "проиграл «Влюблённому Шекспиру»",
    "звездные войны": "проиграли «Энни Холл»",
    "крестный отец 3": "проиграл «Танцующему с волками»",
    "властелин колец": "уточните часть: «Оскар» за лучший фильм получило только «Возвращение короля»",
    "интерстеллар": "не был номинирован как лучший фильм",
    "матрица": "не была номинирована как лучший фильм",
    "бойцовский клуб": "не был номинирован как лучший фильм",
}
EN_OSCAR_WHY = {
    "avatar": "it lost to The Hurt Locker",
    "pulp fiction": "it lost to Forrest Gump",
    "the shawshank redemption": "it lost to Forrest Gump",
    "shawshank redemption": "it lost to Forrest Gump",
    "the green mile": "it lost to American Beauty",
    "la la land": "it was announced by mistake in 2017; Moonlight won",
    "citizen kane": "it lost to How Green Was My Valley",
    "joker": "it lost to Parasite",
    "barbie": "it lost to Oppenheimer",
    "goodfellas": "it lost to Dances with Wolves",
    "taxi driver": "it lost to Rocky",
    "saving private ryan": "it lost to Shakespeare in Love",
    "star wars": "it lost to Annie Hall",
    "the godfather part iii": "it lost to Dances with Wolves",
    "the lord of the rings": "which part? Only The Return of the King won Best Picture",
    "lord of the rings": "which part? Only The Return of the King won Best Picture",
    "interstellar": "it was not nominated for Best Picture",
    "the matrix": "it was not nominated for Best Picture",
    "fight club": "it was not nominated for Best Picture",
}
ABBR_WHY = {"аббревиатура": "назовите конкретную аббревиатуру", "сокращение": "назовите конкретную аббревиатуру",
            "т. е.": "это графическое сокращение, а не аббревиатура",
            "и т. д.": "это графическое сокращение, а не аббревиатура",
            "и т. п.": "это графическое сокращение, а не аббревиатура",
            "см": "это графическое сокращение, а не аббревиатура",
            "кг": "это графическое сокращение, а не аббревиатура"}
EN_ABBR_WHY = {"abbreviation": "name a specific abbreviation", "acronym": "name a specific abbreviation",
               "etc": "a written shortening, not an abbreviation", "i.e.": "a written shortening, not an abbreviation",
               "e.g.": "a written shortening, not an abbreviation"}
ROMAN = {"юпитер": "Зевса", "венера": "Афродиты", "марс": "Ареса", "нептун": "Посейдона", "меркурий": "Гермеса",
         "минерва": "Афины", "диана": "Артемиды", "амур": "Эроса", "купидон": "Эроса", "сатурн": "Кроноса",
         "вулкан": "Гефеста", "церера": "Деметры", "веста": "Гестии", "юнона": "Геры", "аврора": "Эос",
         "геркулес": "Геракла"}
EN_ROMAN = {"jupiter": "Zeus", "venus": "Aphrodite", "mars": "Ares", "neptune": "Poseidon", "mercury": "Hermes",
            "minerva": "Athena", "diana": "Artemis", "cupid": "Eros", "amor": "Eros", "saturn": "Cronus",
            "vulcan": "Hephaestus", "ceres": "Demeter", "vesta": "Hestia", "juno": "Hera", "aurora": "Eos",
            "hercules": "Heracles"}
GODS_WHY = {k: f"римское имя {v}" for k, v in ROMAN.items()}
GODS_WHY.update({"один": "бог скандинавской мифологии", "тор": "бог скандинавской мифологии",
                 "ра": "бог египетской мифологии", "перун": "бог славянской мифологии",
                 "ахилл": "смертный герой, а не бог", "одиссей": "смертный герой, а не бог",
                 "персей": "смертный герой, а не бог", "тесей": "смертный герой, а не бог",
                 "медуза": "горгона, а не богиня", "минотавр": "чудовище, а не бог"})
EN_GODS_WHY = {k: f"the Roman name for {v}" for k, v in EN_ROMAN.items()}
EN_GODS_WHY.update({"odin": "a Norse god", "thor": "a Norse god", "ra": "an Egyptian god", "perun": "a Slavic god",
                    "achilles": "a mortal hero, not a god", "odysseus": "a mortal hero, not a god",
                    "perseus": "a mortal hero, not a god", "theseus": "a mortal hero, not a god",
                    "medusa": "a gorgon, not a goddess", "minotaur": "a monster, not a god"})
GOLD_WHY = {"золото": "назовите то, что бывает золотым, а не сам металл",
            "золотой": "назовите предмет или явление"}
EN_GOLD_WHY = {"gold": "name something that can be golden, not the metal itself",
               "golden": "name a thing or a phenomenon"}
SHAKE_WHY = {"шекспир": "это автор, а не персонаж", "дон кихот": "герой Сервантеса",
             "фауст": "герой Гёте", "дон жуан": "у Шекспира такого героя нет",
             "сирано": "герой Ростана", "ричард львиное сердце": "у Шекспира его нет; есть Ричард II и Ричард III",
             "монтекки": "это семья; назовите конкретного персонажа",
             "капулетти": "это семья; назовите конкретного персонажа"}
EN_SHAKE_WHY = {"shakespeare": "the author, not a character", "don quixote": "a character of Cervantes",
                "faust": "a character of Goethe", "don juan": "not a Shakespeare character",
                "cyrano": "a character of Rostand", "richard the lionheart": "not in Shakespeare; Richard II and Richard III are",
                "montague": "a family; name a character", "capulet": "a family; name a character"}

rare = [
    prompt("d10r1", "Назовите салат", "Блюдо, а не листья", ["салат"], R1, 0.0005,
           list(LEAF_WHY),
           {"c": "Уолдорф", "why": "его впервые подали в 1896 году на благотворительном балу в нью-йоркском отеле «Уолдорф»; рецепт приписывают метрдотелю Оскару Чирки, а не повару"},
           hint="Засчитывать салаты как блюда любой кухни, в том числе по названию («Мимоза», «Обжорка») и по главному продукту (крабовый, картофельный). Листовой салат как растение (айсберг, руккола, латук), супы (окрошка) и закуски, которые не салаты, не засчитывать.",
           why=LEAF_WHY,
           en={"text": "Name a salad", "note": "A dish, not the leaves",
               "hint": "Count salads as dishes of any cuisine, by their name (Mimosa, Waldorf) or main ingredient (crab, potato). Salad leaves as plants (iceberg, rocket, lettuce), soups (okroshka) and starters that are not salads do not count.",
               "strip": "salad, the", "reject": ", ".join(EN_LEAF_WHY), "why": EN_LEAF_WHY,
               "golden": "first served in 1896 at a charity ball at the Waldorf hotel in New York; the recipe is credited to the maître d' Oscar Tschirky, not to a chef"}),
    prompt("d10r2", "Назовите страну или территорию Океании", "Австралия и острова Тихого океана",
           ["страна", "территория", "государство", "остров", "острова"], R2, 0.0005,
           list(OCEANIA_WHY),
           {"c": "Кирибати", "why": "её остров Киритимати живёт по времени UTC+14 и одним из первых на Земле встречает Новый год"},
           hint="Засчитывать 14 независимых государств Океании и её территории: зависимые и ассоциированные (Гуам, Острова Кука, Ниуэ, Новая Каледония, Французская Полинезия, Токелау) и части других стран, которые лежат в Океании (Гавайи, остров Пасхи, Западная Новая Гвинея), как в английской Википедии «List of Oceanian countries by population». Страны Азии (Индонезия, Филиппины, Япония) и штаты Австралии (Тасмания) отдельно не засчитывать.",
           why=OCEANIA_WHY,
           en={"text": "Name a country or territory of Oceania", "note": "Australia and the Pacific islands",
               "hint": "Count the 14 sovereign states of Oceania and its territories: dependent and associated ones (Guam, Cook Islands, Niue, New Caledonia, French Polynesia, Tokelau) and parts of other countries that lie in Oceania (Hawaii, Easter Island, Western New Guinea), as in Wikipedia \"List of Oceanian countries by population\". Asian countries (Indonesia, Philippines, Japan) and Australian states (Tasmania) do not count on their own.",
               "strip": "country, territory, state, island, islands, the", "reject": ", ".join(EN_OCEANIA_WHY),
               "why": EN_OCEANIA_WHY,
               "golden": "its island Kiritimati runs on UTC+14 and is one of the first places on Earth to see the New Year"}),
    prompt("d10r3", "Назовите фильм, получивший «Оскар» как лучший фильм", "Главная награда, любой год",
           ["фильм", "кино"], R3, 0.0005,
           list(OSCAR_WHY),
           {"c": "Полуночный ковбой", "why": "единственный фильм с рейтингом X (только для взрослых), который получил «Оскар» за лучший фильм"},
           hint="Засчитывать только победителей в категории «Лучший фильм» с 1929 года по 98-ю церемонию (2026, «Битва за битвой»); список в английской Википедии «Academy Award for Best Picture». Номинанты, которые проиграли (Аватар, Криминальное чтиво, Ла-Ла Ленд), и фильмы с «Оскарами» в других категориях не засчитывать. Если игрок назвал франшизу без части, а победила одна часть, не засчитывать.",
           why=OSCAR_WHY,
           en={"text": "Name a film that won the Oscar for Best Picture", "note": "The top award, any year",
               "hint": "Count only Best Picture winners from 1929 to the 98th ceremony (2026, One Battle After Another); list in Wikipedia \"Academy Award for Best Picture\". Nominees that lost (Avatar, Pulp Fiction, La La Land) and films with Oscars in other categories do not count. A franchise without a part does not count when only one part won.",
               "strip": "film, movie, the", "reject": ", ".join(EN_OSCAR_WHY), "why": EN_OSCAR_WHY,
               "golden": "the only X-rated film (adults only) ever to win the Oscar for Best Picture"}),
    prompt("d10r4", "Назовите аббревиатуру (русскую или иностранную)", "Слово из первых букв или слогов",
           ["аббревиатура"], R4, 0.0005,
           list(ABBR_WHY),
           {"c": "Лазер", "why": "это тоже аббревиатура: по-английски Light Amplification by Stimulated Emission of Radiation, «усиление света вынужденным излучением»"},
           hint="Засчитывать аббревиатуры любых языков: буквенные (СССР, NASA), звуковые (вуз, ГУМ), слоговые и сложносокращённые слова (колхоз, завхоз, комсомол), а также слова, которые родились как аббревиатуры (лазер, радар). Графические сокращения (т. е., и т. д., см, кг) не засчитывать.",
           why=ABBR_WHY,
           en={"text": "Name an abbreviation (Russian or foreign)", "note": "A word made of first letters or syllables",
               "hint": "Count abbreviations in any language: initialisms (USSR, FBI), acronyms (NASA, NATO), syllabic abbreviations (kolkhoz, Komsomol) and words that began as acronyms (laser, radar). Written shortenings (etc., i.e., cm, kg) do not count.",
               "strip": "abbreviation, acronym, the", "reject": ", ".join(EN_ABBR_WHY), "why": EN_ABBR_WHY,
               "golden": "it is an acronym too: Light Amplification by Stimulated Emission of Radiation"}),
    prompt("d10r5", "Назовите бога или богиню Древней Греции", "", ["бог", "богиня"], R5, 0.0005,
           list(GODS_WHY),
           {"c": "Ирида", "why": "богиня радуги; в её честь назван химический элемент иридий, потому что его соли бывают самых разных цветов"},
           hint="Засчитывать олимпийцев, титанов, первобогов (Хаос, Гея, Уран), младших божеств (музы, Мойры, ветры, Пан) и обожествлённых героев (Геракл, Асклепий). Греческие прозвища засчитывать (Плутон = Аид, Вакх = Дионис). Римские имена (Юпитер, Венера, Марс), боги других пантеонов, смертные герои (Ахилл, Одиссей) и чудовища (Медуза, Минотавр) не засчитываются.",
           why=GODS_WHY,
           en={"text": "Name a god or goddess of ancient Greece",
               "hint": "Count the Olympians, Titans, primordial gods (Chaos, Gaia, Uranus), minor deities (Muses, Moirai, winds, Pan) and deified heroes (Heracles, Asclepius). Greek epithets count (Pluto = Hades, Bacchus = Dionysus). Roman names (Jupiter, Venus, Mars), gods of other pantheons, mortal heroes (Achilles, Odysseus) and monsters (Medusa, Minotaur) do not count.",
               "strip": "god, goddess, the", "reject": ", ".join(EN_GODS_WHY), "why": EN_GODS_WHY,
               "golden": "the goddess of the rainbow; the element iridium is named after her because its salts come in many colours"}),
    prompt("d10r6", "Назовите то, что бывает золотым", "В прямом или переносном смысле", [], R6, 0.0005,
           list(GOLD_WHY),
           {"c": "Унитаз", "why": "золотой унитаз Маурицио Каттелана из 18-каратного золота украли в 2019 году из Бленхеймского дворца, где родился Черчилль"},
           hint="Засчитывать всё, что бывает золотым в прямом смысле (кольцо, слиток, купола) и в переносном (золотая осень, золотые руки, золотая середина, золотой век), а также названия наград и мест со словом «золотой» («Золотой мяч», Золотые Ворота). Само слово «золото» не засчитывать.",
           why=GOLD_WHY,
           en={"text": "Name something that can be golden", "note": "Literally or figuratively",
               "hint": "Count anything that can be golden literally (ring, ingot, domes) or figuratively (golden autumn, golden mean, golden age, heart of gold), and names of awards and places with \"golden\" (Ballon d'Or, Golden Gate). The word \"gold\" itself does not count.",
               "strip": "golden, gold, the, a", "reject": ", ".join(EN_GOLD_WHY), "why": EN_GOLD_WHY,
               "golden": "Maurizio Cattelan's 18-carat gold toilet was stolen in 2019 from Blenheim Palace, Churchill's birthplace"}),
    prompt("d10r7", "Назовите персонажа Шекспира", "Из пьес Шекспира", ["персонаж", "герой", "героиня"], R7, 0.0005,
           list(SHAKE_WHY),
           {"c": "Титания", "why": "королева фей из «Сна в летнюю ночь»; в её честь назван крупнейший спутник Урана, а почти все спутники Урана носят имена героев Шекспира"},
           hint="Засчитывать персонажей любых пьес Шекспира, включая исторических лиц из хроник и римских трагедий (Ричард III, Юлий Цезарь, Клеопатра) и безымянных героев (Кормилица, Шут, три ведьмы, Призрак отца Гамлета). Героев других авторов и семьи целиком (Монтекки, Капулетти) не засчитывать.",
           why=SHAKE_WHY,
           en={"text": "Name a Shakespeare character", "note": "From Shakespeare's plays",
               "hint": "Count characters from any Shakespeare play, including historical figures from the histories and Roman tragedies (Richard III, Julius Caesar, Cleopatra) and unnamed roles (the Nurse, the Fool, the three witches, the Ghost of Hamlet's father). Characters of other authors and whole families (Montague, Capulet) do not count.",
               "strip": "character, the", "reject": ", ".join(EN_SHAKE_WHY), "why": EN_SHAKE_WHY,
               "golden": "the fairy queen of A Midsummer Night's Dream; Uranus's largest moon is named after her, and nearly all moons of Uranus bear names of Shakespeare characters"}),
]

SONG_WHY = {"прекрасное далеко": "песня из телефильма «Гостья из будущего», а не из мультфильма",
            "крылатые качели": "песня из телефильма «Приключения Электроника», а не из мультфильма",
            "песенка красной шапочки": "песня из телефильма «Про Красную Шапочку», а не из мультфильма",
            "остров невезения": "песня из фильма «Бриллиантовая рука»",
            "песенка о медведях": "песня из фильма «Кавказская пленница»"}
EN_SONG_WHY = {"the beautiful far away": "a song from the TV film Guest from the Future, not a cartoon",
               "winged swing": "a song from the TV film The Adventures of Electronic, not a cartoon",
               "little red riding hood's song": "a song from a live-action TV film, not a cartoon",
               "island of bad luck": "a song from the film The Diamond Arm",
               "song about bears": "a song from the film Kidnapping, Caucasian Style"}
MM_WHY = {"булгаков": "это автор, а не персонаж", "шариков": "герой «Собачьего сердца»",
          "преображенский": "герой «Собачьего сердца»"}
EN_MM_WHY = {"bulgakov": "the author, not a character", "sharikov": "a character of Heart of a Dog",
             "preobrazhensky": "a character of Heart of a Dog"}
FOOT_WHY = {"овечкин": "хоккеист, а не футболист", "малкин": "хоккеист, а не футболист",
            "майкл джордан": "баскетболист, а не футболист"}
EN_FOOT_WHY = {"ovechkin": "an ice hockey player", "malkin": "an ice hockey player",
               "michael jordan": "a basketball player"}

common = [
    prompt("d10c1", "Назовите то, что бывает холодным", "", [], C1, 0.002, ["холод"],
           why={"холод": "назовите то, что бывает холодным"},
           en={"text": "Name something that can be cold", "strip": "the, a",
               "reject": "cold", "why": {"cold": "name something that can be cold"}}),
    prompt("d10c2", "Назовите персонажа «Мастера и Маргариты»", "", ["персонаж", "герой"], C2, 0.002, list(MM_WHY),
           hint="Засчитывать любых персонажей романа Булгакова, включая героев романа Мастера о Пилате (Иешуа, Левий Матвей, Иуда) и животных (кот Бегемот, пёс Банга).",
           why=MM_WHY,
           en={"text": "Name a character from The Master and Margarita", "strip": "character, the",
               "hint": "Count any character of Bulgakov's novel, including those of the Master's novel about Pilate (Yeshua, Levi Matvei, Judas) and animals (Behemoth the cat, Banga the dog).",
               "reject": ", ".join(EN_MM_WHY), "why": EN_MM_WHY}),
    prompt("d10c3", "Назовите то, что лежит в ящике с инструментами", "", [], C3, 0.002, ["инструменты"],
           why={"инструменты": "назовите конкретный инструмент или деталь"},
           en={"text": "Name something you find in a toolbox", "strip": "the, a",
               "reject": "tools", "why": {"tools": "name a specific tool or item"}}),
    prompt("d10c4", "Назовите то, что обязательно нужно успеть до Нового года", "", [], C4, 0.002, [],
           en={"text": "Name something you must get done before New Year"}),
    prompt("d10c5", "Назовите песню из советского мультфильма", "Название или строчку", ["песня", "песенка"], C5, 0.002,
           list(SONG_WHY),
           hint="Засчитывать песни, которые прозвучали в советских мультфильмах (Чебурашка, Бременские музыканты, Винни-Пух, Простоквашино, Летучий корабль, Леопольд и другие), по названию или по узнаваемой строчке. Песни из игровых фильмов и телефильмов («Прекрасное далёко», «Крылатые качели») не засчитывать.",
           why=SONG_WHY,
           en={"text": "Name a song from a Soviet cartoon", "note": "Title or a line", "strip": "song, the",
               "hint": "Count songs from Soviet animated films (Cheburashka, The Bremen Town Musicians, Winnie-the-Pooh, Prostokvashino, The Flying Ship, Leopold the Cat and others), by title or a recognisable line. Songs from live-action films and TV films do not count.",
               "reject": ", ".join(EN_SONG_WHY), "why": EN_SONG_WHY}),
    prompt("d10c6", "Назовите то, что пекут дома", "", [], C6, 0.002, ["выпечка"],
           why={"выпечка": "назовите конкретную выпечку"},
           en={"text": "Name something people bake at home", "strip": "the, a",
               "reject": "baking, pastry goods", "why": {"baking": "name a specific baked item", "pastry goods": "name a specific baked item"}}),
    prompt("d10c7", "Назовите футболиста", "Или футболистку", ["футболист", "футболистка"], C7, 0.002, list(FOOT_WHY),
           hint="Засчитывать футболистов и футболисток любой страны и эпохи, включая вратарей и тренеров, которые сами играли. Игроков других видов спорта (хоккеист Овечкин) не засчитывать. «Роналду» и «Роналдо» без имени засчитывать как Криштиану Роналду.",
           why=FOOT_WHY,
           en={"text": "Name a footballer", "note": "Men's or women's football", "strip": "footballer, soccer player, the",
               "hint": "Count men's and women's footballers of any country and era, including goalkeepers and managers who played. Players of other sports (ice hockey player Ovechkin) do not count. \"Ronaldo\" without a first name counts as Cristiano Ronaldo.",
               "reject": ", ".join(EN_FOOT_WHY), "why": EN_FOOT_WHY}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 10, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day10.json (written by scripts/gen_day10.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
