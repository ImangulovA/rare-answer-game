"""Generate content/days/day16.json and content/en/day16_en.txt (game day 16, 2027-01-05).

Usage (from the project folder):
    python scripts/gen_day16.py content/days/day16.json content/en/day16_en.txt
    python scripts/add_en.py content/days/day16.json content/en/day16_en.txt
    python scripts/verify_day.py content/days/day16.json

Prompts given by the owner session (ids d16r1..d16r7, d16c1..d16c7). d16r2 is a word-shape prompt: the judge accepts
any real Russian word whose first three letters are consonants; the list is the common ones plus a long tail.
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



def fit(block, lead, total=0.9):
    """Set the first answer's share to `lead` and scale the rest so the sum is `total` (rare prompts need a 1-3 step answer)."""
    lines = [l for l in block.strip().splitlines() if l.strip() and not l.startswith("#")]
    shares = [float(l.split("|")[2]) for l in lines]
    rest = sum(shares[1:])
    f = (total - lead) / rest
    out = []
    for i, l in enumerate(lines):
        parts = l.split("|")
        v = lead if i == 0 else shares[i] * f
        parts[2] = f" {float(f'{v:.3g}')} "
        out.append("|".join(parts))
    return "\n".join(out)


# ---------------- d16r1 multi-word country (МИР) ----------------
# Golden: en.wikipedia.org/wiki/Saint_Kitts_and_Nevis § lead (read 2027-01-01): "it is the smallest sovereign state
# in the Western Hemisphere, in both area and population".
R1 = """
Соединённые Штаты Америки | сша, соединенные штаты, соединённые штаты, соединенные штаты америки, штаты, америка сша | 0.17 | United States of America | usa, united states, us, america
Южная Корея | республика корея, корея южная | 0.12 | South Korea | republic of korea
Новая Зеландия | | 0.1 | New Zealand |
Саудовская Аравия | | 0.08 | Saudi Arabia |
Южная Африка | юар, южно африканская республика | 0.07 | South Africa |
Шри-Ланка | шри ланка | 0.06 | Sri Lanka |
Коста-Рика | коста рика | 0.06 | Costa Rica |
Объединённые Арабские Эмираты | оаэ, эмираты, объединенные арабские эмираты | 0.06 | United Arab Emirates | uae, emirates
Северная Корея | кндр, корея северная | 0.04 | North Korea | dprk
Сан-Марино | сан марино | 0.03 | San Marino |
Доминиканская Республика | доминикана | 0.03 | Dominican Republic | dominica republic
Северная Македония | | 0.02 | North Macedonia | macedonia
Босния и Герцеговина | босния, босния герцеговина | 0.02 | Bosnia and Herzegovina | bosnia
Эль-Сальвадор | эль сальвадор | 0.015 | El Salvador |
Буркина-Фасо | буркина фасо | 0.012 | Burkina Faso |
Папуа-Новая Гвинея | папуа новая гвинея | 0.012 | Papua New Guinea | papua
Соломоновы Острова | соломоновы острова | 0.01 | Solomon Islands |
Соединённое Королевство | соединенное королевство | 0.01 | United Kingdom | uk
Сьерра-Леоне | сьерра леоне | 0.01 | Sierra Leone |
Экваториальная Гвинея | | 0.008 | Equatorial Guinea |
Центральноафриканская Республика | цар, центральная африка | 0.008 | Central African Republic | car
Чешская Республика | | 0.006 | Czech Republic |
Тринидад и Тобаго | тринидад | 0.006 | Trinidad and Tobago | trinidad
Антигуа и Барбуда | антигуа | 0.005 | Antigua and Barbuda | antigua
Кабо-Верде | кабо верде, зелёный мыс, зеленый мыс | 0.005 | Cape Verde | cabo verde
Гвинея-Бисау | гвинея бисау | 0.005 | Guinea-Bissau | guinea bissau
Маршалловы Острова | маршалловы острова | 0.004 | Marshall Islands |
Южный Судан | | 0.004 | South Sudan |
Сент-Люсия | сент люсия | 0.004 | Saint Lucia | st lucia
Кот-д'Ивуар | кот д ивуар, кот дивуар, берег слоновой кости | 0.004 | Ivory Coast | cote d'ivoire, cote divoire
Багамские Острова | багамы, багамские острова | 0.003 | The Bahamas | bahamas
Сейшельские Острова | сейшелы, сейшельские острова | 0.003 | Seychelles | seychelles islands
Сан-Томе и Принсипи | сан томе и принсипи, сан-томе | 0.0025 | São Tomé and Príncipe | sao tome and principe, sao tome
Республика Конго | конго браззавиль, конго | 0.003 | Republic of the Congo | congo brazzaville
Демократическая Республика Конго | дР конго, др конго, конго киншаса | 0.003 | Democratic Republic of the Congo | dr congo, drc, congo kinshasa
Коморские Острова | коморы, коморские острова | 0.002 | Comoros |
Восточный Тимор | тимор лешти, тимор-лешти, тимор восточный | 0.002 | East Timor | timor-leste, timor leste
Сент-Винсент и Гренадины | сент винсент и гренадины, сент-винсент | 0.0015 | Saint Vincent and the Grenadines | st vincent
Сент-Китс и Невис | сент китс и невис, сент-китс | 0.0012 | Saint Kitts and Nevis | st kitts and nevis, st kitts
Федеративные Штаты Микронезии | микронезия | 0.001 | Federated States of Micronesia | micronesia
Китайская Народная Республика | кнр | 0.001 | People's Republic of China | prc
Российская Федерация | | 0.0008 | Russian Federation |
Великое Герцогство Люксембург | | 0.0005 | Grand Duchy of Luxembourg |
Княжество Лихтенштейн | | 0.0004 | Principality of Liechtenstein |
"""


# ---------------- d16r2 word starting with three consonants (СЛОВО) ----------------
# Golden: ru.wikipedia.org/wiki/Стрекозы § "Эволюция стрекозоподобных насекомых" (read 2027-01-01): "размах крыльев
# превышал 70 см, что делает их наиболее крупными из всех известных насекомых" (giant Permian relatives, Meganeuropsis).
R2 = """
Страна | | 0.16 | Country | strana
Встреча | | 0.09 | Meeting | vstrecha
Вдруг | | 0.07 | Suddenly | vdrug
Здравствуйте | здравствуй, здрасьте, здрасте | 0.07 | Hello | zdravstvuyte, zdravstvuite
Взгляд | | 0.06 | Gaze | vzglyad, look
Страх | | 0.05 | Fear | strakh
Страница | | 0.04 | Page | stranitsa
Стрела | | 0.04 | Arrow | strela
Спросить | спрашивать | 0.03 | To ask | sprosit
Взрыв | | 0.03 | Explosion | vzryv
Скрипка | | 0.03 | Violin | skripka
Сквозняк | | 0.025 | Draught | draft
Встать | вставать | 0.025 | To stand up | vstat
Взрослый | | 0.02 | Adult | grown-up, vzroslyy
Стройка | | 0.02 | Construction site | stroyka
Спрятать | прятать | 0.02 | To hide | sprjatat
Ствол | | 0.02 | Trunk | barrel, stvol
Вздох | | 0.02 | Sigh | vzdokh
Стресс | | 0.02 | Stress |
Штраф | | 0.02 | Fine | penalty, shtraf
Штрих | | 0.015 | Stroke | shtrikh
Шприц | | 0.015 | Syringe | shprits
Скрепка | | 0.015 | Paper clip | skrepka, paperclip
Вспомнить | вспоминать | 0.012 | To remember | vspomnit
Всплеск | | 0.012 | Splash | vsplesk
Стрекоза | | 0.0025 | Dragonfly | strekoza
Вспышка | | 0.012 | Flash | vspyshka
Сплав | | 0.01 | Alloy | splav
Структура | | 0.01 | Structure | struktura
Страус | | 0.01 | Ostrich | straus
Сдвиг | | 0.008 | Shift | sdvig
Скромный | | 0.008 | Modest | skromnyy
Скрыть | скрывать, скрытый | 0.008 | To hide | skryt
Схватить | хватать | 0.008 | To grab | skhvatit
Склад | | 0.008 | Warehouse | sklad
Склон | | 0.008 | Slope | sklon
Скважина | | 0.007 | Well | borehole, skvazhina
Шквал | | 0.006 | Squall | shkval
Кстати | | 0.006 | By the way | kstati
Мгновение | мгновенно | 0.006 | Moment | mgnovenie, instant
Мстить | месть | 0.005 | To take revenge | mstit
Псков | псковский | 0.005 | Pskov |
Втроём | втроем | 0.004 | Three together | vtroem
Вдвое | вдвоём, вдвоем | 0.004 | Twice | vdvoe
Вскоре | | 0.004 | Soon | vskore
Вздремнуть | | 0.004 | To doze off | vzdremnut
Сплетня | | 0.004 | Gossip | spletnya
Спринтер | спринт | 0.003 | Sprinter | sprint
Спрут | | 0.003 | Octopus | sprut, devilfish
Сглазить | | 0.003 | To jinx | sglazit
Шпроты | шпрота | 0.003 | Sprats | shproty
Штрудель | | 0.002 | Strudel | shtrudel
Штриховка | | 0.002 | Hatching | shtrikhovka
Штрафной | | 0.002 | Penalty | shtrafnoy
Смрад | | 0.002 | Stench | smrad
Вдребезги | | 0.0015 | To smithereens | vdrebezgi
Вскормить | | 0.001 | To nurse | vskormit
Встарь | | 0.001 | In olden days | vstar
Схрон | | 0.001 | Stash | skhron
Всмятку | | 0.001 | Soft-boiled | vsmyatku
Стручок | | 0.001 | Pod | struchok
Штрек | | 0.0008 | Drift (mining) | shtrek
Мстислав | | 0.0008 | Mstislav | mstislav
Взбрыкнуть | взбрыкивать | 0.0005 | To kick up | vzbryknut
Схолия | | 0.0003 | Scholium | scholion
Кшатрий | | 0.0003 | Kshatriya | kshatriya
Вгрызаться | | 0.0003 | To gnaw into | vgryzatsya
"""


