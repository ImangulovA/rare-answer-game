"""Generate content/it/days/day3.json and content/it/en/day3_en.txt (IT Edition day 3 = 2027-01-03).

Usage (from the project folder):
    python scripts/it/gen_it_day3.py content/it/days/day3.json content/it/en/day3_en.txt
    python scripts/add_en.py content/it/days/day3.json content/it/en/day3_en.txt
    python scripts/it/verify_it_day.py content/it/days/day3.json

Prompts: content/it/candidates_days0-6.json (day 3; i3r8x is a spare and is skipped). Spec: docs/IT_EDITION_ANSWERS_SPEC.md.
Answer line: Ru | ru aliases | share | En | en aliases. Shares are eyeball estimates (unverified).
Golden facts checked on Wikipedia on 2026-12-30 (URL + quote above each prompt).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from it_lib_d234 import prompt, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i3r1 video game console ----------------
# Golden: en.wikipedia.org/wiki/Vectrex (read 2026-12-30): "The Vectrex is a vector display-based home video game
# console"; "first released for the North American market in October 1982"; "had an integrated (vertically
# oriented) monochrome CRT monitor".
R1 = """
PlayStation | плейстейшен, плойка, sony playstation, ps, ps1, psx, пс | 0.3 | PlayStation | ps1, psx, sony playstation, ps
PlayStation 2 | ps2, плейстейшен 2, пс2, пс 2, плойка 2 | 0.1 | PlayStation 2 | ps2
PlayStation 4 | ps4, плейстейшен 4, пс4, пс 4 | 0.06 | PlayStation 4 | ps4
PlayStation 5 | ps5, плейстейшен 5, пс5, пс 5 | 0.06 | PlayStation 5 | ps5
PlayStation 3 | ps3, плейстейшен 3, пс3, пс 3 | 0.04 | PlayStation 3 | ps3
Xbox | иксбокс, икс бокс, хбокс, microsoft xbox | 0.12 | Xbox | microsoft xbox
Xbox 360 | иксбокс 360, xbox360, хбокс 360 | 0.06 | Xbox 360 | xbox360
Xbox One | иксбокс ван, xbox one, хбокс ван | 0.04 | Xbox One | xboxone
Xbox Series X | xbox series, series x, иксбокс сириес | 0.03 | Xbox Series X | xbox series, series x
Nintendo Switch | switch, свитч, нинтендо свитч | 0.09 | Nintendo Switch | switch
Nintendo Switch 2 | switch 2, свитч 2 | 0.015 | Nintendo Switch 2 | switch 2
Dendy | денди, dandy | 0.05 | Dendy (Famiclone) | dandy
NES | nintendo entertainment system, нес, нинтендо | 0.03 | Nintendo Entertainment System | nes, nintendo
Famicom | фамиком | 0.004 | Famicom | family computer
Super Nintendo | snes, super nes, супер нинтендо, супер нес, super famicom | 0.03 | Super Nintendo (SNES) | snes, super nes
Nintendo 64 | n64, нинтендо 64 | 0.025 | Nintendo 64 | n64
GameCube | гейм кьюб, геймкуб, нинтендо гейм кьюб | 0.015 | GameCube | game cube
Wii | вии, нинтендо вии | 0.04 | Wii | nintendo wii
Wii U | вии ю | 0.01 | Wii U |
Game Boy | gameboy, гейм бой, геймбой | 0.04 | Game Boy | gameboy
Game Boy Color | gameboy color, гейм бой колор | 0.004 | Game Boy Color | gameboy color
Game Boy Advance | gba, гейм бой адванс | 0.015 | Game Boy Advance | gba
Nintendo DS | ds, нинтендо дс | 0.03 | Nintendo DS | ds
Nintendo 3DS | 3ds, нинтендо 3дс | 0.01 | Nintendo 3DS | 3ds
Game & Watch | game and watch, гейм энд вотч | 0.002 | Game & Watch | game and watch
Sega Mega Drive | mega drive, мегадрайв, мега драйв, sega genesis, genesis, сега, sega, сега мегадрайв | 0.05 | Sega Genesis (Mega Drive) | mega drive, genesis, sega
Sega Master System | master system, сега мастер систем | 0.006 | Sega Master System | master system
Sega Saturn | saturn, сега сатурн, сатурн | 0.015 | Sega Saturn | saturn
Sega Dreamcast | dreamcast, дримкаст, сега дримкаст | 0.02 | Sega Dreamcast | dreamcast
Game Gear | гейм гир | 0.004 | Game Gear | sega game gear
Sega 32X | 32x | 0.0008 | Sega 32X | 32x
Sega CD | mega cd, мега сд | 0.0008 | Sega CD | mega cd
Sega Nomad | | 0.0005 | Sega Nomad |
Sega Pico | | 0.0003 | Sega Pico |
PSP | psp, пэ эс пэ, sony psp, playstation portable | 0.025 | PlayStation Portable (PSP) | psp, playstation portable
PS Vita | psp vita, vita, виту, playstation vita | 0.01 | PlayStation Vita | ps vita, vita
Steam Deck | стим дек, steamdeck | 0.015 | Steam Deck | steamdeck
Atari 2600 | атари 2600, atari, атари | 0.012 | Atari 2600 | atari, atari vcs
Atari 5200 | атари 5200 | 0.0008 | Atari 5200 |
Atari 7800 | атари 7800 | 0.001 | Atari 7800 |
Atari Jaguar | jaguar, ягуар, атари ягуар | 0.003 | Atari Jaguar | jaguar
Atari Lynx | lynx, атари линкс | 0.001 | Atari Lynx | lynx
ColecoVision | колеко, колековижн | 0.002 | ColecoVision | coleco
Intellivision | интеллевижн | 0.002 | Intellivision |
Magnavox Odyssey | odyssey, одиссей, одиссея, магнавокс одиссей | 0.002 | Magnavox Odyssey | odyssey
Fairchild Channel F | channel f | 0.0006 | Fairchild Channel F | channel f
Neo Geo | нео джио, неогео | 0.002 | Neo Geo | neogeo
Neo Geo Pocket | neo geo pocket color | 0.0004 | Neo Geo Pocket |
TurboGrafx-16 | pc engine, turbografx, пк энджин | 0.002 | TurboGrafx-16 (PC Engine) | pc engine, turbografx
3DO | 3do interactive multiplayer, 3до | 0.002 | 3DO | 3do interactive multiplayer
Philips CD-i | cd-i, cdi, сд-ай | 0.002 | Philips CD-i | cd-i, cdi
Amiga CD32 | cd32 | 0.0008 | Amiga CD32 | cd32
Apple Pippin | pippin | 0.0005 | Apple Pippin | pippin
Amstrad GX4000 | gx4000 | 0.0005 | Amstrad GX4000 | gx4000
Virtual Boy | виртуал бой | 0.002 | Virtual Boy |
Vectrex | вектрекс | 0.002 | Vectrex |
Nokia N-Gage | n-gage, ngage, нокиа н-гейдж | 0.002 | Nokia N-Gage | n-gage, ngage
WonderSwan | | 0.0005 | WonderSwan |
Playdate | плейдейт | 0.0008 | Playdate |
Ouya | ouya, оуя | 0.001 | Ouya |
ROG Ally | asus rog ally | 0.001 | ROG Ally | asus rog ally
Gizmondo | | 0.0004 | Gizmondo |
Zeebo | | 0.0003 | Zeebo |
PC-FX | | 0.0003 | PC-FX |
Pokémon Mini | pokemon mini, покемон мини | 0.0003 | Pokémon Mini | pokemon mini
Analogue Pocket | | 0.0003 | Analogue Pocket |
"""

# ---------------- i3r2 Turing Award winner ----------------
# Golden: en.wikipedia.org/wiki/Frances_Allen (read 2026-12-30): "Allen was the first woman to become an IBM
# Fellow, and in 2006 became the first woman to win the Turing Award."
# Winner list from the ACM A.M. Turing Award list (acm.org/media-center/.../turing-award) as known; names verified by memory
# and cross-checked only for Allen (unverified for the rest, all are widely documented laureates).
R2 = """
Джеффри Хинтон | хинтон, hinton, geoffrey hinton | 0.3 | Geoffrey Hinton | hinton
Дональд Кнут | кнут, кнуд, knuth, donald knuth | 0.14 | Donald Knuth | knuth
Эдсгер Дейкстра | дейкстра, дийкстра, dijkstra, edsger dijkstra | 0.13 | Edsger Dijkstra | dijkstra
Ян Лекун | лекун, лекан, lecun, yann lecun | 0.1 | Yann LeCun | lecun
Йошуа Бенжио | бенжио, bengio, yoshua bengio | 0.09 | Yoshua Bengio | bengio
Деннис Ритчи | ритчи, ritchie, dennis ritchie | 0.06 | Dennis Ritchie | ritchie
Кен Томпсон | томпсон, thompson, ken thompson | 0.04 | Ken Thompson | thompson
Тони Хоар | хоар, хоор, hoare, tony hoare, c. a. r. hoare | 0.04 | Tony Hoare | hoare
Тим Бернерс-Ли | бернерс-ли, бернерс ли, berners-lee, tim berners-lee | 0.03 | Tim Berners-Lee | berners-lee
Марвин Мински | мински, minsky, marvin minsky | 0.03 | Marvin Minsky | minsky
Джон Маккарти | маккарти, mccarthy, john mccarthy | 0.03 | John McCarthy | mccarthy
Рональд Ривест | ривест, rivest, ron rivest, ronald rivest | 0.025 | Ron Rivest | rivest
Ади Шамир | шамир, shamir, adi shamir | 0.025 | Adi Shamir | shamir
Алан Кей | кей, kay, alan kay | 0.025 | Alan Kay | kay
Леонард Адлеман | адлеман, adleman, leonard adleman | 0.02 | Leonard Adleman | adleman
Винт Серф | серф, cerf, vint cerf, vinton cerf | 0.02 | Vint Cerf | cerf
Джон Бэкус | бэкус, бекус, backus, john backus | 0.015 | John Backus | backus
Фредерик Брукс | брукс, brooks, fred brooks, frederick brooks | 0.012 | Fred Brooks | brooks
Никлаус Вирт | вирт, wirth, niklaus wirth | 0.012 | Niklaus Wirth | wirth
Лесли Лэмпорт | лэмпорт, лампорт, lamport, leslie lamport | 0.01 | Leslie Lamport | lamport
Уитфилд Диффи | диффи, diffie, whitfield diffie | 0.01 | Whitfield Diffie | diffie
Ричард Саттон | саттон, sutton, richard sutton | 0.01 | Richard Sutton | sutton
Мартин Хеллман | хеллман, hellman, martin hellman | 0.008 | Martin Hellman | hellman
Джудея Перл | перл, pearl, judea pearl | 0.008 | Judea Pearl | pearl
Роберт Кан | кан, kahn, robert kahn, bob kahn | 0.008 | Robert Kahn | kahn
Эдгар Кодд | кодд, codd, edgar codd | 0.006 | Edgar Codd | codd
Стивен Кук | кук, cook, stephen cook | 0.006 | Stephen Cook | cook
Ричард Карп | карп, karp, richard karp | 0.006 | Richard Karp | karp
Барбара Лисков | лисков, лисков барбара, liskov, barbara liskov | 0.006 | Barbara Liskov | liskov
Эндрю Барто | барто, barto, andrew barto | 0.005 | Andrew Barto | barto
Роберт Тарьян | тарьян, tarjan, robert tarjan | 0.005 | Robert Tarjan | tarjan
Дуглас Энгельбарт | энгельбарт, engelbart, douglas engelbart | 0.005 | Douglas Engelbart | engelbart
Герберт Саймон | саймон, simon, herbert simon | 0.005 | Herbert Simon | simon
Джон Хопкрофт | хопкрофт, hopcroft, john hopcroft | 0.004 | John Hopcroft | hopcroft
Джон Хеннесси | хеннесси, hennessy, john hennessy | 0.004 | John Hennessy | hennessy
Дэвид Паттерсон | паттерсон, patterson, david patterson | 0.004 | David Patterson | patterson
Эдвин Кэтмелл | кэтмелл, catmull, ed catmull, edwin catmull | 0.004 | Edwin Catmull | catmull
Аллен Ньюэлл | ньюэлл, newell, allen newell | 0.003 | Allen Newell | newell
Джек Донгарра | донгарра, dongarra, jack dongarra | 0.003 | Jack Dongarra | dongarra
Роберт Меткалф | меткалф, metcalfe, bob metcalfe, robert metcalfe | 0.003 | Bob Metcalfe | metcalfe
Ави Вигдерсон | вигдерсон, wigderson, avi wigderson | 0.003 | Avi Wigderson | wigderson
Альфред Ахо | ахо, aho, alfred aho | 0.003 | Alfred Aho | aho
Джеффри Ульман | ульман, ullman, jeffrey ullman | 0.003 | Jeffrey Ullman | ullman
Майкл Стоунбрейкер | стоунбрейкер, stonebraker, michael stonebraker | 0.003 | Michael Stonebraker | stonebraker
Шафи Гольдвассер | гольдвассер, goldwasser, shafi goldwasser | 0.003 | Shafi Goldwasser | goldwasser
Ричард Хэмминг | хэмминг, хемминг, hamming, richard hamming | 0.003 | Richard Hamming | hamming
Сильвио Микали | микали, micali, silvio micali | 0.002 | Silvio Micali | micali
Лесли Вэлиант | вэлиант, valiant, leslie valiant | 0.002 | Leslie Valiant | valiant
Эндрю Яо | яо, yao, andrew yao | 0.002 | Andrew Yao | yao
Морис Уилкс | уилкс, wilkes, maurice wilkes | 0.002 | Maurice Wilkes | wilkes
Майкл Рабин | рабин, rabin, michael rabin | 0.002 | Michael Rabin | rabin
Дана Скотт | скотт, scott, dana scott | 0.002 | Dana Scott | scott
Роберт Флойд | флойд, floyd, robert floyd | 0.002 | Robert Floyd | floyd
Айвен Сазерленд | сазерленд, sutherland, ivan sutherland | 0.002 | Ivan Sutherland | sutherland
Джим Грей | грей, gray, jim gray | 0.002 | Jim Gray |
Фрэнсис Аллен | аллен, allen, frances allen | 0.0015 | Frances Allen | allen
Чарльз Бахман | бахман, bachman, charles bachman | 0.001 | Charles Bachman | bachman
Кеннет Айверсон | айверсон, iverson, kenneth iverson | 0.001 | Kenneth Iverson | iverson
Джон Кок | кок, cocke, john cocke | 0.001 | John Cocke |
Уильям Кахан | кахан, kahan, william kahan | 0.001 | William Kahan | kahan
Фернандо Корбато | корбато, corbato, fernando corbato | 0.001 | Fernando Corbató | corbato
Робин Милнер | милнер, milner, robin milner | 0.001 | Robin Milner | milner
Батлер Лэмпсон | лэмпсон, lampson, butler lampson | 0.001 | Butler Lampson | lampson
Юрис Гартманис | гартманис, hartmanis, juris hartmanis | 0.001 | Juris Hartmanis | hartmanis
Эдвард Фейгенбаум | фейгенбаум, feigenbaum, edward feigenbaum | 0.001 | Edward Feigenbaum | feigenbaum
Радж Редди | редди, reddy, raj reddy | 0.001 | Raj Reddy | reddy
Мануэль Блюм | блюм, blum, manuel blum | 0.001 | Manuel Blum | blum
Петер Наур | наур, naur, peter naur | 0.001 | Peter Naur | naur
Амир Пнуэли | пнуэли, pnueli, amir pnueli | 0.0008 | Amir Pnueli | pnueli
Оле-Юхан Даль | даль, dahl, ole-johan dahl | 0.0008 | Ole-Johan Dahl | dahl
Кристен Нюгор | нюгор, nygaard, kristen nygaard | 0.0008 | Kristen Nygaard | nygaard
Джеймс Уилкинсон | уилкинсон, wilkinson, james wilkinson | 0.0008 | James Wilkinson | wilkinson
Ричард Стернс | стернс, stearns, richard stearns | 0.0006 | Richard Stearns | stearns
Эдмунд Кларк | кларк, clarke, edmund clarke | 0.0006 | Edmund Clarke | clarke
Аллен Эмерсон | эмерсон, emerson, allen emerson | 0.0006 | E. Allen Emerson | emerson
Джозеф Сифакис | сифакис, sifakis, joseph sifakis | 0.0006 | Joseph Sifakis | sifakis
Чарльз Такер | такер, thacker, charles thacker | 0.0006 | Charles Thacker | thacker
Пэт Хэнрахан | хэнрахан, hanrahan, pat hanrahan | 0.001 | Pat Hanrahan | hanrahan
Алан Перлис | перлис, perlis, alan perlis | 0.001 | Alan Perlis | perlis
"""

# ---------------- i3r3 SQL keyword ----------------
# Golden: en.wikipedia.org/wiki/SQL (read 2026-12-30), SQL:1999 row of the version table: "Added regular
# expression matching, recursive queries (e.g., transitive closure)".
R3 = """
SELECT | селект, select * | 0.28 | SELECT | select *
FROM | фром | 0.1 | FROM |
WHERE | вэа, вер, where | 0.1 | WHERE |
JOIN | джойн | 0.07 | JOIN |
INSERT | инсерт, insert into | 0.05 | INSERT | insert into
UPDATE | апдейт | 0.04 | UPDATE |
DELETE | делит, делейт | 0.04 | DELETE |
GROUP BY | group by, группировка | 0.04 | GROUP BY | group by
ORDER BY | order by, ордер бай | 0.04 | ORDER BY | order by
CREATE | креат, create table | 0.02 | CREATE | create table
DROP | дроп, drop table | 0.02 | DROP | drop table
HAVING | хэвинг, хавинг | 0.02 | HAVING |
ALTER | альтер, alter table | 0.015 | ALTER | alter table
LIMIT | лимит | 0.012 | LIMIT |
DISTINCT | дистинкт | 0.012 | DISTINCT |
UNION | юнион | 0.012 | UNION | union all
LEFT JOIN | left join, левое соединение | 0.01 | LEFT JOIN | left join
INNER JOIN | inner join, внутреннее соединение | 0.01 | INNER JOIN | inner join
AS | ас | 0.008 | AS |
AND | энд | 0.008 | AND |
CASE | кейс | 0.008 | CASE |
IN | ин | 0.006 | IN |
LIKE | лайк | 0.006 | LIKE |
COUNT | каунт | 0.006 | COUNT |
BETWEEN | бетвин | 0.005 | BETWEEN |
NULL | налл, нулл | 0.005 | NULL |
VALUES | валуес | 0.005 | VALUES |
PRIMARY KEY | primary key, первичный ключ | 0.005 | PRIMARY KEY | primary key
RIGHT JOIN | right join, правое соединение | 0.004 | RIGHT JOIN | right join
OR | ор | 0.004 | OR |
NOT | нот | 0.004 | NOT |
EXISTS | экзистс | 0.004 | EXISTS |
INTO | инто | 0.004 | INTO |
TABLE | | 0.004 | TABLE |
FOREIGN KEY | foreign key, внешний ключ | 0.004 | FOREIGN KEY | foreign key
TOP | топ | 0.004 | TOP |
SET | сет | 0.003 | SET |
INDEX | индекс | 0.003 | INDEX |
VIEW | вью | 0.003 | VIEW |
SUM | сумм | 0.003 | SUM |
AVG | | 0.003 | AVG |
MAX | | 0.003 | MAX |
MIN | | 0.003 | MIN |
IS NULL | is null | 0.003 | IS NULL | is null
FULL OUTER JOIN | full join, full outer join | 0.003 | FULL OUTER JOIN | full join
DATABASE | | 0.003 | DATABASE |
COALESCE | коалесс | 0.003 | COALESCE |
CAST | | 0.003 | CAST |
ROW_NUMBER | row number, ровнамбер | 0.003 | ROW_NUMBER | row number
RANK | | 0.003 | RANK |
WITH | | 0.003 | WITH | cte
OVER | | 0.003 | OVER |
PARTITION BY | partition by | 0.003 | PARTITION BY | partition by
CROSS JOIN | cross join | 0.002 | CROSS JOIN | cross join
WHEN | | 0.002 | WHEN |
THEN | | 0.002 | THEN |
ELSE | | 0.002 | ELSE |
END | | 0.002 | END |
ADD | | 0.002 | ADD |
COLUMN | | 0.002 | COLUMN |
IF EXISTS | if exists | 0.002 | IF EXISTS | if exists
CASCADE | каскад | 0.002 | CASCADE |
AUTO_INCREMENT | auto increment, autoincrement | 0.002 | AUTO_INCREMENT | auto increment
RECURSIVE | with recursive | 0.002 | RECURSIVE | with recursive
TRUNCATE | трункейт | 0.01 | TRUNCATE |
COMMIT | коммит | 0.006 | COMMIT |
ROLLBACK | роллбэк, откат | 0.006 | ROLLBACK |
OFFSET | офсет | 0.006 | OFFSET |
UNIQUE | | 0.005 | UNIQUE |
DEFAULT | | 0.004 | DEFAULT |
CONSTRAINT | | 0.003 | CONSTRAINT |
GRANT | | 0.003 | GRANT |
REVOKE | | 0.002 | REVOKE |
EXCEPT | | 0.002 | EXCEPT |
INTERSECT | | 0.002 | INTERSECT |
MERGE | | 0.002 | MERGE |
ASC | | 0.003 | ASC |
DESC | | 0.003 | DESC |
USING | | 0.002 | USING |
ON | | 0.003 | ON |
BEGIN | | 0.002 | BEGIN |
TRANSACTION | транзакция | 0.002 | TRANSACTION |
EXPLAIN | | 0.002 | EXPLAIN |
LATERAL | | 0.001 | LATERAL |
RETURNING | | 0.001 | RETURNING |
ILIKE | | 0.001 | ILIKE |
ON CONFLICT | on conflict | 0.001 | ON CONFLICT | on conflict
NULLIF | | 0.001 | NULLIF |
TEMPORARY | temp | 0.001 | TEMPORARY | temp
RENAME | | 0.001 | RENAME |
MINUS | | 0.0008 | MINUS |
ROLLUP | | 0.0008 | ROLLUP |
CUBE | | 0.0008 | CUBE |
SERIAL | | 0.0008 | SERIAL |
VACUUM | | 0.0008 | VACUUM |
PRAGMA | прагма | 0.0008 | PRAGMA |
CONNECT BY | connect by | 0.0005 | CONNECT BY | connect by
GLOB | | 0.0005 | GLOB |
IDENTITY | | 0.0005 | IDENTITY |
GROUPING SETS | grouping sets | 0.0004 | GROUPING SETS | grouping sets
TABLESAMPLE | | 0.0004 | TABLESAMPLE |
COLLATE | | 0.0004 | COLLATE |
"""

# ---------------- i3r4 shut-down Google product ----------------
# Golden: en.wikipedia.org/wiki/Google_Lively (read 2026-12-30): "Google eventually introduced this product on
# July 8, 2008"; "It was discontinued and permanently shut down on December 31, 2008."
R4 = """
Google+ | google plus, гугл плюс, гугл+, гугл плас, plus | 0.18 | Google+ | google plus, plus
Google Reader | гугл ридер, reader, ридер | 0.14 | Google Reader | reader
Stadia | google stadia, стадия, стадиа | 0.12 | Google Stadia | stadia
Google Glass | гугл гласс, glass, google glasses, гугл очки, гугл гласс очки | 0.07 | Google Glass | glass, google glasses
Google Wave | гугл вэйв, wave, вейв | 0.04 | Google Wave | wave
Google Allo | гугл алло, allo, алло | 0.04 | Google Allo | allo
Inbox | google inbox, инбокс, inbox by gmail | 0.04 | Inbox by Gmail | google inbox
Orkut | оркут | 0.04 | Orkut |
Google Hangouts | hangouts, хэнгаутс, хангаутс | 0.03 | Google Hangouts | hangouts
Picasa | пикаса, google picasa | 0.03 | Picasa |
Google Buzz | buzz, баз, гугл базз | 0.025 | Google Buzz | buzz
iGoogle | игугл | 0.02 | iGoogle |
Google Podcasts | podcasts, подкасты | 0.02 | Google Podcasts | podcasts
Google Play Music | play music, плей мьюзик | 0.015 | Google Play Music | play music
Google Jamboard | jamboard, джемборд | 0.015 | Google Jamboard | jamboard
Google Talk | gtalk, g talk, гугл толк | 0.015 | Google Talk | gtalk
Google Duo | duo, дуо | 0.012 | Google Duo | duo
Google Daydream | daydream, дэйдрим | 0.01 | Google Daydream | daydream
Google Nexus | nexus, нексус | 0.01 | Google Nexus | nexus
Google Code | | 0.005 | Google Code |
Chromecast | google chromecast, хромкаст | 0.004 | Chromecast | google chromecast
Google Health | | 0.004 | Google Health |
Google Video | гугл видео | 0.004 | Google Video |
Google Latitude | latitude | 0.004 | Google Latitude | latitude
Google Cloud Print | cloud print | 0.004 | Google Cloud Print | cloud print
Google Desktop | | 0.003 | Google Desktop |
Google Answers | | 0.003 | Google Answers |
Google Goggles | goggles | 0.003 | Google Goggles | goggles
Google Fusion Tables | fusion tables | 0.002 | Google Fusion Tables | fusion tables
Google Knol | knol | 0.002 | Google Knol | knol
Google Notebook | | 0.002 | Google Notebook |
Google Currents | currents | 0.002 | Google Currents | currents
Google Trips | | 0.002 | Google Trips |
Google Bookmarks | | 0.002 | Google Bookmarks |
Google Checkout | | 0.002 | Google Checkout |
Project Tango | tango, google tango | 0.002 | Project Tango | tango
Project Ara | ara | 0.002 | Project Ara | ara
Google Lively | lively, гугл лайвли, лайвли | 0.002 | Google Lively | lively
Google Sidewiki | sidewiki | 0.001 | Google Sidewiki | sidewiki
Google Squared | | 0.001 | Google Squared |
Google Gears | gears | 0.001 | Google Gears | gears
Google Spaces | | 0.001 | Google Spaces |
Google Station | | 0.001 | Google Station |
Google Clips | | 0.001 | Google Clips |
Google VPN | google one vpn, vpn by google one | 0.001 | VPN by Google One | google one vpn
Dodgeball | | 0.001 | Dodgeball |
Jaiku | | 0.001 | Jaiku |
Google Nexus Q | nexus q | 0.0008 | Nexus Q | nexus q
Google Page Creator | page creator | 0.0008 | Google Page Creator | page creator
Google Base | | 0.0008 | Google Base |
Google Directory | | 0.0008 | Google Directory |
Google Web Accelerator | web accelerator | 0.0008 | Google Web Accelerator | web accelerator
Google Pixel C | pixel c | 0.0005 | Pixel C | pixel c
Google Play Newsstand | newsstand, play newsstand | 0.0008 | Google Play Newsstand | newsstand
Google Moderator | moderator | 0.0005 | Google Moderator | moderator
Google Chrome Frame | chrome frame | 0.0008 | Google Chrome Frame | chrome frame
Google Swiffy | swiffy | 0.0005 | Google Swiffy | swiffy
Google Offers | offers | 0.001 | Google Offers | offers
Google Search Appliance | search appliance | 0.0008 | Google Search Appliance | search appliance
Chromecast Audio | | 0.0005 | Chromecast Audio |
"""

# ---------------- i3r5 data structure ----------------
# Golden: en.wikipedia.org/wiki/Van_Emde_Boas_tree (read 2026-12-30): operations run "in O(log m) time, or
# equivalently in O(log log M) time"; "invented in 1975 by a team led by Dutch computer scientist Peter van Emde Boas".
R5 = """
Массив | array, массивы | 0.25 | Array | arrays
Связный список | linked list, список, linkedlist, односвязный список, singly linked list | 0.12 | Linked list | list, singly linked list
Стек | stack | 0.12 | Stack |
Очередь | queue | 0.1 | Queue |
Хеш-таблица | hash table, hashmap, hash map, хэш таблица, хеш таблица, хэш-таблица, словарь, dictionary, dict, хеш, hash | 0.1 | Hash table | hashmap, hash map, dictionary, dict, hash
Граф | graph | 0.06 | Graph |
Двоичное дерево | binary tree, бинарное дерево | 0.05 | Binary tree |
Куча | heap | 0.05 | Heap |
Дерево | tree | 0.04 | Tree |
Множество | set, сет | 0.03 | Set |
Строка | string | 0.02 | String |
Бинарное дерево поиска | binary search tree, bst, двоичное дерево поиска, дерево поиска | 0.02 | Binary search tree | bst
Двусвязный список | doubly linked list, doubly-linked list | 0.015 | Doubly linked list | doubly-linked list
Красно-чёрное дерево | красно-черное дерево, red-black tree, red black tree, rb tree | 0.015 | Red-black tree | rb tree
AVL-дерево | avl, avl tree, авл дерево | 0.012 | AVL tree | avl
B-дерево | b-tree, b tree, б-дерево, b+ tree, b+-tree, b+-дерево | 0.014 | B-tree (B+ tree) | b tree, b+ tree
Матрица | matrix | 0.01 | Matrix |
Кортеж | tuple | 0.01 | Tuple |
Префиксное дерево | trie, бор, prefix tree | 0.01 | Trie | prefix tree
Дек | deque, двусторонняя очередь | 0.01 | Deque | double-ended queue
Приоритетная очередь | priority queue | 0.01 | Priority queue |
Двоичная куча | binary heap, бинарная куча | 0.01 | Binary heap |
Структура | struct | 0.008 | Struct |
Фильтр Блума | bloom filter | 0.005 | Bloom filter |
Дерево отрезков | segment tree, дерево отрезков | 0.004 | Segment tree |
Дерево Фенвика | fenwick tree, bit, бит | 0.004 | Fenwick tree | binary indexed tree
Система непересекающихся множеств | dsu, union-find, union find, disjoint set | 0.004 | Disjoint-set union (union-find) | dsu, union find, disjoint set
Кольцевой буфер | ring buffer, circular buffer | 0.004 | Ring buffer | circular buffer
Дерево Меркла | merkle tree | 0.004 | Merkle tree |
Суффиксное дерево | suffix tree | 0.003 | Suffix tree |
Суффиксный массив | suffix array | 0.003 | Suffix array |
Список смежности | adjacency list | 0.003 | Adjacency list |
Матрица смежности | adjacency matrix | 0.003 | Adjacency matrix |
Битовый массив | bitset, bit array, bitmap, битовая маска | 0.003 | Bit array | bitset
Декартово дерево | treap | 0.003 | Treap |
kd-дерево | kd-tree, k-d tree, kd tree | 0.003 | k-d tree | kd tree
Квадродерево | quadtree, quad tree | 0.003 | Quadtree |
Список с пропусками | skip list | 0.003 | Skip list |
Дерево сплэй | splay tree, splay-дерево | 0.002 | Splay tree |
Фибоначчиева куча | fibonacci heap | 0.002 | Fibonacci heap |
HyperLogLog | гиперлоглог | 0.002 | HyperLogLog |
LSM-дерево | lsm tree, lsm-tree | 0.002 | LSM tree | lsm-tree
Верёвка | rope | 0.001 | Rope |
R-дерево | r-tree, r tree | 0.001 | R-tree |
Count-min sketch | | 0.001 | Count-min sketch |
Октодерево | octree | 0.0008 | Octree |
Биномиальная куча | binomial heap | 0.0008 | Binomial heap |
2-3 дерево | 2-3 tree, 2 3 tree | 0.0008 | 2-3 tree |
Интервальное дерево | interval tree | 0.0008 | Interval tree |
Разреженная таблица | sparse table | 0.001 | Sparse table |
Радиксное дерево | radix tree, patricia tree, patricia trie | 0.0008 | Radix tree | patricia tree
Gap buffer | | 0.0004 | Gap buffer |
Piece table | | 0.0004 | Piece table |
Pairing heap | | 0.0004 | Pairing heap |
Кукушкин фильтр | cuckoo filter | 0.0005 | Cuckoo filter |
XOR-связный список | xor linked list, xor list | 0.0005 | XOR linked list | xor list
Дерево ван Эмде Боаса | van emde boas tree, дерево эмде боаса, veb tree, vEB tree | 0.0004 | Van Emde Boas tree | veb tree
Finger tree | | 0.0003 | Finger tree |
Scapegoat tree | | 0.0003 | Scapegoat tree |
Leftist heap | | 0.0003 | Leftist heap |
Развёрнутый связный список | unrolled linked list | 0.0003 | Unrolled linked list |
Направленный ациклический словный граф | dawg | 0.0003 | DAWG |
"""

# ---------------- i3r6 something in a typical tech office ----------------
# Golden: en.wikipedia.org/wiki/Lavarand (read 2026-12-30): "The Wall of Entropy is a wall of lava lamps at the San
# Francisco headquarters of Cloudflare, which was inspired by Lavarand."; "uses a wall of lava lamps in its office
# lobby as one component of its entropy gathering system".
R6 = """
Компьютер | computer, пк, комп, системный блок | 0.12 | Computer | pc
Монитор | monitor, экран, дисплей | 0.12 | Monitor | screen, display
Кофемашина | coffee machine, кофеварка, кофе машина, кофейный автомат, coffee maker | 0.3 | Coffee machine | coffee maker
Клавиатура | keyboard | 0.035 | Keyboard |
Мышь | mouse, мышка, компьютерная мышь | 0.035 | Mouse |
Маркерная доска | whiteboard, доска, white board, флипчарт | 0.035 | Whiteboard | flipchart
Ноутбук | laptop, лэптоп, notebook | 0.03 | Laptop | notebook
Стол | desk, рабочий стол, table | 0.03 | Desk | table
Кресло | chair, офисное кресло, стул | 0.03 | Chair | office chair
Наушники | headphones, гарнитура, headset | 0.025 | Headphones | headset
Кофе | coffee | 0.025 | Coffee |
Стикеры | stickers, sticky notes, стикеры на мониторе, post-it, пост-ит | 0.02 | Sticky notes | stickers, post-it
Диван | sofa, couch | 0.015 | Sofa | couch
Настольный футбол | foosball, кикер, table football | 0.015 | Foosball | table football, kicker
Принтер | printer | 0.015 | Printer |
Сервер | server, серверная | 0.01 | Server | server room
Кабель | cable, провод, провода, кабели | 0.01 | Cable | cables, wires
Растение | plant, цветок, цветы, фикус | 0.01 | Plant | plants, flowers
Кулер | water cooler, кулер для воды, диспенсер | 0.01 | Water cooler |
Холодильник | fridge, refrigerator | 0.01 | Fridge | refrigerator
Блокнот | notebook paper, тетрадь, ежедневник | 0.01 | Notepad | paper notebook
Маркер | marker | 0.01 | Marker | whiteboard marker
Резиновая уточка | rubber duck, утка, уточка, rubber ducky | 0.01 | Rubber duck | duck, rubber ducky
Роутер | router, wi-fi роутер, вайфай | 0.0075 | Router | wifi router
Микроволновка | microwave, микроволновая печь | 0.0075 | Microwave |
Чайник | kettle | 0.0075 | Kettle |
Пуфик | bean bag, бин-бэг, бинбэг, кресло-мешок | 0.0075 | Bean bag | beanbag
Проектор | projector | 0.0075 | Projector |
Веб-камера | webcam, камера, вебкамера | 0.005 | Webcam | camera
Док-станция | docking station, dock, докстанция | 0.005 | Docking station | dock
Игровая приставка | playstation, game console, приставка, консоль | 0.005 | Game console | playstation, console
Настольный теннис | ping pong, пинг-понг, пинг понг, ping-pong | 0.005 | Ping-pong table | table tennis, ping pong table
Кондиционер | air conditioner, кондей | 0.005 | Air conditioner | ac
Настольная лампа | desk lamp, лампа | 0.005 | Desk lamp | lamp
USB-флешка | flash drive, флешка, usb flash drive, usb stick | 0.005 | USB flash drive | usb stick, flash drive
Телевизор | tv, television, тв | 0.005 | TV | television
Колонки | speakers, акустика | 0.005 | Speakers |
Удлинитель | extension cord, сетевой фильтр, power strip, пилот | 0.005 | Power strip | extension cord
Бейдж | badge, пропуск, карточка, access card | 0.005 | Badge | access card, pass
Печеньки | cookies, печенье, snacks, сладости | 0.005 | Cookies | snacks
Чай | tea | 0.005 | Tea |
Фигурки | figurines, игрушки, toys, мерч | 0.005 | Toys | figurines
Автомат со снеками | vending machine, торговый автомат, снэки | 0.005 | Vending machine | snack machine
Ручка | pen | 0.005 | Pen |
Телефон | phone, смартфон, мобильный телефон | 0.005 | Phone | smartphone
Энергетик | energy drink, red bull, редбулл | 0.0025 | Energy drink | red bull
Нерф-бластер | nerf, нерф, nerf gun | 0.0025 | Nerf gun | nerf
Подставка для ноутбука | laptop stand | 0.002 | Laptop stand |
USB-хаб | usb hub, хаб | 0.002 | USB hub | hub
Вентилятор | fan | 0.002 | Fan |
Шкафчик | locker, шкаф | 0.002 | Locker |
Турникет | turnstile | 0.002 | Turnstile |
Конструктор LEGO | lego, лего | 0.002 | LEGO | lego set
Книги по программированию | books, книги | 0.002 | Programming books | books
Аптечка | first aid kit | 0.003 | First aid kit |
Плакат | poster, постер | 0.003 | Poster |
Патч-корд | patch cord, patch cable | 0.003 | Patch cord | patch cable
Фрукты | fruit | 0.003 | Fruit |
Лава-лампа | лава лампа, lava lamp, лавовая лампа | 0.002 | Lava lamp | lava lamp wall
Стол с регулировкой высоты | standing desk, стенд-ап стол, стол для работы стоя | 0.003 | Standing desk | sit-stand desk
Огнетушитель | fire extinguisher | 0.002 | Fire extinguisher |
Кактус | cactus | 0.002 | Cactus |
Фитбол | exercise ball, гимнастический мяч, fitball | 0.002 | Exercise ball | fitball
Серверная стойка | server rack, rack | 0.002 | Server rack | rack
ИБП | ups, бесперебойник, источник бесперебойного питания | 0.003 | UPS | uninterruptible power supply
Дартс | darts | 0.002 | Darts |
Плюшевый Tux | tux, пингвин linux, linux penguin | 0.001 | Tux the penguin plush | tux, linux penguin
Гамак | hammock | 0.001 | Hammock |
"""

# ---------------- i3r7 cryptocurrency ----------------
# Golden: en.wikipedia.org/wiki/Namecoin (read 2026-12-30): "a cryptocurrency originally forked from bitcoin
# software"; "flagship use case is the censorship-resistant top level domain .bit"; initial release 18 April 2011.
R7 = """
Bitcoin | биткоин, биткойн, btc, bitcoin | 0.3 | Bitcoin | btc
Ethereum | эфириум, эфир, eth, etherium, ether | 0.15 | Ethereum | eth, ether
Dogecoin | догикоин, догекоин, doge | 0.06 | Dogecoin | doge
Tether | usdt, тезер | 0.05 | Tether | usdt
Litecoin | лайткоин, ltc | 0.04 | Litecoin | ltc
Ripple | xrp, рипл | 0.04 | Ripple (XRP) | xrp
Toncoin | ton, тонкоин, тон, the open network | 0.04 | Toncoin | ton
Solana | солана, sol | 0.03 | Solana | sol
Cardano | кардано, ada | 0.02 | Cardano | ada
Monero | монеро, xmr | 0.02 | Monero | xmr
BNB | binance coin, бнб, бинанс коин | 0.02 | BNB (Binance Coin) | binance coin, bnb
USD Coin | usdc | 0.015 | USD Coin | usdc
Notcoin | нот, notcoin, not | 0.015 | Notcoin | not
Shiba Inu | шиба ину, shib, шиба | 0.015 | Shiba Inu | shib
Polkadot | полкадот, dot | 0.01 | Polkadot | dot
Tron | трон, trx | 0.01 | Tron | trx
Bitcoin Cash | bch, биткоин кэш | 0.01 | Bitcoin Cash | bch
Terra Luna | luna, терра, терра луна, луна | 0.01 | Terra (Luna) | luna, terra
Chainlink | link, чейнлинк | 0.008 | Chainlink | link
Zcash | zec, зикэш | 0.008 | Zcash | zec
Hamster Kombat | hmstr, хомяк | 0.008 | Hamster Kombat | hmstr
Avalanche | avax, аваланч | 0.006 | Avalanche | avax
Dash | даш | 0.006 | Dash |
Pepe | пепе | 0.006 | Pepe |
Polygon | matic, полигон | 0.005 | Polygon (MATIC) | matic
Stellar | xlm, стеллар | 0.004 | Stellar (XLM) | xlm
EOS | | 0.004 | EOS |
IOTA | иота | 0.004 | IOTA |
Dai | дай | 0.004 | Dai |
Uniswap | uni | 0.004 | Uniswap | uni
Ethereum Classic | etc, эфириум классик | 0.004 | Ethereum Classic | etc
Pi Network | pi coin, пи коин, пай нетворк | 0.003 | Pi Network | pi coin
NEO | | 0.003 | NEO |
BitConnect | биткоинект, bitconnect | 0.003 | BitConnect | bitconnect
OneCoin | ванкоин | 0.003 | OneCoin | onecoin
TerraUSD | ust | 0.003 | TerraUSD | ust
FTX Token | ftt | 0.003 | FTX Token | ftt
Cosmos | atom, космос | 0.002 | Cosmos | atom
Filecoin | fil | 0.002 | Filecoin | fil
NEM | xem | 0.002 | NEM | xem
Bitcoin SV | bsv | 0.002 | Bitcoin SV | bsv
Worldcoin | wld | 0.002 | Worldcoin | wld
Waves | вэйвс | 0.002 | Waves |
VeChain | vet | 0.002 | VeChain | vet
TRUMP | trump coin, трамп койн | 0.002 | Official Trump (TRUMP) | trump coin
Namecoin | нэймкоин, namecoin | 0.0015 | Namecoin |
Tezos | xtz | 0.0015 | Tezos | xtz
Peercoin | пиркоин | 0.0012 | Peercoin |
Algorand | algo | 0.001 | Algorand | algo
Aave | | 0.001 | Aave |
Decentraland | mana | 0.001 | Decentraland | mana
Hedera | hbar | 0.001 | Hedera | hbar
Near Protocol | near | 0.001 | NEAR Protocol | near
Arbitrum | arb | 0.001 | Arbitrum | arb
Sui | | 0.001 | Sui |
Internet Computer | icp | 0.001 | Internet Computer | icp
Bonk | | 0.001 | Bonk |
Verge | xvg | 0.001 | Verge | xvg
Steem | | 0.0008 | Steem |
Zilliqa | zil | 0.0008 | Zilliqa | zil
Basic Attention Token | bat | 0.0008 | Basic Attention Token | bat
Maker | mkr | 0.0008 | Maker | mkr
Axie Infinity | axs | 0.0008 | Axie Infinity | axs
ApeCoin | ape | 0.0008 | ApeCoin | ape
dogwifhat | wif | 0.0008 | dogwifhat | wif
Aptos | apt | 0.0008 | Aptos | apt
Kaspa | kas | 0.0008 | Kaspa | kas
BitShares | | 0.0006 | BitShares |
Compound | comp | 0.0005 | Compound | comp
Golem | gnt | 0.0005 | Golem | gnt
Floki | | 0.0005 | Floki |
Nxt | | 0.0005 | Nxt |
Vertcoin | vtc | 0.0005 | Vertcoin | vtc
Sandbox | sand | 0.0005 | The Sandbox | sand
Feathercoin | | 0.0004 | Feathercoin |
Primecoin | | 0.0004 | Primecoin |
Bytecoin | | 0.0004 | Bytecoin |
Lisk | | 0.0004 | Lisk |
Siacoin | sc | 0.0004 | Siacoin |
Theta | | 0.0004 | Theta |
MultiversX | elrond, egld | 0.0004 | MultiversX (Elrond) | elrond, egld
Auroracoin | | 0.0003 | Auroracoin |
Gridcoin | | 0.0003 | Gridcoin |
Decred | dcr | 0.0003 | Decred | dcr
Komodo | kmd | 0.0003 | Komodo | kmd
Storj | | 0.0003 | Storj |
"""

# ---------------- reject lists ----------------
CONSOLE_WHY = {
    "пк": "это компьютер, а не приставка", "pc": "это компьютер, а не приставка", "steam": "это магазин игр, а не приставка",
    "oculus": "это шлем виртуальной реальности", "quest": "это шлем виртуальной реальности",
    "ноутбук": "это компьютер", "смартфон": "это телефон",
}
EN_CONSOLE_WHY = {
    "pc": "a computer, not a console", "steam": "a game store, not a console", "oculus": "a VR headset",
    "quest": "a VR headset", "laptop": "a computer", "smartphone": "a phone",
}
TURING_WHY = {
    "алан тьюринг": "премия названа его именем, но сам он её не получал", "тьюринг": "премия названа его именем, но сам он её не получал",
    "turing": "премия названа его именем, но сам он её не получал", "alan turing": "премия названа его именем, но сам он её не получал",
    "джон фон нейман": "умер в 1957 году, до учреждения премии", "фон нейман": "умер в 1957 году, до учреждения премии",
    "von neumann": "умер в 1957 году, до учреждения премии",
    "клод шеннон": "премию Тьюринга не получал", "шеннон": "премию Тьюринга не получал", "shannon": "премию Тьюринга не получал",
    "линус торвальдс": "премию Тьюринга не получал", "торвальдс": "премию Тьюринга не получал", "torvalds": "премию Тьюринга не получал",
    "билл гейтс": "премию Тьюринга не получал", "gates": "премию Тьюринга не получал",
    "стив джобс": "премию Тьюринга не получал", "jobs": "премию Тьюринга не получал",
    "илон маск": "премию Тьюринга не получал", "musk": "премию Тьюринга не получал",
    "сэм альтман": "премию Тьюринга не получал", "altman": "премию Тьюринга не получал",
}
EN_TURING_WHY = {
    "alan turing": "the award is named after him, but he never received it", "turing": "the award is named after him, but he never received it",
    "von neumann": "died in 1957, before the award existed", "claude shannon": "never received the Turing Award",
    "shannon": "never received the Turing Award", "linus torvalds": "never received the Turing Award",
    "torvalds": "never received the Turing Award", "bill gates": "never received the Turing Award",
    "gates": "never received the Turing Award", "steve jobs": "never received the Turing Award",
    "jobs": "never received the Turing Award", "elon musk": "never received the Turing Award",
    "musk": "never received the Turing Award", "sam altman": "never received the Turing Award",
    "altman": "never received the Turing Award",
}
SQL_WHY = {
    "find": "это команда MongoDB, а не SQL", "print": "такого ключевого слова в SQL нет", "def": "это ключевое слово Python, а не SQL",
    "import": "это ключевое слово Python, а не SQL", "mongodb": "это база данных, а не ключевое слово",
}
EN_SQL_WHY = {
    "find": "a MongoDB command, not SQL", "print": "not an SQL keyword", "def": "a Python keyword, not SQL",
    "import": "a Python keyword, not SQL", "mongodb": "a database, not a keyword",
}
G_ALIVE = "работает до сих пор"
GOOGLE_WHY = {k: G_ALIVE for k in ("gmail", "youtube", "google maps", "google docs", "google drive", "android", "chrome",
                                    "google translate", "google search", "google pixel", "google photos", "google meet")}
EN_GOOGLE_WHY = {k: "still running" for k in GOOGLE_WHY}
DS_WHY = {
    "переменная": "это не структура данных", "variable": "это не структура данных", "класс": "это не структура данных",
    "class": "это не структура данных", "функция": "это не структура данных", "function": "это не структура данных",
    "алгоритм": "это алгоритм, а не структура данных", "algorithm": "это алгоритм, а не структура данных",
    "int": "это тип числа, а не структура данных", "число": "это тип числа, а не структура данных",
    "integer": "это тип числа, а не структура данных",
}
EN_DS_WHY = {
    "variable": "not a data structure", "class": "not a data structure", "function": "not a data structure",
    "algorithm": "an algorithm, not a data structure", "int": "a number type, not a data structure", "integer": "a number type, not a data structure",
}
OFFICE_WHY = {
    "программист": "нужен предмет, а не человек", "разработчик": "нужен предмет, а не человек", "менеджер": "нужен предмет, а не человек",
    "developer": "нужен предмет, а не человек", "manager": "нужен предмет, а не человек", "hr": "нужен предмет, а не человек",
    "дедлайн": "это не предмет", "deadline": "это не предмет", "баг": "это не предмет", "bug": "это не предмет",
}
EN_OFFICE_WHY = {
    "programmer": "a thing is needed, not a person", "developer": "a thing is needed, not a person",
    "manager": "a thing is needed, not a person", "hr": "a thing is needed, not a person",
    "deadline": "not a physical thing", "bug": "not a physical thing",
}
CRYPTO_WHY = {
    "nft": "это не криптовалюта", "blockchain": "это технология, а не монета", "блокчейн": "это технология, а не монета",
    "mining": "это процесс, а не монета", "майнинг": "это процесс, а не монета",
    "metamask": "это кошелёк, а не монета", "binance": "это биржа, а не монета", "coinbase": "это биржа, а не монета",
    "ftx": "это биржа, а не монета",
}
EN_CRYPTO_WHY = {
    "nft": "not a cryptocurrency", "blockchain": "a technology, not a coin", "mining": "a process, not a coin",
    "metamask": "a wallet, not a coin", "binance": "an exchange, not a coin", "coinbase": "an exchange, not a coin",
    "ftx": "an exchange, not a coin",
}

rare = [
    prompt("i3r1", "Назовите игровую приставку", "Домашнюю или портативную, любой эпохи",
           ["приставка", "консоль", "console", "игровая приставка", "video game console"], R1, 0.0005,
           list(CONSOLE_WHY),
           {"c": "Vectrex", "why": "у неё был встроенный чёрно-белый векторный экран: вышла в США в октябре 1982 года, и телевизор ей был не нужен"},
           hint="Засчитывать домашние и портативные игровые приставки любой эпохи, включая клоны (Денди) и современные портативные ПК-консоли (Steam Deck). Компьютеры, смартфоны, магазины игр и шлемы виртуальной реальности не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=CONSOLE_WHY,
           en={"text": "Name a video game console", "note": "Home or handheld, any era",
               "hint": "Count home and handheld game consoles of any era, including clones (Dendy) and modern handheld PC consoles (Steam Deck). Computers, smartphones, game stores and VR headsets do not count. Russian and English names count the same.",
               "strip": "console, video game console, game console, the", "reject": ", ".join(EN_CONSOLE_WHY), "why": EN_CONSOLE_WHY,
               "golden": "it had a built-in monochrome vector display: it came out in the US in October 1982 and needed no TV"}),
    prompt("i3r2", "Назовите лауреата премии Тьюринга", "Главная премия в информатике; хватит фамилии",
           ["лауреат", "премии тьюринга", "премия тьюринга", "turing award", "winner", "laureate", "professor", "профессор"], R2, 0.0005,
           list(TURING_WHY),
           {"c": "Фрэнсис Аллен", "why": "в 2006 году стала первой женщиной, получившей премию Тьюринга, и первой женщиной-IBM Fellow"},
           hint="Засчитывать людей, получивших премию Тьюринга (ACM A.M. Turing Award), в том числе в паре или тройке с другими; хватит фамилии. Самого Алана Тьюринга и учёных, которые премию не получали (Шеннон, фон Нейман, Торвальдс), не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=TURING_WHY,
           en={"text": "Name a winner of the Turing Award", "note": "The top award in computer science; surname is enough",
               "hint": "Count people who received the ACM A.M. Turing Award, including those who shared it; a surname is enough. Alan Turing himself and scientists who never received it (Shannon, von Neumann, Torvalds) do not count. Russian and English names count the same.",
               "strip": "winner, laureate, turing award, professor, the", "reject": ", ".join(EN_TURING_WHY), "why": EN_TURING_WHY,
               "golden": "in 2006 she became the first woman to win the Turing Award, and she was also the first woman to become an IBM Fellow"}),
    prompt("i3r3", "Назовите ключевое слово SQL", "Как SELECT; любой диалект",
           ["ключевое слово", "keyword", "sql", "оператор", "команда"], R3, 0.0005,
           list(SQL_WHY),
           {"c": "RECURSIVE", "why": "рекурсивные запросы появились в стандарте SQL:1999: слово RECURSIVE позволяет запросу ссылаться на самого себя, например для обхода деревьев"},
           hint="Засчитывать ключевые и зарезервированные слова SQL, в том числе агрегатные функции (COUNT, SUM), операторы соединения (LEFT JOIN) и слова из популярных диалектов (LIMIT, TOP, ILIKE, PRAGMA). Регистр не важен. Слова из других языков (Python, MongoDB) не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=SQL_WHY,
           en={"text": "Name an SQL keyword", "note": "Like SELECT; any dialect",
               "hint": "Count SQL keywords and reserved words, including aggregate functions (COUNT, SUM), join forms (LEFT JOIN) and words from popular dialects (LIMIT, TOP, ILIKE, PRAGMA). Case does not matter. Words from other languages (Python, MongoDB) do not count. Russian and English names count the same.",
               "strip": "keyword, sql, command, statement", "reject": ", ".join(EN_SQL_WHY), "why": EN_SQL_WHY,
               "golden": "recursive queries entered the standard in SQL:1999: the word RECURSIVE lets a query refer to itself, for example to walk a tree"}),
    prompt("i3r4", "Назовите закрытый продукт Google", "Приложение, сервис или устройство, которое Google больше не поддерживает и не продаёт",
           ["продукт", "сервис", "product", "service"], R4, 0.0005,
           list(GOOGLE_WHY),
           {"c": "Google Lively", "why": "виртуальный мир: запущен 8 июля 2008 года и закрыт 31 декабря того же года, то есть прожил меньше шести месяцев"},
           hint="Засчитывать продукты, которые Google закрыл или перестал продавать (Reader, Wave, Stadia, Glass), включая те, что заменили другими приложениями. Работающие продукты (Gmail, Maps, YouTube) не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=GOOGLE_WHY,
           en={"text": "Name a Google product that has been shut down", "note": "An app, service or device Google no longer runs or sells",
               "hint": "Count products Google shut down or stopped selling (Reader, Wave, Stadia, Glass), including those replaced by other apps. Products still running (Gmail, Maps, YouTube) do not count. Russian and English names count the same.",
               "strip": "product, service", "reject": ", ".join(EN_GOOGLE_WHY), "why": EN_GOOGLE_WHY,
               "golden": "a virtual world launched on 8 July 2008 and shut down on 31 December the same year, so it lived under six months"}),
    prompt("i3r5", "Назовите структуру данных", "Как связный список",
           ["структура данных", "data structure", "structure", "структура"], R5, 0.0005,
           list(DS_WHY),
           {"c": "Дерево ван Эмде Боаса", "why": "его придумал в 1975 году голландец Питер ван Эмде Боас; операции в нём выполняются за O(log log M), то есть быстрее логарифма от числа ключей"},
           hint="Засчитывать структуры данных: базовые (массив, стек, очередь), деревья, кучи, вероятностные (фильтр Блума) и редкие. Отдельные виды деревьев и куч засчитываются каждый как своя структура. Типы значений (число), переменные, классы и алгоритмы не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=DS_WHY,
           en={"text": "Name a data structure", "note": "Like a linked list",
               "hint": "Count data structures: basic (array, stack, queue), trees, heaps, probabilistic (Bloom filter) and rare ones. Each kind of tree and heap counts as its own structure. Value types (a number), variables, classes and algorithms do not count. Russian and English names count the same.",
               "strip": "data structure, structure, the", "reject": ", ".join(EN_DS_WHY), "why": EN_DS_WHY,
               "golden": "it was invented in 1975 by the Dutchman Peter van Emde Boas, and its operations run in O(log log M) time, faster than a logarithm of the number of keys"}),
    prompt("i3r6", "Назовите то, что можно найти в типичном IT-офисе", "Предмет, а не человека",
           ["предмет", "в офисе", "thing", "the", "a"], R6, 0.0005,
           list(OFFICE_WHY),
           {"c": "Лава-лампа", "why": "стена из лава-ламп в холле штаб-квартиры Cloudflare в Сан-Франциско служит одним из источников случайности для шифрования"},
           hint="Засчитывать предметы, которые есть в обычном IT-офисе: техника, мебель, канцелярия, еда и напитки, развлечения. Людей и должности, а также абстракции (дедлайн, баг) не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=OFFICE_WHY,
           en={"text": "Name something you'd find in a typical tech office", "note": "A thing, not a person",
               "hint": "Count things found in an ordinary tech office: equipment, furniture, stationery, food and drink, entertainment. People and roles, and abstractions (deadline, bug) do not count. Russian and English names count the same.",
               "strip": "thing, the, a", "reject": ", ".join(EN_OFFICE_WHY), "why": EN_OFFICE_WHY,
               "golden": "a wall of lava lamps in the lobby of Cloudflare's San Francisco headquarters is one source of randomness for its encryption"}),
    prompt("i3r7", "Назовите криптовалюту", "Монеты и токены, живые или умершие",
           ["криптовалюта", "cryptocurrency", "крипта", "монета", "token", "токен", "the"], R7, 0.0005,
           list(CRYPTO_WHY),
           {"c": "Namecoin", "why": "ответвление кода биткоина, которое придумали прежде всего для домена .bit, защищённого от цензуры"},
           hint="Засчитывать криптовалюты и токены, действующие и закрытые, включая стейблкоины и мем-монеты. Можно назвать тикер (ETH). Технологии (блокчейн), биржи, кошельки и NFT не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=CRYPTO_WHY,
           en={"text": "Name a cryptocurrency", "note": "Coins and tokens, alive or dead",
               "hint": "Count cryptocurrencies and tokens, alive or dead, including stablecoins and meme coins. A ticker (ETH) is fine. Technologies (blockchain), exchanges, wallets and NFTs do not count. Russian and English names count the same.",
               "strip": "cryptocurrency, crypto, coin, token, the", "reject": ", ".join(EN_CRYPTO_WHY), "why": EN_CRYPTO_WHY,
               "golden": "a cryptocurrency originally forked from bitcoin software, whose flagship use is the censorship-resistant .bit domain"}),
]

write_day(3, rare, OUT, EN_OUT)
