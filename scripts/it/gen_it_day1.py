"""Generate content/it/days/day1.json and content/it/en/day1_en.txt (IT Edition day 1, 2027-01-01).

Usage (from the project folder):
    python scripts/it/gen_it_day1.py content/it/days/day1.json content/it/en/day1_en.txt
    python scripts/add_en.py content/it/days/day1.json content/it/en/day1_en.txt
    python scripts/it/verify_it_day.py content/it/days/day1.json

Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Prompts: content/it/candidates_days0-6.json (i1r1..i1r7; i1r8x is a spare, skipped).
Answer line: Ru | ru aliases | share | En | en aliases. Shares are eyeball estimates (unverified).
"""
import sys

from it_lib_d01 import P, write

OUT, EN_OUT = sys.argv[1], sys.argv[2]
RU_HINT = " Названия по-русски и по-английски засчитываются одинаково."
EN_HINT = " Russian and English names count the same."

# ---------------- i1r1 social network ----------------
# Golden: en.wikipedia.org/wiki/SixDegrees.com (read 2026-12-30): "started in 1997"; "YouthStream Media Networks
# acquired it in December 1999 for $125 million"; "shut down one year later on December 30, 2000".
R1 = """
Facebook | фейсбук, фб, фэйсбук | 0.2 | Facebook | fb
ВКонтакте | вк, vk, вконтакте, контакт, в контакте | 0.16 | VKontakte | vk, vkontakte, vk.com
Instagram | инстаграм, инста, инстаграмм | 0.1 | Instagram | insta, ig
Twitter | твиттер, x, икс, твитер | 0.08 | Twitter | x, x.com
TikTok | тикток, тик ток | 0.06 | TikTok | tik tok
LinkedIn | линкедин, линкдин | 0.06 | LinkedIn | linked in
Одноклассники | ок, odnoklassniki, ok.ru, одноклассники ру | 0.06 | Odnoklassniki | ok.ru, ok
Reddit | реддит | 0.03 | Reddit |
MySpace | майспейс, май спейс | 0.03 | MySpace | my space
YouTube | ютуб, ютьюб | 0.025 | YouTube | you tube
LiveJournal | живой журнал, жж, лайвджорнал | 0.02 | LiveJournal | lj
Snapchat | снэпчат, снапчат | 0.02 | Snapchat | snap
Pinterest | пинтерест | 0.02 | Pinterest |
Google+ | гугл плюс, гугл+, google plus | 0.015 | Google+ | google plus, g+
Tumblr | тумблр | 0.01 | Tumblr |
Threads | тредс | 0.01 | Threads |
Orkut | оркут | 0.01 | Orkut |
Мой Мир | мой мир, мой мир@mail.ru | 0.008 | Moi Mir | my world, moy mir
Mastodon | мастодон | 0.008 | Mastodon |
Bluesky | блюскай, блу скай | 0.008 | Bluesky | blue sky
WeChat | вичат, вичет | 0.008 | WeChat | we chat, weixin
Weibo | вейбо, сина вейбо | 0.006 | Weibo | sina weibo
Flickr | фликр | 0.006 | Flickr |
Vine | вайн | 0.006 | Vine |
Friendster | френдстер | 0.005 | Friendster |
Pikabu | пикабу | 0.005 | Pikabu |
BeReal | бирил, бириал | 0.004 | BeReal | be real
Clubhouse | клабхаус | 0.004 | Clubhouse |
Ask.fm | аск фм, аск | 0.004 | Ask.fm | askfm
Truth Social | трут сошиал | 0.003 | Truth Social |
Фотострана | fotostrana | 0.003 | Fotostrana |
Badoo | баду | 0.003 | Badoo |
Bebo | бебо | 0.003 | Bebo |
Likee | лайки видео | 0.002 | Likee |
Мой Круг | moy krug, мой круг | 0.002 | Moi Krug | moy krug
DeviantArt | девиантарт | 0.002 | DeviantArt | deviant art
Hi5 | хай5, хай файв | 0.002 | hi5 | hi five
Foursquare | форсквер | 0.002 | Foursquare |
Xing | ксинг | 0.001 | Xing |
Behance | бихэнс | 0.001 | Behance |
Last.fm | ластфм, ласт фм | 0.001 | Last.fm | lastfm
Douyin | доуинь, дуйинь | 0.001 | Douyin |
Лепрозорий | leprosorium, лепра | 0.001 | Leprosorium | lepra
Classmates | классмейтс, classmates.com | 0.0008 | Classmates.com | classmates
Friends Reunited | френдс реюнитед | 0.0008 | Friends Reunited |
Renren | жэньжэнь, ренрен | 0.0008 | Renren |
Nextdoor | некстдор | 0.0008 | Nextdoor |
Yik Yak | йик як | 0.0008 | Yik Yak | yikyak
Qzone | кьюзон | 0.0006 | Qzone |
Cyworld | сайворлд | 0.0006 | Cyworld |
Gab | гэб | 0.0006 | Gab |
Parler | парлер | 0.0006 | Parler |
Ello | элло | 0.0006 | Ello |
Mixi | микси | 0.0005 | Mixi |
Diaspora | диаспора | 0.0005 | Diaspora |
Kuaishou | куайшоу | 0.0005 | Kuaishou |
MeWe | ми ви | 0.0004 | MeWe |
Vero | веро | 0.0004 | Vero |
SixDegrees | six degrees, сикс дегриз, шесть рукопожатий, sixdegrees.com | 0.0015 | SixDegrees | six degrees, sixdegrees.com
"""
RJ1 = {
    "whatsapp": "это мессенджер, а не социальная сеть",
    "viber": "это мессенджер, а не социальная сеть",
    "telegram": "это мессенджер, а не социальная сеть",
    "skype": "это программа для звонков, а не социальная сеть",
    "gmail": "это почта, а не социальная сеть",
}
EJ1 = {
    "whatsapp": "it is a messenger, not a social network",
    "viber": "it is a messenger, not a social network",
    "telegram": "it is a messenger, not a social network",
    "skype": "it is a calling program, not a social network",
    "gmail": "it is an email service, not a social network",
}

