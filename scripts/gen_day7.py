"""Generate content/days/day7.json and content/en/day7_en.txt (game day 7, 2026-12-27) from content/drafts/day08_draft.md.

Usage (from the project folder):
    python scripts/gen_day7.py content/days/day7.json content/en/day7_en.txt
    python scripts/add_en.py content/days/day7.json content/en/day7_en.txt
    python scripts/verify_day.py content/days/day7.json

Prompts: docs/PLAN_DAYS_3_12.md § "Day 7" (country day: R1 = country of the Americas). Mixed category order
(CATEGORIES § 7 p. 1), no two prompts of one category next to each other:
    rare:   d7r1 ТРИВИА созвездие | d7r2 МИР страна Америки | d7r3 ЕДА выпечка или десерт с городом, страной
            или регионом | d7r4 ЭКРАН видеоигра | d7r5 СЛОВО слово из языков коренных народов Америки |
            d7r6 СПОРТ шахматист или шахматистка | d7r7 ТО ЧТО в форме звезды
    common: d7c1 ЕДА едят руками | d7c2 КУЛЬТУРА музей | d7c3 ОПЫТ подарок, который никто не хочет |
            d7c4 МИР столица европейской страны | d7c5 КУЛЬТУРА певец или певица | d7c6 БЫТ прихожая |
            d7c7 ТО ЧТО пушистое
The two «star» prompts (r1, r7) and the two «Americas» prompts (r2, r5) are kept apart.

Wording change: d7r3 plan text «... в названии которого есть город или страна» -> «... город, страна или регион»:
Аляска (draft's own example), Шварцвальд, Баскония, Тироль are regions, a real ambiguity.
d7r2 has 35 answers (the closed set of independent states of the Americas), below the usual 40.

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


# ---------------- d7r1 constellation (ТРИВИА) ----------------
# All 88 IAU constellations (en.wikipedia.org/wiki/IAU_designated_constellations); Russian names from memory (unverified).
# Golden: https://en.wikipedia.org/wiki/Mensa_(constellation) (read 2026-12-21): "The faintest constellation in the
# night sky recognized by the IAU"; "created by Nicolas-Louis de Lacaille ... in honor of Table Mountain, a South
# African mountain overlooking Cape Town, near the location of Lacaille's observatory".
R1 = """
Большая Медведица | | 0.24 | Ursa Major | great bear
Орион | | 0.12 | Orion |
Малая Медведица | | 0.1 | Ursa Minor | little bear, lesser bear
Кассиопея | | 0.07 | Cassiopeia |
Лев | | 0.03 | Leo |
Скорпион | | 0.03 | Scorpius | scorpio, scorpion
Лебедь | | 0.025 | Cygnus | swan
Андромеда | | 0.025 | Andromeda |
Близнецы | | 0.02 | Gemini | twins
Дева | | 0.02 | Virgo |
Овен | | 0.015 | Aries |
Телец | | 0.015 | Taurus |
Рак | | 0.012 | Cancer |
Весы | | 0.012 | Libra |
Стрелец | | 0.012 | Sagittarius |
Козерог | | 0.012 | Capricornus | capricorn
Водолей | | 0.012 | Aquarius |
Рыбы | | 0.012 | Pisces |
Южный Крест | | 0.012 | Crux | southern cross
Пегас | | 0.01 | Pegasus |
Дракон | | 0.01 | Draco | dragon
Персей | | 0.008 | Perseus |
Геркулес | | 0.008 | Hercules |
Лира | | 0.008 | Lyra | lyre
Змееносец | | 0.008 | Ophiuchus | serpent bearer
Большой Пёс | большой пес | 0.006 | Canis Major | great dog
Орёл | орел | 0.005 | Aquila | eagle
Малый Пёс | малый пес | 0.004 | Canis Minor | little dog, lesser dog
Цефей | кефей | 0.004 | Cepheus |
Волопас | | 0.004 | Boötes | bootes, herdsman
Возничий | | 0.004 | Auriga | charioteer
Феникс | | 0.004 | Phoenix |
Гончие Псы | | 0.003 | Canes Venatici | hunting dogs
Северная Корона | | 0.003 | Corona Borealis | northern crown
Дельфин | | 0.003 | Delphinus | dolphin
Гидра | | 0.003 | Hydra |
Кит | | 0.003 | Cetus | whale
Единорог | | 0.003 | Monoceros | unicorn
Центавр | кентавр | 0.003 | Centaurus | centaur
Южная Корона | | 0.002 | Corona Australis | southern crown
Заяц | | 0.002 | Lepus | hare
Голубь | | 0.002 | Columba | dove
Ворон | | 0.002 | Corvus | crow
Волк | | 0.002 | Lupus | wolf
Жираф | | 0.002 | Camelopardalis | giraffe
Рысь | | 0.002 | Lynx |
Лисичка | | 0.0015 | Vulpecula | little fox
Ящерица | | 0.0015 | Lacerta | lizard
Хамелеон | | 0.0015 | Chamaeleon | chameleon
Павлин | | 0.0015 | Pavo | peacock
Тукан | | 0.0015 | Tucana | toucan
Журавль | | 0.001 | Grus | crane
Змея | | 0.001 | Serpens | serpent
Райская Птица | | 0.001 | Apus | bird of paradise
Летучая Рыба | | 0.001 | Volans | flying fish
Золотая Рыба | | 0.001 | Dorado | swordfish
Южная Рыба | | 0.001 | Piscis Austrinus | southern fish
Муха | | 0.001 | Musca | fly
Стрела | | 0.001 | Sagitta | arrow
Треугольник | | 0.001 | Triangulum | triangle
Малый Лев | | 0.001 | Leo Minor | lesser lion, little lion
Южный Треугольник | | 0.0007 | Triangulum Australe | southern triangle
Волосы Вероники | | 0.0008 | Coma Berenices | berenice's hair
Эридан | | 0.0008 | Eridanus |
Киль | | 0.0008 | Carina | keel
Чаша | | 0.0008 | Crater | cup
Часы | | 0.0008 | Horologium | clock
Микроскоп | | 0.0008 | Microscopium | microscope
Телескоп | | 0.0008 | Telescopium | telescope
Паруса | | 0.0006 | Vela | sails
Индеец | | 0.0006 | Indus | indian
Щит | | 0.0006 | Scutum | shield
Насос | | 0.0006 | Antlia | air pump
Печь | | 0.0006 | Fornax | furnace
Скульптор | | 0.0006 | Sculptor |
Корма | | 0.0005 | Puppis | stern
Жертвенник | | 0.0005 | Ara | altar
Резец | | 0.0005 | Caelum | chisel
Живописец | | 0.0005 | Pictor | painter's easel, easel
Компас | | 0.0005 | Pyxis | mariner's compass
Наугольник | | 0.0005 | Norma | carpenter's square
Циркуль | | 0.0005 | Circinus | pair of compasses
Октант | | 0.0005 | Octans | octant
Сетка | | 0.0005 | Reticulum | reticle
Секстант | | 0.0005 | Sextans | sextant
Малый Конь | | 0.0005 | Equuleus | little horse
Южная Гидра | | 0.0005 | Hydrus | lesser water snake
Столовая Гора | | 0.0004 | Mensa | table mountain
"""
STAR_WHY = {
    "большой ковш": "это астеризм, часть созвездия Большая Медведица",
    "ковш": "это астеризм, часть созвездия Большая Медведица",
    "малый ковш": "это астеризм, часть созвездия Малая Медведица",
    "млечный путь": "это наша Галактика, а не созвездие",
    "плеяды": "это звёздное скопление в созвездии Тельца",
    "полярная звезда": "это звезда в созвездии Малая Медведица",
    "сириус": "это звезда в созвездии Большой Пёс",
    "пояс ориона": "это астеризм, часть созвездия Орион",
}
EN_STAR_WHY = {
    "big dipper": "it is an asterism, part of Ursa Major",
    "plough": "it is an asterism, part of Ursa Major",
    "little dipper": "it is an asterism, part of Ursa Minor",
    "milky way": "it is our galaxy, not a constellation",
    "pleiades": "it is a star cluster in Taurus",
    "north star": "it is a star in Ursa Minor",
    "polaris": "it is a star in Ursa Minor",
    "sirius": "it is a star in Canis Major",
    "orion's belt": "it is an asterism, part of Orion",
}

# ---------------- d7r2 country of the Americas (МИР) ----------------
# 35 independent states (en.wikipedia.org/wiki/List_of_sovereign_states_and_dependent_territories_in_the_Americas,
# count from memory, unverified). Golden: https://en.wikipedia.org/wiki/Suriname (read 2026-12-21): "Suriname is the
# only independent state outside Europe where Dutch is the official and prevailing language of government, business,
# media, and education".
R2 = """
США | соединенные штаты, соединенные штаты америки, америка | 0.21 | United States | usa, us, united states of america, america
Канада | | 0.14 | Canada |
Мексика | | 0.12 | Mexico |
Бразилия | | 0.12 | Brazil |
Аргентина | | 0.08 | Argentina |
Куба | | 0.06 | Cuba |
Чили | | 0.04 | Chile |
Колумбия | | 0.03 | Colombia |
Перу | | 0.025 | Peru |
Венесуэла | | 0.025 | Venezuela |
Ямайка | | 0.02 | Jamaica |
Боливия | | 0.015 | Bolivia |
Уругвай | | 0.012 | Uruguay |
Эквадор | | 0.012 | Ecuador |
Парагвай | | 0.01 | Paraguay |
Панама | | 0.01 | Panama |
Доминиканская Республика | доминикана | 0.008 | Dominican Republic |
Гаити | | 0.008 | Haiti |
Коста-Рика | | 0.008 | Costa Rica |
Гондурас | | 0.006 | Honduras |
Гватемала | | 0.006 | Guatemala |
Никарагуа | | 0.006 | Nicaragua |
Сальвадор | эль сальвадор | 0.005 | El Salvador | salvador
Багамы | багамские острова | 0.005 | Bahamas | the bahamas
Барбадос | | 0.003 | Barbados |
Тринидад и Тобаго | тринидад | 0.003 | Trinidad and Tobago | trinidad
Гайана | | 0.002 | Guyana |
Белиз | | 0.002 | Belize |
Суринам | | 0.0015 | Suriname | surinam
Гренада | | 0.0015 | Grenada |
Доминика | | 0.001 | Dominica |
Сент-Люсия | | 0.001 | Saint Lucia | st lucia
Антигуа и Барбуда | антигуа | 0.0008 | Antigua and Barbuda | antigua
Сент-Винсент и Гренадины | сент винсент | 0.0006 | Saint Vincent and the Grenadines | st vincent
Сент-Китс и Невис | сент китс | 0.0005 | Saint Kitts and Nevis | st kitts, saint kitts
"""
TERR_WHY = {
    "гренландия": "автономная территория в составе Королевства Дания, а не независимая страна",
    "пуэрто рико": "территория США, а не независимая страна",
    "французская гвиана": "заморский регион Франции",
    "мартиника": "заморский регион Франции",
    "гваделупа": "заморский регион Франции",
    "аруба": "входит в Королевство Нидерландов",
    "кюрасао": "входит в Королевство Нидерландов",
    "бермуды": "заморская территория Великобритании",
    "каймановы острова": "заморская территория Великобритании",
    "фолклендские острова": "заморская территория Великобритании",
    "аляска": "это штат США",
    "гавайи": "это штат США",
    "гвинея": "это страна Африки; в Америке Гайана",
}
EN_TERR_WHY = {
    "greenland": "an autonomous territory within the Kingdom of Denmark, not an independent country",
    "puerto rico": "a US territory, not an independent country",
    "french guiana": "an overseas region of France",
    "martinique": "an overseas region of France",
    "guadeloupe": "an overseas region of France",
    "aruba": "part of the Kingdom of the Netherlands",
    "curacao": "part of the Kingdom of the Netherlands",
    "bermuda": "a British overseas territory",
    "cayman islands": "a British overseas territory",
    "falkland islands": "a British overseas territory",
    "alaska": "a US state",
    "hawaii": "a US state",
    "guinea": "a country in Africa; the one in the Americas is Guyana",
}

# ---------------- d7r3 pastry or dessert named after a place (ЕДА) ----------------
# Golden: https://en.wikipedia.org/wiki/Paris%E2%80%93Brest (read 2026-12-21 via WebFetch): "originally created to
# commemorate the Paris-Brest-Paris bicycle race"; "a ring of choux pastry, resembling a bicycle wheel".
R3 = """
Киевский торт | киевский, торт киевский | 0.22 | Kyiv cake | kiev cake, kyiv, kiev
Торт «Прага» | прага, пражский торт | 0.14 | Prague cake | praga cake, prague
Венские вафли | венская вафля | 0.08 | Viennese waffles | viennese waffle
Бельгийские вафли | бельгийская вафля | 0.07 | Belgian waffles | belgian waffle
Нью-йоркский чизкейк | чизкейк нью йорк, нью йорк | 0.06 | New York cheesecake | new york
Тульский пряник | тульский | 0.05 | Tula gingerbread | tula pryanik
Шварцвальдский торт | шварцвальд, черный лес, торт черный лес | 0.02 | Black Forest cake | black forest gateau, black forest
Ленинградский торт | ленинградское пирожное | 0.01 | Leningrad cake |
Московская плюшка | | 0.01 | Moscow bun |
Торт «Аляска» | запеченная аляска, аляска | 0.008 | Baked Alaska | alaska
Датское печенье | | 0.006 | Danish butter cookies | danish cookies
Швейцарский рулет | | 0.006 | Swiss roll |
Венский штрудель | | 0.005 | Viennese strudel | vienna strudel
Венское печенье | | 0.004 | Viennese biscuits | viennese whirls
Баскский чизкейк | чизкейк сан себастьян, сан себастьян | 0.004 | Basque cheesecake | san sebastian cheesecake
Берлинер | берлинский пончик | 0.004 | Berliner | berliner doughnut
Неаполитанские вафли | | 0.004 | Neapolitan wafers |
Английский кекс | | 0.004 | English fruitcake | english cake
Бакинская пахлава | | 0.003 | Baku baklava |
Турецкий лукум | | 0.003 | Turkish delight |
Белёвская пастила | белевская пастила | 0.003 | Belyov pastila |
Датская булочка | даниш | 0.003 | Danish pastry | danish
Брюссельские вафли | | 0.003 | Brussels waffles |
Китайское печенье с предсказаниями | китайское печенье | 0.003 | Chinese fortune cookie | fortune cookie
Линцский торт | линцер | 0.003 | Linzer torte | linzer
Пари-Брест | париж брест | 0.002 | Paris-Brest | paris brest
Коломенская пастила | | 0.002 | Kolomna pastila |
Льежские вафли | | 0.002 | Liège waffles | liege waffles
Гонконгские вафли | | 0.002 | Hong Kong egg waffles | egg waffles
Вяземский пряник | | 0.002 | Vyazma gingerbread |
Японский чизкейк | | 0.002 | Japanese cheesecake |
Шотландское песочное печенье | шотландский шортбред | 0.002 | Scottish shortbread |
Дрезденский штоллен | | 0.002 | Dresden stollen |
Генуэзский бисквит | генуэз | 0.002 | Genoise | genoese sponge
Каталанский крем | крема каталана | 0.002 | Crema catalana | catalan cream
Сицилийские канноли | | 0.002 | Sicilian cannoli |
Тирольский пирог | | 0.002 | Tyrolean cake |
Бостонский кремовый пирог | бостонский пирог | 0.0015 | Boston cream pie |
Городецкий пряник | | 0.001 | Gorodets gingerbread |
Нюрнбергский пряник | | 0.001 | Nuremberg gingerbread | nuremberg lebkuchen
Неаполитанское мороженое | | 0.001 | Neapolitan ice cream |
Флорентийское печенье | флорентины | 0.001 | Florentines | florentine biscuits
Голландские вафли | | 0.001 | Dutch stroopwafels | stroopwafels
Португальский тарт | | 0.001 | Portuguese custard tart | portuguese tart
Пирог «Миссисипи» | грязевой пирог миссисипи | 0.001 | Mississippi mud pie |
Архангельские козули | козули | 0.0008 | Arkhangelsk kozuli |
Кёнигсбергский марципан | кенигсбергский марципан | 0.0008 | Königsberg marzipan | konigsberg marzipan
Любекский марципан | | 0.0008 | Lübeck marzipan | lubeck marzipan
Бретонский пирог | | 0.0008 | Far Breton | breton cake
Итонская мешанина | итон месс | 0.0008 | Eton mess |
Пирог с лаймом Ки-Уэст | | 0.0007 | Key lime pie |
Бейквелл-тарт | бейквеллский пирог | 0.0005 | Bakewell tart |
Экклз-кекс | | 0.0005 | Eccles cake |
Мадейрский кекс | | 0.0005 | Madeira cake |
Банбери-кекс | | 0.0005 | Banbury cake |
Голландский бэби | | 0.0005 | Dutch baby |
"""
PASTRY_WHY = {
    "наполеон": "назван по имени человека, а не места",
    "захер": "назван по фамилии Франца Захера",
    "павлова": "назван в честь балерины Анны Павловой",
    "шарлотка": "по одной из версий, названа по имени человека; города в названии нет",
    "эстерхази": "назван по фамилии рода Эстерхази",
    "мельба": "назван в честь певицы Нелли Мелбы",
    "тарт татен": "назван по фамилии сестёр Татен",
    "чизкейк": "уточните место: нью-йоркский, баскский, японский",
    "вафли": "уточните место: венские, бельгийские, брюссельские",
    "пряник": "уточните место: тульский, вяземский, городецкий",
    "тирамису": "в названии нет места",
}
EN_PASTRY_WHY = {
    "napoleon": "named after a person, not a place",
    "sachertorte": "named after Franz Sacher",
    "pavlova": "named after the ballerina Anna Pavlova",
    "charlotte": "no place in the name",
    "victoria sponge": "named after Queen Victoria",
    "peach melba": "named after the singer Nellie Melba",
    "tarte tatin": "named after the Tatin sisters",
    "cheesecake": "which place? New York, Basque, Japanese",
    "waffles": "which place? Belgian, Viennese, Brussels",
    "tiramisu": "no place in the name",
}

# ---------------- d7r4 video game (ЭКРАН) ----------------
# Golden: https://en.wikipedia.org/wiki/Spacewar! (read 2026-12-21): "a space combat video game developed in 1962 by
# Steve Russell in collaboration with Martin Graetz, Wayne Wiitanen, Bob Saunders, Steve Piner, and others";
# "in March 1962, Saunders created gamepads for the game, to counter "Space War Elbow" from sitting hunched over the
# mainframe toggles".
R4 = """
Minecraft | майнкрафт | 0.21 | Minecraft |
Тетрис | | 0.1 | Tetris |
GTA | гта, grand theft auto, gta 5, гта 5, gta san andreas, гта сан андреас | 0.08 | Grand Theft Auto | gta v
Dota 2 | дота, дота 2, dota | 0.06 | Dota 2 |
Counter-Strike | контра, кс, контр страйк, cs go, кс го, counter strike 2 | 0.06 | Counter-Strike | cs, csgo
Super Mario | марио, супер марио, super mario bros | 0.05 | Super Mario | mario, super mario bros.
The Sims | симс, симсы | 0.04 | The Sims | sims
World of Warcraft | варкрафт, вов, warcraft | 0.03 | World of Warcraft | wow
World of Tanks | танки, ворлд оф танкс | 0.02 | World of Tanks | wot
Fortnite | фортнайт | 0.02 | Fortnite |
Pac-Man | пакман, пэкмен, пак ман | 0.02 | Pac-Man | pacman
Ведьмак | ведьмак 3 | 0.02 | The Witcher | witcher, witcher 3
Герои меча и магии | герои, heroes of might and magic, homm | 0.02 | Heroes of Might and Magic | heroes
Танчики | battle city | 0.015 | Battle City | tank 1990
Сапёр | сапер | 0.015 | Minesweeper |
Косынка | пасьянс косынка | 0.015 | Microsoft Solitaire | solitaire, klondike
Angry Birds | энгри бердз, злые птицы | 0.015 | Angry Birds |
Call of Duty | колда, кол оф дьюти | 0.015 | Call of Duty | cod
S.T.A.L.K.E.R. | сталкер | 0.015 | S.T.A.L.K.E.R. | stalker
FIFA | фифа, ea sports fc | 0.012 | FIFA | ea fc
Half-Life | халф лайф | 0.01 | Half-Life |
Doom | дум | 0.01 | Doom |
Mortal Kombat | мортал комбат | 0.01 | Mortal Kombat |
Pokémon | покемон, покемоны, pokemon go | 0.01 | Pokémon | pokemon
Need for Speed | нфс, нид фор спид | 0.008 | Need for Speed | nfs
Diablo | диабло | 0.008 | Diablo |
StarCraft | старкрафт | 0.008 | StarCraft |
Civilization | цивилизация, цивилизация сида мейера | 0.008 | Civilization | sid meier's civilization, civ
The Legend of Zelda | зельда | 0.008 | The Legend of Zelda | zelda
Sonic the Hedgehog | соник | 0.008 | Sonic the Hedgehog | sonic
Skyrim | скайрим, the elder scrolls | 0.008 | Skyrim | the elder scrolls v
Assassin's Creed | ассасин крид | 0.008 | Assassin's Creed |
Roblox | роблокс | 0.008 | Roblox |
Fallout | фоллаут | 0.006 | Fallout |
Cyberpunk 2077 | киберпанк | 0.006 | Cyberpunk 2077 | cyberpunk
League of Legends | лига легенд | 0.006 | League of Legends | lol
Brawl Stars | бравл старс | 0.006 | Brawl Stars |
PUBG | пабг, пубг | 0.005 | PUBG | playerunknown's battlegrounds
Among Us | амонг ас | 0.005 | Among Us |
Red Dead Redemption | рдр | 0.005 | Red Dead Redemption | rdr
Prince of Persia | принц персии | 0.005 | Prince of Persia |
Street Fighter | стрит файтер | 0.004 | Street Fighter |
Clash of Clans | клэш оф кланс | 0.004 | Clash of Clans |
Battlefield | батлфилд | 0.004 | Battlefield |
Tomb Raider | томб райдер, лара крофт | 0.004 | Tomb Raider | lara croft
Ну, погоди! (Электроника) | ну погоди, волк ловит яйца, электроника | 0.003 | Nu, Pogodi! (Elektronika) | nu pogodi
Atomic Heart | атомик харт | 0.003 | Atomic Heart |
Космические рейнджеры | | 0.003 | Space Rangers |
Terraria | террария | 0.003 | Terraria |
Dark Souls | дарк соулс | 0.003 | Dark Souls |
Elden Ring | элден ринг | 0.003 | Elden Ring |
Max Payne | макс пейн | 0.003 | Max Payne |
Resident Evil | резидент ивел | 0.003 | Resident Evil |
Genshin Impact | геншин | 0.003 | Genshin Impact | genshin
Subway Surfers | сабвей серф | 0.003 | Subway Surfers |
Plants vs. Zombies | растения против зомби | 0.003 | Plants vs. Zombies | plants vs zombies
The Last of Us | одни из нас | 0.003 | The Last of Us |
God of War | | 0.003 | God of War |
Portal | портал | 0.003 | Portal |
Undertale | андертейл | 0.002 | Undertale |
Stardew Valley | | 0.002 | Stardew Valley |
Hollow Knight | | 0.002 | Hollow Knight |
Baldur's Gate | | 0.002 | Baldur's Gate |
Hearthstone | хартстоун | 0.002 | Hearthstone |
Worms | червячки | 0.002 | Worms |
Age of Empires | | 0.002 | Age of Empires |
Silent Hill | сайлент хилл | 0.002 | Silent Hill |
Hitman | хитман | 0.002 | Hitman |
Detroit: Become Human | детройт | 0.002 | Detroit: Become Human |
Pong | понг | 0.002 | Pong |
Candy Crush | кэнди краш | 0.002 | Candy Crush |
Mafia | | 0.002 | Mafia |
Command & Conquer | | 0.0015 | Command & Conquer | command and conquer
Halo | | 0.0015 | Halo |
Space Invaders | | 0.001 | Space Invaders |
Flappy Bird | | 0.001 | Flappy Bird |
Disco Elysium | | 0.001 | Disco Elysium |
Kingdom Come: Deliverance | | 0.001 | Kingdom Come: Deliverance |
Мор (Утопия) | pathologic, мор утопия | 0.0008 | Pathologic |
Outer Wilds | | 0.0008 | Outer Wilds |
Lemmings | лемминги | 0.0008 | Lemmings |
Myst | мист | 0.0007 | Myst |
Katamari Damacy | катамари | 0.0005 | Katamari Damacy | katamari
Spacewar! | спейсвор, spacewar | 0.0004 | Spacewar! |
"""
GAME_WHY = {
    "шахматы": "это настольная игра; засчитываются видеоигры",
    "мафия": "есть и настольная «Мафия»; уточните: видеоигра Mafia",
    "dendy": "это игровая приставка, а не игра",
    "денди": "это игровая приставка, а не игра",
    "playstation": "это игровая приставка, а не игра",
    "xbox": "это игровая приставка, а не игра",
    "nintendo": "это компания и приставки, а не игра",
    "steam": "это магазин игр, а не игра",
}
EN_GAME_WHY = {
    "chess": "a board game; video games count",
    "playstation": "a console, not a game",
    "xbox": "a console, not a game",
    "nintendo": "a company and consoles, not a game",
    "steam": "a game store, not a game",
}

# ---------------- d7r5 word from Indigenous languages of the Americas (СЛОВО) ----------------
# List: en.wikipedia.org/wiki/List_of_English_words_from_Indigenous_languages_of_the_Americas; etymologies from memory
# (unverified), the doubtful ones marked. Golden: https://en.wikipedia.org/wiki/Barbecue (read 2026-12-21
# via WebFetch): "come from the Spanish word barbacoa, which has its origin in a Taíno word".
R5 = """
Шоколад | | 0.2 | Chocolate |
Томат | | 0.15 | Tomato |
Какао | | 0.1 | Cocoa | cacao
Каноэ | | 0.07 | Canoe |
Ураган | | 0.04 | Hurricane |
Вигвам | | 0.04 | Wigwam |
Тотем | | 0.04 | Totem |
Томагавк | | 0.03 | Tomahawk |
Мокасины | мокасин | 0.03 | Moccasin | moccasins
Авокадо | | 0.03 | Avocado |
Каяк | | 0.03 | Kayak |
Иглу | | 0.03 | Igloo |
Ягуар | | 0.02 | Jaguar |
Пума | | 0.02 | Puma | cougar
Лама | | 0.02 | Llama |
Кондор | | 0.015 | Condor |
# tabaco < Taíno: disputed (unverified)
Табак | | 0.015 | Tobacco |
Койот | | 0.01 | Coyote |
Ананас | | 0.01 | Pineapple | ananas
Альпака | | 0.008 | Alpaca |
Гамак | | 0.008 | Hammock |
Каучук | | 0.008 | Caoutchouc | rubber
Чили | перец чили | 0.008 | Chili | chilli, chile
Батат | | 0.006 | Sweet potato | batata, potato
Игуана | | 0.005 | Iguana |
Пиранья | | 0.005 | Piranha |
Капибара | | 0.005 | Capybara |
Типи | | 0.004 | Tipi | teepee, tepee
Тукан | | 0.004 | Toucan |
Кока | | 0.004 | Coca |
Киноа | кинва | 0.004 | Quinoa |
Скунс | | 0.004 | Skunk |
Опоссум | | 0.004 | Opossum | possum
Кайман | | 0.003 | Caiman | cayman
Каннибал | | 0.003 | Cannibal |
Тапир | | 0.003 | Tapir |
Кешью | | 0.003 | Cashew |
Папайя | | 0.003 | Papaya |
Маис | | 0.003 | Maize |
Мате | | 0.003 | Mate | yerba mate
Гуакамоле | | 0.003 | Guacamole |
# poncho < Mapuche or Quechua: disputed (unverified)
Пончо | | 0.003 | Poncho |
Хинин | хина | 0.002 | Quinine |
Маниока | | 0.002 | Manioc | cassava
Тапиока | | 0.002 | Tapioca |
Маракуйя | | 0.002 | Maracuja | passion fruit
Гуава | | 0.002 | Guava |
Пампасы | пампа | 0.002 | Pampas | pampa
Викунья | | 0.002 | Vicuña | vicuna
Карибу | | 0.002 | Caribou |
Скво | | 0.002 | Squaw |
Анорак | | 0.002 | Anorak |
Гуарана | | 0.002 | Guarana |
# sabana < Taíno zabana (unverified)
Саванна | | 0.002 | Savanna | savannah
Барбекю | | 0.002 | Barbecue | barbeque, bbq
Гуано | | 0.001 | Guano |
Оцелот | | 0.001 | Ocelot |
Агути | | 0.001 | Agouti |
Мескаль | | 0.001 | Mezcal | mescal
Пеммикан | | 0.001 | Pemmican |
Вендиго | | 0.001 | Wendigo | windigo
Чипотле | | 0.001 | Chipotle |
Гуанако | | 0.001 | Guanaco |
Вампум | | 0.0008 | Wampum |
Касик | касик | 0.0005 | Cacique |
Сахем | | 0.0005 | Sachem |
Тобогган | | 0.0005 | Toboggan |
Пау-вау | | 0.0005 | Powwow | pow wow
"""
WORD_WHY = {
    "картофель": "пришло из немецкого (Kartoffel); из языка таино пришёл «батат»",
    "картошка": "пришло из немецкого (Kartoffel); из языка таино пришёл «батат»",
    "помидор": "пришло из итальянского pomo d'oro; из науатля пришёл «томат»",
    "кукуруза": "слово не из языков Америки; из таино пришёл «маис»",
    "кетчуп": "по распространённой версии, слово из китайского",
    "индеец": "слово придумали европейцы, считая, что доплыли до Индии",
    "канада": "это название места; назовите слово",
    "мексика": "это название места; назовите слово",
    "чикаго": "это название места; назовите слово",
    "миссисипи": "это название места; назовите слово",
    "оклахома": "это название места; назовите слово",
}
EN_WORD_WHY = {
    "ketchup": "commonly traced to Chinese",
    "corn": "an old Germanic word; maize came from Taíno",
    "indian": "a European name, from the belief that they had reached India",
    "canada": "a place name; name a word",
    "mexico": "a place name; name a word",
    "chicago": "a place name; name a word",
    "mississippi": "a place name; name a word",
    "oklahoma": "a place name; name a word",
}

# ---------------- d7r6 chess player (СПОРТ) ----------------
# List: en.wikipedia.org/wiki/List_of_chess_players. Golden: https://en.wikipedia.org/wiki/Vera_Menchik (read 2026-12-21
# via WebFetch): "the first and longest-reigning Women's World Chess Champion from 1927 to 1944"; "Master-level players
# that Menchik defeated were said to be members of the Vera Menchik Club".
R6 = """
Каспаров | гарри каспаров | 0.22 | Kasparov | garry kasparov, gary kasparov
Карлсен | магнус карлсен | 0.15 | Carlsen | magnus carlsen
Карпов | анатолий карпов | 0.12 | Karpov | anatoly karpov
Фишер | бобби фишер | 0.08 | Fischer | bobby fischer
Таль | михаил таль | 0.04 | Tal | mikhail tal
Алехин | александр алехин | 0.04 | Alekhine | alexander alekhine
Ботвинник | михаил ботвинник | 0.03 | Botvinnik | mikhail botvinnik
Крамник | владимир крамник | 0.03 | Kramnik | vladimir kramnik
Капабланка | хосе рауль капабланка | 0.025 | Capablanca | jose raul capablanca
Ананд | вишванатан ананд | 0.015 | Anand | viswanathan anand, vishy anand
Непомнящий | ян непомнящий | 0.015 | Nepomniachtchi | ian nepomniachtchi, nepo
Спасский | борис спасский | 0.015 | Spassky | boris spassky
Петросян | тигран петросян | 0.01 | Petrosian | tigran petrosian
Корчной | виктор корчной | 0.01 | Korchnoi | viktor korchnoi
Смыслов | василий смыслов | 0.008 | Smyslov | vasily smyslov
Ласкер | эмануэль ласкер | 0.008 | Lasker | emanuel lasker
Карякин | сергей карякин | 0.008 | Karjakin | sergey karjakin
Морфи | пол морфи | 0.006 | Morphy | paul morphy
Полгар | юдит полгар, сьюзен полгар | 0.006 | Polgár | judit polgar, susan polgar, polgar
Стейниц | вильгельм стейниц, штейниц | 0.005 | Steinitz | wilhelm steinitz
Чигорин | михаил чигорин | 0.005 | Chigorin | mikhail chigorin
Гукеш | доммараджу гукеш | 0.004 | Gukesh | gukesh dommaraju, dommaraju gukesh
Накамура | хикару накамура | 0.004 | Nakamura | hikaru nakamura, hikaru
Каруана | фабиано каруана | 0.004 | Caruana | fabiano caruana
Дин Лижэнь | дин лижень | 0.003 | Ding Liren | ding
Грищук | александр грищук | 0.003 | Grischuk | alexander grischuk
Ароньян | левон ароньян | 0.003 | Aronian | levon aronian
Костенюк | александра костенюк | 0.003 | Kosteniuk | alexandra kosteniuk
Топалов | веселин топалов | 0.002 | Topalov | veselin topalov
Иванчук | василий иванчук | 0.002 | Ivanchuk | vasyl ivanchuk
Нимцович | арон нимцович | 0.002 | Nimzowitsch | aron nimzowitsch
Андерсен | адольф андерсен | 0.002 | Anderssen | adolf anderssen
Эйве | макс эйве | 0.002 | Euwe | max euwe
Свидлер | петр свидлер | 0.002 | Svidler | peter svidler
Гаприндашвили | нона гаприндашвили | 0.002 | Gaprindashvili | nona gaprindashvili
Фирузджа | алиреза фирузджа | 0.002 | Firouzja | alireza firouzja
Рети | рихард рети | 0.0015 | Réti | richard reti
Тарраш | зигберт тарраш | 0.0015 | Tarrasch | siegbert tarrasch
Филидор | франсуа андре филидор | 0.0015 | Philidor | francois andre philidor
Широв | алексей широв | 0.0015 | Shirov | alexei shirov
Морозевич | александр морозевич | 0.0015 | Morozevich | alexander morozevich
Бронштейн | давид бронштейн | 0.0015 | Bronstein | david bronstein
Керес | пауль керес | 0.0015 | Keres | paul keres
Чибурданидзе | майя чибурданидзе | 0.0015 | Chiburdanidze | maia chiburdanidze
Гельфанд | борис гельфанд | 0.0015 | Gelfand | boris gelfand
Ху Ифань | хоу ифань | 0.001 | Hou Yifan | hou
Горячкина | александра горячкина | 0.001 | Goryachkina | aleksandra goryachkina
Гунина | валентина гунина | 0.001 | Gunina | valentina gunina
Абдусатторов | нодирбек абдусатторов | 0.001 | Abdusattorov | nodirbek abdusattorov
Дубов | даниил дубов | 0.001 | Dubov | daniil dubov
Рубинштейн | акиба рубинштейн | 0.001 | Rubinstein | akiba rubinstein
Тайманов | марк тайманов | 0.001 | Taimanov | mark taimanov
Лагно | екатерина лагно | 0.0008 | Lagno | kateryna lagno
Касымджанов | рустам касымджанов | 0.0008 | Kasimdzhanov | rustam kasimdzhanov
Пономарёв | руслан пономарев | 0.0008 | Ponomariov | ruslan ponomariov
Халифман | александр халифман | 0.0008 | Khalifman | alexander khalifman
Котов | александр котов | 0.0008 | Kotov | alexander kotov
Флор | сало флор | 0.0008 | Flohr | salo flohr
Авербах | юрий авербах | 0.0008 | Averbakh | yuri averbakh
Геллер | ефим геллер | 0.0008 | Geller | efim geller
Белявский | александр белявский | 0.0008 | Beliavsky | alexander beliavsky
Ларсен | бент ларсен | 0.0007 | Larsen | bent larsen
Найдорф | мигель найдорф | 0.0007 | Najdorf | miguel najdorf
Полугаевский | лев полугаевский | 0.0007 | Polugaevsky | lev polugaevsky
Шипов | сергей шипов | 0.0007 | Shipov | sergey shipov
Менчик | вера менчик | 0.0005 | Vera Menchik | menchik
"""
CHESS_WHY = {
    "остап бендер": "литературный герой, а не шахматист",
    "бет хармон": "вымышленная героиня сериала «Ход королевы»",
    "элизабет хармон": "вымышленная героиня сериала «Ход королевы»",
    "дип блю": "это шахматный компьютер, а не человек",
    "стокфиш": "это шахматная программа, а не человек",
    "alphazero": "это программа, а не человек",
}
EN_CHESS_WHY = {
    "beth harmon": "a fictional heroine of The Queen's Gambit",
    "deep blue": "a chess computer, not a person",
    "stockfish": "a chess engine, not a person",
}

# ---------------- d7r7 star-shaped (ТО ЧТО) ----------------
# Golden: https://en.wikipedia.org/wiki/Illicium_verum (read 2026-12-21 via WebFetch): "Star anise is the major source of
# the chemical compound shikimic acid" ... "the anti-influenza drug oseltamivir (Tamiflu)".
R7 = """
Звезда на ёлку | звезда на елку, звезда на ёлке, звезда на елке, верхушка ёлки, верхушка елки, ёлочная звезда, елочная звезда | 0.21 | Christmas tree star | tree topper, star on the tree
Морская звезда | | 0.14 | Starfish | sea star
Орден | | 0.06 | Order | military order, decoration
Кремлёвская звезда | кремлевская звезда, звезды кремля, рубиновые звезды | 0.05 | Kremlin star | kremlin stars, ruby stars
Печенье | | 0.04 | Biscuit | cookie
Снежинка | | 0.03 | Snowflake |
Погоны | звездочки на погонах | 0.03 | Shoulder boards | epaulettes
Пряник | | 0.02 | Gingerbread |
Макароны «звёздочки» | макароны звездочки, звездочки, паста звездочки | 0.015 | Star pasta | stelline, pastina
Значок шерифа | звезда шерифа | 0.01 | Sheriff's badge | sheriff star
Пентаграмма | | 0.01 | Pentagram |
Формочка для печенья | формочка | 0.01 | Cookie cutter |
Медаль | | 0.01 | Medal |
Октябрятская звёздочка | октябрятская звездочка, значок октябренка | 0.01 | Little Octobrists badge | octobrist star
Значок | | 0.01 | Badge | pin
Звезда Давида | | 0.008 | Star of David |
Звезда Героя | золотая звезда | 0.008 | Hero's Gold Star | gold star
Карамбола | старфрут | 0.006 | Carambola | star fruit, starfruit
Звезда на Аллее славы | аллея славы | 0.006 | Hollywood Walk of Fame star | walk of fame
Гирлянда | | 0.006 | Fairy lights | garland
Мармелад | желейные звездочки | 0.006 | Jelly sweets | gummies
Наклейка | светящиеся звезды на потолке, стикер | 0.006 | Sticker | glow-in-the-dark stars
Серьги | серёжки, сережки | 0.006 | Earrings |
Фейерверк | салют | 0.006 | Firework | fireworks
Цветок | | 0.006 | Flower |
Сюрикен | звездочка ниндзя, звезда ниндзя | 0.005 | Shuriken | ninja star, throwing star
Кулон | подвеска | 0.005 | Pendant |
Логотип | | 0.005 | Logo |
Торт | | 0.004 | Cake |
Ёлочная игрушка | елочная игрушка | 0.004 | Christmas ornament | bauble
Вифлеемская звезда | рождественская звезда | 0.004 | Star of Bethlehem | christmas star
Конфетти | блестки, блёстки | 0.004 | Confetti | glitter
Звёздочка (символ *) | астериск, звездочка символ | 0.004 | Asterisk | star symbol
Татуировка | тату | 0.004 | Tattoo |
Подушка | | 0.004 | Cushion | pillow
Светильник | ночник, лампа | 0.004 | Lamp | night light
Брошь | брошка | 0.003 | Brooch |
Леденец | | 0.003 | Lollipop | hard candy
Фонарик | | 0.003 | Paper lantern | lantern
Отвёртка Torx | torx, звездочка отвертка | 0.003 | Torx screwdriver | torx
Велосипедная звёздочка | звездочка велосипеда | 0.003 | Bicycle sprocket | sprocket
Бадьян | звездчатый анис, звёздчатый анис | 0.002 | Star anise | illicium verum, badian
Астра | | 0.002 | Aster |
Эдельвейс | | 0.002 | Edelweiss |
Срез яблока | разрез яблока, яблоко в разрезе | 0.001 | Apple cross-section | apple cut in half
Трещина в стекле | трещина | 0.001 | Crack in glass | crack
Пуансеттия | | 0.0008 | Poinsettia |
Шпора | | 0.0008 | Spur | rowel
Офиура | змеехвостка | 0.0005 | Brittle star | ophiuroid
Бастионная крепость | звездообразная крепость | 0.0005 | Star fort | bastion fort
"""
SHAPE_WHY = {
    "звезда": "назовите предмет, у которого форма звезды",
    "солнце": "Солнце звезда, но по форме шар",
}
EN_SHAPE_WHY = {"star": "name a thing that has the shape of a star", "sun": "the Sun is a star, but shaped like a ball"}

# ---------------- common ----------------
C1 = """
Пицца | | 0.2 | Pizza |
Бургер | гамбургер, чизбургер | 0.15 | Burger | hamburger, cheeseburger
Шаурма | шаверма | 0.08 | Shawarma | doner, kebab wrap
Курица | куриные крылышки, крылышки, куриные ножки | 0.06 | Chicken | chicken wings, wings, drumsticks
Бутерброд | сэндвич | 0.05 | Sandwich |
Суши | роллы | 0.05 | Sushi | rolls, sushi rolls
Хот-дог | | 0.04 | Hot dog |
Картошка фри | фри | 0.04 | Chips | fries, french fries
Фрукты | | 0.03 | Fruit |
Хлеб | | 0.03 | Bread |
Чипсы | | 0.03 | Crisps | potato chips
Шашлык | | 0.02 | Shashlik | kebab, skewers
Семечки | | 0.02 | Sunflower seeds | seeds
Яблоко | | 0.02 | Apple |
Пирожки | пирожок | 0.02 | Pirozhki | pies, pasties
Блины | блин | 0.015 | Pancakes | blini
Банан | | 0.015 | Banana |
Раки | | 0.015 | Crayfish |
Креветки | | 0.01 | Prawns | shrimp
Конфеты | | 0.01 | Sweets | candy
Печенье | | 0.01 | Biscuits | cookies
Хинкали | | 0.01 | Khinkali |
Мороженое | | 0.008 | Ice cream |
Орехи | | 0.008 | Nuts |
Арбуз | | 0.008 | Watermelon |
Кукуруза | | 0.008 | Corn on the cob | corn
Рёбрышки | ребрышки | 0.008 | Ribs |
Попкорн | | 0.008 | Popcorn |
Чебурек | чебуреки | 0.006 | Chebureki | cheburek
Наггетсы | | 0.006 | Nuggets | chicken nuggets
Мандарины | | 0.006 | Tangerines | mandarins
Вобла | сушеная рыба | 0.006 | Dried fish | vobla
Пончики | пончик | 0.005 | Doughnuts | donuts
Тако | | 0.004 | Tacos | taco
Плов | | 0.004 | Plov | pilaf
Лаваш | | 0.004 | Lavash | flatbread
Беляш | | 0.004 | Belyash |
Крабы | | 0.004 | Crab |
Виноград | | 0.004 | Grapes |
Круассан | | 0.003 | Croissant |
Самса | | 0.003 | Samsa | samosa
Сухарики | | 0.003 | Croutons | rusks
Пирожное | | 0.003 | Pastry | cake
Пряник | | 0.002 | Gingerbread |
"""

C2 = """
Эрмитаж | | 0.25 | Hermitage | the hermitage, state hermitage
Лувр | | 0.18 | Louvre | the louvre
Третьяковская галерея | третьяковка | 0.12 | Tretyakov Gallery | tretyakov
Пушкинский музей | гмии, музей изобразительных искусств, гмии им пушкина | 0.05 | Pushkin Museum | pushkin museum of fine arts
Русский музей | | 0.04 | Russian Museum | state russian museum
Британский музей | | 0.03 | British Museum |
Прадо | | 0.02 | Prado | museo del prado
Метрополитен-музей | метрополитен, метрополитен музей | 0.02 | Metropolitan Museum of Art | the met, metropolitan museum
Кунсткамера | | 0.02 | Kunstkamera |
Исторический музей | гим | 0.02 | State Historical Museum | historical museum
Музей мадам Тюссо | мадам тюссо | 0.015 | Madame Tussauds |
Петергоф | | 0.01 | Peterhof |
Музей Гуггенхайма | гуггенхайм | 0.01 | Guggenheim Museum | guggenheim
Ватиканские музеи | музеи ватикана | 0.01 | Vatican Museums |
Уффици | галерея уффици | 0.008 | Uffizi | uffizi gallery
Дарвиновский музей | | 0.008 | Darwin Museum |
Музей космонавтики | | 0.008 | Museum of Cosmonautics |
Оружейная палата | | 0.008 | Armoury Chamber | kremlin armoury
Музеи Кремля | кремль | 0.008 | Moscow Kremlin Museums | kremlin
Музей Орсе | орсе | 0.006 | Musée d'Orsay | orsay
Музей Ван Гога | | 0.006 | Van Gogh Museum |
Центр Помпиду | помпиду | 0.006 | Centre Pompidou | pompidou
Политехнический музей | политех | 0.006 | Polytechnic Museum |
Музей Победы | музей на поклонной горе | 0.006 | Victory Museum |
Рейксмюсеум | | 0.005 | Rijksmuseum |
Палеонтологический музей | | 0.005 | Paleontological Museum |
MoMA | музей современного искусства нью йорк, мома | 0.005 | MoMA | museum of modern art
Зоологический музей | | 0.005 | Zoological Museum |
Тейт Модерн | тейт | 0.004 | Tate Modern | tate
Музей естествознания | музей естественной истории | 0.004 | Natural History Museum |
Египетский музей | каирский музей | 0.004 | Egyptian Museum |
Национальная галерея | | 0.004 | National Gallery |
Ясная Поляна | | 0.004 | Yasnaya Polyana |
Гараж | музей гараж | 0.004 | Garage Museum | garage
Музей советских игровых автоматов | | 0.004 | Museum of Soviet Arcade Machines |
Царицыно | | 0.003 | Tsaritsyno |
Музей Фаберже | | 0.003 | Fabergé Museum | faberge museum
Пергамский музей | пергамон | 0.003 | Pergamon Museum | pergamon
Музей Акрополя | | 0.003 | Acropolis Museum |
Музей Булгакова | булгаковский дом | 0.003 | Bulgakov Museum |
Эрарта | | 0.003 | Erarta |
Музей Дали | | 0.002 | Dalí Museum | dali museum
Музей Пикассо | | 0.002 | Picasso Museum |
Музей Шерлока Холмса | | 0.002 | Sherlock Holmes Museum |
Музей Родена | | 0.002 | Musée Rodin | rodin museum
Михайловское | | 0.002 | Mikhailovskoye |
"""

C3 = """
Носки | носок | 0.3 | Socks | sock
Гель для душа | набор гель для душа, шампунь, набор для душа | 0.12 | Shower gel | shampoo, shower gel set
Магнит на холодильник | магнитик, магнит | 0.05 | Fridge magnet | magnet
Открытка | | 0.04 | Card | greeting card
Сувенир | | 0.04 | Souvenir |
Фоторамка | рамка | 0.04 | Photo frame | picture frame
Статуэтка | фигурка | 0.04 | Figurine | ornament
Кружка | чашка | 0.04 | Mug | cup
Свечи | свеча | 0.03 | Candles | candle
Полотенце | полотенца | 0.03 | Towel | towels
Мыло | | 0.03 | Soap |
Трусы | нижнее белье | 0.02 | Underwear | pants
Набор для бритья | бритва, пена для бритья | 0.02 | Shaving set | razor, shaving foam
Книга | | 0.015 | Book |
Календарь | | 0.015 | Calendar |
Ежедневник | блокнот | 0.015 | Diary | planner, notebook
Мягкая игрушка | игрушка | 0.015 | Soft toy | teddy, plush toy
Свитер | вязаный свитер | 0.012 | Jumper | sweater, knitted jumper
Косметика | | 0.01 | Cosmetics | makeup
Сковородка | сковорода | 0.01 | Frying pan | pan
Посуда | сервиз | 0.01 | Dishes | dinner set
Ваза | | 0.01 | Vase |
Подсвечник | | 0.01 | Candlestick | candle holder
Шарф | | 0.01 | Scarf |
Брелок | | 0.01 | Keyring | key chain
Тапочки | тапки | 0.01 | Slippers |
Шоколадка | | 0.008 | Chocolate bar | chocolate
Абонемент в спортзал | абонемент | 0.008 | Gym membership |
Дезодорант | | 0.008 | Deodorant |
Галстук | | 0.008 | Tie |
Весы | | 0.006 | Scales | bathroom scales
Подарочный сертификат | сертификат | 0.006 | Gift card | gift voucher
Носовые платки | платки | 0.006 | Handkerchiefs | tissues
Халат | | 0.005 | Dressing gown | bathrobe
Поделка | подарок своими руками | 0.005 | Homemade craft | handmade gift
Пустая коробка | коробка | 0.004 | Empty box | box
Утюг | | 0.004 | Iron |
Пылесос | | 0.004 | Vacuum cleaner | hoover
Бижутерия | | 0.004 | Costume jewellery | jewelry
Будильник | | 0.003 | Alarm clock |
"""

C4 = """
Париж | | 0.2 | Paris |
Москва | | 0.17 | Moscow |
Лондон | | 0.12 | London |
Рим | | 0.08 | Rome |
Берлин | | 0.08 | Berlin |
Мадрид | | 0.04 | Madrid |
Вена | | 0.03 | Vienna |
Прага | | 0.03 | Prague |
Амстердам | | 0.02 | Amsterdam |
Минск | | 0.02 | Minsk |
Киев | | 0.02 | Kyiv | kiev
Варшава | | 0.015 | Warsaw |
Афины | | 0.015 | Athens |
Лиссабон | | 0.01 | Lisbon |
Брюссель | | 0.01 | Brussels |
Будапешт | | 0.01 | Budapest |
Стокгольм | | 0.01 | Stockholm |
Осло | | 0.008 | Oslo |
Хельсинки | | 0.008 | Helsinki |
Копенгаген | | 0.008 | Copenhagen |
Рига | | 0.008 | Riga |
Таллин | таллинн | 0.008 | Tallinn | tallin
Вильнюс | | 0.006 | Vilnius |
Бухарест | | 0.005 | Bucharest |
София | | 0.005 | Sofia |
Белград | | 0.005 | Belgrade |
Дублин | | 0.005 | Dublin |
Берн | | 0.005 | Bern | berne
Кишинёв | кишинев | 0.004 | Chișinău | chisinau, kishinev
Братислава | | 0.003 | Bratislava |
Загреб | | 0.003 | Zagreb |
Рейкьявик | | 0.003 | Reykjavík | reykjavik
Любляна | | 0.002 | Ljubljana |
Сараево | | 0.002 | Sarajevo |
Люксембург | | 0.002 | Luxembourg |
Монако | | 0.002 | Monaco |
Ватикан | | 0.002 | Vatican City | vatican
Тбилиси | | 0.002 | Tbilisi |
Ереван | | 0.002 | Yerevan |
Баку | | 0.002 | Baku |
Анкара | | 0.002 | Ankara |
Подгорица | | 0.0015 | Podgorica |
Тирана | | 0.0015 | Tirana |
Скопье | | 0.0015 | Skopje |
Астана | | 0.0015 | Astana |
Вадуц | | 0.001 | Vaduz |
Сан-Марино | | 0.001 | San Marino |
Андорра-ла-Велья | андорра | 0.001 | Andorra la Vella | andorra
Валлетта | | 0.001 | Valletta |
Никосия | | 0.001 | Nicosia |
Приштина | | 0.0008 | Pristina |
"""
CAP_WHY = {
    "санкт петербург": "не столица; столица России Москва",
    "стамбул": "столица Турции Анкара",
    "барселона": "столица Испании Мадрид",
    "милан": "столица Италии Рим",
    "женева": "столица Швейцарии Берн",
    "цюрих": "столица Швейцарии Берн",
    "мюнхен": "столица Германии Берлин",
    "венеция": "столица Италии Рим",
    "краков": "столица Польши Варшава",
    "эдинбург": "столица Шотландии, но страну в списках государств Европы представляет Великобритания со столицей Лондон",
}
EN_CAP_WHY = {
    "st petersburg": "not a capital; Russia's capital is Moscow",
    "istanbul": "the capital of Turkey is Ankara",
    "barcelona": "the capital of Spain is Madrid",
    "milan": "the capital of Italy is Rome",
    "geneva": "the capital of Switzerland is Bern",
    "zurich": "the capital of Switzerland is Bern",
    "munich": "the capital of Germany is Berlin",
    "venice": "the capital of Italy is Rome",
    "krakow": "the capital of Poland is Warsaw",
}

C5 = """
Алла Пугачёва | пугачева, пугачёва, алла пугачева | 0.12 | Alla Pugacheva | pugacheva
Филипп Киркоров | киркоров | 0.08 | Philipp Kirkorov | kirkorov
Майкл Джексон | джексон | 0.06 | Michael Jackson |
Григорий Лепс | лепс | 0.04 | Grigory Leps | leps
Шаман | ярослав дронов | 0.04 | Shaman | yaroslav dronov
Мадонна | | 0.03 | Madonna |
Земфира | | 0.03 | Zemfira |
Дима Билан | билан | 0.03 | Dima Bilan | bilan
Николай Басков | басков | 0.03 | Nikolai Baskov | baskov
Сергей Лазарев | лазарев | 0.025 | Sergey Lazarev | lazarev
Валерий Меладзе | меладзе | 0.025 | Valery Meladze | meladze
Иосиф Кобзон | кобзон | 0.025 | Iosif Kobzon | kobzon
Виктор Цой | цой | 0.02 | Viktor Tsoi | tsoi
Владимир Высоцкий | высоцкий | 0.02 | Vladimir Vysotsky | vysotsky
Элвис Пресли | элвис, пресли | 0.02 | Elvis Presley | elvis, presley
Фредди Меркьюри | меркьюри | 0.02 | Freddie Mercury | mercury
Лев Лещенко | лещенко | 0.015 | Lev Leshchenko | leshchenko
Леонид Агутин | агутин | 0.015 | Leonid Agutin | agutin
София Ротару | ротару | 0.015 | Sofia Rotaru | rotaru
Тейлор Свифт | свифт | 0.015 | Taylor Swift | swift
Муслим Магомаев | магомаев | 0.01 | Muslim Magomayev | magomaev
Бейонсе | | 0.01 | Beyoncé | beyonce
Леди Гага | | 0.01 | Lady Gaga |
Валерия | | 0.01 | Valeriya |
Полина Гагарина | гагарина | 0.01 | Polina Gagarina | gagarina
Михаил Шуфутинский | шуфутинский | 0.01 | Mikhail Shufutinsky | shufutinsky
Селин Дион | | 0.008 | Céline Dion | celine dion
Адель | | 0.008 | Adele |
Рианна | | 0.008 | Rihanna |
Фрэнк Синатра | синатра | 0.008 | Frank Sinatra | sinatra
Лучано Паваротти | паваротти | 0.008 | Luciano Pavarotti | pavarotti
Уитни Хьюстон | | 0.006 | Whitney Houston |
Бритни Спирс | | 0.006 | Britney Spears |
Эд Ширан | | 0.006 | Ed Sheeran |
Фёдор Шаляпин | шаляпин | 0.006 | Feodor Chaliapin | chaliapin, shalyapin
Анна Нетребко | нетребко | 0.006 | Anna Netrebko | netrebko
Лолита | лолита милявская | 0.006 | Lolita |
Ани Лорак | | 0.006 | Ani Lorak |
Шер | | 0.005 | Cher |
Монсеррат Кабалье | кабалье | 0.005 | Montserrat Caballé | caballe, montserrat caballe
Монеточка | | 0.004 | Monetochka |
Татьяна Буланова | буланова | 0.004 | Tatyana Bulanova | bulanova
Эдит Пиаф | пиаф | 0.004 | Édith Piaf | edith piaf, piaf
Стинг | | 0.003 | Sting |
"""

C6 = """
Зеркало | | 0.25 | Mirror |
Вешалка | | 0.15 | Coat rack | coat hanger, hanger, coat stand
Обувь | ботинки, туфли, сапоги | 0.12 | Shoes | boots, footwear
Шкаф | шкаф купе, гардероб | 0.08 | Wardrobe | closet, cupboard
Коврик | половик | 0.06 | Doormat | mat, rug
Обувница | полка для обуви | 0.04 | Shoe rack | shoe cabinet
Куртка | куртки, верхняя одежда, пальто | 0.04 | Coat | jacket, coats
Ключи | | 0.03 | Keys |
Тапочки | тапки | 0.03 | Slippers |
Зонт | зонтик | 0.03 | Umbrella |
Крючки | крючок | 0.02 | Hooks | hook
Ложка для обуви | рожок, обувная ложка | 0.02 | Shoehorn |
Пуфик | банкетка | 0.02 | Bench | pouffe, ottoman
Шапка | шапки | 0.015 | Hat | hats
Дверь | входная дверь | 0.015 | Door | front door
Сумка | | 0.01 | Bag | handbag
Домофон | звонок | 0.01 | Intercom | doorbell
Ключница | | 0.01 | Key holder | key rack
Тумбочка | | 0.01 | Cabinet | console table
Полка | | 0.008 | Shelf |
Светильник | лампа, свет | 0.008 | Light | lamp
Шарф | | 0.008 | Scarf |
Перчатки | варежки | 0.008 | Gloves | mittens
Щётка для обуви | щетка для обуви | 0.008 | Shoe brush |
Крем для обуви | | 0.006 | Shoe polish |
Коляска | | 0.006 | Pushchair | pram, stroller
Кот | кошка | 0.005 | Cat |
Комод | | 0.004 | Chest of drawers | dresser
Лоток | кошачий лоток | 0.004 | Litter tray | litter box
Самокат | | 0.004 | Scooter |
Велосипед | | 0.004 | Bicycle | bike
Пылесос | | 0.004 | Vacuum cleaner | hoover
Электрощиток | щиток, счетчик | 0.004 | Fuse box | meter
Пакеты | пакет с пакетами | 0.004 | Plastic bags | bags
Рюкзак | | 0.004 | Backpack | rucksack
Шуба | | 0.004 | Fur coat |
Санки | | 0.003 | Sledge | sled
Часы | | 0.003 | Clock |
Выключатель | | 0.003 | Light switch | switch
Грязь | | 0.003 | Dirt | mud
Картина | | 0.002 | Picture | painting
"""

C7 = """
Кот | кошка, котенок, котик | 0.25 | Cat | kitten
Собака | щенок, пёс | 0.06 | Dog | puppy
Снег | | 0.06 | Snow |
Плед | | 0.05 | Blanket | throw
Одуванчик | | 0.05 | Dandelion |
Ёлка | елка, ель | 0.04 | Christmas tree | fir tree
Свитер | | 0.04 | Jumper | sweater
Хвост | | 0.04 | Tail |
Облако | облака | 0.04 | Cloud | clouds
Кролик | | 0.03 | Rabbit | bunny
Мягкая игрушка | игрушка | 0.03 | Soft toy | teddy bear, plush toy
Ковёр | ковер | 0.03 | Carpet | rug
Шапка | | 0.02 | Hat | beanie
Мех | шерсть | 0.02 | Fur | wool
Шуба | | 0.02 | Fur coat |
Цыплёнок | цыпленок | 0.02 | Chick |
Тапочки | тапки | 0.02 | Slippers |
Волосы | | 0.02 | Hair |
Ресницы | | 0.015 | Eyelashes | lashes
Борода | | 0.01 | Beard |
Белка | | 0.01 | Squirrel |
Хомяк | | 0.01 | Hamster |
Заяц | | 0.01 | Hare |
Пух | | 0.01 | Down | fluff
Полотенце | | 0.01 | Towel |
Вата | | 0.008 | Cotton wool |
Лиса | | 0.008 | Fox |
Шиншилла | | 0.008 | Chinchilla |
Халат | | 0.008 | Dressing gown | bathrobe
Помпон | | 0.008 | Pompom | bobble
Шарф | | 0.008 | Scarf |
Верба | | 0.008 | Pussy willow | willow
Медведь | | 0.006 | Bear |
Варежки | | 0.006 | Mittens |
Иней | | 0.006 | Hoarfrost | frost
Овца | | 0.006 | Sheep |
Сахарная вата | | 0.006 | Candyfloss | cotton candy
Персик | | 0.004 | Peach |
Мох | | 0.004 | Moss |
Шмель | | 0.004 | Bumblebee |
Альпака | | 0.004 | Alpaca |
Брови | | 0.004 | Eyebrows |
Перья | перо | 0.004 | Feathers | feather
Гусеница | | 0.003 | Caterpillar |
Пена | | 0.003 | Foam |
Кисточка | | 0.002 | Brush | paintbrush
"""

rare = [
    # Golden fact: https://en.wikipedia.org/wiki/Mensa_(constellation)
    prompt("d7r1", "Назовите созвездие", "Одно из 88 созвездий", ["созвездие", "созвездия"], R1, 0.0005,
           list(STAR_WHY),
           {"c": "Столовая Гора", "why": "самое тусклое созвездие неба; Лакайль назвал его в честь Столовой горы у Кейптауна, рядом с которой стояла его обсерватория"},
           hint="Засчитывать только 88 созвездий Международного астрономического союза, в том числе зодиакальные (Овен, Змееносец). Астеризмы (Большой Ковш, Пояс Ориона), отдельные звёзды (Полярная, Сириус), скопления (Плеяды) и Млечный Путь не засчитывать.",
           why=STAR_WHY,
           en={"text": "Name a constellation", "note": "One of the 88",
               "hint": "Count only the 88 constellations of the International Astronomical Union, zodiac ones included (Aries, Ophiuchus). Asterisms (the Big Dipper, Orion's Belt), single stars (Polaris, Sirius), clusters (the Pleiades) and the Milky Way do not count.",
               "strip": "constellation, the", "reject": ", ".join(EN_STAR_WHY), "why": EN_STAR_WHY,
               "golden": "the faintest constellation in the sky; Lacaille named it after Table Mountain above Cape Town, near his observatory"}),
    # Golden fact: https://en.wikipedia.org/wiki/Suriname
    prompt("d7r2", "Назовите страну Америки (Северной, Центральной, Южной или Карибов)", "Независимое государство",
           ["страна", "государство"], R2, 0.0005,
           list(TERR_WHY),
           {"c": "Суринам", "why": "единственная независимая страна за пределами Европы, где нидерландский язык главный язык власти, бизнеса, СМИ и образования"},
           hint="Засчитывать 35 независимых государств Северной, Центральной и Южной Америки и Карибского моря. Зависимые территории (Гренландия, Пуэрто-Рико, Французская Гвиана, Аруба, Бермуды) и штаты США не засчитывать.",
           why=TERR_WHY,
           en={"text": "Name a country in the Americas (North, Central, South or the Caribbean)", "note": "An independent state",
               "hint": "Count the 35 independent states of North, Central and South America and the Caribbean. Dependent territories (Greenland, Puerto Rico, French Guiana, Aruba, Bermuda) and US states do not count.",
               "strip": "country, state, the", "reject": ", ".join(EN_TERR_WHY), "why": EN_TERR_WHY,
               "golden": "the only independent country outside Europe where Dutch is the main language of government, business, media and education"}),
    # Golden fact: https://en.wikipedia.org/wiki/Paris%E2%80%93Brest
    prompt("d7r3", "Назовите выпечку или десерт, в названии которого есть город, страна или регион", "",
           ["десерт", "выпечка"], R3, 0.0005,
           list(PASTRY_WHY),
           {"c": "Пари-Брест", "why": "пирожное-кольцо придумали в честь велогонки Париж-Брест-Париж, оно похоже на велосипедное колесо"},
           hint="Засчитывать выпечку и десерты, в названии которых есть город, страна, регион или остров (Киевский торт, бельгийские вафли, торт «Аляска», шварцвальдский торт). Названия по имени человека (Наполеон, Захер, Павлова) и десерты без места в названии не засчитывать.",
           why=PASTRY_WHY,
           en={"text": "Name a pastry or dessert with a city, country or region in its name",
               "hint": "Count pastries and desserts whose name contains a city, country, region or island (Black Forest cake, Belgian waffles, Baked Alaska, Bakewell tart). Names after a person (Napoleon, Sacher, Pavlova) and desserts with no place in the name do not count.",
               "strip": "dessert, pastry, the", "reject": ", ".join(EN_PASTRY_WHY), "why": EN_PASTRY_WHY,
               "golden": "the ring pastry was created to commemorate the Paris-Brest-Paris bicycle race and resembles a bicycle wheel"}),
    # Golden fact: https://en.wikipedia.org/wiki/Spacewar!
    prompt("d7r4", "Назовите видеоигру", "Для компьютера, приставки или телефона", ["игра", "видеоигра"], R4, 0.0005,
           list(GAME_WHY),
           {"c": "Spacewar!", "why": "видеоигра 1962 года; игроки так сутулились над тумблерами компьютера, что для неё сделали самодельные геймпады"},
           hint="Засчитывать видеоигры и серии игр для компьютера, приставки, телефона или игровых автоматов, включая электронные игрушки вроде «Ну, погоди!». Настольные и карточные игры без компьютера, приставки и магазины игр не засчитывать.",
           why=GAME_WHY,
           en={"text": "Name a video game", "note": "Computer, console or phone",
               "hint": "Count video games and game series for computers, consoles, phones or arcades, handheld electronic games included. Board and card games without a computer, consoles and game stores do not count.",
               "strip": "game, video game, the", "reject": ", ".join(EN_GAME_WHY), "why": EN_GAME_WHY,
               "golden": "a video game from 1962; players hunched over the computer's switches so much that homemade gamepads were built for it"}),
    # Golden fact: https://en.wikipedia.org/wiki/Barbecue
    prompt("d7r5", "Назовите слово, которое пришло из языков коренных народов Америки", "Нарицательное слово, не название места",
           ["слово"], R5, 0.0005,
           list(WORD_WHY),
           {"c": "Барбекю", "why": "испанское слово barbacoa восходит к языку таино, коренных жителей Карибских островов"},
           hint="Засчитывать нарицательные слова русского или английского языка, которые пришли (часто через испанский, португальский или английский) из языков коренных народов Америки: науатль, кечуа, таино, тупи, алгонкинских, инуитских. Названия мест (Канада, Чикаго) и слова европейского происхождения (картофель, помидор) не засчитывать.",
           why=WORD_WHY,
           en={"text": "Name a word that came from an Indigenous language of the Americas", "note": "A common word, not a place name",
               "hint": "Count common words of English or Russian that came (often via Spanish, Portuguese or English) from Indigenous languages of the Americas: Nahuatl, Quechua, Taíno, Tupi, Algonquian, Inuit. Place names (Canada, Chicago) and words of European origin do not count.",
               "strip": "word, the", "reject": ", ".join(EN_WORD_WHY), "why": EN_WORD_WHY,
               "golden": "Spanish barbacoa goes back to Taíno, the language of the native people of the Caribbean islands"}),
    # Golden fact: https://en.wikipedia.org/wiki/Vera_Menchik
    prompt("d7r6", "Назовите шахматиста или шахматистку", "Фамилия или полное имя", ["шахматист", "шахматистка", "гроссмейстер"], R6, 0.0005,
           list(CHESS_WHY),
           {"c": "Менчик", "why": "первая чемпионка мира по шахматам (1927-1944); мастеров, которых она обыгрывала, называли членами «клуба Веры Менчик»"},
           hint="Засчитывать реальных шахматистов и шахматисток любой эпохи и страны, известных по турнирам. Вымышленных героев (Остап Бендер, Бет Хармон) и шахматные программы не засчитывать.",
           why=CHESS_WHY,
           en={"text": "Name a chess player", "note": "Surname or full name",
               "hint": "Count real chess players of any era and country known from competitive play. Fictional characters (Beth Harmon) and chess engines do not count.",
               "strip": "chess player, grandmaster, the", "reject": ", ".join(EN_CHESS_WHY), "why": EN_CHESS_WHY,
               "golden": "the first women's world chess champion (1927-1944); masters she defeated were said to be members of the \"Vera Menchik Club\""}),
    # Golden fact: https://en.wikipedia.org/wiki/Illicium_verum
    prompt("d7r7", "Назовите то, что бывает в форме звезды", "", [], R7, 0.0005,
           list(SHAPE_WHY),
           {"c": "Бадьян", "why": "главный источник шикимовой кислоты, из которой синтезируют противогриппозное лекарство «Тамифлю»"},
           hint="Засчитывать предметы, растения, животных и символы, которые бывают в форме звезды: ёлочная звезда, морская звезда, ордена, значки, печенье, бадьян, сюрикен. Само слово «звезда» и Солнце не засчитывать.",
           why=SHAPE_WHY,
           en={"text": "Name something that can be star-shaped",
               "hint": "Count objects, plants, animals and symbols that can be star-shaped: a tree-topper star, a starfish, orders and badges, biscuits, star anise, a shuriken. The word \"star\" itself and the Sun do not count.",
               "strip": "the, a", "reject": ", ".join(EN_SHAPE_WHY), "why": EN_SHAPE_WHY,
               "golden": "the major source of shikimic acid, used to synthesise the flu drug Tamiflu"}),
]

common = [
    prompt("d7c1", "Назовите то, что едят руками", "", [], C1, 0.002, [],
           en={"text": "Name something people eat with their hands"}),
    prompt("d7c2", "Назовите музей", "", ["музей"], C2, 0.002, [],
           hint="Засчитывать музеи, галереи и музеи-заповедники любой страны.",
           en={"text": "Name a museum", "strip": "museum, the",
               "hint": "Count museums, galleries and museum estates of any country."}),
    prompt("d7c3", "Назовите подарок, который никто не хочет получать", "", ["подарок"], C3, 0.002, [],
           en={"text": "Name a gift nobody wants to get", "strip": "gift, present, a"}),
    prompt("d7c4", "Назовите столицу европейской страны", "", ["столица", "город"], C4, 0.002, list(CAP_WHY),
           hint="Засчитывать столицы государств, которые целиком или частично лежат в Европе, включая Россию, Турцию, Казахстан, Грузию, Армению, Азербайджан и Кипр; Приштину (Косово) тоже. Крупные города, которые не столицы (Санкт-Петербург, Стамбул, Барселона), не засчитывать.",
           why=CAP_WHY,
           en={"text": "Name the capital of a European country", "strip": "capital, city, the",
               "hint": "Count capitals of states wholly or partly in Europe, including Russia, Turkey, Kazakhstan, Georgia, Armenia, Azerbaijan and Cyprus; Pristina (Kosovo) too. Big cities that are not capitals (St Petersburg, Istanbul, Barcelona) do not count.",
               "reject": ", ".join(EN_CAP_WHY), "why": EN_CAP_WHY}),
    prompt("d7c5", "Назовите певца или певицу", "", ["певец", "певица"], C5, 0.002, [],
           hint="Засчитывать исполнителей и исполнительниц песен и оперы любой страны и эпохи, в том числе солистов групп (Фредди Меркьюри, Цой).",
           en={"text": "Name a singer", "strip": "singer, the",
               "hint": "Count singers of songs and opera of any country and era, band frontmen and frontwomen included (Freddie Mercury)."}),
    prompt("d7c6", "Назовите то, что есть в прихожей", "", ["прихожая"], C6, 0.002, [],
           en={"text": "Name something you find in a hallway", "strip": "hallway, the"}),
    prompt("d7c7", "Назовите то, что бывает пушистым", "", [], C7, 0.002, [],
           en={"text": "Name something that can be fluffy"}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 7, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day7.json (written by scripts/gen_day7.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
