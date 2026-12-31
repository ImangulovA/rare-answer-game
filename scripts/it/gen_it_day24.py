"""Generate content/it/days/day24.json and content/it/en/day24_en.txt (IT Edition day 24 = 2027-01-24).

Usage (from the project folder):
    python scripts/it/gen_it_day24.py content/it/days/day24.json content/it/en/day24_en.txt
    python scripts/add_en.py content/it/days/day24.json content/it/en/day24_en.txt
    python scripts/it/verify_it_day.py content/it/days/day24.json

Prompts: content/it/candidates_days7-30.json, ids i24r1..i24r7 (r8x spares skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases.
Shares are eyeball estimates (unverified), as in the main game. Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i24r1 game released before 2000 ----------------
# Golden: en.wikipedia.org/wiki/Tennis_for_Two (read 2026-12-31): "designed by the American physicist William Higinbotham
# at the Brookhaven National Laboratory"; "first shown on October 18, 1958"; "displayed on an oscilloscope and played
# with two custom aluminum controllers."
GOLDEN_R1 = ("Tennis for Two", "физик Уильям Хигинботам сделал её для открытого дня Брукхейвенской национальной лаборатории и впервые показал 18 октября 1958 года: картинка шла на осциллограф, а играли двумя алюминиевыми контроллерами",
             "physicist William Higinbotham made it for the open day of Brookhaven National Laboratory and first showed it on 18 October 1958: the picture was on an oscilloscope and players used two custom aluminum controllers")
R1 = """
Tetris | тетрис, тетрис гейм бой, tetris game boy | 1.0 | Tetris | tetris game boy
Doom | дум, doom 1993, doom 2, дум 2 | 0.09 | Doom | doom 1993, doom 2
Super Mario Bros. | марио, super mario, супер марио, mario, super mario bros, супер марио брос, денди марио | 0.08 | Super Mario Bros. | mario, super mario, super mario bros
Pac-Man | пакман, пэкмэн, pacman, пак ман | 0.06 | Pac-Man | pacman, pac man
Pong | понг | 0.04 | Pong |
Space Invaders | спейс инвейдерс, космические захватчики, space invader | 0.03 | Space Invaders | space invader
The Legend of Zelda | zelda, зельда, легенда о зельде, the legend of zelda a link to the past, ocarina of time, окарина оф тайм | 0.025 | The Legend of Zelda | zelda
Sonic the Hedgehog | sonic, соник, ёж соник, sonic the hedgehog 2 | 0.04 | Sonic the Hedgehog | sonic
Prince of Persia | принц персии, prince of persia 1989, принц персии 1989 | 0.03 | Prince of Persia | prince of persia 1989
Civilization | цивилизация, civ, sid meier's civilization, цива, civ 1, civilization 2, civ 2 | 0.035 | Civilization | civ, sid meier's civilization
SimCity | симсити, sim city, sim сити | 0.025 | SimCity | sim city
Quake | квейк, квак, quake 1, quake 3, quake iii arena, quake 2 | 0.035 | Quake | quake 3, quake iii arena
Half-Life | халф лайф, half life, хл, халф-лайф, half-life 1 | 0.04 | Half-Life | half life
Warcraft | варкрафт, warcraft 2, warcraft ii, warcraft orcs and humans | 0.03 | Warcraft | warcraft 2, warcraft ii
StarCraft | старкрафт, стар крафт, star craft, starcraft brood war, brood war, старкрафт броод вар | 0.04 | StarCraft | starcraft brood war, brood war
Diablo | диабло, diablo 1, diablo 2, диабло 2, diablo ii | 0.03 | Diablo | diablo 2, diablo ii
Wolfenstein 3D | вольфенштайн 3d, вольфенштейн, wolfenstein, wolf 3d | 0.03 | Wolfenstein 3D | wolfenstein, wolf 3d
Duke Nukem 3D | дюк нюкем, duke nukem, дюк нукем 3d, duke 3d | 0.025 | Duke Nukem 3D | duke nukem
Lemmings | леммингс, лемминги, lemming | 0.02 | Lemmings | lemming
Worms | вормс, worms armageddon, червяки, worms world party | 0.02 | Worms | worms armageddon
Age of Empires | эпоха империй, age of empires 2, aoe, aoe2, age of empires ii, эйдж оф эмпайрс | 0.03 | Age of Empires | age of empires 2, aoe, aoe2
Command & Conquer | command and conquer, c&c, кэнд, red alert, ред алерт, command conquer, команд энд конкер | 0.03 | Command & Conquer | command and conquer, c&c, red alert
Dune II | дюна 2, dune 2, дюна ii | 0.02 | Dune II | dune 2
Myst | мист | 0.015 | Myst |
Monkey Island | the secret of monkey island, секрет острова обезьян, monkey island 2, остров обезьян | 0.02 | The Secret of Monkey Island | monkey island
Tomb Raider | томб райдер, лара крофт, tomb raider 1996, расхитительница гробниц | 0.025 | Tomb Raider | tomb raider 1996
Final Fantasy VII | final fantasy 7, ff7, финал фентези 7, final fantasy, финал фэнтези, ff 7 | 0.03 | Final Fantasy VII | final fantasy 7, ff7, final fantasy
Metal Gear Solid | metal gear, мгс, метал гир, metal gear solid 1, мэтал гир солид | 0.02 | Metal Gear Solid | metal gear, mgs
Grand Theft Auto | гта, gta, gta 2, gta 1, гта 1, grand theft auto 2, gta ii | 0.025 | Grand Theft Auto | gta, gta 2
Resident Evil | обитель зла, resident evil 2, biohazard, resident evil 1, резидент эвил | 0.025 | Resident Evil | resident evil 2, biohazard
Unreal Tournament | unreal, анриал турнамент, ut99, unreal tournament 99, анриал | 0.015 | Unreal Tournament | unreal, ut99
Heroes of Might and Magic | герои меча и магии, heroes 3, герои 3, герои меча и магии 3, hommm, homm3, heroes of might and magic 3, homm | 0.045 | Heroes of Might and Magic | heroes 3, homm3, homm
Fallout | фолаут, фоллаут, fallout 2, fallout 1, фоллаут 2 | 0.03 | Fallout | fallout 2
Baldur's Gate | балдурс гейт, baldurs gate, врата балдура, baldur's gate 2 | 0.02 | Baldur's Gate | baldurs gate
Arkanoid | арканоид | 0.012 | Arkanoid |
Oregon Trail | орегонская тропа, oregon trail game | 0.01 | The Oregon Trail | oregon trail
Zork | зорк, zork 1 | 0.008 | Zork |
Colossal Cave Adventure | colossal cave, колоссальная пещера, advent | 0.004 | Colossal Cave Adventure | colossal cave
Spacewar! | spacewar, спейсвар, космическая война | 0.003 | Spacewar! | spacewar
Tennis for Two | теннис для двоих, tennis for 2 | 0.0012 | Tennis for Two | tennis for 2
Pitfall! | pitfall, питфолл | 0.008 | Pitfall! | pitfall
Space Quest | спейс квест, space quest 4 | 0.008 | Space Quest | space quest 4
King's Quest | кингс квест, kings quest | 0.01 | King's Quest | kings quest
Leisure Suit Larry | ларри, лэрри, leisure suit larry in the land of the lounge lizards, larry | 0.008 | Leisure Suit Larry | larry
Maniac Mansion | маньяк мэншн, maniac mansion game, особняк маньяка | 0.008 | Maniac Mansion | maniac mansion game
Day of the Tentacle | день щупальца, day of tentacle | 0.01 | Day of the Tentacle | day of tentacle
Full Throttle | фулл троттл, full throttle lucasarts | 0.006 | Full Throttle | full throttle lucasarts
Syndicate | синдикат, syndicate 1993 | 0.008 | Syndicate | syndicate 1993
Carmageddon | кармагеддон | 0.012 | Carmageddon |
Need for Speed | нфс, нид фор спид, need for speed 3, nfs, need for speed hot pursuit, nfs 3 | 0.03 | Need for Speed | nfs, need for speed 3
Wipeout | випаут, wipeout 1995, wip3out | 0.006 | Wipeout | wipeout 1995
Gran Turismo | гран туризмо, gt1, гт, gran turismo 2 | 0.015 | Gran Turismo | gt1, gran turismo 2
Crash Bandicoot | крэш бандикут, краш бандикут, crash | 0.015 | Crash Bandicoot | crash
Spyro the Dragon | спайро, спиро, spyro | 0.012 | Spyro the Dragon | spyro
Kirby's Dream Land | kirby, кирби, kirby's dream land | 0.006 | Kirby's Dream Land | kirby
Metroid | метроид, метройд, super metroid | 0.012 | Metroid | super metroid
Castlevania | кастлвания, castlevania symphony of the night, кастельвания | 0.015 | Castlevania | castlevania symphony of the night
Mega Man | мегамен, мега мен, rockman, mega man 2, рокмэн | 0.012 | Mega Man | rockman, mega man 2
Contra | контра, contra nes, probotector | 0.03 | Contra | contra nes, probotector
Battletoads | батлтоадс, battle toads, боевые жабы | 0.008 | Battletoads | battle toads
Donkey Kong | донки конг, дон кинг конг, donkey kong country | 0.02 | Donkey Kong | donkey kong country
Asteroids | астероидс, астероиды | 0.015 | Asteroids |
Galaga | галага, galaxian, галаксиан | 0.006 | Galaga | galaxian
Frogger | фроггер | 0.006 | Frogger |
Q*bert | кьюберт, qbert, q bert | 0.004 | Q*bert | qbert, q bert
Defender | дефендер, defender williams | 0.004 | Defender (Williams) | defender
Missile Command | миссил командер, missile command game | 0.004 | Missile Command | missile command game
Breakout | брейкаут, atari breakout | 0.01 | Breakout | atari breakout
Rogue | роуг, rogue 1980, рогалик, rogue game | 0.012 | Rogue | rogue 1980
NetHack | нетхак, нет хак, nethack game | 0.006 | NetHack | nethack game
Elite | элит, elite game, elite 1984 | 0.01 | Elite | elite 1984
Ultima | ультима, ultima online, ultima vii, ultima 7 | 0.01 | Ultima | ultima online
Wizardry | визардри, wizardry 1981 | 0.004 | Wizardry |
Dungeon Master | данжен мастер, dungeon master game | 0.006 | Dungeon Master | dungeon master game
Populous | популус, populous 1989 | 0.008 | Populous | populous 1989
Theme Park | тема парк, theme park bullfrog, theme park 1994 | 0.006 | Theme Park | theme park bullfrog
Dungeon Keeper | данжен кипер, dungeon keeper 1997 | 0.012 | Dungeon Keeper | dungeon keeper 1997
The Settlers | сеттлерс, поселенцы, settlers, the settlers 2 | 0.008 | The Settlers | settlers, the settlers 2
Transport Tycoon | транспорт тайкун, transport tycoon deluxe, ttd | 0.012 | Transport Tycoon | ttd, transport tycoon deluxe
Railroad Tycoon | рейлроад тайкун, railroad tycoon 1990 | 0.004 | Railroad Tycoon |
Master of Orion | мастер оф орион, мастер орион, moo, master of orion 2, moo2 | 0.012 | Master of Orion | moo, master of orion 2
X-COM | xcom, х-ком, x com, ufo enemy unknown, x-com ufo defense, ufo, xcom enemy unknown | 0.02 | X-COM | xcom, x com, ufo enemy unknown
Alone in the Dark | алон ин зе дарк, alone in dark, один в темноте | 0.008 | Alone in the Dark | alone in dark
Descent | десент, descent 2 | 0.004 | Descent |
System Shock | систем шок, system shock 2, систем шок 2 | 0.01 | System Shock | system shock 2
Thief | вор, thief the dark project, thief the dark project 1998, тиф | 0.008 | Thief: The Dark Project | thief, thief the dark project
Minesweeper | сапёр, сапер, minesweeper windows, майнсвипер | 0.04 | Minesweeper | minesweeper windows
Solitaire | пасьянс, косынка, windows solitaire, solitaire windows, клондайк | 0.03 | Solitaire | windows solitaire, klondike
FreeCell | фрикелл, freecell windows | 0.008 | FreeCell | freecell windows
Space Cadet Pinball | 3d pinball, 3d pinball space cadet, пинбол, pinball windows, space cadet | 0.02 | 3D Pinball for Windows - Space Cadet | space cadet pinball, 3d pinball, space cadet
GoldenEye 007 | goldeneye, голдеneye, голденай 007, золотой глаз | 0.012 | GoldenEye 007 | goldeneye
Super Mario 64 | марио 64, mario 64, super mario sixty four | 0.02 | Super Mario 64 | mario 64
Mario Kart | марио карт, mario kart 64, super mario kart | 0.02 | Mario Kart | mario kart 64, super mario kart
Pokemon Red and Blue | pokemon, покемон, покемоны, pokemon red, pokemon blue, pokemon red/blue, pokémon, pokémon red and blue, покемоны красная и синяя | 0.045 | Pokemon Red and Blue | pokemon, pokemon red, pokemon blue
Street Fighter II | street fighter, стрит файтер, street fighter 2, стритфайтер, sf2 | 0.035 | Street Fighter II | street fighter, street fighter 2, sf2
Mortal Kombat | мортал комбат, mk, мк, mortal kombat 2, мортал комбат 2 | 0.05 | Mortal Kombat | mk, mortal kombat 2
Chrono Trigger | хроно триггер, chrono cross, хроно кросс | 0.008 | Chrono Trigger |
Secret of Mana | secret of mana, секрет оф мана | 0.003 | Secret of Mana |
EarthBound | earthbound, мазер 2, mother 2 | 0.004 | EarthBound | mother 2
Banjo-Kazooie | banjo kazooie, банджо казуи, банджо-казуи | 0.006 | Banjo-Kazooie | banjo kazooie
Star Fox | старфокс, star fox 64, лис, star fox snes | 0.006 | Star Fox | star fox 64
Lode Runner | лод раннер, lode runner game | 0.004 | Lode Runner |
Digger | диггер, digger 1983, digger game | 0.004 | Digger |
Boulder Dash | боулдер даш, boulder dash game | 0.004 | Boulder Dash |
Prince of Persia 2 | | | |
Ну, погоди! | nu pogodi, ну погоди, электроника ну погоди, волк и яйца, nu pogodi electronika | 0.02 | Nu, pogodi! (Elektronika) | nu pogodi, wolf and eggs
Вангеры | vangers, вангеры игра, vangers one for the road | 0.01 | Vangers | vangers one for the road
Аллоды | allods, allods the seal of mystery, аллоды печать тайны, аллоды: печать тайны, allods 1 | 0.012 | Rage of Mages | allods, allods the seal of mystery
Петька и Василий Иванович | petka, петька, petka and vasiliy ivanovich, петька и вич, василий иванович | 0.012 | Petka and Vasily Ivanovich | petka, petka and vasiliy ivanovich
Паркан | parkan, паркан железная стратегия, parkan iron strategy | 0.004 | Parkan: Iron Strategy | parkan
Sid Meier's Pirates! | pirates, пираты сида мейера, пираты, sid meiers pirates, пираты сида майера | 0.012 | Sid Meier's Pirates! | pirates, sid meiers pirates
Commander Keen | командир кин, commander keen 4, keen | 0.006 | Commander Keen | keen, commander keen 4
Pinball Fantasies | пинбол фэнтези, pinball dreams, pinball illusions | 0.002 | Pinball Fantasies | pinball dreams
Scorched Earth | скорчед эрс, scorched earth game, танки | 0.003 | Scorched Earth | scorched earth game
Gorillas | gorillas qbasic, гориллы, gorilla.bas, gorillas.bas | 0.004 | Gorillas (QBasic) | gorillas qbasic, gorilla.bas
Nibbles | nibbles qbasic, змейка qbasic, nibbles.bas | 0.002 | Nibbles (QBasic) | nibbles qbasic
Snake | змейка, змея, snake nokia, nokia snake, змейка нокиа | 0.04 | Snake | nokia snake
Zaxxon | заксон | 0.001 | Zaxxon |
Dig Dug | диг даг, digdug | 0.004 | Dig Dug | digdug
Joust | джоуст | 0.0015 | Joust |
Tempest | темпест | 0.0015 | Tempest |
Battlezone | батлзон | 0.002 | Battlezone |
Pole Position | поул позишн, pole position namco | 0.004 | Pole Position | pole position namco
Adventure | adventure atari, атари адвенчур | 0.0012 | Adventure (Atari 2600) | atari adventure
E.T. the Extra-Terrestrial | e.t. atari, et atari, et 2600, e.t., et игра, e.t. the extra terrestrial atari | 0.006 | E.T. the Extra-Terrestrial (Atari 2600) | et atari, e.t. atari
"""
R1 = "\n".join(l for l in R1.splitlines() if l.strip() and not l.rstrip().endswith("| | | |"))
ROWS1 = [
    ("minecraft", "вышла в 2009 году, не до 2000", "released in 2009, not before 2000"),
    ("the sims", "вышла в 2000 году, не до 2000", "released in 2000, not before 2000"),
    ("counter-strike", "полная версия вышла в 2000 году, не до 2000", "counter strike", "the full release was in 2000, not before 2000"),
    ("warcraft 3", "вышла в 2002 году, не до 2000", "warcraft iii", "released in 2002, not before 2000"),
    ("gta 5", "вышла в 2013 году, не до 2000", "released in 2013, not before 2000"),
    ("fortnite", "вышла в 2017 году, не до 2000", "released in 2017, not before 2000"),
    ("игра", "нужно назвать конкретную игру", "game", "name a specific game"),
    ("dota", "вышла в 2003 году как мод и в 2013 как игра, не до 2000", "dota 2", "released in 2003 as a mod, not before 2000"),
]

# ---------------- i24r2 "as a service" term ----------------
# Golden: en.wikipedia.org/wiki/Ransomware_as_a_service (read 2026-12-31): RaaS is "a cybercrime business model, allowing
# ransomware developers to write and sell harmful code or malware to other hackers"; "A common profit sharing scheme is where
# the developer gets 20% and the affiliate gets the other 80%."
GOLDEN_R2 = ("Ransomware as a service", "это бизнес-модель киберпреступников: разработчик вымогателя сдаёт его другим хакерам, и обычная схема делит доход так: 20 процентов разработчику и 80 процентов тому, кто заражает",
             "this is a cybercrime business model in which a ransomware developer sells access to other hackers, and a common split gives the developer 20 percent and the affiliate 80 percent")
R2 = """
SaaS | софтвер эз э сервис, программное обеспечение как услуга, saas, сас, software as a service, по как услуга, софт как услуга, по как сервис | 0.45 | SaaS | software as a service
IaaS | инфраструктура как услуга, iaas, иас, infrastructure as a service, айас, инфраструктура как сервис | 0.17 | IaaS | infrastructure as a service
PaaS | платформа как услуга, paas, пас, platform as a service, платформа как сервис | 0.15 | PaaS | platform as a service
FaaS | функция как услуга, faas, function as a service, фас, функции как сервис | 0.04 | FaaS | function as a service
DaaS | desktop as a service, data as a service, рабочий стол как услуга, данные как услуга, daas, даас, десктоп как сервис | 0.03 | DaaS | desktop as a service, data as a service
BaaS | backend as a service, backend как услуга, бэкенд как сервис, baas, бас, бэкенд как услуга, blockchain as a service, блокчейн как услуга, mobile backend as a service, mbaas | 0.03 | BaaS | backend as a service, blockchain as a service, mbaas
CaaS | container as a service, контейнеры как услуга, caas, контейнер как сервис, communications as a service | 0.012 | CaaS | container as a service, communications as a service
XaaS | everything as a service, anything as a service, xaas, всё как услуга, все как услуга, икс аас, икс как услуга | 0.012 | XaaS | everything as a service, anything as a service
MLaaS | machine learning as a service, мл как услуга, mlaas, машинное обучение как услуга, ml as a service | 0.008 | MLaaS | machine learning as a service, ml as a service
AIaaS | ai as a service, ии как услуга, aiaas, искусственный интеллект как услуга | 0.012 | AIaaS | ai as a service
DBaaS | database as a service, база данных как услуга, dbaas, субд как услуга, базы данных как сервис | 0.015 | DBaaS | database as a service
STaaS | storage as a service, хранилище как услуга, staas, хранилище как сервис | 0.006 | STaaS | storage as a service
NaaS | network as a service, сеть как услуга, naas, сеть как сервис | 0.008 | NaaS | network as a service
DRaaS | disaster recovery as a service, dr as a service, восстановление после сбоев как услуга, draas | 0.006 | DRaaS | disaster recovery as a service
SECaaS | security as a service, безопасность как услуга, secaas, безопасность как сервис | 0.008 | SECaaS | security as a service
IDaaS | identity as a service, идентификация как услуга, idaas, identity as a service idaas | 0.006 | IDaaS | identity as a service
MaaS | mobility as a service, мобильность как услуга, maas, metal as a service, model as a service, model as service | 0.012 | MaaS | mobility as a service, metal as a service, model as a service
HaaS | hardware as a service, железо как услуга, haas, оборудование как услуга | 0.006 | HaaS | hardware as a service
BPaaS | business process as a service, бизнес процесс как услуга, bpaas | 0.003 | BPaaS | business process as a service
CCaaS | contact center as a service, колл центр как услуга, ccaas | 0.003 | CCaaS | contact center as a service
UCaaS | unified communications as a service, унифицированные коммуникации как услуга, ucaas | 0.003 | UCaaS | unified communications as a service
TaaS | testing as a service, тестирование как услуга, taas, test as a service | 0.004 | TaaS | testing as a service, test as a service
Ransomware as a service | ransomware as a service, программа вымогатель как услуга, вымогатель как услуга, raas, раас | 0.002 | Ransomware as a service | raas
MBaaS | | | |
PaaS Mobile | | | |
SDaaS | | | |
VDI as a service | | | |
Analytics as a service | аналитика как услуга, aaas, analytics as a service | 0.003 | Analytics as a service | aaas
BIaaS | business intelligence as a service, bi как услуга, biaas | 0.002 | BIaaS | business intelligence as a service
Monitoring as a service | мониторинг как услуга, mon as a service, moaas | 0.003 | Monitoring as a service | moaas
Logging as a service | логи как услуга, laas, logging as service | 0.0012 | Logging as a service | laas
Compliance as a service | compliance as a service, соответствие как услуга, compaas | 0.0006 | Compliance as a service | compaas
Cybercrime as a service | crime as a service, преступление как услуга, caas crime, cybercrime as service | 0.0015 | Cybercrime as a service | crime as a service
Malware as a service | malware as a service, вирус как услуга, maas malware | 0.002 | Malware as a service | maas malware
Phishing as a service | phishing as a service, фишинг как услуга, phaas | 0.0012 | Phishing as a service | phaas
DDoS as a service | ddos as a service, ддос как услуга, booter, стрессер, stresser, ddosaas | 0.002 | DDoS as a service | booter, stresser
Penetration testing as a service | ptaas, pentest as a service, пентест как услуга, pentesting as a service | 0.002 | Penetration testing as a service | ptaas, pentest as a service
Vulnerability management as a service | vmaas, vulnerability management as a service | 0.0006 | Vulnerability management as a service | vmaas
EDR as a service | mdr, managed detection and response, edraas | 0.0008 | Managed detection and response | mdr
SOC as a service | socaas, soc как услуга | 0.0012 | SOC as a service | socaas
Cloud as a service | облако как услуга, cloud as a service, cloudaas | 0.004 | Cloud as a service | cloud service
Platform engineering as a service | | | |
GPU as a service | gpu as a service, gpuaas, gpu как услуга, gpu cloud | 0.006 | GPU as a service | gpuaas
Compute as a service | вычисления как услуга, comp as a service, computeaas | 0.002 | Compute as a service | cpuaas
Serverless | serverless as a service, бессерверные вычисления | 0.002 | Serverless as a service | serverless
Learning as a service | обучение как услуга, laas learning, education as a service, edtech as a service | 0.002 | Learning as a service | education as a service
Mobility as a service | мобильность как сервис | | | |
Gaming as a service | gaas, гейминг как услуга, game as a service, игры как услуга, games as a service | 0.012 | Games as a service | gaas, gaming as a service
Software as a product | | | |
Content as a service | контент как услуга, caas content, content as a service | 0.002 | Content as a service |
Voice as a service | голос как услуга, voice as a service, vaas | 0.0012 | Voice as a service | vaas
Video as a service | видео как услуга, video as a service, vidaas | 0.0012 | Video as a service | vidaas
Email as a service | почта как услуга, email as a service, emaas | 0.0012 | Email as a service | emaas
Print as a service | печать как услуга, print as a service, paas print, managed print services, mps | 0.002 | Print as a service | managed print services
Space as a service | spaas, космос как услуга, space as a service | 0.0012 | Space as a service | spaas
Insurance as a service | insurance as a service, insurtech as a service, iaas insurance | 0.0006 | Insurance as a service |
Bank as a service | baas bank, banking as a service, банк как услуга, bank as a service, банкинг как услуга | 0.006 | Banking as a service | bank as a service
Fraud as a service | фрод как услуга, fraud as a service, fraudaas | 0.0008 | Fraud as a service | fraudaas
Everything as code | | | |
Dev environment as a service | dev environment as a service, среда разработки как услуга, deaas | 0.0008 | Dev environment as a service | deaas
IDE as a service | cloud ide, облачная ide, ideaas | 0.0006 | IDE as a service | cloud ide
Coding as a service | coding as a service, программирование как услуга, codaas | 0.001 | Coding as a service | codaas
Backup as a service | бэкап как услуга, baas backup, backup as a service, резервное копирование как услуга, bkaas | 0.008 | Backup as a service | bkaas
Workspace as a service | рабочее место как услуга, workspace as a service, wsaas | 0.0012 | Workspace as a service | wsaas
Infrastructure as code | | | |
"""
R2 = "\n".join(l for l in R2.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and not l.startswith(("Mobility as a service |", "Software as a product", "Everything as code", "Infrastructure as code", "Platform engineering", "Cloud as a service", "PaaS Mobile", "VDI as a", "Serverless |")))
ROWS2 = [
    ("iac", "это «инфраструктура как код», а не «как услуга»", "infrastructure as code", "infrastructure as code, not as a service"),
    ("infrastructure as code", "это «инфраструктура как код», а не «как услуга»", "infrastructure as code, not as a service"),
    ("saas платформа", "нужен сам термин, а не описание", "a term is needed, not a description"),
    ("облако", "нужен конкретный термин «как услуга»", "cloud", "a specific as-a-service term is needed"),
    ("aas", "нужен конкретный термин «как услуга»", "a specific as-a-service term is needed"),
    ("услуга", "нужен конкретный термин «как услуга»", "service", "a specific as-a-service term is needed"),
    ("devops", "это подход к разработке, а не «как услуга»", "an approach to development, not an as-a-service term"),
    ("api", "это интерфейс, а не «как услуга»", "an interface, not an as-a-service term"),
]

# ---------------- i24r3 famous AI/ML research paper ----------------
# Golden: en.wikipedia.org/wiki/Warren_Sturgis_McCulloch (read 2026-12-31): "In the 1943 paper McCulloch and Pitts
# attempted to demonstrate that a Turing machine program could be implemented in a finite network of formal neurons".
GOLDEN_R3 = ("A Logical Calculus of the Ideas Immanent in Nervous Activity", "статья Уоррена Мак-Каллока и Уолтера Питтса 1943 года: в ней они пытались показать, что программу машины Тьюринга можно реализовать в конечной сети формальных нейронов",
             "the 1943 paper by Warren McCulloch and Walter Pitts: in it they attempted to show that a Turing machine program could be implemented in a finite network of formal neurons")
R3 = """
Attention Is All You Need | аттеншн, attention is all you need, трансформер, transformer, внимание это все что вам нужно, attention all you need, vaswani | 0.4 | Attention Is All You Need | transformer, vaswani
ImageNet Classification with Deep Convolutional Neural Networks | alexnet, алекснет, imagenet classification, alex net, krizhevsky | 0.05 | ImageNet Classification with Deep Convolutional Neural Networks | alexnet, krizhevsky
Deep Residual Learning for Image Recognition | resnet, ресnet, ресет, residual learning, deep residual learning, resnet paper | 0.05 | Deep Residual Learning for Image Recognition | resnet, deep residual learning
Generative Adversarial Networks | gan, ган, ганы, goodfellow gan, генеративно-состязательные сети, gans | 0.04 | Generative Adversarial Networks | gan, gans
BERT: Pre-training of Deep Bidirectional Transformers | bert, берт, bert paper | 0.05 | BERT: Pre-training of Deep Bidirectional Transformers | bert
Language Models are Few-Shot Learners | gpt-3, gpt3, gpt 3, гпт-3, гпт 3, few shot learners, gpt-3 paper | 0.04 | Language Models are Few-Shot Learners | gpt-3, gpt3
Adam: A Method for Stochastic Optimization | adam, адам, adam paper, adam optimizer | 0.025 | Adam: A Method for Stochastic Optimization | adam
Dropout: A Simple Way to Prevent Neural Networks from Overfitting | dropout, дропаут, dropout paper | 0.02 | Dropout: A Simple Way to Prevent Neural Networks from Overfitting | dropout
Batch Normalization | batchnorm, батч нормализация, batch norm, batch normalization paper | 0.02 | Batch Normalization | batchnorm, batch norm
Playing Atari with Deep Reinforcement Learning | atari dqn, dqn, дкн, deep q network, playing atari | 0.025 | Playing Atari with Deep Reinforcement Learning | dqn, playing atari
Human-level control through deep reinforcement learning | human level control, dqn nature, deepmind dqn | 0.008 | Human-level control through deep reinforcement learning | human level control
Mastering the game of Go with deep neural networks and tree search | alphago, альфаго, alpha go, mastering the game of go | 0.03 | Mastering the game of Go with deep neural networks and tree search | alphago, mastering the game of go
Mastering Chess and Shogi by Self-Play | alphazero, альфазеро, alpha zero | 0.006 | Mastering Chess and Shogi by Self-Play | alphazero
Highly accurate protein structure prediction with AlphaFold | alphafold, альфафолд, alpha fold | 0.02 | Highly accurate protein structure prediction with AlphaFold | alphafold
Efficient Estimation of Word Representations in Vector Space | word2vec, ворд ту век, word to vec, w2v | 0.04 | Efficient Estimation of Word Representations in Vector Space | word2vec
GloVe: Global Vectors for Word Representation | glove, глов, глав | 0.006 | GloVe: Global Vectors for Word Representation | glove
Long Short-Term Memory | lstm, лстм, long short term memory, хохрайтер | 0.025 | Long Short-Term Memory | lstm, hochreiter
Sequence to Sequence Learning with Neural Networks | seq2seq, сек ту сек, seq to seq | 0.012 | Sequence to Sequence Learning with Neural Networks | seq2seq
Neural Machine Translation by Jointly Learning to Align and Translate | bahdanau attention, bahdanau, багданау, багданау внимание, jointly learning to align and translate | 0.008 | Neural Machine Translation by Jointly Learning to Align and Translate | bahdanau
Auto-Encoding Variational Bayes | vae, вае, variational autoencoder, вариационный автоэнкодер, kingma | 0.012 | Auto-Encoding Variational Bayes | vae
Denoising Diffusion Probabilistic Models | ddpm, диффузия, diffusion models, ddpm paper, diffusion | 0.012 | Denoising Diffusion Probabilistic Models | ddpm, diffusion models
High-Resolution Image Synthesis with Latent Diffusion Models | stable diffusion, latent diffusion, stable diffusion paper, ldm | 0.012 | High-Resolution Image Synthesis with Latent Diffusion Models | latent diffusion, stable diffusion
Learning Transferable Visual Models From Natural Language Supervision | clip, клип, openai clip | 0.012 | Learning Transferable Visual Models From Natural Language Supervision | clip
An Image is Worth 16x16 Words | vit, вит, vision transformer, vit paper | 0.012 | An Image is Worth 16x16 Words | vit, vision transformer
Scaling Laws for Neural Language Models | scaling laws, законы масштабирования, kaplan | 0.012 | Scaling Laws for Neural Language Models | scaling laws
Training Compute-Optimal Large Language Models | chinchilla, чинчилла, chinchilla paper | 0.008 | Training Compute-Optimal Large Language Models | chinchilla
LLaMA: Open and Efficient Foundation Language Models | llama, лама, llama paper | 0.015 | LLaMA: Open and Efficient Foundation Language Models | llama
Training language models to follow instructions with human feedback | instructgpt, rlhf, rlhf paper, инструкт гпт | 0.012 | Training language models to follow instructions with human feedback | instructgpt, rlhf
Chain-of-Thought Prompting Elicits Reasoning in Large Language Models | chain of thought, cot, цепочка рассуждений, chain-of-thought | 0.012 | Chain-of-Thought Prompting Elicits Reasoning in Large Language Models | chain of thought, cot
Constitutional AI: Harmlessness from AI Feedback | constitutional ai, конституционный ии | 0.003 | Constitutional AI: Harmlessness from AI Feedback | constitutional ai
LoRA: Low-Rank Adaptation of Large Language Models | lora, лора, low-rank adaptation | 0.012 | LoRA: Low-Rank Adaptation of Large Language Models | lora
Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer | mixture of experts, moe, sparsely gated moe | 0.003 | Outrageously Large Neural Networks: The Sparsely-Gated Mixture-of-Experts Layer | mixture of experts, moe
You Only Look Once: Unified, Real-Time Object Detection | yolo, йоло, you only look once | 0.02 | You Only Look Once: Unified, Real-Time Object Detection | yolo
Faster R-CNN | faster rcnn, фастер ркнн, r-cnn, rcnn | 0.008 | Faster R-CNN | faster rcnn, r-cnn
U-Net: Convolutional Networks for Biomedical Image Segmentation | u-net, unet, юнет, у-нет | 0.015 | U-Net: Convolutional Networks for Biomedical Image Segmentation | u-net, unet
Very Deep Convolutional Networks for Large-Scale Image Recognition | vgg, vgg16, vgg net, вгг | 0.012 | Very Deep Convolutional Networks for Large-Scale Image Recognition | vgg, vgg16
Going Deeper with Convolutions | inception, googlenet, inception v1, гуглнет, инсепшн | 0.012 | Going Deeper with Convolutions | inception, googlenet
Densely Connected Convolutional Networks | densenet, денснет | 0.003 | Densely Connected Convolutional Networks | densenet
Gradient-Based Learning Applied to Document Recognition | lenet, ленет, lenet-5, lecun lenet, lenet 5 | 0.015 | Gradient-Based Learning Applied to Document Recognition | lenet, lenet-5
Deep learning | deep learning nature, глубокое обучение lecun bengio hinton, deep learning lecun, deep learning review, deep learning nature 2015 | 0.012 | Deep learning (LeCun, Bengio, Hinton) | deep learning nature
Learning representations by back-propagating errors | backpropagation, обратное распространение ошибки, backprop, rumelhart hinton williams, rumelhart, backprop paper | 0.03 | Learning representations by back-propagating errors | backpropagation, backprop, rumelhart
Computing Machinery and Intelligence | тест тьюринга, turing test, turing test paper, can machines think, imitation game, имитационная игра, computing machinery and intelligence turing | 0.06 | Computing Machinery and Intelligence | turing test, imitation game
The Perceptron | perceptron, перцептрон, rosenblatt, розенблатт, the perceptron a probabilistic model | 0.012 | The Perceptron: A Probabilistic Model | perceptron, rosenblatt
A Logical Calculus of the Ideas Immanent in Nervous Activity | mcculloch pitts, мак каллок питтс, mcculloch and pitts, нейрон макколлока питтса, мкколлок питтс | 0.002 | A Logical Calculus of the Ideas Immanent in Nervous Activity | mcculloch pitts, mcculloch and pitts
A Fast Learning Algorithm for Deep Belief Nets | deep belief nets, dbn, сети глубокого доверия, hinton dbn | 0.003 | A Fast Learning Algorithm for Deep Belief Nets | deep belief nets, dbn
Reducing the Dimensionality of Data with Neural Networks | hinton autoencoder, reducing dimensionality, hinton salakhutdinov | 0.003 | Reducing the Dimensionality of Data with Neural Networks | hinton autoencoder
Neural Turing Machines | neural turing machine, нейронная машина тьюринга, ntm | 0.004 | Neural Turing Machines | neural turing machine, ntm
Proximal Policy Optimization Algorithms | ppo, ппо, proximal policy optimization | 0.012 | Proximal Policy Optimization Algorithms | ppo
Asynchronous Methods for Deep Reinforcement Learning | a3c, а3с, asynchronous methods | 0.002 | Asynchronous Methods for Deep Reinforcement Learning | a3c
A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence | dartmouth proposal, дартмутское предложение, дартмутская конференция, dartmouth workshop, dartmouth | 0.012 | A Proposal for the Dartmouth Summer Research Project on Artificial Intelligence | dartmouth proposal, dartmouth workshop
Minds, Brains, and Programs | chinese room, китайская комната, searle, сёрл, минды мозги и программы | 0.015 | Minds, Brains, and Programs | chinese room, searle
EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks | efficientnet, эффективнет | 0.006 | EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks | efficientnet
Swin Transformer | swin, свин трансформер | 0.004 | Swin Transformer | swin
Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer | t5, т5, t5 paper | 0.006 | Exploring the Limits of Transfer Learning with a Unified Text-to-Text Transformer | t5
Language Models are Unsupervised Multitask Learners | gpt-2, gpt2, gpt 2, гпт-2 | 0.012 | Language Models are Unsupervised Multitask Learners | gpt-2, gpt2
Improving Language Understanding by Generative Pre-Training | gpt-1, gpt1, gpt 1, гпт-1, generative pre-training | 0.006 | Improving Language Understanding by Generative Pre-Training | gpt-1, gpt1
Deep Contextualized Word Representations | elmo, эльмо, deep contextualized | 0.006 | Deep Contextualized Word Representations | elmo
Flamingo: a Visual Language Model for Few-Shot Learning | flamingo, фламинго | 0.001 | Flamingo: a Visual Language Model for Few-Shot Learning | flamingo
Segment Anything | sam, segment anything model, sam meta | 0.008 | Segment Anything | sam, segment anything model
Zero-Shot Text-to-Image Generation | dall-e, dalle, dall e, далли, dall-e paper | 0.008 | Zero-Shot Text-to-Image Generation | dall-e, dalle
Robust Speech Recognition via Large-Scale Weak Supervision | whisper, виспер, whisper paper | 0.006 | Robust Speech Recognition via Large-Scale Weak Supervision | whisper
Toolformer: Language Models Can Teach Themselves to Use Tools | toolformer, тулформер | 0.001 | Toolformer: Language Models Can Teach Themselves to Use Tools | toolformer
ReAct: Synergizing Reasoning and Acting in Language Models | react, react prompting, реакт агент | 0.003 | ReAct: Synergizing Reasoning and Acting in Language Models | react, react prompting
Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks | rag, раг, retrieval augmented generation, rag paper | 0.012 | Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks | rag, retrieval augmented generation
Mamba: Linear-Time Sequence Modeling with Selective State Spaces | mamba, мамба, ssm mamba | 0.006 | Mamba: Linear-Time Sequence Modeling with Selective State Spaces | mamba
Sparks of Artificial General Intelligence | sparks of agi, искры agi, sparks of agi paper | 0.004 | Sparks of Artificial General Intelligence | sparks of agi
On the Dangers of Stochastic Parrots | stochastic parrots, стохастические попугаи, bender, бендер | 0.008 | On the Dangers of Stochastic Parrots | stochastic parrots
Concrete Problems in AI Safety | concrete problems, concrete problems in ai safety | 0.002 | Concrete Problems in AI Safety | concrete problems
Explaining and Harnessing Adversarial Examples | adversarial examples, fgsm, состязательные примеры, explaining and harnessing | 0.004 | Explaining and Harnessing Adversarial Examples | adversarial examples, fgsm
Intriguing properties of neural networks | intriguing properties, szegedy | 0.002 | Intriguing properties of neural networks | intriguing properties
XGBoost: A Scalable Tree Boosting System | xgboost, иксджибуст, xg boost, xgboost paper | 0.012 | XGBoost: A Scalable Tree Boosting System | xgboost
Random Forests | random forest, случайный лес, breiman, бреймана, random forests breiman | 0.012 | Random Forests | random forest, breiman
Support-Vector Networks | svm, метод опорных векторов, support vector networks, cortes vapnik, вапник | 0.008 | Support-Vector Networks | svm, support vector networks
Greedy Function Approximation: A Gradient Boosting Machine | gradient boosting, градиентный бустинг, friedman, фридман | 0.006 | Greedy Function Approximation: A Gradient Boosting Machine | gradient boosting, friedman
A Decision-Theoretic Generalization of On-Line Learning | adaboost, адабуст, freund schapire, ада буст | 0.004 | A Decision-Theoretic Generalization of On-Line Learning | adaboost
Neural Architecture Search with Reinforcement Learning | nas, neural architecture search, поиск нейросетевых архитектур, zoph le | 0.002 | Neural Architecture Search with Reinforcement Learning | nas, neural architecture search
Learning to learn by gradient descent by gradient descent | learning to learn, l2l, learning to learn by gradient descent | 0.001 | Learning to learn by gradient descent by gradient descent | learning to learn
Deep Speech: Scaling up end-to-end speech recognition | deep speech, дип спич | 0.002 | Deep Speech: Scaling up end-to-end speech recognition | deep speech
WaveNet: A Generative Model for Raw Audio | wavenet, вейвнет, вейвнэт | 0.004 | WaveNet: A Generative Model for Raw Audio | wavenet
Neural Style Transfer | a neural algorithm of artistic style, style transfer, перенос стиля, neural style | 0.004 | A Neural Algorithm of Artistic Style | neural style transfer, style transfer
Deep Blue | deep blue ibm, дип блю, дип блю ibm | 0.002 | Deep Blue | deep blue ibm
Gödel, Escher, Bach | | | |
The Bitter Lesson | bitter lesson, горький урок, the bitter lesson sutton, горький урок саттона | 0.012 | The Bitter Lesson | bitter lesson
Weak Supervision | | | |
Deep Q-Learning | | | |
Distilling the Knowledge in a Neural Network | distillation, дистилляция, knowledge distillation, hinton distillation, distilling knowledge | 0.008 | Distilling the Knowledge in a Neural Network | knowledge distillation, distillation
Layer Normalization | layernorm, лейер норм, layer norm | 0.004 | Layer Normalization | layernorm, layer norm
Rectified Linear Units Improve Restricted Boltzmann Machines | relu paper, relu, nair hinton | 0.001 | Rectified Linear Units Improve Restricted Boltzmann Machines | relu paper
Understanding the difficulty of training deep feedforward neural networks | xavier initialization, glorot, инициализация ксавье, xavier init | 0.002 | Understanding the difficulty of training deep feedforward neural networks | xavier initialization, glorot
Delving Deep into Rectifiers | he initialization, kaiming init, kaiming initialization, he init | 0.002 | Delving Deep into Rectifiers | he initialization, kaiming
"""
R3 = "\n".join(l for l in R3.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and not l.startswith(("Deep Blue |", "The Bitter Lesson |")))
ROWS3 = [
    ("chatgpt", "это продукт, а не статья", "a product, not a paper"),
    ("gpt-4", "это модель, а не статья; у GPT-4 есть технический отчёт, а название статьи нужно точное", "gpt4", "a model, not a paper"),
    ("transformers", "это библиотека Hugging Face, а не статья", "a Hugging Face library, not a paper"),
    ("статья", "нужно назвать конкретную статью", "paper", "name a specific paper"),
    ("arxiv", "это сайт препринтов, а не статья", "a preprint site, not a paper"),
    ("tensorflow", "это библиотека, а не статья", "a library, not a paper"),
]

# ---------------- i24r4 statistics software ----------------
# Golden: en.wikipedia.org/wiki/Minitab (read 2026-12-31): "Developed at the Pennsylvania State University by researchers
# Barbara F. Ryan, Thomas A. Ryan, Jr., and Brian L. Joiner"; infobox release year 1972.
GOLDEN_R4 = ("Minitab", "программу в 1972 году написали исследователи Университета штата Пенсильвания Барбара Райан, Томас Райан-младший и Брайан Джойнер, чтобы преподавать статистику студентам",
             "researchers Barbara Ryan, Thomas Ryan Jr. and Brian Joiner developed it at Pennsylvania State University and released it in 1972")
R4 = """
R | эр, язык r, r language, r lang, r studio, rstudio, р, r project | 0.3 | R | r language, r lang, rstudio
Python | питон, пайтон, python pandas, пандас, pandas, питон pandas | 0.15 | Python | pandas, python pandas
SPSS | спсс, ibm spss, эс пи эс эс, спсс статистика, spss statistics, ibm spss statistics | 0.12 | SPSS | ibm spss, spss statistics
Excel | эксель, эксел, ms excel, microsoft excel, ексель | 0.1 | Excel | ms excel, microsoft excel
SAS | сас, sas institute, sas base, sas программа | 0.05 | SAS | sas institute
Stata | стата, стэта, stata statistics | 0.05 | Stata | stata statistics
MATLAB | матлаб, мэтлэб, matlab statistics toolbox, матлаб статистика | 0.04 | MATLAB | matlab statistics toolbox
Statistica | статистика statsoft, statsoft statistica, statistica statsoft, statistica 10, статистика программа | 0.04 | Statistica | statsoft statistica
JASP | джаспер, джэсп, jasp stats, jasp-stats | 0.02 | JASP | jasp stats
jamovi | джамови, jamovi stats, джаmovi | 0.012 | jamovi | jamovi stats
JMP | джамп, jmp sas, jmp statistical discovery | 0.01 | JMP | jmp sas
Minitab | минитаб, мини таб, minitab statistical software | 0.002 | Minitab | minitab statistical software
EViews | эвьюс, e views, eviews econometrics | 0.012 | EViews | e views
GraphPad Prism | graphpad, prism, граф пэд призм, prism graphpad, призм | 0.012 | GraphPad Prism | graphpad, prism
Gretl | гретл, gretl econometrics | 0.006 | Gretl | gretl econometrics
PSPP | пспп, gnu pspp | 0.004 | PSPP | gnu pspp
Julia | джулия, julia lang, julia language, julia stats | 0.012 | Julia | julia lang, julia language
Mathematica | математика, wolfram mathematica, wolfram, вольфрам, математика wolfram | 0.012 | Mathematica | wolfram mathematica, wolfram
Octave | октав, gnu octave, октава | 0.006 | GNU Octave | octave
Origin | origin pro, originpro, ориджин, ориджин про | 0.006 | OriginPro | origin, origin pro
SigmaPlot | сигмаплот, sigma plot | 0.003 | SigmaPlot | sigma plot
Statgraphics | статграфикс, stat graphics | 0.003 | Statgraphics | stat graphics
SYSTAT | систат, sys stat | 0.002 | SYSTAT | sys stat
NCSS | нцсс, ncss statistical software | 0.0015 | NCSS |
BMDP | бмдп, biomedical data package | 0.001 | BMDP | biomedical data package
GenStat | генстат, gen stat | 0.001 | GenStat | gen stat
MedCalc | медкалк, med calc | 0.003 | MedCalc | med calc
XLSTAT | иксэлстат, xl stat, xlstat excel | 0.002 | XLSTAT | xl stat
Stan | стан, stan bayesian, rstan, pystan | 0.006 | Stan | rstan, pystan
JAGS | джагс, just another gibbs sampler | 0.003 | JAGS | just another gibbs sampler
WinBUGS | винбагс, win bugs, openbugs, bugs, багс | 0.002 | WinBUGS | win bugs, openbugs, bugs
PyMC | пай эм си, pymc3, pymc4, pymc5, пимси | 0.004 | PyMC | pymc3, pymc4
S-PLUS | splus, s plus, эс плюс, s-plus tibco | 0.004 | S-PLUS | splus, s plus
S | язык s, s language, bell labs s, s lang | 0.0012 | S | s language
Mplus | эмплас, m plus, mplus muthen | 0.002 | Mplus | m plus
LISREL | лисрел, lis rel | 0.0012 | LISREL | lis rel
AMOS | амос, ibm amos, spss amos | 0.004 | AMOS | ibm amos, spss amos
Orange | оранж, orange data mining, orange3, orange canvas | 0.004 | Orange | orange data mining
RapidMiner | рапидмайнер, rapid miner | 0.004 | RapidMiner | rapid miner
KNIME | кнайм, найм, knime analytics | 0.004 | KNIME | knime analytics
Weka | века, weka machine learning | 0.004 | Weka | weka machine learning
SOFA Statistics | sofa, софа статистика, sofa stats | 0.0006 | SOFA Statistics | sofa
Epi Info | эпи инфо, epiinfo, epi-info | 0.0012 | Epi Info | epiinfo
OpenEpi | опен эпи, open epi | 0.0008 | OpenEpi | open epi
Design-Expert | design expert, стат эйз, stat-ease, stat ease | 0.0008 | Design-Expert | design expert, stat-ease
RATS | rats estima, рэтс, regression analysis of time series | 0.0008 | RATS | regression analysis of time series
GAUSS | гаусс, gauss aptech, gauss programming | 0.002 | GAUSS | gauss aptech
Ox | окс, ox oxmetrics, oxmetrics | 0.0008 | OxMetrics | ox, ox metrics
LIMDEP | лимдеп, nlogit | 0.001 | LIMDEP | nlogit
SHAZAM | шазам econometrics, shazam software | 0.0006 | SHAZAM | shazam software
Mathcad | маткад, math cad | 0.003 | Mathcad | math cad
Maple | мэйпл, мейпл, maple soft | 0.003 | Maple | maple soft
Statsmodels | статсмоделс, stats models | 0.004 | statsmodels | stats models
SciPy | сайпай, сайпи, sci py | 0.012 | SciPy | sci py
NumPy | нампай, num py, numpy stats | 0.01 | NumPy | num py
Seaborn | сиборн, seaborn stats | 0.003 | Seaborn |
scikit-learn | sklearn, сайкит лёрн, scikit learn, сайкит-лерн | 0.012 | scikit-learn | sklearn, scikit learn
Tableau | табло, tableau software | 0.004 | Tableau | tableau software
Power BI | пауэр би ай, power bi desktop, повер би ай, powerbi | 0.004 | Power BI | powerbi, power bi desktop
LibreOffice Calc | libreoffice, либре офис, calc, либреофис, openoffice calc | 0.006 | LibreOffice Calc | libreoffice, calc
Google Sheets | гугл таблицы, google таблицы, g sheets, гугл шитс | 0.006 | Google Sheets | gsheets, g sheets
SQL | эс кью эль, sql queries, sql сиквел | 0.004 | SQL | sql queries
Lisp-Stat | lispstat, лисп стат, lisp stat, xlisp-stat | 0.0006 | Lisp-Stat | lispstat, xlisp-stat
DataDesk | data desk, датадеск | 0.0006 | Data Desk | datadesk
StatView | статвью, stat view | 0.0008 | StatView | stat view
Systat Software | | | |
JuliaStats | juliastats, джулия статс | 0.0008 | JuliaStats | juliastats
Past | paleontological statistics, past paleontological | 0.0008 | PAST | paleontological statistics
Statsoft | | | |
Dstat | | | |
Statistix | статистикс, statistix analytical software | 0.001 | Statistix | statistix analytical software
Stat Trek | | | |
IBM SPSS Modeler | spss modeler, клементин, clementine, спсс моделер | 0.003 | SPSS Modeler | clementine, ibm spss modeler
Wolfram Alpha | wolframalpha, вольфрам альфа | 0.004 | Wolfram Alpha | wolframalpha
"""
R4 = "\n".join(l for l in R4.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and not l.startswith(("Systat Software", "Statsoft", "Dstat", "Stat Trek")))
ROWS4 = [
    ("статистика", "нужна конкретная программа или язык", "statistics", "a specific program or language is needed"),
    ("калькулятор", "нужна конкретная программа или язык", "calculator", "a specific program or language is needed"),
    ("word", "это текстовый редактор, а не программа для статистики", "a word processor, not statistics software"),
    ("powerpoint", "это презентации, а не статистика", "presentations, not statistics software"),
    ("photoshop", "это графический редактор, а не статистика", "a graphics editor, not statistics software"),
    ("c++", "это язык общего назначения, а не язык для статистики", "a general-purpose language, not a statistics language"),
    ("java", "это язык общего назначения, а не язык для статистики", "a general-purpose language, not a statistics language"),
    ("javascript", "это язык общего назначения, а не язык для статистики", "a general-purpose language, not a statistics language"),
]

# ---------------- i24r5 Python keyword ----------------
# Golden: en.wikipedia.org/wiki/Python_syntax_and_semantics (read 2026-12-31): "nonlocal was introduced in Python 3.0."
# and "Python 3 has 35 keywords or reserved words; they cannot be used as identifiers." plus "4 soft keywords".
# The list below is exactly the 35 reserved words of keyword.kwlist (checked with Python 3.12 on 2026-12-31).
GOLDEN_R5 = ("nonlocal", "это слово появилось только в Python 3.0: оно позволяет вложенной функции менять переменную внешней функции, а не создавать свою",
             "this word appeared only in Python 3.0: it lets a nested function change a variable of the enclosing function instead of creating its own")
R5 = """
def | дэф, деф, def keyword, define, определение функции | 0.6 | def | def keyword
if | иф, если, if keyword | 0.17 | if | if keyword
for | фор, для, цикл for, for keyword | 0.12 | for | for loop
while | вайл, пока, цикл while, while keyword | 0.08 | while | while loop
class | класс, клас, class keyword | 0.08 | class | class keyword
import | импорт, импортировать, import keyword | 0.07 | import | import keyword
return | ретурн, вернуть, возврат, return keyword | 0.07 | return | return keyword
else | элс, иначе, else keyword | 0.04 | else | else keyword
elif | элиф, иначе если, else if, elif keyword | 0.03 | elif | elif keyword
try | трай, попробовать, try keyword | 0.03 | try | try keyword
except | эксепт, исключение, except keyword | 0.025 | except | except keyword
finally | финали, наконец, finally keyword | 0.012 | finally | finally keyword
raise | рейз, выбросить, raise keyword | 0.015 | raise | raise keyword
with | виз, with keyword, с | 0.02 | with | with keyword
as | эз, как, as keyword | 0.02 | as | as keyword
from | фром, from keyword, из | 0.02 | from | from keyword
pass | пасс, пас, pass keyword | 0.025 | pass | pass keyword
break | брейк, прервать, break keyword | 0.025 | break | break keyword
continue | континью, продолжить, continue keyword | 0.02 | continue | continue keyword
lambda | лямбда, ламбда, lambda keyword | 0.03 | lambda | lambda keyword
yield | йилд, иелд, yield keyword, ёлд | 0.015 | yield | yield keyword
True | тру, истина, true keyword, true value | 0.03 | True | true value
False | фолс, ложь, false keyword | 0.03 | False | false value
None | нан, ничего, none keyword, none value, нан значение, none type | 0.025 | None | none value
and | энд, и, and keyword, логическое и | 0.025 | and | and keyword
or | ор, или, or keyword, логическое или | 0.025 | or | or keyword
not | нот, не, not keyword, логическое не | 0.025 | not | not keyword
in | ин, в, in keyword | 0.025 | in | in keyword
is | является, is keyword | 0.02 | is | is keyword
del | дел, удалить, del keyword | 0.012 | del | del keyword
global | глобал, глобальный, global keyword | 0.012 | global | global keyword
nonlocal | нонлокал, нон локал, не локальный, nonlocal keyword, non local, nonlocal python | 0.002 | nonlocal | non local, nonlocal keyword
assert | ассерт, утверждение, assert keyword | 0.012 | assert | assert keyword
async | асинк, ейсинк, async keyword, асинхронный | 0.012 | async | async keyword
await | эвейт, авейт, await keyword, ждать | 0.012 | await | await keyword
"""
ROWS5 = [
    ("print", "в Python 3 это функция, а не ключевое слово", "a function in Python 3, not a keyword"),
    ("exec", "в Python 3 это функция, а не ключевое слово", "a function in Python 3, not a keyword"),
    ("len", "это встроенная функция, а не ключевое слово", "a built-in function, not a keyword"),
    ("range", "это встроенный тип, а не ключевое слово", "a built-in type, not a keyword"),
    ("self", "это обычное имя первого аргумента, а не ключевое слово", "an ordinary name of the first argument, not a keyword"),
    ("match", "это мягкое ключевое слово, его можно использовать как имя", "a soft keyword, it can still be used as a name"),
    ("case", "это мягкое ключевое слово, его можно использовать как имя", "a soft keyword, it can still be used as a name"),
    ("switch", "в Python нет такого слова", "Python has no such word"),
    ("null", "в Python нет такого слова, есть None", "Python has no such word"),
    ("ключевое слово", "нужно назвать конкретное слово", "keyword", "name a specific word"),
]

# ---------------- i24r6 tech company that no longer exists ----------------
# Golden: en.wikipedia.org/wiki/Be_Inc. (read 2026-12-31): "Be, Inc. announced on August 16, 2001, that Palm, Inc. would
# acquire the company for a sum of US$11 million."; it "created and developed the BeOS and BeIA operating systems."
GOLDEN_R6 = ("Be Inc.", "создала операционную систему BeOS; 16 августа 2001 года объявили, что Palm купит компанию всего за 11 миллионов долларов",
             "the company that created the BeOS operating system; on 16 August 2001 it was announced that Palm would acquire it for just 11 million dollars")
R6 = """
Sun Microsystems | сан майкрософтс, сан микросистемс, сан, sun, сан микросистемы | 0.4 | Sun Microsystems | sun
Netscape | нетскейп, netscape communications, нетскейп коммуникейшнс | 0.1 | Netscape | netscape communications
Digital Equipment Corporation | dec, дец, digital equipment, диджитал эквипмент, дек | 0.06 | Digital Equipment Corporation | dec, digital equipment
Compaq | компак, компаq | 0.06 | Compaq |
Nokia Mobile | | | |
Palm | палм, palm inc, palm computing, palm pilot | 0.04 | Palm | palm inc
Commodore | коммодор, commodore international | 0.06 | Commodore | commodore international
Atari Corporation | | | |
Silicon Graphics | sgi, сгай, силикон графикс, silicon graphics international | 0.04 | Silicon Graphics | sgi
Novell | новелл, нoвелл | 0.04 | Novell |
Borland | борланд, borland software | 0.04 | Borland | borland software
Lotus Development | lotus, лотус, lotus software | 0.02 | Lotus Development | lotus
Wang Laboratories | wang, ванг | 0.012 | Wang Laboratories | wang
Control Data Corporation | cdc, control data, цдц | 0.01 | Control Data Corporation | control data, cdc
Cray Research | cray, крей, крэй | 0.015 | Cray Research | cray
Thinking Machines | thinking machines corporation, синкинг машинс | 0.004 | Thinking Machines Corporation | thinking machines
3dfx | 3dfx interactive, 3дфх, 3dfx interactive voodoo | 0.02 | 3dfx Interactive | 3dfx
Cyrix | сайрикс, сирикс | 0.008 | Cyrix |
Transmeta | трансмета | 0.006 | Transmeta |
AltaVista | альтависта, alta vista | 0.03 | AltaVista | alta vista
Lycos | лайкос | 0.012 | Lycos |
Excite | эксайт | 0.012 | Excite |
Napster | напстер | 0.02 | Napster |
GeoCities | геосити, джиосити, geo cities | 0.03 | GeoCities | geo cities
Friendster | френдстер | 0.012 | Friendster |
Orkut | оркут | 0.012 | Orkut |
Vine | вайн, vine app | 0.012 | Vine | vine app
MySpace | майспейс, my space | 0.02 | Myspace | my space
CompuServe | компьюсерв, compu serve | 0.012 | CompuServe | compu serve
Prodigy | продиджи | 0.006 | Prodigy |
Nortel | нортел, nortel networks | 0.02 | Nortel | nortel networks
Lucent | лусент, lucent technologies | 0.01 | Lucent Technologies | lucent
Motorola Mobility | моторола мобилити, motorola | 0.01 | Motorola Mobility |
Sony Ericsson | сони эрикссон, сони эриксон, sonyericsson | 0.012 | Sony Ericsson | sonyericsson
Siemens Mobile | siemens, сименс мобайл | 0.004 | Siemens Mobile |
BenQ Mobile | benq mobile, бенку мобайл | 0.0012 | BenQ Mobile | benq
Kodak | | | |
Be Inc. | be, be inc, би инк, бе инк, beos, би-ос | 0.002 | Be Inc. | be, beos
NeXT | некст, next computer, next inc | 0.015 | NeXT | next computer, next inc
General Magic | дженерал мэджик, general magic inc | 0.003 | General Magic | general magic inc
Symbolics | симболикс | 0.003 | Symbolics |
Ashton-Tate | эштон-тейт, ashton tate, эштон тейт | 0.004 | Ashton-Tate | ashton tate
Digital Research | диджитал рисерч, digital research inc, dri | 0.012 | Digital Research | dri, digital research inc
WordPerfect Corporation | wordperfect, ворд перфект, вордперфект | 0.012 | WordPerfect Corporation | wordperfect
Netcom | нетком | 0.0012 | Netcom |
Gateway Computers | gateway, гейтвей | 0.006 | Gateway | gateway computers
Packard Bell | паккард белл | 0.003 | Packard Bell |
Sinclair Research | sinclair, синклер, sinclair computers | 0.02 | Sinclair Research | sinclair
Acorn Computers | acorn, эйкорн, акорн | 0.012 | Acorn Computers | acorn
Amstrad | амстрад | 0.008 | Amstrad |
Atari Inc | atari, атари | 0.012 | Atari Inc. | atari
Sega Hardware | | | |
Kaypro | кейпро | 0.0012 | Kaypro |
Osborne Computer Corporation | osborne, осборн | 0.003 | Osborne Computer Corporation | osborne
Tandy | тэнди, tandy corporation, radioshack | 0.006 | Tandy |
Sierra Online | sierra, сьерра, sierra on-line | 0.006 | Sierra On-Line | sierra
Looking Glass Studios | looking glass, лукинг гласс | 0.002 | Looking Glass Studios | looking glass
Westwood Studios | westwood, вествуд | 0.008 | Westwood Studios | westwood
Bullfrog | буллфрог, bullfrog productions | 0.006 | Bullfrog Productions | bullfrog
MicroProse | микропроуз | 0.006 | MicroProse |
Ion Storm | айон сторм, ion storm | 0.003 | Ion Storm |
3D Realms | 3д реалмс, 3d realms | 0.002 | 3D Realms |
Black Isle Studios | black isle, блэк айл | 0.002 | Black Isle Studios | black isle
Yahoo Inc | | | |
Skype Technologies | skype, скайп | 0.02 | Skype Technologies | skype
Sun Hold | | | |
Yota Devices | yota, йота | 0.0008 | Yota Devices | yota
Opera Mini | | | |
AOL Time Warner | | | |
Mandrake Software | mandrake, mandriva, мандрейк, мандрива | 0.003 | Mandriva | mandrake
Caldera | калдера, caldera systems, sco group, sco | 0.003 | Caldera Systems | caldera, sco group
Corel | корел | 0.0012 | Corel |
MySQL AB | mysql ab, майэсквэл аб | 0.006 | MySQL AB | mysql
Sybase | сайбейс, сибейс | 0.006 | Sybase |
Informix | информикс | 0.008 | Informix |
Ingres | ингрес | 0.0015 | Ingres |
PeopleSoft | пиплсофт | 0.008 | PeopleSoft |
Siebel Systems | siebel, сибель | 0.004 | Siebel Systems | siebel
BEA Systems | bea, bea weblogic | 0.004 | BEA Systems | bea
Macromedia | макромедиа, macromedia flash | 0.04 | Macromedia |
Lernout & Hauspie | lernout hauspie, l&h | 0.0006 | Lernout & Hauspie | l&h
Hotmail | хотмэйл, хотмейл | 0.012 | Hotmail |
Xdrive | | | |
Pets.com | petscom, петс ком | 0.0008 | Pets.com | petscom
Webvan | вебван | 0.0012 | Webvan |
Boo.com | boo, бу ком | 0.0008 | Boo.com | boo
eToys | итойс, etoys | 0.0008 | eToys |
Theranos | | | |
Nokia Siemens Networks | | | |
Рамблер | | | |
"""
R6 = "\n".join(l for l in R6.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and not l.startswith(("Palm |", "Hotmail |", "Skype Technologies |", "Macromedia |", "Atari Inc |", "Yota Devices |", "Opera Mini")) or l.startswith("Be Inc."))
ROWS6 = [
    ("google", "эта компания работает", "this company still exists"),
    ("microsoft", "эта компания работает", "this company still exists"),
    ("apple", "эта компания работает", "this company still exists"),
    ("ibm", "эта компания работает", "this company still exists"),
    ("intel", "эта компания работает", "this company still exists"),
    ("yahoo", "эта компания работает", "this company still exists"),
    ("компания", "нужно назвать конкретную компанию", "company", "name a specific company"),
]

# ---------------- i24r7 gaming peripherals brand ----------------
# Golden: en.wikipedia.org/wiki/Mad_Catz (read 2026-12-31): the company "ceased operations on March 30, 2017, and filed a
# voluntary petition for relief under Chapter 7"; "In January 2018, Mad Catz Global Limited, a Hong Kong-based company,
# relaunched the brand" (CES 2018). The article's infobox says Chapter 11: not used here.
GOLDEN_R7 = ("Mad Catz", "компания прекратила работу 30 марта 2017 года и подала на банкротство, а в январе 2018 года бренд возродила гонконгская фирма Mad Catz Global",
             "the company ceased operations on 30 March 2017 and filed for bankruptcy, and in January 2018 a Hong Kong firm, Mad Catz Global, relaunched the brand")
R7 = """
Logitech | лоджитек, логитек, логитэч, лоджитэк, logitech g, logi | 0.3 | Logitech | logitech g, logi
Razer | рейзер, разер, рэйзер | 0.2 | Razer | razer inc
SteelSeries | стилсириз, стилсерис, стил сириз, steel series | 0.08 | SteelSeries | steel series
Corsair | корсар, корсейр, corsair gaming | 0.08 | Corsair | corsair gaming
HyperX | хайперх, гиперх, hyper x, хаппер икс | 0.07 | HyperX | hyper x
A4Tech | а4тек, a4 tech, a4tech bloody, bloody, блади | 0.04 | A4Tech | a4 tech, bloody
Redragon | редрагон, red dragon, ред драгон | 0.035 | Redragon | red dragon
Cooler Master | кулер мастер, coolermaster, cm storm | 0.02 | Cooler Master | coolermaster, cm storm
Roccat | роккат, рокат, роккат, roccat gaming | 0.025 | Roccat | roccat gaming
Zowie | зови, zowie benq, benq zowie | 0.012 | Zowie | benq zowie
Glorious | глориус, glorious pc gaming race, glorious gaming | 0.015 | Glorious | glorious pc gaming race
Ducky | дакки, ducky channel | 0.008 | Ducky | ducky channel
Keychron | кейхрон, кейкрон | 0.015 | Keychron |
ASUS ROG | rog, асус рог, asus, асус, republic of gamers | 0.04 | ASUS ROG | rog, asus, republic of gamers
MSI | эмэсай, мси, msi gaming | 0.02 | MSI | msi gaming
HP Omen | omen, омен, hp omen | 0.008 | HP Omen | omen
Turtle Beach | тертл бич, turtle beach gaming, черепаха | 0.025 | Turtle Beach | turtlebeach
ASTRO Gaming | astro, астро, astro gaming | 0.012 | ASTRO Gaming | astro
JBL Quantum | jbl, джейбиэл, jbl quantum series | 0.012 | JBL Quantum | jbl
Cougar | кугар, cougar gaming | 0.008 | Cougar | cougar gaming
Mad Catz | мэд кэтз, мэд катс, mad catz, madcatz, mad катс | 0.002 | Mad Catz | madcatz
Sharkoon | шаркун, шаркон | 0.004 | Sharkoon |
Trust Gaming | trust, траст, trust gxt, gxt | 0.01 | Trust Gaming | trust, trust gxt
Genesis | дженезис, genesis natec, natec genesis | 0.003 | Genesis (Natec) | genesis, natec genesis
Hama uRage | hama, хама, urage, ураж | 0.002 | Hama uRage | hama, urage
Thermaltake | термалтейк, tt esports, tt эспортс, thermaltake tt esports | 0.008 | Thermaltake | tt esports
Gigabyte Aorus | aorus, аорус, gigabyte, гигабайт | 0.012 | Gigabyte Aorus | aorus, gigabyte
Ozone | озон гейминг, ozone gaming | 0.0012 | Ozone Gaming | ozone
Xtrfy | экстрафай, xtrfy gaming | 0.0012 | Xtrfy |
Endgame Gear | эндгейм гир, endgame gear xm1 | 0.0012 | Endgame Gear | endgame
Finalmouse | файнлмаус, final mouse | 0.0025 | Finalmouse | final mouse
Pulsar | пульсар, pulsar gaming gears, pulsar gaming | 0.003 | Pulsar Gaming Gears | pulsar
Lamzu | ламзу | 0.0008 | Lamzu |
Wooting | вутинг | 0.003 | Wooting |
Varmilo | вармило | 0.002 | Varmilo |
Leopold | леопольд, leopold keyboard | 0.0015 | Leopold | leopold keyboard
Filco | филко | 0.0015 | Filco |
Cherry | черри, cherry mx, cherry keyboards | 0.01 | Cherry | cherry mx
Das Keyboard | дас кейборд, das keyboard gaming | 0.002 | Das Keyboard |
Royal Kludge | роял клудж, rk, royal kludge rk | 0.008 | Royal Kludge | rk
Akko | акко | 0.008 | Akko |
Epomaker | эпомейкер | 0.003 | Epomaker |
NZXT | эн зи икс ти, нзхт, nzxt gaming | 0.004 | NZXT | nzxt gaming
Alienware | эйлиенвэр, алиенвар, dell alienware | 0.015 | Alienware | dell alienware
Mionix | мионикс | 0.0012 | Mionix |
Func | функ, func gaming | 0.0008 | Func | func gaming
Tesoro | тесоро | 0.002 | Tesoro |
Qpad | кьюпад | 0.0008 | Qpad |
Plantronics RIG | rig, ригa, plantronics, плантроникс | 0.003 | Plantronics RIG | rig, plantronics
Creative | креатив, creative sound blaster, sound blaster, саунд бластер | 0.006 | Creative Sound BlasterX | creative, sound blaster
Audio-Technica | audio technica, аудио текника, ath | 0.004 | Audio-Technica | audio technica
Sennheiser | зенхайзер, сенхайзер, sennheiser gaming, gsp | 0.012 | Sennheiser | sennheiser gaming
Sades | сейдс, sades gaming | 0.003 | Sades |
Defender | дефендер, defender gaming | 0.004 | Defender | defender gaming
Oklick | окклик, оклик | 0.004 | Oklick |
Gembird | гембирд | 0.002 | Gembird |
Havit | хавит | 0.003 | Havit |
Rapoo | рапу, рапо | 0.004 | Rapoo |
Marvo | марво | 0.002 | Marvo |
Fantech | фантек | 0.002 | Fantech |
Xiaomi Gaming | xiaomi, сяоми, mi gaming, black shark | 0.003 | Xiaomi Gaming | xiaomi, black shark
Dareu | дару | 0.001 | Dareu |
Ajazz | аджазз | 0.001 | Ajazz |
Zalman | залман | 0.003 | Zalman |
Genius | дженис, genius gaming, genius gx | 0.004 | Genius | genius gaming
Microsoft | майкрософт, microsoft sidewinder, sidewinder, сайдвиндер | 0.01 | Microsoft Sidewinder | microsoft, sidewinder
Saitek | сайтек | 0.004 | Saitek |
Thrustmaster | трастмастер | 0.006 | Thrustmaster |
Fanatec | фанатек | 0.002 | Fanatec |
Madcatz | | | |
Anne Pro | anne pro, анна про, obins, obins anne pro | 0.002 | Anne Pro | obins
Nacon | нэкон | 0.0015 | Nacon |
PowerA | пауэра | 0.001 | PowerA |
Hori | хори | 0.001 | Hori |
SteelSeries Arctis | arctis, арктис | 0.0012 | SteelSeries Arctis | arctis
Бирюза | | | |
"""
R7 = "\n".join(l for l in R7.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and not l.startswith(("Madcatz", "SteelSeries Arctis", "Бирюза")))
ROWS7 = [
    ("apple", "это не игровой бренд мышей, клавиатур или гарнитур", "not a gaming brand of mice, keyboards or headsets"),
    ("dell", "это бренд компьютеров, а не игровой периферии", "a computer brand, not a gaming peripherals brand"),
    ("nvidia", "это производитель видеокарт, а не мышей, клавиатур или гарнитур", "a graphics card maker, not mice, keyboards or headsets"),
    ("intel", "это производитель процессоров, а не периферии", "a processor maker, not a peripherals brand"),
    ("sony", "нужен бренд игровых мышей, клавиатур или гарнитур, а не консоль", "playstation", "a gaming mouse, keyboard or headset brand is needed, not a console"),
    ("мышь", "нужен бренд, а не вид устройства", "mouse", "a brand is needed, not a device type"),
    ("клавиатура", "нужен бренд, а не вид устройства", "keyboard", "a brand is needed, not a device type"),
    ("наушники", "нужен бренд, а не вид устройства", "headset", "a brand is needed, not a device type"),
]

rare = [
    P("i24r1", "Назовите компьютерную или видеоигру, вышедшую до 2000 года", "Любая платформа, как Tetris",
      "Name a computer or video game released before 2000", "Any platform, like Tetris",
      ["игра", "компьютерная игра", "видеоигра", "игра до 2000"], ["game", "video game", "computer game", "the", "a"], R1, ROWS1,
      "Засчитывать компьютерные и видеоигры любой платформы (аркады, приставки, ПК, карманные), впервые вышедшие до 1 января 2000 года, в том числе учебные и научные (Tennis for Two, Spacewar!). Продолжения тоже считаются, если вышли до 2000 года; серия без номера (Mario, Zelda, Doom) считается её первой игрой. Игры, вышедшие в 2000 году и позже, и общие слова не засчитывать.",
      "Count computer and video games of any platform (arcade, console, PC, handheld) first released before 1 January 2000, including educational and scientific ones (Tennis for Two, Spacewar!). Sequels count if released before 2000; a series name without a number (Mario, Zelda, Doom) counts as its first game. Games released in 2000 or later and general words do not count.",
      GOLDEN_R1),
    P("i24r2", "Назовите термин вида «как услуга» (as a service)", "Сокращение или полное название, как SaaS",
      "Name an \"as a service\" term", "The acronym or full form, like SaaS",
      ["как услуга", "как сервис", "услуга", "сервис", "as a service"], ["as a service", "aas", "service", "the", "a"], R2, ROWS2,
      "Засчитывать термины вида «X как услуга» (X as a Service), сокращённые (SaaS, FaaS) или полностью (Software as a Service), в том числе из безопасности и преступного мира (Ransomware as a service). Термины с одинаковым сокращением и разным смыслом (DaaS как рабочий стол и как данные; BaaS как бэкенд и как блокчейн) считаются одним ответом. IaC («как код») и другие слова не засчитывать.",
      "Count terms of the form X as a Service, as acronyms (SaaS, FaaS) or in full (Software as a Service), including security and crime ones (Ransomware as a service). Terms with the same acronym and different meaning (DaaS as desktop and as data; BaaS as backend and as blockchain) are one answer. IaC (as code) and other words do not count.",
      GOLDEN_R2),
    P("i24r3", "Назовите знаменитую научную статью по ИИ или машинному обучению", "Название или привычное имя, как Attention Is All You Need",
      "Name a famous AI or machine learning research paper", "Title or common name, like Attention Is All You Need",
      ["статья", "научная статья", "paper", "работа", "публикация"], ["paper", "article", "research paper", "publication", "the", "a"], R3, ROWS3,
      "Засчитывать научные статьи по ИИ и машинному обучению, по названию или по общепринятому имени (Transformer, ResNet, GAN, тест Тьюринга). Статья и модель с тем же именем (BERT, GPT-3, AlexNet) считаются одним ответом. Продукты (ChatGPT), библиотеки (TensorFlow), сайты (arXiv), книги и общие слова не засчитывать.",
      "Count research papers on AI and machine learning, by title or by common name (Transformer, ResNet, GAN, the Turing test). A paper and the model of the same name (BERT, GPT-3, AlexNet) are one answer. Products (ChatGPT), libraries (TensorFlow), sites (arXiv), books and general words do not count.",
      GOLDEN_R3),
    P("i24r4", "Назовите программу или язык для статистики", "Как R или SPSS",
      "Name software or a language for statistics", "Like R or SPSS",
      ["программа", "язык", "язык для статистики", "программа для статистики", "статистика", "пакет"], ["software", "program", "language", "statistics software", "statistics", "package", "the", "a"], R4, ROWS4,
      "Засчитывать программы, пакеты и языки, которые применяют для статистики и анализа данных: специальные (R, SPSS, SAS, Stata, Minitab, JASP), универсальные (Python, MATLAB, Excel) и библиотеки (SciPy, statsmodels). Pandas считается Python; SciPy, NumPy и statsmodels считаются отдельными ответами. Языки общего назначения без статистического применения (C++, Java), текстовые редакторы и общие слова не засчитывать.",
      "Count programs, packages and languages used for statistics and data analysis: dedicated (R, SPSS, SAS, Stata, Minitab, JASP), general (Python, MATLAB, Excel) and libraries (SciPy, statsmodels). Pandas counts as Python; SciPy, NumPy and statsmodels are separate answers. General-purpose languages without statistical use (C++, Java), word processors and general words do not count.",
      GOLDEN_R4),
    P("i24r5", "Назовите ключевое слово Python", "Зарезервированные слова, как def",
      "Name a Python keyword", "Reserved words, like def",
      ["ключевое слово", "слово", "зарезервированное слово", "оператор", "команда"], ["keyword", "reserved word", "word", "statement", "the", "a"], R5, ROWS5,
      "Засчитывать зарезервированные слова Python 3: их 35 (False, None, True, and, as, assert, async, await, break, class, continue, def, del, elif, else, except, finally, for, from, global, if, import, in, is, lambda, nonlocal, not, or, pass, raise, return, try, while, with, yield). Мягкие ключевые слова (match, case, type, _), встроенные функции (print, len), слова Python 2 (exec) и слова других языков (switch, null) не засчитывать.",
      "Count the reserved words of Python 3: there are 35 (False, None, True, and, as, assert, async, await, break, class, continue, def, del, elif, else, except, finally, for, from, global, if, import, in, is, lambda, nonlocal, not, or, pass, raise, return, try, while, with, yield). Soft keywords (match, case, type, _), built-in functions (print, len), Python 2 words (exec) and words of other languages (switch, null) do not count.",
      GOLDEN_R5),
    P("i24r6", "Назовите IT-компанию, которой больше нет", "Закрылась, обанкротилась или полностью поглощена, как Sun Microsystems",
      "Name a tech company that no longer exists", "Closed, bankrupt or fully absorbed, like Sun Microsystems",
      ["компания", "ит-компания", "it-компания", "корпорация", "фирма"], ["company", "tech company", "corporation", "firm", "the", "a"], R6, ROWS6,
      "Засчитывать IT-компании, которых больше нет как самостоятельных: закрылись, обанкротились или целиком поглощены и исчезли как компания (Sun Microsystems, Netscape, Compaq, DEC, 3dfx, Be Inc.). Сервисы и продукты, у которых нет отдельной компании (Vine, GeoCities), засчитывать по названию. Компании, которые работают (Google, Microsoft, Yahoo), и общие слова не засчитывать.",
      "Count tech companies that no longer exist as independent ones: closed, bankrupt or fully absorbed and gone as a company (Sun Microsystems, Netscape, Compaq, DEC, 3dfx, Be Inc.). Services and products without a separate company (Vine, GeoCities) count by name. Companies that still operate (Google, Microsoft, Yahoo) and general words do not count.",
      GOLDEN_R6),
    P("i24r7", "Назовите бренд игровых мышей, клавиатур или гарнитур", "Как Logitech или Razer",
      "Name a brand of gaming mice, keyboards or headsets", "Like Logitech or Razer",
      ["бренд", "игровой бренд", "производитель", "периферия", "компания"], ["brand", "gaming brand", "maker", "manufacturer", "peripherals", "the", "a"], R7, ROWS7,
      "Засчитывать бренды и производителей игровых мышей, клавиатур и гарнитур любой страны, нынешние и закрытые (Mad Catz): специализированные (Razer, SteelSeries, Logitech G) и общие, у которых есть игровая линия (ASUS ROG, MSI, Sennheiser). Сам игровой компьютерный бренд без периферии, производителей видеокарт и общие слова не засчитывать.",
      "Count brands and makers of gaming mice, keyboards and headsets from any country, current and closed (Mad Catz): specialised (Razer, SteelSeries, Logitech G) and general ones with a gaming line (ASUS ROG, MSI, Sennheiser). Computer brands without peripherals, graphics card makers and general words do not count.",
      GOLDEN_R7),
]

write_day(24, rare, OUT, EN_OUT, "gen_it_day24.py")