# ---------------- i1r2 chart type ----------------
# Golden: en.wikipedia.org/wiki/Chernoff_face (read 2026-12-30): invented by Herman Chernoff in 1973; "The idea
# behind using faces is that humans readily recognize them and notice small changes."
R2 = """
Круговая диаграмма | pie chart, pie, пирог, пай, пирожок | 0.2 | Pie chart | pie, pie graph
Линейный график | line chart, line graph, линейная диаграмма, график функции | 0.15 | Line chart | line graph, line plot
Столбчатая диаграмма | bar chart, барчарт, столбиковая диаграмма, столбчатая, столбики | 0.14 | Bar chart | bar graph, column chart
Гистограмма | histogram | 0.07 | Histogram |
Диаграмма рассеяния | scatter plot, scatter, скаттерплот, точечная диаграмма, точечный график, разброс | 0.06 | Scatter plot | scatterplot, scatter chart
Ящик с усами | box plot, boxplot, боксплот, коробчатая диаграмма, диаграмма размаха | 0.05 | Box plot | boxplot, box and whisker, whisker plot
Тепловая карта | heatmap, heat map, хитмап | 0.04 | Heatmap | heat map
Диаграмма Ганта | gantt, gantt chart, гант, гантт | 0.025 | Gantt chart | gantt
Диаграмма с областями | area chart, график с областями | 0.02 | Area chart | area graph
Кольцевая диаграмма | donut chart, donut, пончик, бублик | 0.012 | Donut chart | doughnut chart
Пузырьковая диаграмма | bubble chart, bubble, пузырьковая | 0.015 | Bubble chart | bubble plot
Лепестковая диаграмма | radar chart, радар, паутина, паучья диаграмма, spider chart, паутинная диаграмма | 0.015 | Radar chart | spider chart, web chart
Древовидная карта | treemap, tree map | 0.01 | Treemap | tree map
Воронка | funnel chart, funnel, воронка продаж | 0.01 | Funnel chart | funnel
Диаграмма с накоплением | stacked bar, stacked chart, stacked bar chart, накопительная диаграмма | 0.01 | Stacked bar chart | stacked chart
Водопад | waterfall chart, waterfall, каскадная диаграмма | 0.008 | Waterfall chart | waterfall
Диаграмма Санкея | sankey, sankey diagram, санкей, санки | 0.008 | Sankey diagram | sankey
Скрипичная диаграмма | violin plot, violin, виолин | 0.008 | Violin plot | violin
Японские свечи | candlestick, candlestick chart, свечной график, свечи | 0.008 | Candlestick chart | candlestick, candles
Диаграмма Парето | pareto chart, парето, pareto | 0.006 | Pareto chart | pareto
Облако слов | word cloud, wordcloud, облако тегов, tag cloud | 0.006 | Word cloud | wordcloud
Сетевой график | network graph, граф, network diagram | 0.004 | Network graph | node link diagram
Спидометр | gauge, gauge chart, индикатор, шкала | 0.004 | Gauge chart | gauge, speedometer
Солнечные лучи | sunburst, sunburst chart, солнечная диаграмма | 0.004 | Sunburst chart | sunburst
Хордовая диаграмма | chord diagram, chord | 0.002 | Chord diagram |
Точечная диаграмма Кливленда | dot plot, dot chart, кливленд | 0.003 | Dot plot | cleveland dot plot
Картограмма | choropleth, choropleth map, хороплет | 0.003 | Choropleth map | choropleth
Пиктограмма | pictogram, pictograph | 0.002 | Pictogram | pictograph
Ствол и листья | stem and leaf, stem-and-leaf plot, ствол листья, стебель лист | 0.002 | Stem-and-leaf plot | stem and leaf, stemplot
Роза Найтингейл | nightingale rose, polar area, полярная диаграмма, роза ветров, coxcomb | 0.001 | Nightingale rose | polar area diagram, coxcomb
Параллельные координаты | parallel coordinates | 0.001 | Parallel coordinates |
Контрольная карта | control chart, карта шухарта, карта шьюхарта | 0.0008 | Control chart | shewhart chart
Леденцовая диаграмма | lollipop chart, lollipop | 0.0008 | Lollipop chart | lollipop
Вафельная диаграмма | waffle chart, waffle | 0.0008 | Waffle chart | waffle
Хексбин | hexbin, hexbin plot, шестиугольная диаграмма | 0.0008 | Hexbin plot | hexbin
Контурный график | contour plot, contour, изолинии | 0.0008 | Contour plot | contour
Буллет-график | bullet chart, bullet graph | 0.0008 | Bullet chart | bullet graph
Слоуп-чарт | slope chart, slopegraph | 0.0008 | Slope chart | slopegraph
Ridgeline | ridgeline plot, joyplot, джойплот, хребтовая диаграмма | 0.0008 | Ridgeline plot | joyplot
Диаграмма Мариммеко | marimekko, mekko chart, мекко | 0.0005 | Marimekko chart | mekko chart
Потоковый график | streamgraph, stream graph | 0.0006 | Streamgraph | stream graph
Point and figure | крестики-нолики график, p&f | 0.0004 | Point and figure chart | p&f
Renko | ренко | 0.0003 | Renko chart | renko
Kagi | каги | 0.0003 | Kagi chart | kagi
Лица Чернова | chernoff faces, chernoff face | 0.0008 | Chernoff faces | chernoff face
"""
RJ2 = {
    "диаграмма венна": "это схема отношений множеств, а не способ нарисовать данные",
    "блок-схема": "это схема алгоритма, а не способ нарисовать данные",
    "диаграмма": "нужен конкретный тип",
    "график": "нужен конкретный тип",
    "excel": "это программа, а не тип диаграммы",
}
EJ2 = {
    "venn diagram": "it shows relations between sets, it does not draw data",
    "flowchart": "it shows an algorithm, it does not draw data",
    "chart": "name a specific type",
    "graph": "name a specific type",
    "excel": "it is a program, not a type of chart",
}

