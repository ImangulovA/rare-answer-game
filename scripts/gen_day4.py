"""Generate content/days/day4.json and content/en/day4_en.txt (game day 4, 2026-12-24) from content/drafts/day05_draft.md.

Usage (from the project folder):
    python scripts/gen_day4.py content/days/day4.json content/en/day4_en.txt
    python scripts/add_en.py content/days/day4.json content/en/day4_en.txt
    python scripts/verify_day.py content/days/day4.json

Prompts: docs/PLAN_DAYS_3_12.md § "Day 4" (country day: the flag prompt). Draft C2 «коллекционируют» and C6-РОССИЯ
are replaced there by КУЛЬТУРА «известная картина» and ЭКРАН «актёр или актриса» (CATEGORIES § 7: 1 ОПЫТ + 2 КУЛЬТУРА).

Order in the file (mixed, no two neighbours of one category; CATEGORIES § 7 p. 1):
  rare:   d4r1 ЕДА (блюдо из картофеля, plan R4) | d4r2 МИР (звезда на флаге, R1) | d4r3 ТО ЧТО (прозрачное, R5) |
          d4r4 СЛОВО (псевдоним, R2) | d4r5 РОССИЯ (озеро России, R7) | d4r6 КУЛЬТУРА (опера или балет, R3) |
          d4r7 ТРИВИА (элемент тяжелее железа, R6)
  common: d4c1 БЫТ (бытовая техника) | d4c2 КУЛЬТУРА (известная картина) | d4c3 ЕДА (кладут в салат) |
          d4c4 ОПЫТ (на работе, когда скучно) | d4c5 КУЛЬТУРА (русская народная сказка) | d4c6 ТО ЧТО (сладкое) |
          d4c7 ЭКРАН (актёр или актриса)

d4r7 is a closed list: all 92 elements with atomic numbers 27-118 (en.wikipedia.org/wiki/List_of_chemical_elements),
so it has more than the usual 80 answers on purpose.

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


# ---------------- d4r1 potato dish (ЕДА) ----------------
# Golden: en.wikipedia.org/wiki/Rösti (read 2026-12-21): "The geographic border separating the French and
# German-speaking parts of the country is therefore commonly referred to as the Röstigraben: literally the 'rösti ditch'."
R1 = """
Пюре | картофельное пюре, толченка, толченая картошка, толченый картофель | 0.2 | Mashed potatoes | mash, mashed potato, potato puree
Жареная картошка | жареный картофель, картошка жареная | 0.12 | Fried potatoes | pan-fried potatoes, sauteed potatoes
Драники | драник, деруны, картофельные оладьи, латкес | 0.08 | Potato pancakes | draniki, latkes, deruny
Картофель фри | фри, картошка фри | 0.08 | French fries | fries, chips
Чипсы | картофельные чипсы, хрустящий картофель | 0.05 | Crisps | potato chips, potato crisps
Варёная картошка | вареный картофель, отварной картофель, отварная картошка | 0.04 | Boiled potatoes | boiled potato
Печёная картошка | печеный картофель, запеченный картофель, запеченная картошка, картошка в духовке | 0.04 | Baked potato | baked potatoes, jacket potato
Картошка по-деревенски | картофель по деревенски, картофельные дольки | 0.03 | Potato wedges | wedges, country-style potatoes
Тушёная картошка | тушеный картофель, картошка с мясом | 0.03 | Stewed potatoes | potato stew
Картофельная запеканка | запеканка | 0.03 | Potato bake | potato casserole
Вареники с картошкой | вареники с картофелем, вареники | 0.03 | Potato vareniki | vareniki, pierogi, potato pierogi
Картошка в мундире | картофель в мундире | 0.02 | Potatoes boiled in their skins | potatoes in their jackets
Пирожки с картошкой | пирожки с картофелем, пирожки | 0.02 | Potato pirozhki | pirozhki, potato pies
Зразы | картофельные зразы | 0.015 | Zrazy | potato zrazy
Картофельный салат | | 0.015 | Potato salad |
Ньокки | ньоки, гнокки | 0.015 | Gnocchi |
Картофельный суп | суп из картошки | 0.01 | Potato soup |
Жаркое | жаркое по домашнему | 0.008 | Pot roast with potatoes | zharkoye
Картошка с грибами | жареная картошка с грибами, картофель с грибами | 0.008 | Potatoes with mushrooms |
Бабка | картофельная бабка | 0.006 | Potato babka | babka, potato kugel, kugel
Хашбраун | хэшбраун, хашбрауны, хэшбрауны | 0.006 | Hash browns | hash brown
Картошка на костре | печеная картошка в костре, картошка в углях | 0.005 | Campfire potatoes | potatoes baked in a campfire
Картофель айдахо | айдахо | 0.005 | Idaho potatoes |
Клёцки | клецки, картофельные клецки | 0.004 | Potato dumplings | kloesse, klosse
Колдуны | | 0.004 | Kolduny |
Картофельные котлеты | | 0.004 | Potato cutlets | potato patties
Картофельный пирог | | 0.004 | Potato pie |
Картофель соломка | соломка, картофель пай | 0.003 | Shoestring potatoes | potato sticks, matchstick potatoes
Картофельные крокеты | крокеты | 0.003 | Potato croquettes | croquettes
Фаршированный картофель | фаршированная картошка, картофельные лодочки | 0.003 | Stuffed potatoes | twice-baked potatoes
Картофельный гратен | гратен, гратен дофинуа, дофинуа | 0.002 | Gratin dauphinois | potato gratin, dauphinoise
Испанская тортилья | тортилья, тортилья де патата, испанский омлет | 0.002 | Spanish omelette | tortilla de patatas, spanish tortilla
Пастуший пирог | шепердс пай | 0.002 | Shepherd's pie | cottage pie
Цеппелины | цепелинай, цеппелинай | 0.002 | Cepelinai | zeppelins, didzkukuliai
Пататас бравас | патата брава, патата бравас | 0.001 | Patatas bravas |
Рёшти | решти, рости | 0.0008 | Rösti | rosti, roesti
Тартифлет | тартифлетт | 0.0008 | Tartiflette |
Самоса | | 0.0008 | Samosa |
Колканнон | | 0.0005 | Colcannon |
Картофель Анна | | 0.0005 | Pommes Anna | potatoes anna
Алу гоби | | 0.0005 | Aloo gobi |
Картофельные пончики | | 0.0005 | Potato doughnuts | spudnuts
"""

# ---------------- d4r2 flag with a star (МИР) ----------------
# List checked against memory of the flags (unverified count); en.wikipedia.org/wiki/List_of_national_flags_of_sovereign_states.
# Golden: en.wikipedia.org/wiki/Flag_of_Tuvalu (read 2026-12-21): "Each star in the flag of Tuvalu represents one of
# the country's nine islands"; en.wikipedia.org/wiki/Tuvalu: the name "means 'eight standing together' in Tuvaluan".
R2 = """
США | соединенные штаты, соединенные штаты америки, америка | 0.22 | USA | united states, united states of america, america, us
Китай | кнр | 0.12 | China | prc, people's republic of china
Израиль | | 0.06 | Israel |
Турция | | 0.06 | Turkey | turkiye
Вьетнам | | 0.06 | Vietnam | viet nam
Северная Корея | кндр | 0.03 | North Korea | dprk
Бразилия | | 0.03 | Brazil |
Австралия | | 0.03 | Australia |
Куба | | 0.025 | Cuba |
Пакистан | | 0.015 | Pakistan |
Азербайджан | | 0.015 | Azerbaijan |
Чили | | 0.015 | Chile |
Новая Зеландия | | 0.015 | New Zealand |
Алжир | | 0.01 | Algeria |
Марокко | | 0.01 | Morocco |
Сомали | | 0.01 | Somalia |
Гана | | 0.008 | Ghana |
Узбекистан | | 0.008 | Uzbekistan |
Туркмения | туркменистан | 0.008 | Turkmenistan |
Таджикистан | | 0.006 | Tajikistan |
Малайзия | | 0.006 | Malaysia |
Сингапур | | 0.006 | Singapore |
Тунис | | 0.006 | Tunisia |
Сирия | | 0.006 | Syria |
Венесуэла | | 0.005 | Venezuela |
Филиппины | | 0.005 | Philippines |
Ливия | | 0.004 | Libya |
Панама | | 0.004 | Panama |
Эфиопия | | 0.004 | Ethiopia |
Либерия | | 0.004 | Liberia |
Босния и Герцеговина | босния | 0.004 | Bosnia and Herzegovina | bosnia
Иордания | | 0.003 | Jordan |
Мьянма | бирма | 0.003 | Myanmar | burma
Камерун | | 0.003 | Cameroon |
Ангола | | 0.003 | Angola |
Мозамбик | | 0.003 | Mozambique |
Косово | | 0.003 | Kosovo |
Гондурас | | 0.002 | Honduras |
Того | | 0.002 | Togo |
Сенегал | | 0.002 | Senegal |
ДР Конго | демократическая республика конго, конго киншаса | 0.002 | DR Congo | democratic republic of the congo, drc, congo-kinshasa
Зимбабве | | 0.002 | Zimbabwe |
Мавритания | | 0.002 | Mauritania |
Словения | | 0.002 | Slovenia |
Папуа-Новая Гвинея | папуа новая гвинея | 0.002 | Papua New Guinea | png
Буркина-Фасо | | 0.0015 | Burkina Faso |
Парагвай | | 0.0015 | Paraguay |
Восточный Тимор | тимор лешти | 0.001 | Timor-Leste | east timor
Гвинея-Бисау | | 0.001 | Guinea-Bissau |
Джибути | | 0.001 | Djibouti |
Южный Судан | | 0.001 | South Sudan |
Бурунди | | 0.001 | Burundi |
ЦАР | центральноафриканская республика | 0.001 | Central African Republic | car
Суринам | | 0.001 | Suriname | surinam
Кабо-Верде | острова зеленого мыса | 0.0008 | Cape Verde | cabo verde
Сан-Томе и Принсипи | сан томе | 0.0008 | São Tomé and Príncipe | sao tome and principe, sao tome
Экваториальная Гвинея | | 0.0008 | Equatorial Guinea |
Коморы | коморские острова | 0.0008 | Comoros |
Самоа | | 0.0008 | Samoa |
Соломоновы Острова | | 0.0008 | Solomon Islands |
Маршалловы Острова | | 0.0008 | Marshall Islands |
Микронезия | федеративные штаты микронезии | 0.0008 | Micronesia | federated states of micronesia
Тувалу | | 0.0006 | Tuvalu |
Науру | | 0.0006 | Nauru |
Гренада | | 0.0006 | Grenada |
Доминика | | 0.0006 | Dominica |
Сент-Китс и Невис | | 0.0006 | Saint Kitts and Nevis | st kitts and nevis, st kitts
"""

# ---------------- d4r3 transparent (ТО ЧТО) ----------------
# Golden: en.wikipedia.org/wiki/Glass_frog (see the comment at the prompt below).
R3 = """
Стекло | | 0.25 | Glass |
Вода | | 0.12 | Water |
Окно | окна, оконное стекло | 0.06 | Window |
Лёд | лед, сосулька | 0.05 | Ice | icicle
Воздух | | 0.04 | Air |
Плёнка | пленка, пищевая пленка, полиэтилен | 0.03 | Cling film | plastic wrap, plastic film, film
Пакет | полиэтиленовый пакет, целлофан | 0.03 | Plastic bag | cellophane, bag
Бутылка | пластиковая бутылка | 0.02 | Bottle | plastic bottle
Стакан | | 0.02 | Drinking glass | tumbler
Очки | стекла очков | 0.02 | Glasses | spectacles, eyeglasses
Медуза | | 0.02 | Jellyfish |
Тюль | занавеска, гардина | 0.015 | Net curtain | tulle, sheer curtain
Алмаз | бриллиант | 0.015 | Diamond |
Пластик | прозрачный пластик, оргстекло, плексиглас, акрил | 0.015 | Clear plastic | perspex, plexiglass, acrylic
Ткань | шифон, органза, вуаль, фата | 0.012 | Sheer fabric | chiffon, organza, voile, veil
Хрусталь | горный хрусталь | 0.012 | Crystal | rock crystal
Линза | контактные линзы | 0.01 | Lens | contact lens, contact lenses
Аквариум | | 0.01 | Aquarium | fish tank
Скотч | клейкая лента | 0.01 | Sticky tape | sellotape, scotch tape, tape
Слеза | слезы | 0.008 | Tear | tears
Капля | капля росы, роса | 0.008 | Drop | dewdrop, dew
Мыльный пузырь | пузырь | 0.008 | Soap bubble | bubble
Призрак | привидение | 0.008 | Ghost |
Водка | спирт | 0.008 | Vodka | spirit, alcohol
Желе | | 0.006 | Jelly |
Лак | лак для ногтей, бесцветный лак | 0.005 | Clear varnish | clear nail polish, varnish
Озеро | | 0.005 | Lake |
Колготки | капрон | 0.004 | Tights | pantyhose, nylons
Мёд | мед | 0.004 | Honey |
Масло | подсолнечное масло | 0.004 | Oil | sunflower oil
Глаз | хрусталик, роговица | 0.004 | Eye | cornea, lens of the eye
Намёк | намек, прозрачный намек | 0.004 | Hint | broad hint
Небо | | 0.004 | Sky |
Море | | 0.004 | Sea |
Ручей | родник | 0.004 | Stream | brook, spring
Крылья насекомых | крылья стрекозы, крылья мухи | 0.004 | Insect wings | dragonfly wings
Дверь | стеклянная дверь | 0.004 | Glass door | door
Гель | | 0.003 | Gel |
Клей | | 0.003 | Glue |
Яичный белок | белок | 0.003 | Egg white |
Витрина | | 0.003 | Shop window | display window
Лампочка | колба | 0.003 | Light bulb | bulb
Экран | защитное стекло, экран телефона | 0.003 | Screen | screen protector
Чехол | чехол для телефона | 0.003 | Phone case | clear case
Ваза | | 0.003 | Vase |
Зонт | прозрачный зонт, зонтик | 0.003 | Umbrella | clear umbrella
Душевая кабина | | 0.003 | Shower screen | shower cabin
Кварц | | 0.003 | Quartz |
Креветка | | 0.002 | Shrimp | prawn
Калька | бумага калька | 0.002 | Tracing paper |
Бульон | консоме | 0.002 | Clear broth | consomme
Теплица | парник | 0.002 | Greenhouse |
Обёртка | обертка | 0.002 | Wrapper |
Эпоксидная смола | смола, эпоксидка | 0.002 | Epoxy resin | resin, epoxy
Янтарь | | 0.002 | Amber |
Мыло | глицериновое мыло | 0.002 | Glycerin soap | soap
Выборы | прозрачные выборы | 0.002 | Elections | transparent elections
Мост | стеклянный мост | 0.001 | Glass bridge | skywalk
Слюда | | 0.001 | Mica |
Стеклянная лягушка | | 0.0005 | Glass frog |
Ледяная рыба | белокровка | 0.0005 | Icefish | crocodile icefish
Аэрогель | | 0.0005 | Aerogel |
Стеклянная бабочка | грета ото | 0.0004 | Glasswing butterfly | greta oto, glasswing
"""

# ---------------- d4r4 pen name of a writer or poet (СЛОВО) ----------------
# Pen names from memory (unverified for each name; the judge checks). Golden: ru.wikipedia.org/wiki/Кир_Булычёв
# (read 2026-12-21): "Псевдоним скомпонован из имени жены Киры и девичьей фамилии матери писателя Марии Михайловны
# Булычёвой"; "Своё настоящее имя писатель сохранял в тайне до 1982 года".
R4 = """
Максим Горький | горький | 0.18 | Maxim Gorky | gorky
Марк Твен | твен | 0.1 | Mark Twain | twain
Анна Ахматова | ахматова | 0.06 | Anna Akhmatova | akhmatova
Джордж Оруэлл | оруэлл | 0.05 | George Orwell | orwell
Андрей Белый | | 0.04 | Andrei Bely | andrey bely
Льюис Кэрролл | кэрролл, льюис кэрол | 0.03 | Lewis Carroll | carroll
О. Генри | о генри | 0.03 | O. Henry | o henry
Вольтер | | 0.03 | Voltaire |
Саша Чёрный | саша черный | 0.03 | Sasha Chorny | sasha cherny
Демьян Бедный | | 0.025 | Demyan Bedny |
Мольер | | 0.02 | Molière | moliere
Жорж Санд | | 0.02 | George Sand |
Козьма Прутков | кузьма прутков | 0.02 | Kozma Prutkov |
Борис Акунин | акунин | 0.02 | Boris Akunin | akunin
Стендаль | | 0.015 | Stendhal |
Тэффи | надежда тэффи | 0.015 | Teffi | taffy
Игорь Северянин | северянин | 0.015 | Igor Severyanin | severyanin
Даниил Хармс | хармс | 0.015 | Daniil Kharms | kharms
Аркадий Гайдар | гайдар | 0.015 | Arkady Gaidar | gaidar
Корней Чуковский | чуковский | 0.015 | Korney Chukovsky | chukovsky, korney chukovsky
Велимир Хлебников | хлебников | 0.01 | Velimir Khlebnikov | khlebnikov
Илья Ильф | ильф | 0.008 | Ilya Ilf | ilf
Александр Грин | грин | 0.008 | Alexander Grin | grin
Дарья Донцова | донцова | 0.008 | Darya Dontsova | dontsova
Эдуард Лимонов | лимонов | 0.006 | Eduard Limonov | limonov
Александра Маринина | маринина | 0.006 | Alexandra Marinina | marinina
Фёдор Сологуб | сологуб | 0.005 | Fyodor Sologub | sologub
Эдуард Багрицкий | багрицкий | 0.005 | Eduard Bagritsky | bagritsky
Макс Фрай | | 0.005 | Max Frei | max fry
Евгений Петров | | 0.004 | Yevgeny Petrov | evgeny petrov
Андрей Платонов | платонов | 0.004 | Andrei Platonov | platonov
Михаил Светлов | светлов | 0.004 | Mikhail Svetlov | svetlov
Анатоль Франс | | 0.004 | Anatole France |
Шолом-Алейхем | шолом алейхем | 0.004 | Sholem Aleichem |
Джордж Элиот | | 0.003 | George Eliot |
Пабло Неруда | неруда | 0.003 | Pablo Neruda | neruda
Вениамин Каверин | каверин | 0.003 | Veniamin Kaverin | kaverin
Роберт Гэлбрейт | гэлбрейт | 0.003 | Robert Galbraith | galbraith
Кир Булычёв | кир булычев, булычев | 0.002 | Kir Bulychev | bulychev
Владимир Сирин | сирин, в сирин | 0.002 | Vladimir Sirin | sirin
Ричард Бахман | бахман | 0.002 | Richard Bachman | bachman
Новалис | | 0.002 | Novalis |
Лемони Сникет | | 0.002 | Lemony Snicket |
Доктор Сьюз | | 0.002 | Dr. Seuss | doctor seuss
Джон Ле Карре | ле карре | 0.002 | John le Carré | le carre
Борис Полевой | | 0.002 | Boris Polevoy |
Эмиль Ажар | | 0.001 | Émile Ajar | emile ajar
Ромен Гари | | 0.001 | Romain Gary |
Мацуо Басё | басё, басе | 0.001 | Matsuo Bashō | basho, matsuo basho
Юкио Мисима | мисима | 0.001 | Yukio Mishima | mishima
Габриэла Мистраль | | 0.001 | Gabriela Mistral |
Черубина де Габриак | | 0.001 | Cherubina de Gabriak |
Ирина Одоевцева | | 0.001 | Irina Odoevtseva |
Мэри Уэстмакотт | | 0.0007 | Mary Westmacott |
Банана Ёсимото | банана есимото | 0.0007 | Banana Yoshimoto |
Каррер Белл | эллис белл, эктон белл | 0.0005 | Currer Bell | ellis bell, acton bell
Барон Брамбеус | | 0.0005 | Baron Brambeus |
"""

# ---------------- d4r5 lake of Russia (РОССИЯ) ----------------
# Lakes from memory (unverified for each); ru.wikipedia.org/wiki/Озёра_России. Crimean lakes left out on purpose.
# Golden: ru.wikipedia.org/wiki/Светлояр (see the comment at the prompt below).
R5 = """
Байкал | | 0.3 | Baikal | lake baikal
Ладожское озеро | ладога, ладожское | 0.1 | Lake Ladoga | ladoga
Онежское озеро | онега, онего, онежское | 0.06 | Lake Onega | onega
Селигер | | 0.04 | Seliger |
Ильмень | | 0.03 | Ilmen |
Чудское озеро | чудское, пейпус | 0.03 | Lake Peipus | peipus, chudskoye
Телецкое озеро | телецкое | 0.02 | Lake Teletskoye | teletskoye
Плещеево озеро | плещеево | 0.01 | Lake Pleshcheyevo | pleshcheyevo
Белое озеро | белое | 0.01 | Beloye Lake | beloye
Эльтон | | 0.01 | Elton | lake elton
Баскунчак | | 0.01 | Baskunchak |
Каспийское море | каспий | 0.01 | Caspian Sea | caspian
Ханка | | 0.008 | Khanka | lake khanka
Валдайское озеро | валдай | 0.006 | Lake Valdayskoye | valdai
Псковское озеро | | 0.005 | Lake Pskov |
Неро | | 0.004 | Nero | lake nero
Таймыр | | 0.004 | Taymyr | lake taymyr
Тургояк | | 0.004 | Turgoyak |
Сенеж | | 0.003 | Senezh |
Кабан | | 0.003 | Kaban | lake kaban
Чаны | | 0.003 | Chany | lake chany
Кенозеро | | 0.002 | Kenozero |
Галичское озеро | | 0.002 | Lake Galichskoye | galich lake
Чухломское озеро | | 0.002 | Lake Chukhloma | chukhloma lake
Зюраткуль | | 0.002 | Zyuratkul |
Увильды | | 0.002 | Uvildy |
Банное | | 0.002 | Bannoye |
Абрау | | 0.002 | Abrau | lake abrau
Имандра | | 0.002 | Imandra |
Шарташ | | 0.002 | Shartash |
Ая | | 0.002 | Aya | lake aya
Светлояр | | 0.0015 | Svetloyar |
Аслыкуль | | 0.001 | Aslykul |
Ловозеро | | 0.001 | Lovozero |
Сегозеро | | 0.001 | Segozero |
Выгозеро | | 0.001 | Vygozero |
Водлозеро | | 0.001 | Vodlozero |
Кубенское озеро | | 0.001 | Lake Kubenskoye | kubenskoye
Шира | | 0.001 | Shira | lake shira
Манжерок | | 0.001 | Manzherok |
Голубое озеро | церик кель | 0.001 | Blue Lake | tserik-kol
Гусиное озеро | | 0.001 | Gusinoye Lake | gusinoye
Кроноцкое озеро | | 0.001 | Kronotskoye Lake |
Курильское озеро | | 0.001 | Kurile Lake |
Лабынкыр | | 0.0008 | Labynkyr |
Кезенойам | | 0.0007 | Kezenoyam |
Лача | | 0.0007 | Lacha |
Кенон | | 0.0007 | Kenon |
Арахлей | | 0.0007 | Arakhley |
Яровое | | 0.0007 | Yarovoye |
Кулундинское озеро | | 0.0007 | Lake Kulunda | kulunda
Лама | | 0.0007 | Lama | lake lama
Воже | | 0.0005 | Vozhe |
Пяозеро | | 0.0005 | Pyaozero |
Топозеро | | 0.0005 | Topozero |
Пясино | | 0.0005 | Pyasino |
Хантайское озеро | | 0.0005 | Lake Khantayskoye |
Котокель | | 0.0005 | Kotokel |
"""

# ---------------- d4r6 opera or ballet (КУЛЬТУРА) ----------------
# Golden: en.wikipedia.org/wiki/Iolanta (read 2026-12-21): "It was the last opera he composed"; premiere
# "18 December 1892 ... Mariinsky Theatre"; "The premiere of the opera shared a double bill with the composer's last
# ballet, The Nutcracker".
R6 = """
Лебединое озеро | | 0.25 | Swan Lake |
Щелкунчик | | 0.15 | The Nutcracker | nutcracker
Кармен | кармен сюита | 0.06 | Carmen | carmen suite
Евгений Онегин | | 0.05 | Eugene Onegin |
Спящая красавица | | 0.03 | The Sleeping Beauty | sleeping beauty
Жизель | | 0.03 | Giselle |
Травиата | | 0.03 | La traviata | traviata
Аида | | 0.025 | Aida |
Пиковая дама | | 0.025 | The Queen of Spades | queen of spades, pique dame
Борис Годунов | | 0.02 | Boris Godunov |
Князь Игорь | | 0.02 | Prince Igor |
Ромео и Джульетта | | 0.02 | Romeo and Juliet |
Спартак | | 0.015 | Spartacus |
Волшебная флейта | | 0.015 | The Magic Flute | magic flute
Севильский цирюльник | | 0.012 | The Barber of Seville | barber of seville
Риголетто | | 0.01 | Rigoletto |
Женитьба Фигаро | свадьба фигаро | 0.01 | The Marriage of Figaro | marriage of figaro, le nozze di figaro
Иван Сусанин | жизнь за царя | 0.01 | Ivan Susanin | a life for the tsar
Руслан и Людмила | | 0.008 | Ruslan and Lyudmila |
Мадам Баттерфляй | чио чио сан | 0.008 | Madama Butterfly | madame butterfly
Дон Жуан | дон джованни | 0.006 | Don Giovanni | don juan
Тоска | | 0.006 | Tosca |
Богема | | 0.006 | La bohème | la boheme, boheme
Турандот | | 0.006 | Turandot |
Золушка | | 0.006 | Cinderella |
Баядерка | | 0.006 | La Bayadère | la bayadere, bayadere
Юнона и Авось | | 0.006 | Juno and Avos |
Дон Кихот | | 0.004 | Don Quixote |
Снегурочка | | 0.004 | The Snow Maiden | snow maiden, snegurochka
Садко | | 0.004 | Sadko |
Болеро | | 0.004 | Boléro | bolero
Жар-птица | | 0.004 | The Firebird | firebird
Весна священная | | 0.004 | The Rite of Spring | rite of spring
Иисус Христос -- суперзвезда | иисус христос суперзвезда | 0.004 | Jesus Christ Superstar |
Хованщина | | 0.003 | Khovanshchina |
Петрушка | | 0.003 | Petrushka |
Отелло | | 0.003 | Otello | othello
Фауст | | 0.003 | Faust |
Кольцо нибелунга | | 0.003 | The Ring of the Nibelung | ring cycle, der ring des nibelungen
Валькирия | | 0.003 | Die Walküre | the valkyrie, die walkure
Коппелия | | 0.002 | Coppélia | coppelia
Корсар | | 0.002 | Le Corsaire | the corsair
Бахчисарайский фонтан | | 0.002 | The Fountain of Bakhchisarai |
Каменный цветок | | 0.002 | The Stone Flower |
Анна Каренина | | 0.002 | Anna Karenina |
Порги и Бесс | | 0.002 | Porgy and Bess |
Тристан и Изольда | | 0.002 | Tristan und Isolde | tristan and isolde
Набукко | | 0.002 | Nabucco |
Орфей и Эвридика | | 0.002 | Orfeo ed Euridice | orpheus and eurydice
Царская невеста | | 0.002 | The Tsar's Bride |
Сказка о царе Салтане | | 0.002 | The Tale of Tsar Saltan |
Золотой петушок | | 0.002 | The Golden Cockerel |
Иоланта | | 0.0015 | Iolanta |
Любовь к трём апельсинам | | 0.0015 | The Love for Three Oranges |
Леди Макбет Мценского уезда | | 0.0015 | Lady Macbeth of the Mtsensk District | lady macbeth of mtsensk
Лоэнгрин | | 0.001 | Lohengrin |
Летучий голландец | | 0.001 | The Flying Dutchman | flying dutchman
Паяцы | | 0.001 | Pagliacci |
Сильфида | | 0.001 | La Sylphide |
Шопениана | | 0.001 | Chopiniana | les sylphides
Раймонда | | 0.001 | Raymonda |
Эсмеральда | | 0.001 | La Esmeralda |
Норма | | 0.001 | Norma |
Трубадур | | 0.001 | Il trovatore |
Война и мир | | 0.001 | War and Peace |
Демон | | 0.001 | The Demon |
Сельская честь | | 0.0007 | Cavalleria rusticana |
Лючия ди Ламмермур | | 0.0007 | Lucia di Lammermoor |
Любовный напиток | | 0.0007 | L'elisir d'amore | the elixir of love
Саломея | | 0.0007 | Salome |
Пахита | | 0.0007 | Paquita |
Тщетная предосторожность | | 0.0005 | La Fille mal gardée | la fille mal gardee
Пламя Парижа | | 0.0005 | The Flames of Paris |
Легенда о любви | | 0.0005 | The Legend of Love |
Кавалер розы | | 0.0005 | Der Rosenkavalier |
Дидона и Эней | | 0.0005 | Dido and Aeneas |
Воццек | | 0.0003 | Wozzeck |
"""

# ---------------- d4r7 element heavier than iron, Z 27-118 (ТРИВИА) ----------------
# Closed list: en.wikipedia.org/wiki/List_of_chemical_elements (names and numbers from memory, unverified).
# Golden: en.wikipedia.org/wiki/Ytterbium (read 2026-12-21: named "for Ytterby, the Swedish village"), and
# en.wikipedia.org/wiki/Ytterby (see the comment at the prompt below).
R7 = """
Золото | | 0.22 | Gold |
Серебро | | 0.12 | Silver |
Уран | | 0.08 | Uranium |
Свинец | | 0.06 | Lead |
Платина | | 0.05 | Platinum |
Ртуть | | 0.05 | Mercury |
Медь | | 0.04 | Copper |
Цинк | | 0.03 | Zinc |
Олово | | 0.03 | Tin |
Плутоний | | 0.03 | Plutonium |
Йод | иод | 0.02 | Iodine |
Радий | | 0.015 | Radium |
Вольфрам | | 0.015 | Tungsten | wolfram
Никель | | 0.015 | Nickel |
Кобальт | | 0.01 | Cobalt |
Барий | | 0.008 | Barium |
Полоний | | 0.008 | Polonium |
Стронций | | 0.006 | Strontium |
Мышьяк | | 0.006 | Arsenic |
Бром | | 0.005 | Bromine |
Радон | | 0.005 | Radon |
Висмут | | 0.004 | Bismuth |
Селен | | 0.004 | Selenium |
Криптон | | 0.004 | Krypton |
Ксенон | | 0.004 | Xenon |
Цезий | | 0.004 | Caesium | cesium
Палладий | | 0.004 | Palladium |
Менделевий | | 0.003 | Mendelevium |
Иридий | | 0.003 | Iridium |
Осмий | | 0.003 | Osmium |
Молибден | | 0.003 | Molybdenum |
Цирконий | | 0.003 | Zirconium |
Рубидий | | 0.002 | Rubidium |
Родий | | 0.002 | Rhodium |
Ниобий | | 0.002 | Niobium |
Неодим | | 0.002 | Neodymium |
Тантал | | 0.002 | Tantalum |
Галлий | | 0.002 | Gallium |
Германий | | 0.002 | Germanium |
Кадмий | | 0.002 | Cadmium |
Сурьма | | 0.002 | Antimony | stibium
Торий | | 0.002 | Thorium |
Иттрий | | 0.0015 | Yttrium |
Рутений | | 0.001 | Ruthenium |
Гадолиний | | 0.001 | Gadolinium |
Лантан | | 0.001 | Lanthanum |
Церий | | 0.001 | Cerium |
Европий | | 0.001 | Europium |
Рений | | 0.001 | Rhenium |
Таллий | | 0.001 | Thallium |
Индий | | 0.001 | Indium |
Теллур | | 0.001 | Tellurium |
Технеций | | 0.001 | Technetium |
Франций | | 0.001 | Francium |
Нептуний | | 0.001 | Neptunium |
Америций | | 0.001 | Americium |
Кюрий | | 0.001 | Curium |
Иттербий | | 0.0008 | Ytterbium |
Самарий | | 0.0007 | Samarium |
Прометий | | 0.0007 | Promethium |
Актиний | | 0.0007 | Actinium |
Калифорний | | 0.0007 | Californium |
Эйнштейний | | 0.0007 | Einsteinium |
Нобелий | | 0.0007 | Nobelium |
Дубний | | 0.0007 | Dubnium |
Московий | | 0.0007 | Moscovium |
Тербий | | 0.0006 | Terbium |
Эрбий | | 0.0006 | Erbium |
Празеодим | | 0.0005 | Praseodymium |
Диспрозий | | 0.0005 | Dysprosium |
Гафний | | 0.0005 | Hafnium |
Берклий | | 0.0005 | Berkelium |
Фермий | | 0.0005 | Fermium |
Флеровий | | 0.0005 | Flerovium |
Оганесон | | 0.0005 | Oganesson |
Астат | | 0.0005 | Astatine |
Гольмий | | 0.0004 | Holmium |
Тулий | | 0.0004 | Thulium |
Лютеций | | 0.0004 | Lutetium |
Протактиний | | 0.0004 | Protactinium |
Лоуренсий | | 0.0004 | Lawrencium |
Резерфордий | | 0.0004 | Rutherfordium |
Сиборгий | | 0.0004 | Seaborgium |
Борий | | 0.0004 | Bohrium |
Хассий | | 0.0003 | Hassium |
Мейтнерий | | 0.0003 | Meitnerium |
Дармштадтий | | 0.0003 | Darmstadtium |
Рентгений | | 0.0003 | Roentgenium |
Коперниций | | 0.0003 | Copernicium |
Нихоний | | 0.0003 | Nihonium |
Ливерморий | | 0.0003 | Livermorium |
Теннессин | | 0.0003 | Tennessine |
"""

# ---------------- common ----------------
C1 = """
Холодильник | | 0.3 | Fridge | refrigerator
Стиральная машина | стиралка, стиральная машинка | 0.18 | Washing machine | washer
Пылесос | | 0.12 | Vacuum cleaner | vacuum, hoover
Микроволновка | микроволновая печь, свч | 0.08 | Microwave | microwave oven
Чайник | электрочайник | 0.05 | Kettle | electric kettle
Утюг | | 0.04 | Iron | clothes iron
Телевизор | телик | 0.03 | TV | television, telly
Посудомоечная машина | посудомойка | 0.03 | Dishwasher |
Плита | электроплита, газовая плита, варочная панель | 0.025 | Cooker | stove, hob
Фен | | 0.015 | Hair dryer | hairdryer
Мультиварка | | 0.015 | Multicooker | slow cooker, instant pot
Блендер | | 0.012 | Blender |
Миксер | | 0.01 | Mixer | hand mixer
Кофемашина | кофеварка | 0.01 | Coffee machine | coffee maker
Тостер | | 0.008 | Toaster |
Духовка | духовой шкаф | 0.008 | Oven |
Кондиционер | | 0.006 | Air conditioner | air conditioning
Робот-пылесос | | 0.006 | Robot vacuum | roomba
Обогреватель | тепловентилятор, радиатор | 0.005 | Heater | fan heater, space heater
Вентилятор | | 0.005 | Fan |
Мясорубка | | 0.005 | Meat grinder | mincer
Сушильная машина | сушилка | 0.004 | Tumble dryer | dryer
Хлебопечка | | 0.004 | Bread maker | bread machine
Кухонный комбайн | | 0.004 | Food processor |
Морозильник | морозильная камера | 0.004 | Freezer |
Вытяжка | | 0.003 | Cooker hood | extractor hood, range hood
Соковыжималка | | 0.003 | Juicer |
Аэрогриль | аэрофритюрница | 0.003 | Air fryer |
Бойлер | водонагреватель | 0.003 | Water heater | boiler
Швейная машинка | швейная машина | 0.003 | Sewing machine |
Компьютер | ноутбук | 0.003 | Computer | laptop
Увлажнитель воздуха | увлажнитель | 0.002 | Humidifier |
Электрогриль | гриль | 0.002 | Electric grill | grill
Вафельница | | 0.002 | Waffle maker | waffle iron
Электробритва | бритва | 0.002 | Electric shaver | shaver
Плойка | щипцы для завивки | 0.002 | Curling iron | curling tongs
Пароварка | | 0.002 | Steamer | food steamer
Отпариватель | | 0.002 | Garment steamer | clothes steamer
Кофемолка | | 0.002 | Coffee grinder |
Йогуртница | | 0.001 | Yogurt maker |
"""

C2 = """
Мона Лиза | джоконда, мона лиза джоконда | 0.33 | Mona Lisa | la gioconda, la joconde
Чёрный квадрат | черный квадрат | 0.12 | Black Square |
Утро в сосновом лесу | три медведя, мишки в сосновом лесу, мишки | 0.1 | Morning in a Pine Forest | three bears
Девятый вал | | 0.06 | The Ninth Wave | ninth wave
Звёздная ночь | звездная ночь | 0.05 | The Starry Night | starry night
Крик | | 0.04 | The Scream | scream
Тайная вечеря | | 0.03 | The Last Supper | last supper
Богатыри | три богатыря | 0.03 | Bogatyrs | the three bogatyrs, three warriors
Иван Грозный убивает своего сына | иван грозный и сын его иван | 0.02 | Ivan the Terrible and His Son Ivan | ivan the terrible killing his son
Бурлаки на Волге | бурлаки | 0.02 | Barge Haulers on the Volga | barge haulers, the volga boatmen
Грачи прилетели | | 0.015 | The Rooks Have Come Back | the rooks have returned
Последний день Помпеи | | 0.012 | The Last Day of Pompeii |
Сикстинская мадонна | | 0.01 | Sistine Madonna |
Рождение Венеры | | 0.01 | The Birth of Venus | birth of venus
Девочка с персиками | | 0.01 | Girl with Peaches |
Постоянство памяти | мягкие часы, текущие часы | 0.01 | The Persistence of Memory | melting clocks
Девушка с жемчужной серёжкой | девушка с жемчужной сережкой | 0.01 | Girl with a Pearl Earring |
Сотворение Адама | | 0.01 | The Creation of Adam | creation of adam
Подсолнухи | | 0.008 | Sunflowers |
Охотники на привале | | 0.008 | Hunters at Rest |
Алёнушка | аленушка | 0.008 | Alyonushka |
Опять двойка | | 0.008 | Bad Marks Again | another bad mark
Боярыня Морозова | | 0.006 | Boyarina Morozova |
Утро стрелецкой казни | | 0.004 | The Morning of the Streltsy Execution |
Явление Христа народу | | 0.004 | The Appearance of Christ Before the People |
Неизвестная | | 0.004 | Portrait of an Unknown Woman | unknown woman
Ночной дозор | | 0.004 | The Night Watch | night watch
Герника | | 0.004 | Guernica |
Поцелуй | | 0.004 | The Kiss |
Иван-царевич на Сером волке | | 0.004 | Ivan Tsarevich Riding the Grey Wolf |
Купание красного коня | | 0.003 | Bathing of a Red Horse |
Демон сидящий | демон | 0.003 | The Demon Seated | demon seated
Кувшинки | водяные лилии | 0.003 | Water Lilies |
Большая волна в Канагаве | волна | 0.003 | The Great Wave off Kanagawa | the great wave
Девочка на шаре | | 0.003 | Girl on a Ball |
Сад земных наслаждений | | 0.002 | The Garden of Earthly Delights |
Американская готика | | 0.002 | American Gothic |
Свобода, ведущая народ | | 0.002 | Liberty Leading the People |
Над вечным покоем | | 0.002 | Above Eternal Peace |
Лунная ночь на Днепре | | 0.002 | Moonlit Night on the Dnieper |
Золотая осень | | 0.002 | Golden Autumn |
Рожь | | 0.002 | Rye |
Возвращение блудного сына | | 0.002 | The Return of the Prodigal Son |
Дама с горностаем | | 0.002 | Lady with an Ermine |
Витрувианский человек | | 0.002 | Vitruvian Man |
Сын человеческий | | 0.002 | The Son of Man |
Впечатление. Восходящее солнце | впечатление | 0.002 | Impression, Sunrise |
Всадница | | 0.002 | The Horsewoman |
Портрет Пушкина | | 0.002 | Portrait of Pushkin |
Менины | | 0.001 | Las Meninas |
Завтрак на траве | | 0.001 | Le Déjeuner sur l'herbe | luncheon on the grass
Мадонна Литта | | 0.001 | Madonna Litta |
"""

C3 = """
Огурец | огурцы | 0.2 | Cucumber |
Помидор | помидоры, томат, томаты | 0.18 | Tomato |
Майонез | | 0.1 | Mayonnaise | mayo
Лук | зеленый лук | 0.06 | Onion | spring onion, green onion
Масло | растительное масло, подсолнечное масло, оливковое масло | 0.04 | Oil | olive oil, sunflower oil
Зелень | укроп, петрушка, кинза | 0.04 | Herbs | dill, parsley, coriander
Капуста | | 0.04 | Cabbage |
Морковь | морковка | 0.03 | Carrot |
Яйцо | яйца | 0.03 | Egg |
Сметана | | 0.02 | Sour cream | smetana
Картошка | картофель | 0.02 | Potato |
Колбаса | докторская колбаса | 0.02 | Sausage | boiled sausage
Перец | болгарский перец, сладкий перец, черный перец | 0.02 | Pepper | bell pepper, black pepper
Соль | | 0.02 | Salt |
Сыр | | 0.02 | Cheese |
Горошек | зеленый горошек | 0.02 | Peas | green peas
Курица | куриное филе | 0.015 | Chicken |
Кукуруза | | 0.015 | Sweetcorn | corn
Листья салата | салат латук, айсберг | 0.015 | Lettuce | iceberg
Редис | редиска | 0.01 | Radish |
Крабовые палочки | | 0.01 | Crab sticks |
Свёкла | свекла | 0.01 | Beetroot | beet
Оливки | маслины | 0.01 | Olives |
Сухарики | гренки | 0.01 | Croutons |
Авокадо | | 0.006 | Avocado |
Тунец | | 0.005 | Tuna |
Фасоль | | 0.005 | Beans |
Креветки | | 0.005 | Prawns | shrimp
Ветчина | | 0.005 | Ham |
Сельдь | селедка | 0.005 | Herring |
Фета | брынза | 0.005 | Feta | brynza
Орехи | грецкие орехи | 0.004 | Nuts | walnuts
Чеснок | | 0.004 | Garlic |
Лимонный сок | лимон | 0.004 | Lemon juice | lemon
Рукола | | 0.004 | Rocket | arugula
Яблоко | | 0.004 | Apple |
Грибы | | 0.004 | Mushrooms |
Мясо | говядина | 0.004 | Meat | beef
Заправка | соус | 0.004 | Dressing | sauce
Уксус | | 0.003 | Vinegar |
Шпинат | | 0.002 | Spinach |
Моцарелла | | 0.002 | Mozzarella |
Пармезан | | 0.002 | Parmesan |
Горчица | | 0.002 | Mustard |
Кунжут | | 0.002 | Sesame seeds | sesame
Рис | | 0.002 | Rice |
Ананас | | 0.002 | Pineapple |
Бекон | | 0.002 | Bacon |
Гранат | | 0.002 | Pomegranate |
Чернослив | | 0.001 | Prunes |
Изюм | | 0.001 | Raisins |
Анчоусы | | 0.001 | Anchovies |
"""

C4 = """
Сидят в телефоне | телефон, залипают в телефоне, смартфон | 0.25 | Scroll on the phone | phone, on the phone, smartphone
Пьют кофе | кофе, пьют чай, чай | 0.12 | Drink coffee | coffee, tea, drink tea
Болтают с коллегами | болтают, общаются | 0.1 | Chat with colleagues | chat, talk
Сидят в соцсетях | соцсети, инстаграм, телеграм | 0.06 | Browse social media | social media, instagram
Играют | игры, играют в игры | 0.05 | Play games | games
Спят | дремлют, сон | 0.04 | Sleep | nap, doze
Смотрят видео | ютуб, видео, смотрят котиков | 0.04 | Watch videos | youtube, videos
Едят | перекусывают, обедают | 0.04 | Eat | snack, have a snack
Курят | курилка, перекур | 0.03 | Smoke | smoke break
Смотрят в окно | | 0.03 | Look out of the window | stare out of the window
Сплетничают | сплетни | 0.025 | Gossip |
Листают новости | новости | 0.02 | Read the news | news
Рисуют | рисуют каракули, каракули | 0.015 | Doodle | draw, doodles
Ищут новую работу | ищут работу | 0.015 | Look for a new job | job hunting
Читают | книги | 0.015 | Read | books
Смотрят на часы | ждут конца дня | 0.015 | Watch the clock | wait for the end of the day
Покупают онлайн | онлайн шопинг, шопинг, маркетплейсы | 0.015 | Shop online | online shopping, shopping
Раскладывают пасьянс | пасьянс, косынка, сапер | 0.01 | Play solitaire | solitaire, minesweeper
Смотрят сериалы | сериалы | 0.01 | Watch series | tv series, binge-watch
Переписываются | переписка, чатятся | 0.01 | Text friends | texting, messaging
Делают вид, что работают | делают вид | 0.01 | Pretend to work | look busy
Слушают музыку | музыка | 0.008 | Listen to music | music
Гуляют по офису | ходят по офису | 0.008 | Wander around the office | walk around
Зевают | | 0.008 | Yawn |
Мечтают | | 0.008 | Daydream | dream
Планируют отпуск | считают дни до отпуска, отпуск | 0.006 | Plan a holiday | plan a vacation, holiday
Смотрят мемы | мемы | 0.006 | Look at memes | memes
Убирают на столе | наводят порядок | 0.006 | Tidy the desk | tidy up
Работают | | 0.006 | Work |
Звонят друзьям | звонят | 0.005 | Call friends | phone friends
Ходят в туалет | | 0.004 | Go to the toilet | bathroom break
Крутятся на стуле | | 0.004 | Spin on the chair | spin in the chair
Решают кроссворды | кроссворд, судоку | 0.004 | Do crosswords | crossword, sudoku
Учатся | онлайн курсы | 0.003 | Study | online courses
Медитируют | | 0.002 | Meditate |
Делают зарядку | разминка | 0.002 | Stretch | exercise, warm up
Флиртуют | | 0.002 | Flirt |
"""

C5 = """
Колобок | | 0.3 | Kolobok | the gingerbread man, the bun
Репка | | 0.15 | The Turnip | turnip, the giant turnip
Теремок | | 0.1 | Teremok | the little house
Курочка Ряба | | 0.08 | Ryaba the Hen | the speckled hen
Маша и медведь | | 0.05 | Masha and the Bear |
Морозко | | 0.04 | Morozko | father frost
Царевна-лягушка | | 0.04 | The Frog Princess | frog princess
Гуси-лебеди | | 0.03 | The Magic Swan Geese | swan geese
По щучьему велению | емеля | 0.03 | At the Pike's Command | emelya, by the pike's will
Сестрица Алёнушка и братец Иванушка | сестрица аленушка и братец иванушка, аленушка и иванушка | 0.02 | Sister Alyonushka and Brother Ivanushka |
Волк и семеро козлят | | 0.02 | The Wolf and the Seven Little Kids | the wolf and the seven kids
Лиса и журавль | | 0.015 | The Fox and the Crane |
Заюшкина избушка | лиса и заяц | 0.015 | The Hare's Hut | the fox and the hare
Каша из топора | | 0.015 | Axe Porridge | stone soup
Снегурочка | | 0.015 | The Snow Maiden | snegurochka
Лисичка-сестричка и серый волк | лиса и волк | 0.015 | The Fox and the Wolf |
Кот, петух и лиса | | 0.01 | The Cat, the Rooster and the Fox |
Крошечка-Хаврошечка | хаврошечка | 0.01 | Little Havroshechka | khavroshechka
Финист Ясный Сокол | финист ясный сокол, перышко финиста ясна сокола | 0.01 | Finist the Falcon | the feather of finist the falcon
Иван-царевич и серый волк | | 0.01 | Ivan Tsarevich and the Grey Wolf |
Сивка-бурка | | 0.01 | Sivka-Burka |
Петушок, золотой гребешок | петушок золотой гребешок | 0.008 | The Cockerel with the Golden Comb |
Василиса Прекрасная | | 0.006 | Vasilisa the Beautiful |
Кощей Бессмертный | смерть кощея | 0.006 | Koschei the Deathless |
Мальчик с пальчик | | 0.006 | Little Thumb | tom thumb
Летучий корабль | | 0.006 | The Flying Ship |
Молодильные яблоки | | 0.005 | The Rejuvenating Apples | apples of youth
Марья Моревна | | 0.004 | Marya Morevna |
Пойди туда, не знаю куда | пойди туда не знаю куда | 0.004 | Go I Know Not Whither |
Иван, крестьянский сын, и чудо-юдо | иван крестьянский сын и чудо юдо | 0.004 | Ivan the Peasant's Son and the Monster |
Вершки и корешки | мужик и медведь | 0.004 | Tops and Bottoms | the peasant and the bear
Жихарка | | 0.003 | Zhikharka |
Никита Кожемяка | | 0.003 | Nikita the Tanner |
Лисичка со скалочкой | | 0.002 | The Fox and the Rolling Pin |
Зимовье зверей | | 0.002 | The Animals' Winter Quarters |
Бобовое зёрнышко | бобовое зернышко | 0.002 | The Bean Seed |
Журавль и цапля | | 0.002 | The Crane and the Heron |
Семь Симеонов | | 0.001 | The Seven Simeons |
"""

C6 = """
Конфета | конфеты | 0.2 | Sweets | candy, sweet, bonbons
Сахар | | 0.12 | Sugar |
Торт | | 0.1 | Cake |
Мёд | мед | 0.08 | Honey |
Шоколад | | 0.08 | Chocolate |
Мороженое | | 0.04 | Ice cream |
Пирожное | | 0.03 | Pastry | pastries
Варенье | джем | 0.03 | Jam |
Фрукты | | 0.02 | Fruit |
Арбуз | | 0.015 | Watermelon |
Сгущёнка | сгущенка, сгущенное молоко | 0.015 | Condensed milk |
Банан | | 0.01 | Banana |
Печенье | | 0.01 | Biscuits | cookies
Компот | сок | 0.01 | Kompot | juice
Чай | сладкий чай | 0.01 | Tea | sweet tea
Жизнь | сладкая жизнь | 0.01 | Life | the sweet life, dolce vita
Сон | сладкий сон | 0.008 | Sleep | sweet dreams
Поцелуй | | 0.008 | Kiss |
Виноград | | 0.008 | Grapes |
Клубника | | 0.008 | Strawberries | strawberry
Пирог | | 0.008 | Pie |
Сахарная вата | вата | 0.008 | Candyfloss | cotton candy
Газировка | кола, лимонад | 0.008 | Fizzy drink | soda, cola, lemonade
Любовь | | 0.006 | Love |
Дыня | | 0.006 | Melon |
Зефир | | 0.006 | Marshmallow | zefir
Мармелад | | 0.006 | Jelly sweets | gummies
Карамель | леденец, чупа чупс | 0.006 | Caramel | lollipop, boiled sweet
Месть | сладкая месть | 0.005 | Revenge | sweet revenge
Парочка | сладкая парочка | 0.004 | Couple | sweet couple
Финики | | 0.004 | Dates |
Хурма | | 0.004 | Persimmon |
Груша | | 0.004 | Pear |
Халва | | 0.004 | Halva |
Сироп | | 0.004 | Syrup |
Вино | десертное вино | 0.004 | Wine | dessert wine
Голос | | 0.003 | Voice | sweet voice
Слова | сладкие речи, речи | 0.003 | Words | sweet talk
Кофе | | 0.003 | Coffee |
Морковь | | 0.003 | Carrot |
Малыш | ребенок | 0.003 | Baby | sweetie
Сладкий перец | перец | 0.003 | Sweet pepper | bell pepper
Пастила | | 0.002 | Pastila |
Свёкла | свекла | 0.002 | Beetroot | beet
Кукуруза | | 0.002 | Sweetcorn | corn
"""

C7 = """
Леонардо Ди Каприо | ди каприо, леонардо дикаприо, дикаприо | 0.2 | Leonardo DiCaprio | dicaprio
Джонни Депп | депп | 0.1 | Johnny Depp | depp
Брэд Питт | бред питт, питт | 0.06 | Brad Pitt | pitt
Анджелина Джоли | джоли | 0.05 | Angelina Jolie | jolie
Константин Хабенский | хабенский | 0.04 | Konstantin Khabensky | khabensky
Том Круз | | 0.04 | Tom Cruise | cruise
Джеки Чан | | 0.03 | Jackie Chan |
Сергей Безруков | безруков | 0.03 | Sergey Bezrukov | bezrukov
Юрий Никулин | никулин | 0.03 | Yuri Nikulin | nikulin
Андрей Миронов | | 0.03 | Andrei Mironov |
Мэрилин Монро | монро, мерилин монро | 0.025 | Marilyn Monroe | monroe
Джулия Робертс | | 0.02 | Julia Roberts |
Чарли Чаплин | чаплин | 0.02 | Charlie Chaplin | chaplin
Арнольд Шварценеггер | шварценеггер | 0.02 | Arnold Schwarzenegger | schwarzenegger, arnie
Скарлетт Йоханссон | | 0.015 | Scarlett Johansson |
Данила Козловский | козловский | 0.015 | Danila Kozlovsky | kozlovsky
Александр Петров | | 0.015 | Alexander Petrov |
Киану Ривз | | 0.015 | Keanu Reeves | keanu
Том Хэнкс | хэнкс | 0.015 | Tom Hanks | hanks
Олег Меньшиков | меньшиков | 0.012 | Oleg Menshikov | menshikov
Владимир Машков | машков | 0.012 | Vladimir Mashkov | mashkov
Сильвестр Сталлоне | сталлоне | 0.01 | Sylvester Stallone | stallone
Аль Пачино | | 0.01 | Al Pacino | pacino
Роберт Де Ниро | де ниро | 0.01 | Robert De Niro | de niro
Джим Керри | | 0.01 | Jim Carrey |
Мерил Стрип | | 0.008 | Meryl Streep |
Одри Хепбёрн | одри хепберн | 0.008 | Audrey Hepburn |
Райан Гослинг | гослинг | 0.008 | Ryan Gosling | gosling
Эмма Уотсон | | 0.008 | Emma Watson |
Евгений Леонов | леонов | 0.008 | Yevgeny Leonov | leonov
Фаина Раневская | раневская | 0.008 | Faina Ranevskaya | ranevskaya
Уилл Смит | | 0.008 | Will Smith |
Джордж Клуни | клуни | 0.006 | George Clooney | clooney
Бенедикт Камбербэтч | камбербэтч | 0.006 | Benedict Cumberbatch | cumberbatch
Дэниел Рэдклифф | | 0.006 | Daniel Radcliffe |
Николь Кидман | | 0.006 | Nicole Kidman |
Хью Джекман | | 0.006 | Hugh Jackman |
Олег Янковский | янковский | 0.006 | Oleg Yankovsky | yankovsky
Любовь Орлова | | 0.006 | Lyubov Orlova |
Людмила Гурченко | гурченко | 0.006 | Lyudmila Gurchenko | gurchenko
Сергей Бодров | бодров | 0.006 | Sergei Bodrov | bodrov
Владимир Высоцкий | высоцкий | 0.006 | Vladimir Vysotsky | vysotsky
Джейсон Стэйтем | стэйтем, стетхем | 0.006 | Jason Statham | statham
Ален Делон | | 0.006 | Alain Delon |
Пьер Ришар | | 0.006 | Pierre Richard |
Георгий Вицин | вицин | 0.005 | Georgy Vitsin | vitsin
Олег Табаков | табаков | 0.005 | Oleg Tabakov | tabakov
Анатолий Папанов | папанов | 0.005 | Anatoly Papanov | papanov
Морган Фриман | | 0.005 | Morgan Freeman |
Дуэйн Джонсон | скала | 0.005 | Dwayne Johnson | the rock
Иннокентий Смоктуновский | смоктуновский | 0.004 | Innokenty Smoktunovsky | smoktunovsky
Нонна Мордюкова | мордюкова | 0.004 | Nonna Mordyukova | mordyukova
Чулпан Хаматова | хаматова | 0.004 | Chulpan Khamatova | khamatova
Светлана Ходченкова | ходченкова | 0.004 | Svetlana Khodchenkova | khodchenkova
Леонид Куравлёв | куравлев | 0.004 | Leonid Kuravlyov | kuravlyov
Луи де Фюнес | де фюнес | 0.004 | Louis de Funès | de funes, louis de funes
Марго Робби | | 0.004 | Margot Robbie |
Тимоти Шаламе | шаламе | 0.004 | Timothée Chalamet | timothee chalamet, chalamet
Шон Коннери | | 0.003 | Sean Connery |
Кристиан Бейл | | 0.003 | Christian Bale |
Энтони Хопкинс | | 0.003 | Anthony Hopkins |
Зендея | | 0.003 | Zendaya |
"""

# ---------------- rejects ----------------
POTATO_WHY = {"оливье": "картошка там лишь один из ингредиентов", "винегрет": "картошка там лишь один из ингредиентов",
              "селедка под шубой": "картошка там лишь один из ингредиентов", "борщ": "картошка там не главное",
              "окрошка": "картошка там не главное", "картошка": "назовите блюдо, а не сам картофель",
              "картофель": "назовите блюдо, а не сам картофель"}
EN_POTATO_WHY = {"olivier salad": "potato is only one of the ingredients", "vinegret": "potato is only one of the ingredients",
                 "borscht": "potato is not the main thing in it", "okroshka": "potato is not the main thing in it",
                 "potato": "name a dish, not the potato itself", "potatoes": "name a dish, not the potato itself"}
FLAG_WHY = {"япония": "на флаге круг (солнце), а не звезда", "казахстан": "на флаге солнце и орёл, звезды нет",
            "киргизия": "на флаге солнце, звезды нет", "кыргызстан": "на флаге солнце, звезды нет",
            "тайвань": "на флаге солнце, а не звезда", "аргентина": "на флаге солнце, а не звезда",
            "уругвай": "на флаге солнце, а не звезда", "непал": "на флаге луна и солнце, звезды нет",
            "россия": "на флаге России звезды нет", "евросоюз": "это союз стран, а не страна",
            "ссср": "такой страны больше нет; засчитываются нынешние государства",
            "югославия": "такой страны больше нет; засчитываются нынешние государства"}
EN_FLAG_WHY = {"japan": "the flag has a disc (the sun), not a star", "kazakhstan": "the flag has a sun and an eagle, no star",
               "kyrgyzstan": "the flag has a sun, no star", "taiwan": "the flag has a sun, not a star",
               "argentina": "the flag has a sun, not a star", "uruguay": "the flag has a sun, not a star",
               "nepal": "the flag has a moon and a sun, no star", "russia": "the Russian flag has no star",
               "european union": "it is a union of countries, not a country",
               "ussr": "it no longer exists; only present-day states count",
               "soviet union": "it no longer exists; only present-day states count",
               "yugoslavia": "it no longer exists; only present-day states count"}
CLEAR_WHY = {"зеркало": "оно отражает свет, а не пропускает", "фольга": "она не пропускает свет",
             "молоко": "оно непрозрачное", "невидимка": "невидимое и прозрачное не одно и то же"}
EN_CLEAR_WHY = {"mirror": "it reflects light rather than letting it through", "foil": "it does not let light through",
                "milk": "it is opaque", "invisible man": "invisible and transparent are not the same"}
PEN_WHY = {"пушкин": "это настоящая фамилия", "толстой": "это настоящая фамилия", "лермонтов": "это настоящая фамилия",
           "набоков": "это настоящая фамилия; его псевдоним В. Сирин", "роулинг": "это её настоящее имя; её псевдоним Роберт Гэлбрейт",
           "стивен кинг": "это его настоящее имя; его псевдоним Ричард Бахман",
           "агата кристи": "это её настоящее имя (по мужу); её псевдоним Мэри Уэстмакотт"}
EN_PEN_WHY = {"pushkin": "it is his real name", "tolstoy": "it is his real name", "lermontov": "it is his real name",
              "nabokov": "it is his real name; his pen name was V. Sirin",
              "rowling": "it is her real name; her pen name is Robert Galbraith",
              "stephen king": "it is his real name; his pen name is Richard Bachman",
              "agatha christie": "it is her real (married) name; her pen name was Mary Westmacott"}
LAKE_WHY = {"иссык куль": "это озеро в Киргизии", "севан": "это озеро в Армении", "рица": "это озеро в Абхазии",
            "хубсугул": "это озеро в Монголии", "аральское море": "это озеро в Казахстане и Узбекистане",
            "сайма": "это озеро в Финляндии", "азовское море": "это море, а не озеро",
            "восток": "подледное озеро Восток в Антарктиде, хотя открыли его российские учёные",
            "рыбинское водохранилище": "это водохранилище, а не озеро",
            "куйбышевское водохранилище": "это водохранилище, а не озеро",
            "братское водохранилище": "это водохранилище, а не озеро"}
EN_LAKE_WHY = {"issyk kul": "it is a lake in Kyrgyzstan", "sevan": "it is a lake in Armenia", "ritsa": "it is a lake in Abkhazia",
               "khovsgol": "it is a lake in Mongolia", "aral sea": "it lies in Kazakhstan and Uzbekistan",
               "saimaa": "it is a lake in Finland", "sea of azov": "it is a sea, not a lake",
               "lake vostok": "it is under the ice of Antarctica, although Russian scientists discovered it",
               "rybinsk reservoir": "it is a reservoir, not a lake"}
OPERA_WHY = {"кошки": "это мюзикл", "призрак оперы": "это мюзикл", "нотр дам де пари": "это мюзикл",
             "летучая мышь": "это оперетта", "сильва": "это оперетта", "кармина бурана": "это кантата",
             "времена года": "это цикл концертов, а не балет и не опера"}
EN_OPERA_WHY = {"cats": "it is a musical", "the phantom of the opera": "it is a musical", "phantom of the opera": "it is a musical",
                "notre dame de paris": "it is a musical", "die fledermaus": "it is an operetta",
                "carmina burana": "it is a cantata", "the four seasons": "it is a set of concertos"}
ELEM_WHY = {"железо": "атомный номер 26, нужен больше 26", "марганец": "атомный номер 25", "хром": "атомный номер 24",
            "титан": "атомный номер 22", "кальций": "атомный номер 20", "калий": "атомный номер 19",
            "алюминий": "атомный номер 13", "магний": "атомный номер 12", "натрий": "атомный номер 11",
            "кислород": "атомный номер 8", "азот": "атомный номер 7", "углерод": "атомный номер 6",
            "литий": "атомный номер 3", "гелий": "атомный номер 2", "водород": "атомный номер 1",
            "сера": "атомный номер 16", "кремний": "атомный номер 14", "хлор": "атомный номер 17",
            "сталь": "это сплав, а не элемент", "бронза": "это сплав, а не элемент", "латунь": "это сплав, а не элемент"}
EN_ELEM_WHY = {"iron": "atomic number 26; it must be above 26", "manganese": "atomic number 25", "chromium": "atomic number 24",
               "titanium": "atomic number 22", "calcium": "atomic number 20", "potassium": "atomic number 19",
               "aluminium": "atomic number 13", "aluminum": "atomic number 13", "magnesium": "atomic number 12",
               "sodium": "atomic number 11", "oxygen": "atomic number 8", "nitrogen": "atomic number 7",
               "carbon": "atomic number 6", "lithium": "atomic number 3", "helium": "atomic number 2",
               "hydrogen": "atomic number 1", "sulfur": "atomic number 16", "silicon": "atomic number 14",
               "chlorine": "atomic number 17", "steel": "it is an alloy, not an element",
               "bronze": "it is an alloy, not an element", "brass": "it is an alloy, not an element"}
TALE_WHY = {"сказка о рыбаке и рыбке": "это сказка Пушкина", "конек горбунок": "это сказка Ершова",
            "аленький цветочек": "это сказка Аксакова", "двенадцать месяцев": "это сказка Маршака",
            "золушка": "это сказка Перро", "три медведя": "это сказка Льва Толстого по английскому сюжету",
            "мороз иванович": "это сказка Одоевского", "илья муромец": "это былина, а не сказка"}
EN_TALE_WHY = {"the tale of the fisherman and the fish": "it is a tale by Pushkin", "the humpbacked horse": "it is a tale by Yershov",
               "the scarlet flower": "it is a tale by Aksakov", "cinderella": "it is a tale by Perrault",
               "the story of the three bears": "it is Leo Tolstoy's retelling of an English story",
               "goldilocks": "it is an English tale", "ilya muromets": "it is a bylina, not a fairy tale"}

rare = [
    # Rösti: en.wikipedia.org/wiki/Rösti
    prompt("d4r1", "Назовите блюдо из картофеля", "Картофель в нём главный", ["блюдо", "из картофеля", "из картошки"], R1, 0.0005,
           list(POTATO_WHY),
           {"c": "Рёшти", "why": "швейцарская картофельная лепёшка; границу между немецкой и французской частями Швейцарии в шутку зовут «рёшти-ров» (Röstigraben)"},
           hint="Засчитывать блюда любой кухни, где картофель главный продукт: пюре, драники, фри, чипсы, запеканки, вареники и пирожки с картошкой, ньокки. Блюда, где картошка лишь один из многих ингредиентов (оливье, борщ, окрошка), и сам картофель без блюда не засчитывать.",
           why=POTATO_WHY,
           en={"text": "Name a potato dish", "note": "Potato is the main ingredient",
               "hint": "Count dishes of any cuisine where potato is the main ingredient: mash, potato pancakes, fries, crisps, bakes, potato dumplings and pies, gnocchi. Dishes where potato is just one of many ingredients (Olivier salad, borscht) and the potato itself do not count.",
               "strip": "dish, the, a", "reject": ", ".join(EN_POTATO_WHY), "why": EN_POTATO_WHY,
               "golden": "a Swiss potato cake; the border between German- and French-speaking Switzerland is jokingly called the Röstigraben, the \"rösti ditch\""}),
    # Tuvalu: en.wikipedia.org/wiki/Flag_of_Tuvalu, en.wikipedia.org/wiki/Tuvalu
    prompt("d4r2", "Назовите страну, на флаге которой есть звезда", "Звезда любой формы", ["страна", "флаг"], R2, 0.0005,
           list(FLAG_WHY),
           {"c": "Тувалу", "why": "на флаге девять звёзд, по одной на каждый из девяти островов, а название страны значит «восемь стоящих вместе»"},
           hint="Засчитывать нынешние государства, включая частично признанные (Косово), на флаге которых есть звезда любой формы: пятиконечная, шестиконечная (звезда Давида у Израиля), многолучевая (Малайзия, Азербайджан, Иордания), в том числе в гербе на флаге (Эфиопия, Словения). Солнце (Япония, Казахстан, Аргентина, Тайвань) не звезда. Исторические государства (СССР, Югославия) и союзы (Евросоюз) не засчитывать.",
           why=FLAG_WHY,
           en={"text": "Name a country with a star on its flag", "note": "A star of any shape",
               "hint": "Count present-day states, including partly recognised ones (Kosovo), whose flag has a star of any shape: five-pointed, six-pointed (the Star of David on Israel's), many-pointed (Malaysia, Azerbaijan, Jordan), including inside a coat of arms on the flag (Ethiopia, Slovenia). A sun (Japan, Kazakhstan, Argentina, Taiwan) is not a star. Former states (USSR, Yugoslavia) and unions (EU) do not count.",
               "strip": "country, flag, the", "reject": ", ".join(EN_FLAG_WHY), "why": EN_FLAG_WHY,
               "golden": "its flag has nine stars, one for each of its nine islands, yet the name Tuvalu means \"eight standing together\""}),
    # Glass frog: en.wikipedia.org/wiki/Glass_frog (read 2026-12-21): "the abdominal skin of some members of this family is
    # transparent and translucent"; "The internal viscera, including the heart, liver, and gastrointestinal tract, are visible through the skin."
    prompt("d4r3", "Назовите то, что бывает прозрачным", "", [], R3, 0.0005,
           list(CLEAR_WHY),
           {"c": "Стеклянная лягушка", "why": "у неё прозрачная кожа на брюшке: сквозь неё видно сердце и другие органы"},
           hint="Засчитывать всё, что бывает прозрачным или полупрозрачным в прямом смысле (стекло, вода, медуза, тюль) или в устойчивом переносном (прозрачный намёк, прозрачные выборы). То, что отражает или не пропускает свет (зеркало, фольга, молоко), не засчитывать.",
           why=CLEAR_WHY,
           en={"text": "Name something that can be transparent",
               "hint": "Count anything that can be transparent or see-through, literally (glass, water, jellyfish, net curtains) or in a set figurative phrase (transparent elections). Things that reflect light or block it (mirror, foil, milk) do not count.",
               "strip": "the, a", "reject": ", ".join(EN_CLEAR_WHY), "why": EN_CLEAR_WHY,
               "golden": "the skin on its belly is see-through: you can watch its heart and other organs"}),
    # Kir Bulychev: ru.wikipedia.org/wiki/Кир_Булычёв
    prompt("d4r4", "Назовите псевдоним писателя или поэта", "Любой страны", ["псевдоним", "писатель", "поэт"], R4, 0.0005,
           list(PEN_WHY),
           {"c": "Кир Булычёв", "why": "псевдоним сложен из имени жены Киры и девичьей фамилии матери; своё настоящее имя (Игорь Можейко) писатель скрывал до 1982 года"},
           hint="Засчитывать литературные псевдонимы писателей и поэтов любой страны (Горький, Марк Твен, Ахматова, Вольтер), в том числе коллективные (Козьма Прутков) и вторые псевдонимы известных авторов (Роберт Гэлбрейт у Роулинг, Ричард Бахман у Стивена Кинга). Можно назвать только фамилию псевдонима. Настоящие имена (Пушкин, Толстой, Набоков, Роулинг) не засчитывать.",
           why=PEN_WHY,
           en={"text": "Name a pen name of a writer or poet", "note": "Any country",
               "hint": "Count literary pen names of writers and poets of any country (Gorky, Mark Twain, George Orwell, Voltaire), including collective ones (Kozma Prutkov) and second pen names of famous authors (Robert Galbraith for Rowling, Richard Bachman for Stephen King). The surname of the pen name alone is enough. Real names (Pushkin, Tolstoy, Nabokov, Rowling) do not count.",
               "strip": "pen name, pseudonym, writer, poet, the", "reject": ", ".join(EN_PEN_WHY), "why": EN_PEN_WHY,
               "golden": "the pen name joins his wife's first name, Kira, and his mother's maiden name; he kept his real name (Igor Mozheyko) secret until 1982"}),
    # Svetloyar: ru.wikipedia.org/wiki/Светлояр (read 2026-12-21): Нижегородская область; at Светлый Яр "стоит невидимый град
    # Божиих святых, град Великий Китеж"; film about "поиске невидимого Града Китежа под гладью озера Светлояр".
    prompt("d4r5", "Назовите озеро России", "", ["озеро"], R5, 0.0005,
           list(LAKE_WHY),
           {"c": "Светлояр", "why": "с этим озером в Нижегородской области связана легенда о невидимом граде Китеже, который ушёл под воду"},
           hint="Засчитывать природные озёра, целиком или частично лежащие в России, включая солёные (Эльтон, Баскунчак). Каспийское море засчитывать: по географии это бессточное озеро, часть его берега в России. Водохранилища, моря и озёра других стран (Иссык-Куль, Севан, Рица) не засчитывать.",
           why=LAKE_WHY,
           en={"text": "Name a lake in Russia",
               "hint": "Count natural lakes wholly or partly in Russia, salt lakes included (Elton, Baskunchak). The Caspian Sea counts: geographically it is an endorheic lake and part of its shore is Russian. Reservoirs, seas and lakes of other countries (Issyk-Kul, Sevan, Ritsa) do not count.",
               "strip": "lake, the", "reject": ", ".join(EN_LAKE_WHY), "why": EN_LAKE_WHY,
               "golden": "this lake in Nizhny Novgorod Oblast is tied to the legend of the invisible city of Kitezh, which sank beneath the water"}),
    # Iolanta: en.wikipedia.org/wiki/Iolanta
    prompt("d4r6", "Назовите оперу или балет", "Любой эпохи", ["опера", "балет"], R6, 0.0005,
           list(OPERA_WHY),
           {"c": "Иоланта", "why": "последняя опера Чайковского; премьера 18 декабря 1892 года в Мариинском театре шла в один вечер с «Щелкунчиком»"},
           hint="Засчитывать оперы и балеты любой эпохи и страны, включая рок-оперы («Юнона и Авось», «Иисус Христос -- суперзвезда») и одноактные балеты («Болеро»). Мюзиклы («Кошки», «Призрак оперы», «Нотр-Дам де Пари»), оперетты («Летучая мышь», «Сильва») и кантаты («Кармина Бурана») не засчитывать.",
           why=OPERA_WHY,
           en={"text": "Name an opera or a ballet", "note": "Any era",
               "hint": "Count operas and ballets of any era and country, including rock operas (Jesus Christ Superstar, Juno and Avos) and one-act ballets (Boléro). Musicals (Cats, The Phantom of the Opera, Notre-Dame de Paris), operettas (Die Fledermaus) and cantatas (Carmina Burana) do not count.",
               "strip": "opera, ballet, the", "reject": ", ".join(EN_OPERA_WHY), "why": EN_OPERA_WHY,
               "golden": "Tchaikovsky's last opera; it premiered on 18 December 1892 at the Mariinsky Theatre on a double bill with The Nutcracker"}),
    # Ytterbium: en.wikipedia.org/wiki/Ytterby (read 2026-12-21): "the chemical elements yttrium (Y), terbium (Tb), erbium (Er),
    # and ytterbium (Yb) are all named after Ytterby", "a village on the Swedish island of Resarö".
    prompt("d4r7", "Назовите химический элемент тяжелее железа (атомный номер больше 26)", "От кобальта (27) до оганесона (118)",
           ["элемент", "химический элемент"], R7, 0.0005,
           list(ELEM_WHY),
           {"c": "Иттербий", "why": "назван в честь шведской деревни Иттербю; от неё же получили имена ещё три элемента: иттрий, тербий и эрбий"},
           hint="Засчитывать химические элементы с атомным номером от 27 (кобальт) до 118 (оганесон), всего 92. Символ элемента (Au, Pb) засчитывать как сам элемент. Элементы с номером 26 и меньше (железо, титан, алюминий, кислород) и сплавы (сталь, бронза) не засчитывать.",
           why=ELEM_WHY,
           en={"text": "Name a chemical element heavier than iron (atomic number above 26)", "note": "From cobalt (27) to oganesson (118)",
               "hint": "Count chemical elements with atomic numbers 27 (cobalt) to 118 (oganesson), 92 in all. An element symbol (Au, Pb) counts as the element. Elements with number 26 or lower (iron, titanium, aluminium, oxygen) and alloys (steel, bronze) do not count.",
               "strip": "element, chemical element, the", "reject": ", ".join(EN_ELEM_WHY), "why": EN_ELEM_WHY,
               "golden": "named after the Swedish village of Ytterby, which also gave its name to three more elements: yttrium, terbium and erbium"}),
]

common = [
    prompt("d4c1", "Назовите бытовую технику", "", ["техника", "бытовая техника"], C1, 0.002, ["розетка", "лампа"],
           hint="Засчитывать электроприборы для дома, крупные и мелкие: холодильник, стиральная машина, пылесос, чайник, фен, телевизор, компьютер. Мебель, посуду без мотора и электрику (розетка, лампа) не засчитывать.",
           why={"розетка": "это электрика, а не техника", "лампа": "это светильник, а не бытовая техника"},
           en={"text": "Name a household appliance", "strip": "appliance, the, a",
               "hint": "Count electrical appliances for the home, large or small: fridge, washing machine, vacuum cleaner, kettle, hair dryer, TV, computer. Furniture, non-electric kitchenware and wiring (socket, lamp) do not count.",
               "reject": "socket, lamp", "why": {"socket": "it is wiring, not an appliance", "lamp": "it is a light, not an appliance"}}),
    prompt("d4c2", "Назовите известную картину", "Название картины", ["картина"], C2, 0.002, ["ван гог", "айвазовский", "шишкин"],
           hint="Засчитывать названия известных картин и рисунков любой эпохи. Имя художника вместо картины не засчитывать.",
           why={"ван гог": "это художник; назовите картину", "айвазовский": "это художник; назовите картину",
                "шишкин": "это художник; назовите картину"},
           en={"text": "Name a famous painting", "note": "The title of the painting", "strip": "painting, the",
               "hint": "Count titles of famous paintings and drawings of any era. A painter's name instead of a painting does not count.",
               "reject": "van gogh, aivazovsky, shishkin",
               "why": {"van gogh": "that is a painter; name a painting", "aivazovsky": "that is a painter; name a painting",
                       "shishkin": "that is a painter; name a painting"}}),
    prompt("d4c3", "Назовите то, что кладут в салат", "", [], C3, 0.002, ["салат"],
           why={"салат": "назовите то, что кладут в салат"},
           en={"text": "Name something people put in a salad", "reject": "salad", "why": {"salad": "name something that goes into a salad"}}),
    prompt("d4c4", "Назовите то, что делают на работе, когда скучно", "", [], C4, 0.002, [],
           en={"text": "Name something people do at work when they are bored"}),
    prompt("d4c5", "Назовите русскую народную сказку", "", ["сказка", "русская народная сказка"], C5, 0.002, list(TALE_WHY),
           hint="Засчитывать русские народные сказки, в том числе в известных обработках (Афанасьев, Толстой, Булатов). Авторские сказки (Пушкин, Ершов, Аксаков, Маршак, Перро) и былины не засчитывать.",
           why=TALE_WHY,
           en={"text": "Name a Russian folk tale", "strip": "tale, fairy tale, folk tale, the",
               "hint": "Count Russian folk tales, including well-known retellings (Afanasyev, Tolstoy, Bulatov). Literary tales by named authors (Pushkin, Yershov, Aksakov, Perrault) and byliny do not count.",
               "reject": ", ".join(EN_TALE_WHY), "why": EN_TALE_WHY}),
    prompt("d4c6", "Назовите то, что бывает сладким", "", [], C6, 0.002, ["соль", "лимон"],
           why={"соль": "она солёная", "лимон": "он кислый"},
           en={"text": "Name something that can be sweet", "reject": "salt, lemon",
               "why": {"salt": "it is salty", "lemon": "it is sour"}}),
    prompt("d4c7", "Назовите известного актёра или актрису", "Кино, театр или сериалы", ["актер", "актриса"], C7, 0.002, [],
           en={"text": "Name a famous actor or actress", "note": "Film, theatre or TV", "strip": "actor, actress, the"}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 4, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day4.json (written by scripts/gen_day4.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
