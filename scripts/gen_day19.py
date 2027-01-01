"""Generate content/days/day19.json and content/en/day19_en.txt (game day 19, 2027-01-08, last day of the New Year holidays).

Usage (from the project folder):
    python scripts/gen_day19.py content/days/day19.json content/en/day19_en.txt
    python scripts/add_en.py content/days/day19.json content/en/day19_en.txt
    python scripts/verify_day.py content/days/day19.json

Prompts: given by the coordinator session (ids, texts, notes); answer lists and goldens designed here.
Answer line: Ru | ru aliases | share | En | en aliases. Shares are eyeball estimates (unverified).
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



# ---------------- d19r1 Spanish official language (МИР) ----------------
# Golden: en.wikipedia.org/wiki/Equatorial_Guinea, lead (read 2027-01-01): "the only sovereign country in Africa where
# Spanish is an official language".
R1 = """
Испания | | 0.22 | Spain |
Мексика | | 0.17 | Mexico |
Аргентина | | 0.12 | Argentina |
Колумбия | | 0.06 | Colombia |
Чили | | 0.05 | Chile |
Куба | | 0.05 | Cuba |
Перу | | 0.04 | Peru |
Венесуэла | | 0.035 | Venezuela |
Уругвай | | 0.025 | Uruguay |
Боливия | | 0.025 | Bolivia |
Эквадор | | 0.02 | Ecuador |
Парагвай | | 0.015 | Paraguay |
Коста-Рика | коста рика | 0.015 | Costa Rica |
Панама | | 0.012 | Panama |
Доминиканская Республика | доминикана, доминиканская | 0.012 | Dominican Republic | dominica republic
Гватемала | | 0.01 | Guatemala |
Гондурас | | 0.008 | Honduras |
Никарагуа | | 0.006 | Nicaragua |
Сальвадор | эль сальвадор, эль-сальвадор | 0.006 | El Salvador | salvador
Экваториальная Гвинея | | 0.002 | Equatorial Guinea |
"""

# ---------------- d19r2 Russian word with two identical vowels in a row (СЛОВО) ----------------
# Golden: ru.wiktionary.org/wiki/длинношеее (read 2027-01-01): entry exists, adjective «имеющий длинную шею»;
# three identical letters «еее» in a row in the spelling.
R2 = """
Зоопарк | зоо парк | 0.17 | Zoopark (zoo) | zoo
Сообщение | | 0.1 | Soobshcheniye (message) | message
Красивее | красивее всех | 0.06 | Krasivee (prettier) | prettier
Кооператив | | 0.05 | Kooperativ (cooperative) | cooperative
Зоология | зоолог | 0.04 | Zoologiya (zoology) | zoology, zoologist
Сооружение | | 0.04 | Sooruzheniye (structure) | structure, construction
Поощрение | поощрять | 0.035 | Pooshchreniye (encouragement) | encouragement, reward
Соответствие | соответствовать | 0.03 | Sootvetstviye (correspondence) | correspondence
Соотечественник | | 0.03 | Sootechestvennik (compatriot) | compatriot, fellow countryman
Линии | линия | 0.03 | Linii (lines) | lines
Армии | армия | 0.025 | Armii (armies) | armies
Станции | станция | 0.02 | Stantsii (stations) | stations
Исаак | | 0.02 | Isaak (Isaac) | isaac
Иисус | | 0.02 | Iisus (Jesus) | jesus
Истории | история | 0.02 | Istorii (histories) | histories, stories
Новее | | 0.015 | Novee (newer) | newer
Сильнее | | 0.015 | Silnee (stronger) | stronger
Быстрее | | 0.015 | Bystree (faster) | faster
Координаты | координата | 0.015 | Koordinaty (coordinates) | coordinates
Соотношение | | 0.012 | Sootnosheniye (ratio) | ratio
Соорганизатор | | 0.01 | Soorganizator (co-organizer) | co-organizer
Соотнести | | 0.008 | Sootnesti (to correlate) | correlate
Синее | | 0.008 | Sinee (blue, neuter) | blue
Последнее | | 0.008 | Posledneye (the last one) | the last
Аахен | | 0.008 | Aachen |
Гаага | | 0.008 | The Hague | hague
Маастрихт | | 0.006 | Maastricht |
Саамы | саам | 0.006 | Saami (Sami people) | sami, saami
Баал | | 0.005 | Baal |
Аарон | | 0.005 | Aaron |
Поощрительный | | 0.005 | Pooshchritelnyy (encouraging) | encouraging
Сообща | | 0.005 | Soobshcha (together) | together, jointly
Микроорганизм | микроорганизмы | 0.005 | Mikroorganizm (microorganism) | microorganism
Неестественный | неестественно | 0.005 | Neyestestvennyy (unnatural) | unnatural
Неевклидов | неевклидова | 0.003 | Neyevklidov (non-Euclidean) | non-euclidean
Зоомагазин | | 0.004 | Zoomagazin (pet shop) | pet shop
Зоосад | | 0.004 | Zoosad (zoo) |
Дуумвират | | 0.004 | Duumvirat (duumvirate) | duumvirate
Заарканить | | 0.003 | Zaarkanit (to lasso) | lasso
Саакашвили | | 0.003 | Saakashvili |
Сааремаа | | 0.003 | Saaremaa |
Зоопсихология | | 0.003 | Zoopsikhologiya (zoopsychology) | zoopsychology
Биоорганический | | 0.002 | Bioorganicheskiy (bioorganic) | bioorganic
Шииты | шиит, шиитский | 0.003 | Shiity (Shiites) | shiite, shia
Соучастник | | 0.003 | Souchastnik (accomplice) | accomplice
Сосуществование | сосуществовать | 0.003 | Sosuschestvovaniye (coexistence) | coexistence
Сооснователь | | 0.003 | Soosnovatel (co-founder) | co-founder
Пооттаивать | | 0.001 | Poottaivat (to thaw one after another) |
Длинношеее | | 0.001 | Dlinnosheye (long-necked) | long-necked
Сооружать | сооружаю | 0.002 | Sooruzhat (to build) |
Сообразительный | сообразительность, сообразить | 0.004 | Soobrazitelnyy (quick-witted) | quick-witted
"""

# ---------------- d19r3 Game of Thrones character (КУЛЬТУРА) ----------------
# Golden: en.wikipedia.org/wiki/Bella_Ramsey § Career, 2016-2022: Early work (read 2027-01-01): Ramsey "made their
# professional debut at age 11 as young noblewoman Lyanna Mormont"; Weiss: the part "was originally intended to appear
# in only one scene".
R3 = """
Тирион Ланнистер | тирион, карлик, бес | 0.18 | Tyrion Lannister | tyrion, the imp
Джон Сноу | джон снег, сноу, бастард | 0.14 | Jon Snow | snow
Дейенерис Таргариен | дейнерис, дейенерис, дени, дени таргариен, матерь драконов, кхалиси | 0.11 | Daenerys Targaryen | daenerys, dany, khaleesi, mother of dragons
Арья Старк | арья | 0.056 | Arya Stark | arya
Серсея Ланнистер | серсея | 0.049 | Cersei Lannister | cersei
Санса Старк | санса | 0.028 | Sansa Stark | sansa
Джейме Ланнистер | джейме, джейм | 0.028 | Jaime Lannister | jaime, kingslayer
Нед Старк | эддард старк, эддард, нед | 0.0245 | Ned Stark | eddard stark, eddard
Джоффри Баратеон | джоффри | 0.021 | Joffrey Baratheon | joffrey
Бран Старк | бран | 0.0175 | Bran Stark | bran
Тайвин Ланнистер | тайвин | 0.014 | Tywin Lannister | tywin
Ходор | | 0.014 | Hodor |
Теон Грейджой | теон, вонючка | 0.014 | Theon Greyjoy | theon, reek
Сандор Клиган | пёс, пес, сандор | 0.0126 | Sandor Clegane | the hound, hound
Бриенна Тарт | бриенна | 0.0105 | Brienne of Tarth | brienne
Петир Бейлиш | мизинец, бейлиш, петир | 0.0105 | Petyr Baelish | littlefinger, baelish
Тормунд | тормунд великанья смерть | 0.0084 | Tormund Giantsbane | tormund
Бронн | | 0.007 | Bronn |
Русе Болтон | русе | 0.008 | Roose Bolton |
Рамси Болтон | рамси | 0.007 | Ramsay Bolton | ramsay
Станнис Баратеон | станнис | 0.0056 | Stannis Baratheon | stannis
Роберт Баратеон | роберт | 0.0084 | Robert Baratheon | robert
Давос Сиворт | давос | 0.0056 | Davos Seaworth | davos
Мелисандра | красная жрица | 0.008 | Melisandre |
Варис | паук | 0.01 | Varys |
Игритт | ютта | 0.01 | Ygritte |
Сэмвелл Тарли | сэм, сэмвелл, сэм тарли | 0.007 | Samwell Tarly | sam, samwell
Джорах Мормонт | джорах | 0.007 | Jorah Mormont | jorah
Безупречный | серый червь | 0.005 | Grey Worm |
Визерис Таргариен | визерис | 0.0035 | Viserys Targaryen | viserys
Оберин Мартелл | красный змей, оберин | 0.0042 | Oberyn Martell | oberyn, red viper
Ренли Баратеон | ренли | 0.0028 | Renly Baratheon | renly
Робб Старк | робб | 0.0084 | Robb Stark | robb
Кэтелин Старк | кейтилин, кейтилин старк, кейт | 0.007 | Catelyn Stark | catelyn, cat
Маргери Тирелл | маргери | 0.0056 | Margaery Tyrell | margaery
Оленна Тирелл | королева шипов, оленна | 0.0042 | Olenna Tyrell | olenna, queen of thorns
Мирцелла Баратеон | мирцелла | 0.0021 | Myrcella Baratheon | myrcella
Томмен Баратеон | томмен | 0.0021 | Tommen Baratheon | tommen
Пицель | великий мейстер пицель | 0.003 | Pycelle |
Шае | шая | 0.004 | Shae |
Оша | | 0.0021 | Osha |
Джендри | | 0.0028 | Gendry |
Лианна Мормонт | лианна, лиана мормонт | 0.0014 | Lyanna Mormont | lyanna
Тысячеликий | безликий человек, джакен хагар | 0.0014 | Jaqen H'ghar | jaqen
Сирио Форель | сирио | 0.0014 | Syrio Forel | syrio
Кхал Дрого | дрого | 0.014 | Khal Drogo | drogo
Уолдер Фрей | фрей | 0.0021 | Walder Frey | frey
Эйемон Таргариен | мейстер эймон, эйемон | 0.00105 | Maester Aemon | aemon
Высокий Воробей | верховный септон | 0.0015 | High Sparrow |
Ночной Король | король ночи | 0.0084 | The Night King | night king
Призрак | лютоволк джона | 0.0042 | Ghost | jon's direwolf
Нимерия | | 0.0014 | Nymeria |
Дрогон | | 0.0056 | Drogon |
Рейегаль | | 0.00105 | Rhaegal |
Визерион | | 0.00105 | Viserion |
Эллария Сэнд | эллария | 0.00105 | Ellaria Sand | ellaria
Джон Аррен | | 0.00084 | Jon Arryn |
Лиза Аррен | лиза | 0.00084 | Lysa Arryn | lysa
Мансе Райдер | манс | 0.00105 | Mance Rayder | mance
Эдмар Талли | | 0.00035 | Edmure Tully | edmure
Бринден Талли | чёрная рыба, черная рыба | 0.00056 | Brynden Tully | blackfish
Лансель Ланнистер | лансель | 0.00056 | Lancel Lannister | lancel
Подрик Пейн | подрик | 0.0007 | Podrick Payne | podrick
Мейстер Лювин | лювин | 0.00056 | Maester Luwin | luwin
Илин Пейн | | 0.00035 | Ilyn Payne |
Григор Клиган | гора, грегор клиган, григор | 0.007 | Gregor Clegane | the mountain, mountain
Бенджен Старк | бенджен | 0.00056 | Benjen Stark | benjen
Рикон Старк | рикон | 0.00105 | Rickon Stark | rickon
Вэл | | 0.00035 | Val |
Эддисон Толлетт | толлетт | 0.00035 | Eddison Tollett | edd
Охотник Беррик | беррик дондаррион | 0.00035 | Beric Dondarrion | beric
Торос из Мира | торос | 0.00028 | Thoros of Myr | thoros
"""

# ---------------- d19r4 dish or dessert named after a person (ЕДА) ----------------
# Golden: en.wikipedia.org/wiki/Peach_Melba, lead (read 2027-01-01): "invented in 1892 or 1893 by the French chef
# Auguste Escoffier ... to honour the Australian soprano Nellie Melba".
R4 = """
Салат «Цезарь» | цезарь, цезарь салат | 0.2 | Caesar salad | caesar
Бефстроганов | бефстроганов, бёф строганов, бефстроганов говядина | 0.17 | Beef Stroganoff | stroganoff, beef stroganov
Оливье | салат оливье, оливье салат | 0.09 | Olivier salad | russian salad
Наполеон | торт наполеон | 0.09 | Napoleon cake | millefeuille, napoleon
Павлова | торт павлова, десерт павлова, пирожное павлова | 0.06 | Pavlova |
Пицца «Маргарита» | маргарита, пицца маргарита | 0.05 | Pizza Margherita | margherita
Шарлотка | шарлотка с яблоками, яблочная шарлотка, шарлотта | 0.05 | Charlotte | apple charlotte
Пожарские котлеты | котлеты пожарские, пожарская котлета | 0.035 | Pozharsky cutlets | pozharsky cutlet
Бенедикт | яйца бенедикт, яйцо бенедикт | 0.03 | Eggs Benedict | benedict
Бешамель | соус бешамель | 0.02 | Béchamel | bechamel
Захер | торт захер, захер торт | 0.018 | Sachertorte | sacher torte, sacher
Паста Альфредо | альфредо, феттуччине альфредо, фетучини альфредо | 0.015 | Fettuccine Alfredo | alfredo
Гурьевская каша | каша гурьевская, гурьевская | 0.012 | Guryev porridge |
Сэндвич | сендвич | 0.012 | Sandwich |
Эстерхази | торт эстерхази | 0.006 | Esterházy torte | esterhazy
Карпаччо | | 0.01 | Carpaccio |
Картофель «Дюшес» | дюшес, картофель дюшес | 0.004 | Duchess potatoes | pommes duchesse
Тарт Татен | татен, пирог татен | 0.005 | Tarte Tatin | tatin
Блинчики Сюзетт | креп сюзетт, сюзетт | 0.004 | Crêpes Suzette | crepe suzette, suzette
Говядина Веллингтон | веллингтон, бифштекс веллингтон, бёф веллингтон | 0.006 | Beef Wellington | wellington
Салат «Уолдорф» | уолдорф, вальдорфский салат, вальдорф | 0.004 | Waldorf salad | waldorf
Яйца Сардо | сардо | 0.0008 | Eggs Sardou | sardou
Тосты Мельба | мельба тост | 0.002 | Melba toast |
Персик Мельба | десерт мельба, мельба, персики мельба | 0.002 | Peach Melba | melba, pêche melba
Бисквит Виктория | торт виктория, викторианский бисквит | 0.0012 | Victoria sponge | victoria sandwich
Картофель Анна | картофель «анна» | 0.0008 | Pommes Anna | anna potatoes
Бутерброд Рубен | рубен | 0.0008 | Reuben sandwich | reuben
Сэндвич «Монте-Кристо» | монте кристо | 0.0006 | Monte Cristo sandwich | monte cristo
Пирожное «Шарлотка Русс» | шарлотт рюс, шарлотка рюс | 0.0008 | Charlotte russe |
"""

R4B = """
Бананы Фостер | бананас фостер, банан фостер | 0.004 | Bananas Foster | banana foster
Клубника Романов | клубника романофф, клубника по-романовски | 0.0015 | Strawberries Romanoff | strawberries romanov
Торт «Добош» | добош, торт добош | 0.003 | Dobos torte | dobos
Сен-Оноре | торт сен-оноре, сен оноре | 0.0025 | Saint-Honoré cake | st honore, gateau saint honore
Бифштекс Салисбери | салисбери, стейк салисбери | 0.002 | Salisbury steak | salisbury
Стейк «Диана» | диана, стейк диана | 0.0012 | Steak Diane | diane
Суп «Дюбарри» | крем дюбарри, дюбарри | 0.0008 | Potage Dubarry | du barry, dubarry
Соус Морне | морне | 0.0008 | Mornay sauce | mornay
Картофель Пармантье | пармантье, суп пармантье | 0.0015 | Parmentier potatoes | parmentier
Турнедо Россини | говядина россини, россини, стейк россини | 0.003 | Tournedos Rossini | rossini
Шатобриан | стейк шатобриан, шатобриан стейк | 0.004 | Chateaubriand |
Сэндвич «Дагвуд» | дагвуд | 0.0005 | Dagwood sandwich | dagwood
Котлета «Марешаль» | марешаль | 0.0005 | Côtelette Maréchal |
"""
R4 = R4 + R4B
# ---------------- d19r5 something made of rubber (ТО ЧТО) ----------------
# Golden: en.wikipedia.org/wiki/Space_Shuttle_Challenger_disaster § Launch and failure > Liftoff and initial ascent
# (read 2027-01-01): "The cold temperature in the joint had prevented the O-rings from creating a seal."
R5 = """
Сапоги | резиновые сапоги, сапожки, резиновые | 0.2 | Rubber boots | wellies, boots, wellington boots, gumboots
Мяч | мячик, резиновый мяч, мячики | 0.09 | Ball | rubber ball, bouncy ball
Шарик | воздушный шарик, шарики, воздушные шарики | 0.07 | Balloon | balloons
Перчатки | резиновые перчатки, перчатка | 0.07 | Rubber gloves | gloves, glove
Лодка | надувная лодка, резиновая лодка | 0.06 | Rubber boat | inflatable boat, dinghy, raft
Утка | уточка, резиновая уточка, утка для ванной, резиновая утка | 0.06 | Rubber duck | duck, rubber ducky
Ластик | резинка, стирательная резинка | 0.05 | Eraser | rubber, erasers
Шина | покрышка, колесо, шины, покрышки, автошина | 0.05 | Tire | tyre, tires, tyres
Грелка | | 0.025 | Hot-water bottle | hot water bottle
Шланг | резиновый шланг | 0.02 | Hose | rubber hose, garden hose
Жгут | резиновый жгут | 0.015 | Tourniquet | rubber band tourniquet
Соска | пустышка | 0.012 | Pacifier | dummy, soother
Резинка для волос | резиночка | 0.012 | Hair tie | hair band, elastic band
Галоши | | 0.01 | Galoshes | overshoes
Подошва | | 0.01 | Sole | rubber sole
Коврик | резиновый коврик | 0.01 | Rubber mat | mat
Тапочки | резиновые тапочки, шлёпанцы, шлепанцы, сланцы | 0.01 | Flip-flops | slippers, jelly shoes, sandals
Игрушка | резиновая игрушка | 0.01 | Toy | rubber toy
Круг | надувной круг, спасательный круг | 0.01 | Swim ring | rubber ring, lifebuoy
Матрас | надувной матрас | 0.008 | Air mattress | inflatable mattress
Дубинка | резиновая дубинка | 0.008 | Baton | rubber baton, truncheon
Пуля | резиновые пули, резиновая пуля | 0.006 | Rubber bullet | rubber bullets
Презерватив | гондон, кондом | 0.008 | Condom |
Прокладка | сантехническая прокладка | 0.006 | Washer | gasket, seal
Шапочка для плавания | шапочка для бассейна, шапочка | 0.006 | Swimming cap | swim cap, bathing cap
Костюм | гидрокостюм, неопреновый костюм | 0.005 | Wetsuit | diving suit
Уплотнитель | уплотнитель двери, уплотнительная лента | 0.005 | Weatherstrip | door seal, sealant strip
Пробка | резиновая пробка | 0.005 | Stopper | rubber stopper, bung
Бинт | эластичный бинт | 0.003 | Elastic bandage | bandage
Противогаз | | 0.004 | Gas mask |
Эспандер | резиновый эспандер, эспандер ленточный | 0.004 | Resistance band | expander, exercise band
Кольцо | резиновое кольцо | 0.004 | Rubber ring | ring
Попрыгунчик | мячик попрыгунчик, прыгун | 0.004 | Bouncy ball | super ball
Швабра | резиновая швабра, сгон для воды | 0.003 | Squeegee | rubber mop
Спринцовка | груша, клизма, резиновая груша | 0.004 | Enema bulb | rubber bulb, syringe bulb
Амортизатор | резиновый амортизатор | 0.002 | Shock absorber | bump stop
Уплотнительное кольцо | o-ring, кольцо уплотнительное, о-ринг | 0.002 | O-ring | oring, rubber seal ring
Бампер | | 0.0015 | Bumper | rubber bumper
Присоска | вантуз | 0.0025 | Plunger | suction cup, toilet plunger
Рогатка | резинка для рогатки | 0.0008 | Slingshot | catapult
Бахилы | | 0.0006 | Shoe covers | shoe protectors
Трубка | резиновая трубка | 0.004 | Tube | rubber tube, tubing
Камера | велосипедная камера, камера колеса | 0.004 | Inner tube | bicycle tube
"""

# ---------------- d19r6 city on the Volga (МИР) ----------------
# Golden: ru.wikipedia.org/wiki/Мышкин_(город) § Этимология (read 2027-01-01): legend: a prince lay down to rest on the
# Volga bank, a mouse «спасла его от подползающей змеи»; intro: «Расположен на левом, высоком берегу Волги».
R6 = """
Волгоград | сталинград, царицын | 0.2 | Volgograd | stalingrad, tsaritsyn
Нижний Новгород | нижний, горький | 0.16 | Nizhny Novgorod | nizhny, gorky
Самара | куйбышев | 0.12 | Samara | kuybyshev
Казань | | 0.0495 | Kazan |
Саратов | | 0.0385 | Saratov |
Ярославль | | 0.0385 | Yaroslavl |
Тверь | калинин | 0.033 | Tver | kalinin
Астрахань | | 0.0275 | Astrakhan |
Ульяновск | симбирск | 0.022 | Ulyanovsk | simbirsk
Тольятти | | 0.01925 | Tolyatti | togliatti
Кострома | | 0.0165 | Kostroma |
Чебоксары | | 0.0165 | Cheboksary |
Рыбинск | | 0.011 | Rybinsk |
Углич | | 0.011 | Uglich |
Дубна | | 0.00825 | Dubna |
Сызрань | | 0.00825 | Syzran |
Балаково | | 0.0066 | Balakovo |
Кинешма | | 0.0055 | Kineshma |
Плёс | плес | 0.0055 | Plyos | ples
Городец | | 0.0055 | Gorodets |
Ржев | | 0.0066 | Rzhev |
Вольск | | 0.0044 | Volsk |
Камышин | | 0.0044 | Kamyshin |
Энгельс | | 0.0055 | Engels |
Волжский | | 0.0055 | Volzhsky |
Мышкин | | 0.0012 | Myshkin |
Кимры | | 0.0033 | Kimry |
Конаково | | 0.00275 | Konakovo |
Юрьевец | | 0.00275 | Yuryevets | yurevets
Тутаев | романов-борисоглебск | 0.00275 | Tutayev | romanov-borisoglebsk
Козьмодемьянск | | 0.00165 | Kozmodemyansk |
Зеленодольск | | 0.0022 | Zelenodolsk |
Свияжск | | 0.0022 | Sviyazhsk |
Хвалынск | | 0.0022 | Khvalynsk |
Ахтубинск | | 0.00165 | Akhtubinsk |
Лысково | | 0.00165 | Lyskovo |
Кстово | | 0.001375 | Kstovo |
Бор | | 0.00165 | Bor |
Балахна | | 0.00165 | Balakhna |
Зубцов | | 0.0011 | Zubtsov |
Старица | | 0.0011 | Staritsa |
Волжск | | 0.00165 | Volzhsk |
Болгар | | 0.001375 | Bolgar |
Тетюши | | 0.000825 | Tetyushi |
Октябрьск | | 0.00066 | Oktyabrsk |
Новоульяновск | | 0.00055 | Novoulyanovsk |
Приволжск | | 0.000825 | Privolzhsk |
Пучеж | | 0.00066 | Puchezh |
Наволоки | | 0.00044 | Navoloki |
Ставрополь-на-Волге | старый тольятти | 0.00044 | Stavropol-on-Volga | old togliatti
Верхневолжск | | 0.000275 | Verkhnevolzhsk |
Васильсурск | | 0.00044 | Vasilsursk |
Красновидово | | 0.000275 | Krasnovidovo |
Оленино | | 0.00022 | Olenino |
Селижарово | | 0.00022 | Selizharovo |
"""

# ---------------- d19r7 geometric figure (ТРИВИА) ----------------
# Golden: en.wikipedia.org/wiki/Regular_dodecahedron § Platonic solid / Descriptions (read 2027-01-01): Plato said of the
# fifth solid pattern that "the god used [it] for arranging the constellations on the whole heaven".
R7 = """
Круг | | 0.2 | Circle |
Квадрат | | 0.18 | Square |
Треугольник | | 0.16 | Triangle |
Прямоугольник | | 0.06 | Rectangle |
Ромб | | 0.05 | Rhombus | diamond
Куб | | 0.04 | Cube |
Шар | | 0.03 | Ball (solid sphere) | ball
Овал | | 0.025 | Oval |
Трапеция | | 0.025 | Trapezoid | trapezium
Пирамида | | 0.02 | Pyramid |
Конус | | 0.02 | Cone |
Цилиндр | | 0.02 | Cylinder |
Параллелограмм | | 0.015 | Parallelogram |
Пятиугольник | пентагон | 0.015 | Pentagon |
Шестиугольник | гексагон | 0.012 | Hexagon |
Эллипс | | 0.012 | Ellipse |
Окружность | | 0.012 | Circumference | circle line
Сфера | | 0.01 | Sphere |
Призма | | 0.01 | Prism |
Параллелепипед | | 0.01 | Parallelepiped | cuboid
Звезда | пятиконечная звезда | 0.008 | Star |
Восьмиугольник | октагон | 0.008 | Octagon |
Многоугольник | полигон | 0.006 | Polygon |
Тетраэдр | | 0.006 | Tetrahedron |
Октаэдр | | 0.004 | Octahedron |
Додекаэдр | | 0.0025 | Dodecahedron |
Икосаэдр | | 0.003 | Icosahedron |
Тор | бублик | 0.005 | Torus | donut
Лента Мёбиуса | лента мебиуса, лист мёбиуса | 0.006 | Möbius strip | mobius strip, mobius band
Тессеракт | | 0.003 | Tesseract |
Полукруг | | 0.005 | Semicircle |
Отрезок | | 0.004 | Line segment | segment
Прямая | линия | 0.008 | Line |
Точка | | 0.006 | Point | dot
Угол | | 0.005 | Angle |
Луч | | 0.003 | Ray |
Дельтоид | | 0.003 | Kite | deltoid
Сектор | | 0.003 | Sector |
Кольцо | | 0.003 | Ring | annulus
Семиугольник | гептагон | 0.003 | Heptagon |
Десятиугольник | декагон | 0.0015 | Decagon |
Двенадцатиугольник | додекагон | 0.001 | Dodecagon |
Эллипсоид | | 0.002 | Ellipsoid |
Шестигранник | | 0.0015 | Hexahedron |
Бипирамида | | 0.0008 | Bipyramid |
Пентаграмма | | 0.003 | Pentagram |
Гексаграмма | звезда давида | 0.004 | Hexagram | star of david
Усечённая пирамида | усеченная пирамида | 0.001 | Frustum |
Гиперкуб | | 0.001 | Hypercube |
Клин | | 0.0008 | Wedge |
Бесконечность | лемниската | 0.0006 | Lemniscate | infinity
Полусфера | полушарие | 0.0008 | Hemisphere |
Трапецоэдр | | 0.0003 | Trapezohedron |
Арбелос | | 0.0003 | Arbelos |
Лунула | | 0.0003 | Lune | lunula
Сфероид | | 0.0005 | Spheroid |
Спираль | | 0.001 | Spiral |
Астроида | | 0.0005 | Astroid |
Кардиоида | | 0.0005 | Cardioid |
"""

# ---------------- common ----------------
C1 = """
Отсыпаются | спят, спать, сон, высыпаются, спят до обеда, отсыпаться | 0.16 | Catch up on sleep | sleep, sleep in, sleeping
Убирают ёлку | убирают елку, разбирают ёлку, разбирают елку, снимают ёлку, снимают игрушки, убирают игрушки, убирают новогодние украшения | 0.14 | Take down the tree | take down the christmas tree, take down decorations, put away decorations
Отдыхают | отдых, отдыхать, ничего не делают, лежат, лежат на диване, бездельничают, ленятся | 0.12 | Rest | relax, do nothing, lie around, chill
Доедают салаты | доедают оливье, едят оливье, доедают, доедают остатки, едят остатки | 0.08 | Finish the leftover salads | eat leftovers, eat, finish leftovers
Готовятся к работе | готовятся к выходу на работу, собираются на работу, настраиваются на работу, готовятся к понедельнику, готовятся к будням | 0.07 | Get ready to go back to work | prepare for work, get ready for work
Смотрят фильмы | смотрят телевизор, смотрят кино, смотрят сериалы, телевизор, смотрят | 0.06 | Watch films | watch tv, watch movies, watch series
Гуляют | гулять, прогулка, гуляют по городу, гуляют в парке | 0.05 | Go for a walk | walk, stroll
Грустят | грусть, тоскуют, печалятся, унывают | 0.04 | Feel sad | be sad, mope
Убирают | уборка, убираются, убираться, наводят порядок, наводят чистоту | 0.04 | Clean up | cleaning, tidy up
Ходят в гости | в гости, гости, едут в гости | 0.03 | Visit people | visit friends, visit family
Едут домой | возвращаются домой, возвращаются, собирают чемоданы, уезжают домой, едут обратно, возвращаются в город | 0.03 | Travel home | go home, return home, pack suitcases
Катаются на лыжах | лыжи, катаются на коньках, коньки, каток, катаются с горки, санки | 0.025 | Go skiing | skiing, skating, go skating, sledging
Читают | читать, читают книги, книга | 0.015 | Read | reading, read books
Стирают | стирка, стирают вещи, гладят, гладят вещи, глажка | 0.015 | Do laundry | laundry, iron clothes, ironing
Планируют | планируют год, составляют планы, ставят цели | 0.012 | Make plans | plan the year, set goals
Едят | кушают | 0.012 | Eat | eat tangerines
Готовят | готовят еду, готовят обед, готовка, готовят ужин | 0.012 | Cook | cooking
Вспоминают каникулы | вспоминают, вспоминают праздники, вспоминают отпуск | 0.01 | Remember the holidays | reminisce
Играют в игры | настолки, играют в настольные игры, играют в приставку, играют | 0.01 | Play games | board games, play video games
Ложатся рано | ложатся пораньше, рано ложатся спать | 0.01 | Go to bed early |
Ставят будильник | заводят будильник, будильник | 0.01 | Set an alarm | set the alarm clock, alarm
Ходят в кино | в кино | 0.008 | Go to the cinema | cinema, movies
Ходят в церковь | в церковь, церковь, идут в храм | 0.006 | Go to church | church
Покупают продукты | идут в магазин, магазин, ходят в магазин, закупаются | 0.007 | Buy groceries | go shopping, shopping
Звонят родным | звонят, звонят родственникам, звонят друзьям | 0.006 | Call relatives | call family, phone
Едят мандарины | мандарины, доедают мандарины | 0.005 | Eat tangerines | eat mandarins
Пьют чай | чай | 0.005 | Drink tea | tea
Приходят в себя | приходят в чувство, отходят | 0.005 | Recover | come to
Путешествуют | едут в отпуск, путешествие, в путешествие | 0.004 | Travel | go on a trip
Работают | работа, выходят на работу | 0.004 | Work |
Сидят дома | сидят, сидят дома, дома | 0.004 | Stay at home | stay in
Ходят в баню | баня, сауна | 0.003 | Go to the bathhouse | sauna
Ходят на каток | на каток | 0.003 | Go ice skating |
Завидуют тем, кто ещё отдыхает | завидуют | 0.001 | Envy those still on holiday | envy
"""

C2 = """
Ну, погоди! | ну погоди, волк и заяц, волк и заяц ну погоди | 0.2 | Nu, Pogodi! | well just you wait, nu pogodi, just you wait
Трое из Простоквашино | простоквашино, дядя фёдор, дядя федор, пёс и кот, матроскин | 0.14 | Three from Prostokvashino | prostokvashino, uncle fyodor, uncle fedya
Крокодил Гена | чебурашка и крокодил гена, гена и чебурашка | 0.09 | Gena the Crocodile | cheburashka, crocodile gena
Винни-Пух | винни пух | 0.08 | Winnie-the-Pooh | winnie the pooh, pooh
Карлсон | малыш и карлсон, карлсон который живёт на крыше, карлсон, который живет на крыше | 0.06 | Karlsson-on-the-Roof | karlsson, karlson
Маугли | | 0.05 | Mowgli |
Бременские музыканты | бременские | 0.04 | The Bremen Town Musicians | bremen musicians
Падал прошлогодний снег | прошлогодний снег | 0.025 | Last Year's Snow Was Falling | last years snow was falling
Ёжик в тумане | ежик в тумане, ёжик и медвежонок | 0.04 | Hedgehog in the Fog | hedgehog in the fog
Снежная королева | | 0.03 | The Snow Queen | snow queen
Мама для мамонтёнка | мама для мамонтенка, мамонтёнок, мамонтенок | 0.03 | A Mother for Baby Mammoth | mama for a baby mammoth, mother for baby mammoth
Тайна третьей планеты | | 0.02 | The Mystery of the Third Planet | mystery of the third planet
Котёнок по имени Гав | котенок по имени гав, гав | 0.025 | A Kitten Named Woof | kitten named woof
38 попугаев | тридцать восемь попугаев, 38 попугаев и удав | 0.02 | 38 Parrots | thirty-eight parrots
Бобик в гостях у Барбоса | бобик в гостях | 0.008 | Bobik Visiting Barbos |
Золотая антилопа | | 0.006 | The Golden Antelope | golden antelope
Летучий корабль | | 0.01 | The Flying Ship | flying ship
Вовка в Тридевятом царстве | вовка в тридевятом царстве, вовка | 0.01 | Vovka in the Far Far Away Kingdom | vovka
Жил-был пёс | жил был пес | 0.02 | Once Upon a Time There Was a Dog | once upon a time there was a dog
Варежка | | 0.01 | The Mitten | mitten
Шапокляк | | 0.008 | Shapoklyak |
Серая шейка | | 0.006 | Grey Neck | gray neck
Дюймовочка | | 0.004 | Thumbelina |
Барбоскины | | 0.01 | Barboskins |
Каникулы в Простоквашино | каникулы в простоквашино | 0.008 | Holidays in Prostokvashino |
Зима в Простоквашино | | 0.008 | Winter in Prostokvashino |
Мойдодыр | | 0.006 | Moydodyr |
Львёнок и черепаха | львенок и черепаха, песенка львёнка и черепахи | 0.006 | The Lion Cub and the Turtle | lion cub and turtle
Приключения Буратино | буратино | 0.004 | Adventures of Buratino | buratino
Сказка о царе Салтане | царь салтан, салтан | 0.003 | Tale of Tsar Saltan | tsar saltan
Сказка о рыбаке и рыбке | золотая рыбка, рыбак и рыбка | 0.003 | Tale of the Fisherman and the Fish | golden fish
Русалочка | | 0.003 | The Little Mermaid |
Следствие ведут колобки | колобки | 0.003 | Kolobki Investigate | kolobki
Чиполлино | приключения чиполлино | 0.003 | Cipollino |
Цветик-семицветик | цветик семицветик | 0.002 | The Magic Flower | flower of seven colors, tsvetik-semitsvetik
Баба-яга против | баба яга против | 0.002 | Baba Yaga Against |
"""

C3 = """
Молоко | молочко | 0.17 | Milk |
Сыр | | 0.13 | Cheese |
Колбаса | колбаска | 0.1 | Sausage | salami, cold cuts
Яйца | яйцо, яички | 0.09 | Eggs | egg
Масло | сливочное масло | 0.07 | Butter |
Майонез | | 0.05 | Mayonnaise | mayo
Кефир | | 0.04 | Kefir |
Йогурт | йогурты | 0.04 | Yogurt | yoghurt
Овощи | овощ | 0.035 | Vegetables | veg
Фрукты | фрукт | 0.025 | Fruit | fruits
Сосиски | сардельки | 0.03 | Frankfurters | wieners, hot dogs
Мясо | курица, курятина | 0.03 | Meat | chicken
Сметана | | 0.03 | Sour cream |
Творог | | 0.025 | Cottage cheese |
Кетчуп | | 0.02 | Ketchup |
Вода | | 0.02 | Water |
Пиво | | 0.02 | Beer |
Соус | соусы | 0.015 | Sauce | sauces
Огурцы | огурец, соленые огурцы, соленые огурцы банка | 0.015 | Cucumbers | pickles, cucumber
Зелень | укроп, петрушка | 0.012 | Greens | herbs, parsley, dill
Еда | продукты | 0.012 | Food | groceries
Сок | соки | 0.012 | Juice |
Торт | | 0.01 | Cake |
Рыба | | 0.01 | Fish |
Горчица | | 0.008 | Mustard |
Салат | салаты, оливье | 0.008 | Salad | salads
Лимон | | 0.006 | Lemon |
Шампанское | вино | 0.006 | Champagne | wine
Холодец | | 0.005 | Aspic | jellied meat
Икра | | 0.005 | Caviar | roe
Компот | | 0.004 | Compote |
Лекарства | таблетки, лекарство | 0.003 | Medicines | medicine, pills
Мышь | повешенная мышь, мышь повесилась | 0.002 | A hanged mouse | mouse
Свет | лампочка | 0.0015 | Light | lamp, light bulb
Пустота | ничего, ничего нет | 0.002 | Nothing | emptiness
"""

C4 = """
Яичница | глазунья, яичница-глазунья, яичница глазунья | 0.3 | Fried eggs | sunny side up, fried egg
Омлет | омлеты, омлет с сыром, омлет с ветчиной | 0.22 | Omelette | omelet
Яйца вкрутую | варёные яйца, вареные яйца, яйцо вкрутую, яйцо варёное, яйцо вареное | 0.06 | Hard-boiled eggs | boiled eggs, boiled egg
Яйца всмятку | яйцо всмятку, яйца в мешочек, яйцо в мешочек | 0.04 | Soft-boiled eggs | soft boiled egg
Яичница-болтунья | болтунья, яичница болтунья, яйца болтуньи | 0.05 | Scrambled eggs | scrambled egg, scramble
Яйца Бенедикт | яйцо бенедикт, бенедикт | 0.03 | Eggs Benedict | benedict
Яйца пашот | яйцо пашот, пашот | 0.03 | Poached eggs | poached egg
Шакшука | | 0.025 | Shakshuka |
Фаршированные яйца | яйца фаршированные, фаршированное яйцо | 0.02 | Stuffed eggs | deviled eggs, devilled eggs
Фриттата | | 0.012 | Frittata |
Скрэмбл | скрембл | 0.012 | Scramble |
Яйцо по-шотландски | яйца по-шотландски, по-шотландски | 0.008 | Scotch egg | scotch eggs
Испанская тортилья | тортилья, тортилья испанская, испанский омлет | 0.008 | Spanish tortilla | tortilla espanola
Гоголь-моголь | гоголь моголь | 0.01 | Gogol-mogol | eggnog
Яичный салат | салат с яйцом | 0.006 | Egg salad |
Яйца в кокотнице | кокот, яйца кокот, яйцо кокот | 0.003 | Eggs en cocotte | oeufs en cocotte
Омлет-суфле | суфле | 0.004 | Omelette soufflé | souffle omelette
Тамагояки | японский омлет | 0.004 | Tamagoyaki |
Чаванмуши | | 0.001 | Chawanmushi |
Яйца по-польски | яйцо по-польски | 0.003 | Polish-style eggs |
Яйцо в хлебе | яйцо в тосте, яичница в хлебе, дыра в хлебе, гнездо | 0.006 | Egg in a hole | egg in a basket, toad in the hole
Яйцо в авокадо | запечённое яйцо в авокадо | 0.002 | Egg in avocado |
Яичный рулет | омлетный рулет, рулет из омлета | 0.003 | Egg roll | omelette roll
Яйца по-флорентийски | флорентин | 0.0015 | Eggs Florentine | florentine
Яйца Роял | роял | 0.0008 | Eggs Royale | royale
Чилакилес | | 0.0008 | Chilaquiles |
Хуэвос ранчерос | уэвос ранчерос, ранчерос | 0.002 | Huevos rancheros |
"""

C5 = """
Волосы | волос, волосы у девушки | 0.14 | Hair | hair, long hair
Шарф | | 0.1 | Scarf |
Дорога | путь | 0.09 | Road | path, way
Река | | 0.05 | River |
Очередь | | 0.06 | Queue | line
Нос | | 0.05 | Nose |
Язык | | 0.04 | Tongue |
Ноги | нога | 0.04 | Legs | leg
Поезд | | 0.04 | Train |
Забор | | 0.02 | Fence |
Коридор | | 0.025 | Corridor | hallway
Фильм | | 0.025 | Film | movie
Ночь | ночи | 0.03 | Night |
Руки | рука | 0.02 | Arms | hands
Шея | | 0.025 | Neck |
Сериал | | 0.015 | Series | tv series
Ремень | | 0.012 | Belt |
Верёвка | веревка, канат, шнур | 0.025 | Rope | cord, string
Юбка | | 0.015 | Skirt |
Платье | | 0.015 | Dress |
Список | | 0.02 | List |
Хвост | | 0.015 | Tail |
Ногти | ноготь | 0.015 | Nails | nail
Тень | | 0.01 | Shadow |
Зима | | 0.008 | Winter |
Урок | | 0.01 | Lesson |
Рассказ | | 0.008 | Story |
Цепь | | 0.01 | Chain |
Мост | | 0.01 | Bridge |
Труба | | 0.01 | Pipe |
Жизнь | | 0.01 | Life |
Праздники | каникулы, выходные | 0.012 | Holidays | weekend
Слово | слова | 0.008 | Word |
Путешествие | | 0.006 | Journey | trip
Поход | | 0.004 | Hike |
"""

C6 = """
Bohemian Rhapsody | богемская рапсодия, богемская рапсодия ква, is this the real life, богемская, бохемиан рапсоди, бохемиан рэпсоди, маму убил, mama just killed a man | 0.32 | Bohemian Rhapsody | is this the real life
We Will Rock You | we will we will rock you, вивилрокью, мы будем вас качать, уи вил рок ю, вивил рок ю, бум бум хлоп | 0.15 | We Will Rock You | we will we will rock you
We Are the Champions | we are the champions, уи а зе чемпионс, мы чемпионы, we are the champion, чемпионс | 0.12 | We Are the Champions | champions
Don't Stop Me Now | dont stop me now, донт стоп ми нау, не останавливай меня сейчас | 0.06 | Don't Stop Me Now | dont stop me now
Another One Bites the Dust | another one bites the dust, анадер ван байтс зе даст, еще один вон | 0.05 | Another One Bites the Dust | another one bites dust
Radio Ga Ga | radio gaga, радио га га, радио гага | 0.035 | Radio Ga Ga | radio gaga
I Want to Break Free | i want to break free, ай вонт ту брейк фри, хочу освободиться | 0.04 | I Want to Break Free | break free
Somebody to Love | somebody to love, самбади ту лав | 0.03 | Somebody to Love |
Killer Queen | киллер квин, королева-убийца | 0.03 | Killer Queen |
Under Pressure | under pressure, андер прешер, под давлением | 0.03 | Under Pressure |
The Show Must Go On | show must go on, зе шоу маст гоу он, шоу маст гоу он, шоу должно продолжаться | 0.06 | The Show Must Go On | show must go on
Innuendo | инуэндо | 0.01 | Innuendo |
Who Wants to Live Forever | who wants to live forever, ху вонтс ту лив форевер, кто хочет жить вечно | 0.02 | Who Wants to Live Forever |
A Kind of Magic | kind of magic, э кайнд оф мэджик, волшебство | 0.02 | A Kind of Magic | kind of magic
Crazy Little Thing Called Love | crazy little thing called love, крейзи литл синг колд лав | 0.012 | Crazy Little Thing Called Love |
Bicycle Race | bicycle race, байсикл рейс, велогонка | 0.01 | Bicycle Race | bicycle
Fat Bottomed Girls | fat bottomed girls, фэт боттомд гёрлз | 0.01 | Fat Bottomed Girls |
Love of My Life | love of my life, лав оф май лайф, любовь всей моей жизни | 0.012 | Love of My Life |
Hammer to Fall | hammer to fall, хаммер ту фолл | 0.005 | Hammer to Fall |
I Want It All | i want it all, ай вонт ит ол | 0.01 | I Want It All |
Tie Your Mother Down | tie your mother down | 0.004 | Tie Your Mother Down |
Flash | flash gordon, флэш | 0.004 | Flash | flash gordon
Seven Seas of Rhye | seven seas of rhye | 0.003 | Seven Seas of Rhye |
You're My Best Friend | youre my best friend, you are my best friend, ю ар май бест френд | 0.012 | You're My Best Friend | youre my best friend
Spread Your Wings | spread your wings | 0.004 | Spread Your Wings |
It's a Hard Life | its a hard life, it is a hard life | 0.004 | It's a Hard Life | its a hard life
Friends Will Be Friends | friends will be friends | 0.006 | Friends Will Be Friends |
One Vision | one vision, ван вижн | 0.004 | One Vision |
Breakthru | breakthrough | 0.003 | Breakthru | breakthrough
These Are the Days of Our Lives | days of our lives, these are the days of our lives | 0.005 | These Are the Days of Our Lives | days of our lives
Heaven for Everyone | heaven for everyone | 0.002 | Heaven for Everyone |
Too Much Love Will Kill You | too much love will kill you | 0.004 | Too Much Love Will Kill You |
Princes of the Universe | princes of the universe | 0.004 | Princes of the Universe | highlander
Save Me | save me, сейв ми | 0.003 | Save Me |
Now I'm Here | now im here | 0.003 | Now I'm Here | now im here
Good Old-Fashioned Lover Boy | good old fashioned lover boy, lover boy | 0.002 | Good Old-Fashioned Lover Boy | lover boy
Play the Game | play the game | 0.002 | Play the Game |
Las Palabras de Amor | las palabras de amor | 0.001 | Las Palabras de Amor |
The Miracle | miracle | 0.002 | The Miracle | miracle
I'm Going Slightly Mad | im going slightly mad | 0.0015 | I'm Going Slightly Mad | im going slightly mad
I Was Born to Love You | i was born to love you | 0.0015 | I Was Born to Love You |
Mother Love | mother love | 0.0008 | Mother Love |
Made in Heaven | made in heaven | 0.0008 | Made in Heaven |
Headlong | headlong | 0.0008 | Headlong |
Ride the Wild Wind | ride the wild wind | 0.0005 | Ride the Wild Wind |
Brighton Rock | brighton rock | 0.0008 | Brighton Rock |
Stone Cold Crazy | stone cold crazy | 0.0008 | Stone Cold Crazy |
"""

C7 = """
Британская | британская короткошёрстная, британская короткошерстная, британец, британка, британский, британская кошка, британцы | 0.22 | British Shorthair | british, british shorthair cat
Шотландская вислоухая | скоттиш фолд, шотландская, шотландец, вислоухая, шотландка | 0.13 | Scottish Fold | scottish, fold
Сфинкс | канадский сфинкс, донской сфинкс, лысая, лысый сфинкс | 0.11 | Sphynx | sphinx, canadian sphynx
Мейн-кун | мейн кун, мэйн кун, мейн куны, мейнкун | 0.09 | Maine Coon | mainecoon
Сиамская | сиамский кот, сиам, сиамец | 0.06 | Siamese | siam
Персидская | перс, персы, персидский кот | 0.05 | Persian | persian cat
Бенгальская | бенгал, бенгальский | 0.04 | Bengal |
Сибирская | сибирский кот, сибирский, сибирячка | 0.04 | Siberian |
Русская голубая | русская, русский голубой, русская голубая кошка | 0.03 | Russian Blue | russian
Абиссинская | абиссин, абиссинский, абисинская | 0.025 | Abyssinian | abyssinian cat
Невская маскарадная | невская, маскарадная, нева маскарад | 0.02 | Neva Masquerade | nebelung
Рэгдолл | рэгдолл, регдолл, рагдолл | 0.02 | Ragdoll | ragdolls
Бурманская | бирма, бурма | 0.015 | Burmese | burma
Девон-рекс | девон рекс, девон | 0.015 | Devon Rex | devon
Корниш-рекс | корниш рекс, корниш | 0.012 | Cornish Rex | cornish
Норвежская лесная | норвежская, норвежка, норвежец | 0.02 | Norwegian Forest Cat | norwegian forest, norwegian
Экзотическая короткошёрстная | экзот, экзотическая, экзотическая короткошерстная | 0.015 | Exotic Shorthair | exotic
Турецкий ван | ван, турецкая ванна | 0.01 | Turkish Van | van
Ангорская | турецкая ангора, ангора, турецкая ангорская | 0.012 | Turkish Angora | angora
Саванна | | 0.008 | Savannah | savanna
Манчкин | мюнхкин | 0.008 | Munchkin |
Ориентальная | ориентал | 0.008 | Oriental Shorthair | oriental
Бомбейская | бомбей | 0.006 | Bombay |
Курильский бобтейл | бобтейл, курильский | 0.008 | Kurilian Bobtail | kurilian, bobtail
Шартрез | | 0.005 | Chartreux |
Сомалийская | сомали | 0.005 | Somali |
Египетская мау | мау | 0.008 | Egyptian Mau | mau
Американский керл | керл | 0.003 | American Curl | curl
Американская короткошёрстная | американская короткошерстная | 0.004 | American Shorthair | american
Селкирк-рекс | селкирк рекс, селкирк | 0.004 | Selkirk Rex | selkirk
Лаперм | ла перм | 0.003 | LaPerm | la perm
Тонкинская | тонкинез, тонкинская кошка | 0.003 | Tonkinese | tonkinese
Петерболд | петербургский сфинкс | 0.003 | Peterbald |
Балинезийская | балинез | 0.002 | Balinese |
Бирманская священная | священная бирма, бирманская священная кошка | 0.01 | Sacred Birman | birman
Корат | | 0.002 | Korat |
Сингапура | сингапурская | 0.002 | Singapura |
Пиксибоб | | 0.003 | Pixie-bob | pixiebob
Рэгамаффин | рагамаффин | 0.002 | Ragamuffin |
"""

# ---------------- rejects ----------------
SPAN_WHY = {
    "бразилия": "там официальный язык португальский",
    "португалия": "там официальный язык португальский",
    "филиппины": "испанский там официальным не является",
    "белиз": "там официальный язык английский",
    "андорра": "там официальный язык каталанский",
    "италия": "там официальный язык итальянский",
    "франция": "там официальный язык французский",
    "марокко": "там официальные языки арабский и берберский",
    "пуэрто-рико": "это территория США, а не отдельная страна",
    "гайана": "там официальный язык английский",
}
EN_SPAN_WHY = {
    "brazil": "the official language there is Portuguese",
    "portugal": "the official language there is Portuguese",
    "philippines": "Spanish is not an official language there",
    "belize": "the official language there is English",
    "andorra": "the official language there is Catalan",
    "italy": "the official language there is Italian",
    "france": "the official language there is French",
    "morocco": "the official languages there are Arabic and Berber",
    "puerto rico": "it is a US territory, not a separate country",
    "guyana": "the official language there is English",
}
VOW_WHY = {
    "молоко": "между двумя «о» стоит согласная",
    "колобок": "гласные разделены согласными",
    "ананас": "гласные разделены согласными",
    "поэт": "«о» и «э» -- разные буквы",
    "аэропорт": "«а» и «э» -- разные буквы",
    "радио": "«а» и «и» -- разные буквы",
}
EN_VOW_WHY = {
    "moloko": "a consonant stands between the two o's",
    "молоко": "a consonant stands between the two o's",
    "kolobok": "the vowels are separated by consonants",
    "ananas": "the vowels are separated by consonants",
    "poet": "o and e are different letters",
    "aeroport": "a and e are different letters",
    "radio": "a and i are different letters",
}
GOT_WHY = {
    "геральт": "персонаж «Ведьмака», а не «Игры престолов»",
    "гэндальф": "персонаж «Властелина колец»",
    "гарри поттер": "персонаж другой серии книг",
    "фродо": "персонаж «Властелина колец»",
    "питер динклэйдж": "это актёр, а нужно назвать персонажа",
    "кит харингтон": "это актёр, а нужно назвать персонажа",
    "джордж мартин": "это автор книг, а не персонаж",
    "винтерфелл": "это замок, а не персонаж",
    "вестерос": "это континент, а не персонаж",
}
EN_GOT_WHY = {
    "geralt": "a character of The Witcher, not Game of Thrones",
    "gandalf": "a character of The Lord of the Rings",
    "harry potter": "a character of another book series",
    "frodo": "a character of The Lord of the Rings",
    "peter dinklage": "an actor; name the character",
    "kit harington": "an actor; name the character",
    "george martin": "the author of the books, not a character",
    "winterfell": "a castle, not a character",
    "westeros": "a continent, not a character",
}
DISH_WHY = {
    "борщ": "название не связано с именем человека",
    "гамбургер": "назван в честь города",
    "киевский торт": "назван в честь города",
    "птичье молоко": "название не связано с именем человека",
    "бутерброд": "слово происходит от немецких слов «масло» и «хлеб»",
    "пельмени": "название не связано с именем человека",
}
EN_DISH_WHY = {
    "borscht": "the name has nothing to do with a person",
    "hamburger": "named after a city",
    "kiev cake": "named after a city",
    "pelmeni": "the name has nothing to do with a person",
    "butterbrot": "from German words for butter and bread",
}
RUB_WHY = {
    "резиновое время": "это выражение, а не предмет",
    "резиновая квартира": "это выражение, а не предмет",
    "пластик": "это другой материал, а не резина",
    "силикон": "это другой материал, а не резина",
    "губка": "обычно из поролона, а не из резины",
    "тряпка": "это ткань",
    "жвачка": "резина там лишь одна из составляющих",
}
EN_RUB_WHY = {
    "rubber time": "it is an expression, not an object",
    "plastic": "a different material, not rubber",
    "silicone": "a different material, not rubber",
    "sponge": "usually foam, not rubber",
    "rag": "it is cloth",
    "chewing gum": "rubber is only one of its ingredients",
}
VOLGA_WHY = {
    "москва": "стоит на Москве-реке, а не на Волге",
    "санкт-петербург": "стоит на Неве, а не на Волге",
    "пермь": "стоит на Каме, а не на Волге",
    "уфа": "стоит на Белой, а не на Волге",
    "екатеринбург": "стоит на Исети, а не на Волге",
    "киров": "стоит на Вятке, а не на Волге",
    "владимир": "стоит на Клязьме, а не на Волге",
    "иваново": "стоит на Уводи, а не на Волге",
    "йошкар-ола": "стоит на Малой Кокшаге, а не на Волге",
    "саранск": "стоит на Инсаре, а не на Волге",
    "набережные челны": "стоит на Каме, а не на Волге",
    "рязань": "стоит на Оке, а не на Волге",
    "воронеж": "стоит на Воронеже и Дону, а не на Волге",
}
EN_VOLGA_WHY = {
    "moscow": "it stands on the Moskva, not the Volga",
    "saint petersburg": "it stands on the Neva, not the Volga",
    "perm": "it stands on the Kama, not the Volga",
    "ufa": "it stands on the Belaya, not the Volga",
    "yekaterinburg": "it stands on the Iset, not the Volga",
    "kirov": "it stands on the Vyatka, not the Volga",
    "vladimir": "it stands on the Klyazma, not the Volga",
    "ivanovo": "it stands on the Uvod, not the Volga",
    "yoshkar-ola": "it stands on the Malaya Kokshaga, not the Volga",
    "saransk": "it stands on the Insar, not the Volga",
    "naberezhnye chelny": "it stands on the Kama, not the Volga",
    "ryazan": "it stands on the Oka, not the Volga",
    "voronezh": "it stands on the Voronezh and the Don, not the Volga",
}
GEO_WHY = {
    "теорема пифагора": "это теорема, а не фигура",
    "гипотенуза": "это сторона треугольника, а не фигура",
    "формула": "это запись, а не фигура",
    "число пи": "это число, а не фигура",
    "синус": "это функция, а не фигура",
    "яйцо": "это предмет, а не геометрическая фигура",
}
EN_GEO_WHY = {
    "pythagorean theorem": "a theorem, not a figure",
    "hypotenuse": "a side of a triangle, not a figure",
    "formula": "an expression, not a figure",
    "pi": "a number, not a figure",
    "sine": "a function, not a figure",
    "egg": "an object, not a geometric figure",
}
CART_WHY = {
    "маша и медведь": "снят другой студией",
    "смешарики": "снят другой студией",
    "лунтик": "снят другой студией",
    "фиксики": "снят другой студией",
    "том и джерри": "американский мультфильм",
    "король лев": "американский мультфильм",
}
EN_CART_WHY = {
    "masha and the bear": "made by another studio",
    "smeshariki": "made by another studio",
    "luntik": "made by another studio",
    "fixies": "made by another studio",
    "tom and jerry": "an American cartoon",
    "the lion king": "an American film",
}
FRIDGE_WHY = {"холодильник": "это сам прибор, а не то, что в нём лежит", "плита": "это другой прибор"}
EN_FRIDGE_WHY = {"fridge": "it is the appliance itself, not what is in it", "refrigerator": "it is the appliance itself, not what is in it", "stove": "a different appliance"}
EGG_WHY = {
    "оливье": "яйцо там лишь один из ингредиентов",
    "торт": "яйцо там лишь один из ингредиентов",
    "блины": "яйцо там лишь один из ингредиентов теста",
    "пирог": "яйцо там лишь один из ингредиентов",
    "майонез": "это соус, а не блюдо из яиц",
}
EN_EGG_WHY = {
    "olivier": "egg is only one of the ingredients",
    "cake": "egg is only one of the ingredients",
    "pancakes": "egg is only one of the ingredients of the batter",
    "pie": "egg is only one of the ingredients",
    "mayonnaise": "a sauce, not an egg dish",
}
LONG_WHY = {"длинный": "нужно назвать предмет, а не повторить слово", "короткий": "это противоположность"}
EN_LONG_WHY = {"long": "name a thing, not the word itself", "short": "that is the opposite"}
QUEEN_WHY = {
    "hotel california": "песня группы Eagles",
    "imagine": "песня Джона Леннона",
    "stairway to heaven": "песня Led Zeppelin",
    "barcelona": "это сольная песня Фредди Меркьюри",
    "dancing queen": "песня группы ABBA",
}
EN_QUEEN_WHY = {
    "hotel california": "a song by the Eagles",
    "imagine": "a song by John Lennon",
    "stairway to heaven": "a song by Led Zeppelin",
    "barcelona": "a solo song by Freddie Mercury",
    "dancing queen": "a song by ABBA",
}
CAT_WHY = {
    "лабрадор": "это порода собак",
    "корги": "это порода собак",
    "дворняжка": "это не порода",
    "беспородная": "это отсутствие породы",
    "тигр": "это дикая кошка, а не порода домашних",
}
EN_CAT_WHY = {
    "labrador": "a dog breed",
    "corgi": "a dog breed",
    "mongrel": "not a breed",
    "tiger": "a wild cat, not a breed of domestic cat",
}

rare = [
    prompt("d19r1", "Назовите страну, где официальный язык испанский", "Единственный или один из официальных",
           ["страна"], R1, 0.0005, list(SPAN_WHY),
           {"c": "Экваториальная Гвинея", "why": "это единственная суверенная страна Африки, где испанский язык является официальным"},
           hint="Засчитывать суверенные государства, где испанский является единственным или одним из официальных языков (в том числе вместе с гуарани, кечуа, французским или португальским). Зависимые территории и страны, где на испанском лишь много говорят, не засчитывать.",
           why=SPAN_WHY,
           en={"text": "Name a country where Spanish is an official language", "note": "The only one or one of the official ones",
               "hint": "Count sovereign states where Spanish is the only or one of the official languages (also alongside Guarani, Quechua, French or Portuguese). Dependent territories and countries where Spanish is only widely spoken do not count.",
               "strip": "country, the", "reject": ", ".join(EN_SPAN_WHY), "why": EN_SPAN_WHY,
               "golden": "it is the only sovereign country in Africa where Spanish is an official language"}),
    prompt("d19r2", "Назовите русское слово, в котором две одинаковые гласные стоят подряд", "Буквы рядом, без согласной между ними",
           ["слово"], R2, 0.0005, list(VOW_WHY),
           {"c": "Длинношеее", "why": "в этом слове подряд целых три буквы «е»"},
           hint="Засчитывать любое существующее русское слово (в любой форме), где две одинаковые гласные буквы стоят рядом: оо, ее, аа, ии, уу и так далее (зоопарк, красивее, Исаак, армии). Слова, где гласные разделены согласной, и пары разных гласных (ае, ао, ио) не засчитывать. Имена собственные засчитывать, если они пишутся по-русски с такой парой.",
           why=VOW_WHY,
           en={"text": "Name a Russian word with two identical vowel letters side by side", "note": "Letters next to each other, no consonant between them",
               "hint": "Count any real Russian word (in any form) that has two identical vowel letters next to each other: oo, ee, aa, ii, uu and so on (zoopark, krasivee, Isaak, armii). Words where the vowels are split by a consonant, and pairs of different vowels, do not count. Proper names count if they are written in Russian with such a pair.",
               "strip": "word, the", "reject": ", ".join(EN_VOW_WHY), "why": EN_VOW_WHY,
               "golden": "it has three letters \"e\" in a row"}),
    prompt("d19r3", "Назовите персонажа «Игры престолов»", "Книги Мартина или сериал",
           ["персонаж", "герой"], R3, 0.0005, list(GOT_WHY),
           {"c": "Лианна Мормонт", "why": "актриса Белла Рэмзи дебютировала в этой роли в 11 лет, а героиню изначально планировали показать в одной сцене"},
           hint="Засчитывать персонажей книг Джорджа Мартина «Песнь льда и пламени» и сериала «Игра престолов», в том числе по прозвищу (Бес, Пёс, Мизинец) и по одному имени. Засчитывать драконов и лютоволков с именами. Актёров, авторов, места и персонажей других произведений не засчитывать.",
           why=GOT_WHY,
           en={"text": "Name a Game of Thrones character", "note": "The Martin books or the TV series",
               "hint": "Count characters of George R. R. Martin's A Song of Ice and Fire and of the TV series Game of Thrones, also by nickname (the Imp, the Hound, Littlefinger) and by first name alone. Named dragons and direwolves count. Actors, authors, places and characters of other works do not count.",
               "strip": "character, the", "reject": ", ".join(EN_GOT_WHY), "why": EN_GOT_WHY,
               "golden": "the actress Bella Ramsey made her debut in the role at 11, and the character was originally planned for a single scene"}),
    prompt("d19r4", "Назовите блюдо или десерт, названные в честь человека", "Реального или вымышленного; по признанной версии названия",
           ["блюдо", "десерт"], R4, 0.0005, list(DISH_WHY),
           {"c": "Персик Мельба", "why": "его придумал повар Огюст Эскофье в 1892 или 1893 году в честь австралийской певицы Нелли Мельба"},
           hint="Засчитывать блюда, десерты и соусы, название которых по признанной версии происходит от имени реального или вымышленного человека (Цезарь, Строганов, Павлова, Оливье, Маргарита, Сэндвич). Названия от мест (Гамбургер, Киевский торт) и от предметов не засчитывать.",
           why=DISH_WHY,
           en={"text": "Name a dish or a dessert named after a person", "note": "Real or fictional; by the accepted version of the name",
               "hint": "Count dishes, desserts and sauces whose name, by the accepted version, comes from the name of a real or fictional person (Caesar, Stroganoff, Pavlova, Olivier, Margherita, Sandwich). Names from places (Hamburger, Kiev cake) or objects do not count.",
               "strip": "dish, dessert, the", "reject": ", ".join(EN_DISH_WHY), "why": EN_DISH_WHY,
               "golden": "chef Auguste Escoffier created it in 1892 or 1893 to honour the Australian soprano Nellie Melba"}),
    prompt("d19r5", "Назовите то, что бывает резиновым", "Предмет целиком или почти целиком из резины", ["резиновый", "резиновая", "резиновое", "резиновые"],
           R5, 0.0005, list(RUB_WHY),
           {"c": "Уплотнительное кольцо", "why": "из-за холода такие кольца не загерметизировали стык ускорителя, и в 1986 году разрушился «Челленджер»"},
           hint="Засчитывать предметы, которые целиком или почти целиком делают из резины (каучука): сапоги, мяч, шарик, шина, грелка, уплотнители. Материалы другой природы (пластик, силикон, поролон), выражения (резиновое время) и предметы, где резина лишь одна из составляющих, не засчитывать.",
           why=RUB_WHY,
           en={"text": "Name something that can be rubber", "note": "An object wholly or almost wholly made of rubber",
               "hint": "Count objects made wholly or almost wholly of rubber: boots, a ball, a balloon, a tyre, a hot-water bottle, seals. Other materials (plastic, silicone, foam), expressions (rubber time) and things where rubber is only one component do not count.",
               "strip": "rubber, the, a", "reject": ", ".join(EN_RUB_WHY), "why": EN_RUB_WHY,
               "golden": "in the cold such rings failed to seal the booster joint, and in 1986 Challenger broke apart"}),
    prompt("d19r6", "Назовите город на Волге", "На берегу Волги или её водохранилищ", ["город", "на волге"], R6, 0.0005,
           list(VOLGA_WHY),
           {"c": "Мышкин", "why": "по легенде, князь прилёг отдохнуть на берегу Волги, а мышь спасла его от подползающей змеи: в память об этом город назвали Мышкиным"},
           hint="Засчитывать города и малые города, стоящие на берегу Волги или её водохранилищ (Рыбинское, Угличское, Куйбышевское, Волгоградское и другие), в том числе Казань. Города на притоках (Москва, Пермь, Уфа) и вблизи Волги, но не на ней, не засчитывать.",
           why=VOLGA_WHY,
           en={"text": "Name a city on the Volga", "note": "On the bank of the Volga or its reservoirs",
               "hint": "Count cities and towns standing on the bank of the Volga or its reservoirs (Rybinsk, Uglich, Kuibyshev, Volgograd reservoirs and others), Kazan included. Cities on tributaries (Moscow, Perm, Ufa) and cities near the Volga but not on it do not count.",
               "strip": "city, town, the", "reject": ", ".join(EN_VOLGA_WHY), "why": EN_VOLGA_WHY,
               "golden": "by legend a prince lay down to rest on the Volga bank and a mouse saved him from a snake creeping up, and the town was named after the mouse"}),
    prompt("d19r7", "Назовите геометрическую фигуру", "Плоскую или объёмную", ["фигура", "геометрическая фигура"], R7, 0.0005,
           list(GEO_WHY),
           {"c": "Додекаэдр", "why": "Платон писал, что бог использовал пятый правильный многогранник для расстановки созвездий на небе"},
           hint="Засчитывать плоские и объёмные геометрические фигуры: многоугольники, круги и овалы, многогранники, тела вращения, а также точку, прямую, отрезок, луч и угол. Формулы, теоремы, числа и бытовые предметы не засчитывать.",
           why=GEO_WHY,
           en={"text": "Name a geometric figure", "note": "Flat or solid",
               "hint": "Count flat and solid geometric figures: polygons, circles and ovals, polyhedra, solids of revolution, and also a point, a line, a segment, a ray and an angle. Formulas, theorems, numbers and everyday objects do not count.",
               "strip": "figure, shape, the", "reject": ", ".join(EN_GEO_WHY), "why": EN_GEO_WHY,
               "golden": "Plato wrote that the god used this fifth regular solid for arranging the constellations on the whole heaven"}),
]

common = [
    prompt("d19c1", "Назовите то, что делают в последний день новогодних каникул", "", [], C1, 0.002, [],
           en={"text": "Name something people do on the last day of the New Year holidays"}),
    prompt("d19c2", "Назовите мультфильм «Союзмультфильма»", "", ["мультфильм", "мультик"], C2, 0.002, list(CART_WHY),
           hint="Засчитывать мультфильмы и мультсериалы, снятые на студии «Союзмультфильм» (с 1936 года и в современные годы), в том числе по названию главного героя (Чебурашка, Простоквашино). Мультфильмы других студий не засчитывать.",
           why=CART_WHY,
           en={"text": "Name a Soyuzmultfilm cartoon", "strip": "cartoon, the",
               "hint": "Count cartoons and animated series made at the Soyuzmultfilm studio (from 1936 to the present), also by the title character's name. Cartoons of other studios do not count.",
               "reject": ", ".join(EN_CART_WHY), "why": EN_CART_WHY}),
    prompt("d19c3", "Назовите то, что лежит в холодильнике", "", [], C3, 0.002, list(FRIDGE_WHY), why=FRIDGE_WHY,
           en={"text": "Name something that is in the fridge", "reject": ", ".join(EN_FRIDGE_WHY), "why": EN_FRIDGE_WHY}),
    prompt("d19c4", "Назовите блюдо из яиц", "", ["блюдо", "из яиц"], C4, 0.002, list(EGG_WHY),
           hint="Засчитывать блюда, где яйцо главный ингредиент или основа: яичница, омлет, варёные и запечённые яйца, шакшука, фриттата. Блюда, где яйцо лишь один из ингредиентов теста или салата (блины, торт, оливье), не засчитывать.",
           why=EGG_WHY,
           en={"text": "Name a dish made of eggs", "strip": "dish, eggs, the",
               "hint": "Count dishes where the egg is the main ingredient or base: fried eggs, omelette, boiled and baked eggs, shakshuka, frittata. Dishes where the egg is only one ingredient of a batter or salad (pancakes, cake, Olivier) do not count.",
               "reject": ", ".join(EN_EGG_WHY), "why": EN_EGG_WHY}),
    prompt("d19c5", "Назовите то, что бывает длинным", "", ["длинный", "длинная", "длинное", "длинные"], C5, 0.002, list(LONG_WHY),
           why=LONG_WHY, en={"text": "Name something that can be long", "strip": "long, the, a", "reject": ", ".join(EN_LONG_WHY), "why": EN_LONG_WHY}),
    prompt("d19c6", "Назовите песню Queen", "Название или строчка", ["песня", "песню"], C6, 0.002, list(QUEEN_WHY),
           hint="Засчитывать песни группы Queen (на английском, русской транслитерации или переводом названия) и узнаваемую строчку из припева. Сольные песни Фредди Меркьюри и Брайана Мэя, а также песни других групп не засчитывать.",
           why=QUEEN_WHY,
           en={"text": "Name a Queen song", "note": "Title or a line", "strip": "song, the",
               "hint": "Count songs by the band Queen (in English, Russian transliteration or a translated title) and a recognisable line from the chorus. Solo songs of Freddie Mercury and Brian May and songs of other bands do not count.",
               "reject": ", ".join(EN_QUEEN_WHY), "why": EN_QUEEN_WHY}),
    prompt("d19c7", "Назовите породу кошек", "", ["порода", "кошка", "кот"], C7, 0.002, list(CAT_WHY), why=CAT_WHY,
           hint="Засчитывать признанные породы домашних кошек, в том числе по краткому названию (британка, шотландка, перс). Породы собак, диких кошек и дворовых кошек без породы не засчитывать.",
           en={"text": "Name a cat breed", "strip": "breed, cat, the", "reject": ", ".join(EN_CAT_WHY), "why": EN_CAT_WHY,
               "hint": "Count recognised breeds of domestic cat, also by a short name (British, Scottish, Persian). Dog breeds, wild cats and cats without a breed do not count."}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 19, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day19.json (written by scripts/gen_day19.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