# ---------------- i1r3 git command ----------------
# Golden: git-scm.com/docs/git-instaweb (read 2026-12-30): "A simple script to set up `gitweb` and a web server
# for browsing the local repository."
R3 = """
git commit | commit, коммит, git commit -m | 0.18 | git commit | commit
git push | push, пуш, push origin | 0.16 | git push | push
git clone | clone, клон, клонировать | 0.12 | git clone | clone
git pull | pull, пулл, пул | 0.1 | git pull | pull
git add | add, add . | 0.1 | git add | add
git status | status, статус | 0.08 | git status | status
git checkout | checkout, чекаут | 0.06 | git checkout | checkout
git merge | merge, мердж, мёрдж | 0.05 | git merge | merge
git branch | branch, бранч | 0.04 | git branch | branch
git init | init, инит | 0.04 | git init | init
git log | log, лог | 0.03 | git log | log
git diff | diff, дифф | 0.03 | git diff | diff
git rebase | rebase, ребейз, ребэйз | 0.03 | git rebase | rebase
git reset | reset, ресет | 0.03 | git reset | reset
git stash | stash, стэш, стеш, stash pop | 0.02 | git stash | stash
git fetch | fetch, фетч | 0.02 | git fetch | fetch
git cherry-pick | cherry-pick, cherry pick, черри пик, черрипик | 0.015 | git cherry-pick | cherry pick, cherrypick
git revert | revert, реверт | 0.01 | git revert | revert
git tag | tag, тэг, тег | 0.008 | git tag | tag
git remote | remote, ремоут | 0.008 | git remote | remote
git blame | blame, бэйм, блейм | 0.006 | git blame | blame
git bisect | bisect, бисект | 0.006 | git bisect | bisect
git switch | switch, свитч | 0.006 | git switch | switch
git restore | restore, рестор | 0.004 | git restore | restore
git show | show, шоу | 0.004 | git show | show
git config | config, конфиг | 0.004 | git config | config
git reflog | reflog, рефлог | 0.004 | git reflog | reflog
git rm | rm | 0.003 | git rm | rm
git submodule | submodule, сабмодуль | 0.003 | git submodule | submodule
git help | help, хелп | 0.003 | git help | help
git clean | clean, клин | 0.002 | git clean | clean
git worktree | worktree, ворктри | 0.002 | git worktree | worktree
git mv | mv | 0.001 | git mv | mv
git gc | gc, сборка мусора | 0.001 | git gc | gc, garbage collection
git apply | apply | 0.001 | git apply | apply
git fsck | fsck, фсек | 0.0008 | git fsck | fsck
git grep | grep | 0.0008 | git grep | grep
git filter-branch | filter-branch, filter branch | 0.0006 | git filter-branch | filter branch
git format-patch | format-patch, format patch | 0.0006 | git format-patch | format patch
git archive | archive | 0.0006 | git archive | archive
git shortlog | shortlog | 0.0006 | git shortlog | shortlog
git describe | describe | 0.0005 | git describe | describe
git bundle | bundle | 0.0003 | git bundle | bundle
git notes | notes | 0.0003 | git notes | notes
git whatchanged | whatchanged | 0.0003 | git whatchanged | whatchanged
git range-diff | range-diff, range diff | 0.0002 | git range-diff | range diff
git request-pull | request-pull, request pull | 0.0002 | git request-pull | request pull
git instaweb | instaweb | 0.0005 | git instaweb | instaweb
"""
RJ3 = {
    "git flow": "это набор соглашений о ветках, а не команда git",
    "pull request": "это функция GitHub, а не команда git",
    "merge request": "это функция GitLab, а не команда git",
    "gitignore": "это файл, а не команда",
    "github": "это сервис, а не команда git",
}
EJ3 = {
    "git flow": "it is a branching convention, not a git command",
    "pull request": "it is a GitHub feature, not a git command",
    "merge request": "it is a GitLab feature, not a git command",
    "gitignore": "it is a file, not a command",
    "github": "it is a service, not a git command",
}

# ---------------- i1r4 game won by a computer ----------------
# Golden: en.wikipedia.org/wiki/Arimaa (read 2026-12-30): "invented between 1997 and 2002 by Omar Syed";
# "difficult for computers while still being easy to learn and fun to play for humans"; "the 2015 challenge was
# won decisively by the computer (Sharp by David Wu)".
# Other wins (chess 1997, Go 2016, Jeopardy! 2011, checkers, poker, Dota 2, StarCraft II, Othello, shogi, backgammon,
# Gran Turismo) are from memory, not re-read for this file: unverified.
R4 = """
Шахматы | chess, deep blue, дип блю | 0.26 | Chess | deep blue
Го | go, weiqi, alphago, алфаго, альфа го, игра го | 0.22 | Go | alphago, weiqi, baduk
Jeopardy! | jeopardy, своя игра, джеопарди, свояк, watson, ватсон | 0.04 | Jeopardy! | jeopardy, watson
Dota 2 | дота, дота 2, dota, openai five | 0.04 | Dota 2 | dota, openai five
Покер | poker, холдем, техасский холдем, texas holdem, libratus, pluribus | 0.04 | Poker | texas hold'em, texas holdem, libratus, pluribus
StarCraft II | старкрафт, старкрафт 2, starcraft, starcraft 2, alphastar | 0.03 | StarCraft II | starcraft, starcraft 2, alphastar
Шашки | checkers, draughts, chinook, чинук | 0.03 | Checkers | draughts, chinook
Сёги | shogi, японские шахматы, сеги | 0.008 | Shogi | japanese chess
Нарды | backgammon, бэкгаммон | 0.006 | Backgammon |
Реверси | othello, отелло | 0.006 | Othello | reversi
Четыре в ряд | connect four, connect 4, 4 в ряд | 0.003 | Connect Four | connect 4
Gran Turismo | гран туризмо, gt sophy | 0.0015 | Gran Turismo | gt sophy
Arimaa | аримаа | 0.0008 | Arimaa |
"""
RJ4 = {
    "тест тьюринга": "это проверка, а не игра",
    "turing test": "это проверка, а не игра",
    "chatgpt": "это программа, а не игра",
}
EJ4 = {
    "turing test": "it is a test, not a game",
    "chatgpt": "it is a program, not a game",
}

