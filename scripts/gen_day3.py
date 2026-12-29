"""Generate content/days/day3.json and content/en/day3_en.txt (game day 3, 2026-12-23) from content/drafts/day04_draft.md.

Usage (from the project folder):
    python scripts/gen_day3.py content/days/day3.json content/en/day3_en.txt
    python scripts/add_en.py content/days/day3.json content/en/day3_en.txt
    python scripts/verify_day.py content/days/day3.json

Prompts: docs/PLAN_DAYS_3_12.md § "Day 3" (draft day04), wording unchanged; common has 1 ОПЫТ + 2 КУЛЬТУРА (CATEGORIES § 7).

Order in the file (mixed, CATEGORIES § 7 p. 1; plan slot in brackets):
    rare:   d3r1 ЕДА тропический фрукт (R4) | d3r2 ЭКРАН персонаж «Гарри Поттера» (R3) | d3r3 БЫТ предмет мебели (R7) |
            d3r4 МИР остров (R1) | d3r5 ТО ЧТО светится в темноте (R5) | d3r6 СЛОВО бренд по имени человека (R2) |
            d3r7 ТРИВИА здание выше 300 метров (R6)
    common: d3c1 КУЛЬТУРА музыкальная группа | d3c2 ЕДА завтрак | d3c3 ТО ЧТО горячее | d3c4 ОПЫТ за что ругали в детстве |
            d3c5 КУЛЬТУРА писатель или писательница | d3c6 ПРИРОДА животное в зоопарке | d3c7 БЫТ хранят на балконе

Draft questions decided here (builder's call, report to Amal): tropical fruit follows the en.wikipedia "Tropical fruit"
list plus citrus (the page's lead picture shows an orange); kiwi, persimmon, pomegranate, fig and feijoa are rejected
as subtropical or temperate. Buildings: only buildings with floors count; TV and observation towers (Eiffel, Ostankino,
CN Tower) are rejected. «Светится в темноте»: own light, luminescence and things that visibly shine by reflected light
(Moon, cat's eyes, reflectors) all count.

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


# ---------------- d3r1 tropical fruit (ЕДА) ----------------
# List: en.wikipedia.org/wiki/Tropical_fruit § Tropical fruits (read 2026-12-21; kiwi, persimmon, pomegranate, fig and
# feijoa are not on it; the lead picture caption names orange). Kiwi origin: en.wikipedia.org/wiki/Kiwifruit
# ("native to central and eastern China").
# Golden: en.wikipedia.org/wiki/Synsepalum_dulcificum ("miraculin ... causing sour foods to taste sweet", read 2026-12-21).
R1 = """
Банан | бананы | 0.2 | Banana | bananas
Ананас | | 0.15 | Pineapple |
Манго | | 0.12 | Mango |
Кокос | кокосовый орех | 0.07 | Coconut |
Маракуйя | маракуя, страстоцвет | 0.04 | Passion fruit | maracuja, passionfruit
Папайя | папая, дынное дерево | 0.035 | Papaya | pawpaw
Апельсин | | 0.03 | Orange |
Авокадо | | 0.025 | Avocado | alligator pear
Личи | китайская слива | 0.02 | Lychee | litchi, lichee
Питахайя | питайя, драконий фрукт, фрукт дракона, драгонфрут, питахая | 0.02 | Dragon fruit | pitaya, pitahaya
Гуава | гуайява | 0.015 | Guava |
Помело | | 0.012 | Pomelo | pummelo
Лайм | | 0.012 | Lime |
Грейпфрут | | 0.01 | Grapefruit |
Мандарин | | 0.01 | Mandarin | tangerine
Лимон | | 0.01 | Lemon |
Финик | финики | 0.008 | Date | dates
Рамбутан | | 0.008 | Rambutan |
Дуриан | дуриан | 0.008 | Durian |
Мангостин | мангустин | 0.006 | Mangosteen |
Карамбола | звездный фрукт, старфрут | 0.006 | Star fruit | carambola, starfruit
Джекфрут | нангка, индийское хлебное дерево | 0.004 | Jackfruit |
Лонган | глаз дракона | 0.004 | Longan | dragon's eye
Тамаринд | | 0.004 | Tamarind |
Кумкват | кинкан | 0.004 | Kumquat |
Плантан | овощной банан, плантайн | 0.003 | Plantain |
Свити | оробланко | 0.003 | Sweetie | oroblanco
Асаи | ягоды асаи | 0.003 | Açaí | acai
Салак | змеиный фрукт | 0.003 | Salak | snake fruit
Саподилла | чику, саподила | 0.002 | Sapodilla | chikoo, chico
Гуанабана | сметанное яблоко, сауасеп, колючая аннона | 0.002 | Soursop | graviola, guanabana
Черимойя | черимоя | 0.002 | Cherimoya | chirimoya
Аннона | сахарное яблоко, шугар эппл | 0.002 | Sugar apple | sweetsop, custard apple, annona
Хлебное дерево | плод хлебного дерева | 0.002 | Breadfruit |
Ачерола | барбадосская вишня, акерола | 0.0015 | Acerola | barbados cherry
Какао | какао плод, какао бобы | 0.0015 | Cacao pod | cocoa, cacao
Мамей | мамей сапоте | 0.0012 | Mamey sapote | mamey
Лангсат | лонконг | 0.001 | Langsat | longkong
Чемпедак | | 0.001 | Chempedak |
Пулазан | | 0.0008 | Pulasan |
Акки | аки | 0.0008 | Ackee | akee
Джаботикаба | жаботикаба, бразильское виноградное дерево | 0.0008 | Jabuticaba |
Купуасу | | 0.0006 | Cupuaçu | cupuacu
Канистель | яичный фрукт | 0.0006 | Canistel | eggfruit
Чёрная сапота | шоколадный пудинг | 0.0006 | Black sapote | chocolate pudding fruit
Восковое яблоко | малайское яблоко, розовое яблоко, чомпу | 0.0006 | Wax apple | rose apple, malay apple, java apple
Питанга | суринамская вишня | 0.0005 | Pitanga | surinam cherry, suriname cherry
Лукума | | 0.0005 | Lúcuma | lucuma
Абиу | | 0.0004 | Abiu |
Гранадилла | | 0.0005 | Granadilla | sweet granadilla
Кешью-яблоко | плод кешью, кешью | 0.0006 | Cashew apple | cashew
Чудо-ягода | синсепалум, синсепалум сладкий, волшебная ягода, чудесная ягода, миракулин | 0.0004 | Miracle fruit | miracle berry, synsepalum dulcificum
"""

# ---------------- d3r2 Harry Potter character (ЭКРАН) ----------------
# Golden: en.wikipedia.org/wiki/List_of_Harry_Potter_characters § F ("Arabella Figg – An elderly Squib enlisted by
# Dumbledore to watch over Harry during his childhood from her nearby home", read 2026-12-21).
# Russian names: both translations (РОСМЭН and Мария Спивак) as aliases, from memory (unverified).
R2 = """
Гарри Поттер | гарри, поттер, мальчик который выжил | 0.2 | Harry Potter | harry, potter, the boy who lived
Гермиона Грейнджер | гермиона, грейнджер | 0.12 | Hermione Granger | hermione, granger
Рон Уизли | рон, рональд уизли | 0.1 | Ron Weasley | ron, ronald weasley
Альбус Дамблдор | дамблдор, альбус | 0.08 | Albus Dumbledore | dumbledore, albus
Волан-де-Морт | волдеморт, лорд волан де морт, том реддл, темный лорд, тот кого нельзя называть | 0.08 | Voldemort | lord voldemort, tom riddle, the dark lord, he who must not be named, you know who
Северус Снегг | снегг, снейп, северус, северус снейп | 0.06 | Severus Snape | snape, severus
Рубеус Хагрид | хагрид | 0.04 | Rubeus Hagrid | hagrid
Драко Малфой | драко, малфой | 0.04 | Draco Malfoy | draco, malfoy
Добби | | 0.03 | Dobby |
Сириус Блэк | сириус, бродяга | 0.025 | Sirius Black | sirius, padfoot
Минерва Макгонагалл | макгонагалл, макгонагл | 0.02 | Minerva McGonagall | mcgonagall
Беллатриса Лестрейндж | беллатриса, лестрейндж | 0.015 | Bellatrix Lestrange | bellatrix, lestrange
Джинни Уизли | джинни | 0.015 | Ginny Weasley | ginny
Невилл Долгопупс | невилл, долгопупс, лонгботтом, невилл лонгботтом | 0.012 | Neville Longbottom | neville, longbottom
Полумна Лавгуд | полумна, луна лавгуд, лавгуд | 0.01 | Luna Lovegood | luna, lovegood
Букля | хедвиг | 0.008 | Hedwig |
Долорес Амбридж | амбридж | 0.008 | Dolores Umbridge | umbridge
Фред Уизли | фред | 0.006 | Fred Weasley | fred
Джордж Уизли | джордж | 0.006 | George Weasley | george
Люциус Малфой | люциус | 0.006 | Lucius Malfoy | lucius
Римус Люпин | люпин, лунатик | 0.006 | Remus Lupin | lupin, moony
Седрик Диггори | седрик, диггори | 0.006 | Cedric Diggory | cedric, diggory
Дадли Дурсль | дадли | 0.005 | Dudley Dursley | dudley
Питер Петтигрю | петтигрю, хвост, червехвост | 0.005 | Peter Pettigrew | pettigrew, wormtail
Нимфадора Тонкс | тонкс | 0.005 | Nymphadora Tonks | tonks
Аластор Грюм | грюм, грозный глаз, хмури, шизоглаз | 0.005 | Alastor Moody | mad-eye moody, moody, mad-eye
Златопуст Локонс | локонс, гилдерой локхарт, локхарт | 0.005 | Gilderoy Lockhart | lockhart
Чжоу Чанг | чжоу | 0.004 | Cho Chang | cho
Вернон Дурсль | дядя вернон, вернон | 0.004 | Vernon Dursley | uncle vernon, vernon
Петуния Дурсль | тетя петуния, петуния | 0.003 | Petunia Dursley | aunt petunia, petunia
Молли Уизли | молли | 0.004 | Molly Weasley | molly
Артур Уизли | артур | 0.003 | Arthur Weasley | arthur
Лили Поттер | лили, лили эванс | 0.003 | Lily Potter | lily, lily evans
Джеймс Поттер | сохатый | 0.003 | James Potter | prongs
Плакса Миртл | миртл, стонущая миртл | 0.003 | Moaning Myrtle | myrtle
Аргус Филч | филч | 0.003 | Argus Filch | filch
Кикимер | кричер | 0.003 | Kreacher |
Флёр Делакур | флер | 0.003 | Fleur Delacour | fleur
Виктор Крам | крам | 0.003 | Viktor Krum | krum
Квиринус Квиррелл | квиррелл, квирелл | 0.002 | Quirinus Quirrell | quirrell
Почти Безголовый Ник | безголовый ник, ник | 0.002 | Nearly Headless Nick | headless nick
Геллерт Грин-де-Вальд | грин де вальд, гриндевальд | 0.002 | Gellert Grindelwald | grindelwald
Нагайна | | 0.002 | Nagini |
Клювокрыл | конькур | 0.002 | Buckbeak | witherwings
Короста | | 0.002 | Scabbers |
Перси Уизли | перси | 0.002 | Percy Weasley | percy
Билл Уизли | билл | 0.002 | Bill Weasley | bill
Ньют Саламандер | ньют | 0.002 | Newt Scamander | newt
Чарли Уизли | чарли | 0.0015 | Charlie Weasley | charlie
Миссис Норрис | | 0.0015 | Mrs Norris | mrs. norris
Пивз | дрюзг | 0.0015 | Peeves |
Живоглот | | 0.0015 | Crookshanks |
Фоукс | | 0.0015 | Fawkes |
Пушок | | 0.0015 | Fluffy |
Гораций Слизнорт | слизнорт, слизхорн, слагхорн | 0.0015 | Horace Slughorn | slughorn
Сивилла Трелони | трелони | 0.0015 | Sybill Trelawney | trelawney
Гаррик Олливандер | олливандер, оливандер | 0.0015 | Garrick Ollivander | ollivander
Корнелиус Фадж | фадж, фудж | 0.0015 | Cornelius Fudge | fudge
Филиус Флитвик | флитвик | 0.0015 | Filius Flitwick | flitwick
Винсент Крэбб | крэбб, крэбб и гойл | 0.0015 | Vincent Crabbe | crabbe
Грегори Гойл | гойл | 0.0015 | Gregory Goyle | goyle
Симус Финниган | симус | 0.0015 | Seamus Finnigan | seamus
Годрик Гриффиндор | гриффиндор | 0.001 | Godric Gryffindor | gryffindor
Салазар Слизерин | слизерин | 0.001 | Salazar Slytherin | slytherin
Ровена Когтевран | когтевран, рейвенкло | 0.0006 | Rowena Ravenclaw | ravenclaw
Пенелопа Пуффендуй | пуффендуй, хельга пуффендуй, хаффлпафф | 0.0005 | Helga Hufflepuff | hufflepuff
Поппи Помфри | мадам помфри, помфри | 0.001 | Poppy Pomfrey | madam pomfrey, pomfrey
Помона Стебль | стебль, спраут | 0.0008 | Pomona Sprout | sprout
Лаванда Браун | лаванда | 0.001 | Lavender Brown | lavender
Дин Томас | | 0.001 | Dean Thomas |
Оливер Вуд | вуд | 0.001 | Oliver Wood | wood
Кингсли Бруствер | кингсли, бруствер | 0.001 | Kingsley Shacklebolt | kingsley, shacklebolt
Барти Крауч | крауч | 0.001 | Barty Crouch | crouch
Регулус Блэк | регулус | 0.0008 | Regulus Black | regulus
Аберфорт Дамблдор | аберфорт | 0.0008 | Aberforth Dumbledore | aberforth
Николас Фламель | фламель | 0.0006 | Nicolas Flamel | flamel
Мундунгус Флетчер | мундунгус, флетчер | 0.0005 | Mundungus Fletcher | mundungus, dung fletcher
Ксенофилиус Лавгуд | ксенофилиус | 0.0004 | Xenophilius Lovegood | xenophilius
Арабелла Фигг | миссис фигг, фигг | 0.0004 | Arabella Figg | mrs figg, figg
"""

# ---------------- d3r3 furniture (БЫТ) ----------------
# Golden: en.wikipedia.org/wiki/Canap%C3%A9 § Name ("The name comes from the French word for sofa, drawing on the analogy
# that the garnish sits atop the bread as people do on a sofa", read 2026-12-21).
R3 = """
Стол | | 0.2 | Table |
Стул | | 0.15 | Chair |
Шкаф | | 0.12 | Wardrobe | cupboard, cabinet
Кровать | | 0.1 | Bed |
Диван | | 0.08 | Sofa | couch, settee
Кресло | | 0.05 | Armchair |
Тумбочка | тумба, прикроватная тумбочка | 0.04 | Bedside table | nightstand, night table
Комод | | 0.03 | Chest of drawers | dresser, commode
Табуретка | табурет | 0.025 | Stool |
Полка | книжная полка | 0.02 | Shelf | bookshelf
Стеллаж | | 0.012 | Shelving unit | rack, bookcase
Пуф | пуфик | 0.01 | Pouffe | pouf, ottoman stool
Сервант | | 0.008 | Sideboard | china cabinet
Журнальный столик | | 0.006 | Coffee table |
Письменный стол | | 0.006 | Desk | writing desk
Шифоньер | | 0.006 | Chiffonier |
Трюмо | | 0.006 | Pier glass | trumeau, dressing table with mirror
Буфет | | 0.006 | Buffet | hutch
Скамейка | скамья, лавка | 0.006 | Bench |
Стенка | мебельная стенка | 0.005 | Wall unit | furniture wall
Гардероб | | 0.004 | Armoire | clothes press
Банкетка | | 0.004 | Upholstered bench | banquette
Софа | | 0.004 | Settee sofa | sofa bed couch
Кушетка | | 0.004 | Couch daybed | chaise
Шкаф-купе | купе | 0.004 | Sliding wardrobe |
Парта | | 0.004 | School desk |
Вешалка | напольная вешалка | 0.004 | Coat stand | coat rack, hat stand
Детская кроватка | кроватка, колыбель, люлька | 0.003 | Cot | crib, cradle
Кресло-качалка | | 0.003 | Rocking chair |
Секретер | | 0.003 | Secretary desk | secretaire
Бюро | | 0.003 | Bureau |
Тахта | | 0.003 | Divan | tahta
Этажерка | | 0.003 | Whatnot | etagere
Сундук | | 0.003 | Chest | trunk
Кухонный гарнитур | гарнитур | 0.003 | Fitted kitchen | kitchen set
Двухъярусная кровать | | 0.002 | Bunk bed |
Раскладушка | | 0.002 | Camp bed | folding bed, cot bed
Диван-кровать | | 0.002 | Sofa bed |
Кресло-мешок | бинбэг, бескаркасное кресло | 0.002 | Bean bag | beanbag chair
Шезлонг | | 0.002 | Deckchair | sun lounger, chaise longue
Оттоманка | | 0.002 | Ottoman |
Барный стул | | 0.002 | Bar stool |
Туалетный столик | | 0.002 | Dressing table | vanity
Обувница | полка для обуви | 0.002 | Shoe cabinet | shoe rack
Антресоль | антресоли | 0.002 | Overhead cupboard | mezzanine shelf
Козетка | | 0.0015 | Causeuse | tete-a-tete sofa
Кресло-кровать | | 0.0015 | Chair bed |
Витрина | | 0.0015 | Display cabinet | vitrine
Ширма | | 0.0015 | Folding screen | screen
Трон | | 0.001 | Throne |
Консоль | консольный столик | 0.001 | Console table |
Пенал | шкаф пенал | 0.001 | Tall narrow cabinet | tallboy
Канапе | | 0.001 | Canapé | canape
Конторка | | 0.0008 | Standing desk | lectern desk
Стол-книжка | | 0.0008 | Gateleg table | drop-leaf table
Ларь | | 0.0008 | Storage chest | coffer
Полати | | 0.0006 | Polati | sleeping shelf
Футон | | 0.0006 | Futon |
Кровать-чердак | | 0.0006 | Loft bed |
Сервировочный столик | | 0.0006 | Serving trolley | tea trolley
Вольтеровское кресло | | 0.0005 | Voltaire chair | wing chair
Рекамье | | 0.0004 | Récamier | recamier
Бержер | | 0.0003 | Bergère | bergere
"""

# ---------------- d3r4 island (МИР) ----------------
# Golden: en.wikipedia.org/wiki/Bouvet_Island ("it is the world's most remote island ... 1,700 km north of the Princess
# Astrid Coast of Queen Maud Land", read 2026-12-21).
R4 = """
Мадагаскар | | 0.18 | Madagascar |
Сахалин | | 0.1 | Sakhalin |
Гренландия | | 0.08 | Greenland |
Кипр | | 0.05 | Cyprus |
Шри-Ланка | цейлон | 0.04 | Sri Lanka | ceylon
Куба | | 0.04 | Cuba |
Бали | | 0.04 | Bali |
Крит | | 0.03 | Crete |
Сицилия | | 0.03 | Sicily |
Исландия | | 0.03 | Iceland |
Мальта | | 0.02 | Malta |
Тасмания | | 0.015 | Tasmania |
Ямайка | | 0.015 | Jamaica |
Великобритания | британия | 0.015 | Great Britain | britain
Ирландия | | 0.012 | Ireland |
Пхукет | | 0.012 | Phuket |
Сардиния | | 0.01 | Sardinia |
Корсика | | 0.01 | Corsica |
Мальдивы | мальдивские острова | 0.01 | Maldives | the maldives
Япония | японские острова | 0.01 | Japan | japanese islands
Ява | | 0.008 | Java |
Гавайи | гавайские острова | 0.008 | Hawaii | hawaiian islands
Канарские острова | канары, канарские | 0.008 | Canary Islands | canaries
Новая Зеландия | | 0.008 | New Zealand |
Суматра | | 0.006 | Sumatra |
Калимантан | борнео | 0.006 | Borneo | kalimantan
Новая Гвинея | | 0.006 | New Guinea |
Тайвань | | 0.006 | Taiwan |
Сейшелы | сейшельские острова | 0.006 | Seychelles |
Маврикий | | 0.006 | Mauritius |
Тенерифе | | 0.006 | Tenerife |
Майорка | мальорка | 0.006 | Majorca | mallorca
Новая Земля | | 0.006 | Novaya Zemlya |
Курильские острова | курилы, курильские | 0.006 | Kuril Islands | kurils, kuriles
Остров Пасхи | пасхи, рапануи, рапа нуи | 0.006 | Easter Island | rapa nui
Хоккайдо | | 0.005 | Hokkaido |
Хонсю | | 0.004 | Honshu |
Занзибар | | 0.004 | Zanzibar |
Ибица | | 0.004 | Ibiza |
Родос | | 0.004 | Rhodes |
Санторини | тира | 0.004 | Santorini | thira
Валаам | | 0.004 | Valaam |
Соловецкие острова | соловки, соловецкий | 0.004 | Solovetsky Islands | solovki
Шпицберген | свальбард | 0.004 | Svalbard | spitsbergen
Галапагосские острова | галапагосы | 0.004 | Galápagos Islands | galapagos
Таити | | 0.004 | Tahiti |
Корфу | | 0.003 | Corfu |
Капри | | 0.003 | Capri |
Кижи | | 0.003 | Kizhi |
Русский остров | русский | 0.003 | Russky Island | russky
Остров Врангеля | врангеля, врангель | 0.003 | Wrangel Island | wrangel
Огненная Земля | | 0.003 | Tierra del Fuego |
Бора-Бора | | 0.003 | Bora Bora |
Манхэттен | манхеттен | 0.003 | Manhattan |
Самуи | ко самуи | 0.003 | Ko Samui | koh samui, samui
Хайнань | | 0.003 | Hainan |
Ольхон | | 0.003 | Olkhon |
Мадейра | | 0.002 | Madeira |
Итуруп | | 0.002 | Iturup |
Фиджи | | 0.002 | Fiji |
Окинава | | 0.002 | Okinawa |
Пуэрто-Рико | | 0.002 | Puerto Rico |
Остров Святой Елены | святой елены, святая елена | 0.002 | Saint Helena | st helena
Филиппины | филиппинские острова | 0.002 | Philippines | the philippines
Кунашир | | 0.0015 | Kunashir |
Ньюфаундленд | | 0.0015 | Newfoundland |
Баффинова Земля | | 0.0015 | Baffin Island |
Сокотра | | 0.0015 | Socotra |
Реюньон | | 0.0015 | Réunion | reunion
Гаити | эспаньола | 0.0015 | Hispaniola | haiti island
Фолклендские острова | мальвинские острова, фолкленды, мальвины | 0.0015 | Falkland Islands | falklands, malvinas
Земля Франца-Иосифа | | 0.0015 | Franz Josef Land |
Командорские острова | командоры | 0.0008 | Commander Islands |
Остров Робинзона Крузо | робинзона крузо | 0.0008 | Robinson Crusoe Island |
Науру | | 0.0006 | Nauru |
Тристан-да-Кунья | | 0.0006 | Tristan da Cunha |
Кергелен | | 0.0004 | Kerguelen |
Питкэрн | | 0.0004 | Pitcairn |
Остров Буве | буве | 0.0004 | Bouvet Island | bouvet
"""

# ---------------- d3r5 glows in the dark (ТО ЧТО) ----------------
# Golden: en.wikipedia.org/wiki/Scorpion ("The exoskeleton contains fluorescent chemicals and glows under ultraviolet
# light", read 2026-12-21).
R5 = """
Светлячок | светлячки | 0.2 | Firefly | fireflies, glow-worm, lightning bug
Луна | | 0.1 | The Moon | moon
Фонарик | фонарь | 0.08 | Torch | flashlight, lantern
Телефон | экран телефона, смартфон | 0.06 | Phone | smartphone, phone screen
Звёзды | звезды, звезда | 0.06 | Stars | star
Кошачьи глаза | глаза кошки, глаза, кошка, кот | 0.05 | Cat's eyes | cat, eyes
Лампа | лампочка | 0.03 | Lamp | light bulb, bulb
Свеча | свечка | 0.03 | Candle |
Часы | стрелки часов, циферблат | 0.025 | Watch hands | watch, clock, clock hands
Медуза | медузы | 0.02 | Jellyfish |
Фосфор | | 0.015 | Phosphorus |
Наклейки-звёзды | светящиеся звездочки, наклейки, светящиеся наклейки | 0.015 | Glow-in-the-dark stickers | glow stars, stickers
Экран | монитор, телевизор | 0.015 | Screen | monitor, tv
Гирлянда | | 0.015 | Fairy lights | christmas lights
Костёр | костер, огонь | 0.015 | Campfire | fire, bonfire
Гнилушки | гнилушка, гнилой пень | 0.01 | Foxfire | rotten wood
Неон | неоновая вывеска, вывеска | 0.01 | Neon sign | neon
Северное сияние | сияние, полярное сияние | 0.008 | Northern lights | aurora, aurora borealis
Ночник | | 0.008 | Night light |
Ёлка | новогодняя елка | 0.008 | Christmas tree |
Маяк | | 0.006 | Lighthouse |
Фары | фара | 0.005 | Headlights | headlight
Светофор | | 0.005 | Traffic light | traffic lights
Удильщик | рыба удильщик | 0.004 | Anglerfish | angler fish
Планктон | светящийся планктон, ноктилюка, ночесветка | 0.004 | Plankton | bioluminescent plankton, noctiluca
Светоотражатель | катафот, фликер, светоотражающий жилет | 0.004 | Reflector | high-vis vest, reflective strip
Молния | | 0.004 | Lightning |
Привидение | призрак | 0.004 | Ghost |
Угли | уголь | 0.004 | Embers | coals
Грибы | светящиеся грибы | 0.003 | Glowing mushrooms | mushrooms, fungi
Лава | вулкан | 0.003 | Lava | volcano
Выключатель | кнопка выключателя | 0.003 | Light switch | switch
Светодиод | индикатор | 0.003 | LED | indicator light
Светящиеся палочки | неоновые браслеты, химический источник света | 0.003 | Glow stick | glowsticks
Фейерверк | салют | 0.003 | Fireworks | firework
Клавиатура | подсветка клавиатуры | 0.002 | Keyboard | backlit keyboard
Дорожный знак | дорожные знаки | 0.002 | Road sign | road signs
Глубоководные рыбы | | 0.002 | Deep-sea fish |
Падающая звезда | метеор | 0.002 | Shooting star | meteor
Люминофор | | 0.002 | Phosphor | luminophore
Радий | | 0.002 | Radium |
Сигарета | окурок | 0.002 | Cigarette | cigarette end
Бенгальский огонь | | 0.002 | Sparkler |
Спичка | | 0.002 | Match |
Зажигалка | | 0.0015 | Lighter |
Табло | | 0.001 | Scoreboard | display board
Комета | | 0.001 | Comet |
Тритий | тритиевый брелок | 0.001 | Tritium | tritium keychain
Кальмар | светящийся кальмар | 0.0008 | Squid | firefly squid
Банкноты | купюры | 0.0006 | Banknotes | banknote
Бактерии | светящиеся бактерии | 0.0006 | Bioluminescent bacteria | bacteria
Тоник | | 0.0005 | Tonic water | tonic
Скорпион | скорпионы | 0.0005 | Scorpion | scorpions
Пиросома | огнетелка | 0.0003 | Pyrosome | pyrosoma
"""

# ---------------- d3r6 brand named after a real person (СЛОВО) ----------------
# Golden: en.wikipedia.org/wiki/Audi ("The company name is based on the Latin translation of the surname of the founder,
# August Horch. Horch, meaning 'listen, hark' in German, translates to audi in Latin", read 2026-12-21).
# Name origins of the other brands: from memory (unverified), list page en.wikipedia.org/wiki/List_of_companies_named_after_people.
R6 = """
Форд | ford | 0.18 | Ford |
Феррари | ferrari | 0.08 | Ferrari |
Порше | porsche | 0.07 | Porsche |
Адидас | adidas | 0.07 | Adidas |
Тесла | tesla | 0.05 | Tesla |
Мерседес | mercedes, мерседес бенц, mercedes benz | 0.04 | Mercedes-Benz | mercedes
Шанель | chanel | 0.04 | Chanel |
Макдоналдс | mcdonald's, mcdonalds, макдональдс | 0.03 | McDonald's | mcdonalds
Диор | dior, кристиан диор | 0.03 | Dior | christian dior
Гуччи | gucci | 0.03 | Gucci |
Ламборгини | lamborghini | 0.025 | Lamborghini |
Дисней | disney, уолт дисней | 0.02 | Disney | walt disney
Прада | prada | 0.015 | Prada |
Луи Виттон | louis vuitton, луи вюиттон | 0.015 | Louis Vuitton |
Хонда | honda | 0.015 | Honda |
Боинг | boeing | 0.01 | Boeing |
Тойота | toyota | 0.01 | Toyota |
Версаче | versace | 0.01 | Versace |
Армани | armani | 0.01 | Armani | giorgio armani
Пежо | peugeot | 0.008 | Peugeot |
Рено | renault | 0.008 | Renault |
Ситроен | citroen, citroën | 0.008 | Citroën | citroen
Шевроле | chevrolet | 0.008 | Chevrolet | chevy
Сузуки | suzuki | 0.008 | Suzuki |
Нестле | nestle, nestlé | 0.008 | Nestlé | nestle
Кельвин Кляйн | calvin klein | 0.008 | Calvin Klein |
Дольче и Габбана | dolce gabbana, d&g, дольче габбана | 0.008 | Dolce & Gabbana | dolce and gabbana, d and g
Марс | mars | 0.006 | Mars |
Бош | bosch | 0.006 | Bosch |
Ив Сен-Лоран | yves saint laurent, ysl, сен лоран | 0.006 | Yves Saint Laurent | ysl, saint laurent
Хьюго Босс | hugo boss, босс | 0.006 | Hugo Boss | boss
Гермес | hermes, hermès, эрмес | 0.006 | Hermès | hermes
Роллс-Ройс | rolls royce | 0.005 | Rolls-Royce | rolls royce
Томми Хилфигер | tommy hilfiger | 0.005 | Tommy Hilfiger |
Бугатти | bugatti | 0.004 | Bugatti |
Ральф Лорен | ralph lauren | 0.004 | Ralph Lauren |
Левайс | levi's, levis, ливайс | 0.004 | Levi's | levis
Лакост | lacoste | 0.004 | Lacoste |
Баленсиага | balenciaga | 0.004 | Balenciaga |
Келлогг | kellogg's, kelloggs | 0.004 | Kellogg's | kelloggs
Хайнц | heinz | 0.004 | Heinz |
Ферреро | ferrero | 0.004 | Ferrero |
Джек Дэниелс | jack daniel's, jack daniels | 0.004 | Jack Daniel's | jack daniels
Смирнофф | smirnoff, смирнов | 0.004 | Smirnoff |
Тинькофф | tinkoff | 0.004 | Tinkoff |
Делл | dell | 0.004 | Dell |
Хьюлетт-Паккард | hewlett packard, hp | 0.004 | Hewlett-Packard | hp
Сименс | siemens | 0.004 | Siemens |
Филипс | philips | 0.004 | Philips |
Додж | dodge | 0.003 | Dodge |
Опель | opel | 0.003 | Opel |
Макларен | mclaren | 0.003 | McLaren |
Бентли | bentley | 0.003 | Bentley |
Бёрберри | burberry, барберри | 0.003 | Burberry |
Живанши | givenchy | 0.003 | Givenchy |
Джонни Уокер | johnnie walker | 0.003 | Johnnie Walker |
Липтон | lipton | 0.003 | Lipton |
Жиллетт | gillette, жилет | 0.003 | Gillette |
Колгейт | colgate | 0.003 | Colgate |
Икея | ikea | 0.003 | IKEA | ikea
Фаберже | faberge, fabergé | 0.003 | Fabergé | faberge
Лаборатория Касперского | касперский, kaspersky | 0.003 | Kaspersky | kaspersky lab
Астон Мартин | aston martin | 0.002 | Aston Martin |
Мазерати | maserati | 0.002 | Maserati |
Линкольн | lincoln | 0.002 | Lincoln |
Кадиллак | cadillac | 0.002 | Cadillac |
Харли-Дэвидсон | harley davidson, харлей | 0.002 | Harley-Davidson | harley
Мишлен | michelin | 0.002 | Michelin |
Хилтон | hilton | 0.002 | Hilton |
Картье | cartier | 0.002 | Cartier |
Тиффани | tiffany, tiffany & co | 0.002 | Tiffany & Co. | tiffany
Сваровски | swarovski | 0.002 | Swarovski |
Валентино | valentino | 0.002 | Valentino |
Фенди | fendi | 0.002 | Fendi |
Лабутен | louboutin, кристиан лубутен, лубутен | 0.002 | Christian Louboutin | louboutin
Харибо | haribo | 0.002 | Haribo |
Карлсберг | carlsberg | 0.002 | Carlsberg |
Гудиер | goodyear | 0.001 | Goodyear |
Ауди | audi | 0.002 | Audi |
"""

# ---------------- d3r7 building over 300 m (ТРИВИА) ----------------
# Heights: CTBUH architectural heights as in en.wikipedia.org/wiki/List_of_tallest_buildings and the building pages
# (heights from memory are unverified except: Ryugyong Hotel roof 330.02 m, en.wikipedia.org/wiki/Ryugyong_Hotel;
# Trump Tower New York 202 m, en.wikipedia.org/wiki/Trump_Tower, used for the reject). Golden: en.wikipedia.org/wiki/Chrysler_Building ("The Chrysler Building was thus the first
# man-made structure to be taller than 1,000 feet (300 m)"; spire "secretly constructed inside the frame", read 2026-12-21).
R7 = """
Бурдж-Халифа | бурдж халифа, бурдж дубай | 0.3 | Burj Khalifa | burj dubai
Лахта-центр | лахта, лахта центр | 0.1 | Lakhta Center | lakhta centre, lakhta
Эмпайр-стейт-билдинг | эмпайр стейт, эмпайр стейт билдинг | 0.1 | Empire State Building | empire state
Башня Федерация | федерация, федерация восток | 0.05 | Federation Tower | federation tower east
Башни Петронас | петронас, петронас тауэрс | 0.04 | Petronas Towers | petronas, petronas twin towers
Всемирный торговый центр 1 | всемирный торговый центр, один всемирный торговый центр, башня свободы, уан ворлд трейд центр | 0.04 | One World Trade Center | world trade center, freedom tower, 1 wtc, one wtc
Шанхайская башня | | 0.04 | Shanghai Tower |
Тайбэй 101 | тайпей 101 | 0.03 | Taipei 101 |
Башня ОКО | око | 0.01 | OKO Tower | oko
Уиллис-тауэр | сирс тауэр, уиллис тауэр | 0.01 | Willis Tower | sears tower
Абрадж аль-Бейт | королевская часовая башня, часовая башня мекки, абрадж аль бейт | 0.01 | Abraj Al-Bait | makkah royal clock tower, royal clock tower
Меркурий Сити Тауэр | меркурий | 0.006 | Mercury City Tower | mercury
Мердека 118 | мердека | 0.006 | Merdeka 118 | merdeka
Бурдж аль-Араб | парус, бурдж аль араб | 0.006 | Burj Al Arab |
Лотте Уорлд Тауэр | лотте | 0.005 | Lotte World Tower | lotte tower
Шанхайский всемирный финансовый центр | открывашка | 0.004 | Shanghai World Financial Center | swfc, the bottle opener
Пинань | пинань файненс сентр | 0.004 | Ping An Finance Center | ping an
Осколок | шард, осколок стекла, the shard | 0.004 | The Shard | shard
Нева Тауэрс | neva towers | 0.003 | Neva Towers |
Крайслер-билдинг | крайслер | 0.002 | Chrysler Building | chrysler
Международный коммерческий центр | icc гонконг | 0.002 | International Commerce Centre | icc
Сентрал Парк Тауэр | | 0.002 | Central Park Tower |
Цзинь Мао | башня цзинь мао | 0.002 | Jin Mao Tower | jin mao
Трамп Интернэшнл Чикаго | трамп тауэр чикаго, башня трампа в чикаго | 0.002 | Trump International Hotel and Tower (Chicago) | trump tower chicago
Банк Китая | башня банка китая | 0.001 | Bank of China Tower |
Эмирейтс Тауэрс | | 0.001 | Emirates Office Tower | emirates towers
Ландмарк 81 | | 0.001 | Landmark 81 |
432 Парк-авеню | | 0.001 | 432 Park Avenue |
Гуанчжоу CTF | | 0.001 | Guangzhou CTF Finance Centre |
Чайна Цзунь | citic tower | 0.001 | CITIC Tower | china zun
Гостиница Рюгён | рюгён, рюгён хотел | 0.0008 | Ryugyong Hotel | ryugyong
Марина 101 | | 0.0008 | Marina 101 |
Принцесс Тауэр | | 0.0008 | Princess Tower |
Тяньцзинь CTF | | 0.0008 | Tianjin CTF Finance Centre |
111 Западная 57-я улица | стейнвей тауэр | 0.0006 | 111 West 57th Street | steinway tower
Уан Вандербильт | | 0.0006 | One Vanderbilt |
Джон Хэнкок-центр | | 0.0006 | John Hancock Center | 875 north michigan avenue
Бэнк оф Америка Тауэр | | 0.0005 | Bank of America Tower |
Q1 | ку уан | 0.0005 | Q1 |
Кингдом-центр | королевский центр | 0.0005 | Kingdom Centre |
Варсо Тауэр | varso | 0.0005 | Varso Tower | varso
Аон-центр | | 0.0004 | Aon Center |
Аль-Хамра | | 0.0004 | Al Hamra Tower |
"""

# ---------------- common ----------------
C1 = """
Битлз | the beatles, beatles, битлы | 0.18 | The Beatles | beatles
Кино | | 0.14 | Kino |
Queen | квин | 0.1 | Queen |
Король и Шут | киш | 0.06 | Korol i Shut | king and jester
ABBA | абба | 0.04 | ABBA |
Rammstein | раммштайн, рамштайн | 0.04 | Rammstein |
Nirvana | нирвана | 0.03 | Nirvana |
Linkin Park | линкин парк | 0.03 | Linkin Park |
Ленинград | | 0.03 | Leningrad |
Metallica | металлика | 0.025 | Metallica |
The Rolling Stones | роллинг стоунз, rolling stones | 0.02 | The Rolling Stones | rolling stones
ДДТ | | 0.02 | DDT |
Руки Вверх | | 0.015 | Ruki Vverh | hands up
Ария | | 0.015 | Aria |
Би-2 | би 2, би2 | 0.015 | Bi-2 |
Машина времени | | 0.015 | Mashina Vremeni | time machine
Imagine Dragons | имеджин драгонс | 0.015 | Imagine Dragons |
BTS | бтс | 0.015 | BTS |
Сплин | | 0.012 | Splean | splin
Pink Floyd | пинк флойд | 0.012 | Pink Floyd |
Scorpions | скорпионс | 0.012 | Scorpions |
AC/DC | эйси диси | 0.01 | AC/DC | acdc
Depeche Mode | депеш мод | 0.01 | Depeche Mode |
Мумий Тролль | | 0.01 | Mumiy Troll |
Ласковый май | | 0.01 | Laskovy May |
Звери | | 0.008 | Zveri |
Алиса | | 0.008 | Alisa |
Наутилус Помпилиус | наутилус | 0.008 | Nautilus Pompilius | nautilus
Сектор Газа | | 0.008 | Sektor Gaza |
Любэ | любе | 0.008 | Lube | lyube
Led Zeppelin | лед зеппелин | 0.008 | Led Zeppelin |
Coldplay | колдплей | 0.008 | Coldplay |
Агата Кристи | | 0.006 | Agata Kristi |
Аквариум | | 0.006 | Akvarium |
Тату | t.a.t.u., tatu | 0.006 | t.A.T.u. | tatu
ВИА Гра | виагра | 0.006 | VIA Gra | nu virgos
Иванушки International | иванушки | 0.006 | Ivanushki International | ivanushki
Modern Talking | модерн токинг | 0.006 | Modern Talking |
Чайф | | 0.005 | Chaif |
Гражданская оборона | гроб | 0.005 | Grazhdanskaya Oborona | civil defense
Boney M | бони м | 0.004 | Boney M. | boney m
Måneskin | maneskin, монескин | 0.004 | Måneskin | maneskin
U2 | ю ту | 0.004 | U2 |
Red Hot Chili Peppers | ред хот чили пепперс, rhcp | 0.004 | Red Hot Chili Peppers | rhcp
Пикник | | 0.003 | Piknik |
Песняры | | 0.003 | Pesniary |
Секрет | | 0.003 | Sekret |
Браво | | 0.003 | Bravo |
Мираж | | 0.003 | Mirage |
Блестящие | | 0.003 | Blestyashchiye |
Ace of Base | эйс оф бейс | 0.003 | Ace of Base |
Roxette | роксет | 0.003 | Roxette |
Spice Girls | спайс герлз | 0.003 | Spice Girls |
Backstreet Boys | бэкстрит бойз | 0.003 | Backstreet Boys |
Green Day | грин дэй | 0.003 | Green Day |
The Doors | дорз, doors | 0.003 | The Doors | doors
Kiss | кисс | 0.003 | Kiss |
Iron Maiden | айрон мейден | 0.003 | Iron Maiden |
Oasis | оазис | 0.003 | Oasis |
"""

C2 = """
Яичница | яйца, яйцо, глазунья, вареные яйца, яйцо всмятку | 0.22 | Eggs | fried eggs, boiled egg, egg, scrambled eggs
Каша | | 0.18 | Porridge | kasha
Бутерброд | бутерброды | 0.1 | Sandwich | open sandwich
Овсянка | овсяная каша | 0.07 | Oatmeal | oats, oat porridge
Омлет | | 0.05 | Omelette | omelet
Хлопья | кукурузные хлопья, сухой завтрак | 0.04 | Cereal | cornflakes
Творог | | 0.03 | Cottage cheese | tvorog, quark
Сырники | | 0.03 | Syrniki | cottage cheese pancakes
Блины | блинчики | 0.025 | Blini | crepes
Мюсли | гранола | 0.02 | Muesli | granola
Йогурт | | 0.02 | Yoghurt | yogurt
Тосты | тост | 0.02 | Toast |
Оладьи | оладушки | 0.015 | Fritters | oladyi
Манная каша | манка | 0.01 | Semolina | semolina porridge
Гречка | гречневая каша | 0.008 | Buckwheat |
Сосиски | сосиска | 0.008 | Sausages | sausage
Круассан | | 0.008 | Croissant |
Бекон | | 0.006 | Bacon |
Панкейки | | 0.006 | Pancakes |
Сыр | | 0.006 | Cheese |
Фрукты | | 0.006 | Fruit |
Колбаса | | 0.005 | Cured sausage | salami
Банан | | 0.005 | Banana |
Яблоко | | 0.004 | Apple |
Хлеб | | 0.004 | Bread |
Булочка | булка | 0.004 | Bun | roll
Запеканка | творожная запеканка | 0.004 | Cottage cheese bake | casserole
Шакшука | | 0.003 | Shakshuka |
Авокадо | авокадо тост | 0.003 | Avocado | avocado toast
Кефир | | 0.003 | Kefir |
Печенье | | 0.003 | Biscuits | cookies
Гренки | | 0.003 | French toast |
Пицца | вчерашняя пицца | 0.003 | Pizza | leftover pizza
Пшённая каша | пшенка | 0.002 | Millet porridge |
Рисовая каша | | 0.002 | Rice porridge |
Английский завтрак | | 0.002 | Full English | english breakfast
Яйца Бенедикт | | 0.002 | Eggs Benedict |
Смузи | | 0.002 | Smoothie |
Вафли | | 0.002 | Waffles |
Мёд | мед | 0.002 | Honey |
Варенье | | 0.002 | Jam |
Драники | | 0.002 | Potato pancakes | hash browns
Хачапури | | 0.002 | Khachapuri |
Остатки ужина | вчерашний ужин | 0.002 | Last night's leftovers | leftovers
Ленивые вареники | | 0.001 | Lazy dumplings |
"""

C3 = """
Чай | | 0.2 | Tea |
Кофе | | 0.12 | Coffee |
Суп | | 0.1 | Soup |
Утюг | | 0.06 | Iron |
Огонь | | 0.06 | Fire |
Солнце | | 0.05 | The Sun | sun
Плита | | 0.05 | Stove | hob, cooker
Батарея | радиатор | 0.04 | Radiator | heater
Вода | кипяток | 0.04 | Water | boiling water
Чайник | | 0.03 | Kettle |
Песок | | 0.02 | Sand |
Сковородка | сковорода | 0.02 | Frying pan | pan
Печь | печка | 0.02 | Oven | stove fire
Духовка | | 0.015 | Cooker oven | roasting oven
Лава | | 0.01 | Lava |
Ванна | | 0.01 | Bath |
Костёр | костер | 0.01 | Bonfire | campfire
Еда | | 0.01 | Food |
Душ | | 0.008 | Shower |
Пирожки | пирожок | 0.008 | Pies | pie
Горячий шоколад | шоколад | 0.008 | Hot chocolate | chocolate
Баня | сауна | 0.008 | Banya | sauna
Лоб | температура, жар | 0.008 | Forehead | fever, temperature
Глинтвейн | | 0.006 | Mulled wine |
Какао | | 0.006 | Cocoa |
Молоко | | 0.006 | Milk |
Сердце | горячее сердце | 0.006 | Heart | warm heart
Человек | горячий парень, темперамент, характер | 0.006 | Person | hot-tempered person, temper
Камин | | 0.006 | Fireplace |
Лето | | 0.006 | Summer |
Блины | | 0.005 | Pancakes | blini
Новости | горячие новости | 0.004 | News | hot news
Горячий источник | гейзер | 0.004 | Hot spring | geyser
Угли | | 0.004 | Embers | coals
Хлеб | свежий хлеб | 0.004 | Bread | fresh bread
Двигатель | мотор | 0.003 | Engine | motor
Асфальт | | 0.003 | Tarmac | asphalt
Пустыня | | 0.003 | Desert |
Пицца | | 0.003 | Pizza |
Обед | | 0.003 | Lunch |
Горячая линия | | 0.002 | Hotline |
Горячая точка | | 0.002 | Hot spot | hotspot
Горячие клавиши | | 0.002 | Hotkeys | keyboard shortcuts
Спор | горячий спор | 0.002 | Argument | heated argument
Поцелуй | | 0.002 | Kiss |
Фен | | 0.002 | Hairdryer |
Паяльник | | 0.002 | Soldering iron |
Пар | | 0.002 | Steam |
Гриль | | 0.002 | Grill |
Звезда | | 0.002 | Star |
Кровь | горячая кровь | 0.002 | Blood | hot blood
Хот-дог | хотдог | 0.002 | Hot dog |
Привет | горячий привет | 0.002 | Greetings | warm regards
Ядро Земли | | 0.001 | Earth's core |
Голова | горячая голова | 0.001 | Hothead | hot head
"""

C4 = """
Оценки | двойки, двойка, плохие оценки, тройки | 0.2 | Bad grades | grades, bad marks, marks
Беспорядок | бардак, неубранная комната, не убрал игрушки, разбросанные игрушки | 0.12 | Mess | messy room, not tidying up, toys everywhere
Поздно пришёл | поздно пришел, поздний приход, гулял допоздна | 0.08 | Coming home late | staying out late
Грязная одежда | испачкал одежду, грязь, грязные руки | 0.06 | Dirty clothes | getting dirty, mud
Драка | драки, подрался | 0.05 | Fighting | fights, a fight
Уроки | не сделал уроки, домашнее задание, домашка | 0.04 | Homework | not doing homework
Непослушание | не слушался | 0.04 | Disobedience | not listening
Разбитая посуда | разбил вазу, разбил окно, разбил | 0.04 | Breaking things | broken vase, broken window
Враньё | вранье, ложь, обман | 0.04 | Lying | lies
Плохое поведение | поведение, замечание в дневнике | 0.03 | Bad behaviour | behaviour, note in the school diary
Курение | сигареты | 0.03 | Smoking | cigarettes
Компьютерные игры | компьютер, игры | 0.025 | Video games | computer, gaming
Мусор | не вынес мусор | 0.02 | Not taking out the rubbish | rubbish, trash
Шалости | баловство | 0.02 | Mischief | pranks
Грубость | хамство, нагрубил | 0.02 | Rudeness | being rude, cheek
Прогулы | прогул, прогулял школу | 0.02 | Skipping school | truancy, bunking off
Ссоры | ссора с братом, ссора с сестрой | 0.015 | Fighting with siblings | sibling fights
Не доел | не ел суп, еда | 0.015 | Not finishing food | not eating, food
Телевизор | | 0.01 | TV | watching tv
Мокрые ноги | лужи, промочил ноги | 0.01 | Wet feet | puddles
Лень | | 0.01 | Laziness |
Шум | крик, кричал | 0.01 | Noise | shouting
Телефон | | 0.01 | Phone |
Потеря вещей | потерял ключи, потерял | 0.01 | Losing things | lost keys
Шапка | без шапки | 0.008 | Not wearing a hat | hat
Сладкое | конфеты до обеда, конфеты | 0.008 | Sweets | candy, sweets before dinner
Мат | ругательства | 0.008 | Swearing | bad words
Поздно лёг | поздно лег, не спал | 0.008 | Staying up late | not sleeping
Порванная одежда | порвал штаны | 0.008 | Torn clothes | ripped trousers
Рисование на обоях | разрисовал обои, обои | 0.006 | Drawing on the wallpaper | wallpaper, drawing on walls
Деньги | взял деньги | 0.006 | Taking money | money
Гаражи | лазил по гаражам, стройка | 0.006 | Climbing garages | building sites
Манеры за столом | локти на столе, чавканье | 0.006 | Table manners | elbows on the table
Ковыряние в носу | в носу | 0.004 | Picking your nose | nose picking
Ногти | грызть ногти | 0.004 | Biting nails | nail biting
Почерк | плохой почерк | 0.004 | Bad handwriting | handwriting
Разговоры на уроке | болтовня | 0.004 | Talking in class | chatting in class
Беготня | бегал | 0.004 | Running around | running indoors
Осанка | сутулость | 0.003 | Bad posture | slouching
Чтение под одеялом | читал ночью | 0.003 | Reading under the covers | reading at night
Животные | притащил котенка | 0.003 | Bringing home animals | stray kitten
Хлопанье дверью | хлопнул дверью | 0.002 | Slamming doors | door slamming
"""

C5 = """
Пушкин | александр пушкин | 0.25 | Pushkin | alexander pushkin
Толстой | лев толстой | 0.15 | Tolstoy | leo tolstoy
Достоевский | федор достоевский | 0.12 | Dostoevsky | dostoyevsky, fyodor dostoevsky
Чехов | антон чехов | 0.06 | Chekhov | anton chekhov
Гоголь | николай гоголь | 0.06 | Gogol | nikolai gogol
Булгаков | михаил булгаков | 0.04 | Bulgakov | mikhail bulgakov
Лермонтов | | 0.03 | Lermontov |
Тургенев | | 0.03 | Turgenev |
Шекспир | | 0.02 | Shakespeare |
Есенин | | 0.015 | Yesenin | esenin
Горький | максим горький | 0.012 | Gorky | maxim gorky
Набоков | | 0.01 | Nabokov |
Пелевин | | 0.008 | Pelevin |
Агата Кристи | | 0.008 | Agatha Christie | christie
Стивен Кинг | кинг | 0.008 | Stephen King | king
Роулинг | джоан роулинг, дж к роулинг | 0.008 | J. K. Rowling | rowling
Донцова | дарья донцова | 0.006 | Dontsova |
Хемингуэй | эрнест хемингуэй | 0.006 | Hemingway |
Ремарк | | 0.006 | Remarque |
Оруэлл | джордж оруэлл | 0.006 | Orwell | george orwell
Марк Твен | твен | 0.006 | Mark Twain | twain
Жюль Верн | верн | 0.006 | Jules Verne | verne
Толкин | толкиен | 0.006 | Tolkien |
Солженицын | | 0.006 | Solzhenitsyn |
Бунин | | 0.005 | Bunin |
Куприн | | 0.004 | Kuprin |
Шолохов | | 0.004 | Sholokhov |
Стругацкие | братья стругацкие | 0.004 | Strugatsky brothers | strugatsky
Дюма | александр дюма | 0.004 | Dumas | alexandre dumas
Гюго | виктор гюго | 0.004 | Hugo | victor hugo
Конан Дойл | артур конан дойл | 0.004 | Arthur Conan Doyle | conan doyle
Ахматова | | 0.003 | Akhmatova |
Цветаева | | 0.003 | Tsvetaeva |
Маяковский | | 0.003 | Mayakovsky |
Пастернак | | 0.003 | Pasternak |
Островский | | 0.003 | Ostrovsky |
Грибоедов | | 0.003 | Griboyedov |
Довлатов | | 0.003 | Dovlatov |
Акунин | борис акунин | 0.003 | Akunin |
Андерсен | | 0.003 | Andersen | hans christian andersen
Диккенс | | 0.003 | Dickens |
Кафка | | 0.003 | Kafka |
Маркес | габриэль гарсиа маркес | 0.003 | García Márquez | marquez
Коэльо | пауло коэльо | 0.003 | Coelho | paulo coelho
Мураками | харуки мураками | 0.003 | Murakami |
Брэдбери | | 0.003 | Bradbury |
Джейн Остин | остин | 0.003 | Jane Austen | austen
Карамзин | | 0.002 | Karamzin |
Салтыков-Щедрин | | 0.002 | Saltykov-Shchedrin |
Бродский | | 0.002 | Brodsky |
Носов | | 0.002 | Nosov |
Бальзак | | 0.002 | Balzac |
Сэлинджер | | 0.002 | Salinger |
Улицкая | | 0.002 | Ulitskaya |
Ильф и Петров | | 0.002 | Ilf and Petrov |
Паустовский | | 0.001 | Paustovsky |
Платонов | | 0.001 | Platonov |
"""

C6 = """
Слон | | 0.18 | Elephant |
Жираф | | 0.12 | Giraffe |
Лев | | 0.12 | Lion |
Обезьяна | мартышка | 0.08 | Monkey | ape
Тигр | | 0.07 | Tiger |
Медведь | | 0.04 | Bear |
Зебра | | 0.04 | Zebra |
Бегемот | гиппопотам | 0.03 | Hippo | hippopotamus
Крокодил | аллигатор | 0.02 | Crocodile | alligator
Пингвин | | 0.02 | Penguin |
Кенгуру | | 0.02 | Kangaroo |
Носорог | | 0.02 | Rhino | rhinoceros
Белый медведь | | 0.015 | Polar bear |
Панда | большая панда | 0.015 | Panda | giant panda
Верблюд | | 0.012 | Camel |
Волк | | 0.01 | Wolf |
Лиса | | 0.008 | Fox |
Горилла | | 0.008 | Gorilla |
Фламинго | | 0.008 | Flamingo |
Змея | удав, питон | 0.008 | Snake | python, boa
Павлин | | 0.006 | Peacock |
Попугай | | 0.006 | Parrot |
Шимпанзе | | 0.006 | Chimpanzee | chimp
Черепаха | | 0.006 | Tortoise | turtle
Страус | | 0.006 | Ostrich |
Енот | | 0.006 | Raccoon |
Капибара | | 0.006 | Capybara |
Леопард | | 0.004 | Leopard |
Орангутан | | 0.004 | Orangutan |
Лемур | | 0.004 | Lemur |
Тюлень | морской котик | 0.004 | Seal | sea lion
Олень | | 0.004 | Deer |
Лама | альпака | 0.004 | Llama | alpaca
Сурикат | | 0.004 | Meerkat |
Ягуар | | 0.003 | Jaguar |
Гепард | | 0.003 | Cheetah |
Рысь | | 0.003 | Lynx |
Морж | | 0.003 | Walrus |
Коала | | 0.003 | Koala |
Ленивец | | 0.003 | Sloth |
Коза | козел | 0.003 | Goat |
Пони | | 0.003 | Pony |
Сова | | 0.003 | Owl |
Орёл | орел | 0.003 | Eagle |
Як | | 0.002 | Yak |
Лось | | 0.002 | Moose | elk
Муравьед | | 0.002 | Anteater |
Ёж | еж | 0.002 | Hedgehog |
Красная панда | малая панда | 0.002 | Red panda |
Дикобраз | | 0.002 | Porcupine |
Бизон | зубр | 0.002 | Bison |
Снежный барс | ирбис | 0.002 | Snow leopard |
Тапир | | 0.001 | Tapir |
Окапи | | 0.001 | Okapi |
Росомаха | | 0.001 | Wolverine |
Варан | | 0.001 | Monitor lizard |
"""

C7 = """
Хлам | старые вещи, ненужные вещи, барахло | 0.2 | Junk | old stuff, clutter
Велосипед | | 0.12 | Bicycle | bike
Лыжи | | 0.08 | Skis |
Банки | закрутки, соленья, консервация | 0.08 | Jars | preserves, pickles
Бельё | белье, сушилка | 0.04 | Laundry | drying rack, washing
Санки | | 0.04 | Sledge | sled
Картошка | картофель | 0.04 | Potatoes |
Шины | колеса, резина | 0.04 | Tyres | wheels
Инструменты | | 0.03 | Tools |
Коробки | | 0.03 | Boxes |
Цветы | рассада, растения | 0.025 | Plants | flowers, seedlings
Ёлка | искусственная елка | 0.02 | Christmas tree | artificial tree
Самокат | | 0.015 | Scooter |
Коляска | детская коляска | 0.015 | Pram | pushchair, stroller
Стройматериалы | доски, остатки ремонта | 0.015 | Building materials | planks
Удочки | рыболовные снасти | 0.01 | Fishing rods | fishing tackle
Палатка | туристическое снаряжение | 0.01 | Tent | camping gear
Овощи | | 0.01 | Vegetables |
Чемодан | | 0.008 | Suitcase |
Стулья | раскладной стул | 0.008 | Chairs | folding chair
Гантели | тренажер | 0.006 | Dumbbells | exercise machine
Коньки | | 0.006 | Ice skates | skates
Пустые бутылки | бутылки | 0.006 | Empty bottles | bottles
Пепельница | сигареты | 0.006 | Ashtray | cigarettes
Зимние вещи | одежда | 0.006 | Winter clothes | clothes
Стремянка | | 0.006 | Stepladder |
Продукты | еда, холодец | 0.006 | Food | groceries
Лук | | 0.004 | Onions |
Яблоки | | 0.004 | Apples |
Мангал | | 0.004 | Barbecue | grill
Ковёр | ковер | 0.004 | Rug | carpet
Старая обувь | обувь | 0.004 | Old shoes | shoes
Краска | | 0.004 | Paint |
Игрушки | | 0.004 | Toys |
Макулатура | книги, газеты, журналы | 0.004 | Old newspapers | books, magazines
Ёлочные игрушки | новогодние украшения | 0.004 | Christmas decorations | baubles
Сноуборд | | 0.003 | Snowboard |
Холодильник | старый холодильник | 0.003 | Fridge | old fridge
Кресло | | 0.003 | Armchair |
Ведро | | 0.003 | Bucket |
Швабра | | 0.003 | Mop |
Лопата | | 0.003 | Shovel | spade
Старая мебель | мебель | 0.003 | Old furniture | furniture
Матрас | | 0.002 | Mattress |
Детская ванночка | ванночка | 0.002 | Baby bath |
Корм для животных | | 0.002 | Pet food |
Кот | кошка | 0.002 | Cat |
"""

# ---------------- rejects ----------------
FRUIT_WHY = {
    "киви": "киви родом из Китая и растёт в умеренном и субтропическом климате, а не в тропиках",
    "хурма": "растёт в субтропиках, а не в тропиках",
    "гранат": "растёт в субтропиках, а не в тропиках",
    "инжир": "растёт в субтропиках, а не в тропиках",
    "фейхоа": "растёт в субтропиках, а не в тропиках",
    "яблоко": "фрукт умеренного климата",
    "груша": "фрукт умеренного климата",
    "виноград": "растёт в умеренном и субтропическом климате",
    "персик": "растёт в умеренном и субтропическом климате",
    "арбуз": "это ягода-бахчевая, и тропическим фруктом её не считают",
}
EN_FRUIT_WHY = {
    "kiwi": "kiwi is native to China and grows in temperate and subtropical climates, not in the tropics",
    "kiwifruit": "kiwi is native to China and grows in temperate and subtropical climates, not in the tropics",
    "persimmon": "it grows in the subtropics, not in the tropics",
    "pomegranate": "it grows in the subtropics, not in the tropics",
    "fig": "it grows in the subtropics, not in the tropics",
    "feijoa": "it grows in the subtropics, not in the tropics",
    "apple": "a temperate-climate fruit",
    "pear": "a temperate-climate fruit",
    "grapes": "it grows in temperate and subtropical climates",
    "peach": "it grows in temperate and subtropical climates",
    "watermelon": "a melon, not counted as a tropical fruit",
}
HP_WHY = {
    "роулинг": "автор книг, а не персонаж", "джоан роулинг": "автор книг, а не персонаж",
    "дэниел рэдклифф": "актёр, а не персонаж", "рэдклифф": "актёр, а не персонаж",
    "эмма уотсон": "актриса, а не персонаж", "руперт гринт": "актёр, а не персонаж",
    "алан рикман": "актёр, а не персонаж",
    "гэндальф": "это «Властелин колец»", "фродо": "это «Властелин колец»",
}
EN_HP_WHY = {
    "rowling": "the author, not a character", "j k rowling": "the author, not a character",
    "daniel radcliffe": "an actor, not a character", "radcliffe": "an actor, not a character",
    "emma watson": "an actress, not a character", "rupert grint": "an actor, not a character",
    "alan rickman": "an actor, not a character",
    "gandalf": "that is The Lord of the Rings", "frodo": "that is The Lord of the Rings",
}
FURN_WHY = {
    "мебель": "назовите конкретный предмет", "дверь": "часть дома, а не мебель", "окно": "часть дома, а не мебель",
    "люстра": "светильник, а не мебель", "лампа": "светильник, а не мебель", "ковер": "текстиль, а не мебель",
    "холодильник": "бытовая техника, а не мебель", "телевизор": "техника, а не мебель",
    "зеркало": "предмет интерьера; трюмо засчитывается", "матрас": "часть кровати",
}
EN_FURN_WHY = {
    "furniture": "name a specific piece", "door": "part of the house, not furniture",
    "window": "part of the house, not furniture", "chandelier": "a light, not furniture", "lamp": "a light, not furniture",
    "carpet": "a textile, not furniture", "fridge": "an appliance, not furniture", "television": "an appliance, not furniture",
    "mirror": "a decor item; a pier glass counts", "mattress": "part of a bed",
}
ISLAND_WHY = {
    "австралия": "материк, а не остров", "антарктида": "материк, а не остров",
    "крым": "полуостров", "камчатка": "полуостров", "аляска": "полуостров", "ямал": "полуостров",
    "атлантида": "мифический остров", "буян": "сказочный остров",
    "доминикана": "страна на острове Гаити; засчитывается сам остров",
}
EN_ISLAND_WHY = {
    "australia": "a continent, not an island", "antarctica": "a continent, not an island",
    "crimea": "a peninsula", "kamchatka": "a peninsula", "alaska": "a peninsula", "yamal": "a peninsula",
    "atlantis": "a mythical island", "buyan": "a fairy-tale island",
    "dominican republic": "a country on the island of Hispaniola; the island itself counts",
}
GLOW_WHY = {"солнце": "когда светит Солнце, уже не темно", "темнота": "она не светится"}
EN_GLOW_WHY = {"sun": "when the Sun shines it is no longer dark", "darkness": "it does not glow"}
BRAND_WHY = {
    "nike": "назван в честь богини Ники, а не реального человека", "найк": "назван в честь богини Ники, а не реального человека",
    "apple": "назван по яблоку", "эппл": "назван по яблоку",
    "puma": "назван по животному", "пума": "назван по животному",
    "lego": "от датского «leg godt», «играй хорошо»", "лего": "от датского «leg godt», «играй хорошо»",
    "amazon": "назван по реке", "амазон": "назван по реке",
    "samsung": "по-корейски «три звезды»", "самсунг": "по-корейски «три звезды»",
}
EN_BRAND_WHY = {
    "nike": "named after the goddess Nike, not a real person", "apple": "named after the fruit",
    "puma": "named after the animal", "lego": "from Danish \"leg godt\", \"play well\"", "amazon": "named after the river",
    "samsung": "Korean for \"three stars\"",
}
TOWER_WHY = {
    "эйфелева башня": "это башня без этажей, а не здание",
    "останкинская башня": "это телебашня, а не здание", "останкинская телебашня": "это телебашня, а не здание",
    "си эн тауэр": "это телебашня, а не здание", "токио скайтри": "это телебашня, а не здание",
    "кантонская башня": "это телебашня, а не здание", "берлинская телебашня": "это телебашня, а не здание",
    "москва сити": "это деловой квартал; засчитываются его башни (Федерация, ОКО, Меркурий, Нева Тауэрс)",
    "трамп тауэр": "башня Трампа в Нью-Йорке ниже 300 м; засчитывается чикагская",
}
EN_TOWER_WHY = {
    "eiffel tower": "a tower without floors, not a building", "ostankino tower": "a TV tower, not a building",
    "cn tower": "a TV tower, not a building", "tokyo skytree": "a TV tower, not a building",
    "canton tower": "a TV tower, not a building", "berlin tv tower": "a TV tower, not a building",
    "moscow city": "a business district; its towers count (Federation, OKO, Mercury, Neva Towers)",
    "trump tower": "Trump Tower in New York is under 300 m; the Chicago one counts",
}

rare = [
    prompt("d3r1", "Назовите тропический фрукт", "Растёт в тропиках", ["фрукт", "фрукты", "плод"], R1, 0.0005,
           list(FRUIT_WHY),
           {"c": "Чудо-ягода", "why": "белок миракулин в ней на время делает кислое сладким на вкус: после неё лимон кажется сладким"},
           hint="Засчитывать фрукты, которые растут в тропиках (список английской Википедии «Tropical fruit»), а также цитрусы. Фрукты умеренного климата и субтропиков (яблоко, груша, виноград, киви, хурма, гранат, инжир, фейхоа) не засчитывать.",
           why=FRUIT_WHY,
           en={"text": "Name a tropical fruit", "note": "It grows in the tropics",
               "hint": "Count fruits that grow in the tropics (the Wikipedia list \"Tropical fruit\"), and citrus fruits. Temperate and subtropical fruits (apple, pear, grapes, kiwi, persimmon, pomegranate, fig, feijoa) do not count.",
               "strip": "fruit, the, a", "reject": ", ".join(EN_FRUIT_WHY), "why": EN_FRUIT_WHY,
               "golden": "its protein miraculin makes sour food taste sweet for a while: after it a lemon tastes sweet"}),
    prompt("d3r2", "Назовите персонажа «Гарри Поттера» (книги или фильмы)", "Люди, звери, призраки", ["персонаж"], R2, 0.0005,
           list(HP_WHY),
           {"c": "Арабелла Фигг", "why": "соседка Дурслей, сквиб: по просьбе Дамблдора она годами присматривала за маленьким Гарри"},
           hint="Засчитывать персонажей семи книг и восьми фильмов о Гарри Поттере, включая животных, призраков и только упомянутых (основатели факультетов, Ньют Саламандер как автор учебника). Имена в обоих русских переводах (Снегг и Снейп, Долгопупс и Лонгботтом). Актёров, автора и героев других франшиз не засчитывать.",
           why=HP_WHY,
           en={"text": "Name a Harry Potter character (books or films)", "note": "People, creatures, ghosts",
               "hint": "Count characters of the seven Harry Potter books and eight films, including animals, ghosts and characters only mentioned (the house founders, Newt Scamander as a textbook author). Actors, the author and characters from other franchises do not count.",
               "strip": "character, the", "reject": ", ".join(EN_HP_WHY), "why": EN_HP_WHY,
               "golden": "the Dursleys' neighbour, a Squib whom Dumbledore asked to watch over young Harry for years"}),
    prompt("d3r3", "Назовите предмет мебели", "", ["мебель", "предмет"], R3, 0.0005,
           list(FURN_WHY),
           {"c": "Канапе", "why": "разновидность дивана, в честь которой назвали закуску: начинка сидит на хлебе, как люди на диване"},
           hint="Засчитывать любые предметы мебели: для сидения, лежания, хранения, столы, в том числе старинные (секретер, козетка) и встроенные (антресоль, кухонный гарнитур). Технику, светильники, ковры, двери и окна не засчитывать.",
           why=FURN_WHY,
           en={"text": "Name a piece of furniture",
               "hint": "Count any piece of furniture: for sitting, lying, storage, tables, including antique pieces (secretaire, causeuse) and fitted ones (fitted kitchen). Appliances, lights, rugs, doors and windows do not count.",
               "strip": "furniture, piece, the, a", "reject": ", ".join(EN_FURN_WHY), "why": EN_FURN_WHY,
               "golden": "a kind of sofa that gave its name to the snack: the topping sits on the bread the way people sit on a sofa"}),
    prompt("d3r4", "Назовите остров", "Остров или архипелаг", ["остров", "острова"], R4, 0.0005,
           list(ISLAND_WHY),
           {"c": "Остров Буве", "why": "самый удалённый остров в мире: до ближайшей суши, Антарктиды, около 1700 км"},
           hint="Засчитывать любые реальные острова и архипелаги, в том числе островные страны (Куба, Исландия, Япония) и острова в реках и озёрах (Валаам, Ольхон, Манхэттен). Материки (Австралия), полуострова (Крым, Камчатка) и выдуманные острова не засчитывать.",
           why=ISLAND_WHY,
           en={"text": "Name an island", "note": "An island or an archipelago",
               "hint": "Count any real island or archipelago, including island countries (Cuba, Iceland, Japan) and islands in rivers and lakes (Manhattan, Olkhon). Continents (Australia), peninsulas (Crimea, Kamchatka) and fictional islands do not count.",
               "strip": "island, islands, isle, the", "reject": ", ".join(EN_ISLAND_WHY), "why": EN_ISLAND_WHY,
               "golden": "the most remote island in the world: the nearest land, Antarctica, is about 1,700 km away"}),
    prompt("d3r5", "Назовите то, что светится в темноте", "", [], R5, 0.0005,
           list(GLOW_WHY),
           {"c": "Скорпион", "why": "его панцирь содержит флуоресцентные вещества и светится в ультрафиолете"},
           hint="Засчитывать всё, что видно светящимся в темноте: собственный свет (лампа, огонь, экран), люминесценцию (светлячки, фосфор, медузы, гнилушки, свечение в ультрафиолете) и то, что заметно светится отражённым светом (Луна, кошачьи глаза, светоотражатели).",
           why=GLOW_WHY,
           en={"text": "Name something that glows in the dark",
               "hint": "Count anything that is seen glowing in the dark: its own light (lamp, fire, screen), luminescence (fireflies, phosphorus, jellyfish, glowing under UV) and things that visibly shine with reflected light (the Moon, cat's eyes, reflectors).",
               "strip": "the, a", "reject": ", ".join(EN_GLOW_WHY), "why": EN_GLOW_WHY,
               "golden": "its exoskeleton contains fluorescent chemicals and glows under ultraviolet light"}),
    prompt("d3r6", "Назовите бренд, названный по имени или фамилии реального человека", "Основателя или кого-то ещё",
           ["бренд", "марка", "фирма", "компания"], R6, 0.0005,
           list(BRAND_WHY),
           {"c": "Ауди", "why": "фамилия основателя Августа Хорьха (Horch) по-немецки значит «слушай», а Audi: то же слово на латыни"},
           hint="Засчитывать бренды, названные по имени или фамилии реального человека (основателя, его родственника или знаменитости), в том числе через перевод, сокращение или сложение (Audi: Horch по-латыни; Adidas: Ади Даслер; Carlsberg: сын основателя Карл). Бренды в честь богов, вымышленных героев, животных и мест (Nike, Puma, Amazon) не засчитывать.",
           why=BRAND_WHY,
           en={"text": "Name a brand named after a real person's first name or surname", "note": "The founder or anyone else",
               "hint": "Count brands named after a real person's first name or surname (the founder, a relative or a famous person), including through translation, abbreviation or blends (Audi: Horch in Latin; Adidas: Adi Dassler). Brands named after gods, fictional characters, animals or places (Nike, Puma, Amazon) do not count.",
               "strip": "brand, company, the", "reject": ", ".join(EN_BRAND_WHY), "why": EN_BRAND_WHY,
               "golden": "the founder's surname, Horch, means \"listen\" in German, and Audi is the same word in Latin"}),
    prompt("d3r7", "Назовите здание выше 300 метров", "Небоскрёб с этажами, не телебашня", ["здание", "небоскреб"], R7, 0.0005,
           list(TOWER_WHY),
           {"c": "Крайслер-билдинг", "why": "первое сооружение в мире выше 1000 футов, то есть 305 метров (1930): шпиль тайно собрали внутри здания и подняли на крышу в последний момент"},
           hint="Засчитывать здания с этажами (небоскрёбы, офисы, гостиницы) архитектурной высотой больше 300 м по данным CTBUH (английская Википедия «List of tallest buildings»), включая шпиль, без антенн. Телебашни и смотровые башни (Эйфелева, Останкинская, Си-Эн Тауэр) и здания ниже 300 м не засчитывать.",
           why=TOWER_WHY,
           en={"text": "Name a building taller than 300 metres", "note": "A skyscraper with floors, not a TV tower",
               "hint": "Count buildings with floors (skyscrapers, offices, hotels) with an architectural height over 300 m by CTBUH (Wikipedia \"List of tallest buildings\"), spires included, antennas not. TV and observation towers (Eiffel Tower, Ostankino, CN Tower) and buildings under 300 m do not count.",
               "strip": "building, skyscraper, the", "reject": ", ".join(EN_TOWER_WHY), "why": EN_TOWER_WHY,
               "golden": "the first man-made structure taller than 1,000 feet, or 305 metres (1930): its spire was secretly assembled inside the building and raised at the last moment"}),
]

SOLO_WHY = {"цой": "солист группы «Кино»: назовите группу", "пугачева": "сольная певица, а не группа",
            "майкл джексон": "сольный исполнитель, а не группа", "фредди меркьюри": "солист группы Queen: назовите группу"}
EN_SOLO_WHY = {"tsoi": "the singer of Kino: name the band", "michael jackson": "a solo artist, not a band",
               "freddie mercury": "the singer of Queen: name the band", "pugacheva": "a solo singer, not a band"}

common = [
    prompt("d3c1", "Назовите музыкальную группу", "Любого жанра и страны", ["группа"], C1, 0.002, list(SOLO_WHY),
           hint="Засчитывать музыкальные коллективы любого жанра и страны, включая вокальные группы и ВИА. Сольных исполнителей не засчитывать.",
           why=SOLO_WHY,
           en={"text": "Name a band", "note": "Any genre, any country",
               "hint": "Count music groups of any genre and country, including vocal groups. Solo artists do not count.",
               "strip": "band, group, the", "reject": ", ".join(EN_SOLO_WHY), "why": EN_SOLO_WHY}),
    prompt("d3c2", "Назовите то, что едят на завтрак", "", [], C2, 0.002, ["кофе", "чай", "сок"],
           why={"кофе": "его пьют, а не едят", "чай": "его пьют, а не едят", "сок": "его пьют, а не едят"},
           en={"text": "Name something people eat for breakfast", "reject": "coffee, tea, juice",
               "why": {"coffee": "you drink it", "tea": "you drink it", "juice": "you drink it"}}),
    prompt("d3c3", "Назовите то, что бывает горячим", "", [], C3, 0.002, [],
           en={"text": "Name something that can be hot"}),
    prompt("d3c4", "Назовите то, за что ругали в детстве", "", [], C4, 0.002, [],
           en={"text": "Name something you got told off for as a child"}),
    prompt("d3c5", "Назовите писателя или писательницу", "Любой страны", ["писатель", "писательница"], C5, 0.002, [],
           hint="Засчитывать авторов художественной литературы любой страны и эпохи, включая поэтов и драматургов.",
           en={"text": "Name a writer", "note": "Any country", "strip": "writer, author, the",
               "hint": "Count authors of fiction of any country and era, including poets and playwrights."}),
    prompt("d3c6", "Назовите животное, которое можно увидеть в зоопарке", "", ["животное"], C6, 0.002, ["динозавр"],
           why={"динозавр": "вымер, в зоопарке его не увидеть"},
           en={"text": "Name an animal you can see at the zoo", "strip": "animal, the", "reject": "dinosaur",
               "why": {"dinosaur": "extinct, you will not see one at a zoo"}}),
    prompt("d3c7", "Назовите то, что хранят на балконе", "", ["балкон"], C7, 0.002, [],
           en={"text": "Name something people keep on the balcony", "strip": "balcony"}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 3, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day3.json (written by scripts/gen_day3.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
