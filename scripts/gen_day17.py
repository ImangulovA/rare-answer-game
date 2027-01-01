"""Generate content/days/day17.json and content/en/day17_en.txt (game day 17, 2027-01-06).

Usage (from the project folder):
    python scripts/gen_day17.py content/days/day17.json content/en/day17_en.txt
    python scripts/add_en.py content/days/day17.json content/en/day17_en.txt
    python scripts/verify_day.py content/days/day17.json

Answer line: Ru | ru aliases | share | En | en aliases. Shares are eyeball estimates (unverified).
Golden facts were checked on Wikipedia on 2027-01-01 (source above each rare prompt).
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


# ---------------- d17r1 canal ----------------
# Golden: en.wikipedia.org/wiki/Kiel_Canal lead (read 2027-01-01): "It is one of the world's most frequented
# artificial waterways".
R1 = """
Суэцкий | суэцкий канал, суэц | 0.2 | Suez Canal | suez
Панамский | панамский канал, панама | 0.16 | Panama Canal | panama
Беломорско-Балтийский | беломорканал, беломор, беломорско балтийский, ббк | 0.08 | White Sea-Baltic Canal | belomorkanal, white sea canal
Канал имени Москвы | москва-волга, канал москва волга, московский канал | 0.07 | Moscow Canal | moscow canal, moscow-volga canal
Волго-Донской | волго донской, волго-дон | 0.06 | Volga-Don Canal | volga don canal
Гранд-канал | гранд канал, большой канал, венецианский канал, каналы венеции | 0.05 | Grand Canal (Venice) | grand canal, venice canals
Канал Грибоедова | екатерининский канал, грибоедова | 0.04 | Griboyedov Canal | griboedov canal, catherine canal
Обводный канал | обводный | 0.04 | Obvodny Canal | obvodny, bypass canal
Амстердамские каналы | каналы амстердама, принсенграхт, кейзерсграхт | 0.02 | Amsterdam canals | amsterdam canal
Кильский канал | кильский | 0.002 | Kiel Canal | kiel
Великий китайский канал | великий канал, китайский канал, гранд-канал китай | 0.012 | Grand Canal (China) | grand canal china, beijing-hangzhou canal
Канал Эри | эри | 0.01 | Erie Canal | erie
Волго-Балтийский | волго-балтийский путь, волго балтийский | 0.008 | Volga-Baltic Waterway | volga-baltic
Коринфский канал | коринфский | 0.008 | Corinth Canal | corinth
Крюков канал | крюков | 0.006 | Kryukov Canal | kryukov
Лебяжья канавка | лебяжья | 0.004 | Swan Canal | lebyazhya
Зимняя канавка | | 0.003 | Winter Canal |
Северо-Двинский | северо двинский | 0.0025 | North Dvina Canal |
Шлюзовой канал | | 0.0025 | Lock canal |
Канал Сен-Мартен | сен-мартен, сен мартен | 0.002 | Canal Saint-Martin | saint-martin
Днепровско-Бугский | днепровско бугский, днепр-буг | 0.002 | Dnieper-Bug Canal | dnieper bug
Августовский канал | августовский | 0.002 | Augustów Canal | augustow canal
Гёта-канал | гета канал, гёта, гета | 0.002 | Göta Canal | gota canal
Каледонский канал | каледонский | 0.002 | Caledonian Canal | caledonian
Южный канал | канал дю миди, ду миди | 0.0015 | Canal du Midi | du midi
Манчестерский судоходный канал | манчестерский канал | 0.0015 | Manchester Ship Canal | manchester canal
Рейн-Майн-Дунай | рейн майн дунай, канал людвига | 0.0015 | Rhine-Main-Danube Canal |
Ладожские каналы | ладожский канал | 0.0015 | Ladoga canals | ladoga canal
Канал Хуанхэ-Хайхэ | | 0.0005 | Yellow River-Hai River canal |
Вышневолоцкая водная система | вышневолоцкий | 0.001 | Vyshny Volochyok Waterway | vyshny volochyok
Мариинская водная система | мариинская система, мариинский канал | 0.001 | Mariinsky Canal System | mariinsky
Огинский канал | огинского | 0.001 | Oginski Canal | oginski
Онежский канал | | 0.0008 | Onega Canal |
Гранд-юнион | гранд юнион | 0.0005 | Grand Union Canal | grand union
Бургундский канал | | 0.0005 | Canal de Bourgogne | burgundy canal
Миттельландканал | миттельланд | 0.0005 | Mittelland Canal | mittelland
Тролльхеттанский канал | тролльхеттан | 0.0004 | Trollhätte Canal | trollhatte canal
Рочдейлский канал | рочдейл | 0.0004 | Rochdale Canal | rochdale
Канал Бридж-Уотер | бриджуотер | 0.0003 | Bridgewater Canal | bridgewater
Ладейный канал | | 0.0003 | Ladeyny Canal |
Ланкастерский канал | ланкастер | 0.0003 | Lancaster Canal | lancaster
"""

# ---------------- d17r2 surname from an animal ----------------
# Golden: ru.wikipedia.org/wiki/Гагарин_(фамилия) (read 2027-01-01): «Происходит, вероятно, от слова гагара в
# первоначальном значении -- водоплавающая птица».
R2 = """
Волков | волкова | 0.25 | Volkov (wolf) | volkova
Козлов | козлова | 0.08 | Kozlov (goat) | kozlova
Зайцев | зайцева | 0.1 | Zaytsev (hare) | zaitsev, zaytseva
Медведев | медведева | 0.08 | Medvedev (bear) | medvedeva
Орлов | орлова | 0.07 | Orlov (eagle) | orlova
Соколов | соколова | 0.05 | Sokolov (falcon) | sokolova
Воробьёв | воробьев, воробьева | 0.05 | Vorobyov (sparrow) | vorobiev, vorobyova
Соловьёв | соловьев, соловьева | 0.04 | Solovyov (nightingale) | soloviev
Голубев | голубева | 0.04 | Golubev (dove) | golubeva
Баранов | баранова | 0.03 | Baranov (ram) | baranova
Лебедев | лебедева | 0.03 | Lebedev (swan) | lebedeva
Воронов | воронова | 0.03 | Voronov (raven) | voronova
Кошкин | кошкина | 0.03 | Koshkin (cat) | koshkina
Бобров | боброва | 0.03 | Bobrov (beaver) | bobrova
Журавлёв | журавлев, журавлева | 0.025 | Zhuravlyov (crane) | zhuravlev
Сорокин | сорокина | 0.02 | Sorokin (magpie) | sorokina
Скворцов | скворцова | 0.02 | Skvortsov (starling) | skvortsova
Гусев | гусева | 0.02 | Gusev (goose) | guseva
Петухов | петухова | 0.02 | Petukhov (rooster) | petukhova
Быков | быкова | 0.02 | Bykov (bull) | bykova
Лисицын | лисицына, лисин, лисицин | 0.02 | Lisitsyn (fox) | lisitsin, lisin
Львов | львова | 0.015 | Lvov (lion) | lvova
Щукин | щукина | 0.015 | Shchukin (pike) | shchukina
Жуков | жукова | 0.015 | Zhukov (beetle) | zhukova
Кабанов | кабанова | 0.012 | Kabanov (boar) | kabanova
Карпов | карпова | 0.012 | Karpov (carp) | karpova
Комаров | комарова | 0.012 | Komarov (mosquito) | komarova
Муравьёв | муравьев, муравьева | 0.012 | Muravyov (ant) | muraviev
Синицын | синицына, синицин | 0.012 | Sinitsyn (tit) | sinitsin
Ершов | ершова | 0.01 | Yershov (ruffe) | ershov
Ежов | ежова | 0.01 | Yezhov (hedgehog) | ezhov
Мышкин | мышкина | 0.01 | Myshkin (mouse) | myshkina
Белкин | белкина | 0.01 | Belkin (squirrel) | belkina
Бычков | бычкова | 0.01 | Bychkov (bullock) | bychkova
Курочкин | курочкина | 0.01 | Kurochkin (chick) | kurochkina
Коровин | коровина | 0.008 | Korovin (cow) | korovina
Соболев | соболева | 0.008 | Sobolev (sable) | soboleva
Снегирёв | снегирев, снегирева | 0.008 | Snegiryov (bullfinch) | snegirev
Галкин | галкина | 0.008 | Galkin (jackdaw) | galkina
Дроздов | дроздова | 0.008 | Drozdov (thrush) | drozdova
Лосев | лосева | 0.006 | Losev (elk) | loseva
Ястребов | ястребова | 0.006 | Yastrebov (hawk) | yastrebova
Тараканов | таракан | 0.006 | Tarakanov (cockroach) | tarakanova
Блохин | блохина | 0.006 | Blokhin (flea) | blokhina
Кротов | кротова | 0.005 | Krotov (mole) | krotova
Сомов | сомова | 0.005 | Somov (catfish) | somova
Лещёв | лещев, лещева | 0.005 | Leshchyov (bream) | leshchev
Хомяков | хомякова | 0.005 | Khomyakov (hamster) | khomyakova
Куницын | куницына | 0.004 | Kunitsyn (marten) | kunitsin
Оленев | оленева | 0.004 | Olenev (deer) | oleneva
Сычёв | сычев, сычева | 0.004 | Sychyov (owl) | sychev
Кукушкин | кукушкина | 0.004 | Kukushkin (cuckoo) | kukushkina
Окуньков | окунев, окунь | 0.003 | Okunkov (perch) | okunev
Пчелкин | пчёлкин, пчелкина | 0.003 | Pchyolkin (bee) | pchelkin
Судаков | судакова | 0.003 | Sudakov (pike-perch) | sudakova
Гагарин | гагарина | 0.002 | Gagarin | gagarina
Налимов | налимова | 0.002 | Nalimov (burbot) | nalimova
Зубров | зуброва | 0.002 | Zubrov (bison) | zubrova
Горностаев | горностаева | 0.002 | Gornostaev (stoat) | gornostayev
Слонов | слонова | 0.001 | Slonov (elephant) | slonova
Вольф | вольфов | 0.001 | Wolf | wolff
"""

# ---------------- d17r3 Simpsons character ----------------
# Golden: en.wikipedia.org/wiki/List_of_recurring_The_Simpsons_characters (fetched via /wiki/Sideshow_Mel, read 2027-01-01),
# § Database: "Matt Groening has stated that Database is his least favorite character in the show."
R3 = """
Гомер Симпсон | гомер | 0.2 | Homer Simpson | homer
Барт Симпсон | барт | 0.16 | Bart Simpson | bart
Лиза Симпсон | лиза | 0.1 | Lisa Simpson | lisa
Мардж Симпсон | мардж, мэрдж | 0.08 | Marge Simpson | marge
Мэгги Симпсон | мэгги, мегги | 0.04 | Maggie Simpson | maggie
Нед Фландерс | фландерс, нед | 0.04 | Ned Flanders | flanders
Мистер Бёрнс | бернс, мистер бернс, монтгомери бернс | 0.04 | Mr. Burns | burns, montgomery burns
Клоун Красти | красти | 0.03 | Krusty the Clown | krusty
Апу | апу нахасапимапетилон | 0.03 | Apu | apu nahasapeemapetilon
Милхаус | милхауз, милхаус ван хутен | 0.03 | Milhouse | milhouse van houten
Мо Сизлак | мо, мо шизлак | 0.03 | Moe Szyslak | moe
Директор Скиннер | скиннер, сеймур скиннер | 0.02 | Principal Skinner | skinner
Комиссар Виггам | клэнси виггам, виггам | 0.02 | Chief Wiggum | wiggum
Ральф Виггам | ральф | 0.02 | Ralph Wiggum | ralph
Нельсон Манц | нельсон | 0.02 | Nelson Muntz | nelson
Сайдшоу Боб | боб | 0.02 | Sideshow Bob | bob
Барни Гамбл | барни | 0.02 | Barney Gumble | barney
Граундскипер Вилли | вилли, шотландец вилли | 0.02 | Groundskeeper Willie | willie
Дедушка Абэ | дед симпсон, абэ симпсон, дедушка симпсон | 0.015 | Grampa Simpson | abe simpson, grandpa simpson
Эдна Крабаппл | мисс крабаппл, эдна | 0.01 | Edna Krabappel | krabappel
Ленни | ленни леонард | 0.01 | Lenny | lenny leonard
Карл | карл карлсон | 0.01 | Carl | carl carlson
Продавец комиксов | парень из магазина комиксов, джефф альбертсон | 0.01 | Comic Book Guy | jeff albertson
Отто Манн | отто | 0.01 | Otto Mann | otto
Профессор Фринк | фринк | 0.01 | Professor Frink | frink
Мэр Куимби | куимби | 0.006 | Mayor Quimby | quimby
Доктор Хибберт | хибберт | 0.008 | Dr. Hibbert | hibbert
Доктор Ник | ник ривьера | 0.008 | Dr. Nick | nick riviera
Кент Брокман | брокман | 0.005 | Kent Brockman | brockman
Снежок | снежок ii, снежок 2 | 0.005 | Snowball | snowball ii
Помощник Санты | маленький помощник санты | 0.005 | Santa's Little Helper | santa's little helper
Пэтти | патти | 0.005 | Patty Bouvier | patty
Сельма | сельма бувье | 0.005 | Selma Bouvier | selma
Преподобный Лавджой | лавджой, преподобный | 0.005 | Reverend Lovejoy | lovejoy
Мартин Принс | мартин | 0.005 | Martin Prince | martin
Толстый Тони | тони | 0.004 | Fat Tony | tony
Джимбо Джонс | джимбо | 0.004 | Jimbo Jones | jimbo
Макбейн | рэйнир вулфкасл, рейнер вулфкасл, вулфкасл | 0.004 | McBain | rainier wolfcastle
Кэнг и Кодос | кэнг, кодос, канг | 0.004 | Kang and Kodos | kang, kodos
Долф | долф старк | 0.003 | Dolph | dolph starbeam
Кёрни | керни | 0.003 | Kearney | kearney zzyzwicz
Трой Макклюр | макклюр | 0.003 | Troy McClure | mcclure
Лайонел Хатц | хатц, адвокат хатц | 0.003 | Lionel Hutz | hutz
Кирк Ван Хутен | кирк | 0.003 | Kirk Van Houten | kirk
Смитерс | мистер смитерс, вэйлон смитерс | 0.01 | Smithers | waylon smithers
Луанн Ван Хутен | луанн | 0.002 | Luann Van Houten | luann
Шерри и Терри | шерри, терри | 0.002 | Sherri and Terri | sherri, terri
Человек-шмель | шмель | 0.002 | Bumblebee Man | bumble bee man
Диско Стю | диско стью | 0.002 | Disco Stu | disco stew
Капитан Маккалистер | маккалистер, морской капитан | 0.0015 | Captain McCallister | sea captain
Ханс Молеман | молеман | 0.0015 | Hans Moleman | moleman
Хэрман | герман, герман хермит | 0.002 | Herman | herman hermann
Пискля подросток | подросток с писклявым голосом | 0.0005 | Squeaky-Voiced Teen | teen
Дейтабейс | датабейс, база данных, database | 0.0005 | Database | data base
"""

# ---------------- d17r4 medicinal plant ----------------
# Golden: en.wikipedia.org/wiki/Digitalis § Medicinal uses (read 2027-01-01): "In contemporary medicine, digitalis
# (usually digoxin) is obtained from D. lanata."
R4 = """
Ромашка | ромашка аптечная | 0.18 | Chamomile | camomile
Подорожник | | 0.16 | Plantain | ribwort
Календула | ноготки | 0.06 | Calendula | marigold
Мать-и-мачеха | мать и мачеха | 0.05 | Coltsfoot | colt's foot
Зверобой | | 0.05 | St John's wort | st. john's wort, hypericum
Алоэ | алоэ вера, столетник | 0.04 | Aloe | aloe vera
Шалфей | | 0.035 | Sage | salvia
Мята | | 0.03 | Mint | peppermint
Валериана | | 0.03 | Valerian |
Крапива | | 0.03 | Nettle | stinging nettle
Тысячелистник | | 0.02 | Yarrow |
Липа | липовый цвет | 0.02 | Linden | lime blossom
Эвкалипт | | 0.02 | Eucalyptus |
Пустырник | | 0.02 | Motherwort |
Череда | | 0.015 | Bur-marigold | bidens
Чабрец | тимьян | 0.015 | Thyme |
Женьшень | | 0.015 | Ginseng |
Чистотел | | 0.015 | Celandine | greater celandine
Шиповник | | 0.015 | Rosehip | dog rose
Чеснок | | 0.01 | Garlic |
Каланхоэ | | 0.01 | Kalanchoe |
Облепиха | | 0.01 | Sea buckthorn |
Лопух | репейник, репей | 0.01 | Burdock |
Золотой ус | каллизия душистая | 0.01 | Golden mustache | callisia fragrans
Душица | орегано | 0.01 | Oregano | wild marjoram
Бессмертник | | 0.01 | Immortelle | everlasting
Расторопша | | 0.01 | Milk thistle |
Одуванчик | | 0.01 | Dandelion |
Полынь | | 0.01 | Wormwood | artemisia
Девясил | | 0.008 | Elecampane |
Солодка | лакрица, корень солодки | 0.008 | Licorice | liquorice
Багульник | | 0.006 | Labrador tea | marsh tea
Аир | аир болотный | 0.006 | Calamus | sweet flag
Боярышник | | 0.006 | Hawthorn |
Эхинацея | | 0.006 | Echinacea |
Мелисса | | 0.006 | Lemon balm | melissa
Ландыш | | 0.006 | Lily of the valley |
Пижма | | 0.006 | Tansy |
Лаванда | | 0.006 | Lavender |
Хвощ | хвощ полевой | 0.005 | Horsetail |
Бузина | | 0.005 | Elderberry | elder
Толокнянка | медвежьи ушки | 0.004 | Bearberry | uva ursi
Белладонна | красавка | 0.003 | Belladonna | deadly nightshade
Кровохлёбка | кровохлебка | 0.003 | Great burnet | burnet
Золототысячник | | 0.003 | Centaury |
Цикорий | | 0.003 | Chicory |
Сабельник | | 0.003 | Marsh cinquefoil |
Лимонник | лимонник китайский | 0.003 | Schisandra |
Арника | | 0.003 | Arnica |
Мак снотворный | мак | 0.003 | Opium poppy | poppy
Наперстянка | дигиталис | 0.002 | Foxglove | digitalis
Родиола розовая | золотой корень | 0.002 | Rhodiola | golden root
Адонис | горицвет | 0.002 | Pheasant's eye | adonis
Барбарис | | 0.002 | Barberry |
Эфедра | хвойник | 0.001 | Ephedra |
Коровяк | | 0.001 | Mullein |
Пион уклоняющийся | марьин корень | 0.001 | Marin root | peony
"""

# ---------------- d17r5 something that can be broken, except dishes ----------------
# Golden: en.wikipedia.org/wiki/Piñata § History (read 2027-01-01): "It has been reported to originate from a Chinese
# tradition known as the dachunniu, allegedly witnessed by Marco Polo during his voyages and brought by him to Italy".
R5 = """
Сердце | сердца | 0.2 | Heart | hearts
Окно | окна | 0.1 | Window | windows
Рекорд | рекорды | 0.08 | Record | records
Стекло | стёкла, стекла | 0.08 | Glass | pane
Зеркало | зеркала | 0.06 | Mirror | mirrors
Нос | носы | 0.04 | Nose |
Яйцо | яйца | 0.04 | Egg | eggs
Надежды | надежда | 0.04 | Hopes | hope
Телефон | экран, экран телефона | 0.04 | Phone | screen, phone screen
Мечты | мечта | 0.03 | Dreams | dream
Бутылка | бутылки | 0.03 | Bottle | bottles
Колено | колени | 0.03 | Knee |
Голова | | 0.03 | Head |
Машина | автомобиль | 0.03 | Car |
Враг | враги, противник | 0.02 | Enemy | opponent
Лёд | лед | 0.02 | Ice |
Лагерь | | 0.02 | Camp |
Иллюзии | иллюзия | 0.02 | Illusions |
Губа | губы | 0.02 | Lip | lips
Лицо | морда | 0.02 | Face |
Семья | брак | 0.015 | Family | marriage
Копилка | | 0.015 | Piggy bank | money box
Жизнь | жизни | 0.015 | Life |
Отношения | | 0.01 | Relationship | relationships
Очки | | 0.01 | Glasses | spectacles
Лампа | лампочка | 0.01 | Lamp | light bulb
Фара | фары | 0.01 | Headlight | headlights
Статуя | скульптура, статуэтка | 0.01 | Statue | sculpture
Сад | парк | 0.01 | Garden | park
Ваза | | 0.008 | Vase |
Орех | орехи | 0.008 | Nut | nuts
Стереотипы | стереотип | 0.008 | Stereotypes | stereotype
Лобовое стекло | лобовое | 0.006 | Windscreen | windshield
Градусник | термометр | 0.006 | Thermometer |
Монитор | | 0.005 | Monitor | computer screen
Ампула | | 0.005 | Ampoule | vial
Камень | | 0.005 | Stone | rock
Банк | | 0.005 | Bank | the bank
Шаблон | шаблоны | 0.004 | Pattern | template
Тишина | | 0.004 | Silence |
Линза | | 0.003 | Lens |
Ограждение | забор | 0.003 | Fence |
Пиньята | | 0.002 | Piñata | pinata
Витраж | | 0.002 | Stained glass |
Глобус | | 0.001 | Globe |
Пластинка | пластинки, виниловая пластинка | 0.001 | Vinyl record |
Купол | | 0.0008 | Dome |
Скорлупа | | 0.0006 | Shell |
"""

# ---------------- d17r6 extinct animal ----------------
# Golden: en.wikipedia.org/wiki/Quagga lead and § Extinction (read 2027-01-01): "only two quaggas were ever
# photographed alive"; "The last captive specimen died in Amsterdam on 12 August 1883."
R6 = """
Мамонт | мамонты | 0.2 | Mammoth | mammoths
Динозавры | динозавр, динозавры | 0.18 | Dinosaurs | dinosaur
Додо | дронт, птица додо | 0.1 | Dodo | dodo bird
Саблезубый тигр | смилодон, саблезубый | 0.06 | Saber-toothed cat | smilodon, sabre-toothed tiger
Тираннозавр | тираннозавр рекс, ти-рекс | 0.04 | Tyrannosaurus | t-rex, tyrannosaurus rex
Шерстистый носорог | | 0.03 | Woolly rhinoceros | woolly rhino
Стегозавр | | 0.02 | Stegosaurus |
Мегалодон | | 0.02 | Megalodon |
Тасманийский волк | тилацин, сумчатый волк | 0.02 | Thylacine | tasmanian tiger
Пещерный медведь | | 0.02 | Cave bear |
Велоцираптор | вероцираптор | 0.015 | Velociraptor |
Трицератопс | | 0.015 | Triceratops |
Тур | | 0.015 | Aurochs | auroch
Трилобит | трилобиты | 0.015 | Trilobite |
Мастодонт | | 0.015 | Mastodon |
Стеллерова корова | морская корова | 0.012 | Steller's sea cow | sea cow
Птерозавр | птеродактиль | 0.01 | Pterosaur | pterodactyl
Странствующий голубь | | 0.01 | Passenger pigeon |
Бескрылая гагарка | | 0.01 | Great auk |
Бронтозавр | | 0.01 | Brontosaurus |
Археоптерикс | | 0.01 | Archaeopteryx |
Пещерный лев | | 0.01 | Cave lion |
Спинозавр | | 0.01 | Spinosaurus |
Диплодок | | 0.008 | Diplodocus |
Ихтиозавр | | 0.008 | Ichthyosaurus | ichthyosaur
Тарпан | | 0.008 | Tarpan |
Анкилозавр | | 0.008 | Ankylosaurus |
Аммонит | аммониты | 0.005 | Ammonite |
Гигантский ленивец | мегатерий | 0.005 | Giant ground sloth | megatherium
Моа | | 0.006 | Moa |
Эпиорнис | слоновая птица | 0.004 | Elephant bird | aepyornis
Гигантопитек | | 0.004 | Gigantopithecus |
Глиптодонт | | 0.004 | Glyptodon |
Ирландский олень | гигантский олень, megaloceros | 0.004 | Irish elk | giant deer
Плезиозавр | | 0.008 | Plesiosaur | plesiosaurus
Мозазавр | | 0.006 | Mosasaur |
Квагга | | 0.0025 | Quagga |
Титанобоа | | 0.002 | Titanoboa |
Дунклеостей | | 0.002 | Dunkleosteus |
Китайский речной дельфин | байджи | 0.002 | Baiji | yangtze river dolphin
Сумчатый лев | | 0.002 | Marsupial lion | thylacoleo
Пинтская черепаха | одинокий джордж | 0.002 | Pinta Island tortoise | lonesome george
Карибский тюлень-монах | карибский тюлень монах | 0.001 | Caribbean monk seal |
Голубая антилопа | | 0.001 | Blue antelope | bluebuck
Андрюсарх | | 0.001 | Andrewsarchus |
Гигантский короткомордый медведь | аргиотерий | 0.0005 | Giant short-faced bear |
Хуиа | гуйя | 0.0005 | Huia |
"""

# ---------------- d17r7 figure skating element ----------------
# Golden: en.wikipedia.org/wiki/Denise_Biellmann § Amateur career (read 2027-01-01): "The Biellmann spin was named
# after her; she popularized and perfected the spin, but did not invent it."
R7 = """
Аксель | двойной аксель, тройной аксель | 0.2 | Axel | triple axel, double axel
Тулуп | тройной тулуп, четверной тулуп | 0.1 | Toe loop | triple toe loop
Сальхов | тройной сальхов, четверной сальхов | 0.1 | Salchow | triple salchow
Лутц | тройной лутц, четверной лутц | 0.07 | Lutz | triple lutz
Флип | тройной флип | 0.05 | Flip |
Риттбергер | петля, ритбергер, тройной риттбергер | 0.04 | Loop jump | loop, rittberger
Вращение | волчок, вращения | 0.06 | Spin | spinning
Выброс | тройной выброс, выбросы | 0.04 | Throw jump | throw
Поддержка | поддержки | 0.04 | Lift | lifts
Ласточка | | 0.03 | Spiral | swallow
Дорожка шагов | хореографическая дорожка, шаги | 0.03 | Step sequence |
Каскад | каскад прыжков | 0.03 | Jump combination | combination jump
Пируэт | | 0.03 | Pirouette |
Скручивание | твист, тройной твист | 0.02 | Twist lift | twist
Спираль | спирали | 0.02 | Spiral sequence |
Комбинированное вращение | комбинация вращений | 0.01 | Combination spin |
Шпагат | | 0.01 | Split jump | split
Ойлер | эйлер | 0.008 | Euler | half loop
Салто | сальто | 0.008 | Somersault | backflip
Вращение в заклоне | заклон | 0.006 | Layback spin | layback
Шассе | шаг шассе | 0.005 | Chasse |
Мохок | | 0.005 | Mohawk |
Лассо | | 0.005 | Lasso lift |
Чоктау | | 0.004 | Choctaw |
Бракет | | 0.004 | Bracket |
Родер | | 0.004 | Rocker |
Счётчик | счетчик | 0.004 | Counter |
Параллельное вращение | парное вращение | 0.004 | Pair spin |
Тройка | | 0.004 | Three turn | three
Вращение в наклоне | наклон | 0.004 | Camel spin | camel
Вращение в волчке | | 0.0035 | Sit spin | upright spin
Бильман | биельман, бильман, вращение бильмана | 0.002 | Biellmann spin | biellmann
Бедфорд | | 0.002 | Bedford |
Ина Бауэр | ина-бауэр | 0.002 | Ina Bauer |
Бабочка | | 0.002 | Butterfly jump | butterfly
Подкрутка | | 0.002 | Twizzle | twizzle
Скольжение на внешнем ребре | ребро | 0.002 | Edge |
Бауэр | | 0.0015 | Bauer |
Ходулька | | 0.0015 | Death spiral | death-spiral
Дорожка | | 0.0012 | Track |
Щука | | 0.001 | Pike | pike jump
Тано | | 0.001 | Tano |
Подножка | | 0.001 | Footwork |
Тодес | | 0.001 | Todes |
Кобра | | 0.0005 | Cobra |
Катящееся вращение | | 0.0005 | Flying spin |
"""

# ---------------- common ----------------
C1 = """
На картах | гадание на картах, карты, на игральных картах | 0.2 | With playing cards | cards, card reading
На кофейной гуще | кофейная гуща, на кофе, гуща | 0.12 | Coffee grounds | coffee reading, tasseography
На воске | на воске и воде, воск | 0.1 | Wax | wax pouring
На таро | таро, картах таро | 0.06 | Tarot | tarot cards
На зеркалах | на зеркале, зеркало, зеркала со свечами | 0.08 | Mirrors | mirror
На руке | хиромантия, по руке, по ладони | 0.05 | Palm reading | palmistry
На ромашке | любит не любит, ромашка, на лепестках | 0.04 | Daisy petals | he loves me not
На бумаге | сжигание бумаги, на сожжённой бумаге, на огне | 0.04 | Burnt paper | paper burning
На башмаке | бросание башмака, башмак, сапог, валенок | 0.03 | Throwing a shoe | shoe
На кольце | кольцо, кольцо в стакане | 0.03 | Ring | ring divination
На рунах | руны | 0.03 | Runes | rune
На зёрнах | на зернах, на зерне, на петухе | 0.02 | Grains | grain
На яйце | яйцо, яичный белок | 0.02 | Egg | egg in water
На бобах | бобы | 0.02 | Beans | bean
На воде | вода | 0.02 | Water | water
На свече | свеча, свечи | 0.02 | Candle | candles
По книге | на книге, книга | 0.02 | Book | bibliomancy
На чае | чаинки, на чайных листьях | 0.015 | Tea leaves | tea reading
Нумерология | по дате рождения, по именам | 0.02 | Numerology |
На монетах | монеты, монетка, орёл или решка | 0.01 | Coins | coin toss
И-Цзин | книга перемен, иньцзин | 0.015 | I Ching |
На пепле | пепел | 0.01 | Ashes | ash
На костях | кости, игральные кости | 0.01 | Dice | dice
На ключах | ключи | 0.005 | Keys | key
Астрология | гороскоп, на звёздах, по звёздам | 0.02 | Astrology | horoscope
На шарах | хрустальный шар, шар | 0.02 | Crystal ball | ball
На маятнике | маятник | 0.01 | Pendulum |
Ленорман | карты ленорман | 0.015 | Lenormand cards | lenormand
На тенях | тень, по теням | 0.005 | Shadows | shadow
Сны | толкование снов, по снам | 0.005 | Dream interpretation | dreams
На камнях | камни | 0.005 | Stones | stones
"""

C2 = """
Yesterday | вестердей, вчера, естердей, йестедей | 0.22 | Yesterday |
Hey Jude | хей джуд, эй джуд, хэй джуд | 0.12 | Hey Jude |
Let It Be | лет ит би, пусть будет так | 0.1 | Let It Be |
Yellow Submarine | желтая подводная лодка, йеллоу сабмарин, елоу сабмарин | 0.07 | Yellow Submarine |
Help! | help, хелп, на помощь | 0.05 | Help! | help
Come Together | кам тугезер, давайте вместе | 0.04 | Come Together |
Eleanor Rigby | элеонор ригби, элинор ригби | 0.04 | Eleanor Rigby |
Here Comes the Sun | хир комс зе сан, вот и солнце | 0.04 | Here Comes the Sun |
Michelle | мишель | 0.03 | Michelle |
Penny Lane | пенни лейн | 0.03 | Penny Lane |
All You Need Is Love | олл ю нид из лав, всё что тебе нужно это любовь | 0.025 | All You Need Is Love |
Girl | гёрл | 0.02 | Girl |
Something | самсинг | 0.02 | Something |
A Hard Day's Night | хард дэйс найт, ночь после трудного дня | 0.02 | A Hard Day's Night |
Twist and Shout | твист энд шаут, твист энд шаут | 0.02 | Twist and Shout |
I Want to Hold Your Hand | ай вонт то холд ю хэнд | 0.02 | I Want to Hold Your Hand |
She Loves You | ши лавс ю | 0.02 | She Loves You |
Lucy in the Sky with Diamonds | люси в небесах с алмазами, люси ин зе скай | 0.02 | Lucy in the Sky with Diamonds |
Ob-La-Di, Ob-La-Da | об ла ди об ла да, оболади | 0.02 | Ob-La-Di, Ob-La-Da |
Blackbird | блэкберд, чёрный дрозд | 0.015 | Blackbird |
Back in the U.S.S.R. | бэк ин зе ссср, back in the ussr, в ссср | 0.015 | Back in the U.S.S.R. |
Get Back | гет бэк | 0.015 | Get Back |
Strawberry Fields Forever | земляничные поляны | 0.015 | Strawberry Fields Forever |
Love Me Do | лав ми ду | 0.015 | Love Me Do |
Can't Buy Me Love | кант бай ми лав | 0.015 | Can't Buy Me Love |
Hello, Goodbye | хелло гудбай | 0.015 | Hello, Goodbye |
The Long and Winding Road | лонг энд уиндинг роуд | 0.01 | The Long and Winding Road |
Norwegian Wood | норвежский лес | 0.01 | Norwegian Wood |
In My Life | ин май лайф | 0.01 | In My Life |
While My Guitar Gently Weeps | вайл май гитар | 0.01 | While My Guitar Gently Weeps |
A Day in the Life | дей ин зе лайф | 0.01 | A Day in the Life |
Revolution | революшн | 0.01 | Revolution |
Octopus's Garden | сад осьминога | 0.008 | Octopus's Garden |
Ticket to Ride | билет на поезд | 0.008 | Ticket to Ride |
Helter Skelter | хелтер скелтер | 0.008 | Helter Skelter |
Across the Universe | эйкросс зе юниверс | 0.008 | Across the Universe |
Eight Days a Week | восемь дней в неделю | 0.008 | Eight Days a Week |
With a Little Help from My Friends | виз э литл хелп | 0.008 | With a Little Help from My Friends |
Day Tripper | дэй трипер | 0.005 | Day Tripper |
Paperback Writer | пэйпербэк райтер | 0.006 | Paperback Writer |
I Am the Walrus | морж | 0.006 | I Am the Walrus |
Taxman | таксмен | 0.004 | Taxman |
Free as a Bird | фри эз э бёрд | 0.003 | Free as a Bird |
"""

C3 = """
Хрусталь | хрустальные бокалы, хрустальная посуда, хрустальные вазы | 0.25 | Crystal glassware | crystal
Сервиз | чайный сервиз, столовый сервиз, кофейный сервиз | 0.15 | Tea service | dinner service, china set
Статуэтки | фарфоровые статуэтки, фигурки, балерина | 0.06 | Figurines | statuettes
Вазы | ваза | 0.05 | Vases | vase
Рюмки | рюмка, стопки | 0.04 | Liqueur glasses | shot glasses
Фужеры | бокалы, фужер | 0.04 | Goblets | wine glasses
Тарелки | тарелка, парадные тарелки, коллекционные тарелки | 0.03 | Plates | plate
Книги | книга, собрания сочинений | 0.03 | Books |
Конфеты | сладости, конфеты в вазочке | 0.03 | Sweets | candies
Слоники | слоны, семь слоников | 0.03 | Elephant figurines | elephants
Шкатулка | шкатулки | 0.025 | Jewellery box | casket
Фотографии | фотографии в рамках, фото | 0.02 | Photographs | photos
Сувениры | сувенир | 0.02 | Souvenirs |
Графин | графины | 0.02 | Decanter | carafe
Посуда | | 0.05 | Crockery | dishes
Салфетки | салфетка, скатерти, скатерть | 0.01 | Doilies | napkins
Чашки | чашка | 0.02 | Cups | cup
Самовар | | 0.01 | Samovar |
Часы | | 0.01 | Clock | clocks
Серебро | серебряные ложки, ложки, столовое серебро | 0.01 | Silverware | silver spoons
Документы | бумаги, паспорта | 0.01 | Documents | papers
Деньги | заначка, сбережения | 0.01 | Money | savings
Куклы | кукла | 0.01 | Dolls | doll
Открытки | открытка | 0.008 | Postcards |
Значки | значок, медали, награды | 0.005 | Badges | medals
Лекарства | таблетки, аптечка | 0.005 | Medicines | pills
Варенье | банки с вареньем | 0.005 | Jam | jam jars
Наперстки | наперсток | 0.004 | Thimbles |
Ёлочные игрушки | ёлочные игрушки, ёлочные украшения | 0.003 | Christmas decorations |
Пепельница | пепельницы | 0.003 | Ashtray |
"""

C4 = """
Грецкий | грецкий орех, грецкие орехи, грецкие | 0.3 | Walnut | walnuts
Фундук | лесной орех, лесной, фундук | 0.12 | Hazelnut | hazel
Миндаль | миндальный орех | 0.1 | Almond | almonds
Арахис | земляной орех, арахисовый | 0.08 | Peanut | peanuts
Кешью | | 0.08 | Cashew |
Кедровый | кедровый орех, сосновый, кедровые орехи | 0.05 | Pine nut | pine nuts
Фисташки | фисташка | 0.05 | Pistachio | pistachios
Бразильский | бразильский орех | 0.03 | Brazil nut |
Макадамия | макадамия орех | 0.03 | Macadamia |
Пекан | орех пекан | 0.03 | Pecan |
Кокос | кокосовый орех | 0.015 | Coconut |
Мускатный | мускатный орех | 0.006 | Nutmeg |
Чёрный орех | черный орех, чёрный | 0.008 | Black walnut |
Маньчжурский | маньчжурский орех | 0.004 | Manchurian walnut |
Каштан | съедобный каштан | 0.005 | Chestnut |
Бетель | орех бетель, арековый орех | 0.002 | Betel nut | areca nut
Кола | орех кола | 0.002 | Kola nut |
Тигровый орех | чуфа | 0.002 | Tiger nut | chufa
Гикори | орех гикори | 0.002 | Hickory | hickory nut
Орех ши | ши | 0.0005 | Shea nut | shea
"""

C5 = """
Шарик | воздушный шар, шар, шарики, воздушные шары | 0.3 | Balloon | balloons, air balloon
Матрас | надувной матрас | 0.12 | Air mattress | mattress, air bed
Лодка | надувная лодка | 0.12 | Boat | inflatable boat, dinghy
Мяч | | 0.07 | Ball |
Круг | спасательный круг, надувной круг | 0.05 | Ring | swim ring, lifebuoy
Бассейн | надувной бассейн | 0.05 | Pool | paddling pool
Подушка | надувная подушка | 0.03 | Pillow | cushion
Колесо | шина, шины, колёса | 0.03 | Wheel | tyre, tire
Кровать | надувная кровать | 0.02 | Bed |
Батут | | 0.02 | Bouncy castle | trampoline
Горка | надувная горка | 0.02 | Slide | water slide
Замок | надувной замок | 0.02 | Castle |
Подушка безопасности | airbag, эйрбэг | 0.02 | Airbag |
Жилет | спасательный жилет | 0.015 | Life jacket | vest
Кукла | надувная кукла | 0.015 | Doll | inflatable doll
Игрушка | игрушки | 0.01 | Toy |
Палатка | | 0.01 | Tent |
Плот | | 0.01 | Raft |
Диван | кресло, надувное кресло | 0.01 | Sofa | armchair
Нарукавники | | 0.01 | Armbands | water wings
Дельфин | надувной дельфин | 0.005 | Dolphin |
Тюбинг | ватрушка | 0.005 | Snow tube | sledge
Дирижабль | аэростат | 0.005 | Airship | blimp
Человечек | надувной человечек, длинные руки | 0.005 | Tube man | inflatable tube man
Самолёт | самолет | 0.003 | Plane | airplane
Мост | | 0.002 | Bridge |
Ракета | | 0.002 | Rocket |
Пляжный мяч | | 0.004 | Beach ball |
Единорог | надувной единорог | 0.004 | Unicorn |
Фламинго | надувной фламинго | 0.004 | Flamingo |
Сапоги | | 0.001 | Boots |
"""

C6 = """
Вакула | кузнец вакула | 0.25 | Vakula | the blacksmith
Оксана | | 0.18 | Oksana |
Чёрт | черт, чертёнок, бес | 0.15 | The Devil | devil, imp
Солоха | мать вакулы | 0.1 | Solokha |
Чуб | | 0.05 | Chub |
Голова | пан голова | 0.04 | The Head | mayor
Пацюк | пузатый пацюк, патюк | 0.04 | Patsyuk |
Дьяк | осип никифорович, дьячок | 0.03 | The Deacon | deacon
Царица | екатерина, императрица, екатерина ii | 0.02 | The Empress | catherine
Запорожцы | запорожец, казаки | 0.02 | Zaporozhian Cossacks | cossacks
Потёмкин | светлейший, потемкин | 0.01 | Potemkin |
Месяц | луна | 0.005 | The Moon | moon
Ведьма | | 0.02 | Witch |
Кузнец | | 0.03 | Blacksmith |
Девушки | дивчата, подруги оксаны | 0.008 | The girls | girls
Парубки | парни | 0.005 | The lads | lads
Рудый Панько | пасичник, панько | 0.003 | Rudy Panko | beekeeper
Придворные | лакей | 0.003 | Courtiers |
Гости Солохи | | 0.004 | Solokha's guests |
Кумы | кум | 0.003 | The gossips |
Звёзды | | 0.001 | Stars |
"""

C7 = """
Щука | | 0.07 | Pike |
Карп | | 0.1 | Carp |
Лосось | сёмга, семга | 0.08 | Salmon |
Карась | | 0.07 | Crucian carp |
Окунь | | 0.06 | Perch |
Сом | | 0.06 | Catfish |
Сельдь | селедка, сельдь | 0.05 | Herring |
Треска | | 0.04 | Cod |
Судак | | 0.04 | Pike-perch | zander
Форель | | 0.04 | Trout |
Осётр | осетр | 0.03 | Sturgeon |
Камбала | | 0.03 | Flounder |
Тунец | | 0.03 | Tuna |
Скумбрия | макрель | 0.03 | Mackerel |
Минтай | | 0.03 | Pollock |
Плотва | | 0.03 | Roach |
Акула | | 0.03 | Shark |
Горбуша | | 0.02 | Pink salmon |
Золотая рыбка | | 0.02 | Goldfish |
Кета | | 0.015 | Chum salmon |
Хек | | 0.015 | Hake |
Лещ | | 0.015 | Bream |
Налим | | 0.015 | Burbot |
Пиранья | | 0.015 | Piranha |
Дорада | | 0.01 | Sea bream |
Угорь | | 0.01 | Eel |
Килька | | 0.01 | Sprat |
Сардина | | 0.01 | Sardine |
Анчоус | | 0.01 | Anchovy |
Мойва | | 0.01 | Capelin |
Корюшка | | 0.01 | Smelt |
Ёрш | ерш | 0.01 | Ruffe |
Язь | | 0.01 | Ide |
Белуга | | 0.01 | Beluga |
Стерлядь | | 0.01 | Sterlet |
Рыба-меч | меч-рыба | 0.01 | Swordfish |
Скат | | 0.01 | Ray | stingray
Тилапия | | 0.005 | Tilapia |
Барракуда | | 0.005 | Barracuda |
Голавль | | 0.005 | Chub |
Марлин | | 0.004 | Marlin |
"""

# ---------------- rejects ----------------
CANAL_WHY = {
    "северо-крымский канал": "по международному праву это территория Украины",
    "река": "это естественная река, а не рукотворный путь",
    "волга": "это естественная река, а не рукотворный путь",
    "нева": "это естественная река, а не рукотворный путь",
    "фонтанка": "это естественная река, а не рукотворный путь",
    "мойка": "это естественная река, а не рукотворный путь",
    "ла-манш": "это естественный пролив, а не рукотворный путь",
    "босфор": "это естественный пролив, а не рукотворный путь",
    "телеканал": "это про телевидение, а задание про водный путь",
    "канал связи": "это про связь, а задание про водный путь",
}
EN_CANAL_WHY = {
    "north crimean canal": "under international law this is Ukrainian territory",
    "river": "it is a natural river, not a man-made waterway",
    "volga": "it is a natural river, not a man-made waterway",
    "neva": "it is a natural river, not a man-made waterway",
    "english channel": "it is a natural strait, not a man-made waterway",
    "bosphorus": "it is a natural strait, not a man-made waterway",
    "tv channel": "that is about television, but the task is about a waterway",
}
SURNAME_WHY = {
    "иванов": "происходит от имени, а не от животного",
    "петров": "происходит от имени, а не от животного",
    "кузнецов": "происходит от ремесла, а не от животного",
    "попов": "происходит от церковного звания, а не от животного",
    "смирнов": "происходит от черты характера, а не от животного",
    "пушкин": "происходит от предмета, а не от животного",
    "леопард": "это название животного, а не фамилия",
    "собака": "это название животного, а не фамилия",
}
EN_SURNAME_WHY = {
    "ivanov": "it comes from a first name, not from an animal",
    "petrov": "it comes from a first name, not from an animal",
    "kuznetsov": "it comes from a trade, not from an animal",
    "popov": "it comes from a clerical title, not from an animal",
    "dog": "it is the name of an animal, not a surname",
}
SIMPSONS_WHY = {
    "гриффин": "это герой другого мультсериала",
    "стьюи": "это герой другого мультсериала",
    "картман": "это герой другого мультсериала",
    "рик": "это герой другого мультсериала",
    "шрек": "это герой другого мультфильма",
    "уолтер уайт": "это герой другого сериала",
}
EN_SIMPSONS_WHY = {
    "peter griffin": "a character from another cartoon", "stewie": "a character from another cartoon",
    "cartman": "a character from another cartoon", "rick sanchez": "a character from another cartoon",
    "shrek": "a character from another film",
}
PLANT_WHY = {
    "аспирин": "это лекарство, а не растение",
    "мухомор": "это гриб, а не растение",
    "бледная поганка": "это ядовитый гриб, а не растение",
    "мёд": "это продукт пчеловодства, а не растение",
    "прополис": "это продукт пчеловодства, а не растение",
    "подорожная": "это не растение",
}
EN_PLANT_WHY = {
    "aspirin": "it is a drug, not a plant", "fly agaric": "it is a mushroom, not a plant",
    "death cap": "it is a poisonous mushroom, not a plant", "honey": "it is a bee product, not a plant",
    "propolis": "it is a bee product, not a plant",
}
BREAK_WHY = {
    "тарелка": "это посуда, а задание про всё, кроме посуды",
    "чашка": "это посуда, а задание про всё, кроме посуды",
    "стакан": "это посуда, а задание про всё, кроме посуды",
    "кружка": "это посуда, а задание про всё, кроме посуды",
    "блюдце": "это посуда, а задание про всё, кроме посуды",
    "бокал": "это посуда, а задание про всё, кроме посуды",
    "сервиз": "это посуда, а задание про всё, кроме посуды",
    "посуда": "это посуда, а задание про всё, кроме посуды",
}
EN_BREAK_WHY = {
    "plate": "it is tableware, but the task is about anything except tableware",
    "cup": "it is tableware, but the task is about anything except tableware",
    "glass cup": "it is tableware, but the task is about anything except tableware",
    "mug": "it is tableware, but the task is about anything except tableware",
    "dishes": "it is tableware, but the task is about anything except tableware",
    "bowl": "it is tableware, but the task is about anything except tableware",
}
EXTINCT_WHY = {
    "дракон": "это сказочное существо, а не реальное животное",
    "единорог": "это сказочное существо, а не реальное животное",
    "йети": "это мифическое существо, а не реальное животное",
    "лох-несское чудовище": "это мифическое существо, а не реальное животное",
    "слон": "это вид, который существует сегодня",
    "тигр": "это вид, который существует сегодня",
    "панда": "это вид, который существует сегодня",
    "носорог": "это группа, которая существует сегодня",
}
EN_EXTINCT_WHY = {
    "dragon": "it is a mythical creature, not a real animal", "unicorn": "it is a mythical creature, not a real animal",
    "yeti": "it is a mythical creature, not a real animal", "loch ness monster": "it is a mythical creature, not a real animal",
    "elephant": "that species is alive today", "tiger": "that species is alive today", "panda": "that species is alive today",
}
SKATE_WHY = {
    "каток": "это место, а не элемент программы",
    "коньки": "это снаряжение, а не элемент программы",
    "шайба": "это хоккей, а не фигурное катание",
    "клюшка": "это хоккей, а не фигурное катание",
    "слалом": "это горные лыжи, а не фигурное катание",
    "лыжи": "это другой вид спорта, а не элемент программы",
}
EN_SKATE_WHY = {
    "rink": "it is a place, not an element of the programme", "skates": "they are equipment, not an element",
    "puck": "that is hockey, not figure skating", "slalom": "that is alpine skiing, not figure skating",
}

rare = [
    prompt("d17r1", "Назовите канал", "Рукотворный водный путь; городские тоже считаются", ["канал"], R1, 0.0003,
           list(CANAL_WHY),
           {"c": "Кильский канал", "why": "один из самых загруженных искусственных водных путей мира"},
           hint="Засчитывать искусственные судоходные каналы любой страны, крупные и малые, а также городские каналы (Грибоедова, Обводный, каналы Амстердама и Венеции). Названия без слова «канал» засчитывать, если они однозначны (Суэцкий, Панамский). Естественные реки, проливы, телеканалы и каналы связи не засчитывать. Каналы в Крыму и других оккупированных регионах Украины засчитывать как территорию Украины, а не России.",
           why=CANAL_WHY,
           en={"text": "Name a canal", "note": "A man-made waterway; city canals count",
               "hint": "Count man-made canals of any country, big or small, including city canals (Griboyedov, Obvodny, Amsterdam, Venice). Names without the word canal count when unambiguous (Suez, Panama). Natural rivers, straits, TV channels and communication channels do not count. Canals in Crimea or other occupied regions are Ukrainian territory, not Russian.",
               "strip": "canal, the", "reject": ", ".join(EN_CANAL_WHY), "why": EN_CANAL_WHY,
               "golden": "it is one of the most frequented artificial waterways in the world"}),
    prompt("d17r2", "Назовите фамилию, которая произошла от названия животного", "Зверя, птицы, рыбы или насекомого; фамилия, а не человек", ["фамилия", "фамилия которая произошла от названия животного"], R2, 0.0005,
           list(SURNAME_WHY),
           {"c": "Гагарин", "why": "фамилия, вероятно, происходит от слова «гагара»: так зовут северную водоплавающую птицу"},
           hint="Засчитывать фамилии, образованные от названия зверя, птицы, рыбы или насекомого (Волков, Соколов, Карпов, Комаров), в мужской и женской форме. Называть нужно фамилию; имя человека без фамилии не засчитывать. Фамилии от имён, ремёсел и других слов не засчитывать. Засчитывать и иностранные фамилии от названий животных (Вольф).",
           why=SURNAME_WHY,
           en={"text": "Name a surname derived from the name of an animal", "note": "A beast, bird, fish or insect; a surname, not a person",
               "hint": "Count surnames formed from the name of an animal, bird, fish or insect (Volkov, Sokolov, Karpov, Komarov), in masculine or feminine form. Name the surname; a first name alone does not count. Surnames from first names or trades do not count. Foreign surnames from animal names (Wolf) count.",
               "strip": "surname, last name, the", "reject": ", ".join(EN_SURNAME_WHY), "why": EN_SURNAME_WHY,
               "golden": "it most likely comes from the word for the loon, a northern waterbird"}),
    prompt("d17r3", "Назовите персонажа «Симпсонов»", "Можно эпизодических", ["персонаж", "из симпсонов"], R3, 0.0005,
           list(SIMPSONS_WHY),
           {"c": "Дейтабейс", "why": "Мэтт Грейнинг сказал, что это его самый нелюбимый персонаж сериала"},
           hint="Засчитывать любых персонажей мультсериала «Симпсоны», основных и эпизодических, по имени, фамилии или прозвищу (Красти, Бёрнс). Персонажей других мультсериалов не засчитывать.",
           why=SIMPSONS_WHY,
           en={"text": "Name a character from The Simpsons", "note": "Minor characters count",
               "hint": "Count any character of The Simpsons, main or minor, by first name, surname or nickname (Krusty, Burns). Characters from other cartoons do not count.",
               "strip": "character, the", "reject": ", ".join(EN_SIMPSONS_WHY), "why": EN_SIMPSONS_WHY,
               "golden": "Matt Groening has said he is his least favourite character in the whole show"}),
    prompt("d17r4", "Назовите лекарственное растение", "Используют в народной или официальной медицине", ["растение", "лекарственное растение", "трава"], R4, 0.0005,
           list(PLANT_WHY),
           {"c": "Наперстянка", "why": "из её листьев получают дигоксин, один из главных препаратов для сердца"},
           hint="Засчитывать растения, которые применяют в народной или официальной медицине, в том числе чеснок, алоэ, шиповник. Грибы, продукты пчеловодства и готовые лекарства не засчитывать.",
           why=PLANT_WHY,
           en={"text": "Name a medicinal plant", "note": "Used in folk or official medicine",
               "hint": "Count plants used in folk or official medicine, including garlic, aloe, rosehip. Mushrooms, bee products and finished drugs do not count.",
               "strip": "plant, herb, the", "reject": ", ".join(EN_PLANT_WHY), "why": EN_PLANT_WHY,
               "golden": "a heart drug, digoxin, is extracted from its leaves"}),
    prompt("d17r5", "Назовите то, что можно разбить, кроме посуды", "В прямом или переносном смысле", ["разбить", "можно разбить"], R5, 0.0005,
           list(BREAK_WHY),
           {"c": "Пиньята", "why": "по одной из версий, обычай пришёл из Китая: его якобы увидел Марко Поло и привёз в Италию, а испанцы завезли в Мексику"},
           hint="Засчитывать всё, что можно разбить, в прямом или переносном смысле: сердце, окно, рекорд, нос, лагерь, надежды, врага. Посуду не засчитывать (тарелка, чашка, стакан, бокал); декоративную вазу засчитывать.",
           why=BREAK_WHY,
           en={"text": "Name something that can be broken, other than dishes", "note": "Literally or figuratively",
               "hint": "Count anything that can be broken or smashed, literally or figuratively: a heart, a window, a record, a nose, hopes. Tableware does not count; a decorative vase counts.",
               "strip": "break, broken, smash, the", "reject": ", ".join(EN_BREAK_WHY), "why": EN_BREAK_WHY,
               "golden": "by one account the tradition came from China: Marco Polo allegedly saw it and brought it to Italy, and the Spanish took it to Mexico"}),
    prompt("d17r6", "Назовите вымершее животное", "Любой эпохи; вид или группа", ["животное", "вымершее животное", "вымерший"], R6, 0.0005,
           list(EXTINCT_WHY),
           {"c": "Квагга", "why": "сфотографировали живой лишь двух: последняя особь в неволе умерла в Амстердаме 12 августа 1883 года"},
           hint="Засчитывать вымершие виды и группы животных любой эпохи: доисторические (мамонт, динозавры, трилобиты) и недавно исчезнувшие (додо, тур). Существующие сегодня виды и сказочные существа не засчитывать.",
           why=EXTINCT_WHY,
           en={"text": "Name an extinct animal", "note": "Any era; a species or a group",
               "hint": "Count extinct species and groups of any era: prehistoric (mammoth, dinosaurs, trilobites) and recently lost (dodo, aurochs). Species alive today and mythical creatures do not count.",
               "strip": "animal, extinct, the", "reject": ", ".join(EN_EXTINCT_WHY), "why": EN_EXTINCT_WHY,
               "golden": "only two were ever photographed alive, and the last captive one died in Amsterdam on 12 August 1883"}),
    prompt("d17r7", "Назовите элемент фигурного катания", "Название конкретного элемента программы", ["элемент", "прыжок", "вращение"], R7, 0.0005,
           list(SKATE_WHY),
           {"c": "Бильман", "why": "вращение названо в честь швейцарской фигуристки Дениз Бильман: она его прославила и довела до совершенства, но не изобрела"},
           hint="Засчитывать названия элементов и прыжков фигурного катания (аксель, тулуп, сальхов, лутц, флип, риттбергер), вращений, дорожек шагов, поддержек, выбросов и шагов (шассе, мохок). Прыжки с числом оборотов («тройной аксель») засчитывать как соответствующий прыжок. Места, снаряжение и элементы других видов спорта не засчитывать.",
           why=SKATE_WHY,
           en={"text": "Name an element of figure skating", "note": "A specific named element of a programme",
               "hint": "Count named figure skating elements and jumps (axel, toe loop, salchow, lutz, flip, loop), spins, step sequences, lifts, throws and steps (chasse, mohawk). A jump with a number of rotations (triple axel) counts as that jump. Places, equipment and elements of other sports do not count.",
               "strip": "element, jump, spin, the", "reject": ", ".join(EN_SKATE_WHY), "why": EN_SKATE_WHY,
               "golden": "the spin is named after Swiss skater Denise Biellmann: she popularised and perfected it, but did not invent it"}),
]

common = [
    prompt("d17c1", "Назовите способ гадания", "Святочного или любого другого", ["гадание", "гадать", "способ гадания"], C1, 0.002, ["молитва", "лотерея"],
           hint="Засчитывать любые способы гадания и предсказания будущего, по предмету или методу (на картах, на воске, на кофейной гуще, хиромантия, астрология). Молитву и лотерею не засчитывать.",
           why={"молитва": "это обращение к высшим силам, а не гадание", "лотерея": "это игра на деньги, а не гадание"},
           en={"text": "Name a way of telling fortunes", "note": "Christmastide divination or any other", "strip": "fortune telling, divination, the",
               "hint": "Count any way of divination or predicting the future, by object or method (cards, wax, coffee grounds, palmistry, astrology). Prayer and lotteries do not count.",
               "reject": "prayer, lottery", "why": {"prayer": "an appeal to higher powers, not divination", "lottery": "a game of chance for money, not divination"}}),
    prompt("d17c2", "Назовите песню The Beatles", "Название или строчка", ["песня", "the beatles", "битлз"], C2, 0.002, ["imagine", "wonderwall"],
           hint="Засчитывать песни, записанные The Beatles, в том числе каверы в их исполнении. Название по-английски, по-русски или по строчке. Сольные песни участников и песни других групп не засчитывать.",
           why={"imagine": "это сольная песня участника группы, а не The Beatles", "wonderwall": "это песня другой группы"},
           en={"text": "Name a song by The Beatles", "note": "Title or a line", "strip": "song, the beatles, beatles, the",
               "hint": "Count songs recorded by The Beatles, including covers they recorded. A title or a line is fine. Solo songs of the members and songs by other bands do not count.",
               "reject": "imagine, wonderwall", "why": {"imagine": "a solo song by a member of the band, not The Beatles", "wonderwall": "a song by another band"}}),
    prompt("d17c3", "Назовите то, что стоит в бабушкином серванте", "", ["в серванте", "сервант"], C3, 0.002, ["телевизор", "холодильник"],
           hint="Засчитывать то, что традиционно стоит или лежит в советском серванте: посуда, хрусталь, сервизы, статуэтки, сувениры, книги, документы.",
           why={"телевизор": "он стоит на тумбе, а не в серванте", "холодильник": "он стоит на кухне, а не в серванте"},
           en={"text": "Name something in grandma's china cabinet", "strip": "cabinet, the, china cabinet",
               "hint": "Count what traditionally stands in a Soviet-style sideboard: crockery, crystal, tea sets, figurines, souvenirs, books, documents.",
               "reject": "tv, fridge", "why": {"tv": "it stands on a cabinet, not in a china cabinet", "fridge": "it stands in the kitchen"}}),
    prompt("d17c4", "Назовите орех", "В бытовом смысле", ["орех"], C4, 0.002, ["семечки", "жёлудь"],
           hint="Засчитывать то, что в быту называют орехами, в том числе арахис, миндаль, кешью, фисташки, кокос. Семечки, жёлуди и бобовые не засчитывать.",
           why={"семечки": "это семена, а не орех в бытовом смысле", "жёлудь": "это плод дуба, а не орех в бытовом смысле"},
           en={"text": "Name a nut", "note": "In the everyday sense", "strip": "nut, the",
               "hint": "Count what people call nuts in everyday speech, including peanut, almond, cashew, pistachio, coconut. Sunflower seeds, acorns and pulses do not count.",
               "reject": "seeds, acorn", "why": {"seeds": "seeds, not a nut in the everyday sense", "acorn": "an oak fruit, not a nut in the everyday sense"}}),
    prompt("d17c5", "Назовите то, что бывает надувным", "", ["надувной", "надувная", "надувное", "надувные"], C5, 0.002, [],
           hint="Засчитывать всё, что бывает надувным: игрушки, лодки, матрасы, мебель, шары, шины, подушки безопасности.",
           en={"text": "Name something that can be inflatable", "strip": "inflatable, the",
               "hint": "Count anything that can be inflatable: toys, boats, mattresses, furniture, balloons, tyres, airbags."}),
    prompt("d17c6", "Назовите героя «Ночи перед Рождеством» Гоголя", "Повести или экранизации", ["герой", "персонаж"], C6, 0.002, ["тарас бульба", "вий"],
           hint="Засчитывать героев повести «Ночь перед Рождеством» Н. В. Гоголя и её экранизаций, в том числе эпизодических. Героев других повестей Гоголя не засчитывать.",
           why={"тарас бульба": "это герой другой повести Гоголя", "вий": "это герой другой повести Гоголя"},
           en={"text": "Name a character from Gogol's Christmas Eve", "note": "The tale or its film versions", "strip": "character, the",
               "hint": "Count characters of Gogol's tale The Night Before Christmas (Christmas Eve) and its screen versions, including minor ones. Characters from other Gogol tales do not count.",
               "reject": "taras bulba, viy", "why": {"taras bulba": "a hero of another Gogol tale", "viy": "a hero of another Gogol tale"}}),
    prompt("d17c7", "Назовите рыбу", "Морскую или пресноводную", ["рыба"], C7, 0.002, ["кит", "дельфин", "креветка"],
           hint="Засчитывать виды и группы рыб, морских и пресноводных, в том числе акул и скатов. Китов, дельфинов, ракообразных и моллюсков не засчитывать.",
           why={"кит": "это морское млекопитающее, а не рыба", "дельфин": "это морское млекопитающее, а не рыба", "креветка": "это ракообразное, а не рыба"},
           en={"text": "Name a fish", "note": "Sea or freshwater", "strip": "fish, the",
               "hint": "Count species and kinds of fish, sea or freshwater, including sharks and rays. Whales, dolphins, crustaceans and molluscs do not count.",
               "reject": "whale, dolphin, shrimp", "why": {"whale": "a marine mammal, not a fish", "dolphin": "a marine mammal, not a fish", "shrimp": "a crustacean, not a fish"}}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 17, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day17.json (written by scripts/gen_day17.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