# ---------------- i1r5 malware ----------------
# Golden: en.wikipedia.org/wiki/Elk_Cloner (read 2026-12-30): written by Rich Skrenta, a "15-year-old high school
# student", around 1982, for the Apple II (Apple DOS 3.3, floppy disks); it displayed a poem titled "THE PROGRAM
# WITH A PERSONALITY" every 50th run of an infected program.
R5 = """
ILOVEYOU | iloveyou, i love you, лавбаг, love bug, lovebug, я тебя люблю | 0.18 | ILOVEYOU | i love you, love bug, lovebug
WannaCry | wannacry, ванакрай, ванна край, вонакрай, wanna cry, wcry | 0.12 | WannaCry | wanna cry, wannacrypt, wcry
Stuxnet | стакснет, стукснет, стуксент | 0.08 | Stuxnet | stuxnet
NotPetya | notpetya, не петя, петя, petya, nopetya | 0.05 | NotPetya | petya, not petya
Melissa | мелисса | 0.035 | Melissa |
Mydoom | майдум, мидум, mydoom | 0.03 | Mydoom | my doom
Червь Морриса | morris worm, червь морриса, моррис | 0.03 | Morris worm | morris
Conficker | конфикер, конфикер | 0.03 | Conficker | downadup
Sasser | сассер | 0.02 | Sasser |
CryptoLocker | криптолокер, криптолокер | 0.02 | CryptoLocker | crypto locker
Mirai | мирай | 0.02 | Mirai |
Zeus | зевс, zbot | 0.02 | Zeus | zbot
Emotet | эмотет | 0.02 | Emotet |
Pegasus | пегас, пегасус | 0.02 | Pegasus | nso pegasus
CIH | чернобыль, chernobyl, cih, чернобыльский вирус | 0.02 | CIH | chernobyl
Creeper | криппер, крипер | 0.015 | Creeper |
Code Red | код ред, красный код | 0.015 | Code Red | codered
Blaster | блэстер, бластер, msblast, lovesan | 0.015 | Blaster | msblast, lovesan
SQL Slammer | slammer, слэммер, слеммер, sql слэммер | 0.012 | SQL Slammer | slammer
Brain | брейн, брэйн | 0.008 | Brain | brain virus
Nimda | нимда | 0.008 | Nimda |
LockBit | локбит, локбит | 0.008 | LockBit | lock bit
Flame | флейм, фламе, flamer | 0.006 | Flame | flamer
Locky | локи | 0.006 | Locky |
Michelangelo | микеланджело | 0.005 | Michelangelo |
Anna Kournikova | анна курникова, курникова | 0.005 | Anna Kournikova | kournikova
REvil | ревил, sodinokibi, содинокиби | 0.005 | REvil | sodinokibi
Bad Rabbit | бэд рэббит, плохой кролик, bad rabbit | 0.004 | Bad Rabbit |
Duqu | дуку | 0.004 | Duqu |
Sobig | собиг | 0.004 | Sobig |
Back Orifice | бэк орифис, back orifice | 0.004 | Back Orifice | bo
Storm Worm | шторм, storm, червь шторм | 0.004 | Storm Worm | storm
Shamoon | шамун | 0.004 | Shamoon |
Ryuk | рюк | 0.004 | Ryuk |
TrickBot | трикбот | 0.004 | TrickBot | trick bot
DarkSide | дарксайд | 0.004 | DarkSide | dark side
SubSeven | сабсэвен, sub7, sub 7 | 0.003 | SubSeven | sub7, sub seven
Klez | клез | 0.003 | Klez |
Bagle | бэйгл | 0.003 | Bagle | beagle
Netsky | нетскай | 0.003 | Netsky |
Koobface | кубфейс | 0.003 | Koobface |
BlackEnergy | блэкэнерджи | 0.003 | BlackEnergy | black energy
GandCrab | гэндкраб | 0.003 | GandCrab | gand crab
Conti | конти | 0.003 | Conti |
Dridex | дридекс | 0.003 | Dridex |
Jerusalem | иерусалим | 0.003 | Jerusalem |
NetBus | нетбас | 0.002 | NetBus | net bus
Regin | регин | 0.002 | Regin |
Industroyer | индустроер | 0.002 | Industroyer | crashoverride
Cabir | кабир | 0.002 | Cabir |
Cerber | цербер | 0.002 | Cerber |
Maze | мейз | 0.002 | Maze |
Qakbot | куакбот, qbot | 0.002 | Qakbot | qbot
Stoned | стоунд | 0.002 | Stoned |
Gh0st RAT | ghost rat, гост рат, gh0st | 0.0015 | Gh0st RAT | ghost rat
Poison Ivy | ядовитый плющ | 0.0015 | Poison Ivy |
Carbanak | карбанак | 0.001 | Carbanak |
Clop | клоп | 0.001 | Clop | cl0p
Black Basta | блэк баста | 0.001 | Black Basta |
BlackCat | блэккэт, alphv | 0.001 | BlackCat | alphv
ZeroAccess | зероаксесс | 0.001 | ZeroAccess |
Sality | салити | 0.001 | Sality |
FinFisher | финфишер, finspy | 0.001 | FinFisher | finspy
Cascade | каскад | 0.001 | Cascade |
Happy99 | хэппи99 | 0.001 | Happy99 |
SpyEye | спайай | 0.001 | SpyEye | spy eye
Triton | тритон, trisis | 0.0008 | Triton | trisis
Agent.BTZ | agent btz | 0.0008 | Agent.BTZ | agent btz
Necurs | некурс | 0.0008 | Necurs |
Triada | триада | 0.0005 | Triada |
Raspberry Robin | распберри робин | 0.0004 | Raspberry Robin |
Elk Cloner | элк клонер, elk cloner | 0.001 | Elk Cloner | elk cloner
"""
RJ5 = {
    "троян": "это тип вредоносной программы, а не конкретная",
    "вирус": "это тип вредоносной программы, а не конкретная",
    "червь": "это тип вредоносной программы, а не конкретная",
    "антивирус": "это защита, а не вредоносная программа",
    "heartbleed": "это уязвимость, а не программа-вредитель",
    "metasploit": "это инструмент для проверки защиты, а не вредоносная программа",
}
EJ5 = {
    "trojan": "it is a type of malware, not a specific one",
    "virus": "it is a type of malware, not a specific one",
    "worm": "it is a type of malware, not a specific one",
    "antivirus": "it is protection, not malware",
    "heartbleed": "it is a vulnerability, not a malicious program",
    "metasploit": "it is a security testing tool, not malware",
}