# ---------------- d16r3 Tretyakov painting (КУЛЬТУРА) ----------------
# Golden: ru.wikipedia.org/wiki/Неравный_брак_(картина) § lead (read 2027-01-01): "За неё Академия наградила его
# званием профессора"; § "Версия Грибкова и Мудрогеля": "стоящий со скрещёнными руками в картине -- это сам В. В. Пукирев".
R3 = """
Три богатыря | богатыри | 0.2 | Three Bogatyrs | the bogatyrs, bogatyrs
Утро в сосновом лесу | медведи в лесу, три медведя, утро в лесу, мишки в лесу | 0.14 | Morning in a Pine Forest | three bears, bears in the forest
Чёрный квадрат | черный квадрат | 0.1 | Black Square | black suprematist square
Алёнушка | аленушка | 0.08 | Alyonushka | alenushka
Явление Христа народу | | 0.06 | The Appearance of Christ Before the People | appearance of christ
Грачи прилетели | | 0.05 | The Rooks Have Returned | the rooks have come back
Неизвестная | незнакомка | 0.04 | Unknown Woman | the stranger
Девочка с персиками | | 0.04 | Girl with Peaches |
Боярыня Морозова | | 0.03 | Boyarynya Morozova | boyarina morozova
Иван Грозный и сын его Иван | иван грозный убивает сына, иван грозный и его сын | 0.03 | Ivan the Terrible and His Son Ivan | ivan the terrible kills his son
Иван-царевич на Сером волке | иван царевич на сером волке | 0.025 | Tsarevich Ivan on the Grey Wolf | ivan tsarevich on the grey wolf
Купание красного коня | красный конь | 0.02 | The Bathing of a Red Horse | red horse
Не ждали | неждали, возвращение | 0.02 | They Did Not Expect Him | unexpected visitor, not expected
Утро стрелецкой казни | стрельцы | 0.02 | The Morning of the Streltsy Execution | streltsy
Княжна Тараканова | | 0.012 | Princess Tarakanova |
Рожь | | 0.01 | Rye |
Над вечным покоем | | 0.008 | Above Eternal Peace |
Золотая осень | | 0.008 | Golden Autumn |
Тройка | | 0.008 | Troika |
Демон сидящий | демон | 0.006 | The Seated Demon | demon
Крестный ход в Курской губернии | крестный ход | 0.006 | Religious Procession in Kursk Province | religious procession
Меншиков в Берёзове | меншиков в березове | 0.006 | Menshikov in Berezov |
Берёзовая роща | березовая роща | 0.004 | Birch Grove | the birch grove
Проводы покойника | | 0.004 | Seeing Off the Dead |
Охотники на привале | | 0.004 | Hunters at Rest |
Корабельная роща | | 0.004 | Ship Grove |
Владимирка | | 0.003 | The Vladimirka Road | vladimirka
Христос в пустыне | | 0.003 | Christ in the Wilderness |
Март | | 0.003 | March |
Неравный брак | | 0.0025 | The Unequal Marriage | unequal marriage, mismatched marriage
Чаепитие в Мытищах | чаепитие в мытищах | 0.002 | Tea Drinking in Mytishchi | tea party in mytishchi
Приезд гувернантки в купеческий дом | приезд гувернантки | 0.0015 | The Arrival of the Governess at a Merchant's House |
Опять двойка | | 0.001 | Failed Again | another failing grade
Заросший пруд | | 0.001 | The Overgrown Pond | overgrown pond
Московский дворик | | 0.005 | Moscow Courtyard | a moscow courtyard
Бабушкин сад | | 0.003 | Grandmother's Garden |
Неутешное горе | | 0.003 | Inconsolable Grief |
Вечерний звон | | 0.003 | Evening Bells |
Февральская лазурь | | 0.003 | February Azure |
Девушка, освещённая солнцем | девушка освещенная солнцем | 0.002 | Girl in the Sunlight |
Портрет Марии Лопухиной | лопухина | 0.002 | Portrait of Maria Lopukhina | maria lopukhina
Протодьякон | | 0.001 | The Protodeacon | protodeacon
Арест пропагандиста | | 0.001 | Arrest of a Propagandist |
Письмо с фронта | | 0.001 | Letter from the Front |
Мать партизана | | 0.0006 | Mother of a Partisan |
Мартовский снег | | 0.0005 | March Snow |
"""


# ---------------- d16r4 apple variety (ЕДА) ----------------
# Golden: ru.wikipedia.org/wiki/Ренет_Симиренко § Происхождение (read 2027-01-01): "Обнаружен помологом и садоводом
# Львом Симиренко в принадлежавших ему садах «Платонова хутора» вблизи села Млиева" (origin otherwise unknown).
R4 = """
Антоновка | антоновка обыкновенная | 0.22 | Antonovka |
Белый налив | папировка | 0.12 | White Transparent | belyi naliv, papirovka, white naliv
Гала | | 0.07 | Gala |
Гренни Смит | грэнни смит, гренни, грэнни | 0.07 | Granny Smith | granny
Голден Делишес | голден, золотой делишес, голден делишэс | 0.06 | Golden Delicious | golden
Ред Делишес | ред, красный делишес, ред делишэс | 0.05 | Red Delicious |
Джонатан | | 0.05 | Jonathan |
Фуджи | | 0.04 | Fuji |
Айдаред | | 0.04 | Idared |
Мелба | | 0.04 | McIntosh Melba | melba
Чемпион | шампион | 0.035 | Champion |
Мекинтош | макинтош, макинтош | 0.03 | McIntosh | mcintosh
Пепин шафранный | шафранный пепин, пепин | 0.025 | Saffron Pippin | pepin
Коричное полосатое | коричное | 0.025 | Cinnamon Striped | korichnoe
Уэлси | вэлси, велси | 0.015 | Wealthy | welsey
Пинк Леди | пинк леди крипс | 0.015 | Pink Lady | cripps pink
Мантет | | 0.012 | Manet | mantet
Бельфлёр-китайка | бельфлер китайка, бельфлёр китайка | 0.012 | Belle Fleur Kitayka |
Слава победителям | | 0.01 | Glory to the Victors |
Россошанское полосатое | россошанское | 0.01 | Rossoshanskoe Striped |
Орлик | | 0.01 | Orlik | orlik
Спартан | | 0.01 | Spartan |
Хани Крисп | медовый хруст, ханикрисп | 0.01 | Honeycrisp | honey crisp
Джонаголд | | 0.008 | Jonagold |
Флорина | | 0.008 | Florina |
Глостер | | 0.008 | Gloster |
Пинова | | 0.008 | Pinova |
Либерти | | 0.006 | Liberty |
Богатырь | | 0.006 | Bogatyr |
Кальвиль снежный | снежный кальвиль | 0.006 | Calville Snow | snow calville
Северный синап | синап северный | 0.006 | Northern Sinap | sinap
Штрейфлинг | штрифель, штрифлинг | 0.005 | Streifling | shtrifel
Медуница | | 0.005 | Medunitsa |
Мальт Багаевский | | 0.004 | Malt Bagaevsky |
Болотовское | | 0.004 | Bolotovskoe |
Жигулёвское | жигулевское | 0.004 | Zhigulevskoe |
Ауксис | | 0.003 | Auksis |
Лобо | | 0.003 | Lobo |
Аркад жёлтый | аркад желтый | 0.003 | Arkad Yellow |
Московское зимнее | | 0.003 | Moskovskoe Zimnee |
Пепин литовский | литовский пепин | 0.003 | Lithuanian Pippin |
Ренет Симиренко | семеренко, семиренко, симиренко, ренет симеренко, ренет | 0.0025 | Reinette Simirenko | simirenko, rennet simirenko
Розмарин белый | розмарин | 0.002 | White Rosemary Russet | rosemary
Джеромини | | 0.002 | Jeromine |
Кандиль синап | кандиль | 0.0015 | Kandil Sinap |
Ранетка | ранетки | 0.0015 | Ranetka | crabapple
Грушовка московская | грушовка | 0.001 | Grushovka Moskovskaya |
Бессемянка мичуринская | бессемянка | 0.0008 | Bessemyanka Michurinskaya | bessemyanka
Ренет Орлеанский | | 0.0005 | Orleans Reinette |
Пармен зимний золотой | пармен | 0.0003 | Winter Gold Parmene | parmen
"""


