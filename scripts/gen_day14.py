"""Generate content/days/day14.json and content/en/day14_en.txt (game day 14, 2027-01-03).

Usage (from the project folder):
    python scripts/gen_day14.py content/days/day14.json content/en/day14_en.txt
    python scripts/add_en.py content/days/day14.json content/en/day14_en.txt
    python scripts/verify_day.py content/days/day14.json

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


# ---------------- d14r1 strait ----------------
# Golden: ru.wikipedia.org/wiki/Пролив_Дрейка (read 2027-01-01): «ширина до 1120 км ... самым широким (из имеющих
# собственное название) проливом на Земле»; «также нередки волны высотой более 15 метров».
R1 = """
Босфор | | 0.2 | Bosphorus | bosporus
Гибралтарский | гибралтар | 0.17 | Strait of Gibraltar | gibraltar
Берингов | берингов пролив | 0.12 | Bering Strait | bering
Ла-Манш | ла манш, английский канал, па-де-кале | 0.08 | English Channel | la manche, the channel
Дарданеллы | геллеспонт | 0.07 | Dardanelles | hellespont
Магелланов | магеллана | 0.05 | Strait of Magellan | magellan
Керченский | керченский пролив | 0.04 | Kerch Strait | kerch
Татарский | | 0.02 | Strait of Tartary | tatar strait
Малаккский | малакка | 0.02 | Strait of Malacca | malacca
Ормузский | ормуз | 0.02 | Strait of Hormuz | hormuz
Лаперуза | ла перуза, пролив лаперуза | 0.015 | La Pérouse Strait | la perouse, soya strait
Зунд | эресунн, эресунд | 0.012 | Øresund | oresund, the sound
Баб-эль-Мандебский | баб эль мандеб, баб-эль-мандеб | 0.012 | Bab-el-Mandeb | bab el mandeb
Сангарский | цугару | 0.01 | Tsugaru Strait | tsugaru
Мессинский | мессина | 0.01 | Strait of Messina | messina
Мозамбикский | | 0.008 | Mozambique Channel | mozambique
Тайваньский | формозский | 0.008 | Taiwan Strait | formosa strait
Корейский | | 0.008 | Korea Strait | korean strait
Датский | | 0.008 | Denmark Strait |
Скагеррак | | 0.008 | Skagerrak |
Цусимский | цусима | 0.006 | Tsushima Strait | tsushima
Каттегат | | 0.006 | Kattegat |
Бонифачо | бонифачский | 0.006 | Strait of Bonifacio | bonifacio
Кука | пролив кука | 0.006 | Cook Strait | cook
Торресов | торреса | 0.006 | Torres Strait | torres
Бассов | басса | 0.006 | Bass Strait | bass
Флоридский | | 0.005 | Straits of Florida | florida strait
Гудзонов | гудзонов пролив | 0.004 | Hudson Strait | hudson
Карские Ворота | карские ворота | 0.004 | Kara Strait | kara gates
Невельского | пролив невельского | 0.004 | Nevelskoy Strait | nevelskoy
Большой Бельт | | 0.004 | Great Belt | storebaelt
Сунда | зондский | 0.004 | Sunda Strait | sunda
Вилькицкого | | 0.003 | Vilkitsky Strait | vilkitsky
Лонга | пролив лонга | 0.003 | Long Strait | long
Девисов | дэвисов | 0.003 | Davis Strait | davis
Макассарский | | 0.003 | Makassar Strait | makassar
Малый Бельт | | 0.003 | Little Belt | lillebaelt
Екатерины | пролив екатерины | 0.003 | Catherine Strait | ekaterina strait
Фриза | пролив фриза | 0.002 | Vries Strait | friza
Дрейка | пролив дрейка | 0.0024 | Drake Passage | drake
Кунаширский | | 0.002 | Kunashir Strait | kunashir
Юкатанский | | 0.002 | Yucatán Channel | yucatan channel
Ломбок | ломбокский | 0.002 | Lombok Strait | lombok
Югорский Шар | югорский шар | 0.0015 | Yugorsky Strait | yugorsky shar
Санкт-Георгия | пролив святого георгия | 0.0015 | St George's Channel | saint george's channel
Шокальского | | 0.0008 | Shokalsky Strait | shokalsky
Принца Уэльского | | 0.0006 | Prince of Wales Strait |
Гекате | | 0.0005 | Hecate Strait | hecate
Кабота | пролив кабота | 0.0005 | Cabot Strait | cabot
"""

# ---------------- d14r2 plural-only word ----------------
# Golden: ru.wikipedia.org/wiki/Каникулы (read 2027-01-01): «В Древнем Риме период летней жары, совпадавший с началом
# утренней видимости Сириуса, называвшегося Canicula ... dies caniculares, "собачьи дни"».
R2 = """
Ножницы | | 0.22 | Scissors | a pair of scissors
Брюки | штаны | 0.12 | Trousers | pants
Очки | | 0.1 | Glasses | spectacles
Сутки | | 0.08 | Twenty-four hours | day and night
Часы | | 0.06 | Clock | watch, watches
Джинсы | | 0.05 | Jeans |
Шахматы | | 0.04 | Chess |
Ворота | | 0.03 | Gate | gates
Весы | | 0.03 | Scales | weighing scales
Деньги | | 0.03 | Money |
Духи | | 0.02 | Perfume |
Щи | | 0.02 | Shchi (cabbage soup) | shchi
Сани | | 0.02 | Sleigh | sledge
Дрожжи | | 0.015 | Yeast |
Макароны | | 0.015 | Pasta | macaroni
Чернила | | 0.012 | Ink |
Похороны | | 0.012 | Funeral |
Именины | | 0.01 | Name day |
Шорты | | 0.01 | Shorts |
Колготки | | 0.01 | Tights |
Трусы | | 0.01 | Underpants |
Носилки | | 0.008 | Stretcher |
Счёты | счеты | 0.008 | Abacus |
Грабли | | 0.008 | Rake |
Вилы | | 0.008 | Pitchfork |
Качели | | 0.008 | Swing | swings
Опилки | | 0.006 | Sawdust |
Сливки | | 0.006 | Cream |
Обои | | 0.006 | Wallpaper |
Дрова | | 0.006 | Firewood |
Отруби | | 0.005 | Bran |
Консервы | | 0.005 | Tinned food | canned food
Щипцы | | 0.005 | Tongs |
Выборы | | 0.005 | Elections | election
Тиски | | 0.004 | Vice | vise
Клещи | | 0.004 | Pincers |
Финансы | | 0.004 | Finances |
Будни | | 0.004 | Weekdays |
Сумерки | | 0.004 | Twilight | dusk
Санки | | 0.003 | Toboggan |
Жмурки | | 0.003 | Blind man's buff |
Подмостки | | 0.003 | Scaffold |
Лохмотья | | 0.003 | Rags |
Поминки | | 0.003 | Wake |
Ясли | | 0.003 | Crèche | creche, nursery
Крестины | | 0.002 | Christening |
Бега | | 0.002 | Horse races |
Гусли | | 0.002 | Gusli |
Чаевые | | 0.002 | Tips | gratuity
Каникулы | | 0.0024 | Holidays | school holidays, vacation
Потёмки | потемки | 0.0015 | Darkness |
Сени | | 0.0012 | Entryway |
Козни | | 0.0012 | Machinations | schemes
Ходули | | 0.0008 | Stilts |
Кулисы | | 0.0008 | Wings (stage) | backstage
Останки | | 0.0006 | Remains |
Харчи | | 0.0006 | Grub |
Дебри | | 0.0005 | Thicket |
Нары | | 0.0005 | Plank bed |
Хоромы | | 0.0004 | Mansion |
"""

# ---------------- d14r3 Tolstoy ----------------
# Golden: ru.wikipedia.org/wiki/Хаджи-Мурат_(повесть) (read 2027-01-01): «написанная в конце 1890-х -- начале 1900-х
# и опубликованная в 1912 году, после смерти писателя».
R3 = """
Война и мир | | 0.22 | War and Peace |
Анна Каренина | | 0.2 | Anna Karenina |
Воскресение | | 0.05 | Resurrection |
Детство | отрочество, юность | 0.04 | Childhood |
Кавказский пленник | | 0.04 | A Prisoner of the Caucasus | prisoner of the caucasus
Смерть Ивана Ильича | | 0.04 | The Death of Ivan Ilyich | death of ivan ilyich
Крейцерова соната | | 0.03 | The Kreutzer Sonata | kreutzer sonata
Филипок | | 0.03 | Filipok | philip
Три медведя | | 0.03 | The Three Bears |
Косточка | | 0.02 | The Pit | the stone
Севастопольские рассказы | | 0.02 | Sevastopol Sketches | sevastopol stories
Лев и собачка | | 0.015 | The Lion and the Dog |
Акула | | 0.015 | The Shark |
Казаки | | 0.015 | The Cossacks | cossacks
После бала | | 0.012 | After the Ball |
Много ли человеку земли нужно | сколько человеку земли нужно | 0.012 | How Much Land Does a Man Need | how much land does a man need
Прыжок | | 0.012 | The Jump |
Чем люди живы | | 0.01 | What Men Live By | what men live by
Липунюшка | | 0.01 | Lipunyushka |
Хозяин и работник | | 0.008 | Master and Man |
Холстомер | | 0.008 | Kholstomer | strider
Булька | | 0.006 | Bulka |
Отец Сергий | | 0.006 | Father Sergius |
Власть тьмы | | 0.006 | The Power of Darkness |
Живой труп | | 0.005 | The Living Corpse |
Бог правду видит, да не скоро скажет | бог правду видит | 0.005 | God Sees the Truth, But Waits |
Плоды просвещения | | 0.004 | The Fruits of Enlightenment |
Фальшивый купон | | 0.004 | The Forged Coupon |
Азбука | | 0.004 | The Alphabet Book | abc book
Котёнок | котенок | 0.004 | The Kitten |
Утро помещика | | 0.003 | A Landowner's Morning |
Метель | | 0.003 | The Snowstorm |
Рубка леса | | 0.003 | The Wood-Felling |
Два гусара | | 0.003 | Two Hussars |
Семейное счастие | семейное счастье | 0.003 | Family Happiness |
Дьявол | | 0.003 | The Devil |
Три смерти | | 0.003 | Three Deaths |
Поликушка | | 0.003 | Polikushka |
Алёша Горшок | алеша горшок | 0.003 | Alyosha the Pot |
Хаджи-Мурат | хаджи мурат | 0.0024 | Hadji Murat | hadji murad
Как мужик гусей делил | | 0.002 | How the Peasant Divided the Geese |
Люцерн | | 0.002 | Lucerne |
Набег | | 0.002 | The Raid |
Два старика | | 0.002 | The Two Old Men |
Исповедь | | 0.002 | A Confession | confession
Что такое искусство | что такое искусство? | 0.0015 | What Is Art |
Царство Божие внутри вас | | 0.0012 | The Kingdom of God Is Within You |
Дневник | | 0.001 | Diary |
В чём моя вера | в чем моя вера | 0.0008 | What I Believe |
Русские книги для чтения | | 0.0008 | Russian Readers |
Путь жизни | | 0.0005 | The Path of Life |
Святочная ночь | | 0.0005 | Christmas Night |
Нет в мире виноватых | | 0.0005 | No One to Blame |
"""

# ---------------- d14r4 venomous animal ----------------
# Golden: en.wikipedia.org/wiki/Platypus (read 2027-01-01): «one of the few species of venomous mammals, as the male
# platypus has a spur on each hind foot».
R4 = """
Гадюка | гадюка обыкновенная | 0.22 | Viper | adder
Кобра | королевская кобра | 0.12 | Cobra | king cobra
Змея | | 0.07 | Snake |
Скорпион | | 0.06 | Scorpion |
Каракурт | | 0.04 | Karakurt | steppe widow
Чёрная вдова | черная вдова | 0.04 | Black widow |
Тарантул | | 0.03 | Tarantula |
Гремучая змея | гремучник | 0.03 | Rattlesnake |
Чёрная мамба | черная мамба, мамба | 0.03 | Black mamba | mamba
Медуза | | 0.03 | Jellyfish |
Фугу | рыба фугу, рыба-фугу | 0.03 | Pufferfish | fugu, blowfish
Древолаз | лягушка древолаз, ядовитая лягушка | 0.025 | Poison dart frog | poison frog
Пчела | | 0.02 | Bee |
Оса | | 0.02 | Wasp |
Гюрза | | 0.02 | Levantine viper | gyurza
Эфа | | 0.02 | Saw-scaled viper | echis
Шершень | | 0.012 | Hornet |
Щитомордник | | 0.01 | Pit viper |
Тайпан | | 0.01 | Taipan |
Сколопендра | | 0.01 | Centipede | scolopendra
Скат | хвостокол, скат хвостокол | 0.01 | Stingray | ray
Саламандра | | 0.008 | Salamander |
Жаба ага | ага, жаба | 0.008 | Cane toad | toad
Морская оса | | 0.008 | Box jellyfish | sea wasp
Португальский кораблик | физалия | 0.008 | Portuguese man o' war | man o' war
Рыба-камень | рыба камень | 0.006 | Stonefish |
Синекольчатый осьминог | | 0.006 | Blue-ringed octopus |
Аспид | | 0.005 | Asp |
Ядозуб | | 0.005 | Gila monster |
Комодский варан | варан | 0.004 | Komodo dragon | komodo
Бразильский странствующий паук | странствующий паук | 0.004 | Brazilian wandering spider | banana spider
Крылатка | рыба-зебра | 0.004 | Lionfish |
Конус | морская улитка конус | 0.004 | Cone snail |
Паук-отшельник | отшельник | 0.003 | Recluse spider | brown recluse
Морская змея | | 0.003 | Sea snake |
Листолаз | золотой листолаз | 0.003 | Golden poison frog |
Муравей-пуля | пуля | 0.003 | Bullet ant |
Сидней воронкообразный паук | воронковый паук | 0.002 | Sydney funnel-web spider | funnel-web spider
Утконос | | 0.0024 | Platypus |
Жук-нарывник | нарывник, шпанская мушка | 0.001 | Blister beetle |
Щелезуб | | 0.0008 | Solenodon |
Медленный лори | лори | 0.0008 | Slow loris |
Питоху | птица питоху | 0.0006 | Pitohui | hooded pitohui
Водяная землеройка | землеройка | 0.0005 | Water shrew | shrew
"""

# ---------------- d14r5 has teeth ----------------
# Golden: en.wikipedia.org/wiki/Postage_stamp_separation (read 2027-01-01): «a stamp's perforations are also called
# its "teeth" or "perfs"»; «In 1848 Archer patented his perforation machine» (Henry Archer; patent dated May 23, 1849).
R5 = """
Шестерёнка | шестеренка, шестерня, зубчатое колесо, зубчатая передача | 0.2 | Gear | cog, cogwheel
Пила | циркулярная пила, ножовка | 0.17 | Saw | handsaw, circular saw
Расчёска | расческа, гребень, гребешок | 0.1 | Comb |
Вилка | | 0.07 | Fork |
Молния | застёжка молния, застежка молния | 0.06 | Zipper | zip
Ключ | | 0.04 | Key |
Грабли | | 0.04 | Rake |
Кремлёвская стена | кремлевская стена, кремль | 0.03 | Kremlin wall | kremlin
Крепостная стена | замок, крепость, крепостная башня | 0.03 | Castle wall | castle, fortress
Бензопила | цепная пила | 0.02 | Chainsaw |
Корона | | 0.02 | Crown |
Нож | хлебный нож | 0.01 | Bread knife | knife
Звёздочка | звездочка, цепь велосипеда, велосипед | 0.01 | Sprocket | bicycle chain, chain
Часы | часовой механизм | 0.01 | Clock mechanism | watch, clock
Вилы | | 0.008 | Pitchfork |
Ковш экскаватора | экскаватор | 0.008 | Excavator bucket | excavator
Цепь | | 0.006 | Chain |
Зубчатая рейка | рейка | 0.004 | Rack | gear rack
Борона | | 0.004 | Harrow |
Редуктор | | 0.004 | Reducer | gearbox
Капкан | | 0.004 | Trap | bear trap
Разводной ключ | | 0.003 | Adjustable wrench |
Ремень ГРМ | ремень грм, зубчатый ремень | 0.003 | Timing belt |
Рыболовный крючок | крючок | 0.003 | Fish hook | hook
Зигзагообразные ножницы | ножницы зигзаг, ножницы | 0.003 | Pinking shears |
Храповик | храповой механизм | 0.002 | Ratchet |
Почтовая марка | марка | 0.0024 | Postage stamp | stamp
Трещотка | | 0.001 | Rattle |
Гурт монеты | монета, гурт | 0.0008 | Coin edge | coin
Коронка бура | бур | 0.001 | Drill bit |
Скалка с зубцами | ролик для теста | 0.0008 | Pastry wheel |
Рубанок | | 0.0005 | Plane |
Гребёнка | гребенка | 0.0005 | Hackle |
"""

# ---------------- d14r6 Eurovision winner ----------------
# Golden: en.wikipedia.org/wiki/Eurovision_Song_Contest_1969 (read 2027-01-01): «the first time that the contest
# resulted in a tie for first place, with the four entries each gaining 18 votes»; Lulu, "Boom Bang-a-Bang", UK;
# «a tiebreaker rule ... was adopted for the first time in the 1970 contest».
R6 = """
Джамала | 1944 | 0.22 | Jamala | 1944
Кончита Вурст | кончита, вурст | 0.13 | Conchita Wurst | conchita
Дима Билан | билан, believe | 0.07 | Dima Bilan | bilan, believe
ABBA | абба, ваттерлоо | 0.06 | ABBA | waterloo
Måneskin | манескин, мотор, maneskin | 0.05 | Måneskin | maneskin
Руслана | дикие танцы | 0.03 | Ruslana | wild dances
Калуш | kalush, калуш оркестра, stefania | 0.03 | Kalush Orchestra | kalush, stefania
Александр Рыбак | рыбак, fairytale | 0.03 | Alexander Rybak | rybak, fairytale
Lordi | лорди | 0.03 | Lordi | hard rock hallelujah
Немо | nemo, the code | 0.03 | Nemo | the code
Селин Дион | селин дион | 0.03 | Céline Dion | celine dion
Лорин | loreen, tattoo | 0.03 | Loreen | tattoo
Нетта | toy | 0.02 | Netta | toy
Лена | лена майер-ландрут, лена мейер-ландрут, satellite | 0.018 | Lena | lena meyer-landrut, satellite
Монс Сельмерлёв | мунс зельмерлёв, heroes | 0.02 | Måns Zelmerlöw | mans zelmerlow, heroes
Дункан Лоренс | duncan laurence, arcade | 0.015 | Duncan Laurence | arcade
Эммили де Форест | only teardrops | 0.012 | Emmelie de Forest | only teardrops
Марија Шерифович | мария шерифович | 0.01 | Marija Šerifović | marija serifovic
Елена Папаризу | helena paparizou | 0.01 | Helena Paparizou | my number one
Сальвадор Собрал | salvador sobral | 0.01 | Salvador Sobral | amar pelos dois
Джонни Логан | johnny logan | 0.008 | Johnny Logan | hold me now
Эль и Никки | ell and nikki, running scared | 0.008 | Ell & Nikki | running scared
JJ | дж дж, wasted love | 0.008 | JJ | wasted love
Сертаб Эренер | sertab erener | 0.005 | Sertab Erener | every way that i can
Дана Интернэшнл | дана интернешнл | 0.005 | Dana International | diva
Katrina and the Waves | катрина энд зе вейвс, love shine a light | 0.005 | Katrina and the Waves | love shine a light
Bucks Fizz | баксфизз, making your mind up | 0.004 | Bucks Fizz | making your mind up
Сэнди Шоу | sandie shaw, puppet on a string | 0.004 | Sandie Shaw | puppet on a string
Франс Галль | france gall | 0.004 | France Gall |
Тото Кутуньо | toto cutugno, insieme | 0.003 | Toto Cutugno | insieme
Brotherhood of Man | бразерхуд оф мэн | 0.003 | Brotherhood of Man | save your kisses for me
Карола | carola, fångad av en stormvind | 0.002 | Carola |
Удо Юргенс | udo jürgens | 0.002 | Udo Jürgens | udo jurgens
Lulu | лулу, boom bang a bang, бум бэнг э бэнг | 0.0024 | Lulu | boom bang-a-bang
Олсен Бразерс | olsen brothers | 0.0015 | Olsen Brothers | fly on the wings of love
Линда Мартин | linda martin | 0.001 | Linda Martin |
Пол Харрингтон | paul harrington | 0.001 | Paul Harrington |
Николь | ники, nicole, ein bisschen frieden | 0.001 | Nicole | a little peace
Изхар Коэн | izhar cohen | 0.001 | Izhar Cohen |
Гали Атари | gali atari, milk and honey | 0.001 | Gali Atari | milk and honey
Дана | dana, all kinds of everything | 0.001 | Dana | all kinds of everything
Мари Н | marie n | 0.001 | Marie N | i wanna
Танель Падар и Дэйв Бентон | танель падар, дэйв бентон, tanel padar | 0.0008 | Tanel Padar & Dave Benton | everybody
Лис Ассиа | lys assia | 0.0008 | Lys Assia | refrain
Вики Леандрос | vicky leandros | 0.0008 | Vicky Leandros | apres toi
Фрида Боккара | frida boccara | 0.0008 | Frida Boccara | un jour un enfant
Саломе | salome | 0.0008 | Salomé | vivo cantando
Массиэль | massiel | 0.0008 | Massiel | la la la
Сандра Ким | sandra kim | 0.0006 | Sandra Kim | j'aime la vie
Жан-Клод Паскаль | jean-claude pascal | 0.0005 | Jean-Claude Pascal | nous les amoureux
"""

# ---------------- d14r7 Russian city in chronicles before 1200 ----------------
# Golden: ru.wikipedia.org/wiki/Белозерск (read 2027-01-01): «Впервые город Белоозеро упомянут в "ПВЛ" под 862 годом»;
# «В 1363--1364 годах Белозерск был заново основан на новом месте -- на 17 километров западнее».
R7 = """
Москва | | 0.2 | Moscow |
Великий Новгород | новгород | 0.18 | Veliky Novgorod | novgorod
Владимир | | 0.08 | Vladimir |
Смоленск | | 0.07 | Smolensk |
Псков | | 0.07 | Pskov |
Ростов Великий | ростов ярославский | 0.05 | Rostov Veliky | rostov the great
Суздаль | | 0.05 | Suzdal |
Ярославль | | 0.05 | Yaroslavl |
Рязань | | 0.04 | Ryazan |
Муром | | 0.03 | Murom |
Тверь | | 0.03 | Tver |
Курск | | 0.025 | Kursk |
Брянск | | 0.02 | Bryansk |
Старая Ладога | ладога | 0.02 | Staraya Ladoga | ladoga
Тула | | 0.008 | Tula |
Переславль-Залесский | переславль залесский, переславль | 0.008 | Pereslavl-Zalessky | pereslavl
Дмитров | | 0.008 | Dmitrov |
Углич | | 0.008 | Uglich |
Звенигород | | 0.006 | Zvenigorod |
Коломна | | 0.006 | Kolomna |
Елец | | 0.006 | Yelets | yelets
Торжок | | 0.005 | Torzhok |
Воронеж | | 0.004 | Voronezh |
Старая Русса | | 0.004 | Staraya Russa |
Великие Луки | | 0.004 | Velikiye Luki |
Козельск | | 0.004 | Kozelsk |
Юрьев-Польский | юрьев польский | 0.003 | Yuryev-Polsky |
Городец | | 0.003 | Gorodets |
Изборск | | 0.003 | Izborsk |
Тмутаракань | | 0.002 | Tmutarakan |
Белозерск | белоозеро, белое озеро | 0.0024 | Belozersk | beloozero
Карачев | | 0.002 | Karachev |
Мценск | | 0.0015 | Mtsensk |
"""

# ---------------- common ----------------
C1 = """
Спят | спать, сон, отсыпаются, дремлют, спит | 0.25 | Sleep | sleeping, nap
Пьют чай | чай, чаёвничают, чаевничают, пить чай | 0.16 | Drink tea | tea
Смотрят в окно | окно, смотреть в окно | 0.1 | Look out of the window | window
Едят | кушают, еда, перекусывают, жуют, курицу едят | 0.08 | Eat | food, snack
Читают | читать, книга, книги | 0.08 | Read | reading, books
Общаются | разговаривают, болтают, беседуют | 0.05 | Chat | talk, talking
Знакомятся | знакомство, заводят знакомства | 0.02 | Make new friends | meet people
Играют в карты | карты, играют в дурака, дурак | 0.04 | Play cards | cards
Слушают музыку | музыка, музыку | 0.03 | Listen to music | music
Смотрят фильмы | фильмы, сериалы, смотрят сериалы, кино | 0.03 | Watch films | movies, series
Сидят в телефоне | телефон, играют в телефоне, листают ленту | 0.025 | Use the phone | phone, scroll
Пьют алкоголь | пьют, выпивают, пьют водку, пиво | 0.02 | Drink alcohol | drink, beer
Разгадывают кроссворды | кроссворды, сканворды | 0.015 | Do crosswords | crosswords
Играют в шахматы | шахматы | 0.01 | Play chess | chess
Ходят в вагон-ресторан | вагон ресторан, ресторан | 0.01 | Go to the dining car | dining car
Гуляют по станциям | выходят на перрон, прогуливаются, перрон | 0.01 | Walk on the platform | platform
Едят лапшу быстрого приготовления | дошик, доширак, лапша | 0.008 | Eat instant noodles | noodles
Играют в домино | домино, нарды | 0.008 | Play dominoes | dominoes, backgammon
Курят в тамбуре | курят, тамбур | 0.008 | Smoke in the vestibule | smoke
Работают | работа, ноутбук | 0.006 | Work | laptop
Покупают у торговцев | торговцы, покупают еду на станциях | 0.006 | Buy from vendors | vendors
Поют песни | поют, песни | 0.005 | Sing songs | sing
Играют на гитаре | гитара | 0.005 | Play the guitar | guitar
Ждут станцию | ждут прибытия, считают часы | 0.004 | Wait for the station | count the hours
Размышляют | думают, философствуют, мечтают | 0.003 | Think | daydream, philosophise
Рисуют | пишут, пишут письма, рисовать | 0.003 | Draw | write
"""

C2 = """
Ворона и Лисица | ворона и лиса, лиса и ворона | 0.3 | The Crow and the Fox | the fox and the crow
Стрекоза и Муравей | стрекоза и муравей | 0.18 | The Dragonfly and the Ant |
Квартет | | 0.08 | The Quartet |
Лебедь, Рак и Щука | лебедь рак и щука, лебедь щука и рак | 0.08 | The Swan, the Pike and the Crab | swan crab and pike
Мартышка и очки | мартышка и очки | 0.05 | The Monkey and the Spectacles | monkey and glasses
Слон и Моська | слон и моська | 0.05 | The Elephant and the Pug |
Волк и Ягнёнок | волк и ягненок | 0.04 | The Wolf and the Lamb |
Лисица и виноград | лиса и виноград | 0.04 | The Fox and the Grapes |
Тришкин кафтан | | 0.04 | Trishka's Caftan |
Демьянова уха | | 0.03 | Demyan's Fish Soup |
Кукушка и Петух | | 0.02 | The Cuckoo and the Rooster |
Волк на псарне | | 0.02 | The Wolf in the Kennel |
Ларчик | | 0.02 | The Casket |
Зеркало и Обезьяна | зеркало и обезьяна | 0.015 | The Mirror and the Monkey |
Свинья под дубом | | 0.015 | The Pig under the Oak |
Осёл и Соловей | осел и соловей | 0.015 | The Donkey and the Nightingale |
Петух и жемчужное зерно | | 0.015 | The Rooster and the Pearl |
Кот и Повар | | 0.01 | The Cat and the Cook |
Волк и Журавль | | 0.01 | The Wolf and the Crane |
Гуси | | 0.01 | The Geese |
Щука и Кот | | 0.008 | The Pike and the Cat |
Чиж и Голубь | | 0.008 | The Siskin and the Dove |
Пустынник и Медведь | | 0.008 | The Hermit and the Bear |
Лев на ловле | | 0.006 | The Lion Hunting |
Паук и Пчела | | 0.004 | The Spider and the Bee |
Пестрые овцы | | 0.004 | The Motley Sheep |
Мор зверей | | 0.004 | The Plague of the Beasts |
Две бочки | | 0.003 | Two Barrels |
Орёл и Паук | орел и паук | 0.003 | The Eagle and the Spider |
Лев и Барс | | 0.003 | The Lion and the Leopard |
Слон на воеводстве | | 0.003 | The Elephant as Governor |
Листы и Корни | | 0.003 | The Leaves and the Roots |
Сочинитель и Разбойник | | 0.003 | The Writer and the Robber |
Огородник и Философ | | 0.002 | The Gardener and the Philosopher |
"""

C3 = """
Пластырь | лейкопластырь | 0.14 | Plaster | band-aid, sticking plaster
Бинт | бинты | 0.13 | Bandage | gauze
Йод | | 0.1 | Iodine |
Зелёнка | зеленка, бриллиантовый зелёный, зелёнка | 0.09 | Brilliant green | antiseptic green
Перекись водорода | перекись | 0.08 | Hydrogen peroxide | peroxide
Активированный уголь | уголь | 0.06 | Activated charcoal | charcoal
Парацетамол | | 0.04 | Paracetamol |
Термометр | градусник | 0.035 | Thermometer |
Вата | | 0.03 | Cotton wool |
Но-шпа | но шпа, дротаверин | 0.025 | No-Shpa | drotaverine
Аспирин | | 0.02 | Aspirin |
Валидол | | 0.02 | Validol |
Цитрамон | | 0.02 | Citramon |
Анальгин | | 0.02 | Analgin | metamizole
Нурофен | ибупрофен | 0.03 | Ibuprofen | nurofen
Корвалол | валокордин | 0.02 | Corvalol |
Нашатырный спирт | нашатырь | 0.02 | Ammonia solution | smelling salts
Жгут | | 0.015 | Tourniquet |
Смекта | | 0.015 | Smecta |
Мезим | | 0.01 | Mezym |
Левомеколь | | 0.01 | Levomekol |
Капли в нос | нафтизин, називин, капли в нос | 0.01 | Nasal drops | nasal spray
Ножницы | | 0.01 | Scissors |
Медицинский спирт | спирт | 0.01 | Medical alcohol | rubbing alcohol
Супрастин | | 0.01 | Suprastin | antihistamine
Хлоргексидин | мирамистин | 0.008 | Chlorhexidine | miramistin
Марганцовка | перманганат калия | 0.008 | Potassium permanganate |
Пантенол | | 0.006 | Panthenol |
Фурацилин | | 0.006 | Furacilin |
Энтеросгель | | 0.005 | Enterosgel |
Лоратадин | | 0.005 | Loratadine |
Тонометр | | 0.003 | Blood pressure monitor | tonometer
Глицин | | 0.003 | Glycine |
"""

C4 = """
Борщ | | 0.3 | Borscht | borsch
Щи | | 0.12 | Shchi | cabbage soup
Солянка | | 0.07 | Solyanka |
Уха | | 0.06 | Ukha | fish soup
Куриный суп | куриный, куриный бульон, куриная лапша, суп с лапшой | 0.05 | Chicken soup | chicken noodle soup
Харчо | | 0.05 | Kharcho |
Гороховый | гороховый суп | 0.05 | Pea soup |
Грибной | грибной суп | 0.04 | Mushroom soup |
Окрошка | | 0.04 | Okroshka | cold kvass soup
Рассольник | | 0.03 | Rassolnik |
Сырный | сырный суп | 0.03 | Cheese soup |
Минестроне | | 0.02 | Minestrone |
Том ям | | 0.02 | Tom yum |
Крем-суп | крем суп, суп-пюре, суп пюре | 0.03 | Cream soup | puree soup
Фасолевый | фасолевый суп | 0.02 | Bean soup |
Луковый | луковый суп, французский луковый | 0.02 | Onion soup | french onion soup
Суп с фрикадельками | фрикадельковый | 0.02 | Meatball soup |
Лагман | | 0.015 | Lagman |
Гаспачо | | 0.015 | Gazpacho |
Рамен | | 0.015 | Ramen |
Овощной | овощной суп | 0.015 | Vegetable soup |
Тыквенный | тыквенный суп | 0.015 | Pumpkin soup |
Свекольник | | 0.012 | Beetroot soup |
Мисо | мисо суп | 0.012 | Miso soup | miso
Чечевичный | чечевичный суп | 0.012 | Lentil soup |
Картофельный | картофельный суп | 0.01 | Potato soup |
Вермишелевый | вермишелевый суп | 0.01 | Vermicelli soup |
Бульон | | 0.008 | Broth | bouillon
Шурпа | | 0.008 | Shurpa |
Молочный суп | молочный | 0.008 | Milk soup |
Похлёбка | похлебка | 0.004 | Stew | pottage
Буйабес | | 0.003 | Bouillabaisse |
Ботвинья | | 0.003 | Botvinya |
Тюря | | 0.003 | Tyurya |
Чаудер | | 0.003 | Chowder |
Пити | | 0.003 | Piti |
"""

C5 = """
Дом | домик, избушка, изба | 0.18 | House | cabin, home
Стол | | 0.12 | Table |
Стул | | 0.1 | Chair |
Забор | | 0.07 | Fence |
Пол | паркет | 0.06 | Floor | parquet
Ложка | | 0.05 | Spoon |
Дверь | | 0.05 | Door |
Шкаф | | 0.04 | Wardrobe | cupboard
Мебель | | 0.04 | Furniture |
Мост | | 0.03 | Bridge |
Кровать | | 0.03 | Bed |
Игрушка | игрушки | 0.03 | Toy |
Буратино | | 0.03 | Pinocchio | buratino
Бочка | | 0.025 | Barrel |
Окно | рама | 0.02 | Window | frame
Лодка | | 0.02 | Boat |
Лестница | | 0.015 | Ladder | stairs
Скамейка | лавка, лавочка | 0.02 | Bench |
Ящик | | 0.02 | Box | crate
Доска | | 0.02 | Plank | board
Церковь | | 0.008 | Church |
Троянский конь | конь | 0.01 | Trojan horse | horse
Сруб | | 0.01 | Log cabin |
Карандаш | | 0.01 | Pencil |
Гроб | | 0.01 | Coffin |
Палка | | 0.01 | Stick |
Рубль | | 0.01 | Rouble | ruble
Бревно | | 0.008 | Log |
Бита | | 0.008 | Bat |
Крыльцо | | 0.008 | Porch |
Сарай | | 0.008 | Shed |
Кресло | | 0.008 | Armchair |
Кукла | | 0.008 | Doll |
Шахматы | | 0.006 | Chess set |
Тарелка | | 0.005 | Plate |
Колесо | | 0.005 | Wheel |
Клюшка | | 0.003 | Club |
"""

C6 = """
Мамма миа | mamma mia, мамма миа! | 0.1 | Mamma Mia! |
Чикаго | | 0.08 | Chicago |
Кошки | | 0.08 | Cats |
Призрак оперы | фантом оперы | 0.08 | The Phantom of the Opera |
Нотр-Дам де Пари | нотр дам де пари, собор парижской богоматери | 0.07 | Notre-Dame de Paris |
Звуки музыки | | 0.05 | The Sound of Music |
Отверженные | | 0.05 | Les Misérables | les miserables
Юнона и Авось | юнона и авось | 0.04 | Juno and Avos |
Моя прекрасная леди | | 0.04 | My Fair Lady |
Король Лев | | 0.04 | The Lion King |
Ромео и Джульетта | | 0.04 | Romeo and Juliet |
Ла-Ла Ленд | ла ла ленд | 0.03 | La La Land |
Вестсайдская история | вест сайд стори, вестсайдская | 0.03 | West Side Story |
Иисус Христос суперзвезда | суперзвезда | 0.03 | Jesus Christ Superstar |
Бал вампиров | | 0.03 | Dance of the Vampires |
Метро | | 0.03 | Metro |
Мулен Руж | мулен руж | 0.025 | Moulin Rouge! |
Скрипач на крыше | | 0.02 | Fiddler on the Roof |
Гамильтон | | 0.02 | Hamilton |
Злая | wicked, ведьма | 0.02 | Wicked |
Норд-Ост | норд ост | 0.02 | Nord-Ost |
Эвита | | 0.015 | Evita |
Бриолин | | 0.015 | Grease |
Красавица и чудовище | | 0.015 | Beauty and the Beast |
Смешная девчонка | | 0.01 | Funny Girl |
Кабаре | | 0.01 | Cabaret |
Мэри Поппинс | | 0.01 | Mary Poppins |
Три мушкетёра | три мушкетера | 0.01 | The Three Musketeers |
Хэллоу, Долли | хелло долли, хэлло долли | 0.008 | Hello, Dolly! |
Оливер | оливер! | 0.008 | Oliver! |
Книга мормона | | 0.008 | The Book of Mormon |
Аида | | 0.008 | Aida |
Граф Орлов | | 0.005 | Count Orlov |
Монте-Кристо | монте кристо | 0.005 | Monte Cristo |
Волосы | | 0.005 | Hair |
Оклахома | оклахома! | 0.004 | Oklahoma! |
Зорро | | 0.003 | Zorro |
Шахматы | | 0.003 | Chess |
Целуй меня, Кэт | целуй меня кэт | 0.003 | Kiss Me, Kate |
"""

C7 = """
Мяч | мячик | 0.18 | Ball |
Гантели | гантеля | 0.1 | Dumbbells | dumbbell
Скакалка | | 0.08 | Skipping rope | jump rope
Штанга | | 0.06 | Barbell |
Ракетка | | 0.06 | Racket | racquet
Клюшка | | 0.05 | Hockey stick | stick
Коньки | | 0.05 | Skates |
Лыжи | | 0.05 | Skis |
Гиря | | 0.04 | Kettlebell |
Шайба | | 0.03 | Puck |
Боксёрские перчатки | боксерские перчатки, перчатки | 0.03 | Boxing gloves | gloves
Обруч | хула-хуп, хулахуп | 0.03 | Hoop | hula hoop
Эспандер | | 0.02 | Resistance band | expander
Велосипед | | 0.02 | Bicycle | bike
Бита | | 0.02 | Bat |
Боксёрская груша | боксерская груша, груша | 0.02 | Punching bag | boxing bag
Коврик | коврик для йоги | 0.015 | Yoga mat | mat
Фитбол | | 0.012 | Fitness ball | swiss ball
Турник | перекладина | 0.01 | Pull-up bar | horizontal bar
Сетка | | 0.01 | Net |
Ворота | | 0.01 | Goal |
Лук | | 0.01 | Bow |
Шлем | | 0.01 | Helmet |
Канат | | 0.01 | Rope |
Сноуборд | | 0.01 | Snowboard |
Лыжные палки | палки | 0.01 | Ski poles |
Шест | | 0.008 | Pole |
Брусья | | 0.008 | Parallel bars |
Гимнастический мат | мат | 0.008 | Gym mat |
Свисток | | 0.008 | Whistle |
Гимнастический конь | конь | 0.006 | Pommel horse | vault horse
Ядро | | 0.006 | Shot |
Секундомер | | 0.005 | Stopwatch |
Кегли | | 0.005 | Skittles | bowling pins
Копьё | копье | 0.004 | Javelin |
Диск | | 0.004 | Discus |
Молот | | 0.004 | Hammer |
Дротик | дротики | 0.004 | Dart |
Волан | воланчик | 0.004 | Shuttlecock |
Баскетбольное кольцо | кольцо | 0.004 | Basketball hoop |
Степ-платформа | степ | 0.003 | Step platform |
"""

# ---------------- rejects ----------------
STRAIT_WHY = {
    "суэцкий канал": "это искусственный канал, а не пролив",
    "панамский канал": "это искусственный канал, а не пролив",
    "азовское море": "это море, а задание про пролив",
    "ладожское озеро": "это озеро",
    "мыс горн": "это мыс, а не пролив",
    "финский залив": "это залив, а не пролив",
    "днепр": "это река",
}
EN_STRAIT_WHY = {
    "suez canal": "it is an artificial canal, not a strait", "panama canal": "it is an artificial canal, not a strait",
    "sea of azov": "it is a sea, and the task asks for a strait", "lake ladoga": "it is a lake",
    "cape horn": "it is a cape, not a strait", "gulf of finland": "it is a gulf, not a strait",
}
PLURAL_WHY = {
    "книги": "у этого слова есть единственное число",
    "окна": "у этого слова есть единственное число",
    "руки": "у этого слова есть единственное число",
    "столы": "у этого слова есть единственное число",
    "дома": "у этого слова есть единственное число",
}
EN_PLURAL_WHY = {
    "books": "this word has a singular", "windows": "this word has a singular", "hands": "this word has a singular",
    "tables": "this word has a singular", "houses": "this word has a singular",
}
TOLSTOY_WHY = {
    "братья карамазовы": "автор: Фёдор Достоевский",
    "хождение по мукам": "автор: Алексей Николаевич Толстой, а не Лев",
    "золотой ключик": "автор: Алексей Николаевич Толстой, а не Лев",
    "аэлита": "автор: Алексей Николаевич Толстой, а не Лев",
    "петр первый": "автор: Алексей Николаевич Толстой, а не Лев",
    "евгений онегин": "автор: Александр Пушкин",
    "обломов": "автор: Иван Гончаров",
}
EN_TOLSTOY_WHY = {
    "the brothers karamazov": "by Fyodor Dostoevsky", "road to calvary": "by Alexei N. Tolstoy, not Leo",
    "the golden key": "by Alexei N. Tolstoy, not Leo", "aelita": "by Alexei N. Tolstoy, not Leo",
    "peter the first": "by Alexei N. Tolstoy, not Leo", "eugene onegin": "by Alexander Pushkin",
    "oblomov": "by Ivan Goncharov",
}
VENOM_WHY = {
    "уж": "неядовитая змея",
    "удав": "неядовитая змея, душит",
    "питон": "неядовитая змея, душит",
    "медянка": "неядовитая змея",
    "акула": "опасна, но не ядовита",
    "крокодил": "опасен, но не ядовит",
    "медведь": "опасен, но не ядовит",
    "волк": "опасен, но не ядовит",
}
EN_VENOM_WHY = {
    "grass snake": "a non-venomous snake", "boa": "a non-venomous snake, it squeezes",
    "python": "a non-venomous snake, it squeezes", "shark": "dangerous, but not venomous",
    "crocodile": "dangerous, but not venomous", "bear": "dangerous, but not venomous", "wolf": "dangerous, but not venomous",
}
TEETH_WHY = {
    "акула": "это живое существо, а задание про предмет",
    "крокодил": "это живое существо, а задание про предмет",
    "волк": "это живое существо, а задание про предмет",
    "зубная щётка": "у щётки нет зубьев или зубцов",
    "ложка": "у ложки нет зубьев или зубцов",
}
EN_TEETH_WHY = {
    "shark": "a living creature, and the task asks for an object", "crocodile": "a living creature, and the task asks for an object",
    "wolf": "a living creature, and the task asks for an object", "toothbrush": "a brush has no teeth or prongs",
    "spoon": "a spoon has no teeth or prongs",
}
EURO_WHY = {
    "алсу": "заняла второе место, а не первое",
    "полина гагарина": "заняла второе место, а не первое",
    "сергей лазарев": "заняли третье место, а не первое",
    "тату": "заняли третье место, а не первое",
    "queen": "на конкурсе не выступала",
    "квин": "на конкурсе не выступала",
    "ани лорак": "заняла второе место, а не первое",
}
EN_EURO_WHY = {
    "alsou": "came second, not first", "polina gagarina": "came second, not first",
    "sergey lazarev": "came third, not first", "t.a.t.u.": "came third, not first",
    "queen": "never performed at the contest", "anri lorak": "came second, not first",
}
CITY_WHY = {
    "киев": "это город не в России",
    "чернигов": "это город не в России",
    "полоцк": "это город не в России",
    "минск": "это город не в России",
    "севастополь": "по международному праву это территория Украины",
    "симферополь": "по международному праву это территория Украины",
    "керчь": "по международному праву это территория Украины",
    "нижний новгород": "первое упоминание в летописях позже 1200 года",
    "санкт-петербург": "основан в XVIII веке",
    "екатеринбург": "основан в XVIII веке",
    "кострома": "первое упоминание в летописях позже 1200 года",
}
EN_CITY_WHY = {
    "kyiv": "it is not a city in Russia", "kiev": "it is not a city in Russia", "chernigov": "it is not a city in Russia",
    "polotsk": "it is not a city in Russia", "minsk": "it is not a city in Russia",
    "sevastopol": "under international law this is Ukrainian territory",
    "simferopol": "under international law this is Ukrainian territory",
    "kerch": "under international law this is Ukrainian territory",
    "nizhny novgorod": "first mentioned in chronicles after 1200",
    "saint petersburg": "founded in the 18th century", "yekaterinburg": "founded in the 18th century",
    "kostroma": "first mentioned in chronicles after 1200",
}
SOUP_WHY = {"пельмени": "это отдельное блюдо, а не суп", "каша": "это отдельное блюдо, а не суп", "компот": "это напиток, а не суп", "плов": "это отдельное блюдо, а не суп"}
EN_SOUP_WHY = {"dumplings": "a separate dish, not a soup", "porridge": "a separate dish, not a soup", "compote": "a drink, not a soup", "pilaf": "a separate dish, not a soup"}

rare = [
    prompt("d14r1", "Назовите пролив", "Любого моря или океана", ["пролив"], R1, 0.0005,
           list(STRAIT_WHY),
           {"c": "Дрейка", "why": "это самый широкий из проливов, имеющих собственное название: от 820 до 1120 км, и в нём нередки волны выше 15 метров"},
           hint="Засчитывать проливы любого моря и океана, большие и малые (Босфор, Бонифачо, Невельского). Каналы, заливы, озёра и мысы не засчитывать. Название можно давать с «пролив» или без.",
           why=STRAIT_WHY,
           en={"text": "Name a strait", "note": "Of any sea or ocean",
               "hint": "Count straits of any sea and ocean, large or small (Bosphorus, Bonifacio, Nevelskoy). Canals, gulfs, lakes and capes do not count. The name may be given with or without \"strait\".",
               "strip": "strait, channel, the", "reject": ", ".join(EN_STRAIT_WHY), "why": EN_STRAIT_WHY,
               "golden": "it is the widest named strait on Earth, 820 to 1,120 km across, and waves above 15 metres are common there"}),
    prompt("d14r2", "Назовите слово, у которого нет единственного числа", "Существительное, которое бывает только во множественном числе", ["слово"], R2, 0.0005,
           list(PLURAL_WHY),
           {"c": "Каникулы", "why": "слово пришло от латинского canicula, «собачка»: так римляне звали Сириус, и летнюю жару, когда он виден по утрам, называли «собачьими днями»"},
           hint="Засчитывать существительные, которые употребляются только во множественном числе (ножницы, сутки, каникулы). Слова, у которых единственное число есть (книги, окна), не засчитывать.",
           why=PLURAL_WHY,
           en={"text": "Name a word that has no singular", "note": "A noun used only in the plural",
               "hint": "Count Russian nouns used only in the plural (nozhnitsy, sutki, kanikuly), or their English equivalents (scissors, trousers). Ordinary plurals of words that have a singular do not count.",
               "strip": "word, the", "reject": ", ".join(EN_PLURAL_WHY), "why": EN_PLURAL_WHY,
               "golden": "it comes from Latin canicula, \"little dog\": the Romans named Sirius that, and the summer heat when it rose at dawn was called the \"dog days\""}),
    prompt("d14r3", "Назовите произведение Льва Толстого", "Любой жанр, включая рассказы для детей", ["произведение", "толстой", "лев толстой"], R3, 0.0005,
           list(TOLSTOY_WHY),
           {"c": "Хаджи-Мурат", "why": "повесть писалась с конца 1890-х и вышла в 1912 году, уже после смерти автора"},
           hint="Засчитывать любые произведения Льва Николаевича Толстого: романы, повести, рассказы, пьесы, детские рассказы, статьи и дневники. Произведения Алексея Николаевича Толстого и Алексея Константиновича Толстого не засчитывать.",
           why=TOLSTOY_WHY,
           en={"text": "Name a work by Leo Tolstoy", "note": "Any genre, including stories for children",
               "hint": "Count any work by Leo Tolstoy: novels, novellas, stories, plays, children's stories, essays and diaries. Works by Alexei N. Tolstoy or Alexei K. Tolstoy do not count.",
               "strip": "tolstoy, leo tolstoy, the", "reject": ", ".join(EN_TOLSTOY_WHY), "why": EN_TOLSTOY_WHY,
               "golden": "he worked on it from the late 1890s, and it was published in 1912, after his death"}),
    prompt("d14r4", "Назовите ядовитое животное", "Опасное укусом, жалом или если его съесть", ["животное", "ядовитый", "ядовитая", "ядовитое"], R4, 0.0005,
           list(VENOM_WHY),
           {"c": "Утконос", "why": "это одно из немногих ядовитых млекопитающих: у самцов на задних лапах есть ядовитые шпоры"},
           hint="Засчитывать любых животных, чей яд опасен: змей, пауков, насекомых, морских обитателей, земноводных и редких ядовитых млекопитающих. Общие названия вроде «змея» или «паук» засчитывать. Опасных, но неядовитых животных (акулу, медведя, удава) не засчитывать.",
           why=VENOM_WHY,
           en={"text": "Name a venomous or poisonous animal", "note": "Dangerous by bite, sting or if eaten",
               "hint": "Count any animal whose venom or poison is dangerous: snakes, spiders, insects, sea creatures, amphibians and the rare venomous mammals. General names such as \"snake\" or \"spider\" count. Dangerous but non-venomous animals (shark, bear, boa) do not count.",
               "strip": "animal, venomous, poisonous, the, a", "reject": ", ".join(EN_VENOM_WHY), "why": EN_VENOM_WHY,
               "golden": "it is one of the few venomous mammals: males carry a venomous spur on each hind foot"}),
    prompt("d14r5", "Назовите то, у чего есть зубья или зубцы", "Предмет или его часть, не живые существа", [], R5, 0.0005,
           list(TEETH_WHY),
           {"c": "Почтовая марка", "why": "отверстия по краю марки называют зубцами: способ перфорации запатентовал британец Генри Арчер в конце 1840-х"},
           hint="Засчитывать предметы и части предметов с зубьями или зубцами: инструменты, механизмы, детали, стены, марки. Живых существ и предметы без зубцов не засчитывать.",
           why=TEETH_WHY,
           en={"text": "Name something that has teeth or prongs", "note": "An object or a part of one, not a living creature",
               "hint": "Count objects and parts of objects with teeth, cogs or prongs: tools, mechanisms, parts, walls, stamps. Living creatures and objects with no teeth do not count.",
               "strip": "the, a", "reject": ", ".join(EN_TEETH_WHY), "why": EN_TEETH_WHY,
               "golden": "the perforation holes along its edge are called its \"teeth\"; the perforation machine was patented by Henry Archer in the 1840s"}),
    prompt("d14r6", "Назовите победителя «Евровидения»", "Исполнителя или песню-победительницу, любой год", ["победитель", "евровидение", "евровидения"], R6, 0.0005,
           list(EURO_WHY),
           {"c": "Lulu", "why": "в 1969 году первое место разделили четыре страны, по 18 баллов каждая; после этого ввели правило тай-брейка"},
           hint="Засчитывать исполнителей и песни, занявшие первое место на конкурсе «Евровидение» в любой год. Участников, занявших второе и дальнейшие места, не засчитывать.",
           why=EURO_WHY,
           en={"text": "Name a winner of Eurovision", "note": "A performer or a winning song, any year",
               "hint": "Count performers and songs that won the Eurovision Song Contest in any year. Runners-up and lower places do not count.",
               "strip": "winner, eurovision, the", "reject": ", ".join(EN_EURO_WHY), "why": EN_EURO_WHY,
               "golden": "in 1969 four countries tied for first with 18 points each, and a tiebreaker rule was introduced the next year"}),
    prompt("d14r7", "Назовите город России, который упоминается в летописях до 1200 года", "Год основания или первого упоминания", ["город"], R7, 0.0005,
           list(CITY_WHY),
           {"c": "Белозерск", "why": "Белоозеро упомянуто в «Повести временных лет» под 862 годом, но нынешний город заново основан в 1363-1364 годах в 17 километрах от прежнего места"},
           hint="Засчитывать города современной России, первое упоминание которых в летописях относится к году до 1200-го (Новгород, Москва под 1147 годом и другие). Города, впервые упомянутые позже, а также города в Украине и Белоруссии не засчитывать. Города Крыма и оккупированных областей Украины не засчитывать: по международному праву это территория Украины. Ростов-на-Дону и другие поздние города с похожими названиями не засчитывать.",
           why=CITY_WHY,
           en={"text": "Name a city of Russia that appears in the chronicles before 1200", "note": "Year of founding or first mention",
               "hint": "Count cities of present-day Russia first mentioned in the chronicles before the year 1200 (Novgorod, Moscow under 1147, and others). Cities first mentioned later, and cities in Ukraine or Belarus, do not count. Cities of Crimea and the occupied areas of Ukraine do not count: under international law this is Ukrainian territory. Rostov-on-Don and other late cities with similar names do not count.",
               "strip": "city, the", "reject": ", ".join(EN_CITY_WHY), "why": EN_CITY_WHY,
               "golden": "Beloozero is named in the Primary Chronicle under 862, yet the present town was founded anew in 1363-1364, 17 km from the old site"}),
]

common = [
    prompt("d14c1", "Назовите то, чем занимаются в поезде дальнего следования", "", [], C1, 0.002, [],
           en={"text": "Name something people do on a long-distance train"}),
    prompt("d14c2", "Назовите басню Крылова", "", ["басня", "крылов"], C2, 0.002,
           ["лиса и журавль", "муха-цокотуха", "собака на сене"],
           hint="Засчитывать басни Ивана Андреевича Крылова. Басни Эзопа, Лафонтена и других авторов, а также сказки не засчитывать.",
           why={"лиса и журавль": "это русская народная сказка", "муха-цокотуха": "это сказка Корнея Чуковского", "собака на сене": "это комедия Лопе де Вега"},
           en={"text": "Name a fable by Krylov", "strip": "fable, krylov, the", "reject": "the fox and the crane, the buzzing fly, the dog in the manger",
               "hint": "Count fables by Ivan Andreyevich Krylov. Fables by Aesop, La Fontaine or others, and fairy tales, do not count.",
               "why": {"the fox and the crane": "a Russian folk tale", "the buzzing fly": "a tale by Korney Chukovsky", "the dog in the manger": "a comedy by Lope de Vega"}}),
    prompt("d14c3", "Назовите то, что есть в домашней аптечке", "", ["аптечка"], C3, 0.002, ["водка", "мёд", "малиновое варенье"],
           why={"водка": "это напиток, а не содержимое аптечки", "мёд": "это продукт, а не содержимое аптечки", "малиновое варенье": "это продукт, а не содержимое аптечки"},
           en={"text": "Name something found in a home first-aid kit", "strip": "medicine, the, a", "reject": "vodka, honey, raspberry jam",
               "why": {"vodka": "a drink, not part of a first-aid kit", "honey": "food, not part of a first-aid kit", "raspberry jam": "food, not part of a first-aid kit"}}),
    prompt("d14c4", "Назовите суп", "", ["суп"], C4, 0.002, list(SOUP_WHY),
           why=SOUP_WHY,
           en={"text": "Name a soup", "strip": "soup, the", "reject": ", ".join(EN_SOUP_WHY), "why": EN_SOUP_WHY}),
    prompt("d14c5", "Назовите то, что бывает деревянным", "", ["деревянный", "деревянная", "деревянное", "деревянные"], C5, 0.002,
           ["стекло", "железо"],
           why={"стекло": "это другой материал, а не дерево", "железо": "это другой материал, а не дерево"},
           en={"text": "Name something that can be wooden", "strip": "wooden, the, a", "reject": "glass, iron",
               "why": {"glass": "a different material, not wood", "iron": "a different material, not wood"}}),
    prompt("d14c6", "Назовите мюзикл", "Сценический или экранизация", ["мюзикл"], C6, 0.002,
           ["кармен", "лебединое озеро", "щелкунчик"],
           hint="Засчитывать мюзиклы, сценические и экранизированные, в том числе рок-оперы со сквозным сюжетом. Оперы и балеты не засчитывать.",
           why={"кармен": "это опера, а не мюзикл", "лебединое озеро": "это балет, а не мюзикл", "щелкунчик": "это балет, а не мюзикл"},
           en={"text": "Name a musical", "note": "Staged or a film adaptation", "strip": "musical, the",
               "hint": "Count musicals, staged or filmed, including through-sung rock operas. Operas and ballets do not count.",
               "reject": "carmen, swan lake, the nutcracker",
               "why": {"carmen": "an opera, not a musical", "swan lake": "a ballet, not a musical", "the nutcracker": "a ballet, not a musical"}}),
    prompt("d14c7", "Назовите спортивный инвентарь", "Предмет, а не вид спорта", ["инвентарь", "спортивный инвентарь"], C7, 0.002,
           ["футбол", "хоккей", "плавание"],
           hint="Засчитывать предметы, которыми пользуются в спорте и тренировках: мячи, снаряды, снаряжение, тренажёры. Виды спорта не засчитывать.",
           why={"футбол": "это вид спорта, а нужен предмет", "хоккей": "это вид спорта, а нужен предмет", "плавание": "это вид спорта, а нужен предмет"},
           en={"text": "Name a piece of sports equipment", "note": "An object, not a sport", "strip": "equipment, sports equipment, the, a",
               "hint": "Count objects used in sport and training: balls, apparatus, gear, exercise equipment. Sports themselves do not count.",
               "reject": "football, hockey, swimming",
               "why": {"football": "a sport, but an object is needed", "hockey": "a sport, but an object is needed", "swimming": "a sport, but an object is needed"}}),
]

for p, _, _ in common:
    p["golden"] = None

day = {"day": 14, "rare": [p for p, _, _ in rare], "common": [p for p, _, _ in common]}
with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    json.dump(day, f, ensure_ascii=False, indent=1)
    f.write("\n")
with open(EN_OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write("# English layer for content/days/day14.json (written by scripts/gen_day14.py; format: see day0_en.txt).\n\n")
    f.write("\n\n".join(en_block(p["id"], ans, en) for p, ans, en in rare + common))
    f.write("\n")
print("written", OUT, EN_OUT)