# ---------------- i1r6 job title in IT ----------------
# Golden: en.wikipedia.org/wiki/Technology_evangelist (read 2026-12-30): "The term software evangelist was coined by
# Mike Murray of Apple Computer's Macintosh computer division in the early 1980s"; evangelists tried to persuade
# third-party developers to build software for the Macintosh.
R6 = """
Разработчик | программист, developer, software engineer, software developer, разработчик по, программер, инженер программист, dev, swe | 0.2 | Software engineer | developer, software developer, programmer, swe, dev
Системный администратор | сисадмин, sysadmin, system administrator, администратор, сис админ, it администратор | 0.06 | System administrator | sysadmin, sys admin, it administrator
Тестировщик | qa, qa engineer, тестер, инженер по тестированию, qa инженер, tester | 0.06 | QA engineer | qa, tester, quality assurance, test engineer
Data Scientist | дата сайентист, датасайентист, специалист по данным, data science, учёный по данным | 0.07 | Data scientist | data science
Аналитик данных | data analyst, дата аналитик, аналитик | 0.06 | Data analyst | analyst
Frontend-разработчик | frontend, фронтенд, фронтендер, фронт, frontend developer, фронтенд разработчик | 0.06 | Frontend developer | frontend, front end, front-end developer
Backend-разработчик | backend, бэкенд, бэкендер, бэк, backend developer, бэкенд разработчик | 0.06 | Backend developer | backend, back end, back-end developer
DevOps-инженер | devops, девопс, девопс инженер, devops engineer | 0.05 | DevOps engineer | devops
Product manager | продакт менеджер, менеджер продукта, продакт, pm, продуктовый менеджер, product manager | 0.05 | Product manager | pm, product owner pm
Fullstack-разработчик | fullstack, фулстек, фуллстек, full stack, фулстек разработчик, fullstack developer | 0.05 | Full-stack developer | fullstack, full stack
Data engineer | дата инженер, инженер данных, дата-инженер, de | 0.05 | Data engineer | de
Project manager | проджект менеджер, менеджер проекта, проджект, руководитель проекта, пм | 0.04 | Project manager | project lead
Machine learning engineer | ml engineer, ml инженер, инженер машинного обучения, ml, мл инженер | 0.04 | Machine learning engineer | ml engineer, ml
UX/UI дизайнер | ui дизайнер, ux дизайнер, дизайнер интерфейсов, ux, ui, ui/ux дизайнер, продуктовый дизайнер | 0.04 | UX/UI designer | ui designer, ux designer, ui ux designer, product designer
Team lead | тимлид, тим лид, руководитель команды, team leader | 0.03 | Team lead | team leader, teamlead
Бизнес-аналитик | business analyst, ba, бизнес аналитик | 0.03 | Business analyst | ba
CTO | технический директор, cto, директор по технологиям, ст о | 0.02 | CTO | chief technology officer, technical director
Scrum master | скрам мастер, скрам-мастер, скрам | 0.02 | Scrum master | scrum
Архитектор | architect, software architect, архитектор по | 0.02 | Software architect | architect
Security engineer | инженер по безопасности, специалист по иб, безопасник, иб, security, инженер иб | 0.02 | Security engineer | security, infosec engineer
Мобильный разработчик | mobile developer, android разработчик, ios разработчик, андроид разработчик | 0.02 | Mobile developer | android developer, ios developer
Системный аналитик | system analyst, системный analytics, сис аналитик | 0.02 | Systems analyst | system analyst
DBA | администратор баз данных, администратор бд, dba, database administrator, дба | 0.02 | Database administrator | dba
Product owner | продакт оунер, владелец продукта, po | 0.015 | Product owner | po
Tech lead | техлид, тех лид, технический лидер | 0.015 | Tech lead | technical lead, techlead
Engineering manager | em, инженерный менеджер, руководитель разработки, em | 0.01 | Engineering manager | em
Network engineer | сетевой инженер, сетевик, инженер сетей | 0.01 | Network engineer | network admin
Support engineer | инженер поддержки, техподдержка, специалист поддержки, support | 0.01 | Support engineer | support specialist, tech support, helpdesk
Cloud engineer | облачный инженер, cloud, инженер облачных систем | 0.01 | Cloud engineer | cloud architect
SRE | site reliability engineer, сре, инженер надёжности, инженер надежности | 0.01 | Site reliability engineer | sre
Game developer | разработчик игр, гейм девелопер, геймдев | 0.01 | Game developer | game dev, gamedev
Пентестер | pentester, penetration tester, специалист по пентесту, этичный хакер | 0.01 | Penetration tester | pentester, pen tester
AI engineer | ai инженер, инженер ии, ии инженер | 0.01 | AI engineer |
Prompt engineer | промпт инженер, промпт-инженер, инженер промптов | 0.008 | Prompt engineer |
Technical writer | технический писатель, техписатель, техрайтер | 0.008 | Technical writer | tech writer
Embedded engineer | embedded разработчик, разработчик встраиваемых систем, встройщик | 0.008 | Embedded engineer | embedded developer
Solution architect | solutions architect, солюшн архитектор | 0.008 | Solutions architect | solution architect
CIO | директор по информационным технологиям, cio | 0.006 | CIO | chief information officer
1С-программист | программист 1с, 1с разработчик, 1с | 0.005 | 1C developer | 1c programmer
Web developer | веб разработчик, веб-разработчик, веб девелопер | 0.02 | Web developer | web dev
Research scientist | исследователь, ресерчер, научный сотрудник, research scientist | 0.005 | Research scientist | researcher
Автоматизатор тестирования | automation qa, sdet, qa automation | 0.005 | Automation QA | qa automation, test automation engineer
Systems engineer | системный инженер | 0.005 | Systems engineer |
Agile coach | аджайл коуч, agile coach | 0.004 | Agile coach |
Delivery manager | деливери менеджер, delivery manager | 0.004 | Delivery manager |
Platform engineer | платформенный инженер | 0.004 | Platform engineer |
MLOps engineer | mlops, млопс | 0.004 | MLOps engineer | mlops
BI-разработчик | bi developer, bi разработчик, bi analyst, bi аналитик | 0.004 | BI developer | bi analyst
Staff engineer | стафф инженер | 0.003 | Staff engineer |
Principal engineer | принципал инженер, главный инженер | 0.003 | Principal engineer |
SOC analyst | аналитик soc, soc аналитик, аналитик сока | 0.003 | SOC analyst |
ETL-разработчик | etl developer, etl разработчик | 0.003 | ETL developer |
Release manager | релиз менеджер, менеджер релизов | 0.003 | Release manager |
SAP консультант | sap consultant, sap | 0.003 | SAP consultant | sap
Technical program manager | tpm, технический менеджер программ | 0.002 | Technical program manager | tpm
Computer vision engineer | cv инженер, инженер по компьютерному зрению | 0.002 | Computer vision engineer | cv engineer
NLP engineer | nlp инженер, инженер nlp | 0.002 | NLP engineer |
Blockchain developer | блокчейн разработчик, блокчейн-разработчик | 0.002 | Blockchain developer |
Analytics engineer | аналитик-инженер, analytics engineer | 0.002 | Analytics engineer |
Firmware engineer | прошивочник, инженер по прошивкам | 0.002 | Firmware engineer |
Technical evangelist | евангелист, technical evangelist, tech evangelist, software evangelist, developer evangelist, технологический евангелист | 0.0015 | Technical evangelist | evangelist, tech evangelist, developer evangelist, software evangelist
Developer advocate | девелопер адвокат, devrel, developer relations, dev advocate | 0.002 | Developer advocate | devrel, dev advocate
Chief data officer | cdo, директор по данным | 0.0015 | Chief data officer | cdo
Reverse engineer | реверс инженер, реверсер, реверс-инженер | 0.001 | Reverse engineer | reverser
Quant developer | квант разработчик, quant | 0.001 | Quant developer | quant
Sales engineer | пресейл, пресейл инженер, presales | 0.001 | Sales engineer | presales
Malware analyst | аналитик вредоносного ПО, вирусный аналитик, вирусный аналитик | 0.001 | Malware analyst |
Data modeler | дата моделлер, моделлер данных | 0.0008 | Data modeler |
Cryptographer | криптограф, криптограф | 0.0008 | Cryptographer |
Distinguished engineer | выдающийся инженер | 0.0008 | Distinguished engineer |
Chief AI officer | caio, директор по ии | 0.0005 | Chief AI officer | caio
Release train engineer | rte, инженер релизного поезда | 0.0005 | Release train engineer | rte
Compiler engineer | инженер по компиляторам | 0.0005 | Compiler engineer |
Kernel developer | разработчик ядра, kernel engineer | 0.0005 | Kernel developer |
FinOps специалист | finops, финопс | 0.0005 | FinOps specialist | finops
"""
RJ6 = {
    "хакер": "это не должность из вакансий",
    "кодер": "это не должность из вакансий",
    "айтишник": "это общее название, нужна конкретная должность",
    "it специалист": "это общее название, нужна конкретная должность",
    "ceo": "это должность не только в IT",
}
EJ6 = {
    "hacker": "it is not a title from job ads",
    "coder": "it is not a title from job ads",
    "it specialist": "that is a general name, name a specific title",
    "it guy": "that is a general name, name a specific title",
    "ceo": "it is a title outside IT as well",
}