# ---------------- d16r5 something that can be double (ТО ЧТО) ----------------
# Golden: en.wikipedia.org/wiki/Binary_star § "Research findings" (read 2027-01-01): "approximately one third of the
# star systems in the Milky Way are binary or multiple".
R5 = """
Двойной подбородок | подбородок | 0.16 | Double chin | chin
Двойная жизнь | жизнь | 0.12 | Double life | life
Двойной агент | агент | 0.1 | Double agent | agent
Двойное гражданство | гражданство | 0.08 | Dual citizenship | citizenship, double citizenship
Двойной стандарт | стандарты, двойные стандарты | 0.07 | Double standard | standards, double standards
Двойное дно | дно | 0.06 | Double bottom | false bottom
Двойная порция | порция | 0.05 | Double portion | portion, double serving
Двойной эспрессо | эспрессо, двойной кофе, доппио | 0.04 | Double espresso | espresso, doppio
Двойная фамилия | фамилия | 0.04 | Double-barrelled surname | surname, double surname
Двойник | двойняшки, двойня | 0.04 | Lookalike | double, twin, doppelganger
Двойная сплошная | сплошная | 0.03 | Double solid line | solid line
Двойной удар | удар | 0.03 | Double blow | blow, double hit
Двойная радуга | радуга | 0.03 | Double rainbow | rainbow
Двойные окна | окна, стеклопакет, двойное окно | 0.03 | Double glazing | windows, double window
Двойной клик | клик, двойной щелчок | 0.025 | Double click | click
Двойное убийство | убийство | 0.02 | Double murder | murder, double homicide
Двойная игра | игра | 0.02 | Double game | game, double dealing
Двойной бургер | бургер, двойной чизбургер | 0.02 | Double burger | burger, double cheeseburger
Двойной виски | виски | 0.015 | Double whisky | whisky
Двойная спираль | спираль, днк | 0.015 | Double helix | helix, dna
Двойное отрицание | отрицание | 0.012 | Double negative | negation, double negation
Двойное зрение | диплопия | 0.01 | Double vision | diplopia
Двойная бухгалтерия | бухгалтерия | 0.01 | Double-entry bookkeeping | bookkeeping
Двойной нельсон | нельсон | 0.01 | Full nelson | double nelson
Двойное свидание | свидание | 0.01 | Double date | date
Двойная аутентификация | аутентификация, двухфакторная аутентификация | 0.01 | Two-factor authentication | authentication, 2fa
Двойной тариф | тариф | 0.008 | Double rate | rate, tariff
Двойное подчинение | подчинение | 0.008 | Dual subordination | subordination
Двойной перелом | перелом | 0.008 | Double fracture | fracture
Двойной слой | слой | 0.008 | Double layer | layer
Двойная мораль | мораль | 0.008 | Double standard of morality | morality
Двойной шов | шов | 0.006 | Double seam | seam
Двойная система | система | 0.006 | Double system | system
Двойной рекорд | рекорд | 0.005 | Double record | record
Двойное лезвие | лезвие | 0.005 | Double blade | blade
Двойное предательство | предательство | 0.004 | Double betrayal | betrayal
Двойной дриблинг | дриблинг | 0.004 | Double dribble | dribble
Двойной прыжок | прыжок | 0.003 | Double jump | jump
Двойное сальто | сальто, двойной сальто | 0.003 | Double somersault | somersault
Двойная звезда | двойные звёзды, двойные звезды | 0.0025 | Binary star | double star, binary stars
Двойной аксель | аксель | 0.002 | Double axel | axel
Двойной обгон | обгон | 0.0015 | Double overtaking | overtaking
Двойная монархия | монархия | 0.001 | Dual monarchy | monarchy
Двойственный союз | двойной альянс, союз | 0.0005 | Dual Alliance | alliance
"""


# ---------------- d16r6 Olympic sport (СПОРТ) ----------------
# Golden: en.wikipedia.org/wiki/Tug_of_war_at_the_1908_Summer_Olympics § Results/Quarterfinals (read 2027-01-01):
# "the United States delegation protested against the footwear worn by the Liverpool police ... The protest was
# dismissed, and the Americans withdrew in disgust." Tug of war was held at the Games of 1900, 1904, 1908, 1912, 1920.
R6 = """
Футбол | | 0.17 | Football | soccer
Плавание | | 0.09 | Swimming |
Баскетбол | | 0.08 | Basketball |
Лёгкая атлетика | легкая атлетика, бег | 0.07 | Athletics | track and field, running
Хоккей | хоккей с шайбой | 0.07 | Ice hockey | hockey
Гимнастика | спортивная гимнастика | 0.05 | Gymnastics |
Теннис | большой теннис | 0.04 | Tennis |
Волейбол | | 0.04 | Volleyball |
Бокс | | 0.04 | Boxing |
Фигурное катание | | 0.04 | Figure skating |
Лыжные гонки | лыжи | 0.03 | Cross-country skiing | skiing
Биатлон | | 0.03 | Biathlon |
Фехтование | | 0.03 | Fencing |
Борьба | вольная борьба, греко-римская борьба | 0.025 | Wrestling |
Дзюдо | | 0.025 | Judo |
Тяжёлая атлетика | тяжелая атлетика, штанга | 0.025 | Weightlifting |
Гребля | академическая гребля | 0.02 | Rowing |
Стрельба | пулевая стрельба | 0.02 | Shooting |
Конный спорт | | 0.02 | Equestrian |
Велоспорт | велогонки, велосипедный спорт | 0.02 | Cycling |
Бадминтон | | 0.02 | Badminton |
Гольф | | 0.015 | Golf |
Регби | | 0.015 | Rugby |
Керлинг | | 0.015 | Curling |
Сноуборд | | 0.015 | Snowboarding | snowboard
Горнолыжный спорт | горные лыжи | 0.012 | Alpine skiing |
Прыжки с трамплина | | 0.012 | Ski jumping |
Бобслей | | 0.012 | Bobsleigh | bobsled
Скелетон | | 0.01 | Skeleton |
Санный спорт | санки, луж | 0.01 | Luge |
Шорт-трек | шорт трек | 0.01 | Short track |
Конькобежный спорт | бег на коньках | 0.01 | Speed skating |
Прыжки в воду | | 0.01 | Diving |
Водное поло | | 0.01 | Water polo |
Синхронное плавание | артистическое плавание | 0.01 | Synchronised swimming | artistic swimming
Настольный теннис | пинг-понг, пинг понг | 0.01 | Table tennis | ping pong
Гандбол | | 0.01 | Handball |
Хоккей на траве | | 0.008 | Field hockey |
Тхэквондо | | 0.008 | Taekwondo |
Парусный спорт | яхтинг | 0.008 | Sailing |
Современное пятиборье | пятиборье | 0.008 | Modern pentathlon |
Триатлон | | 0.008 | Triathlon |
Карате | | 0.006 | Karate |
Скалолазание | | 0.006 | Sport climbing | climbing
Сёрфинг | серфинг | 0.006 | Surfing |
Скейтбординг | скейт | 0.006 | Skateboarding | skateboard
Брейк-данс | брейкинг, брейк данс | 0.005 | Breaking | breakdance
Лыжное двоеборье | двоеборье | 0.005 | Nordic combined |
Бейсбол | | 0.005 | Baseball |
Софтбол | | 0.004 | Softball |
Гребной слалом | каякинг, гребля на байдарках | 0.004 | Canoe slalom | canoeing
Фристайл | лыжная акробатика | 0.004 | Freestyle skiing |
Трамплин | батут, прыжки на батуте | 0.003 | Trampolining | trampoline
Крикет | | 0.003 | Cricket |
Поло | | 0.003 | Polo |
Лакросс | | 0.002 | Lacrosse |
Крокет | | 0.002 | Croquet |
Перетягивание каната | канат | 0.0025 | Tug of war | tug-of-war
Пелота | баскская пелота | 0.001 | Basque pelota | pelota
Ракетс | | 0.0008 | Rackets |
Военный патруль | | 0.0008 | Military patrol |
Стрельба по живым голубям | | 0.0005 | Live pigeon shooting |
Плавание с препятствиями | | 0.0004 | Obstacle swimming |
Ныряние на дальность | | 0.0003 | Plunge for distance |
Джё-де-пом | жё де пом, большой теннис в зале | 0.0003 | Jeu de paume | real tennis
"""


