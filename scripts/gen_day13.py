"""Generate content/days/day13.json and content/en/day13_en.txt (game day 13, 2027-01-02).

Usage (from the project folder):
    python scripts/gen_day13.py content/days/day13.json content/en/day13_en.txt
    python scripts/add_en.py content/days/day13.json content/en/day13_en.txt
    python scripts/verify_day.py content/days/day13.json

Prompts d13r1..d13r7 (rare), d13c1..d13c7 (common) as assigned by the owner.
Answer line: Ru | ru aliases | share | En | en aliases. Shares are eyeball estimates (unverified), as on earlier days.
Golden facts were checked against Wikipedia on 2027-01-01 (URL above each rare prompt).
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
        if "r" in pid[3:4]:
            # rare: keep the leader (step band 1-3), shrink the tail
            top = max(a["s"] for a in answers)
            f = (0.93 - top) / (tot - top)
            for a in answers:
                if a["s"] != top:
                    a["s"] = float(f"{a['s'] * f:.3g}")
        else:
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


# ---------------- d13r1 country whose capital is not its largest city ----------------
# Golden: en.wikipedia.org/wiki/Ngerulmud (lead, read 2027-01-01): "With no permanent fixed population, it is the least-populous
# capital city of a sovereign nation in the world"; "It replaced Koror City as the capital in October 2006."
# (Швейцария was the first pick, moved out: a well-known answer, share raised to a realistic 0.04.)
R1 = """
Австралия | | 0.2 | Australia |
Турция | турецкая республика | 0.12 | Turkey | turkiye, türkiye
США | сша, америка, соединенные штаты, соединённые штаты, соединенные штаты америки | 0.11 | United States | usa, us, america, the united states
Канада | | 0.08 | Canada |
Бразилия | | 0.07 | Brazil |
Индия | | 0.03 | India |
Китай | кнр | 0.03 | China | prc
Новая Зеландия | | 0.03 | New Zealand |
Казахстан | | 0.03 | Kazakhstan |
Пакистан | | 0.02 | Pakistan |
Марокко | | 0.02 | Morocco |
Нигерия | | 0.02 | Nigeria |
Южная Африка | юар | 0.02 | South Africa | rsa
Вьетнам | | 0.02 | Vietnam | viet nam
Мьянма | бирма | 0.015 | Myanmar | burma
Танзания | | 0.015 | Tanzania |
Бельгия | | 0.01 | Belgium |
Кот-д'Ивуар | кот д ивуар, берег слоновой кости | 0.01 | Ivory Coast | cote d'ivoire, côte d'ivoire
Эквадор | | 0.01 | Ecuador |
Боливия | | 0.006 | Bolivia |
Шри-Ланка | | 0.005 | Sri Lanka |
Камерун | | 0.005 | Cameroon |
Бенин | | 0.003 | Benin |
Белиз | | 0.002 | Belize |
Швейцария | | 0.04 | Switzerland |
Палау | | 0.001 | Palau |
Бурунди | | 0.0008 | Burundi |
Гамбия | | 0.0008 | Gambia | the gambia
Микронезия | | 0.0005 | Micronesia |
Эсватини | свазиленд | 0.0005 | Eswatini | swaziland
Экваториальная Гвинея | | 0.0005 | Equatorial Guinea |
Сент-Люсия | | 0.0003 | Saint Lucia | st lucia
Тринидад и Тобаго | | 0.0003 | Trinidad and Tobago | trinidad
Мальта | | 0.0003 | Malta |
"""

# ---------------- d13r2 word from Italian ----------------
# Golden: en.wikipedia.org/wiki/Venetian_Ghetto § Etymology (read 2027-01-01): "ghetto comes from giotto or geto, meaning
# "foundry", since the first Jewish quarter was near a foundry that once made cannons" (the page gives it as one theory).
R2 = """
Пицца | | 0.17 | Pizza |
Паста | | 0.09 | Pasta |
Опера | | 0.06 | Opera |
Макароны | | 0.05 | Macaroni |
Спагетти | | 0.04 | Spaghetti |
Маэстро | | 0.04 | Maestro |
Лазанья | | 0.03 | Lasagna | lasagne
Капучино | каппучино | 0.03 | Cappuccino |
Эспрессо | экспрессо | 0.03 | Espresso |
Тирамису | | 0.025 | Tiramisu |
Пармезан | | 0.02 | Parmesan |
Моцарелла | | 0.02 | Mozzarella |
Карнавал | | 0.02 | Carnival |
Вилла | | 0.02 | Villa |
Фасад | | 0.015 | Facade | façade
Балкон | | 0.015 | Balcony |
Гондола | | 0.015 | Gondola |
Мафия | | 0.015 | Mafia |
Бандит | | 0.012 | Bandit |
Банк | | 0.012 | Bank |
Ария | | 0.012 | Aria |
Соната | | 0.01 | Sonata |
Виолончель | | 0.01 | Cello | violoncello
Концерт | | 0.01 | Concert |
Сопрано | | 0.008 | Soprano |
Тенор | | 0.008 | Tenor |
Виртуоз | | 0.008 | Virtuoso |
Помидор | | 0.008 | Tomato | pomodoro
Брокколи | | 0.008 | Broccoli |
Салями | | 0.008 | Salami |
Равиоли | | 0.006 | Ravioli |
Ризотто | | 0.006 | Risotto |
Вендетта | | 0.006 | Vendetta |
Карантин | | 0.006 | Quarantine |
Фиаско | | 0.006 | Fiasco |
Лагуна | | 0.005 | Lagoon |
Регата | | 0.005 | Regatta |
Мозаика | | 0.005 | Mosaic |
Фреска | | 0.005 | Fresco |
Пиано | пианино | 0.005 | Piano | pianino
Сальдо | | 0.004 | Saldo (balance) | balance
Банкрот | | 0.004 | Bankrupt |
Лотерея | | 0.004 | Lottery |
Арсенал | | 0.004 | Arsenal |
Казарма | | 0.003 | Barracks |
Дилетант | | 0.003 | Dilettante | amateur
Шпион | | 0.003 | Spy |
Импресарио | | 0.003 | Impresario |
Кредит | | 0.003 | Credit |
Пепперони | | 0.003 | Pepperoni |
Граппа | | 0.002 | Grappa |
Гетто | | 0.002 | Ghetto |
Сольфеджио | | 0.0015 | Solfeggio |
Бельканто | | 0.001 | Bel canto |
Пандус | | 0.0008 | Ramp | pandus
Бордюр | | 0.0005 | Curb | kerb
Картуш | | 0.0003 | Cartouche |
"""

# ---------------- d13r3 Star Wars character ----------------
# Golden: en.wikipedia.org/wiki/Wilhuff_Tarkin § "Creation and portrayal" (read 2027-01-01): for Rogue One, a "3D CGI mask
# which was augmented and mapped to actor Guy Henry's face".
R3 = """
Дарт Вейдер | вейдер, дарт вэйдер, вэйдер | 0.2 | Darth Vader | vader
Йода | мастер йода | 0.16 | Yoda | master yoda
Люк Скайуокер | люк, скайуокер, люк скайвокер | 0.12 | Luke Skywalker | luke, skywalker
Хан Соло | хан, соло | 0.08 | Han Solo | han, solo
Лея Органа | лея, принцесса лея | 0.06 | Princess Leia | leia, leia organa
Чубакка | чуви | 0.05 | Chewbacca | chewie
Оби-Ван Кеноби | оби ван, оби-ван, кеноби, оби ван кеноби | 0.05 | Obi-Wan Kenobi | obi-wan, obi wan, kenobi
R2-D2 | р2д2, р2-д2, артушка | 0.03 | R2-D2 | r2d2, artoo
C-3PO | с3по, с-3по, трипио | 0.03 | C-3PO | c3po, threepio
Палпатин | император, дарт сидиус, сидиус, император палпатин | 0.03 | Palpatine | emperor, darth sidious, sidious
Энакин Скайуокер | энакин | 0.03 | Anakin Skywalker | anakin
Джа-Джа Бинкс | джа джа бинкс, джа-джа | 0.02 | Jar Jar Binks | jar jar
Мандалорец | дин джарин | 0.02 | The Mandalorian | din djarin
Грогу | малыш йода, бэби йода | 0.02 | Grogu | baby yoda
Кайло Рен | кайло | 0.02 | Kylo Ren | kylo
Рей | | 0.02 | Rey |
Падме Амидала | падме, амидала | 0.015 | Padmé Amidala | padme, padme amidala
Бобба Фетт | бобба | 0.015 | Boba Fett | boba
Дарт Мол | мол | 0.012 | Darth Maul | maul
BB-8 | бб8, бб-8 | 0.012 | BB-8 | bb8
Мейс Винду | винду | 0.01 | Mace Windu | windu
Асока Тано | асока | 0.01 | Ahsoka Tano | ahsoka
Джабба Хатт | джабба | 0.01 | Jabba the Hutt | jabba
Граф Дуку | дуку, дарт тиранус | 0.008 | Count Dooku | dooku
Лэндо Калриссиан | лэндо, ландо калриссиан | 0.008 | Lando Calrissian | lando
Финн | | 0.008 | Finn |
По Дамерон | по | 0.008 | Poe Dameron | poe
Квай-Гон Джинн | квай гон, квай-гон | 0.006 | Qui-Gon Jinn | qui-gon
Генерал Гривус | гривус | 0.006 | General Grievous | grievous
Джанго Фетт | джанго | 0.006 | Jango Fett | jango
Адмирал Акбар | акбар | 0.004 | Admiral Ackbar | ackbar
Кассиан Андор | андор | 0.004 | Cassian Andor | andor
Джин Эрсо | | 0.003 | Jyn Erso | jyn
Дарт Бейн | | 0.002 | Darth Bane |
Гран мофф Таркин | таркин, гранд мофф таркин | 0.002 | Grand Moff Tarkin | tarkin, wilhuff tarkin
Бейл Органа | | 0.002 | Bail Organa |
К-2SO | к2со, к-2со | 0.002 | K-2SO | k2so
Мон Мотма | | 0.0015 | Mon Mothma |
Сабина Врен | | 0.0015 | Sabine Wren |
Эзра Бриджер | | 0.0015 | Ezra Bridger |
Трауна | гранд адмирал трауна | 0.0015 | Grand Admiral Thrawn | thrawn
Дарт Ревен | ревен | 0.001 | Darth Revan | revan
Кэнан Джаррус | | 0.001 | Kanan Jarrus |
Кал Кестис | | 0.001 | Cal Kestis |
Ки-Ади-Мунди | ки ади мунди | 0.0005 | Ki-Adi-Mundi |
Шаак Ти | | 0.0005 | Shaak Ti |
Пло Кун | | 0.0005 | Plo Koon |
Хондо Онака | | 0.0005 | Hondo Ohnaka |
Гален Марек | старкиллер | 0.0005 | Galen Marek | starkiller
Вэджи Антиллес | | 0.0003 | Wedge Antilles | wedge
Дарт Нихилус | | 0.0003 | Darth Nihilus |
"""

# ---------------- d13r4 Georgian dish ----------------
# Golden: ru.wikipedia.org/wiki/Чахохбили (lead, read 2027-01-01): «Первоначально делалось из мяса фазана
# (груз. ხოხობი [хохоби])».
R4 = """
Хинкали | | 0.2 | Khinkali |
Хачапури | хачапури по имеретински, имеретинский хачапури | 0.18 | Khachapuri |
Хачапури по-аджарски | аджарский хачапури, по аджарски, хачапури лодочка, лодочка | 0.06 | Adjarian khachapuri | acharuli khachapuri, khachapuri boat
Шашлык | мцвади | 0.03 | Shashlik | mtsvadi, shish kebab
Харчо | | 0.05 | Kharcho |
Сациви | | 0.05 | Satsivi |
Лобио | | 0.05 | Lobio |
Чурчхела | чурчхела | 0.04 | Churchkhela |
Ткемали | | 0.03 | Tkemali |
Чача | | 0.025 | Chacha |
Аджика | | 0.02 | Adjika |
Боржоми | | 0.02 | Borjomi |
Пхали | | 0.02 | Pkhali |
Сулугуни | | 0.015 | Sulguni |
Купаты | | 0.012 | Kupaty |
Чакапули | | 0.01 | Chakapuli |
Сацебели | | 0.01 | Satsebeli |
Саперави | | 0.008 | Saperavi |
Цинандали | | 0.008 | Tsinandali |
Тархун | лимонад тархун | 0.008 | Tarkhun (tarragon lemonade) | tarhun
Чихиртма | | 0.006 | Chikhirtma |
Гозинаки | | 0.006 | Gozinaki |
Аджапсандали | | 0.006 | Ajapsandali |
Чанахи | | 0.006 | Chanakhi |
Лобиани | | 0.006 | Lobiani |
Бадриджани | баклажаны с орехами | 0.004 | Badrijani | badrijani nigvzit
Мчади | | 0.004 | Mchadi |
Шоти | шотис пури | 0.004 | Shotis puri | shoti
Хашлама | | 0.004 | Khashlama |
Хаши | | 0.004 | Khashi |
Киндзмараули | | 0.004 | Kindzmarauli |
Хванчкара | | 0.004 | Khvanchkara |
Сванская соль | | 0.004 | Svan salt |
Шкмерули | чкмерули | 0.004 | Shkmeruli | chkmeruli
Мацони | | 0.003 | Matsoni |
Гоми | | 0.002 | Gomi |
Чахохбили | | 0.002 | Chakhokhbili |
Пеламуши | | 0.002 | Pelamushi |
Толма | долма по грузински | 0.001 | Tolma |
Чашушули | | 0.001 | Chashushuli |
Кубдари | | 0.001 | Kubdari |
Тклапи | | 0.001 | Tklapi |
Чвиштари | чвишдари | 0.001 | Chvishtari |
Эларджи | | 0.0008 | Elarji |
Татара | | 0.0005 | Tatara |
Лагидзе | лимонад лагидзе | 0.0005 | Lagidze water |
"""

# ---------------- d13r5 something you can tie ----------------
# Golden: en.wikipedia.org/wiki/Gordian_Knot (lead, read 2027-01-01): "Reputedly, whoever could untie it would be destined
# to rule all of Asia"; Alexander "dramatically sliced through it with his sword".
R5 = """
Шнурки | шнурок, шнуровка, шнуры | 0.2 | Shoelaces | laces, shoelace
Галстук | | 0.12 | Tie | necktie
Узел | узелок, узлы | 0.08 | Knot | knots
Бант | бантик, банты | 0.07 | Bow | ribbon bow
Ботинки | обувь, кроссовки | 0.04 | Shoes | boots, trainers
Верёвка | веревка, канат, трос | 0.04 | Rope | cord, string
Платок | косынка, бандана, шарф | 0.04 | Scarf | headscarf, bandana
Глаза | повязка на глаза | 0.03 | Eyes (blindfold) | blindfold
Фартук | завязки | 0.03 | Apron |
Хвост | хвостик, волосы | 0.03 | Ponytail | hair
Пояс | ремень, кушак, халат | 0.025 | Belt | sash
Лента | ленточка, тесьма | 0.02 | Ribbon | tape
Пакет | мешок, мешочек | 0.02 | Bag | sack
Бабочка | галстук бабочка | 0.015 | Bow tie |
Разговор | беседа | 0.012 | Conversation | talk
Драка | потасовка, бой | 0.012 | Fight | brawl
Знакомство | знакомства, отношения | 0.012 | Acquaintance | relationship
Морской узел | | 0.01 | Sea knot | nautical knot
Шапка | капюшон | 0.01 | Hat | hood
Рюкзак | | 0.008 | Backpack |
Бинт | повязка | 0.008 | Bandage |
Жгут | | 0.006 | Tourniquet |
Купальник | бикини | 0.006 | Swimsuit | bikini
Шторы | занавески | 0.005 | Curtains | drapes
Завязать с прошлым | прошлое | 0.004 | The past | to quit
Ремешок | | 0.004 | Strap |
Рукава | | 0.002 | Sleeves |
Сюжет | | 0.002 | Plot |
Гордиев узел | гордиев | 0.0015 | Gordian knot | gordian
Трусы | | 0.001 | Underpants |
Нервы | нервы в узел | 0.001 | Nerves |
Рот | | 0.0008 | Mouth |
Пупок | | 0.0005 | Navel | belly button
Язык | | 0.0005 | Tongue |
"""

# ---------------- d13r6 city with a metro ----------------
# Golden: en.wikipedia.org/wiki/Lausanne_Métro (lead, read 2027-01-01): "Upon the opening of Line M2, Lausanne replaced
# Rennes, France, as the smallest city in the world to have a full metro system."
R6 = """
Москва | | 0.22 | Moscow |
Санкт-Петербург | питер, петербург, спб, ленинград | 0.13 | Saint Petersburg | st petersburg, petersburg
Нью-Йорк | нью йорк | 0.07 | New York |
Париж | | 0.07 | Paris |
Лондон | | 0.06 | London |
Киев | | 0.04 | Kyiv | kiev
Минск | | 0.03 | Minsk |
Берлин | | 0.03 | Berlin |
Токио | | 0.03 | Tokyo |
Новосибирск | | 0.02 | Novosibirsk |
Екатеринбург | | 0.02 | Yekaterinburg | ekaterinburg
Пекин | | 0.02 | Beijing | peking
Шанхай | | 0.02 | Shanghai |
Мадрид | | 0.02 | Madrid |
Рим | | 0.02 | Rome |
Прага | | 0.02 | Prague |
Будапешт | | 0.02 | Budapest |
Нижний Новгород | | 0.015 | Nizhny Novgorod |
Казань | | 0.015 | Kazan |
Харьков | | 0.015 | Kharkiv | kharkov
Барселона | | 0.015 | Barcelona |
Вена | | 0.015 | Vienna |
Варшава | | 0.015 | Warsaw |
Стамбул | | 0.015 | Istanbul |
Баку | | 0.015 | Baku |
Ереван | | 0.012 | Yerevan |
Тбилиси | | 0.012 | Tbilisi |
Ташкент | | 0.012 | Tashkent |
Сеул | | 0.012 | Seoul |
Дубай | | 0.012 | Dubai |
Мехико | | 0.012 | Mexico City |
Самара | | 0.01 | Samara |
Днепр | днепропетровск | 0.01 | Dnipro | dnipropetrovsk
Алматы | алма ата | 0.01 | Almaty |
Милан | | 0.01 | Milan |
Стокгольм | | 0.01 | Stockholm |
Копенгаген | | 0.01 | Copenhagen |
Афины | | 0.01 | Athens |
Бангкок | | 0.01 | Bangkok |
Хельсинки | | 0.008 | Helsinki |
Лиссабон | | 0.008 | Lisbon |
Сингапур | | 0.008 | Singapore |
Дели | | 0.008 | Delhi |
Каир | | 0.008 | Cairo |
Сантьяго | | 0.008 | Santiago |
Вашингтон | | 0.008 | Washington |
Гонконг | | 0.006 | Hong Kong |
Тегеран | | 0.006 | Tehran |
Бухарест | | 0.006 | Bucharest |
София | | 0.006 | Sofia |
Амстердам | | 0.006 | Amsterdam |
Брюссель | | 0.006 | Brussels |
Мюнхен | | 0.006 | Munich |
Буэнос-Айрес | буэнос айрес | 0.006 | Buenos Aires |
Сан-Паулу | сан паулу | 0.006 | Sao Paulo | são paulo
Лос-Анджелес | лос анджелес | 0.006 | Los Angeles |
Чикаго | | 0.005 | Chicago |
Сан-Франциско | сан франциско | 0.005 | San Francisco |
Монреаль | | 0.005 | Montreal |
Торонто | | 0.005 | Toronto |
Осло | | 0.005 | Oslo |
Бостон | | 0.004 | Boston |
Гамбург | | 0.004 | Hamburg |
Осака | | 0.004 | Osaka |
Лион | | 0.003 | Lyon |
Неаполь | | 0.003 | Naples |
Тайбэй | тайбей | 0.003 | Taipei |
Мумбаи | бомбей | 0.003 | Mumbai | bombay
Глазго | | 0.002 | Glasgow |
Нюрнберг | | 0.002 | Nuremberg |
Марсель | | 0.002 | Marseille |
Турин | | 0.002 | Turin |
Джакарта | | 0.002 | Jakarta |
Куала-Лумпур | куала лумпур | 0.002 | Kuala Lumpur |
Гуанчжоу | | 0.002 | Guangzhou |
Шэньчжэнь | | 0.002 | Shenzhen |
Пхеньян | | 0.002 | Pyongyang |
Лозанна | | 0.001 | Lausanne |
Генуя | | 0.001 | Genoa |
Порту | | 0.001 | Porto |
Севилья | | 0.001 | Seville |
Валенсия | | 0.001 | Valencia |
Бильбао | | 0.001 | Bilbao |
Нагоя | | 0.001 | Nagoya |
Чэнду | | 0.001 | Chengdu |
Манила | | 0.001 | Manila |
Хошимин | хо ши мин, сайгон | 0.001 | Ho Chi Minh City | saigon
Ханой | | 0.001 | Hanoi |
Медельин | | 0.001 | Medellin | medellín
Каракас | | 0.001 | Caracas |
Лима | | 0.001 | Lima |
Ренн | | 0.0008 | Rennes |
Лилль | | 0.0008 | Lille |
Тулуза | | 0.0008 | Toulouse |
Пусан | | 0.0008 | Busan |
Тяньцзинь | | 0.0008 | Tianjin |
Панама | панама сити | 0.0008 | Panama City |
Брешия | | 0.0004 | Brescia |
Катания | | 0.0005 | Catania |
Тэгу | | 0.0005 | Daegu |
Алжир | | 0.0005 | Algiers |
Санто-Доминго | санто доминго | 0.0005 | Santo Domingo |
Ухань | | 0.0005 | Wuhan |
Нанкин | | 0.0005 | Nanjing |
Сиань | | 0.0005 | Xi'an | xian
"""

# ---------------- d13r7 fabric ----------------
# Golden: en.wikipedia.org/wiki/Denim § Etymology (read 2027-01-01): "Denim originated as a contraction of the French
# phrase sergé de Nîmes ('serge from Nîmes')."
R7 = """
Шёлк | шелк | 0.2 | Silk |
Хлопок | | 0.14 | Cotton |
Лён | лен | 0.08 | Linen | flax
Шерсть | | 0.07 | Wool |
Бархат | | 0.05 | Velvet |
Атлас | | 0.05 | Satin | atlas
Сатин | | 0.05 | Sateen |
Шифон | | 0.04 | Chiffon |
Ситец | | 0.04 | Chintz | calico
Джинса | джинсовая ткань, джинсовка | 0.03 | Jeans fabric | jean cloth
Вельвет | | 0.03 | Corduroy |
Флис | | 0.03 | Fleece |
Трикотаж | | 0.03 | Jersey | knit, knitwear
Кашемир | | 0.02 | Cashmere |
Фатин | | 0.02 | Tulle net | fatin
Тюль | | 0.02 | Tulle |
Бязь | | 0.02 | Bias cotton | byaz
Фланель | | 0.02 | Flannel |
Велюр | | 0.02 | Velour |
Тафта | | 0.02 | Taffeta |
Полиэстер | | 0.02 | Polyester |
Полотно | | 0.02 | Canvas cloth | cloth
Органза | | 0.015 | Organza |
Парча | | 0.015 | Brocade |
Поплин | | 0.015 | Poplin |
Драп | | 0.015 | Drap | melton
Твид | | 0.015 | Tweed |
Батист | | 0.015 | Cambric | batiste
Вискоза | | 0.015 | Viscose | rayon
Креп | | 0.01 | Crepe | crêpe
Крепдешин | | 0.01 | Crepe de Chine |
Гипюр | | 0.01 | Guipure |
Кружево | | 0.01 | Lace |
Сукно | | 0.01 | Broadcloth |
Жаккард | | 0.01 | Jacquard |
Вуаль | | 0.01 | Voile |
Байка | | 0.01 | Flannelette |
Мешковина | | 0.01 | Burlap | hessian
Эластан | спандекс, лайкра | 0.01 | Elastane | spandex, lycra
Капрон | | 0.01 | Nylon | kapron
Футер | | 0.008 | French terry | footer
Шенилл | | 0.008 | Chenille |
Саржа | | 0.008 | Twill | serge
Нейлон | | 0.006 | Nylon fabric |
Пике | | 0.006 | Piqué | pique
Кулирка | | 0.006 | Single jersey | kulirka
Холст | | 0.006 | Canvas |
Неопрен | | 0.006 | Neoprene |
Бифлекс | | 0.006 | Bi-stretch knit | biflex
Мохер | | 0.005 | Mohair |
Акрил | | 0.005 | Acrylic |
Микрофибра | | 0.005 | Microfibre | microfiber
Кашкорсе | | 0.005 | Ribbed knit | kashkorse
Муслин | | 0.004 | Muslin |
Бумазея | | 0.004 | Fustian |
Штапель | | 0.004 | Staple fabric | challis
Шотландка | тартан | 0.003 | Tartan | plaid
Ангора | | 0.003 | Angora |
Дамаст | | 0.003 | Damask |
Канва | | 0.003 | Aida cloth | canvas mesh
Органди | | 0.003 | Organdy |
Маркизет | | 0.003 | Marquisette |
Рогожа | | 0.003 | Bast matting |
Деним | | 0.002 | Denim |
Тик | | 0.002 | Ticking |
Репс | | 0.002 | Rep | reps
Нанкин | | 0.002 | Nankeen |
Шантунг | | 0.002 | Shantung |
Альпака | | 0.002 | Alpaca |
Шамбре | | 0.001 | Chambray |
Камлот | | 0.0008 | Camlet |
Каламянка | | 0.0005 | Kalamyanka |
"""

# ---------------- common ----------------
C1 = """
Читают | читать, книга, книги, читаю, читают книги, читают книгу | 0.18 | Read | read a book, reading
Перезагружают роутер | роутер, перезагрузка роутера, перезагружают, перезагрузить роутер, проверяют роутер | 0.1 | Restart the router | router, reboot router
Спят | спать, сон, ложатся спать | 0.08 | Sleep | go to bed, sleeping
Звонят провайдеру | звонят в поддержку, поддержка, звонят оператору, звонок провайдеру, вызывают мастера | 0.08 | Call the provider | call support, call the ISP
Смотрят телевизор | телевизор, смотрят тв, смотрят фильмы, смотрят сериалы | 0.07 | Watch TV | television, watch films
Гуляют | гулять, прогулка, идут гулять | 0.07 | Go for a walk | walk, go outside
Раздают интернет с телефона | мобильный интернет, раздача с телефона, точка доступа, включают мобильный интернет, раздают вай фай | 0.06 | Use phone hotspot | mobile data, hotspot
Общаются | разговаривают, общение, разговор, общаются с семьёй, общаются с семьей | 0.04 | Talk | chat, talk to family
Ждут | ожидание, ждать | 0.04 | Wait | waiting
Играют в настольные игры | настолки, играют | 0.03 | Play board games | board games
Играют в офлайн-игры | играют в игры, игры, оффлайн игры, играют на приставке, приставка | 0.03 | Play offline games | play games, console
Убираются | уборка, убирают, убираться | 0.03 | Clean | cleaning, tidy up
Готовят | готовка, готовить | 0.03 | Cook | cooking
Ругаются | злятся, нервничают, возмущаются | 0.03 | Swear | get angry, get annoyed
Отдыхают | отдых, отдыхать | 0.03 | Rest | relax
Слушают музыку | музыка | 0.02 | Listen to music | music
Занимаются спортом | спорт, тренировка | 0.02 | Exercise | sport, workout
Проверяют провода | проверяют кабель, кабель, провода | 0.02 | Check the cables | cables
Занимаются делами | дела, делают дела, работа по дому | 0.02 | Do chores | housework
Пьют чай | чай | 0.01 | Drink tea | tea
Рисуют | рисование, рисовать | 0.01 | Draw | drawing
Играют на гитаре | гитара, играют на музыкальных инструментах | 0.01 | Play guitar | guitar
Паникуют | паника, впадают в панику | 0.01 | Panic | panicking
Работают офлайн | работают, работа | 0.01 | Work offline | work
Идут в кафе | кафе, идут в кафе с вайфаем | 0.01 | Go to a cafe | cafe
Смотрят скачанные фильмы | скачанные фильмы, смотрят сохранённое, смотрят сохраненное | 0.01 | Watch downloaded films | downloaded films
Смотрят в окно | окно | 0.005 | Look out of the window | window
Мечтают | думают, размышляют | 0.005 | Daydream | think
Вспоминают жизнь без интернета | вспоминают детство | 0.003 | Remember life before the internet |
"""

C2 = """
Вишнёвый сад | вишневый сад | 0.2 | The Cherry Orchard | cherry orchard
Чайка | | 0.15 | The Seagull | seagull
Дядя Ваня | | 0.1 | Uncle Vanya |
Три сестры | | 0.1 | Three Sisters |
Каштанка | | 0.08 | Kashtanka |
Палата № 6 | палата номер шесть, палата 6, палата номер 6 | 0.05 | Ward No. 6 | ward 6, ward number 6
Человек в футляре | | 0.05 | The Man in a Case | man in a case
Дама с собачкой | дама с собачкой | 0.05 | The Lady with the Dog | lady with the lapdog
Толстый и тонкий | | 0.03 | The Fat and the Thin | fat and thin
Хамелеон | | 0.03 | The Chameleon | chameleon
Смерть чиновника | | 0.02 | The Death of a Government Clerk | death of a clerk
Ионыч | | 0.02 | Ionych |
Душечка | | 0.015 | The Darling | darling
Злоумышленник | | 0.01 | The Malefactor | malefactor
Степь | | 0.01 | The Steppe | steppe
Крыжовник | | 0.01 | Gooseberries | gooseberry
Лошадиная фамилия | | 0.01 | A Horsey Name | horse name
Ванька | | 0.01 | Vanka |
О любви | | 0.008 | About Love |
Анна на шее | | 0.008 | Anna on the Neck | anna round the neck
Унтер Пришибеев | пришибеев | 0.008 | Sergeant Prishibeyev | prishibeev
Предложение | | 0.006 | The Proposal | a marriage proposal
Медведь | | 0.006 | The Bear | bear
Мальчики | | 0.006 | Boys |
Студент | | 0.005 | The Student | student
Попрыгунья | | 0.005 | The Grasshopper | grasshopper
Дуэль | | 0.005 | The Duel | duel
Свадьба | | 0.004 | The Wedding | wedding
Юбилей | | 0.004 | The Anniversary | anniversary
Иванов | | 0.004 | Ivanov |
Остров Сахалин | сахалин | 0.004 | The Island of Sakhalin | sakhalin
Скучная история | | 0.003 | A Dreary Story | a boring story
Леший | | 0.003 | The Wood Demon | wood demon
Тоска | | 0.003 | Misery | grief
Спать хочется | | 0.003 | Sleepy | sleepy
Хирургия | | 0.002 | Surgery |
Беззащитное существо | | 0.002 | A Defenseless Creature |
Ариадна | | 0.002 | Ariadne |
Драма на охоте | | 0.002 | The Shooting Party | drama on the hunt
Шведская спичка | | 0.001 | The Swedish Match |
Налим | | 0.001 | The Burbot |
"""

C3 = """
Телефон | смартфон, мобильник, мобильный | 0.15 | Phone | smartphone, mobile
Книга | книги, книжка, книжки, журнал | 0.15 | Book | books
Зарядка | зарядное устройство, зарядник, провод, зарядка для телефона | 0.07 | Charger | phone charger
Часы | будильник, наручные часы | 0.06 | Clock | alarm clock, watch
Очки | | 0.05 | Glasses | spectacles
Лекарства | таблетки, лекарство, таблетка, пилюли | 0.05 | Medicine | pills, tablets
Лампа | ночник, светильник, лампа настольная | 0.04 | Lamp | night light
Вода | стакан воды, стакан, бутылка воды, бутылка | 0.04 | Water | glass of water
Наушники | | 0.03 | Headphones | earphones, earbuds
Крем | крем для рук, косметика | 0.03 | Cream | hand cream
Бельё | белье, носки, трусы, нижнее бельё | 0.03 | Underwear | socks
Салфетки | платки, носовые платки, платок | 0.02 | Tissues | napkins, handkerchief
Тетрадь | блокнот, записная книжка, дневник | 0.02 | Notebook | diary, journal
Презервативы | | 0.02 | Condoms |
Беруши | | 0.02 | Earplugs |
Украшения | серьги, кольца, украшение | 0.015 | Jewellery | jewelry, earrings
Пульт | пульт от телевизора | 0.015 | Remote control | remote
Ручка | карандаш, ручки | 0.015 | Pen | pencil
Маска для сна | повязка для сна | 0.015 | Sleep mask | eye mask
Документы | бумаги, паспорт | 0.01 | Documents | papers
Расчёска | расческа | 0.01 | Comb | hairbrush
Пижама | | 0.01 | Pyjamas | pajamas
Деньги | кошелёк, кошелек, мелочь | 0.01 | Money | wallet
Пыль | | 0.01 | Dust |
Конфеты | сладости, печенье | 0.008 | Sweets | candy, biscuits
Помада | бальзам для губ, гигиеническая помада | 0.006 | Lipstick | lip balm
Ключи | | 0.006 | Keys |
Фонарик | | 0.005 | Torch | flashlight
Зеркало | зеркальце | 0.005 | Mirror |
Библия | молитвенник, иконка | 0.005 | Bible | prayer book
Фотография | фото, фотографии | 0.004 | Photograph | photo
Игрушка | мягкая игрушка | 0.003 | Toy | soft toy
Календарь | | 0.002 | Calendar |
Чётки | четки | 0.002 | Rosary | beads
"""

C4 = """
Сыр | | 0.15 | Cheese |
Творог | | 0.14 | Cottage cheese | curd, quark
Кефир | | 0.1 | Kefir |
Сметана | | 0.08 | Sour cream |
Масло | сливочное масло | 0.08 | Butter |
Йогурт | йогурт | 0.08 | Yogurt | yoghurt
Мороженое | | 0.04 | Ice cream |
Сливки | | 0.03 | Cream |
Ряженка | | 0.03 | Ryazhenka | baked fermented milk
Сгущёнка | сгущенка, сгущенное молоко, сгущённое молоко | 0.03 | Condensed milk |
Простокваша | | 0.02 | Clabber | soured milk
Молочный коктейль | милкшейк | 0.02 | Milkshake | milk shake
Молочная каша | каша | 0.015 | Milk porridge | porridge
Брынза | | 0.01 | Brynza | feta
Сырники | | 0.01 | Syrniki | cheese pancakes
Сыворотка | | 0.01 | Whey |
Сухое молоко | молочный порошок | 0.008 | Powdered milk | milk powder
Топлёное молоко | топленое молоко | 0.005 | Baked milk |
Кумыс | | 0.005 | Kumis | koumiss
Айран | | 0.005 | Ayran |
Моцарелла | | 0.005 | Mozzarella |
Пудинг | | 0.004 | Pudding |
Ириски | ириска, молочные конфеты | 0.004 | Toffee | milk candy
Пармезан | | 0.004 | Parmesan |
Сулугуни | | 0.004 | Sulguni |
Панна-котта | панакота, панна котта | 0.004 | Panna cotta |
Рикотта | | 0.003 | Ricotta |
Маскарпоне | | 0.003 | Mascarpone |
Мацони | | 0.003 | Matsoni |
Катык | | 0.003 | Katyk |
Казеин | | 0.002 | Casein |
Пахта | | 0.002 | Buttermilk |
Курт | | 0.001 | Kurt (dried cheese) |
"""

C5 = """
Огурец | огурцы, солёный огурец, соленый огурец, огурчик | 0.12 | Cucumber | cucumbers, pickles, pickle
Море | океан | 0.1 | Sea | ocean
Вода | морская вода | 0.08 | Water | sea water
Суп | борщ, бульон | 0.07 | Soup | broth
Рыба | селёдка, селедка, сельдь, красная рыба, вобла | 0.07 | Fish | herring
Слёзы | слезы | 0.05 | Tears |
Еда | блюдо, пища | 0.05 | Food | dish
Грибы | гриб, солёные грибы, соленые грибы | 0.04 | Mushrooms |
Икра | | 0.04 | Caviar | roe
Сало | | 0.03 | Salo | lard
Сыр | брынза, сулугуни, фета | 0.03 | Cheese | feta
Попкорн | | 0.03 | Popcorn |
Орехи | арахис, фисташки | 0.03 | Nuts | peanuts
Карамель | солёная карамель, соленая карамель | 0.03 | Salted caramel | caramel
Чипсы | | 0.03 | Crisps | chips
Капуста | квашеная капуста | 0.02 | Cabbage | sauerkraut
Помидоры | помидор, томаты, солёные помидоры, соленые помидоры | 0.02 | Tomatoes | tomato
Масло | сливочное масло | 0.02 | Butter |
Озеро | озёра, озера | 0.02 | Lake |
Пот | | 0.02 | Sweat |
Сухарики | | 0.015 | Croutons | rusks
Крекеры | | 0.01 | Crackers |
Шутка | юмор, анекдот, словечко | 0.01 | Joke | humour
Креветки | | 0.005 | Shrimp | prawns
Кровь | | 0.005 | Blood |
Ветер | морской ветер, воздух | 0.005 | Wind | sea air
Лёд | лед | 0.002 | Ice |
"""

C6 = """
Миллион алых роз | алые розы, миллион роз | 0.15 | A Million Scarlet Roses | million roses
Арлекино | | 0.12 | Harlequin | arlekino
Всё могут короли | все могут короли, короли | 0.08 | Kings Can Do Anything | kings can do anything
Позови меня с собой | | 0.06 | Call Me with You | call me along
Маэстро | | 0.04 | Maestro |
А знаешь, всё ещё будет | а знаешь все еще будет, все еще будет | 0.04 | And You Know, There Will Be More | there will be more
Куда уходит детство | | 0.03 | Where Does Childhood Go |
Не отрекаются любя | | 0.03 | One Does Not Renounce When in Love |
Айсберг | | 0.03 | Iceberg |
Мадам Брошкина | | 0.03 | Madame Broshkina |
Мне нравится | мне нравится что вы больны не мной | 0.03 | I Like It | i like that you are not sick for me
Сто друзей | | 0.02 | A Hundred Friends |
Две звезды | | 0.02 | Two Stars |
Я не могу без тебя | | 0.02 | I Cannot Live Without You |
Без меня тебе, любимый мой | без меня тебе любимый мой, без меня | 0.02 | Without Me, My Love |
Паромщик | | 0.02 | The Ferryman | ferryman
Золушка | | 0.02 | Cinderella |
Любовь, похожая на сон | любовь похожая на сон | 0.02 | Love Like a Dream |
Так же как все | | 0.02 | Just Like Everyone |
Старинные часы | | 0.02 | Old Clock |
Прости, поверь | прости поверь | 0.02 | Forgive Me, Believe Me |
Звёздное лето | звездное лето | 0.006 | Starry Summer |
Балалайка | | 0.008 | Balalaika |
Пришла и говорю | | 0.01 | I Have Come and I Say |
Делу время, потехе час | делу время потехе час | 0.01 | Business First, Pleasure Later |
Вернисаж | | 0.01 | Vernissage |
Будь или не будь | | 0.004 | To Be or Not to Be |
"""

C7 = """
Дельфин | дельфины | 0.15 | Dolphin |
Кит | киты | 0.12 | Whale |
Акула | акулы | 0.1 | Shark |
Медуза | медузы | 0.06 | Jellyfish |
Осьминог | осьминоги | 0.06 | Octopus |
Краб | крабы | 0.05 | Crab |
Морская звезда | морские звёзды, морские звезды, звезда | 0.05 | Starfish | sea star
Морской конёк | морской конек, конёк, конек | 0.04 | Seahorse |
Тюлень | тюлени | 0.03 | Seal |
Морж | моржи | 0.03 | Walrus |
Скат | | 0.03 | Ray | stingray
Креветка | креветки | 0.03 | Shrimp | prawn
Кальмар | | 0.03 | Squid |
Рыба | | 0.03 | Fish |
Морской ёж | морской еж, ёж, еж | 0.03 | Sea urchin | urchin
Морская черепаха | черепаха | 0.02 | Sea turtle | turtle
Касатка | | 0.02 | Orca | killer whale
Морской котик | котик | 0.02 | Fur seal |
Морской лев | сивуч | 0.015 | Sea lion |
Устрица | | 0.01 | Oyster |
Мидия | мидии | 0.01 | Mussel |
Тунец | | 0.01 | Tuna |
Мурена |  | 0.01 | Moray eel | moray
Рыба-клоун | рыба клоун, клоун, немо | 0.01 | Clownfish | clown fish, nemo
Каракатица | | 0.01 | Cuttlefish |
Нерпа | | 0.01 | Ringed seal | nerpa
Коралл | кораллы | 0.01 | Coral |
Омар | лобстер | 0.008 | Lobster | omar
Актиния | | 0.008 | Sea anemone | anemone
Пингвин | | 0.008 | Penguin |
Нарвал | | 0.006 | Narwhal |
Рыба-меч | рыба меч, меч-рыба | 0.006 | Swordfish |
Камбала | | 0.005 | Flounder | flatfish
Барракуда | | 0.005 | Barracuda |
Манта | | 0.005 | Manta ray | manta
Белуха | | 0.005 | Beluga whale | beluga
Лангуст | | 0.005 | Spiny lobster |
Дюгонь | | 0.004 | Dugong |
Ламантин | | 0.004 | Manatee |
Морской огурец | | 0.004 | Sea cucumber |
Калан | морская выдра | 0.004 | Sea otter |
Рак-отшельник | рак отшельник | 0.004 | Hermit crab |
Морская корова | стеллерова корова | 0.003 | Steller's sea cow | sea cow
Луна-рыба | рыба луна, мола-мола | 0.002 | Ocean sunfish | sunfish, mola mola
"""

# ---------------- rejects ----------------
COUNTRY_WHY = {
    "россия": "у этой страны столица и есть самый крупный город",
    "франция": "у этой страны столица и есть самый крупный город",
    "германия": "у этой страны столица и есть самый крупный город",
    "италия": "у этой страны столица и есть самый крупный город",
    "япония": "у этой страны столица и есть самый крупный город",
    "великобритания": "у этой страны столица и есть самый крупный город",
    "египет": "у этой страны столица и есть самый крупный город",
}
EN_COUNTRY_WHY = {k: "this country's capital is also its largest city" for k in
                  ("russia", "france", "germany", "italy", "japan", "united kingdom", "egypt")}
ITAL_WHY = {
    "компьютер": "слово пришло из английского",
    "шампунь": "слово пришло из английского",
    "кефир": "слово пришло из тюркских или кавказских языков",
    "борщ": "слово пришло из восточнославянских языков",
    "самовар": "слово русское, составное",
    "шоколад": "слово пришло из языка ацтеков через испанский",
}
EN_ITAL_WHY = {
    "computer": "from English", "shampoo": "from English", "kefir": "from Turkic or Caucasian languages",
    "borscht": "from East Slavic", "samovar": "a Russian compound word",
    "chocolate": "from Nahuatl through Spanish",
}
SW_WHY = {
    "гэндальф": "это персонаж другого произведения",
    "дамблдор": "это персонаж другого произведения",
    "спок": "это персонаж другого фантастического сериала",
    "капитан кирк": "это персонаж другого фантастического сериала",
    "тони старк": "это персонаж другой кинофраншизы",
    "звезда смерти": "это космическая станция, а не персонаж",
    "световой меч": "это оружие, а не персонаж",
    "джедай": "это название ордена, назовите конкретного персонажа",
    "ситх": "это название ордена, назовите конкретного персонажа",
}
EN_SW_WHY = {
    "gandalf": "a character from another work", "dumbledore": "a character from another work",
    "spock": "a character from another sci-fi series", "captain kirk": "a character from another sci-fi series",
    "tony stark": "a character from another film franchise", "death star": "a space station, not a character",
    "lightsaber": "a weapon, not a character", "jedi": "an order, name a specific character",
    "sith": "an order, name a specific character",
}
GEO_WHY = {
    "пицца": "это итальянское, но назовите блюдо грузинской кухни",
    "плов": "это блюдо другой кухни",
    "борщ": "это блюдо другой кухни",
    "шаурма": "это блюдо другой кухни",
    "пельмени": "это блюдо другой кухни",
    "манты": "это блюдо другой кухни",
    "суши": "это блюдо другой кухни",
}
EN_GEO_WHY = {k: "a dish of another cuisine" for k in ("pizza", "plov", "borscht", "shawarma", "dumplings", "manti", "sushi")}
TIE_WHY = {
    "развязать": "нужно назвать то, что завязывают, а не действие наоборот",
    "порвать": "нужно назвать то, что завязывают",
    "распутать": "нужно назвать то, что завязывают, а не действие наоборот",
}
EN_TIE_WHY = {
    "untie": "name a thing you tie, not the opposite action", "tear": "name a thing you tie",
    "unravel": "name a thing you tie, not the opposite action",
}
METRO_WHY = {
    "сочи": "в этом городе нет метро",
    "краснодар": "в этом городе нет метро",
    "омск": "в этом городе метро нет",
    "ростов-на-дону": "в этом городе нет метро",
    "кольцевая": "это линия метро, а не город",
    "арбатская": "это станция метро, а не город",
    "метро": "нужно назвать город, а не сам вид транспорта",
    "россия": "это страна, назовите город",
}
EN_METRO_WHY = {
    "sochi": "no metro in this city", "krasnodar": "no metro in this city", "omsk": "no metro in this city",
    "rostov-on-don": "no metro in this city", "circle line": "a metro line, not a city",
    "arbatskaya": "a metro station, not a city", "metro": "name a city, not the transport itself",
    "russia": "a country, name a city",
}
FABRIC_WHY = {
    "кожа": "это не ткань",
    "мех": "это не ткань",
    "бумага": "это не ткань",
    "пластик": "это не ткань",
    "платье": "это готовая вещь, а не ткань",
    "рубашка": "это готовая вещь, а не ткань",
    "джинсы": "это готовая вещь, а не ткань",
    "нитки": "это нитки, а не ткань",
}
EN_FABRIC_WHY = {
    "leather": "not a fabric", "fur": "not a fabric", "paper": "not a fabric", "plastic": "not a fabric",
    "dress": "a finished garment, not a fabric", "shirt": "a finished garment, not a fabric",
    "jeans": "a finished garment, not a fabric", "thread": "thread, not a fabric",
}
CHEKHOV_WHY = {
    "мёртвые души": "это произведение другого автора",
    "гроза": "это произведение другого автора",
    "отцы и дети": "это произведение другого автора",
    "ревизор": "это произведение другого автора",
    "чехов": "нужно назвать произведение, а не автора",
}
EN_CHEKHOV_WHY = {
    "dead souls": "a work by another author", "the storm": "a work by another author",
    "fathers and sons": "a work by another author", "the government inspector": "a work by another author",
    "chekhov": "name a work, not the author",
}
SONG_WHY = {
    "катюша": "это песня другого исполнителя",
    "группа крови": "это песня другого исполнителя",
    "лето": "это не название песни Аллы Пугачёвой",
}
EN_SONG_WHY = {
    "katyusha": "a song by another performer", "blood type": "a song by another performer",
    "summer": "not the title of an Alla Pugacheva song",
}
SEA_WHY = {
    "щука": "это пресноводная рыба",
    "карась": "это пресноводная рыба",
    "бобр": "это животное пресных вод",
    "лягушка": "это животное пресных вод",
    "орёл": "это птица суши",
}
EN_SEA_WHY = {
    "pike": "a freshwater fish", "crucian carp": "a freshwater fish", "beaver": "a freshwater animal",
    "frog": "a freshwater animal", "eagle": "a land bird",
}
MILK_WHY = {
    "хлеб": "его не делают из молока",
    "мясо": "его не делают из молока",
    "сок": "его не делают из молока",
}
EN_MILK_WHY = {k: "it is not made from milk" for k in ("bread", "meat", "juice")}
SALT_WHY = {
    "сахар": "он сладкий, а не солёный",
    "мёд": "он сладкий, а не солёный",
    "торт": "он сладкий, а не солёный",
}
EN_SALT_WHY = {k: "it is sweet, not salty" for k in ("sugar", "honey", "cake")}

rare = [
    prompt("d13r1", "Назовите страну, столица которой не самый крупный её город", "По числу жителей в черте города",
           ["страна", "государство"], R1, 0.0005, list(COUNTRY_WHY),
           {"c": "Палау", "why": "с 2006 года её столица Нгерулмуд: это только правительственные здания без постоянных жителей, самая малонаселённая столица суверенного государства в мире"},
           hint="Засчитывать страны, у которых столица (в том числе фактическая или одна из нескольких) по числу жителей в черте города меньше другого города. Страны, где столица и есть самый крупный город, не засчитывать. Города и регионы не засчитывать.",
           why=COUNTRY_WHY,
           en={"text": "Name a country whose capital is not its largest city", "note": "By population within city limits",
               "hint": "Count countries whose capital (including a de facto capital or one of several) has fewer inhabitants within city limits than another city. Countries where the capital is the largest city do not count. Cities and regions do not count.",
               "strip": "country, the", "reject": ", ".join(EN_COUNTRY_WHY), "why": EN_COUNTRY_WHY,
               "golden": "since 2006 its capital has been Ngerulmud: just government buildings with no permanent residents, the least-populous capital of a sovereign state in the world"}),
    prompt("d13r2", "Назовите слово, которое пришло в русский язык из итальянского", "Напрямую или через другие языки",
           ["слово"], R2, 0.0005, list(ITAL_WHY),
           {"c": "Гетто", "why": "первый еврейский квартал в Венеции находился возле литейного двора («гето»), и по одной из версий слово пошло отсюда"},
           hint="Засчитывать русские слова итальянского происхождения по этимологическим словарям, в том числе пришедшие через французский, немецкий, польский. Слова других языков не засчитывать. Засчитывать музыкальные термины, названия блюд, банковские и архитектурные слова.",
           why=ITAL_WHY,
           en={"text": "Name a Russian word that came from Italian", "note": "Directly or through other languages",
               "hint": "Count Russian words of Italian origin according to etymological dictionaries, including those that came through French, German or Polish. Words from other languages do not count. Music terms, dishes, banking and architecture words all count.",
               "strip": "word, the", "reject": ", ".join(EN_ITAL_WHY), "why": EN_ITAL_WHY,
               "golden": "the first Jewish quarter of Venice stood by a foundry (\"geto\"), and by one theory the word comes from there"}),
    prompt("d13r3", "Назовите персонажа «Звёздных войн»", "Фильмы, сериалы, мультсериалы или игры",
           ["персонаж", "герой", "звёздные войны", "звездные войны"], R3, 0.0005, list(SW_WHY),
           {"c": "Гран мофф Таркин", "why": "в «Изгое-один» его лицо на актёре Гае Хенри создано компьютерной 3D-маской"},
           hint="Засчитывать персонажей любых произведений вселенной «Звёздных войн»: фильмов, сериалов, мультсериалов, игр, комиксов и книг. Можно по имени или фамилии, если они однозначны. Название ордена (джедай, ситх), оружия или места не засчитывать. Героев других вселенных не засчитывать.",
           why=SW_WHY,
           en={"text": "Name a Star Wars character", "note": "Films, series, animated series or games",
               "hint": "Count characters from any Star Wars work: films, series, animated series, games, comics and books. A first or last name alone counts if unambiguous. Orders (Jedi, Sith), weapons and places do not count. Characters of other universes do not count.",
               "strip": "character, star wars, the", "reject": ", ".join(EN_SW_WHY), "why": EN_SW_WHY,
               "golden": "in Rogue One his face on actor Guy Henry was made with a computer-generated 3D mask"}),
    prompt("d13r4", "Назовите блюдо грузинской кухни", "Блюдо, соус, напиток или сладость",
           ["блюдо", "грузинское", "грузинская кухня"], R4, 0.0005, list(GEO_WHY),
           {"c": "Чахохбили", "why": "название идёт от грузинского «хохоби», то есть «фазан»: первоначально блюдо готовили из фазана"},
           hint="Засчитывать блюда, соусы, напитки, сыры, хлеб и сладости грузинской кухни, в том числе вина и минеральную воду Боржоми. Шашлык засчитывать. Блюда других кухонь не засчитывать.",
           why=GEO_WHY,
           en={"text": "Name a dish of Georgian cuisine", "note": "A dish, sauce, drink or sweet",
               "hint": "Count dishes, sauces, drinks, cheeses, breads and sweets of Georgian cuisine, including wines and Borjomi mineral water. Shashlik counts. Dishes of other cuisines do not count.",
               "strip": "dish, georgian, the", "reject": ", ".join(EN_GEO_WHY), "why": EN_GEO_WHY,
               "golden": "the name comes from the Georgian \"khokhobi\", a pheasant: the dish was originally made from pheasant"}),
    prompt("d13r5", "Назовите то, что можно завязать", "В прямом или переносном смысле", ["завязать", "завязывают"], R5, 0.0005, list(TIE_WHY),
           {"c": "Гордиев узел", "why": "по преданию, кто развяжет его, станет владыкой Азии, а Александр Македонский просто разрубил его мечом"},
           hint="Засчитывать всё, что можно завязать: предметы (шнурки, галстук), части тела и образные выражения (завязать разговор, драку, знакомство). Действия наоборот (развязать) не засчитывать.",
           why=TIE_WHY,
           en={"text": "Name something you can tie", "note": "Literally or figuratively",
               "hint": "Count anything that can be tied: objects (shoelaces, a tie), body parts and figurative uses (strike up a conversation, a fight, an acquaintance). Opposite actions (untie) do not count.",
               "strip": "tie, the, a", "reject": ", ".join(EN_TIE_WHY), "why": EN_TIE_WHY,
               "golden": "legend says whoever untied it would rule Asia, and Alexander the Great simply cut it with his sword"}),
    prompt("d13r6", "Назовите город, в котором есть метро", "Любой страны; город, а не станция или линия", ["город"], R6, 0.0005, list(METRO_WHY),
           {"c": "Лозанна", "why": "когда открылась линия M2, Лозанна стала самым маленьким городом мира с полноценным метро, сменив французский Ренн"},
           hint="Засчитывать города любой страны, где есть метрополитен (в том числе небольшие и в Украине: Киев, Харьков, Днепр). Станции, линии и страны не засчитывать. Города без метро (только трамвай или скоростной трамвай) не засчитывать.",
           why=METRO_WHY,
           en={"text": "Name a city that has a metro", "note": "Any country; a city, not a station or line",
               "hint": "Count cities of any country that have a metro system, including small ones and those in Ukraine (Kyiv, Kharkiv, Dnipro). Stations, lines and countries do not count. Cities with only trams or light rail do not count.",
               "strip": "city, the", "reject": ", ".join(EN_METRO_WHY), "why": EN_METRO_WHY,
               "golden": "when line M2 opened, Lausanne became the smallest city in the world with a full metro, replacing Rennes in France"}),
    prompt("d13r7", "Назовите ткань", "Материал для шитья, а не готовая вещь", ["ткань"], R7, 0.0005, list(FABRIC_WHY),
           {"c": "Деним", "why": "название сократили из французского «serge de Nîmes», то есть «саржа из Нима»"},
           hint="Засчитывать ткани и полотна любого типа (натуральные, синтетические, трикотаж), а также кружево и тюль. Готовые вещи, нитки, кожу, мех и бумагу не засчитывать.",
           why=FABRIC_WHY,
           en={"text": "Name a fabric", "note": "A material for sewing, not a finished item",
               "hint": "Count fabrics of any kind (natural, synthetic, knit), also lace and tulle. Finished garments, thread, leather, fur and paper do not count.",
               "strip": "fabric, cloth, the", "reject": ", ".join(EN_FABRIC_WHY), "why": EN_FABRIC_WHY,
               "golden": "the name is short for the French \"serge de Nîmes\", serge from Nîmes"}),
]

common = [
    prompt("d13c1", "Назовите то, что делают, когда отключили интернет", "", [], C1, 0.002, [],
           en={"text": "Name something people do when the internet goes down"}),
    prompt("d13c2", "Назовите произведение Чехова", "Рассказ, повесть или пьеса", ["чехов", "рассказ", "пьеса", "повесть"], C2, 0.002, list(CHEKHOV_WHY),
           hint="Засчитывать рассказы, повести и пьесы Антона Павловича Чехова, в том числе ранние и малоизвестные. Произведения других авторов не засчитывать.",
           why=CHEKHOV_WHY,
           en={"text": "Name a work by Chekhov", "note": "A story, novella or play", "strip": "chekhov, story, play, the",
               "hint": "Count stories, novellas and plays by Anton Chekhov, including early and lesser-known ones. Works by other authors do not count.",
               "reject": ", ".join(EN_CHEKHOV_WHY), "why": EN_CHEKHOV_WHY}),
    prompt("d13c3", "Назовите то, что лежит в прикроватной тумбочке", "", ["тумбочка"], C3, 0.002, [],
           en={"text": "Name something in a bedside table"}),
    prompt("d13c4", "Назовите то, что делают из молока", "Продукт или блюдо", [], C4, 0.002, list(MILK_WHY),
           hint="Засчитывать молочные продукты и блюда, в основе которых молоко: сыр, творог, масло, кисломолочные, десерты. Блюда, где молоко лишь добавка к другой основе, засчитывать, если молоко главный компонент.",
           why=MILK_WHY,
           en={"text": "Name something made from milk", "note": "A product or dish",
               "hint": "Count dairy products and dishes based on milk: cheese, cottage cheese, butter, fermented milks, desserts. Dishes where milk is only a minor addition do not count.",
               "reject": ", ".join(EN_MILK_WHY), "why": EN_MILK_WHY}),
    prompt("d13c5", "Назовите то, что бывает солёным", "", [], C5, 0.002, list(SALT_WHY),
           why=SALT_WHY,
           en={"text": "Name something that can be salty", "reject": ", ".join(EN_SALT_WHY), "why": EN_SALT_WHY}),
    prompt("d13c6", "Назовите песню Аллы Пугачёвой", "Название или строчка", ["песня", "пугачёва", "пугачева", "алла пугачёва"], C6, 0.002, list(SONG_WHY),
           hint="Засчитывать песни, которые исполняла Алла Борисовна Пугачёва, по названию или по узнаваемой первой строчке. Песни других исполнителей не засчитывать.",
           why=SONG_WHY,
           en={"text": "Name a song by Alla Pugacheva", "note": "A title or a line", "strip": "pugacheva, alla pugacheva, song, the",
               "hint": "Count songs performed by Alla Pugacheva, by title or by a recognisable first line. Songs of other performers do not count.",
               "reject": ", ".join(EN_SONG_WHY), "why": EN_SONG_WHY}),
    prompt("d13c7", "Назовите морское животное", "Живёт в море или океане", ["животное", "морское"], C7, 0.002, list(SEA_WHY),
           hint="Засчитывать животных, которые живут в море или океане: рыб, млекопитающих, моллюсков, ракообразных, кораллов. Пресноводных животных не засчитывать. Пингвинов засчитывать.",
           why=SEA_WHY,
           en={"text": "Name a sea animal", "note": "Lives in the sea or ocean", "strip": "animal, sea, the",
               "hint": "Count animals that live in the sea or ocean: fish, mammals, molluscs, crustaceans, corals. Freshwater animals do not count. Penguins count.",
               "reject": ", ".join(EN_SEA_WHY), "why": EN_SEA_WHY}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 13, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day13.json (written by scripts/gen_day13.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