# ---------------- i1r7 database management system ----------------
# Golden: en.wikipedia.org/wiki/Ingres_(database) (read 2026-12-30): "Ingres began as a research project at the
# University of California, Berkeley" (early 1970s to 1985), started by Michael Stonebraker and Eugene Wong after
# IBM's System R papers; Postgres ("Post Ingres") began in the mid-1980s as its successor and later became PostgreSQL.
R7 = """
PostgreSQL | постгрес, постгрескуэл, постгресql, postgres, пг, постгре | 0.2 | PostgreSQL | postgres, pg, psql
MySQL | майскл, майэскюэль, май эс кью эл | 0.18 | MySQL | my sql
Oracle | оракл, oracle database, оракл дб | 0.08 | Oracle Database | oracle, oracle db
Microsoft SQL Server | sql server, mssql, ms sql, мс скл, мссql, микрософт sql | 0.08 | Microsoft SQL Server | sql server, mssql, ms sql
SQLite | сиквелайт, эскюэлайт, sqlite3 | 0.07 | SQLite | sqlite3, sql lite
MongoDB | монго, монгодб, mongo | 0.07 | MongoDB | mongo
Redis | редис | 0.05 | Redis |
ClickHouse | кликхаус, клик хаус | 0.03 | ClickHouse | click house
MariaDB | мариадб, мария дб | 0.02 | MariaDB |
Cassandra | кассандра | 0.02 | Cassandra | apache cassandra
Elasticsearch | эластик, эластиксёрч, elastic, эластиксерч, es | 0.02 | Elasticsearch | elastic, es
Microsoft Access | access, аксесс, мс аксесс | 0.015 | Microsoft Access | access, ms access
DynamoDB | динамо, динамодб, dynamo | 0.012 | DynamoDB | dynamo
BigQuery | биг квери, бигквери | 0.01 | BigQuery | big query
Neo4j | нео4дж, нео форж, neo | 0.01 | Neo4j | neo
IBM Db2 | db2, дб2, ibm db2 | 0.01 | IBM Db2 | db2, ibm db2
Snowflake | сноуфлейк | 0.008 | Snowflake |
Tarantool | тарантул, тарантула | 0.006 | Tarantool |
Firebird | файрберд, фаербёрд | 0.005 | Firebird |
InfluxDB | инфлюкс, influx | 0.005 | InfluxDB | influx
Redshift | редшифт, amazon redshift | 0.005 | Amazon Redshift | redshift
DuckDB | дакдб, дак | 0.005 | DuckDB |
Vertica | вертика | 0.004 | Vertica |
Greenplum | гринплам | 0.004 | Greenplum |
CockroachDB | кокроач, cockroach | 0.004 | CockroachDB | cockroach
CouchDB | каучдб | 0.004 | CouchDB |
HBase | эйчбейс, hbase | 0.004 | HBase |
Teradata | терадата | 0.004 | Teradata |
SAP HANA | hana, хана, сап хана | 0.004 | SAP HANA | hana
TimescaleDB | таймскейл | 0.004 | TimescaleDB | timescale
Couchbase | каучбейс | 0.003 | Couchbase |
FoxPro | фоксpro, фокспро, visual foxpro | 0.003 | FoxPro | visual foxpro
dBase | дбейс | 0.003 | dBase |
Firestore | файрстор, firebase | 0.003 | Firestore | firebase
Amazon Aurora | аврора, aurora | 0.003 | Amazon Aurora | aurora
Google Spanner | spanner, спаннер | 0.003 | Spanner | google spanner
Azure Cosmos DB | cosmos db, космос дб, cosmosdb | 0.003 | Azure Cosmos DB | cosmos db, cosmosdb
TiDB | тайдб | 0.002 | TiDB |
Sybase | сайбэйс | 0.002 | Sybase |
Informix | информикс | 0.002 | Informix |
H2 | h2 database | 0.002 | H2 | h2 database
ScyllaDB | сцилла, scylla | 0.002 | ScyllaDB | scylla
Yandex Database | ydb, ядб, yandex ydb | 0.002 | YDB | yandex database
Postgres Pro | постгрес про, postgrespro | 0.002 | Postgres Pro | postgrespro
Ingres | ингрес | 0.0015 | Ingres |
Paradox | парадокс | 0.001 | Paradox |
HSQLDB | | 0.001 | HSQLDB |
SingleStore | сингл стор, memsql, мемскл | 0.001 | SingleStore | memsql
Aerospike | аэроспайк | 0.001 | Aerospike |
ArangoDB | арангодб | 0.001 | ArangoDB |
Realm | реалм | 0.001 | Realm |
Prometheus | прометей, прометеус | 0.001 | Prometheus |
Pinecone | пайнкон | 0.001 | Pinecone |
Derby | дерби, apache derby | 0.0008 | Apache Derby | derby
Berkeley DB | беркли дб | 0.0008 | Berkeley DB | bdb
InterSystems Caché | cache, каше, intersystems iris, iris | 0.0008 | InterSystems Caché | intersystems cache, iris
OrientDB | ориентдб | 0.0008 | OrientDB |
RavenDB | рейвен | 0.0008 | RavenDB |
Riak | риак | 0.0008 | Riak |
QuestDB | квестдб | 0.0005 | QuestDB |
VictoriaMetrics | виктория метрикс | 0.0005 | VictoriaMetrics |
Milvus | милвус | 0.0005 | Milvus |
Qdrant | кдрант | 0.0005 | Qdrant |
Weaviate | вивиэйт | 0.0005 | Weaviate |
Chroma | хрома | 0.0005 | Chroma | chromadb
"""
RJ7 = {
    "sql": "это язык запросов, а не система управления базами данных",
    "excel": "это табличный редактор, а не СУБД",
    "memcached": "это кэш в памяти, а не СУБД",
    "hadoop": "это платформа для вычислений и хранения файлов, а не СУБД",
    "supabase": "это сервис-обёртка, а не отдельная СУБД",
}
EJ7 = {
    "sql": "it is a query language, not a database management system",
    "excel": "it is a spreadsheet editor, not a DBMS",
    "memcached": "it is an in-memory cache, not a DBMS",
    "hadoop": "it is a compute and file storage platform, not a DBMS",
    "supabase": "it is a service wrapped around one, not a separate DBMS",
}

