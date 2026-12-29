"""Generate content/days/day5.json and content/en/day5_en.txt (game day 5, 2026-12-25) from docs/PLAN_DAYS_3_12.md § Day 5
(draft content/drafts/day06_draft.md with the CATEGORIES § 7 swaps: R1 country of Asia -> mountain, R7 composer ->
literary hero, common C7 «подарок из России» -> «памятник или скульптура» so «Самый частый» has 2 КУЛЬТУРА).

Usage (from the project folder):
    python scripts/gen_day5.py content/days/day5.json content/en/day5_en.txt
    python scripts/add_en.py content/days/day5.json content/en/day5_en.txt
    python scripts/verify_day.py content/days/day5.json

Order in the file (CATEGORIES § 7 p. 1: mixed, no two of one category next to each other):
  rare:   d5r1 ЭКРАН (New Year / Christmas film, plan R3), d5r2 ПРИРОДА (houseplant, R4), d5r3 СЛОВО (word from a
          person's name, R2), d5r4 ТРИВИА (spacewalker, R6), d5r5 ТО ЧТО (prickly, R5), d5r6 МИР (mountain, R1),
          d5r7 КУЛЬТУРА (literary hero, R7)
  common: d5c1 ОПЫТ (New Year holidays), d5c2 ПРИРОДА (bird), d5c3 КУЛЬТУРА (New Year song), d5c4 ЕДА (fried in a
          pan), d5c5 КУЛЬТУРА (monument or sculpture), d5c6 ТО ЧТО (melts), d5c7 БЫТ (hung on a wall)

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


# ---------------- d5r1 film or cartoon set at New Year or Christmas (ЭКРАН) ----------------
# Golden: en.wikipedia.org/wiki/It%27s_a_Wonderful_Life (read 2026-12-21): "After its U.S. copyright expired in 1974,
# however, it entered the public domain and could be broadcast without licensing or royalty fees. Screenings on local
# stations proliferated and helped turn the film into a Christmas classic."
# Settings of the other films: from memory (unverified), the judge decides edge cases.
R1 = """
Ирония судьбы, или С лёгким паром! | ирония судьбы, с легким паром | 0.26 | The Irony of Fate | the irony of fate or enjoy your bath, irony of fate
Один дома | | 0.14 | Home Alone |
Карнавальная ночь | | 0.06 | Carnival Night |
Чародеи | | 0.05 | Sorcerers | the sorcerers, charodei
Гринч | гринч похититель рождества | 0.05 | The Grinch | how the grinch stole christmas, grinch
Ёлки | елки, елки 2, елки 3, елки новые, елки последние | 0.04 | Yolki | six degrees of celebration
Один дома 2: Затерянный в Нью-Йорке | один дома 2 | 0.025 | Home Alone 2: Lost in New York | home alone 2
Реальная любовь | | 0.025 | Love Actually |
Крепкий орешек | | 0.02 | Die Hard |
Двенадцать месяцев | 12 месяцев | 0.015 | The Twelve Months | twelve months
Ночь перед Рождеством | вечера на хуторе близ диканьки | 0.015 | Christmas Eve | the night before christmas, evenings on a farm near dikanka
Рождественская история | рождественская песнь, скрудж, рождественская песнь в прозе | 0.015 | A Christmas Carol | christmas carol, scrooge
Полярный экспресс | | 0.012 | The Polar Express | polar express
Эльф | | 0.012 | Elf |
Кошмар перед Рождеством | | 0.012 | The Nightmare Before Christmas | nightmare before christmas
Зима в Простоквашино | простоквашино | 0.012 | Winter in Prostokvashino | prostokvashino
Падал прошлогодний снег | | 0.012 | Last Year's Snow Was Falling |
Щелкунчик | щелкунчик и мышиный король | 0.01 | The Nutcracker | nutcracker
Ну, погоди! (8-й выпуск) | ну погоди | 0.01 | Well, Just You Wait! (episode 8) | nu pogodi, well just you wait
Санта Клаус (1994) | санта клаус | 0.008 | The Santa Clause | santa clause
Клаус | | 0.006 | Klaus |
Плохой Санта | | 0.006 | Bad Santa |
Гремлины | | 0.006 | Gremlins |
Отпуск по обмену | | 0.006 | The Holiday |
Чудо на 34-й улице | | 0.005 | Miracle on 34th Street |
Новогодние приключения Маши и Вити | | 0.005 | New Year's Adventures of Masha and Vitya |
Ирония судьбы. Продолжение | ирония судьбы 2 | 0.005 | The Irony of Fate 2 | irony of fate 2
Секретная служба Санта-Клауса | | 0.004 | Arthur Christmas |
Снеговик-почтовик | | 0.004 | The Snowman Postman | snowman postman
Дед Мороз и серый волк | | 0.004 | Father Frost and the Grey Wolf |
Чук и Гек | | 0.004 | Chuk and Gek |
Когда зажигаются ёлки | когда зажигаются елки | 0.003 | When the Christmas Trees Are Lit |
Старый Новый год | | 0.003 | The Old New Year |
Серебряные коньки | | 0.003 | Silver Skates |
Крепкий орешек 2 | | 0.003 | Die Hard 2 |
Бэтмен возвращается | | 0.003 | Batman Returns |
Дневник Бриджит Джонс | | 0.003 | Bridget Jones's Diary |
Железный человек 3 | | 0.002 | Iron Man 3 |
Когда Гарри встретил Салли | | 0.002 | When Harry Met Sally... | when harry met sally
Рождественские каникулы | | 0.002 | National Lampoon's Christmas Vacation | christmas vacation
Рождественская история Микки | рождество микки | 0.0015 | Mickey's Christmas Carol |
Белое Рождество | | 0.001 | White Christmas |
С широко закрытыми глазами | | 0.001 | Eyes Wide Shut |
Крампус | | 0.001 | Krampus |
Эта прекрасная жизнь | эта замечательная жизнь | 0.0008 | It's a Wonderful Life | its a wonderful life
"""

# ---------------- d5r2 houseplant (ПРИРОДА) ----------------
# Golden: en.wikipedia.org/wiki/Poinsettia (read 2026-12-21): "its common English name derives from Joel Roberts
# Poinsett, the first United States minister to Mexico, who is credited with introducing the plant to the US in the 1820s."
R2 = """
Кактус | кактусы | 0.2 | Cactus | cacti
Фикус | фикус бенджамина, фикус каучуконосный | 0.13 | Ficus | rubber plant, weeping fig
Алоэ | алоэ вера, столетник | 0.08 | Aloe | aloe vera
Орхидея | фаленопсис | 0.07 | Orchid | phalaenopsis, moth orchid
Фиалка | узамбарская фиалка, сенполия | 0.06 | African violet | violet, saintpaulia
Герань | пеларгония | 0.05 | Geranium | pelargonium
Денежное дерево | толстянка, крассула | 0.04 | Money tree | jade plant, crassula
Монстера | | 0.04 | Monstera | swiss cheese plant
Хлорофитум | | 0.02 | Spider plant | chlorophytum
Тёщин язык | сансевиерия, щучий хвост | 0.02 | Snake plant | sansevieria, mother-in-law's tongue
Традесканция | | 0.015 | Tradescantia | inch plant, spiderwort
Замиокулькас | долларовое дерево | 0.015 | ZZ plant | zamioculcas
Спатифиллум | женское счастье | 0.015 | Peace lily | spathiphyllum
Пальма | комнатная пальма, финиковая пальма | 0.015 | Palm | indoor palm
Драцена | | 0.012 | Dracaena |
Декабрист | шлюмбергера, рождественник | 0.012 | Christmas cactus | schlumbergera
Каланхоэ | | 0.01 | Kalanchoe |
Антуриум | мужское счастье | 0.008 | Anthurium | flamingo flower
Бегония | | 0.008 | Begonia |
Диффенбахия | | 0.008 | Dieffenbachia | dumb cane
Гибискус | китайская роза | 0.008 | Hibiscus | chinese hibiscus
Юкка | | 0.006 | Yucca |
Азалия | рододендрон | 0.006 | Azalea |
Бальзамин | ванька мокрый | 0.006 | Busy Lizzie | impatiens, balsam
Папоротник | нефролепис | 0.006 | Fern | boston fern
Суккулент | суккуленты | 0.006 | Succulent | succulents
Цикламен | | 0.005 | Cyclamen |
Плющ | | 0.005 | Ivy |
Бамбук | счастливый бамбук, драцена сандера | 0.003 | Lucky bamboo | bamboo
Амариллис | гиппеаструм | 0.003 | Amaryllis | hippeastrum
Алоказия | | 0.003 | Alocasia | elephant ear
Калатея | | 0.003 | Calathea |
Филодендрон | | 0.003 | Philodendron |
Комнатный лимон | лимон, лимонное дерево | 0.003 | Lemon tree | lemon
Венерина мухоловка | мухоловка | 0.003 | Venus flytrap | flytrap
Пуансеттия | рождественская звезда, молочай красивейший | 0.002 | Poinsettia | christmas star
Кливия | | 0.002 | Clivia |
Маранта | | 0.002 | Maranta | prayer plant
Фиттония | | 0.002 | Fittonia | nerve plant
Пеперомия | | 0.002 | Peperomia |
Эхеверия | каменная роза | 0.002 | Echeveria |
Хойя | восковой плющ | 0.002 | Hoya | wax plant
Сциндапсус | эпипремнум | 0.002 | Pothos | devil's ivy, epipremnum
Кротон | кодиеум | 0.002 | Croton | codiaeum
Мандарин | комнатный мандарин, каламондин | 0.002 | Calamondin | mandarin tree
Жасмин | | 0.002 | Jasmine |
Хавортия | | 0.0015 | Haworthia |
Аспидистра | | 0.0015 | Aspidistra | cast-iron plant
Аглаонема | | 0.0015 | Aglaonema | chinese evergreen
Кофейное дерево | кофе | 0.0015 | Coffee plant | coffee
Авокадо | | 0.0015 | Avocado |
Непентес | кувшиночник | 0.001 | Pitcher plant | nepenthes
Росянка | | 0.001 | Sundew | drosera
Стрелиция | райская птица | 0.001 | Bird of paradise | strelitzia
Глоксиния | | 0.001 | Gloxinia |
Гардения | | 0.001 | Gardenia |
Мирт | | 0.001 | Myrtle |
Лавр | лавровое дерево | 0.001 | Bay laurel | laurel
Колеус | | 0.001 | Coleus |
Кордилина | | 0.0008 | Cordyline |
Фатсия | | 0.0008 | Fatsia |
Араукария | комнатная ель | 0.0008 | Norfolk Island pine | araucaria
Плектрантус | комнатная мята | 0.0008 | Swedish ivy | plectranthus
Литопс | живые камни | 0.0008 | Lithops | living stones
Стапелия | | 0.0006 | Stapelia | carrion flower
Тилландсия | | 0.0006 | Tillandsia | air plant
"""

# ---------------- d5r3 word from a person's surname or first name (СЛОВО) ----------------
# Golden: en.wikipedia.org/wiki/%C3%89tienne_de_Silhouette (read 2026-12-21): "awarded with the position of
# Controller-General on 4 March 1759"; "His penny-pinching manner led the term a la Silhouette to be applied to things
# perceived as cheap"; of black-paper profiles: "Those who considered it cheap attached the word 'silhouette' to it."
# Etymologies from memory (unverified) unless noted; «хулиган»: one of the versions, en.wikipedia.org/wiki/Hooliganism
# § Etymology (cited in the draft, not re-read).
R3 = """
Сэндвич | сендвич | 0.2 | Sandwich |
Бойкот | | 0.1 | Boycott |
Ватт | | 0.06 | Watt |
Кардиган | | 0.05 | Cardigan |
Дизель | | 0.05 | Diesel |
Галифе | | 0.04 | Galife (riding breeches) | galife, galliffet
Хулиган | | 0.04 | Hooligan |
Ампер | | 0.03 | Ampere | amp
Вольт | | 0.03 | Volt |
Рентген | | 0.03 | Roentgen | rontgen, x-ray
Гильотина | | 0.03 | Guillotine |
Оливье | салат оливье | 0.03 | Olivier salad | olivier
Саксофон | | 0.025 | Saxophone | sax
Ньютон | | 0.02 | Newton |
Садизм | садист | 0.02 | Sadism | sadist
Меценат | | 0.02 | Maecenas (patron) | maecenas
Макинтош | | 0.015 | Mackintosh | macintosh
Донжуан | дон жуан | 0.015 | Don Juan |
Ловелас | | 0.015 | Lovelace (womaniser) | lovelace
Мазохизм | мазохист | 0.012 | Masochism | masochist
Альфонс | | 0.01 | Alphonse (kept man) | alphonse
Шовинизм | шовинист | 0.01 | Chauvinism | chauvinist
Бефстроганов | строганов | 0.01 | Beef Stroganoff | stroganoff
Наполеон | торт наполеон | 0.01 | Napoleon cake | napoleon
Дальтонизм | дальтоник | 0.01 | Daltonism | daltonist
Калашников | калаш | 0.008 | Kalashnikov |
Цезарь | салат цезарь | 0.008 | Caesar salad | caesar
Герц | | 0.008 | Hertz |
Кольт | | 0.006 | Colt |
Джоуль | | 0.006 | Joule |
Паскаль | | 0.006 | Pascal |
Ом | | 0.006 | Ohm |
Марксизм | марксист | 0.006 | Marxism | marxist
Кельвин | | 0.005 | Kelvin |
Тесла | | 0.005 | Tesla |
Пастеризация | пастеризованный | 0.005 | Pasteurisation | pasteurization, pasteurised
Браунинг | | 0.004 | Browning |
Маузер | | 0.004 | Mauser |
Наган | | 0.004 | Nagant |
Карпаччо | | 0.004 | Carpaccio |
Маргарита (пицца) | пицца маргарита | 0.004 | Margherita pizza | margherita
Цеппелин | | 0.004 | Zeppelin |
Ватман | | 0.004 | Whatman paper | whatman
Менделевий | | 0.004 | Mendelevium |
Казанова | | 0.004 | Casanova |
Плюшкин | | 0.004 | Plyushkin (hoarder) | plyushkin
Бешамель | | 0.003 | Béchamel | bechamel
Шрапнель | | 0.003 | Shrapnel |
Реглан | | 0.003 | Raglan |
Кулон | | 0.003 | Coulomb |
Ленинизм | ленинец | 0.003 | Leninism | leninist
Дарвинизм | дарвинист | 0.003 | Darwinism | darwinist
Стахановец | | 0.003 | Stakhanovite |
Тимуровец | | 0.003 | Timurite |
Кулибин | | 0.003 | Kulibin (self-taught inventor) | kulibin
Иуда | | 0.003 | Judas |
Силуэт | | 0.002 | Silhouette |
Мансарда | | 0.002 | Mansard | mansard roof
Френч | | 0.002 | French jacket | french
Фарад | фарада | 0.002 | Farad |
Эйнштейний | | 0.002 | Einsteinium |
Кюрий | | 0.002 | Curium |
Обломовщина | | 0.002 | Oblomovism |
Донкихотство | донкихот, дон кихот | 0.002 | Quixotism | quixotic, don quixote
Фуксия | | 0.002 | Fuchsia |
Магнолия | | 0.002 | Magnolia |
Георгин | | 0.002 | Dahlia (georgina) | dahlia, georgina
Бегония | | 0.0015 | Begonia |
Камелия | | 0.0015 | Camellia |
"""

# ---------------- d5r4 spacewalker (ТРИВИА) ----------------
# Golden: en.wikipedia.org/wiki/Bruce_McCandless_II (read 2026-12-21): "In 1984 ... he completed the first untethered
# spacewalk by using the Manned Maneuvering Unit." Gagarin, Tereshkova, Titov flew once each, no EVA (draft, links there).
# Other spacewalkers in the list: from memory (unverified); the judge hint decides.
R4 = """
Алексей Леонов | леонов | 0.4 | Alexei Leonov | leonov, alexey leonov
Нил Армстронг | армстронг | 0.12 | Neil Armstrong | armstrong
Светлана Савицкая | савицкая | 0.06 | Svetlana Savitskaya | savitskaya
Базз Олдрин | олдрин, эдвин олдрин | 0.05 | Buzz Aldrin | aldrin, edwin aldrin
Эдвард Уайт | эд уайт | 0.02 | Ed White | edward white
Владимир Джанибеков | джанибеков | 0.012 | Vladimir Dzhanibekov | dzhanibekov, janibekov
Сергей Крикалёв | крикалев | 0.008 | Sergei Krikalev | krikalev, krikalyov
Анатолий Соловьёв | соловьев | 0.006 | Anatoly Solovyev | solovyev, solovyov
Геннадий Падалка | падалка | 0.006 | Gennady Padalka | padalka
Олег Кононенко | кононенко | 0.005 | Oleg Kononenko | kononenko
Сунита Уильямс | | 0.005 | Sunita Williams | suni williams
Юджин Сернан | сернан | 0.004 | Eugene Cernan | gene cernan, cernan
Пегги Уитсон | | 0.004 | Peggy Whitson | whitson
Кэтрин Салливан | | 0.004 | Kathryn Sullivan |
Майкл Коллинз | | 0.003 | Michael Collins |
Алан Шепард | шепард | 0.003 | Alan Shepard | shepard
Кристина Кох | | 0.003 | Christina Koch |
Евгений Хрунов | хрунов | 0.003 | Yevgeny Khrunov | khrunov
Алексей Елисеев | елисеев | 0.003 | Aleksei Yeliseyev | yeliseyev
Джессика Меир | | 0.002 | Jessica Meir |
Пит Конрад | конрад | 0.002 | Pete Conrad |
Крис Хэдфилд | хэдфилд, хедфилд | 0.002 | Chris Hadfield | hadfield
Валерий Рюмин | рюмин | 0.002 | Valery Ryumin | ryumin
Леонид Кизим | кизим | 0.002 | Leonid Kizim | kizim
Муса Манаров | манаров | 0.002 | Musa Manarov | manarov
Фёдор Юрчихин | юрчихин | 0.002 | Fyodor Yurchikhin | yurchikhin
Олег Артемьев | | 0.002 | Oleg Artemyev |
Антон Шкаплеров | шкаплеров | 0.002 | Anton Shkaplerov | shkaplerov
Владимир Ляхов | ляхов | 0.0015 | Vladimir Lyakhov |
Владимир Соловьёв | | 0.0015 | Vladimir Solovyov (cosmonaut) |
Владимир Титов | | 0.0015 | Vladimir Titov |
Юрий Маленченко | маленченко | 0.0015 | Yuri Malenchenko | malenchenko
Юрий Усачёв | усачев | 0.0015 | Yury Usachov | usachov, usachev
Сергей Авдеев | авдеев | 0.0015 | Sergei Avdeyev | avdeyev
Сергей Прокопьев | прокопьев | 0.0015 | Sergey Prokopyev | prokopyev
Алан Бин | | 0.0015 | Alan Bean |
Скотт Келли | | 0.0015 | Scott Kelly |
Олег Новицкий | новицкий | 0.0012 | Oleg Novitsky | novitsky
Сергей Рыжиков | рыжиков | 0.0012 | Sergey Ryzhikov | ryzhikov
Пётр Дубров | дубров | 0.0012 | Pyotr Dubrov | dubrov
Михаил Корниенко | корниенко | 0.0012 | Mikhail Korniyenko | kornienko, korniyenko
Эдгар Митчелл | | 0.001 | Edgar Mitchell |
Дэвид Скотт | | 0.001 | David Scott |
Джеймс Ирвин | | 0.001 | James Irwin |
Джон Янг | | 0.001 | John Young |
Чарльз Дьюк | | 0.001 | Charles Duke | charlie duke
Харрисон Шмитт | | 0.001 | Harrison Schmitt |
Тома Песке | песке | 0.001 | Thomas Pesquet | pesquet
Джаред Айзекман | айзекман | 0.001 | Jared Isaacman | isaacman
Рассел Швейкарт | | 0.0008 | Rusty Schweickart | russell schweickart
Брюс Маккэндлесс | маккэндлесс, маккендлесс, брюс маккендлесс | 0.0008 | Bruce McCandless | mccandless, bruce mccandless ii
Стори Масгрейв | | 0.0008 | Story Musgrave |
Тим Пик | | 0.0008 | Tim Peake |
Лука Пармитано | пармитано | 0.0008 | Luca Parmitano | parmitano
Александр Герст | | 0.0008 | Alexander Gerst |
Жан-Лу Кретьен | кретьен | 0.0006 | Jean-Loup Chrétien | chretien, jean-loup chretien
Цзай Чжиган | | 0.0006 | Zhai Zhigang |
Сара Гиллис | | 0.0006 | Sarah Gillis |
Соити Ногути | ногути | 0.0006 | Soichi Noguchi | noguchi
Акихико Хосидэ | хосидэ | 0.0006 | Akihiko Hoshide | hoshide
Томас Райтер | | 0.0006 | Thomas Reiter |
Джерри Росс | | 0.0006 | Jerry Ross |
Майкл Лопес-Алегрия | | 0.0006 | Michael López-Alegría | michael lopez-alegria
"""

# ---------------- d5r5 prickly (ТО ЧТО) ----------------
# Golden: en.wikipedia.org/wiki/Porcupinefish (read 2026-12-21): "They have the ability to inflate their bodies by
# swallowing water or air"; "the sharp spines, which radiate outwards when the fish is inflated."
R5 = """
Ёж | ежик, еж, ёжик | 0.22 | Hedgehog |
Кактус | | 0.18 | Cactus |
Роза | шипы розы | 0.07 | Rose | rose thorns
Ёлка | ель, елка, хвоя | 0.07 | Christmas tree | fir, spruce, pine needles
Шиповник | | 0.04 | Dog rose | rosehip
Дикобраз | | 0.04 | Porcupine |
Свитер | шерстяной свитер | 0.03 | Woolly jumper | sweater, jumper
Борода | щетина | 0.03 | Stubble | beard
Колючая проволока | проволока | 0.03 | Barbed wire |
Чертополох | | 0.015 | Thistle |
Репейник | репей, лопух | 0.012 | Burdock | burr
Каштан | | 0.01 | Chestnut | horse chestnut
Морской ёж | морской еж | 0.01 | Sea urchin |
Взгляд | колючий взгляд | 0.01 | Look | prickly look, stare
Ежевика | | 0.008 | Blackberry | bramble
Крыжовник | | 0.008 | Gooseberry |
Характер | колючий характер | 0.008 | Character | prickly character, personality
Ёрш | ерш | 0.006 | Ruffe |
Ветер | колючий ветер | 0.006 | Wind | biting wind
Шарф | | 0.006 | Scarf |
Щётка | щетка | 0.006 | Brush |
Малина | | 0.005 | Raspberry |
Ехидна | | 0.005 | Echidna |
Ананас | | 0.005 | Pineapple |
Снег | колючий снег | 0.005 | Snow |
Мочалка | | 0.005 | Bath sponge | loofah
Шип | шипы, колючки | 0.005 | Thorn | thorns, spike
Акация | | 0.004 | Acacia |
Боярышник | | 0.004 | Hawthorn |
Человек | колючий человек | 0.004 | Person | prickly person
Мороз | | 0.004 | Frost |
Носки | шерстяные носки | 0.004 | Wool socks | socks
Шишка | | 0.004 | Pine cone | cone
Сосна | | 0.004 | Pine |
Барбарис | | 0.003 | Barberry |
Облепиха | | 0.003 | Sea buckthorn |
Терновник | терн | 0.003 | Blackthorn | sloe
Плед | шерстяное одеяло | 0.003 | Wool blanket | blanket
Можжевельник | | 0.003 | Juniper |
Алоэ | | 0.003 | Aloe |
Верблюжья колючка | | 0.003 | Camel thorn |
Ёршик | ершик | 0.002 | Toilet brush | bottle brush
Дуриан | | 0.002 | Durian |
Агава | | 0.002 | Agave |
Сено | солома | 0.002 | Hay | straw
Опунция | | 0.0015 | Prickly pear | opuntia
Рыба-ёж | рыба еж | 0.001 | Porcupinefish | porcupine fish, balloonfish
Фугу | иглобрюх | 0.001 | Pufferfish | fugu, puffer
Терновый венец | | 0.001 | Crown of thorns |
Колюшка | | 0.0008 | Stickleback |
Тенрек | | 0.0005 | Tenrec |
"""

# ---------------- d5r6 mountain or peak (МИР) ----------------
# Golden: en.wikipedia.org/wiki/Chimborazo (read 2026-12-21): summit "widely reported to be the farthest point on the
# surface from Earth's center", "2.1 km (1.3 mi) farther than the summit of Everest".
R6 = """
Эверест | джомолунгма, чомолунгма, сагарматха | 0.3 | Everest | chomolungma, sagarmatha, qomolangma
Эльбрус | | 0.15 | Elbrus |
Килиманджаро | | 0.07 | Kilimanjaro |
Фудзияма | фудзи, фудзисан | 0.06 | Fuji | fujiyama, fujisan
Казбек | | 0.04 | Kazbek | kazbegi
Арарат | | 0.04 | Ararat |
Монблан | | 0.03 | Mont Blanc |
Олимп | | 0.02 | Olympus |
Везувий | | 0.02 | Vesuvius |
Этна | | 0.012 | Etna |
Ключевская Сопка | ключевская | 0.01 | Klyuchevskaya Sopka |
Белуха | | 0.01 | Belukha |
Аконкагуа | | 0.008 | Aconcagua |
Маттерхорн | | 0.008 | Matterhorn |
К2 | чогори, k2 | 0.008 | K2 | chogori, godwin-austen
Народная | гора народная | 0.006 | Narodnaya |
Денали | мак кинли | 0.006 | Denali | mckinley
Пик Ленина | | 0.006 | Lenin Peak | peak lenin
Синай | гора моисея | 0.006 | Mount Sinai | sinai
Ай-Петри | | 0.006 | Ai-Petri |
Пик Коммунизма | пик исмоила сомони, пик сталина | 0.005 | Ismoil Somoni Peak | communism peak
Афон | | 0.004 | Mount Athos | athos
Машук | | 0.004 | Mashuk |
Канченджанга | | 0.003 | Kangchenjunga |
Аннапурна | | 0.003 | Annapurna |
Пик Победы | | 0.003 | Jengish Chokusu | victory peak, pik pobedy
Кайлас | | 0.003 | Kailash |
Аю-Даг | медведь гора | 0.003 | Ayu-Dag | bear mountain
Говерла | | 0.003 | Hoverla |
Рашмор | гора рашмор | 0.003 | Mount Rushmore | rushmore
Лхоцзе | | 0.002 | Lhotse |
Нанга-Парбат | | 0.002 | Nanga Parbat |
Хан-Тенгри | | 0.002 | Khan Tengri |
Бештау | | 0.002 | Beshtau |
Попокатепетль | | 0.002 | Popocatépetl | popocatepetl
Кракатау | | 0.002 | Krakatoa | krakatau
Лысая гора | лысая | 0.002 | Bald Mountain |
Ушба | | 0.0015 | Ushba |
Мауна-Кеа | | 0.0015 | Mauna Kea |
Мауна-Лоа | | 0.0015 | Mauna Loa |
Столовая гора | столовая | 0.0015 | Table Mountain |
Сахарная Голова | | 0.0015 | Sugarloaf Mountain | sugarloaf
Арагац | | 0.0012 | Aragats |
Юнгфрау | | 0.0012 | Jungfrau |
Эйяфьядлайёкюдль | эйяфьятлайокудль | 0.0012 | Eyjafjallajökull | eyjafjallajokull
Шхара | | 0.001 | Shkhara |
Котопахи | | 0.001 | Cotopaxi |
Сент-Хеленс | | 0.001 | Mount St. Helens | st helens, saint helens
Айгер | эйгер | 0.001 | Eiger |
Тейде | | 0.001 | Teide |
Олимп (Марс) | олимп на марсе | 0.001 | Olympus Mons |
Демавенд | дамаванд | 0.0008 | Damavand |
Чимборасо | | 0.0008 | Chimborazo |
Косцюшко | | 0.0008 | Kosciuszko |
Винсон | массив винсон | 0.0008 | Vinson Massif | vinson
Бен-Невис | | 0.0008 | Ben Nevis |
Цугшпитце | | 0.0008 | Zugspitze |
Броккен | брокен | 0.0008 | Brocken |
Фавор | | 0.0008 | Mount Tabor | tabor
Магнитная | гора магнитная | 0.0008 | Magnitnaya |
Эребус | | 0.0006 | Mount Erebus | erebus
Ямантау | | 0.0006 | Yamantau |
Пунчак-Джая | | 0.0005 | Puncak Jaya | carstensz pyramid
"""

# ---------------- d5r7 literary hero or heroine (КУЛЬТУРА) ----------------
# Golden: en.wikipedia.org/wiki/Hercule_Poirot (read 2026-12-21): "Following the latter [Curtain, 1975], Poirot was
# the only fictional character to receive an obituary on the front page of The New York Times."
R7 = """
Шерлок Холмс | шерлок, холмс | 0.2 | Sherlock Holmes | sherlock, holmes
Евгений Онегин | онегин | 0.08 | Eugene Onegin | onegin
Гарри Поттер | | 0.06 | Harry Potter |
Родион Раскольников | раскольников | 0.06 | Rodion Raskolnikov | raskolnikov
Наташа Ростова | ростова | 0.05 | Natasha Rostova | rostova
Татьяна Ларина | ларина, татьяна | 0.05 | Tatyana Larina | tatiana larina, larina
Печорин | григорий печорин | 0.04 | Pechorin |
Анна Каренина | каренина | 0.04 | Anna Karenina |
Дон Кихот | | 0.03 | Don Quixote |
Чацкий | | 0.02 | Chatsky |
Остап Бендер | бендер | 0.02 | Ostap Bender |
Буратино | | 0.02 | Buratino |
Обломов | илья обломов | 0.015 | Oblomov |
Базаров | евгений базаров | 0.015 | Bazarov |
Маргарита | | 0.015 | Margarita |
Ромео | | 0.015 | Romeo |
Гамлет | | 0.015 | Hamlet |
Робинзон Крузо | робинзон | 0.015 | Robinson Crusoe |
Том Сойер | | 0.015 | Tom Sawyer |
Д'Артаньян | дартаньян | 0.015 | d'Artagnan | dartagnan
Маленький принц | | 0.015 | The Little Prince |
Воланд | | 0.012 | Woland |
Незнайка | | 0.01 | Dunno | neznaika
Тарас Бульба | | 0.01 | Taras Bulba |
Чичиков | | 0.01 | Chichikov |
Джульетта | | 0.01 | Juliet |
Винни-Пух | | 0.01 | Winnie-the-Pooh | pooh
Алиса | алиса в стране чудес | 0.01 | Alice | alice in wonderland
Мастер | | 0.008 | The Master |
Карлсон | | 0.008 | Karlsson-on-the-Roof | karlsson
Хлестаков | | 0.006 | Khlestakov |
Гулливер | | 0.006 | Gulliver |
Квазимодо | | 0.006 | Quasimodo |
Граф Монте-Кристо | эдмон дантес | 0.006 | The Count of Monte Cristo | edmond dantes
Пьер Безухов | безухов | 0.006 | Pierre Bezukhov |
Андрей Болконский | болконский | 0.006 | Andrei Bolkonsky |
Мюнхгаузен | барон мюнхгаузен | 0.006 | Baron Munchausen | munchausen
Чебурашка | | 0.006 | Cheburashka |
Питер Пэн | | 0.006 | Peter Pan |
Маугли | | 0.006 | Mowgli |
Гекльберри Финн | гек финн | 0.005 | Huckleberry Finn | huck finn
Пеппи Длинныйчулок | пеппи | 0.005 | Pippi Longstocking | pippi
Доктор Ватсон | ватсон, уотсон | 0.005 | Dr Watson | watson
Фродо | фродо бэггинс | 0.005 | Frodo | frodo baggins
Эркюль Пуаро | пуаро | 0.004 | Hercule Poirot | poirot
Дориан Грей | | 0.004 | Dorian Gray |
Капитан Немо | | 0.004 | Captain Nemo |
Ассоль | | 0.004 | Assol |
Фауст | | 0.004 | Faust |
Мэри Поппинс | | 0.004 | Mary Poppins |
Гермиона Грейнджер | гермиона | 0.004 | Hermione Granger | hermione
Дракула | граф дракула | 0.004 | Dracula |
Чиполлино | | 0.004 | Cipollino |
Мисс Марпл | | 0.003 | Miss Marple |
Эсмеральда | | 0.003 | Esmeralda |
Гэндальф | | 0.003 | Gandalf |
Джейн Эйр | | 0.003 | Jane Eyre |
Скарлетт О'Хара | | 0.003 | Scarlett O'Hara |
Василий Тёркин | теркин | 0.003 | Vasily Tyorkin |
Мцыри | | 0.003 | Mtsyri |
Соня Мармеладова | мармеладова | 0.003 | Sonya Marmeladova |
Князь Мышкин | мышкин | 0.003 | Prince Myshkin |
Шариков | | 0.003 | Sharikov |
Профессор Преображенский | преображенский | 0.003 | Professor Preobrazhensky |
Плюшкин | | 0.003 | Plyushkin |
Муму | | 0.003 | Mumu |
Франкенштейн | виктор франкенштейн | 0.003 | Frankenstein | victor frankenstein
Жан Вальжан | | 0.002 | Jean Valjean |
Гаврош | | 0.002 | Gavroche |
Бильбо | бильбо бэггинс | 0.002 | Bilbo | bilbo baggins
Элизабет Беннет | | 0.002 | Elizabeth Bennet |
Мистер Дарси | дарси | 0.002 | Mr Darcy |
Джей Гэтсби | гэтсби | 0.002 | Jay Gatsby | gatsby
Катерина Кабанова | | 0.002 | Katerina Kabanova |
Акакий Акакиевич | башмачкин | 0.002 | Akaky Akakievich |
Мефистофель | | 0.002 | Mephistopheles |
Ленский | | 0.002 | Lensky |
Тарзан | | 0.002 | Tarzan |
Сирано де Бержерак | сирано | 0.0015 | Cyrano de Bergerac | cyrano
Холден Колфилд | | 0.001 | Holden Caulfield |
"""

# ---------------- common ----------------
C1 = """
Спят | сон, спать, отсыпаются, высыпаются | 0.22 | Sleep | sleeping, sleep in
Едят | есть, объедаются, доедают салаты, едят оливье | 0.16 | Eat | eating, overeat, eat leftovers
Смотрят фильмы | смотрят телевизор, телевизор, кино, фильмы, сериалы, смотрят иронию судьбы | 0.1 | Watch films | watch tv, tv, films, movies
Ходят в гости | гости, ездят к родственникам | 0.08 | Visit people | visiting, visit relatives
Гуляют | гулять, прогулки | 0.06 | Go for walks | walks, walking
Катаются на лыжах | лыжи | 0.04 | Ski | skiing
Пьют | пить, выпивают, алкоголь | 0.04 | Drink | drinking
Отдыхают | отдых, отдыхать, ничего не делают, бездельничают, лежат на диване | 0.04 | Rest | relax, do nothing
Катаются на коньках | коньки, каток | 0.03 | Ice skate | skating, ice skating
Катаются на санках | санки, катаются с горки, горки, ватрушки | 0.03 | Go sledging | sledging, sledding, tobogganing
Путешествуют | путешествие, уезжают, едут на море | 0.03 | Travel | go on holiday, trip
Запускают фейерверки | фейерверк, фейерверки, салют, петарды | 0.02 | Set off fireworks | fireworks
Дарят подарки | подарки, открывают подарки | 0.02 | Give presents | presents, gifts, open presents
Встречаются с друзьями | друзья | 0.02 | See friends | friends
Играют в настольные игры | настолки, настольные игры, играют в карты, лото | 0.015 | Play board games | board games, cards
Лепят снеговика | снеговик | 0.015 | Build a snowman | snowman
Играют в снежки | снежки | 0.01 | Have snowball fights | snowballs
Наряжают ёлку | наряжают елку, ставят елку | 0.01 | Decorate the tree | christmas tree
Читают | чтение, книги | 0.008 | Read | reading, books
Поздравляют | звонят родным, поздравления | 0.008 | Send greetings | call relatives, congratulate
Готовят | готовка, режут салаты | 0.008 | Cook | cooking
Убираются | уборка | 0.006 | Tidy up | cleaning
Работают | работа | 0.006 | Work | working
Ходят в кино | кинотеатр | 0.006 | Go to the cinema | cinema
Загадывают желания | загадывают желание, желание | 0.006 | Make wishes | make a wish
Танцуют | танцы | 0.004 | Dance | dancing
Поют караоке | караоке, поют | 0.004 | Sing karaoke | karaoke, sing
Ходят в баню | баня | 0.004 | Go to the banya | sauna, banya
Толстеют | набирают вес, поправляются | 0.004 | Put on weight | gain weight
Играют в компьютерные игры | видеоигры, играют в приставку | 0.004 | Play video games | video games, gaming
Ходят на ёлку | детская елка, утренник | 0.003 | Go to a New Year show | children's party
Ходят в театр | театр, балет | 0.003 | Go to the theatre | theatre, theater, ballet
Едут на дачу | дача | 0.003 | Go to the dacha | dacha
Болеют | | 0.003 | Get ill | fall ill
Лечат похмелье | похмелье, опохмеляются | 0.003 | Nurse a hangover | hangover
Моют посуду | посуда | 0.003 | Wash up | washing up, dishes
Сидят в телефоне | телефон, соцсети | 0.003 | Scroll on the phone | phone, social media
Ходят в музеи | музей | 0.002 | Go to museums | museum
Гадают | гадание, святочные гадания | 0.002 | Tell fortunes | fortune telling
Ходят в церковь | церковь, рождественская служба | 0.002 | Go to church | church, christmas mass
Колядуют | колядки | 0.0015 | Go carolling | carolling, caroling
Худеют | диета | 0.0015 | Go on a diet | diet
"""

C2 = """
Воробей | | 0.2 | Sparrow |
Голубь | | 0.15 | Pigeon | dove
Ворона | | 0.1 | Crow |
Синица | синичка | 0.07 | Tit | titmouse, great tit
Орёл | орел | 0.06 | Eagle |
Снегирь | | 0.05 | Bullfinch |
Попугай | ара, какаду, волнистый попугай | 0.04 | Parrot | budgie, cockatoo, macaw
Ласточка | | 0.03 | Swallow |
Соловей | | 0.03 | Nightingale |
Сова | | 0.03 | Owl |
Пингвин | | 0.02 | Penguin |
Аист | | 0.02 | Stork |
Лебедь | | 0.02 | Swan |
Страус | | 0.02 | Ostrich |
Дятел | | 0.02 | Woodpecker |
Курица | петух, курица | 0.02 | Chicken | hen, rooster, cockerel
Сорока | | 0.02 | Magpie |
Чайка | | 0.015 | Seagull | gull
Утка | | 0.015 | Duck |
Журавль | | 0.01 | Crane |
Павлин | | 0.01 | Peacock |
Фламинго | | 0.01 | Flamingo |
Колибри | | 0.01 | Hummingbird |
Кукушка | | 0.008 | Cuckoo |
Грач | | 0.008 | Rook |
Скворец | | 0.008 | Starling |
Сокол | | 0.008 | Falcon |
Ястреб | | 0.006 | Hawk |
Гусь | | 0.006 | Goose |
Индюк | индейка | 0.006 | Turkey |
Ворон | | 0.006 | Raven |
Цапля | | 0.005 | Heron |
Филин | | 0.005 | Eagle owl |
Галка | | 0.004 | Jackdaw |
Тукан | | 0.004 | Toucan |
Пеликан | | 0.004 | Pelican |
Канарейка | | 0.004 | Canary |
Жаворонок | | 0.004 | Lark | skylark
Глухарь | | 0.003 | Capercaillie |
Тетерев | | 0.003 | Black grouse |
Альбатрос | | 0.003 | Albatross |
Кондор | | 0.003 | Condor |
Свиристель | | 0.003 | Waxwing |
Киви | | 0.003 | Kiwi |
Клёст | клест | 0.002 | Crossbill |
Зяблик | | 0.002 | Chaffinch |
Иволга | | 0.002 | Oriole |
Беркут | | 0.002 | Golden eagle |
Додо | дронт | 0.002 | Dodo |
Казуар | | 0.001 | Cassowary |
"""

C3 = """
В лесу родилась ёлочка | в лесу родилась елочка | 0.28 | A Little Fir Tree Was Born in the Forest | v lesu rodilas yolochka, little fir tree
Маленькой ёлочке холодно зимой | маленькой елочке холодно зимой, маленькой елочке | 0.12 | The Little Fir Tree Is Cold in Winter | malenkoy yolochke
Jingle Bells | джингл беллс, бубенцы | 0.1 | Jingle Bells |
Last Christmas | ласт кристмас | 0.06 | Last Christmas |
Новогодняя (Дискотека Авария) | новый год к нам мчится, новогодняя, дискотека авария | 0.05 | New Year's Song (Diskoteka Avariya) | novy god k nam mchitsya
Три белых коня | | 0.05 | Three White Horses |
Пять минут | песенка о пяти минутах | 0.03 | Five Minutes |
Happy New Year (ABBA) | хэппи нью ир, абба | 0.03 | Happy New Year (ABBA) | happy new year, abba
All I Want for Christmas Is You | мэрайя кэри | 0.03 | All I Want for Christmas Is You | mariah carey
Расскажи, Снегурочка, где была | расскажи снегурочка | 0.025 | Tell Me, Snow Maiden, Where Have You Been | tell me snow maiden
Кабы не было зимы | | 0.02 | If There Were No Winter |
Снег кружится | | 0.015 | Snow Is Swirling |
Потолок ледяной | потолок ледяной дверь скрипучая | 0.015 | Icy Ceiling |
Снежинка (Чародеи) | когда часы двенадцать бьют, снежинка | 0.01 | Snowflake (Sorcerers) | snowflake
Песенка о хорошем настроении | | 0.01 | Song About a Good Mood |
Тихая ночь | stille nacht | 0.01 | Silent Night |
Jingle Bell Rock | | 0.01 | Jingle Bell Rock |
Звенит январская вьюга | | 0.008 | The January Blizzard Rings |
Let It Snow | | 0.008 | Let It Snow! Let It Snow! Let It Snow! | let it snow
White Christmas | | 0.006 | White Christmas |
We Wish You a Merry Christmas | | 0.006 | We Wish You a Merry Christmas |
Голубой иней | | 0.005 | Blue Frost |
Feliz Navidad | | 0.005 | Feliz Navidad |
Мне нравится, что вы больны не мной | мне нравится | 0.005 | I Like That You Are Not Lovesick for Me |
Щедрик | | 0.004 | Shchedryk | carol of the bells
Ой, снег-снежок | | 0.004 | Oh, Snow, Little Snow |
Merry Christmas Everyone | | 0.004 | Merry Christmas Everyone |
Santa Claus Is Coming to Town | | 0.004 | Santa Claus Is Coming to Town |
Если у меня нет тёти | если у вас нет тети | 0.003 | If You Have No Aunt |
Rockin' Around the Christmas Tree | | 0.003 | Rockin' Around the Christmas Tree |
Do They Know It's Christmas? | | 0.002 | Do They Know It's Christmas? |
Happy Xmas (War Is Over) | | 0.002 | Happy Xmas (War Is Over) | happy xmas
It's Beginning to Look a Lot Like Christmas | | 0.002 | It's Beginning to Look a Lot Like Christmas |
Santa Baby | | 0.002 | Santa Baby |
Mistletoe | | 0.001 | Mistletoe |
"""

C4 = """
Яичница | глазунья, яйца, яйцо | 0.25 | Fried eggs | eggs, egg
Картошка | жареная картошка, картофель | 0.18 | Potatoes | fried potatoes, potato, chips
Блины | блинчики, блин | 0.08 | Pancakes | blini, crepes
Котлеты | котлета | 0.08 | Cutlets | rissoles, patties
Мясо | | 0.06 | Meat |
Сырники | | 0.04 | Syrniki | cottage cheese pancakes
Рыба | | 0.04 | Fish |
Оладьи | оладушки | 0.04 | Fritters | oladyi, drop scones
Грибы | | 0.03 | Mushrooms |
Лук | | 0.03 | Onions | onion
Курица | | 0.03 | Chicken |
Омлет | | 0.03 | Omelette | omelet
Гренки | тосты, хлеб | 0.02 | Fried bread | toast, french toast
Колбаса | | 0.015 | Sausage | salami
Сосиски | | 0.015 | Frankfurters | hot dogs, wieners
Пельмени | жареные пельмени | 0.01 | Pelmeni | dumplings
Кабачки | | 0.01 | Courgettes | zucchini
Баклажаны | | 0.01 | Aubergines | eggplant
Бекон | | 0.01 | Bacon |
Стейк | | 0.01 | Steak |
Драники | | 0.01 | Potato pancakes | draniki, latkes
Семечки | | 0.01 | Sunflower seeds | seeds
Пирожки | | 0.01 | Pirozhki | pies
Чебуреки | | 0.008 | Chebureki |
Отбивные | | 0.008 | Chops | pork chops
Панкейки | | 0.008 | American pancakes | pancake stack
Сало | шкварки | 0.006 | Salo | pork fat, cracklings
Печень | печенка | 0.006 | Liver |
Шницель | | 0.006 | Schnitzel |
Морковь | | 0.006 | Carrots | carrot
Креветки | | 0.005 | Prawns | shrimp
Вареники | | 0.004 | Vareniki | pierogi
Перец | | 0.004 | Peppers | pepper
Макароны | | 0.004 | Pasta | macaroni
Фрикадельки | тефтели | 0.004 | Meatballs |
Сыр | халуми | 0.004 | Cheese | halloumi
Помидоры | | 0.003 | Tomatoes | tomato
Капуста | | 0.003 | Cabbage |
Орехи | | 0.003 | Nuts |
Наггетсы | | 0.003 | Nuggets | chicken nuggets
Кальмары | | 0.003 | Squid | calamari
Лапша | вок | 0.003 | Noodles | stir-fry
Тофу | | 0.002 | Tofu |
"""

C5 = """
Медный всадник | памятник петру i, памятник петру первому | 0.22 | The Bronze Horseman | bronze horseman
Статуя Свободы | | 0.18 | Statue of Liberty |
Родина-мать зовёт! | родина мать, мамаев курган | 0.08 | The Motherland Calls | motherland calls, motherland
Давид | давид микеланджело | 0.07 | David | michelangelo's david
Мыслитель | | 0.04 | The Thinker | thinker
Венера Милосская | | 0.04 | Venus de Milo |
Рабочий и колхозница | | 0.04 | Worker and Kolkhoz Woman |
Христос-Искупитель | статуя христа в рио | 0.03 | Christ the Redeemer |
Памятник Минину и Пожарскому | минин и пожарский | 0.03 | Monument to Minin and Pozharsky | minin and pozharsky
Сфинкс | большой сфинкс | 0.02 | Great Sphinx | sphinx
Памятник Пушкину | | 0.02 | Pushkin Monument | pushkin statue
Памятник Ленину | | 0.02 | Lenin statue | lenin monument
Писающий мальчик | | 0.015 | Manneken Pis |
Русалочка | | 0.015 | The Little Mermaid statue | little mermaid
Моаи | статуи острова пасхи | 0.01 | Moai | easter island statues
Ника Самофракийская | | 0.008 | Winged Victory of Samothrace |
Дискобол | | 0.008 | Discobolus | discus thrower
Колосс Родосский | | 0.008 | Colossus of Rhodes |
Гора Рашмор | рашмор | 0.008 | Mount Rushmore | rushmore
Памятник Петру I в Москве | петр церетели | 0.006 | Peter the Great Statue (Moscow) |
Памятник Гагарину | | 0.006 | Gagarin Monument |
Укротители коней | кони на аничковом мосту | 0.006 | The Horse Tamers | anichkov bridge horses
Терракотовая армия | | 0.006 | Terracotta Army |
Могила Неизвестного Солдата | неизвестный солдат | 0.006 | Tomb of the Unknown Soldier |
Памятник Хатико | хатико | 0.006 | Hachikō statue | hachiko
Воин-освободитель | трептов парк | 0.006 | Soviet Soldier Memorial (Treptower Park) | treptower park
Пьета | | 0.005 | Pietà | pieta
Памятник Юрию Долгорукому | | 0.005 | Yuri Dolgoruky Monument |
Аполлон Бельведерский | | 0.005 | Apollo Belvedere |
Лаокоон | | 0.004 | Laocoön | laocoon
Памятник Чижику-Пыжику | чижик пыжик | 0.004 | Chizhik-Pyzhik |
Атланты | атланты эрмитажа | 0.004 | Atlantes of the Hermitage | atlantes
Бюст Нефертити | нефертити | 0.004 | Nefertiti Bust | nefertiti
Атакующий бык | бык с уолл стрит | 0.004 | Charging Bull | wall street bull
Большой Будда | будда | 0.004 | Great Buddha | buddha statue
Алёша | алеша | 0.004 | Alyosha |
Памятник Жукову | | 0.004 | Zhukov Monument |
Тысячелетие России | | 0.004 | Millennium of Russia |
Моисей | моисей микеланджело | 0.003 | Moses (Michelangelo) | moses
Бременские музыканты | | 0.003 | Town Musicians of Bremen |
Памятник Маяковскому | | 0.003 | Mayakovsky Monument |
Памятник Гоголю | | 0.003 | Gogol Monument |
Ангел Севера | | 0.002 | Angel of the North |
Венера Виллендорфская | | 0.001 | Venus of Willendorf |
Мерлион | | 0.001 | Merlion |
"""

C6 = """
Снег | | 0.35 | Snow |
Лёд | лед, льдинка | 0.22 | Ice |
Мороженое | пломбир | 0.12 | Ice cream |
Шоколад | шоколадка | 0.05 | Chocolate |
Сосулька | сосульки | 0.04 | Icicle | icicles
Масло | сливочное масло | 0.03 | Butter |
Снеговик | снежная баба | 0.03 | Snowman |
Сердце | | 0.02 | Heart |
Ледник | ледники, полярные шапки | 0.02 | Glacier | glaciers, ice caps
Свеча | | 0.02 | Candle |
Сыр | | 0.01 | Cheese |
Деньги | зарплата | 0.01 | Money | salary, savings
Снежинка | | 0.01 | Snowflake |
Айсберг | | 0.006 | Iceberg |
Сугроб | сугробы | 0.006 | Snowdrift |
Конфета | тает во рту | 0.005 | Sweet | candy
Человек | девушка | 0.005 | Person | girl
Надежда | | 0.005 | Hope |
Леденец | | 0.004 | Lollipop | boiled sweet
Воск | | 0.004 | Wax |
Вечная мерзлота | мерзлота | 0.004 | Permafrost |
Иней | | 0.004 | Frost | hoarfrost
Силы | | 0.004 | Strength | energy
Запасы | | 0.004 | Supplies | stocks
Мясо | | 0.003 | Meat | tender meat
Ледяная скульптура | | 0.003 | Ice sculpture |
Туман | | 0.003 | Mist | fog
Холодец | | 0.002 | Aspic | kholodets
Желе | | 0.002 | Jelly |
Глазурь | | 0.002 | Icing | glaze
Звук | | 0.002 | Sound |
Дым | | 0.002 | Smoke |
Каток | | 0.002 | Ice rink | rink
Зефир | | 0.002 | Marshmallow |
"""

C7 = """
Картина | картины | 0.3 | Painting | picture, art
Фотография | фото, фотографии | 0.15 | Photo | photograph, photos
Часы | | 0.1 | Clock |
Ковёр | ковер | 0.08 | Rug | carpet
Зеркало | | 0.07 | Mirror |
Полка | полочка | 0.05 | Shelf | shelves
Календарь | | 0.04 | Calendar |
Постер | плакат | 0.03 | Poster |
Телевизор | | 0.03 | TV | television
Гирлянда | | 0.02 | Fairy lights | garland
Обои | | 0.01 | Wallpaper |
Вешалка | крючок, крючки | 0.01 | Coat hook | hook, hooks
Диплом | грамота, грамоты | 0.01 | Diploma | certificate, certificates
Карта | карта мира | 0.01 | Map | world map
Икона | | 0.01 | Icon |
Бра | светильник, лампа | 0.01 | Wall lamp | sconce, lamp
Портрет | | 0.01 | Portrait |
Шкафчик | навесной шкаф | 0.008 | Wall cabinet | cupboard
Кондиционер | | 0.006 | Air conditioner |
Полотенце | | 0.005 | Towel |
Рога | оленьи рога | 0.004 | Antlers |
Ружьё | ружье | 0.004 | Rifle | gun
Венок | рождественский венок | 0.004 | Wreath | christmas wreath
Ловец снов | | 0.004 | Dreamcatcher |
Ключница | | 0.004 | Key holder | key rack
Доска | магнитная доска | 0.004 | Board | noticeboard, whiteboard
Детские рисунки | рисунок | 0.004 | Children's drawings | drawing
Гитара | | 0.003 | Guitar |
Гобелен | | 0.003 | Tapestry |
Панно | | 0.003 | Wall panel |
Тарелки | декоративные тарелки | 0.003 | Decorative plates | plates
Медали | | 0.003 | Medals |
Расписание | | 0.003 | Timetable | schedule
Мишень | дартс | 0.003 | Dartboard | darts
Кашпо | | 0.003 | Hanging planter | planter
Флаг | | 0.003 | Flag |
Велосипед | | 0.002 | Bicycle | bike
Термометр | градусник | 0.002 | Thermometer |
Барометр | | 0.002 | Barometer |
Рождественский носок | | 0.002 | Christmas stocking | stocking
Сабля | меч | 0.002 | Sabre | sword
Маска | | 0.002 | Mask |
Объявление | | 0.002 | Notice |
"""

FILM_WHY = {
    "морозко": "зимняя сказка, но Нового года и Рождества в ней нет",
    "снежная королева": "зимняя сказка, но Нового года и Рождества в ней нет",
    "холодное сердце": "зимний мультфильм, но не про Новый год и Рождество",
    "снегурочка": "в сказке Островского и мультфильме 1952 года Нового года нет: там проводы зимы",
    "гарри поттер": "в фильмах есть рождественские сцены, но действие не на Новый год и Рождество",
    "умка": "зимний мультфильм, но не про Новый год",
}
EN_FILM_WHY = {
    "morozko": "a winter fairy tale, but there is no New Year or Christmas in it",
    "jack frost (1965)": "a winter fairy tale, but there is no New Year or Christmas in it",
    "the snow queen": "a winter fairy tale, but there is no New Year or Christmas in it",
    "frozen": "a winter cartoon, but not about New Year or Christmas",
    "snow maiden": "Ostrovsky's play and the 1952 cartoon are about the end of winter, not New Year",
    "harry potter": "the films have Christmas scenes, but are not set at New Year or Christmas",
}
PLANT_WHY = {
    "бонсай": "это способ выращивать маленькие деревья, а не вид растения",
    "ромашка": "полевой цветок, а не комнатное растение",
    "тюльпан": "садовый цветок, а не комнатное растение",
    "подсолнух": "садовое и полевое растение, а не комнатное",
    "одуванчик": "полевой цветок, а не комнатное растение",
    "береза": "дерево, которое дома не растёт",
}
EN_PLANT_WHY = {
    "bonsai": "it is a way of growing small trees, not a kind of plant",
    "daisy": "a wild flower, not a houseplant",
    "tulip": "a garden flower, not a houseplant",
    "sunflower": "a field and garden plant, not a houseplant",
    "dandelion": "a wild flower, not a houseplant",
    "birch": "a tree that does not grow indoors",
}
WORD_WHY = {
    "бикини": "назван по атоллу Бикини, а не по человеку",
    "коньяк": "назван по городу Коньяк, а не по человеку",
    "шампанское": "названо по региону Шампань, а не по человеку",
    "джинсы": "названы по городу Генуе, а не по человеку",
    "майонез": "назван по городу Маон, а не по человеку",
    "лимузин": "назван по области Лимузен, а не по человеку",
    "паника": "от имени бога Пана, а не человека",
    "эхо": "от имени нимфы Эхо, а не человека",
    "атлас": "от имени титана Атласа, а не человека",
    "морфий": "от имени бога сна Морфея, а не человека",
    "мерседес": "название марки машины, а не нарицательное слово",
}
EN_WORD_WHY = {
    "bikini": "named after Bikini Atoll, not a person",
    "cognac": "named after the town of Cognac, not a person",
    "champagne": "named after the Champagne region, not a person",
    "jeans": "named after the city of Genoa, not a person",
    "mayonnaise": "named after the town of Mahón, not a person",
    "limousine": "named after the Limousin region, not a person",
    "panic": "from the god Pan, not a person",
    "echo": "from the nymph Echo, not a person",
    "atlas": "from the Titan Atlas, not a person",
    "morphine": "from Morpheus, the god of dreams, not a person",
    "mercedes": "a car brand, not a common word",
}
SPACE_WHY = {
    "юрий гагарин": "в открытый космос не выходил: первым это сделал Леонов в 1965 году",
    "гагарин": "в открытый космос не выходил: первым это сделал Леонов в 1965 году",
    "валентина терешкова": "в открытый космос не выходила; первой женщиной в открытом космосе была Савицкая",
    "терешкова": "в открытый космос не выходила; первой женщиной в открытом космосе была Савицкая",
    "герман титов": "в открытый космос не выходил",
    "белка и стрелка": "это собаки, и в открытый космос они не выходили",
    "лайка": "это собака, и в открытый космос она не выходила",
    "сергей королев": "главный конструктор, сам в космос не летал",
    "королев": "главный конструктор, сам в космос не летал",
    "илон маск": "в космос не летал",
}
EN_SPACE_WHY = {
    "yuri gagarin": "he never did a spacewalk: Leonov was the first, in 1965",
    "gagarin": "he never did a spacewalk: Leonov was the first, in 1965",
    "valentina tereshkova": "she never did a spacewalk; the first woman to do one was Savitskaya",
    "tereshkova": "she never did a spacewalk; the first woman to do one was Savitskaya",
    "gherman titov": "he never did a spacewalk",
    "belka and strelka": "they were dogs and never did a spacewalk",
    "laika": "a dog that never did a spacewalk",
    "sergei korolev": "the chief designer, he never flew to space",
    "elon musk": "he has not flown to space",
}
PRICKLY_WHY = {"крапива": "крапива жжётся, а не колется"}
EN_PRICKLY_WHY = {"nettle": "a nettle stings rather than pricks", "stinging nettle": "a nettle stings rather than pricks"}
RANGES = ["альпы", "гималаи", "кавказ", "урал", "уральские горы", "анды", "кордильеры", "тянь шань", "памир",
          "карпаты", "пиренеи", "алтай", "хибины", "апеннины", "крымские горы", "скалистые горы", "саяны"]
MOUNT_WHY = {r: "это горная система или хребет, а не одна гора" for r in RANGES}
MOUNT_WHY["тибет"] = "это нагорье, а не одна гора"
EN_RANGES = ["alps", "himalayas", "caucasus", "urals", "ural mountains", "andes", "cordillera", "tian shan", "pamirs",
             "carpathians", "pyrenees", "altai", "khibiny", "apennines", "crimean mountains", "rocky mountains", "rockies"]
EN_MOUNT_WHY = {r: "a mountain range, not a single mountain" for r in EN_RANGES}
EN_MOUNT_WHY["tibet"] = "a plateau, not a single mountain"
HERO_WHY = {
    "колобок": "персонаж народной сказки, а не литературного произведения",
    "баба яга": "персонаж народных сказок, а не литературного произведения",
    "кощей бессмертный": "персонаж народных сказок, а не литературного произведения",
    "иван дурак": "персонаж народных сказок, а не литературного произведения",
    "емеля": "персонаж народной сказки, а не литературного произведения",
    "илья муромец": "герой былин, а не литературного произведения",
    "человек паук": "герой комиксов и фильмов, а не литературы",
    "бэтмен": "герой комиксов и фильмов, а не литературы",
    "микки маус": "герой мультфильмов, а не литературы",
    "шрек": "известен по мультфильмам, а не по книге",
}
EN_HERO_WHY = {
    "kolobok": "a folk-tale character, not from a literary work",
    "baba yaga": "a folk-tale character, not from a literary work",
    "koschei the deathless": "a folk-tale character, not from a literary work",
    "ilya muromets": "a hero of folk epics, not of a literary work",
    "spider-man": "a comic-book and film hero, not a literary one",
    "batman": "a comic-book and film hero, not a literary one",
    "mickey mouse": "a cartoon character, not a literary one",
    "shrek": "known from the cartoons, not the book",
}

rare = [
    prompt("d5r1", "Назовите фильм или мультфильм, действие которого происходит на Новый год или Рождество", "Любой страны",
           ["фильм", "мультфильм", "кино"], R1, 0.0005,
           list(FILM_WHY),
           {"c": "Эта прекрасная жизнь", "why": "рождественской классикой фильм 1946 года стал после 1974-го: у него истекли авторские права в США, и местные телеканалы стали показывать его бесплатно"},
           hint="Засчитывать фильмы и мультфильмы любой страны, где действие происходит в Новый год, под Новый год, в Рождество или в сочельник, или праздник важен для сюжета («Ирония судьбы», «Крепкий орешек», «Двенадцать месяцев»). Просто зимние фильмы без праздника («Морозко», «Холодное сердце», «Снежная королева») не засчитывать. Франшизу засчитывать, если праздник есть в названной части или во всех частях («Ёлки»).",
           why=FILM_WHY,
           en={"text": "Name a film or cartoon set at New Year or Christmas", "note": "Any country",
               "hint": "Count films and cartoons from any country set on or around New Year, Christmas or Christmas Eve, or where the holiday matters to the plot (The Irony of Fate, Die Hard, The Twelve Months). Winter films without the holiday (Morozko, Frozen, The Snow Queen) do not count.",
               "strip": "film, movie, cartoon, the", "reject": ", ".join(EN_FILM_WHY), "why": EN_FILM_WHY,
               "golden": "the 1946 film became a Christmas classic after 1974, when its US copyright lapsed and local TV stations could show it for free"}),
    prompt("d5r2", "Назовите комнатное растение", "", ["растение", "комнатное", "цветок"], R2, 0.0005,
           list(PLANT_WHY),
           {"c": "Пуансеттия", "why": "английское название дано в честь Джоэла Пуансетта, первого посланника США в Мексике: в 1820-х он привёз растение в США"},
           hint="Засчитывать растения, которые обычно держат дома в горшках, включая суккуленты, хищные растения и цитрусы в горшке. Садовые и полевые растения (ромашка, тюльпан, подсолнух) и деревья не засчитывать.",
           why=PLANT_WHY,
           en={"text": "Name a houseplant", "hint": "Count plants usually kept indoors in pots, including succulents, carnivorous plants and potted citrus. Garden and wild plants (daisy, tulip, sunflower) and trees do not count.",
               "strip": "plant, houseplant, the, a", "reject": ", ".join(EN_PLANT_WHY), "why": EN_PLANT_WHY,
               "golden": "its English name honours Joel Roberts Poinsett, the first US minister to Mexico, who brought the plant to the US in the 1820s"}),
    prompt("d5r3", "Назовите слово, которое произошло от фамилии или имени человека", "Нарицательное слово",
           ["слово"], R3, 0.0005,
           list(WORD_WHY),
           {"c": "Силуэт", "why": "Этьен де Силуэт в 1759 году был генеральным контролёром финансов Франции и так экономил, что «à la Silhouette» стали называть всё дешёвое, в том числе дешёвые портреты-тени из чёрной бумаги"},
           hint="Засчитывать нарицательные слова русского языка, которые произошли от имени, фамилии или титула реального человека или литературного героя: бойкот, сэндвич, ватт, галифе, донжуан, обломовщина. Сами фамилии и названия фирм (Мерседес), слова от названий мест (бикини, коньяк) и от имён богов (паника, эхо) не засчитывать. «Хулиган» засчитывать: происхождение от фамилии считается основной версией.",
           why=WORD_WHY,
           en={"text": "Name a word that comes from a person's surname or first name", "note": "A common word",
               "hint": "Count common words that come from the name, surname or title of a real person or a literary character: boycott, sandwich, watt, cardigan, don juan. Surnames and brand names themselves (Mercedes), words from place names (bikini, cognac) and from names of gods (panic, echo) do not count. Hooligan counts.",
               "strip": "word, the", "reject": ", ".join(EN_WORD_WHY), "why": EN_WORD_WHY,
               "golden": "Étienne de Silhouette, French Controller-General of Finances in 1759, was so penny-pinching that anything cheap was called à la Silhouette, including cheap black-paper profile portraits"}),
    prompt("d5r4", "Назовите космонавта или астронавта, который выходил в открытый космос", "Любой страны",
           ["космонавт", "астронавт", "космонавтка"], R4, 0.0005,
           list(SPACE_WHY),
           {"c": "Брюс Маккэндлесс", "why": "в 1984 году первым вышел в открытый космос без страховочного троса, на реактивном ранце MMU"},
           hint="Засчитывать людей любой страны, которые хотя бы раз выходили в открытый космос, в том числе на поверхность Луны (Армстронг, Олдрин). Кто летал в космос, но не выходил (Гагарин, Терешкова, Герман Титов), не засчитывать.",
           why=SPACE_WHY,
           en={"text": "Name a cosmonaut or astronaut who has done a spacewalk", "note": "Any country",
               "hint": "Count people from any country who did at least one spacewalk, including walks on the Moon (Armstrong, Aldrin). Those who flew to space without a spacewalk (Gagarin, Tereshkova, Gherman Titov) do not count.",
               "strip": "cosmonaut, astronaut, the", "reject": ", ".join(EN_SPACE_WHY), "why": EN_SPACE_WHY,
               "golden": "in 1984 he made the first untethered spacewalk, flying the MMU jet backpack"}),
    prompt("d5r5", "Назовите то, что бывает колючим", "", [], R5, 0.0005,
           list(PRICKLY_WHY),
           {"c": "Рыба-ёж", "why": "в опасности раздувается, глотая воду или воздух, и её шипы встают во все стороны"},
           hint="Засчитывать всё, что бывает колючим в прямом или переносном смысле: растения и животные с иглами и шипами, колючие ткани и щетина, колючий взгляд, ветер, мороз, характер.",
           why=PRICKLY_WHY,
           en={"text": "Name something that can be prickly",
               "hint": "Count anything that can be prickly, literally or figuratively: plants and animals with spines or thorns, scratchy fabrics and stubble, a prickly look, a biting wind or frost, a prickly character.",
               "strip": "the, a", "reject": ", ".join(EN_PRICKLY_WHY), "why": EN_PRICKLY_WHY,
               "golden": "when threatened it inflates by swallowing water or air, and its spines stick out in all directions"}),
    prompt("d5r6", "Назовите гору или горную вершину", "Одну гору, а не горную систему", ["гора", "вершина", "горная вершина"], R6, 0.0005,
           list(MOUNT_WHY),
           {"c": "Чимборасо", "why": "её вершина -- самая далёкая от центра Земли точка поверхности: на 2,1 км дальше Эвереста, хотя над уровнем моря она ниже"},
           hint="Засчитывать отдельные горы, вершины, пики и вулканы любой страны, в том числе невысокие (Машук, Ай-Петри) и на других планетах (Олимп на Марсе). Горные системы и хребты (Альпы, Гималаи, Кавказ, Урал) не засчитывать.",
           why=MOUNT_WHY,
           en={"text": "Name a mountain or a mountain peak", "note": "One mountain, not a range",
               "hint": "Count single mountains, peaks and volcanoes in any country, low ones included (Mashuk, Ai-Petri), and on other planets (Olympus Mons). Mountain ranges (the Alps, the Himalayas, the Caucasus, the Urals) do not count.",
               "strip": "mount, mountain, peak, the", "reject": ", ".join(EN_MOUNT_WHY), "why": EN_MOUNT_WHY,
               "golden": "its summit is the point on Earth's surface farthest from the centre of the Earth: 2.1 km farther than Everest's, though lower above sea level"}),
    prompt("d5r7", "Назовите литературного героя или героиню", "Персонажа книги, пьесы или поэмы", ["герой", "героиня", "персонаж"], R7, 0.0005,
           list(HERO_WHY),
           {"c": "Эркюль Пуаро", "why": "единственный вымышленный герой, которому The New York Times дала некролог на первой полосе: в 1975 году, после выхода романа «Занавес»"},
           hint="Засчитывать персонажей романов, повестей, рассказов, пьес, поэм и литературных сказок любой страны, в том числе животных (Муму, Винни-Пух). Персонажей народных сказок и былин (Колобок, Баба-яга, Илья Муромец) и героев, известных только по комиксам и кино (Человек-паук), не засчитывать.",
           why=HERO_WHY,
           en={"text": "Name a character from literature", "note": "From a book, play or poem",
               "hint": "Count characters of novels, stories, plays, poems and literary fairy tales from any country, animals included (Mumu, Winnie-the-Pooh). Folk-tale and folk-epic characters (Kolobok, Baba Yaga) and heroes known only from comics and films (Spider-Man) do not count.",
               "strip": "character, hero, heroine, the", "reject": ", ".join(EN_HERO_WHY), "why": EN_HERO_WHY,
               "golden": "the only fictional character to get an obituary on the front page of The New York Times, in 1975, after the novel Curtain came out"}),
]

common = [
    prompt("d5c1", "Назовите то, что делают в новогодние праздники", "", [], C1, 0.002, [],
           en={"text": "Name something people do during the New Year holidays"}),
    prompt("d5c2", "Назовите птицу", "", ["птица"], C2, 0.002,
           ["летучая мышь", "птеродактиль", "феникс", "жар птица"],
           why={"летучая мышь": "это зверь, а не птица", "птеродактиль": "летающий ящер, а не птица",
                "феникс": "мифическая птица", "жар птица": "сказочная птица"},
           en={"text": "Name a bird", "strip": "bird, the", "reject": "bat, pterodactyl, phoenix, firebird",
               "why": {"bat": "a mammal, not a bird", "pterodactyl": "a flying reptile, not a bird",
                       "phoenix": "a mythical bird", "firebird": "a fairy-tale bird"}}),
    prompt("d5c3", "Назовите новогоднюю песню", "Или рождественскую", ["песня", "песенка"], C3, 0.002,
           ["гимн", "гимн россии", "пусть бегут неуклюже"],
           hint="Засчитывать новогодние и рождественские песни любой страны, включая песни из новогодних фильмов и мультфильмов («Ирония судьбы», «Чародеи», «Карнавальная ночь», «Зима в Простоквашино»).",
           why={"гимн": "звучит после курантов, но это гимн, а не новогодняя песня",
                "гимн россии": "звучит после курантов, но это гимн, а не новогодняя песня",
                "пусть бегут неуклюже": "это песенка крокодила Гены про день рождения"},
           en={"text": "Name a New Year or Christmas song", "strip": "song, the",
               "hint": "Count New Year and Christmas songs from any country, including songs from New Year films and cartoons.",
               "reject": "national anthem, anthem, happy birthday",
               "why": {"national anthem": "it plays at midnight, but it is an anthem, not a New Year song",
                       "anthem": "it plays at midnight, but it is an anthem, not a New Year song",
                       "happy birthday": "a birthday song"}}),
    prompt("d5c4", "Назовите то, что жарят на сковородке", "", ["жареный", "жареная", "жареные"], C4, 0.002,
           ["суп", "борщ"], why={"суп": "его варят, а не жарят", "борщ": "его варят, а не жарят"},
           en={"text": "Name something people fry in a pan", "strip": "fried, the", "reject": "soup, borscht",
               "why": {"soup": "it is boiled, not fried", "borscht": "it is boiled, not fried"}}),
    prompt("d5c5", "Назовите известный памятник или скульптуру", "", ["памятник", "скульптура", "статуя"], C5, 0.002,
           ["эйфелева башня", "колизей", "кремль", "пирамида хеопса", "пизанская башня", "биг бен"],
           hint="Засчитывать памятники, монументы, статуи и скульптуры любой страны и эпохи. Здания и сооружения (Эйфелева башня, Колизей, пирамиды) не засчитывать.",
           why={k: "это здание или сооружение, а не памятник или скульптура" for k in
                ["эйфелева башня", "колизей", "кремль", "пирамида хеопса", "пизанская башня", "биг бен"]},
           en={"text": "Name a famous monument or sculpture", "strip": "monument, statue, sculpture, the",
               "hint": "Count monuments, memorials, statues and sculptures from any country and era. Buildings and structures (the Eiffel Tower, the Colosseum, the pyramids) do not count.",
               "reject": "eiffel tower, colosseum, kremlin, great pyramid, leaning tower of pisa, big ben",
               "why": {k: "a building or structure, not a monument or sculpture" for k in
                       ["eiffel tower", "colosseum", "kremlin", "great pyramid", "leaning tower of pisa", "big ben"]}}),
    prompt("d5c6", "Назовите то, что тает", "", [], C6, 0.002, ["вода"],
           hint="Засчитывать прямой и переносный смысл: тают снег и лёд, тает во рту, тают деньги и надежда, сердце тает.",
           why={"вода": "вода получается, когда что-то растаяло"},
           en={"text": "Name something that melts", "reject": "water", "why": {"water": "water is what you get after something melts"},
               "hint": "Count literal and figurative senses: snow and ice melt, food melts in the mouth, money and hope melt away, a heart melts."}),
    prompt("d5c7", "Назовите то, что вешают на стену", "", [], C7, 0.002, ["стена"],
           en={"text": "Name something people hang on a wall", "reject": "wall"}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 5, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day5.json (written by scripts/gen_day5.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