# ---------------- d16r7 Russian folk craft (РОССИЯ) ----------------
# Golden: ru.wikipedia.org/wiki/Каслинский_павильон § "Парижская выставка 1900 года" (read 2027-01-01): павильон получил
# «гран-при «Хрустальный глобус» и Большую золотую медаль выставки»; the craft is Каслинское художественное литьё (Kasli, Урал).
R7 = """
Гжель | гжельская керамика, гжельская роспись | 0.22 | Gzhel | gzhel ceramics
Хохлома | хохломская роспись | 0.2 | Khokhloma | khokhloma painting
Жостово | жостовская роспись, жостовские подносы | 0.09 | Zhostovo | zhostovo painting
Палех | палехская роспись, палехская миниатюра | 0.08 | Palekh | palekh miniature
Городец | городецкая роспись | 0.07 | Gorodets | gorodets painting
Дымково | дымковская игрушка | 0.06 | Dymkovo | dymkovo toy
Матрёшка | матрешка, семёновская матрёшка, семеновская матрешка | 0.05 | Matryoshka | matrioshka, nesting doll
Павловопосадские платки | павлово-посадские платки, павловопосадский платок, павловский посад | 0.05 | Pavlovo Posad shawls | pavlovsky posad shawl
Федоскино | федоскинская миниатюра | 0.03 | Fedoskino | fedoskino miniature
Вологодские кружева | вологодское кружево | 0.03 | Vologda lace | vologda lacework
Тульские самовары | тульский самовар | 0.025 | Tula samovars | tula samovar
Оренбургские платки | оренбургский пуховый платок, оренбургский платок | 0.02 | Orenburg shawls | orenburg down shawl
Филимоновская игрушка | филимоново | 0.02 | Filimonovo toy | filimonovo
Мстёра | мстера, мстёрская вышивка | 0.015 | Mstyora | mstera
Каргополье | каргопольская игрушка, каргополь | 0.015 | Kargopol | kargopol toy
Холуй | холуйская миниатюра | 0.012 | Kholui | kholui miniature
Богородская игрушка | богородская резьба | 0.012 | Bogorodskoye carving | bogorodskoye toy
Елецкие кружева | елецкое кружево | 0.01 | Yelets lace | yelets lacework
Хотьковская резьба | хотьково | 0.01 | Khotkovo carving | khotkovo
Ростовская финифть | финифть | 0.01 | Rostov enamel | rostov finift
Гусевской хрусталь | гусь хрустальный, гусевской хрусталь | 0.01 | Gus-Khrustalny crystal | gus crystal
Тагильская роспись | нижнетагильские подносы, тагильские подносы | 0.01 | Nizhny Tagil tray painting | tagil trays
Мезенская роспись | мезень | 0.008 | Mezen painting | mezen
Великоустюжское черневое серебро | великоустюгское серебро, черневое серебро | 0.008 | Veliky Ustyug niello silver | niello silver
Торжокское золотое шитьё | торжокское шитьё, золотное шитьё | 0.005 | Torzhok gold embroidery | torzhok embroidery
Холмогорская резьба по кости | холмогорская кость, холмогоры | 0.005 | Kholmogory bone carving | kholmogory carving
Скопинская керамика | скопинская игрушка | 0.004 | Skopin ceramics | skopin pottery
Абрамцево-Кудринская резьба | абрамцево кудринская резьба | 0.003 | Abramtsevo-Kudrino carving |
Кубачинское серебро | кубачи | 0.003 | Kubachi silver | kubachi
Шемогодская резьба | шемогодская береста, резьба по бересте | 0.003 | Shemogodsky birch bark carving | birch bark carving
Борецкая роспись | борецкая | 0.002 | Boretsk painting |
Каслинское литьё | каслинское чугунное литьё, каслинское художественное литьё, касли | 0.0025 | Kasli cast iron | kasli casting, kasli ironwork
Пермогорская роспись | пермогорье | 0.0015 | Permogorye painting |
Вятская игрушка | дымка | 0.0015 | Vyatka toy |
Вязниковская миниатюра | вязники | 0.0012 | Vyazniki miniature |
Ярославская майолика | ярославская керамика | 0.001 | Yaroslavl majolica |
Сольвычегодская эмаль | сольвычегодская финифть | 0.001 | Solvychegodsk enamel |
Тобольская резьба по кости | тобольская кость | 0.0008 | Tobolsk bone carving |
Шенкурская роспись | шенкурск | 0.0006 | Shenkursk painting |
Хлудневская керамика | хлуднево | 0.0005 | Khludnevo ceramics |
Гороховецкая вышивка | гороховец, золотое шитье гороховца | 0.0004 | Gorokhovets embroidery | gorokhovets
"""


C1 = """
Разуваются | разуться, снимают обувь, снять обувь, снимаем обувь, разуваюсь, разуваемся | 0.28 | Take off their shoes | take shoes off, remove shoes
Моют руки | помыть руки, мытьё рук, мою руки | 0.17 | Wash their hands | wash hands
Переодеваются | переодеться, переодеваюсь, переодеваемся, снимают одежду | 0.11 | Change clothes | get changed, change
Включают свет | включить свет | 0.05 | Turn on the light | switch on the light, turn the lights on
Идут на кухню | кухня, идут на кухню есть, идут есть | 0.05 | Go to the kitchen | kitchen
Едят | ужинают, ужин, кушают, перекусывают | 0.06 | Eat | have dinner, eat dinner
Здороваются | здороваться, говорят привет, кричат я дома | 0.04 | Say hello | greet, say i'm home
Обнимают близких | обнимаются, обнимают | 0.02 | Hug their family | hug
Принимают душ | душ, идут в душ, моются | 0.03 | Take a shower | shower
Кормят кота | кормят кошку, кормят животных, кормят питомца | 0.03 | Feed the cat | feed the pet
Выдыхают | выдыхаться, расслабляются, отдыхают | 0.03 | Exhale | relax, rest
Ставят чайник | чай, пьют чай, ставят чайник | 0.025 | Put the kettle on | make tea
Закрывают дверь | закрывают дверь на замок, закрыть дверь | 0.015 | Lock the door | close the door
Вешают куртку | вешают одежду, снимают куртку, раздеваются | 0.02 | Hang up their coat | take off their coat
Идут в туалет | туалет | 0.015 | Go to the toilet | use the toilet
Включают телевизор | телевизор, включают тв | 0.015 | Turn on the TV | tv
Проверяют телефон | смотрят телефон | 0.008 | Check their phone |
Включают компьютер | компьютер | 0.006 | Turn on the computer |
Открывают окно | проветривают | 0.006 | Open a window | air the room
Ложатся на диван | диван, садятся на диван | 0.008 | Lie on the sofa | sofa, couch
Звонят маме | звонят родителям | 0.004 | Call mum |
Открывают холодильник | холодильник | 0.015 | Open the fridge | fridge
Надевают тапочки | тапочки | 0.02 | Put on slippers | slippers
Гладят кота | гладят собаку | 0.004 | Pet the cat |
Снимают макияж | смывают макияж | 0.003 | Remove make-up | take off make-up
Разбирают сумки | разбирают покупки | 0.004 | Unpack the bags | unpack the shopping
Ложатся спать | спать, засыпают | 0.003 | Go to bed | sleep
Играют с детьми | | 0.003 | Play with the children |
Занимаются спортом | | 0.002 | Exercise |
Молятся | | 0.001 | Pray |
"""