HINTS = {
 "i1r1": ("Засчитывать социальные сети любой страны, действующие и закрытые (Facebook, ВКонтакте, MySpace). Мессенджеры (WhatsApp, Telegram) и почту не засчитывать." + RU_HINT,
          "Count social networks of any country, alive or shut down (Facebook, VKontakte, MySpace). Messengers (WhatsApp, Telegram) and email do not count." + EN_HINT,
          "соцсеть, социальная сеть, сеть, social network, network, the"),
 "i1r2": ("Засчитывать конкретные типы диаграмм и графиков, то есть способы нарисовать данные (круговая, ящик с усами, санкей). Диаграммы без данных (Венна, блок-схема) и слова «диаграмма» или «график» без уточнения не засчитывать." + RU_HINT,
          "Count specific types of charts and graphs, ways to draw data (pie, box plot, Sankey). Diagrams that do not draw data (Venn, flowchart) and the bare words \"chart\" or \"graph\" do not count." + EN_HINT,
          "диаграмма, график, chart, graph, plot, diagram, the"),
 "i1r3": ("Засчитывать подкоманды git: слово после git, с префиксом git или без (commit, git rebase). Опции вроде --amend сами по себе, сервисы (GitHub) и соглашения (Git Flow) не засчитывать." + RU_HINT,
          "Count git subcommands: the word after git, with or without the git prefix (commit, git rebase). Options such as --amend alone, services (GitHub) and conventions (Git Flow) do not count." + EN_HINT,
          "git, гит, команда, command"),
 "i1r4": ("Засчитывать игры, в которых компьютерная программа выиграла у сильнейших игроков-людей или чемпионов мира, в том числе телевикторины (Jeopardy!). Игры без такой победы и тесты (тест Тьюринга) не засчитывать." + RU_HINT,
          "Count games in which a computer program beat the best human players or world champions, including quiz shows (Jeopardy!). Games without such a win and tests (the Turing test) do not count." + EN_HINT,
          "игра, game, the"),
 "i1r5": ("Засчитывать конкретные вредоносные программы с именем (ILOVEYOU, Stuxnet, Pegasus), в том числе шпионские и вымогатели. Типы (троян, вирус, червь), уязвимости и антивирусы не засчитывать." + RU_HINT,
          "Count specific named malware (ILOVEYOU, Stuxnet, Pegasus), including spyware and ransomware. Types (trojan, virus, worm), vulnerabilities and antivirus programs do not count." + EN_HINT,
          "вирус, червь, троян, virus, worm, trojan, malware, ransomware, the"),
 "i1r6": ("Засчитывать настоящие названия должностей в IT, которые бывают в вакансиях и на LinkedIn, по-русски и по-английски (разработчик, тимлид, DevOps-инженер). Общие слова («айтишник») и шутливые прозвища не засчитывать." + RU_HINT,
          "Count real IT job titles from job ads and LinkedIn, in Russian or English (developer, team lead, DevOps engineer). General words (\"IT guy\") and joke nicknames do not count." + EN_HINT,
          "должность, специалист, job, title, the"),
 "i1r7": ("Засчитывать системы управления базами данных любого типа (реляционные, документные, колоночные, графовые, векторные), открытые и платные, в том числе встраиваемые и облачные. Язык SQL, табличные редакторы и кэши не засчитывать." + RU_HINT,
          "Count database management systems of any type (relational, document, columnar, graph, vector), open source and commercial, embedded and cloud ones included. The SQL language, spreadsheet editors and caches do not count." + EN_HINT,
          "субд, база данных, бд, dbms, database, db, the"),
}


