"""Generate content/days/day6.json and content/en/day6_en.txt (game day 6, 2026-12-26) from content/drafts/day07_draft.md.

Usage (from the project folder):
    python scripts/gen_day6.py content/days/day6.json content/en/day6_en.txt
    python scripts/add_en.py content/days/day6.json content/en/day6_en.txt
    python scripts/verify_day.py content/days/day6.json

Prompts: docs/PLAN_DAYS_3_12.md § "Day 6" (draft day07 with the CATEGORIES § 7 swaps: R1 country -> river of the world,
C1 «перед сном» out, C7 «аптечка» -> «известный роман»). Modelled on scripts/gen_day2.py.

Order in the file (mixed, no two prompts of one category next to each other, CATEGORIES § 7 p. 1):
  «Самый редкий»: d6r1 ЕДА (соус), d6r2 МИР (река мира), d6r3 ТО ЧТО (из стекла), d6r4 КУЛЬТУРА (поэт),
                  d6r5 РОССИЯ (автомобиль), d6r6 СЛОВО (язык мира), d6r7 ТРИВИА (город Олимпиады).
  «Самый частый»: d6c1 БЫТ (морозилка), d6c2 КУЛЬТУРА (герой сказки), d6c3 ТО ЧТО (громкое), d6c4 ОПЫТ (вопрос
                  родственников), d6c5 КУЛЬТУРА (роман), d6c6 СПОРТ (дворовая игра), d6c7 ЕДА (перекус в дорогу).

Decisions taken here (draft § «Что решить Амалю», no answer yet, my reading):
- river: the plan wording stays; the note says the river must not flow through Russia at all, so Днепр, Амур, Урал,
  Иртыш, Западная Двина are rejected with a reason;
- Olympics: only Summer and Winter Games that already took place (Milan and Cortina 2026 included); future hosts
  (Brisbane 2032) and Youth Games do not count;
- languages: living, dead and constructed (эсперанто) count; fictional ones from books and films (клингонский,
  эльфийский) and programming languages do not;
- cars: «Руссо-Балт» counts as «российский»; trucks and buses count, tractors and tanks do not.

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


# ---------------- d6r1 sauce (ЕДА) ----------------
# Golden: en.wikipedia.org/wiki/Worcestershire_sauce § History (read 2026-12-21): "According to company lore, when the
# recipe was first mixed, the resulting product was so strong that it was considered inedible and the barrel was
# abandoned in the basement. Looking to make space in the storage area some 18 months later, the chemists decided to try
# it and discovered that the long-fermented sauce had mellowed and become palatable."
R1 = """
Кетчуп | | 0.2 | Ketchup | catsup
Майонез | майонезный | 0.15 | Mayonnaise | mayo
Соевый | соевый соус, соя | 0.1 | Soy sauce | soy, soya sauce
Сырный | сырный соус | 0.06 | Cheese sauce | cheese
Песто | | 0.04 | Pesto |
Барбекю | соус барбекю, bbq | 0.04 | Barbecue sauce | bbq, barbecue
Чесночный | чесночный соус | 0.04 | Garlic sauce | garlic
Тартар | тартарский | 0.03 | Tartare sauce | tartar sauce, tartare
Горчица | горчичный | 0.03 | Mustard |
Аджика | | 0.02 | Adjika | ajika
Ткемали | | 0.02 | Tkemali |
Терияки | | 0.02 | Teriyaki |
Бешамель | | 0.015 | Béchamel | bechamel, white sauce
Табаско | | 0.015 | Tabasco |
Томатный | томатный соус | 0.012 | Tomato sauce | tomato
Сальса | | 0.01 | Salsa |
Цезарь | соус цезарь | 0.01 | Caesar dressing | caesar
Чили | соус чили, острый соус | 0.01 | Chili sauce | chilli sauce, hot sauce
Кисло-сладкий | кисло сладкий соус | 0.01 | Sweet and sour sauce | sweet and sour
Гуакамоле | | 0.008 | Guacamole |
Хрен | хреновина, хренодер | 0.008 | Horseradish sauce | horseradish
Болоньезе | болонский | 0.008 | Bolognese | bolognese sauce, ragu
Сливочный | сливочный соус | 0.008 | Cream sauce | creamy sauce
Грибной | грибной соус | 0.006 | Mushroom sauce |
Шрирача | срирача | 0.005 | Sriracha |
Сацебели | | 0.004 | Satsebeli |
Карбонара | | 0.004 | Carbonara |
Тысяча островов | | 0.004 | Thousand Island |
Голландский | голландез | 0.004 | Hollandaise |
Медово-горчичный | медово горчичный соус | 0.004 | Honey mustard |
Подливка | подлива, грейви | 0.004 | Gravy |
Вустерширский | вустерский, ворчестер, ворчестерширский | 0.003 | Worcestershire sauce | worcester sauce, worcestershire
Устричный | | 0.003 | Oyster sauce |
Наршараб | гранатовый соус | 0.003 | Narsharab | pomegranate sauce
Тахини | тахина, кунжутный соус | 0.003 | Tahini |
Дзадзики | цацики, тзатзики | 0.003 | Tzatziki |
Клюквенный | клюквенный соус | 0.003 | Cranberry sauce |
Унаги | | 0.003 | Unagi sauce | eel sauce
Брусничный | брусничный соус | 0.002 | Lingonberry sauce |
Ранч | | 0.002 | Ranch |
Беарнский | беарнез | 0.002 | Béarnaise | bearnaise
Рыбный | рыбный соус, фиш соус | 0.002 | Fish sauce |
Шоколадный | шоколадный соус | 0.002 | Chocolate sauce |
Карамельный | карамельный соус | 0.002 | Caramel sauce |
Кетчунез | | 0.002 | Ketchup-mayo | ketchunaise
Айоли | | 0.0015 | Aioli |
Сациви | | 0.0015 | Satsivi |
Чимичурри | | 0.0015 | Chimichurri |
Ремулад | | 0.001 | Rémoulade | remoulade
Хойсин | | 0.001 | Hoisin |
Понзу | | 0.001 | Ponzu |
Демиглас | | 0.001 | Demi-glace | demi glace
Велюте | | 0.001 | Velouté | veloute
Моле | | 0.0008 | Mole |
Хариса | харисса | 0.0008 | Harissa |
Ромеско | | 0.0005 | Romesco |
Камберленд | | 0.0004 | Cumberland sauce |
Гарум | | 0.0003 | Garum |
"""

# ---------------- d6r2 river of the world (МИР) ----------------
# Golden: en.wikipedia.org/wiki/Congo_River (read 2026-12-21): "It is the only major river to cross the equator twice."
R2 = """
Нил | голубой нил, белый нил | 0.2 | Nile | blue nile, white nile
Амазонка | | 0.15 | Amazon |
Миссисипи | миссиссипи, миссисиппи | 0.08 | Mississippi |
Дунай | | 0.07 | Danube |
Темза | | 0.05 | Thames |
Сена | | 0.04 | Seine |
Рейн | | 0.03 | Rhine |
Янцзы | янцзыцзян, чанцзян | 0.03 | Yangtze | chang jiang
Ганг | ганга | 0.025 | Ganges | ganga
Хуанхэ | желтая река | 0.015 | Yellow River | huang he
Тигр | | 0.012 | Tigris |
Евфрат | | 0.01 | Euphrates |
Миссури | | 0.008 | Missouri |
Замбези | | 0.006 | Zambezi |
Иордан | | 0.006 | Jordan |
Тибр | | 0.006 | Tiber |
Висла | | 0.006 | Vistula | wisla
Эльба | лаба | 0.006 | Elbe |
Инд | | 0.005 | Indus |
Колорадо | | 0.005 | Colorado |
Меконг | | 0.005 | Mekong |
Днестр | | 0.005 | Dniester | dnister
Конго | заир | 0.004 | Congo | zaire
Нигер | | 0.004 | Niger |
Лимпопо | | 0.004 | Limpopo |
Влтава | | 0.004 | Vltava | moldau
Луара | | 0.004 | Loire |
Рона | | 0.003 | Rhône | rhone
По | | 0.003 | Po |
Рио-Гранде | | 0.003 | Rio Grande |
Гудзон | хадсон | 0.003 | Hudson |
Ориноко | | 0.003 | Orinoco |
Сырдарья | сыр дарья | 0.003 | Syr Darya |
Амударья | аму дарья | 0.003 | Amu Darya |
Ниагара | | 0.003 | Niagara |
Брахмапутра | | 0.002 | Brahmaputra |
Парана | | 0.002 | Paraná | parana
Одер | одра | 0.002 | Oder | odra
Шпрее | | 0.002 | Spree |
Арно | | 0.002 | Arno |
Тахо | тежу | 0.0015 | Tagus | tajo, tejo
Гвадалквивир | | 0.0015 | Guadalquivir |
Майн | | 0.0015 | Main |
Ла-Плата | рио де ла плата | 0.0015 | Río de la Plata | rio de la plata, la plata
Юкон | | 0.0015 | Yukon |
Святого Лаврентия | река святого лаврентия, св лаврентия | 0.0015 | Saint Lawrence | st lawrence
Кура | | 0.0015 | Kura |
Южный Буг | буг | 0.0015 | Southern Bug |
Припять | | 0.0015 | Pripyat | prypiat
Эбро | | 0.0012 | Ebro |
Гаронна | | 0.0012 | Garonne |
Огайо | | 0.0012 | Ohio |
Мозель | | 0.001 | Moselle | mosel
Прут | | 0.001 | Prut |
Западный Буг | | 0.0008 | Western Bug |
Тиса | | 0.0008 | Tisza | tisa
Иравади | | 0.0008 | Irrawaddy |
Оранжевая | | 0.0008 | Orange River |
Дору | дуэро | 0.0008 | Douro | duero
Сава | | 0.0006 | Sava |
Рио-Негро | | 0.0006 | Rio Negro |
Маккензи | | 0.0006 | Mackenzie |
Потомак | | 0.0006 | Potomac |
Аракс | | 0.0006 | Aras | araks
Сенегал | | 0.0005 | Senegal River |
Или | | 0.0005 | Ili |
Маас | мёз | 0.0005 | Meuse | maas
Шельда | | 0.0004 | Scheldt |
Сунгари | сунхуацзян | 0.0004 | Songhua | sungari
Окаванго | | 0.0004 | Okavango |
Шаннон | | 0.0004 | Shannon |
Мадейра | | 0.0004 | Madeira |
Сан-Франсиску | | 0.0003 | São Francisco | sao francisco
"""

# ---------------- d6r3 made of glass (ТО ЧТО) ----------------
# Golden: en.wikipedia.org/wiki/Glass_harmonica (read 2026-12-21): "It was invented in 1761 by Benjamin Franklin."
R3 = """
Стакан | стаканы | 0.2 | Glass | drinking glass, tumbler
Окно | окна, оконное стекло | 0.12 | Window | windows
Бутылка | бутылки | 0.1 | Bottle |
Зеркало | | 0.06 | Mirror |
Очки | | 0.05 | Glasses | spectacles, eyeglasses
Ваза | | 0.04 | Vase |
Банка | стеклянная банка | 0.04 | Jar | glass jar
Бокал | фужер, бокалы | 0.04 | Wine glass | goblet
Лампочка | лампа | 0.03 | Light bulb | bulb
Ёлочные игрушки | елочные игрушки, елочный шар, елочные шары | 0.03 | Christmas ornaments | baubles, christmas baubles
Посуда | стеклянная посуда | 0.02 | Glassware | dishes
Рюмка | стопка | 0.015 | Shot glass | shot
Линза | линзы | 0.015 | Lens | lenses
Витраж | | 0.01 | Stained glass |
Экран | дисплей, монитор, экран телефона | 0.01 | Screen | display, phone screen
Аквариум | | 0.008 | Aquarium | fish tank
Бусы | | 0.008 | Beads |
Тарелка | | 0.008 | Plate |
Графин | | 0.006 | Decanter | carafe
Колба | | 0.006 | Flask |
Пробирка | | 0.006 | Test tube |
Люстра | | 0.006 | Chandelier |
Чашка | | 0.005 | Cup |
Дверь | стеклянная дверь | 0.005 | Glass door | door
Хрусталь | хрустальная посуда | 0.005 | Crystal | crystal glassware
Кувшин | | 0.004 | Jug | pitcher
Термометр | градусник | 0.004 | Thermometer |
Статуэтка | фигурка | 0.004 | Figurine | statuette
Лобовое стекло | | 0.004 | Windscreen | windshield
Бисер | | 0.004 | Seed beads |
Стекловата | стекловолокно | 0.004 | Glass wool | fibreglass, fiberglass
Журнальный стол | стеклянный стол | 0.004 | Glass table | coffee table
Снежный шар | шар со снегом | 0.004 | Snow globe |
Флакон | флакон духов, пузырек | 0.003 | Perfume bottle | phial, vial
Кружка | | 0.003 | Mug |
Пепельница | | 0.003 | Ashtray |
Песочные часы | | 0.003 | Hourglass | sand timer
Объектив | | 0.003 | Camera lens | objective lens
Фары | фара | 0.003 | Headlights | headlight
Теплица | оранжерея | 0.003 | Greenhouse |
Хрустальная туфелька | туфелька золушки | 0.003 | Glass slipper | cinderella's slipper
Призма | | 0.002 | Prism |
Подсвечник | | 0.002 | Candlestick | candle holder
Стеклянные шарики | шарики, марблс | 0.002 | Marbles |
Чайник | стеклянный чайник | 0.002 | Teapot | glass teapot
Стеклянный глаз | глазной протез | 0.0015 | Glass eye |
Оптоволокно | оптическое волокно | 0.0015 | Optical fibre | fiber optics, optical fiber
Мозаика | | 0.0015 | Mosaic |
Шприц | | 0.001 | Syringe |
Кальян | | 0.001 | Hookah | shisha
Стеклоблоки | стеклоблок | 0.001 | Glass blocks | glass brick
Колокольчик | | 0.001 | Bell |
Солнечная панель | солнечные батареи | 0.001 | Solar panel |
Муранское стекло | венецианское стекло | 0.001 | Murano glass | venetian glass
Креманка | | 0.001 | Sundae glass | dessert glass
Пуговица | пуговицы | 0.0008 | Button |
Смальта | | 0.0005 | Smalti | smalt
Стеклянная гармоника | стеклянная гармонь, армоника | 0.0003 | Glass harmonica | armonica, glass armonica
"""

# ---------------- d6r4 poet (КУЛЬТУРА) ----------------
# Golden: ru.wikipedia.org/wiki/Хлебников,_Велимир, lead (read 2026-12-21): «реформатор поэтического языка,
# экспериментатор в области словотворчества и зауми, «председатель земного шара»».
R4 = """
Пушкин | александр пушкин, а с пушкин | 0.25 | Pushkin | alexander pushkin
Лермонтов | михаил лермонтов | 0.1 | Lermontov | mikhail lermontov
Есенин | сергей есенин | 0.1 | Yesenin | esenin, sergei yesenin
Маяковский | владимир маяковский | 0.06 | Mayakovsky | vladimir mayakovsky
Ахматова | анна ахматова | 0.05 | Akhmatova | anna akhmatova
Цветаева | марина цветаева | 0.04 | Tsvetaeva | marina tsvetaeva
Блок | александр блок | 0.03 | Blok | alexander blok
Бродский | иосиф бродский | 0.03 | Brodsky | joseph brodsky
Тютчев | федор тютчев | 0.02 | Tyutchev | fyodor tyutchev
Некрасов | николай некрасов | 0.02 | Nekrasov | nikolai nekrasov
Фет | афанасий фет | 0.015 | Fet | afanasy fet
Пастернак | борис пастернак | 0.015 | Pasternak | boris pasternak
Мандельштам | осип мандельштам | 0.01 | Mandelstam | osip mandelstam
Высоцкий | владимир высоцкий | 0.01 | Vysotsky | vladimir vysotsky
Гумилёв | гумилев, николай гумилев | 0.008 | Gumilyov | gumilev, nikolai gumilev
Шекспир | уильям шекспир | 0.008 | Shakespeare | william shakespeare
Байрон | джордж байрон, лорд байрон | 0.008 | Byron | lord byron
Омар Хайям | хайям | 0.008 | Omar Khayyam | khayyam
Агния Барто | барто | 0.008 | Agniya Barto | barto
Гомер | | 0.006 | Homer |
Гёте | гете | 0.006 | Goethe |
Чуковский | корней чуковский | 0.006 | Chukovsky | korney chukovsky
Маршак | самуил маршак | 0.006 | Marshak | samuil marshak
Евтушенко | евгений евтушенко | 0.006 | Yevtushenko | evtushenko
Данте | данте алигьери | 0.005 | Dante | dante alighieri
Крылов | иван крылов | 0.005 | Krylov | ivan krylov
Михалков | сергей михалков | 0.004 | Mikhalkov | sergey mikhalkov
Вознесенский | андрей вознесенский | 0.004 | Voznesensky |
Ахмадулина | белла ахмадулина | 0.004 | Akhmadulina | bella akhmadulina
Роберт Рождественский | рождественский | 0.004 | Robert Rozhdestvensky | rozhdestvensky
Окуджава | булат окуджава | 0.004 | Okudzhava | okudzhava, bulat okudzhava
Твардовский | | 0.004 | Tvardovsky |
Жуковский | василий жуковский | 0.004 | Zhukovsky | vasily zhukovsky
Державин | | 0.004 | Derzhavin |
Ломоносов | | 0.003 | Lomonosov |
Бунин | иван бунин | 0.003 | Bunin | ivan bunin
Эдгар По | эдгар аллан по | 0.003 | Edgar Allan Poe | poe, edgar poe
Северянин | игорь северянин | 0.002 | Severyanin | igor severyanin
Бальмонт | | 0.002 | Balmont |
Брюсов | | 0.002 | Bryusov |
Заболоцкий | | 0.002 | Zabolotsky |
Хармс | даниил хармс | 0.002 | Kharms | daniil kharms
Бёрнс | бернс, роберт бернс | 0.002 | Burns | robert burns
Асадов | эдуард асадов | 0.002 | Asadov |
Константин Симонов | симонов | 0.002 | Konstantin Simonov | simonov
Грибоедов | | 0.002 | Griboyedov |
Хлебников | велимир хлебников | 0.0015 | Khlebnikov | velimir khlebnikov
Петрарка | | 0.0015 | Petrarch | petrarca
Киплинг | редьярд киплинг | 0.0015 | Kipling | rudyard kipling
Басё | басе, мацуо басе | 0.0015 | Basho | matsuo basho
Гейне | генрих гейне | 0.001 | Heine | heinrich heine
Шиллер | | 0.001 | Schiller |
Бодлер | шарль бодлер | 0.001 | Baudelaire |
Рембо | артюр рембо | 0.001 | Rimbaud |
Лорка | гарсиа лорка, федерико гарсиа лорка | 0.001 | Lorca | garcia lorca
Неруда | пабло неруда | 0.001 | Neruda | pablo neruda
Уитмен | уолт уитмен | 0.001 | Whitman | walt whitman
Шевченко | тарас шевченко | 0.001 | Shevchenko | taras shevchenko
Расул Гамзатов | гамзатов | 0.001 | Rasul Gamzatov | gamzatov
Друнина | юлия друнина | 0.001 | Drunina |
Берггольц | ольга берггольц | 0.001 | Berggolts | olga bergholz
Алексей Константинович Толстой | а к толстой, алексей толстой поэт | 0.001 | Aleksey Konstantinovich Tolstoy | a k tolstoy
Вера Полозкова | полозкова | 0.001 | Vera Polozkova | polozkova
Рильке | райнер мария рильке | 0.0008 | Rilke | rainer maria rilke
Верлен | | 0.0008 | Verlaine |
Тагор | рабиндранат тагор | 0.0008 | Tagore | rabindranath tagore
Шота Руставели | руставели | 0.0008 | Shota Rustaveli | rustaveli
Баратынский | боратынский | 0.0008 | Baratynsky |
Кольцов | алексей кольцов | 0.0008 | Koltsov |
Вергилий | | 0.0007 | Virgil | vergil
Тукай | габдулла тукай | 0.0007 | Tukay | gabdulla tukay
Мицкевич | адам мицкевич | 0.0007 | Mickiewicz | adam mickiewicz
Леся Украинка | | 0.0007 | Lesya Ukrainka |
Эмили Дикинсон | дикинсон | 0.0007 | Emily Dickinson | dickinson
Овидий | | 0.0005 | Ovid |
Сапфо | сафо | 0.0005 | Sappho |
Руми | джалаладдин руми | 0.0005 | Rumi |
Низами | низами гянджеви | 0.0005 | Nizami | nizami ganjavi
Муса Джалиль | джалиль | 0.0005 | Musa Jalil | jalil
Т. С. Элиот | элиот, томас стернз элиот | 0.0005 | T. S. Eliot | eliot, ts eliot
"""

# ---------------- d6r5 Soviet or Russian car (РОССИЯ) ----------------
# Golden: ru.wikipedia.org/wiki/Руссо-Балт § «Участие в автоспорте и автопробегах» (read 2026-12-21): «В 1912 году на
# автомобиле «Руссо-Балт» А. П. Нагель вместе с штурманом В. А. Михайловым первыми пришли к финишу, но заняли 9 место
# в абсолютном зачёте ралли Монте-Карло»; start «из Санкт-Петербурга до Монако в декабре 1911 – январе 1912 года».
# Riga, 1909: en.wikipedia.org/wiki/Russo-Balt ("Between 1909 and 1915 some 625 cars were built at ... RBVZ").
R5 = """
Жигули | жигуль, ваз классика | 0.18 | Zhiguli |
Волга | газ 21, газ 24, газ 3110 | 0.12 | Volga | gaz-21, gaz-24
Лада | ваз, автоваз | 0.1 | Lada | vaz, avtovaz
Москвич | азлк | 0.08 | Moskvich | azlk
Нива | лада нива, ваз 2121, лада 4х4 | 0.07 | Niva | lada niva, lada 4x4
Запорожец | заз, запор, ушастый, горбатый | 0.05 | Zaporozhets | zaz
УАЗ | уазик, уаз 469, козлик | 0.05 | UAZ | uaz-469
КамАЗ | | 0.03 | KamAZ |
Буханка | уаз 452, таблетка | 0.025 | Bukhanka (UAZ-452) | uaz-452, loaf
Победа | газ м20 | 0.02 | Pobeda (GAZ-M20) | gaz-m20
Чайка | газ 13, газ 14 | 0.015 | Chaika | chayka, gaz-13, gaz-14
Газель | | 0.015 | GAZelle | gazel
ГАЗ | горьковский автозавод | 0.015 | GAZ |
ЗИЛ | зил 130, зил 111 | 0.015 | ZIL | zil-130
Копейка | ваз 2101 | 0.015 | Kopeyka (VAZ-2101) | vaz-2101
Девятка | ваз 2109 | 0.012 | Devyatka (VAZ-2109) | vaz-2109
Гранта | лада гранта | 0.012 | Lada Granta | granta
Ока | ваз 1111 | 0.012 | Oka | vaz-1111
Семёрка | семерка, ваз 2107 | 0.01 | Semyorka (VAZ-2107) | vaz-2107
Веста | лада веста | 0.01 | Lada Vesta | vesta
Приора | лада приора | 0.01 | Lada Priora | priora
Аурус | аурус сенат, кортеж | 0.01 | Aurus | aurus senat
Шестёрка | шестерка, ваз 2106 | 0.008 | Shestyorka (VAZ-2106) | vaz-2106
Калина | лада калина | 0.008 | Lada Kalina | kalina
Восьмёрка | восьмерка, ваз 2108, зубило | 0.006 | Vosmyorka (VAZ-2108) | vaz-2108
Десятка | ваз 2110 | 0.005 | Desyatka (VAZ-2110) | vaz-2110
Таврия | заз таврия | 0.005 | Tavria | zaz tavria
ЗИС | зис 101, зис 110, зис 5 | 0.004 | ZIS | zis-101
Урал | урал 4320 | 0.004 | Ural (truck) | ural truck
Патриот | уаз патриот | 0.004 | UAZ Patriot | patriot
ИЖ | иж комби, иж 2125, иж 412 | 0.004 | Izh | izh kombi
Пятёрка | пятерка, ваз 2105 | 0.003 | Pyatyorka (VAZ-2105) | vaz-2105
Ларгус | лада ларгус | 0.003 | Lada Largus | largus
Шевроле Нива | нива шевроле, нива тревел, лада нива тревел | 0.003 | Chevrolet Niva | niva travel
МАЗ | | 0.003 | MAZ |
БелАЗ | | 0.003 | BelAZ |
ПАЗ | пазик | 0.003 | PAZ |
Москвич-412 | москвич 412 | 0.003 | Moskvich-412 |
Четвёрка | четверка, ваз 2104 | 0.002 | Chetvyorka (VAZ-2104) | vaz-2104
Лада Икс-Рей | лада xray, иксрей, икс рей | 0.002 | Lada XRAY | xray
Хантер | уаз хантер | 0.002 | UAZ Hunter | hunter
ГАЗ-69 | газ 69, газик | 0.002 | GAZ-69 |
Соболь | газ соболь | 0.002 | GAZ Sobol | sobol
КрАЗ | | 0.0015 | KrAZ |
ЛиАЗ | | 0.0015 | LiAZ |
ЛАЗ | | 0.001 | LAZ |
Москвич-2141 | алеко, москвич 2141 | 0.001 | Moskvich-2141 | aleko
ГАЗ-66 | газ 66, шишига | 0.001 | GAZ-66 | shishiga
Тигр | газ тигр | 0.001 | GAZ Tigr | tigr
ЛуАЗ | луаз 969, волынь | 0.001 | LuAZ | luaz-969
Ё-мобиль | ёмобиль, е мобиль | 0.001 | Yo-mobile | yo-mobil, yo mobile
Маруся | marussia, маруссия | 0.0008 | Marussia | marussia motors
Эволют | evolute | 0.0005 | Evolute |
Руссо-Балт | руссобалт | 0.0005 | Russo-Balt | russo balt
"""

# ---------------- d6r6 language of the world (СЛОВО) ----------------
# Golden: en.wikipedia.org/wiki/Basque_language (read 2026-12-21): "Basque is Europe's only known language isolate (with
# no relation to any other known languages) and the only surviving language of Paleo-European origin."
R6 = """
Испанский | испанский язык | 0.17 | Spanish | castilian
Французский | | 0.14 | French |
Немецкий | | 0.13 | German |
Китайский | мандарин, путунхуа, мандаринский | 0.1 | Chinese | mandarin, putonghua
Итальянский | | 0.07 | Italian |
Японский | | 0.05 | Japanese |
Арабский | | 0.03 | Arabic |
Украинский | мова | 0.03 | Ukrainian |
Португальский | | 0.02 | Portuguese |
Корейский | | 0.02 | Korean |
Турецкий | | 0.015 | Turkish |
Татарский | | 0.015 | Tatar |
Белорусский | | 0.01 | Belarusian | belarusian language
Польский | | 0.01 | Polish |
Латынь | латинский | 0.01 | Latin |
Хинди | | 0.008 | Hindi |
Греческий | новогреческий | 0.008 | Greek | modern greek
Иврит | | 0.006 | Hebrew |
Казахский | | 0.006 | Kazakh |
Финский | | 0.005 | Finnish |
Чешский | | 0.005 | Czech |
Грузинский | | 0.005 | Georgian |
Армянский | | 0.005 | Armenian |
Узбекский | | 0.004 | Uzbek |
Шведский | | 0.004 | Swedish |
Нидерландский | голландский | 0.004 | Dutch |
Эсперанто | | 0.004 | Esperanto |
Венгерский | | 0.003 | Hungarian |
Норвежский | | 0.003 | Norwegian |
Сербский | | 0.003 | Serbian |
Болгарский | | 0.003 | Bulgarian |
Персидский | фарси | 0.003 | Persian | farsi
Суахили | | 0.003 | Swahili | kiswahili
Датский | | 0.002 | Danish |
Румынский | молдавский | 0.002 | Romanian | moldovan
Эстонский | | 0.002 | Estonian |
Латышский | | 0.002 | Latvian |
Литовский | | 0.002 | Lithuanian |
Азербайджанский | | 0.002 | Azerbaijani |
Санскрит | | 0.002 | Sanskrit |
Древнегреческий | | 0.002 | Ancient Greek |
Вьетнамский | | 0.002 | Vietnamese |
Тайский | | 0.002 | Thai |
Монгольский | | 0.002 | Mongolian |
Якутский | | 0.0015 | Yakut | sakha
Башкирский | | 0.0015 | Bashkir |
Чувашский | | 0.0015 | Chuvash |
Чеченский | | 0.0015 | Chechen |
Идиш | | 0.0015 | Yiddish |
Ирландский | | 0.0015 | Irish | irish gaelic
Исландский | | 0.0015 | Icelandic |
Каталанский | | 0.0015 | Catalan |
Индонезийский | | 0.0015 | Indonesian |
Хорватский | | 0.001 | Croatian |
Таджикский | | 0.001 | Tajik |
Киргизский | кыргызский | 0.001 | Kyrgyz |
Баскский | эускара | 0.001 | Basque | euskara
Малайский | | 0.001 | Malay |
Урду | | 0.001 | Urdu |
Бенгальский | бенгали | 0.001 | Bengali | bangla
Старославянский | церковнославянский | 0.001 | Old Church Slavonic | church slavonic
Словацкий | | 0.0008 | Slovak |
Туркменский | | 0.0008 | Turkmen |
Тагальский | филиппинский | 0.0008 | Tagalog | filipino
Древнеегипетский | египетский | 0.0008 | Ancient Egyptian | egyptian
Албанский | | 0.0007 | Albanian |
Словенский | | 0.0007 | Slovene | slovenian
Африкаанс | | 0.0007 | Afrikaans |
Арамейский | | 0.0007 | Aramaic |
Цыганский | романи | 0.0007 | Romani |
Македонский | | 0.0005 | Macedonian |
Валлийский | уэльский | 0.0005 | Welsh |
Пушту | пашто | 0.0005 | Pashto |
Амхарский | | 0.0005 | Amharic |
Кечуа | | 0.0005 | Quechua |
Маори | | 0.0005 | Maori | te reo maori
Жестовый язык | язык жестов, русский жестовый язык | 0.0005 | Sign language | russian sign language
Шотландский гэльский | гэльский | 0.0004 | Scottish Gaelic | gaelic
Навахо | | 0.0004 | Navajo |
"""

# ---------------- d6r7 Olympic host city (ТРИВИА) ----------------
# Closed list: en.wikipedia.org/wiki/List_of_Olympic_Games_host_cities (draft day07 R6: 23 summer + 22 winter cities,
# Beijing in both); the 45 Summer/Winter host cities to 2026 below are my own list (unverified against the table,
# Milan and Cortina 2026 counted as two cities).
# Golden: en.wikipedia.org/wiki/Athletics_at_the_1904_Summer_Olympics_–_Men's_marathon (read 2026-12-21): Hicks
# "received several doses of strychnine" "mixed with brandy and egg white"; Lorz "hitched a ride back to the stadium in a car".
R7 = """
Москва | | 0.18 | Moscow |
Сочи | | 0.17 | Sochi |
Лондон | | 0.08 | London |
Пекин | бэйцзин | 0.07 | Beijing | peking
Токио | | 0.05 | Tokyo |
Афины | | 0.05 | Athens |
Париж | | 0.05 | Paris |
Рио-де-Жанейро | рио | 0.03 | Rio de Janeiro | rio
Сидней | | 0.025 | Sydney |
Барселона | | 0.02 | Barcelona |
Лос-Анджелес | лос анжелес | 0.02 | Los Angeles |
Ванкувер | | 0.015 | Vancouver |
Атланта | | 0.012 | Atlanta |
Сеул | | 0.012 | Seoul |
Пхёнчхан | пхенчхан, пхеньчхан | 0.01 | Pyeongchang | pyeong chang
Солт-Лейк-Сити | | 0.008 | Salt Lake City |
Турин | торино | 0.008 | Turin | torino
Рим | | 0.008 | Rome |
Мюнхен | | 0.008 | Munich |
Монреаль | | 0.006 | Montreal |
Нагано | | 0.006 | Nagano |
Берлин | | 0.006 | Berlin |
Милан | милано | 0.006 | Milan | milano
Лейк-Плэсид | лейк плесид | 0.005 | Lake Placid |
Калгари | | 0.005 | Calgary |
Сараево | | 0.005 | Sarajevo |
Мехико | | 0.005 | Mexico City |
Лиллехаммер | | 0.004 | Lillehammer |
Инсбрук | | 0.004 | Innsbruck |
Хельсинки | | 0.004 | Helsinki |
Альбервиль | | 0.003 | Albertville |
Саппоро | | 0.003 | Sapporo |
Гренобль | | 0.003 | Grenoble |
Мельбурн | | 0.003 | Melbourne |
Стокгольм | | 0.003 | Stockholm |
Амстердам | | 0.003 | Amsterdam |
Осло | | 0.003 | Oslo |
Шамони | шамони мон блан | 0.002 | Chamonix |
Санкт-Мориц | сент мориц | 0.002 | St. Moritz | saint moritz, sankt moritz
Антверпен | | 0.0015 | Antwerp |
Сент-Луис | | 0.0015 | St. Louis | saint louis
Кортина-д'Ампеццо | кортина, кортина д ампеццо | 0.0015 | Cortina d'Ampezzo | cortina
Гармиш-Партенкирхен | гармиш | 0.001 | Garmisch-Partenkirchen | garmisch
Скво-Вэлли | сквау вэлли, палисейдс тахо | 0.0008 | Squaw Valley | palisades tahoe
"""

# ---------------- common ----------------
C1 = """
Пельмени | пельмень | 0.3 | Pelmeni | dumplings
Мясо | | 0.15 | Meat |
Мороженое | пломбир | 0.1 | Ice cream |
Лёд | лед, кубики льда | 0.07 | Ice | ice cubes
Овощи | замороженные овощи, овощная смесь | 0.05 | Frozen vegetables | vegetables, veg
Ягоды | замороженные ягоды, клубника | 0.04 | Berries | frozen berries
Рыба | | 0.04 | Fish |
Курица | куриное мясо | 0.03 | Chicken |
Фарш | | 0.03 | Mince | minced meat, ground meat
Вареники | | 0.02 | Vareniki | pierogi
Котлеты | | 0.02 | Cutlets | burgers, patties
Грибы | | 0.015 | Mushrooms |
Сало | | 0.01 | Salo | pork fat, lard
Масло | сливочное масло | 0.01 | Butter |
Хлеб | | 0.01 | Bread |
Водка | | 0.01 | Vodka |
Зелень | укроп, петрушка | 0.01 | Herbs | dill, parsley
Блины | блинчики | 0.008 | Pancakes | blini
Креветки | | 0.008 | Prawns | shrimp
Пицца | | 0.008 | Pizza | frozen pizza
Фрукты | | 0.006 | Fruit |
Тесто | слоеное тесто | 0.006 | Pastry | dough
Наггетсы | | 0.005 | Nuggets | chicken nuggets
Сосиски | | 0.005 | Sausages |
Пирожки | | 0.004 | Pies | pirozhki
Голубцы | | 0.004 | Cabbage rolls | golubtsy
Хинкали | | 0.004 | Khinkali |
Манты | | 0.004 | Manti |
Бульон | | 0.004 | Stock | broth
Хладоэлемент | аккумулятор холода | 0.004 | Ice pack | cold pack
Грудное молоко | | 0.004 | Breast milk |
Кукуруза | | 0.003 | Sweetcorn | corn
Сыр | | 0.003 | Cheese |
Кофе | | 0.003 | Coffee |
Торт | | 0.003 | Cake |
Фаршированные перцы | перцы | 0.003 | Stuffed peppers | peppers
Джинсы | | 0.002 | Jeans |
Батарейки | | 0.002 | Batteries |
Кальмары | | 0.002 | Squid |
Шпинат | | 0.002 | Spinach |
"""

C2 = """
Колобок | | 0.2 | Kolobok |
Баба-Яга | баба яга | 0.15 | Baba Yaga |
Иван-дурак | иванушка дурачок, иванушка, иван царевич | 0.1 | Ivan the Fool | ivan tsarevich, ivanushka
Золушка | | 0.08 | Cinderella |
Кощей Бессмертный | кощей | 0.07 | Koschei the Deathless | koschei, kashchey
Красная Шапочка | | 0.06 | Little Red Riding Hood | red riding hood
Емеля | | 0.04 | Yemelya | emelya
Василиса Премудрая | василиса прекрасная, василиса | 0.04 | Vasilisa the Wise | vasilisa the beautiful, vasilisa
Буратино | | 0.03 | Buratino |
Змей Горыныч | | 0.03 | Zmey Gorynych | dragon gorynych
Снегурочка | | 0.02 | Snegurochka | snow maiden
Морозко | дед мороз | 0.02 | Morozko | father frost, ded moroz
Белоснежка | | 0.02 | Snow White |
Дюймовочка | | 0.02 | Thumbelina |
Алёнушка | аленушка, сестрица аленушка | 0.015 | Alyonushka |
Царевна-лягушка | царевна лягушка, лягушка | 0.015 | The Frog Princess | frog princess
Кот в сапогах | | 0.015 | Puss in Boots |
Пиноккио | | 0.01 | Pinocchio |
Мальчик-с-пальчик | мальчик с пальчик | 0.01 | Tom Thumb | hop o my thumb
Русалочка | | 0.01 | The Little Mermaid | little mermaid
Снежная королева | | 0.01 | The Snow Queen | snow queen
Герда | | 0.008 | Gerda |
Кай | | 0.005 | Kai | kay
Спящая красавица | | 0.008 | Sleeping Beauty |
Чиполлино | | 0.008 | Cipollino |
Незнайка | | 0.008 | Neznaika | dunno
Винни-Пух | винни пух | 0.008 | Winnie-the-Pooh | winnie the pooh, pooh
Карлсон | | 0.008 | Karlsson-on-the-Roof | karlsson, carlson
Айболит | доктор айболит | 0.008 | Doctor Aybolit | aibolit
Старик Хоттабыч | хоттабыч | 0.006 | Old Khottabych | hottabych
Курочка Ряба | | 0.006 | Ryaba the Hen | ryaba
Серый волк | волк | 0.006 | Grey Wolf | wolf, big bad wolf
Лиса | лиса патрикеевна, лисичка сестричка | 0.006 | Fox | the fox
Жар-птица | жар птица | 0.005 | Firebird |
Конёк-Горбунок | конек горбунок | 0.005 | Humpbacked Horse | the little humpbacked horse
Царь Салтан | салтан | 0.005 | Tsar Saltan |
Золотая рыбка | | 0.005 | Golden Fish | golden fish, goldfish
Аладдин | | 0.005 | Aladdin |
Шрек | | 0.005 | Shrek |
Алиса | алиса в стране чудес | 0.005 | Alice |
Питер Пэн | | 0.005 | Peter Pan |
Гензель и Гретель | гензель, гретель | 0.004 | Hansel and Gretel | hansel, gretel
Рапунцель | | 0.004 | Rapunzel |
Гадкий утёнок | гадкий утенок | 0.004 | The Ugly Duckling | ugly duckling
Мойдодыр | | 0.004 | Moidodyr |
Бармалей | | 0.004 | Barmaley |
Муха-Цокотуха | муха цокотуха | 0.004 | Fly-Tsokotukha | the buzzing fly
Царевна Несмеяна | несмеяна | 0.003 | Princess Nesmeyana | nesmeyana
Щелкунчик | | 0.003 | The Nutcracker | nutcracker
Синяя Борода | | 0.003 | Bluebeard |
Балда | | 0.003 | Balda |
Илья Муромец | | 0.003 | Ilya Muromets |
Финист Ясный Сокол | финист | 0.002 | Finist the Falcon | finist
Сивка-Бурка | сивка бурка | 0.002 | Sivka-Burka |
Али-Баба | али баба | 0.002 | Ali Baba |
Хозяйка Медной горы | | 0.002 | The Mistress of the Copper Mountain | mistress of the copper mountain
Оле Лукойе | | 0.002 | Ole Lukøje | ole lukoje, the sandman
"""

C3 = """
Музыка | | 0.2 | Music |
Гром | | 0.1 | Thunder |
Крик | | 0.08 | Scream | shout, shouting
Смех | | 0.06 | Laughter | laugh
Голос | | 0.05 | Voice |
Соседи | сосед | 0.05 | Neighbours | neighbors, neighbour
Будильник | | 0.04 | Alarm clock | alarm
Сирена | | 0.04 | Siren |
Салют | фейерверк | 0.04 | Fireworks | firework
Взрыв | | 0.03 | Explosion | blast
Дети | ребенок | 0.03 | Children | kids, child
Концерт | | 0.03 | Concert | gig
Плач | плач ребенка | 0.02 | Crying | a baby crying
Самолёт | самолет | 0.02 | Plane | aeroplane, airplane
Храп | | 0.02 | Snoring | snore
Дрель | перфоратор, ремонт | 0.02 | Drill | renovation work
Поезд | | 0.015 | Train |
Мотоцикл | | 0.015 | Motorbike | motorcycle
Звонок | телефонный звонок | 0.015 | Ringing phone | phone ringing, ringtone
Колонки | динамик | 0.01 | Speakers | speaker
Гудок | клаксон | 0.01 | Horn | car horn
Аплодисменты | | 0.01 | Applause |
Скандал | ссора | 0.01 | Row | argument, quarrel
Выстрел | | 0.01 | Gunshot | shot
Собака | лай | 0.01 | Dog | barking
Вечеринка | | 0.01 | Party |
Болельщики | стадион | 0.01 | Fans | stadium, crowd
Пылесос | | 0.008 | Vacuum cleaner | hoover
Барабан | барабаны | 0.008 | Drum | drums
Колокол | | 0.006 | Bell |
Мотор | двигатель | 0.006 | Engine | motor
Петух | | 0.005 | Rooster | cockerel
Чих | чихание | 0.005 | Sneeze | sneezing
Хлопок | | 0.005 | Bang | clap
Громкое дело | дело | 0.005 | High-profile case | case
Заголовок | громкий заголовок | 0.005 | Headline |
Имя | громкое имя | 0.004 | Big name | name
Заявление | громкое заявление | 0.004 | Statement | bold statement
Свадьба | | 0.004 | Wedding |
Труба | | 0.004 | Trumpet |
Рок | рок музыка | 0.004 | Rock | rock music
Победа | громкая победа | 0.003 | Victory | resounding victory
"""

C4 = """
Когда свадьба? | когда замуж, когда женишься, когда замуж выйдешь, когда жениться будешь, когда свадьба | 0.3 | When's the wedding? | when are you getting married, when will you get married
Когда дети? | когда внуки, когда детей заведешь, когда дети | 0.15 | When are you having kids? | when are the grandchildren coming, when will you have kids
Как учёба? | как учеба, как в школе, как в университете | 0.08 | How's school? | how are your studies, how is uni
Как работа? | как на работе, как дела на работе | 0.07 | How's work? | how is work
Сколько зарабатываешь? | какая зарплата, сколько получаешь | 0.06 | How much do you earn? | what's your salary
Почему ничего не ешь? | почему так мало ешь, почему не ешь, ешь давай | 0.05 | Why aren't you eating? | why are you eating so little
Есть ли парень? | у тебя есть девушка, у тебя есть парень, кто нибудь есть, девушка есть | 0.05 | Are you seeing anyone? | do you have a girlfriend, do you have a boyfriend
Как дела? | | 0.04 | How are you? | how are things
Положить ещё? | положить еще, будешь еще, добавки | 0.03 | Want some more? | more food, seconds
Как здоровье? | | 0.03 | How's your health? | how are you feeling
Ты поправился? | поправился, потолстел, поправилась | 0.025 | Have you put on weight? | gained weight
Ты похудел? | похудел, похудела, что такой худой | 0.02 | Have you lost weight? | you're so thin
Куда поступать будешь? | куда поступаешь, куда пойдешь учиться | 0.02 | Where are you going to study? | which university
Что нового? | | 0.02 | What's new? |
Какие оценки? | как оценки | 0.015 | What are your grades like? | how are your grades
Когда второго? | когда второй ребенок | 0.015 | When are you having a second? | second child
Почему не звонишь? | почему не звонишь | 0.015 | Why don't you call? | why don't you ever call
Кем работаешь? | где работаешь, чем занимаешься | 0.015 | What do you do? | where do you work
Почему не пьёшь? | почему не пьешь, ты за рулем | 0.01 | Why aren't you drinking? | are you driving
Когда квартиру купишь? | когда ипотека, когда своя квартира | 0.01 | When are you buying a flat? | when are you buying a house
Кем хочешь стать? | | 0.01 | What do you want to be? |
За что пьём? | кто скажет тост | 0.01 | What are we drinking to? | who's making a toast
Где будешь встречать Новый год? | где новый год | 0.01 | Where are you spending New Year? |
Когда приедешь ещё? | когда приедешь еще, когда в гости | 0.008 | When will you visit again? | when are you coming again
Когда машину купишь? | | 0.008 | When are you buying a car? |
Когда за ум возьмёшься? | когда за ум возьмешься | 0.008 | When will you get your act together? |
За кого голосовал? | политика | 0.008 | Who did you vote for? | politics
Сколько платишь за квартиру? | сколько стоит аренда | 0.006 | How much is your rent? |
Как родители? | | 0.006 | How are your parents? |
Когда в отпуск? | | 0.005 | When's your holiday? |
Ты меня уважаешь? | | 0.005 | Do you respect me? |
Помнишь, каким маленьким был? | помнишь каким ты был маленьким | 0.004 | Remember when you were little? |
Почему без шапки? | | 0.003 | Why no hat? |
Кто тебя так подстриг? | | 0.003 | Who cut your hair like that? |
"""

C5 = """
Война и мир | | 0.25 | War and Peace |
Преступление и наказание | | 0.12 | Crime and Punishment |
Мастер и Маргарита | | 0.1 | The Master and Margarita |
Анна Каренина | | 0.06 | Anna Karenina |
Евгений Онегин | | 0.05 | Eugene Onegin |
Отцы и дети | | 0.03 | Fathers and Sons |
Идиот | | 0.03 | The Idiot |
Герой нашего времени | | 0.03 | A Hero of Our Time |
1984 | тысяча девятьсот восемьдесят четвертый | 0.03 | Nineteen Eighty-Four |
Гарри Поттер | | 0.02 | Harry Potter |
Унесённые ветром | унесенные ветром | 0.02 | Gone with the Wind |
Гордость и предубеждение | | 0.02 | Pride and Prejudice |
Мёртвые души | мертвые души | 0.02 | Dead Souls |
Три мушкетёра | три мушкетера | 0.02 | The Three Musketeers |
Граф Монте-Кристо | | 0.015 | The Count of Monte Cristo |
Братья Карамазовы | | 0.015 | The Brothers Karamazov |
Тихий Дон | | 0.015 | And Quiet Flows the Don | quiet flows the don
Мартин Иден | | 0.012 | Martin Eden |
Сто лет одиночества | | 0.012 | One Hundred Years of Solitude |
Обломов | | 0.01 | Oblomov |
Доктор Живаго | | 0.01 | Doctor Zhivago |
Великий Гэтсби | | 0.01 | The Great Gatsby |
Над пропастью во ржи | | 0.01 | The Catcher in the Rye |
Капитанская дочка | | 0.01 | The Captain's Daughter |
Двенадцать стульев | 12 стульев | 0.01 | The Twelve Chairs |
Властелин колец | | 0.01 | The Lord of the Rings |
Портрет Дориана Грея | | 0.008 | The Picture of Dorian Gray |
Джейн Эйр | | 0.008 | Jane Eyre |
Отверженные | | 0.008 | Les Misérables | les miserables
Собор Парижской Богоматери | | 0.008 | The Hunchback of Notre-Dame | notre-dame de paris
Убить пересмешника | | 0.008 | To Kill a Mockingbird |
Шантарам | | 0.008 | Shantaram |
Три товарища | | 0.008 | Three Comrades |
Атлант расправил плечи | | 0.006 | Atlas Shrugged |
Дон Кихот | | 0.006 | Don Quixote |
Робинзон Крузо | | 0.006 | Robinson Crusoe |
Белая гвардия | | 0.005 | The White Guard |
Двадцать лет спустя | | 0.002 | Twenty Years After |
Моби Дик | | 0.005 | Moby-Dick | moby dick
Улисс | | 0.004 | Ulysses |
Бесы | | 0.004 | Demons | the possessed
Что делать? | | 0.004 | What Is to Be Done? |
Дракула | | 0.004 | Dracula |
Франкенштейн | | 0.004 | Frankenstein |
Финансист | | 0.003 | The Financier |
Зулейха открывает глаза | | 0.003 | Zuleikha |
Лолита | | 0.004 | Lolita |
Парфюмер | | 0.004 | Perfume |
Маленькие женщины | | 0.002 | Little Women |
"""

C6 = """
Прятки | | 0.25 | Hide and seek | hide-and-seek
Догонялки | салки, пятнашки, квач, ляпки | 0.15 | Tag | tig
Казаки-разбойники | казаки разбойники | 0.08 | Cossacks and robbers | cops and robbers
Классики | | 0.08 | Hopscotch |
Футбол | | 0.07 | Football | soccer
Вышибалы | выжигалы, вышибала | 0.06 | Dodgeball |
Резиночки | резинка | 0.04 | Elastics | french skipping, chinese jump rope
Жмурки | | 0.03 | Blind man's buff | blind man's bluff
Море волнуется | море волнуется раз | 0.03 | Statues | sea is rough
Съедобное-несъедобное | съедобное несъедобное | 0.03 | Edible-inedible |
Колдунчики | | 0.02 | Freeze tag | stuck in the mud
Цепи кованые | цепи | 0.02 | Red rover | chain game
Войнушка | в войну | 0.02 | War games | playing war
Ножички | земля | 0.015 | Knife game | mumblety-peg, territory
Испорченный телефон | | 0.015 | Chinese whispers | broken telephone, telephone
Светофор | цвета | 0.015 | Colours | colors, traffic lights
Штандер | штандр | 0.015 | Shtander | stander
Квадрат | | 0.015 | Four square | squares
Скакалка | прыгалки | 0.015 | Skipping rope | jump rope
Дочки-матери | дочки матери | 0.015 | Playing house | house
Горячая картошка | картошка | 0.01 | Hot potato |
Царь горы | | 0.01 | King of the hill |
Фантики | вкладыши | 0.01 | Wrapper game | sweet wrappers, gum inserts
Лапта | | 0.01 | Lapta |
Городки | | 0.01 | Gorodki | townlets
Пионербол | | 0.01 | Pioneerball |
Бадминтон | | 0.01 | Badminton |
Секретики | | 0.01 | Secret stashes | secrets
Ручеёк | ручеек | 0.01 | Stream | brooklet
Тише едешь, дальше будешь | тише едешь | 0.01 | Red light, green light | grandmother's footsteps
Бояре | бояре а мы к вам пришли | 0.01 | Boyars |
Снежки | | 0.01 | Snowball fight | snowballs
Хоккей | | 0.01 | Hockey |
Али-баба | али баба | 0.008 | Ali Baba game |
Хали-хало | | 0.008 | Hali-halo |
Волейбол | | 0.008 | Volleyball |
Камень, ножницы, бумага | камень ножницы бумага, цу е фа | 0.005 | Rock paper scissors | paper scissors stone
Колечко | колечко колечко выйди на крылечко | 0.005 | Ring game | button button
Крокодил | | 0.005 | Charades | crocodile
Двенадцать палочек | 12 палочек | 0.005 | Twelve sticks |
Магазин | | 0.005 | Playing shop | shop
Чижик | | 0.004 | Tip-cat |
Пристенок | чика | 0.004 | Pitch and toss | penny up the wall
Лянга | | 0.004 | Lyanga | hacky sack
"""

C7 = """
Бутерброды | бутерброд, сэндвич, сэндвичи | 0.25 | Sandwiches | sandwich
Яблоко | яблоки | 0.08 | Apple | apples
Печенье | | 0.07 | Biscuits | cookies, biscuit
Варёные яйца | вареные яйца, яйца, яйцо | 0.06 | Boiled eggs | eggs, hard-boiled eggs
Шоколадка | шоколад | 0.06 | Chocolate bar | chocolate
Орехи | | 0.05 | Nuts |
Курица | жареная курица, курица гриль, куриные ножки | 0.05 | Chicken | roast chicken, chicken legs
Банан | бананы | 0.04 | Banana | bananas
Пирожки | пирожок | 0.04 | Pies | pirozhki
Чипсы | | 0.03 | Crisps | chips
Доширак | лапша быстрого приготовления, бичпакет, роллтон | 0.03 | Instant noodles | pot noodle, doshirak
Батончик | протеиновый батончик, сникерс, злаковый батончик | 0.03 | Snack bar | protein bar, cereal bar, snickers
Колбаса | | 0.02 | Sausage | salami
Огурцы | огурец | 0.02 | Cucumbers | cucumber
Сухарики | сухари | 0.02 | Croutons | rusks
Фрукты | | 0.02 | Fruit |
Помидоры | помидор | 0.015 | Tomatoes | tomato
Сыр | | 0.015 | Cheese |
Семечки | | 0.015 | Sunflower seeds | seeds
Конфеты | | 0.015 | Sweets | candy
Булочка | булка | 0.015 | Bun | roll
Мандарины | мандарин | 0.015 | Tangerines | satsumas, clementines
Котлеты | | 0.01 | Cutlets | patties
Вафли | | 0.01 | Wafers |
Сухофрукты | | 0.01 | Dried fruit |
Шаурма | шаверма | 0.01 | Shawarma | kebab, doner
Картошка | варёная картошка, картошка в мундире | 0.008 | Boiled potatoes | potatoes
Сало | | 0.008 | Salo | lard
Сушки | баранки | 0.008 | Sushki | bagels
Йогурт | | 0.008 | Yoghurt | yogurt
Крекеры | | 0.008 | Crackers |
Пряники | | 0.006 | Gingerbread | pryaniki
Кекс | маффин | 0.006 | Muffin | cupcake
Хот-дог | | 0.005 | Hot dog |
Хлебцы | | 0.005 | Crispbread | rice cakes
Морковка | морковь | 0.005 | Carrot | carrots
Пицца | | 0.005 | Pizza |
Лаваш | | 0.004 | Lavash | flatbread
Виноград | | 0.003 | Grapes |
Груша | | 0.003 | Pear |
"""

RIVER_WHY = {
    "волга": "река России", "обь": "река России", "енисей": "река России", "лена": "река России",
    "дон": "река России", "нева": "река России", "кама": "река России", "ока": "река России",
    "кубань": "река России", "печора": "река России", "северная двина": "река России",
    "амур": "течёт по границе России и Китая", "уссури": "течёт по границе России и Китая",
    "аргунь": "течёт по границе России и Китая",
    "днепр": "начинается в России, в Смоленской области", "десна": "начинается в России, в Смоленской области",
    "западная двина": "начинается в России, в Тверской области", "даугава": "начинается в России, в Тверской области",
    "северский донец": "начинается в России, в Белгородской области",
    "урал": "течёт по России и Казахстану", "иртыш": "течёт по Китаю, Казахстану и России",
    "ишим": "течёт по Казахстану и России", "тобол": "течёт по Казахстану и России",
    "селенга": "течёт по Монголии и России", "нарва": "течёт по границе России и Эстонии",
    "неман": "течёт по границе России и Литвы", "терек": "течёт по Грузии и России",
    "байкал": "это озеро", "виктория": "это озеро и водопад", "ла манш": "это пролив",
    "стикс": "это мифическая река", "рио де жанейро": "это город, а не река",
}
EN_RIVER_WHY = {
    "volga": "a river of Russia", "ob": "a river of Russia", "yenisei": "a river of Russia", "lena": "a river of Russia",
    "don": "a river of Russia", "neva": "a river of Russia", "kama": "a river of Russia",
    "amur": "it runs along the border of Russia and China", "ussuri": "it runs along the border of Russia and China",
    "dnieper": "it rises in Russia, in Smolensk Oblast", "dnipro": "it rises in Russia, in Smolensk Oblast",
    "western dvina": "it rises in Russia, in Tver Oblast", "daugava": "it rises in Russia, in Tver Oblast",
    "seversky donets": "it rises in Russia, in Belgorod Oblast",
    "ural": "it flows through Russia and Kazakhstan", "irtysh": "it flows through China, Kazakhstan and Russia",
    "selenga": "it flows through Mongolia and Russia", "narva": "it runs along the border of Russia and Estonia",
    "neman": "it runs along the border of Russia and Lithuania", "terek": "it flows through Georgia and Russia",
    "baikal": "it is a lake", "victoria": "it is a lake and a waterfall", "english channel": "it is a strait",
    "styx": "it is a mythical river", "rio de janeiro": "it is a city, not a river",
}
LANG_WHY = {
    "русский": "русский исключён условием", "английский": "английский исключён условием",
    "американский": "в США говорят по-английски", "мексиканский": "в Мексике говорят по-испански",
    "аргентинский": "в Аргентине говорят по-испански", "бразильский": "в Бразилии говорят по-португальски",
    "австрийский": "в Австрии говорят по-немецки", "швейцарский": "такого языка нет: в Швейцарии говорят по-немецки, по-французски, по-итальянски и по-романшски",
    "бельгийский": "такого языка нет: в Бельгии говорят по-нидерландски, по-французски и по-немецки",
    "канадский": "в Канаде говорят по-английски и по-французски", "австралийский": "в Австралии говорят по-английски",
    "индийский": "такого языка нет: назовите хинди, бенгальский, тамильский или другой язык Индии",
    "африканский": "такого языка нет: назовите суахили, африкаанс, зулу или другой язык Африки",
    "клингонский": "вымышленный язык из фильма", "эльфийский": "вымышленный язык из книги",
    "квенья": "вымышленный язык из книги", "синдарин": "вымышленный язык из книги",
    "питон": "это язык программирования", "python": "это язык программирования",
    "джава": "это язык программирования", "java": "это язык программирования",
    "азбука морзе": "это код, а не язык", "язык тела": "это не язык в лингвистическом смысле",
}
EN_LANG_WHY = {
    "russian": "Russian is excluded by the prompt", "english": "English is excluded by the prompt",
    "american": "Americans speak English", "mexican": "Mexicans speak Spanish", "brazilian": "Brazilians speak Portuguese",
    "austrian": "Austrians speak German", "swiss": "there is no Swiss language: German, French, Italian and Romansh are spoken there",
    "belgian": "there is no Belgian language: Dutch, French and German are spoken there",
    "canadian": "Canadians speak English and French", "australian": "Australians speak English",
    "indian": "there is no Indian language: name Hindi, Bengali, Tamil or another language of India",
    "african": "there is no African language: name Swahili, Afrikaans, Zulu or another language of Africa",
    "klingon": "a fictional language from a film", "elvish": "a fictional language from a book",
    "quenya": "a fictional language from a book", "sindarin": "a fictional language from a book",
    "javascript": "a programming language", "morse code": "a code, not a language",
    "body language": "not a language in the linguistic sense",
}
POET_WHY = {
    "толстой": "уточните: поэт Алексей Константинович Толстой; Лев Толстой известен прозой",
    "лев толстой": "известен прозой, а не стихами", "достоевский": "известен прозой, а не стихами",
    "чехов": "известен прозой и пьесами, а не стихами", "булгаков": "известен прозой и пьесами, а не стихами",
    "шолохов": "известен прозой, а не стихами", "цой": "автор песен; засчитываются поэты",
}
EN_POET_WHY = {
    "tolstoy": "which one? The poet is Aleksey Konstantinovich Tolstoy; Leo Tolstoy is known for prose",
    "leo tolstoy": "known for prose, not verse", "dostoevsky": "known for prose, not verse",
    "chekhov": "known for prose and plays, not verse", "bulgakov": "known for prose and plays, not verse",
}
SAUCE_WHY = {"соль": "это приправа, а не соус", "перец": "это пряность, а не соус", "специи": "это пряности, а не соус",
             "масло": "это жир, а не соус; засчитывается сливочный соус", "хайнц": "это марка; назовите сам соус",
             "махеев": "это марка; назовите сам соус"}
EN_SAUCE_WHY = {"salt": "a seasoning, not a sauce", "pepper": "a spice, not a sauce", "spices": "spices, not a sauce",
                "oil": "a fat, not a sauce; cream sauce counts", "heinz": "a brand; name the sauce itself"}
GLASS_WHY = {"стекло": "назовите вещь из стекла", "песок": "из песка делают стекло, а не наоборот",
             "алмаз": "это углерод, а не стекло", "пластик": "это другой материал"}
EN_GLASS_WHY = {"sand": "glass is made from sand, not the other way round", "diamond": "it is carbon, not glass",
                "plastic": "a different material"}
CAR_WHY = {"луноход": "это планетоход, а не автомобиль", "беларус": "это трактор", "кировец": "это трактор",
           "т 34": "это танк", "иномарка": "назовите советскую или российскую марку или модель",
           "мотоцикл": "это мотоцикл, а не автомобиль"}
EN_CAR_WHY = {"lunokhod": "a lunar rover, not a car", "belarus tractor": "a tractor", "t-34": "a tank",
              "motorcycle": "a motorcycle, not a car"}
OLY_WHY = {
    "брисбен": "Игры 2032 года ещё впереди", "ницца": "Игры 2030 года во Французских Альпах ещё впереди",
    "сингапур": "там прошли только юношеские Олимпийские игры", "нанкин": "там прошли только юношеские Олимпийские игры",
    "казань": "там прошла Универсиада, а не Олимпиада", "минск": "там прошли Европейские игры, а не Олимпиада",
    "таллин": "там прошла только парусная регата Игр 1980 года; город-хозяин Москва",
    "пхеньян": "Игры 2018 года прошли в Пхёнчхане, в Южной Корее",
    "нью йорк": "Олимпиады там не было", "мадрид": "Олимпиады там не было", "стамбул": "Олимпиады там не было",
}
EN_OLY_WHY = {
    "brisbane": "the 2032 Games are still ahead", "nice": "the 2030 Games in the French Alps are still ahead",
    "singapore": "only the Youth Olympic Games were held there", "nanjing": "only the Youth Olympic Games were held there",
    "kazan": "it hosted the Universiade, not the Olympics", "minsk": "it hosted the European Games, not the Olympics",
    "tallinn": "only the sailing of the 1980 Games was held there; the host city was Moscow",
    "pyongyang": "the 2018 Games were held in Pyeongchang, South Korea",
    "new york": "it has never hosted the Olympics", "madrid": "it has never hosted the Olympics",
    "istanbul": "it has never hosted the Olympics",
}
TALE_WHY = {"супермен": "это супергерой комиксов, а не герой сказки", "человек паук": "это супергерой комиксов, а не герой сказки"}
EN_TALE_WHY = {"superman": "a comic-book superhero, not a fairy-tale character",
               "spider-man": "a comic-book superhero, not a fairy-tale character"}
NOVEL_WHY = {"муму": "это рассказ", "шинель": "это повесть", "ревизор": "это пьеса", "горе от ума": "это пьеса",
             "гамлет": "это пьеса", "ромео и джульетта": "это пьеса", "маленький принц": "это повесть-сказка",
             "собачье сердце": "это повесть"}
EN_NOVEL_WHY = {"mumu": "a short story", "the overcoat": "a novella", "the government inspector": "a play",
                "woe from wit": "a play", "hamlet": "a play", "romeo and juliet": "a play",
                "the little prince": "a novella", "heart of a dog": "a novella"}
DRINK_WHY = {"вода": "это питьё, а не перекус", "чай": "это питьё, а не перекус", "кофе": "это питьё, а не перекус"}
EN_DRINK_WHY = {"water": "a drink, not a snack", "tea": "a drink, not a snack", "coffee": "a drink, not a snack"}

rare = [
    # https://en.wikipedia.org/wiki/Worcestershire_sauce § History
    prompt("d6r1", "Назовите соус", "", ["соус"], R1, 0.0005,
           list(SAUCE_WHY),
           {"c": "Вустерширский", "why": "по преданию фирмы Lea & Perrins, первую бочку сочли несъедобной и забыли в подвале, а через 18 месяцев попробовали снова: соус перебродил и стал вкусным"},
           hint="Засчитывать соусы, заправки и подливы любой кухни, в том числе густые (горчица, хрен, аджика, гуакамоле) и сладкие (шоколадный, карамельный). Марки (Heinz, «Махеев») и приправы без жидкой основы (соль, перец) не засчитывать.",
           why=SAUCE_WHY,
           en={"text": "Name a sauce",
               "hint": "Count sauces, dressings and gravies of any cuisine, including thick ones (mustard, horseradish, adjika, guacamole) and sweet ones (chocolate, caramel). Brands (Heinz) and dry seasonings (salt, pepper) do not count.",
               "strip": "sauce, the", "reject": ", ".join(EN_SAUCE_WHY), "why": EN_SAUCE_WHY,
               "golden": "Lea & Perrins lore says the first barrel was thought inedible and left in the basement; tasted again 18 months later, the fermented sauce had mellowed and become palatable"}),
    # https://en.wikipedia.org/wiki/Congo_River
    prompt("d6r2", "Назовите реку мира (кроме рек России)", "Река не должна течь по России даже частично",
           ["река", "реки"], R2, 0.0005,
           list(RIVER_WHY),
           {"c": "Конго", "why": "единственная крупная река, которая пересекает экватор дважды"},
           hint="Засчитывать реки, которые не текут по России ни на каком участке, включая пограничные. Реки, которые начинаются, текут или кончаются в России или по её границе (Днепр, Амур, Урал, Иртыш, Западная Двина, Нарва), не засчитывать. Озёра, проливы и мифические реки не засчитывать.",
           why=RIVER_WHY,
           en={"text": "Name a river of the world (not in Russia)", "note": "The river must not flow through Russia at all",
               "hint": "Count rivers that do not flow through Russia anywhere, border stretches included. Rivers that rise, flow or end in Russia or on its border (Dnieper, Amur, Ural, Irtysh, Western Dvina, Narva) do not count. Lakes, straits and mythical rivers do not count.",
               "strip": "river, the", "reject": ", ".join(EN_RIVER_WHY), "why": EN_RIVER_WHY,
               "golden": "the only major river that crosses the equator twice"}),
    # https://en.wikipedia.org/wiki/Glass_harmonica
    prompt("d6r3", "Назовите то, что делают из стекла", "Вещь целиком или в основном из стекла", [], R3, 0.0005,
           list(GLASS_WHY),
           {"c": "Стеклянная гармоника", "why": "музыкальный инструмент из вращающихся стеклянных чаш; его в 1761 году изобрёл Бенджамин Франклин"},
           hint="Засчитывать вещи, которые делают целиком или в основном из стекла или хрусталя: посуду, окна, зеркала, линзы, лампочки, украшения, лабораторную посуду, экраны, стекловолокно. Само слово «стекло» и вещи из других материалов не засчитывать.",
           why=GLASS_WHY,
           en={"text": "Name something made of glass", "note": "Wholly or mostly glass",
               "hint": "Count things made wholly or mostly of glass or crystal: dishes, windows, mirrors, lenses, light bulbs, ornaments, lab glassware, screens, glass fibre. The word glass itself and things of other materials do not count.",
               "strip": "the, a", "reject": ", ".join(EN_GLASS_WHY), "why": EN_GLASS_WHY,
               "golden": "a musical instrument of spinning glass bowls, invented by Benjamin Franklin in 1761"}),
    # https://ru.wikipedia.org/wiki/Хлебников,_Велимир
    prompt("d6r4", "Назовите поэта или поэтессу", "Любой страны и эпохи", ["поэт", "поэтесса"], R4, 0.0005,
           list(POET_WHY),
           {"c": "Хлебников", "why": "называл себя «Председателем земного шара»"},
           hint="Засчитывать всех, кто известен стихами: поэтов любой страны и эпохи, баснописцев (Крылов), детских поэтов (Барто, Маршак), бардов, чьи тексты издают как стихи (Высоцкий, Окуджава). Писателей, известных только прозой или пьесами (Достоевский, Чехов), не засчитывать.",
           why=POET_WHY,
           en={"text": "Name a poet", "note": "Any country, any era",
               "hint": "Count anyone known for verse: poets of any country and era, fabulists (Krylov), children's poets (Barto, Marshak), singer-songwriters whose lyrics are published as poetry (Vysotsky, Okudzhava). Writers known only for prose or plays (Dostoevsky, Chekhov) do not count.",
               "strip": "poet, the", "reject": ", ".join(EN_POET_WHY), "why": EN_POET_WHY,
               "golden": "he called himself the \"Chairman of the Globe\""}),
    # https://ru.wikipedia.org/wiki/Руссо-Балт
    prompt("d6r5", "Назовите советский или российский автомобиль (марку или модель)", "Легковые, грузовые и автобусы",
           ["автомобиль", "машина", "марка", "модель"], R5, 0.0005,
           list(CAR_WHY),
           {"c": "Руссо-Балт", "why": "в 1912 году экипаж Нагеля на «Руссо-Балте» доехал из Санкт-Петербурга до Монако на ралли Монте-Карло и пришёл к финишу первым, хотя по очкам занял лишь 9-е место"},
           hint="Засчитывать марки и модели автомобилей, сделанных в Российской империи, СССР (включая заводы в других республиках: «Запорожец», МАЗ, ЛАЗ) и России: легковые, грузовые, автобусы, народные названия моделей («Копейка», «Буханка»). Иномарки, тракторы, танки, мотоциклы и луноходы не засчитывать.",
           why=CAR_WHY,
           en={"text": "Name a Soviet or Russian car (make or model)", "note": "Cars, trucks and buses",
               "hint": "Count makes and models of motor vehicles built in the Russian Empire, the USSR (including plants in other republics: Zaporozhets, MAZ, LAZ) and Russia: cars, trucks, buses and popular nicknames of models (Kopeyka, Bukhanka). Foreign makes, tractors, tanks, motorcycles and lunar rovers do not count.",
               "strip": "car, make, model, the", "reject": ", ".join(EN_CAR_WHY), "why": EN_CAR_WHY,
               "golden": "in 1912 Nagel's crew drove a Russo-Balt from St Petersburg to Monaco in the Monte Carlo Rally and was the first to reach the finish, although it placed only 9th on points"}),
    # https://en.wikipedia.org/wiki/Basque_language
    prompt("d6r6", "Назовите язык мира (кроме русского и английского)", "Живой, мёртвый или искусственный",
           ["язык"], R6, 0.0005,
           list(LANG_WHY),
           {"c": "Баскский", "why": "единственный известный в Европе язык-изолят: он не родственен ни одному другому языку"},
           hint="Засчитывать языки людей: живые, мёртвые (латынь, санскрит), международные искусственные (эсперанто), жестовые. Русский и английский исключены условием. Названия по стране, где своего языка нет (американский, бразильский, швейцарский), вымышленные языки из книг и фильмов (клингонский, эльфийский) и языки программирования не засчитывать.",
           why=LANG_WHY,
           en={"text": "Name a language (other than Russian and English)", "note": "Living, dead or constructed",
               "hint": "Count human languages: living, dead (Latin, Sanskrit), constructed international ones (Esperanto) and sign languages. Russian and English are excluded by the prompt. Names after a country without its own language (American, Brazilian, Swiss), fictional languages from books and films (Klingon, Elvish) and programming languages do not count.",
               "strip": "language, the", "reject": ", ".join(EN_LANG_WHY), "why": EN_LANG_WHY,
               "golden": "Europe's only known language isolate: it is unrelated to any other language"}),
    # https://en.wikipedia.org/wiki/Athletics_at_the_1904_Summer_Olympics_–_Men's_marathon
    prompt("d6r7", "Назовите город, где проходили Олимпийские игры (летние или зимние)", "Игры, которые уже прошли",
           ["город", "олимпиада"], R7, 0.0005,
           list(OLY_WHY),
           {"c": "Сент-Луис", "why": "на марафоне 1904 года победителю Томасу Хиксу прямо на трассе давали стрихнин с бренди, а первым финишировал Фред Лорц, проехавший часть пути на машине"},
           hint="Засчитывать города, где прошли летние или зимние Олимпийские игры с 1896 по 2026 год, включая Милан и Кортину-д'Ампеццо (2026). Будущих хозяев (Брисбен 2032), города юношеских Игр (Сингапур, Нанкин), Универсиад и Европейских игр не засчитывать.",
           why=OLY_WHY,
           en={"text": "Name a city that has hosted the Olympic Games (Summer or Winter)", "note": "Games already held",
               "hint": "Count cities that hosted the Summer or Winter Olympic Games from 1896 to 2026, Milan and Cortina d'Ampezzo (2026) included. Future hosts (Brisbane 2032), Youth Olympic hosts (Singapore, Nanjing), Universiade and European Games hosts do not count.",
               "strip": "city, the", "reject": ", ".join(EN_OLY_WHY), "why": EN_OLY_WHY,
               "golden": "in the 1904 marathon the winner Thomas Hicks was given strychnine with brandy during the race, and Fred Lorz crossed the line first after riding part of the way in a car"}),
]

common = [
    prompt("d6c1", "Назовите то, что хранят в морозилке", "", [], C1, 0.002, [],
           en={"text": "Name something people keep in the freezer"}),
    prompt("d6c2", "Назовите героя или героиню сказки", "", ["герой", "героиня"], C2, 0.002, list(TALE_WHY),
           hint="Засчитывать героев народных и авторских сказок любой страны, включая сказочные повести (Буратино, Винни-Пух, Карлсон). Супергероев комиксов не засчитывать.",
           why=TALE_WHY,
           en={"text": "Name a fairy-tale character", "strip": "character, hero, heroine, the",
               "hint": "Count characters of folk and literary fairy tales of any country, including fairy-tale novels (Pinocchio, Winnie-the-Pooh, Karlsson). Comic-book superheroes do not count.",
               "reject": ", ".join(EN_TALE_WHY), "why": EN_TALE_WHY}),
    prompt("d6c3", "Назовите то, что бывает громким", "", [], C3, 0.002, [],
           en={"text": "Name something that can be loud"}),
    prompt("d6c4", "Назовите вопрос, который задают родственники за праздничным столом", "", ["вопрос"], C4, 0.002, [],
           hint="Ответы-фразы склеивать по смыслу: «Когда замуж?», «Когда женишься?» и «Когда свадьба?» один ответ; «Есть ли парень?» и «Девушка есть?» один ответ.",
           en={"text": "Name a question relatives ask at a holiday dinner", "strip": "question, the",
               "hint": "Group phrase answers by meaning: \"When are you getting married?\" and \"When's the wedding?\" are one answer; \"Do you have a boyfriend?\" and \"Do you have a girlfriend?\" are one answer."}),
    prompt("d6c5", "Назовите известный роман", "", ["роман", "книга"], C5, 0.002, list(NOVEL_WHY),
           hint="Засчитывать романы любой страны, в том числе роман в стихах («Евгений Онегин»), «Мёртвые души» и циклы романов («Гарри Поттер», «Властелин колец»). Рассказы, повести и пьесы не засчитывать.",
           why=NOVEL_WHY,
           en={"text": "Name a famous novel", "strip": "novel, book, the",
               "hint": "Count novels from any country, including a novel in verse (Eugene Onegin), Dead Souls and novel series (Harry Potter, The Lord of the Rings). Short stories, novellas and plays do not count.",
               "reject": ", ".join(EN_NOVEL_WHY), "why": EN_NOVEL_WHY}),
    prompt("d6c6", "Назовите игру, в которую играли во дворе", "", ["игра", "игру"], C6, 0.002, [],
           en={"text": "Name a game kids played outside in the yard", "strip": "game, the"}),
    prompt("d6c7", "Назовите то, что берут с собой перекусить в дорогу", "", [], C7, 0.002, list(DRINK_WHY),
           why=DRINK_WHY,
           en={"text": "Name a snack people take on a journey", "reject": ", ".join(EN_DRINK_WHY), "why": EN_DRINK_WHY}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 6, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day6.json (written by scripts/gen_day6.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