C2 = """
Доктор Айболит | айболит | 0.2 | Doctor Aibolit | aibolit, doctor dolittle
Мойдодыр | | 0.14 | Moidodyr |
Муха-Цокотуха | муха цокотуха, цокотуха | 0.16 | Mukha-Tsokotukha | fly tsokotukha, the buzzing fly
Тараканище | | 0.12 | The Giant Cockroach | tarakanische, cockroach
Краденое солнце | | 0.07 | The Stolen Sun |
Федорино горе | федорино | 0.08 | Fedora's Woe | fedorino gore
Телефон | | 0.05 | The Telephone |
Бармалей | | 0.04 | Barmaley |
Путаница | | 0.03 | Confusion | putanitsa
Чудо-дерево | чудо дерево | 0.02 | The Miracle Tree | wonder tree
Крокодил | | 0.015 | The Crocodile |
Бибигон | приключения бибигона | 0.015 | Bibigon |
Топтыгин и лиса | | 0.008 | Toptygin and the Fox |
Цыплёнок | цыпленок | 0.008 | The Chick |
Айболит и воробей | | 0.004 | Aibolit and the Sparrow |
Одолеем Бармалея | | 0.01 | We Shall Defeat Barmaley |
Ёлка | елка | 0.006 | The Christmas Tree |
Так и не так | | 0.004 | Right and Wrong |
Закаляка | | 0.004 | Zakalyaka |
Мурочка | | 0.003 | Murochka |
Лимпопо | | 0.01 | Limpopo |
Радость | | 0.003 | Joy |
Свинки | | 0.002 | The Piglets |
Вавилонская башня | | 0.001 | The Tower of Babel |
"""

C3 = """
Ноутбук | лэптоп | 0.17 | Laptop | notebook
Компьютер | комп, пк, системный блок | 0.14 | Computer | pc
Ручка | ручки, шариковая ручка | 0.12 | Pen | pens
Лампа | настольная лампа, светильник | 0.08 | Lamp | desk lamp
Монитор | экран | 0.06 | Monitor | screen
Бумаги | бумага, документы, бумажки, листы | 0.06 | Papers | paper, documents, sheets
Тетрадь | тетради | 0.04 | Notebook | exercise book
Карандаш | карандаши | 0.04 | Pencil | pencils
Кружка | чашка, кофе, чай | 0.04 | Mug | cup, coffee
Мышь | компьютерная мышь, мышка | 0.04 | Mouse | computer mouse
Клавиатура | | 0.04 | Keyboard |
Книги | книга | 0.035 | Books | book
Телефон | смартфон, мобильник | 0.03 | Phone | smartphone
Блокнот | ежедневник, органайзер | 0.025 | Notepad | diary, planner
Календарь | | 0.02 | Calendar |
Степлер | | 0.012 | Stapler |
Скрепки | скрепка | 0.012 | Paper clips | paperclips
Линейка | | 0.012 | Ruler |
Ластик | стёрка, стерка | 0.01 | Eraser | rubber
Папка | папки | 0.012 | Folder | folders
Ножницы | | 0.008 | Scissors |
Калькулятор | | 0.008 | Calculator |
Стикеры | наклейки, записки | 0.008 | Sticky notes | post-it
Подставка для ручек | стакан для ручек, карандашница | 0.008 | Pen holder | pen pot
Рамка с фото | фото, фотография, фоторамка | 0.008 | Photo frame | photo
Цветок | цветы, растение, кактус | 0.008 | Flower | plant, cactus, flowers
Наушники | | 0.008 | Headphones | earphones
Очки | | 0.005 | Glasses |
Принтер | | 0.004 | Printer |
Точилка | | 0.004 | Pencil sharpener | sharpener
Глобус | | 0.003 | Globe |
Сувенир | сувениры, игрушка | 0.004 | Souvenir | toy
Зарядка | зарядное устройство | 0.004 | Charger |
Пыль | | 0.003 | Dust |
Еда | печенье, конфеты | 0.003 | Food | cookies, sweets
Мусор | | 0.002 | Rubbish | trash
"""

C4 = """
Котлеты | котлета | 0.28 | Meat patties | cutlets, patties, rissoles
Пельмени | пельмень | 0.15 | Pelmeni | dumplings
Голубцы | голубец | 0.08 | Stuffed cabbage rolls | cabbage rolls, golubtsy
Тефтели | тефтеля | 0.06 | Meatballs | teftely
Макароны по-флотски | макароны по флотски | 0.06 | Navy-style pasta | navy pasta
Фрикадельки | | 0.04 | Frikadelki | meatballs in soup
Лазанья | | 0.04 | Lasagne | lasagna
Болоньезе | спагетти болоньезе, соус болоньезе, паста болоньезе | 0.035 | Bolognese | spaghetti bolognese
Манты | | 0.03 | Manti |
Хинкали | | 0.02 | Khinkali |
Чебуреки | чебурек | 0.02 | Chebureki | chebureks
Люля-кебаб | люля кебаб, люля | 0.02 | Lula kebab | lyulya kebab
Фаршированные перцы | перцы фаршированные, фаршированный перец | 0.02 | Stuffed peppers | stuffed pepper
Бургер | гамбургер, бургеры | 0.02 | Burger | hamburger
Запеканка | | 0.015 | Casserole | bake
Ленивые голубцы | | 0.012 | Lazy cabbage rolls |
Беляши | беляш | 0.012 | Belyashi |
Зразы | | 0.01 | Zrazy |
Мясной рулет | рулет, рулет с яйцом | 0.01 | Meatloaf | meat roll
Пирожки | пирожок | 0.01 | Pirozhki | pies
Биточки | | 0.008 | Bitochki | meat rissoles
Шаурма | шаверма | 0.006 | Shawarma |
Долма | | 0.006 | Dolma |
Тако | буррито | 0.006 | Tacos | burrito
Кебаб | | 0.006 | Kebab |
Кабачки фаршированные | фаршированные кабачки | 0.005 | Stuffed zucchini |
Мусака | | 0.005 | Moussaka |
Кюфта | кёфте, кофта | 0.004 | Kofta | kofte
Паштет | | 0.003 | Pate | pâté
Колбаса | сосиски | 0.003 | Sausage | sausages
Чили кон карне | чили | 0.002 | Chili con carne | chili
Колдуны | | 0.002 | Kolduny |
"""

C5 = """
Телефон | смартфон, мобильник, мобильный | 0.22 | Phone | telephone, mobile
Колокольчик | колокольчики, бубенцы, бубенчик | 0.14 | Bell | little bell, bells, bell
Будильник | | 0.12 | Alarm clock | alarm
Звонок | дверной звонок, школьный звонок, домофон | 0.08 | Doorbell | school bell
Колокол | колокола | 0.05 | Church bell | bell tower
Монеты | мелочь, монетка, монета | 0.05 | Coins | change, coin
Ключи | связка ключей, ключ | 0.04 | Keys | key
Посуда | тарелки, ложки, вилки, ложка | 0.04 | Dishes | cutlery, spoons
Бокалы | бокал, стаканы, хрусталь, стекло | 0.04 | Glasses | crystal, glass
В ушах | уши, ухо, тиннитус | 0.03 | Ears | tinnitus, ringing in ears
Комар | комары, мошка | 0.03 | Mosquito | mosquitoes
Тишина | звенящая тишина | 0.03 | Silence | ringing silence
Цепь | цепи, цепочка, цепочки | 0.025 | Chain | chains
Трамвай | | 0.02 | Tram | streetcar
Струна | струны, гитара | 0.02 | String | strings, guitar
Ручей | | 0.012 | Brook | stream
Голос | голоса, смех | 0.012 | Voice | laughter
Капель | капли, сосульки | 0.01 | Dripping | icicles
Велосипед | велосипедный звонок | 0.01 | Bicycle |
Шпоры | | 0.008 | Spurs |
Лёд | лед | 0.006 | Ice |
Сабли | шпаги, мечи, оружие | 0.006 | Sabres | swords
Украшения | браслеты, серьги, браслет | 0.006 | Jewellery | bracelets, earrings
Кастрюли | крышка, крышки | 0.005 | Pots | lids
Музыкальная шкатулка | шкатулка | 0.004 | Music box |
Лифт | | 0.003 | Lift | elevator
Воздух | | 0.003 | Air |
Мороз | морозный воздух | 0.002 | Frost | frosty air
Треугольник | | 0.002 | Triangle |
Камертон | | 0.001 | Tuning fork |
"""

