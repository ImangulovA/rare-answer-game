"""Generate content/days/day18.json and content/en/day18_en.txt (game day 18, 2027-01-07, Orthodox Christmas).

Usage (from the project folder):
    python scripts/gen_day18.py content/days/day18.json content/en/day18_en.txt
    python scripts/add_en.py content/days/day18.json content/en/day18_en.txt
    python scripts/verify_day.py content/days/day18.json

Prompts: docs/PLAN_DAYS_3_12.md § "Day 12" (no draft; answer lists and golden designed here).
Rules: docs/CATEGORIES.md § 7 (mixed order, 1 ОПЫТ + 2 КУЛЬТУРА in «Самый частый»), DESIGN § 3.6 (common leader <= 40%).
New Year prompts (2): d12c1 «что делают 1 января» (ОПЫТ), d12c7 «что остаётся после праздника» (БЫТ).

Order in the file (plan slot in brackets), no two prompts of one category in a row:
  rare:   d12r1 ЕДА коктейль [R4] | d12r2 МИР полуостров [R1] | d12r3 КУЛЬТУРА сказка Андерсена [R3] |
          d12r4 ТРИВИА небесное тело [R6] | d12r5 СЛОВО тюркизм [R2] | d12r6 СПОРТ хоккеист [R7] |
          d12r7 ТО ЧТО бывает новым [R5]
  common: d12c1 ОПЫТ 1 января [C1] | d12c2 КУЛЬТУРА кинорежиссёр [C2] | d12c3 ЕДА каша [C5] |
          d12c4 ТО ЧТО липкое [C6] | d12c5 КУЛЬТУРА стихотворение наизусть [C3] |
          d12c6 РОССИЯ в каждом российском городе [C7] | d12c7 БЫТ после праздника [C4]

Answer line: Ru | ru aliases | share | En | en aliases. Share may be empty -> block default.
Shares are eyeball estimates (unverified), as on days 0-2: the start screen says robot judges estimate them.
Golden facts were checked against Wikipedia on 2026-12-21 (URL above each rare prompt).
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



# ---------------- d18r1 country bordering China (МИР) ----------------
# Only 14 countries share a land border with China, so the list is short by nature (spec asked 40-70; not possible).
# Golden: en.wikipedia.org/wiki/Bhutan–China_relations § lead (read 2027-01-01): "As of present, Bhutan and China do not
# share an official diplomatic relationship with one another."
R1 = """
Россия | рф | 0.3 | Russia |
Монголия | | 0.17 | Mongolia |
Казахстан | | 0.1 | Kazakhstan |
Вьетнам | | 0.09 | Vietnam |
Индия | | 0.09 | India |
Северная Корея | кндр, корея северная | 0.07 | North Korea | dprk
Мьянма | бирма | 0.02 | Myanmar | burma
Непал | | 0.02 | Nepal |
Киргизия | кыргызстан | 0.015 | Kyrgyzstan | kirgizia, kirghizia
Лаос | | 0.01 | Laos |
Таджикистан | | 0.008 | Tajikistan |
Пакистан | | 0.008 | Pakistan |
Афганистан | | 0.005 | Afghanistan |
Бутан | | 0.0015 | Bhutan |
"""

# ---------------- d18r2 word from French (СЛОВО) ----------------
# Golden: ru.wikipedia.org/wiki/Абажур § lead (read 2027-01-01): "abat-jour буквально «приглушитель света»".
R2 = """
Пальто | палитот | 0.17 | Palto (overcoat) | overcoat, coat
Мерси | | 0.1 | Merci | thanks
Бульвар | | 0.07 | Bulvar (boulevard) | boulevard
Багаж | | 0.05 | Bagazh (luggage) | luggage, baggage
Шофёр | шофер | 0.05 | Shofyor (driver) | chauffeur, driver
Парашют | | 0.04 | Parashyut (parachute) | parachute
Шоссе | | 0.04 | Shosse (highway) | highway
Портфель | | 0.03 | Portfel (briefcase) | briefcase
Жилет | | 0.03 | Zhilet (waistcoat) | waistcoat, vest
Кошмар | | 0.025 | Koshmar (nightmare) | nightmare
Ресторан | | 0.02 | Restoran (restaurant) | restaurant
Режиссёр | режиссер | 0.02 | Rezhissyor (director) | director
Бюро | | 0.015 | Byuro (bureau) | bureau
Дебют | | 0.015 | Debyut (debut) | debut
Пюре | | 0.015 | Pyure (puree) | puree, mash
Суфле | | 0.012 | Sufle (souffle) | souffle
Жалюзи | | 0.012 | Zhalyuzi (blinds) | blinds
Сюжет | | 0.012 | Syuzhet (plot) | plot
Тротуар | | 0.012 | Trotuar (pavement) | pavement, sidewalk
Сервиз | | 0.01 | Serviz (tea set) | tea set, dinner service
Ажиотаж | | 0.01 | Azhiotazh (frenzy) | frenzy
Авантюра | | 0.01 | Avantyura (adventure) | adventure
Антураж | | 0.01 | Anturazh (surroundings) | surroundings, entourage
Бижутерия | | 0.008 | Bizhuteriya (costume jewellery) | costume jewellery
Бульон | | 0.008 | Bulon (broth) | broth, bouillon
Десерт | | 0.008 | Desert (dessert) | dessert
Дуэль | | 0.008 | Duel | duel
Кабинет | | 0.008 | Kabinet (study) | study, office
Маникюр | | 0.008 | Manikyur (manicure) | manicure
Массаж | | 0.008 | Massazh (massage) | massage
Меню | | 0.008 | Menyu (menu) | menu
Мебель | | 0.008 | Mebel (furniture) | furniture
Паркет | | 0.006 | Parket (parquet) | parquet
Пилот | | 0.006 | Pilot | pilot
Плато | | 0.006 | Plato (plateau) | plateau
Пудра | | 0.006 | Pudra (powder) | powder, face powder
Силуэт | | 0.006 | Siluet (silhouette) | silhouette
Фасад | | 0.006 | Fasad (facade) | facade
Шик | | 0.006 | Shik (chic) | chic
Шинель | | 0.005 | Shinel (greatcoat) | greatcoat
Эскадрон | | 0.005 | Eskadron (squadron) | squadron
Ателье | | 0.005 | Atelye (tailor's studio) | atelier, studio
Галантерея | | 0.004 | Galantereya (haberdashery) | haberdashery
Гарнизон | | 0.004 | Garnizon (garrison) | garrison
Жандарм | | 0.004 | Zhandarm (gendarme) | gendarme
Кашне | | 0.004 | Kashne (scarf) | scarf
Кордебалет | | 0.003 | Kordebalet (corps de ballet) | corps de ballet
Купюра | | 0.003 | Kupyura (banknote) | banknote
Кураж | | 0.003 | Kurazh (bravado) | bravado, courage
Вуаль | | 0.003 | Vual (veil) | veil
Абажур | | 0.002 | Abazhur (lampshade) | lampshade
Эстафета | | 0.002 | Estafeta (relay) | relay
Трюмо | | 0.002 | Tryumo (dressing table) | dressing table
Пюпитр | | 0.002 | Pyupitr (music stand) | music stand
Крепдешин | | 0.001 | Krepdeshin (crepe de chine) | crepe de chine
Фуражка | | 0.001 | Furazhka (peaked cap) | peaked cap
Дирижабль | | 0.001 | Dirizhabl (airship) | airship
Рантье | | 0.0005 | Rantye (rentier) | rentier
Антреприза | | 0.0005 | Antrepriza (theatre enterprise) | theatre enterprise
Шевелюра | | 0.0005 | Shevelyura (head of hair) | head of hair
"""

# ---------------- d18r3 Lord of the Rings character (КУЛЬТУРА) ----------------
# Golden: en.wikipedia.org/wiki/Tom_Bombadil § Concept and creation (read 2027-01-01): "Tolkien stated that he invented
# Tom Bombadil in memory of his children's Dutch doll"; § Appearances: poem "published in 1934 in The Oxford Magazine";
# § Adaptations: "Bombadil is omitted from Peter Jackson's interpretation of The Lord of the Rings."
R3 = """
Гэндальф | гендальф, гэндальф серый, гэндальф белый | 0.2 | Gandalf | gandalf the grey, gandalf the white
Фродо | фродо бэггинс, фродо торбинс | 0.17 | Frodo | frodo baggins
Голлум | горлум, смеагорл, смеагол, голум | 0.12 | Gollum | smeagol
Арагорн | бродяга, шаэльтрон | 0.09 | Aragorn | strider
Леголас | | 0.08 | Legolas |
Сэм | сэмвайс, сэмуайз гэмджи, сэм гэмджи | 0.05 | Sam | samwise gamgee, samwise
Гимли | | 0.04 | Gimli |
Саурон | | 0.04 | Sauron |
Бильбо | бильбо бэггинс, бильбо торбинс | 0.04 | Bilbo | bilbo baggins
Боромир | | 0.02 | Boromir |
Мерри | мериадок, меридок | 0.015 | Merry | meriadoc
Пиппин | перегрин, пин, перегрин тук | 0.015 | Pippin | peregrin took
Назгул | назгулы, король чародей, король-чародей ангмара, кольцо призрак | 0.012 | Nazgul | ringwraith, witch-king, witch king
Элронд | | 0.012 | Elrond |
Галадриэль | | 0.012 | Galadriel |
Саруман | | 0.012 | Saruman |
Теоден | | 0.008 | Theoden |
Эовин | | 0.008 | Eowyn |
Эомер | | 0.006 | Eomer |
Фарамир | | 0.006 | Faramir |
Арвен | | 0.006 | Arwen |
Балрог | | 0.005 | Balrog |
Смауг | | 0.005 | Smaug |
Торин | торин дубовый щит | 0.005 | Thorin | thorin oakenshield
Древобород | энт древобород, фангорн | 0.005 | Treebeard |
Грима | грима червеуст, червеуст | 0.004 | Grima Wormtongue | wormtongue
Тауриэль | | 0.004 | Tauriel |
Шелоб | | 0.003 | Shelob |
Денетор | | 0.003 | Denethor |
Радагаст | радагаст бурый | 0.003 | Radagast | radagast the brown
Трандуил | | 0.003 | Thranduil |
Бард | бард лучник | 0.003 | Bard | bard the bowman
Исильдур | | 0.003 | Isildur |
Азог | | 0.003 | Azog |
Келеборн | | 0.002 | Celeborn |
Том Бомбадил | бомбадил | 0.002 | Tom Bombadil | bombadil
Балин | | 0.002 | Balin |
Двалин | | 0.002 | Dwalin |
Кили | | 0.002 | Kili |
Фили | | 0.002 | Fili |
Бофур | | 0.0015 | Bofur |
Бомбур | | 0.0015 | Bombur |
Глоин | | 0.0015 | Gloin |
Ори | | 0.0015 | Ori |
Дори | | 0.0015 | Dori |
Нори | | 0.0015 | Nori |
Оин | | 0.0015 | Oin |
Бифур | | 0.001 | Bifur |
Глорфиндел | | 0.001 | Glorfindel |
Гил-Галад | гилгалад | 0.001 | Gil-galad | gil galad
Элендил | | 0.001 | Elendil |
Шаграт | | 0.0008 | Shagrat |
Горбаг | | 0.0008 | Gorbag |
Хальдир | | 0.0005 | Haldir |
Лютиэн | | 0.0005 | Luthien |
Берен | | 0.0005 | Beren |
Эарендил | | 0.0005 | Earendil |
Мелькор | моргот | 0.0005 | Morgoth | melkor
"""

# ---------------- d18r4 Japanese dish (ЕДА) ----------------
# Golden: en.wikipedia.org/wiki/Fugu § Consumption > History (read 2027-01-01): "According to one fugu chef in Tokyo,
# the Emperor of Japan has never eaten fugu due to an unspecified "centuries old ban"."
R4 = """
Суши | | 0.26 | Sushi |
Рамен | рамэн, лапша рамен | 0.12 | Ramen |
Роллы | ролл, филадельфия, калифорния | 0.08 | Rolls | sushi rolls, philadelphia roll, california roll
Сашими | | 0.07 | Sashimi |
Темпура | тэмпура | 0.05 | Tempura |
Удон | | 0.04 | Udon |
Мисо-суп | мисо суп, мисо, мисосиру | 0.04 | Miso soup | miso
Такояки | | 0.03 | Takoyaki |
Тонкацу | тонкатсу | 0.02 | Tonkatsu |
Якитори | | 0.02 | Yakitori |
Окономияки | | 0.02 | Okonomiyaki |
Гёдза | гедза, гёза | 0.015 | Gyoza |
Соба | | 0.015 | Soba |
Васаби | | 0.015 | Wasabi |
Онигири | | 0.012 | Onigiri |
Терияки | соус терияки | 0.012 | Teriyaki |
Нигири | | 0.01 | Nigiri |
Сакэ | саке | 0.01 | Sake |
Моти | моти мочи, мочи | 0.01 | Mochi | moti
Маття | матча | 0.01 | Matcha |
Сукияки | | 0.01 | Sukiyaki |
Сябу-сябу | сябу сябу, шабу шабу | 0.008 | Shabu-shabu | shabu shabu
Японский карри | карри | 0.008 | Japanese curry | curry
Унаги | угорь | 0.005 | Unagi | eel
Тофу | | 0.005 | Tofu |
Тэппанъяки | теппаньяки | 0.005 | Teppanyaki |
Гюдон | | 0.004 | Gyudon |
Данго | | 0.004 | Dango |
Дораяки | | 0.004 | Dorayaki |
Тайяки | | 0.004 | Taiyaki |
Натто | | 0.004 | Natto |
Эдамаме | | 0.004 | Edamame |
Кацудон | | 0.003 | Katsudon |
Оякодон | | 0.003 | Oyakodon |
Омурайс | | 0.003 | Omurice |
Тамагояки | | 0.003 | Tamagoyaki |
Фугу | | 0.002 | Fugu |
Тэндон | | 0.002 | Tendon |
Чавамуси | | 0.001 | Chawanmushi |
Умэбоси | | 0.001 | Umeboshi |
Ёкан | йокан | 0.001 | Yokan |
Анмицу | | 0.001 | Anmitsu |
Кайсэки | | 0.0008 | Kaiseki |
Цукемоно | | 0.0008 | Tsukemono |
Кусамоти | | 0.0005 | Kusamochi |
Окаю | | 0.0005 | Okayu |
Мидзуаме | | 0.0005 | Mizuame |
"""

# ---------------- d18r5 battery-powered thing (ТО ЧТО) ----------------
# Golden: en.wikipedia.org/wiki/Artificial_cardiac_pacemaker § History > Lithium battery (read 2027-01-01):
# "Lithium-iodide or lithium anode cells increased the life of pacemakers from one year to as long as eleven years".
R5 = """
Пульт | пульт от телевизора, пульт от телика | 0.22 | Remote control | tv remote, remote
Часы | настенные часы, наручные часы | 0.16 | Clock | watch, wall clock
Фонарик | фонарь | 0.1 | Torch | flashlight
Игрушка | игрушки, машинка на батарейках | 0.07 | Toy | toys
Телефон | смартфон, мобильный | 0.06 | Phone | smartphone, mobile phone
Ноутбук | | 0.04 | Laptop |
Калькулятор | | 0.03 | Calculator |
Мышь | компьютерная мышь, мышка | 0.03 | Mouse | computer mouse
Радио | радиоприёмник, радиоприемник | 0.02 | Radio |
Будильник | | 0.02 | Alarm clock |
Камера | фотоаппарат, фотокамера | 0.02 | Camera |
Наушники | беспроводные наушники | 0.02 | Headphones | earbuds
Планшет | | 0.015 | Tablet |
Электросамокат | самокат | 0.012 | Electric scooter | e-scooter
Электронная книга | электронная читалка | 0.012 | E-reader | ebook reader
Машинка | радиоуправляемая машинка | 0.01 | Toy car | rc car
Шуруповёрт | шуруповерт, дрель | 0.01 | Cordless drill | drill
Колонка | портативная колонка | 0.01 | Speaker | portable speaker
Электробритва | бритва, триммер | 0.01 | Electric shaver | shaver, trimmer
Электромобиль | тесла, электрокар | 0.008 | Electric car | tesla
Смарт-часы | умные часы, смарт часы, apple watch | 0.008 | Smartwatch | smart watch
Термометр | градусник | 0.008 | Thermometer |
Пауэрбанк | повербанк, power bank | 0.008 | Power bank |
Дымовой датчик | датчик дыма, пожарный датчик | 0.006 | Smoke detector | smoke alarm
Дверной звонок | звонок | 0.006 | Doorbell |
Тонометр | | 0.006 | Blood pressure monitor |
Слуховой аппарат | | 0.006 | Hearing aid |
Глюкометр | | 0.005 | Glucose meter |
Зубная щётка | зубная щетка, электрическая зубная щётка | 0.005 | Toothbrush | electric toothbrush
Электрический велосипед | электровелосипед | 0.005 | E-bike | electric bike
Дрон | квадрокоптер | 0.005 | Drone | quadcopter
Джойстик | геймпад, контроллер | 0.005 | Game controller | joystick, gamepad
Клавиатура | беспроводная клавиатура | 0.005 | Keyboard | wireless keyboard
Робот-пылесос | робот пылесос | 0.004 | Robot vacuum | robot vacuum cleaner
Тамагочи | | 0.004 | Tamagotchi |
Весы | кухонные весы, электронные весы | 0.004 | Scales | digital scales
Гирлянда | | 0.004 | Fairy lights | string lights
Свеча | светодиодная свеча, led свеча | 0.003 | LED candle | electronic candle
Метроном | | 0.003 | Metronome |
Пейджер | | 0.002 | Pager |
Кардиостимулятор | | 0.002 | Pacemaker |
Ключ от машины | брелок сигнализации, брелок | 0.002 | Car key fob | key fob
Вейп | электронная сигарета | 0.002 | Vape | e-cigarette
Рация | | 0.002 | Walkie-talkie | two-way radio
Детектор металла | металлоискатель | 0.001 | Metal detector |
Хронометр | секундомер | 0.001 | Stopwatch |
Диктофон | | 0.001 | Voice recorder | dictaphone
Тепловизор | | 0.0005 | Thermal imager |
Стробоскоп | | 0.0005 | Strobe light |
"""

# ---------------- d18r6 state that no longer exists (МИР) ----------------
# Golden: en.wikipedia.org/wiki/Tuvan_People's_Republic § lead (read 2027-01-01): "existed between 1921 and 1944";
# "The Soviet Union and Mongolia were the only countries to formally recognize it during its existence, in 1924 and 1926".
R6 = """
СССР | советский союз | 0.3 | USSR | soviet union
Югославия | | 0.12 | Yugoslavia |
Чехословакия | | 0.1 | Czechoslovakia |
Римская империя | древний рим, римская республика | 0.06 | Roman Empire | ancient rome, rome
Византия | византийская империя | 0.05 | Byzantine Empire | byzantium
ГДР | восточная германия | 0.05 | East Germany | gdr
Османская империя | оттоманская империя, турецкая империя | 0.04 | Ottoman Empire |
Австро-Венгрия | австро венгрия, австро-венгерская империя | 0.04 | Austria-Hungary | austro-hungarian empire
Российская империя | | 0.04 | Russian Empire |
Золотая Орда | | 0.03 | Golden Horde |
Киевская Русь | | 0.03 | Kievan Rus | kyivan rus
Пруссия | | 0.03 | Prussia |
Карфаген | | 0.025 | Carthage |
Третий рейх | нацистская германия, германская империя | 0.02 | Nazi Germany | third reich
Монгольская империя | | 0.02 | Mongol Empire |
Речь Посполитая | | 0.02 | Polish-Lithuanian Commonwealth | rzeczpospolita
Древний Египет | | 0.02 | Ancient Egypt | egypt
Вавилон | вавилония | 0.015 | Babylon | babylonia
Ассирия | | 0.012 | Assyria |
Персидская империя | древняя персия, империя ахеменидов | 0.012 | Persian Empire | achaemenid empire
Великое княжество Литовское | | 0.01 | Grand Duchy of Lithuania |
Сербия и Черногория | | 0.01 | Serbia and Montenegro |
Македонская империя | империя александра македонского, македония александра | 0.01 | Macedonian Empire | empire of alexander
Австрийская империя | | 0.008 | Austrian Empire |
Британская Индия | | 0.008 | British Raj | british india
Южный Вьетнам | | 0.006 | South Vietnam |
Сикким | | 0.005 | Sikkim |
Биафра | | 0.005 | Biafra |
Арцах | нагорно-карабахская республика, нкр | 0.004 | Artsakh | nagorno-karabakh republic
Ацтекская империя | ацтеки | 0.005 | Aztec Empire | aztecs
Империя инков | инки, тауантинсуйу | 0.005 | Inca Empire | incas
Южная Родезия | родезия | 0.004 | Rhodesia |
Западная Германия | фрг | 0.004 | West Germany |
Хазарский каганат | хазария | 0.004 | Khazar Khaganate | khazaria
Бухарский эмират | | 0.003 | Emirate of Bukhara |
Кокандское ханство | | 0.003 | Khanate of Kokand |
Хивинское ханство | | 0.003 | Khanate of Khiva |
Казанское ханство | | 0.003 | Kazan Khanate |
Тувинская Народная Республика | тува, танну тува, тувинская республика | 0.002 | Tuvan People's Republic | tannu tuva, tuva
Республика Тоскана | | 0.0008 | Republic of Tuscany |
Хорезм | хорезмская империя, хорезмшахи | 0.0008 | Khwarazm | khwarezmian empire
Вольный город Данциг | данциг, вольный город данциг | 0.0008 | Free City of Danzig | danzig
Герцогство Варшавское | | 0.0005 | Duchy of Warsaw |
Королевство Сардиния | сардинское королевство | 0.0005 | Kingdom of Sardinia |
Республика Техас | техасская республика | 0.0005 | Republic of Texas | texas republic
Княжество Тмутаракань | тмутараканское княжество | 0.0003 | Tmutarakan principality | tmutarakan
"""

# ---------------- d18r7 gemstone (ТО ЧТО) ----------------
# Golden: en.wikipedia.org/wiki/Tanzanite § lead (read 2027-01-01): "It is only found in Simanjiro District of Manyara
# Region in Tanzania." and § Discovery: "In January 1967, Jumanne Mhero Ngoma" found blue stones at the Mererani Hills.
R7 = """
Алмаз | бриллиант | 0.25 | Diamond |
Изумруд | | 0.14 | Emerald |
Рубин | | 0.13 | Ruby |
Сапфир | | 0.1 | Sapphire |
Аметист | | 0.05 | Amethyst |
Топаз | | 0.04 | Topaz |
Янтарь | | 0.04 | Amber |
Жемчуг | жемчужина | 0.035 | Pearl |
Гранат | | 0.03 | Garnet |
Опал | | 0.02 | Opal |
Бирюза | | 0.015 | Turquoise |
Малахит | | 0.012 | Malachite |
Аквамарин | | 0.012 | Aquamarine |
Агат | | 0.01 | Agate |
Турмалин | | 0.01 | Tourmaline |
Лазурит | | 0.008 | Lapis lazuli | lazurite
Нефрит | | 0.008 | Jade | nephrite
Яшма | | 0.006 | Jasper |
Хризолит | | 0.006 | Chrysolite |
Перидот | оливин | 0.006 | Peridot | olivine
Цитрин | | 0.006 | Citrine |
Сердолик | | 0.006 | Carnelian |
Горный хрусталь | хрусталь | 0.006 | Rock crystal | quartz
Оникс | | 0.006 | Onyx |
Лунный камень | | 0.005 | Moonstone |
Александрит | | 0.005 | Alexandrite |
Циркон | | 0.004 | Zircon |
Коралл | | 0.004 | Coral |
Розовый кварц | кварц | 0.004 | Rose quartz |
Обсидиан | | 0.004 | Obsidian |
Родонит | | 0.004 | Rhodonite |
Морганит | | 0.003 | Morganite |
Шпинель | | 0.003 | Spinel |
Кошачий глаз | | 0.003 | Cat's eye |
Тигровый глаз | | 0.003 | Tiger's eye |
Авантюрин | | 0.003 | Aventurine |
Гелиодор | | 0.002 | Heliodor |
Тансанит | танзанит | 0.002 | Tanzanite |
Цаворит | тсаворит | 0.002 | Tsavorite |
Демантоид | | 0.002 | Demantoid |
Лабрадорит | | 0.002 | Labradorite |
Чароит | | 0.0015 | Charoite |
Гагат | | 0.001 | Jet |
Кунцит | | 0.001 | Kunzite |
Иолит | | 0.001 | Iolite |
Родохрозит | | 0.001 | Rhodochrosite |
Ларимар | | 0.0008 | Larimar |
Аммолит | | 0.0008 | Ammolite |
Пренит | | 0.0005 | Prehnite |
Бенитоит | | 0.0003 | Benitoite |
Паиба | турмалин параиба | 0.0003 | Paraiba tourmaline | paraiba
Пайнит | | 0.0001 | Painite |
"""

# ---------------- common ----------------
C1 = """
Ёлка | елка, ель, рождественская ёлка, рождественская елка, новогодняя ёлка, новогодняя елка | 0.22 | Christmas tree | tree, fir tree
Подарки | подарок, дарить подарки, дарят подарки | 0.1 | Presents | gifts
Звезда | вифлеемская звезда | 0.09 | Star | star of bethlehem
Санта-Клаус | санта клаус, санта | 0.06 | Santa Claus | santa
Колядки | колядовать, коляда | 0.06 | Carols | caroling, carolling
Свечи | свеча | 0.04 | Candles | candle
Гирлянда | гирлянды, огни | 0.04 | Fairy lights | lights
Венок | рождественский венок | 0.04 | Wreath | christmas wreath
Ёлочные игрушки | ёлочные шары, игрушки, шарики, ёлочные украшения | 0.04 | Baubles | ornaments, decorations
Кутья | | 0.03 | Kutia | kutya
Вертеп | ясли, рождественская сцена, рождество христово | 0.03 | Nativity scene | nativity, manger
Ангел | ангелы | 0.03 | Angel | angels
Олени | олень, оленья упряжка | 0.03 | Reindeer |
Носки | носок, чулок, рождественский носок | 0.03 | Stocking | christmas stocking
Омела | | 0.02 | Mistletoe |
Пряничный домик | имбирный пряник, пряники, имбирное печенье | 0.02 | Gingerbread house | gingerbread
Колокольчики | колокольчик, звон колоколов, колокола | 0.02 | Bells | jingle bells
Церковная служба | служба, литургия, церковь, всенощная | 0.02 | Church service | mass, church
Сочельник | | 0.015 | Christmas Eve |
Гадания | гадание, святочные гадания | 0.015 | Fortune telling |
Открытки | открытка | 0.01 | Cards | christmas cards
Конфета-трость | леденец, карамельная трость | 0.01 | Candy cane |
Календарь адвента | адвент | 0.01 | Advent calendar | advent
Рождественский гусь | гусь, утка с яблоками | 0.01 | Christmas goose | roast goose
Глинтвейн | | 0.008 | Mulled wine |
Рождественская ярмарка | ярмарка | 0.008 | Christmas market | market
Пуансеттия | рождественская звезда | 0.005 | Poinsettia |
Рождественское полено | полено | 0.004 | Yule log |
Рождественский пудинг | пудинг | 0.004 | Christmas pudding |
Эггног | | 0.003 | Eggnog |
Снеговик | | 0.003 | Snowman |
Камин | | 0.003 | Fireplace |
"""

C2 = """
Евгений Онегин | онегин | 0.3 | Eugene Onegin | onegin
Капитанская дочка | | 0.12 | The Captain's Daughter |
Пиковая дама | | 0.09 | The Queen of Spades |
Руслан и Людмила | | 0.06 | Ruslan and Ludmila |
Дубровский | | 0.05 | Dubrovsky |
Борис Годунов | | 0.05 | Boris Godunov |
Медный всадник | | 0.05 | The Bronze Horseman |
Я помню чудное мгновенье | | 0.04 | I remember a wonderful moment |
Я вас любил | | 0.025 | I loved you |
Станционный смотритель | | 0.02 | The Stationmaster |
Цыганы | | 0.02 | The Gypsies |
Кавказский пленник | | 0.02 | The Prisoner of the Caucasus |
Бахчисарайский фонтан | | 0.02 | The Fountain of Bakhchisarai |
Моцарт и Сальери | | 0.02 | Mozart and Salieri |
Полтава | | 0.01 | Poltava |
Скупой рыцарь | | 0.01 | The Miserly Knight |
Каменный гость | | 0.01 | The Stone Guest |
Пир во время чумы | | 0.01 | A Feast in Time of Plague |
Арап Петра Великого | | 0.01 | The Moor of Peter the Great |
Пророк | | 0.01 | The Prophet |
Барышня-крестьянка | барышня крестьянка | 0.008 | The Squire's Daughter |
Метель | | 0.006 | The Blizzard |
Выстрел | | 0.006 | The Shot |
Граф Нулин | | 0.006 | Count Nulin |
История Пугачёва | история пугачева | 0.006 | The History of Pugachev |
Русалка | | 0.005 | Rusalka |
Гробовщик | | 0.004 | The Undertaker |
Домик в Коломне | | 0.003 | The Little House in Kolomna |
История села Горюхина | | 0.003 | The History of the Village of Goryukhino |
Путешествие в Арзрум | | 0.002 | A Journey to Arzrum |
Египетские ночи | | 0.002 | Egyptian Nights |
Гавриилиада | | 0.002 | Gabrieliad |
Кирджали | | 0.001 | Kirdjali |
"""

C3 = """
Учебники | учебник, книги, книга | 0.2 | Textbooks | books, textbook
Тетради | тетрадь, тетрадки | 0.18 | Notebooks | exercise books, copybooks
Пенал | | 0.1 | Pencil case |
Ручка | ручки | 0.06 | Pen | pens
Дневник | | 0.06 | School diary | diary, planner
Карандаши | карандаш | 0.05 | Pencils | pencil
Сменная обувь | сменка, сменная обувь | 0.04 | Indoor shoes | change of shoes, slippers
Завтрак | бутерброд, еда, перекус | 0.04 | Lunch | sandwich, snack, food
Телефон | смартфон | 0.03 | Phone | smartphone
Линейка | | 0.02 | Ruler |
Спортивная форма | форма, физкультурная форма | 0.02 | PE kit | sports kit, gym clothes
Цветные карандаши | фломастеры | 0.015 | Coloured pencils | felt tips, markers
Бутылка воды | вода, бутылка, бутылочка | 0.015 | Water bottle | water
Ластик | резинка | 0.01 | Eraser | rubber
Альбом | альбом для рисования | 0.01 | Sketchbook |
Краски | | 0.01 | Paints |
Ключи | ключ | 0.01 | Keys | key
Ланчбокс | контейнер для еды | 0.01 | Lunchbox |
Шпаргалка | шпаргалки | 0.008 | Cheat sheet | crib
Циркуль | | 0.006 | Compass |
Калькулятор | | 0.006 | Calculator |
Транспортир | | 0.005 | Protractor |
Конфеты | сладости, шоколадка | 0.005 | Sweets | candy
Наушники | | 0.005 | Headphones |
Пропуск | проездной, карта | 0.005 | Pass | bus pass
Мусор | фантики | 0.004 | Rubbish | wrappers
Зонт | зонтик | 0.003 | Umbrella |
Яблоко | | 0.003 | Apple |
Пластилин | | 0.003 | Plasticine |
Кошелёк | кошелек, деньги | 0.003 | Wallet | money
"""

C4 = """
Шашлык | шашлыки, шашлык из свинины, шашлык из баранины, шашлык из курицы | 0.36 | Shashlik | kebab, skewers, shish kebab
Мясо | | 0.1 | Meat |
Овощи | овощи гриль, овощи на гриле | 0.06 | Vegetables | grilled vegetables
Курица | курочка, куриные крылышки, крылья, крылышки | 0.06 | Chicken | chicken wings, wings
Люля-кебаб | люля кебаб, люля | 0.05 | Lula kebab | kofta
Колбаски | колбаса, сосиски | 0.05 | Sausages | sausage
Картошка | картофель, печёная картошка, печеная картошка | 0.04 | Potatoes | potato, baked potato
Рёбрышки | ребрышки, рёбра, ребра | 0.03 | Ribs | spare ribs
Рыба | форель, сёмга, семга, лосось | 0.03 | Fish | trout, salmon
Свинина | шея, свиная шея | 0.025 | Pork |
Баранина | | 0.02 | Lamb | mutton
Стейк | стейки | 0.02 | Steak |
Шампиньоны | грибы | 0.02 | Mushrooms | champignons
Баклажаны | баклажан | 0.015 | Aubergines | eggplant, eggplants
Перец | болгарский перец | 0.015 | Peppers | pepper, bell peppers
Кукуруза | | 0.01 | Corn | sweetcorn
Помидоры | томаты | 0.01 | Tomatoes |
Сало | | 0.008 | Salo | pork fat
Креветки | | 0.005 | Prawns | shrimp
Сыр | халуми, сыр на гриле | 0.005 | Cheese | halloumi
Лук | | 0.005 | Onion |
Цыплёнок табака | цыпленок табака | 0.004 | Chicken tabaka |
Хлеб | лаваш, лепёшки, лепешки | 0.004 | Bread | flatbread
Печень | сердечки, куриные сердечки | 0.003 | Liver | hearts
Утка | | 0.002 | Duck |
Маршмеллоу | зефир | 0.002 | Marshmallows |
"""

C5 = """
Лёд | лед, гололёд, гололед, ледяная дорожка, каток | 0.32 | Ice | black ice, icy road
Мыло | мыло в ванной | 0.14 | Soap |
Пол | мокрый пол, паркет, линолеум | 0.07 | Floor | wet floor
Дорога | тротуар, асфальт, зимняя дорога | 0.06 | Road | pavement
Банановая кожура | банан, кожура банана | 0.05 | Banana peel | banana
Рыба | | 0.04 | Fish |
Угорь | | 0.03 | Eel |
Змея | | 0.03 | Snake |
Грязь | | 0.03 | Mud |
Плитка | кафель, кафельный пол | 0.03 | Tiles | tile
Склон | гора, горка, снежный склон | 0.03 | Slope | hill
Ванна | душ, ванная, дно ванной | 0.03 | Bath | shower
Мокрые камни | камни, камень, мокрый камень | 0.025 | Wet rocks | rocks, stones
Масло | растительное масло, оливковое масло, подсолнечное масло | 0.02 | Oil | cooking oil
Скользкая тема | вопрос, тема, ситуация | 0.015 | Slippery subject | topic, situation, issue
Мокрая трава | трава | 0.012 | Wet grass | grass
Лестница | ступеньки, ступени | 0.012 | Stairs | steps
Человек | скользкий тип, скользкий человек, политик | 0.01 | A slippery person | slippery character
Водоросли | тина | 0.01 | Seaweed | algae
Шампунь | гель для душа, гель | 0.008 | Shampoo | shower gel
Слизень | слизняк | 0.006 | Slug | snail
Лыжи | | 0.005 | Skis | ski
Яичный белок | белок, яйцо | 0.004 | Egg white | egg
Желе | | 0.003 | Jelly |
Мокрая обувь | подошва, обувь | 0.003 | Wet shoes | soles, shoes
"""

C6 = """
Катаются на лыжах | лыжи, лыжи, ходят на лыжах, лыжный поход, лыжня | 0.2 | Go skiing | skiing, ski
Катаются на коньках | коньки, каток, фигурное катание | 0.15 | Go skating | skating, ice skating
Катаются с горки | санки, катаются на санках, горка, ватрушка, ватрушки, тюбинг | 0.1 | Go sledging | sledding, sledging, tubing
Лепят снеговика | снеговик, лепят снеговика, лепить снеговика | 0.1 | Build a snowman | snowman
Играют в снежки | снежки, снежный бой, бой снежками | 0.1 | Have a snowball fight | snowballs, snowball fight
Гуляют | прогулка, гулять | 0.05 | Go for a walk | walk
Катаются на сноуборде | сноуборд | 0.04 | Go snowboarding | snowboarding
Играют в хоккей | хоккей | 0.03 | Play hockey | hockey
Зимняя рыбалка | рыбалка, ловят рыбу, подлёдная рыбалка | 0.02 | Ice fishing | fishing
Чистят снег | убирают снег, расчищают снег, уборка снега, сугробы | 0.02 | Clear snow | shovel snow
Катаются на снегоходах | снегоход, снегоходы | 0.015 | Ride snowmobiles | snowmobile
Заливают каток | строят каток | 0.008 | Build a rink |
Моржуют | моржевание, купаются в проруби, прорубь | 0.01 | Swim in ice water | winter swimming, ice swimming
Бегают | бег, пробежка, трусцой | 0.01 | Run | running, jogging
Кормят птиц | птиц, кормят птиц | 0.01 | Feed the birds | feed birds
Строят снежную крепость | крепость, строят крепость, снежная крепость, строят снежный домик, иглу | 0.01 | Build a snow fort | snow fort, igloo
Делают ангелов | снежный ангел, ангелочки | 0.005 | Make snow angels | snow angels
Биатлон | | 0.005 | Biathlon |
Катаются на лошадях | конные прогулки | 0.004 | Go horse riding | horse riding
Жарят шашлык | шашлыки | 0.005 | Have a barbecue | barbecue, bbq
Фотографируются | фотосессия, фото | 0.004 | Take photos | photos
Керлинг | | 0.002 | Curling |
Ледяные скульптуры | скульптуры из льда | 0.002 | Make ice sculptures | ice sculptures
"""

C7 = """
Собака | пёс, пес, щенок | 0.3 | Dog | puppy
Кошка | кот, котёнок, котенок | 0.3 | Cat | kitten
Хомяк | | 0.04 | Hamster |
Попугай | попугайчик, волнистый попугайчик | 0.04 | Parrot | budgie
Корова | | 0.04 | Cow |
Кролик | | 0.03 | Rabbit |
Лошадь | конь | 0.03 | Horse |
Курица | курочка, петух | 0.03 | Chicken | hen, rooster
Рыбки | аквариумные рыбки, рыба, золотая рыбка | 0.03 | Fish | goldfish
Свинья | поросёнок, поросенок | 0.02 | Pig | piglet
Овца | баран | 0.02 | Sheep |
Коза | козёл, козел | 0.02 | Goat |
Морская свинка | | 0.02 | Guinea pig |
Черепаха | | 0.015 | Tortoise | turtle
Крыса | декоративная крыса | 0.01 | Rat | pet rat
Утка | | 0.01 | Duck |
Гусь | | 0.01 | Goose |
Мышь | декоративная мышь | 0.005 | Mouse |
Хорёк | хорек | 0.005 | Ferret |
Индюк | индейка | 0.004 | Turkey |
Осёл | осел | 0.004 | Donkey |
Шиншилла | | 0.003 | Chinchilla |
Голубь | голуби | 0.003 | Pigeon |
Канарейка | | 0.003 | Canary |
Пони | | 0.002 | Pony |
Змея | | 0.002 | Snake |
Верблюд | | 0.001 | Camel |
Лама | | 0.001 | Llama |
Ёж | еж | 0.001 | Hedgehog |
"""

# ---------------- rejects ----------------
BORDER_WHY = {
    "южная корея": "с Китаем нет общей сухопутной границы",
    "япония": "это морской сосед, сухопутной границы нет",
    "тайвань": "это остров, сухопутной границы нет",
    "таиланд": "с Китаем нет общей сухопутной границы",
    "камбоджа": "с Китаем нет общей сухопутной границы",
    "узбекистан": "с Китаем нет общей сухопутной границы",
    "гонконг": "это часть самого Китая, а не соседняя страна",
    "макао": "это часть самого Китая, а не соседняя страна",
    "тибет": "это регион Китая, а не отдельная страна",
}
EN_BORDER_WHY = {
    "south korea": "it shares no land border with China", "japan": "a sea neighbour, no land border",
    "taiwan": "it is an island, no land border", "thailand": "it shares no land border with China",
    "cambodia": "it shares no land border with China", "uzbekistan": "it shares no land border with China",
    "hong kong": "it is part of China itself, not a neighbouring country",
    "macau": "it is part of China itself, not a neighbouring country",
    "tibet": "it is a region of China, not a separate country",
}
FR_WHY = {
    "компьютер": "пришло из английского",
    "бутерброд": "пришло из немецкого",
    "пицца": "пришло из итальянского",
    "шахматы": "пришло из персидского через другие языки",
    "футбол": "пришло из английского",
    "самовар": "это русское слово",
    "чай": "пришло из китайского",
}
EN_FR_WHY = {
    "computer": "came from English", "sandwich": "came from English",
    "pizza": "came from Italian", "chess": "came from Persian via other languages",
    "football": "came from English", "samovar": "a native Russian word", "tea": "came from Chinese",
}
LOTR_WHY = {
    "гарри поттер": "это персонаж другой книги, не Толкина",
    "дамблдор": "это персонаж другой книги, не Толкина",
    "геральт": "это персонаж другой книги, не Толкина",
    "дарт вейдер": "это персонаж другой саги",
    "эддард старк": "это персонаж другой саги",
}
EN_LOTR_WHY = {
    "harry potter": "a character from another book, not Tolkien", "dumbledore": "a character from another book, not Tolkien",
    "geralt": "a character from another book, not Tolkien", "darth vader": "a character from another saga",
    "eddard stark": "a character from another saga",
}
JAP_WHY = {
    "пекинская утка": "это китайское блюдо",
    "кимчи": "это корейское блюдо",
    "пад тай": "это тайское блюдо",
    "пицца": "это итальянское блюдо",
    "димсамы": "это китайское блюдо",
    "шаурма": "это ближневосточное блюдо",
}
EN_JAP_WHY = {
    "peking duck": "a Chinese dish", "kimchi": "a Korean dish", "pad thai": "a Thai dish",
    "pizza": "an Italian dish", "dim sum": "a Chinese dish", "shawarma": "a Middle Eastern dish",
}
BATT_WHY = {
    "холодильник": "питается от сети, батарейки ему не нужны",
    "стиральная машина": "питается от сети, батарейки ей не нужны",
    "розетка": "это источник тока, а не устройство",
    "батарейка": "это сам источник питания, нужно назвать устройство",
    "аккумулятор": "это сам источник питания, нужно назвать устройство",
}
EN_BATT_WHY = {
    "fridge": "it runs on mains power", "washing machine": "it runs on mains power",
    "socket": "it is a power source, not a device", "battery": "name a device, not the power source itself",
    "accumulator": "name a device, not the power source itself",
}
STATE_WHY = {
    "атлантида": "это легендарная страна, а не реальное государство",
    "мордор": "это вымышленная страна",
    "нарния": "это вымышленная страна",
    "россия": "такое государство есть на карте сегодня",
    "германия": "такое государство есть на карте сегодня",
    "китай": "такое государство есть на карте сегодня",
}
EN_STATE_WHY = {
    "atlantis": "a legendary land, not a real state", "mordor": "a fictional land", "narnia": "a fictional land",
    "russia": "that state is on the map today", "germany": "that state is on the map today",
    "china": "that state is on the map today",
}
GEM_WHY = {
    "золото": "это металл, а не камень",
    "серебро": "это металл, а не камень",
    "платина": "это металл, а не камень",
    "стекло": "это не природный камень",
    "фианит": "это искусственный материал, а не природный камень",
    "гранит": "это горная порода, а не самоцвет",
}
EN_GEM_WHY = {
    "gold": "a metal, not a stone", "silver": "a metal, not a stone", "platinum": "a metal, not a stone",
    "glass": "not a natural stone", "cubic zirconia": "a synthetic material, not a natural stone",
    "granite": "a rock, not a gemstone",
}
XMAS_WHY = {
    "пасхальное яйцо": "это символ Пасхи",
    "тыква": "это символ Хэллоуина",
    "масленица": "это другой праздник",
    "блины": "это еда Масленицы",
}
EN_XMAS_WHY = {
    "easter egg": "a symbol of Easter", "pumpkin": "a symbol of Halloween",
    "pancake day": "another holiday", "pancakes": "food of another holiday",
}
PUSH_WHY = {
    "сказка о царе салтане": "это сказка, а задание про другие произведения",
    "сказка о рыбаке и рыбке": "это сказка, а задание про другие произведения",
    "золотой петушок": "это сказка, а задание про другие произведения",
    "сказка о мёртвой царевне": "это сказка, а задание про другие произведения",
    "сказка о попе и о работнике его балде": "это сказка, а задание про другие произведения",
    "герой нашего времени": "это роман Лермонтова",
    "мёртвые души": "это поэма Гоголя",
}
EN_PUSH_WHY = {
    "tale of tsar saltan": "a fairy tale, and the task excludes them",
    "tale of the fisherman and the fish": "a fairy tale, and the task excludes them",
    "golden cockerel": "a fairy tale, and the task excludes them",
    "a hero of our time": "a novel by Lermontov",
    "dead souls": "a work by Gogol",
}
WILD_WHY = {
    "волк": "это дикое животное",
    "лев": "это дикое животное",
    "медведь": "это дикое животное",
    "тигр": "это дикое животное",
    "лиса": "это дикое животное",
}
EN_WILD_WHY = {
    "wolf": "a wild animal", "lion": "a wild animal", "bear": "a wild animal",
    "tiger": "a wild animal", "fox": "a wild animal",
}

rare = [
    prompt("d18r1", "Назовите страну, которая граничит с Китаем", "Сухопутная граница", ["страна"], R1, 0.0005,
           list(BORDER_WHY),
           {"c": "Бутан", "why": "у Бутана до сих пор нет официальных дипломатических отношений с Китаем"},
           hint="Засчитывать только страны с общей сухопутной границей с Китаем. Морских соседей (Япония, Южная Корея, Тайвань), части самого Китая (Гонконг, Макао, Тибет) и страны без общей границы не засчитывать.",
           why=BORDER_WHY,
           en={"text": "Name a country that borders China", "note": "A land border",
               "hint": "Count only countries that share a land border with China. Sea neighbours (Japan, South Korea, Taiwan), parts of China itself (Hong Kong, Macau, Tibet) and countries without a shared border do not count.",
               "strip": "country, the", "reject": ", ".join(EN_BORDER_WHY), "why": EN_BORDER_WHY,
               "golden": "as of the present day, it has no official diplomatic relations with China"}),
    prompt("d18r2", "Назовите слово, которое пришло в русский язык из французского", "Напрямую или через другие языки", ["слово"], R2, 0.0005,
           list(FR_WHY),
           {"c": "Абажур", "why": "по-французски abat-jour буквально значит «приглушитель света»"},
           hint="Засчитывать русские слова, заимствованные из французского напрямую или через другие языки (польский, немецкий), по этимологическим словарям. Слова из других языков (английского, немецкого, итальянского) и исконно русские не засчитывать. В английской версии засчитывать русское слово или его перевод.",
           why=FR_WHY,
           en={"text": "Name a Russian word borrowed from French", "note": "Directly or through other languages",
               "hint": "Count Russian words borrowed from French directly or through other languages (Polish, German), according to etymological dictionaries. Words from English, German, Italian and native Russian words do not count. Accept the Russian word or its English translation.",
               "strip": "word, the", "reject": ", ".join(EN_FR_WHY), "why": EN_FR_WHY,
               "golden": "in French, abat-jour literally means \"light dampener\""}),
    prompt("d18r3", "Назовите персонажа «Властелина колец»", "Книги Толкина или фильмы, включая «Хоббита»", ["персонаж", "герой"], R3, 0.0005,
           list(LOTR_WHY),
           {"c": "Том Бомбадил", "why": "Толкин придумал его в память о голландской кукле своих детей, стихи о нём вышли в 1934 году, раньше «Властелина колец», а в фильмах Джексона его нет"},
           hint="Засчитывать персонажей мира Толкина (Средиземья): «Властелин колец», «Хоббит», «Сильмариллион», а также персонажей фильмов Питера Джексона. Можно называть по имени или прозвищу. Персонажей других книг и фильмов не засчитывать.",
           why=LOTR_WHY,
           en={"text": "Name a character from The Lord of the Rings", "note": "Tolkien's books or the films, including The Hobbit",
               "hint": "Count characters of Tolkien's Middle-earth (The Lord of the Rings, The Hobbit, The Silmarillion) and of Peter Jackson's films. A name or a nickname is fine. Characters from other books and films do not count.",
               "strip": "character, the", "reject": ", ".join(EN_LOTR_WHY), "why": EN_LOTR_WHY,
               "golden": "Tolkien made him up in memory of his children's Dutch doll, verse about him came out in 1934, before the novel, and Jackson's films leave him out"}),
    prompt("d18r4", "Назовите блюдо японской кухни", "Блюдо, соус, напиток или сладость", ["блюдо", "японское"], R4, 0.0005,
           list(JAP_WHY),
           {"c": "Фугу", "why": "по словам одного токийского повара, японский император никогда не ел фугу из-за давнего запрета"},
           hint="Засчитывать блюда, соусы, напитки и сладости японской кухни, в том числе роллы, которые в Японии придумали не всегда (Филадельфия). Блюда других кухонь не засчитывать.",
           why=JAP_WHY,
           en={"text": "Name a dish of Japanese cuisine", "note": "A dish, sauce, drink or sweet",
               "hint": "Count dishes, sauces, drinks and sweets of Japanese cuisine, including rolls even where they were not invented in Japan (Philadelphia roll). Dishes of other cuisines do not count.",
               "strip": "dish, japanese, the", "reject": ", ".join(EN_JAP_WHY), "why": EN_JAP_WHY,
               "golden": "according to one Tokyo chef, the Emperor of Japan has never eaten it because of a centuries-old ban"}),
    prompt("d18r5", "Назовите то, что работает на батарейках", "Сменные батарейки или аккумулятор", [], R5, 0.0005,
           list(BATT_WHY),
           {"c": "Кардиостимулятор", "why": "литиевые элементы подняли срок службы кардиостимуляторов с одного года до 11 лет"},
           hint="Засчитывать устройства, которые работают от сменных батареек или встроенного аккумулятора (телефон, ноутбук, электросамокат). Устройства только от розетки не засчитывать. Саму батарейку или аккумулятор не засчитывать.",
           why=BATT_WHY,
           en={"text": "Name something that runs on batteries", "note": "Replaceable batteries or a built-in battery pack",
               "hint": "Count devices that run on replaceable batteries or a built-in rechargeable battery (phone, laptop, e-scooter). Mains-only devices do not count. The battery itself does not count.",
               "strip": "battery, batteries, the, a", "reject": ", ".join(EN_BATT_WHY), "why": EN_BATT_WHY,
               "golden": "lithium cells raised the service life of pacemakers from one year to as long as eleven years"}),
    prompt("d18r6", "Назовите государство, которого больше нет на карте", "Распалось, объединилось или было завоёвано; любой эпохи", ["государство", "страна", "империя"], R6, 0.0005,
           list(STATE_WHY),
           {"c": "Тувинская Народная Республика", "why": "просуществовала в 1921-1944 годах, а признали её только СССР в 1924 году и Монголия в 1926"},
           hint="Засчитывать реально существовавшие государства любой эпохи, которых нет на карте сегодня: империи, республики, ханства, в том числе признанные лишь частично. Вымышленные и легендарные страны (Атлантида, Мордор) и существующие сегодня государства не засчитывать.",
           why=STATE_WHY,
           en={"text": "Name a state that is no longer on the map", "note": "Broke up, merged or was conquered; any era",
               "hint": "Count states that really existed in any era and are not on the map today: empires, republics, khanates, including partly recognised ones. Fictional and legendary lands (Atlantis, Mordor) and states that exist today do not count.",
               "strip": "state, country, empire, the", "reject": ", ".join(EN_STATE_WHY), "why": EN_STATE_WHY,
               "golden": "it existed in 1921-1944, and only the USSR in 1924 and Mongolia in 1926 formally recognised it"}),
    prompt("d18r7", "Назовите драгоценный или полудрагоценный камень", "Минерал или органика из ювелирного дела", ["камень", "самоцвет"], R7, 0.0005,
           list(GEM_WHY),
           {"c": "Тансанит", "why": "он встречается только в одном крошечном районе Танзании, в Симанджиро; открыли его в 1967 году"},
           hint="Засчитывать драгоценные и полудрагоценные камни, а также поделочные и органические материалы ювелирного дела (жемчуг, янтарь, коралл). Бриллиант засчитывать как алмаз. Металлы, стекло и горные породы не засчитывать.",
           why=GEM_WHY,
           en={"text": "Name a precious or semi-precious stone", "note": "A mineral or organic material from jewellery",
               "hint": "Count precious and semi-precious stones, plus ornamental and organic jewellery materials (pearl, amber, coral). A brilliant counts as a diamond. Metals, glass and rocks do not count.",
               "strip": "stone, gem, gemstone, the", "reject": ", ".join(EN_GEM_WHY), "why": EN_GEM_WHY,
               "golden": "it is found in only one tiny area of Tanzania, Simanjiro, and was discovered in 1967"}),
]

common = [
    prompt("d18c1", "Назовите рождественский символ или обычай", "Любой страны", ["символ", "обычай", "рождественский", "рождественская"], C1, 0.002,
           list(XMAS_WHY),
           hint="Засчитывать символы, предметы и обычаи Рождества любой страны: католического 25 декабря и православного 7 января. Символы и еду других праздников не засчитывать.",
           why=XMAS_WHY,
           en={"text": "Name a Christmas symbol or custom", "note": "Any country", "strip": "christmas, symbol, custom, the",
               "hint": "Count symbols, objects and customs of Christmas in any country: Catholic 25 December and Orthodox 7 January. Symbols and food of other holidays do not count.",
               "reject": ", ".join(EN_XMAS_WHY), "why": EN_XMAS_WHY}),
    prompt("d18c2", "Назовите произведение Пушкина, кроме сказок", "Стихотворение, поэма, роман, повесть или пьеса", ["произведение", "пушкин", "пушкина"], C2, 0.002,
           list(PUSH_WHY),
           hint="Засчитывать любые произведения Пушкина, кроме стихотворных сказок: стихотворения, поэмы, романы, повести, пьесы, прозу. Сказки не засчитывать. Можно называть по первой строке стихотворения.",
           why=PUSH_WHY,
           en={"text": "Name a work by Pushkin other than fairy tales", "note": "A poem, narrative poem, novel, story or play",
               "strip": "pushkin, poem, the", "reject": ", ".join(EN_PUSH_WHY), "why": EN_PUSH_WHY,
               "hint": "Count any work by Pushkin except his verse fairy tales: poems, narrative poems, novels, stories, plays, prose. Fairy tales do not count. A poem may be named by its first line."}),
    prompt("d18c3", "Назовите то, что лежит в рюкзаке школьника", "", ["рюкзак"], C3, 0.002, [],
           en={"text": "Name something in a schoolchild's backpack", "strip": "backpack, in, the, a"}),
    prompt("d18c4", "Назовите то, что готовят на мангале", "", ["мангал"], C4, 0.002, ["торт", "мороженое"],
           why={"торт": "на мангале не пекут торты", "мороженое": "его не готовят на огне"},
           en={"text": "Name something cooked on a barbecue grill", "strip": "grill, barbecue, bbq, the, a",
               "reject": "cake, ice cream", "why": {"cake": "not baked on a grill", "ice cream": "not cooked over fire"}}),
    prompt("d18c5", "Назовите то, что бывает скользким", "", ["скользкий", "скользкая", "скользкое"], C5, 0.002, [],
           en={"text": "Name something that can be slippery", "strip": "slippery, the, a"}),
    prompt("d18c6", "Назовите то, чем занимаются зимой на улице", "", ["зимой"], C6, 0.002, ["сидят дома", "смотрят телевизор"],
           why={"сидят дома": "нужно назвать занятие на улице", "смотрят телевизор": "это занятие дома, а не на улице"},
           en={"text": "Name something people do outdoors in winter", "strip": "in winter, outdoors, winter, the",
               "reject": "stay at home, watch tv", "why": {"stay at home": "name an outdoor activity", "watch tv": "an indoor activity"}}),
    prompt("d18c7", "Назовите домашнее животное", "Живёт с человеком дома или на ферме", ["животное"], C7, 0.002,
           list(WILD_WHY),
           hint="Засчитывать домашних и сельскохозяйственных животных, которые живут с человеком: питомцы, скот, птица. Диких животных не засчитывать.",
           why=WILD_WHY,
           en={"text": "Name a domestic animal", "note": "Lives with people at home or on a farm", "strip": "animal, pet, the, a",
               "hint": "Count pets and farm animals that live with people: pets, livestock, poultry. Wild animals do not count.",
               "reject": ", ".join(EN_WILD_WHY), "why": EN_WILD_WHY}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 18, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day18.json (written by scripts/gen_day18.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
