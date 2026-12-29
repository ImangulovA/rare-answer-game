"""Generate content/days/day11.json and content/en/day11_en.txt (game day 11, 2026-12-31, New Year's Eve).

Usage (from the project folder):
    python scripts/gen_day11.py content/days/day11.json content/en/day11_en.txt
    python scripts/add_en.py content/days/day11.json content/en/day11_en.txt
    python scripts/verify_day.py content/days/day11.json

Prompts: docs/PLAN_DAYS_3_12.md § "Day 11" (no draft; answer lists and golden designed here). Rules: CATEGORIES § 7
(mixed order, no two prompts of one category in a row), DESIGN § 3.6 (common leader <= 40%). New Year prompts (3):
common ОПЫТ «что делают 31 декабря», КУЛЬТУРА «герой новогодней сказки», ЕДА «блюдо новогоднего стола».

Order in the file (plan slot in brackets):
  rare:   d11r1 ПРИРОДА насекомое (R4) | d11r2 ТРИВИА месяц любого календаря (R6) | d11r3 МИР водопад (R1) |
          d11r4 ЭКРАН фильм Рязанова (R3) | d11r5 ТО ЧТО хлопает (R5) | d11r6 РОССИЯ царь или император (R7) |
          d11r7 СЛОВО слово с «ё» (R2)
  common: d11c1 ЕДА блюдо новогоднего стола | d11c2 КУЛЬТУРА герой новогодней сказки | d11c3 ТО ЧТО тяжёлое |
          d11c4 ОПЫТ что делают 31 декабря | d11c5 КУЛЬТУРА литературная героиня | d11c6 БЫТ антресоли |
          d11c7 ЭКРАН ведущий телепередачи

Closed lists below 40 answers (the whole list is in): d11r4 Ryazanov films (36, ru.wikipedia filmography),
d11r6 tsars and emperors (24, Ivan IV 1547 .. Nicholas II).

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
    s = re.sub(r"[-\u2010\u2011\u2013\u2014]", " ", s)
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


# ---------------- d11r1 insect (ПРИРОДА) ----------------
# Golden: en.wikipedia.org/wiki/Cochineal (read 2026-12-21): "carmine is primarily used as a colorant in food and
# in lipstick (E120 or Natural Red 4)".
R1 = """
Муравей | муравьи | 0.17 | Ant | ants
Бабочка | бабочки | 0.12 | Butterfly |
Муха | мухи | 0.08 | Fly | housefly
Комар | комары | 0.07 | Mosquito | gnat
Пчела | пчёлы, пчелы | 0.07 | Bee | honeybee
Таракан | тараканы | 0.05 | Cockroach | roach
Божья коровка | | 0.04 | Ladybird | ladybug
Жук | жуки | 0.03 | Beetle |
Стрекоза | | 0.03 | Dragonfly |
Кузнечик | | 0.03 | Grasshopper |
Оса | осы | 0.02 | Wasp |
Шмель | | 0.015 | Bumblebee |
Саранча | | 0.012 | Locust |
Богомол | | 0.012 | Praying mantis | mantis
Майский жук | хрущ | 0.01 | Cockchafer | may bug
Блоха | блохи | 0.01 | Flea |
Вошь | вши | 0.008 | Louse | lice
Моль | | 0.008 | Clothes moth |
Колорадский жук | | 0.008 | Colorado potato beetle | colorado beetle
Сверчок | | 0.007 | Cricket |
Светлячок | | 0.006 | Firefly | glow-worm
Термит | термиты | 0.005 | Termite |
Клоп | постельный клоп | 0.005 | Bedbug | bug
Жук-олень | | 0.005 | Stag beetle |
Гусеница | | 0.004 | Caterpillar |
Мотылёк | мотылек | 0.004 | Moth |
Шелкопряд | тутовый шелкопряд | 0.004 | Silkworm | silk moth
Слепень | | 0.004 | Horsefly |
Овод | | 0.004 | Botfly |
Тля | | 0.004 | Aphid | greenfly
Мошка | мошкара, мошки | 0.004 | Midge | blackfly
Шершень | | 0.003 | Hornet |
Цикада | | 0.003 | Cicada |
Жук-носорог | | 0.003 | Rhinoceros beetle |
Скарабей | | 0.003 | Scarab |
Махаон | | 0.002 | Swallowtail |
Капустница | белянка | 0.002 | Cabbage white |
Муха цеце | цеце | 0.002 | Tsetse fly | tsetse
Медведка | | 0.002 | Mole cricket |
Уховёртка | уховертка | 0.002 | Earwig |
Златоглазка | | 0.002 | Lacewing |
Палочник | | 0.002 | Stick insect |
Подёнка | поденка | 0.0015 | Mayfly |
Короед | | 0.0015 | Bark beetle |
Жужелица | | 0.0015 | Ground beetle |
Павлиний глаз | | 0.001 | Peacock butterfly |
Крапивница | | 0.001 | Small tortoiseshell |
Долгоносик | | 0.001 | Weevil |
Водомерка | | 0.001 | Water strider | pond skater
Наездник | | 0.001 | Parasitoid wasp | ichneumon
Чешуйница | серебрянка | 0.001 | Silverfish |
Клоп-солдатик | | 0.001 | Firebug |
Кошениль | кошенильный червец | 0.0008 | Cochineal |
Жук-бомбардир | | 0.0008 | Bombardier beetle |
Плавунец | | 0.0008 | Diving beetle |
Монарх | бабочка монарх | 0.0008 | Monarch butterfly | monarch
Адмирал | | 0.0008 | Red admiral |
Ручейник | | 0.0008 | Caddisfly |
Бражник | мёртвая голова | 0.0007 | Hawk moth | death's-head hawkmoth
Жук-голиаф | голиаф | 0.0006 | Goliath beetle |
Жук-геркулес | геркулес | 0.0006 | Hercules beetle |
Пилильщик | | 0.0005 | Sawfly |
Пяденица | | 0.0005 | Geometer moth | inchworm
Веснянка | | 0.0005 | Stonefly |
"""

# ---------------- d11r2 month of any calendar (ТРИВИА) ----------------
# Golden: Lobster Thermidor, see the Wikipedia URL above the prompt d11r2 below.
R2 = """
Январь | | 0.2 | January |
Декабрь | | 0.12 | December |
Май | | 0.07 | May |
Сентябрь | | 0.05 | September |
Июнь | | 0.04 | June |
Март | | 0.04 | March |
Февраль | | 0.04 | February |
Июль | | 0.04 | July |
Август | | 0.04 | August |
Апрель | | 0.03 | April |
Октябрь | | 0.03 | October |
Ноябрь | | 0.03 | November |
Рамадан | рамазан | 0.02 | Ramadan | ramazan
Листопад | листопад месяц | 0.01 | Lystopad | listopad
Лютый | лютий | 0.008 | Lyutyi | lyuty
Травень | | 0.006 | Traven |
Червень | | 0.006 | Cherven |
Серпень | | 0.006 | Serpen |
Березень | березозол | 0.005 | Berezen |
Грудень | | 0.005 | Gruden | hruden
Студень | студзень | 0.005 | Studen |
Сечень | січень | 0.004 | Sechen | sichen
Липень | | 0.004 | Lipen | lypen
Вересень | | 0.004 | Veresen |
Квітень | цветень, квитень | 0.003 | Kviten |
Жовтень | | 0.003 | Zhovten |
Термидор | | 0.002 | Thermidor |
Брюмер | | 0.002 | Brumaire |
Жерминаль | | 0.0015 | Germinal |
Вандемьер | | 0.001 | Vendémiaire | vendemiaire
Фример | | 0.001 | Frimaire |
Нивоз | | 0.001 | Nivôse | nivose
Плювиоз | | 0.0008 | Pluviôse | pluviose
Вантоз | | 0.0008 | Ventôse | ventose
Флореаль | | 0.0008 | Floréal | floreal
Прериаль | | 0.0008 | Prairial |
Мессидор | | 0.0008 | Messidor |
Фрюктидор | | 0.0008 | Fructidor |
Нисан | | 0.002 | Nisan |
Адар | | 0.001 | Adar |
Ав | | 0.0008 | Av |
Элул | элуль | 0.0008 | Elul |
Тишрей | тишри | 0.0008 | Tishrei | tishri
Кислев | | 0.0008 | Kislev |
Сиван | | 0.0007 | Sivan |
Таммуз | тамуз | 0.0007 | Tammuz |
Ияр | | 0.0005 | Iyar |
Хешван | мархешван | 0.0005 | Cheshvan | marcheshvan, heshvan
Тевет | | 0.0005 | Tevet |
Шват | | 0.0005 | Shevat | shvat
Мухаррам | | 0.002 | Muharram |
Раджаб | | 0.001 | Rajab |
Шаабан | шабан | 0.001 | Shaban | shaaban, sha'ban
Шавваль | шаввал | 0.001 | Shawwal |
Зуль-хиджа | зуль хиджжа | 0.001 | Dhu al-Hijjah | dhul hijjah
Зуль-када | зуль каада | 0.0005 | Dhu al-Qadah | dhul qadah
Сафар | | 0.0005 | Safar |
Раби аль-авваль | раби уль авваль | 0.0004 | Rabi al-Awwal |
Раби ас-сани | раби ус сани | 0.0003 | Rabi al-Thani |
Джумада аль-уля | джумада уль уля | 0.0003 | Jumada al-Ula |
Джумада ас-сани | джумада ус сани | 0.0003 | Jumada al-Thani |
Квинтилий | квинтилис | 0.001 | Quintilis |
Секстилий | секстилис | 0.001 | Sextilis |
Фарвардин | | 0.0003 | Farvardin |
"""

# ---------------- d11r3 waterfall (МИР) ----------------
# Golden: Reichenbach Falls, see the Wikipedia URL above the prompt d11r3 below.
R3 = """
Ниагарский водопад | ниагарский, ниагара | 0.3 | Niagara Falls | niagara
Виктория | водопад виктория, мози оа тунья | 0.15 | Victoria Falls | victoria, mosi-oa-tunya
Анхель | сальто анхель, водопад анхель, ангел | 0.1 | Angel Falls | angel, salto angel
Игуасу | игуасу водопады | 0.06 | Iguazu Falls | iguazu, iguacu
Кивач | | 0.03 | Kivach |
Йосемитский водопад | йосемитский | 0.01 | Yosemite Falls | yosemite
Учан-Су | | 0.008 | Uchan-Su |
Плитвицкие водопады | плитвицкие озера, плитвицкие | 0.008 | Plitvice Lakes | plitvice
Гюдльфосс | гюльфосс, гульфосс, гудльфосс | 0.006 | Gullfoss |
Рейнский водопад | рейнский | 0.006 | Rhine Falls |
Скоугафосс | скогафосс | 0.005 | Skógafoss | skogafoss
Джур-Джур | | 0.005 | Dzhur-Dzhur |
Тальниковый | тальниковый водопад | 0.004 | Talnikovy Falls | talnikovy
Рускеала | рускеальские водопады | 0.004 | Ruskeala Falls | ruskeala
Деттифосс | | 0.004 | Dettifoss |
Сельяландсфосс | | 0.003 | Seljalandsfoss |
Тугела | | 0.003 | Tugela Falls | tugela
Мужские слёзы | мужские слезы | 0.003 | Men's Tears | mens tears
Чегемские водопады | чегемские | 0.003 | Chegem Falls | chegem
Свартифосс | | 0.002 | Svartifoss |
Годафосс | | 0.002 | Goðafoss | godafoss
Крка | | 0.002 | Krka |
Кайетур | | 0.002 | Kaieteur Falls | kaieteur
Сатерленд | | 0.002 | Sutherland Falls | sutherland
Семь сестёр | семь сестер | 0.002 | Seven Sisters |
Корбу | | 0.002 | Korbu Falls | korbu
Учар | большой чульчинский | 0.002 | Uchar Falls | uchar, big chulcha
Илья Муромец | | 0.002 | Ilya Muromets Falls |
Райхенбахский водопад | райхенбахский, райхенбах | 0.0015 | Reichenbach Falls | reichenbach
Тис-Ысат | водопад голубого нила | 0.001 | Blue Nile Falls | tis issat, tis abay
Кримль | кримльские водопады | 0.001 | Krimml Waterfalls | krimml
Вёрингсфоссен | верингсфоссен | 0.001 | Vøringsfossen | voringsfossen
Хуангошу | | 0.001 | Huangguoshu Waterfall | huangguoshu
Кинзелюкский | | 0.001 | Kinzelyuk Falls | kinzelyuk
Гирвас | | 0.001 | Girvas |
Штауббах | | 0.0008 | Staubbach Falls | staubbach
Трюммельбах | | 0.0008 | Trümmelbach Falls | trummelbach
Монморанси | | 0.0008 | Montmorency Falls | montmorency
Мултнома | малтнома | 0.0008 | Multnomah Falls | multnomah
Бан Жок | детянь | 0.0008 | Ban Gioc Falls | ban gioc, detian
Ильинский водопад | ильинский | 0.0008 | Ilyinsky Falls |
Водопад Датского пролива | датский пролив | 0.0008 | Denmark Strait cataract | denmark strait
Кэгон | | 0.0007 | Kegon Falls | kegon
Нати | | 0.0007 | Nachi Falls | nachi
Гаварни | | 0.0006 | Gavarnie Falls | gavarnie
Кук-Караук | | 0.0005 | Kuk-Karauk |
Акака | | 0.0004 | Akaka Falls | akaka
Пауэрскорт | | 0.0004 | Powerscourt Waterfall | powerscourt
"""

# ---------------- d11r4 Ryazanov films (ЭКРАН) ----------------
# Full list: ru.wikipedia.org/wiki/Рязанов,_Эльдар_Александрович § Фильмография (read 2026-12-21), films where he
# is director or co-director. Left out: «Единица порядочности -- один Галлай» (1997, his role unclear in the table).
# Golden: same page, § Биография: «Человек ниоткуда» «в прокате почти не шёл из-за цензурного запрета»; «впервые
# исполнили главные роли Сергей Юрский и Анатолий Папанов».
R4 = """
Ирония судьбы, или С лёгким паром! | ирония судьбы, с легким паром | 0.3 | The Irony of Fate | irony of fate, the irony of fate or enjoy your bath
Служебный роман | | 0.15 | Office Romance |
Карнавальная ночь | | 0.08 | Carnival Night |
Гараж | | 0.05 | Garage |
Берегись автомобиля | | 0.05 | Beware of the Car |
Жестокий романс | | 0.04 | A Cruel Romance | cruel romance
Вокзал для двоих | | 0.04 | Station for Two |
Гусарская баллада | | 0.03 | Hussar Ballad | the hussar ballad
Невероятные приключения итальянцев в России | приключения итальянцев в россии | 0.03 | Unbelievable Adventures of Italians in Russia | adventures of italians in russia
О бедном гусаре замолвите слово | о бедном гусаре | 0.02 | Say a Word for the Poor Hussar |
Забытая мелодия для флейты | | 0.015 | Forgotten Melody for a Flute |
Старики-разбойники | | 0.012 | Old Robbers | the old robbers
Зигзаг удачи | | 0.008 | Zigzag of Success |
Небеса обетованные | | 0.008 | Promised Heaven |
Дорогая Елена Сергеевна | | 0.007 | Dear Yelena Sergeyevna | dear elena sergeevna
Старые клячи | | 0.007 | Old Hags |
Карнавальная ночь 2 | карнавальная ночь 2 или 50 лет спустя | 0.004 | Carnival Night 2 |
Предсказание | | 0.003 | The Prediction |
Дайте жалобную книгу | | 0.003 | Give Me a Complaints Book |
Девушка без адреса | | 0.003 | Girl Without an Address |
Привет, дуралеи! | привет дуралеи | 0.003 | Hello, Fools! | hello fools
Тихие омуты | | 0.003 | Still Waters |
Андерсен. Жизнь без любви | андерсен | 0.002 | Andersen. Life Without Love | andersen
Ключ от спальни | | 0.0015 | The Key to the Bedroom | key to the bedroom
Человек ниоткуда | | 0.0015 | Man from Nowhere | the man from nowhere
Как создавался Робинзон | совершенно серьезно | 0.0008 | How Robinson Was Created |
Весенние голоса | счастливая юность | 0.0005 | Spring Voices |
Четыре встречи с Владимиром Высоцким | | 0.0004 | Four Meetings with Vladimir Vysotsky |
Они учатся в Москве | | 0.0003 | They Study in Moscow |
Остров Сахалин | | 0.0003 | Sakhalin Island |
День в семье президента | | 0.0003 | A Day in the President's Family |
Музыка жизни | | 0.0003 | Music of Life |
Дорога имени Октября | | 0.0002 | The Road Named after October |
На первенство мира по шахматам | | 0.0002 | For the World Chess Championship |
Твои книжки | | 0.0002 | Your Books |
Недалеко от Краснодара | | 0.0002 | Not Far from Krasnodar |
В дальневосточных морях | | 0.0002 | In the Far Eastern Seas |
"""

# ---------------- d11r5 something that claps or bangs (ТО ЧТО) ----------------
# Golden: the whip, see the Wikipedia URL above the prompt d11r5 below.
R5 = """
Дверь | двери, дверца | 0.2 | Door | doors
Ладоши | руки, ладони, аплодисменты, хлопать в ладоши | 0.15 | Hands | clapping, applause, palms
Хлопушка | новогодняя хлопушка | 0.1 | Party popper | cracker, christmas cracker
Шампанское | пробка, пробка от шампанского, бутылка шампанского | 0.07 | Champagne | champagne cork, cork
Ресницы | глаза, хлопать глазами | 0.04 | Eyelashes | eyes, lashes
Окно | | 0.04 | Window |
Воздушный шарик | шарик, шар | 0.03 | Balloon |
Петарда | петарды | 0.03 | Firecracker | banger
Зрители | публика, зал | 0.03 | Audience | spectators
Флаг | | 0.02 | Flag |
Крылья | птица, птичьи крылья | 0.02 | Wings | bird
Парус | | 0.015 | Sail |
Форточка | | 0.01 | Small window | vent window
Салют | фейерверк | 0.01 | Fireworks | firework
Крышка | | 0.008 | Lid |
Бельё на ветру | белье, простыня | 0.006 | Washing on the line | laundry, sheet
Калитка | | 0.006 | Garden gate | gate
Ставни | | 0.005 | Shutters |
Тапки | шлепанцы, сланцы | 0.005 | Flip-flops | slippers
Мухобойка | | 0.005 | Fly swatter |
Багажник | капот | 0.004 | Car boot | trunk, bonnet, hood
Книга | | 0.004 | Book |
Пузырь жвачки | жвачка | 0.004 | Bubble gum bubble | bubble gum
Пакет | бумажный пакет | 0.004 | Paper bag | bag
Уши | хлопать ушами | 0.004 | Ears |
Пупырка | пупырчатая пленка | 0.004 | Bubble wrap |
Ноутбук | | 0.003 | Laptop |
Глушитель | выхлоп, выхлопная труба | 0.003 | Exhaust | silencer, muffler
Попкорн | | 0.003 | Popcorn |
Выстрел | | 0.003 | Gunshot | shot
Рюмка | хлопнуть рюмку, стопка | 0.003 | Shot glass | a shot of vodka
Люк | | 0.003 | Hatch |
Кнут | хлыст, бич | 0.002 | Whip |
Кинохлопушка | хлопушка нумератор | 0.002 | Clapperboard |
Плечо | хлопнуть по плечу | 0.002 | Shoulder | pat on the shoulder
Зонт | зонтик | 0.002 | Umbrella |
Веер | | 0.002 | Folding fan | fan
Шина | | 0.002 | Tyre | tire
Пистоны | пистон | 0.002 | Cap gun | caps
Тюлень | морской котик, ласты | 0.002 | Seal | flippers
Взрыв | | 0.002 | Explosion |
Тент | полог | 0.001 | Awning | tarp
"""

# ---------------- d11r6 Russian tsar, emperor or empress (РОССИЯ) ----------------
# Full list: crowned or ruling tsars from Ivan IV (1547) and emperors from Peter I (1721) to Nicholas II.
# Golden: Ivan VI, see the Wikipedia URL above the prompt d11r6 below.
R6 = """
Пётр I | петр 1, петр первый, петр великий | 0.24 | Peter the Great | peter i, peter 1
Екатерина II | екатерина 2, екатерина вторая, екатерина великая | 0.12 | Catherine the Great | catherine ii, catherine 2
Иван Грозный | иван iv, иван 4, иван четвертый, иоанн грозный | 0.12 | Ivan the Terrible | ivan iv, ivan 4
Николай II | николай 2, николай второй | 0.1 | Nicholas II | nicholas 2
Александр II | александр 2, александр второй, александр освободитель | 0.04 | Alexander II | alexander 2
Александр I | александр 1, александр первый | 0.04 | Alexander I | alexander 1
Александр III | александр 3, александр третий, миротворец | 0.03 | Alexander III | alexander 3
Николай I | николай 1, николай первый | 0.03 | Nicholas I | nicholas 1
Павел I | павел 1, павел первый | 0.025 | Paul I | paul 1
Елизавета Петровна | елизавета i, елизавета 1 | 0.02 | Elizabeth of Russia | elizabeth petrovna
Борис Годунов | годунов | 0.015 | Boris Godunov |
Анна Иоанновна | анна иоанновна | 0.012 | Anna Ioannovna | anna of russia
Екатерина I | екатерина 1, екатерина первая | 0.012 | Catherine I | catherine 1
Алексей Михайлович | тишайший | 0.01 | Alexis of Russia | alexei mikhailovich
Михаил Фёдорович | михаил романов, михаил федорович | 0.008 | Michael of Russia | mikhail fyodorovich, michael romanov
Пётр III | петр 3, петр третий | 0.006 | Peter III | peter 3
Пётр II | петр 2, петр второй | 0.004 | Peter II | peter 2
Фёдор Иоаннович | федор i, федор 1, федор иоаннович | 0.004 | Feodor I | fyodor i
Василий Шуйский | шуйский, василий iv | 0.004 | Vasili Shuisky | vasily iv
Лжедмитрий I | лжедмитрий, лжедмитрий 1, григорий отрепьев | 0.004 | False Dmitry I | false dmitry
Фёдор Алексеевич | федор iii, федор 3, федор алексеевич | 0.003 | Feodor III | fyodor iii
Иван V | иван 5, иван пятый | 0.002 | Ivan V | ivan 5
Иван VI | иван 6, иоанн антонович, иван антонович | 0.0015 | Ivan VI | ivan 6
Фёдор Годунов | федор ii, федор 2, федор годунов | 0.001 | Feodor II | fyodor ii
"""

# ---------------- d11r7 word with «ё» (СЛОВО) ----------------
# Golden: ru.wikipedia.org/wiki/Ё (read 2026-12-21): «Впервые напечатанная буква «ё» появилась в стихотворении
# Карамзина ... в слове «слёзы» в 1797 году».
R7 = """
Ёлка | ёлочка | 0.2 | Yolka (fir tree) | yolka, yolochka
Ёж | ёжик | 0.1 | Yozh (hedgehog) | yozh, yozhik
Мёд | | 0.05 | Myod (honey) | myod, med
Лёд | | 0.04 | Lyod (ice) | lyod
Ещё | | 0.03 | Yeshchyo (more) | eshchyo, yeshche
Всё | | 0.03 | Vsyo (everything) | vsyo
Самолёт | | 0.03 | Samolyot (plane) | samolyot
Звёзды | звёздный | 0.03 | Zvyozdy (stars) | zvyozdy
Берёза | | 0.025 | Beryoza (birch) | beryoza
Тётя | тётка | 0.02 | Tyotya (aunt) | tyotya
Ребёнок | | 0.02 | Rebyonok (child) | rebyonok
Котёнок | | 0.015 | Kotyonok (kitten) | kotyonok
Клён | | 0.015 | Klyon (maple) | klyon
Пёс | | 0.012 | Pyos (dog) | pyos
Её | | 0.012 | Yeyo (her) | yeyo
Жёлтый | | 0.012 | Zhyoltyi (yellow) | zhyolty
Зелёный | | 0.012 | Zelyonyi (green) | zelyony
Чёрный | | 0.012 | Chyornyi (black) | chyorny
Ёрш | ёршик | 0.01 | Yorsh (ruffe) | yorsh
Ёмкость | | 0.008 | Yomkost (container) | yomkost
Шёлк | | 0.008 | Shyolk (silk) | shyolk
Орёл | | 0.006 | Oryol (eagle) | oryol
Пчёлы | пчёлка | 0.006 | Pchyoly (bees) | pchyoly
Счёт | | 0.006 | Schyot (bill) | schyot
Чёрт | | 0.006 | Chyort (devil) | chyort
Тёплый | | 0.006 | Tyoplyi (warm) | tyoply
Лёгкий | | 0.006 | Lyogkiy (light) | lyogky
Свёкла | | 0.005 | Svyokla (beetroot) | svyokla
Актёр | | 0.005 | Aktyor (actor) | aktyor
Утёнок | | 0.005 | Utyonok (duckling) | utyonok
Цыплёнок | | 0.005 | Tsyplyonok (chick) | tsyplyonok
Козёл | | 0.005 | Kozyol (billy goat) | kozyol
Костёр | | 0.005 | Kostyor (campfire) | kostyor
Ковёр | | 0.005 | Kovyor (carpet) | kovyor
Шофёр | | 0.004 | Shofyor (driver) | shofyor
Посёлок | | 0.004 | Posyolok (settlement) | posyolok
Сёстры | | 0.004 | Syostry (sisters) | syostry
Лётчик | | 0.004 | Lyotchik (pilot) | lyotchik
Полёт | | 0.004 | Polyot (flight) | polyot
Щётка | | 0.004 | Shchyotka (brush) | shchyotka
Вертолёт | | 0.004 | Vertolyot (helicopter) | vertolyot
Учёба | | 0.004 | Uchyoba (studies) | uchyoba
Пятёрка | | 0.004 | Pyatyorka (top mark) | pyatyorka
Ё-моё | ёмоё | 0.003 | Yo-moyo (oh my) | yo-moyo
Ёлки-палки | | 0.003 | Yolki-palki (dang it) | yolki-palki
Бельё | | 0.003 | Belyo (linen) | belyo
Осётр | | 0.003 | Osyotr (sturgeon) | osyotr
Боксёр | | 0.003 | Boksyor (boxer) | boksyor
Режиссёр | | 0.003 | Rezhissyor (film director) | rezhissyor
Подъём | | 0.003 | Podyom (rise) | podyom
Учёный | | 0.003 | Uchyonyi (scientist) | uchyony
Сёмга | | 0.003 | Syomga (salmon) | syomga
Партнёр | | 0.003 | Partnyor (partner) | partnyor
Дирижёр | | 0.003 | Dirizhyor (conductor) | dirizhyor
Ёкнуть | ёкает | 0.002 | Yoknut (to skip a beat) | yoknut
Слёзы | | 0.002 | Slyozy (tears) | slyozy
Жильё | | 0.002 | Zhilyo (housing) | zhilyo
Копьё | | 0.002 | Kopyo (spear) | kopyo
Ружьё | | 0.002 | Ruzhyo (gun) | ruzhyo
Шёпот | | 0.002 | Shyopot (whisper) | shyopot
Мёртвый | | 0.002 | Myortvyi (dead) | myortvy
Объём | | 0.002 | Obyom (volume) | obyom
Приём | | 0.002 | Priyom (reception) | priyom
Стажёр | | 0.002 | Stazhyor (intern) | stazhyor
Флёр | | 0.002 | Flyor (aura) | flyor
Четвёрка | | 0.002 | Chetvyorka (four) | chetvyorka
Твёрдый | | 0.002 | Tvyordyi (hard) | tvyordy
Остриё | | 0.001 | Ostriyo (blade edge) | ostriyo
Питьё | | 0.001 | Pityo (drink) | pityo
Монтёр | | 0.001 | Montyor (electrician) | montyor
Звездолёт | | 0.001 | Zvezdolyot (starship) | zvezdolyot
Гувернёр | | 0.0008 | Guvernyor (tutor) | guvernyor
Ёфикация | | 0.0008 | Yofikatsiya (putting the dots on ё) | yofikatsiya
Ретушёр | | 0.0005 | Retushyor (retoucher) | retushyor
"""

# ---------------- common ----------------
C1 = """
Селёдка под шубой | шуба, сельдь под шубой, селедка под шубой | 0.3 | Herring under a fur coat | shuba, dressed herring
Холодец | студень | 0.1 | Kholodets | meat jelly, aspic, studen
Мандарины | мандарин | 0.08 | Tangerines | tangerine, mandarins, clementines
Бутерброды с икрой | икра, красная икра, бутерброды | 0.07 | Caviar sandwiches | caviar, red caviar, sandwiches
Мимоза | салат мимоза | 0.04 | Mimosa salad | mimosa
Крабовый салат | салат с крабовыми палочками | 0.04 | Crab stick salad | crab salad
Курица | запеченная курица, курица гриль | 0.04 | Roast chicken | chicken
Мясо по-французски | | 0.03 | French-style meat | meat french style
Винегрет | | 0.02 | Vinegret | beetroot salad
Утка | утка с яблоками | 0.02 | Duck | duck with apples, roast duck
Гусь | | 0.015 | Goose | roast goose
Тарталетки | | 0.015 | Tartlets |
Фаршированные яйца | яйца | 0.015 | Stuffed eggs | deviled eggs, eggs
Нарезка | колбасная нарезка, сырная нарезка, сырная тарелка | 0.015 | Cold cuts | cheese platter
Торт | наполеон, медовик | 0.015 | Cake | napoleon cake, honey cake
Картошка | картофельное пюре, пюре, запеченная картошка | 0.015 | Potatoes | mashed potatoes, roast potatoes
Цезарь | салат цезарь | 0.01 | Caesar salad | caesar
Заливная рыба | заливное | 0.008 | Fish in aspic | aspic fish
Красная рыба | семга, лосось | 0.008 | Salmon | red fish
Буженина | | 0.006 | Buzhenina | cold roast pork
Соленья | соленые огурцы, огурцы | 0.006 | Pickles | pickled cucumbers
Селёдка | сельдь, селедка с луком | 0.006 | Herring | pickled herring
Пельмени | | 0.005 | Pelmeni | dumplings
Канапе | | 0.005 | Canapés | canapes
Маринованные грибы | грибочки, грибы | 0.004 | Pickled mushrooms | mushrooms
Индейка | | 0.004 | Turkey | roast turkey
Свинина | запеченная свинина, рулька, корейка | 0.004 | Roast pork | pork, pork knuckle
Жульен | жюльен | 0.004 | Julienne |
Пирог | пирожки | 0.004 | Pie | pies
Фрукты | фруктовая тарелка | 0.004 | Fruit | fruit platter
Гранатовый браслет | | 0.003 | Pomegranate bracelet salad | pomegranate salad
Греческий салат | | 0.003 | Greek salad |
Рулетики из лаваша | рулет из лаваша | 0.003 | Lavash rolls |
Шашлык | | 0.003 | Shashlik | kebab
Плов | | 0.003 | Plov | pilaf
Котлеты | | 0.003 | Cutlets | meatballs
Креветки | | 0.003 | Prawns | shrimp
Оливки | маслины | 0.003 | Olives |
Суши | роллы | 0.003 | Sushi | rolls
Голубцы | | 0.002 | Golubtsy | cabbage rolls
Морковь по-корейски | | 0.002 | Korean carrot salad | korean carrots
Печёночный торт | печеночный торт | 0.002 | Liver cake |
Пицца | | 0.002 | Pizza |
Хе | хе из рыбы | 0.001 | Khe | fish khe
"""

C2 = """
Щелкунчик | | 0.2 | The Nutcracker | nutcracker
Снеговик | | 0.12 | Snowman |
Санта-Клаус | санта | 0.1 | Santa Claus | santa, father christmas
Гринч | | 0.08 | The Grinch | grinch
Снежная королева | | 0.07 | The Snow Queen | snow queen
Герда | | 0.05 | Gerda |
Кай | | 0.04 | Kai | kay
Морозко | | 0.04 | Morozko | jack frost
Скрудж | эбенезер скрудж | 0.03 | Scrooge | ebenezer scrooge
Олаф | | 0.015 | Olaf |
Эльза | | 0.015 | Elsa |
Мышиный король | | 0.015 | The Mouse King | mouse king
Настенька | | 0.015 | Nastenka |
Мари | маша, клара | 0.01 | Marie | clara, masha
Двенадцать месяцев | братья месяцы, 12 месяцев | 0.01 | The Twelve Months | twelve months
Баба-яга | | 0.01 | Baba Yaga |
Падчерица | | 0.008 | The stepdaughter | stepdaughter
Девочка со спичками | | 0.008 | The Little Match Girl | little match girl
Вакула | кузнец вакула | 0.008 | Vakula | vakula the smith
Рудольф | олень рудольф, олени санта клауса | 0.008 | Rudolph | rudolph the red-nosed reindeer, santa's reindeer
Иванушка | | 0.006 | Ivanushka |
Чёрт | черт | 0.006 | The devil | devil
Эльфы | эльф | 0.006 | Elves | elf
Матроскин | кот матроскин | 0.005 | Matroskin |
Дроссельмейер | | 0.004 | Drosselmeyer |
Марфушка | | 0.004 | Marfushka |
Кощей | кощей бессмертный | 0.004 | Koschei |
Мороз Иванович | | 0.004 | Moroz Ivanovich |
Маленькая разбойница | | 0.004 | The Little Robber Girl | little robber girl
Снеговик-почтальон | | 0.004 | The Snowman Postman | snowman postman
Дядя Фёдор | дядя федор | 0.003 | Uncle Fyodor |
Шарик | пес шарик | 0.003 | Sharik |
Печкин | почтальон печкин | 0.003 | Pechkin | postman pechkin
Маша и Витя | | 0.003 | Masha and Vitya |
Джек Скеллингтон | | 0.003 | Jack Skellington |
Ёлочка | ель | 0.003 | The Fir Tree | fir tree
Госпожа Метелица | метелица | 0.003 | Mother Hulda | mother holle
Оксана | | 0.002 | Oksana |
Солоха | | 0.002 | Solokha |
Северный олень | олень | 0.002 | The reindeer | reindeer
Призрак прошлого Рождества | призраки рождества | 0.002 | Ghost of Christmas Past | ghosts of christmas
Пряничный человечек | | 0.002 | Gingerbread Man |
Королева | королева из двенадцати месяцев | 0.002 | The Queen | queen
Пацюк | | 0.001 | Patsyuk |
Тайни Тим | крошка тим | 0.001 | Tiny Tim |
Крампус | | 0.001 | Krampus |
Фриц | | 0.001 | Fritz |
Бефана | | 0.0008 | Befana |
"""

C3 = """
Камень | камни | 0.2 | Stone | rock, stones
Гиря | | 0.1 | Kettlebell | weight
Штанга | | 0.07 | Barbell |
Чемодан | | 0.06 | Suitcase |
Слон | | 0.05 | Elephant |
Работа | труд | 0.04 | Work | labour, job
Сумка | сумки, пакеты | 0.04 | Bag | bags, shopping
Металл | железо | 0.04 | Metal | iron
Свинец | | 0.03 | Lead |
Гантели | гантель | 0.03 | Dumbbells | dumbbell
Характер | | 0.02 | Character | personality
Жизнь | | 0.02 | Life |
Кирпич | | 0.015 | Brick |
Мешок | мешок картошки | 0.015 | Sack | sack of potatoes
Рюкзак | | 0.015 | Rucksack | backpack
Утро | похмелье, утро первого января | 0.01 | Morning | hangover
Шкаф | | 0.01 | Wardrobe | cupboard
Пианино | рояль | 0.01 | Piano | grand piano
Холодильник | | 0.008 | Fridge | refrigerator
Взгляд | | 0.008 | Look | gaze, stare
Груз | | 0.008 | Load | cargo
Решение | выбор | 0.006 | Decision | choice
Наковальня | | 0.005 | Anvil |
Танк | | 0.005 | Tank |
Музыка | тяжелый рок, хэви метал, рок | 0.005 | Music | heavy metal, heavy rock
Атлетика | тяжелая атлетика | 0.004 | Weightlifting | athletics
Сердце | на сердце | 0.004 | Heart |
Голова | | 0.004 | Head |
Еда | тяжелая пища, пища | 0.004 | Food | heavy food
Болезнь | | 0.004 | Illness | disease
День | понедельник | 0.004 | Day | monday
Вода | тяжелая вода | 0.003 | Water | heavy water
Мысли | | 0.003 | Thoughts |
Случай | тяжелый случай | 0.003 | Case | hard case
Ноша | | 0.003 | Burden |
Золото | | 0.003 | Gold |
Чугун | чугунная сковородка | 0.003 | Cast iron | cast iron pan
Ведро | | 0.003 | Bucket |
Ребёнок | ребенок | 0.003 | Child | baby
Воздух | | 0.003 | Air |
Потеря | утрата | 0.002 | Loss |
Крест | | 0.002 | Cross |
Артиллерия | | 0.002 | Artillery |
Промышленность | | 0.002 | Industry | heavy industry
Детство | | 0.002 | Childhood |
Сон | | 0.002 | Sleep | dream
Веки | | 0.002 | Eyelids |
Беременность | | 0.002 | Pregnancy |
Земля | | 0.002 | Earth | soil
Бетон | | 0.002 | Concrete |
Разговор | | 0.002 | Conversation | talk
Шапка Мономаха | | 0.001 | Cap of Monomakh | crown
"""

C4 = """
Готовят салаты | режут салаты, готовят, готовка, режут оливье | 0.25 | Making salads | cooking, chopping salads
Наряжают ёлку | наряжают елку, ставят елку | 0.12 | Decorating the tree | decorate the christmas tree
Смотрят «Иронию судьбы» | ирония судьбы | 0.1 | Watching The Irony of Fate | the irony of fate
Загадывают желание | желание | 0.06 | Making a wish | wish
Слушают куранты | бой курантов, куранты | 0.05 | Listening to the Kremlin chimes | chimes
Пьют шампанское | шампанское | 0.05 | Drinking champagne | champagne
Смотрят обращение президента | обращение президента | 0.04 | Watching the president's address | president's speech
Дарят подарки | подарки | 0.04 | Giving presents | presents, gifts
Убираются | уборка | 0.04 | Cleaning | tidying up
Накрывают на стол | накрывают стол | 0.03 | Laying the table | setting the table
Запускают салют | салют, фейерверк | 0.03 | Setting off fireworks | fireworks
Празднуют | отмечают, встречают новый год | 0.02 | Celebrating | seeing in the new year
Ходят в гости | гости | 0.02 | Visiting friends | going to a party
Покупают подарки | | 0.02 | Buying presents | shopping for gifts
Едят | | 0.02 | Eating |
Поздравляют | поздравления | 0.02 | Congratulating | season's greetings
Сжигают записку с желанием | сжигают желание, пепел в шампанском | 0.015 | Burning a wish note | ash in champagne
Наряжаются | | 0.01 | Dressing up |
Спят днём | спят | 0.01 | Napping | sleeping
Звонят родным | звонят | 0.01 | Calling family | phone calls
Подводят итоги года | итоги года | 0.01 | Looking back on the year | year review
Бегут в магазин | бегут за майонезом, магазин | 0.01 | Running to the shop | last-minute shopping
Зажигают бенгальские огни | бенгальские огни | 0.01 | Lighting sparklers | sparklers
Ходят в баню | баня | 0.008 | Going to the banya | bathhouse
Смотрят телевизор | телевизор | 0.008 | Watching TV | tv
Едят мандарины | мандарины | 0.008 | Eating tangerines | tangerines
Хлопают хлопушками | хлопушки | 0.006 | Pulling crackers | party poppers
Танцуют | | 0.006 | Dancing |
Смотрят «Голубой огонёк» | голубой огонек | 0.006 | Watching Blue Light | blue light show
Поют караоке | караоке, поют | 0.005 | Singing karaoke | karaoke
Работают | | 0.005 | Working |
Гуляют | | 0.005 | Going for a walk | walking
Пьют | выпивают | 0.004 | Drinking |
Строят планы | планы на год, обещания | 0.004 | Making plans | resolutions
Пишут открытки | открытки | 0.004 | Writing cards | cards
Ждут Деда Мороза | | 0.004 | Waiting for Father Frost | waiting for santa
Играют в настольные игры | настольные игры | 0.003 | Playing board games | board games
Делают причёску | маникюр, причёска | 0.003 | Getting their hair done | manicure
Ссорятся | | 0.002 | Quarrelling | arguing
Опаздывают | | 0.002 | Running late |
Катаются на коньках | каток | 0.002 | Ice skating | skating
Ложатся спать рано | | 0.001 | Going to bed early |
"""

C5 = """
Наташа Ростова | наталья ростова | 0.18 | Natasha Rostova |
Анна Каренина | | 0.15 | Anna Karenina |
Татьяна Ларина | | 0.12 | Tatyana Larina |
Маргарита | | 0.08 | Margarita |
Джульетта | | 0.05 | Juliet |
Ассоль | | 0.04 | Assol |
Сонечка Мармеладова | соня мармеладова | 0.04 | Sonya Marmeladova |
Катерина | катерина кабанова | 0.03 | Katerina Kabanova |
Алиса | | 0.03 | Alice |
Гермиона | гермиона грейнджер | 0.02 | Hermione Granger | hermione
Скарлетт О'Хара | скарлетт | 0.02 | Scarlett O'Hara | scarlett
Золушка | | 0.015 | Cinderella |
Бедная Лиза | лиза | 0.015 | Poor Liza |
Маша Миронова | | 0.012 | Masha Mironova |
Джейн Эйр | | 0.012 | Jane Eyre |
Ольга Ларина | | 0.01 | Olga Larina |
Элизабет Беннет | лиззи беннет | 0.01 | Elizabeth Bennet |
Пеппи Длинныйчулок | пеппи | 0.01 | Pippi Longstocking | pippi
Мэри Поппинс | | 0.008 | Mary Poppins |
Эсмеральда | | 0.008 | Esmeralda |
Дюймовочка | | 0.008 | Thumbelina |
Красная Шапочка | | 0.008 | Little Red Riding Hood |
Герда | | 0.006 | Gerda |
Бэла | | 0.006 | Bela |
Княжна Мэри | | 0.006 | Princess Mary |
Офелия | | 0.006 | Ophelia |
Дездемона | | 0.005 | Desdemona |
Мальвина | | 0.005 | Malvina |
Миледи | | 0.005 | Milady | milady de winter
Констанция | констанция бонасье | 0.004 | Constance Bonacieux |
Кармен | | 0.004 | Carmen |
Лолита | | 0.004 | Lolita |
Эмма Бовари | мадам бовари | 0.004 | Emma Bovary | madame bovary
Настасья Филипповна | | 0.004 | Nastasya Filippovna |
Лара | лара антипова | 0.003 | Lara | lara antipova
Олеся | | 0.003 | Olesya |
Ася | | 0.003 | Asya |
Китнисс Эвердин | | 0.003 | Katniss Everdeen | katniss
Белла Свон | | 0.003 | Bella Swan |
Леди Макбет | | 0.003 | Lady Macbeth |
Грушенька | | 0.002 | Grushenka |
Кити | кити щербацкая | 0.002 | Kitty | kitty shcherbatskaya
Элен Безухова | элен курагина | 0.002 | Hélène Kuragina | helene
Матрёна | матренин двор | 0.002 | Matryona |
Хозяйка Медной горы | | 0.002 | The Mistress of the Copper Mountain |
Дейзи Бьюкенен | | 0.002 | Daisy Buchanan |
Лисбет Саландер | | 0.002 | Lisbeth Salander |
Мисс Марпл | | 0.002 | Miss Marple |
Гретхен | маргарита из фауста | 0.001 | Gretchen |
Манон Леско | | 0.001 | Manon Lescaut |
Пенелопа | | 0.001 | Penelope |
Анна Сергеевна | дама с собачкой | 0.001 | Anna Sergeyevna | the lady with the dog
"""

C6 = """
Ёлка | искусственная ёлка, искусственная елка | 0.28 | Christmas tree | artificial tree, tree
Ёлочные игрушки | игрушки на ёлку, новогодние украшения, украшения | 0.18 | Tree decorations | baubles, ornaments
Чемодан | | 0.07 | Suitcase |
Гирлянда | гирлянды | 0.05 | Fairy lights | garland
Зимние вещи | теплые вещи, одежда | 0.04 | Winter clothes | warm clothes, clothes
Коробки | коробка | 0.03 | Boxes | box
Обувь | сапоги, валенки | 0.02 | Shoes | boots
Одеяло | плед | 0.02 | Blanket | duvet
Подушки | подушка | 0.015 | Pillows | pillow
Банки | | 0.015 | Jars |
Старые вещи | хлам | 0.015 | Old things | junk
Мишура | | 0.012 | Tinsel |
Фотоальбомы | альбомы, фотографии | 0.012 | Photo albums | photos
Дорожная сумка | сумка | 0.01 | Travel bag | bag
Шапки | шапка | 0.008 | Hats | hat
Инструменты | | 0.008 | Tools |
Вентилятор | | 0.008 | Fan |
Лыжи | | 0.006 | Skis |
Обогреватель | | 0.006 | Heater |
Палатка | | 0.006 | Tent |
Детские игрушки | игрушки | 0.006 | Toys |
Детские вещи | | 0.005 | Children's clothes |
Коньки | | 0.004 | Skates |
Спальник | спальный мешок | 0.004 | Sleeping bag |
Надувной матрас | | 0.004 | Air mattress | inflatable mattress
Пластинки | | 0.004 | Records | vinyl
Журналы | | 0.004 | Magazines |
Книги | | 0.004 | Books |
Документы | | 0.004 | Documents | papers
Обои | | 0.004 | Wallpaper |
Постельное бельё | постельное белье | 0.004 | Bedding | bed linen
Праздничный сервиз | сервиз, посуда, хрусталь | 0.004 | Best china | china, crystal
Пыль | | 0.004 | Dust |
Раскладушка | | 0.003 | Camp bed | folding bed
Краска | | 0.003 | Paint |
Шторы | | 0.003 | Curtains |
Ковёр | ковер | 0.003 | Carpet | rug
Швейная машинка | | 0.003 | Sewing machine |
Удочки | удочка | 0.003 | Fishing rods | fishing rod
Дрель | | 0.003 | Drill |
Подставка для ёлки | подставка для елки | 0.002 | Tree stand |
Самовар | | 0.002 | Samovar |
Фотоаппарат | | 0.002 | Camera |
Гитара | | 0.002 | Guitar |
Диафильмы | диапроектор | 0.002 | Filmstrips | filmstrip projector
Пылесос | | 0.002 | Vacuum cleaner | hoover
Санки | | 0.002 | Sledge | sled
Кот | кошка | 0.002 | Cat |
Заначка | | 0.002 | Secret stash | stash
Карнавальный костюм | костюм деда мороза, новогодний костюм | 0.002 | Fancy dress costume | costume
Сундук | | 0.001 | Chest | trunk
"""

C7 = """
Иван Ургант | ургант | 0.18 | Ivan Urgant | urgant
Андрей Малахов | малахов | 0.16 | Andrey Malakhov | malakhov
Леонид Якубович | якубович | 0.12 | Leonid Yakubovich | yakubovich
Александр Масляков | масляков | 0.05 | Alexander Maslyakov | maslyakov
Максим Галкин | галкин | 0.04 | Maxim Galkin | galkin
Елена Малышева | малышева | 0.04 | Elena Malysheva | malysheva
Николай Дроздов | дроздов | 0.025 | Nikolai Drozdov | drozdov
Дмитрий Нагиев | нагиев | 0.025 | Dmitry Nagiyev | nagiev
Владимир Познер | познер | 0.02 | Vladimir Pozner | pozner
Ксения Собчак | собчак | 0.02 | Ksenia Sobchak | sobchak
Валдис Пельш | пельш | 0.02 | Valdis Pelsh | pelsh
Владимир Ворошилов | ворошилов | 0.015 | Vladimir Voroshilov | voroshilov
Борис Крюк | крюк | 0.01 | Boris Kryuk | kryuk
Юрий Николаев | | 0.01 | Yury Nikolaev |
Дмитрий Дибров | дибров | 0.01 | Dmitry Dibrov | dibrov
Владимир Соловьёв | соловьев | 0.01 | Vladimir Solovyov | solovyov
Александр Гордон | | 0.008 | Alexander Gordon |
Юрий Сенкевич | сенкевич | 0.008 | Yury Senkevich | senkevich
Ольга Бузова | бузова | 0.008 | Olga Buzova | buzova
Влад Листьев | листьев | 0.006 | Vlad Listyev | listyev
Юлия Меньшова | меньшова | 0.006 | Yulia Menshova | menshova
Тина Канделаки | канделаки | 0.006 | Tina Kandelaki | kandelaki
Ксения Бородина | бородина | 0.006 | Ksenia Borodina | borodina
Екатерина Андреева | | 0.006 | Ekaterina Andreeva |
Валентина Леонтьева | леонтьева | 0.006 | Valentina Leontyeva | leontyeva
Леонид Парфёнов | парфенов | 0.006 | Leonid Parfyonov | parfyonov
Опра Уинфри | опра | 0.006 | Oprah Winfrey | oprah
Регина Тодоренко | тодоренко | 0.005 | Regina Todorenko | todorenko
Дмитрий Киселёв | киселев | 0.004 | Dmitry Kiselyov | kiselyov
Игорь Кириллов | | 0.004 | Igor Kirillov |
Александр Пушной | пушной | 0.004 | Alexander Pushnoy | pushnoy
Дмитрий Шепелев | шепелев | 0.004 | Dmitry Shepelev | shepelev
Джереми Кларксон | кларксон | 0.004 | Jeremy Clarkson | clarkson
Жанна Бадоева | бадоева | 0.003 | Zhanna Badoeva | badoeva
Антон Птушкин | птушкин | 0.003 | Anton Ptushkin | ptushkin
Лолита | лолита милявская | 0.003 | Lolita Milyavskaya | lolita
Сергей Супонев | супонев | 0.003 | Sergey Suponev | suponev
Александр Любимов | | 0.003 | Alexander Lyubimov |
Эллен Дедженерес | эллен | 0.003 | Ellen DeGeneres | ellen
Джимми Фэллон | фэллон | 0.003 | Jimmy Fallon | fallon
Дэвид Аттенборо | аттенборо | 0.003 | David Attenborough | attenborough
Гордон Рамзи | рамзи | 0.003 | Gordon Ramsay | ramsay
Ларри Кинг | | 0.003 | Larry King |
Иван Затевахин | затевахин | 0.002 | Ivan Zatevakhin | zatevakhin
Татьяна Лазарева | | 0.002 | Tatyana Lazareva |
Михаил Шац | шац | 0.002 | Mikhail Shats | shats
Отар Кушанашвили | кушанашвили | 0.002 | Otar Kushanashvili | kushanashvili
Михаил Ширвиндт | | 0.002 | Mikhail Shirvindt |
Андрей Норкин | норкин | 0.002 | Andrey Norkin | norkin
Татьяна Веденеева | веденеева | 0.002 | Tatyana Vedeneeva | vedeneeva
Ангелина Вовк | вовк | 0.002 | Angelina Vovk | vovk
Владимир Молчанов | | 0.002 | Vladimir Molchanov |
Джимми Киммел | киммел | 0.002 | Jimmy Kimmel | kimmel
Дэвид Леттерман | леттерман | 0.002 | David Letterman | letterman
Конан О'Брайен | | 0.002 | Conan O'Brien | conan
Стивен Кольбер | кольбер | 0.001 | Stephen Colbert | colbert
Джон Оливер | | 0.001 | John Oliver |
"""

INSECT_WHY = {"паук": "паукообразное, а не насекомое", "клещ": "паукообразное, а не насекомое",
              "скорпион": "паукообразное, а не насекомое", "сороконожка": "многоножка, а не насекомое",
              "многоножка": "многоножка, а не насекомое", "мокрица": "ракообразное, а не насекомое",
              "улитка": "моллюск", "слизень": "моллюск", "червяк": "червь, а не насекомое",
              "дождевой червь": "червь, а не насекомое"}
EN_INSECT_WHY = {"spider": "an arachnid, not an insect", "tick": "an arachnid, not an insect",
                 "scorpion": "an arachnid, not an insect", "centipede": "a myriapod, not an insect",
                 "millipede": "a myriapod, not an insect", "woodlouse": "a crustacean, not an insect",
                 "snail": "a mollusc", "slug": "a mollusc", "worm": "a worm, not an insect", "earthworm": "a worm, not an insect"}
MONTH_WHY = {"понедельник": "день недели, а не месяц", "неделя": "это не месяц", "зима": "время года, а не месяц",
             "весна": "время года, а не месяц", "лето": "время года, а не месяц", "осень": "время года, а не месяц",
             "масленица": "праздник, а не месяц", "ханука": "праздник, а не месяц", "пасха": "праздник, а не месяц",
             "курбан байрам": "праздник, а не месяц"}
EN_MONTH_WHY = {"monday": "a day of the week, not a month", "week": "not a month", "winter": "a season, not a month",
                "spring": "a season, not a month", "summer": "a season, not a month", "autumn": "a season, not a month",
                "hanukkah": "a holiday, not a month", "easter": "a holiday, not a month", "eid al-adha": "a holiday, not a month"}
FALLS_WHY = {"петергоф": "там фонтаны, а не природный водопад", "фонтан": "это не водопад",
             "большой каскад": "фонтан Петергофа, а не природный водопад", "водопад": "назовите конкретный водопад",
             "гейзер": "это не водопад"}
EN_FALLS_WHY = {"peterhof": "its cascades are fountains, not a natural waterfall", "fountain": "not a waterfall",
                "waterfall": "name a particular waterfall", "geyser": "not a waterfall"}
RYAZANOV_WHY = {"ирония судьбы продолжение": "режиссёр Тимур Бекмамбетов; Рязанов там только в эпизоде",
                "сослуживцы": "телеспектакль по пьесе Рязанова и Брагинского, но поставил его не Рязанов",
                "кавказская пленница": "режиссёр Леонид Гайдай", "бриллиантовая рука": "режиссёр Леонид Гайдай",
                "иван васильевич меняет профессию": "режиссёр Леонид Гайдай",
                "москва слезам не верит": "режиссёр Владимир Меньшов", "любовь и голуби": "режиссёр Владимир Меньшов",
                "мимино": "режиссёр Георгий Данелия", "афоня": "режиссёр Георгий Данелия",
                "джентльмены удачи": "режиссёр Александр Серый"}
EN_RYAZANOV_WHY = {"the irony of fate 2": "directed by Timur Bekmambetov; Ryazanov only has a cameo",
                   "the irony of fate continuation": "directed by Timur Bekmambetov; Ryazanov only has a cameo",
                   "kidnapping caucasian style": "directed by Leonid Gaidai", "the diamond arm": "directed by Leonid Gaidai",
                   "ivan vasilievich changes profession": "directed by Leonid Gaidai",
                   "moscow does not believe in tears": "directed by Vladimir Menshov",
                   "love and pigeons": "directed by Vladimir Menshov", "mimino": "directed by Georgiy Daneliya",
                   "afonya": "directed by Georgiy Daneliya", "gentlemen of fortune": "directed by Aleksandr Seryj"}
TSAR_WHY = {"александр": "уточните номер: императоров Александров было трое",
            "николай": "уточните номер: императоров Николаев было двое",
            "петр": "уточните номер: императоров Петров было трое",
            "екатерина": "уточните: Екатерина I или Екатерина II", "иван": "уточните: Иван Грозный, Иван V или Иван VI",
            "иван iii": "великий князь, царём на царство первым венчался Иван Грозный в 1547 году",
            "иван калита": "великий князь, а не царь", "рюрик": "князь, а не царь",
            "софья": "правительница-регентша, а не царица", "царевна софья": "правительница-регентша, а не царица",
            "ленин": "руководитель советского государства, а не царь", "сталин": "руководитель советского государства, а не царь"}
EN_TSAR_WHY = {"alexander": "which one? There were three emperors called Alexander",
               "nicholas": "which one? There were two emperors called Nicholas",
               "peter": "which one? There were three emperors called Peter",
               "catherine": "which one: Catherine I or Catherine II?", "ivan": "which one: Ivan the Terrible, Ivan V or Ivan VI?",
               "ivan iii": "a grand prince; the first crowned tsar was Ivan the Terrible in 1547",
               "rurik": "a prince, not a tsar", "sophia": "a regent, not a tsaritsa",
               "lenin": "a Soviet leader, not a tsar", "stalin": "a Soviet leader, not a tsar"}
YO_WHY = {"звезда": "в единственном числе ё нет; «звёзды» засчитывается", "ель": "в слове «ель» нет ё; «ёлка» засчитывается",
          "сестра": "в единственном числе ё нет; «сёстры» засчитывается", "пчела": "в единственном числе ё нет; «пчёлы» засчитывается",
          "йод": "это й, а не ё", "йога": "это й, а не ё", "йогурт": "это й, а не ё", "е": "назовите слово, а не букву"}
EN_YO_WHY = {"zvezda": "the singular has no ё; zvyozdy (stars) counts", "yel": "no ё in it; yolka counts",
             "yod": "that is й, not ё", "yoga": "that is й, not ё", "yogurt": "that is й, not ё"}

rare = [
    prompt("d11r1", "Назовите насекомое", "Вид, род или бытовое название", ["насекомое", "насекомые"], R1, 0.0005,
           list(INSECT_WHY),
           {"c": "Кошениль", "why": "из этих насекомых делают красный краситель кармин (E120), которым красят еду и губную помаду"},
           hint="Засчитывать насекомых: виды, роды, отряды и бытовые названия (жук, бабочка, моль, мошка), в том числе гусениц. Пауков, клещей и скорпионов (паукообразные), многоножек, мокриц (ракообразные), червей и улиток не засчитывать.",
           why=INSECT_WHY,
           en={"text": "Name an insect", "note": "A species, genus or everyday name",
               "hint": "Count insects: species, genera, orders and everyday names (beetle, butterfly, moth, midge), caterpillars included. Spiders, ticks and scorpions (arachnids), centipedes, woodlice (crustaceans), worms and snails do not count.",
               "strip": "insect, the, a", "reject": ", ".join(EN_INSECT_WHY), "why": EN_INSECT_WHY,
               "golden": "these insects give the red dye carmine (E120), used to colour food and lipstick"}),
    # Golden: en.wikipedia.org/wiki/Lobster_Thermidor (read 2026-12-21): "In January 1891, the play Thermidor by Victorien
    # Sardou opened", "named for month 11 in the new calendar of the French Revolution".
    prompt("d11r2", "Назовите месяц любого календаря", "Григорианского, еврейского, исламского, старославянского и других",
           ["месяц"], R2, 0.0005,
           list(MONTH_WHY),
           {"c": "Термидор", "why": "месяц французского революционного календаря; в его честь назвали пьесу Сарду «Термидор» (1891), а по ней омара «Термидор»"},
           hint="Засчитывать названия месяцев любого календаря: григорианского, древнеримского (квинтилий), старославянского и украинского (листопад, травень, лютый), еврейского (нисан), исламского (рамадан), французского республиканского (термидор), иранского. Дни недели, времена года и праздники (Ханука, Масленица) не засчитывать.",
           why=MONTH_WHY,
           en={"text": "Name a month of any calendar", "note": "Gregorian, Hebrew, Islamic, Old Slavic and others",
               "hint": "Count month names of any calendar: Gregorian, ancient Roman (Quintilis), Old Slavic and Ukrainian (lystopad, traven), Hebrew (Nisan), Islamic (Ramadan), French Republican (Thermidor), Iranian. Days of the week, seasons and holidays (Hanukkah, Easter) do not count.",
               "strip": "month, the", "reject": ", ".join(EN_MONTH_WHY), "why": EN_MONTH_WHY,
               "golden": "a month of the French Revolutionary calendar; it named Sardou's play Thermidor (1891), and the play named lobster Thermidor"}),
    # Golden: en.wikipedia.org/wiki/Reichenbach_Falls (read 2026-12-21): "the location where Sir Arthur Conan Doyle's hero,
    # Sherlock Holmes, fights to the death with Professor Moriarty".
    prompt("d11r3", "Назовите водопад", "Любой страны", ["водопад", "водопады"], R3, 0.0005,
           list(FALLS_WHY),
           {"c": "Райхенбахский водопад", "why": "у этого швейцарского водопада Конан Дойл устроил смертельную схватку Шерлока Холмса с профессором Мориарти"},
           hint="Засчитывать природные водопады и группы водопадов любой страны (Игуасу, Плитвицкие), «Ниагару» засчитывать как Ниагарский водопад. Фонтаны и рукотворные каскады (Петергоф), гейзеры и пороги не засчитывать.",
           why=FALLS_WHY,
           en={"text": "Name a waterfall", "note": "Any country",
               "hint": "Count natural waterfalls and groups of falls in any country (Iguazu, Plitvice); \"Niagara\" counts as Niagara Falls. Fountains and man-made cascades (Peterhof), geysers and rapids do not count.",
               "strip": "waterfall, falls, the", "reject": ", ".join(EN_FALLS_WHY), "why": EN_FALLS_WHY,
               "golden": "the Swiss falls where Conan Doyle sent Sherlock Holmes to fight Professor Moriarty to the death"}),
    prompt("d11r4", "Назовите фильм Эльдара Рязанова", "Где он режиссёр", ["фильм", "кино"], R4, 0.0005,
           list(RYAZANOV_WHY),
           {"c": "Человек ниоткуда", "why": "из-за цензурного запрета фильм почти не шёл в прокате; в нём впервые сыграли главные роли Сергей Юрский и Анатолий Папанов"},
           hint="Засчитывать фильмы, которые Эльдар Рязанов снял как режиссёр или сорежиссёр (Википедия, «Рязанов, Эльдар Александрович», раздел «Фильмография»), включая телефильмы и ранние документальные. Фильмы, где он только сценарист или актёр («Ирония судьбы. Продолжение», телеспектакль «Сослуживцы»), и фильмы других режиссёров не засчитывать.",
           why=RYAZANOV_WHY,
           en={"text": "Name a film by Eldar Ryazanov", "note": "As director",
               "hint": "Count films Eldar Ryazanov directed or co-directed (Russian Wikipedia filmography), TV films and early documentaries included. Films where he was only a writer or actor (The Irony of Fate 2, the TV play \"Sosluzhivtsy\") and films by other directors do not count.",
               "strip": "film, movie, the", "reject": ", ".join(EN_RYAZANOV_WHY), "why": EN_RYAZANOV_WHY,
               "golden": "censorship kept it almost entirely out of cinemas; it gave Sergei Yursky and Anatoli Papanov their first leading roles"}),
    # Golden: en.wikipedia.org/wiki/Whip (read 2026-12-21): the tip speeds up "until it breaches the speed of sound";
    # "The crack is thus a small sonic boom."
    prompt("d11r5", "Назовите то, что хлопает", "Или чем хлопают", [], R5, 0.0005,
           ["хлопок"],
           {"c": "Кнут", "why": "кончик кнута движется быстрее звука, так что щелчок кнута: маленький звуковой удар"},
           hint="Засчитывать всё, что хлопает или чем хлопают: двери, окна, ладоши, хлопушки, пробки, крылья, флаги и паруса на ветру, глаза и ресницы (хлопать глазами), выстрелы, петарды, кнут.",
           why={"хлопок": "это сам звук: назовите, что хлопает"},
           en={"text": "Name something that claps, bangs or flaps", "note": "Or something you clap or slam",
               "hint": "Count anything that claps, bangs, pops or flaps, or that people clap or slam: doors, windows, hands, party poppers, corks, wings, flags and sails in the wind, eyelashes, gunshots, firecrackers, whips.",
               "strip": "the, a", "reject": "clap, bang", "why": {"clap": "that is the sound itself: name what makes it", "bang": "that is the sound itself: name what makes it"},
               "golden": "the tip moves faster than sound, so the crack of a whip is a small sonic boom"}),
    # Golden: en.wikipedia.org/wiki/Ivan_VI_of_Russia (read 2026-12-21): "He was only two months old when he was proclaimed
    # emperor"; moved to Shlisselburg in 1756; "killed by his guards" on 16 July 1764, aged 23.
    prompt("d11r6", "Назовите русского царя, императора или императрицу", "", ["царь", "император", "императрица"],
           R6, 0.0005,
           list(TSAR_WHY),
           {"c": "Иван VI", "why": "его провозгласили императором в два месяца от роду, а почти всю жизнь он провёл в заточении и был убит охраной в Шлиссельбурге в 23 года"},
           hint="Засчитывать правителей России с титулом царя (с 1547 года, Иван Грозный) или императора и императрицы (с 1721 года, Пётр I) до Николая II, включая Бориса Годунова, Фёдора Годунова, Лжедмитрия I, Василия Шуйского и Ивана VI. Великих князей до 1547 года (Иван III), регентов (Софья) и советских руководителей не засчитывать. Если имя без номера подходит нескольким правителям, не засчитывать.",
           why=TSAR_WHY,
           en={"text": "Name a Russian tsar, emperor or empress",
               "hint": "Count rulers of Russia with the title of tsar (from 1547, Ivan the Terrible) or emperor and empress (from 1721, Peter the Great) up to Nicholas II, including Boris Godunov, Feodor II, False Dmitry I, Vasili Shuisky and Ivan VI. Grand princes before 1547 (Ivan III), regents (Sophia) and Soviet leaders do not count. A name without a number that fits several rulers does not count.",
               "strip": "tsar, emperor, empress, the", "reject": ", ".join(EN_TSAR_WHY), "why": EN_TSAR_WHY,
               "golden": "proclaimed emperor at two months old, he spent almost his whole life in captivity and was killed by his guards at Shlisselburg aged 23"}),
    prompt("d11r7", "Назовите слово с буквой «ё»", "Русское слово, в любой форме", ["слово"], R7, 0.0005,
           list(YO_WHY),
           {"c": "Слёзы", "why": "его принято считать первым напечатанным словом с буквой «ё»: оно появилось в стихотворении Карамзина в 1797 году"},
           hint="Засчитывать русские слова, в которых по правилам пишется ё (ёлка, мёд, всё, актёр), в той форме, где ё есть; ответ, написанный через е, засчитывать. Слова, где в названной форме ё нет (звезда, ель, сестра), и слова с й (йод) не засчитывать.",
           why=YO_WHY,
           en={"text": "Name a Russian word with the letter ё", "note": "Any form of the word that has ё",
               "hint": "Count Russian words spelled with ё (yolka, myod, vsyo, aktyor) in the form that has ё; spelling it with е is fine. Words without ё in the form given (zvezda, yel, sestra) and words with й (yod) do not count.",
               "strip": "word, the", "reject": ", ".join(EN_YO_WHY), "why": EN_YO_WHY,
               "golden": "traditionally counted as the first word printed with the letter ё: it appeared in a poem by Karamzin in 1797"}),
]

common = [
    prompt("d11c1", "Назовите блюдо новогоднего стола, кроме оливье", "", ["блюдо", "салат"], C1, 0.002,
           ["оливье", "салат оливье", "русский салат", "шампанское", "водка", "вино"],
           hint="Засчитывать любую еду, которую ставят на новогодний стол: салаты, горячее, закуски, фрукты, десерты. Оливье и напитки не засчитывать.",
           why={"оливье": "исключено условием", "салат оливье": "исключено условием", "русский салат": "это оливье, он исключён условием",
                "шампанское": "напиток, а не блюдо", "водка": "напиток, а не блюдо", "вино": "напиток, а не блюдо"},
           en={"text": "Name a dish on the New Year table, other than Olivier salad",
               "hint": "Count any food put on the New Year table: salads, hot dishes, starters, fruit, desserts. Olivier salad and drinks do not count.",
               "strip": "dish, salad, the", "reject": "olivier, olivier salad, russian salad, champagne, vodka, wine",
               "why": {"olivier": "excluded by the prompt", "olivier salad": "excluded by the prompt", "russian salad": "that is Olivier salad, excluded by the prompt",
                       "champagne": "a drink, not a dish", "vodka": "a drink, not a dish", "wine": "a drink, not a dish"}}),
    prompt("d11c2", "Назовите героя новогодней или рождественской сказки, кроме Деда Мороза и Снегурочки", "",
           ["герой", "героиня"], C2, 0.002,
           ["дед мороз", "снегурочка"],
           hint="Засчитывать героев новогодних, рождественских и зимних праздничных сказок, повестей и мультфильмов («Щелкунчик», «Морозко», «Двенадцать месяцев», «Снежная королева», «Рождественская песнь», «Ночь перед Рождеством», «Зима в Простоквашино», «Холодное сердце»), а также Санта-Клауса и его оленей. Деда Мороза и Снегурочку не засчитывать.",
           why={"дед мороз": "исключён условием", "снегурочка": "исключена условием"},
           en={"text": "Name a character from a New Year or Christmas tale, other than Father Frost and the Snow Maiden",
               "hint": "Count characters of New Year, Christmas and festive winter tales, stories and cartoons (The Nutcracker, Morozko, The Twelve Months, The Snow Queen, A Christmas Carol, Christmas Eve by Gogol, Frozen), plus Santa Claus and his reindeer. Father Frost and the Snow Maiden do not count.",
               "strip": "character, the", "reject": "father frost, ded moroz, snow maiden, snegurochka",
               "why": {"father frost": "excluded by the prompt", "ded moroz": "excluded by the prompt",
                       "snow maiden": "excluded by the prompt", "snegurochka": "excluded by the prompt"}}),
    prompt("d11c3", "Назовите то, что бывает тяжёлым", "", [], C3, 0.002, [],
           en={"text": "Name something that can be heavy"}),
    prompt("d11c4", "Назовите то, что делают 31 декабря", "", [], C4, 0.002, [],
           en={"text": "Name something people do on 31 December"}),
    prompt("d11c5", "Назовите литературную героиню", "", ["героиня"], C5, 0.002, ["ахматова", "цветаева"],
           hint="Засчитывать героинь художественной литературы любой страны, включая сказки, пьесы и эпос. Писательниц и поэтесс (Ахматова, Цветаева) не засчитывать.",
           why={"ахматова": "поэтесса, а не героиня", "цветаева": "поэтесса, а не героиня"},
           en={"text": "Name a female literary character",
               "hint": "Count female characters of fiction from any country, fairy tales, plays and epics included. Women writers and poets (Akhmatova, Tsvetaeva) do not count.",
               "strip": "heroine, character, the", "reject": "akhmatova, tsvetaeva",
               "why": {"akhmatova": "a poet, not a character", "tsvetaeva": "a poet, not a character"}}),
    prompt("d11c6", "Назовите то, что достают с антресолей", "", ["антресоли"], C6, 0.002, [],
           en={"text": "Name something people get down from the top cupboard",
               "note": "Antresoli: the storage shelf above a door or under the ceiling", "strip": "the, a"}),
    prompt("d11c7", "Назовите ведущего или ведущую телепередачи", "", ["ведущий", "ведущая"], C7, 0.002, [],
           hint="Засчитывать ведущих телепередач любой страны и эпохи, включая дикторов и ведущих новостей.",
           en={"text": "Name a TV presenter", "strip": "presenter, host, the",
               "hint": "Count presenters of TV programmes from any country and era, newsreaders included."}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 11, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day11.json (written by scripts/gen_day11.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