C6 = """
Группа крови | группа крови на рукаве | 0.15 | Blood Type | a blood group
Звезда по имени Солнце | звезда по имени солнце | 0.14 | A Star Called the Sun | star called sun
Пачка сигарет | пачка сигарет | 0.12 | A Pack of Cigarettes | pack of cigarettes
Мы ждём перемен | перемен, хочу перемен, мы ждем перемен, перемен! | 0.1 | We Are Waiting for Change | changes, we wait for changes
Кукушка | | 0.05 | The Cuckoo | cuckoo
Спокойная ночь | | 0.04 | Good Night | quiet night
Закрой за мной дверь, я ухожу | закрой за мной дверь | 0.03 | Close the Door Behind Me, I'm Leaving | close the door behind me
Последний герой | | 0.03 | The Last Hero |
Восьмиклассница | | 0.025 | Eighth-grader | eighth grader
Мама, мы все сошли с ума | мама мы все сошли с ума | 0.02 | Mama, We Are All Going Crazy | mama we all went mad
Попробуй спеть вместе со мной | | 0.02 | Try Singing Along With Me |
Камчатка | | 0.02 | Kamchatka |
Алюминиевые огурцы | | 0.012 | Aluminium Cucumbers | aluminum cucumbers
Дождь для нас | | 0.01 | Rain for Us |
Сосны | | 0.008 | Pines |
Бошетунмай | | 0.008 | Bochetunmay |
Транквилизатор | | 0.008 | Tranquilizer |
Троллейбус | | 0.008 | Trolleybus |
Дерево | | 0.008 | The Tree | tree
Электричка | | 0.008 | Suburban Train | commuter train
Война | | 0.008 | War |
Апрель | | 0.006 | April |
Кончится лето | | 0.008 | Summer Will End |
Печаль | | 0.006 | Sadness |
Следи за собой | | 0.006 | Take Care of Yourself |
Красно-жёлтые дни | красно жёлтые дни, красно желтые дни | 0.006 | Red-Yellow Days |
Видели ночь | | 0.006 | We Saw the Night |
Это не любовь | | 0.006 | It Is Not Love |
Бездельник | | 0.004 | Idler |
Нам с тобой | | 0.004 | For You and Me |
Не смейся | | 0.003 | Don't Laugh |
Гороскоп | | 0.003 | Horoscope |
Мои друзья | | 0.003 | My Friends |
Успокой меня | | 0.003 | Calm Me Down |
"""

C7 = """
Владимир | | 0.2 | Vladimir |
Суздаль | | 0.2 | Suzdal |
Сергиев Посад | сергиев-посад, загорск, лавра | 0.12 | Sergiyev Posad | sergiev posad
Ярославль | | 0.09 | Yaroslavl |
Кострома | | 0.08 | Kostroma |
Ростов Великий | ростов, ростов ярославский | 0.08 | Rostov the Great | rostov
Переславль-Залесский | переславль залесский, переславль | 0.06 | Pereslavl-Zalessky | pereslavl
Иваново | | 0.05 | Ivanovo |
Углич | | 0.025 | Uglich |
Александров | александровская слобода | 0.02 | Alexandrov |
Юрьев-Польский | юрьев польский | 0.012 | Yuryev-Polsky | yuriev-polsky
Плёс | плес | 0.012 | Plyos | ples
Палех | | 0.01 | Palekh |
Гороховец | | 0.008 | Gorokhovets |
Рыбинск | | 0.008 | Rybinsk |
Мышкин | | 0.006 | Myshkin |
Муром | | 0.006 | Murom |
Тутаев | романов-борисоглебск | 0.005 | Tutayev |
Гусь-Хрустальный | гусь хрустальный | 0.005 | Gus-Khrustalny |
Шуя | | 0.004 | Shuya |
Кинешма | | 0.004 | Kineshma |
Вязники | | 0.004 | Vyazniki |
Мстёра | мстера | 0.003 | Mstyora |
Боголюбово | | 0.003 | Bogolyubovo |
Калязин | | 0.003 | Kalyazin |
Любим | | 0.002 | Lyubim |
Городец | | 0.002 | Gorodets |
Москва | | 0.015 | Moscow |
Нижний Новгород | | 0.01 | Nizhny Novgorod |
"""


ONE_WORD = "название из одного слова, а нужно из двух и более"
C_WHY = {k: ONE_WORD for k in ["россия", "китай", "франция", "германия", "италия", "испания", "япония", "украина", "индия", "бразилия", "канада", "египет"]}
EN_C_WHY = {k: "the name is a single word, two or more are needed" for k in ["russia", "china", "france", "germany", "italy", "spain", "japan", "ukraine", "india", "brazil", "canada", "egypt"]}
C_WHY["европа"] = "это часть света, а не страна"
EN_C_WHY["europe"] = "it is a continent, not a country"
C_WHY["нью-йорк"] = "это город, а не страна"
EN_C_WHY["new york"] = "it is a city, not a country"

TWO_CONS = "начинается только с двух согласных, а нужно три"
W_WHY = {"шторм": TWO_CONS, "мгла": TWO_CONS, "красный": TWO_CONS, "звезда": TWO_CONS, "трава": TWO_CONS, "квартира": TWO_CONS,
         "мама": "начинается с согласной и гласной", "ручка": "начинается с согласной и гласной"}
EN_W_WHY = {"shtorm": "starts with only two consonants, three are needed", "mgla": "starts with only two consonants, three are needed",
            "krasny": "starts with only two consonants, three are needed", "zvezda": "starts with only two consonants, three are needed",
            "mama": "starts with a consonant and a vowel", "ruchka": "starts with a consonant and a vowel"}

ART_WHY = {
    "бурлаки на волге": "картина хранится в Русском музее",
    "последний день помпеи": "картина хранится в Русском музее",
    "девятый вал": "картина хранится в Феодосии, не в Третьяковской галерее",
    "запорожцы пишут письмо турецкому султану": "картина хранится в Русском музее",
    "мона лиза": "картина хранится в Лувре",
    "сикстинская мадонна": "картина хранится в Дрездене",
    "звёздная ночь": "это картина Ван Гога, она в Нью-Йорке",
    "чёрный квадрат малевича": "",
}
del ART_WHY["чёрный квадрат малевича"]
EN_ART_WHY = {
    "barge haulers on the volga": "the painting is in the Russian Museum",
    "the last day of pompeii": "the painting is in the Russian Museum",
    "the ninth wave": "the painting is in Feodosia, not the Tretyakov Gallery",
    "mona lisa": "the painting is in the Louvre",
    "the sistine madonna": "the painting is in Dresden",
    "the starry night": "a painting by Van Gogh, held in New York",
}

APPLE_WHY = {"зелёное": "это цвет, а не сорт", "красное": "это цвет, а не сорт", "жёлтое": "это цвет, а не сорт",
             "польское": "это страна, а не сорт", "китайское": "это страна, а не сорт", "груша": "это другой плод",
             "яблоко": "нужен конкретный сорт, а не само слово"}
EN_APPLE_WHY = {"green": "a colour, not a variety", "red": "a colour, not a variety", "yellow": "a colour, not a variety",
                "polish": "a country, not a variety", "pear": "a different fruit", "apple": "a specific variety is needed"}

DBL_WHY = {"одинарный": "это противоположность двойному", "одинарная": "это противоположность двойному",
           "тройной": "это тройной, а не двойной", "двойка": "это цифра или оценка, а не то, что бывает двойным",
           "два": "нужно назвать предмет или выражение"}
EN_DBL_WHY = {"single": "that is the opposite", "triple": "triple is not double", "two": "name a thing or a phrase"}

SPORT_WHY = {"шахматы": "шахматные олимпиады не входят в программу Олимпийских игр",
             "хоккей с мячом": "в программе Игр был только показательным видом",
             "бэнди": "в программе Игр был только показательным видом",
             "сумо": "в программе Олимпийских игр его не было",
             "киберспорт": "в программе Олимпийских игр его не было",
             "пейнтбол": "в программе Олимпийских игр его не было",
             "боулинг": "в программе Олимпийских игр его не было",
             "бильярд": "в программе Олимпийских игр его не было"}
