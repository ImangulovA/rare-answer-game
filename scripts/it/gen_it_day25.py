"""Generate content/it/days/day25.json and content/it/en/day25_en.txt (IT Edition day 25 = 2027-01-25).

Usage (from the project folder):
    python scripts/it/gen_it_day25.py content/it/days/day25.json content/it/en/day25_en.txt
    python scripts/add_en.py content/it/days/day25.json content/it/en/day25_en.txt
    python scripts/it/verify_it_day.py content/it/days/day25.json

Prompts: content/it/candidates_days7-30.json, ids i25r1..i25r7 (r8x spares skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases.
Shares are eyeball estimates (unverified), as in the main game. Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i25r1 chatbot before ChatGPT ----------------
# Golden: en.wikipedia.org/wiki/PARRY (read 2026-12-31): "PARRY was a computer program ... written in 1972 by psychiatrist
# Kenneth Colby, then at Stanford University" that "attempted to simulate a person with paranoid schizophrenia"; it talked
# with ELIZA at the ICCC in 1972.
GOLDEN_R1 = ("PARRY", "программа 1972 года психиатра Кеннета Колби из Стэнфорда, которая имитировала человека с параноидной шизофренией; в 1972 году её свели в разговоре с ELIZA",
             "a 1972 program by psychiatrist Kenneth Colby at Stanford that simulated a person with paranoid schizophrenia; it was connected to ELIZA in a conversation in 1972")
R1 = """
ELIZA | элиза, элайза, eliza chatbot, eliza bot | 0.3 | ELIZA | eliza chatbot
Cleverbot | клевербот, клеверботу, clever bot | 0.1 | Cleverbot | clever bot
Tay | тэй, тай, microsoft tay, tay microsoft | 0.07 | Tay | microsoft tay
Mitsuku | мицуку, митсуку, kuki, куки | 0.03 | Mitsuku | kuki
A.L.I.C.E. | alice, алиса chatbot, alice chatbot, элис, a.l.i.c.e, alice bot | 0.04 | A.L.I.C.E. | alice, alice chatbot
SmarterChild | смартерчайлд, smarter child | 0.03 | SmarterChild | smarter child
Jabberwacky | джабберваки, jabber wacky | 0.015 | Jabberwacky |
Replika | реплика, replika ai | 0.05 | Replika | replika ai
Eugene Goostman | юджин густман, евгений густман, eugene gustman, женя густман | 0.035 | Eugene Goostman | eugene
Xiaoice | сяоайс, xiaobing, сяобин, xiao ice | 0.012 | Xiaoice | xiaobing, xiao ice
Evie | иви, evie ai | 0.002 | Evie |
Zo | зо, zo microsoft | 0.004 | Zo | zo microsoft
Meena | мина, meena google | 0.004 | Meena | google meena
BlenderBot | бленденбот, blenderbot, blender bot, блендербот | 0.006 | BlenderBot | blender bot
LaMDA | ламда, lamda google, lambda | 0.02 | LaMDA | lamda google
DialoGPT | диалогпт, dialo gpt | 0.002 | DialoGPT | dialo gpt
Rose | роуз, rose chatbot, suzette | 0.0012 | Rose | suzette
Jabberwock | | | |
Racter | рактер, рэктер, racter bot | 0.003 | Racter |
Parry | | | |
PARRY | парри, parry chatbot, parry colby, парри колби | 0.002 | PARRY | parry chatbot, parry colby
Albert One | albert, альберт | 0.0008 | Albert One | albert
Julia | джулия, julia chatbot, julia maas-neotek | 0.0012 | Julia | julia chatbot
Dr. Sbaitso | sbaitso, сбейтсо, dr sbaitso, доктор сбайтсо, доктор сбайтсо | 0.012 | Dr. Sbaitso | sbaitso, dr sbaitso
Elbot | элбот, el bot | 0.003 | Elbot |
Ultra Hal | ultra hal assistant, ультра хэл, hal assistant | 0.0012 | Ultra Hal | hal assistant
Ask Jeeves | jeeves, асc джив, мистер дживс, ask jeeves bot | 0.004 | Ask Jeeves | jeeves
Сбербот | | | |
Рамблер бот | | | |
Бот Max | | | |
Jacob | | | |
Quartz Bot | | | |
Hugging Face Chatbot | | | |
Dave | | | |
Chatterbot | | | |
Chatbot Hal | | | |
Max Headroom | | | |
Kuki | | | |
Anna IKEA | анна ikea, anna ikea, ikea anna, анна икеа, anna | 0.002 | Anna (IKEA) | anna ikea, ikea anna
Magic 8-Ball bot | | | |
Replika Luka | | | |
Woebot | вуботу, woebot, воубот | 0.002 | Woebot |
Wysa | вайса, wysa | 0.0008 | Wysa |
Ellie | элли, ellie darpa, ellie virtual human | 0.0006 | Ellie | ellie darpa
Bot Colby | | | |
IBM Deep Blue | | | |
Ask.com bot | | | |
MegaHAL | мегахал, mega hal | 0.0012 | MegaHAL | mega hal
Jabberbot | | | |
CleverScript | | | |
Eliza Doctor | doctor, доктор эliza, doctor script, доктор | 0.004 | DOCTOR (ELIZA script) | doctor, doctor script
Emacs Psychotherapist | emacs doctor, m-x doctor, emacs eliza, psychotherapist emacs | 0.002 | Emacs Psychotherapist | emacs doctor, m-x doctor
Chatbot GPT-2 | | | |
Rinna | ринна, rinna microsoft | 0.002 | Rinna | rinna microsoft
Cleverbot Jabberwacky | | | |
Alice Wonderland | | | |
Smartbot | | | |
Allo Duo | | | |
Mitsuku Kuki | | | |
ChatScript | чатскрипт, chat script | 0.0012 | ChatScript | chat script
Pandorabots | пандоработс, pandora bots | 0.0012 | Pandorabots | pandora bots
Program AB | | | |
Mondly | | | |
Kik bot | | | |
Telegram bot | | | |
Hi Eliza | | | |
"""
R1 = "\n".join(l for l in R1.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and l.count("|") >= 4)
ROWS1 = [
    ("siri", "это голосовой помощник, а не чат-бот", "a voice assistant, not a chatbot"),
    ("alexa", "это голосовой помощник, а не чат-бот", "a voice assistant, not a chatbot"),
    ("алиса", "это голосовой помощник, а не чат-бот", "alisa", "a voice assistant, not a chatbot"),
    ("cortana", "это голосовой помощник, а не чат-бот", "a voice assistant, not a chatbot"),
    ("chatgpt", "вышел в ноябре 2022 года, не раньше", "released in November 2022, not earlier"),
    ("gpt-4", "вышел в 2023 году, после ChatGPT", "gpt4", "released in 2023, after ChatGPT"),
    ("claude", "вышел в 2023 году, после ChatGPT", "released in 2023, after ChatGPT"),
    ("gemini", "вышел в 2023 году, после ChatGPT", "released in 2023, after ChatGPT"),
    ("bard", "вышел в 2023 году, после ChatGPT", "released in 2023, after ChatGPT"),
    ("grok", "вышел в 2023 году, после ChatGPT", "released in 2023, after ChatGPT"),
    ("чат-бот", "нужно назвать конкретного чат-бота", "chatbot", "name a specific chatbot"),
]

# ---------------- i25r2 person in AI/ML term ----------------
# Golden: en.wikipedia.org/wiki/Moravec%27s_paradox (read 2026-12-31): "This observation was articulated in the 1980s by
# Moravec, Rodney Brooks, Marvin Minsky, and others."
GOLDEN_R2 = ("Моравек", "парадокс Моравека: то, что людям даётся трудно (логика, шахматы), машинам проще, а то, что даётся легко (ходить, видеть), машинам тяжело; эту мысль в 1980-х сформулировали Ганс Моравек, Родни Брукс, Марвин Минский и другие",
             "Moravec's paradox: what is hard for people (logic, chess) is easier for machines, and what is easy (walking, seeing) is hard for machines; this was articulated in the 1980s by Moravec, Rodney Brooks, Marvin Minsky and others")
R2 = """
Тьюринг | turing, алан тьюринг, тест тьюринга, turing test, тьюринга, машина тьюринга, turing machine | 0.45 | Turing | alan turing, turing test, turing machine
Байес | bayes, томас байес, байесовский, bayesian, теорема байеса, naive bayes, наивный байес, bayes theorem | 0.1 | Bayes | bayesian, naive bayes, thomas bayes, bayes theorem
Маркова | markov, марков, марковская цепь, markov chain, скрытая марковская модель, hidden markov, hmm, цепи маркова | 0.06 | Markov | markov chain, hidden markov model, markov decision process
Гаусс | gauss, gaussian, гауссовский, гауссиан, гауссово распределение, gaussian process, gaussian mixture | 0.05 | Gauss | gaussian, gaussian process
Больцман | boltzmann, машина больцмана, boltzmann machine, больцмана | 0.012 | Boltzmann | boltzmann machine
Хопфилд | hopfield, сеть хопфилда, hopfield network, хопфилда | 0.025 | Hopfield | hopfield network
Розенблатт | rosenblatt, перцептрон розенблатта, rosenblatt perceptron, розенблатта | 0.02 | Rosenblatt | rosenblatt perceptron
Вапник | vapnik, vc dimension, vc-размерность | 0.006 | Vapnik | vapnik chervonenkis, vc dimension
Евклид | euclid, euclidean, евклидово расстояние, euclidean distance, евклидова | 0.012 | Euclid | euclidean, euclidean distance
Манхэттен | manhattan, манхэттенское расстояние, manhattan distance | 0.004 | Manhattan | manhattan distance
Минковский | minkowski, расстояние минковского, minkowski distance | 0.003 | Minkowski | minkowski distance
Махаланобис | mahalanobis, расстояние махаланобиса, mahalanobis distance | 0.003 | Mahalanobis | mahalanobis distance
Левенштейн | levenshtein, расстояние левенштейна, levenshtein distance | 0.012 | Levenshtein | levenshtein distance
Жаккар | jaccard, коэффициент жаккара, jaccard index, jaccard similarity | 0.004 | Jaccard | jaccard index
Хэмминг | hamming, расстояние хэмминга, hamming distance, код хэмминга | 0.008 | Hamming | hamming distance, hamming code
Колмогоров | kolmogorov, колмогоров, сложность колмогорова, kolmogorov complexity, колмогорова | 0.006 | Kolmogorov | kolmogorov complexity
Шеннон | shannon, клод шеннон, энтропия шеннона, shannon entropy, claude shannon | 0.012 | Shannon | claude shannon, shannon entropy
Кульбак | kullback, kl divergence, дивергенция кульбака, kullback-leibler, кульбака лейблера | 0.008 | Kullback | kullback leibler, kl divergence
Фишер | fisher, фишер, критерий фишера, fisher information, iris fisher | 0.004 | Fisher | fisher information
Пирсон | pearson, корреляция пирсона, pearson correlation | 0.008 | Pearson | pearson correlation
Спирмен | spearman, корреляция спирмена, spearman correlation | 0.003 | Spearman | spearman correlation
Стьюдент | student, t-тест, student t, распределение стьюдента, student's t | 0.003 | Student | student's t-test, student t
Лаплас | laplace, лапласиан, laplacian, laplace smoothing | 0.004 | Laplace | laplacian, laplace smoothing
Фурье | fourier, преобразование фурье, fourier transform, fft | 0.008 | Fourier | fourier transform
Ньютон | newton, метод ньютона, newton method | 0.004 | Newton | newton method
Ляпунов | lyapunov, ляпунова | 0.0008 | Lyapunov | lyapunov function
Фон Нейман | von neumann, нейман, архитектура фон неймана, фон неймана, neumann | 0.03 | von Neumann | von neumann architecture, neumann
Макс | | | |
Маккарти | mccarthy, джон маккарти, john mccarthy | 0.012 | McCarthy | john mccarthy
Минский | minsky, марвин минский, marvin minsky | 0.012 | Minsky | marvin minsky
Нильсен | nilsson | | | |
Дарвин | darwin, эволюционный алгоритм | | | |
Хебб | hebb, hebbian, правило хебба, hebbian learning, hebb rule | 0.012 | Hebb | hebbian learning, hebb rule
Мак-Каллок | mcculloch, mcculloch pitts, макаллок, маккаллок, mcculloch-pitts neuron, нейрон мак-каллока питтса | 0.006 | McCulloch | mcculloch pitts, mcculloch-pitts neuron
Питтс | pitts, питс | 0.002 | Pitts | walter pitts
Вейценбаум | weizenbaum, иозеф вейценбаум, joseph weizenbaum | 0.003 | Weizenbaum | joseph weizenbaum
Сёрл | searle, джон сёрл, китайская комната, chinese room, сёрла, серл | 0.015 | Searle | john searle, chinese room
Моравек | moravec, ганс моравек, парадокс моравека, moravec's paradox, moravec paradox | 0.002 | Moravec | hans moravec, moravec's paradox
Брукс | brooks, родни брукс, rodney brooks | 0.0012 | Brooks | rodney brooks
Асимов | asimov, айзек азимов, три закона робототехники, азимов, законы азимова | 0.03 | Asimov | isaac asimov, three laws of robotics
Чёрчилль | | | |
Чёрч | church, тезис чёрча, church-turing, чёрча тьюринга, alonzo church, тезис черча тьюринга, черч | 0.006 | Church | church turing thesis, alonzo church
Гёдель | godel, гёделя, godel, теорема гёделя, godel's incompleteness, гедель | 0.004 | Godel | godel's theorem, kurt godel
Бэббидж | babbage, бэббиджа, чарльз бэббидж, charles babbage | 0.002 | Babbage | charles babbage
Ада Лавлейс | lovelace, ada lovelace, лавлейс, ады лавлейс | 0.008 | Lovelace | ada lovelace
Нэш | nash, равновесие нэша, nash equilibrium | 0.004 | Nash | nash equilibrium
Беллман | bellman, уравнение беллмана, bellman equation | 0.004 | Bellman | bellman equation
Дейкстра | dijkstra, алгоритм дейкстры, dijkstra's algorithm, дейкстры | 0.012 | Dijkstra | dijkstra's algorithm
Флойд | floyd, флойд-уоршелл, floyd warshall | 0.0012 | Floyd | floyd warshall
Монте-Карло | monte carlo, монте карло, метод монте-карло, mcts, monte carlo tree search | 0.012 | Monte Carlo | monte carlo method, mcts
Гиббс | gibbs, сэмплирование по гиббсу, gibbs sampling | 0.003 | Gibbs | gibbs sampling
Метрополис | metropolis, metropolis hastings, метрополис-гастингс | 0.002 | Metropolis | metropolis hastings
Лагранж | lagrange, множители лагранжа, lagrange multipliers | 0.003 | Lagrange | lagrange multipliers
Лямбда Чёрч | | | |
Тихонов | tikhonov, регуляризация тихонова, tikhonov regularization | 0.002 | Tikhonov | tikhonov regularization
Рэндом | | | |
Оккам | occam, бритва оккама, occam's razor | 0.012 | Occam | occam's razor, ockham
Хаффман | huffman, код хаффмана, huffman coding | 0.003 | Huffman | huffman coding
Булев | boole, буль, булева алгебра, boolean, булевы, george boole | 0.012 | Boole | boolean, george boole
Хаксли | | | |
Тьюринг-Чёрч | | | |
Тринадцатый Эйлер | | | |
Эйлер | euler, эйлера, euler method | 0.003 | Euler | euler method
Коши | cauchy | 0.0008 | Cauchy | cauchy distribution
Вейвлет Хаар | haar, хаар, хаара, haar cascade, каскады хаара | 0.003 | Haar | haar cascade, haar wavelet
Витерби | viterbi, алгоритм витерби, viterbi algorithm | 0.003 | Viterbi | viterbi algorithm
Калман | kalman, фильтр калмана, kalman filter | 0.012 | Kalman | kalman filter
Вини | | | |
Ван Россум | | | |
Коэн | | | |
Уорд | | | |
"""
R2 = "\n".join(l for l in R2.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and l.count("|") >= 4)
ROWS2 = [
    ("chatgpt", "это продукт, а не человек", "a product, not a person"),
    ("alexa", "это имя продукта, а не человека из термина", "a product name, not a person in a term"),
    ("человек", "нужна конкретная фамилия", "person", "a specific surname is needed"),
    ("тест", "нужна конкретная фамилия", "test", "a specific surname is needed"),
]

# ---------------- i25r3 descriptive statistic ----------------
# Golden: en.wikipedia.org/wiki/Trimean (read 2026-12-31): "a measure of a probability distribution's central tendency
# defined as a weighted average of the distribution's quartiles"; "later popularized by statistician John Tukey in his
# 1977 book".
GOLDEN_R3 = ("Трёхсредняя", "мера центра распределения: взвешенное среднее квартилей (Q1 + 2*Q2 + Q3) / 4; её популяризировал Джон Тьюки в книге 1977 года",
             "a measure of the center of a distribution, a weighted average of the quartiles (Q1 + 2*Q2 + Q3) / 4, popularized by John Tukey in his 1977 book")
R3 = """
Среднее | mean, среднее арифметическое, average, arithmetic mean, средняя, среднее значение, avg | 0.4 | Mean | average, arithmetic mean, avg
Медиана | median, медиан, медианное значение | 0.2 | Median | median value
Мода | mode, модальное значение, модальное | 0.1 | Mode | modal value
Дисперсия | variance, var, вариация, дисперсия выборки | 0.07 | Variance | var, sample variance
Стандартное отклонение | standard deviation, std, сигма, среднеквадратическое отклонение, стандартное отклонение выборки, std dev, sd, ско, среднеквадратичное отклонение | 0.1 | Standard deviation | std, std dev, sd
Размах | range, диапазон, размах выборки | 0.04 | Range | spread
Квартиль | quartile, квартили, q1, q3 | 0.03 | Quartile | quartiles, q1, q3
Процентиль | percentile, перцентиль, процентили, перцентили | 0.02 | Percentile | percentiles
Межквартильный размах | iqr, interquartile range, интерквартильный размах, межквартильный интервал | 0.02 | Interquartile range | iqr
Минимум | min, минимальное значение, minimum | 0.03 | Minimum | min, minimum value
Максимум | max, максимальное значение, maximum | 0.03 | Maximum | max, maximum value
Корреляция | correlation, коэффициент корреляции, корреляция пирсона, pearson correlation | 0.03 | Correlation | correlation coefficient, pearson correlation
Ковариация | covariance, cov | 0.015 | Covariance | cov
Коэффициент вариации | coefficient of variation, cv, вариации коэффициент | 0.008 | Coefficient of variation | cv
Асимметрия | skewness, skew, коэффициент асимметрии | 0.01 | Skewness | skew
Эксцесс | kurtosis, куртозис, коэффициент эксцесса | 0.01 | Kurtosis |
Сумма | sum, total, итого, общая сумма | 0.012 | Sum | total
Количество | count, число наблюдений, n, объём выборки, размер выборки, sample size | 0.012 | Count | n, sample size
Среднее геометрическое | geometric mean, геометрическое среднее | 0.012 | Geometric mean |
Среднее гармоническое | harmonic mean, гармоническое среднее | 0.008 | Harmonic mean |
Среднее квадратичное | quadratic mean, rms, root mean square, среднеквадратичное, среднее квадратическое | 0.004 | Root mean square | rms, quadratic mean
Взвешенное среднее | weighted mean, weighted average, средневзвешенное | 0.008 | Weighted mean | weighted average
Усечённое среднее | trimmed mean, усеченное среднее, truncated mean | 0.003 | Trimmed mean | truncated mean
Винзоризованное среднее | winsorized mean, винзоризация | 0.0006 | Winsorized mean | winsorized
Трёхсредняя | trimean, тримин, трехсредняя, трёхсреднее, tukey trimean, трехсреднее | 0.002 | Trimean | tukey trimean
Среднее размаха | midrange, середина размаха, mid-range | 0.0008 | Midrange | mid-range
Срединное отклонение | median absolute deviation, mad, медианное абсолютное отклонение, среднее абсолютное отклонение, mean absolute deviation | 0.008 | Median absolute deviation | mad, mean absolute deviation
Стандартная ошибка | standard error, sem, se, стандартная ошибка среднего, ошибка среднего | 0.012 | Standard error | sem, se
Доверительный интервал | confidence interval, ci, ди | 0.012 | Confidence interval | ci
Z-оценка | z-score, z score, z-значение, стандартизованная оценка, z оценка | 0.006 | Z-score | z score, standard score
Ранг | rank, ранги | 0.004 | Rank | ranks
Частота | frequency, частоты, абсолютная частота | 0.012 | Frequency | absolute frequency
Относительная частота | relative frequency, доля, доли, proportion | 0.008 | Relative frequency | proportion
Накопленная частота | cumulative frequency, кумулятивная частота | 0.002 | Cumulative frequency |
Коэффициент детерминации | r squared, r2, r-квадрат, r^2, коэффициент детерминации r2, r квадрат | 0.01 | R-squared | r2, r^2, coefficient of determination
Коэффициент Джини | gini, gini coefficient, джини, индекс джини | 0.008 | Gini coefficient | gini, gini index
Энтропия | entropy, шеннона энтропия, entropy shannon | 0.006 | Entropy | shannon entropy
Среднее отклонение | | | |
Интерквартильный индекс | | | |
Децили | decile, децил, deciles | 0.004 | Decile | deciles
Квинтиль | quintile, квинтили, quintiles | 0.002 | Quintile | quintiles
Медиана выборки | | | |
Среднее абсолютное отклонение | | | |
Мода распределения | | | |
Выбросы | outlier, outliers, выброс | 0.006 | Outliers | outlier
Нормальность | | | |
Автокорреляция | autocorrelation, acf, автокорреляционная функция | 0.003 | Autocorrelation | acf
Коэффициент Спирмена | spearman correlation, спирмен, ранговая корреляция, spearman | 0.004 | Spearman correlation | spearman, rank correlation
Коэффициент Кендалла | kendall tau, кендалл, tau кендалла, kendall | 0.002 | Kendall tau | kendall
Коэффициент парной корреляции | | | |
Среднее значение и дисперсия | | | |
Моменты | moments, момент, moment, центральный момент, central moment | 0.002 | Moments | moment, central moment
Сводка из пяти чисел | five-number summary, five number summary, пятичисловая сводка | 0.003 | Five-number summary | five number summary
Boxplot | ящик с усами, box plot, боксплот, ящик с усами диаграмма | 0.004 | Boxplot | box plot, box and whisker
Хэмминг | | | |
Сумма квадратов | sum of squares, ss, сумма квадратов отклонений, sse, rss | 0.003 | Sum of squares | ss, sse, rss
RMSE | rmse, среднеквадратичная ошибка, корень из mse, root mean squared error | 0.006 | RMSE | root mean squared error
MAE | mae, средняя абсолютная ошибка, mean absolute error | 0.004 | MAE | mean absolute error
MSE | mse, среднеквадратическая ошибка, mean squared error | 0.004 | MSE | mean squared error
Среднее отклонение от медианы | | | |
Среднее по Винзору | | | |
Индекс Фишера | | | |
"""
R3 = "\n".join(l for l in R3.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and l.count("|") >= 4)
ROWS3 = [
    ("p value", "это результат проверки гипотезы, а не описательная статистика", "a hypothesis test result, not a descriptive statistic"),
    ("t-тест", "это критерий проверки гипотез, а не описательная статистика", "a hypothesis test, not a descriptive statistic"),
    ("регрессия", "это модель, а не описательная статистика", "regression", "a model, not a descriptive statistic"),
    ("статистика", "нужна конкретная описательная статистика", "statistic", "name a specific descriptive statistic"),
    ("гистограмма", "это график, а не число", "histogram", "a chart, not a number"),
]

# ---------------- i25r4 CI/CD or DevOps tool ----------------
# Golden: en.wikipedia.org/wiki/Jenkins_(software) (read 2026-12-31): "The Jenkins project was originally named Hudson.";
# Oracle "claimed the right to the name and applied for a trademark in December 2010"; a community vote on 29 January 2011
# created Jenkins.
GOLDEN_R4 = ("Hudson", "первое имя Jenkins: проект назывался Hudson, пока Oracle в декабре 2010 года не заявил права на название и не подал на торговую марку, после чего 29 января 2011 года сообщество проголосовало за новое имя",
             "the first name of Jenkins: the project was called Hudson until Oracle claimed the name and applied for a trademark in December 2010, after which a community vote on 29 January 2011 created Jenkins")
R4 = """
Docker | докер, docker engine, docker desktop, docker compose, докер компоуз | 0.9 | Docker | docker engine, docker desktop, docker compose
Jenkins | дженкинс, дженкинс ci | 0.2 | Jenkins | jenkins ci
Kubernetes | кубернетес, k8s, кубер, куб, к8с, kubernets, кубернетис | 0.2 | Kubernetes | k8s, kube
GitHub Actions | гитхаб экшнс, github actions, gh actions, экшны, гитхаб actions, actions | 0.15 | GitHub Actions | gh actions, actions
GitLab CI | гитлаб ci, gitlab ci/cd, gitlab, gitlab runner, гитлаб, gitlab pipelines | 0.15 | GitLab CI | gitlab, gitlab ci/cd, gitlab runner
Terraform | терраформ, тераформ, hashicorp terraform, terraform cloud | 0.1 | Terraform | hashicorp terraform
Ansible | ансибл, ансибль, red hat ansible, ansible playbook | 0.1 | Ansible | red hat ansible
CircleCI | серклси, circle ci, серкл си ай, circleci | 0.045 | CircleCI | circle ci
Travis CI | трэвис, travis, travis ci, трэвис си ай, тревис | 0.04 | Travis CI | travis
TeamCity | тимсити, team city, jetbrains teamcity | 0.04 | TeamCity | team city
Bamboo | бамбу, atlassian bamboo, бамбук | 0.015 | Bamboo | atlassian bamboo
Azure DevOps | azure pipelines, азур девопс, azure devops services, tfs, vsts, visual studio team services | 0.04 | Azure DevOps | azure pipelines, tfs, vsts
Argo CD | argocd, арго cd, argo, арго, argo cd gitops | 0.03 | Argo CD | argocd, argo
Flux | flux cd, флакс, fluxcd, flux cd gitops | 0.008 | Flux | flux cd, fluxcd
Helm | хелм, helm charts, helm chart | 0.04 | Helm | helm chart, helm charts
Puppet | паппет, папет | 0.04 | Puppet |
Chef | шеф, chef infra, chef software | 0.035 | Chef | chef infra
SaltStack | солтстек, salt, соль, salt stack, saltstack project | 0.012 | SaltStack | salt, salt stack
Vagrant | вагрант | 0.025 | Vagrant |
Packer | пакер, hashicorp packer | 0.008 | Packer | hashicorp packer
Prometheus | прометей, прометеус, prometheus monitoring | 0.04 | Prometheus |
Grafana | графана, grafana dashboards | 0.04 | Grafana |
Nagios | нагиос, нагиоз | 0.012 | Nagios |
Zabbix | заббикс, забикс | 0.025 | Zabbix |
Datadog | датадог, дата дог, datadog apm | 0.015 | Datadog | data dog
ELK | elk stack, elasticsearch, elastic stack, elk, логстеш, logstash, kibana, кибана, эластик | 0.03 | ELK Stack | elasticsearch, elastic stack, logstash, kibana
Splunk | сплунк, splunk enterprise | 0.008 | Splunk |
New Relic | нью релик, new relic apm, newrelic | 0.006 | New Relic | newrelic
Sentry | сентри, sentry io, sentry.io | 0.012 | Sentry | sentry.io
SonarQube | сонаркуб, sonar, сонар, sonarcloud, sonar qube | 0.025 | SonarQube | sonar, sonarcloud
Nexus | нексус, sonatype nexus, nexus repository | 0.012 | Nexus | sonatype nexus, nexus repository
Artifactory | артифактори, jfrog artifactory, jfrog | 0.012 | Artifactory | jfrog artifactory, jfrog
Maven | мавен, apache maven | 0.015 | Maven | apache maven
Gradle | грейдл, градл, gradle build | 0.012 | Gradle |
Make | мейк, makefile, make file, gnu make | 0.008 | Make | makefile, gnu make
Bazel | базел, bazel build, google bazel | 0.004 | Bazel | bazel build
npm | нпм, node package manager, npm scripts | 0.006 | npm | node package manager
Webpack | вебпак, веб пак, webpack bundler | 0.003 | Webpack |
Spinnaker | спиннакер | 0.0025 | Spinnaker |
Tekton | тектон, tekton pipelines | 0.0015 | Tekton | tekton pipelines
Drone | дрон, drone ci, drone.io | 0.004 | Drone CI | drone, drone.io
Buildkite | билдкайт, build kite | 0.003 | Buildkite | build kite
Concourse | конкорс, concourse ci | 0.002 | Concourse CI | concourse
GoCD | го сд, go cd, thoughtworks go | 0.0025 | GoCD | go cd
Codefresh | кодфреш, code fresh | 0.0012 | Codefresh | code fresh
Harness | харнесс, harness.io, harness ci | 0.002 | Harness | harness.io
Octopus Deploy | октопус деплой, octopus, октопус | 0.004 | Octopus Deploy | octopus
CruiseControl | круиз контрол, cruise control, cruisecontrol, cruisecontrol.net | 0.002 | CruiseControl | cruise control
Hudson | хадсон, hudson ci, hudson jenkins | 0.002 | Hudson | hudson ci
Buildbot | билдбот, build bot | 0.002 | Buildbot | build bot
AWS CodePipeline | codepipeline, aws codepipeline, codebuild, aws codebuild, aws codedeploy, codedeploy | 0.008 | AWS CodePipeline | codepipeline, codebuild, codedeploy
Google Cloud Build | cloud build, gcb, google cloud build gcp | 0.004 | Google Cloud Build | cloud build
Bitbucket Pipelines | bitbucket, битбакет, bitbucket ci | 0.01 | Bitbucket Pipelines | bitbucket
Jira | джира, jira software | 0.012 | Jira | jira software
Nginx | нгинкс, энджинкс, engine x, нжинкс | 0.008 | nginx | engine x
Vault | волт, hashicorp vault, vault hashicorp | 0.008 | Vault | hashicorp vault
Consul | консул, hashicorp consul | 0.004 | Consul | hashicorp consul
Nomad | номад, hashicorp nomad | 0.003 | Nomad | hashicorp nomad
Pulumi | пулуми, пулюми | 0.006 | Pulumi |
CloudFormation | клауд формейшн, cloudformation, aws cloudformation, cfn | 0.012 | CloudFormation | aws cloudformation, cfn
Crossplane | кроссплейн, crossplane io | 0.001 | Crossplane |
OpenShift | опеншифт, red hat openshift, okd | 0.012 | OpenShift | red hat openshift, okd
Rancher | ранчер, rancher k3s, k3s | 0.008 | Rancher | k3s
Docker Swarm | сворм, докер сворм, swarm, docker swarm mode | 0.012 | Docker Swarm | swarm
Podman | подман | 0.012 | Podman |
Skaffold | скаффолд | 0.0012 | Skaffold |
Tilt | тилт, tilt dev | 0.0012 | Tilt | tilt dev
Kustomize | кастомайз, kustomize k8s | 0.004 | Kustomize |
Istio | истио, istio mesh, service mesh istio | 0.006 | Istio | istio mesh
Linkerd | линкерд | 0.001 | Linkerd |
Trivy | триви, trivy scanner | 0.003 | Trivy | trivy scanner
Snyk | снайк, снык | 0.006 | Snyk |
Checkmarx | чекмаркс | 0.0012 | Checkmarx |
OWASP ZAP | zap, зап, owasp zap proxy, zed attack proxy | 0.003 | OWASP ZAP | zap, zed attack proxy
Selenium | селениум, селен, selenium webdriver, selenium grid | 0.025 | Selenium | selenium webdriver
Cypress | сайпресс, cypress io | 0.006 | Cypress |
Playwright | плейрайт, playwright test | 0.004 | Playwright |
JUnit | джейюнит, юнит, j unit | 0.008 | JUnit | j unit
pytest | пайтест, питест, py.test | 0.008 | pytest | py.test
JMeter | джеймитер, jmeter apache, apache jmeter | 0.012 | JMeter | apache jmeter
Gatling | гатлинг | 0.002 | Gatling |
k6 | к6, k6 grafana | 0.003 | k6 | grafana k6
Locust | локаст, locust.io | 0.003 | Locust | locust.io
Postman | постман, newman | 0.012 | Postman | newman
Swagger | свагер, swagger ui, openapi | 0.006 | Swagger | swagger ui, openapi
PagerDuty | пейджердьюти, pager duty | 0.003 | PagerDuty | pager duty
Opsgenie | опсджини, ops genie | 0.0012 | Opsgenie | ops genie
Fluentd | флюэнтди, fluentd logs, fluent bit, fluentbit | 0.002 | Fluentd | fluent bit, fluentbit
Loki | локи, grafana loki | 0.002 | Loki | grafana loki
Jaeger | егер, джейгер, jaeger tracing | 0.002 | Jaeger | jaeger tracing
OpenTelemetry | otel, опентелеметри, open telemetry | 0.003 | OpenTelemetry | otel, open telemetry
Dependabot | депендабот, dependabot github | 0.004 | Dependabot |
Renovate | реновейт, renovate bot | 0.001 | Renovate | renovate bot
Husky | хаски, husky git hooks | 0.0012 | Husky | husky git hooks
pre-commit | pre commit, пре-коммит, precommit | 0.003 | pre-commit | pre commit
Git | гит | 0.01 | Git |
"""
R4 = "\n".join(l for l in R4.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and l.count("|") >= 4 and not l.startswith(("Git |", "Jira |", "Nginx |", "Swagger |", "Postman |")))
ROWS4 = [
    ("python", "это язык программирования, а не инструмент CI/CD", "a programming language, not a CI/CD tool"),
    ("linux", "это операционная система, а не инструмент CI/CD", "an operating system, not a CI/CD tool"),
    ("scrum", "это методология, а не инструмент", "a methodology, not a tool"),
    ("devops", "нужен конкретный инструмент", "a specific tool is needed"),
    ("ci/cd", "нужен конкретный инструмент", "ci cd", "a specific tool is needed"),
    ("инструмент", "нужен конкретный инструмент", "tool", "a specific tool is needed"),
]

# ---------------- i25r5 city with big tech company HQ ----------------
# Golden: en.wikipedia.org/wiki/Armonk,_New_York (read 2026-12-31): "The corporate headquarters of IBM are located in
# Armonk." It is a hamlet in the town of North Castle, Westchester County, New York (population 4,495 at the 2020 census).
GOLDEN_R5 = ("Армонк", "небольшой населённый пункт (хамлет) в штате Нью-Йорк, в округе Уэстчестер, с населением около 4,5 тысячи человек по переписи 2020 года; здесь штаб-квартира IBM",
             "a small hamlet in Westchester County, New York, with a population of about 4,500 at the 2020 census; the corporate headquarters of IBM are here")
R5 = """
Купертино | cupertino, купертино калифорния | 0.8 | Cupertino | cupertino california
Маунтин-Вью | mountain view, маунтин вью, маунтин-вью, mountain view california | 0.2 | Mountain View | mountain view california
Редмонд | redmond, редмонд вашингтон | 0.18 | Redmond | redmond washington
Сиэтл | seattle, сиетл, сиэтл вашингтон | 0.1 | Seattle | seattle washington
Менло-Парк | menlo park, менло парк | 0.06 | Menlo Park | menlo park california
Пало-Альто | palo alto, пало альто | 0.06 | Palo Alto | palo alto california
Санта-Клара | santa clara, санта клара | 0.05 | Santa Clara | santa clara california
Сан-Франциско | san francisco, сан франциско, сан-франциско калифорния, sf | 0.05 | San Francisco | sf, san francisco california
Сан-Хосе | san jose, сан хосе, san josé | 0.03 | San Jose | san josé, san jose california
Остин | austin, остин техас | 0.025 | Austin | austin texas
Сьюннивейл | sunnyvale, саннивейл, саннивэйл, сани вейл | 0.012 | Sunnyvale | sunnyvale california
Редвуд-Сити | redwood city, редвуд сити | 0.012 | Redwood City | redwood city california
Лос-Гатос | los gatos, лос гатос | 0.012 | Los Gatos | los gatos california
Армонк | armonk, армонк нью-йорк | 0.002 | Armonk | armonk new york
Нью-Йорк | new york, нью йорк, нью-йорк сити, nyc, new york city | 0.012 | New York | new york city, nyc
Бостон | boston, бостон массачусетс | 0.008 | Boston | boston massachusetts
Кембридж | cambridge, кембридж массачусетс | 0.004 | Cambridge | cambridge massachusetts
Чикаго | chicago, чикаго иллинойс | 0.006 | Chicago | chicago illinois
Раунд-Рок | round rock, раунд рок | 0.008 | Round Rock | round rock texas
Хьюстон | houston, хьюстон техас | 0.005 | Houston | houston texas
Даллас | dallas, даллас техас | 0.004 | Dallas | dallas texas
Плано | plano, плэно | 0.003 | Plano | plano texas
Редвуд-Шорс | redwood shores, редвуд шорс | 0.008 | Redwood Shores | redwood shores california
Сан-Матео | san mateo, сан матео | 0.006 | San Mateo | san mateo california
Милпитас | milpitas, милпитас калифорния | 0.003 | Milpitas | milpitas california
Фремонт | fremont, фримонт | 0.003 | Fremont | fremont california
Сан-Рамон | san ramon, сан рамон | 0.0015 | San Ramon | san ramon california
Пасадена | pasadena, пасадина | 0.0012 | Pasadena | pasadena california
Лос-Анджелес | los angeles, лос анджелес, la, лос-анджелес калифорния | 0.006 | Los Angeles | la, los angeles california
Сан-Диего | san diego, сан диего | 0.012 | San Diego | san diego california
Бивертон | beaverton, бивертон | 0.0008 | Beaverton | beaverton oregon
Хиллсборо | hillsboro, хиллсборо орегон | 0.0015 | Hillsboro | hillsboro oregon
Портленд | portland, портленд орегон | 0.003 | Portland | portland oregon
Бойсе | boise, бойсе айдахо, бойс | 0.0012 | Boise | boise idaho
Атланта | atlanta, атланта джорджия | 0.004 | Atlanta | atlanta georgia
Роли | raleigh, ралей, роли северная каролина | 0.003 | Raleigh | raleigh north carolina
Дарем | durham, дарем северная каролина | 0.0008 | Durham | durham north carolina
Роли-Дарем | | | |
Лондон | london, лондон англия | 0.012 | London | london england
Кембридж Англия | | | |
Дублин | dublin, дублин ирландия | 0.02 | Dublin | dublin ireland
Берлин | berlin, берлин германия | 0.008 | Berlin | berlin germany
Мюнхен | munich, мюнхен германия, münchen | 0.008 | Munich | münchen
Вальдорф | walldorf, вальдорф германия | 0.012 | Walldorf | walldorf germany
Париж | paris, париж франция | 0.006 | Paris | paris france
Амстердам | amsterdam, амстердам нидерланды | 0.004 | Amsterdam | amsterdam netherlands
Эйндховен | eindhoven, эйндховен нидерланды | 0.003 | Eindhoven | eindhoven netherlands
Хельсинки | helsinki, хельсинки финляндия | 0.006 | Helsinki | helsinki finland
Эспоо | espoo, эспоо финляндия | 0.012 | Espoo | espoo finland
Стокгольм | stockholm, стокгольм швеция | 0.006 | Stockholm | stockholm sweden
Тель-Авив | tel aviv, тель авив | 0.004 | Tel Aviv | tel aviv israel
Хайфа | haifa, хайфа израиль | 0.002 | Haifa | haifa israel
Москва | moscow, москва россия | 0.02 | Moscow | moscow russia
Санкт-Петербург | saint petersburg, санкт петербург, питер, st petersburg, спб | 0.008 | Saint Petersburg | st petersburg, spb
Киев | kyiv, kiev, киев украина | 0.006 | Kyiv | kiev
Минск | minsk, минск беларусь | 0.006 | Minsk | minsk belarus
Новосибирск | novosibirsk, новосибирск россия | 0.003 | Novosibirsk | novosibirsk russia
Лидс | | | |
Токио | tokyo, токио япония | 0.04 | Tokyo | tokyo japan
Киото | kyoto, киото япония | 0.025 | Kyoto | kyoto japan
Осака | osaka, осака япония | 0.006 | Osaka | osaka japan
Йокогама | yokohama, йокогама япония | 0.003 | Yokohama | yokohama japan
Сеул | seoul, сеул корея | 0.015 | Seoul | seoul korea
Сувон | suwon, сувон корея | 0.025 | Suwon | suwon korea
Пангё | pangyo, пангё корея, пангио | 0.002 | Pangyo | pangyo korea
Пекин | beijing, пекин китай | 0.04 | Beijing | beijing china
Шэньчжэнь | shenzhen, шэньчжэнь китай, шеньжень | 0.05 | Shenzhen | shenzhen china
Ханчжоу | hangzhou, ханчжоу китай | 0.04 | Hangzhou | hangzhou china
Шанхай | shanghai, шанхай китай | 0.012 | Shanghai | shanghai china
Гонконг | hong kong, гонконг китай | 0.004 | Hong Kong | hongkong
Тайбэй | taipei, тайбэй тайвань, тайпей | 0.008 | Taipei | taipei taiwan
Синьчжу | hsinchu, синьчжу тайвань | 0.012 | Hsinchu | hsinchu taiwan
Сингапур | singapore, сингапур | 0.012 | Singapore |
Бангалор | bangalore, бангалор индия, бенгалуру, bengaluru | 0.025 | Bangalore | bengaluru
Хайдарабад | hyderabad, хайдарабад индия, хидерабад | 0.012 | Hyderabad | hyderabad india
Пуна | pune, пуна индия | 0.004 | Pune | pune india
Мумбаи | mumbai, мумбаи индия, бомбей | 0.004 | Mumbai | mumbai india
Гургаон | gurgaon, гургаон индия, gurugram, гуруграм | 0.002 | Gurugram | gurgaon
Ченнаи | chennai, ченнаи индия | 0.0015 | Chennai | chennai india
Сидней | sydney, сидней австралия | 0.003 | Sydney | sydney australia
Торонто | toronto, торонто канада | 0.004 | Toronto | toronto canada
Ватерлоо | waterloo, ватерлоо канада | 0.012 | Waterloo | waterloo ontario
Оттава | ottawa, оттава канада | 0.002 | Ottawa | ottawa canada
Дубай | dubai, дубай оаэ | 0.002 | Dubai | dubai uae
Сан-Паулу | sao paulo, сан паулу, são paulo | 0.002 | Sao Paulo | são paulo
Ла-Холья | | | |
Рестон | | | |
Бетесда | | | |
Блумфилд-Хиллс | | | |
Редвуд | | | |
Лейк-Форест | | | |
"""
R5 = "\n".join(l for l in R5.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and l.count("|") >= 4)
ROWS5 = [
    ("кремниевая долина", "это регион, а не город", "silicon valley", "a region, not a city"),
    ("калифорния", "это штат, а не город", "california", "a state, not a city"),
    ("сша", "это страна, а не город", "usa", "a country, not a city"),
    ("китай", "это страна, а не город", "china", "a country, not a city"),
    ("штаб-квартира", "нужно назвать город", "headquarters", "name a city"),
    ("город", "нужно назвать конкретный город", "city", "name a specific city"),
]

# ---------------- i25r6 networking device ----------------
# Golden: en.wikipedia.org/wiki/Unidirectional_network (read 2026-12-31): "A data diode is a network appliance to implement
# a unidirectional network."; it is used between networks of differing security classifications; "The Nuclear Regulatory
# Commission (NRC) now mandates the use of data diodes."
GOLDEN_R6 = ("Диод данных", "сетевое устройство, которое пропускает данные только в одну сторону и ставится между сетями разного уровня секретности; требование использовать диоды данных, как отмечено в статье, ввела американская Комиссия по ядерному регулированию (NRC)",
             "a network appliance that passes data in one direction only, placed between networks of different security classification; the article notes that the US Nuclear Regulatory Commission (NRC) now mandates data diodes")
R6 = """
Маршрутизатор | router, роутер, рутер, маршрутизатор wi-fi, wifi роутер, вайфай роутер, wi-fi роутер, wi-fi router, wifi router | 0.4 | Router | wifi router, wi-fi router, wireless router
Коммутатор | switch, свитч, сетевой коммутатор, network switch, свич | 0.25 | Switch | network switch, ethernet switch
Модем | modem, adsl модем, dsl модем, кабельный модем, cable modem | 0.12 | Modem | cable modem, dsl modem
Хаб | hub, концентратор, network hub, ethernet hub, ханб | 0.07 | Hub | network hub, ethernet hub
Точка доступа | access point, wap, ap, wi-fi точка доступа, wifi точка доступа, wireless access point, вайфай точка доступа | 0.04 | Access point | wap, wireless access point, ap
Мост | bridge, network bridge, сетевой мост | 0.012 | Bridge | network bridge
Репитер | repeater, повторитель, усилитель сигнала, wi-fi репитер, ретранслятор, extender, wifi repeater | 0.02 | Repeater | extender, wifi extender, range extender
Шлюз | gateway, сетевой шлюз, default gateway, интернет шлюз | 0.03 | Gateway | network gateway
Межсетевой экран | firewall, файервол, брандмауэр, фаервол, файрвол, firewall appliance, сетевой экран | 0.04 | Firewall | firewall appliance
Балансировщик нагрузки | load balancer, балансировщик, лоад балансер, балансер | 0.012 | Load balancer | balancer
Сетевая карта | network card, nic, сетевой адаптер, ethernet адаптер, network adapter, lan карта, сетевуха | 0.04 | Network card | nic, network adapter, ethernet adapter
Wi-Fi адаптер | wifi adapter, wi-fi adapter, wi fi адаптер, wifi адаптер, вайфай адаптер, wireless adapter | 0.012 | Wi-Fi adapter | wifi adapter, wireless adapter
Патч-панель | patch panel, патч панель, патчпанель | 0.01 | Patch panel |
Медиаконвертер | media converter, конвертер среды, оптический конвертер | 0.004 | Media converter |
Оптический терминал | ont, optical network terminal, onu, оптический модем, gpon терминал, gpon ont, оптический роутер | 0.012 | Optical network terminal | ont, onu
Прокси-сервер | proxy, прокси, proxy server, прокси сервер | 0.012 | Proxy server | proxy
Powerline-адаптер | powerline, powerline adapter, powerline адаптер, plc адаптер, homeplug | 0.003 | Powerline adapter | powerline, homeplug
Mesh-система | mesh, mesh wi-fi, меш система, mesh wifi, меш, mesh router | 0.012 | Mesh system | mesh, mesh wifi, mesh router
Сетевое хранилище | nas, network attached storage, сетевое хранилище nas | 0.008 | NAS | network attached storage
Принт-сервер | print server, принтсервер | 0.003 | Print server |
VoIP-шлюз | voip gateway, voip шлюз, ata, аналоговый телефонный адаптер, sip шлюз | 0.002 | VoIP gateway | ata, sip gateway
Терминальный сервер | | | |
DSLAM | дслам, dslam мультиплексор | 0.0025 | DSLAM |
Мультиплексор | multiplexer, mux, мультиплексор | 0.003 | Multiplexer | mux
Трансивер | transceiver, sfp, sfp модуль, sfp трансивер, qsfp | 0.008 | Transceiver | sfp, sfp module, qsfp
Сетевой тестер | cable tester, lan тестер, кабельный тестер, тестер кабеля, lan tester | 0.004 | Cable tester | lan tester
Кроссовая панель | | | |
Диод данных | data diode, дата диод, однонаправленный шлюз, unidirectional gateway, диод данных, односторонний шлюз | 0.002 | Data diode | unidirectional gateway
Sniffer | сниффер, packet sniffer, анализатор трафика, снифер, network analyzer, анализатор пакетов | 0.003 | Network sniffer | packet sniffer, network analyzer
Network tap | tap, сетевой тап, network tap, ответвитель, тап, span порт | 0.002 | Network tap | tap
Honeypot | ханипот, хонипот, ловушка, honey pot | 0.002 | Honeypot | honey pot
IDS | ids, ips, система обнаружения вторжений, ips система, система предотвращения вторжений, idps, ids/ips | 0.008 | IDS/IPS | ids, ips, idps
VPN-концентратор | vpn concentrator, vpn шлюз, vpn gateway, впн шлюз, vpn appliance | 0.004 | VPN concentrator | vpn gateway
Контроллер Wi-Fi | wlc, wi-fi контроллер, wireless lan controller, wifi контроллер, wlan controller, wireless controller | 0.004 | Wireless LAN controller | wlc, wlan controller
Коммутатор уровня 3 | layer 3 switch, l3 коммутатор, l3 switch, коммутатор l3, коммутатор третьего уровня | 0.004 | Layer 3 switch | l3 switch
Ethernet-удлинитель | ethernet extender, lan extender, lan удлинитель, ethernet repeater, ethernet удлинитель | 0.0012 | Ethernet extender | lan extender
KVM-переключатель | kvm, kvm switch, квм, квм переключатель, квм свитч | 0.002 | KVM switch | kvm
PoE-инжектор | poe injector, poe, пое инжектор, poe-инжектор, poe адаптер, инжектор | 0.008 | PoE injector | poe, poe adapter
Сплиттер | splitter, dsl сплиттер, adsl сплиттер, дсл сплиттер | 0.004 | Splitter | dsl splitter, adsl splitter
Антенна | antenna, wi-fi антенна, wifi антенна, антенна wi-fi | 0.008 | Antenna | wifi antenna
Кабель | | | |
Терминатор | terminator, терминатор шины, network terminator, bnc терминатор | 0.0012 | Terminator | bnc terminator
Трансивер AUI | | | |
MAU | mau, медиа-блок доступа, medium attachment unit, media access unit | 0.0006 | MAU | medium attachment unit
Token Ring MSAU | msau, token ring hub | 0.0006 | MSAU | token ring hub
Сетевой фильтр | | | |
Радиомодем | radio modem, радио модем, радиомодем, радио-модем | 0.002 | Radio modem |
Спутниковый терминал | satellite terminal, vsat, vsat терминал, спутниковая тарелка, starlink terminal, starlink | 0.006 | Satellite terminal | vsat, starlink terminal
Роутер 4G | lte роутер, 4g роутер, lte router, 4g router, мобильный роутер, mobile router, 5g роутер, 5g router, мифи, mifi, мобильный wi-fi, портативный роутер, карманный роутер | 0.02 | LTE router | 4g router, mobile router, mifi, 5g router
ISDN-адаптер | isdn adapter, isdn терминальный адаптер, isdn ta, isdn modem | 0.0008 | ISDN adapter | isdn terminal adapter
Брандмауэр веб-приложений | waf, web application firewall, веб фаервол | 0.002 | Web application firewall | waf
CDN | cdn, сеть доставки контента, content delivery network | 0.002 | CDN node | cdn, content delivery network
ADSL-модем | | | |
Сервер доступа | access server, терминальный сервер доступа, ras, remote access server, nas сервер доступа | 0.0008 | Access server | remote access server
Маршрутизатор Cisco | cisco router, cisco, цисок, сиско, cisco маршрутизатор | 0.012 | Cisco router | cisco
Wake-on-LAN | | | |
"""
R6 = "\n".join(l for l in R6.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and l.count("|") >= 4 and not l.startswith(("Wake-on-LAN",)))
ROWS6 = [
    ("компьютер", "это конечное устройство, а не сетевое", "computer", "an end device, not a networking device"),
    ("сервер", "это конечное устройство, а не сетевое", "server", "an end device, not a networking device"),
    ("смартфон", "это конечное устройство, а не сетевое", "smartphone", "an end device, not a networking device"),
    ("кабель", "это среда передачи, а не устройство", "cable", "a transmission medium, not a device"),
    ("wi-fi", "это технология, а не устройство", "wifi", "a technology, not a device"),
    ("интернет", "это сеть, а не устройство", "internet", "a network, not a device"),
    ("устройство", "нужно назвать конкретное устройство", "device", "name a specific device"),
]

# ---------------- i25r7 chat slang abbreviation ----------------
# Golden: en.wikipedia.org/wiki/All_your_base_are_belong_to_us (read 2026-12-31): the phrase "first appeared on the
# European release of the 1991 Sega Mega Drive conversion of the 1989 Japanese arcade game" Zero Wing (the article also
# gives May 1992 in its history section, so no single year is claimed here).
GOLDEN_R7 = ("AYBABTU", "сокращение мема «All your base are belong to us»: эта корявая английская фраза впервые появилась в европейской версии Zero Wing для Sega Mega Drive, конверсии японской аркадной игры 1989 года",
             "short for the meme \"All your base are belong to us\": the broken English phrase first appeared in the European release of the Sega Mega Drive conversion of the 1989 Japanese arcade game Zero Wing")
R7 = """
LOL | лол, lol, laughing out loud, lool, loll | 0.35 | LOL | laughing out loud
OMG | омг, oh my god, oh my gosh, о боже, omfg | 0.1 | OMG | oh my god
BRB | брб, be right back, скоро вернусь | 0.06 | BRB | be right back
IMHO | имхо, in my humble opinion, imho, имхо | 0.06 | IMHO | in my humble opinion
BTW | кстати, by the way, btw, бтв | 0.05 | BTW | by the way
LMAO | лмао, laughing my ass off | 0.045 | LMAO | laughing my ass off
ROFL | рофл, rolling on the floor laughing, rofl | 0.04 | ROFL | rolling on the floor laughing
TL;DR | tldr, тлдр, tl dr, too long didn't read, too long didnt read, тл;др, слишком длинно не читал | 0.04 | TL;DR | tldr, too long didn't read
IDK | idk, i don't know, i dont know | 0.025 | IDK | i don't know
FYI | fyi, for your information, фии | 0.03 | FYI | for your information
AFK | афк, away from keyboard, away from keyboard afk | 0.04 | AFK | away from keyboard
GG | гг, good game, gg wp, ггвп | 0.04 | GG | good game
WP | вп, well played, wp | 0.012 | WP | well played
GLHF | glhf, good luck have fun, глхф | 0.012 | GLHF | good luck have fun
NSFW | нсфв, not safe for work | 0.015 | NSFW | not safe for work
FOMO | фомо, fear of missing out | 0.02 | FOMO | fear of missing out
YOLO | йоло, you only live once, yolo | 0.02 | YOLO | you only live once
TBH | tbh, to be honest, тбх | 0.015 | TBH | to be honest
SMH | smh, shaking my head | 0.01 | SMH | shaking my head
IRL | irl, in real life, в реальной жизни | 0.025 | IRL | in real life
DM | дм, direct message, личка, лс, лички | 0.012 | DM | direct message
PM | пм, private message, личное сообщение | 0.01 | PM | private message
FAQ | фак, faq, часто задаваемые вопросы, frequently asked questions | 0.015 | FAQ | frequently asked questions
ASAP | асап, as soon as possible, как можно скорее | 0.02 | ASAP | as soon as possible
DIY | диай, do it yourself, сделай сам | 0.008 | DIY | do it yourself
AMA | ама, ask me anything, спроси меня о чём угодно | 0.008 | AMA | ask me anything
ELI5 | eli5, explain like i'm five, объясни как пятилетнему, explain like im 5 | 0.006 | ELI5 | explain like i'm five
TIL | til, today i learned, сегодня узнал | 0.006 | TIL | today i learned
OP | оп, original poster, автор поста, топикстартер, тс | 0.015 | OP | original poster
IIRC | iirc, if i recall correctly, если я правильно помню | 0.003 | IIRC | if i recall correctly
AFAIK | afaik, as far as i know, насколько я знаю | 0.004 | AFAIK | as far as i know
FTW | ftw, for the win | 0.004 | FTW | for the win
WTF | втф, wtf, what the fuck, what the hell | 0.04 | WTF | what the fuck
ILY | ily, i love you | 0.003 | ILY | i love you
ICYMI | icymi, in case you missed it | 0.002 | ICYMI | in case you missed it
TMI | tmi, too much information | 0.003 | TMI | too much information
NVM | nvm, never mind, nevermind | 0.003 | NVM | never mind
THX | thx, thanks | 0.003 | THX | thanks
PLS | pls, plz, please | 0.004 | PLS | plz, please
NP | np, no problem, не проблема | 0.004 | NP | no problem
GTG | gtg, got to go, g2g | 0.003 | GTG | got to go, g2g
TTYL | ttyl, talk to you later | 0.002 | TTYL | talk to you later
BFF | бфф, best friends forever, лучшие друзья навсегда | 0.004 | BFF | best friends forever
JK | jk, just kidding | 0.004 | JK | just kidding
ROTFL | ротфл, rolling on the floor laughing out loud | | |
AYBABTU | aybabtu, all your base are belong to us, all your base, ваша база принадлежит нам, база ваша наша | 0.002 | AYBABTU | all your base are belong to us, all your base
LMGTFY | lmgtfy, let me google that for you, дай погуглю | 0.002 | LMGTFY | let me google that for you
WYSIWYG | wysiwyg, what you see is what you get, визивиг | 0.002 | WYSIWYG | what you see is what you get
YMMV | ymmv, your mileage may vary | 0.0012 | YMMV | your mileage may vary
IANAL | ianal, i am not a lawyer | 0.0012 | IANAL | i am not a lawyer
RTFM | rtfm, read the fine manual, read the manual, прочти мануал, прочти инструкцию | 0.006 | RTFM | read the manual, read the fine manual
STFU | stfu, shut the fuck up | 0.004 | STFU | shut the fuck up
KISS | kiss, keep it simple stupid, keep it simple | 0.003 | KISS | keep it simple stupid
DRY | dry, don't repeat yourself, не повторяйся | 0.002 | DRY | don't repeat yourself
YAGNI | yagni, you aren't gonna need it, тебе это не понадобится | 0.002 | YAGNI | you aren't gonna need it
PEBKAC | pebkac, problem exists between keyboard and chair, проблема между клавиатурой и стулом | 0.003 | PEBKAC | problem exists between keyboard and chair
ПЗДЦ | пздц, пиздец | 0.012 | PZDC |
ИМХО | | |
ЛОЛ | | |
СПС | спс, спасибо, спасибки, спасибо сокращённо | 0.03 | SPS | spasibo
ПЖЛСТ | пжлст, пожалуйста, плиз, пжста, пжл | 0.02 | PZHLST | pozhaluysta
ХЗ | хз, х.з., не знаю, хз сокращённо | 0.04 | HZ | hz
ИМО | имо, по моему мнению | 0.012 | IMO | in my opinion
ТС | | |
ЛС | | |
ИМХО2 | | |
Лол кек чебурек | кек, kek, лол кек, лол кек чебурек, чебурек | 0.012 | Kek | lol kek
Ржу не могу | ржунимагу, рнм, ржунимагу, ржу не магу | 0.012 | RNM | rzhunimagu
КМК | кмк, как мне кажется | 0.004 | KMK | as it seems to me
ИМХО ЩИТАЮ | | |
ЧСВ | чсв, чувство собственной важности | 0.003 | CHSV | sense of self-importance
ЧЯДНТ | чяднт, что я делаю не так | 0.002 | CHYADNT | what am i doing wrong
Нзч | нзч, не за что | 0.004 | NZCH | not at all
Сорян | сорри, сорян, sorry, sry, сорри, sry sorry | 0.012 | SRY | sorry
Ку | ку, привет, hi, hey, хай | 0.012 | HI | hi
Пока | | |
Бб | бб, bb, bye bye, bye | 0.012 | BB | bye bye
Нупонятно | | |
ИРЛ | | |
ЗЫ | зы, ps, p.s., post scriptum, постскриптум, п.с. | 0.012 | PS | p.s., post scriptum
ЕМНИП | емнип, если мне не изменяет память | 0.004 | EMNIP | if memory serves
ИМХО Пикабу | | |
"""
R7 = "\n".join(l for l in R7.splitlines() if l.strip() and not l.rstrip().endswith("| | | |") and l.count("|") >= 4 and not l.startswith(("ROTFL", "ROTFL |")) )
ROWS7 = [
    ("emoji", "это значки, а не сокращение", "эмодзи", "pictographs, not an abbreviation"),
    ("смайлик", "это значок, а не сокращение", "smiley", "a pictograph, not an abbreviation"),
    ("мем", "нужно сокращение, а не слово «мем»", "meme", "an abbreviation is needed, not the word meme"),
    ("сокращение", "нужно конкретное сокращение", "abbreviation", "name a specific abbreviation"),
]

rare = [
    P("i25r1", "Назовите чат-бота, появившегося до ChatGPT", "До ноября 2022 года, как ELIZA; голосовые помощники не считаются",
      "Name a chatbot released before ChatGPT", "Before November 2022, like ELIZA; voice assistants do not count",
      ["чат-бот", "чатбот", "бот", "программа", "помощник"], ["chatbot", "chat bot", "bot", "program", "assistant", "the", "a"], R1, ROWS1,
      "Засчитывать чат-ботов и программы для разговора на естественном языке, вышедших до ноября 2022 года (ELIZA, PARRY, Cleverbot, Tay, Replika). Голосовых помощников (Siri, Alexa, Cortana, Яндекс Алиса) не засчитывать. ChatGPT и боты, вышедшие после (Claude, Gemini, Bard), не засчитывать.",
      "Count chatbots and natural-language conversation programs released before November 2022 (ELIZA, PARRY, Cleverbot, Tay, Replika). Voice assistants (Siri, Alexa, Cortana, Yandex Alice) do not count. ChatGPT and bots released after it (Claude, Gemini, Bard) do not count.",
      GOLDEN_R1),
    P("i25r2", "Назовите человека, чьё имя входит в термин из ИИ или машинного обучения", "Достаточно фамилии, как Тьюринг (тест Тьюринга)",
      "Name a person whose name is part of a term in AI or machine learning", "Surname is enough, like Turing (Turing test)",
      ["человек", "учёный", "ученый", "фамилия", "имя"], ["person", "scientist", "surname", "name", "the", "a"], R2, ROWS2,
      "Засчитывать людей, чья фамилия входит в термин, закон, парадокс, сеть, тест или алгоритм из ИИ, машинного обучения и смежной математики (Тьюринг, Байес, Марков, Гаусс, Хопфилд, Моравек). Достаточно фамилии, имя и фамилия засчитываются так же. Людей, у которых нет термина с их именем, и вымышленных персонажей не засчитывать.",
      "Count people whose surname is part of a term, law, paradox, network, test or algorithm from AI, machine learning and related mathematics (Turing, Bayes, Markov, Gauss, Hopfield, Moravec). The surname is enough, full names count the same. People without a term named after them and fictional characters do not count.",
      GOLDEN_R2),
    P("i25r3", "Назовите описательную статистику", "Число, которое описывает данные, как медиана",
      "Name a descriptive statistic", "A number that summarizes data, like the median",
      ["статистика", "описательная статистика", "показатель", "метрика", "мера"], ["statistic", "descriptive statistic", "measure", "metric", "the", "a"], R3, ROWS3,
      "Засчитывать числовые показатели, которые описывают выборку или распределение: центра (среднее, медиана, мода), разброса (дисперсия, стандартное отклонение, размах), формы (асимметрия, эксцесс), связи (корреляция, ковариация) и положения (квартиль, процентиль). Критерии проверки гипотез, модели и графики не засчитывать.",
      "Count numerical measures that describe a sample or distribution: center (mean, median, mode), spread (variance, standard deviation, range), shape (skewness, kurtosis), association (correlation, covariance) and position (quartile, percentile). Hypothesis tests, models and charts do not count.",
      GOLDEN_R3),
    P("i25r4", "Назовите инструмент CI/CD или DevOps", "Как Jenkins или Docker",
      "Name a CI/CD or DevOps tool", "Like Jenkins or Docker",
      ["инструмент", "программа", "devops", "ci/cd", "утилита"], ["tool", "devops tool", "ci/cd tool", "software", "utility", "the", "a"], R4, ROWS4,
      "Засчитывать инструменты сборки, доставки, контейнеров, оркестрации, инфраструктуры как код, мониторинга и проверки, которыми пользуются в DevOps (Jenkins, Docker, Kubernetes, Terraform, Ansible, Prometheus). Бывшие и переименованные названия (Hudson) засчитывать. Языки программирования, методологии и общие слова не засчитывать.",
      "Count build, delivery, container, orchestration, infrastructure-as-code, monitoring and testing tools used in DevOps (Jenkins, Docker, Kubernetes, Terraform, Ansible, Prometheus). Former and renamed names (Hudson) count. Programming languages, methodologies and general words do not count.",
      GOLDEN_R4),
    P("i25r5", "Назовите город, где находится штаб-квартира крупной IT-компании", "Как Купертино (Apple)",
      "Name a city where a major tech company has its headquarters", "Like Cupertino (Apple)",
      ["город", "штаб-квартира", "штаб квартира"], ["city", "town", "headquarters", "hq", "the", "a"], R5, ROWS5,
      "Засчитывать города и населённые пункты, где находится штаб-квартира крупной IT-компании (Купертино, Маунтин-Вью, Редмонд, Сеул, Шэньчжэнь, Армонк). Достаточно названия, штат или страну можно не добавлять. Регионы (Кремниевая долина), штаты, страны и общие слова не засчитывать.",
      "Count cities and settlements that host the headquarters of a major tech company (Cupertino, Mountain View, Redmond, Seoul, Shenzhen, Armonk). The name is enough, the state or country is optional. Regions (Silicon Valley), states, countries and general words do not count.",
      GOLDEN_R5),
    P("i25r6", "Назовите сетевое устройство", "Как маршрутизатор или коммутатор",
      "Name a networking device", "Like a router or a switch",
      ["устройство", "сетевое устройство", "прибор", "оборудование", "сетевое оборудование"], ["device", "networking device", "network device", "equipment", "hardware", "appliance", "the", "a"], R6, ROWS6,
      "Засчитывать устройства, которые передают, соединяют, защищают или проверяют сетевой трафик (маршрутизатор, коммутатор, модем, межсетевой экран, диод данных). Название и разговорное имя (роутер, свитч) считаются одним ответом. Компьютеры, серверы, кабели и технологии не засчитывать.",
      "Count devices that carry, connect, protect or inspect network traffic (router, switch, modem, firewall, data diode). A name and its colloquial form (router, switch) are one answer. Computers, servers, cables and technologies do not count.",
      GOLDEN_R6),
    P("i25r7", "Назовите сокращение из интернет-сленга", "По-английски или по-русски, как LOL",
      "Name a chat slang abbreviation", "English or Russian, like LOL",
      ["сокращение", "сленг", "аббревиатура", "интернет-сленг"], ["abbreviation", "acronym", "slang", "internet slang", "the", "a"], R7, ROWS7,
      "Засчитывать сокращения интернет-сленга и переписки на английском и русском (LOL, BRB, IMHO, СПС, ХЗ), а также сокращения мемов (AYBABTU) и жаргон программистов (RTFM, PEBKAC). Расшифровка и сокращение считаются одним ответом. Смайлики, эмодзи и общие слова не засчитывать.",
      "Count internet and chat slang abbreviations in English and Russian (LOL, BRB, IMHO, СПС, ХЗ), including meme acronyms (AYBABTU) and programmer jargon (RTFM, PEBKAC). The expansion and the abbreviation are one answer. Smileys, emoji and general words do not count.",
      GOLDEN_R7),
]

write_day(25, rare, OUT, EN_OUT, "gen_it_day25.py")