def mk(pid, block, rj, ej, golden):
    h, eh, strip = HINTS[pid]
    items = [x.strip() for x in strip.split(",") if x.strip()]
    return P(pid, items, block, rj, golden, h, eh, ", ".join(x for x in items if x.isascii()), ej)


rare = [
    mk("i1r1", R1, RJ1, EJ1, {"c": "SixDegrees",
       "why": "в декабре 1999 года её купили за 125 млн долларов, а ровно через год, 30 декабря 2000, закрыли",
       "en": "it was bought for $125 million in December 1999 and shut down a year later, on 30 December 2000"}),
    mk("i1r2", R2, RJ2, EJ2, {"c": "Лица Чернова",
       "why": "их придумал в 1973 году Герман Чернов: каждая черта лица кодирует отдельную переменную, ведь люди легко замечают малейшие изменения лица",
       "en": "Herman Chernoff invented them in 1973: each facial feature encodes a variable, since people readily notice small changes in a face"}),
    mk("i1r3", R3, RJ3, EJ3, {"c": "git instaweb",
       "why": "одна команда поднимает gitweb и веб-сервер, чтобы смотреть локальный репозиторий в браузере",
       "en": "one command sets up gitweb and a web server so you can browse the local repository in a browser"}),
    mk("i1r4", R4, RJ4, EJ4, {"c": "Arimaa",
       "why": "её придумал Омар Сайед в 1997-2002 годах специально, чтобы компьютеру было трудно, а человеку легко; в 2015 году вызов Arimaa Challenge выиграла программа Sharp",
       "en": "Omar Syed invented it between 1997 and 2002 to be hard for computers and easy for humans; in 2015 the program Sharp won the Arimaa Challenge"}),
    mk("i1r5", R5, RJ5, EJ5, {"c": "Elk Cloner",
       "why": "его написал в 1982 году 15-летний школьник Рич Скрента для Apple II: он расходился по дискетам и на каждый 50-й запуск показывал стихотворение «The Program with a Personality»",
       "en": "15-year-old Rich Skrenta wrote it around 1982 for the Apple II: it spread on floppy disks and showed a poem, \"The Program with a Personality\", every 50th run"}),
    mk("i1r6", R6, RJ6, EJ6, {"c": "Technical evangelist",
       "why": "термин «software evangelist» придумал в начале 1980-х Майк Мюррей из команды Macintosh в Apple: евангелисты уговаривали сторонних разработчиков писать программы под Mac",
       "en": "the term \"software evangelist\" was coined in the early 1980s by Mike Murray of Apple's Macintosh division: evangelists persuaded outside developers to write software for the Mac"}),
    mk("i1r7", R7, RJ7, EJ7, {"c": "Ingres",
       "why": "проект начали в Беркли Майкл Стоунбрейкер и Юджин Вонг, а его преемник Postgres («Post Ingres») потом стал PostgreSQL",
       "en": "Michael Stonebraker and Eugene Wong started it at Berkeley, and its successor Postgres (\"Post Ingres\") later became PostgreSQL"}),
]
write(1, rare, OUT, EN_OUT)
