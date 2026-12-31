"""Generate content/it/days/day12.json and content/it/en/day12_en.txt (IT Edition day 12 = 2027-01-12).

Usage (from the project folder):
    python scripts/it/gen_it_day12.py content/it/days/day12.json content/it/en/day12_en.txt
    python scripts/add_en.py content/it/days/day12.json content/it/en/day12_en.txt
    python scripts/it/verify_it_day.py content/it/days/day12.json

Prompts: content/it/candidates_days7-30.json, ids i12r1..i12r7. Spec: docs/IT_EDITION_ANSWERS_SPEC.md.
Answer line: Ru | ru aliases | share | En | en aliases (En / En aliases may be omitted: it_fill_d12_13.fill).
Shares are eyeball estimates (unverified). Golden facts were checked on 2026-12-31.
The client normaliser drops punctuation, so symbol-only emoticons cannot be matched: i12r1 uses names and
letter-bearing emoticons (see the hint).
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402
from it_fill_d12_13 import fill  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i12r1 emoticon / kaomoji ----------------
# Golden: en.wikipedia.org/wiki/Orz (read 2026-12-31): "Orz (emoticon), an emoticon representing a kneeling or
# bowing person."
R1 = fill("""
Улыбка :) | смайлик, смайл, смайлик улыбка, улыбающийся смайлик, улыбающийся, smile, smiley, happy face | 0.2 | Smiley :) | smile, smiley face, happy face, smiley
Грустный смайлик :( | грусть, грустный, грустный смайл, печальный смайлик, sad, sad face | 0.08 | Sad face :( | sad, sad smiley, frown
Подмигивание ;) | подмигивающий, подмигивающий смайлик, wink, winking face | 0.06 | Wink ;) | winking face
XD | хд, икс ди, xdd, xd смех | 0.07 | XD | xdd, laughing face
Шраг ¯\\_(ツ)_/¯ | шрагг, шраги, пожимание плечами, пожал плечами, shrug, shruggie, ツ | 0.06 | Shrug ¯\\_(ツ)_/¯ | shrug, shruggie, shrugging
Ленни ( ͡° ͜ʖ ͡°) | ленни, ленни фейс, lenny face, lenny, ленни смайл, ʖ | 0.04 | Lenny face ( ͡° ͜ʖ ͡°) | lenny, lenny face
Переворот стола (╯°□°)╯︵ ┻━┻ | переворот стола, переворот стола смайлик, table flip, tableflip, перевернуть стол, швырок стола | 0.04 | Table flip (╯°□°)╯︵ ┻━┻ | table flip, tableflip, flip table
Скобки ))) | скобочки, скобка, скобочка, смех скобками, много скобок | 0.03 | Parentheses laugh )))
UwU | уву, юву, uwu смайлик | 0.02 | UwU |
OwO | ово, owo смайлик | 0.01 | OwO |
o_O | o o, о о, o_o, удивлённый смайлик | 0.012 | o_O | o_o, o o, confused face
Плачущий T_T | плачущий, т т, tt, t_t, плач, cry, crying | 0.012 | Crying T_T | t_t, tt, t t, cry, crying
Большая улыбка :D | большая улыбка, смех, широкая улыбка, big grin, grin | 0.02 | Big grin :D | grin, big smile, laughing
Язык :P | язык, высунутый язык, показывает язык, tongue, tongue out | 0.015 | Tongue out :P | tongue, playful face
Сердечко <3 | сердечко, сердце, heart, love | 0.012 | Heart <3 | heart, love, sideways heart
Круто B) | круто, очки, крутой смайлик, cool, sunglasses | 0.008 | Cool B) | cool face, sunglasses
Нейтральный смайлик | нейтральный, равнодушный, мэх, meh | 0.005 | Neutral face | meh, straight face
Недоумение :/ | недоумение, скептик, скептичный, skeptical, unsure | 0.005 | Skeptical :/ | skeptical, unsure
Ангел O:) | ангел, ангелочек, angel | 0.004 | Angel O:) | angel
Дьявол >:) | дьявол, чёрт, злодей, devil, evil grin | 0.004 | Devil >:) | devil, evil grin
Удивление :O | удивление, ого, шок, surprised, shocked | 0.006 | Surprised :O | surprised, shocked
Поцелуй :* | поцелуй, чмок, kiss | 0.005 | Kiss :* | kiss
Мордочка кота :3 | кошачья мордочка, мордочка кошки, смайлик кот, cat face | 0.008 | Cat face :3 | cat face, w face
Каомодзи ^_^ | каомодзи, японский смайлик, довольный, счастливый, kaomoji, anime smile | 0.03 | Kaomoji ^_^ | kaomoji, anime smile
Недовольство -_- | недовольство, усталость, unamused, tired face | 0.006 | Unamused -_- | unamused, tired face
Зажмуренный >_< | зажмуренный, смущение, зажмурился, squint | 0.004 | Squint >_< | squint, frustrated
Танцующий <(^.^)> | танцующий, танцует, dancing, dance | 0.003 | Dancing <(^.^)> | dancing, dance
Объятие (>^_^)> | объятие, обнимашки, hug, объятия | 0.004 | Hug (>^_^)> | hug
Осуждение ಠ_ಠ | осуждение, взгляд осуждения, look of disapproval, disapproval | 0.008 | Look of disapproval ಠ_ಠ | disapproval
Злой переворот стола (ノಠ益ಠ)ノ彡┻━┻ | злой стол, ярость, rage flip, angry table flip, ノಠ益ಠ | 0.003 | Angry table flip (ノಠ益ಠ)ノ彡┻━┻ | rage flip, angry table flip
Медвежонок ʕ•ᴥ•ʔ | медведь, медвежонок, bear, bear face | 0.004 | Bear ʕ•ᴥ•ʔ | bear, bear face
orz | орз, орс, поклон, otz, kneeling | 0.0015 | orz | otz, kneeling person, bowing
Приветствие o/ | приветствие, привет рукой, wave, hi | 0.002 | Waving o/ | wave
Подозрение (¬_¬) | ну ну, подозрение, подозрительный, suspicious | 0.003 | Suspicious (¬_¬) | suspicious
Фейспалм | рукалицо, facepalm, face palm | 0.01 | Facepalm | face palm
Сонный (-_-)zzz | сонный, спит, спящий, sleepy, zzz | 0.003 | Sleepy (-_-)zzz | sleepy, zzz
Головокружение @_@ | головокружение, голова кругом, dizzy | 0.002 | Dizzy @_@ | dizzy
Мёртвый x_x | мертвый, умер, dead | 0.003 | Dead x_x | dead, xx
Обнимашка (づ｡◕‿‿◕｡)づ | обнимашка づ, づ｡◕‿‿◕｡づ | 0.002 | Hug (づ｡◕‿‿◕｡)づ | hug づ
Блёстки (ﾉ◕ヮ◕)ﾉ*:･ﾟ✧ | магия, блёстки, sparkle, magic | 0.0015 | Sparkle (ﾉ◕ヮ◕)ﾉ*:･ﾟ✧ | sparkle, magic
Кот =^.^= | кошка, кошечка, cat | 0.004 | Cat =^.^= | cat, kitty
Паника Σ(°△°|||)︴ | паника, ужас, panic | 0.0008 | Panic Σ(°△°|||)︴ | panic, horror
Смущённый (〃ω〃) | румянец, blush, blushing | 0.0012 | Blush (〃ω〃) | blush, blushing
Бедняга (╥_╥) | горе, горький плач, sob, sobbing | 0.0012 | Sobbing (╥_╥) | sobbing, sob
Ура ٩(◕‿◕｡)۶ | победа, ура, yay, victory | 0.0012 | Yay ٩(◕‿◕｡)۶ | yay, victory
Крутые очки (•_•) ( •_•)>⌐■-■ (⌐■_■) | deal with it, дил виз ит, очки с пикселями | 0.004 | Deal with it | deal with it
Злой :( >:( | злой, сердитый, angry, grr | 0.004 | Angry >:( | angry, grr
Сомнение :S | сомнение, растерянный, confused | 0.002 | Confused :S | confused
Стеснение :$ | стеснение, смущение краснеет, embarrassed | 0.0012 | Embarrassed :$ | embarrassed
Молчание :X | молчание, рот на замке, sealed lips | 0.0012 | Sealed lips :X | sealed lips
Обезьянка :o) | обезьянка, клоун, monkey, clown | 0.0008 | Monkey :o) | monkey
Усы :{ | усы, усатый, moustache, mustache | 0.0008 | Moustache :{ | mustache
Слёзы ;_; | слезинка, грустные слёзы, tears | 0.002 | Tears ;_; | tears
""")
ROWS1 = [
    ("emoji", "это картинки Юникода, а не символьные смайлики", "Unicode pictures, not text emoticons"),
    ("эмодзи", "это картинки Юникода, а не символьные смайлики", "emoji", "Unicode pictures, not text emoticons"),
    ("стикер", "это картинка, а не набор символов", "sticker", "a picture, not a string of symbols"),
    ("гифка", "это анимация, а не набор символов", "gif", "an animation, not a string of symbols"),
    ("мем", "это шутка из картинки, а не смайлик", "meme", "a picture joke, not an emoticon"),
    ("ascii", "это название набора символов, а не конкретный смайлик", "ascii art", "a character set, not a specific emoticon"),
    ("лол", "это слово-междометие, а не смайлик", "lol", "an interjection, not an emoticon"),
]

# ---------------- i12r2 video game about hacking / programming / AI ----------------
# Golden: en.wikipedia.org/wiki/TIS-100 (read 2026-12-31): "developed by Zachtronics Industries"; the player writes
# "mock assembly language code" to complete tasks on a fictional, corrupted computer; released July 2015
# for Windows, OS X and Linux.
R2 = fill("""
Watch Dogs | вотч догс, вочдогс, watch dogs 2, watch dogs legion, вотч догс 2, вотч догс легион | 0.2 | Watch Dogs | watch dogs 2, watch dogs legion
Cyberpunk 2077 | киберпанк, киберпанк 2077, cyberpunk | 0.12 | Cyberpunk 2077 | cyberpunk
Detroit: Become Human | детройт, детроит, detroit, детройт стать человеком, detroit become human | 0.08 | Detroit: Become Human | detroit, detroit become human
Hacknet | хакнет | 0.06 | Hacknet |
Uplink | аплинк, uplink hacker elite, uplink: hacker elite | 0.04 | Uplink | uplink hacker elite
Deus Ex | деус экс, дэус экс, deus ex human revolution, deus ex mankind divided | 0.05 | Deus Ex | deus ex human revolution, deus ex mankind divided
System Shock | систем шок, system shock 2, систем шок 2, shodan | 0.02 | System Shock | system shock 2
The Talos Principle | талос принцип, принцип талоса, talos principle | 0.012 | The Talos Principle | talos principle
SOMA | сома | 0.01 | SOMA |
Human Resource Machine | хьюман ресурс машин | 0.008 | Human Resource Machine |
7 Billion Humans | seven billion humans, 7 миллиардов людей, 7 billion | 0.004 | 7 Billion Humans | seven billion humans
Shenzhen I/O | shenzhen io, шэньчжэнь, шеньжень io, шэньчжэнь io | 0.004 | Shenzhen I/O | shenzhen io
EXAPUNKS | экзапанкс, exa punks | 0.005 | EXAPUNKS | exa punks
SpaceChem | спейсхем, space chem | 0.003 | SpaceChem | space chem
Infinifactory | инфинифактори | 0.002 | Infinifactory |
Else Heart.Break() | else heart break, элс харт брейк, else heartbreak | 0.0015 | Else Heart.Break() | else heart break, else heartbreak
Hack 'n' Slash | hack n slash, хак н слэш, hack and slash | 0.002 | Hack 'n' Slash | hack n slash
Hacker Evolution | хакер эволюшн | 0.0015 | Hacker Evolution |
Digital: A Love Story | digital a love story, диджитал, диджитал э лав стори | 0.0015 | Digital: A Love Story | digital a love story
Orwell | оруэлл, orwell keeping an eye on you | 0.003 | Orwell |
Quadrilateral Cowboy | квадрилатерал ковбой | 0.0012 | Quadrilateral Cowboy |
Duskers | даскерс | 0.0015 | Duskers |
Replica | реплика, replica game | 0.0012 | Replica |
Hackmud | хакмад | 0.0015 | Hackmud |
Bitburner | битбёрнер, битбернер | 0.0012 | Bitburner |
Screeps | скрипс | 0.0015 | Screeps |
CodeCombat | кодкомбат, код комбат, code combat | 0.0015 | CodeCombat | code combat
Colobot | колобот | 0.0008 | Colobot |
Core War | кор вар, корвар | 0.001 | Core War | corewar
Grey Hack | грей хак, gray hack | 0.0008 | Grey Hack | gray hack
Observation | обзервейшн | 0.0012 | Observation |
Neuromancer | нейромант | 0.0012 | Neuromancer |
Hacker | хакер, hacker 1985 | 0.002 | Hacker | hacker 1985
Darwinia | дарвиния | 0.0008 | Darwinia |
Tron 2.0 | трон 2.0, трон 2, tron 2 | 0.002 | Tron 2.0 | tron 2
while True: learn() | while true learn, вайл тру лёрн | 0.0008 | while True: learn() | while true learn
Midnight Protocol | миднайт протокол | 0.0006 | Midnight Protocol |
NITE Team 4 | nite team, найт тим 4, nite team 4 | 0.0006 | NITE Team 4 | nite team
Turing Complete | тьюринг комплит | 0.0008 | Turing Complete |
Last Call BBS | ласт колл | 0.0004 | Last Call BBS | last call
Robot Odyssey | робот одиссей | 0.0004 | Robot Odyssey |
Robocode | робокод | 0.0006 | Robocode |
The Turing Test | тьюринг тест, игра тьюринг тест, turing test | 0.0012 | The Turing Test | turing test
Event[0] | event 0, ивент 0, ивент ноль | 0.0008 | Event[0] | event 0
Pony Island | пони айленд | 0.0012 | Pony Island |
Gunpoint | ганпоинт | 0.0015 | Gunpoint |
Molek-Syntez | молек синтез, молек-синтез | 0.0003 | Molek-Syntez | molek syntez
Lightbot | лайтбот, light bot | 0.0006 | Lightbot | light bot
GladiaBots | гладиаботс, gladia bots | 0.0003 | GladiaBots | gladia bots
Autonauts | автонавтс | 0.0004 | Autonauts |
TIS-100 | tis 100, тис 100, тис-100 | 0.0006 | TIS-100 | tis 100
""")
ROWS2 = [
    ("gta", "это не игра о хакерах или ИИ: взлом там случайный эпизод", "hacking there is a side episode, not the theme"),
    ("minecraft", "это не игра о программировании как главной теме", "programming is not its main theme"),
    ("scratch", "это среда обучения, а не видеоигра", "a learning environment, not a video game"),
    ("hackthebox", "это учебная платформа, а не видеоигра", "a training platform, not a video game"),
    ("hack the box", "это учебная платформа, а не видеоигра", "a training platform, not a video game"),
    ("hackerrank", "это платформа задач, а не видеоигра", "a coding-task platform, not a video game"),
    ("leetcode", "это платформа задач, а не видеоигра", "a coding-task platform, not a video game"),
    ("matrix", "это фильм, а не видеоигра", "матрица", "a film, not a video game"),
    ("игра", "нужно назвать конкретную игру", "game", "name a specific game"),
]

# ---------------- i12r3 chess engine / computer ----------------
# Golden: en.wikipedia.org/wiki/Kaissa (read 2026-12-31): "Kaissa became the first world computer chess champion in
# 1974 in Stockholm."; it "won all four games" ahead of Chess 4, CHAOS and Ribbit; made by a team incl. Georgy
# Adelson-Velsky, Vladimir Arlazarov, Alexander Bitman, Anatoly Uskov.
R3 = fill("""
Stockfish | стокфиш, сток фиш, stockfish 16, stockfish nnue, стокфиш 17 | 0.25 | Stockfish | stockfish 16, stockfish nnue
Deep Blue | дип блю, дипблю, дип блу, deep blue ibm, дипблу | 0.2 | Deep Blue | deep blue ibm
AlphaZero | альфазеро, альфа зеро, alpha zero | 0.1 | AlphaZero | alpha zero
Leela Chess Zero | lc0, лила, лила чесс зеро, leela, лила зеро, leela zero | 0.05 | Leela Chess Zero | lc0, leela, leela zero
Fritz | фриц, chessbase fritz, deep fritz, дип фриц | 0.04 | Fritz | deep fritz, chessbase fritz
Komodo | комодо | 0.03 | Komodo |
Houdini | гудини, хаудини | 0.02 | Houdini |
Rybka | рыбка, рибка | 0.02 | Rybka |
Deep Thought | дип сот, дип тхот | 0.012 | Deep Thought |
Shredder | шреддер, шредер | 0.008 | Shredder |
Chessmaster | чессмастер, шахматный мастер | 0.006 | Chessmaster |
GNU Chess | гну чесс, gnuchess | 0.005 | GNU Chess | gnuchess
Crafty | крафти | 0.004 | Crafty |
Junior | джуниор, deep junior | 0.004 | Junior | deep junior
Hydra | гидра, hydra chess | 0.004 | Hydra | hydra chess
Belle | белль, белл, bell | 0.0015 | Belle |
Sargon | саргон | 0.003 | Sargon |
Mephisto | мефисто | 0.0025 | Mephisto |
Fidelity Chess Challenger | chess challenger, чесс челленджер, fidelity | 0.0025 | Fidelity Chess Challenger | chess challenger, fidelity
Fat Fritz | фэт фриц | 0.002 | Fat Fritz |
MuZero | мюзеро, му зеро | 0.002 | MuZero | mu zero
Hiarcs | хиарс | 0.0012 | Hiarcs |
Critter | критер | 0.0008 | Critter |
Fruit | фрут, фрукт | 0.0008 | Fruit |
Glaurung | глаурунг | 0.0008 | Glaurung |
Toga II | тога, toga, тога 2 | 0.0008 | Toga II | toga
Zappa | заппа | 0.0006 | Zappa |
Ruffian | раффиан | 0.0005 | Ruffian |
Naum | наум | 0.0006 | Naum |
Booot | бут | 0.0004 | Booot |
Arasan | араcан | 0.0004 | Arasan |
Ethereal | этереал | 0.0006 | Ethereal |
Berserk | берсерк | 0.0004 | Berserk |
RubiChess | рубичесс | 0.0003 | RubiChess |
Igel | игель | 0.0003 | Igel |
Seer | сиир | 0.0003 | Seer |
Torch | торч | 0.0004 | Torch |
Maia | майя, maia chess | 0.0008 | Maia | maia chess
Sunfish | санфиш | 0.0004 | Sunfish |
Kaissa | каисса | 0.0006 | Kaissa | caissa
Mac Hack | mac hack vi, мак хак, мак хак 6 | 0.0008 | Mac Hack | mac hack vi
Cray Blitz | крей блиц | 0.0004 | Cray Blitz |
HiTech | хайтек, hi tech | 0.0006 | HiTech | hi tech
ChipTest | чиптест, chip test | 0.0004 | ChipTest | chip test
Turochamp | турочамп, turing chess, машина тьюринга шахматы | 0.0006 | Turochamp | turing chess
El Ajedrecista | эль ахедресиста, ахедресиста, шахматный автомат торреса кеведо | 0.0003 | El Ajedrecista | ajedrecista
Los Alamos Chess | лос аламос шахматы, лос-аламос | 0.0004 | Los Alamos Chess | los alamos
Chess 4.7 | chess 4, чесс 4, чесс 4.7, chess 4.x | 0.0008 | Chess 4.7 | chess 4, chess 4.x
Chess Titans | чесс титанс | 0.0012 | Chess Titans |
Boris | борис, boris chess computer | 0.0004 | Boris | boris chess computer
Genius | женюс, дженьюс, chess genius | 0.0006 | Genius | chess genius
Rebel | ребел | 0.0006 | Rebel |
Dragon | дракон, dragon by komodo | 0.0008 | Dragon | dragon by komodo
Ippolit | иппо литт, ипполит | 0.0003 | Ippolit |
Robbolito | роббо лито | 0.0003 | Robbolito |
Gull | гулл | 0.0003 | Gull |
Spike | спайк | 0.0003 | Spike |
Loop | луп | 0.0003 | Loop |
Sesse | сессе | 0.0003 | Sesse |
""")
R3 = "\n".join(l for l in R3.splitlines() if not l.startswith("Sesse"))
ROWS3 = [
    ("alphago", "это программа для го, а не для шахмат", "a Go program, not a chess one"),
    ("альфаго", "это программа для го, а не для шахмат", "alphago", "a Go program, not a chess one"),
    ("chess.com", "это сайт, а не шахматный движок", "a website, not a chess engine"),
    ("lichess", "это сайт, а не шахматный движок", "a website, not a chess engine"),
    ("личесс", "это сайт, а не шахматный движок", "lichess", "a website, not a chess engine"),
    ("chessbase", "это база и оболочка, а не движок", "a database and interface, not an engine"),
    ("магнус карлсен", "это шахматист, а не программа", "magnus carlsen", "a player, not a program"),
    ("каспаров", "это шахматист, а не программа", "kasparov", "a player, not a program"),
    ("watson", "это не шахматная программа", "ватсон", "not a chess program"),
    ("chatgpt", "это не шахматный движок", "not a chess engine"),
]

# ---------------- i12r4 data visualization / BI ----------------
# Golden: en.wikipedia.org/wiki/Apache_Superset (read 2026-12-31): "The application started as a hack-a-thon project
# by Maxime Beauchemin." (he created it at Airbnb and also created Apache Airflow).
R4 = fill("""
Tableau | табло, тэбло, tableau public, tableau desktop | 0.22 | Tableau | tableau public, tableau desktop
Power BI | повер би ай, пауэр би ай, пауэр би, power bi desktop, powerbi, повербиай, пауэрби | 0.2 | Power BI | power bi desktop, powerbi
Matplotlib | матплотлиб, matplotlib pyplot, pyplot, мат плот либ | 0.08 | Matplotlib | pyplot, matplotlib pyplot
Grafana | графана | 0.07 | Grafana |
Looker | лукер, looker studio, лукер студио, google data studio, data studio, гугл дата студио | 0.05 | Looker | looker studio, google data studio, data studio
Qlik | клик, qlik sense, qlikview, куликвью, клик сенс | 0.03 | Qlik | qlik sense, qlikview
Metabase | метабейс, метабаза | 0.03 | Metabase |
Plotly | плотли, plotly dash, plotly express | 0.03 | Plotly | plotly dash, plotly express
D3.js | d3, д3, дэ три, d3 js, д3 жс | 0.04 | D3.js | d3, d3 js
Seaborn | сиборн, сибон | 0.03 | Seaborn |
Kibana | кибана | 0.02 | Kibana |
Redash | редаш | 0.006 | Redash |
Apache Superset | superset, суперсет, апач суперсет | 0.002 | Apache Superset | superset
Yandex DataLens | datalens, даталенс, яндекс даталенс, yandex datalens, дата ленс | 0.01 | Yandex DataLens | datalens
Sisense | сайсенс, сисенс | 0.004 | Sisense |
MicroStrategy | майкростратеджи, микростратеджи | 0.004 | MicroStrategy |
SAP BusinessObjects | business objects, businessobjects, бизнес объектс, сап бизнес обджектс | 0.004 | SAP BusinessObjects | business objects, businessobjects
IBM Cognos | cognos, когнос | 0.004 | IBM Cognos | cognos
Domo | домо | 0.003 | Domo |
ThoughtSpot | тхотспот, сотспот | 0.003 | ThoughtSpot |
Spotfire | спотфайр, tibco spotfire | 0.003 | Spotfire | tibco spotfire
Zoho Analytics | зохо аналитикс, zoho | 0.003 | Zoho Analytics | zoho
Chart.js | chartjs, чартжс, чарт js | 0.008 | Chart.js | chartjs
Highcharts | хайчартс | 0.006 | Highcharts |
ggplot2 | ggplot, джиджиплот, жж плот | 0.012 | ggplot2 | ggplot
Bokeh | боке, бокех | 0.008 | Bokeh |
Altair | альтаир | 0.004 | Altair |
Dash | дэш | 0.003 | Dash |
Observable | обзервабл, observable plot, observable framework | 0.002 | Observable | observable plot
Datawrapper | датаврэппер | 0.002 | Datawrapper |
Flourish | флориш | 0.002 | Flourish |
RAWGraphs | raw graphs, рав графс | 0.001 | RAWGraphs | raw graphs
Gephi | гефи | 0.0015 | Gephi |
Apache ECharts | echarts, эчартс, e charts | 0.004 | Apache ECharts | echarts
Vega-Lite | vega lite, vega, вега | 0.0015 | Vega-Lite | vega lite, vega
Lightdash | лайтдэш | 0.0008 | Lightdash |
Evidence | evidence dev | 0.0004 | Evidence | evidence dev
Preset | пресет | 0.0006 | Preset |
Holistics | холистикс | 0.0004 | Holistics |
Amazon QuickSight | quicksight, куиксайт, квиксайт | 0.004 | Amazon QuickSight | quicksight
Visiology | визиолоджи | 0.002 | Visiology |
Luxms BI | luxms, люксмс | 0.001 | Luxms BI | luxms
Mode | mode analytics | 0.0012 | Mode | mode analytics
Chartio | чартио | 0.0006 | Chartio |
Periscope Data | periscope, перископ | 0.0006 | Periscope Data | periscope
Birst | бёрст | 0.0003 | Birst |
Pentaho | пентахо | 0.0012 | Pentaho |
JasperReports | jasper, джаспер, jaspersoft | 0.0012 | JasperReports | jasper, jaspersoft
BIRT | бёрт | 0.0004 | BIRT |
Infogram | инфограм | 0.0008 | Infogram |
Google Charts | гугл чартс, google chart | 0.003 | Google Charts | google chart
Recharts | рэчартс, ричартс | 0.0008 | Recharts |
Nivo | нево, нивоу | 0.0003 | Nivo |
FusionCharts | фьюжн чартс | 0.0008 | FusionCharts |
amCharts | амчартс, am charts | 0.0006 | amCharts | am charts
Gnuplot | гнуплот, gnu plot | 0.004 | Gnuplot | gnu plot
Origin | ориджин, originlab | 0.001 | Origin | originlab
Plotnine | плотнайн | 0.0003 | Plotnine |
HoloViews | холовьюс | 0.0003 | HoloViews |
Shiny | шайни, r shiny | 0.004 | Shiny | r shiny
Folium | фолиум | 0.0006 | Folium |
Kepler.gl | kepler, кеплер, kepler gl | 0.0006 | Kepler.gl | kepler, kepler gl
""")
ROWS4 = [
    ("excel", "это табличный процессор, а не инструмент визуализации или BI", "a spreadsheet, not a visualization or BI tool"),
    ("эксель", "это табличный процессор, а не инструмент визуализации или BI", "excel", "a spreadsheet, not a visualization or BI tool"),
    ("google sheets", "это табличный процессор, а не инструмент визуализации или BI", "a spreadsheet, not a visualization or BI tool"),
    ("pandas", "это библиотека обработки данных, а не визуализации", "a data-processing library, not a visualization one"),
    ("jupyter", "это среда блокнотов, а не инструмент визуализации", "a notebook environment, not a visualization tool"),
    ("sql", "это язык запросов, а не инструмент визуализации", "a query language, not a visualization tool"),
    ("python", "это язык программирования, а не инструмент визуализации", "a programming language, not a visualization tool"),
    ("canva", "это графический редактор, а не инструмент данных", "a graphic design editor, not a data tool"),
    ("figma", "это графический редактор, а не инструмент данных", "a design editor, not a data tool"),
    ("powerpoint", "это редактор презентаций, а не инструмент данных", "a slide editor, not a data tool"),
    ("splunk", "это система журналов и поиска, а не инструмент визуализации", "a log search platform, not a visualization tool"),
]

# ---------------- i12r5 shell / terminal ----------------
# Golden: en.wikipedia.org/wiki/Thompson_shell (read 2026-12-31): the shell "was written by Ken Thompson", debuted in
# the first version of Unix in 1971 and was replaced "by the Bourne shell in Version 7 Unix and the C shell in 2BSD";
# "goto" is implemented outside the shell, and globbing defers to an external "glob" command.
R5 = fill("""
bash | баш, бэш, bourne again shell, git bash, баш шелл | 0.25 | bash | bourne again shell, git bash
PowerShell | павершелл, пауэршелл, powershell core, pwsh, повершелл | 0.12 | PowerShell | powershell core, pwsh
Windows Terminal | виндовс терминал, windows terminal app | 0.1 | Windows Terminal | windows terminal app
cmd | командная строка, cmd.exe, command prompt, ком промт, командная строка windows | 0.1 | cmd | command prompt, cmd exe
zsh | зш, z shell, зет шелл, oh my zsh | 0.08 | zsh | z shell, oh my zsh
Terminal (macOS) | терминал mac, terminal app, macos terminal, терминал macos | 0.04 | Terminal (macOS) | macos terminal
iTerm2 | итерм, iterm, итерм2, айтерм, итерм 2 | 0.04 | iTerm2 | iterm
fish | фиш, friendly interactive shell | 0.025 | fish | friendly interactive shell
sh | эс эйч, bourne shell, борн шелл | 0.02 | sh | bourne shell
PuTTY | патти, путти, пюти | 0.025 | PuTTY | putty
tmux | тмукс, тмакс, т мукс | 0.02 | tmux |
Alacritty | алакритти, алакрити | 0.01 | Alacritty |
kitty | китти | 0.008 | kitty |
GNOME Terminal | gnome terminal, гном терминал | 0.008 | GNOME Terminal | gnome terminal
Konsole | консоль kde, konsole kde | 0.006 | Konsole |
xterm | икс терм | 0.006 | xterm |
Warp | уорп, warp terminal | 0.008 | Warp | warp terminal
Hyper | хайпер | 0.004 | Hyper |
Cygwin | сигвин, цигвин | 0.006 | Cygwin |
tcsh | ти си эс, tc shell | 0.003 | tcsh | tc shell
csh | си шелл, c shell, си эс эйч | 0.006 | csh | c shell
ksh | korn shell, корн шелл, кш | 0.006 | ksh | korn shell
Nushell | nu, нушелл, nu shell, ню шелл | 0.006 | Nushell | nu, nu shell
Terminator | терминатор | 0.004 | Terminator |
Tilix | тиликс | 0.002 | Tilix |
Guake | гуак | 0.002 | Guake |
Yakuake | якуаке | 0.0012 | Yakuake |
ConEmu | конэму, conemu | 0.006 | ConEmu |
Cmder | кмдер | 0.004 | Cmder |
MobaXterm | мобаксерм, мобаикстерм | 0.004 | MobaXterm |
Termius | термиус | 0.003 | Termius |
SecureCRT | secure crt, секьюр crt | 0.0015 | SecureCRT | secure crt
rxvt | rxvt-unicode, urxvt | 0.002 | rxvt | rxvt-unicode, urxvt
WezTerm | wez term, везтерм | 0.0015 | WezTerm | wez term
Ghostty | гостти | 0.002 | Ghostty |
Elvish | элвиш | 0.0012 | Elvish |
xonsh | ксонш, иксонш | 0.002 | xonsh |
Oils | oil shell, oilshell, ysh | 0.0008 | Oils | oil shell, oilshell, ysh
dash | дэш, debian almquist shell | 0.003 | dash | debian almquist shell
Almquist shell | ash, ащ, ash shell, busybox ash | 0.0012 | Almquist shell | ash, busybox ash
Eshell | эшелл, emacs shell | 0.0008 | Eshell | emacs shell
COMMAND.COM | command com, командком | 0.0015 | COMMAND.COM | command com
Thompson shell | thompson, томпсон, шелл томпсона, оболочка томпсона | 0.0005 | Thompson shell | thompson
GNU Screen | screen, скрин | 0.004 | GNU Screen | screen
Cool Retro Term | cool-retro-term, cool retro, крутой ретро терминал | 0.0012 | Cool Retro Term | cool-retro-term, cool retro
Termux | термукс | 0.006 | Termux |
Zellij | зеллидж | 0.0008 | Zellij |
Tabby | табби | 0.0015 | Tabby |
Wave Terminal | wave, wave term | 0.0004 | Wave Terminal | wave
Rio | рио, rio terminal | 0.0003 | Rio | rio terminal
foot | фут | 0.0003 | foot |
st | simple terminal, suckless terminal | 0.0004 | st | simple terminal, suckless terminal
Terminology | терминолоджи | 0.0003 | Terminology |
Fluent Terminal | флуент терминал | 0.0004 | Fluent Terminal |
Windows Console Host | conhost, conhost.exe, консольный хост | 0.0012 | Windows Console Host | conhost, conhost exe
Ion shell | ion | 0.0003 | Ion shell | ion
Kermit | кермит, c-kermit | 0.0006 | Kermit | c-kermit
HyperTerminal | гипертерминал, hyperterminal windows | 0.0012 | HyperTerminal | hyperterminal windows
Mintty | минтти | 0.0004 | Mintty |
Konsole2 | | 0.0
""")
R5 = "\n".join(l for l in R5.splitlines() if not l.startswith("Konsole2"))
ROWS5 = [
    ("linux", "это операционная система, а не оболочка и не терминал", "an operating system, not a shell or terminal"),
    ("ubuntu", "это дистрибутив, а не оболочка и не терминал", "a distribution, not a shell or terminal"),
    ("python", "это язык программирования, а не оболочка", "a programming language, not a shell"),
    ("vim", "это редактор, а не оболочка", "an editor, not a shell"),
    ("vscode", "это редактор, а не терминал", "an editor, not a terminal"),
    ("ssh", "это протокол, а не оболочка и не терминал", "a protocol, not a shell or terminal"),
    ("docker", "это платформа контейнеров, а не оболочка", "a container platform, not a shell"),
    ("git", "это система контроля версий, а не оболочка", "a version control system, not a shell"),
    ("консоль", "нужно назвать конкретную программу", "console", "name a specific program"),
    ("терминал", "нужно назвать конкретную программу", "terminal", "name a specific program"),
]

# ---------------- i12r6 company bought by Google/Apple/Microsoft/Amazon/Meta ----------------
# Golden: en.wikipedia.org/wiki/Anobit (read 2026-12-31): Anobit, a "fabless designer of flash memory controllers",
# "was acquired by Apple in 2012"; price never disclosed; Bloomberg, citing two shareholders, reported about $390 million.
R6 = fill("""
YouTube | ютуб, you tube, ютьюб | 0.22 | YouTube | you tube
Instagram | инстаграм, инста, инстаграмм, insta | 0.17 | Instagram | insta
WhatsApp | ватсап, вацап, воцап, ватсапп, whats app | 0.1 | WhatsApp | whats app
GitHub | гитхаб, гит хаб | 0.08 | GitHub | git hub
LinkedIn | линкедин, линкед ин | 0.06 | LinkedIn | linked in
Skype | скайп | 0.04 | Skype |
DeepMind | дипмайнд, дип майнд | 0.04 | DeepMind | deep mind
Android | андроид, android inc | 0.04 | Android | android inc
Twitch | твич | 0.03 | Twitch |
Oculus | окулус, oculus vr | 0.03 | Oculus | oculus vr
Mojang | моджанг, minecraft, майнкрафт | 0.03 | Mojang | minecraft
Beats | битс, beats electronics, beats by dre | 0.03 | Beats | beats electronics, beats by dre
Nest | нест, nest labs | 0.02 | Nest | nest labs
Fitbit | фитбит | 0.02 | Fitbit |
Waze | вейз, уэйз | 0.02 | Waze |
Whole Foods | whole foods market, хол фудс | 0.02 | Whole Foods | whole foods market
Activision Blizzard | activision, blizzard, активижн, близзард, активижн близзард | 0.02 | Activision Blizzard | activision, blizzard
ZeniMax | zenimax media, bethesda, бетесда, зенимакс | 0.015 | ZeniMax | zenimax media, bethesda
Motorola Mobility | motorola, моторола, моторола мобилити | 0.015 | Motorola Mobility | motorola
Nokia | нокиа, nokia devices, нокиа девайсес | 0.012 | Nokia | nokia devices
Mandiant | мандиант | 0.01 | Mandiant |
Shazam | шазам | 0.01 | Shazam |
Siri | сири | 0.01 | Siri |
NeXT | некст, next computer | 0.006 | NeXT | next computer
Zappos | заппос | 0.008 | Zappos |
Audible | аудибл | 0.008 | Audible |
IMDb | имдб, imdb.com, imdb com | 0.008 | IMDb | imdb com
Ring | ринг, ring doorbell | 0.008 | Ring | ring doorbell
MGM | mgm studios, metro goldwyn mayer, мгм | 0.01 | MGM | mgm studios, metro goldwyn mayer
Kaggle | кэггл, каггл | 0.008 | Kaggle |
Giphy | гифи | 0.01 | Giphy |
Goodreads | гудридс | 0.006 | Goodreads |
DoubleClick | дабл клик, доубл клик | 0.006 | DoubleClick | double click
Picasa | пикаса | 0.004 | Picasa |
Blogger | блоггер, blogger.com, блогспот | 0.004 | Blogger | blogger com, blogspot
Hotmail | хотмейл, hotmail.com | 0.008 | Hotmail | hotmail com
Yammer | ямер, яммер | 0.004 | Yammer |
Xamarin | ксамарин | 0.004 | Xamarin |
Nuance | нюанс, нуанс, nuance communications | 0.006 | Nuance | nuance communications
Dark Sky | дарк скай, dark sky weather | 0.004 | Dark Sky | dark sky weather
PrimeSense | праймсенс, prime sense | 0.003 | PrimeSense | prime sense
Texture | текстчур | 0.0012 | Texture |
Anobit | анобит | 0.0008 | Anobit |
P.A. Semi | pa semi, па семи, p a semi | 0.003 | P.A. Semi | pa semi
Beluga | белуга | 0.0008 | Beluga |
Onavo | онаво | 0.0015 | Onavo |
Kustomer | кастомер | 0.001 | Kustomer |
CTRL-labs | ctrl labs, контрол лабс | 0.0012 | CTRL-labs | ctrl labs
Parse | парс | 0.002 | Parse |
LiveRail | лайврейл | 0.0008 | LiveRail |
Face.com | face com, фейс.ком | 0.0008 | Face.com | face com
Mapillary | мапиллари | 0.0012 | Mapillary |
Keyhole | кейхол, google earth, гугл эрс | 0.0025 | Keyhole | google earth
Applied Semantics | апплайд семантикс | 0.0008 | Applied Semantics |
ITA Software | ita, ита софтвер | 0.0012 | ITA Software | ita
Zagat | загат | 0.0015 | Zagat |
Titan Aerospace | титан аэроспейс | 0.0008 | Titan Aerospace |
Looker | лукер | 0.004 | Looker |
Quidsi | diapers.com, diapers com | 0.0008 | Quidsi | diapers com
Woot | вут | 0.0015 | Woot |
Kiva Systems | kiva, кива | 0.003 | Kiva Systems | kiva
Annapurna Labs | annapurna, аннапурна | 0.0015 | Annapurna Labs | annapurna
Zoox | зокс | 0.0025 | Zoox |
Eero | ееро, иро | 0.0015 | Eero |
PillPack | пиллпак | 0.0015 | PillPack |
Souq | сук, souq.com, souq com | 0.0008 | Souq | souq com
Wickr | викр | 0.0004 | Wickr |
ComiXology | комиксология, comixology | 0.0012 | ComiXology |
Workflow | воркфлоу | 0.001 | Workflow |
Turi | тури | 0.0004 | Turi |
Pixelmator | пикселматор | 0.0008 | Pixelmator |
Emagic | эмаджик | 0.0006 | Emagic |
Metaio | метайо | 0.0004 | Metaio |
npm | нпм | 0.003 | npm |
""")
# R6 shares were summed too high at first; scale every row except the leader (estimates, unverified)
R6 = "\n".join(l if l.startswith("YouTube |") else "|".join(x if i != 2 else " %.4g " % (float(x) * 0.62) for i, x in enumerate(l.split("|"))) for l in R6.splitlines())
ROWS6 = [
    ("tesla", "её никто из названных пяти компаний не покупал", "none of the five named companies bought it"),
    ("тесла", "её никто из названных пяти компаний не покупал", "tesla", "none of the five named companies bought it"),
    ("openai", "её не покупала ни одна из пяти компаний", "none of the five companies bought it"),
    ("twitter", "её купил не один из пяти названных, а другой покупатель", "bought by a buyer outside the five named"),
    ("твиттер", "её купил не один из пяти названных, а другой покупатель", "twitter", "bought by a buyer outside the five named"),
    ("tiktok", "её не покупала ни одна из пяти компаний", "none of the five companies bought it"),
    ("slack", "её купила Salesforce, а не одна из пяти компаний", "bought by Salesforce, not one of the five"),
    ("figma", "сделку не завершили", "the deal was never completed"),
    ("arm", "сделку не завершили", "the deal was never completed"),
    ("netflix", "её не покупала ни одна из пяти компаний", "none of the five companies bought it"),
]

# ---------------- i12r7 unit of digital information ----------------
# Golden: en.wikipedia.org/wiki/Hartley_(unit) (read 2026-12-31): "It is named after Ralph Hartley"; it "is a
# logarithmic unit that measures information or entropy" with base-10 logarithms, "also called a ban, or a dit"
# ("decimal digit"); "One ban corresponds to ln(10) nat = log2(10) Sh", about 3.322 bits.
R7 = fill("""
Байт | byte, байты, б | 0.22 | Byte | bytes
Гигабайт | gigabyte, гб, гигабайты, гиг, гигов, gb | 0.17 | Gigabyte | gb, gig, gigabytes
Мегабайт | megabyte, мб, мегабайты, мег, mb | 0.12 | Megabyte | mb, megabytes
Килобайт | kilobyte, кб, килобайты, kb | 0.09 | Kilobyte | kb, kilobytes
Терабайт | terabyte, тб, терабайты, tb | 0.09 | Terabyte | tb, terabytes
Бит | bit, биты | 0.07 | Bit | bits
Петабайт | petabyte, пб, pb | 0.025 | Petabyte | pb
Экзабайт | exabyte, эб, eb | 0.012 | Exabyte | eb
Зеттабайт | zettabyte, зб, zb, зетабайт | 0.008 | Zettabyte | zb, zetabyte
Йоттабайт | yottabyte, йб, yb, йотабайт | 0.006 | Yottabyte | yb, yotabyte
Ниббл | nibble, нибл, полубайт, тетрада | 0.01 | Nibble | nybble, half byte
Слово | word, машинное слово, machine word | 0.006 | Word | machine word
Гибибайт | gibibyte, гибибайты, gib | 0.007 | Gibibyte | gib
Мебибайт | mebibyte, мебибайты, mib | 0.007 | Mebibyte | mib
Кибибайт | kibibyte, кибибайты, kib | 0.007 | Kibibyte | kib
Тебибайт | tebibyte, тебибайты, tib | 0.004 | Tebibyte | tib
Пебибайт | pebibyte, pib | 0.0015 | Pebibyte | pib
Эксбибайт | exbibyte, eib, эксибайт | 0.001 | Exbibyte | eib
Зебибайт | zebibyte, zib | 0.0008 | Zebibyte | zib
Йобибайт | yobibyte, yib | 0.0006 | Yobibyte | yib
Ронабайт | ronnabyte, ронна байт, ronabyte | 0.0006 | Ronnabyte | ronabyte
Кветтабайт | quettabyte, кветта байт | 0.0004 | Quettabyte |
Килобит | kilobit, кбит, kbit | 0.012 | Kilobit | kbit
Мегабит | megabit, мбит, mbit | 0.014 | Megabit | mbit
Гигабит | gigabit, гбит, gbit | 0.008 | Gigabit | gbit
Терабит | terabit, тбит, tbit | 0.003 | Terabit | tbit
Шеннон | shannon, sh | 0.0012 | Shannon | sh
Нат | nat, нит, nit | 0.0015 | Nat | nit
Хартли | hartley, hart, харли, ban, бан, dit, дит | 0.0006 | Hartley | hart, ban, dit
Трит | trit, ternary digit | 0.0015 | Trit | ternary digit
Кубит | qubit, qbit, кьюбит | 0.012 | Qubit | qbit
Кутрит | qutrit | 0.0004 | Qutrit |
Октет | octet, октеты | 0.004 | Octet | octets
Двойное слово | dword, double word, дабл ворд | 0.002 | Double word | dword
Четверное слово | qword, quad word, квад ворд | 0.0008 | Quad word | qword
Кибибит | kibibit, kibit | 0.0004 | Kibibit | kibit
Мебибит | mebibit, mibit | 0.0004 | Mebibit | mibit
Гибибит | gibibit, gibit | 0.0003 | Gibibit | gibit
Эксабит | exabit, эбит | 0.0004 | Exabit | ebit
Петабит | petabit, пбит | 0.0006 | Petabit | pbit
Зеттабит | zettabit, збит | 0.0003 | Zettabit | zbit
Йоттабит | yottabit, йбит | 0.0003 | Yottabit | ybit
Ронабит | ronnabit | 0.0003 | Ronnabit |
Кветтабит | quettabit | 0.0003 | Quettabit |
Тебибит | tebibit, tibit | 0.0003 | Tebibit | tibit
Пебибит | pebibit, pibit | 0.0003 | Pebibit | pibit
Эксбибит | exbibit, eibit | 0.0003 | Exbibit | eibit
""")
ROWS7 = [
    ("герц", "это единица частоты, а не информации", "hertz", "a unit of frequency, not of information"),
    ("гц", "это единица частоты, а не информации", "hz", "a unit of frequency, not of information"),
    ("бод", "это единица скорости символов, а не объёма информации", "baud", "a symbol-rate unit, not an amount of information"),
    ("бит в секунду", "это скорость передачи, а не единица объёма", "bits per second", "a transfer rate, not a unit of amount"),
    ("мбит/с", "это скорость передачи, а не единица объёма", "mbps", "a transfer rate, not a unit of amount"),
    ("мегагерц", "это единица частоты, а не информации", "megahertz", "a unit of frequency, not of information"),
    ("пиксель", "это единица изображения, а не информации", "pixel", "an image unit, not an information unit"),
    ("вольт", "это единица напряжения, а не информации", "volt", "a unit of voltage, not of information"),
    ("ватт", "это единица мощности, а не информации", "watt", "a unit of power, not of information"),
]

rare = [
    P("i12r1", "Назовите текстовый смайлик или каомодзи", "Набранный символами, как :) или ^_^",
      "Name a text emoticon or kaomoji", "Typed with symbols, like :) or ^_^",
      ["смайлик", "смайл", "каомодзи", "эмотикон"], ["emoticon", "kaomoji", "smiley", "the", "a"], R1, ROWS1,
      "Засчитывать текстовые смайлики и каомодзи: западные (:), :(, ;), XD), японские (^_^, orz, UwU) и составные (шраг, ленни, переворот стола). Игра сравнивает ответы без знаков препинания, поэтому символьный смайлик засчитывать и тогда, когда игрок назвал его словами (улыбка, подмигивание, шраг) или набрал только буквенную часть (XD, UwU, orz, ツ). Эмодзи-картинки, стикеры, гифки и мемы не засчитывать. Один и тот же смайлик с носом и без (:-) и :)) считается одним ответом.",
      "Count text emoticons and kaomoji: Western (:), :(, ;), XD), Japanese (^_^, orz, UwU) and composite ones (shrug, lenny, table flip). The game compares answers with punctuation removed, so a symbol emoticon also counts when the player names it in words (smile, wink, shrug) or types only its letter part (XD, UwU, orz, ツ). Emoji pictures, stickers, gifs and memes do not count. The same emoticon with and without a nose (:-) and :)) is one answer.",
      ("orz", "эта комбинация из трёх букв изображает человека, который стоит на коленях и кланяется: o это голова, r руки и туловище, z ноги, если смотреть на запись набок",
       "this three-letter combination depicts a person kneeling or bowing: o is the head, r the arms and torso, z the legs, when you look at it sideways")),
    P("i12r2", "Назовите видеоигру о хакерах, программировании или ИИ", "Где это главная тема, как Watch Dogs",
      "Name a video game about hacking, programming or AI", "Where it is a main theme, like Watch Dogs",
      ["игра", "видеоигра", "компьютерная игра"], ["game", "video game", "the", "a"], R2, ROWS2,
      "Засчитывать видеоигры, где взлом, программирование или искусственный интеллект составляют главную тему или основу игрового процесса: хакерские симуляторы (Hacknet, Uplink), программируемые головоломки (TIS-100, Human Resource Machine), игры про ИИ и роботов (Detroit: Become Human, The Talos Principle, SOMA). Части одной серии (Watch Dogs, Watch Dogs 2) считаются одним ответом. Игры, где взлом лишь эпизод (GTA), учебные платформы (HackTheBox), фильмы и книги не засчитывать.",
      "Count video games where hacking, programming or artificial intelligence is the main theme or the core of the gameplay: hacking simulators (Hacknet, Uplink), programmable puzzles (TIS-100, Human Resource Machine), games about AI and robots (Detroit: Become Human, The Talos Principle, SOMA). Entries of one series (Watch Dogs, Watch Dogs 2) are one answer. Games where hacking is only an episode (GTA), training platforms (HackTheBox), films and books do not count.",
      ("TIS-100", "в этой головоломке 2015 года от Zachtronics игрок пишет код на выдуманном ассемблере, чтобы чинить повреждённый компьютер из 1970-х",
       "in this 2015 puzzle by Zachtronics the player writes code in a made-up assembly language to repair a corrupted 1970s-style computer")),
    P("i12r3", "Назовите шахматный движок или шахматный компьютер", "Программа или машина, которая играет в шахматы, как Stockfish",
      "Name a chess engine or chess computer", "A program or machine that plays chess, like Stockfish",
      ["движок", "шахматный движок", "шахматная программа", "компьютер"], ["engine", "chess engine", "program", "the", "a"], R3, ROWS3,
      "Засчитывать шахматные программы и машины любой эпохи: современные движки (Stockfish, Leela Chess Zero), нейросетевые (AlphaZero, MuZero), исторические (Deep Blue, Kaissa, Belle) и карманные шахматные компьютеры (Fidelity Chess Challenger, Mephisto). Версии одного движка (Stockfish 16 и 17) считаются одним ответом, а Fritz и Deep Fritz тоже один. Сайты (chess.com, Lichess), шахматисты, базы партий (ChessBase) и универсальные чат-боты не засчитывать.",
      "Count chess programs and machines of any era: modern engines (Stockfish, Leela Chess Zero), neural ones (AlphaZero, MuZero), historical ones (Deep Blue, Kaissa, Belle) and handheld chess computers (Fidelity Chess Challenger, Mephisto). Versions of one engine (Stockfish 16 and 17) are one answer, and Fritz and Deep Fritz are one too. Websites (chess.com, Lichess), players, game databases (ChessBase) and general chatbots do not count.",
      ("Kaissa", "советская программа Kaissa выиграла первый чемпионат мира среди компьютеров в Стокгольме в 1974 году, выиграв все четыре партии",
       "the Soviet program Kaissa won the first world computer chess championship in Stockholm in 1974, winning all four games")),
    P("i12r4", "Назовите инструмент для визуализации данных или BI", "Программа или библиотека, как Tableau",
      "Name a data visualization or BI tool", "Software or library, like Tableau",
      ["инструмент", "библиотека", "bi", "би ай", "программа"], ["tool", "library", "software", "bi", "the", "a"], R4, ROWS4,
      "Засчитывать программы, сервисы и библиотеки, главная задача которых построение графиков, дашбордов и отчётов: BI-системы (Tableau, Power BI, Qlik, Metabase), панели мониторинга (Grafana, Kibana) и библиотеки графиков (Matplotlib, D3.js, Plotly, ggplot2). Версии и редакции одного продукта (Tableau Public и Desktop; Looker и Looker Studio) считаются одним ответом. Табличные процессоры (Excel), библиотеки обработки данных (pandas), блокнотные среды (Jupyter), графические редакторы и языки не засчитывать.",
      "Count software, services and libraries whose main job is charts, dashboards and reports: BI systems (Tableau, Power BI, Qlik, Metabase), monitoring panels (Grafana, Kibana) and chart libraries (Matplotlib, D3.js, Plotly, ggplot2). Versions and editions of one product (Tableau Public and Desktop; Looker and Looker Studio) are one answer. Spreadsheets (Excel), data-processing libraries (pandas), notebook environments (Jupyter), design editors and languages do not count.",
      ("Apache Superset", "его начали как хакатонный проект Максима Бошемена в Airbnb; тот же автор создал Apache Airflow",
       "it started as a hackathon project by Maxime Beauchemin at Airbnb; the same author created Apache Airflow")),
    P("i12r5", "Назовите командную оболочку или терминал", "Как bash или Windows Terminal",
      "Name a command-line shell or terminal app", "Like bash or Windows Terminal",
      ["оболочка", "терминал", "шелл", "командная"], ["shell", "terminal", "command line", "the", "a"], R5, ROWS5,
      "Засчитывать командные оболочки (bash, zsh, fish, PowerShell, cmd), эмуляторы терминала (iTerm2, Alacritty, Windows Terminal, PuTTY) и мультиплексоры (tmux, GNU Screen). Версии одной оболочки (bash 5) считаются одним ответом; Git Bash засчитывается вместе с bash. Операционные системы, редакторы, протоколы (SSH), языки и инструменты вроде Docker и Git не засчитывать; общие слова «консоль» и «терминал» тоже.",
      "Count command-line shells (bash, zsh, fish, PowerShell, cmd), terminal emulators (iTerm2, Alacritty, Windows Terminal, PuTTY) and multiplexers (tmux, GNU Screen). Versions of one shell (bash 5) are one answer; Git Bash counts together with bash. Operating systems, editors, protocols (SSH), languages and tools like Docker and Git do not count, nor do the bare words console and terminal.",
      ("Thompson shell", "её написал Кен Томпсон для первой версии Unix в 1971 году; даже команда goto в ней была внешней программой, а подстановка масок файлов тоже делалась отдельной командой glob",
       "Ken Thompson wrote it for the first version of Unix in 1971; even its goto was an external program, and file-name globbing was done by a separate glob command")),
    P("i12r6", "Назовите компанию, которую купили Google, Apple, Microsoft, Amazon или Meta", "Завершённая сделка, как YouTube",
      "Name a company bought by Google, Apple, Microsoft, Amazon or Meta", "A completed acquisition, like YouTube",
      ["компания", "стартап", "купленная"], ["company", "startup", "acquired", "the", "a"], R6, ROWS6,
      "Засчитывать компании и продукты, которые были куплены одной из пяти названных компаний (Google/Alphabet, Apple, Microsoft, Amazon, Meta/Facebook) и сделка завершилась. Подойдёт название самой компании или её главного продукта (Mojang или Minecraft, Beats). Сорванные сделки (Arm, Figma), покупки другими компаниями (Slack, Twitter) и собственные продукты пяти компаний (Gmail, iPhone) не засчитывать.",
      "Count companies and products that were bought by one of the five named companies (Google/Alphabet, Apple, Microsoft, Amazon, Meta/Facebook) in a completed deal. The name of the company itself or of its main product works (Mojang or Minecraft, Beats). Collapsed deals (Arm, Figma), purchases by other companies (Slack, Twitter) and the five companies' own products (Gmail, iPhone) do not count.",
      ("Anobit", "израильская компания, делавшая контроллеры флеш-памяти; Apple купила её в 2012 году, а цену не раскрыли: по сообщению Bloomberg, около 390 миллионов долларов",
       "an Israeli maker of flash memory controllers; Apple bought it in 2012 and never disclosed the price: Bloomberg reported about $390 million")),
    P("i12r7", "Назовите единицу измерения информации", "Как байт или гигабайт",
      "Name a unit of digital information", "Like byte or gigabyte",
      ["единица", "единица измерения", "единица информации"], ["unit", "unit of information", "the", "a"], R7, ROWS7,
      "Засчитывать единицы количества информации: бит, байт и его приставки (килобайт, мегабайт, ..., кветтабайт), двоичные приставки (кибибайт, мебибайт), единицы в битах (мегабит), а также нибл, слово, нат, шеннон, хартли, трит и кубит. Каждая единица считается отдельным ответом (килобайт и кибибайт разные); сокращения (ГБ, GB) засчитываются вместе с полным названием. Единицы скорости (бод, бит/с), частоты (герц), пиксели и общие слова не засчитывать.",
      "Count units of the amount of information: bit, byte and its prefixes (kilobyte, megabyte, ..., quettabyte), binary prefixes (kibibyte, mebibyte), units in bits (megabit), as well as nibble, word, nat, shannon, hartley, trit and qubit. Each unit is a separate answer (kilobyte and kibibyte differ); abbreviations (GB) count together with the full name. Speed units (baud, bit/s), frequency (hertz), pixels and general words do not count.",
      ("Хартли", "это единица информации по десятичному логарифму, названная в честь Ральфа Хартли; её же называют бан или дит; один хартли равен примерно 3,322 бита",
       "it is an information unit based on the base-10 logarithm, named after Ralph Hartley; it is also called a ban or a dit; one hartley is about 3.322 bits")),
]

write_day(12, rare, OUT, EN_OUT, "gen_it_day12.py")
