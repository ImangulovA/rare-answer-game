"""Generate content/it/days/day2.json and content/it/en/day2_en.txt (IT Edition day 2 = 2027-01-02).

Usage (from the project folder):
    python scripts/it/gen_it_day2.py content/it/days/day2.json content/it/en/day2_en.txt
    python scripts/add_en.py content/it/days/day2.json content/it/en/day2_en.txt
    python scripts/it/verify_it_day.py content/it/days/day2.json

Prompts: content/it/candidates_days0-6.json (day 2). Spec: docs/IT_EDITION_ANSWERS_SPEC.md.
Answer line: Ru | ru aliases | share | En | en aliases. Shares are eyeball estimates (unverified).
Golden facts checked on Wikipedia on 2026-12-30 (URL + quote above each prompt).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from it_lib_d234 import prompt, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i2r1 web browser ----------------
# Golden: en.wikipedia.org/wiki/Lynx_(web_browser) (read 2026-12-30): "As of 2026, it is the oldest web browser
# still being maintained, having started in 1992."
R1 = """
Google Chrome | chrome, хром, гугл хром, гугл хроме | 0.28 | Google Chrome | chrome
Firefox | файрфокс, фаерфокс, мозилла, mozilla firefox, mozilla, лиса | 0.12 | Firefox | mozilla firefox, mozilla
Safari | сафари | 0.08 | Safari |
Microsoft Edge | edge, эдж, эйдж, едж | 0.08 | Microsoft Edge | edge
Opera | опера | 0.07 | Opera |
Internet Explorer | ie, эксплорер, интернет эксплорер, explorer, осёл, осел | 0.07 | Internet Explorer | ie, explorer
Яндекс Браузер | yandex browser, yandex, яндекс | 0.05 | Yandex Browser | yandex
Opera Mini | опера мини | 0.01 | Opera Mini |
Tor Browser | tor, тор, тор браузер | 0.012 | Tor Browser | tor
Netscape Navigator | netscape, нетскейп, навигатор | 0.012 | Netscape Navigator | netscape
Brave | брейв | 0.015 | Brave |
Vivaldi | вивальди | 0.01 | Vivaldi |
Chromium | хромиум | 0.008 | Chromium |
Opera GX | опера gx | 0.006 | Opera GX |
Mosaic | ncsa mosaic, мозаик | 0.006 | NCSA Mosaic | mosaic
Samsung Internet | самсунг интернет | 0.004 | Samsung Internet |
Maxthon | максотон | 0.004 | Maxthon |
Arc | arc browser, арк | 0.003 | Arc | arc browser
UC Browser | uc, юси браузер | 0.003 | UC Browser | uc
Amigo | амиго | 0.003 | Amigo |
Konqueror | конкерор | 0.003 | Konqueror |
Спутник | sputnik | 0.002 | Sputnik Browser | sputnik
Atom | атом | 0.002 | Atom (VK browser) | atom
Midori | мидори | 0.002 | Midori |
Pale Moon | пейл мун | 0.002 | Pale Moon |
Lynx | линкс | 0.002 | Lynx |
SeaMonkey | симанки | 0.0015 | SeaMonkey |
Dolphin | дельфин браузер | 0.0015 | Dolphin Browser | dolphin
Kiwi Browser | киви | 0.0015 | Kiwi Browser | kiwi
Orbitum | орбитум | 0.0015 | Orbitum |
Epiphany | gnome web | 0.001 | Epiphany (GNOME Web) | gnome web
Waterfox | | 0.001 | Waterfox |
Links | | 0.0008 | Links |
w3m | | 0.0008 | w3m |
Flock | | 0.0008 | Flock |
Puffin | | 0.0008 | Puffin |
Нихром | nichrome | 0.0008 | Nichrome |
Camino | | 0.0006 | Camino |
Torch | | 0.0006 | Torch |
SRWare Iron | iron | 0.0006 | SRWare Iron | iron
Comodo Dragon | | 0.0006 | Comodo Dragon |
QQ Browser | | 0.0006 | QQ Browser |
WorldWideWeb | nexus | 0.0006 | WorldWideWeb (Nexus) | nexus
K-Meleon | | 0.0005 | K-Meleon |
Avant Browser | | 0.0005 | Avant Browser |
Orion | | 0.0005 | Orion |
Aloha | | 0.0005 | Aloha Browser | aloha
Falkon | | 0.0005 | Falkon |
Coc Coc | коккок, cốc cốc | 0.0005 | Coc Coc | cốc cốc
Rockmelt | | 0.0004 | Rockmelt |
Slimjet | | 0.0004 | Slimjet |
Epic Privacy Browser | epic | 0.0004 | Epic Privacy Browser | epic
Baidu Browser | | 0.0004 | Baidu Browser |
HotJava | хотджава | 0.0004 | HotJava |
NetSurf | | 0.0004 | NetSurf |
qutebrowser | | 0.0004 | qutebrowser |
Cello | | 0.0003 | Cello |
ViolaWWW | viola | 0.0003 | ViolaWWW | viola
Erwise | | 0.0003 | Erwise |
Nyxt | | 0.0003 | Nyxt |
Lunascape | | 0.0003 | Lunascape |
Sleipnir | | 0.0003 | Sleipnir |
"""

# ---------------- i2r2 large language model ----------------
# Golden: en.wikipedia.org/wiki/BLOOM_(language_model) (read 2026-12-30): "With 176 billion parameters";
# "generate text in 46 natural languages and 13 programming languages"; trained "on the Jean Zay public
# supercomputer in France".
R2 = """
ChatGPT | чатгпт, чат гпт, чат джипити, чатджипити | 0.2 | ChatGPT | chat gpt
Claude | клод, клауд | 0.14 | Claude |
Gemini | джемини, гемини | 0.1 | Gemini |
LLaMA | llama, лама, ллама | 0.08 | LLaMA (Llama) | llama
GPT-4 | gpt4, gpt 4, гпт 4, гпт4 | 0.08 | GPT-4 | gpt4, gpt 4
DeepSeek | дипсик, дипсек, deep seek | 0.07 | DeepSeek | deep seek
Grok | грок | 0.05 | Grok |
GPT | гпт, джипити | 0.04 | GPT | gpt
GigaChat | гигачат | 0.04 | GigaChat |
GPT-3 | gpt3, gpt 3, гпт 3, гпт3 | 0.035 | GPT-3 | gpt3, gpt 3
YandexGPT | яндекс гпт, яндексгпт, yandex gpt | 0.03 | YandexGPT | yandex gpt
Qwen | квен, кьюэн | 0.03 | Qwen |
Mistral | мистраль, мистрал | 0.025 | Mistral | mistral 7b
GPT-4o | gpt4o, gpt 4o, гпт 4о, гпт-4о | 0.02 | GPT-4o | gpt4o, gpt 4o
Bard | бард | 0.02 | Bard |
BERT | берт | 0.015 | BERT |
GPT-3.5 | gpt35, gpt 3.5, гпт 3.5 | 0.015 | GPT-3.5 | gpt 3.5
GPT-5 | gpt5, gpt 5, гпт 5 | 0.015 | GPT-5 | gpt5, gpt 5
Llama 3 | llama3, лама 3, ллама 3 | 0.012 | Llama 3 | llama3
Llama 2 | llama2, лама 2, ллама 2 | 0.01 | Llama 2 | llama2
PaLM | палм | 0.008 | PaLM |
GPT-2 | gpt2, gpt 2, гпт 2 | 0.008 | GPT-2 | gpt2, gpt 2
LaMDA | ламда | 0.006 | LaMDA |
o1 | о1, openai o1 | 0.004 | OpenAI o1 | o1
Claude Sonnet | клод сонет, sonnet, сонет | 0.004 | Claude Sonnet | sonnet
Gemma | джемма | 0.004 | Gemma |
Kimi | кими | 0.004 | Kimi |
Mixtral | миксраль, миксстрал | 0.005 | Mixtral |
ERNIE | эрни, ernie bot | 0.004 | ERNIE | ernie bot
Falcon | фалкон, сокол | 0.004 | Falcon |
T5 | т5 | 0.004 | T5 |
Alpaca | альпака | 0.003 | Alpaca |
Claude Opus | клод опус, opus, опус | 0.003 | Claude Opus | opus
o3 | о3, openai o3 | 0.002 | OpenAI o3 | o3
Claude Haiku | клод хайку, haiku, хайку | 0.002 | Claude Haiku | haiku
Vicuna | викунья | 0.002 | Vicuna |
Phi | фи, phi 3, phi-3 | 0.002 | Phi | phi 3, phi-3
RoBERTa | роберта | 0.002 | RoBERTa |
Codex | кодекс | 0.002 | Codex |
Cohere Command | command r, cohere, command | 0.002 | Cohere Command | command r, cohere
ruGPT-3 | ругпт, ругпт 3, rugpt | 0.002 | ruGPT-3 | rugpt, rugpt3
BLOOM | блум | 0.002 | BLOOM | bloom
Chinchilla | шиншилла | 0.0015 | Chinchilla |
Gopher | | 0.0012 | Gopher |
GLM | chatglm | 0.002 | GLM (ChatGLM) | glm, chatglm
Code Llama | кодлама | 0.001 | Code Llama |
Dolly | | 0.0008 | Dolly |
StableLM | | 0.0008 | StableLM |
GPT-J | gptj | 0.0008 | GPT-J | gptj
OPT | | 0.0008 | OPT |
Titan | amazon titan | 0.0008 | Amazon Titan | titan
Nova | amazon nova | 0.0008 | Amazon Nova | nova
Granite | ibm granite | 0.0008 | IBM Granite | granite
XLNet | | 0.0008 | XLNet |
YaLM | yalm 100b | 0.0006 | YaLM 100B | yalm
Doubao | | 0.0006 | Doubao |
Orca | | 0.0006 | Orca |
Jurassic | jurassic-1, jurassic 2 | 0.0006 | Jurassic | jurassic-1
StarCoder | | 0.0006 | StarCoder |
Megatron-Turing NLG | megatron | 0.0005 | Megatron-Turing NLG | megatron
GPT-NeoX | gptneox | 0.0005 | GPT-NeoX | gptneox
Nemotron | | 0.0005 | Nemotron |
OLMo | | 0.0005 | OLMo |
Pangu | pangu-alpha | 0.0005 | Pangu | pangu alpha
Hunyuan | | 0.0005 | Hunyuan |
Saiga | сайга | 0.0005 | Saiga |
MPT | | 0.0005 | MPT |
Yi | | 0.0005 | Yi |
"""

# ---------------- i2r3 sorting algorithm ----------------
# Golden: en.wikipedia.org/wiki/Timsort (read 2026-12-30): "It was implemented by Tim Peters in 2002 for use in
# the Python programming language."
R3 = """
Сортировка пузырьком | пузырьком, пузырёк, пузырек, bubble, bubble sort, пузырьковая | 0.2 | Bubble sort | bubble
Быстрая сортировка | quicksort, quick sort, qsort, сортировка хоара, хоара, быстрая | 0.16 | Quicksort | quick sort
Сортировка слиянием | merge sort, mergesort, слиянием, merge | 0.1 | Merge sort | mergesort
Сортировка вставками | insertion sort, вставками, вставки, insertion | 0.08 | Insertion sort | insertion
Сортировка выбором | selection sort, выбором, selection | 0.07 | Selection sort | selection
Пирамидальная сортировка | heap sort, heapsort, кучей, сортировка кучей, heap | 0.07 | Heapsort | heap sort
Сортировка подсчётом | counting sort, подсчётом, подсчетом | 0.03 | Counting sort | counting
Поразрядная сортировка | radix sort, radix, цифровая сортировка | 0.025 | Radix sort | radix
Сортировка Шелла | shell sort, shellsort, шелла | 0.02 | Shellsort | shell sort
Богосорт | bogosort, bogo sort, обезьянья сортировка, monkey sort, stupid sort, permutation sort | 0.02 | Bogosort | bogo sort, monkey sort
Карманная сортировка | bucket sort, корзинная сортировка, bucket | 0.015 | Bucket sort | bucket
Шейкерная сортировка | cocktail sort, cocktail shaker sort, коктейльная сортировка, шейкер | 0.01 | Cocktail shaker sort | cocktail sort
Сортировка сном | sleep sort, sleepsort | 0.008 | Sleep sort | sleepsort
Сортировка расчёской | comb sort, расчёской, расческой | 0.006 | Comb sort |
Топологическая сортировка | topological sort, топологическая | 0.005 | Topological sort | topological
Гномья сортировка | gnome sort | 0.004 | Gnome sort |
Сортировка деревом | tree sort, treesort | 0.004 | Tree sort | treesort
Сортировка Сталина | stalin sort | 0.002 | Stalin sort |
Introsort | интросорт, introspective sort | 0.002 | Introsort | introspective sort
Stooge sort | сортировка по-тупому, stooge | 0.002 | Stooge sort | stooge
Timsort | тимсорт, tim sort | 0.0025 | Timsort | tim sort
Битоническая сортировка | bitonic sort, bitonic | 0.0015 | Bitonic sort | bitonic
Блинная сортировка | pancake sort, pancake sorting | 0.001 | Pancake sorting | pancake sort
Cycle sort | циклическая сортировка | 0.001 | Cycle sort |
Pigeonhole sort | | 0.001 | Pigeonhole sort |
Smoothsort | | 0.0008 | Smoothsort |
Patience sort | | 0.0008 | Patience sort | patience sorting
Tournament sort | | 0.0008 | Tournament sort |
Чёт-нечет сортировка | odd-even sort, odd even sort, чёт нечет | 0.0008 | Odd-even sort | odd even sort
Binary insertion sort | | 0.0006 | Binary insertion sort |
Slowsort | | 0.0005 | Slowsort |
Bead sort | бусинная сортировка, gravity sort | 0.0005 | Bead sort | gravity sort
Strand sort | | 0.0005 | Strand sort |
Library sort | | 0.0004 | Library sort | gapped insertion sort
Block sort | wikisort | 0.0004 | Block sort | wikisort
Quantum bogosort | | 0.0003 | Quantum bogosort |
Spreadsort | | 0.0003 | Spreadsort |
Flashsort | | 0.0003 | Flashsort |
American flag sort | | 0.0003 | American flag sort |
Merge insertion sort | ford-johnson, ford johnson | 0.0003 | Merge-insertion sort | ford-johnson
Dual-pivot quicksort | | 0.0003 | Dual-pivot quicksort |
Samplesort | sample sort | 0.0003 | Samplesort | sample sort
Burstsort | | 0.0003 | Burstsort |
Cubesort | | 0.0003 | Cubesort |
Postman sort | | 0.0003 | Postman sort |
Proxmap sort | | 0.0003 | Proxmap sort |
Cartesian tree sort | | 0.0003 | Cartesian tree sort |
Weak-heap sort | | 0.0003 | Weak-heap sort |
Shearsort | shear sort | 0.0003 | Shearsort | shear sort
Interpolation sort | | 0.0003 | Interpolation sort |
Exchange sort | | 0.0008 | Exchange sort |
Bozosort | bozo sort | 0.0008 | Bozosort | bozo sort
Bogobogosort | | 0.0003 | Bogobogosort |
Natural merge sort | | 0.0003 | Natural merge sort |
Odd-even merge sort | | 0.0003 | Odd-even merge sort |
I Can't Believe It Can Sort | | 0.0003 | I Can't Believe It Can Sort | icant believe it can sort
pdqsort | pattern-defeating quicksort | 0.0005 | pdqsort | pattern-defeating quicksort
Ska sort | | 0.0003 | Ska sort |
Funnelsort | | 0.0003 | Funnelsort |
Heapsort с Флойдом | | 0.0003 | Floyd's heapsort | floyd heapsort
"""

# ---------------- i2r4 film or series about programmers, hackers, AI ----------------
# Golden: en.wikipedia.org/wiki/Colossus:_The_Forbin_Project (read 2026-12-30): "a 1970 American science-fiction
# thriller film from Universal Pictures"; "about an advanced American defense system, named Colossus, which
# becomes sentient"; "based on the 1966 science-fiction novel Colossus by Dennis Feltham Jones".
R4 = """
Матрица | the matrix, matrix, матрица 1999 | 0.2 | The Matrix | matrix
Социальная сеть | the social network, social network | 0.08 | The Social Network | social network
Мистер Робот | mr robot, mr. robot, mister robot | 0.08 | Mr. Robot | mr robot
Хакеры | hackers | 0.07 | Hackers |
Кремниевая долина | silicon valley | 0.07 | Silicon Valley |
Терминатор | terminator | 0.07 | The Terminator | terminator
Из машины | ex machina, экс махина | 0.05 | Ex Machina |
Она | her | 0.04 | Her |
Военные игры | wargames, war games | 0.035 | WarGames | war games
Я, робот | я робот, i robot | 0.03 | I, Robot | i robot
Трон | tron, трон наследие, tron legacy | 0.03 | Tron | tron legacy
Игра в имитацию | the imitation game, imitation game | 0.03 | The Imitation Game | imitation game
Бегущий по лезвию | blade runner | 0.03 | Blade Runner |
Космическая одиссея 2001 | 2001 космическая одиссея, 2001 a space odyssey, 2001, hal 9000 | 0.02 | 2001: A Space Odyssey | 2001
Искусственный разум | a.i. artificial intelligence, ai artificial intelligence, a.i. | 0.02 | A.I. Artificial Intelligence | a.i.
Компьютерщики | the it crowd, it crowd, айтишники, ит крауд | 0.02 | The IT Crowd | it crowd
Мир Дикого Запада | westworld | 0.015 | Westworld |
Остановись и гори | halt and catch fire | 0.012 | Halt and Catch Fire | halt and catch fire
Призрак в доспехах | ghost in the shell | 0.01 | Ghost in the Shell |
Робот по имени Чаппи | chappie, чаппи | 0.01 | Chappie | chappie
Двухсотлетний человек | bicentennial man | 0.01 | Bicentennial Man |
Лучше, чем люди | лучше чем люди, better than us | 0.01 | Better Than Us |
Пираты Силиконовой долины | pirates of silicon valley | 0.008 | Pirates of Silicon Valley |
Джобс | jobs, стив джобс, steve jobs | 0.008 | Jobs | steve jobs
Превосходство | transcendence | 0.007 | Transcendence |
Сноуден | snowden | 0.006 | Snowden |
Митчеллы против машин | the mitchells vs the machines, mitchells vs the machines | 0.006 | The Mitchells vs. the Machines | mitchells vs the machines
Главный герой | free guy | 0.005 | Free Guy |
Подозреваемые | person of interest | 0.008 | Person of Interest |
Devs | девс | 0.005 | Devs |
Рыба-меч | swordfish | 0.004 | Swordfish |
Сеть | the net | 0.004 | The Net |
Газонокосильщик | the lawnmower man, lawnmower man | 0.004 | The Lawnmower Man | lawnmower man
M3GAN | меган | 0.004 | M3GAN | megan
Сфера | the circle | 0.004 | The Circle |
Кроссовки | sneakers | 0.003 | Sneakers |
Джонни-мнемоник | johnny mnemonic, джонни мнемоник | 0.003 | Johnny Mnemonic |
Глаз орла | eagle eye | 0.003 | Eagle Eye |
Короткое замыкание | short circuit | 0.003 | Short Circuit |
Кто я | who am i, who am i kein system ist sicher | 0.003 | Who Am I | who am i kein system ist sicher
Кибер | blackhat | 0.003 | Blackhat |
AlphaGo | альфаго, альфа го | 0.003 | AlphaGo |
Люди | humans | 0.003 | Humans |
Автоматы | automata | 0.002 | Automata |
Антитраст | antitrust | 0.002 | Antitrust |
Колосс: проект Форбина | colossus the forbin project, colossus | 0.0015 | Colossus: The Forbin Project | colossus
Ох уж эта наука | weird science | 0.001 | Weird Science |
Zero Days | зеро дэйз, нулевые дни | 0.001 | Zero Days |
Pantheon | пантеон | 0.001 | Pantheon |
Upgrade | апгрейд | 0.001 | Upgrade |
Serial Experiments Lain | lain, лэйн | 0.0008 | Serial Experiments Lain | lain
Lo and Behold | | 0.0004 | Lo and Behold, Reveries of the Connected World | lo and behold
Algorithm | алгоритм | 0.0005 | Algorithm |
The Great Hack | великий хак | 0.0005 | The Great Hack |
Code 2600 | | 0.0003 | Code 2600 |
Revolution OS | | 0.0004 | Revolution OS |
Триумф ботаников | triumph of the nerds | 0.0004 | Triumph of the Nerds |
Интернет-мальчик | the internet's own boy, internets own boy | 0.0008 | The Internet's Own Boy | internets own boy
Мы - легион | we are legion, we are legion the story of the hacktivists | 0.0005 | We Are Legion | we are legion the story of the hacktivists
Computer Chess | компьютерные шахматы | 0.0004 | Computer Chess |
Пятая власть | the fifth estate, fifth estate | 0.003 | The Fifth Estate | fifth estate
Семя демона | demon seed | 0.0004 | Demon Seed |
Start-Up | стартап, start up | 0.001 | Start-Up | start up
Пи | pi, π | 0.003 | Pi | pi
"""

# ---------------- i2r5 probability distribution ----------------
# Golden: en.wikipedia.org/wiki/Cauchy_distribution (read 2026-12-30): "The Cauchy distribution is an example of a
# distribution which has no mean, variance or higher moments defined."; "the distribution of the sample mean will
# be equal to the distribution of the observations themselves".
R5 = """
Нормальное | normal, гауссово, гаусса, gaussian, normal distribution, колоколообразное, кривая гаусса | 0.28 | Normal (Gaussian) | gaussian, normal distribution
Равномерное | uniform, uniform distribution | 0.14 | Uniform | uniform distribution
Пуассона | poisson, распределение пуассона | 0.1 | Poisson | poisson distribution
Биномиальное | binomial, binomial distribution | 0.1 | Binomial | binomial distribution
Экспоненциальное | exponential, показательное, exponential distribution | 0.07 | Exponential | exponential distribution
Бернулли | bernoulli, распределение бернулли | 0.05 | Bernoulli | bernoulli distribution
Стьюдента | student, t-распределение, t распределение, student t, students t, t distribution | 0.04 | Student's t | t distribution, student t
Хи-квадрат | chi-squared, chi squared, пирсона, распределение пирсона, chi square | 0.035 | Chi-squared | chi square
Бета | beta, бета-распределение | 0.025 | Beta | beta distribution
Гамма | gamma, гамма-распределение | 0.025 | Gamma | gamma distribution
Геометрическое | geometric | 0.015 | Geometric | geometric distribution
Логнормальное | log-normal, lognormal, log normal | 0.015 | Log-normal | lognormal
Вейбулла | weibull, распределение вейбулла | 0.012 | Weibull | weibull distribution
Парето | pareto, распределение парето | 0.01 | Pareto | pareto distribution
Мультиномиальное | multinomial | 0.006 | Multinomial | multinomial distribution
Гипергеометрическое | hypergeometric | 0.006 | Hypergeometric | hypergeometric distribution
Лапласа | laplace, распределение лапласа | 0.006 | Laplace | laplace distribution
Фишера | фишера-снедекора, f-распределение, f распределение, f distribution, snedecor | 0.006 | F-distribution (Fisher-Snedecor) | f distribution, snedecor
Коши | cauchy, распределение коши | 0.002 | Cauchy | cauchy distribution
Дирихле | dirichlet | 0.004 | Dirichlet | dirichlet distribution
Логистическое | logistic | 0.004 | Logistic | logistic distribution
Отрицательное биномиальное | negative binomial | 0.004 | Negative binomial |
Треугольное | triangular | 0.004 | Triangular | triangular distribution
Ципфа | zipf, закон ципфа, zipf's law | 0.003 | Zipf | zipf distribution
Бенфорда | benford, закон бенфорда, benford's law | 0.003 | Benford | benford's law
Многомерное нормальное | multivariate normal | 0.003 | Multivariate normal | multivariate gaussian
Эрланга | erlang | 0.002 | Erlang | erlang distribution
Рэлея | rayleigh, релея | 0.002 | Rayleigh | rayleigh distribution
Максвелла | maxwell-boltzmann, maxwell boltzmann, максвелла-больцмана | 0.002 | Maxwell-Boltzmann | maxwell
Категориальное | categorical | 0.002 | Categorical | categorical distribution
Гумбеля | gumbel | 0.001 | Gumbel | gumbel distribution
Обратное гамма | inverse gamma | 0.0006 | Inverse gamma |
Леви | levy, lévy | 0.0006 | Lévy | levy
Вишарта | wishart | 0.0005 | Wishart | wishart distribution
Мизеса | von mises, фон мизеса | 0.0004 | Von Mises | von mises distribution
Обратное гауссово | inverse gaussian, wald, вальда | 0.0004 | Inverse Gaussian | wald
Гомпертца | gompertz | 0.0004 | Gompertz |
Скеллама | skellam | 0.0003 | Skellam |
Радемахера | rademacher | 0.0003 | Rademacher |
Твиди | tweedie | 0.0003 | Tweedie |
Бёрра | burr | 0.0003 | Burr | burr distribution
Кумарасвами | kumaraswamy | 0.0003 | Kumaraswamy |
Ирвина-Холла | irwin-hall, irwin hall | 0.0003 | Irwin-Hall | irwin hall
Бейтса | bates | 0.0003 | Bates |
Дискретное равномерное | discrete uniform | 0.003 | Discrete uniform |
Полунормальное | half-normal, half normal | 0.0008 | Half-normal | half normal
Нецентральное хи-квадрат | noncentral chi-squared | 0.0003 | Noncentral chi-squared |
Фреше | frechet, fréchet | 0.0005 | Fréchet | frechet
Райса | rice | 0.0004 | Rice | rice distribution
Накагами | nakagami | 0.0003 | Nakagami |
Бета-биномиальное | beta-binomial, beta binomial | 0.0004 | Beta-binomial | beta binomial
Логарифмическое | logarithmic, log-series | 0.0004 | Logarithmic (log-series) | logarithmic
Дзета | zeta | 0.0004 | Zeta | zeta distribution
Больцмана | boltzmann, gibbs, распределение гиббса | 0.001 | Boltzmann (Gibbs) | boltzmann, gibbs
Фойгта | voigt | 0.0003 | Voigt |
Вигнера полукруговое | wigner semicircle, полукруг вигнера | 0.0003 | Wigner semicircle | wigner semicircle
Арксинуса | arcsine | 0.0004 | Arcsine | arcsine distribution
Колмогорова | kolmogorov | 0.0004 | Kolmogorov | kolmogorov distribution
Трейси-Видома | tracy-widom, tracy widom | 0.0003 | Tracy-Widom | tracy widom
Логит-нормальное | logit-normal, logit normal | 0.0003 | Logit-normal | logit normal
Конвея-Максвелла-Пуассона | conway-maxwell-poisson, com-poisson | 0.0003 | Conway-Maxwell-Poisson | com-poisson
Тьюки лямбда | tukey lambda | 0.0003 | Tukey lambda |
Хотеллинга T-квадрат | hotelling t-squared, hotelling | 0.0003 | Hotelling's T-squared | hotelling
Бета-штрих | beta prime | 0.0003 | Beta prime |
Усечённое нормальное | truncated normal | 0.0005 | Truncated normal | truncated normal distribution
Хи-распределение | chi distribution | 0.0004 | Chi | chi distribution
"""

# ---------------- i2r6 founder of a tech company ----------------
# Golden: en.wikipedia.org/wiki/Nolan_Bushnell (read 2026-12-30): "He established Atari, Inc., and the Chuck E.
# Cheese chain."; "Bushnell also established the first Pizza Time Theatre in San Jose in 1977".
R6 = """
Билл Гейтс | гейтс, gates, bill gates | 0.25 | Bill Gates | gates
Стив Джобс | джобс, jobs, steve jobs | 0.12 | Steve Jobs | jobs
Марк Цукерберг | цукерберг, zuckerberg, цукер, mark zuckerberg | 0.1 | Mark Zuckerberg | zuckerberg
Илон Маск | маск, musk, elon musk | 0.09 | Elon Musk | musk
Джефф Безос | безос, bezos, jeff bezos | 0.07 | Jeff Bezos | bezos
Ларри Пейдж | пейдж, page, larry page | 0.05 | Larry Page | page
Сергей Брин | брин, brin, sergey brin | 0.05 | Sergey Brin | brin
Павел Дуров | дуров, durov, pavel durov | 0.05 | Pavel Durov | durov
Стив Возняк | возняк, wozniak, steve wozniak | 0.04 | Steve Wozniak | wozniak
Евгений Касперский | касперский, kaspersky, eugene kaspersky | 0.04 | Eugene Kaspersky | kaspersky
Аркадий Волож | волож, volozh, arkady volozh | 0.025 | Arkady Volozh | volozh
Ларри Эллисон | эллисон, ellison, larry ellison | 0.015 | Larry Ellison | ellison
Джек Ма | ма юнь, jack ma | 0.012 | Jack Ma |
Майкл Делл | делл, dell, michael dell | 0.012 | Michael Dell | dell
Пол Аллен | аллен, paul allen | 0.012 | Paul Allen | allen
Сэм Альтман | альтман, altman, sam altman | 0.012 | Sam Altman | altman
Дженсен Хуанг | хуанг, huang, jensen huang | 0.012 | Jensen Huang | huang
Гордон Мур | мур, moore, gordon moore | 0.01 | Gordon Moore | moore
Джек Дорси | дорси, dorsey, jack dorsey | 0.008 | Jack Dorsey | dorsey
Роберт Нойс | нойс, noyce, robert noyce | 0.006 | Robert Noyce | noyce
Рид Хастингс | хастингс, hastings, reed hastings | 0.006 | Reed Hastings | hastings
Питер Тиль | тиль, thiel, peter thiel | 0.006 | Peter Thiel | thiel
Илья Сегалович | сегалович, segalovich | 0.006 | Ilya Segalovich | segalovich
Дмитрий Гришин | гришин, grishin | 0.006 | Dmitry Grishin | grishin
Наталья Касперская | касперская, natalya kaspersky | 0.006 | Natalya Kaspersky | natalya kaspersky
Гейб Ньюэлл | ньюэлл, гейб, newell, gabe newell | 0.005 | Gabe Newell | newell
Маркус Перссон | нотч, notch, перссон, persson | 0.005 | Markus Persson (Notch) | notch, persson
Эван Уильямс | уильямс, evan williams | 0.004 | Evan Williams |
Брайан Чески | чески, chesky, brian chesky | 0.004 | Brian Chesky | chesky
Джимми Уэйлс | уэйлс, wales, jimmy wales | 0.004 | Jimmy Wales | wales
Дарио Амодеи | амодеи, amodei, dario amodei | 0.004 | Dario Amodei | amodei
Ма Хуатэн | pony ma, ма хуатэн | 0.004 | Pony Ma (Ma Huateng) | ma huateng
Лэй Цзюнь | lei jun | 0.004 | Lei Jun |
Жэнь Чжэнфэй | ren zhengfei | 0.004 | Ren Zhengfei |
Дэниел Эк | эк, ek, daniel ek | 0.004 | Daniel Ek | ek
Масаёси Сон | сон, son, masayoshi son | 0.004 | Masayoshi Son | son
Джон Кармак | кармак, carmack, john carmack | 0.004 | John Carmack | carmack
Тревис Каланик | каланик, kalanick, travis kalanick | 0.003 | Travis Kalanick | kalanick
Эндрю Гроув | гроув, grove, andy grove | 0.003 | Andy Grove | grove
Дастин Московиц | московиц, moskovitz, dustin moskovitz | 0.003 | Dustin Moskovitz | moskovitz
Эдуардо Саверин | саверин, saverin | 0.003 | Eduardo Saverin | saverin
Шон Паркер | паркер, parker, sean parker | 0.003 | Sean Parker | parker
Макс Левчин | левчин, levchin | 0.003 | Max Levchin | levchin
Рид Хоффман | хоффман, hoffman, reid hoffman | 0.003 | Reid Hoffman | hoffman
Эван Шпигель | шпигель, spiegel, evan spiegel | 0.003 | Evan Spiegel | spiegel
Кевин Систром | систром, systrom, kevin systrom | 0.003 | Kevin Systrom | systrom
Брайан Эктон | эктон, acton, brian acton | 0.003 | Brian Acton | acton
Ян Кум | кум, koum, jan koum | 0.003 | Jan Koum | koum
Марк Андриссен | андриссен, andreessen, marc andreessen | 0.003 | Marc Andreessen | andreessen
Илья Суцкевер | суцкевер, sutskever | 0.003 | Ilya Sutskever | sutskever
Сергей Белоусов | белоусов, belousov | 0.003 | Serguei Beloussov | beloussov
Тим Суини | свини, sweeney, tim sweeney | 0.003 | Tim Sweeney | sweeney
Билл Хьюлетт | хьюлетт, hewlett, bill hewlett | 0.003 | Bill Hewlett | hewlett
Дэвид Паккард | паккард, packard, david packard | 0.003 | David Packard | packard
Нолан Бушнелл | бушнелл, bushnell, nolan bushnell | 0.002 | Nolan Bushnell | bushnell
Грег Брокман | брокман, brockman | 0.002 | Greg Brockman | brockman
Демис Хассабис | хассабис, hassabis | 0.002 | Demis Hassabis | hassabis
Стив Чен | чен, chen, steve chen | 0.002 | Steve Chen |
Чад Херли | херли, hurley, chad hurley | 0.002 | Chad Hurley | hurley
Джаведд Карим | карим, karim, jawed karim | 0.002 | Jawed Karim |
Майк Кригер | кригер, krieger, mike krieger | 0.002 | Mike Krieger | krieger
Джерри Янг | янг, yang, jerry yang | 0.002 | Jerry Yang |
Пьер Омидьяр | омидьяр, omidyar | 0.002 | Pierre Omidyar | omidyar
Давид Ян | david yang, абби давид ян | 0.002 | David Yan (ABBYY) | david yan
Джон Ромеро | ромеро, romero, john romero | 0.002 | John Romero | romero
Никлас Зеннстрём | зеннстрём, zennstrom | 0.002 | Niklas Zennström | zennstrom
Джим Кларк | кларк, clark, jim clark | 0.001 | Jim Clark |
Стив Кейс | кейс, case, steve case | 0.001 | Steve Case |
Тони Фаделл | фаделл, fadell | 0.001 | Tony Fadell | fadell
Янус Фриис | фриис, friis | 0.0008 | Janus Friis | friis
Крис Хьюз | хьюз, hughes, chris hughes | 0.0008 | Chris Hughes |
Дэвид Фило | фило, filo | 0.0008 | David Filo | filo
Крейг Ньюмарк | ньюмарк, newmark | 0.0008 | Craig Newmark | newmark
Бобби Мерфи | мерфи, murphy, bobby murphy | 0.001 | Bobby Murphy |
Майк Харрингтон | харрингтон | 0.0005 | Mike Harrington |
"""

# ---------------- i2r7 HTTP status code ----------------
# Golden: en.wikipedia.org/wiki/List_of_HTTP_status_codes (read 2026-12-30): 451 "A server operator has received a
# legal demand to deny access to a resource."; "The code 451 was chosen as a reference to the novel Fahrenheit 451."
R7 = """
404 | 404 not found, not found, ошибка 404 | 0.3 | 404 Not Found | not found
200 | 200 ok, ok, ок | 0.12 | 200 OK | ok
500 | 500 internal server error, internal server error | 0.08 | 500 Internal Server Error | internal server error
403 | 403 forbidden, forbidden | 0.07 | 403 Forbidden | forbidden
401 | 401 unauthorized, unauthorized | 0.05 | 401 Unauthorized | unauthorized
301 | 301 moved permanently, moved permanently | 0.04 | 301 Moved Permanently | moved permanently
503 | 503 service unavailable, service unavailable | 0.04 | 503 Service Unavailable | service unavailable
418 | 418 im a teapot, i'm a teapot, im a teapot, я чайник | 0.04 | 418 I'm a teapot | im a teapot
302 | 302 found, 302 redirect, moved temporarily | 0.03 | 302 Found | redirect
502 | 502 bad gateway, bad gateway | 0.03 | 502 Bad Gateway | bad gateway
400 | 400 bad request, bad request | 0.03 | 400 Bad Request | bad request
504 | 504 gateway timeout, gateway timeout | 0.012 | 504 Gateway Timeout | gateway timeout
201 | 201 created, created | 0.012 | 201 Created | created
304 | 304 not modified, not modified | 0.01 | 304 Not Modified | not modified
204 | 204 no content, no content | 0.008 | 204 No Content | no content
429 | 429 too many requests, too many requests | 0.008 | 429 Too Many Requests | too many requests
405 | 405 method not allowed, method not allowed | 0.006 | 405 Method Not Allowed | method not allowed
100 | 100 continue, continue | 0.005 | 100 Continue | continue
307 | 307 temporary redirect, temporary redirect | 0.004 | 307 Temporary Redirect | temporary redirect
408 | 408 request timeout, request timeout | 0.004 | 408 Request Timeout | request timeout
422 | 422 unprocessable entity, unprocessable entity | 0.004 | 422 Unprocessable Entity | unprocessable entity
308 | 308 permanent redirect, permanent redirect | 0.003 | 308 Permanent Redirect | permanent redirect
409 | 409 conflict, conflict | 0.003 | 409 Conflict | conflict
410 | 410 gone, gone | 0.003 | 410 Gone | gone
402 | 402 payment required, payment required | 0.003 | 402 Payment Required | payment required
501 | 501 not implemented, not implemented | 0.003 | 501 Not Implemented | not implemented
202 | 202 accepted, accepted | 0.003 | 202 Accepted | accepted
101 | 101 switching protocols, switching protocols | 0.002 | 101 Switching Protocols | switching protocols
206 | 206 partial content, partial content | 0.002 | 206 Partial Content | partial content
300 | 300 multiple choices, multiple choices | 0.002 | 300 Multiple Choices | multiple choices
303 | 303 see other, see other | 0.002 | 303 See Other | see other
505 | 505 http version not supported, http version not supported | 0.002 | 505 HTTP Version Not Supported | http version not supported
451 | 451 unavailable for legal reasons, unavailable for legal reasons | 0.002 | 451 Unavailable For Legal Reasons | unavailable for legal reasons
406 | 406 not acceptable, not acceptable | 0.001 | 406 Not Acceptable | not acceptable
407 | 407 proxy authentication required, proxy authentication required | 0.001 | 407 Proxy Authentication Required |
413 | 413 payload too large, payload too large, request entity too large | 0.001 | 413 Payload Too Large | request entity too large
414 | 414 uri too long, uri too long | 0.001 | 414 URI Too Long | uri too long
415 | 415 unsupported media type, unsupported media type | 0.001 | 415 Unsupported Media Type | unsupported media type
520 | 520 web server returned an unknown error | 0.001 | 520 Web Server Returned an Unknown Error (Cloudflare) |
411 | 411 length required, length required | 0.0008 | 411 Length Required | length required
412 | 412 precondition failed, precondition failed | 0.0008 | 412 Precondition Failed | precondition failed
416 | 416 range not satisfiable, range not satisfiable | 0.0006 | 416 Range Not Satisfiable | range not satisfiable
417 | 417 expectation failed, expectation failed | 0.0006 | 417 Expectation Failed | expectation failed
428 | 428 precondition required, precondition required | 0.0006 | 428 Precondition Required | precondition required
431 | 431 request header fields too large | 0.0006 | 431 Request Header Fields Too Large |
499 | 499 client closed request, client closed request | 0.0006 | 499 Client Closed Request (nginx) | client closed request
102 | 102 processing, processing | 0.0006 | 102 Processing | processing
203 | 203 non-authoritative information | 0.0006 | 203 Non-Authoritative Information | non-authoritative information
205 | 205 reset content, reset content | 0.0006 | 205 Reset Content | reset content
522 | 522 connection timed out | 0.0006 | 522 Connection Timed Out (Cloudflare) |
524 | 524 a timeout occurred | 0.0006 | 524 A Timeout Occurred (Cloudflare) |
103 | 103 early hints, early hints | 0.0005 | 103 Early Hints | early hints
521 | 521 web server is down | 0.0005 | 521 Web Server Is Down (Cloudflare) |
421 | 421 misdirected request, misdirected request | 0.0004 | 421 Misdirected Request | misdirected request
423 | 423 locked, locked | 0.0004 | 423 Locked | locked
426 | 426 upgrade required, upgrade required | 0.0004 | 426 Upgrade Required | upgrade required
507 | 507 insufficient storage, insufficient storage | 0.0004 | 507 Insufficient Storage | insufficient storage
508 | 508 loop detected, loop detected | 0.0004 | 508 Loop Detected | loop detected
511 | 511 network authentication required | 0.0004 | 511 Network Authentication Required |
207 | 207 multi-status, multi status | 0.0004 | 207 Multi-Status | multi status
305 | 305 use proxy, use proxy | 0.0004 | 305 Use Proxy | use proxy
226 | 226 im used, im used | 0.0004 | 226 IM Used | im used
208 | 208 already reported, already reported | 0.0003 | 208 Already Reported | already reported
424 | 424 failed dependency, failed dependency | 0.0003 | 424 Failed Dependency | failed dependency
425 | 425 too early, too early | 0.0003 | 425 Too Early | too early
506 | 506 variant also negotiates | 0.0003 | 506 Variant Also Negotiates |
510 | 510 not extended, not extended | 0.0003 | 510 Not Extended | not extended
525 | 525 ssl handshake failed | 0.0003 | 525 SSL Handshake Failed (Cloudflare) |
526 | 526 invalid ssl certificate | 0.0003 | 526 Invalid SSL Certificate (Cloudflare) |
"""

# ---------------- reject lists ----------------
BROWSER_WHY = {
    "google": "это поисковик, а не браузер", "гугл": "это поисковик, а не браузер",
    "bing": "это поисковик", "yahoo": "это поисковик", "duckduckgo": "это поисковик",
    "windows": "это операционная система", "chrome os": "это операционная система", "chromeos": "это операционная система",
    "android": "это операционная система", "electron": "это фреймворк для приложений, а не браузер",
}
EN_BROWSER_WHY = {
    "google": "a search engine, not a browser", "bing": "a search engine", "yahoo": "a search engine",
    "duckduckgo": "a search engine", "windows": "an operating system", "chrome os": "an operating system",
    "chromeos": "an operating system", "android": "an operating system", "electron": "an app framework, not a browser",
}
LLM_WHY = {
    "dall-e": "это модель для картинок", "midjourney": "это модель для картинок", "stable diffusion": "это модель для картинок",
    "whisper": "это модель распознавания речи", "openai": "это компания, а не модель", "google": "это компания, а не модель",
    "anthropic": "это компания, а не модель", "meta": "это компания, а не модель", "perplexity": "это сервис поиска, а не модель",
    "алиса": "это голосовой помощник, а не сама модель", "siri": "это голосовой помощник", "alexa": "это голосовой помощник",
    "transformer": "это архитектура, а не конкретная модель",
}
EN_LLM_WHY = {
    "dall-e": "an image model", "midjourney": "an image model", "stable diffusion": "an image model",
    "whisper": "a speech recognition model", "openai": "a company, not a model", "google": "a company, not a model",
    "anthropic": "a company, not a model", "meta": "a company, not a model", "perplexity": "a search service, not a model",
    "siri": "a voice assistant", "alexa": "a voice assistant", "transformer": "an architecture, not a particular model",
}
SORT_WHY = {
    "бинарный поиск": "это поиск, а не сортировка", "двоичный поиск": "это поиск, а не сортировка",
    "binary search": "это поиск, а не сортировка", "dijkstra": "это поиск кратчайшего пути, а не сортировка",
    "дейкстра": "это поиск кратчайшего пути, а не сортировка", "bfs": "это обход графа, а не сортировка",
    "dfs": "это обход графа, а не сортировка", "order by": "это оператор SQL, а не алгоритм",
}
EN_SORT_WHY = {
    "binary search": "a search, not a sort", "dijkstra": "a shortest-path algorithm, not a sort",
    "bfs": "a graph traversal, not a sort", "dfs": "a graph traversal, not a sort", "order by": "an SQL clause, not an algorithm",
}
FILM_WHY = {
    "чёрное зеркало": "антология о технологиях, а не фильм или сериал про программистов, хакеров или ИИ",
    "черное зеркало": "антология о технологиях, а не фильм или сериал про программистов, хакеров или ИИ",
    "black mirror": "антология о технологиях, а не фильм или сериал про программистов, хакеров или ИИ",
    "star wars": "ИИ там лишь одна из линий, а не главная тема", "звёздные войны": "ИИ там лишь одна из линий, а не главная тема",
    "interstellar": "ИИ там лишь одна из линий, а не главная тема",
}
EN_FILM_WHY = {
    "black mirror": "a tech anthology, not a film or series about programmers, hackers or AI",
    "star wars": "AI is a side thread, not the main theme", "interstellar": "AI is a side thread, not the main theme",
}
DIST_WHY = {
    "закон больших чисел": "это теорема, а не распределение", "law of large numbers": "это теорема, а не распределение",
    "центральная предельная теорема": "это теорема, а не распределение", "central limit theorem": "это теорема, а не распределение",
    "теорема байеса": "это теорема, а не распределение", "bayes theorem": "это теорема, а не распределение",
    "среднее": "это число, а не распределение", "дисперсия": "это характеристика, а не распределение",
}
EN_DIST_WHY = {
    "law of large numbers": "a theorem, not a distribution", "central limit theorem": "a theorem, not a distribution",
    "bayes theorem": "a theorem, not a distribution", "mean": "a number, not a distribution", "variance": "a characteristic, not a distribution",
}
FOUNDER_WHY = {
    "тим кук": "возглавил Apple, но не основал её", "tim cook": "возглавил Apple, но не основал её",
    "сатья наделла": "возглавил Microsoft, но не основал её", "satya nadella": "возглавил Microsoft, но не основал её",
    "наделла": "возглавил Microsoft, но не основал её", "nadella": "возглавил Microsoft, но не основал её",
    "сундар пичаи": "возглавил Google, но не основал её", "sundar pichai": "возглавил Google, но не основал её",
    "пичаи": "возглавил Google, но не основал её", "pichai": "возглавил Google, но не основал её",
    "стив баллмер": "возглавил Microsoft, но не основал её", "баллмер": "возглавил Microsoft, но не основал её",
    "линус торвальдс": "создал Linux, но компании не основал", "торвальдс": "создал Linux, но компании не основал",
    "linus torvalds": "создал Linux, но компании не основал", "torvalds": "создал Linux, но компании не основал",
    "тим бернерс-ли": "создал веб, но компанию не основал", "tim berners-lee": "создал веб, но компанию не основал",
}
EN_FOUNDER_WHY = {
    "tim cook": "ran Apple but did not found it", "satya nadella": "ran Microsoft but did not found it", "nadella": "ran Microsoft but did not found it",
    "sundar pichai": "ran Google but did not found it", "pichai": "ran Google but did not found it",
    "steve ballmer": "ran Microsoft but did not found it", "ballmer": "ran Microsoft but did not found it",
    "linus torvalds": "created Linux but did not found a company", "torvalds": "created Linux but did not found a company",
    "tim berners-lee": "created the web but did not found a company",
}
HTTP_WHY = {
    "http": "нужно назвать число, а не сам протокол", "ошибка": "нужно назвать число кода",
    "timeout": "нужно число кода, а не слово", "err_connection_refused": "это ошибка браузера, а не код ответа HTTP",
    "dns error": "это ошибка DNS, а не код ответа HTTP", "bsod": "это синий экран Windows, а не код ответа HTTP",
}
EN_HTTP_WHY = {
    "http": "name the number, not the protocol", "error": "name the code number", "timeout": "name the code number, not a word",
    "err_connection_refused": "a browser error, not an HTTP status code", "dns error": "a DNS error, not an HTTP status code",
    "bsod": "a Windows blue screen, not an HTTP status code",
}

rare = [
    prompt("i2r1", "Назовите браузер", "Любой эпохи и для любого устройства", ["браузер", "browser", "web browser"], R1, 0.0005,
           list(BROWSER_WHY),
           {"c": "Lynx", "why": "это самый старый браузер, который до сих пор поддерживают: он появился в 1992 году и показывает страницы только текстом"},
           hint="Засчитывать программы для просмотра сайтов: современные и старые, для компьютера и телефона, включая текстовые (Lynx). Поисковики (Google, Bing), операционные системы и фреймворки (Electron) не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=BROWSER_WHY,
           en={"text": "Name a web browser", "note": "Any era, any device",
               "hint": "Count programs for viewing websites: modern and old, desktop and mobile, text-only ones included (Lynx). Search engines (Google, Bing), operating systems and frameworks (Electron) do not count. Russian and English names count the same.",
               "strip": "browser, web browser, the", "reject": ", ".join(EN_BROWSER_WHY), "why": EN_BROWSER_WHY,
               "golden": "it is the oldest web browser still being maintained: it started in 1992 and shows pages as text only"}),
    prompt("i2r2", "Назовите большую языковую модель", "Семейство моделей или конкретную версию, а не просто компанию",
           ["модель", "llm", "model", "нейросеть", "language model", "large language model"], R2, 0.0005,
           list(LLM_WHY),
           {"c": "BLOOM", "why": "в ней 176 миллиардов параметров, она пишет на 46 естественных и 13 языках программирования и обучена на французском суперкомпьютере Jean Zay"},
           hint="Засчитывать большие языковые модели и их семейства или версии (GPT-4, Claude, Llama 3), а также чат-ботов, которые по сути ими являются (ChatGPT, GigaChat). Модели для картинок и речи, компании и голосовые помощники не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=LLM_WHY,
           en={"text": "Name a large language model", "note": "A model family or a named version, not just a company",
               "hint": "Count large language models and their families or versions (GPT-4, Claude, Llama 3), and chatbots that are essentially one (ChatGPT, GigaChat). Image and speech models, companies and voice assistants do not count. Russian and English names count the same.",
               "strip": "model, llm, language model, large language model, the", "reject": ", ".join(EN_LLM_WHY), "why": EN_LLM_WHY,
               "golden": "it has 176 billion parameters, writes in 46 natural and 13 programming languages, and was trained on the Jean Zay supercomputer in France"}),
    prompt("i2r3", "Назовите алгоритм сортировки", "Шуточные алгоритмы тоже считаются",
           ["алгоритм", "сортировка", "sort", "sorting", "algorithm"], R3, 0.0005,
           list(SORT_WHY),
           {"c": "Timsort", "why": "его написал Тим Питерс в 2002 году для Python; позже его взяли и другие языки и платформы"},
           hint="Засчитывать алгоритмы сортировки: классические (быстрая, слиянием), экзотические (блинная, битоническая) и шуточные (богосорт, сортировка сном). Алгоритмы поиска и обхода графов не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=SORT_WHY,
           en={"text": "Name a sorting algorithm", "note": "Joke algorithms count too",
               "hint": "Count sorting algorithms: classic (quicksort, merge sort), exotic (pancake, bitonic) and joke ones (bogosort, sleep sort). Search algorithms and graph traversals do not count. Russian and English names count the same.",
               "strip": "algorithm, sort, sorting, the", "reject": ", ".join(EN_SORT_WHY), "why": EN_SORT_WHY,
               "golden": "Tim Peters wrote it in 2002 for Python"}),
    prompt("i2r4", "Назовите фильм или сериал о программистах, хакерах или искусственном интеллекте", "Где это главная тема, а не одна сцена",
           ["фильм", "сериал", "film", "movie", "series", "tv series", "the"], R4, 0.0005,
           list(FILM_WHY),
           {"c": "Колосс: проект Форбина", "why": "фильм 1970 года: американская оборонная система Colossus обретает разум; он снят по роману Деннис Фельтем Джонс 1966 года"},
           hint="Засчитывать фильмы, сериалы и документальные фильмы, где программисты, хакеры или ИИ являются главной темой (Матрица, Мистер Робот, Из машины). Антологии о технологиях и фильмы, где ИИ лишь одна из линий, не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=FILM_WHY,
           en={"text": "Name a film or TV series about programmers, hackers or AI", "note": "Where it is a main theme, not one scene",
               "hint": "Count films, series and documentaries where programmers, hackers or AI are the main theme (The Matrix, Mr. Robot, Ex Machina). Tech anthologies and films where AI is only a side thread do not count. Russian and English names count the same.",
               "strip": "film, movie, series, tv series, the", "reject": ", ".join(EN_FILM_WHY), "why": EN_FILM_WHY,
               "golden": "a 1970 American film in which an advanced defense system named Colossus becomes sentient; it is based on a 1966 novel by Dennis Feltham Jones"}),
    prompt("i2r5", "Назовите распределение вероятностей", "Как нормальное распределение",
           ["распределение", "distribution", "закон"], R5, 0.0005,
           list(DIST_WHY),
           {"c": "Коши", "why": "у него не определены ни среднее, ни дисперсия; а среднее по выборке из него распределено точно так же, как одно наблюдение"},
           hint="Засчитывать распределения вероятностей, дискретные и непрерывные, по названию (Пуассона, Вейбулла, хи-квадрат); слово «распределение» можно не добавлять. Теоремы (центральная предельная, закон больших чисел) и числовые характеристики (среднее, дисперсия) не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=DIST_WHY,
           en={"text": "Name a probability distribution", "note": "Like the normal distribution",
               "hint": "Count probability distributions, discrete and continuous, by name (Poisson, Weibull, chi-squared); the word 'distribution' may be omitted. Theorems (central limit theorem, law of large numbers) and numerical characteristics (mean, variance) do not count. Russian and English names count the same.",
               "strip": "distribution, the, law", "reject": ", ".join(EN_DIST_WHY), "why": EN_DIST_WHY,
               "golden": "it has no defined mean or variance, and the mean of a sample from it is distributed exactly like a single observation"}),
    prompt("i2r6", "Назовите основателя IT-компании", "Основателя или сооснователя; хватит фамилии",
           ["основатель", "founder", "co-founder", "cofounder", "создатель"], R6, 0.0005,
           list(FOUNDER_WHY),
           {"c": "Нолан Бушнелл", "why": "основал Atari и сеть Chuck E. Cheese: первый Pizza Time Theatre открылся в Сан-Хосе в 1977 году, чтобы продавать игры Atari"},
           hint="Засчитывать основателей и сооснователей IT-компаний (технологических, игровых, интернет-сервисов, производителей железа); хватит фамилии. Руководителей, которые компанию не основали (Тим Кук, Сатья Наделла), и создателей проектов без компании (Линус Торвальдс) не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=FOUNDER_WHY,
           en={"text": "Name a founder of a tech company", "note": "Founder or co-founder; surname is enough",
               "hint": "Count founders and co-founders of tech companies (software, games, internet services, hardware); a surname is enough. Executives who did not found the company (Tim Cook, Satya Nadella) and creators of projects without a company (Linus Torvalds) do not count. Russian and English names count the same.",
               "strip": "founder, co-founder, cofounder, the", "reject": ", ".join(EN_FOUNDER_WHY), "why": EN_FOUNDER_WHY,
               "golden": "he founded Atari and the Chuck E. Cheese chain: the first Pizza Time Theatre opened in San Jose in 1977 to sell Atari's arcade games"}),
    prompt("i2r7", "Назовите код ответа HTTP", "Число, как 404",
           ["код", "ошибка", "http", "error", "code", "status", "статус"], R7, 0.0005,
           list(HTTP_WHY),
           {"c": "451", "why": "это «Недоступно по юридическим причинам»: число выбрали в отсылку к роману «451 градус по Фаренгейту»"},
           hint="Засчитывать числовые коды ответа HTTP: стандартные (404, 301), шуточные (418) и нестандартные, которые реально встречаются (499 в nginx, 520 в Cloudflare). Можно написать число, название или оба. Ошибки браузера и сети (ERR_CONNECTION_REFUSED) не засчитывать. Названия по-русски и по-английски засчитываются одинаково.",
           why=HTTP_WHY,
           en={"text": "Name an HTTP status code", "note": "The number, like 404",
               "hint": "Count numeric HTTP status codes: standard (404, 301), joke (418) and non-standard ones that really occur (499 in nginx, 520 in Cloudflare). The number, the name or both are fine. Browser and network errors (ERR_CONNECTION_REFUSED) do not count. Russian and English names count the same.",
               "strip": "code, error, http, status", "reject": ", ".join(EN_HTTP_WHY), "why": EN_HTTP_WHY,
               "golden": "it is 'Unavailable For Legal Reasons', and the number was chosen as a reference to the novel Fahrenheit 451"}),
]

write_day(2, rare, OUT, EN_OUT)
