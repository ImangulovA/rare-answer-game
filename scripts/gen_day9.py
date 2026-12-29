"""Generate content/days/day9.json and content/en/day9_en.txt (game day 9, 2026-12-29, «Новый год близко»).

Usage (from the project folder):
    python scripts/gen_day9.py content/days/day9.json content/en/day9_en.txt
    python scripts/add_en.py content/days/day9.json content/en/day9_en.txt
    python scripts/verify_day.py content/days/day9.json

Prompts: docs/PLAN_DAYS_3_12.md § "Day 9" (no draft; answer lists and golden designed here, modelled on gen_day2.py).
Mixed order (CATEGORIES § 7 p. 1), no two prompts of one category next to each other:
  «Самый редкий»: d9r1 ЕДА специя (plan R4) | d9r2 МИР море (R1) | d9r3 СЛОВО палиндром (R2) |
                  d9r4 ЭКРАН Disney/Pixar (R3) | d9r5 ТРИВИА единица измерения (R6) | d9r6 РОССИЯ регион (R7) |
                  d9r7 ТО ЧТО квадратное (R5)
  «Самый частый»: d9c1 БЫТ кухня | d9c2 КУЛЬТУРА музыкальный жанр | d9c3 ОПЫТ загадывают на Новый год |
                  d9c4 КУЛЬТУРА сказка Пушкина | d9c5 ПРИРОДА цветок | d9c6 ЕДА начинка пирожков | d9c7 ТО ЧТО круглое

Answer line: Ru | ru aliases | share | En | en aliases. Share may be empty -> block default.
Shares are eyeball estimates (unverified), as on days 0-2: the start screen says robot judges estimate them.
d9r6 regions: Crimea, Sevastopol and the occupied regions of Ukraine are rejects, as day 0 rejected Kerch and
Kramatorsk in «город России на К».
d9c4 «сказка Пушкина» has only 9 valid answers (Pushkin wrote few tales); below the usual 30 for common prompts.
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


# ---------------- d9r1 spice (ЕДА) ----------------
# Golden: en.wikipedia.org/wiki/Asafoetida (read 2026-12-21: "a strong, alliaceous odour"; colloquial name
# "devil's dung", German "Teufelsdreck").
R1 = """
Чёрный перец | черный перец, перец, перец горошком, молотый перец | 0.2 | Black pepper | pepper, peppercorn, peppercorns
Корица | | 0.11 | Cinnamon |
Лавровый лист | лаврушка, лавр | 0.06 | Bay leaf | bay leaves, laurel
Гвоздика | | 0.045 | Cloves | clove
Паприка | | 0.045 | Paprika |
Куркума | | 0.04 | Turmeric |
Имбирь | | 0.035 | Ginger |
Кардамон | | 0.03 | Cardamom |
Ваниль | ванилин, ванильный сахар | 0.03 | Vanilla | vanillin
Мускатный орех | мускат | 0.025 | Nutmeg |
Кориандр | кинза, семена кориандра | 0.025 | Coriander | cilantro, coriander seeds
Зира | кумин | 0.025 | Cumin | jeera
Шафран | | 0.02 | Saffron |
Бадьян | звёздчатый анис, звездчатый анис | 0.012 | Star anise |
Хмели-сунели | | 0.012 | Khmeli suneli |
Карри | порошок карри | 0.012 | Curry powder | curry
Перец чили | чили, красный перец, жгучий перец | 0.012 | Chili pepper | chilli, chili, red pepper
Тмин | | 0.01 | Caraway | caraway seeds
Горчица | горчичные семена, горчичное семя | 0.008 | Mustard seeds | mustard
Душистый перец | ямайский перец | 0.007 | Allspice | jamaica pepper
Укроп | | 0.007 | Dill |
Базилик | | 0.007 | Basil |
Орегано | душица | 0.007 | Oregano |
Розмарин | | 0.005 | Rosemary |
Чеснок | сушёный чеснок, сушеный чеснок, чесночный порошок | 0.005 | Garlic | garlic powder
Тимьян | чабрец | 0.005 | Thyme |
Анис | | 0.004 | Anise | aniseed
Кайенский перец | | 0.004 | Cayenne pepper | cayenne
Прованские травы | | 0.004 | Herbes de Provence |
Майоран | | 0.003 | Marjoram |
Сумах | | 0.003 | Sumac |
Фенхель | | 0.003 | Fennel seeds | fennel
Хрен | | 0.003 | Horseradish |
Васаби | | 0.003 | Wasabi |
Мята | | 0.003 | Mint |
Розовый перец | | 0.0025 | Pink pepper | pink peppercorns
Эстрагон | тархун | 0.0025 | Tarragon |
Петрушка | | 0.0025 | Parsley |
Гарам масала | | 0.002 | Garam masala |
Уцхо-сунели | голубой пажитник | 0.002 | Utskho suneli | blue fenugreek
Пажитник | шамбала, фенугрек, хельба | 0.0015 | Fenugreek |
Нигелла | чернушка, калинджи, чёрный тмин, черный тмин | 0.0015 | Nigella | black cumin, kalonji
Смесь пяти специй | пять специй | 0.001 | Five-spice powder | chinese five spice, five spice
Лемонграсс | лимонное сорго | 0.001 | Lemongrass |
Калган | галангал | 0.001 | Galangal |
Шалфей | | 0.001 | Sage |
Мелисса | | 0.001 | Lemon balm |
Кунжут | | 0.001 | Sesame | sesame seeds
Асафетида | асафётида, хинг | 0.0008 | Asafoetida | asafetida, hing
Махлеб | махалеб | 0.0005 | Mahlab | mahaleb
Мастика | | 0.0005 | Mastic | mastiha
Ажгон | ажван, айован | 0.0005 | Ajwain | carom seeds
Амчур | | 0.0005 | Amchur | amchoor, mango powder
Солодка | лакрица, корень солодки | 0.0005 | Liquorice root | licorice, liquorice
Бобы тонка | тонка | 0.0005 | Tonka bean | tonka
"""

# ---------------- d9r2 sea (МИР) ----------------
# Golden: en.wikipedia.org/wiki/Endurance_(1912_ship) (read 2026-12-21: sank in the Weddell Sea on 21 November 1915;
# wreck found 5 March 2022 at 3,008 m, "in a brilliant state of preservation").
R2 = """
Чёрное море | черное | 0.19 | Black Sea |
Средиземное море | средиземка | 0.09 | Mediterranean Sea | mediterranean
Балтийское море | балтика | 0.07 | Baltic Sea | baltic
Красное море | | 0.06 | Red Sea |
Каспийское море | каспий | 0.045 | Caspian Sea | caspian
Азовское море | | 0.045 | Sea of Azov | azov sea
Белое море | | 0.03 | White Sea |
Японское море | | 0.025 | Sea of Japan | east sea
Мёртвое море | мертвое | 0.025 | Dead Sea |
Карибское море | | 0.025 | Caribbean Sea | caribbean
Баренцево море | | 0.02 | Barents Sea |
Северное море | | 0.02 | North Sea |
Охотское море | | 0.018 | Sea of Okhotsk | okhotsk sea
Берингово море | | 0.012 | Bering Sea |
Эгейское море | | 0.012 | Aegean Sea |
Адриатическое море | адриатика | 0.01 | Adriatic Sea | adriatic
Карское море | | 0.01 | Kara Sea |
Море Лаптевых | лаптевых | 0.008 | Laptev Sea |
Восточно-Сибирское море | | 0.006 | East Siberian Sea |
Чукотское море | | 0.006 | Chukchi Sea |
Мраморное море | | 0.006 | Sea of Marmara | marmara sea
Аравийское море | | 0.005 | Arabian Sea |
Жёлтое море | желтое | 0.005 | Yellow Sea |
Южно-Китайское море | | 0.005 | South China Sea |
Ионическое море | | 0.004 | Ionian Sea |
Аральское море | арал | 0.004 | Aral Sea |
Саргассово море | | 0.0035 | Sargasso Sea |
Тирренское море | | 0.003 | Tyrrhenian Sea |
Норвежское море | | 0.0025 | Norwegian Sea |
Лигурийское море | | 0.0025 | Ligurian Sea |
Восточно-Китайское море | | 0.0025 | East China Sea |
Коралловое море | | 0.0025 | Coral Sea |
Ирландское море | | 0.002 | Irish Sea |
Филиппинское море | | 0.0015 | Philippine Sea |
Тасманово море | | 0.0015 | Tasman Sea |
Гренландское море | | 0.0015 | Greenland Sea |
Галилейское море | тивериадское озеро, кинерет, генисаретское озеро | 0.0012 | Sea of Galilee | lake kinneret, lake tiberias
Андаманское море | | 0.0012 | Andaman Sea |
Печорское море | | 0.001 | Pechora Sea |
Яванское море | | 0.001 | Java Sea |
Море Уэдделла | уэдделла, уэдделово море | 0.001 | Weddell Sea |
Море Росса | росса | 0.001 | Ross Sea |
Кельтское море | | 0.0008 | Celtic Sea |
Балеарское море | | 0.0008 | Balearic Sea |
Тиморское море | | 0.0008 | Timor Sea |
Арафурское море | | 0.0008 | Arafura Sea |
Море Лабрадор | лабрадор | 0.0008 | Labrador Sea |
Море Бофорта | бофорта | 0.0008 | Beaufort Sea |
Море Спокойствия | | 0.0008 | Sea of Tranquillity | mare tranquillitatis, sea of tranquility
Море Сулавеси | сулавеси | 0.0005 | Celebes Sea | sulawesi sea
Море Сулу | сулу | 0.0005 | Sulu Sea |
Море Банда | банда | 0.0005 | Banda Sea |
Море Беллинсгаузена | беллинсгаузена | 0.0005 | Bellingshausen Sea |
Море Амундсена | амундсена | 0.0005 | Amundsen Sea |
Критское море | | 0.0005 | Sea of Crete | cretan sea
Ваттовое море | | 0.0005 | Wadden Sea |
Море Альборан | альборан | 0.0005 | Alboran Sea |
Внутреннее Японское море | сэто, сето найкай | 0.0005 | Seto Inland Sea |
"""

# ---------------- d9r3 palindrome word (СЛОВО) ----------------
# Golden: en.wikipedia.org/wiki/Palindrome (read 2026-12-21: "According to Guinness World Records, the Finnish
# 19-letter word saippuakivikauppias (a soapstone vendor) is the world's longest palindromic word in everyday use";
# tattarrattat: 12 letters, coined by James Joyce in Ulysses (1922) for a knock on the door).
R3 = """
Шалаш | | 0.19 | Shalash (hut) |
Казак | | 0.12 | Kazak (Cossack) |
Потоп | | 0.055 | Potop (flood) |
Комок | | 0.045 | Komok (lump) |
Кабак | | 0.045 | Kabak (tavern) |
Заказ | | 0.045 | Zakaz (order) |
Радар | | 0.045 | Radar |
Ротор | | 0.035 | Rotor |
Наган | | 0.03 | Nagan (revolver) |
Довод | | 0.03 | Dovod (argument) |
Топот | | 0.022 | Topot (stamping) |
Доход | | 0.022 | Dokhod (income) |
Анна | | 0.022 | Anna |
Дед | | 0.018 | Ded (grandpa) |
Поп | | 0.013 | Pop |
Око | | 0.011 | Oko (eye) |
Тот | | 0.011 | Tot (that one) |
Шабаш | | 0.009 | Shabash (witches' sabbath) |
Мадам | | 0.007 | Madam |
Летел | | 0.007 | Letel (flew) |
Кок | | 0.006 | Kok (ship's cook) |
Шиш | | 0.005 | Shish (fig sign) |
Тут | | 0.005 | Tut (here) |
Ротатор | | 0.005 | Rotator |
Оно | | 0.004 | Ono (it) |
Ого | | 0.004 | Ogo (wow) |
Ага | | 0.0035 | Aga (aha) |
Угу | | 0.003 | Ugu (uh-huh) |
Боб | | 0.0035 | Bob |
Мим | | 0.003 | Mim (mime) |
Пуп | | 0.003 | Pup (navel) |
Алла | | 0.0025 | Alla |
Нежен | | 0.002 | Nezhen (is tender) |
Мем | | 0.002 | Mem (meme) |
Ара | | 0.0015 | Ara (macaw) |
Иди | | 0.0015 | Idi (go) |
Ада | | 0.001 | Ada |
Отто | | 0.001 | Otto |
Зараз | | 0.0008 | Zaraz (at once) |
Тартрат | | 0.0008 | Tartrat (tartrate) |
Репер | | 0.0006 | Reper (survey mark) |
Level | левел | 0.002 | Level |
Kayak | | 0.002 | Kayak |
Racecar | | 0.001 | Racecar |
Noon | | 0.001 | Noon |
Wow | | 0.001 | Wow |
Civic | | 0.0008 | Civic |
Mom | | 0.0008 | Mom |
Dad | | 0.0008 | Dad |
Tenet | | 0.0008 | Tenet |
Refer | | 0.0006 | Refer |
Stats | | 0.0005 | Stats |
Deed | | 0.0005 | Deed |
Eye | | 0.0005 | Eye |
Redder | | 0.0005 | Redder |
Reviver | | 0.0005 | Reviver |
Deified | | 0.0005 | Deified |
Minim | | 0.0005 | Minim |
Hannah | | 0.0005 | Hannah |
Tattarrattat | | 0.0005 | Tattarrattat |
Сайппуакивикауппиас | saippuakivikauppias, сайпуакивикауппиас | 0.0005 | Saippuakivikauppias |
"""

# ---------------- d9r4 Disney or Pixar character (ЭКРАН) ----------------
# Golden: en.wikipedia.org/wiki/Oswald_the_Lucky_Rabbit (read 2026-12-21: created in 1927 by Walt Disney and Ub Iwerks
# for Universal; in February 2006 Disney got the rights back from NBCUniversal in exchange for sending sportscaster
# Al Michaels from ABC/ESPN to NBC Sports).
R4 = """
Микки Маус | микки | 0.18 | Mickey Mouse | mickey
Симба | | 0.044 | Simba |
Эльза | | 0.044 | Elsa |
Золушка | | 0.031 | Cinderella |
Белоснежка | | 0.026 | Snow White |
Ариэль | русалочка, ариель | 0.026 | Ariel | the little mermaid, little mermaid
Аладдин | алладин | 0.022 | Aladdin |
Базз Лайтер | базз, баз лайтер | 0.022 | Buzz Lightyear | buzz
Вуди | шериф вуди | 0.022 | Woody | sheriff woody
Немо | | 0.018 | Nemo |
Дональд Дак | дональд, утёнок дональд, утенок дональд | 0.022 | Donald Duck | donald
Олаф | | 0.018 | Olaf |
Стич | | 0.018 | Stitch |
Молния Маккуин | маккуин, молния | 0.013 | Lightning McQueen | mcqueen
Анна | | 0.013 | Anna |
Минни Маус | минни | 0.011 | Minnie Mouse | minnie
Гуфи | | 0.018 | Goofy |
Рапунцель | | 0.018 | Rapunzel |
Винни-Пух | вини пух | 0.011 | Winnie the Pooh | pooh
Скрудж Макдак | скрудж | 0.011 | Scrooge McDuck | scrooge
Плуто | | 0.013 | Pluto |
Пиноккио | | 0.013 | Pinocchio |
Питер Пэн | питер пен | 0.0088 | Peter Pan |
Моана | ваяна | 0.0088 | Moana | vaiana
Тимон | | 0.011 | Timon |
Пумба | | 0.011 | Pumbaa |
Мулан | | 0.011 | Mulan |
Дамбо | | 0.011 | Dumbo |
Бэмби | бемби | 0.007 | Bambi |
Чип | | 0.011 | Chip |
Дейл | | 0.0088 | Dale |
Дори | | 0.0088 | Dory |
Валл-И | валли, уолл и | 0.0062 | WALL-E |
Джинн | джин | 0.0062 | Genie |
Жасмин | принцесса жасмин | 0.0062 | Jasmine | princess jasmine
Белль | бель | 0.0062 | Belle |
Покахонтас | | 0.0088 | Pocahontas |
Майк Вазовски | майк | 0.007 | Mike Wazowski | mike
Салли | джеймс салливан | 0.0062 | Sulley | james p sullivan, sully
Чудовище | | 0.0062 | The Beast | beast
Маугли | | 0.007 | Mowgli |
Балу | | 0.0062 | Baloo |
Тарзан | | 0.0062 | Tarzan |
Геркулес | | 0.0062 | Hercules |
Скар | | 0.0062 | Scar |
Муфаса | | 0.0062 | Mufasa |
Реми | | 0.0062 | Remy |
Лило | | 0.0062 | Lilo |
Джуди Хопс | джуди | 0.0062 | Judy Hopps | judy
Ник Уайлд | | 0.0044 | Nick Wilde |
Круэлла | круэлла де виль | 0.0062 | Cruella de Vil | cruella
Малефисента | | 0.0053 | Maleficent |
Аврора | спящая красавица | 0.0053 | Aurora | sleeping beauty
Динь-Динь | фея динь динь, тинкер белл | 0.0053 | Tinker Bell | tinkerbell
Капитан Крюк | крюк | 0.0044 | Captain Hook | hook
Мистер Исключительный | боб парр | 0.0044 | Mr. Incredible | bob parr
Мерида | | 0.0044 | Merida |
Алиса | | 0.0044 | Alice |
Урсула | | 0.0035 | Ursula |
Джафар | | 0.0035 | Jafar |
Тиана | | 0.0035 | Tiana |
Бэймакс | беймакс | 0.0035 | Baymax |
Ральф | ральф разрушитель | 0.0035 | Wreck-It Ralph | ralph
Радость | | 0.0035 | Joy |
Пятачок | | 0.0035 | Piglet |
Печаль | грусть | 0.0031 | Sadness |
Чеширский кот | | 0.0031 | Cheshire Cat |
Чёрный Плащ | черный плащ | 0.0026 | Darkwing Duck |
Билли, Вилли и Дилли | билли вилли и дилли, билли вилли дилли | 0.0026 | Huey, Dewey and Louie | huey dewey and louie
Мирабель | | 0.0022 | Mirabel |
Мигель | | 0.0022 | Miguel |
Карл Фредриксен | карл | 0.0022 | Carl Fredricksen | carl
Флинн Райдер | флин райдер, юджин | 0.0022 | Flynn Rider | eugene
Эдна Мод | эдна | 0.0018 | Edna Mode | edna
Пит | чёрный пит, черный пит, кот пит | 0.00088 | Pete | black pete
Лука | | 0.00088 | Luca |
Рая | | 0.00088 | Raya |
Кролик Освальд | освальд, счастливый кролик освальд | 0.0005 | Oswald the Lucky Rabbit | oswald
"""

# ---------------- d9r5 unit of measurement (ТРИВИА) ----------------
# Golden: en.wikipedia.org/wiki/Smoot (read 2026-12-21: October 1958, Oliver R. Smoot, 5 ft 7 in, Harvard Bridge
# = 364.4 smoots; Smoot chaired ANSI 2001-2002 and was president of ISO 2003-2004).
R5 = """
Метр | | 0.2 | Metre | meter
Килограмм | кило | 0.09 | Kilogram | kilo, kg
Литр | | 0.055 | Litre | liter
Секунда | | 0.045 | Second |
Грамм | | 0.035 | Gram | gramme
Сантиметр | | 0.03 | Centimetre | centimeter, cm
Километр | | 0.03 | Kilometre | kilometer, km
Градус | градус цельсия, цельсий | 0.025 | Degree | degree celsius, celsius
Ватт | киловатт | 0.022 | Watt | kilowatt
Вольт | | 0.022 | Volt |
Ампер | | 0.018 | Ampere | amp
Ньютон | | 0.018 | Newton |
Джоуль | | 0.016 | Joule |
Тонна | | 0.016 | Tonne | ton
Миля | | 0.016 | Mile |
Дюйм | | 0.013 | Inch |
Час | | 0.013 | Hour |
Минута | | 0.01 | Minute |
Миллиметр | | 0.01 | Millimetre | millimeter, mm
Паскаль | | 0.01 | Pascal |
Герц | | 0.009 | Hertz |
Ом | | 0.009 | Ohm |
Калория | килокалория, ккал | 0.009 | Calorie | kilocalorie, kcal
Фут | | 0.009 | Foot | feet
Байт | килобайт, мегабайт, гигабайт, терабайт | 0.009 | Byte | kilobyte, megabyte, gigabyte, terabyte
Кельвин | | 0.007 | Kelvin |
Фунт | | 0.006 | Pound | lb
Бит | | 0.005 | Bit |
Моль | | 0.005 | Mole |
Гектар | | 0.005 | Hectare |
Сотка | ар | 0.005 | Are | sotka
Лошадиная сила | | 0.005 | Horsepower |
Световой год | | 0.005 | Light year | light-year
Ярд | | 0.004 | Yard |
Пуд | | 0.004 | Pood |
Аршин | | 0.004 | Arshin |
Верста | | 0.004 | Verst |
Сажень | | 0.004 | Sazhen |
Вершок | | 0.004 | Vershok |
Год | | 0.004 | Year |
Карат | | 0.004 | Carat | karat
Узел | | 0.004 | Knot |
Галлон | | 0.0035 | Gallon |
Баррель | | 0.0035 | Barrel |
Децибел | | 0.0035 | Decibel | db
Фаренгейт | градус фаренгейта | 0.0035 | Fahrenheit | degree fahrenheit
Унция | | 0.003 | Ounce | oz
Кандела | | 0.003 | Candela |
Парсек | | 0.003 | Parsec |
Морская миля | | 0.003 | Nautical mile |
Атмосфера | | 0.003 | Atmosphere | atm
Кулон | | 0.0025 | Coulomb |
Рентген | | 0.0025 | Roentgen |
Сутки | | 0.0025 | Day |
Локоть | | 0.0025 | Cubit | ell
Неделя | | 0.002 | Week |
Пинта | | 0.002 | Pint |
Акр | | 0.002 | Acre |
Астрономическая единица | | 0.002 | Astronomical unit | au
Ангстрем | | 0.002 | Angstrom |
Бар | | 0.002 | Bar |
Фарад | | 0.002 | Farad |
Тесла | | 0.002 | Tesla |
Зиверт | | 0.0015 | Sievert |
Люмен | | 0.0015 | Lumen |
Люкс | | 0.0015 | Lux |
Радиан | | 0.0015 | Radian |
Электронвольт | | 0.001 | Electronvolt | ev
Мах | число маха | 0.001 | Mach | mach number
Генри | | 0.001 | Henry |
Вебер | | 0.001 | Weber |
Сименс | | 0.001 | Siemens |
Беккерель | | 0.001 | Becquerel |
Золотник | | 0.001 | Zolotnik |
Попугай | попугаи, 38 попугаев | 0.001 | Parrot | parrots
Грей | | 0.0008 | Gray |
Стоун | | 0.0008 | Stone |
Лига | | 0.0006 | League |
Фатом | | 0.0005 | Fathom |
Бушель | | 0.0005 | Bushel |
Стерадиан | | 0.0005 | Steradian |
Катал | | 0.0005 | Katal |
Смут | | 0.0005 | Smoot |
"""

# ---------------- d9r6 region of Russia (РОССИЯ) ----------------
# The 83 internationally recognised federal subjects. Golden: ru.wikipedia.org/wiki/Центр_Азии (read 2026-12-21:
# photo caption "Обелиск «Центр Азии» в Кызыле", on the embankment named after Kuzhuget Shoigu).
R6 = """
Московская область | подмосковье, мособласть | 0.2 | Moscow Oblast | moscow region
Краснодарский край | кубань | 0.06 | Krasnodar Krai | kuban
Татарстан | татария | 0.06 | Tatarstan |
Москва | | 0.05 | Moscow |
Ленинградская область | ленобласть | 0.045 | Leningrad Oblast |
Санкт-Петербург | питер, спб, петербург | 0.03 | Saint Petersburg | st petersburg
Башкортостан | башкирия | 0.025 | Bashkortostan | bashkiria
Чечня | чеченская республика | 0.025 | Chechnya | chechen republic
Дагестан | | 0.025 | Dagestan |
Якутия | саха, республика саха | 0.025 | Yakutia | sakha
Свердловская область | | 0.02 | Sverdlovsk Oblast |
Новосибирская область | | 0.016 | Novosibirsk Oblast |
Приморский край | приморье | 0.016 | Primorsky Krai | primorye
Камчатский край | камчатка, камчатская область | 0.016 | Kamchatka Krai | kamchatka
Карелия | | 0.016 | Karelia |
Калининградская область | | 0.016 | Kaliningrad Oblast |
Красноярский край | | 0.012 | Krasnoyarsk Krai |
Ростовская область | | 0.012 | Rostov Oblast |
Нижегородская область | | 0.012 | Nizhny Novgorod Oblast |
Самарская область | | 0.01 | Samara Oblast |
Алтайский край | | 0.01 | Altai Krai |
Республика Алтай | алтай, горный алтай | 0.006 | Altai Republic | altai
Хабаровский край | | 0.008 | Khabarovsk Krai |
Сахалинская область | сахалин | 0.008 | Sakhalin Oblast | sakhalin
Бурятия | | 0.008 | Buryatia |
Чукотский автономный округ | чукотка | 0.008 | Chukotka | chukotka autonomous okrug
Мурманская область | | 0.008 | Murmansk Oblast |
Иркутская область | | 0.008 | Irkutsk Oblast |
Тульская область | | 0.008 | Tula Oblast |
Челябинская область | | 0.008 | Chelyabinsk Oblast |
Ставропольский край | ставрополье | 0.008 | Stavropol Krai |
Пермский край | пермская область | 0.006 | Perm Krai |
Воронежская область | | 0.006 | Voronezh Oblast |
Волгоградская область | | 0.006 | Volgograd Oblast |
Ярославская область | | 0.006 | Yaroslavl Oblast |
Тверская область | | 0.006 | Tver Oblast |
Владимирская область | | 0.005 | Vladimir Oblast |
Калужская область | | 0.005 | Kaluga Oblast |
Рязанская область | | 0.005 | Ryazan Oblast |
Смоленская область | | 0.005 | Smolensk Oblast |
Архангельская область | | 0.005 | Arkhangelsk Oblast |
Омская область | | 0.005 | Omsk Oblast |
Томская область | | 0.005 | Tomsk Oblast |
Тюменская область | | 0.005 | Tyumen Oblast |
Кемеровская область | кузбасс | 0.005 | Kemerovo Oblast | kuzbass
Ханты-Мансийский автономный округ | хмао, югра | 0.005 | Khanty-Mansi Autonomous Okrug | yugra, khmao
Ямало-Ненецкий автономный округ | янао, ямал | 0.005 | Yamalo-Nenets Autonomous Okrug | yamal
Удмуртия | | 0.004 | Udmurtia |
Чувашия | | 0.004 | Chuvashia |
Северная Осетия | алания, осетия | 0.004 | North Ossetia | alania
Оренбургская область | | 0.004 | Orenburg Oblast |
Саратовская область | | 0.004 | Saratov Oblast |
Астраханская область | | 0.004 | Astrakhan Oblast |
Белгородская область | | 0.004 | Belgorod Oblast |
Курская область | | 0.004 | Kursk Oblast |
Брянская область | | 0.0035 | Bryansk Oblast |
Псковская область | | 0.0035 | Pskov Oblast |
Новгородская область | | 0.0035 | Novgorod Oblast |
Вологодская область | | 0.0035 | Vologda Oblast |
Ивановская область | | 0.0035 | Ivanovo Oblast |
Костромская область | | 0.0035 | Kostroma Oblast |
Мордовия | | 0.0035 | Mordovia |
Коми | республика коми | 0.0035 | Komi Republic | komi
Калмыкия | | 0.0035 | Kalmykia |
Кабардино-Балкария | кбр | 0.0035 | Kabardino-Balkaria |
Ингушетия | | 0.0035 | Ingushetia |
Адыгея | | 0.0035 | Adygea |
Липецкая область | | 0.003 | Lipetsk Oblast |
Тамбовская область | | 0.003 | Tambov Oblast |
Орловская область | | 0.003 | Oryol Oblast |
Пензенская область | | 0.003 | Penza Oblast |
Ульяновская область | | 0.003 | Ulyanovsk Oblast |
Кировская область | вятка | 0.003 | Kirov Oblast |
Амурская область | | 0.003 | Amur Oblast |
Магаданская область | колыма | 0.003 | Magadan Oblast | kolyma
Забайкальский край | забайкалье, читинская область | 0.003 | Zabaykalsky Krai | transbaikalia
Еврейская автономная область | еврейская ао | 0.003 | Jewish Autonomous Oblast |
Марий Эл | | 0.003 | Mari El |
Карачаево-Черкесия | кчр | 0.0025 | Karachay-Cherkessia |
Хакасия | | 0.0025 | Khakassia |
Тыва | тува | 0.0025 | Tuva | tyva
Курганская область | | 0.002 | Kurgan Oblast |
Ненецкий автономный округ | нао | 0.002 | Nenets Autonomous Okrug |
"""

# ---------------- d9r7 something that can be square (ТО ЧТО) ----------------
# Golden: en.wikipedia.org/wiki/Square_watermelon (read 2026-12-21: grown in containers, mainly sold in Japan,
# "essentially ornamental"; "must be harvested before they are ripe, rendering them inedible"; up to US$200).
R7 = """
Окно | форточка | 0.18 | Window |
Стол | столешница | 0.08 | Table |
Коробка | ящик | 0.07 | Box | cardboard box
Плитка | кафель, тротуарная плитка | 0.045 | Tile | tiles
Шахматная доска | доска | 0.035 | Chessboard | chess board
Квадратный метр | квадратные метры, метр квадратный | 0.03 | Square metre | square meter
Подушка | | 0.025 | Pillow | cushion
Салфетка | | 0.022 | Napkin | serviette
Клетка в тетради | клетка, клеточка, тетрадь в клетку | 0.022 | Square on squared paper | grid square
Квадратное уравнение | | 0.018 | Quadratic equation |
Комната | | 0.018 | Room |
Фотография | фото, полароид, снимок | 0.013 | Photo | polaroid, photograph
Квадратный корень | корень | 0.013 | Square root |
Платок | носовой платок | 0.013 | Handkerchief | headscarf
Чёрный квадрат | квадрат малевича | 0.013 | Black Square | malevich's black square
Кубик Рубика | кубик | 0.01 | Rubik's Cube | rubiks cube, cube
Квадратные скобки | скобки | 0.009 | Square brackets | brackets
Площадь | городская площадь, красная площадь | 0.009 | Town square | plaza, square
Картина | | 0.009 | Painting | picture
Шоколадка | плитка шоколада, риттер спорт, ritter sport | 0.009 | Chocolate bar |
Тост | хлеб для тостов | 0.007 | Toast | sandwich bread
Рамка | фоторамка | 0.007 | Frame | picture frame
Ковёр | ковер, коврик | 0.007 | Rug | carpet, mat
Стикер | стикеры, листок для заметок | 0.007 | Sticky note | post-it, sticker
Табуретка | табурет | 0.005 | Stool |
Скатерть | | 0.005 | Tablecloth |
Тумбочка | | 0.0045 | Bedside table | nightstand
Вафля | вафли | 0.0045 | Waffle | wafer
Кнопка | | 0.0045 | Button |
Пиксель | | 0.0045 | Pixel |
Дом | | 0.0045 | House |
Крекер | | 0.0035 | Cracker |
Клавиша | | 0.0035 | Key | keyboard key
QR-код | qr код, кьюар код | 0.0035 | QR code |
Почтовая марка | марка | 0.0035 | Postage stamp | stamp
Часы | | 0.0035 | Clock | watch
Квартал | | 0.0025 | City block | block
Квадратный подбородок | квадратная челюсть | 0.0025 | Square jaw | square chin
Квадратные глаза | | 0.0025 | Square eyes |
Рафинад | сахар рафинад, кусочек сахара | 0.0025 | Sugar cube | sugar lump
Плед | одеяло | 0.002 | Blanket | throw
Равиоли | | 0.002 | Ravioli |
Дискета | | 0.002 | Floppy disk | floppy
Конверт пластинки | обложка альбома, конверт от пластинки | 0.002 | Record sleeve | album cover
Боксёрский ринг | ринг, боксерский ринг | 0.002 | Boxing ring | ring
Грядка | | 0.002 | Garden bed | vegetable bed
Квадрат в тетрисе | тетрис | 0.002 | Tetris square | o tetromino
Бумага для оригами | оригами | 0.0015 | Origami paper |
Брусчатка | | 0.0015 | Paving stone | cobblestone
Пост в инстаграме | инстаграм | 0.0015 | Instagram post | instagram
Квадратный трёхчлен | квадратный трехчлен | 0.001 | Quadratic trinomial | quadratic polynomial
Квадратный арбуз | кубический арбуз | 0.0008 | Square watermelon | cube watermelon
"""

# ---------------- common ----------------
C1 = """
Холодильник | | 0.25 | Fridge | refrigerator
Плита | газовая плита, электроплита | 0.15 | Cooker | stove, hob
Стол | кухонный стол | 0.07 | Table | kitchen table
Раковина | мойка | 0.055 | Sink |
Микроволновка | микроволновая печь, микроволновка печь | 0.045 | Microwave |
Чайник | | 0.045 | Kettle |
Посуда | | 0.03 | Dishes | crockery
Сковородка | сковорода | 0.025 | Frying pan | pan
Кастрюля | | 0.025 | Saucepan | pot
Нож | ножи | 0.02 | Knife |
Шкаф | шкафчик, кухонный гарнитур | 0.02 | Cupboard | cabinet
Тарелка | | 0.02 | Plate |
Духовка | | 0.018 | Oven |
Стул | | 0.015 | Chair |
Кружка | чашка | 0.015 | Mug | cup
Ложка | | 0.01 | Spoon |
Вилка | | 0.01 | Fork |
Посудомойка | посудомоечная машина | 0.01 | Dishwasher |
Мусорное ведро | ведро, мусорка | 0.008 | Bin | rubbish bin, trash can
Еда | продукты | 0.008 | Food | groceries
Вытяжка | | 0.006 | Extractor hood | cooker hood
Кофемашина | кофеварка | 0.006 | Coffee machine | coffee maker
Хлебница | | 0.005 | Bread bin |
Разделочная доска | доска | 0.005 | Chopping board | cutting board
Блендер | | 0.005 | Blender |
Тостер | | 0.005 | Toaster |
Мультиварка | | 0.005 | Slow cooker | multicooker
Табуретка | табурет | 0.004 | Stool |
Полотенце | | 0.004 | Tea towel | towel
Губка | | 0.004 | Sponge |
Окно | | 0.004 | Window |
Половник | | 0.003 | Ladle |
Тёрка | терка | 0.003 | Grater |
Миксер | | 0.003 | Mixer |
Соль | | 0.003 | Salt |
Специи | | 0.003 | Spices |
Хлеб | | 0.003 | Bread |
Скатерть | | 0.003 | Tablecloth |
Фартук | | 0.003 | Apron |
Магниты на холодильнике | магнит, магниты | 0.003 | Fridge magnets | magnet
Часы | | 0.002 | Clock |
Прихватка | | 0.002 | Oven glove | pot holder
Сахарница | | 0.002 | Sugar bowl |
Кот | кошка | 0.002 | Cat |
Мама | | 0.002 | Mum | mom
Тараканы | таракан | 0.002 | Cockroaches | cockroach
"""

C2 = """
Рок | рок музыка | 0.28 | Rock |
Поп | попса, поп музыка | 0.17 | Pop |
Джаз | | 0.09 | Jazz |
Хип-хоп | рэп, реп | 0.08 | Hip hop | rap
Классическая музыка | классика | 0.055 | Classical music | classical
Блюз | | 0.03 | Blues |
Метал | металл, хэви метал, хеви метал | 0.025 | Metal | heavy metal
Шансон | блатняк | 0.025 | Chanson | russian chanson
Электронная музыка | электроника | 0.018 | Electronic music | electronic, edm
Рок-н-ролл | рокнролл | 0.008 | Rock and roll | rock n roll
Панк | панк рок | 0.012 | Punk | punk rock
Регги | | 0.012 | Reggae |
Кантри | | 0.01 | Country |
Техно | | 0.01 | Techno |
Диско | | 0.01 | Disco |
Фолк | народная музыка | 0.01 | Folk | folk music
Опера | | 0.008 | Opera |
R&B | ритм н блюз, рнб, ар эн би | 0.007 | R&B | rhythm and blues, rnb
Соул | | 0.005 | Soul |
Фанк | | 0.005 | Funk |
Хаус | | 0.005 | House |
Романс | | 0.005 | Romance | russian romance
Эстрада | | 0.005 | Estrada | variety
Кей-поп | k pop | 0.005 | K-pop |
Транс | | 0.004 | Trance |
Инди | инди рок | 0.004 | Indie | indie rock
Авторская песня | бардовская песня, бардовская | 0.004 | Bard song | singer-songwriter
Гранж | | 0.003 | Grunge |
Альтернатива | альтернативный рок | 0.003 | Alternative | alternative rock
Фонк | | 0.003 | Phonk |
Дабстеп | | 0.003 | Dubstep |
Драм-н-бейс | драмнбейс | 0.002 | Drum and bass | dnb
Эмбиент | | 0.002 | Ambient |
Госпел | | 0.002 | Gospel |
Ска | | 0.002 | Ska |
Трэп | треп | 0.002 | Trap |
Сальса | латино | 0.002 | Salsa | latin
Фламенко | | 0.002 | Flamenco |
Танго | | 0.002 | Tango |
Босса-нова | | 0.002 | Bossa nova |
Вальс | | 0.002 | Waltz |
Марш | | 0.002 | March |
Симфоническая музыка | симфония | 0.002 | Symphonic music | symphony
Lo-fi | лоу фай | 0.0015 | Lo-fi |
Свинг | | 0.0015 | Swing |
Кантри-рок | | 0.001 | Country rock |
Колыбельная | | 0.001 | Lullaby |
"""

C3 = """
Здоровье | чтобы все были здоровы | 0.25 | Health | good health
Любовь | вторая половинка, отношения | 0.12 | Love | relationship
Счастье | | 0.1 | Happiness |
Деньги | богатство, разбогатеть | 0.09 | Money | wealth, getting rich
Мир | мир во всём мире, мир во всем мире | 0.06 | Peace | world peace
Работа | новая работа, хорошая работа | 0.04 | A new job | job, work
Путешествие | путешествия | 0.035 | Travel | a trip
Квартира | своя квартира | 0.03 | A flat | apartment
Машина | автомобиль | 0.025 | A car | car
Свадьба | выйти замуж, жениться | 0.025 | Wedding | getting married
Ребёнок | ребенок, дети, беременность | 0.025 | A baby | children, kids
Похудеть | похудение | 0.025 | Losing weight | lose weight
Успех | | 0.02 | Success |
Удача | | 0.02 | Luck | good luck
Семья | | 0.015 | Family |
Повышение | повышение зарплаты | 0.012 | A promotion | pay rise, raise
Дом | свой дом | 0.012 | A house | home
Мечта | исполнение мечты | 0.01 | A dream come true | dream
Чтобы близкие были рядом | близкие | 0.01 | Loved ones nearby | loved ones
Благополучие | | 0.008 | Well-being | prosperity
Переезд | | 0.008 | Moving | moving house
Отпуск | | 0.008 | A holiday | vacation
Сдать экзамены | экзамены, поступить | 0.008 | Passing exams | exams
Собака | питомец, котёнок, щенок | 0.006 | A dog | pet, puppy, kitten
Телефон | айфон | 0.006 | A phone | iphone
Стабильность | | 0.005 | Stability |
Спокойствие | | 0.005 | Peace of mind | calm
Друзья | новые друзья | 0.004 | Friends | new friends
Бросить курить | | 0.004 | Quitting smoking |
Выучить язык | английский | 0.004 | Learning a language | learning english
Ремонт | | 0.004 | Home renovation | renovation
Вдохновение | | 0.003 | Inspiration |
Подарок | подарки | 0.003 | A present | presents, gift
"""

C4 = """
Сказка о рыбаке и рыбке | о рыбаке и рыбке, рыбак и рыбка, золотая рыбка, сказка о золотой рыбке | 0.32 | The Tale of the Fisherman and the Fish | the fisherman and the fish, the golden fish, goldfish
Сказка о царе Салтане | о царе салтане, царь салтан, салтан | 0.27 | The Tale of Tsar Saltan | tsar saltan
Сказка о мёртвой царевне и о семи богатырях | о мертвой царевне, мертвая царевна, сказка о мертвой царевне, сказка о мертвой царевне и о семи богатырях, семь богатырей | 0.15 | The Tale of the Dead Princess and the Seven Knights | the dead princess, seven knights, the seven bogatyrs
Сказка о золотом петушке | о золотом петушке, золотой петушок | 0.09 | The Tale of the Golden Cockerel | the golden cockerel
Сказка о попе и о работнике его Балде | о попе и работнике его балде, сказка о попе и работнике его балде, балда, поп и балда | 0.06 | The Tale of the Priest and of His Workman Balda | balda, the priest and his workman
Руслан и Людмила | у лукоморья дуб зелёный, у лукоморья дуб зеленый, лукоморье | 0.025 | Ruslan and Ludmila | ruslan and lyudmila
Сказка о медведихе | о медведихе, медведиха | 0.003 | The Tale of the She-Bear | the she-bear
Жених | | 0.002 | The Bridegroom |
Царь Никита и сорок его дочерей | царь никита | 0.001 | Tsar Nikita and His Forty Daughters | tsar nikita
"""

C5 = """
Роза | розы | 0.28 | Rose |
Ромашка | | 0.11 | Daisy | chamomile
Тюльпан | | 0.1 | Tulip |
Пион | | 0.04 | Peony |
Хризантема | | 0.03 | Chrysanthemum |
Лилия | | 0.03 | Lily |
Орхидея | | 0.03 | Orchid |
Гвоздика | | 0.025 | Carnation |
Подсолнух | подсолнечник | 0.025 | Sunflower |
Ландыш | | 0.025 | Lily of the valley |
Василёк | василек | 0.02 | Cornflower |
Колокольчик | | 0.02 | Bellflower | bluebell
Одуванчик | | 0.02 | Dandelion |
Фиалка | | 0.015 | Violet |
Мак | | 0.015 | Poppy |
Нарцисс | | 0.015 | Daffodil | narcissus
Сирень | | 0.012 | Lilac |
Гладиолус | | 0.01 | Gladiolus |
Астра | | 0.01 | Aster |
Гербера | | 0.01 | Gerbera |
Незабудка | | 0.01 | Forget-me-not |
Подснежник | | 0.008 | Snowdrop |
Георгин | | 0.007 | Dahlia |
Ирис | | 0.007 | Iris |
Мимоза | | 0.007 | Mimosa |
Лотос | | 0.005 | Lotus |
Лаванда | | 0.005 | Lavender |
Гиацинт | | 0.005 | Hyacinth |
Анютины глазки | виола | 0.005 | Pansy | viola
Магнолия | | 0.004 | Magnolia |
Петуния | | 0.004 | Petunia |
Гортензия | | 0.004 | Hydrangea |
Герань | пеларгония | 0.004 | Geranium | pelargonium
Жасмин | | 0.004 | Jasmine |
Бархатцы | | 0.003 | Marigold | tagetes
Календула | ноготки | 0.003 | Calendula | pot marigold
Эдельвейс | | 0.003 | Edelweiss |
Крокус | шафран посевной | 0.003 | Crocus |
Азалия | | 0.003 | Azalea |
Бегония | | 0.003 | Begonia |
Лютик | | 0.003 | Buttercup |
Кувшинка | лилия водяная | 0.003 | Water lily |
Маргаритка | | 0.003 | Common daisy | bellis
Камелия | | 0.002 | Camellia |
Клевер | | 0.002 | Clover |
Флокс | | 0.002 | Phlox |
Львиный зев | | 0.002 | Snapdragon |
Цикорий | | 0.001 | Chicory |
Космея | | 0.001 | Cosmos |
Душистый горошек | | 0.001 | Sweet pea |
"""

C6 = """
Капуста | с капустой | 0.25 | Cabbage |
Картошка | картофель, с картошкой, пюре | 0.2 | Potato | potatoes, mashed potato
Мясо | фарш, с мясом | 0.12 | Meat | mince
Яблоки | яблоко, с яблоками | 0.1 | Apple | apples
Яйцо с луком | лук и яйцо, лук с яйцом, яйцо, лук, зелёный лук, зеленый лук | 0.04 | Egg and spring onion | egg and onion, egg, onion
Повидло | варенье, джем | 0.04 | Jam | fruit jam
Рис с яйцом | рис | 0.03 | Rice and egg | rice
Творог | | 0.03 | Curd cheese | cottage cheese, tvorog
Вишня | | 0.03 | Cherry | cherries
Ливер | печёнка, печенка, требуха | 0.025 | Liver | offal
Грибы | | 0.02 | Mushrooms |
Курица | | 0.006 | Chicken |
Мак | | 0.008 | Poppy seeds | poppy seed
Ягоды | | 0.008 | Berries |
Курага | | 0.006 | Dried apricots |
Рыба | | 0.006 | Fish |
Изюм | | 0.005 | Raisins |
Черника | | 0.005 | Blueberries | bilberries
Сыр | | 0.005 | Cheese |
Сосиска | сосиски, колбаса | 0.004 | Sausage | hot dog
Сгущёнка | сгущенка, сгущенное молоко | 0.004 | Condensed milk |
Брусника | | 0.003 | Lingonberries |
Клубника | | 0.003 | Strawberries |
Абрикос | абрикосы | 0.003 | Apricot | apricots
Щавель | | 0.003 | Sorrel |
Тыква | | 0.002 | Pumpkin |
Горох | гороховое пюре | 0.002 | Peas | pea
Слива | сливы | 0.002 | Plum | plums
Груша | | 0.002 | Pear |
Шоколад | | 0.002 | Chocolate |
Морковь | морковка | 0.002 | Carrot |
Гречка | | 0.002 | Buckwheat |
Шпинат | | 0.001 | Spinach |
Орехи | | 0.001 | Nuts |
Банан | | 0.001 | Banana |
"""

C7 = """
Мяч | | 0.22 | Ball |
Солнце | | 0.12 | Sun |
Колесо | | 0.09 | Wheel |
Земля | планета, земной шар | 0.05 | Earth | planet, the earth
Луна | | 0.05 | Moon |
Тарелка | | 0.035 | Plate |
Часы | циферблат | 0.03 | Clock | clock face
Монета | | 0.03 | Coin |
Арбуз | | 0.02 | Watermelon |
Апельсин | | 0.02 | Orange |
Яблоко | | 0.02 | Apple |
Глобус | | 0.02 | Globe |
Пицца | | 0.02 | Pizza |
Воздушный шар | шарик, шар | 0.02 | Balloon |
Кольцо | | 0.02 | Ring |
Блин | блины | 0.02 | Pancake |
Торт | | 0.015 | Cake |
Пуговица | | 0.015 | Button |
Колобок | | 0.01 | Kolobok |
Стол | круглый стол | 0.01 | Round table | table
Глаз | глаза, зрачок | 0.008 | Eye | pupil
Мандарин | | 0.008 | Tangerine | mandarin
Руль | | 0.008 | Steering wheel |
Ёлочная игрушка | елочный шар, елочная игрушка | 0.008 | Christmas bauble | bauble
Пончик | | 0.006 | Doughnut | donut
Бублик | баранка | 0.005 | Bagel | bublik
Диск | cd, компакт диск | 0.005 | CD | disc
Обруч | | 0.005 | Hoop | hula hoop
Ноль | цифра ноль | 0.004 | Zero | number zero
Буква О | | 0.004 | Letter O |
Иллюминатор | | 0.004 | Porthole |
Голова | | 0.004 | Head |
Лицо | | 0.003 | Face |
Живот | | 0.003 | Belly | tummy
Сыр | | 0.003 | Cheese wheel | cheese
Кнопка | | 0.003 | Button (push) | push button
Крышка | | 0.003 | Lid |
Таблетка | | 0.003 | Pill | tablet
Шайба | | 0.003 | Puck |
Горошина | горох | 0.003 | Pea |
Бусина | бусы | 0.003 | Bead | beads
Круглая дата | юбилей | 0.003 | Round-number anniversary | milestone birthday
Жемчужина | жемчуг | 0.002 | Pearl |
Люк | | 0.002 | Manhole cover | manhole
Круглые сутки | | 0.002 | Round the clock |
Круглый отличник | | 0.002 | Straight-A student |
Круглая сумма | | 0.002 | Round sum | tidy sum
Круглый год | | 0.001 | All year round |
Круглый сирота | | 0.001 | Full orphan |
"""

SPICE_WHY = {"соль": "это минерал, а не пряность", "сахар": "это не пряность", "уксус": "это приправа-жидкость, а не пряность",
             "кетчуп": "это соус", "майонез": "это соус", "соевый соус": "это соус",
             "глутамат натрия": "это усилитель вкуса, а не пряность"}
EN_SPICE_WHY = {"salt": "it is a mineral, not a spice", "sugar": "it is not a spice", "vinegar": "it is a liquid condiment, not a spice",
                "ketchup": "it is a sauce", "mayonnaise": "it is a sauce", "soy sauce": "it is a sauce",
                "msg": "it is a flavour enhancer, not a spice", "monosodium glutamate": "it is a flavour enhancer, not a spice"}
SEA_WHY = {"тихий океан": "это океан", "атлантический океан": "это океан", "индийский океан": "это океан",
           "северный ледовитый океан": "это океан", "южный океан": "это океан",
           "байкал": "это озеро, морем его зовут только в песне", "ладожское озеро": "это озеро",
           "онежское озеро": "это озеро", "мексиканский залив": "это залив", "персидский залив": "это залив",
           "бискайский залив": "это залив", "финский залив": "это залив", "ла манш": "это пролив",
           "босфор": "это пролив", "гибралтар": "это пролив"}
EN_SEA_WHY = {"pacific ocean": "it is an ocean", "atlantic ocean": "it is an ocean", "indian ocean": "it is an ocean",
              "arctic ocean": "it is an ocean", "southern ocean": "it is an ocean", "lake baikal": "it is a lake",
              "lake ladoga": "it is a lake", "gulf of mexico": "it is a gulf", "persian gulf": "it is a gulf",
              "bay of biscay": "it is a bay", "gulf of finland": "it is a gulf", "english channel": "it is a strait",
              "bosphorus": "it is a strait", "strait of gibraltar": "it is a strait"}
PAL_WHY = {"ананас": "наоборот выходит «саньана»", "мама": "наоборот выходит «амам»", "папа": "наоборот выходит «апап»",
           "каяк": "по-русски наоборот выходит «кяак»; английское kayak засчитывается", "кабан": "наоборот выходит «набак»",
           "палиндром": "само слово не палиндром",
           "а роза упала на лапу азора": "это фраза, а нужно одно слово",
           "я иду с мечем судия": "это фраза, а нужно одно слово",
           "искать такси": "это фраза, а нужно одно слово"}
EN_PAL_WHY = {"palindrome": "the word itself is not a palindrome", "banana": "backwards it is ananab",
              "a man a plan a canal panama": "it is a phrase, one word is needed",
              "was it a car or a cat i saw": "it is a phrase, one word is needed",
              "never odd or even": "it is a phrase, one word is needed"}
DISNEY_WHY = {"король лев": "это название мультфильма; назовите героя, например Симбу",
              "холодное сердце": "это название мультфильма; назовите героя, например Эльзу",
              "тачки": "это название мультфильма; назовите героя, например Молнию Маккуина",
              "история игрушек": "это название мультфильма; назовите героя, например Вуди",
              "головоломка": "это название мультфильма; назовите героя, например Радость",
              "вверх": "это название мультфильма; назовите героя, например Карла",
              "корпорация монстров": "это название мультфильма; назовите героя, например Майка",
              "зверополис": "это название мультфильма; назовите героя, например Джуди Хопс",
              "шрек": "это DreamWorks", "кунг фу панда": "это DreamWorks", "миньоны": "это Illumination",
              "том и джерри": "это MGM и Warner Bros.", "багз банни": "это Warner Bros.",
              "губка боб": "это Nickelodeon", "чебурашка": "это «Союзмультфильм»"}
EN_DISNEY_WHY = {"the lion king": "it is a film title; name a character, e.g. Simba",
                 "frozen": "it is a film title; name a character, e.g. Elsa",
                 "cars": "it is a film title; name a character, e.g. Lightning McQueen",
                 "toy story": "it is a film title; name a character, e.g. Woody",
                 "inside out": "it is a film title; name a character, e.g. Joy",
                 "up": "it is a film title; name a character, e.g. Carl",
                 "monsters inc": "it is a film title; name a character, e.g. Mike",
                 "zootopia": "it is a film title; name a character, e.g. Judy Hopps",
                 "shrek": "it is DreamWorks", "kung fu panda": "it is DreamWorks", "minions": "it is Illumination",
                 "tom and jerry": "it is MGM and Warner Bros.", "bugs bunny": "it is Warner Bros.",
                 "spongebob": "it is Nickelodeon", "cheburashka": "it is Soyuzmultfilm"}
UNIT_WHY = {"длина": "это величина, а не единица", "масса": "это величина, а не единица", "вес": "это величина, а не единица",
            "время": "это величина, а не единица", "скорость": "это величина, а не единица",
            "температура": "это величина, а не единица", "объем": "это величина, а не единица",
            "рубль": "это денежная единица", "доллар": "это денежная единица", "евро": "это денежная единица",
            "линейка": "это прибор", "весы": "это прибор", "термометр": "это прибор", "рулетка": "это прибор"}
EN_UNIT_WHY = {"length": "it is a quantity, not a unit", "mass": "it is a quantity, not a unit", "weight": "it is a quantity, not a unit",
               "time": "it is a quantity, not a unit", "speed": "it is a quantity, not a unit",
               "temperature": "it is a quantity, not a unit", "volume": "it is a quantity, not a unit",
               "rouble": "it is a currency", "dollar": "it is a currency", "euro": "it is a currency",
               "ruler": "it is an instrument", "scales": "it is an instrument", "thermometer": "it is an instrument",
               "tape measure": "it is an instrument"}
UA_WHY = "по международному праву это территория Украины"
EN_UA_WHY = "under international law it is Ukrainian territory"
REGION_WHY = {"крым": UA_WHY, "республика крым": UA_WHY, "севастополь": UA_WHY, "днр": UA_WHY, "донецкая область": UA_WHY,
              "лнр": UA_WHY, "луганская область": UA_WHY, "запорожская область": UA_WHY, "херсонская область": UA_WHY,
              "коми пермяцкий автономный округ": "упразднён в 2005 году, теперь часть Пермского края",
              "таймырский автономный округ": "упразднён в 2007 году, теперь часть Красноярского края",
              "эвенкийский автономный округ": "упразднён в 2007 году, теперь часть Красноярского края",
              "корякский автономный округ": "упразднён в 2007 году, теперь часть Камчатского края",
              "агинский бурятский автономный округ": "упразднён в 2008 году, теперь часть Забайкальского края",
              "усть ордынский бурятский автономный округ": "упразднён в 2008 году, теперь часть Иркутской области",
              "сибирь": "это часть страны, а не субъект", "урал": "это часть страны, а не субъект",
              "кавказ": "это часть страны, а не субъект", "поволжье": "это часть страны, а не субъект",
              "дальний восток": "это часть страны, а не субъект",
              "абхазия": "не регион России", "южная осетия": "не регион России"}
EN_REGION_WHY = {"crimea": EN_UA_WHY, "sevastopol": EN_UA_WHY, "donetsk oblast": EN_UA_WHY, "luhansk oblast": EN_UA_WHY,
                 "zaporizhzhia oblast": EN_UA_WHY, "kherson oblast": EN_UA_WHY,
                 "siberia": "it is a part of the country, not a federal subject",
                 "the urals": "it is a part of the country, not a federal subject",
                 "caucasus": "it is a part of the country, not a federal subject",
                 "abkhazia": "not a region of Russia"}
SQUARE_WHY = {"квадрат": "это слово из вопроса; назовите то, что бывает квадратным",
              "прямоугольник": "это другая фигура", "дверь": "обычно прямоугольная", "лист а4": "он прямоугольный"}
EN_SQUARE_WHY = {"rectangle": "it is a different shape", "door": "doors are usually rectangular",
                 "a4 sheet": "it is rectangular"}

rare = [
    prompt("d9r1", "Назовите специю или пряность", "Можно пряную траву или смесь", ["специя", "пряность", "приправа"], R1, 0.0005,
           list(SPICE_WHY) + ["приправа", "специи"],
           {"c": "Асафетида", "why": "за резкий луково-чесночный запах в Европе её прозвали «чёртовым навозом», по-немецки Teufelsdreck"},
           hint="Засчитывать специи и пряности, пряные травы (свежие или сушёные: укроп, базилик, розмарин) и смеси специй (карри, хмели-сунели, прованские травы). Соль, сахар, соусы, уксус и усилители вкуса не засчитывать.",
           why=dict(SPICE_WHY, **{"приправа": "уточните, какая именно", "специи": "уточните, какая именно"}),
           en={"text": "Name a spice", "note": "A herb or a blend counts",
               "hint": "Count spices, culinary herbs (fresh or dried: dill, basil, rosemary) and spice blends (curry powder, khmeli suneli, herbes de Provence). Salt, sugar, sauces, vinegar and flavour enhancers do not count.",
               "strip": "spice, the, a", "reject": ", ".join(list(EN_SPICE_WHY) + ["seasoning"]),
               "why": dict(EN_SPICE_WHY, seasoning="which one?"),
               "golden": "Europeans nicknamed it \"devil's dung\" (German Teufelsdreck) for its strong garlicky smell"}),
    prompt("d9r2", "Назовите море", "Любое море Земли (или Луны)", ["море", "моря"], R2, 0.0005,
           list(SEA_WHY),
           {"c": "Море Уэдделла", "why": "в 2022 году на его дне, на глубине 3008 метров, нашли корабль Шеклтона «Эндьюранс», затонувший в 1915 году, и он сохранился почти целым"},
           hint="Засчитывать моря Земли, включая внутренние и солёные озёра, которые традиционно зовут морями (Каспийское, Мёртвое, Аральское, Галилейское), а также моря на Луне (Море Спокойствия). Океаны, заливы, проливы и озёра, которые морями не называют (Байкал, Ладожское), не засчитывать.",
           why=SEA_WHY,
           en={"text": "Name a sea", "note": "Any sea on Earth (or the Moon)",
               "hint": "Count seas of the Earth, including inland and salt lakes traditionally called seas (Caspian, Dead, Aral, Galilee), and seas on the Moon (Sea of Tranquillity). Oceans, gulfs, straits and lakes not called seas (Baikal, Ladoga) do not count.",
               "strip": "sea, the", "reject": ", ".join(EN_SEA_WHY), "why": EN_SEA_WHY,
               "golden": "in 2022 Shackleton's ship Endurance, lost in 1915, was found on its floor 3,008 metres down, still almost intact"}),
    prompt("d9r3", "Назовите слово-палиндром (читается одинаково в обе стороны)", "Любого языка, одно слово", ["слово", "палиндром"], R3, 0.0005,
           list(PAL_WHY),
           {"c": "Сайппуакивикауппиас", "why": "по-фински «торговец мыльным камнем»: 19 букв, по Книге рекордов Гиннесса самое длинное слово-палиндром в обиходе"},
           hint="Засчитывать слова любого языка, которые читаются одинаково слева направо и справа налево (шалаш, казак, level), включая имена (Анна) и междометия (ага). Ё считается как е. Фразы-палиндромы («А роза упала на лапу Азора») не засчитывать: нужно одно слово. Слова, которые наоборот читаются иначе (ананас, мама), не засчитывать.",
           why=PAL_WHY,
           en={"text": "Name a palindrome word (reads the same both ways)", "note": "Any language, one word",
               "hint": "Count words of any language that read the same left to right and right to left (level, kayak, Russian shalash), including names (Anna, Hannah) and interjections (wow). Palindrome phrases (\"A man, a plan, a canal: Panama\") do not count: one word is needed. Words that read differently backwards (banana) do not count.",
               "strip": "word, the, a", "reject": ", ".join(EN_PAL_WHY), "why": EN_PAL_WHY,
               "golden": "Finnish for \"soapstone vendor\": 19 letters, the longest palindrome word in everyday use according to Guinness World Records"}),
    prompt("d9r4", "Назовите героя или героиню мультфильма Disney или Pixar", "Можно второстепенных и злодеев",
           ["герой", "героиня", "персонаж"], R4, 0.0005,
           list(DISNEY_WHY),
           {"c": "Кролик Освальд", "why": "Уолт Дисней придумал его в 1927 году, но права остались у Universal; в 2006 году Disney выменяла Освальда обратно на спортивного комментатора Эла Майклза"},
           hint="Засчитывать персонажей полнометражных и короткометражных мультфильмов и мультсериалов студий Disney и Pixar («Утиные истории», «Чип и Дейл спешат на помощь»), в том числе второстепенных и злодеев. Названия мультфильмов, в которых нет имени героя («Король Лев», «Тачки»), и персонажей других студий (Шрек, Том и Джерри, Губка Боб) не засчитывать.",
           why=DISNEY_WHY,
           en={"text": "Name a character from a Disney or Pixar cartoon", "note": "Side characters and villains count",
               "hint": "Count characters of Disney and Pixar feature films, shorts and animated series (DuckTales, Chip 'n Dale: Rescue Rangers), including side characters and villains. Film titles without a character's name (The Lion King, Cars) and characters from other studios (Shrek, Tom and Jerry, SpongeBob) do not count.",
               "strip": "character, the", "reject": ", ".join(EN_DISNEY_WHY), "why": EN_DISNEY_WHY,
               "golden": "Walt Disney created him in 1927, but Universal kept the rights; in 2006 Disney traded sportscaster Al Michaels to get him back"}),
    prompt("d9r5", "Назовите единицу измерения", "Любой величины и эпохи", ["единица", "единица измерения"], R5, 0.0005,
           list(UNIT_WHY),
           {"c": "Смут", "why": "единица длины, равная росту студента MIT Оливера Смута: в 1958 году им измерили мост через реку Чарльз, вышло 364,4 смута, а позже сам Смут стал президентом ISO"},
           hint="Засчитывать единицы любых величин и систем: СИ и внесистемные, старинные русские (аршин, пуд), английские (фут, фунт), единицы времени и информации (час, байт), шуточные («попугаи» из «38 попугаев», смут). Единицы с приставками (гигабайт, киловатт) засчитывать. Величины (длина, масса, скорость), денежные единицы и приборы не засчитывать.",
           why=UNIT_WHY,
           en={"text": "Name a unit of measurement", "note": "Any quantity, any era",
               "hint": "Count units of any quantity and system: SI and non-SI, old Russian (arshin, pood), imperial (foot, pound), time and information units (hour, byte), joke units (smoot, the \"parrots\" of the cartoon 38 Parrots). Prefixed units (gigabyte, kilowatt) count. Quantities (length, mass, speed), currencies and instruments do not count.",
               "strip": "unit, the, a", "reject": ", ".join(EN_UNIT_WHY), "why": EN_UNIT_WHY,
               "golden": "a unit of length equal to the height of MIT student Oliver Smoot: in 1958 the Harvard Bridge measured 364.4 smoots, and Smoot later became president of ISO"}),
    prompt("d9r6", "Назовите регион России (республику, край, область, автономный округ)", "Субъект федерации",
           ["область", "край", "республика", "автономный округ", "автономная область", "ао", "регион"], R6, 0.0005,
           list(REGION_WHY),
           {"c": "Тыва", "why": "в её столице Кызыле стоит обелиск «Центр Азии»"},
           hint="Засчитывать 83 субъекта Российской Федерации в международно признанных границах: республики, края, области, автономные округа, Еврейскую автономную область, а также города федерального значения Москву и Санкт-Петербург. Старые названия того же региона (Пермская, Читинская, Камчатская область) засчитывать. Упразднённые автономные округа (Коми-Пермяцкий, Таймырский), части страны (Сибирь, Урал), Крым, Севастополь и занятые Россией области Украины не засчитывать.",
           why=REGION_WHY,
           en={"text": "Name a region of Russia (republic, krai, oblast, autonomous okrug)", "note": "A federal subject",
               "hint": "Count the 83 federal subjects of Russia within internationally recognised borders: republics, krais, oblasts, autonomous okrugs, the Jewish Autonomous Oblast and the federal cities Moscow and Saint Petersburg. Former names of the same region (Perm Oblast, Chita Oblast) count. Abolished okrugs (Komi-Permyak, Taymyr), parts of the country (Siberia, the Urals), Crimea, Sevastopol and occupied regions of Ukraine do not count.",
               "strip": "oblast, krai, republic, autonomous okrug, region, the", "reject": ", ".join(EN_REGION_WHY),
               "why": EN_REGION_WHY, "golden": "its capital Kyzyl has an obelisk marking the \"Centre of Asia\""}),
    prompt("d9r7", "Назовите то, что бывает квадратным", "", [], R7, 0.0005,
           list(SQUARE_WHY),
           {"c": "Квадратный арбуз", "why": "в Японии арбузы выращивают в коробах, чтобы они стали квадратными; их снимают недозрелыми, есть их нельзя, и стоят они до 200 долларов"},
           hint="Засчитывать то, что бывает квадратным: предметы (окно, плитка, подушка), объёмные вещи, которые в быту зовут квадратными (коробка, кубик Рубика), и выражения со словом «квадратный» (квадратный метр, квадратное уравнение, квадратные глаза). Само слово «квадрат» и обычно прямоугольные вещи (дверь, лист А4) не засчитывать.",
           why=SQUARE_WHY,
           en={"text": "Name something that can be square",
               "hint": "Count things that can be square: objects (window, tile, cushion), solid things people call square (box, Rubik's Cube) and phrases with \"square\" (square metre, square root, square eyes). Things that are usually rectangular (door, A4 sheet) do not count.",
               "strip": "the, a", "reject": ", ".join(EN_SQUARE_WHY), "why": EN_SQUARE_WHY,
               "golden": "Japanese farmers grow them in boxes; they are picked unripe, so they are inedible, and cost up to $200"}),
]

PUSHKIN_WHY = {"конек горбунок": "это сказка Петра Ершова", "сказка о царе берендее": "это сказка Жуковского",
               "спящая царевна": "это сказка Жуковского", "аленький цветочек": "это сказка Аксакова",
               "евгений онегин": "это роман в стихах", "капитанская дочка": "это повесть", "медный всадник": "это поэма",
               "морозко": "это народная сказка", "кот в сапогах": "это сказка Перро"}
EN_PUSHKIN_WHY = {"the little humpbacked horse": "it is by Pyotr Yershov", "the sleeping princess": "it is by Zhukovsky",
                  "the scarlet flower": "it is by Aksakov", "eugene onegin": "it is a novel in verse",
                  "the captain's daughter": "it is a novella", "the bronze horseman": "it is a narrative poem",
                  "puss in boots": "it is by Perrault"}

common = [
    prompt("d9c1", "Назовите то, что есть на кухне", "", [], C1, 0.002, ["кухня"],
           en={"text": "Name something you find in a kitchen", "reject": "kitchen"}),
    prompt("d9c2", "Назовите музыкальный жанр", "", ["жанр", "музыка"], C2, 0.002, ["песня", "гитара"],
           why={"песня": "это не жанр", "гитара": "это инструмент"},
           en={"text": "Name a music genre", "strip": "genre, music, the", "reject": "song, guitar",
               "why": {"song": "it is not a genre", "guitar": "it is an instrument"}}),
    prompt("d9c3", "Назовите то, что загадывают на Новый год", "", [], C3, 0.002, ["желание"],
           why={"желание": "уточните, какое именно"},
           en={"text": "Name something people wish for at New Year", "reject": "a wish, wish",
               "why": {"a wish": "which one?", "wish": "which one?"}}),
    prompt("d9c4", "Назовите сказку Пушкина", "", ["сказка"], C4, 0.002, list(PUSHKIN_WHY),
           hint="Засчитывать сказки Пушкина в стихах, включая поэму-сказку «Руслан и Людмила» (пролог «У Лукоморья дуб зелёный» засчитывать как её), неоконченную «Сказку о медведихе», «Жениха» и «Царя Никиту». «Конёк-Горбунок» (Ершов), сказки Жуковского и Аксакова не засчитывать.",
           why=PUSHKIN_WHY,
           en={"text": "Name a fairy tale by Pushkin", "strip": "tale, fairy tale, the",
               "hint": "Count Pushkin's verse tales, including the fairy-tale poem Ruslan and Ludmila (its prologue \"By the curved seashore\" counts as it), the unfinished Tale of the She-Bear, The Bridegroom and Tsar Nikita. The Little Humpbacked Horse (Yershov) and tales by Zhukovsky and Aksakov do not count.",
               "reject": ", ".join(EN_PUSHKIN_WHY), "why": EN_PUSHKIN_WHY}),
    prompt("d9c5", "Назовите цветок", "", ["цветок", "цветы"], C5, 0.002, ["букет"],
           why={"букет": "уточните, какой цветок"},
           en={"text": "Name a flower", "strip": "flower, the", "reject": "bouquet", "why": {"bouquet": "which flower?"}}),
    prompt("d9c6", "Назовите начинку для пирожков", "", ["начинка", "с"], C6, 0.002, ["тесто"],
           why={"тесто": "это не начинка"},
           en={"text": "Name a filling for pirozhki (small pies)", "strip": "filling, with, the", "reject": "dough",
               "why": {"dough": "it is not a filling"}}),
    prompt("d9c7", "Назовите то, что бывает круглым", "", [], C7, 0.002, ["круг", "окружность"],
           why={"круг": "это слово из вопроса; назовите то, что бывает круглым", "окружность": "это слово из вопроса; назовите то, что бывает круглым"},
           en={"text": "Name something that can be round", "reject": "circle", "why": {"circle": "name something that is round"}}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 9, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day9.json (written by scripts/gen_day9.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