EN_SPORT_WHY = {"chess": "chess olympiads are separate from the Olympic Games programme",
                "bandy": "it was only a demonstration sport at the Games",
                "sumo": "it has never been on the Olympic programme", "esports": "it has never been on the Olympic programme",
                "paintball": "it has never been on the Olympic programme", "bowling": "it has never been on the Olympic programme",
                "billiards": "it has never been on the Olympic programme"}

CRAFT_WHY = {"мейсенский фарфор": "это немецкий промысел", "мурано": "это итальянский промысел", "делфтский фарфор": "это нидерландский промысел",
             "вышивка": "это общий вид рукоделия без привязки к месту", "вязание": "это общий вид рукоделия без привязки к месту",
             "резьба по дереву": "нужен промысел, связанный с конкретным местом", "керамика": "нужен промысел, связанный с конкретным местом",
             "оригами": "это японское искусство"}
EN_CRAFT_WHY = {"meissen porcelain": "a German craft", "murano glass": "an Italian craft", "delft porcelain": "a Dutch craft",
                "embroidery": "a general craft with no single place", "knitting": "a general craft with no single place",
                "wood carving": "a craft tied to a specific place is needed", "pottery": "a craft tied to a specific place is needed",
                "origami": "a Japanese art"}

R1 = fit(R1, 0.2)
R2 = fit(R2, 0.2)
R3 = fit(R3, 0.2)
R4 = fit(R4, 0.2)
R5 = fit(R5, 0.2)
R6 = fit(R6, 0.2)
R7 = fit(R7, 0.2)

rare = [
    prompt("d16r1", "Назовите страну, название которой состоит из двух и более слов", "Краткое название по-русски; слова через дефис тоже считаются",
           ["страна", "государство", "республика"], R1, 0.0005, list(C_WHY),
           {"c": "Сент-Китс и Невис", "why": "самое маленькое суверенное государство Западного полушария и по площади, и по населению"},
           hint="Засчитывать суверенные и общепризнанные государства, официальное или обиходное название которых состоит из двух и более слов, в том числе через дефис или союз «и» (Шри-Ланка, Тринидад и Тобаго, США). Страны с названием из одного слова (Россия, Франция) не засчитывать. Крым и оккупированные территории не засчитывать: по международному праву это территория Украины.",
           why=C_WHY,
           en={"text": "Name a country whose name has two or more words", "note": "Short name in Russian; hyphenated words also count",
               "hint": "Count sovereign, generally recognised states whose official or everyday name is two or more words, including hyphenated ones or with 'and' (Sri Lanka, Trinidad and Tobago, USA). Countries with a one-word name (Russia, France) do not count. Crimea and occupied territories do not count: under international law they are Ukrainian territory.",
               "strip": "country, state, republic, the", "reject": ", ".join(EN_C_WHY), "why": EN_C_WHY,
               "golden": "the smallest sovereign state in the Western Hemisphere, in both area and population"}),
    prompt("d16r2", "Назовите слово, которое начинается с трёх согласных букв", "Русское слово; «ь» и «ъ» не считаются",
           ["слово"], R2, 0.0005, list(W_WHY),
           {"c": "Стрекоза", "why": "её древние родственники из пермского периода были крупнейшими насекомыми за всю историю: размах крыльев превышал 70 см"},
           hint="Засчитывать любое существующее русское слово (нарицательное или имя собственное, любая форма), у которого первые три буквы согласные (страна, взгляд, Псков, здравствуйте). Ь и Ъ согласными не считаются. Слова, которые начинаются с двух согласных и гласной, не засчитывать. Принимать любое настоящее слово с такой формой, а не только слова из списка.",
           why=W_WHY,
           en={"text": "Name a word that starts with three consonant letters", "note": "A Russian word; the soft and hard signs do not count",
               "hint": "Count any real Russian word (common or proper noun, any form) whose first three letters are consonants (strana, vzglyad, Pskov). The soft and hard signs are not consonants. Words that start with two consonants and a vowel do not count. Accept any real word of this shape, not only those on a list.",
               "strip": "word, the", "reject": ", ".join(EN_W_WHY), "why": EN_W_WHY,
               "golden": "its ancient Permian relatives were the largest insects ever known, with wingspans over 70 cm"}),
    prompt("d16r3", "Назовите картину из Третьяковской галереи", "Из собрания галереи, включая Новую Третьяковку",
           ["картина", "картина из третьяковки"], R3, 0.0005, list(ART_WHY),
           {"c": "Неравный брак", "why": "за неё Академия присвоила Пукиреву звание профессора, а по одной из версий шафер со скрещёнными руками на ней сам художник"},
           hint="Засчитывать картины, которые находятся в собрании Третьяковской галереи (Лаврушинский переулок и Новая Третьяковка на Крымском Валу), в том числе авангард и советскую живопись. Картины из Русского музея, Эрмитажа, Пушкинского музея и зарубежных музеев не засчитывать.",
           why=ART_WHY,
           en={"text": "Name a painting from the Tretyakov Gallery", "note": "From the gallery's collection, including the New Tretyakov",
               "hint": "Count paintings held in the Tretyakov Gallery collection (Lavrushinsky Lane and the New Tretyakov on Krymsky Val), including avant-garde and Soviet painting. Paintings from the Russian Museum, the Hermitage, the Pushkin Museum and museums abroad do not count.",
               "strip": "painting, picture, the", "reject": ", ".join(EN_ART_WHY), "why": EN_ART_WHY,
               "golden": "the Academy made Pukirev a professor for it, and by one account the best man with crossed arms is the painter himself"}),
    prompt("d16r4", "Назовите сорт яблок", "Сорт, а не цвет или страна", ["сорт", "яблоки", "яблоко", "сорт яблок"], R4, 0.0005, list(APPLE_WHY),
           {"c": "Ренет Симиренко", "why": "его нашёл в своих садах Лев Симиренко близ села Млиева в Украине; происхождение сорта остаётся неизвестным"},
           hint="Засчитывать названия сортов яблок: народные и селекционные, русские, украинские и зарубежные, в том числе столовые и ранетки-сорта. Цвета, страны и названия плодов (груша) не засчитывать. Синонимы сорта (Белый налив = Папировка, Симиренко = Семеренко) засчитывать.",
           why=APPLE_WHY,
           en={"text": "Name an apple variety", "note": "A variety, not a colour or a country",
               "hint": "Count apple variety names: folk and bred, Russian, Ukrainian and foreign. Colours, countries and other fruit (pear) do not count. Synonyms of one variety (White Transparent = Papirovka) count.",
               "strip": "apple, apples, variety, the", "reject": ", ".join(EN_APPLE_WHY), "why": EN_APPLE_WHY,
               "golden": "it was found by Lev Simirenko in his orchards near Mliiv in Ukraine; its true origin is unknown"}),
    prompt("d16r5", "Назовите то, что бывает двойным", "Предмет, явление или устойчивое выражение",
           ["двойной", "двойная", "двойное", "двойные", "бывает двойным"], R5, 0.0005, list(DBL_WHY),
           {"c": "Двойная звезда", "why": "примерно треть звёздных систем Млечного Пути двойные или кратные: Солнце среди них скорее исключение"},
           hint="Засчитывать всё, что можно назвать двойным: предметы, явления, люди и устойчивые выражения (двойной агент, двойное гражданство, двойная радуга). Можно назвать только существительное («подбородок», «дно»). Противоположности (одинарный) и числа не засчитывать.",
           why=DBL_WHY,
           en={"text": "Name something that can be double", "note": "An object, a phenomenon or a set phrase",
               "hint": "Count anything that can be called double: objects, phenomena, people and set phrases (double agent, dual citizenship, double rainbow). The bare noun is fine (chin, bottom). Opposites (single) and plain numbers do not count.",
               "strip": "double, a, the", "reject": ", ".join(EN_DBL_WHY), "why": EN_DBL_WHY,
               "golden": "roughly a third of star systems in the Milky Way are binary or multiple, so the Sun is closer to an exception"}),
    prompt("d16r6", "Назовите вид спорта, который хоть раз был в программе Олимпийских игр", "Летних или зимних, в том числе уже исключённый",
           ["спорт", "вид спорта"], R6, 0.0005, list(SPORT_WHY),
           {"c": "Перетягивание каната", "why": "в 1908 году американцы опротестовали обувь британских полицейских из Ливерпуля и, получив отказ, сняли свою команду"},
           hint="Засчитывать виды спорта и дисциплины, которые хоть раз входили в медальную программу летних или зимних Олимпийских игр, в том числе исключённые (крокет, поло, перетягивание каната, ракетс) и новые (сёрфинг, брейкинг). Показательные виды (хоккей с мячом), шахматы, сумо и киберспорт не засчитывать.",
           why=SPORT_WHY,
           en={"text": "Name a sport that was at least once on the Olympic programme", "note": "Summer or winter, including dropped ones",
               "hint": "Count sports and disciplines that were at least once in the medal programme of the Summer or Winter Games, including dropped ones (croquet, polo, tug of war, rackets) and new ones (surfing, breaking). Demonstration sports (bandy), chess, sumo and esports do not count.",
               "strip": "sport, the", "reject": ", ".join(EN_SPORT_WHY), "why": EN_SPORT_WHY,
               "golden": "in 1908 the Americans protested the footwear of the Liverpool police team and, when refused, withdrew"}),
    prompt("d16r7", "Назовите русский народный промысел", "Ремесло, связанное с конкретным местом в России",
           ["промысел", "роспись", "народный промысел"], R7, 0.0005, list(CRAFT_WHY),
           {"c": "Каслинское литьё", "why": "павильон из каслинского чугуна получил на Всемирной выставке в Париже в 1900 году гран-при «Хрустальный глобус» и Большую золотую медаль"},
           hint="Засчитывать народные художественные промыслы России, привязанные к месту: по названию промысла (Хохлома, Гжель), по месту (Палех, Жостово) или по виду изделия (дымковская игрушка, вологодские кружева). Общие виды рукоделия без места (вышивка) и зарубежные промыслы не засчитывать.",
           why=CRAFT_WHY,
           en={"text": "Name a Russian folk craft", "note": "A craft tied to a specific place in Russia",
               "hint": "Count Russian folk art crafts tied to a place: by craft name (Khokhloma, Gzhel), by place (Palekh, Zhostovo) or by product (Dymkovo toy, Vologda lace). General handicrafts with no place (embroidery) and foreign crafts do not count.",
               "strip": "craft, folk craft, the", "reject": ", ".join(EN_CRAFT_WHY), "why": EN_CRAFT_WHY,
               "golden": "a pavilion of Kasli cast iron won the Grand Prix \"Crystal Globe\" and the Grand Gold Medal at the 1900 Paris World Fair"}),
]

