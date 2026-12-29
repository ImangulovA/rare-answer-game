"""Generate content/days/day8.json and content/en/day8_en.txt (game day 8, 2026-12-28, «Новый год близко»).

Usage (from the project folder):
    python scripts/gen_day8.py content/days/day8.json content/en/day8_en.txt
    python scripts/add_en.py content/days/day8.json content/en/day8_en.txt
    python scripts/verify_day.py content/days/day8.json

Prompts: docs/PLAN_DAYS_3_12.md § "Day 8" (no draft; answer lists and golden designed here, 2026-12-21).
Mixed category order (CATEGORIES § 7 p. 1), ids follow the file order:
    rare:   d8r1 ТРИВИА (изобретатель, plan R6) | d8r2 ПРИРОДА (гриб, R4) | d8r3 СЛОВО (из немецкого, R2) |
            d8r4 БЫТ (кухонная утварь, R7) | d8r5 МИР (пустыня, R1) | d8r6 КУЛЬТУРА (фантаст, R3) |
            d8r7 ТО ЧТО (блестящее, R5)
    common: d8c1 ЕДА (бутерброд) | d8c2 КУЛЬТУРА (танец) | d8c3 БЫТ (карманы куртки) |
            d8c4 ОПЫТ (покупают перед Новым годом) | d8c5 КУЛЬТУРА (детский писатель) | d8c6 ТО ЧТО (острое) |
            d8c7 РОССИЯ (город России, кроме Москвы и Санкт-Петербурга)

Answer line: Ru | ru aliases | share | En | en aliases. Share may be empty -> block default.
Shares are eyeball estimates (unverified), as on days 0-2: the start screen says robot judges estimate them.
Golden facts: each checked against the Wikipedia page named in the comment above its prompt (read 2026-12-21).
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


# ---------------- d8r1 inventor (ТРИВИА) ----------------
# Golden: en.wikipedia.org/wiki/Hedy_Lamarr (§ Inventing career: frequency-hopping system developed with George
# Antheil; "Modern wireless systems such as Bluetooth, Wi-Fi, GPS ... use principles related to spread spectrum").
R1 = """
Эдисон | томас эдисон | 0.2 | Edison | thomas edison
Тесла | никола тесла | 0.12 | Tesla | nikola tesla
Попов | александр попов | 0.06 | Popov | alexander popov
Кулибин | иван кулибин | 0.05 | Kulibin | ivan kulibin
Белл | александр белл, грэхем белл, александр грейам белл | 0.04 | Bell | alexander graham bell, graham bell
Леонардо да Винчи | да винчи, леонардо | 0.04 | Leonardo da Vinci | da vinci, leonardo
Братья Райт | райт, уилбур райт, орвилл райт | 0.03 | Wright brothers | wright, orville wright, wilbur wright
Гутенберг | иоганн гутенберг | 0.025 | Gutenberg | johannes gutenberg
Уатт | джеймс уатт, ватт, джеймс ватт | 0.02 | Watt | james watt
Нобель | альфред нобель | 0.02 | Nobel | alfred nobel
Калашников | михаил калашников | 0.02 | Kalashnikov | mikhail kalashnikov
Стив Джобс | джобс | 0.02 | Steve Jobs | jobs
Генри Форд | форд | 0.015 | Henry Ford | ford
Илон Маск | маск | 0.012 | Elon Musk | musk
Архимед | | 0.015 | Archimedes |
Маркони | гульельмо маркони | 0.012 | Marconi | guglielmo marconi
Эйнштейн | альберт эйнштейн | 0.01 | Einstein | albert einstein
Ползунов | иван ползунов | 0.01 | Polzunov | ivan polzunov
Сикорский | игорь сикорский | 0.01 | Sikorsky | igor sikorsky
Ньютон | исаак ньютон | 0.008 | Newton | isaac newton
Циолковский | константин циолковский | 0.008 | Tsiolkovsky |
Можайский | александр можайский | 0.008 | Mozhaysky | mozhaisky
Яблочков | павел яблочков | 0.008 | Yablochkov | pavel yablochkov
Лодыгин | александр лодыгин | 0.006 | Lodygin | alexander lodygin
Черепановы | черепанов, братья черепановы | 0.006 | Cherepanov brothers | cherepanov
Ломоносов | михаил ломоносов | 0.006 | Lomonosov | mikhail lomonosov
Морзе | сэмюэл морзе | 0.006 | Morse | samuel morse
Братья Люмьер | люмьер | 0.006 | Lumière brothers | lumiere, lumiere brothers
Королёв | сергей королев | 0.006 | Korolev | sergei korolev
Котельников | глеб котельников | 0.005 | Kotelnikov | gleb kotelnikov
Зворыкин | владимир зворыкин | 0.005 | Zworykin | vladimir zworykin
Дизель | рудольф дизель | 0.005 | Diesel | rudolf diesel
Карл Бенц | бенц | 0.005 | Karl Benz | benz
Стефенсон | джордж стефенсон | 0.004 | Stephenson | george stephenson
Кольт | сэмюэл кольт | 0.004 | Colt | samuel colt
Галилей | галилео галилей | 0.004 | Galileo | galileo galilei
Тьюринг | алан тьюринг | 0.003 | Turing | alan turing
Эрнё Рубик | рубик | 0.003 | Ernő Rubik | rubik, erno rubik
Туполев | андрей туполев | 0.003 | Tupolev |
Фарадей | майкл фарадей | 0.003 | Faraday | michael faraday
Вольта | алессандро вольта | 0.003 | Volta | alessandro volta
Франклин | бенджамин франклин | 0.003 | Franklin | benjamin franklin
Тим Бернерс-Ли | бернерс ли | 0.003 | Tim Berners-Lee | berners-lee
Даймлер | готлиб даймлер | 0.003 | Daimler | gottlieb daimler
Пажитнов | алексей пажитнов | 0.002 | Pajitnov | alexey pajitnov
Термен | лев термен | 0.002 | Theremin | leon theremin
Шухов | владимир шухов | 0.002 | Shukhov |
Паскаль | блез паскаль | 0.002 | Pascal | blaise pascal
Фултон | роберт фултон | 0.002 | Fulton | robert fulton
Зингер | исаак зингер | 0.002 | Singer | isaac singer
Кусто | жак ив кусто | 0.002 | Cousteau | jacques cousteau
Гюйгенс | христиан гюйгенс | 0.001 | Huygens | christiaan huygens
Баббидж | чарльз беббидж, беббидж | 0.001 | Babbage | charles babbage
Хеди Ламарр | ламарр | 0.0008 | Hedy Lamarr | lamarr
Дагер | луи дагер | 0.0008 | Daguerre | louis daguerre
Отис | элиша отис | 0.0008 | Otis | elisha otis
Жиллетт | кинг жиллетт | 0.0008 | Gillette | king c gillette
Гатлинг | ричард гатлинг | 0.0008 | Gatling | richard gatling
Бэрд | джон логи бэрд | 0.0008 | Baird | john logie baird
Понятов | александр понятов | 0.0008 | Poniatoff | alexander poniatoff
Нартов | андрей нартов | 0.0008 | Nartov | andrey nartov
Истмен | джордж истмен | 0.0006 | Eastman | george eastman
Цузе | конрад цузе | 0.0006 | Zuse | konrad zuse
Ньепс | нисефор ньепс | 0.0005 | Niépce | niepce
Гудьир | чарльз гудьир | 0.0005 | Goodyear | charles goodyear
Мэри Андерсон | | 0.0004 | Mary Anderson |
Стефани Кволек | кволек | 0.0004 | Stephanie Kwolek | kwolek
Джозефина Кокрейн | кокрейн | 0.0004 | Josephine Cochrane | cochrane
Мелитта Бенц | | 0.0004 | Melitta Bentz | melitta
Кэрриер | уиллис кэрриер | 0.0004 | Carrier | willis carrier
"""

# ---------------- d8r2 mushroom / fungus (ПРИРОДА) ----------------
# Golden: en.wikipedia.org/wiki/Ophiocordyceps_unilateralis ("zombie-ant fungus ... discovered by ... Alfred Russel
# Wallace in 1859"; "death grip": the infected ant locks its mandibles onto a leaf and dies hanging from it).
R2 = """
Белый гриб | боровик, белый | 0.2 | Porcini | cep, penny bun, king bolete
Мухомор | | 0.12 | Fly agaric | amanita muscaria
Подберёзовик | подберезовик | 0.08 | Birch bolete | brown birch bolete
Лисичка | лисички | 0.07 | Chanterelle | chanterelles
Подосиновик | | 0.06 | Orange birch bolete | aspen bolete, red-capped scaber stalk
Шампиньон | шампиньоны | 0.06 | Champignon | button mushroom, white mushroom, agaricus
Опёнок | опята, опенок, опенки | 0.05 | Honey fungus | honey mushroom, armillaria
Маслёнок | маслята, масленок | 0.04 | Slippery jack | suillus
Сыроежка | сыроежки | 0.03 | Russula | brittlegill
Груздь | грузди | 0.025 | Milk cap | lactarius
Бледная поганка | поганка | 0.025 | Death cap | toadstool, amanita phalloides
Рыжик | рыжики | 0.02 | Saffron milk cap |
Вешенка | вешенки | 0.015 | Oyster mushroom |
Трюфель | | 0.015 | Truffle |
Сморчок | | 0.01 | Morel |
Волнушка | | 0.01 | Woolly milkcap |
Моховик | | 0.008 | Xerocomus | suede bolete
Дождевик | | 0.008 | Puffball |
Шиитаке | шитаке | 0.008 | Shiitake |
Строчок | | 0.006 | False morel | gyromitra
Плесень | | 0.006 | Mould | mold
Свинушка | | 0.005 | Brown roll-rim | paxillus
Дрожжи | | 0.005 | Yeast |
Гриб-зонтик | зонтик | 0.004 | Parasol mushroom | parasol
Валуй | | 0.004 | Stinking brittlegill | russula foetens
Чага | | 0.004 | Chaga |
Трутовик | | 0.004 | Bracket fungus | polypore, tinder fungus
Говорушка | | 0.003 | Clitocybe | funnel cap
Рядовка | | 0.003 | Tricholoma | knight mushroom
Чайный гриб | комбуча | 0.003 | Kombucha | scoby
Пеницилл | пенициллиум | 0.002 | Penicillium |
Сатанинский гриб | | 0.002 | Satan's bolete |
Польский гриб | | 0.002 | Bay bolete | imleria badia
Навозник | | 0.002 | Inky cap | shaggy ink cap
Энокитаке | эноки | 0.0015 | Enoki |
Псилоцибе | псилоцибиновые грибы, галлюциногенные грибы | 0.0015 | Psilocybe | magic mushrooms, psilocybin mushrooms
Ежовик гребенчатый | ежовик, львиная грива | 0.0012 | Lion's mane | lion's mane mushroom
Рейши | ганодерма, линчжи | 0.001 | Reishi | lingzhi, ganoderma
Горькушка | | 0.001 | Rufous milkcap |
Кордицепс | гриб зомби, офиокордицепс | 0.0008 | Cordyceps | zombie-ant fungus, ophiocordyceps
Веселка | | 0.0008 | Stinkhorn | common stinkhorn
Мейтаке | гриб баран, грифола | 0.0008 | Maitake | hen-of-the-woods, grifola
Аурикулярия | древесный гриб, муэр | 0.0008 | Wood ear | jelly ear, auricularia
Спорынья | | 0.0006 | Ergot |
Мокруха | | 0.0005 | Slimy spike-cap | gomphidius
Синяк | | 0.0005 | Cornflower bolete | gyroporus cyanescens
Звездовик | | 0.0005 | Earthstar |
Кандида | | 0.0004 | Candida |
"""

# ---------------- d8r3 word from German (СЛОВО) ----------------
# Golden: ru.wikipedia.org/wiki/Галстук ("Halstuch, что означает «шейный платок»"; "В XVIII веке шейный платок с
# длинными концами стали называть «галстуком»"). Other etymologies: Vasmer from memory (unverified), shares eyeball.
R3 = """
Бутерброд | | 0.2 | Butterbrod | butterbrot
Рюкзак | | 0.06 | Rucksack | backpack
Штраф | | 0.05 | Fine (penalty) | fine, strafe
Шлагбаум | | 0.04 | Barrier gate | schlagbaum, boom barrier
Бухгалтер | | 0.04 | Accountant | buchhalter
Вундеркинд | | 0.03 | Wunderkind | child prodigy
Ландшафт | | 0.03 | Landscape | landschaft
Картофель | | 0.025 | Potato | kartoffel
Курорт | | 0.02 | Resort | kurort
Шахта | | 0.02 | Mine shaft | schacht, mine
Парикмахер | | 0.02 | Hairdresser | perückenmacher
Ярмарка | | 0.015 | Fair | jahrmarkt
Штаб | | 0.015 | Headquarters | stab
Шрифт | | 0.012 | Typeface | font, schrift
Фейерверк | | 0.012 | Fireworks | feuerwerk
Абзац | | 0.01 | Paragraph | absatz
Вальс | | 0.01 | Waltz | walzer
Шина | | 0.008 | Tyre | tire, schiene
Шланг | | 0.008 | Hose | schlange
Шприц | | 0.008 | Syringe | spritze
Штамп | штемпель | 0.008 | Stamp | stempel
Штурм | | 0.006 | Assault | sturm
Цех | | 0.006 | Workshop | zeche, shop floor
Циферблат | | 0.006 | Clock face | dial, zifferblatt
Масштаб | | 0.006 | Scale | massstab
Лагерь | | 0.005 | Camp |
Глинтвейн | | 0.005 | Mulled wine | glühwein, gluhwein
Шницель | | 0.005 | Schnitzel |
Шнапс | | 0.004 | Schnapps |
Торт | | 0.006 | Cake | torte
Фартук | | 0.004 | Apron |
Шайба | | 0.004 | Puck | washer, scheibe
Капут | | 0.004 | Kaput | kaputt
Штрудель | | 0.003 | Strudel |
Вафля | вафли | 0.003 | Waffle | wafer, waffel
Ранец | | 0.003 | Satchel | ranzen, school bag
Галстук | | 0.002 | Tie | necktie, halstuch
Крендель | | 0.002 | Pretzel | kringel
Шифер | | 0.002 | Slate | schiefer
Шуруп | | 0.002 | Wood screw | screw, schraube
Гастроли | гастроль | 0.002 | Tour | touring, gastrolle
Плацкарт | плацкарта | 0.002 | Reserved seat | platzkarte
Бюстгальтер | | 0.002 | Bra | büstenhalter, brassiere
Пудель | | 0.002 | Poodle | pudel
Блицкриг | блиц | 0.002 | Blitzkrieg | blitz
Дуршлаг | | 0.002 | Colander | durchschlag
Цейтнот | | 0.0015 | Time trouble | zeitnot
Мольберт | | 0.0015 | Easel | malbrett
Фельдшер | | 0.0015 | Paramedic | feldscher
Шлягер | | 0.0015 | Hit song | schlager
Лобзик | | 0.0012 | Fret saw | laubsäge
Шулер | | 0.001 | Cardsharp | card sharp
Эрзац | | 0.001 | Ersatz | substitute
Ефрейтор | | 0.001 | Lance corporal | gefreiter
Фрау | | 0.001 | Frau |
Кунштюк | | 0.0008 | Trick | kunststück
Гауптвахта | | 0.0008 | Guardhouse | hauptwache
Бакенбарды | | 0.0008 | Sideburns | backenbart
Гроссмейстер | | 0.0008 | Grandmaster | großmeister
Брандмауэр | | 0.0006 | Firewall | brandmauer
Штангенциркуль | | 0.0006 | Vernier caliper | caliper
Мундштук | | 0.0006 | Cigarette holder | mouthpiece
"""

# ---------------- d8r4 kitchenware (БЫТ) ----------------
# Golden: en.wikipedia.org/wiki/French_press ("In 1928, a coffee press was created by Milanese designers Giulio
# Moneta and Attilio Calimani which had a spring to seal the filter, and patented it in the United States in 1929").
R4 = """
Кастрюля | | 0.2 | Saucepan | pot, stockpot
Сковорода | сковородка | 0.14 | Frying pan | skillet, pan
Тарелка | | 0.08 | Plate |
Ложка | | 0.06 | Spoon |
Вилка | | 0.05 | Fork |
Нож | | 0.05 | Knife |
Чашка | | 0.04 | Cup |
Кружка | | 0.03 | Mug |
Половник | поварешка | 0.03 | Ladle |
Чайник | | 0.03 | Kettle |
Стакан | | 0.025 | Glass | tumbler
Тёрка | терка | 0.02 | Grater |
Дуршлаг | | 0.015 | Colander |
Миска | | 0.015 | Bowl |
Разделочная доска | доска | 0.015 | Chopping board | cutting board
Блюдце | | 0.012 | Saucer |
Лопатка | | 0.012 | Spatula |
Скалка | | 0.01 | Rolling pin |
Венчик | | 0.008 | Whisk |
Ковш | ковшик | 0.008 | Small saucepan | dipper
Бокал | | 0.008 | Wine glass |
Сотейник | | 0.006 | Sauté pan | saute pan
Противень | | 0.006 | Baking tray | baking sheet
Салатница | | 0.006 | Salad bowl |
Мясорубка | | 0.006 | Meat grinder | mincer
Форма для выпечки | форма | 0.005 | Baking tin | baking pan, cake tin
Рюмка | | 0.005 | Shot glass |
Турка | джезва | 0.005 | Cezve | turkish coffee pot, ibrik
Заварочный чайник | заварник | 0.005 | Teapot |
Графин | | 0.004 | Carafe | decanter
Кувшин | | 0.004 | Jug | pitcher
Сахарница | | 0.004 | Sugar bowl |
Солонка | | 0.004 | Salt shaker | salt cellar
Казан | | 0.004 | Kazan | cauldron
Шумовка | | 0.004 | Skimmer | slotted spoon
Вок | | 0.003 | Wok |
Толкушка | | 0.003 | Potato masher | masher
Щипцы | кухонные щипцы | 0.003 | Tongs | kitchen tongs
Консервный нож | открывалка | 0.003 | Can opener | tin opener
Штопор | | 0.003 | Corkscrew |
Сито | | 0.003 | Sieve |
Самовар | | 0.003 | Samovar |
Поднос | | 0.003 | Tray |
Контейнер для еды | контейнер | 0.003 | Food container | container, tupperware
Прихватка | | 0.003 | Oven glove | pot holder, oven mitt
Супница | | 0.002 | Soup tureen | tureen
Перечница | | 0.002 | Pepper pot | pepper shaker
Ступка | пестик, ступка и пестик | 0.002 | Mortar and pestle | mortar, pestle
Воронка | | 0.002 | Funnel |
Овощечистка | | 0.002 | Peeler | vegetable peeler
Кофейник | | 0.002 | Coffee pot |
Палочки для еды | палочки | 0.002 | Chopsticks |
Термос | | 0.002 | Thermos | vacuum flask
Чугунок | | 0.0015 | Cast-iron pot |
Чеснокодавка | давилка для чеснока | 0.0015 | Garlic press |
Блинница | блинная сковорода | 0.001 | Crêpe pan | crepe pan, pancake pan
Пиала | | 0.001 | Piala | tea bowl
Мерный стакан | | 0.001 | Measuring jug | measuring cup
Френч-пресс | кофейник с поршнем | 0.0008 | French press | cafetière, cafetiere, plunger pot
Яйцерезка | | 0.0008 | Egg slicer |
Гусятница | | 0.0008 | Roasting pan | roaster
Креманка | | 0.0008 | Dessert dish | sundae glass
Фондюшница | | 0.0006 | Fondue pot | fondue set
Кондитерский мешок | | 0.0006 | Piping bag |
Тажин | | 0.0005 | Tagine |
"""

# ---------------- d8r5 desert (МИР) ----------------
# Golden: en.wikipedia.org/wiki/Lut_Desert ("land surface temperatures reaching 70.7 °C (159.3 °F) in 2005", MODIS on
# NASA's Aqua satellite; "the highest-known land surface temperature on Earth").
R5 = """
Сахара | | 0.3 | Sahara |
Гоби | | 0.12 | Gobi |
Каракумы | | 0.06 | Karakum | kara kum, garagum
Атакама | | 0.05 | Atacama |
Калахари | | 0.04 | Kalahari |
Кызылкум | кызылкумы | 0.04 | Kyzylkum | kyzyl kum
Намиб | | 0.025 | Namib |
Антарктида | антарктическая пустыня | 0.015 | Antarctica | antarctic desert
Мохаве | | 0.015 | Mojave |
Аравийская пустыня | аравийская | 0.012 | Arabian Desert |
Такла-Макан | такламакан | 0.012 | Taklamakan | taklimakan
Долина Смерти | | 0.01 | Death Valley |
Руб-эль-Хали | пустая четверть | 0.008 | Rub' al Khali | empty quarter, rub al khali
Тар | великая индийская пустыня | 0.006 | Thar | great indian desert
Большая пустыня Виктория | пустыня виктория | 0.005 | Great Victoria Desert |
Негев | | 0.005 | Negev |
Сонора | | 0.004 | Sonoran Desert | sonora
Ливийская пустыня | | 0.004 | Libyan Desert |
Синайская пустыня | синай | 0.004 | Sinai Desert | sinai
Арктическая пустыня | | 0.003 | Arctic desert |
Сирийская пустыня | | 0.002 | Syrian Desert |
Большая Песчаная пустыня | | 0.002 | Great Sandy Desert |
Патагонская пустыня | патагония | 0.002 | Patagonian Desert | patagonia
Чарские пески | | 0.002 | Chara Sands |
Гибсона | пустыня гибсона | 0.0015 | Gibson Desert |
Симпсон | пустыня симпсона | 0.0015 | Simpson Desert |
Нубийская пустыня | | 0.0015 | Nubian Desert |
Танами | | 0.001 | Tanami |
Деште-Кевир | кевир, дешт е кевир | 0.001 | Dasht-e Kavir | kavir
Чиуауа | чихуахуа | 0.001 | Chihuahuan Desert | chihuahua
Данакиль | | 0.001 | Danakil |
Деште-Лут | лут, дешт е лут, дашт е лут | 0.0008 | Dasht-e Lut | lut desert, lut
Большой Бассейн | | 0.0008 | Great Basin Desert |
Тенере | | 0.0008 | Ténéré | tenere
Мойынкум | муюнкум | 0.0008 | Moyynkum |
Сарыкум | | 0.0008 | Sarykum dune |
Белая пустыня | | 0.0006 | White Desert |
Сечура | | 0.0006 | Sechura |
Бетпак-Дала | | 0.0006 | Betpak-Dala |
Ордос | | 0.0005 | Ordos |
Алашань | | 0.0005 | Alashan | alxa
Бадын-Джаран | | 0.0005 | Badain Jaran |
"""

# ---------------- d8r6 science fiction / fantasy writer (КУЛЬТУРА) ----------------
# Golden: en.wikipedia.org/wiki/Frankenstein (Byron suggested that he, Mary, Percy and Polidori each write a ghost
# story, 1816; "She began that novel ... in June 1816 when she was eighteen years old ... published it anonymously on
# 1 January 1818 when she was twenty").
R6 = """
Жюль Верн | верн | 0.18 | Jules Verne | verne
Стругацкие | братья стругацкие, стругацкий, аркадий стругацкий, борис стругацкий | 0.12 | Strugatsky brothers | strugatsky, strugatskys
Беляев | александр беляев | 0.08 | Belyaev | alexander belyaev
Брэдбери | рэй брэдбери | 0.08 | Bradbury | ray bradbury
Азимов | айзек азимов | 0.06 | Asimov | isaac asimov
Лем | станислав лем | 0.05 | Lem | stanisław lem, stanislaw lem
Кир Булычёв | булычев | 0.05 | Kir Bulychev | bulychev
Герберт Уэллс | уэллс | 0.04 | H. G. Wells | wells, hg wells
Толкин | джон толкин, толкиен | 0.03 | Tolkien | j r r tolkien
Ефремов | иван ефремов | 0.025 | Yefremov | ivan yefremov, efremov
Лукьяненко | сергей лукьяненко | 0.025 | Lukyanenko | sergei lukyanenko
Фрэнк Герберт | | 0.015 | Frank Herbert | herbert
Стивен Кинг | кинг | 0.015 | Stephen King | king
Артур Кларк | кларк | 0.012 | Arthur C. Clarke | clarke
Гарри Гаррисон | гаррисон | 0.012 | Harry Harrison | harrison
Роулинг | джоан роулинг | 0.01 | Rowling | j k rowling, jk rowling
Сапковский | анджей сапковский | 0.01 | Sapkowski | andrzej sapkowski
Роберт Шекли | шекли | 0.01 | Robert Sheckley | sheckley
Хайнлайн | роберт хайнлайн | 0.01 | Heinlein | robert heinlein
Джордж Мартин | мартин | 0.01 | George R. R. Martin | martin, grrm
Филип Дик | | 0.008 | Philip K. Dick | philip dick
Терри Пратчетт | пратчетт | 0.008 | Terry Pratchett | pratchett
Глуховский | дмитрий глуховский | 0.008 | Glukhovsky | dmitry glukhovsky
Алексей Толстой | | 0.006 | Aleksey Tolstoy | alexei tolstoy
Оруэлл | джордж оруэлл | 0.006 | Orwell | george orwell
Урсула Ле Гуин | ле гуин | 0.006 | Ursula K. Le Guin | le guin
Лавкрафт | говард лавкрафт | 0.006 | Lovecraft | h p lovecraft
Уильям Гибсон | гибсон | 0.004 | William Gibson | gibson
Дэн Симмонс | симмонс | 0.004 | Dan Simmons | simmons
Желязны | роджер желязны | 0.004 | Zelazny | roger zelazny
Ник Перумов | перумов | 0.004 | Nick Perumov | perumov
Хаксли | олдос хаксли | 0.003 | Huxley | aldous huxley
Замятин | евгений замятин | 0.003 | Zamyatin | yevgeny zamyatin
Саймак | клиффорд саймак | 0.003 | Simak | clifford simak
Лю Цысинь | | 0.003 | Liu Cixin | liu cixin
Нил Гейман | гейман | 0.003 | Neil Gaiman | gaiman
Воннегут | курт воннегут | 0.003 | Vonnegut | kurt vonnegut
Дуглас Адамс | адамс | 0.003 | Douglas Adams | adams
Дяченко | марина и сергей дяченко | 0.003 | Dyachenko | marina and sergey dyachenko
Головачёв | василий головачев | 0.002 | Golovachev |
Казанцев | александр казанцев | 0.002 | Kazantsev |
Генри Лайон Олди | олди | 0.002 | H. L. Oldie | oldie
Энди Вейер | вейер | 0.002 | Andy Weir | weir
Свифт | джонатан свифт | 0.002 | Swift | jonathan swift
Сьюзен Коллинз | коллинз, сьюзен коллинз | 0.002 | Suzanne Collins | collins
Орсон Скотт Кард | кард | 0.0015 | Orson Scott Card | card
Мэри Шелли | шелли | 0.0012 | Mary Shelley | shelley
Обручев | владимир обручев | 0.001 | Obruchev |
Крапивин | владислав крапивин | 0.001 | Krapivin |
Мария Семёнова | семенова | 0.001 | Maria Semyonova | semyonova
Ольга Громыко | громыко | 0.001 | Olga Gromyko | gromyko
Макс Фрай | | 0.001 | Max Frei | max fry
Брэндон Сандерсон | сандерсон | 0.001 | Brandon Sanderson | sanderson
Алексей Пехов | пехов | 0.0008 | Alexey Pehov | pehov
Пол Андерсон | | 0.0006 | Poul Anderson | paul anderson
Тед Чан | | 0.0006 | Ted Chiang | chiang
Эдгар Берроуз | берроуз | 0.0006 | Edgar Rice Burroughs | burroughs
Ларри Нивен | нивен | 0.0005 | Larry Niven | niven
Робин Хобб | хобб | 0.0005 | Robin Hobb | hobb
Гансовский | север гансовский | 0.0005 | Gansovsky |
Снегов | сергей снегов | 0.0005 | Snegov |
Сирано де Бержерак | | 0.0004 | Cyrano de Bergerac | cyrano
Хьюго Гернсбек | гернсбек | 0.0004 | Hugo Gernsback | gernsback
"""

# ---------------- d8r7 something shiny (ТО ЧТО) ----------------
# Golden: ru.wikipedia.org/wiki/Канитель (thin metal thread drawn by hand for many hours; "Отсюда впоследствии, в
# середине XIX века, и произошло выражение «тянуть канитель»"; originally made only of precious metals).
R7 = """
Золото | | 0.18 | Gold |
Мишура | дождик, елочный дождик | 0.08 | Tinsel | lametta
Ёлочная игрушка | ёлочные игрушки, елочный шар, шар, шарик | 0.06 | Christmas ornament | bauble, christmas ball
Глаза | глаз | 0.05 | Eyes | eye
Бриллиант | алмаз | 0.05 | Diamond | brilliant
Серебро | | 0.04 | Silver |
Звезда | звезды | 0.03 | Star | stars
Металл | | 0.03 | Metal |
Лысина | | 0.025 | Bald head | bald spot
Блёстки | блестки, пайетки | 0.025 | Glitter | sequins, spangles
Фольга | | 0.02 | Foil | tin foil, aluminium foil
Зеркало | | 0.02 | Mirror |
Монета | монетка | 0.015 | Coin |
Лак | лак для ногтей | 0.015 | Varnish | nail polish, lacquer
Обувь | ботинки, туфли, начищенные ботинки | 0.015 | Shoes | polished shoes, boots
Украшения | бижутерия, драгоценности | 0.012 | Jewellery | jewelry
Кольцо | | 0.012 | Ring |
Снег | | 0.012 | Snow |
Вода | | 0.01 | Water |
Лёд | лед | 0.01 | Ice |
Стекло | | 0.01 | Glass |
Нос | | 0.008 | Nose | shiny nose
Волосы | | 0.008 | Hair |
Машина | автомобиль | 0.008 | Car |
Посуда | | 0.006 | Dishes | clean dishes
Гирлянда | | 0.006 | Fairy lights | garland
Фантик | обертка, конфетный фантик | 0.006 | Sweet wrapper | wrapper, candy wrapper
Губы | блеск для губ | 0.006 | Lips | lip gloss
Солнце | | 0.006 | Sun |
Чешуя | рыба | 0.005 | Fish scales | scales, fish
Ответ | блестящий ответ | 0.004 | Answer | brilliant answer
Ум | блестящий ум | 0.004 | Mind | brilliant mind
Идея | блестящая идея | 0.004 | Idea | brilliant idea
Хром | | 0.004 | Chrome |
Шёлк | шелк | 0.004 | Silk |
Жемчуг | | 0.004 | Pearl | pearls
Лакированная кожа | кожа, лакированные туфли | 0.004 | Patent leather | leather
Паркет | пол | 0.004 | Polished floor | floor, parquet
Медаль | | 0.004 | Medal |
Карьера | блестящая карьера | 0.003 | Career | brilliant career
Жук | | 0.003 | Beetle |
Шерсть | | 0.003 | Fur | coat
Кубок | | 0.003 | Trophy | cup
Медь | | 0.003 | Copper |
Глянец | глянцевый журнал, журнал | 0.003 | Gloss | glossy magazine
Самовар | | 0.002 | Samovar |
Латунь | | 0.002 | Brass |
Пот | | 0.002 | Sweat |
Роса | | 0.002 | Dew |
Диско-шар | дискошар, зеркальный шар | 0.002 | Disco ball | mirror ball
Лезвие | | 0.002 | Blade |
Пуговица | | 0.002 | Button |
Компакт-диск | диск, cd | 0.002 | CD | compact disc
Кошачьи глаза | глаза кошки | 0.0015 | Cat's eyes |
Доспехи | броня, латы | 0.0015 | Armour | armor
Перламутр | | 0.001 | Mother of pearl | nacre
Ртуть | | 0.001 | Mercury |
Пирит | | 0.0008 | Pyrite | fool's gold
Слюда | | 0.0008 | Mica |
Канитель | | 0.0006 | Kanitel (metal thread) | gold thread, bullion thread, purl
Бабочка морфо | морфо | 0.0005 | Morpho butterfly | morpho
"""

# ---------------- common ----------------
C1 = """
Колбаса | колбаска, докторская, салями, сервелат | 0.3 | Sausage | salami, cold cuts
Сыр | | 0.25 | Cheese |
Масло | сливочное масло | 0.1 | Butter |
Ветчина | | 0.05 | Ham |
Огурец | огурцы, огурчик | 0.03 | Cucumber | pickle, gherkin
Помидор | томат, помидоры | 0.03 | Tomato |
Икра | красная икра, черная икра | 0.03 | Caviar | red caviar, roe
Шпроты | | 0.02 | Sprats |
Салат | листья салата | 0.02 | Lettuce | salad leaves
Рыба | красная рыба, лосось, семга, форель | 0.02 | Salmon | fish, red fish
Яйцо | яйца | 0.015 | Egg |
Майонез | | 0.015 | Mayonnaise | mayo
Кетчуп | | 0.01 | Ketchup |
Сало | | 0.01 | Salo | lard, pork fat
Паштет | | 0.01 | Pâté | pate
Горчица | | 0.008 | Mustard |
Бекон | | 0.008 | Bacon |
Курица | куриное филе, курятина | 0.008 | Chicken |
Тунец | | 0.006 | Tuna |
Авокадо | | 0.006 | Avocado |
Котлета | | 0.006 | Patty | cutlet, burger
Нутелла | шоколадная паста | 0.006 | Nutella | chocolate spread
Лук | | 0.005 | Onion |
Плавленый сыр | | 0.005 | Processed cheese | spreadable cheese
Варенье | джем | 0.005 | Jam |
Зелень | укроп, петрушка | 0.005 | Herbs | dill, parsley
Арахисовая паста | арахисовое масло | 0.004 | Peanut butter |
Сельдь | селедка | 0.004 | Herring |
Сосиска | сосиски | 0.004 | Frankfurter | wiener, hot dog sausage
Мёд | мед | 0.003 | Honey |
Перец | болгарский перец | 0.003 | Pepper | bell pepper
Грибы | | 0.003 | Mushrooms |
Соус | | 0.003 | Sauce |
Хамон | | 0.002 | Jamón | jamon
Креветки | | 0.002 | Prawns | shrimp
Кабачковая икра | | 0.002 | Courgette caviar | squash caviar
Хумус | | 0.002 | Hummus |
Творог | | 0.002 | Cottage cheese | quark
Банан | | 0.002 | Banana |
Шоколад | | 0.002 | Chocolate |
"""

C2 = """
Вальс | | 0.3 | Waltz |
Танго | | 0.15 | Tango |
Сальса | | 0.05 | Salsa |
Румба | | 0.04 | Rumba |
Ча-ча-ча | ча ча | 0.04 | Cha-cha-cha | cha cha
Самба | | 0.04 | Samba |
Хип-хоп | | 0.03 | Hip-hop |
Лезгинка | | 0.03 | Lezginka |
Хоровод | | 0.025 | Khorovod | round dance
Балет | | 0.02 | Ballet |
Ламбада | | 0.02 | Lambada |
Фламенко | | 0.015 | Flamenco |
Канкан | | 0.015 | Cancan | can-can
Брейк-данс | брейк, брейкинг | 0.015 | Breakdance | breaking
Твист | | 0.01 | Twist |
Полька | | 0.01 | Polka |
Барыня | | 0.01 | Barynya |
Яблочко | | 0.008 | Yablochko | sailor's dance
Гопак | | 0.008 | Hopak | gopak
Кадриль | | 0.008 | Quadrille |
Мазурка | | 0.008 | Mazurka |
Рок-н-ролл | | 0.008 | Rock and roll | rock 'n' roll
Чечётка | степ | 0.008 | Tap dance | tap
Танец живота | беллиданс | 0.008 | Belly dance |
Макарена | | 0.008 | Macarena |
Медленный танец | медляк | 0.008 | Slow dance |
Менуэт | | 0.006 | Minuet |
Летка-енка | | 0.006 | Letkajenkka | letka-enka
Фокстрот | | 0.006 | Foxtrot |
Бачата | | 0.006 | Bachata |
Сиртаки | | 0.006 | Sirtaki |
Джайв | | 0.004 | Jive |
Пасодобль | | 0.004 | Paso doble |
Кизомба | | 0.003 | Kizomba |
Тверк | | 0.003 | Twerk | twerking
Ирландский танец | джига, риверданс | 0.003 | Irish dance | jig, riverdance
Тарантелла | | 0.003 | Tarantella |
Чарльстон | | 0.003 | Charleston |
Контемпорари | современный танец | 0.003 | Contemporary dance | contemporary
Буги-вуги | | 0.003 | Boogie-woogie |
Хастл | | 0.002 | Hustle |
Хака | | 0.002 | Haka |
Вог | | 0.002 | Vogue | voguing
Линди-хоп | свинг | 0.002 | Lindy hop | swing
"""

C3 = """
Ключи | ключ | 0.3 | Keys | key
Телефон | смартфон | 0.15 | Phone | mobile, smartphone
Перчатки | варежки | 0.08 | Gloves | mittens
Деньги | мелочь, монеты, купюры | 0.07 | Money | change, coins, cash
Платок | носовой платок, салфетка, салфетки | 0.06 | Handkerchief | tissues, tissue, napkin
Кошелёк | кошелек | 0.04 | Wallet | purse
Чеки | чек | 0.04 | Receipts | receipt
Фантики | фантик, обертки | 0.03 | Sweet wrappers | wrappers
Жвачка | жевательная резинка | 0.025 | Chewing gum | gum
Наушники | | 0.025 | Earphones | headphones, earbuds
Конфета | конфеты, леденец | 0.02 | Sweet | candy, sweets
Сигареты | | 0.015 | Cigarettes |
Зажигалка | | 0.015 | Lighter |
Мусор | | 0.015 | Rubbish | trash
Проездной | транспортная карта, тройка | 0.015 | Travel card | transit card, oyster card
Банковская карта | карточка, карта | 0.01 | Bank card | debit card, credit card
Шапка | | 0.01 | Hat | beanie
Билет | билетик | 0.01 | Ticket |
Руки | рука | 0.008 | Hands | hand
Ручка | | 0.008 | Pen |
Семечки | | 0.008 | Sunflower seeds | seeds
Помада | гигиеническая помада | 0.008 | Lip balm | lipstick
Дырка | дыра | 0.008 | Hole |
Пропуск | | 0.006 | Pass | badge, id card
Записка | бумажка | 0.006 | Note | scrap of paper
Зарядка | пауэрбанк | 0.005 | Charger | power bank
Крошки | | 0.005 | Crumbs |
Пакет | | 0.005 | Plastic bag | bag
Таблетки | | 0.004 | Pills | tablets
Маска | | 0.004 | Face mask | mask
Резинка для волос | резинка | 0.004 | Hair tie |
Документы | паспорт | 0.004 | Documents | passport
Каштан | шишка, желудь | 0.003 | Conker | chestnut, acorn, pine cone
Камешек | камень | 0.003 | Pebble | stone
Очки | | 0.003 | Glasses | sunglasses
Флешка | | 0.002 | USB stick | flash drive
Батарейка | | 0.002 | Battery |
Песок | | 0.002 | Sand |
Скрепка | | 0.002 | Paper clip |
"""

C4 = """
Подарки | подарок | 0.3 | Presents | gifts, present, gift
Мандарины | мандарин | 0.1 | Tangerines | mandarins, clementines
Майонез | | 0.07 | Mayonnaise | mayo
Шампанское | | 0.07 | Champagne | sparkling wine
Горошек | зеленый горошек | 0.05 | Green peas | peas, canned peas
Ёлка | елка | 0.04 | Christmas tree | tree
Хлеб | батон | 0.03 | Bread |
Икра | | 0.025 | Caviar |
Продукты | еда | 0.025 | Groceries | food
Алкоголь | водка, вино | 0.025 | Alcohol | vodka, wine
Бенгальские огни | | 0.02 | Sparklers |
Хлопушки | хлопушка | 0.02 | Party poppers | christmas crackers, crackers
Гирлянда | | 0.015 | Fairy lights | garland, christmas lights
Петарды | фейерверк, салют | 0.015 | Fireworks | firecrackers
Ёлочные игрушки | игрушки на елку, шары | 0.015 | Baubles | christmas ornaments, decorations
Открытки | открытка | 0.012 | Cards | christmas cards, greeting cards
Подарочная упаковка | упаковка, оберточная бумага | 0.012 | Wrapping paper | gift wrap
Огурцы | соленые огурцы | 0.01 | Pickles | gherkins, cucumbers
Колбаса | | 0.01 | Sausage | salami
Сладости | конфеты | 0.01 | Sweets | candy, chocolates
Торт | | 0.01 | Cake |
Сок | газировка | 0.01 | Juice | fizzy drinks, soda
Батарейки | | 0.008 | Batteries |
Свечи | свечки | 0.008 | Candles |
Мишура | дождик | 0.008 | Tinsel |
Сыр | | 0.008 | Cheese |
Одежда | платье, наряд | 0.008 | Outfit | dress, clothes
Скотч | | 0.006 | Sticky tape | tape, sellotape
Крабовые палочки | | 0.006 | Crab sticks |
Мясо | | 0.006 | Meat |
Овощи | картошка, морковь | 0.006 | Vegetables | potatoes, carrots
Курица | утка, гусь | 0.005 | Chicken | duck, goose
Салфетки | | 0.005 | Napkins |
Лёд | лед | 0.004 | Ice |
Календарь | | 0.004 | Calendar |
Костюм Деда Мороза | | 0.003 | Father Frost costume | santa costume
Одноразовая посуда | посуда | 0.003 | Disposable plates | plates, paper plates
Билеты | | 0.003 | Tickets |
"""

C5 = """
Чуковский | корней чуковский | 0.3 | Chukovsky | korney chukovsky, kornei chukovsky
Маршак | самуил маршак | 0.1 | Marshak | samuil marshak
Носов | николай носов | 0.08 | Nosov | nikolay nosov
Барто | агния барто | 0.07 | Barto | agniya barto
Михалков | сергей михалков | 0.05 | Mikhalkov | sergey mikhalkov
Астрид Линдгрен | линдгрен | 0.05 | Astrid Lindgren | lindgren
Успенский | эдуард успенский | 0.04 | Uspensky | eduard uspensky
Андерсен | ганс христиан андерсен | 0.04 | Andersen | hans christian andersen
Драгунский | виктор драгунский | 0.03 | Dragunsky | viktor dragunsky
Роулинг | джоан роулинг | 0.03 | Rowling | j k rowling, jk rowling
Льюис Кэрролл | кэрролл, кэррол | 0.02 | Lewis Carroll | carroll
Братья Гримм | гримм | 0.02 | Brothers Grimm | grimm
Шарль Перро | перро | 0.015 | Charles Perrault | perrault
Пушкин | александр пушкин | 0.015 | Pushkin | alexander pushkin
Бианки | виталий бианки | 0.012 | Bianki | vitaly bianki
Остер | григорий остер | 0.012 | Oster | grigory oster
Гайдар | аркадий гайдар | 0.01 | Gaidar | arkady gaidar
Алексей Толстой | толстой | 0.01 | Aleksey Tolstoy | alexei tolstoy
Волков | александр волков | 0.01 | Volkov | alexander volkov
Заходер | борис заходер | 0.01 | Zakhoder | boris zakhoder
Милн | алан милн | 0.01 | Milne | a a milne
Сутеев | владимир сутеев | 0.008 | Suteev | suteyev
Родари | джанни родари | 0.008 | Rodari | gianni rodari
Мамин-Сибиряк | | 0.006 | Mamin-Sibiryak |
Кир Булычёв | булычев | 0.006 | Kir Bulychev | bulychev
Катаев | валентин катаев | 0.005 | Kataev | valentin kataev
Тове Янссон | янссон | 0.005 | Tove Jansson | jansson
Крапивин | владислав крапивин | 0.005 | Krapivin |
Ершов | петр ершов | 0.005 | Yershov | ershov
Марк Твен | твен | 0.005 | Mark Twain | twain
Киплинг | редьярд киплинг | 0.005 | Kipling | rudyard kipling
Лев Толстой | | 0.004 | Leo Tolstoy | lev tolstoy
Житков | борис житков | 0.003 | Zhitkov |
Чарушин | евгений чарушин | 0.003 | Charushin |
Пришвин | михаил пришвин | 0.003 | Prishvin |
Токмакова | ирина токмакова | 0.003 | Tokmakova |
Памела Трэверс | трэверс | 0.003 | P. L. Travers | travers
Роальд Даль | даль | 0.003 | Roald Dahl | dahl
Мошковская | эмма мошковская | 0.002 | Moshkovskaya |
Дональд Биссет | биссет | 0.002 | Donald Bisset | bisset
Отфрид Пройслер | пройслер | 0.002 | Otfried Preußler | preussler
Сельма Лагерлёф | лагерлеф | 0.002 | Selma Lagerlöf | lagerlof
Джеймс Барри | барри | 0.002 | J. M. Barrie | barrie
Коллоди | карло коллоди | 0.002 | Collodi | carlo collodi
Гофман | | 0.002 | Hoffmann | e t a hoffmann
Осеева | валентина осеева | 0.002 | Oseeva |
Олеша | юрий олеша | 0.002 | Olesha | yuri olesha
Сергей Козлов | | 0.002 | Sergey Kozlov |
Цыферов | геннадий цыферов | 0.0015 | Tsyferov |
Голявкин | виктор голявкин | 0.0015 | Golyavkin |
"""

C6 = """
Нож | | 0.35 | Knife |
Перец | перец чили, чили, красный перец | 0.15 | Pepper | chili, chilli
Иголка | игла | 0.06 | Needle |
Ножницы | | 0.05 | Scissors |
Горчица | | 0.04 | Mustard |
Хрен | | 0.03 | Horseradish |
Шутка | острота, острое словцо | 0.03 | Joke | witty remark
Ум | | 0.02 | Mind | sharp mind
Зубы | зуб, клыки | 0.02 | Teeth | tooth, fangs
Меч | шпага, сабля | 0.02 | Sword | sabre
Соус | | 0.02 | Sauce | hot sauce
Кинжал | | 0.01 | Dagger |
Карандаш | | 0.01 | Pencil | sharp pencil
Когти | коготь | 0.01 | Claws | claw
Язык | острый язык | 0.01 | Tongue | sharp tongue
Аджика | | 0.01 | Adjika |
Чеснок | | 0.01 | Garlic |
Топор | | 0.01 | Axe |
Шип | шипы | 0.008 | Thorn | thorns
Угол | острый угол | 0.008 | Acute angle | angle, corner
Лезвие | бритва | 0.008 | Blade | razor
Гвоздь | | 0.006 | Nail |
Кактус | | 0.006 | Cactus |
Зрение | | 0.006 | Eyesight | sharp eyes, vision
Боль | острая боль | 0.006 | Pain | sharp pain
Острая еда | блюдо, карри | 0.006 | Spicy food | curry, food
Васаби | | 0.006 | Wasabi |
Стрела | | 0.005 | Arrow |
Копьё | копье | 0.005 | Spear |
Пила | | 0.004 | Saw |
Вопрос | острый вопрос | 0.004 | Issue | burning issue, sharp question
Табаско | | 0.004 | Tabasco |
Лук | | 0.004 | Onion |
Осколок | стекло | 0.004 | Shard | broken glass
Слух | | 0.003 | Hearing |
Имбирь | | 0.003 | Ginger |
Нос | острый нос | 0.003 | Nose | pointed nose
Каблук | шпилька | 0.003 | Heel | stiletto
Сосулька | | 0.003 | Icicle |
Ситуация | | 0.002 | Situation |
Скала | пик | 0.002 | Rock | peak
Аппендицит | | 0.002 | Appendicitis |
"""

C7 = """
Новосибирск | | 0.1 | Novosibirsk |
Екатеринбург | свердловск | 0.09 | Yekaterinburg | ekaterinburg, sverdlovsk
Казань | | 0.09 | Kazan |
Сочи | | 0.06 | Sochi |
Нижний Новгород | горький | 0.05 | Nizhny Novgorod | gorky
Владивосток | | 0.04 | Vladivostok |
Самара | куйбышев | 0.03 | Samara | kuybyshev
Краснодар | | 0.03 | Krasnodar |
Ростов-на-Дону | ростов | 0.03 | Rostov-on-Don | rostov
Калининград | кенигсберг | 0.03 | Kaliningrad | konigsberg
Омск | | 0.02 | Omsk |
Челябинск | | 0.02 | Chelyabinsk |
Красноярск | | 0.02 | Krasnoyarsk |
Воронеж | | 0.02 | Voronezh |
Пермь | | 0.02 | Perm |
Уфа | | 0.02 | Ufa |
Волгоград | сталинград, царицын | 0.02 | Volgograd | stalingrad
Мурманск | | 0.015 | Murmansk |
Иркутск | | 0.015 | Irkutsk |
Тула | | 0.015 | Tula |
Ярославль | | 0.015 | Yaroslavl |
Саратов | | 0.01 | Saratov |
Тверь | калинин | 0.01 | Tver |
Владимир | | 0.01 | Vladimir |
Тюмень | | 0.01 | Tyumen |
Суздаль | | 0.008 | Suzdal |
Псков | | 0.008 | Pskov |
Великий Новгород | новгород | 0.008 | Veliky Novgorod | novgorod
Архангельск | | 0.008 | Arkhangelsk | archangel
Томск | | 0.008 | Tomsk |
Хабаровск | | 0.008 | Khabarovsk |
Рязань | | 0.008 | Ryazan |
Смоленск | | 0.006 | Smolensk |
Кострома | | 0.006 | Kostroma |
Иваново | | 0.006 | Ivanovo |
Калуга | | 0.006 | Kaluga |
Курск | | 0.006 | Kursk |
Белгород | | 0.005 | Belgorod |
Ульяновск | симбирск | 0.005 | Ulyanovsk | simbirsk
Барнаул | | 0.005 | Barnaul |
Якутск | | 0.005 | Yakutsk |
Магадан | | 0.004 | Magadan |
Петропавловск-Камчатский | | 0.004 | Petropavlovsk-Kamchatsky |
Норильск | | 0.004 | Norilsk |
Махачкала | | 0.004 | Makhachkala |
Грозный | | 0.004 | Grozny |
Анапа | | 0.004 | Anapa |
Петрозаводск | | 0.004 | Petrozavodsk |
Астрахань | | 0.004 | Astrakhan |
Пятигорск | | 0.003 | Pyatigorsk |
Геленджик | | 0.003 | Gelendzhik |
Киров | вятка | 0.003 | Kirov | vyatka
Сергиев Посад | загорск | 0.003 | Sergiev Posad |
Выборг | | 0.003 | Vyborg |
Южно-Сахалинск | | 0.002 | Yuzhno-Sakhalinsk |
Кисловодск | | 0.002 | Kislovodsk |
Комсомольск-на-Амуре | | 0.002 | Komsomolsk-on-Amur |
Магнитогорск | | 0.002 | Magnitogorsk |
Воркута | | 0.0015 | Vorkuta |
Анадырь | | 0.001 | Anadyr |
"""

INVENTOR_WHY = {"колумб": "мореплаватель: открыл Америку, но ничего не изобрёл",
                "дарвин": "учёный: создал теорию, но не изобретатель"}
EN_INVENTOR_WHY = {"columbus": "a navigator: he reached America but invented nothing",
                   "darwin": "a scientist: he built a theory but was not an inventor"}
FUNGUS_WHY = {"лишайник": "это союз гриба и водоросли, а не гриб", "мох": "это растение", "водоросль": "это не гриб"}
EN_FUNGUS_WHY = {"lichen": "a partnership of a fungus and an alga, not a fungus", "moss": "a plant",
                 "algae": "not a fungus", "seaweed": "not a fungus"}
GERMAN_WHY = {"вокзал": "из английского: от лондонского Воксхолла (Vauxhall)",
              "зонт": "из голландского zondek", "зонтик": "из голландского zondek",
              "матрос": "из голландского matroos", "яхта": "из голландского jacht",
              "гамбургер": "из английского, хоть и от города Гамбург"}
EN_GERMAN_WHY = {"station": "Russian вокзал comes from English (Vauxhall in London)",
                 "umbrella": "Russian зонтик comes from Dutch zondek", "sailor": "Russian матрос comes from Dutch matroos",
                 "yacht": "Russian яхта comes from Dutch jacht",
                 "hamburger": "the Russian word comes from English, though it is named after Hamburg"}
APPLIANCES = ["холодильник", "плита", "духовка", "микроволновка", "посудомойка", "посудомоечная машина",
              "мультиварка", "блендер", "миксер", "тостер", "кофемашина"]
EN_APPLIANCES = ["fridge", "refrigerator", "stove", "cooker", "oven", "microwave", "dishwasher", "multicooker",
                 "blender", "mixer", "toaster", "coffee machine"]
DESERT_WHY = {"степь": "степь не пустыня", "саванна": "саванна не пустыня", "оазис": "это место с водой посреди пустыни",
              "тундра": "тундра не пустыня"}
EN_DESERT_WHY = {"steppe": "a steppe is not a desert", "savanna": "a savanna is not a desert",
                 "savannah": "a savanna is not a desert", "oasis": "a place with water inside a desert",
                 "tundra": "tundra is not a desert"}
SF_WHY = {"лукас": "режиссёр, а не писатель", "джордж лукас": "режиссёр, а не писатель",
          "кэмерон": "режиссёр, а не писатель", "джеймс кэмерон": "режиссёр, а не писатель",
          "хокинг": "учёный, а не писатель-фантаст", "стивен хокинг": "учёный, а не писатель-фантаст"}
EN_SF_WHY = {"lucas": "a film director, not a writer", "george lucas": "a film director, not a writer",
             "cameron": "a film director, not a writer", "james cameron": "a film director, not a writer",
             "hawking": "a scientist, not a science fiction writer",
             "stephen hawking": "a scientist, not a science fiction writer"}
CITY_WHY = {"москва": "исключена условием", "санкт петербург": "исключён условием", "петербург": "исключён условием",
            "питер": "исключён условием", "ленинград": "это Санкт-Петербург, он исключён условием",
            "киев": "это столица Украины", "минск": "это столица Беларуси"}
CITY_WHY.update({c: "по международному праву это территория Украины" for c in ['севастополь', 'симферополь', 'ялта', 'керчь', 'евпатория', 'феодосия', 'алушта', 'джанкой', 'бахчисарай', 'судак', 'саки', 'армянск', 'красноперекопск', 'донецк', 'луганск', 'мариуполь', 'мелитополь', 'бердянск', 'горловка', 'макеевка', 'енакиево', 'алчевск', 'краснодон', 'северодонецк', 'лисичанск', 'херсон', 'новая каховка', 'каховка', 'энергодар']})
EN_CITY_WHY = {"moscow": "excluded by the prompt", "saint petersburg": "excluded by the prompt",
               "st petersburg": "excluded by the prompt", "petersburg": "excluded by the prompt",
               "leningrad": "this is Saint Petersburg, excluded by the prompt",
               "kyiv": "the capital of Ukraine", "kiev": "the capital of Ukraine", "minsk": "the capital of Belarus"}
EN_CITY_WHY.update({c: "under international law it is Ukrainian territory" for c in ['sevastopol', 'simferopol', 'yalta', 'kerch', 'yevpatoria', 'feodosia', 'alushta', 'dzhankoi', 'bakhchysarai', 'sudak', 'saky', 'armiansk', 'krasnoperekopsk', 'donetsk', 'luhansk', 'lugansk', 'mariupol', 'melitopol', 'berdiansk', 'berdyansk', 'horlivka', 'makiivka', 'yenakiieve', 'alchevsk', 'krasnodon', 'sievierodonetsk', 'lysychansk', 'kherson', 'nova kakhovka', 'kakhovka', 'enerhodar']})

rare = [
    prompt("d8r1", "Назовите изобретателя или изобретательницу", "Любой страны и эпохи",
           ["изобретатель", "изобретательница"], R1, 0.0005,
           list(INVENTOR_WHY),
           {"c": "Хеди Ламарр", "why": "голливудская актриса; вместе с композитором Джорджем Антейлом придумала систему скачкообразной перестройки частоты, на родственных принципах работают Wi-Fi, Bluetooth и GPS"},
           hint="Засчитывать людей, известных изобретением устройства, технологии или способа, включая конструкторов (Калашников, Королёв), учёных, у которых есть изобретения (Ньютон: телескоп-рефлектор, Эйнштейн: холодильник), и предпринимателей с патентами (Джобс, Маск). Мореплавателей и учёных без изобретений (Колумб, Дарвин) не засчитывать.",
           why=INVENTOR_WHY,
           en={"text": "Name an inventor", "note": "Any country, any era",
               "hint": "Count people known for inventing a device, technology or method, including engineers and designers (Kalashnikov, Korolev), scientists with inventions (Newton: the reflecting telescope, Einstein: a refrigerator) and entrepreneurs with patents (Jobs, Musk). Navigators and scientists without inventions (Columbus, Darwin) do not count.",
               "strip": "inventor, the", "reject": ", ".join(EN_INVENTOR_WHY), "why": EN_INVENTOR_WHY,
               "golden": "a Hollywood actress; with the composer George Antheil she devised frequency hopping, and Wi-Fi, Bluetooth and GPS use related principles"}),
    prompt("d8r2", "Назовите гриб", "Съедобный, ядовитый или любой другой", ["гриб", "грибы"], R2, 0.0005,
           list(FUNGUS_WHY),
           {"c": "Кордицепс", "why": "его вид «гриб-зомби» заставляет заражённого муравья вцепиться челюстями в лист и умереть, повиснув на нём; открыл этот гриб Альфред Рассел Уоллес в 1859 году"},
           hint="Засчитывать любые грибы: съедобные и ядовитые шляпочные, трутовики, плесень, дрожжи, паразитические грибы (кордицепс, спорынья), чайный гриб. Лишайники, мхи и водоросли не засчитывать.",
           why=FUNGUS_WHY,
           en={"text": "Name a mushroom or fungus", "note": "Edible, poisonous or any other",
               "hint": "Count any fungus: edible and poisonous mushrooms, bracket fungi, mould, yeast, parasitic fungi (cordyceps, ergot), kombucha. Lichens, mosses and algae do not count.",
               "strip": "mushroom, mushrooms, fungus, the", "reject": ", ".join(EN_FUNGUS_WHY), "why": EN_FUNGUS_WHY,
               "golden": "one of its species, the \"zombie-ant fungus\", makes an infected ant clamp its jaws onto a leaf and die hanging from it; Alfred Russel Wallace discovered it in 1859"}),
    prompt("d8r3", "Назовите слово, которое пришло в русский язык из немецкого", "", ["слово"], R3, 0.0005,
           list(GERMAN_WHY),
           {"c": "Галстук", "why": "от немецкого Halstuch, «шейный платок»: так в XVIII веке называли платок с длинными концами"},
           hint="Засчитывать слова, которые по этимологическим словарям (Фасмер, Черных) пришли в русский из немецкого напрямую или через польский, включая слова, которые немцы сами взяли из латыни или итальянского (штамп, торт). Слова из голландского (зонтик, матрос, яхта) и английского (вокзал) не засчитывать. Игрок может назвать русское слово или его немецкий источник.",
           why=GERMAN_WHY,
           en={"text": "Name a Russian word borrowed from German",
               "hint": "Count Russian words that etymological dictionaries (Vasmer, Chernykh) trace to German, directly or through Polish (бутерброд, рюкзак, шлагбаум). The player may give the Russian word, its English meaning or the German source. Words from Dutch (umbrella, sailor, yacht) or English (station) do not count.",
               "strip": "word, the", "reject": ", ".join(EN_GERMAN_WHY), "why": EN_GERMAN_WHY,
               "golden": "from German Halstuch, \"neck cloth\": in the 18th century the name went to a neck cloth with long ends"}),
    prompt("d8r4", "Назовите кухонную утварь или посуду", "Не технику", ["посуда", "утварь"], R4, 0.0005,
           APPLIANCES,
           {"c": "Френч-пресс", "why": "пресс с пружиной, которая прижимает фильтр к стенкам, придумали миланские дизайнеры Джулио Монета и Аттилио Калимани и запатентовали в США в 1929 году"},
           hint="Засчитывать посуду (тарелки, чашки, кастрюли) и ручную кухонную утварь (половник, тёрка, скалка, турка, мясорубка). Чайник засчитывать любой. Крупную и электрическую технику (плита, холодильник, микроволновка, блендер, мультиварка) не засчитывать.",
           why={a: "это бытовая техника" for a in APPLIANCES},
           en={"text": "Name a kitchen utensil or a piece of tableware", "note": "Not an appliance",
               "hint": "Count tableware and cookware (plates, cups, saucepans) and hand-held kitchen tools (ladle, grater, rolling pin, cezve, meat grinder). Any kettle counts. Large and electric appliances (stove, fridge, microwave, blender, multicooker) do not count.",
               "strip": "the, a", "reject": ", ".join(EN_APPLIANCES), "why": {a: "it is an appliance" for a in EN_APPLIANCES},
               "golden": "the press with a spring that seals the filter was created by the Milanese designers Giulio Moneta and Attilio Calimani and patented in the US in 1929"}),
    prompt("d8r5", "Назовите пустыню", "Любого континента", ["пустыня"], R5, 0.0005,
           list(DESERT_WHY),
           {"c": "Деште-Лут", "why": "пустыня в Иране, где спутник NASA в 2005 году намерил 70,7 °C на поверхности песка: самая высокая известная температура поверхности суши на Земле"},
           hint="Засчитывать пустыни и полупустыни любого континента, включая холодные (Антарктида, арктическая пустыня), Долину Смерти и местные песчаные массивы (Чарские пески, бархан Сарыкум). Степь, саванну, тундру и оазис не засчитывать.",
           why=DESERT_WHY,
           en={"text": "Name a desert", "note": "Any continent",
               "hint": "Count deserts and semi-deserts on any continent, including cold ones (Antarctica, the Arctic desert), Death Valley and local sand massifs (Chara Sands, Sarykum dune). Steppe, savanna, tundra and oasis do not count.",
               "strip": "desert, the", "reject": ", ".join(EN_DESERT_WHY), "why": EN_DESERT_WHY,
               "golden": "a desert in Iran where a NASA satellite measured 70.7 °C on the sand surface in 2005: the highest known land surface temperature on Earth"}),
    prompt("d8r6", "Назовите писателя-фантаста или писательницу-фантастку", "Научная фантастика, фэнтези, антиутопия",
           ["писатель", "писательница", "фантаст", "фантастка"], R6, 0.0005,
           list(SF_WHY),
           {"c": "Мэри Шелли", "why": "начала писать «Франкенштейна» в 18 лет, когда лорд Байрон предложил друзьям сочинить по страшной истории; роман вышел, когда ей было 20"},
           hint="Засчитывать авторов научной фантастики, фэнтези, антиутопий и фантастических ужасов, а также писателей с заметными фантастическими книгами (Алексей Толстой: «Аэлита», Оруэлл: «1984», Свифт: «Путешествия Гулливера»). Режиссёров фантастических фильмов (Лукас, Кэмерон) и учёных (Хокинг) не засчитывать.",
           why=SF_WHY,
           en={"text": "Name a science fiction or fantasy writer", "note": "Science fiction, fantasy, dystopia",
               "hint": "Count authors of science fiction, fantasy, dystopias and supernatural horror, and writers with notable speculative books (Aleksey Tolstoy: Aelita, Orwell: Nineteen Eighty-Four, Swift: Gulliver's Travels). Directors of science fiction films (Lucas, Cameron) and scientists (Hawking) do not count.",
               "strip": "writer, author, the", "reject": ", ".join(EN_SF_WHY), "why": EN_SF_WHY,
               "golden": "she began Frankenstein at 18, when Lord Byron suggested that his friends each write a ghost story; the novel came out when she was 20"}),
    prompt("d8r7", "Назовите то, что бывает блестящим", "", ["блестящий", "блестящая", "блестящее", "блестящие"], R7, 0.0005,
           [],
           {"c": "Канитель", "why": "тончайшую металлическую нить для вышивки тянули вручную часами; отсюда выражение «тянуть канитель»"},
           hint="Засчитывать всё, что бывает блестящим в прямом или переносном смысле (блестящий ум, блестящая карьера).",
           en={"text": "Name something that can be shiny or brilliant",
               "hint": "Count anything that can be shiny, literally or figuratively (a brilliant mind, a brilliant career).",
               "strip": "shiny, brilliant, the, a",
               "golden": "Russian kanitel is a very thin metal thread for embroidery that was drawn out by hand for hours; hence the Russian idiom \"to drag out the kanitel\" for dragging things out"}),
]

common = [
    prompt("d8c1", "Назовите то, что кладут в бутерброд", "", [], C1, 0.002, ["хлеб", "батон"],
           hint="Засчитывать всё, что кладут на хлеб или между ломтиками. Сам хлеб не засчитывать.",
           why={"хлеб": "это основа бутерброда", "батон": "это основа бутерброда"},
           en={"text": "Name something people put in a sandwich",
               "hint": "Count anything put on bread or between slices. The bread itself does not count.",
               "reject": "bread", "why": {"bread": "it is the base of the sandwich"}}),
    prompt("d8c2", "Назовите танец", "", ["танец"], C2, 0.002, [],
           en={"text": "Name a dance", "strip": "dance, the"}),
    prompt("d8c3", "Назовите то, что лежит в карманах куртки", "", [], C3, 0.002, [],
           en={"text": "Name something you find in coat pockets"}),
    prompt("d8c4", "Назовите то, что покупают перед Новым годом в последний момент", "", [], C4, 0.002, [],
           en={"text": "Name something people buy at the last minute before New Year"}),
    prompt("d8c5", "Назовите детского писателя или писательницу", "", ["писатель", "писательница"], C5, 0.002, [],
           hint="Засчитывать писателей и поэтов, которые писали для детей или чьи книги стали детским чтением (Андерсен, Пушкин со сказками, Марк Твен).",
           en={"text": "Name a children's writer", "strip": "writer, author, the",
               "hint": "Count writers and poets who wrote for children or whose books became children's reading (Andersen, Pushkin's fairy tales, Mark Twain)."}),
    prompt("d8c6", "Назовите то, что бывает острым", "", ["острый", "острая", "острое", "острые"], C6, 0.002, [],
           hint="Засчитывать острое в прямом и переносном смысле: режущее и колющее, жгучую еду, острый ум, язык, зрение, угол, боль.",
           en={"text": "Name something that can be sharp or spicy", "strip": "sharp, spicy, hot, the",
               "hint": "Count sharp or spicy things, literally or figuratively: cutting and pointed objects, spicy food, a sharp mind, tongue or eyesight, an acute angle, sharp pain."}),
    prompt("d8c7", "Назовите город России, кроме Москвы и Санкт-Петербурга", "", ["город"], C7, 0.002, list(CITY_WHY),
           hint="Засчитывать любые города России, кроме Москвы и Санкт-Петербурга, в том числе под старыми названиями (Свердловск, Горький). Не засчитывать города Крыма и оккупированных областей Украины: по международному праву это территория Украины.",
           why=CITY_WHY,
           en={"text": "Name a Russian city other than Moscow and Saint Petersburg", "strip": "city, the",
               "hint": "Count any Russian city except Moscow and Saint Petersburg, including old names (Sverdlovsk, Gorky). Do not count cities in Crimea or the occupied regions of Ukraine: under international law they are Ukrainian territory.",
               "reject": ", ".join(EN_CITY_WHY), "why": EN_CITY_WHY}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 8, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day8.json (written by scripts/gen_day8.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
