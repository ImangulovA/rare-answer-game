"""Generate content/days/day2.json and content/en/day2_en.txt (game day 2, 2026-12-22) from content/drafts/day03_draft.md.

Usage (from the project folder):
    python scripts/gen_day2.py content/days/day2.json content/en/day2_en.txt
    python scripts/add_en.py content/days/day2.json content/en/day2_en.txt
    python scripts/verify_day.py content/days/day2.json

Amal 2026-12-21 on the draft: categories in a mixed order; no country prompt again (R1 -> state capitals of the USA);
one ОПЫТ in «Самый частый» (C1 transport out) and a second КУЛЬТУРА (composer). C4 «добавляют в чай» swapped for the
draft's own fallback «едят с чаем» (sugar could pass the 40% leader limit, DESIGN § 3.6).

Answer line: Ru | ru aliases | share | En | en aliases. Share may be empty -> block default.
Shares are eyeball estimates (unverified), as on days 0 and 1: the start screen says robot judges estimate them.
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


# ---------------- d2r1 tree (ПРИРОДА) ----------------
R1 = """
Берёза | береза, березка | 0.17 | Birch | birch tree
Дуб | | 0.13 | Oak | oak tree
Ель | ёлка, елка, ель обыкновенная | 0.09 | Spruce | christmas tree, spruce tree
Сосна | | 0.08 | Pine | pine tree
Клён | клен | 0.06 | Maple | maple tree
Липа | | 0.04 | Linden | lime tree, basswood
Яблоня | | 0.04 | Apple tree | apple
Тополь | | 0.03 | Poplar |
Рябина | | 0.025 | Rowan | mountain ash
Осина | | 0.02 | Aspen |
Ива | верба, ракита, плакучая ива | 0.02 | Willow | weeping willow
Пальма | | 0.02 | Palm tree | palm
Каштан | | 0.015 | Chestnut | horse chestnut, chestnut tree
Кедр | | 0.015 | Cedar |
Лиственница | | 0.012 | Larch |
Пихта | | 0.01 | Fir | fir tree
Ясень | | 0.01 | Ash | ash tree
Вишня | | 0.01 | Cherry tree | cherry
Груша | | 0.008 | Pear tree | pear
Баобаб | | 0.008 | Baobab |
Ольха | | 0.006 | Alder |
Вяз | ильм, карагач | 0.006 | Elm |
Эвкалипт | | 0.006 | Eucalyptus |
Кипарис | | 0.005 | Cypress |
Черёмуха | черемуха | 0.005 | Bird cherry |
Секвойя | секвойядендрон, мамонтово дерево | 0.004 | Sequoia | redwood, giant sequoia
Сакура | | 0.004 | Sakura | japanese cherry
Орех | грецкий орех, ореховое дерево | 0.004 | Walnut | walnut tree
Слива | | 0.004 | Plum tree | plum
Абрикос | | 0.003 | Apricot tree | apricot
Бук | | 0.003 | Beech |
Платан | чинара | 0.003 | Plane tree | sycamore, platanus
Акация | | 0.003 | Acacia |
Олива | оливковое дерево, маслина | 0.003 | Olive tree | olive
Сирень | | 0.003 | Lilac |
Граб | | 0.002 | Hornbeam |
Магнолия | | 0.002 | Magnolia |
Кокосовая пальма | кокос | 0.002 | Coconut palm | coconut, coconut tree
Можжевельник | | 0.002 | Juniper |
Туя | | 0.002 | Thuja | arborvitae
Лимон | лимонное дерево | 0.0015 | Lemon tree | lemon
Апельсин | апельсиновое дерево | 0.0015 | Orange tree | orange
Тис | | 0.0015 | Yew |
Шелковица | тутовник, тута | 0.0015 | Mulberry |
Инжир | смоковница, фиговое дерево | 0.0015 | Fig tree | fig
Гинкго | гинкго билоба | 0.0012 | Ginkgo | ginkgo biloba
Манго | | 0.001 | Mango tree | mango
Айва | | 0.001 | Quince |
Хурма | | 0.001 | Persimmon |
Гранат | | 0.001 | Pomegranate |
Миндаль | | 0.001 | Almond tree | almond
Облепиха | | 0.001 | Sea buckthorn |
Боярышник | | 0.0008 | Hawthorn |
Лавр | лавровое дерево | 0.0008 | Bay laurel | laurel, bay tree
Красное дерево | махагони | 0.0008 | Mahogany |
Фисташка | | 0.0007 | Pistachio tree | pistachio
Эбеновое дерево | эбен, черное дерево | 0.0006 | Ebony |
Хлебное дерево | | 0.0006 | Breadfruit | breadfruit tree
Пробковый дуб | | 0.0005 | Cork oak |
Сандаловое дерево | сандал | 0.0005 | Sandalwood |
Какао | шоколадное дерево | 0.0005 | Cacao tree | cocoa tree
Кофейное дерево | | 0.0005 | Coffee tree |
Мангровое дерево | мангры, мангровые | 0.0005 | Mangrove |
Кизил | | 0.0005 | Cornelian cherry | dogwood
Гевея | каучуковое дерево | 0.0004 | Rubber tree | hevea
Тик | тиковое дерево | 0.0004 | Teak |
Пиния | | 0.0004 | Stone pine | umbrella pine
Железное дерево | парротия | 0.0004 | Ironwood |
Бальза | бальсовое дерево | 0.0003 | Balsa |
Араукария | | 0.0003 | Araucaria | monkey puzzle
Драконово дерево | драцена драко | 0.0003 | Dragon tree | dracaena draco, dragon blood tree
"""

# ---------------- d2r2 films over $1 billion (ТРИВИА) ----------------
# Source: en.wikipedia.org/wiki/List_of_highest-grossing_films (top 50 table read 2026-12-21: rank 50 Rogue One,
# rank 44 Joker $1,074,458,282); films outside the top 50 over $1 bn added from memory (unverified): Lilo & Stitch
# (2025), Aladdin (2019), Alice in Wonderland (2010), The Hobbit: An Unexpected Journey, Finding Dory, Despicable Me 3,
# Jurassic World Dominion, Pirates: On Stranger Tides, The Dark Knight, Jurassic Park, Harry Potter 1, Zootopia.
R2 = """
Аватар | | 0.24 | Avatar |
Титаник | | 0.15 | Titanic |
Мстители: Финал | мстители 4, финал, эндгейм | 0.1 | Avengers: Endgame | endgame, avengers 4
Аватар: Путь воды | аватар 2, путь воды | 0.05 | Avatar: The Way of Water | avatar 2, the way of water
Король Лев (2019) | король лев | 0.05 | The Lion King (2019) | the lion king, lion king
Мстители | | 0.04 | The Avengers | avengers, avengers assemble
Холодное сердце | | 0.04 | Frozen |
Мстители: Война бесконечности | война бесконечности, мстители 3 | 0.03 | Avengers: Infinity War | infinity war, avengers 3
Человек-паук: Нет пути домой | нет пути домой | 0.03 | Spider-Man: No Way Home | no way home
Барби | | 0.03 | Barbie |
Холодное сердце 2 | | 0.02 | Frozen 2 |
Звёздные войны: Пробуждение силы | пробуждение силы, звездные войны 7 | 0.02 | Star Wars: The Force Awakens | the force awakens, star wars 7
Мир Юрского периода | | 0.02 | Jurassic World |
Форсаж 7 | | 0.02 | Furious 7 | fast and furious 7, fast 7
Головоломка 2 | | 0.02 | Inside Out 2 |
Гарри Поттер и Дары Смерти: Часть 2 | дары смерти часть 2, дары смерти 2 | 0.02 | Harry Potter and the Deathly Hallows – Part 2 | deathly hallows part 2
Властелин колец: Возвращение короля | возвращение короля, властелин колец 3 | 0.015 | The Lord of the Rings: The Return of the King | return of the king
Гарри Поттер и философский камень | философский камень | 0.015 | Harry Potter and the Philosopher's Stone | philosopher's stone, sorcerer's stone, harry potter and the sorcerer's stone
Парк Юрского периода | | 0.015 | Jurassic Park |
Мстители: Эра Альтрона | эра альтрона, мстители 2 | 0.01 | Avengers: Age of Ultron | age of ultron, avengers 2
Человек-паук: Совершенно новый день | совершенно новый день, человек паук 4 | 0.01 | Spider-Man: Brand New Day | brand new day
Топ Ган: Мэверик | топ ган 2, лучший стрелок мэверик | 0.01 | Top Gun: Maverick | top gun 2
Зверополис | | 0.01 | Zootopia | zootropolis
Красавица и чудовище (2017) | красавица и чудовище | 0.01 | Beauty and the Beast (2017) | beauty and the beast
Миньоны | | 0.01 | Minions |
Дэдпул и Росомаха | | 0.01 | Deadpool & Wolverine | deadpool and wolverine
Аватар: Огонь и пепел | огонь и пепел, аватар 3 | 0.008 | Avatar: Fire and Ash | fire and ash, avatar 3
Зверополис 2 | | 0.008 | Zootopia 2 | zootropolis 2
Чёрная пантера | | 0.008 | Black Panther |
Форсаж 8 | | 0.008 | The Fate of the Furious | fast and furious 8, fate of the furious
Железный человек 3 | | 0.008 | Iron Man 3 |
Тёмный рыцарь | | 0.008 | The Dark Knight |
Суперсемейка 2 | | 0.006 | Incredibles 2 |
История игрушек 3 | | 0.006 | Toy Story 3 |
Аквамен | | 0.006 | Aquaman |
Мир Юрского периода 2 | | 0.005 | Jurassic World: Fallen Kingdom | fallen kingdom
Звёздные войны: Последние джедаи | последние джедаи, звездные войны 8 | 0.005 | Star Wars: The Last Jedi | the last jedi, star wars 8
Гадкий я 3 | | 0.005 | Despicable Me 3 |
История игрушек 4 | | 0.005 | Toy Story 4 |
Тёмный рыцарь: Возрождение легенды | возрождение легенды | 0.005 | The Dark Knight Rises |
Супер Марио Брос. в кино | братья супер марио в кино, супер марио в кино, супер марио | 0.005 | The Super Mario Bros. Movie | super mario bros movie, super mario
Звёздные войны: Скайуокер. Восход | скайуокер восход, звездные войны 9 | 0.004 | Star Wars: The Rise of Skywalker | the rise of skywalker, star wars 9
Изгой-один | изгой один звездные войны истории | 0.004 | Rogue One: A Star Wars Story | rogue one
Первый мститель: Противостояние | противостояние | 0.004 | Captain America: Civil War | civil war
История игрушек 5 | | 0.004 | Toy Story 5 |
Человек-паук: Вдали от дома | вдали от дома | 0.004 | Spider-Man: Far From Home | far from home
Капитан Марвел | | 0.004 | Captain Marvel |
007: Координаты «Скайфолл» | скайфолл, координаты скайфолл | 0.004 | Skyfall |
Пираты Карибского моря: Сундук мертвеца | сундук мертвеца, пираты карибского моря 2 | 0.004 | Pirates of the Caribbean: Dead Man's Chest | dead man's chest
Алиса в Стране чудес (2010) | алиса в стране чудес | 0.004 | Alice in Wonderland (2010) | alice in wonderland
Хоббит: Нежданное путешествие | нежданное путешествие | 0.004 | The Hobbit: An Unexpected Journey | an unexpected journey
Трансформеры 3: Тёмная сторона Луны | темная сторона луны, трансформеры 3 | 0.003 | Transformers: Dark of the Moon | dark of the moon, transformers 3
Моана 2 | | 0.003 | Moana 2 |
Аладдин (2019) | аладдин | 0.003 | Aladdin (2019) | aladdin
В поисках Дори | | 0.003 | Finding Dory |
Лило и Стич (2025) | лило и стич | 0.003 | Lilo & Stitch (2025) | lilo and stitch
Одиссея (2026) | одиссея | 0.003 | The Odyssey (2026) | the odyssey
Мир Юрского периода: Господство | господство | 0.003 | Jurassic World Dominion | dominion
Трансформеры: Эпоха истребления | эпоха истребления, трансформеры 4 | 0.002 | Transformers: Age of Extinction | age of extinction, transformers 4
Пираты Карибского моря: На странных берегах | на странных берегах, пираты карибского моря 4 | 0.002 | Pirates of the Caribbean: On Stranger Tides | on stranger tides
Джокер (2019) | джокер | 0.001 | Joker (2019) | joker
Нэчжа 2 | нежа 2, нэчжа | 0.0005 | Ne Zha 2 | nezha 2
"""

# ---------------- d2r3 name on M (СЛОВО) ----------------
R3 = """
Мария | маша, машенька, мэри, мари | 0.16 | Maria | mary, marie, mariya, masha
Михаил | миша, майкл, михаэль, мигель, мишель | 0.13 | Mikhail | michael, misha, miguel, michel
Максим | макс | 0.1 | Maxim | max, maksim, maxime
Марина | | 0.06 | Marina |
Матвей | мэтью, матфей, мэтт | 0.04 | Matvey | matthew, matt, matvei
Маргарита | рита, маргарет | 0.03 | Margarita | margaret, marguerite, rita
Марк | маркус | 0.03 | Mark | marc, marcus
Милана | | 0.015 | Milana |
Мила | | 0.01 | Mila |
Магомед | мухаммед, мухаммад, мохаммед, магомет | 0.01 | Muhammad | mohammed, mohamed, mohammad
Мирон | | 0.008 | Miron |
Марат | | 0.008 | Marat |
Майя | мая | 0.008 | Maya | maia, maja
Макар | | 0.008 | Makar |
Мирослава | | 0.006 | Miroslava |
Мартин | | 0.006 | Martin |
Марта | | 0.006 | Marta | martha
Милена | | 0.005 | Milena |
Мира | | 0.005 | Mira |
Марфа | | 0.004 | Marfa |
Мирослав | | 0.004 | Miroslav |
Марианна | | 0.004 | Marianna | marianne
Мия | | 0.004 | Mia |
Моника | | 0.004 | Monica | monika
Мирра | | 0.004 | Mirra | myrrha
Мурат | | 0.003 | Murat |
Мадина | | 0.003 | Madina |
Мелисса | | 0.003 | Melissa |
Марсель | | 0.003 | Marcel |
Мстислав | | 0.002 | Mstislav |
Мелания | мелани | 0.002 | Melania | melanie
Мадлен | | 0.002 | Madeleine | madeline
Микаэла | | 0.002 | Michaela | mikaela
Митрофан | | 0.002 | Mitrofan |
Мартын | | 0.002 | Martyn |
Малика | | 0.002 | Malika |
Мариам | мириам, мирьям | 0.002 | Mariam | miriam
Мануэль | | 0.002 | Manuel |
Марко | | 0.002 | Marco |
Мальвина | | 0.002 | Malvina |
Модест | | 0.0015 | Modest |
Мэрилин | мерилин | 0.0015 | Marilyn |
Морган | | 0.0015 | Morgan |
Мустафа | | 0.0015 | Mustafa |
Мефодий | | 0.0012 | Methodius | mefodiy
Марлен | | 0.001 | Marlen |
Миранда | | 0.0008 | Miranda |
Минерва | | 0.0007 | Minerva |
Мэлс | | 0.0005 | Mels |
"""

# ---------------- d2r4 state capitals of the USA (МИР) ----------------
# 50 capitals; Montpelier facts: en.wikipedia.org/wiki/Montpelier,_Vermont (read 2026-12-21).
R4 = """
Бостон | | 0.2 | Boston |
Атланта | | 0.08 | Atlanta |
Сакраменто | | 0.08 | Sacramento |
Гонолулу | | 0.07 | Honolulu |
Денвер | | 0.06 | Denver |
Остин | | 0.06 | Austin |
Финикс | феникс | 0.04 | Phoenix |
Нашвилл | нэшвилл | 0.04 | Nashville |
Индианаполис | | 0.03 | Indianapolis |
Солт-Лейк-Сити | | 0.03 | Salt Lake City |
Санта-Фе | | 0.03 | Santa Fe |
Олбани | олбани нью йорк | 0.03 | Albany |
Колумбус | | 0.025 | Columbus |
Спрингфилд | | 0.02 | Springfield |
Оклахома-Сити | | 0.02 | Oklahoma City |
Карсон-Сити | | 0.015 | Carson City |
Мэдисон | мадисон | 0.012 | Madison |
Ричмонд | | 0.012 | Richmond |
Сент-Пол | | 0.01 | Saint Paul | st paul
Трентон | | 0.008 | Trenton |
Таллахасси | | 0.008 | Tallahassee |
Литл-Рок | | 0.008 | Little Rock |
Провиденс | | 0.007 | Providence |
Батон-Руж | | 0.007 | Baton Rouge |
Джуно | | 0.006 | Juneau |
Бисмарк | | 0.005 | Bismarck |
Шайенн | шайен | 0.005 | Cheyenne |
Олимпия | | 0.005 | Olympia |
Аннаполис | | 0.004 | Annapolis |
Сейлем | салем | 0.004 | Salem |
Колумбия | | 0.004 | Columbia |
Линкольн | | 0.004 | Lincoln |
Хартфорд | | 0.004 | Hartford |
Гаррисберг | харрисберг | 0.003 | Harrisburg |
Де-Мойн | | 0.003 | Des Moines |
Лансинг | | 0.003 | Lansing |
Роли | | 0.003 | Raleigh |
Чарлстон | чарльстон | 0.003 | Charleston |
Монтгомери | | 0.003 | Montgomery |
Конкорд | | 0.002 | Concord |
Топика | | 0.002 | Topeka |
Франкфорт | | 0.002 | Frankfort |
Джефферсон-Сити | | 0.002 | Jefferson City |
Бойсе | | 0.002 | Boise |
Хелена | | 0.002 | Helena |
Довер | | 0.002 | Dover |
Джэксон | джексон | 0.002 | Jackson |
Огаста | огеста | 0.0015 | Augusta |
Пирр | пьер | 0.001 | Pierre |
Монтпилиер | монпелье, монтпелиер, монпилиер | 0.0008 | Montpelier |
"""

# ---------------- d2r5 ball sports (СПОРТ) ----------------
R5 = """
Футбол | | 0.3 | Football | soccer, association football
Баскетбол | | 0.18 | Basketball |
Волейбол | | 0.14 | Volleyball |
Теннис | большой теннис | 0.06 | Tennis |
Гандбол | ручной мяч | 0.04 | Handball |
Настольный теннис | пинг понг | 0.03 | Table tennis | ping pong
Регби | | 0.02 | Rugby | rugby union, rugby league
Бейсбол | | 0.02 | Baseball |
Американский футбол | | 0.015 | American football | gridiron
Гольф | | 0.015 | Golf |
Водное поло | | 0.01 | Water polo |
Пляжный волейбол | | 0.008 | Beach volleyball |
Хоккей с мячом | бенди, русский хоккей | 0.004 | Bandy |
Хоккей на траве | | 0.004 | Field hockey |
Крикет | | 0.004 | Cricket |
Лапта | | 0.004 | Lapta |
Вышибалы | вышибала | 0.004 | Dodgeball |
Мини-футбол | футзал | 0.003 | Futsal | indoor football
Сквош | | 0.003 | Squash |
Пляжный футбол | | 0.002 | Beach soccer | beach football
Пионербол | | 0.002 | Pioneerball |
Падел | | 0.002 | Padel |
Поло | конное поло | 0.002 | Polo |
Художественная гимнастика | гимнастика с мячом | 0.002 | Rhythmic gymnastics |
Софтбол | | 0.0015 | Softball |
Лакросс | | 0.0015 | Lacrosse |
Флорбол | | 0.001 | Floorball |
Австралийский футбол | | 0.0007 | Australian rules football | aussie rules
Хёрлинг | херлинг | 0.0006 | Hurling |
Пиклбол | | 0.0006 | Pickleball |
Гэльский футбол | | 0.0005 | Gaelic football |
Нетбол | | 0.0005 | Netball |
Пелота | баскская пелота | 0.0005 | Pelota | basque pelota
Бочча | | 0.0005 | Boccia |
Пляжный теннис | | 0.0005 | Beach tennis |
Голбол | | 0.0004 | Goalball |
Квиддич | квадбол | 0.0004 | Quidditch | quadball
Корфбол | | 0.0003 | Korfball |
Фистбол | кулачный мяч | 0.0003 | Fistball |
Кикбол | | 0.0003 | Kickball |
Сепактакрау | сепак такро | 0.0003 | Sepak takraw | kick volleyball
"""

# ---------------- d2r6 painter (КУЛЬТУРА) ----------------
R6 = """
Ван Гог | винсент ван гог | 0.2 | Van Gogh | vincent van gogh
Леонардо да Винчи | да винчи, леонардо | 0.12 | Leonardo da Vinci | da vinci, leonardo
Пикассо | пабло пикассо | 0.08 | Picasso | pablo picasso
Айвазовский | иван айвазовский | 0.08 | Aivazovsky | ivan aivazovsky, ayvazovsky
Шишкин | иван шишкин | 0.06 | Shishkin | ivan shishkin
Малевич | казимир малевич | 0.04 | Malevich | kazimir malevich
Репин | илья репин | 0.04 | Repin | ilya repin
Дали | сальвадор дали | 0.04 | Dalí | salvador dali
Моне | клод моне | 0.025 | Monet | claude monet
Микеланджело | | 0.025 | Michelangelo |
Рафаэль | рафаэль санти | 0.015 | Raphael | raffaello
Рембрандт | | 0.015 | Rembrandt |
Левитан | исаак левитан | 0.015 | Levitan | isaac levitan
Васнецов | виктор васнецов | 0.012 | Vasnetsov | viktor vasnetsov
Мунк | эдвард мунк | 0.01 | Munch | edvard munch
Кандинский | василий кандинский | 0.01 | Kandinsky | wassily kandinsky
Серов | валентин серов | 0.008 | Serov | valentin serov
Шагал | марк шагал | 0.008 | Chagall | marc chagall
Фрида Кало | кало | 0.006 | Frida Kahlo | kahlo
Энди Уорхол | уорхол | 0.006 | Andy Warhol | warhol
Бэнкси | | 0.006 | Banksy |
Суриков | василий суриков | 0.006 | Surikov |
Брюллов | карл брюллов | 0.006 | Bryullov | brullov, karl bryullov
Ренуар | | 0.005 | Renoir |
Врубель | михаил врубель | 0.005 | Vrubel |
Климт | густав климт | 0.005 | Klimt | gustav klimt
Рерих | николай рерих | 0.004 | Roerich | nicholas roerich
Куинджи | архип куинджи | 0.004 | Kuindzhi |
Дега | | 0.004 | Degas |
Гоген | | 0.004 | Gauguin |
Матисс | | 0.004 | Matisse |
Боттичелли | ботичелли | 0.004 | Botticelli |
Босх | иероним босх | 0.004 | Bosch | hieronymus bosch
Мане | эдуард мане | 0.003 | Manet |
Сезанн | | 0.003 | Cézanne |
Модильяни | | 0.003 | Modigliani |
Караваджо | | 0.003 | Caravaggio |
Рубенс | | 0.003 | Rubens |
Саврасов | | 0.003 | Savrasov |
Перов | | 0.003 | Perov |
Кустодиев | | 0.003 | Kustodiev |
Крамской | | 0.003 | Kramskoy |
Брейгель | питер брейгель | 0.002 | Bruegel | brueghel, breughel
Дюрер | альбрехт дюрер | 0.002 | Dürer |
Вермеер | | 0.002 | Vermeer |
Гойя | | 0.002 | Goya |
Тициан | | 0.002 | Titian |
Магритт | | 0.002 | Magritte |
Поллок | джексон поллок | 0.002 | Pollock | jackson pollock
Верещагин | | 0.002 | Vereshchagin |
Петров-Водкин | | 0.002 | Petrov-Vodkin |
Поленов | | 0.002 | Polenov |
Глазунов | илья глазунов | 0.002 | Glazunov | ilya glazunov
Никас Сафронов | сафронов | 0.002 | Nikas Safronov |
Веласкес | | 0.0015 | Velázquez |
Эль Греко | | 0.0015 | El Greco |
Тулуз-Лотрек | | 0.0015 | Toulouse-Lautrec |
Нестеров | | 0.0015 | Nesterov |
Хокусай | кацусика хокусай | 0.0012 | Hokusai |
Альфонс Муха | муха | 0.0012 | Alphonse Mucha | mucha
Мондриан | | 0.001 | Mondrian |
Тёрнер | уильям тернер | 0.001 | Turner | william turner
Шиле | эгон шиле | 0.001 | Schiele | egon schiele
Дейнека | | 0.001 | Deineka |
Серебрякова | | 0.001 | Serebriakova |
Гончарова | наталья гончарова | 0.001 | Goncharova |
Билибин | | 0.001 | Bilibin |
Фрэнсис Бэкон | бэкон | 0.0008 | Francis Bacon | bacon
Хоппер | эдвард хоппер | 0.0008 | Hopper | edward hopper
Боб Росс | | 0.0008 | Bob Ross |
Филонов | | 0.0007 | Filonov |
Баския | | 0.0007 | Basquiat |
Ротко | | 0.0007 | Rothko |
Пиросмани | нико пиросмани, пиросманашвили | 0.0004 | Pirosmani | niko pirosmani
Сарьян | | 0.0004 | Saryan |
"""

# ---------------- d2r7 wings, not birds (ТО ЧТО) ----------------
R7 = """
Самолёт | самолет, аэроплан, лайнер | 0.22 | Airplane | aeroplane, plane, aircraft
Бабочка | | 0.14 | Butterfly |
Летучая мышь | | 0.08 | Bat |
Муха | | 0.05 | Fly |
Пчела | | 0.05 | Bee |
Ангел | | 0.05 | Angel |
Стрекоза | | 0.04 | Dragonfly |
Дракон | | 0.03 | Dragon |
Мельница | ветряная мельница | 0.02 | Windmill | mill
Комар | | 0.02 | Mosquito |
Оса | | 0.015 | Wasp |
Божья коровка | | 0.01 | Ladybird | ladybug
Жук | | 0.01 | Beetle |
Пегас | | 0.01 | Pegasus |
Машина | автомобиль, крыло автомобиля | 0.01 | Car | automobile
Вертолёт | вертолет | 0.01 | Helicopter |
Шмель | | 0.008 | Bumblebee |
Фея | | 0.008 | Fairy |
Мотылёк | мотылек, моль | 0.006 | Moth |
Купидон | амур, эрот | 0.006 | Cupid | eros, amor
Дельтаплан | | 0.005 | Hang glider |
Планер | | 0.004 | Glider |
Нос | крылья носа | 0.004 | Nose | wings of the nose
Майский жук | | 0.004 | Cockchafer | may bug
Птеродактиль | птерозавр | 0.004 | Pterodactyl | pterosaur
Здание | крыло здания | 0.003 | Building | wing of a building
Саранча | | 0.003 | Locust |
Кузнечик | | 0.003 | Grasshopper |
Икар | | 0.003 | Icarus |
Прокладка | прокладки с крылышками | 0.003 | Sanitary pad | pads with wings
Бумажный самолётик | бумажный самолет | 0.003 | Paper plane | paper airplane
Таракан | | 0.002 | Cockroach |
Муравей | | 0.002 | Ant | flying ant
Светлячок | | 0.002 | Firefly |
Грифон | | 0.002 | Griffin | gryphon
Демон | | 0.002 | Demon |
Летучая рыба | | 0.002 | Flying fish |
Ветряк | ветрогенератор | 0.002 | Wind turbine |
Red Bull | ред булл | 0.002 | Red Bull |
Херувим | серафим | 0.001 | Cherub | seraph
Гаргулья | | 0.001 | Gargoyle |
Космический шаттл | шаттл | 0.001 | Space Shuttle | shuttle
Дедал | | 0.0008 | Daedalus |
Гарпия | | 0.0008 | Harpy |
Ника | | 0.0008 | Nike | nike goddess
Цикада | | 0.0008 | Cicada |
Богомол | | 0.0008 | Mantis | praying mantis
Болид Формулы-1 | антикрыло, формула 1 | 0.0008 | Formula One car | rear wing
Политическая партия | левое крыло, правое крыло | 0.0008 | Political party | left wing, right wing
Термит | | 0.0005 | Termite |
Ника Самофракийская | крылатая победа | 0.0003 | Winged Victory of Samothrace | nike of samothrace
"""

# ---------------- common ----------------
C1 = """
Пыль | | 0.25 | Dust |
Носки | носок | 0.15 | Socks | sock
Игрушки | игрушка | 0.1 | Toys | toy
Кот | кошка | 0.07 | Cat |
Монетки | монета, монеты, деньги | 0.06 | Coins | coin, money
Пульт | пульт от телевизора | 0.04 | Remote | remote control, tv remote
Мусор | | 0.03 | Rubbish | trash, garbage
Тапочки | тапки, тапок | 0.03 | Slippers | slipper
Крошки | | 0.02 | Crumbs |
Фантики | фантик, обертки | 0.015 | Sweet wrappers | wrappers, candy wrappers
Ручка | | 0.015 | Pen |
Мяч | мячик | 0.015 | Ball |
Телефон | | 0.015 | Phone |
Лего | детали лего, конструктор | 0.015 | Lego | lego bricks
Шерсть | кошачья шерсть, волосы | 0.015 | Pet hair | fur, hair
Резинка для волос | резинка | 0.01 | Hair tie | hair band, scrunchie
Ключи | | 0.01 | Keys |
Паутина | | 0.01 | Cobweb | spider web
Еда | | 0.01 | Food |
Монстр | чудовище | 0.008 | Monster |
Кольцо | | 0.008 | Ring |
Конфета | | 0.008 | Sweet | candy
Наушники | | 0.006 | Headphones | earphones
Собака | | 0.006 | Dog |
Коробки | коробка | 0.006 | Boxes | box, storage box
Обувь | | 0.006 | Shoes |
Паук | | 0.005 | Spider |
Заколка | | 0.005 | Hair clip |
Карандаш | | 0.005 | Pencil |
Зарядка | | 0.005 | Charger |
Бумажка | | 0.005 | Scrap of paper | paper
Печенье | | 0.005 | Biscuit | cookie
Таракан | | 0.004 | Cockroach |
Мышь | | 0.004 | Mouse |
Батарейка | | 0.004 | Battery |
Книга | | 0.004 | Book |
Деталь пазла | пазл | 0.004 | Jigsaw piece | puzzle piece
Провод | шнур | 0.004 | Cable | wire
Ребёнок | дети | 0.004 | Child | kid, children
Бабайка | | 0.003 | Bogeyman | boogeyman
Клад | сокровища | 0.003 | Treasure |
Пробка | | 0.003 | Bottle cap | cork
Чек | | 0.002 | Receipt |
Колпачок | | 0.002 | Pen cap |
"""

C2 = """
Война и мир | | 0.22 | War and Peace |
Преступление и наказание | | 0.15 | Crime and Punishment |
Евгений Онегин | | 0.1 | Eugene Onegin |
Мёртвые души | | 0.07 | Dead Souls |
Капитанская дочка | | 0.05 | The Captain's Daughter |
Отцы и дети | | 0.05 | Fathers and Sons |
Горе от ума | | 0.04 | Woe from Wit |
Герой нашего времени | | 0.04 | A Hero of Our Time |
Мастер и Маргарита | | 0.04 | The Master and Margarita |
Тарас Бульба | | 0.02 | Taras Bulba |
Муму | | 0.02 | Mumu |
Ревизор | | 0.015 | The Government Inspector | the inspector general
Гроза | | 0.015 | The Storm |
Слово о полку Игореве | | 0.01 | The Tale of Igor's Campaign |
Обломов | | 0.01 | Oblomov |
Собачье сердце | | 0.01 | Heart of a Dog |
Тихий Дон | | 0.008 | And Quiet Flows the Don | quiet flows the don
Недоросль | | 0.008 | The Minor |
Бедная Лиза | | 0.008 | Poor Liza |
Шинель | | 0.008 | The Overcoat |
Вишнёвый сад | | 0.008 | The Cherry Orchard |
Мцыри | | 0.008 | Mtsyri |
Дубровский | | 0.006 | Dubrovsky |
Ромео и Джульетта | | 0.006 | Romeo and Juliet |
Кому на Руси жить хорошо | | 0.005 | Who Is Happy in Russia? |
Каштанка | | 0.004 | Kashtanka |
Кавказский пленник | | 0.004 | The Prisoner of the Caucasus |
Судьба человека | | 0.004 | The Fate of a Man |
Алые паруса | | 0.004 | Scarlet Sails |
Анна Каренина | | 0.004 | Anna Karenina |
Гамлет | | 0.003 | Hamlet |
Робинзон Крузо | | 0.003 | Robinson Crusoe |
Станционный смотритель | | 0.003 | The Stationmaster |
Василий Тёркин | | 0.003 | Vasily Tyorkin |
Идиот | | 0.003 | The Idiot |
Детство | | 0.003 | Childhood |
Левша | | 0.003 | The Left-Hander | lefty
Повести Белкина | | 0.003 | The Tales of Belkin |
Что делать? | | 0.003 | What Is to Be Done? |
Сказка о рыбаке и рыбке | | 0.003 | The Tale of the Fisherman and the Fish |
Уроки французского | | 0.003 | French Lessons |
Убить пересмешника | | 0.003 | To Kill a Mockingbird |
Букварь | азбука | 0.002 | Primer | abc book
Тёмные аллеи | | 0.002 | Dark Avenues |
После бала | | 0.002 | After the Ball |
Записки охотника | | 0.002 | A Sportsman's Sketches |
Борис Годунов | | 0.002 | Boris Godunov |
Тимур и его команда | | 0.002 | Timur and His Squad |
Над пропастью во ржи | | 0.002 | The Catcher in the Rye |
1984 | тысяча девятьсот восемьдесят четвертый | 0.002 | Nineteen Eighty-Four | 1984
Великий Гэтсби | | 0.002 | The Great Gatsby |
Повелитель мух | | 0.001 | Lord of the Flies |
О мышах и людях | | 0.001 | Of Mice and Men |
Котлован | | 0.001 | The Foundation Pit |
"""

C3 = """
Подушка | | 0.2 | Pillow | cushion
Игрушка | мягкая игрушка | 0.12 | Soft toy | toy, plush toy, teddy, teddy bear
Хлеб | | 0.06 | Bread |
Диван | | 0.06 | Sofa | couch
Кот | котенок, кошка | 0.05 | Cat | kitten
Кровать | постель, матрас | 0.04 | Bed | mattress
Одеяло | плед | 0.04 | Blanket | duvet
Масло | сливочное масло | 0.03 | Butter |
Пух | | 0.02 | Down | fluff
Мех | шерсть | 0.02 | Fur | wool
Облако | | 0.02 | Cloud |
Вата | | 0.015 | Cotton wool | cotton
Зефир | | 0.015 | Marshmallow | zefir
Сыр | | 0.01 | Cheese |
Свитер | | 0.01 | Sweater | jumper
Кресло | | 0.01 | Armchair |
Пластилин | | 0.01 | Plasticine | play doh, playdough
Мягкий знак | знак | 0.01 | Soft sign |
Снег | | 0.008 | Snow |
Полотенце | | 0.008 | Towel |
Кожа | | 0.008 | Skin |
Ковёр | ковер | 0.008 | Carpet | rug
Характер | мягкий характер, человек | 0.006 | Character | personality, person
Мебель | мягкая мебель | 0.006 | Upholstered furniture | soft furnishings
Тесто | | 0.006 | Dough |
Шарф | | 0.005 | Scarf |
Тапочки | тапки | 0.005 | Slippers |
Ткань | | 0.005 | Fabric | cloth
Волосы | | 0.005 | Hair |
Мороженое | | 0.005 | Ice cream |
Глина | | 0.004 | Clay |
Песок | | 0.004 | Sand |
Трава | | 0.004 | Grass |
Губы | | 0.004 | Lips |
Голос | | 0.004 | Voice |
Свет | | 0.004 | Light |
Туалетная бумага | бумага | 0.004 | Toilet paper | toilet roll
Мох | | 0.003 | Moss |
Климат | зима | 0.003 | Climate | winter
Сердце | | 0.003 | Heart |
Яйцо всмятку | яйцо | 0.003 | Soft-boiled egg | egg
Персик | | 0.003 | Peach |
Щёки | щеки | 0.002 | Cheeks |
Посадка | мягкая посадка | 0.002 | Landing | soft landing
Банан | | 0.002 | Banana |
Авокадо | | 0.002 | Avocado |
Вода | мягкая вода | 0.002 | Water | soft water
Карандаш | | 0.002 | Pencil |
Мягкая сила | | 0.001 | Soft power |
"""

C4 = """
Чайковский | петр чайковский, петр ильич чайковский | 0.25 | Tchaikovsky | pyotr tchaikovsky, peter tchaikovsky
Моцарт | вольфганг амадей моцарт | 0.2 | Mozart | wolfgang amadeus mozart
Бетховен | людвиг ван бетховен | 0.15 | Beethoven | ludwig van beethoven
Бах | иоганн себастьян бах | 0.1 | Bach | johann sebastian bach
Шопен | фредерик шопен | 0.04 | Chopin | frederic chopin
Вивальди | антонио вивальди | 0.03 | Vivaldi | antonio vivaldi
Рахманинов | сергей рахманинов | 0.025 | Rachmaninoff | rachmaninov, sergei rachmaninoff
Глинка | михаил глинка | 0.02 | Glinka | mikhail glinka
Шостакович | дмитрий шостакович | 0.015 | Shostakovich |
Римский-Корсаков | | 0.012 | Rimsky-Korsakov |
Прокофьев | сергей прокофьев | 0.01 | Prokofiev |
Штраус | иоганн штраус | 0.01 | Strauss | johann strauss
Мусоргский | | 0.008 | Mussorgsky |
Верди | джузеппе верди | 0.008 | Verdi |
Вагнер | рихард вагнер | 0.008 | Wagner |
Ханс Циммер | циммер, ганс циммер | 0.008 | Hans Zimmer | zimmer
Гайдн | | 0.006 | Haydn |
Шуберт | | 0.006 | Schubert |
Лист | ференц лист | 0.005 | Liszt | franz liszt
Стравинский | | 0.005 | Stravinsky |
Бородин | | 0.004 | Borodin |
Григ | эдвард григ | 0.004 | Grieg | edvard grieg
Паганини | | 0.004 | Paganini |
Эннио Морриконе | морриконе | 0.004 | Ennio Morricone | morricone
Дунаевский | исаак дунаевский | 0.004 | Dunayevsky |
Пахмутова | александра пахмутова | 0.004 | Pakhmutova |
Игорь Крутой | крутой | 0.004 | Igor Krutoy | krutoy
Сальери | | 0.003 | Salieri |
Свиридов | | 0.003 | Sviridov |
Хачатурян | арам хачатурян | 0.003 | Khachaturian |
Шуман | | 0.003 | Schumann |
Брамс | | 0.003 | Brahms |
Гендель | | 0.003 | Handel |
Дебюсси | | 0.003 | Debussy |
Скрябин | | 0.003 | Scriabin |
Людовико Эйнауди | эйнауди | 0.003 | Ludovico Einaudi | einaudi
Раймонд Паулс | паулс | 0.003 | Raimonds Pauls | pauls
Шнитке | | 0.002 | Schnittke |
Россини | | 0.002 | Rossini |
Пуччини | | 0.002 | Puccini |
Бизе | | 0.002 | Bizet |
Равель | | 0.002 | Ravel |
Мендельсон | | 0.002 | Mendelssohn |
Джон Уильямс | | 0.002 | John Williams |
Гершвин | | 0.002 | Gershwin |
Эдуард Артемьев | артемьев | 0.002 | Eduard Artemyev | artemyev
Таривердиев | | 0.002 | Tariverdiev |
Сен-Санс | | 0.001 | Saint-Saëns | saint saens
Глюк | | 0.001 | Gluck |
Сати | эрик сати | 0.001 | Satie | erik satie
Глазунов | | 0.001 | Glazunov |
Филип Гласс | | 0.0008 | Philip Glass |
Арво Пярт | пярт | 0.0008 | Arvo Pärt | arvo part
Губайдулина | | 0.0008 | Gubaidulina |
Алябьев | | 0.0007 | Alyabyev |
Сергей Курёхин | курехин, курёхин | 0.0007 | Sergey Kuryokhin | kuryokhin, kurekhin
"""

C5 = """
Печенье | | 0.2 | Biscuits | cookies, biscuit, cookie
Конфеты | конфета | 0.15 | Sweets | candy, chocolates
Варенье | | 0.1 | Jam |
Торт | | 0.06 | Cake |
Пирог | пирожки, пирожок | 0.04 | Pie | pies
Шоколад | | 0.04 | Chocolate |
Баранки | бублики, сушки | 0.04 | Bagels | sushki, bubliki
Пряники | пряник | 0.03 | Gingerbread | pryaniki
Мёд | мед | 0.03 | Honey |
Бутерброд | | 0.03 | Sandwich |
Пирожное | пирожные | 0.03 | Pastry | pastries
Сахар | | 0.02 | Sugar |
Булочка | булка, плюшка | 0.02 | Bun | roll
Лимон | | 0.015 | Lemon |
Вафли | | 0.015 | Waffles | wafers
Зефир | | 0.015 | Marshmallow | zefir
Блины | | 0.015 | Pancakes | blini
Кекс | маффин | 0.01 | Muffin | cupcake
Мармелад | | 0.006 | Jelly sweets | fruit jellies
Сгущёнка | сгущенное молоко | 0.005 | Condensed milk |
Сухари | сухарики | 0.005 | Rusks |
Пастила | | 0.004 | Pastila |
Халва | | 0.004 | Halva |
Крекеры | | 0.004 | Crackers |
Сыр | | 0.004 | Cheese |
Тост | | 0.004 | Toast |
Круассан | | 0.004 | Croissant |
Сырники | | 0.004 | Syrniki |
Хлеб | | 0.004 | Bread |
Сухофрукты | курага | 0.003 | Dried fruit | dried apricots
Орехи | | 0.003 | Nuts |
Сконы | | 0.003 | Scones |
Чак-чак | | 0.003 | Chak-chak |
Пахлава | баклава | 0.002 | Baklava |
Рахат-лукум | лукум | 0.002 | Turkish delight |
Эклер | | 0.002 | Eclair |
Финики | | 0.002 | Dates |
Яблоко | | 0.002 | Apple |
Козинак | козинаки | 0.001 | Kozinaki |
"""

C6 = """
Уборка | уборку, убраться | 0.25 | Cleaning | tidying, housework
Спорт | тренировки, спортзал, зарядка | 0.12 | Exercise | sport, gym, workout
Поход к врачу | врач, стоматолог, зубной | 0.08 | Going to the doctor | doctor, dentist
Диета | похудение | 0.06 | Diet | losing weight
Работа | дела | 0.05 | Work | tasks
Домашнее задание | уроки, домашка | 0.04 | Homework |
Ремонт | | 0.04 | Repairs | renovation, home repairs
Учёба | учеба | 0.03 | Studying | study
Мытьё посуды | посуда | 0.03 | Washing up | dishes, washing the dishes
Стирка | | 0.02 | Laundry | washing
Звонок | позвонить маме, звонки | 0.02 | Phone call | calling mum, calls
Сон | лечь спать | 0.02 | Sleep | going to bed
Отпуск | | 0.015 | Holiday | vacation
Дети | рождение детей | 0.01 | Having children | kids
Жизнь | | 0.01 | Life |
Мечты | мечта | 0.01 | Dreams | dream
Изучение языка | английский | 0.01 | Learning a language | learning english
Новая жизнь | начать новую жизнь, с понедельника | 0.01 | A new life | starting over, from monday
Свадьба | | 0.008 | Wedding |
Сбережения | накопления, деньги | 0.008 | Saving money | savings, money
Счета | оплата счетов, квитанции | 0.008 | Paying bills | bills
Чтение | книги | 0.008 | Reading | books
Серьёзный разговор | разговор | 0.008 | A serious talk | difficult conversation, conversation
Бросить курить | курение | 0.008 | Quitting smoking | stop smoking
Путешествие | | 0.008 | Travel | trip
Вынести мусор | мусор | 0.008 | Taking out the rubbish | taking out the trash, rubbish, trash
Документы | | 0.006 | Paperwork | documents
Решения | решение | 0.006 | Decisions | decision
Встреча с друзьями | друзья | 0.006 | Seeing friends | friends
Стрижка | парикмахер | 0.005 | Haircut | hairdresser
Глажка | гладить | 0.005 | Ironing |
Налоги | | 0.004 | Taxes | tax return
Покупки | | 0.004 | Shopping |
Письма | ответ на письмо, почта | 0.004 | Answering emails | email, emails
Экзамены | сессия | 0.004 | Exams | exam
Дедлайн | | 0.004 | Deadline |
Хобби | | 0.004 | Hobby |
Будильник | | 0.004 | Alarm | snooze
Признание в любви | | 0.003 | Saying i love you | confession of love
"""

C7 = """
Лыжи | лыжные гонки, лыжный спорт | 0.3 | Skiing | cross-country skiing, ski
Хоккей | | 0.25 | Ice hockey | hockey
Фигурное катание | фигурка | 0.12 | Figure skating |
Биатлон | | 0.08 | Biathlon |
Сноуборд | | 0.06 | Snowboarding | snowboard
Коньки | конькобежный спорт, катание на коньках | 0.05 | Speed skating | skating, ice skating
Горные лыжи | горнолыжный спорт | 0.04 | Alpine skiing | downhill skiing
Бобслей | | 0.015 | Bobsleigh | bobsled
Керлинг | | 0.015 | Curling |
Санный спорт | санки, сани | 0.015 | Luge | sledging, sledding
Прыжки с трамплина | | 0.008 | Ski jumping |
Шорт-трек | | 0.006 | Short track |
Скелетон | | 0.004 | Skeleton |
Фристайл | | 0.004 | Freestyle skiing |
Снежки | игра в снежки | 0.004 | Snowball fight | snowballs
Хоккей с мячом | бенди | 0.003 | Bandy |
Лыжное двоеборье | двоеборье | 0.002 | Nordic combined |
Моржевание | зимнее плавание | 0.002 | Winter swimming | ice swimming
Подлёдная рыбалка | зимняя рыбалка | 0.002 | Ice fishing |
Ски-альпинизм | | 0.0015 | Ski mountaineering |
Ездовой спорт | гонки на собачьих упряжках | 0.0015 | Sled dog racing | dog sledding
Тюбинг | ватрушка | 0.0015 | Tubing | snow tubing
Сноукайтинг | | 0.0005 | Snowkiting |
Ледолазание | | 0.0005 | Ice climbing |
"""

BIRDS = ["птица", "птицы", "ворона", "голубь", "воробей", "орел", "курица", "пингвин", "страус", "попугай",
         "лебедь", "утка", "чайка", "феникс", "жар птица"]
EN_BIRDS = "bird, birds, crow, pigeon, sparrow, eagle, chicken, penguin, ostrich, parrot, swan, duck, seagull, phoenix, firebird"
NOT_CAPITAL = {
    "вашингтон": "это столица страны, а не штата; столица штата Вашингтон Олимпия",
    "нью йорк": "столица штата Нью-Йорк Олбани",
    "лос анджелес": "столица Калифорнии Сакраменто",
    "сан франциско": "столица Калифорнии Сакраменто",
    "сан диего": "столица Калифорнии Сакраменто",
    "чикаго": "столица Иллинойса Спрингфилд",
    "майами": "столица Флориды Таллахасси",
    "лас вегас": "столица Невады Карсон-Сити",
    "хьюстон": "столица Техаса Остин",
    "даллас": "столица Техаса Остин",
    "филадельфия": "столица Пенсильвании Гаррисберг",
    "сиэтл": "столица штата Вашингтон Олимпия",
    "детройт": "столица Мичигана Лансинг",
    "новый орлеан": "столица Луизианы Батон-Руж",
}
EN_NOT_CAPITAL = {
    "washington": "it is the capital of the country, not of a state; the capital of Washington State is Olympia",
    "washington dc": "it is the capital of the country, not of a state",
    "new york": "the capital of New York State is Albany",
    "los angeles": "the capital of California is Sacramento",
    "san francisco": "the capital of California is Sacramento",
    "san diego": "the capital of California is Sacramento",
    "chicago": "the capital of Illinois is Springfield",
    "miami": "the capital of Florida is Tallahassee",
    "las vegas": "the capital of Nevada is Carson City",
    "houston": "the capital of Texas is Austin",
    "dallas": "the capital of Texas is Austin",
    "philadelphia": "the capital of Pennsylvania is Harrisburg",
    "seattle": "the capital of Washington State is Olympia",
    "detroit": "the capital of Michigan is Lansing",
    "new orleans": "the capital of Louisiana is Baton Rouge",
}
FILM_WHY = {
    "гарри поттер": "уточните часть: миллиард собрали «Философский камень» и «Дары Смерти: Часть 2»",
    "властелин колец": "уточните часть: миллиард собрало только «Возвращение короля»",
    "пираты карибского моря": "уточните часть: миллиард собрали «Сундук мертвеца» и «На странных берегах»",
    "звездные войны": "уточните часть: миллиард собрали «Пробуждение силы», «Последние джедаи», «Скайуокер. Восход» и «Изгой-один»",
    "человек паук": "уточните часть: миллиард собрали «Нет пути домой», «Вдали от дома» и «Совершенно новый день»",
    "история игрушек": "уточните часть: миллиард собрали части 3, 4 и 5",
    "форсаж": "уточните часть: миллиард собрали «Форсаж 7» и «Форсаж 8»",
    "трансформеры": "уточните часть: миллиард собрали 3-я и 4-я части",
    "хоббит": "миллиард собрало только «Нежданное путешествие»",
    "железный человек": "миллиард собрала только третья часть",
    "шрек 2": "собрал меньше миллиарда",
    "оппенгеймер": "собрал меньше миллиарда",
    "матрица": "собрала меньше миллиарда",
    "интерстеллар": "собрал меньше миллиарда",
}
EN_FILM_WHY = {
    "harry potter": "which part? Philosopher's Stone and Deathly Hallows – Part 2 made a billion",
    "lord of the rings": "which part? Only The Return of the King made a billion",
    "pirates of the caribbean": "which part? Dead Man's Chest and On Stranger Tides made a billion",
    "star wars": "which part? The Force Awakens, The Last Jedi, The Rise of Skywalker and Rogue One made a billion",
    "spider man": "which part? No Way Home, Far From Home and Brand New Day made a billion",
    "toy story": "which part? Parts 3, 4 and 5 made a billion",
    "fast and furious": "which part? Furious 7 and The Fate of the Furious made a billion",
    "transformers": "which part? Parts 3 and 4 made a billion",
    "the hobbit": "only An Unexpected Journey made a billion",
    "iron man": "only Iron Man 3 made a billion",
    "shrek 2": "it made less than a billion",
    "oppenheimer": "it made less than a billion",
    "the matrix": "it made less than a billion",
    "interstellar": "it made less than a billion",
}
BALL_WHY = {"бильярд": "там шар, а не мяч", "боулинг": "там шар, а не мяч", "кегли": "там шар, а не мяч",
            "керлинг": "там камень, а не мяч", "хоккей": "там шайба; хоккей с мячом засчитывается",
            "бадминтон": "там волан, а не мяч", "петанк": "там металлические шары",
            "пейнтбол": "там стреляют шариками с краской"}
EN_BALL_WHY = {"billiards": "it is played with balls of a different kind: the prompt means a ball game",
               "pool": "it is played with balls of a different kind: the prompt means a ball game",
               "bowling": "a bowling ball, not a game ball", "curling": "it uses a stone",
               "ice hockey": "it uses a puck; bandy counts", "badminton": "it uses a shuttlecock",
               "petanque": "it uses metal boules", "paintball": "players shoot paint pellets"}
TREE_WHY = {"бамбук": "это трава, хоть и высокая", "бонсай": "это способ выращивать маленькие деревья, а не вид дерева",
            "малина": "это кустарник", "смородина": "это кустарник", "крыжовник": "это кустарник",
            "роза": "это кустарник"}
EN_TREE_WHY = {"bamboo": "it is a grass, however tall", "bonsai": "it is a way of growing small trees, not a kind of tree",
               "raspberry": "it is a shrub", "currant": "it is a shrub", "gooseberry": "it is a shrub", "rose": "it is a shrub"}

rare = [
    prompt("d2r1", "Назовите дерево", "Вид или род", ["дерево", "деревья"], R1, 0.0005,
           list(TREE_WHY) + ["куст", "кустарник", "лес", "ветка"],
           {"c": "Драконово дерево", "why": "его красная смола называется «кровью дракона»"},
           hint="Засчитывать виды и роды деревьев, в том числе плодовые (яблоня, вишня) и пальмы. Кустарники (малина, смородина, роза) и травы (бамбук) не засчитывать.",
           why=TREE_WHY,
           en={"text": "Name a tree", "note": "A species or genus",
               "hint": "Count species and genera of trees, including fruit trees (apple, cherry) and palms. Do not count shrubs (raspberry, currant, rose) or grasses (bamboo).",
               "strip": "tree, trees, the, a", "reject": ", ".join(list(EN_TREE_WHY) + ["bush", "shrub", "forest", "branch"]),
               "why": EN_TREE_WHY, "golden": "its red resin is called \"dragon's blood\""}),
    prompt("d2r2", "Назовите фильм, который собрал в кино больше 1 млрд долларов", "Мировые сборы, с переизданиями",
           ["фильм", "кино"], R2, 0.0005,
           list(FILM_WHY),
           {"c": "Джокер (2019)", "why": "первый фильм с рейтингом R (до 17 лет только со взрослыми), который собрал больше миллиарда долларов"},
           hint="Засчитывать фильмы с мировыми кассовыми сборами больше 1 млрд долларов с учётом переизданий (Box Office Mojo, английская Википедия «List of highest-grossing films»). Если игрок назвал франшизу без части, а миллиард собрали не все части, не засчитывать. Фильмы ниже порога («Шрек 2», «Оппенгеймер», «Матрица») не засчитывать.",
           why=FILM_WHY,
           en={"text": "Name a film that made more than $1 billion at the box office", "note": "Worldwide, re-releases included",
               "hint": "Count films with a worldwide gross over $1 billion including re-releases (Box Office Mojo, Wikipedia \"List of highest-grossing films\"). A franchise without a part does not count when not every part made a billion. Films below the line (Shrek 2, Oppenheimer, The Matrix) do not count.",
               "strip": "film, movie, the", "reject": ", ".join(EN_FILM_WHY), "why": EN_FILM_WHY,
               "golden": "the first R-rated film to make more than a billion dollars"}),
    prompt("d2r3", "Назовите женское или мужское имя на букву «М»", "Полное или краткое", ["имя"], R3, 0.0005,
           [],
           {"c": "Миранда", "why": "как личное имя его впервые придумал Шекспир для героини «Бури»"},
           hint="Засчитывать личные имена на букву М из любых языков и культур, полные и краткие (Маша = Мария). Фамилии, прозвища и имена, которые начинаются не на М (Митя = Дмитрий), не засчитывать.",
           en={"text": "Name a first name starting with M", "note": "Full or short form",
               "hint": "Count first names starting with M from any language or culture, full or short (Masha = Maria). Surnames, nicknames and names that do not start with M do not count.",
               "strip": "name, the", "golden": "Shakespeare was the first to use it as a first name, for the heroine of The Tempest"}),
    prompt("d2r4", "Назовите столицу штата США", "Город, а не штат", ["город", "столица", "штат"], R4, 0.0005,
           list(NOT_CAPITAL),
           {"c": "Монтпилиер", "why": "столица Вермонта, самая маленькая по населению столица штата в США и единственная, где нет ни McDonald's, ни Starbucks"},
           hint="Засчитывать только 50 столиц штатов США. Вашингтон (округ Колумбия) столица страны, а не штата. Крупные города, которые не столицы (Нью-Йорк, Лос-Анджелес, Чикаго, Майами, Хьюстон), не засчитывать.",
           why=NOT_CAPITAL,
           en={"text": "Name a US state capital", "note": "The city, not the state",
               "hint": "Count only the 50 US state capitals. Washington, D.C. is the capital of the country, not of a state. Big cities that are not capitals (New York, Los Angeles, Chicago, Miami, Houston) do not count.",
               "strip": "city, capital, state, the", "reject": ", ".join(EN_NOT_CAPITAL), "why": EN_NOT_CAPITAL,
               "golden": "the capital of Vermont, the least populous state capital in the US and the only one with neither a McDonald's nor a Starbucks"}),
    prompt("d2r5", "Назовите вид спорта, в котором играют мячом", "", ["спорт", "вид спорта", "игра"], R5, 0.0005,
           list(BALL_WHY),
           {"c": "Сепактакрау", "why": "мяч плетут из ротанга и бьют ногами через сетку; по-английски игру зовут «волейболом ногами»"},
           hint="Засчитывать виды спорта и игры с мячом (футбол, теннис, гольф, водное поло, лапта, вышибалы). Где шар, шайба, камень или волан (бильярд, боулинг, хоккей с шайбой, керлинг, бадминтон), не засчитывать.",
           why=BALL_WHY,
           en={"text": "Name a sport played with a ball", "hint": "Count sports and games played with a ball (football, tennis, golf, water polo, dodgeball). Where it is a puck, a stone, a shuttlecock or a bowling or billiard ball (ice hockey, curling, badminton, bowling, pool), it does not count.",
               "strip": "sport, game, the", "reject": ", ".join(EN_BALL_WHY), "why": EN_BALL_WHY,
               "golden": "the ball is woven from rattan and kicked over a net; in English it is called \"kick volleyball\""}),
    prompt("d2r6", "Назовите художника или художницу", "Любой страны и эпохи", ["художник", "художница"], R6, 0.0005,
           ["роден"],
           {"c": "Пиросмани", "why": "по легенде он влюбился в актрису Маргариту и засыпал цветами площадь перед её домом; из этой истории выросла песня «Миллион алых роз»"},
           hint="Засчитывать живописцев и графиков любой страны и эпохи, включая иллюстраторов и уличных художников (Бэнкси). Только скульпторов и архитекторов (Роден) не засчитывать.",
           why={"роден": "скульптор, а не художник"},
           en={"text": "Name a painter", "note": "Any country, any era",
               "hint": "Count painters and graphic artists of any country and era, including illustrators and street artists (Banksy). Sculptors and architects only (Rodin) do not count.",
               "strip": "painter, artist, the", "reject": "rodin", "why": {"rodin": "a sculptor, not a painter"},
               "golden": "legend says he fell in love with the actress Margarita and covered the square in front of her house with flowers; the story became the song \"A Million Scarlet Roses\""}),
    prompt("d2r7", "Назовите то, у чего есть крылья, кроме птиц", "", [], R7, 0.0005,
           BIRDS,
           {"c": "Ника Самофракийская", "why": "крылатую статую богини победы нашли в 1863 году, с 1884 года она стоит в Лувре"},
           hint="Засчитывать всё, у чего есть крылья в прямом или переносном смысле, кроме птиц: насекомые, летучие мыши, самолёты, мельницы, ангелы, драконы, крылья носа, крыло здания или машины, крылатые статуи. Птиц (ворона, пингвин, курица) не засчитывать.",
           why={b: "это птица" for b in BIRDS},
           en={"text": "Name something with wings that is not a bird",
               "hint": "Count anything with wings, literal or figurative, except birds: insects, bats, planes, windmills, angels, dragons, the wings of the nose, a wing of a building or a car, winged statues. Birds (crow, penguin, chicken) do not count.",
               "strip": "the, a", "reject": EN_BIRDS, "why": {b.strip(): "it is a bird" for b in EN_BIRDS.split(",")},
               "golden": "the winged statue of the goddess of victory was found in 1863 and has stood in the Louvre since 1884"}),
]

common = [
    prompt("d2c1", "Назовите то, что можно найти под диваном", "", [], C1, 0.002, ["диван"],
           en={"text": "Name something you might find under the sofa", "reject": "sofa, couch"}),
    prompt("d2c2", "Назовите книгу, которую проходят в школе", "", ["книга", "роман", "повесть"], C2, 0.002, ["учебник"],
           hint="Засчитывать художественные книги, которые проходят на уроках литературы в России или других странах.",
           why={"учебник": "имеется в виду художественная книга"},
           en={"text": "Name a book people study at school", "strip": "book, novel, the",
               "hint": "Count works of literature studied in literature lessons in Russia or other countries.",
               "reject": "textbook", "why": {"textbook": "a work of literature is meant"}}),
    prompt("d2c3", "Назовите то, что бывает мягким", "", [], C3, 0.002, [],
           en={"text": "Name something that can be soft"}),
    prompt("d2c4", "Назовите композитора", "", ["композитор"], C4, 0.002, [],
           hint="Засчитывать всех, кто сочинял музыку: композиторов любой эпохи и жанра, авторов песен и музыки к фильмам (Ханс Циммер, Пахмутова), рок- и джазовых музыкантов, которые писали свою музыку (Курёхин, Цой). Не засчитывать только исполнителей, которые сами музыку не сочиняли.",
           en={"text": "Name a composer", "strip": "composer, the",
               "hint": "Count anyone who composed music: composers of any era and genre, songwriters, film composers (Hans Zimmer), rock and jazz musicians who wrote their own music. Only performers who never composed do not count."}),
    prompt("d2c5", "Назовите то, что едят с чаем", "", [], C5, 0.002, ["чай", "вода"],
           en={"text": "Name something people eat with tea", "reject": "tea, water"}),
    prompt("d2c6", "Назовите то, что люди откладывают на потом", "", [], C6, 0.002, [],
           en={"text": "Name something people put off until later"}),
    prompt("d2c7", "Назовите зимний вид спорта", "", ["спорт", "вид спорта"], C7, 0.002, [],
           en={"text": "Name a winter sport", "strip": "sport, the"}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 2, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day2.json (written by scripts/gen_day2.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
