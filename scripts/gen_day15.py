"""Generate content/days/day15.json and content/en/day15_en.txt (game day 15, 2027-01-04).

Usage (from the project folder):
    python scripts/gen_day15.py content/days/day15.json content/en/day15_en.txt
    python scripts/add_en.py content/days/day15.json content/en/day15_en.txt
    python scripts/verify_day.py content/days/day15.json

Shares are eyeball estimates (unverified). Golden facts checked on Wikipedia 2027-01-01 (URL above each rare prompt).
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


# ---------------- d15r1 volcano ----------------
# Golden: en.wikipedia.org/wiki/1815_eruption_of_Mount_Tambora, lead (read 2027-01-01): "...lowered global temperatures
# in an event sometimes known as the Year Without a Summer in 1816"; § "Disruption of global temperatures":
# "global temperatures cooled by 0.53 °C".
R1 = """
Везувий | | 0.2 | Vesuvius |
Эйяфьядлайёкюдль | эйяфятлайокудль, эйяфьядлайокудль, эйяфьятлайокудль, эйяфьядлайёкюдль | 0.12 | Eyjafjallajökull | eyjafjallajokull
Этна | | 0.08 | Etna | mount etna, aetna
Фудзияма | фудзи, гора фудзи, фудзи сан | 0.07 | Mount Fuji | fuji, fujiyama
Ключевская сопка | ключевской | 0.05 | Klyuchevskaya Sopka | klyuchevskoy
Кракатау | кракатоа | 0.05 | Krakatoa | krakatau
Эльбрус | | 0.03 | Elbrus | mount elbrus
Килиманджаро | | 0.03 | Kilimanjaro | mount kilimanjaro
Сент-Хеленс | святой елены, сент хеленс | 0.03 | Mount St. Helens | st helens, mount saint helens
Йеллоустон | йеллоустоун, йеллоустонский вулкан | 0.02 | Yellowstone Caldera | yellowstone
Толбачик | | 0.02 | Tolbachik |
Шивелуч | | 0.02 | Shiveluch | sheveluch
Безымянный | | 0.015 | Bezymianny | bezymyanny
Авачинская сопка | авачинский | 0.015 | Avachinsky | avacha
Мауна-Лоа | мауна лоа | 0.012 | Mauna Loa |
Килауэа | килауэя | 0.012 | Kilauea |
Стромболи | | 0.012 | Stromboli |
Пинатубо | | 0.006 | Pinatubo |
Гекла | | 0.006 | Hekla |
Катла | | 0.004 | Katla |
Попокатепетль | попокатепель | 0.006 | Popocatépetl | popocatepetl
Орисаба | | 0.003 | Pico de Orizaba | orizaba
Мерапи | | 0.004 | Merapi |
Тейде | | 0.004 | Teide | mount teide
Корякская сопка | корякский | 0.004 | Koryaksky | koryaksky volcano
Бромо | | 0.003 | Bromo | mount bromo
Сакурадзима | | 0.003 | Sakurajima |
Эребус | | 0.003 | Erebus | mount erebus
Мон-Пеле | монпеле, пеле | 0.003 | Mount Pelée | mont pelee, pelee
Мутновская сопка | мутновский | 0.003 | Mutnovsky | mutnovsky volcano
Карымская сопка | карымский | 0.003 | Karymsky | karymsky volcano
Котопахи | | 0.003 | Cotopaxi |
Вулькано | | 0.003 | Vulcano |
Нирагонго | | 0.002 | Nyiragongo |
Мауна-Кеа | мауна кеа | 0.002 | Mauna Kea |
Ареналь | | 0.002 | Arenal |
Тамбора | | 0.001 | Tambora | mount tambora
Майон | | 0.001 | Mayon | mount mayon
Агунг | | 0.001 | Agung | mount agung
Ол-Доиньо-Ленгаи | ол дойньо ленгаи | 0.001 | Ol Doinyo Lengai |
Ясур | | 0.0008 | Yasur | mount yasur
Таал | | 0.0008 | Taal |
Семеру | | 0.0008 | Semeru |
Рейнир | | 0.0008 | Mount Rainier | rainier
Шаста | | 0.0008 | Mount Shasta | shasta
Ушковский | | 0.0006 | Ushkovsky |
Ильинский | | 0.0006 | Ilyinsky |
Менделеева | вулкан менделеева | 0.0005 | Mendeleev Volcano | mendeleev
Тятя | | 0.0005 | Tyatya | tyatya volcano
Ласкар | | 0.0005 | Lascar |
Санта-Мария | | 0.0005 | Santa María | santa maria volcano
Фогу | | 0.0004 | Fogo |
Косигуина | | 0.0003 | Cosigüina | cosiguina
"""

# ---------------- d15r2 unisex name ----------------
# Golden: en.wikipedia.org/wiki/Evelyn_Gardner § Life (read 2027-01-01): the couple "quickly became known" among
# their friends as "He-Evelyn" and "She-Evelyn"; Gardner married Evelyn Waugh on 27 June 1928.
R2 = """
Саша | александр, александра, санёк, сашка | 0.25 | Sasha | alexander, alexandra, alex
Женя | евгений, евгения, жека | 0.15 | Zhenya | evgeny, evgenia, eugene
Валя | валентин, валентина | 0.07 | Valya | valentine, valentin
Шура | | 0.04 | Shura |
Слава | вячеслав, станислав, ярослав | 0.03 | Slava | vyacheslav
Алекс | | 0.02 | Alex |
Крис | кристиан | 0.018 | Chris | christian
Сэм | сэмми | 0.012 | Sam | sammy
Ким | | 0.01 | Kim |
Джордан | | 0.01 | Jordan |
Тейлор | | 0.01 | Taylor |
Мишель | | 0.01 | Michel | michele
Дана | | 0.008 | Dana |
Морган | | 0.006 | Morgan |
Энди | | 0.006 | Andy |
Робин | | 0.005 | Robin |
Эшли | | 0.005 | Ashley |
Джейми | | 0.005 | Jamie |
Тони | | 0.005 | Toni | tony
Чарли | | 0.005 | Charlie |
Рене | | 0.005 | René | rene
Кай | | 0.005 | Kai |
Ники | | 0.008 | Nikki | nicky
Джесси | | 0.004 | Jesse | jessie
Сидни | | 0.004 | Sidney | sydney
Ли | | 0.004 | Lee |
Пэт | | 0.004 | Pat |
Кэмерон | | 0.004 | Cameron |
Лесли | | 0.004 | Leslie |
Мики | | 0.004 | Micky | mickey
Терри | | 0.003 | Terry |
Джо | | 0.003 | Jo |
Райли | | 0.003 | Riley |
Дэни | дэнни | 0.003 | Danny | dani
Квинн | | 0.002 | Quinn |
Вивиан | | 0.002 | Vivian |
Кэрол | | 0.002 | Carol |
Эвелин | ивлин, эвелина | 0.001 | Evelyn |
Шелли | | 0.001 | Shelley |
Шеннон | | 0.001 | Shannon |
Эйвери | | 0.0008 | Avery |
Харпер | | 0.0008 | Harper |
Ремингтон | | 0.0003 | Remington |
Шейн | | 0.0005 | Shane |
"""

# ---------------- d15r3 space film ----------------
# Golden: en.wikipedia.org/wiki/A_Trip_to_the_Moon § Themes (read 2027-01-01): the 1902 film "is sometimes described as
# the first science fiction film."
R3 = """
Интерстеллар | | 0.2 | Interstellar |
Звёздные войны | звездные войны, star wars | 0.15 | Star Wars |
Гравитация | | 0.08 | Gravity |
Марсианин | | 0.07 | The Martian | martian
Космическая одиссея 2001 года | 2001 год космическая одиссея, космическая одиссея, 2001 космическая одиссея | 0.06 | 2001: A Space Odyssey | 2001 a space odyssey, 2001
Аватар | | 0.05 | Avatar |
Солярис | | 0.04 | Solaris |
Чужой | | 0.03 | Alien |
Дюна | | 0.03 | Dune |
Пятый элемент | | 0.03 | The Fifth Element | fifth element
Кин-дза-дза | кин дза дза | 0.03 | Kin-dza-dza! | kin dza dza
Аполлон 13 | аполлон-13 | 0.02 | Apollo 13 |
Стражи Галактики | | 0.02 | Guardians of the Galaxy |
Звёздный путь | звездный путь, star trek | 0.02 | Star Trek |
Армагеддон | | 0.015 | Armageddon |
Пассажиры | | 0.015 | Passengers |
Вызов | | 0.012 | The Challenge |
Салют-7 | салют 7 | 0.012 | Salyut-7 | salyut 7
Время первых | | 0.012 | The Age of Pioneers | spacewalker
ВАЛЛ-И | валли, wall-e | 0.012 | WALL-E | wall e
Прометей | | 0.012 | Prometheus |
Чужие | | 0.01 | Aliens |
Через тернии к звёздам | через тернии к звездам | 0.008 | Through Thorns to the Stars | per aspera ad astra
Звёздный десант | звездный десант | 0.008 | Starship Troopers |
К звёздам | ад астра, к звездам | 0.006 | Ad Astra |
Спутник | | 0.006 | Sputnik |
Луна 2112 | луна | 0.006 | Moon |
Сквозь горизонт событий | горизонт событий, event horizon | 0.004 | Event Horizon |
Аэлита | | 0.004 | Aelita | aelita queen of mars
Планета бурь | | 0.004 | Planet of Storms |
Звёздные врата | звездные врата | 0.004 | Stargate |
Туманность Андромеды | | 0.003 | Andromeda Nebula | the andromeda nebula
Первый человек | | 0.003 | First Man |
Миссия на Марс | | 0.003 | Mission to Mars |
Красная планета | | 0.003 | Red Planet |
Светило | пекло | 0.002 | Sunshine |
Флэш Гордон | | 0.002 | Flash Gordon |
Путешествие на Луну | полёт на луну, le voyage dans la lune | 0.001 | A Trip to the Moon | le voyage dans la lune
Тёмная звезда | темная звезда | 0.001 | Dark Star |
Тишина в космосе | молчаливый бег | 0.0005 | Silent Running | silent running
"""

# ---------------- d15r4 berry ----------------
# Golden: en.wikipedia.org/wiki/Banana, lead (read 2027-01-01): "A banana is an elongated, edible fruit that is
# botanically a berry".
R4 = """
Клубника | | 0.17 | Strawberry |
Малина | | 0.14 | Raspberry |
Вишня | | 0.08 | Cherry |
Черника | | 0.07 | Blueberry | bilberry
Смородина | чёрная смородина, красная смородина, черная смородина | 0.06 | Currant | blackcurrant, redcurrant
Земляника | | 0.05 | Wild strawberry | woodland strawberry
Крыжовник | | 0.04 | Gooseberry |
Клюква | | 0.04 | Cranberry |
Ежевика | | 0.03 | Blackberry |
Брусника | | 0.03 | Lingonberry | cowberry
Облепиха | | 0.03 | Sea buckthorn |
Голубика | | 0.025 | Blueberry | highbush blueberry
Виноград | | 0.025 | Grape | grapes
Арбуз | | 0.02 | Watermelon |
Черешня | | 0.012 | Sweet cherry |
Рябина | | 0.012 | Rowan | rowanberry
Калина | | 0.012 | Viburnum | guelder rose
Шиповник | | 0.01 | Rosehip | rose hip
Арония | черноплодка, черноплодная рябина | 0.01 | Chokeberry | aronia
Морошка | | 0.008 | Cloudberry |
Жимолость | | 0.008 | Honeysuckle berry | honeyberry
Ирга | | 0.006 | Serviceberry | juneberry
Костяника | | 0.006 | Stone bramble | arctic bramble
Шелковица | тутовник, тутовая ягода | 0.006 | Mulberry |
Черёмуха | черемуха | 0.006 | Bird cherry |
Кизил | | 0.006 | Cornelian cherry | dogwood
Боярышник | | 0.005 | Hawthorn |
Терновник | тёрн, терн | 0.005 | Blackthorn | sloe
Годжи | | 0.005 | Goji | goji berry, wolfberry
Киви | | 0.004 | Kiwi | kiwifruit
Физалис | | 0.004 | Physalis | cape gooseberry
Барбарис | | 0.004 | Barberry |
Бузина | | 0.004 | Elderberry | elder
Виктория | | 0.003 | Victoria (garden strawberry) | victoria
Асаи | | 0.002 | Açaí | acai
Актинидия | | 0.002 | Actinidia | hardy kiwi
Лимонник | | 0.002 | Schisandra |
Можжевельник | можжевеловая ягода | 0.002 | Juniper berry | juniper
Банан | | 0.001 | Banana |
Вороника | | 0.001 | Crowberry |
Куманика | | 0.0005 | Dewberry |
Мирт | | 0.0005 | Myrtle berry | myrtle
Бойзенберри | | 0.0005 | Boysenberry |
Логанберри | | 0.0003 | Loganberry |
Княженика | | 0.002 | Arctic raspberry | arctic raspberry berry
"""

# ---------------- d15r5 something with wheels besides cars ----------------
# Golden: en.wikipedia.org/wiki/Wheeled_luggage § Features > Wheels (read 2027-01-01): "Bernard D. Sadow developed the
# first commercial rolling suitcase ..." (1970; patent 1972).
R5 = """
Велосипед | вело | 0.2 | Bicycle | bike, cycle
Самокат | | 0.1 | Scooter | kick scooter
Поезд | вагон, электричка, электропоезд | 0.08 | Train | railway carriage, carriage
Мотоцикл | мопед, байк | 0.08 | Motorcycle | motorbike, moped
Коляска | детская коляска | 0.06 | Pram | stroller, pushchair, buggy
Тележка | тележка для покупок, тачка | 0.05 | Trolley | cart, shopping cart
Трактор | | 0.05 | Tractor |
Скейтборд | скейт | 0.04 | Skateboard | skate
Самолёт | самолет | 0.03 | Aeroplane | airplane, plane
Роликовые коньки | ролики, роллеры | 0.03 | Roller skates | rollerblades, roller blades
Телега | | 0.025 | Cart | wagon
Инвалидное кресло | инвалидная коляска, кресло-каталка | 0.02 | Wheelchair |
Трамвай | | 0.02 | Tram | streetcar
Карета | | 0.02 | Carriage | coach
Офисное кресло | кресло на колёсиках, компьютерное кресло | 0.015 | Office chair | swivel chair
Мотороллер | скутер | 0.01 | Scooter (motor) | moped scooter
Трёхколёсный велосипед | трехколесный велосипед, трицикл | 0.01 | Tricycle |
Паровоз | локомотив | 0.01 | Steam locomotive | locomotive
Чёртово колесо | колесо обозрения | 0.008 | Ferris wheel |
Сумка на колёсах | сумка на колесах | 0.006 | Wheeled bag | trolley bag
Квадроцикл | | 0.006 | Quad bike | atv
Экскаватор | | 0.006 | Excavator |
Комбайн | | 0.006 | Combine harvester | harvester
Лонгборд | | 0.006 | Longboard |
Сегвей | | 0.006 | Segway |
Гироскутер | | 0.006 | Hoverboard | gyroscooter
Беговел | | 0.006 | Balance bike | strider
Пушка | орудие | 0.006 | Cannon | gun carriage
Троллейбус | | 0.005 | Trolleybus |
Моноколесо | | 0.005 | Unicycle | electric unicycle
Газонокосилка | | 0.005 | Lawn mower | lawnmower
Дорожный каток | каток | 0.005 | Road roller | steamroller
Мотоблок | | 0.004 | Walk-behind tractor | rototiller
Бронетранспортёр | бтр, бронетранспортер | 0.004 | Armoured personnel carrier | apc
Повозка | арба | 0.004 | Wagon | horse wagon
Дрезина | | 0.003 | Handcar | draisine
Рикша | велорикша | 0.003 | Rickshaw |
Сервировочный столик | сервировочный стол | 0.002 | Serving trolley | tea trolley
Гольфкар | гольф-кар | 0.002 | Golf cart | golf buggy
Чемодан | чемодан на колёсах, чемодан на колесах | 0.002 | Suitcase | wheeled suitcase, rolling suitcase
Кран на колёсах | автокран | 0.002 | Mobile crane | wheel crane
"""

# ---------------- d15r6 Red Data Book of Russia animal ----------------
# Golden: ru.wikipedia.org/wiki/Русская_выхухоль § «Статус популяции и охрана» (read 2027-01-01): «занесённый в Красную
# книгу России с категорией 1 ... реликтовый вид»; «К 2020 году в природе осталось всего около 6000 выхухолей,
# сконцентрированных исключительно в России».
R6 = """
Амурский тигр | тигр, уссурийский тигр, уссурийский | 0.22 | Amur tiger | siberian tiger, tiger
Дальневосточный леопард | леопард, амурский леопард | 0.12 | Amur leopard | far eastern leopard, leopard
Снежный барс | ирбис, снежный леопард | 0.08 | Snow leopard | irbis
Белый медведь | | 0.05 | Polar bear |
Зубр | | 0.05 | European bison | wisent, bison
Орлан-белохвост | орлан | 0.03 | White-tailed eagle | sea eagle
Стерх | сибирский журавль | 0.02 | Siberian crane | siberian white crane
Манул | | 0.02 | Pallas's cat | manul
Белогрудый медведь | гималайский медведь | 0.02 | Asian black bear | himalayan bear
Беркут | | 0.015 | Golden eagle |
Морж | | 0.01 | Walrus |
Калан | морская выдра, морской бобр | 0.01 | Sea otter |
Сайгак | сайга | 0.01 | Saiga antelope | saiga
Чёрный аист | черный аист | 0.01 | Black stork |
Балобан | | 0.01 | Saker falcon |
Белуга | | 0.02 | Beluga sturgeon | beluga
Русский осётр | осетр, осётр | 0.015 | Russian sturgeon | sturgeon
Кавказский леопард | переднеазиатский леопард | 0.01 | Caucasian leopard | persian leopard
Жук-олень | | 0.008 | Stag beetle |
Амурский горал | горал | 0.006 | Amur goral | goral
Аполлон | бабочка аполлон | 0.006 | Apollo butterfly | apollo
Дрофа | | 0.006 | Great bustard |
Лошадь Пржевальского | | 0.006 | Przewalski's horse | przewalski horse
Кулан | | 0.006 | Kulan | asiatic wild ass, onager
Фламинго | | 0.003 | Flamingo |
Розовый пеликан | | 0.004 | Great white pelican | pink pelican
Кудрявый пеликан | | 0.004 | Dalmatian pelican |
Стрепет | | 0.004 | Little bustard |
Скопа | | 0.004 | Osprey |
Дальневосточная черепаха | китайский трионикс | 0.004 | Chinese softshell turtle | far eastern softshell turtle
Джейран | | 0.004 | Goitered gazelle | jeyran
Дзерен | монгольская газель | 0.004 | Mongolian gazelle | dzeren
Гепард | | 0.004 | Cheetah |
Японский журавль | уссурийский журавль | 0.003 | Red-crowned crane | japanese crane
Чёрный гриф | черный гриф | 0.003 | Cinereous vulture | black vulture
Харза | желтогорлая куница | 0.003 | Yellow-throated marten | kharza
Калуга | | 0.004 | Kaluga | kaluga sturgeon
Орёл-могильник | орел могильник, могильник | 0.003 | Eastern imperial eagle | imperial eagle
Песец командорский | командорский песец, голубой песец | 0.002 | Commander Islands arctic fox | arctic fox
Красотел пахучий | красотел | 0.002 | Ground beetle (Calosoma sycophanta) | calosoma
Амурский осётр | амурский осетр | 0.002 | Amur sturgeon |
Колпица | | 0.002 | Spoonbill |
Орлан-долгохвост | | 0.002 | Pallas's fish eagle |
Выхухоль | русская выхухоль | 0.001 | Russian desman | desman
Уссурийский когтистый тритон | уссурийский тритон, когтистый тритон | 0.001 | Ussuri clawed newt | clawed newt
Жук-отшельник | | 0.001 | Hermit beetle |
Дозорщик-император | дозорщик | 0.001 | Emperor dragonfly | emperor
Альпийская розалия | розалия альпийская, розалия | 0.001 | Rosalia longicorn | alpine longhorn
Пчела-плотник | | 0.001 | Carpenter bee | violet carpenter bee
Жемчужница | | 0.0008 | Pearl mussel |
"""

# ---------------- d15r7 Russian-language rock band ----------------
# Golden: ru.wikipedia.org/wiki/Калинов_мост_(группа) § История, 1980-е (read 2027-01-01): «Название «Калинов мост»
# ... на одной из первых репетиций группы предложила девушка Дмитрия Ревякина Ольга, ставшая впоследствии его женой»;
# ru.wikipedia.org/wiki/Калинов_мост, lead: «мост через реку Смородину в русских сказках и былинах, соединяющий мир живых
# и мир мёртвых».
R7 = """
Кино | группа кино | 0.22 | Kino | kino band
Ария | | 0.08 | Aria |
Алиса | | 0.08 | Alisa | alisa band
ДДТ | ddt | 0.08 | DDT |
Наутилус Помпилиус | наутилус | 0.06 | Nautilus Pompilius | nautilus
Сплин | | 0.05 | Splean | splin
Машина времени | | 0.05 | Mashina Vremeni | time machine
Агата Кристи | | 0.05 | Agata Kristi | agatha christie
Король и Шут | киш | 0.04 | Korol i Shut | king and jester
Чайф | | 0.04 | Chaif | chaif band
Би-2 | би 2, b-2 | 0.035 | Bi-2 | bi 2
Ленинград | | 0.03 | Leningrad |
Мумий Тролль | | 0.03 | Mumiy Troll |
Гражданская оборона | гроб | 0.03 | Grazhdanskaya Oborona | civil defense
Аквариум | | 0.03 | Aquarium | akvarium
Пикник | | 0.02 | Piknik | picnic
Сектор газа | | 0.02 | Sektor Gaza | gas sector
Любэ | | 0.02 | Lube | lyube
Звери | | 0.012 | Zveri |
Lumen | люмен | 0.012 | Lumen |
Ногу свело! | ногу свело | 0.007 | Nogu Svelo! | nogu svelo
Нервы | | 0.01 | Nervy |
Несчастный случай | | 0.006 | Neschastny Sluchay |
Чиж и Co | чиж | 0.006 | Chizh & Co | chizh
Крематорий | | 0.006 | Crematorium |
Анимал ДжаZ | анимал джаз | 0.006 | Animal Jazz | animal jaz
Ночные снайперы | | 0.006 | Night Snipers |
Уматурман | | 0.005 | Umaturman |
Louna | луна | 0.005 | Louna |
Смысловые галлюцинации | | 0.005 | Smyslovye Gallyutsinatsii |
Браво | | 0.005 | Bravo |
Наив | | 0.005 | Naive | naiv
Тараканы! | тараканы | 0.005 | Tarakany! | tarakany
7Б | семь б | 0.005 | 7B | 7b
Ундервуд | | 0.005 | Underwood |
Звуки Му | | 0.005 | Zvuki Mu |
Сурганова и Оркестр | сурганова | 0.004 | Surganova and Orchestra | surganova
Порнофильмы | | 0.004 | Pornofilmy |
Воскресение | | 0.004 | Voskresenie | resurrection
Зоопарк | | 0.004 | Zoopark |
Мастер | | 0.004 | Master |
Мельница | | 0.004 | Melnitsa |
Запрещённые барабанщики | запрещенные барабанщики | 0.004 | Zapreshchennye Barabanshchiki |
Кукрыниксы | | 0.004 | Kukryniksy |
Ю-Питер | ю питер | 0.004 | U-Piter | u piter
Рондо | | 0.003 | Rondo |
Чёрный кофе | черный кофе | 0.003 | Chyorny Kofe | black coffee
Пилот | | 0.003 | Pilot |
Tequilajazzz | текиладжаззз, текила джаз | 0.003 | Tequilajazzz | tequila jazz
Нау | | 0.003 | Nau |
Бригада С | | 0.003 | Brigada S |
Сбитый лётчик | сбитый летчик | 0.002 | Sbity Lyotchik |
Крылья | | 0.002 | Krylia |
Эпидемия | | 0.002 | Epidemia |
Бахыт-Компот | бахыт компот | 0.002 | Bakhyt-Kompot |
Неприкасаемые | | 0.002 | Neprikasaemye |
Калинов Мост | | 0.001 | Kalinov Most |
Странные игры | | 0.001 | Strannye Igry |
Вежливый отказ | | 0.001 | Vezhlivy Otkaz |
"""

# ---------------- common ----------------
C1 = """
Работают на огороде | огород, грядки, копают, сажают, полют, копаются в земле, садят, сажают картошку, пашут | 0.3 | Work in the vegetable garden | gardening, garden, dig, plant
Жарят шашлык | шашлыки, шашлык, жарят мясо, мангал, барбекю | 0.2 | Grill kebabs | barbecue, bbq, grill
Отдыхают | отдых, отдыхать, расслабляются, ничего не делают | 0.08 | Relax | rest
Поливают | полив, поливать грядки, поливают огород, поливают цветы | 0.05 | Water the plants | watering
Собирают урожай | урожай, собирают ягоды, собирают овощи | 0.04 | Harvest | pick vegetables
Косят траву | косят, газон, стригут газон | 0.03 | Mow the lawn | mowing
Ухаживают за цветами | цветы, клумба, сажают цветы | 0.015 | Tend the flowers | flowers
Строят | строительство, стройка, строят дом | 0.02 | Build | building
Ремонтируют | ремонт, чинят, ремонтируют дом | 0.02 | Repair things | repairs
Загорают | загар | 0.012 | Sunbathe | sunbathing
Купаются | купание, плавают | 0.015 | Swim |
Парятся в бане | баня, парятся | 0.012 | Use the sauna | banya, sauna
Варят варенье | варенье | 0.012 | Make jam | jam
Консервируют | закатки, заготовки, закрывают банки, соленья | 0.012 | Preserve food | canning
Читают | чтение, книги | 0.01 | Read | reading
Играют в бадминтон | бадминтон, волейбол, играют в карты | 0.01 | Play games | badminton
Готовят | готовка, варят | 0.01 | Cook | cooking
Рыбачат | рыбалка | 0.008 | Fish | fishing
Собирают грибы | грибы | 0.008 | Pick mushrooms | mushrooms
Пьют чай | чай, чаепитие | 0.008 | Drink tea | tea
Пилят дрова | дрова, колют дрова, рубят дрова | 0.006 | Chop wood | firewood
Красят забор | красят, красят заборы | 0.006 | Paint the fence | painting
Спят | сон, отсыпаются | 0.006 | Sleep |
Принимают гостей | гости, встречают гостей | 0.005 | Host guests | guests
Топят печь | печка, печь | 0.005 | Light the stove | stove
Жгут мусор | сжигают мусор, костёр, костер | 0.004 | Burn rubbish | bonfire
Играют с детьми | дети, детские игры | 0.004 | Play with the children | children
Пьют | выпивают, пьют пиво | 0.004 | Drink | drink beer
Катаются на велосипеде | велосипед | 0.003 | Ride bicycles | cycling
Смотрят на звёзды | смотрят на звезды, звёзды | 0.002 | Stargaze | stars
Ловят комаров | комары, отбиваются от комаров | 0.001 | Fight mosquitoes | swat mosquitoes
"""

C2 = """
Бременские музыканты | | 0.2 | The Bremen Town Musicians | bremen town musicians, town musicians of bremen
Белоснежка | белоснежка и семь гномов | 0.13 | Snow White | snow white and the seven dwarfs
Золушка | | 0.1 | Cinderella |
Красная Шапочка | красная шапка | 0.1 | Little Red Riding Hood | red riding hood
Гензель и Гретель | гензель и грета, ганс и гретель | 0.1 | Hansel and Gretel |
Спящая красавица | шиповничек, шиповник | 0.05 | Sleeping Beauty | briar rose
Рапунцель | | 0.05 | Rapunzel |
Румпельштильцхен | румпельштильцхен, румпельштильцхен | 0.04 | Rumpelstiltskin |
Волк и семеро козлят | волк и семь козлят, семеро козлят | 0.04 | The Wolf and the Seven Young Kids | seven little kids
Храбрый портняжка | храбрый портной, отважный портняжка | 0.03 | The Brave Little Tailor | valiant little tailor
Король-лягушонок | железный генрих, король лягушонок, царевна лягушка | 0.03 | The Frog King | frog prince, iron henry
Госпожа Метелица | госпожа метель, матушка метелица, бабушка метелица | 0.03 | Mother Holle | mrs holle, frau holle
Горшочек каши | волшебный горшочек, горшок каши | 0.02 | Sweet Porridge | the magic porridge pot
Мальчик-с-пальчик | мальчик с пальчик, большой палец | 0.015 | Tom Thumb | thumbling
Золотой гусь | | 0.012 | The Golden Goose |
Рыбак и его жена | рыбак и рыбка | 0.012 | The Fisherman and His Wife |
Эльфы и сапожник | маленькие человечки, сапожник и эльфы | 0.01 | The Elves and the Shoemaker | the elves
Семь воронов | | 0.01 | The Seven Ravens |
Сказка о том, кто ходил страху учиться | страху учиться | 0.008 | The Story of the Youth Who Went Forth to Learn What Fear Was | the youth who went forth to learn what fear was
Король Дроздобород | дроздобород | 0.008 | King Thrushbeard |
Умная Эльза | | 0.006 | Clever Elsie |
Гусятница | гусятница у колодца, девочка-гусятница | 0.006 | The Goose Girl | goose girl
Шесть лебедей | | 0.006 | The Six Swans |
Звёздные талеры | звездные талеры | 0.004 | The Star Money | star-money
Золотая птица | | 0.004 | The Golden Bird |
Три пера | | 0.003 | The Three Feathers |
Двенадцать братьев | | 0.003 | The Twelve Brothers |
Жених-разбойник | жених разбойник | 0.003 | The Robber Bridegroom |
Три пряхи | | 0.003 | The Three Spinners |
Белая змея | | 0.002 | The White Snake |
Хижина в лесу | домик в лесу | 0.001 | The Hut in the Forest |
Дружба кошки и мыши | кошка и мышка | 0.001 | Cat and Mouse in Partnership |
"""

C3 = """
Машину | машина, автомобиль, авто, тачку, транспорт, легковушку | 0.35 | A car | car, vehicle
Инструменты | инструмент, ключи, молоток, отвёртки, отвертки | 0.15 | Tools | tool, wrenches
Шины | колёса, колеса, резина, покрышки, запаску, шины и диски, зимнюю резину | 0.1 | Tyres | tires, wheels
Хлам | барахло, ненужные вещи, мусор, рухлядь | 0.05 | Junk | rubbish, clutter
Соленья | консервы, закатки, банки, заготовки, варенье | 0.05 | Pickles | preserves, canned food, jars
Велосипед | велики, велосипеды | 0.04 | Bicycle | bike, bikes
Старые вещи | старьё, старье, ненужное, старую мебель | 0.04 | Old things | old stuff
Запчасти | детали, автозапчасти, запчасть | 0.04 | Spare parts | car parts
Картошку | картошка, овощи, картофель | 0.03 | Potatoes | vegetables
Канистру | бензин, топливо, канистры, масло | 0.03 | Petrol can | petrol, fuel, jerry can
Мотоцикл | мото, мопед | 0.02 | Motorcycle | motorbike
Садовый инвентарь | лопаты, грабли, лопату, инвентарь | 0.015 | Garden tools | spades, rakes
Лодку | лодка | 0.01 | A boat | boat
Аккумулятор | акб | 0.008 | Battery | car battery
Лыжи | коньки | 0.006 | Skis | sledges, skates
Краску | краска, лаки | 0.005 | Paint |
Мебель | диван, шкаф | 0.005 | Furniture |
Дрова | | 0.005 | Firewood |
Верстак | | 0.004 | Workbench |
Домкрат | | 0.004 | Jack | car jack
Гвозди и шурупы | гвозди, шурупы | 0.004 | Nails and screws | nails
Самогон | алкоголь, спиртное | 0.004 | Moonshine | alcohol
Бочки | бочку, бочка | 0.002 | Barrels | barrel
Коляску | детская коляска | 0.002 | Pram | stroller
Компрессор | | 0.003 | Compressor |
Ёлку | елку, искусственную ёлку, новогодние украшения | 0.002 | Christmas tree | decorations
Сварочный аппарат | сварка | 0.002 | Welder | welding machine
Радио | магнитофон | 0.001 | Radio |
"""

C4 = """
Ванильное | ваниль, ванильный | 0.3 | Vanilla | vanilla ice cream
Шоколадное | шоколад, шоколадный | 0.22 | Chocolate | chocolate ice cream
Клубничное | клубника, клубничный | 0.12 | Strawberry |
Сливочное | сливки, сливочный | 0.08 | Cream | creamy
Пломбир | | 0.05 | Plombir | plombir ice cream
Фисташковое | фисташка, фисташковый | 0.05 | Pistachio |
Крем-брюле | крем брюле | 0.04 | Crème brûlée | creme brulee
Карамельное | карамель, карамельный | 0.03 | Caramel |
Кофейное | кофе, кофейный | 0.015 | Coffee |
Банановое | банан, банановый | 0.012 | Banana |
Лимонное | лимон, лимонный | 0.012 | Lemon |
Малиновое | малина, малиновый | 0.012 | Raspberry |
Мятное | мята, мятный, мятный шоколад | 0.012 | Mint | mint chocolate
Вишнёвое | вишня, вишневое, вишнёвый | 0.01 | Cherry |
Ореховое | орех, орехи, ореховый | 0.01 | Nut | hazelnut, walnut
Кокосовое | кокос, кокосовый | 0.01 | Coconut |
Манго | | 0.006 | Mango |
Чизкейк | | 0.005 | Cheesecake |
Сгущённое молоко | сгущёнка, сгущенка, сгущенное молоко | 0.005 | Condensed milk |
Солёная карамель | соленая карамель | 0.005 | Salted caramel |
Черничное | черника, черничный | 0.005 | Blueberry |
Печенье | орео, печенье со сливками | 0.005 | Cookies and cream | oreo
Чёрная смородина | черная смородина, смородина | 0.004 | Blackcurrant | currant
Персиковое | персик, персиковый | 0.004 | Peach |
Йогуртовое | йогурт, йогуртовый | 0.004 | Yoghurt | yogurt
Тирамису | | 0.004 | Tiramisu |
Ананасовое | ананас, ананасовый | 0.003 | Pineapple |
Матча | зелёный чай, зеленый чай | 0.003 | Matcha | green tea
Арахисовое | арахис, арахисовая паста | 0.003 | Peanut | peanut butter
Дынное | дыня | 0.003 | Melon |
Арбузное | арбуз | 0.002 | Watermelon |
Халва | | 0.002 | Halva |
Лавандовое | лаванда | 0.002 | Lavender |
Ром с изюмом | ромовый изюм | 0.002 | Rum raisin |
"""

C5 = """
Холодильник | холодильник пустой | 0.15 | Fridge | refrigerator
Кошелёк | кошелек, бумажник, портмоне | 0.12 | Wallet | purse
Стакан | рюмка, бокал, кружка | 0.06 | Glass | cup
Голова | | 0.05 | Head |
Бутылка | | 0.05 | Bottle |
Тарелка | | 0.04 | Plate | dish
Карман | карманы | 0.04 | Pocket |
Желудок | живот | 0.03 | Stomach |
Коробка | ящик | 0.03 | Box |
Комната | | 0.03 | Room |
Дом | | 0.03 | House | home
Квартира | | 0.02 | Flat | apartment
Шкаф | | 0.02 | Wardrobe | cupboard
Банка | | 0.02 | Jar | can
Чашка | | 0.02 | Mug |
Слова | слово, обещания, обещание, разговор | 0.02 | Words | promises
Сумка | рюкзак | 0.02 | Bag |
Улица | | 0.02 | Street |
Страница | лист, лист бумаги | 0.015 | Page | sheet
Бак | топливный бак, бензобак | 0.01 | Tank | fuel tank
Кастрюля | | 0.01 | Saucepan | pot
Ведро | | 0.01 | Bucket |
Зал | аудитория, стадион, зрительный зал | 0.01 | Hall | auditorium
Стол | | 0.01 | Table | desk
Полка | | 0.01 | Shelf |
Бассейн | | 0.006 | Swimming pool | pool
Город | | 0.005 | City |
Мешок | | 0.005 | Sack |
Автобус | | 0.004 | Bus |
Космос | | 0.004 | Space | outer space
Баллон | | 0.003 | Cylinder | gas cylinder
Сердце | | 0.01 | Heart |
"""

C6 = """
Чеширский кот | чеширский, кот | 0.25 | Cheshire Cat | cheshire
Белый Кролик | кролик, белый заяц | 0.2 | White Rabbit | rabbit
Шляпник | безумный шляпник, болванщик, шляпа | 0.12 | Mad Hatter | hatter, the hatter
Червонная Королева | королева, красная королева, королева червей, красная королева | 0.08 | Queen of Hearts | red queen
Гусеница | синяя гусеница, голубая гусеница | 0.05 | Caterpillar | blue caterpillar
Мартовский Заяц | мартовский кролик, заяц | 0.05 | March Hare |
Соня | | 0.03 | Dormouse |
Герцогиня | | 0.03 | Duchess |
Додо | птица додо | 0.02 | Dodo |
Червонный Король | король, король червей | 0.02 | King of Hearts |
Труляля и Траляля | труляля, траляля, твидлди и твидлдам, твидлдам, твидлди | 0.02 | Tweedledum and Tweedledee | tweedledee, tweedledum
Шалтай-Болтай | шалтай болтай, шалтай | 0.015 | Humpty Dumpty |
Мышь | | 0.012 | The Mouse | mouse
Червонный Валет | валет, валет червей | 0.012 | Knave of Hearts | knave
Черепаха Квази | черепаха | 0.012 | Mock Turtle |
Грифон | | 0.01 | Gryphon | griffin
Белая Королева | | 0.01 | White Queen |
Кухарка | повариха | 0.005 | The Cook | cook
Кошка Дина | дина | 0.005 | Dinah |
Билл | ящерица билл, ящерица | 0.004 | Bill the Lizard | bill
Герцог | | 0.003 | The Duke |
Морж | морж и плотник | 0.003 | The Walrus | walrus and carpenter
Попугай Лори | лори, попугай | 0.002 | Lory | lorikeet
Белый Рыцарь | | 0.002 | White Knight |
Орлёнок Эд | эд, орленок | 0.001 | Eaglet |
Утёнок | утенок, утка | 0.002 | The Duck | duck
"""

C7 = """
Бриллиантовая рука | | 0.22 | The Diamond Arm | diamond arm
Ирония судьбы | ирония судьбы или с лёгким паром, ирония судьбы или с легким паром | 0.12 | The Irony of Fate | irony of fate
Операция «Ы» | операция ы, операция ы и другие приключения шурика, шурик | 0.1 | Operation Y | operation y and other adventures of shurik
Кавказская пленница | кавказская пленница или новые приключения шурика | 0.1 | Kidnapping, Caucasian Style | the caucasian captive
Иван Васильевич меняет профессию | иван васильевич | 0.08 | Ivan Vasilievich Changes Profession | ivan vasilyevich
Джентльмены удачи | | 0.06 | Gentlemen of Fortune |
Служебный роман | | 0.06 | Office Romance | office romance
Мимино | | 0.04 | Mimino |
Любовь и голуби | | 0.04 | Love and Doves |
Карнавальная ночь | | 0.03 | Carnival Night |
Осенний марафон | | 0.03 | Autumn Marathon |
Афоня | | 0.02 | Afonya |
Покровские ворота | | 0.02 | The Pokrovsky Gate | pokrovsky gate
Чародеи | | 0.02 | The Sorcerers | charodei
Невероятные приключения итальянцев в России | приключения итальянцев в россии | 0.015 | The Incredible Adventures of Italians in Russia | italians in russia
Двенадцать стульев | 12 стульев | 0.015 | The Twelve Chairs | 12 chairs
Весёлые ребята | веселые ребята | 0.012 | Jolly Fellows | the jolly fellows
Волга-Волга | волга волга | 0.012 | Volga-Volga |
Тот самый Мюнхгаузен | мюнхгаузен | 0.012 | The Very Same Munchausen | munchausen
Кин-дза-дза! | кин-дза-дза, кин дза дза | 0.01 | Kin-dza-dza! | kin dza dza
Большая перемена | | 0.01 | The Big Break |
Полосатый рейс | | 0.01 | Striped Trip | the striped voyage
Старики-разбойники | старики разбойники | 0.008 | Old Robbers | the old bandits
Зигзаг удачи | | 0.008 | Zigzag of Fortune |
Цирк | | 0.006 | Circus | the circus
Гараж | | 0.006 | The Garage | garage
Формула любви | | 0.006 | The Formula of Love |
Не может быть! | не может быть | 0.006 | It Can't Be! | it cant be
Здравствуйте, я ваша тётя! | здравствуйте я ваша тётя, я ваша тётя | 0.006 | Hello, I'm Your Aunt! | im your aunt
Свадьба в Малиновке | | 0.006 | The Wedding in Malinovka | wedding in malinovka
Человек с бульвара Капуцинов | | 0.004 | The Man from Boulevard des Capucines |
Блондинка за углом | | 0.004 | The Blonde around the Corner |
Тридцать три | 33 | 0.004 | Thirty-Three | 33
Добро пожаловать, или Посторонним вход воспрещён | добро пожаловать | 0.004 | Welcome, or No Trespassing |
Девушка без адреса | | 0.003 | The Girl Without an Address |
Женатый холостяк | | 0.003 | The Married Bachelor |
Забытая мелодия для флейты | | 0.003 | A Forgotten Tune for the Flute |
"""

# ---------------- rejects ----------------
VOLC_WHY = {
    "эверест": "это обычная горная вершина, а не вулкан",
    "монблан": "это обычная горная вершина, а не вулкан",
    "гейзер": "это горячий источник, а не вулкан",
    "помпеи": "это древний город",
    "вулкан": "назовите конкретный вулкан",
    "белуха": "это обычная горная вершина, а не вулкан",
}
EN_VOLC_WHY = {
    "everest": "an ordinary mountain, not a volcano", "mont blanc": "an ordinary mountain, not a volcano",
    "geyser": "a hot spring, not a volcano", "pompeii": "an ancient city", "volcano": "name a specific volcano",
}
NAME_WHY = {
    "иван": "мужское имя, женской формы у него нет",
    "дмитрий": "мужское имя, женской формы у него нет",
    "мария": "женское имя, мужской формы у него нет",
    "анна": "женское имя, мужской формы у него нет",
    "имя": "назовите конкретное имя",
}
EN_NAME_WHY = {
    "ivan": "a male name with no female form", "dmitry": "a male name with no female form",
    "maria": "a female name with no male form", "anna": "a female name with no male form",
    "name": "name a specific name",
}
SPACE_WHY = {
    "терминатор": "действие происходит на Земле",
    "назад в будущее": "действие происходит на Земле, а не в космосе",
    "матрица": "действие происходит на Земле и в виртуальном мире",
    "мстители": "основное действие происходит на Земле",
    "гарри поттер": "действие происходит на Земле",
    "чебурашка": "действие происходит на Земле",
}
EN_SPACE_WHY = {
    "the terminator": "it is set on Earth", "back to the future": "it is set on Earth, not in space",
    "the matrix": "it is set on Earth and in a virtual world", "avengers": "most of the action is on Earth",
    "harry potter": "it is set on Earth",
}
BERRY_WHY = {
    "яблоко": "это плод дерева, а не ягода",
    "груша": "это плод дерева, а не ягода",
    "слива": "это плод дерева, а не ягода",
    "персик": "это косточковый плод дерева, а не ягода",
    "огурец": "это овощ",
    "ананас": "это тропический плод, а не ягода",
    "лимон": "это цитрусовый плод, а не ягода",
    "гриб": "это гриб, а не ягода",
}
EN_BERRY_WHY = {
    "apple": "a tree fruit, not a berry", "pear": "a tree fruit, not a berry", "plum": "a tree fruit, not a berry",
    "peach": "a stone fruit, not a berry", "cucumber": "a vegetable", "pineapple": "a tropical fruit, not a berry",
    "lemon": "a citrus fruit, not a berry",
}
WHEEL_WHY = {
    "автомобиль": "автомобили в задании не считаются",
    "автобус": "автобусы в задании не считаются",
    "грузовик": "грузовики в задании не считаются",
    "легковая машина": "легковые автомобили в задании не считаются",
    "машина": "автомобили в задании не считаются",
    "такси": "легковые автомобили в задании не считаются",
    "лодка": "у лодки нет колёс",
    "сани": "у саней полозья, а не колёса",
    "танк": "танк движется на гусеницах",
    "лыжи": "у лыж нет колёс",
}
EN_WHEEL_WHY = {
    "car": "cars do not count", "bus": "buses do not count", "lorry": "lorries do not count",
    "truck": "trucks do not count", "taxi": "cars do not count", "boat": "a boat has no wheels",
    "sledge": "a sledge has runners, not wheels", "tank": "a tank runs on tracks", "skis": "skis have no wheels",
}
RED_WHY = {
    "панда": "в России не обитает",
    "слон": "в России не обитает",
    "лев": "в России не обитает",
    "кенгуру": "в России не обитает",
    "бурый медведь": "этот вид в Красную книгу России не внесён",
    "волк": "этот вид в Красную книгу России не внесён",
    "лиса": "этот вид в Красную книгу России не внесён",
    "динозавр": "вымершие в древности виды в Красную книгу не вносят",
    "животное": "назовите конкретный вид",
}
EN_RED_WHY = {
    "panda": "it does not live in Russia", "elephant": "it does not live in Russia", "lion": "it does not live in Russia",
    "kangaroo": "it does not live in Russia", "brown bear": "this species is not in the Russian Red Data Book",
    "wolf": "this species is not in the Russian Red Data Book", "fox": "this species is not in the Russian Red Data Book",
    "dinosaur": "long-extinct species are not in the Red Data Book", "animal": "name a specific species",
}
ROCK_WHY = {
    "виктор цой": "назовите группу, а не исполнителя",
    "сергей шнуров": "назовите группу, а не исполнителя",
    "битлз": "это не русскоязычная группа",
    "queen": "это не русскоязычная группа",
    "rammstein": "это не русскоязычная группа",
    "руки вверх": "это поп-группа, а не рок-группа",
    "ласковый май": "это поп-группа, а не рок-группа",
    "океан эльзы": "группа поёт на украинском, а не на русском",
}
EN_ROCK_WHY = {
    "viktor tsoi": "name a band, not a solo artist", "sergey shnurov": "name a band, not a solo artist",
    "the beatles": "not a Russian-language band", "queen": "not a Russian-language band",
    "rammstein": "not a Russian-language band", "ruki vverkh": "a pop group, not a rock band",
    "okean elzy": "the band sings in Ukrainian, not in Russian",
}

rare = [
    prompt("d15r1", "Назовите вулкан", "Действующий или потухший", ["вулкан", "гора"], R1, 0.0005,
           list(VOLC_WHY),
           {"c": "Тамбора", "why": "после его извержения 1815 года на Земле похолодало, и 1816-й назвали годом без лета"},
           hint="Засчитывать любые вулканы мира, действующие, спящие и потухшие, в том числе супервулканы и кальдеры (Йеллоустон). Название без слова «вулкан» засчитывать. Обычные горные вершины, гейзеры и города не засчитывать.",
           why=VOLC_WHY,
           en={"text": "Name a volcano", "note": "Active or extinct",
               "hint": "Count any volcano in the world, active, dormant or extinct, including supervolcanoes and calderas (Yellowstone). The name alone is fine without the word volcano. Ordinary mountains, geysers and cities do not count.",
               "strip": "volcano, mount, mt, the", "reject": ", ".join(EN_VOLC_WHY), "why": EN_VOLC_WHY,
               "golden": "its 1815 eruption cooled the planet, and 1816 became known as the Year Without a Summer"}),
    prompt("d15r2", "Назовите имя, которое бывает и мужским, и женским", "Полное или краткое, любого языка", ["имя"], R2, 0.0005,
           list(NAME_WHY),
           {"c": "Эвелин", "why": "писатель Ивлин Во женился на Ивлин Гарднер, и друзья звали их «Ивлин-он» и «Ивлин-она»"},
           hint="Засчитывать имена, которые носят и мужчины, и женщины: полные и краткие, русские (Саша, Женя, Валя) и иностранные (Алекс, Джордан, Тейлор). Имя, которое почти всегда мужское или почти всегда женское, засчитывать только если в источниках оно встречается в обеих формах.",
           why=NAME_WHY,
           en={"text": "Name a name that can be both male and female", "note": "Full or short, any language",
               "hint": "Count names borne by both men and women: full or short, Russian (Sasha, Zhenya, Valya) and foreign (Alex, Jordan, Taylor). A name that is almost always male or always female counts only if it is really used for both.",
               "strip": "name, the", "reject": ", ".join(EN_NAME_WHY), "why": EN_NAME_WHY,
               "golden": "the writer Evelyn Waugh married Evelyn Gardner, and their friends called them He-Evelyn and She-Evelyn"}),
    prompt("d15r3", "Назовите фильм, действие которого происходит в космосе", "Хотя бы бо́льшая часть действия: в космосе или на другой планете",
           ["фильм"], R3, 0.0005,
           list(SPACE_WHY),
           {"c": "Путешествие на Луну", "why": "этот фильм 1902 года иногда называют первым научно-фантастическим фильмом в истории"},
           hint="Засчитывать фильмы, большая часть действия которых происходит в космосе, на космическом корабле, станции или на другой планете или Луне (Аватар, Дюна, Кин-дза-дза). Фильмы, где в космосе проходит лишь короткий эпизод, не засчитывать. Мультфильмы засчитывать.",
           why=SPACE_WHY,
           en={"text": "Name a film set in space", "note": "At least most of the action: in space or on another planet",
               "hint": "Count films where most of the action takes place in space, on a spacecraft or station, or on another planet or the Moon (Avatar, Dune, Kin-dza-dza). Films with only a short space scene do not count. Animated films count.",
               "strip": "film, movie, the", "reject": ", ".join(EN_SPACE_WHY), "why": EN_SPACE_WHY,
               "golden": "this 1902 film is sometimes described as the first science fiction film ever made"}),
    prompt("d15r4", "Назовите ягоду", "В бытовом смысле: лесную, садовую или заморскую", ["ягода", "ягоды"], R4, 0.0005,
           list(BERRY_WHY),
           {"c": "Банан", "why": "в ботанике банан считается ягодой"},
           hint="Засчитывать ягоды в бытовом смысле: лесные, садовые и заморские (клубника, вишня, арбуз, годжи). Ботанические ягоды, которые в быту зовут плодом (банан, киви), засчитывать. Яблоки, груши, сливы, овощи и грибы не засчитывать.",
           why=BERRY_WHY,
           en={"text": "Name a berry", "note": "In the everyday sense: wild, garden or exotic",
               "hint": "Count berries in the everyday sense: wild, garden and exotic (strawberry, cherry, watermelon, goji). Botanical berries usually called fruit (banana, kiwi) count. Apples, pears, plums, vegetables and mushrooms do not count.",
               "strip": "berry, berries, the", "reject": ", ".join(EN_BERRY_WHY), "why": EN_BERRY_WHY,
               "golden": "in botany a banana is a berry"}),
    prompt("d15r5", "Назовите то, у чего есть колёса, кроме автомобилей", "Легковые, грузовики и автобусы не считаются",
           ["колёса", "колеса", "на колёсах", "на колесах"], R5, 0.0005,
           list(WHEEL_WHY),
           {"c": "Чемодан", "why": "чемодан на колёсиках придумали только в 1970 году: американец Бернард Садоу сделал первую коммерческую модель"},
           hint="Засчитывать всё, что ездит или катится на колёсах: велосипеды, поезда, самолёты (шасси), тележки, кресла, спортивный инвентарь, сельхозтехнику, чемоданы. Легковые, грузовики и автобусы не засчитывать; троллейбус засчитывать. Вещи без колёс (лодки, сани, танки на гусеницах) не засчитывать.",
           why=WHEEL_WHY,
           en={"text": "Name something that has wheels, other than cars", "note": "Cars, lorries and buses do not count",
               "hint": "Count anything that rolls on wheels: bicycles, trains, aeroplanes (landing gear), trolleys, chairs, sports gear, farm machines, suitcases. Cars, lorries and buses do not count; a trolleybus counts. Things without wheels (boats, sledges, tracked tanks) do not count.",
               "strip": "wheels, wheeled, with wheels, the, a", "reject": ", ".join(EN_WHEEL_WHY), "why": EN_WHEEL_WHY,
               "golden": "the wheeled suitcase appeared only in 1970, when Bernard Sadow built the first commercial one"}),
    prompt("d15r6", "Назовите животное из Красной книги России", "Любой класс, любая редакция книги", ["животное", "краснокнижное"], R6, 0.0005,
           list(RED_WHY),
           {"c": "Выхухоль", "why": "реликтовый вид: к 2020 году в природе осталось около 6000 выхухолей, и живут они только в России"},
           hint="Засчитывать виды животных, занесённые в Красную книгу Российской Федерации в любой редакции (млекопитающие, птицы, рыбы, насекомые и другие). Обычные виды и виды, которых в России нет, не засчитывать. Региональные красные книги не считать; если вид есть и в федеральной, засчитывать.",
           why=RED_WHY,
           en={"text": "Name an animal in the Red Data Book of Russia", "note": "Any class, any edition of the book",
               "hint": "Count animal species listed in the Red Data Book of the Russian Federation in any edition (mammals, birds, fish, insects and others). Common species and species absent from Russia do not count. Regional red books do not count unless the species is also in the federal one.",
               "strip": "animal, the", "reject": ", ".join(EN_RED_WHY), "why": EN_RED_WHY,
               "golden": "a relict species: by 2020 only about 6,000 were left in the wild, all of them in Russia"}),
    prompt("d15r7", "Назовите русскоязычную рок-группу", "Группа, а не сольный исполнитель; любого года", ["группа", "рок-группа", "рок группа"], R7, 0.0005,
           list(ROCK_WHY),
           {"c": "Калинов Мост", "why": "название предложила девушка Дмитрия Ревякина: в русских сказках и былинах Калинов мост через реку Смородину соединяет мир живых и мир мёртвых"},
           hint="Засчитывать рок-группы (в том числе панк, металл, альтернативу), которые поют преимущественно по-русски, любого года и любой страны (Би-2). Сольных исполнителей и поп-группы не засчитывать. Если название группы совпадает с именем человека, засчитывать, когда ясно, что речь о группе.",
           why=ROCK_WHY,
           en={"text": "Name a Russian-language rock band", "note": "A band, not a solo artist; any year",
               "hint": "Count rock bands (including punk, metal and alternative) that sing mostly in Russian, of any year and any country (Bi-2). Solo artists and pop groups do not count.",
               "strip": "band, group, rock band, the", "reject": ", ".join(EN_ROCK_WHY), "why": EN_ROCK_WHY,
               "golden": "the name came from Dmitry Revyakin's girlfriend: in Russian fairy tales and byliny the Kalinov Bridge over the river Smorodina links the world of the living and the world of the dead"}),
]

common = [
    prompt("d15c1", "Назовите то, чем занимаются на даче", "", [], C1, 0.002, [],
           en={"text": "Name something people do at the dacha"}),
    prompt("d15c2", "Назовите сказку братьев Гримм", "", ["сказка"], C2, 0.002,
           ["русалочка", "снежная королева", "кот в сапогах", "колобок", "три поросёнка", "щелкунчик"],
           hint="Засчитывать сказки, вошедшие в сборник братьев Гримм «Детские и домашние сказки», в том числе те, что известны и в версии Перро (Золушка, Красная Шапочка, Спящая красавица). Сказки Андерсена, Перро без версии Гримм и народные не засчитывать.",
           why={"русалочка": "это сказка Андерсена", "снежная королева": "это сказка Андерсена",
                "кот в сапогах": "это сказка Шарля Перро", "колобок": "это русская народная сказка",
                "три поросёнка": "это английская народная сказка", "щелкунчик": "это сказка Гофмана"},
           en={"text": "Name a fairy tale by the Brothers Grimm", "strip": "tale, fairy tale, the",
               "hint": "Count tales from the Grimms' Children's and Household Tales, including those also known in a Perrault version (Cinderella, Little Red Riding Hood, Sleeping Beauty). Andersen tales and folk tales do not count.",
               "reject": "the little mermaid, the snow queen, puss in boots",
               "why": {"the little mermaid": "a tale by Andersen", "the snow queen": "a tale by Andersen",
                       "puss in boots": "a tale by Charles Perrault"}}),
    prompt("d15c3", "Назовите то, что хранят в гараже", "", [], C3, 0.002, [],
           en={"text": "Name something people keep in a garage"}),
    prompt("d15c4", "Назовите вкус мороженого", "", ["мороженое", "мороженого", "вкус"], C4, 0.002, [],
           en={"text": "Name an ice cream flavour", "strip": "ice cream, flavour, flavor, the"}),
    prompt("d15c5", "Назовите то, что бывает пустым", "", [], C5, 0.002, [],
           en={"text": "Name something that can be empty"}),
    prompt("d15c6", "Назовите героя «Алисы в Стране чудес», кроме самой Алисы", "Книги или экранизации", ["герой", "персонаж"], C6, 0.002,
           ["алиса", "карлсон", "буратино"],
           hint="Засчитывать персонажей книги Льюиса Кэрролла и её экранизаций, в том числе героев продолжения «Алиса в Зазеркалье» (Труляля и Траляля, Шалтай-Болтай). Саму Алису и героев других книг не засчитывать.",
           why={"алиса": "самую Алису называть не нужно", "карлсон": "это герой другой книги", "буратино": "это герой другой книги"},
           en={"text": "Name a character from Alice's Adventures in Wonderland, other than Alice herself", "note": "Books or film versions",
               "strip": "character, the", "hint": "Count characters from Lewis Carroll's book and its adaptations, including the sequel Through the Looking-Glass (Tweedledum and Tweedledee, Humpty Dumpty). Alice herself and characters of other books do not count.",
               "reject": "alice, peter pan", "why": {"alice": "name a character other than Alice", "peter pan": "a character of another book"}}),
    prompt("d15c7", "Назовите советскую кинокомедию", "Фильм, снятый в СССР", ["фильм", "комедия"], C7, 0.002,
           ["ширли-мырли", "один дома", "брат"],
           hint="Засчитывать комедийные фильмы и телефильмы, снятые в СССР до 1991 года, включая лирические комедии и трагикомедии (Осенний марафон, Служебный роман). Фильмы, снятые после распада СССР, зарубежные и драмы не засчитывать.",
           why={"ширли-мырли": "снят в России после распада СССР", "один дома": "это американский фильм", "брат": "это российская драма 1997 года"},
           en={"text": "Name a Soviet comedy film", "note": "A film made in the USSR", "strip": "film, movie, comedy, the",
               "hint": "Count comedy films and TV films made in the USSR before 1991, including romantic comedies and tragicomedies (Autumn Marathon, Office Romance). Films made after the USSR, foreign films and dramas do not count.",
               "reject": "shirli-myrli, home alone", "why": {"shirli-myrli": "made in Russia after the USSR collapsed", "home alone": "an American film"}}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 15, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day15.json (written by scripts/gen_day15.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