HOME_WHY = {}
common = [
    prompt("d16c1", "Назовите то, что делают первым делом, когда приходят домой", "", [], C1, 0.002, [], en={"text": "Name the first thing people do when they come home"}),
    prompt("d16c2", "Назовите сказку Чуковского", "Сказку в стихах или в прозе", ["сказка", "чуковский", "корней чуковский"], C2, 0.002,
           ["дядя стёпа", "сказка о рыбаке и рыбке", "крокодил гена", "винни-пух"],
           hint="Засчитывать сказки и стихотворные сказки Корнея Чуковского под их обычными названиями (Айболит = Доктор Айболит). Сказки других авторов не засчитывать.",
           why={"дядя стёпа": "это стихотворение Сергея Михалкова", "сказка о рыбаке и рыбке": "это сказка Пушкина",
                "крокодил гена": "это книга Эдуарда Успенского", "винни-пух": "это книга Милна"},
           en={"text": "Name a Korney Chukovsky fairy tale", "note": "In verse or in prose", "strip": "tale, fairy tale, chukovsky, the",
               "hint": "Count tales by Korney Chukovsky under their usual titles (Aibolit = Doctor Aibolit). Tales by other authors do not count.",
               "reject": "uncle styopa, winnie the pooh", "why": {"uncle styopa": "a poem by Sergey Mikhalkov", "winnie the pooh": "a book by Milne"}}),
    prompt("d16c3", "Назовите то, что лежит на рабочем столе", "Настоящем столе, не на экране", ["рабочий стол", "на столе"], C3, 0.002,
           ["ярлык", "обои", "стул"],
           hint="Засчитывать предметы, которые лежат или стоят на реальном рабочем столе. Значки и ярлыки на экране компьютера не засчитывать.",
           why={"ярлык": "ярлыки бывают на экране компьютера, а не на реальном столе", "обои": "обои бывают на экране компьютера, а не на реальном столе", "стул": "стул стоит у стола, а не на нём"},
           en={"text": "Name something that lies on a work desk", "note": "A real desk, not a screen", "strip": "desk, on the desk, the",
               "hint": "Count objects lying or standing on a real work desk. Icons and shortcuts on a computer screen do not count.",
               "reject": "shortcut, wallpaper, chair", "why": {"shortcut": "shortcuts are on a screen, not on a real desk", "wallpaper": "wallpaper is on a screen, not on a real desk", "chair": "a chair stands at a desk, not on it"}}),
    prompt("d16c4", "Назовите то, что готовят из фарша", "", [], C4, 0.002, ["стейк", "шашлык", "борщ"],
           hint="Засчитывать блюда, основной ингредиент которых мясной (или рыбный) фарш, в том числе пельмени, котлеты, голубцы, лазанью. Блюда из цельных кусков мяса не засчитывать.",
           why={"стейк": "стейк готовят из цельного куска мяса, не из фарша", "шашлык": "шашлык готовят из кусков мяса, не из фарша", "борщ": "это суп, а не блюдо из фарша"},
           en={"text": "Name something made from minced meat", "reject": "steak, shashlik, borscht",
               "hint": "Count dishes whose main ingredient is minced meat (or fish), including dumplings, patties, cabbage rolls, lasagne. Dishes from whole pieces of meat do not count.",
               "why": {"steak": "steak is a whole piece of meat, not mince", "shashlik": "shashlik is pieces of meat, not mince", "borscht": "a soup, not a mince dish"}}),
    prompt("d16c5", "Назовите то, что звенит", "", [], C5, 0.002, ["гром", "ветер"],
           hint="Засчитывать всё, что можно назвать звенящим, в том числе фигурально (звенящая тишина, звенит в ушах).",
           why={"гром": "гром гремит, а не звенит", "ветер": "ветер воет или свистит, а не звенит"},
           en={"text": "Name something that rings", "reject": "thunder, wind",
               "hint": "Count anything that can be said to ring or jingle, also figuratively (ringing silence, ringing in the ears).",
               "why": {"thunder": "thunder rumbles, it does not ring", "wind": "wind howls or whistles, it does not ring"}}),
    prompt("d16c6", "Назовите песню группы «Кино»", "Название или строчка", ["песня", "кино", "группа кино", "виктор цой", "цой"], C6, 0.002,
           ["батарейка", "я свободен", "осень"],
           hint="Засчитывать песни группы «Кино» (Виктор Цой) по названию или по первой и узнаваемой строчке. Песни других групп не засчитывать.",
           why={"батарейка": "это песня группы «Жуки»", "я свободен": "это песня Кипелова", "осень": "это песня группы ДДТ"},
           en={"text": "Name a song by the band Kino", "note": "A title or a line", "strip": "song, kino, tsoi, the",
               "hint": "Count songs by Kino (Viktor Tsoi) by title or by a well-known line. Songs by other bands do not count.",
               "reject": "autumn", "why": {"autumn": "a song by DDT"}}),
    prompt("d16c7", "Назовите город Золотого кольца", "", ["город", "золотого кольца"], C7, 0.002, ["тула", "смоленск", "великий новгород"],
           hint="Засчитывать города и посёлки, входящие в Золотое кольцо России по любому из обычных списков: основные восемь (Сергиев Посад, Переславль-Залесский, Ростов, Ярославль, Кострома, Иваново, Суздаль, Владимир) и дополнительные (Углич, Александров, Юрьев-Польский, Плёс, Палех и другие). Москву засчитывать как начало маршрута.",
           why={"тула": "Тула не входит в Золотое кольцо", "смоленск": "Смоленск не входит в Золотое кольцо", "великий новгород": "Великий Новгород не входит в Золотое кольцо"},
           en={"text": "Name a city of the Golden Ring", "strip": "city, town, the", "reject": "tula, smolensk",
               "hint": "Count cities and towns in the Golden Ring of Russia under any usual list: the main eight (Sergiyev Posad, Pereslavl-Zalessky, Rostov, Yaroslavl, Kostroma, Ivanovo, Suzdal, Vladimir) and additional ones (Uglich, Alexandrov, Plyos, Palekh and others). Moscow counts as the route's start.",
               "why": {"tula": "Tula is not in the Golden Ring", "smolensk": "Smolensk is not in the Golden Ring"}}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 16, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day16.json (written by scripts/gen_day16.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
