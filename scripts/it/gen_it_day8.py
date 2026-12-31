"""Generate content/it/days/day8.json and content/it/en/day8_en.txt (IT Edition day 8 = 2027-01-08).

Usage (from the project folder):
    python scripts/it/gen_it_day8.py content/it/days/day8.json content/it/en/day8_en.txt
    python scripts/add_en.py content/it/days/day8.json content/it/en/day8_en.txt
    python scripts/it/verify_it_day.py content/it/days/day8.json

Prompts: content/it/candidates_days7-30.json, ids i8r1..i8r7. Spec: docs/IT_EDITION_ANSWERS_SPEC.md.
Answer line: Ru | ru aliases | share | En | En aliases. Shares are eyeball estimates (unverified).
Golden facts were checked on Wikipedia on 2026-12-31 (quotes in the comment above each block).
Excel function names: the canonical form is the English name; the Russian-locale names are aliases.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]


def RJ(keys, ru, en):
    return [(k, ru, en) for k in keys]


# ---------------- i8r1 Excel function ----------------
# Golden: en.wikipedia.org/wiki/Microsoft_Excel (read 2026-12-31): "With the introduction of LAMBDA on December 3, 2020,
# Excel became Turing complete."
R1 = """
VLOOKUP | впр, вертикальный просмотр, vlookup, влукап | 0.22 | VLOOKUP | v lookup
SUM | сумм, сумма, sum | 0.16 | SUM | sum function
IF | если, if | 0.12 | IF | if function
COUNTIF | счётесли, счетесли, countif | 0.04 | COUNTIF |
SUMIF | суммесли, sumif | 0.04 | SUMIF |
INDEX | индекс, index | 0.03 | INDEX |
MATCH | поискпоз, match | 0.03 | MATCH |
XLOOKUP | просмотрx, просмотрх, xlookup, иксвпр | 0.03 | XLOOKUP | x lookup
AVERAGE | срзнач, среднее, average | 0.025 | AVERAGE | avg
HLOOKUP | гпр, горизонтальный просмотр, hlookup | 0.015 | HLOOKUP |
CONCATENATE | сцепить, concatenate, склеить | 0.015 | CONCATENATE |
IFERROR | еслиошибка, iferror | 0.015 | IFERROR |
SUMIFS | суммеслимн, sumifs | 0.015 | SUMIFS |
COUNTIFS | счётеслимн, счетеслимн, countifs | 0.01 | COUNTIFS |
MAX | макс, max | 0.012 | MAX |
MIN | мин, min | 0.01 | MIN |
COUNT | счёт, счет, count | 0.01 | COUNT |
ROUND | округл, round | 0.01 | ROUND |
LEFT | левсимв, left | 0.008 | LEFT |
RIGHT | правсимв, right | 0.008 | RIGHT |
MID | пстр, mid | 0.008 | MID |
LEN | длстр, len | 0.008 | LEN |
TRIM | сжпробелы, trim | 0.006 | TRIM |
TODAY | сегодня, today | 0.006 | TODAY |
NOW | тдата, now | 0.005 | NOW |
SUMPRODUCT | суммпроизв, sumproduct | 0.008 | SUMPRODUCT |
FILTER | фильтр, filter | 0.008 | FILTER |
UNIQUE | уник, unique | 0.006 | UNIQUE |
SORT | сорт, sort | 0.004 | SORT |
TEXTJOIN | объединить, textjoin | 0.005 | TEXTJOIN | text join
CONCAT | сцеп, concat | 0.004 | CONCAT |
IFS | еслимн, ifs | 0.006 | IFS |
SWITCH | переключ, switch | 0.004 | SWITCH |
AND | и, and | 0.005 | AND |
OR | или, or | 0.005 | OR |
NOT | не, not | 0.002 | NOT |
OFFSET | смещ, offset | 0.004 | OFFSET |
INDIRECT | двссыл, indirect | 0.005 | INDIRECT |
CHOOSE | выбор, choose | 0.003 | CHOOSE |
TEXT | текст, text | 0.005 | TEXT |
VALUE | значен, value | 0.003 | VALUE |
LOWER | строчн, lower | 0.003 | LOWER |
UPPER | прописн, upper | 0.003 | UPPER |
PROPER | пропнач, proper | 0.003 | PROPER |
SUBSTITUTE | подставить, substitute | 0.004 | SUBSTITUTE |
REPLACE | заменить, replace | 0.003 | REPLACE |
FIND | найти, find | 0.004 | FIND |
SEARCH | поиск, search | 0.003 | SEARCH |
DATE | дата, date | 0.004 | DATE |
YEAR | год, year | 0.003 | YEAR |
MONTH | месяц, month | 0.003 | MONTH |
DAY | день, day | 0.003 | DAY |
WEEKDAY | деньнед, weekday | 0.002 | WEEKDAY |
EOMONTH | конмесяца, eomonth | 0.002 | EOMONTH |
DATEDIF | разндат, datedif | 0.003 | DATEDIF |
NETWORKDAYS | чистрабдни, networkdays | 0.0015 | NETWORKDAYS |
WORKDAY | рабдень, workday | 0.0015 | WORKDAY |
RAND | слчис, rand | 0.003 | RAND |
RANDBETWEEN | случмежду, randbetween | 0.004 | RANDBETWEEN |
MEDIAN | медиана, median | 0.003 | MEDIAN |
MODE | мода, mode | 0.002 | MODE |
STDEV | стандотклон, stdev | 0.002 | STDEV | stdev.s
CORREL | коррел, correl | 0.002 | CORREL |
RANK | ранг, rank | 0.002 | RANK |
LARGE | наибольший, large | 0.002 | LARGE |
SMALL | наименьший, small | 0.002 | SMALL |
TRANSPOSE | трансп, transpose | 0.002 | TRANSPOSE |
SEQUENCE | последов, sequence | 0.002 | SEQUENCE |
LET | let | 0.002 | LET |
XMATCH | поискпозx, xmatch | 0.0015 | XMATCH |
SUBTOTAL | промежуточные.итоги, промежуточные итоги, subtotal | 0.003 | SUBTOTAL |
AGGREGATE | агрегат, aggregate | 0.0015 | AGGREGATE |
PMT | плт, pmt | 0.003 | PMT |
NPV | чпс, npv | 0.002 | NPV |
IRR | всд, irr | 0.002 | IRR |
FV | бс, fv | 0.0015 | FV |
HYPERLINK | гиперссылка, hyperlink | 0.003 | HYPERLINK |
ISBLANK | епусто, isblank | 0.0015 | ISBLANK |
ISNUMBER | ечисло, isnumber | 0.0015 | ISNUMBER |
ISERROR | еошибка, iserror | 0.0015 | ISERROR |
COUNTA | счётз, счетз, counta | 0.003 | COUNTA |
AVERAGEIF | срзначесли, averageif | 0.002 | AVERAGEIF |
MAXIFS | максесли, maxifs | 0.001 | MAXIFS |
MINIFS | минесли, minifs | 0.001 | MINIFS |
ROW | строка, row | 0.0015 | ROW |
COLUMN | столбец, column | 0.0015 | COLUMN |
TEXTSPLIT | текстразд, textsplit | 0.001 | TEXTSPLIT |
MMULT | мумнож, mmult | 0.0008 | MMULT |
EUROCONVERT | euroconvert, евроконвертация | 0.0003 | EUROCONVERT |
ROMAN | римское, roman | 0.0008 | ROMAN |
LAMBDA | лямбда, lambda | 0.0012 | LAMBDA | lambda function
GROWTH | рост, growth | 0.0006 | GROWTH |
TRUE | истина, true | 0.0006 | TRUE |
FACT | фактр, fact | 0.0008 | FACT |
MOD | остат, mod | 0.002 | MOD |
INT | целое, int | 0.0015 | INT |
ABS | abs | 0.0015 | ABS |
SQRT | корень, sqrt | 0.0012 | SQRT |
PI | пи, pi | 0.0008 | PI |
"""
ROWS1 = (
    RJ(["power query", "power pivot", "pivot", "сводная таблица", "pivot table", "макрос", "macro", "vba"],
       "это возможность Excel, а не функция листа", "an Excel feature, not a worksheet function")
    + [("формула", "нужно назвать конкретную функцию", "formula", "name a specific function"),
       ("функция", "нужно назвать конкретную функцию", "function", "name a specific function"),
       ("excel", "это название программы, а не функция", "the name of the program, not a function"),
       ("select", "это команда SQL, а не функция Excel", "an SQL command, not an Excel function"),
       ("copilot", "это помощник, а не функция листа", "an assistant, not a worksheet function"),
       ("автосумма", "это кнопка, а не функция листа", "autosum", "a button, not a worksheet function")]
)

# ---------------- i8r2 distance or similarity measure ----------------
# Golden: en.wikipedia.org/wiki/Chebyshev_distance (read 2026-12-31): the distance equals "the minimum number of moves
# needed by a king to go from one square on a chessboard to another" (chessboard distance).
R2 = """
Евклидово расстояние | euclidean distance, euclidean, евклидово, евклидова метрика, l2 расстояние, l2 distance, l2, евклидова норма, расстояние евклида, squared euclidean, sqeuclidean, квадрат евклидова расстояния, seuclidean | 0.25 | Euclidean distance | euclidean, l2 distance, l2, squared euclidean, sqeuclidean, seuclidean
Косинусное сходство | cosine similarity, cosine, косинусная близость, косинусное расстояние, cosine distance, косинусная мера, косинус, косинусный | 0.22 | Cosine similarity | cosine, cosine distance, cosine proximity
Манхэттенское расстояние | manhattan distance, manhattan, манхэттенское, расстояние городских кварталов, l1 расстояние, l1 distance, l1, cityblock, city block, taxicab, расстояние такси, метрика такси, манхеттенское расстояние, манхэттен | 0.1 | Manhattan distance | manhattan, l1 distance, l1, cityblock, city block, taxicab distance, taxicab
Расстояние Левенштейна | levenshtein distance, levenshtein, левенштейн, редакционное расстояние, edit distance, расстояние редактирования, расстояние левенштейна | 0.09 | Levenshtein distance | levenshtein, edit distance
Расстояние Хэмминга | hamming distance, hamming, хемминг, хэмминг, расстояние хемминга, хэмминга | 0.08 | Hamming distance | hamming
Коэффициент Жаккара | jaccard similarity, jaccard, жаккар, мера жаккара, индекс жаккара, jaccard index, jaccard distance, расстояние жаккара, tanimoto, коэффициент танимото, танимото | 0.05 | Jaccard index | jaccard similarity, jaccard, jaccard distance, tanimoto
Расстояние Махаланобиса | mahalanobis distance, mahalanobis, махаланобис, расстояние махаланобиса | 0.03 | Mahalanobis distance | mahalanobis
Расстояние Минковского | minkowski distance, minkowski, минковский, метрика минковского, lp distance, lp норма, lp norm | 0.025 | Minkowski distance | minkowski, lp distance, lp norm
Корреляция Пирсона | pearson correlation, pearson, пирсон, коэффициент корреляции, коэффициент корреляции пирсона, correlation, корреляция, correlation distance | 0.02 | Pearson correlation | pearson, correlation, correlation distance
Расстояние Чебышёва | chebyshev distance, chebyshev, чебышев, расстояние чебышева, чебышёв, расстояние шахматной доски, chessboard distance, l бесконечность, l infinity, linf | 0.001 | Chebyshev distance | chebyshev, chessboard distance, l infinity, linf
Скалярное произведение | dot product, dot, inner product, скалярное, внутреннее произведение, dot product similarity | 0.02 | Dot product | dot, inner product
Коэффициент Дайса | dice coefficient, dice, sørensen dice, sorensen dice, коэффициент сёренсена, коэффициент соренсена, sorensen, sørensen, dice similarity, мера сёренсена, индекс сёренсена | 0.015 | Dice coefficient | dice, sorensen dice, sørensen dice, sorensen, sørensen
Расстояние Вассерштейна | wasserstein distance, wasserstein, васерштейн, earth mover's distance, emd, расстояние землекопа, расстояние перемещения земли, earth mover distance, расстояние вассерштейна | 0.012 | Wasserstein distance | wasserstein, earth mover's distance, emd
KL-дивергенция | kl divergence, kl, дивергенция кульбака лейблера, дивергенция кульбака-лейблера, kullback leibler, относительная энтропия, расстояние кульбака лейблера | 0.02 | KL divergence | kl, kullback leibler, relative entropy
Дивергенция Йенсена-Шеннона | jensen shannon divergence, js divergence, jsd, jensen shannon, дивергенция дженсена шеннона, jensenshannon, расстояние йенсена шеннона | 0.006 | Jensen-Shannon divergence | js divergence, jsd, jensen shannon, jensenshannon
Расстояние Дамерау-Левенштейна | damerau levenshtein, дамерау левенштейн, damerau-levenshtein distance, расстояние дамерау | 0.006 | Damerau-Levenshtein distance | damerau levenshtein
Расстояние Джаро-Винклера | jaro winkler, джаро винклер, jaro-winkler distance, расстояние джаро, jaro, джаро | 0.006 | Jaro-Winkler distance | jaro winkler, jaro
Гаверсинус | haversine, haversine distance, формула гаверсинусов, расстояние гаверсинусов, формула гаверсинуса, расстояние по большому кругу, great circle distance, great-circle distance | 0.006 | Haversine distance | haversine, great circle distance, great-circle distance
Спирмен | spearman, spearman correlation, корреляция спирмена, ранговая корреляция спирмена, rho спирмена, коэффициент спирмена | 0.006 | Spearman correlation | spearman, spearman rho
Расстояние Брея-Кёртиса | bray curtis, брей кёртис, braycurtis, bray-curtis dissimilarity, брей кертис | 0.003 | Bray-Curtis dissimilarity | bray curtis, braycurtis
Расстояние Канберра | canberra, canberra distance, канберра | 0.003 | Canberra distance | canberra
Расстояние Хеллингера | hellinger distance, hellinger, хеллингер, расстояние хелингера | 0.003 | Hellinger distance | hellinger
Расстояние Бхаттачарьи | bhattacharyya distance, bhattacharyya, бхаттачарья, коэффициент бхаттачарьи, bhattacharyya coefficient | 0.003 | Bhattacharyya distance | bhattacharyya, bhattacharyya coefficient
Расстояние Хаусдорфа | hausdorff distance, hausdorff, хаусдорф, метрика хаусдорфа | 0.004 | Hausdorff distance | hausdorff
Динамическая трансформация временной шкалы | dtw, dynamic time warping, динамическая деформация времени, динамическое искажение времени, динамическое выравнивание временных рядов | 0.006 | Dynamic time warping | dtw
Расстояние Фреше | frechet distance, fréchet distance, расстояние фреше, фреше | 0.002 | Fréchet distance | frechet distance, frechet
Fréchet Inception Distance | fid, frechet inception distance, фид | 0.003 | Fréchet Inception Distance | fid, frechet inception distance
Коэффициент перекрытия | overlap coefficient, szymkiewicz simpson, simpson coefficient, коэффициент симпсона, szymkiewicz-simpson | 0.0015 | Overlap coefficient | szymkiewicz simpson, simpson coefficient
Расстояние Говера | gower distance, gower, говер, расстояние гауэра, коэффициент говера | 0.002 | Gower distance | gower
Хи-квадрат расстояние | chi square distance, chi squared distance, расстояние хи квадрат, chi2 distance | 0.002 | Chi-square distance | chi squared distance, chi2 distance
Расстояние Рэнда | rand index, adjusted rand index, индекс рэнда, ari, скорректированный индекс рэнда | 0.0015 | Rand index | adjusted rand index, ari
Взаимная информация | mutual information, mi, normalized mutual information, nmi | 0.003 | Mutual information | mi, normalized mutual information, nmi
Расстояние Рогерса-Танимото | rogers tanimoto, rogerstanimoto, расстояние роджерса танимото | 0.0006 | Rogers-Tanimoto distance | rogers tanimoto, rogerstanimoto
Расстояние Рассела-Рао | russell rao, russellrao, russel rao | 0.0005 | Russell-Rao distance | russell rao, russellrao
Расстояние Сокала-Снита | sokal sneath, sokalsneath, sokal-sneath distance | 0.0004 | Sokal-Sneath distance | sokal sneath, sokalsneath
Расстояние Сокала-Михенера | sokal michener, simple matching coefficient, simple matching, коэффициент простого совпадения, matching coefficient | 0.0006 | Sokal-Michener distance | sokal michener, simple matching coefficient, simple matching
Расстояние Кульчинского | kulczynski, kulsinski, kulczynski distance | 0.0003 | Kulczynski distance | kulsinski
Расстояние Юла | yule distance, yule | 0.0003 | Yule distance | yule
Расстояние перемещения слов | word mover's distance, wmd, word movers distance, word mover distance | 0.0012 | Word Mover's Distance | wmd, word movers distance
Расстояние Прокруста | procrustes distance, procrustes, анализ прокруста, prokrustes | 0.0006 | Procrustes distance | procrustes
Нормализованное расстояние сжатия | normalized compression distance, ncd, расстояние сжатия | 0.0004 | Normalized compression distance | ncd
Энергетическое расстояние | energy distance, расстояние энергии | 0.0004 | Energy distance |
Максимальное среднее расхождение | mmd, maximum mean discrepancy | 0.0008 | Maximum mean discrepancy | mmd
Расстояние полной вариации | total variation distance, tv distance, расстояние по вариации | 0.0008 | Total variation distance | tv distance
Расстояние Колмогорова-Смирнова | kolmogorov smirnov, ks statistic, ks distance, критерий колмогорова смирнова, колмогоров смирнов | 0.003 | Kolmogorov-Smirnov distance | kolmogorov smirnov, ks statistic, ks distance
LCS | longest common subsequence, наибольшая общая подпоследовательность, расстояние lcs | 0.001 | Longest common subsequence | lcs
Расстояние Тверски | tversky index, индекс тверски, tversky similarity, tversky | 0.0006 | Tversky index | tversky similarity, tversky
Коэффициент Отиаи | ochiai, ochiai coefficient, otsuka ochiai, коэффициент охиай | 0.0004 | Ochiai coefficient | ochiai
Расстояние Шамфера | chamfer distance, chamfer, шамфер | 0.0015 | Chamfer distance | chamfer
Расстояние Улама | ulam distance, улам | 0.0006 | Ulam distance | ulam
Расстояние Кендалла | kendall tau distance, kendall tau, тау кендалла, kendall | 0.0015 | Kendall tau distance | kendall tau, kendall
SSIM | structural similarity, индекс структурного сходства, структурное сходство, ssim index | 0.004 | SSIM | structural similarity, ssim index
Расстояние Ли | lee distance, lee | 0.0005 | Lee distance | lee
Расстояние Фишера-Рао | fisher rao distance, fisher-rao, фишера рао | 0.0005 | Fisher-Rao distance | fisher rao distance
Расстояние Лэнса-Уильямса | lance williams, lance-williams dissimilarity, лэнса уильямса | 0.0005 | Lance-Williams dissimilarity | lance williams
"""
ROWS2 = (
    [("accuracy", "это метрика качества модели, а не мера расстояния или сходства", "a model quality metric, not a distance or similarity measure"),
     ("f1", "это метрика качества модели, а не мера расстояния или сходства", "a model quality metric, not a distance or similarity measure"),
     ("rmse", "это метрика ошибки прогноза, а не мера расстояния между объектами", "a prediction error metric, not a distance between objects"),
     ("mse", "это метрика ошибки прогноза, а не мера расстояния между объектами", "a prediction error metric, not a distance between objects"),
     ("bleu", "это метрика качества перевода, а не мера расстояния", "a translation quality metric, not a distance measure"),
     ("rouge", "это метрика качества текстов, а не мера расстояния", "a text quality metric, not a distance measure"),
     ("perplexity", "это метрика языковой модели, а не мера расстояния", "a language model metric, not a distance measure"),
     ("kmeans", "это алгоритм кластеризации, а не мера расстояния", "k means", "a clustering algorithm, not a distance measure"),
     ("knn", "это алгоритм классификации, а не мера расстояния", "a classification algorithm, not a distance measure"),
     ("pca", "это метод снижения размерности, а не мера расстояния", "a dimensionality reduction method, not a distance measure"),
     ("расстояние", "нужно назвать конкретную меру", "distance", "name a specific measure"),
     ("метрика", "нужно назвать конкретную меру", "metric", "name a specific measure")]
)

# ---------------- i8r3 AI image/video/music generator ----------------
# Golden: en.wikipedia.org/wiki/Craiyon (read 2026-12-31): "formerly DALL-E Mini until a name change was requested by
# OpenAI in June 2022."
R3 = """
Midjourney | миджорни, миджорней, мидджорни, midjorney, mid journey, мидджорней, миджорни ai | 0.25 | Midjourney | mid journey, midjorney
DALL-E | dalle, дали, далли, dall e, dall-e 2, dall-e 3, dalle 3, dalle 2, дал-и, долли, дал и | 0.2 | DALL-E | dalle, dall e, dall-e 2, dall-e 3, dalle 3, dalle 2
Stable Diffusion | стейбл диффьюжн, стабильная диффузия, стабл диффужн, sd, sdxl, stable diffusion xl, стейбл дифьюжн, stablediffusion, sd 1.5, sd3, stable diffusion 3, стейбл диффузион | 0.15 | Stable Diffusion | sd, sdxl, stable diffusion xl, stablediffusion, sd 1.5, sd3, stable diffusion 3
Sora | сора, openai sora, sora 2 | 0.05 | Sora | openai sora, sora 2
Suno | суно, suno ai | 0.035 | Suno | suno ai
Kandinsky | кандинский, kandinsky 3, kandinsky 2, кандинский 3, сбер кандинский, нейросеть кандинский | 0.04 | Kandinsky | kandinsky 3, kandinsky 2
Runway | ранвей, runway ml, runwayml, gen-2, gen 2, gen-3, gen 3, runway gen | 0.03 | Runway | runway ml, runwayml, gen-2, gen 2, gen-3, gen 3
Adobe Firefly | firefly, файрфлай, фаерфлай, адоб файрфлай | 0.02 | Adobe Firefly | firefly
Bing Image Creator | bing creator, image creator, bing dall-e, bing dalle, bing images ai | 0.012 | Bing Image Creator | image creator, bing creator
Leonardo AI | leonardo, леонардо, leonardo.ai, леонардо ai | 0.012 | Leonardo AI | leonardo, leonardo.ai
Flux | black forest labs flux, flux dev, flux 1, flux schnell, flux pro, флюкс, flux.1 | 0.012 | Flux | black forest labs flux, flux dev, flux.1, flux schnell
Шедеврум | shedevrum, шедеврум яндекс, яндекс шедеврум, шедеврум от яндекса | 0.018 | Shedevrum | yandex shedevrum
Fusion Brain | fusionbrain, фьюжн брейн, фьюжнбрэйн, fusion brain ai | 0.008 | Fusion Brain | fusionbrain
Imagen | imagen 2, imagen 3, google imagen, имаджен, imagen 4 | 0.008 | Imagen | imagen 2, imagen 3, google imagen
Veo | veo 2, veo 3, google veo, вео | 0.01 | Veo | veo 2, veo 3, google veo
Kling | клинг, kling ai, kuaishou kling | 0.01 | Kling | kling ai
Pika | пика, pika labs, pika art | 0.01 | Pika | pika labs, pika art
Luma Dream Machine | dream machine, luma, luma ai, лума, дрим машина | 0.008 | Luma Dream Machine | dream machine, luma, luma ai
Udio | юдио, udio ai | 0.008 | Udio | udio ai
Ideogram | идеограм, ideogram ai | 0.006 | Ideogram | ideogram ai
Higgsfield | хиггсфилд, higgsfield ai, хигсфилд | 0.005 | Higgsfield | higgsfield ai
Hailuo | hailuo ai, minimax hailuo, хайлуо, minimax video | 0.005 | Hailuo | hailuo ai, minimax hailuo
Stable Video Diffusion | svd, stable video, stability video | 0.004 | Stable Video Diffusion | svd, stable video
Craiyon | крайон, крэйон, dall-e mini, dalle mini, dall e mini, долли мини | 0.001 | Craiyon | dall-e mini, dalle mini, dall e mini
Lensa | ленса, lensa ai, magic avatars | 0.01 | Lensa | lensa ai, magic avatars
Dream by WOMBO | wombo dream, вомбо, wombo, dream wombo, wombo dream ai | 0.006 | Dream by WOMBO | wombo dream, wombo
NightCafe | найткафе, nightcafe creator, найт кафе | 0.004 | NightCafe | nightcafe creator
Playground AI | playground, плейграунд | 0.004 | Playground AI | playground
DreamStudio | дримстудио, dream studio | 0.003 | DreamStudio | dream studio
Artbreeder | артбридер, арт бридер | 0.003 | Artbreeder |
Deep Dream Generator | deepdream, дип дрим, deep dream, deepdream generator | 0.006 | Deep Dream Generator | deepdream, deep dream
DeepAI | дипай, deep ai | 0.003 | DeepAI | deep ai
StarryAI | starry ai, старри | 0.002 | StarryAI | starry ai
Recraft | рекрафт | 0.003 | Recraft |
Krea | креа, krea ai | 0.003 | Krea | krea ai
Nano Banana | нано банана, gemini image, gemini 2.5 flash image, gemini flash image, нано-банана | 0.01 | Nano Banana | gemini image, gemini 2.5 flash image, gemini flash image
GPT Image | gpt image 1, gpt-image-1, gpt-4o image, gpt 4o image, 4o image generation, chatgpt images | 0.008 | GPT Image | gpt image 1, gpt-image-1, gpt-4o image, 4o image generation
ruDALL-E | рудали, рудалли, rudalle, ru-dalle, ru dalle, рудалл-e | 0.004 | ruDALL-E | rudalle, ru-dalle
Seedance | сидэнс, seedance 1.0, bytedance seedance | 0.002 | Seedance | bytedance seedance
Seedream | сидрим, bytedance seedream, seedream 4 | 0.002 | Seedream | bytedance seedream
Wan | wan 2.1, wan 2.2, wan video, alibaba wan, ван | 0.003 | Wan | wan 2.1, wan 2.2, alibaba wan
HunyuanVideo | hunyuan video, хуньюань видео, hunyuan | 0.0015 | HunyuanVideo | hunyuan video, hunyuan
CogVideo | cog video, cogvideox, cog video x | 0.0012 | CogVideo | cogvideox
Make-A-Video | make a video, meta make a video | 0.002 | Make-A-Video | make a video
Imagen Video | imagen video google | 0.0008 | Imagen Video |
Phenaki | фенаки | 0.0006 | Phenaki |
Lumiere | люмьер google, google lumiere, люмиер | 0.0008 | Lumiere | google lumiere
PixVerse | pixverse ai, пиксверс, pix verse | 0.003 | PixVerse | pixverse ai, pix verse
Vidu | види, vidu ai | 0.002 | Vidu | vidu ai
Synthesia | синтезия, synthesia io | 0.004 | Synthesia | synthesia io
HeyGen | хейген, hey gen | 0.005 | HeyGen | hey gen
D-ID | did, д-ид, d id | 0.003 | D-ID | did, d id
MusicGen | musicgen, мьюзикген, meta musicgen, audiocraft | 0.003 | MusicGen | meta musicgen, audiocraft
MusicLM | мьюзик лм, google musiclm, musiclm | 0.002 | MusicLM | google musiclm
Jukebox | juke box, openai jukebox | 0.003 | Jukebox | openai jukebox
AIVA | аива, aiva ai | 0.003 | AIVA | aiva ai
Amper Music | amper, ампер, amper music | 0.0015 | Amper Music | amper
Riffusion | риффьюжн, риффузион | 0.0015 | Riffusion |
Mubert | мюберт, мубер, мубер | 0.002 | Mubert |
Soundraw | саундро, соундро | 0.0012 | Soundraw |
Boomy | буми, boomy ai | 0.002 | Boomy |
Stable Audio | stable audio open, стейбл аудио | 0.002 | Stable Audio | stable audio open
ElevenLabs | eleven labs, элевенлабс, илевенлабс, 11labs, eleven lab, элевен лабс | 0.01 | ElevenLabs | eleven labs, 11labs
Kaiber | кайбер | 0.0008 | Kaiber |
Genmo | генмо, mochi, genmo mochi | 0.0006 | Genmo | genmo mochi
Domo | domoai, domo ai, домо | 0.0006 | DomoAI | domo, domo ai
"""
ROWS3 = (
    [("chatgpt", "это чат-бот; генерация картинок у него встроена, но назовите сам генератор", "a chatbot; name the generator itself"),
     ("gpt", "это языковая модель, а не генератор картинок, видео или музыки", "a language model, not an image, video or music generator"),
     ("claude", "это языковая модель, а не генератор картинок, видео или музыки", "a language model, not an image, video or music generator"),
     ("photoshop", "это графический редактор, а не ИИ-генератор", "a graphics editor, not an AI generator"),
     ("canva", "это дизайн-сервис, а не ИИ-генератор", "a design service, not an AI generator"),
     ("gan", "это тип архитектуры, а не готовый сервис или модель", "an architecture type, not a ready service or model"),
     ("нейросеть", "нужно назвать конкретный сервис или модель", "neural network", "name a specific service or model"),
     ("ии", "нужно назвать конкретный сервис или модель", "ai", "name a specific service or model"),
     ("shazam", "это распознавание музыки, а не генерация", "music recognition, not generation"),
     ("spotify", "это музыкальный сервис, а не ИИ-генератор", "a music service, not an AI generator"),
     ("youtube", "это видеохостинг, а не ИИ-генератор", "a video site, not an AI generator")]
)

# ---------------- i8r4 type of software testing ----------------
# Golden: en.wikipedia.org/wiki/Mutation_testing (read 2026-12-31): "Mutation testing was originally proposed by Richard
# Lipton as a student in 1971."
R4 = """
Модульное тестирование | unit testing, unit test, unit tests, юнит тестирование, юнит тесты, юнит-тесты, unit, юнит, модульные тесты, юнит тест, модульный тест, юнит-тестирование | 0.25 | Unit testing | unit test, unit tests, unit
Интеграционное тестирование | integration testing, integration test, integration tests, интеграционные тесты, интеграционный тест, integration, интеграция | 0.15 | Integration testing | integration test, integration tests, integration
Нагрузочное тестирование | load testing, load test, нагрузочные тесты, нагрузочный тест, нагрузка, load, перформанс тестирование | 0.08 | Load testing | load test, load
Регрессионное тестирование | regression testing, regression test, регрессия, регрессионные тесты, регресс, regression | 0.08 | Regression testing | regression test, regression
Дымовое тестирование | smoke testing, smoke test, смоук тест, смоук, дымовые тесты, дымовой тест, smoke | 0.05 | Smoke testing | smoke test, smoke
Сквозное тестирование | end to end, e2e, end-to-end testing, end to end testing, e2e testing, сквозные тесты, e2e тесты, end-to-end | 0.05 | End-to-end testing | end to end, e2e, e2e testing
Стресс-тестирование | stress testing, stress test, стресс тест, стресс тесты, стрессовое тестирование, стресс | 0.04 | Stress testing | stress test, stress
Приёмочное тестирование | acceptance testing, uat, user acceptance testing, приемочное тестирование, приёмочные тесты, приемочные тесты, acceptance, приёмка, приемка | 0.03 | Acceptance testing | uat, user acceptance testing, acceptance
Функциональное тестирование | functional testing, функциональные тесты, functional, functional test | 0.03 | Functional testing | functional, functional test
Тестирование белого ящика | white box, whitebox, white box testing, whitebox testing, тестирование белым ящиком, белый ящик | 0.02 | White box testing | white box, whitebox
Тестирование чёрного ящика | black box, blackbox, black box testing, blackbox testing, тестирование черного ящика, чёрный ящик, черный ящик | 0.03 | Black box testing | black box, blackbox
Тестирование серого ящика | gray box, grey box, gray box testing, grey box testing, серый ящик | 0.008 | Gray box testing | gray box, grey box
Исследовательское тестирование | exploratory testing, exploratory, эксплоративное тестирование, исследовательские тесты | 0.012 | Exploratory testing | exploratory
Тестирование производительности | performance testing, performance test, performance, производительность, тест производительности, перформанс тест | 0.025 | Performance testing | performance test, performance
Тестирование безопасности | security testing, penetration testing, pentest, пентест, тест на проникновение, security, тестирование на проникновение, penetration test | 0.025 | Security testing | penetration testing, pentest, security
Юзабилити-тестирование | usability testing, usability, тестирование юзабилити, тестирование удобства использования, тестирование удобства, юзабилити | 0.02 | Usability testing | usability
Тестирование совместимости | compatibility testing, compatibility, кросс-браузерное тестирование, cross browser testing, кроссбраузерное тестирование, кроссплатформенное тестирование, cross-browser testing | 0.012 | Compatibility testing | compatibility, cross browser testing, cross-browser testing
Санитарное тестирование | sanity testing, sanity test, сэнити, санити, санити тест, sanity, сэнити тест | 0.015 | Sanity testing | sanity test, sanity
Системное тестирование | system testing, system test, системные тесты, system | 0.015 | System testing | system test
Тестирование API | api testing, api test, api тесты, тестирование апи, тест api | 0.015 | API testing | api test
Ручное тестирование | manual testing, manual, ручные тесты, ручное | 0.02 | Manual testing | manual
Автоматизированное тестирование | automated testing, automation testing, автотесты, автоматическое тестирование, автоматизация тестирования, test automation, автотестирование | 0.02 | Automated testing | automation testing, test automation
Тестирование доступности | accessibility testing, a11y testing, a11y, тестирование accessibility | 0.006 | Accessibility testing | a11y testing, a11y
Тестирование локализации | localization testing, l10n testing, локализационное тестирование, localisation testing | 0.005 | Localization testing | l10n testing, localisation testing
Мутационное тестирование | mutation testing, мутационные тесты, mutation, mutation test | 0.0012 | Mutation testing | mutation, mutation test
Фаззинг | fuzzing, fuzz testing, fuzz, фаззинг-тестирование, фаз тестирование, fuzzing testing | 0.012 | Fuzzing | fuzz testing, fuzz
Property-based тестирование | property based testing, property-based testing, property based, тестирование на основе свойств, propertybased | 0.004 | Property-based testing | property based testing, property based
Снапшот-тестирование | snapshot testing, snapshot, снепшот тесты, снапшот тесты, snapshot тесты, снапшот | 0.004 | Snapshot testing | snapshot, snapshot test
Контрактное тестирование | contract testing, consumer driven contract testing, контрактные тесты, cdc, pact | 0.005 | Contract testing | consumer driven contract testing, cdc, pact
Хаос-тестирование | chaos testing, chaos engineering, хаос инжиниринг, хаос-инжиниринг, chaos monkey, хаос тест | 0.006 | Chaos testing | chaos engineering, chaos monkey
Тестирование на выносливость | soak testing, endurance testing, длительное тестирование, тестирование стабильности, stability testing, soak | 0.004 | Soak testing | endurance testing, stability testing
Тестирование всплесков нагрузки | spike testing, spike test, spike | 0.003 | Spike testing | spike test, spike
Тестирование масштабируемости | scalability testing, scalability | 0.004 | Scalability testing | scalability
Объёмное тестирование | volume testing, volume, тестирование объёмов, flood testing | 0.003 | Volume testing | volume, flood testing
Тестирование восстановления | recovery testing, recovery, тестирование на восстановление | 0.003 | Recovery testing | recovery
Тестирование установки | installation testing, install testing, installation, тестирование инсталляции | 0.003 | Installation testing | install testing
Альфа-тестирование | alpha testing, alpha, альфа тест, альфа | 0.012 | Alpha testing | alpha, alpha test
Бета-тестирование | beta testing, beta, бета тест, бета, открытое бета тестирование, obt, cbt | 0.03 | Beta testing | beta, beta test
Обезьянье тестирование | monkey testing, monkey, тест обезьяны, random testing, случайное тестирование, gorilla testing | 0.006 | Monkey testing | monkey, random testing
Ad hoc тестирование | ad hoc testing, adhoc testing, ad hoc, адхок, спонтанное тестирование | 0.006 | Ad hoc testing | adhoc testing, ad hoc
Анализ граничных значений | boundary value analysis, bva, граничные значения, boundary testing, тестирование граничных значений | 0.005 | Boundary value analysis | bva, boundary testing
Классы эквивалентности | equivalence partitioning, equivalence class testing, эквивалентное разбиение, разбиение на классы эквивалентности, эквивалентность | 0.003 | Equivalence partitioning | equivalence class testing
Попарное тестирование | pairwise testing, pairwise, комбинаторное тестирование, combinatorial testing, all pairs, allpairs | 0.003 | Pairwise testing | pairwise, combinatorial testing
Статическое тестирование | static testing, статический анализ, static analysis, статический анализ кода, ревью кода, code review, static | 0.006 | Static testing | static analysis, static
Динамическое тестирование | dynamic testing, dynamic | 0.002 | Dynamic testing | dynamic
Негативное тестирование | negative testing, негативные тесты, negative, негативные сценарии | 0.008 | Negative testing | negative
Позитивное тестирование | positive testing, позитивные тесты, positive | 0.004 | Positive testing | positive
GUI-тестирование | gui testing, ui testing, тестирование интерфейса, тестирование ui, ui тесты, тестирование gui, user interface testing, тестирование пользовательского интерфейса | 0.015 | GUI testing | ui testing, user interface testing
Тестирование баз данных | database testing, db testing, тестирование бд, тестирование базы данных | 0.004 | Database testing | db testing
Тестирование конфигурации | configuration testing, конфигурационное тестирование, config testing | 0.003 | Configuration testing | config testing
Тестирование отказоустойчивости | failover testing, fail over testing, тест отказоустойчивости, reliability testing, тестирование надёжности | 0.004 | Failover testing | reliability testing
Тестирование на соответствие | compliance testing, conformance testing, тестирование соответствия, regulatory testing | 0.002 | Compliance testing | conformance testing
Тестирование взаимодействия | interoperability testing, interoperability | 0.0015 | Interoperability testing | interoperability
Мобильное тестирование | mobile testing, тестирование мобильных приложений, mobile app testing | 0.008 | Mobile testing | mobile app testing
Визуальное регрессионное тестирование | visual regression testing, visual testing, визуальное тестирование, скриншот тесты, screenshot testing, visual regression | 0.004 | Visual regression testing | visual testing, screenshot testing
Characterization testing | golden master, golden master testing, тестирование golden master, характеризационное тестирование, approval testing | 0.0008 | Characterization testing | golden master, approval testing
Дифференциальное тестирование | differential testing, дифференциальные тесты | 0.0008 | Differential testing |
Метаморфическое тестирование | metamorphic testing, метаморфные тесты | 0.0006 | Metamorphic testing |
A/B тестирование | ab testing, a/b testing, а/б тестирование, аб тестирование, split testing, a b testing, ab тест, сплит-тестирование | 0.012 | A/B testing | ab testing, a/b testing, split testing
Канареечное тестирование | canary testing, canary release testing, canary | 0.0015 | Canary testing | canary
Тестирование в продакшене | testing in production, tip, тест в проде, тестирование на проде | 0.0012 | Testing in production | tip
Параллельное тестирование | parallel testing, parallel | 0.0006 | Parallel testing | parallel
Тестирование требований | requirements testing, requirement testing | 0.0006 | Requirements testing | requirement testing
Тестирование совместимости версий | backward compatibility testing, обратная совместимость, backwards compatibility testing, тестирование обратной совместимости | 0.0008 | Backward compatibility testing | backwards compatibility testing
Тестирование документации | documentation testing, doc testing, doctest | 0.0004 | Documentation testing | doc testing
Конкурентное тестирование | concurrency testing, race condition testing, тестирование многопоточности, тестирование гонок | 0.0006 | Concurrency testing | race condition testing
"""
ROWS4 = (
    [("tdd", "это методология разработки, а не вид тестирования", "a development methodology, not a type of testing"),
     ("bdd", "это методология разработки, а не вид тестирования", "a development methodology, not a type of testing"),
     ("pytest", "это инструмент тестирования, а не вид", "a testing tool, not a type"),
     ("junit", "это инструмент тестирования, а не вид", "a testing tool, not a type"),
     ("selenium", "это инструмент тестирования, а не вид", "a testing tool, not a type"),
     ("jenkins", "это сервер сборки, а не вид тестирования", "a build server, not a type of testing"),
     ("ci cd", "это практика поставки, а не вид тестирования", "ci cd", "a delivery practice, not a type of testing"),
     ("debugging", "это отладка, а не тестирование", "debugging, not testing"),
     ("отладка", "это отладка, а не тестирование", "debugging", "debugging, not testing"),
     ("code coverage", "это метрика покрытия, а не вид тестирования", "a coverage metric, not a type of testing"),
     ("тест", "нужно назвать конкретный вид", "test", "name a specific type"),
     ("тестирование", "нужно назвать конкретный вид", "testing", "name a specific type")]
)

# ---------------- i8r5 tech conference ----------------
# Golden: en.wikipedia.org/wiki/Chaos_Communication_Congress (read 2026-12-31): "It has taken place regularly at the end
# of the year since 1984."
R5 = """
WWDC | ввдс, вдвдс, apple wwdc, worldwide developers conference, wwdc apple, дабл ю дабл ю ди си | 0.3 | WWDC | apple wwdc, worldwide developers conference
Google I/O | google io, гугл ай о, гугл ио, io google, i/o, google i o, гугл i/o, io | 0.2 | Google I/O | google io, google i o, io, i/o
CES | си ис эс, ces las vegas, consumer electronics show, сес | 0.12 | CES | ces las vegas, consumer electronics show
Microsoft Build | build, билд, ms build, майкрософт билд, build microsoft | 0.08 | Microsoft Build | build, ms build
AWS re:Invent | reinvent, re invent, ре инвент, aws reinvent, amazon reinvent, ре:инвент | 0.05 | AWS re:Invent | reinvent, re invent, aws reinvent
DEF CON | defcon, деф кон, дефкон, def con las vegas | 0.05 | DEF CON | defcon
Mobile World Congress | mwc, мобильный конгресс, mwc barcelona, mwc барселона, мобайл ворлд конгресс, мвс | 0.045 | Mobile World Congress | mwc, mwc barcelona
Black Hat | блэк хэт, блэкхэт, black hat usa, blackhat | 0.035 | Black Hat | black hat usa, blackhat
Web Summit | веб саммит, вебсаммит, websummit | 0.03 | Web Summit | websummit
KubeCon | кубкон, kubecon cloudnativecon, kubecon eu, kubecon na, кубконф | 0.025 | KubeCon | kubecon cloudnativecon, kubecon eu, kubecon na
HighLoad++ | highload, хайлоад, хайлоад++, highload plus plus, хайлоад плюс плюс, high load | 0.025 | HighLoad++ | highload, high load
TechCrunch Disrupt | disrupt, дисраптор, дисраптор techcrunch, techcrunch, диcраптор | 0.02 | TechCrunch Disrupt | disrupt, techcrunch
PyCon | пайкон, pycon us, pycon ru, pycon russia, pycon uk | 0.02 | PyCon | pycon us, pycon ru, pycon uk
SXSW | south by southwest, саусвест, sxsw austin, юэсэсвэ | 0.02 | SXSW | south by southwest
FOSDEM | фосдем, фоздем | 0.012 | FOSDEM |
NVIDIA GTC | gtc, nvidia gtc, джитиси, gpu technology conference, gtc nvidia | 0.02 | NVIDIA GTC | gtc, gpu technology conference
Computex | компьютекс, computex taipei | 0.012 | Computex | computex taipei
IFA | ифа, ifa berlin, ифа берлин | 0.012 | IFA | ifa berlin
Dreamforce | дримфорс, dream force | 0.01 | Dreamforce | dream force
GitHub Universe | юниверс, github universe, universe github | 0.008 | GitHub Universe | universe
NeurIPS | nips, нипс, нейрипс, neurips conference, neural information processing systems | 0.03 | NeurIPS | nips, neural information processing systems
ICML | аймл, айсимэл, international conference on machine learning, icml conference | 0.015 | ICML | international conference on machine learning
CVPR | сивипиар, cvpr conference, ци ви пи ар | 0.012 | CVPR | cvpr conference
ICLR | айклр, international conference on learning representations, iclr conference | 0.008 | ICLR | international conference on learning representations
ACL | acl conference, эй си эл, association for computational linguistics | 0.004 | ACL | acl conference
SIGGRAPH | сигграф, сигграф конференция | 0.012 | SIGGRAPH |
RSA Conference | rsa, рса, рса конференция, rsac, rsa conf | 0.012 | RSA Conference | rsa, rsac
Positive Hack Days | phd, позитив хак дейз, пхд, positive hack days, ptsecurity phd | 0.014 | Positive Hack Days | phd, positive technologies phd
Яндекс YaC | yac, yet another conference, яндекс yac, яндекс конференция, yandex conference, yet another conference yandex | 0.012 | Yet another Conference | yac, yandex yac
Heisenbug | хайзенбаг, гейзенбаг, heisenbug conf | 0.01 | Heisenbug |
JPoint | джейпоинт, jpoint conf, джей пойнт, jpoint moscow | 0.01 | JPoint | jpoint conf
Joker | джокер, joker conf, joker конференция, joker java | 0.01 | Joker | joker conf
Mobius | мобиус, mobius conf, мобиус конференция | 0.005 | Mobius | mobius conf
DevOops | девопс конференция, devoops conf, девупс | 0.004 | DevOops | devoops conf
SmartData | смартдата, smart data | 0.003 | SmartData | smart data
РИФ | российский интернет форум, рифт, рунет, российский интернет-форум, rif, rif+ки | 0.01 | RIF | russian internet forum, rif+ki
AI Journey | ai джорни, сбер ai journey, ai journey sber, джорни, эй ай джорни | 0.012 | AI Journey | sber ai journey, ai journey sber
DUMP | дамп, dump екатеринбург, dump ekb | 0.006 | DUMP | dump ekaterinburg
Moscow Python Conf | moscow python, python conf, московский python, mpc | 0.003 | Moscow Python Conf | moscow python, mpc
London Tech Week | tech week london, лондонская неделя технологий, лондон тех виик, london tech | 0.01 | London Tech Week | tech week london, london tech
Slush | слаш, slush helsinki | 0.012 | Slush | slush helsinki
Collision | коллизион, collision toronto | 0.005 | Collision | collision toronto
Chaos Communication Congress | ccc, c3, 36c3, 37c3, 38c3, 39c3, 40c3, конгресс chaos communication, chaos communication congress hamburg, конгресс коммуникации хаоса, хаос коммуникейшн конгресс, chaos computer club congress, ксс, ссс | 0.0012 | Chaos Communication Congress | ccc, c3, 36c3, 37c3, 38c3, 39c3, 40c3, chaos computer club congress
CCC Camp | chaos communication camp, cc camp, camp ccc | 0.0004 | Chaos Communication Camp | ccc camp, cc camp
GDC | game developers conference, гдс, джидиси, гдс сан-франциско, gdc san francisco | 0.025 | GDC | game developers conference
E3 | е3, электронные развлечения expo, electronic entertainment expo, e3 expo | 0.015 | E3 | electronic entertainment expo, e3 expo
Gamescom | гамескон, gamescom cologne | 0.012 | Gamescom | gamescom cologne
Cisco Live | cisco live!, циско лайв, cisco live us | 0.006 | Cisco Live | cisco live!
Oracle CloudWorld | oracle openworld, oracle open world, оракл ворлд, оракл openworld, openworld, cloudworld, oracle world | 0.008 | Oracle CloudWorld | oracle openworld, oracle open world, openworld
VMware Explore | vmworld, vm world, вмворлд, vmware vmworld, вммворлд | 0.006 | VMware Explore | vmworld, vm world
Data + AI Summit | spark summit, databricks summit, data ai summit, дата ай саммит, spark+ai summit, спарк саммит | 0.006 | Data + AI Summit | spark summit, databricks summit, data ai summit
Snowflake Summit | сноуфлейк саммит, snowflake | 0.004 | Snowflake Summit |
Strata Data Conference | strata, страта, strata conference, o'reilly strata | 0.003 | Strata Data Conference | strata
QCon | кьюкон, qcon london, qcon san francisco | 0.008 | QCon | qcon london, qcon san francisco
OSCON | оскон, o'reilly oscon, o reilly oscon | 0.004 | OSCON | o'reilly oscon
Open Source Summit | linuxcon, линуксконф, linux con, oss summit, linux foundation open source summit | 0.006 | Open Source Summit | linuxcon, oss summit, linux foundation open source summit
EuroPython | юро пайтон, европайтон, europython conference | 0.006 | EuroPython | europython conference
PyData | пайдата, pydata conference, пай дата | 0.005 | PyData | pydata conference
SciPy Conference | scipy, сайпай, scipy conf | 0.002 | SciPy Conference | scipy, scipy conf
GopherCon | гоферкон, gophercon uk, gophercon eu | 0.004 | GopherCon | gophercon uk, gophercon eu
RubyConf | рубиконф, ruby conf | 0.003 | RubyConf | ruby conf
JSConf | джейэсконф, js conf | 0.004 | JSConf | js conf
React Conf | реакт конф, reactconf, react conf | 0.005 | React Conf | reactconf
DockerCon | докерконф, докер кон, docker con | 0.006 | DockerCon | docker con
Strange Loop | стрэндж луп, странный цикл | 0.002 | Strange Loop |
DevOpsDays | девопс дейз, devops days, девопсдейз | 0.005 | DevOpsDays | devops days
Money20/20 | money 20/20, мани 20 20, money2020 | 0.002 | Money20/20 | money 20/20, money2020
Hackaday Supercon | supercon, hackaday con, хакадей суперкон | 0.0012 | Hackaday Supercon | supercon
Maker Faire | мейкер фейр, мейкер фэйр | 0.004 | Maker Faire |
Re:publica | republica, ре:публика, република | 0.0015 | re:publica | republica
Devoxx | девокс, devoxx belgium | 0.003 | Devoxx | devoxx belgium
NDC | ndc oslo, ndc london, ndc конференция | 0.002 | NDC | ndc oslo, ndc london
GOTO | goto conference, goto chicago, goto amsterdam, гото, goto copenhagen | 0.002 | GOTO Conference | goto, goto chicago
"""
ROWS5 = (
    [("tedx", "это конференция идей, а не IT-конференция", "a general ideas conference, not an IT conference"),
     ("ted", "это конференция идей, а не IT-конференция", "a general ideas conference, not an IT conference"),
     ("хакатон", "это формат соревнования, а не регулярная конференция", "hackathon", "a contest format, not a recurring conference"),
     ("hackathon", "это формат соревнования, а не регулярная конференция", "a contest format, not a recurring conference"),
     ("митап", "это формат встречи, а не регулярная конференция", "meetup", "a meeting format, not a recurring conference"),
     ("meetup", "это формат встречи, а не регулярная конференция", "a meeting format, not a recurring conference"),
     ("webinar", "это онлайн-лекция, а не конференция", "an online lecture, not a conference"),
     ("вебинар", "это онлайн-лекция, а не конференция", "webinar", "an online lecture, not a conference"),
     ("конференция", "нужно назвать конкретное событие", "conference", "name a specific event"),
     ("comic con", "это конференция о комиксах и кино, а не об IT", "a comics and film convention, not an IT conference"),
     ("олимпиада", "это не конференция", "olympiad", "not a conference")]
)

# ---------------- i8r6 processor maker or family ----------------
# Golden: en.wikipedia.org/wiki/Transmeta (read 2026-12-31): Crusoe, "Transmeta's first processor family", launched in
# January 2000, combined a VLIW core with Code Morphing Software that handles x86 instructions; "Linus Torvalds (a former
# employee of Transmeta)".
R6 = """
Intel | интел, интэл, intel corporation, интел корпорейшн | 0.25 | Intel | intel corporation
AMD | амд, advanced micro devices, эй эм ди, эмд | 0.2 | AMD | advanced micro devices
Apple Silicon | apple m1, m1, m2, m3, m4, apple m2, эппл силикон, apple m series, эпл силикон, чипы apple, apple a14, м1, м2, apple m, apple silicon m1 | 0.1 | Apple Silicon | apple m1, m1, m2, m3, m4, apple m series, apple m
Qualcomm Snapdragon | snapdragon, qualcomm, куалком, сндрагон, снэпдрэгон, снапдрагон, квалкомм, qualcomm snapdragon | 0.08 | Qualcomm Snapdragon | snapdragon, qualcomm
ARM | арм, arm holdings, cortex, arm cortex, кортекс, arm architecture | 0.06 | ARM | arm holdings, cortex, arm cortex
NVIDIA | нвидиа, нвидия, nvidia geforce, geforce, джифорс, rtx | 0.04 | NVIDIA | nvidia geforce, geforce, rtx
Core i7 | intel core, core i5, core i3, core i9, core i7, intel core i7, интел кор, core ultra, кор ай 7, intel core i5 | 0.02 | Intel Core | core i3, core i5, core i7, core i9, core ultra
Ryzen | райзен, amd ryzen, ryzen 5, ryzen 7, ryzen 9, райзен 5, райзен 7 | 0.06 | Ryzen | amd ryzen, ryzen 5, ryzen 7, ryzen 9
Samsung Exynos | exynos, экзинос, эксинос, samsung | 0.012 | Samsung Exynos | exynos, samsung
MediaTek | медиатек, mediatek dimensity, dimensity, димэнсити, helio, mtk | 0.02 | MediaTek | mediatek dimensity, dimensity, helio, mtk
Huawei Kirin | kirin, кирин, hisilicon, хайсиликон, huawei hisilicon | 0.01 | Huawei Kirin | kirin, hisilicon
Pentium | пентиум, intel pentium, пень, пентиум 4 | 0.04 | Pentium | intel pentium, pentium 4
Celeron | целерон, intel celeron, селерон | 0.015 | Celeron | intel celeron
Xeon | ксеон, зеон, intel xeon, ксеон | 0.012 | Xeon | intel xeon
Intel Atom | atom, атом, intel atom | 0.008 | Intel Atom | atom
Itanium | итаниум, intel itanium, ia-64, ia64 | 0.005 | Itanium | intel itanium, ia-64, ia64
Athlon | атлон, amd athlon | 0.012 | Athlon | amd athlon
Threadripper | тредриппер, amd threadripper, трэдриппер | 0.006 | Threadripper | amd threadripper
EPYC | эпик, амд эпик, amd epyc | 0.01 | EPYC | amd epyc
Opteron | оптерон, amd opteron | 0.004 | Opteron | amd opteron
Phenom | феном, amd phenom | 0.004 | Phenom | amd phenom
Sempron | семпрон | 0.003 | Sempron |
IBM POWER | power, power9, power10, пауэр, ibm power9, power7, power8, ibm power10 | 0.008 | IBM POWER | power, power9, power10
PowerPC | power pc, пауэрписи, ppc, паверпс, пауэр пи си | 0.01 | PowerPC | power pc, ppc
Motorola 68000 | motorola, моторола, 68000, m68k, 68k, motorola 68k, mc68000, моторола 68000 | 0.012 | Motorola 68000 | motorola, 68000, m68k, 68k, motorola 68k
Zilog Z80 | z80, зилог, zilog, зет 80, зилог z80, зет80 | 0.01 | Zilog Z80 | z80, zilog
MOS 6502 | 6502, mos technology, mos 6502, моc 6502, 6510 | 0.008 | MOS 6502 | 6502, mos technology
Intel 4004 | 4004, интел 4004, i4004 | 0.008 | Intel 4004 | 4004
Intel 8086 | 8086, x86, интел 8086, 8088, 80286, 80386, 80486, 286, 386, 486 | 0.012 | Intel 8086 | 8086, 8088, 80286, 80386, 80486
SPARC | спарк, sun sparc, sparc sun, ultrasparc, sun microsystems, sun | 0.008 | SPARC | sun sparc, ultrasparc, sun microsystems
MIPS | мипс, mips technologies, mips r4000 | 0.01 | MIPS | mips technologies
RISC-V | risc v, риск-v, риск five, risc five, риск 5, riscv, рискв | 0.02 | RISC-V | risc v, riscv, risc five
Эльбрус | elbrus, мцст, mcst, mcst elbrus, эльбрус-8с, эльбрус 8с, эльбрус-2000, эльбрус 2000 | 0.014 | Elbrus | mcst, mcst elbrus, elbrus-8c
Байкал | baikal, baikal electronics, байкал электроникс, байкал-т1, байкал-м, байкал m, baikal-t1, baikal-m | 0.01 | Baikal | baikal electronics, baikal-t1, baikal-m
Texas Instruments | ti, тексас инструментс, тексас инструмент, texas instrument | 0.01 | Texas Instruments | ti
Broadcom | бродком, броадком | 0.004 | Broadcom |
Marvell | марвелл | 0.002 | Marvell |
Fujitsu A64FX | a64fx, fujitsu, фудзицу, фуджицу, a64fx fugaku, фугаку | 0.002 | Fujitsu A64FX | a64fx, fujitsu
Loongson | лунсон, лоонгсон, godson, loongson 3a | 0.003 | Loongson | godson, loongson 3a
Zhaoxin | чжаосинь, zhaoxin kaixian, kaixian | 0.0012 | Zhaoxin | kaixian
Cyrix | сайрикс, cyrix 6x86, 6x86 | 0.003 | Cyrix | cyrix 6x86
VIA | via technologies, виа, via c3, via nano, nano via | 0.003 | VIA | via technologies, via c3, via nano
Transmeta | трансмета, transmeta crusoe, crusoe, крузо, efficeon, эффисеон | 0.0012 | Transmeta | transmeta crusoe, crusoe, efficeon
NEC | нек, nec v20, v20 | 0.002 | NEC | nec v20
Hitachi SuperH | superh, суперх, hitachi, sh-4, sh4, хитачи | 0.002 | Hitachi SuperH | superh, hitachi, sh-4
Atmel AVR | avr, атмел, atmel, ардуино avr, atmega, atmega328, atmega328p, atmega16 | 0.012 | Atmel AVR | avr, atmel, atmega
STM32 | stm, stmicroelectronics, стм32, st micro, stm 32, stmicro, st microelectronics, стмикро | 0.01 | STM32 | stm, stmicroelectronics, stmicro
ESP32 | espressif, эспрессиф, esp8266, esp 32, есп32 | 0.01 | ESP32 | espressif, esp8266
RP2040 | rp2040 pico, raspberry pi pico, pico, rp2350 | 0.004 | RP2040 | raspberry pi pico, pico, rp2350
Microchip PIC | pic, пик, microchip, пик микроконтроллер, pic16, pic18, pic32 | 0.005 | Microchip PIC | pic, microchip, pic16
Cell | cell broadband engine, cell be, ibm cell, сell | 0.003 | Cell | cell broadband engine, cell be, ibm cell
DEC Alpha | alpha, альфа, dec, дек альфа, alpha axp | 0.003 | DEC Alpha | alpha, dec, alpha axp
PA-RISC | pa risc, hp pa-risc, па риск, hp pa risc | 0.0012 | PA-RISC | pa risc, hp pa-risc
Google Tensor | tensor, тензор, google tpu, tpu, tensor g3, тпу | 0.006 | Google Tensor | tensor, google tpu, tpu
AWS Graviton | graviton, гравитон, aws graviton, graviton3, graviton2 | 0.004 | AWS Graviton | graviton, graviton3, graviton2
Ampere Altra | ampere, ампер, ampere computing, altra | 0.002 | Ampere Altra | ampere, ampere computing, altra
Cerebras | серебрас, cerebras wse, wafer scale engine, wse | 0.0012 | Cerebras | cerebras wse, wafer scale engine, wse
Groq | грок, groq lpu, lpu | 0.0012 | Groq | groq lpu, lpu
Tenstorrent | тенсторрент, tenstorrent grayskull | 0.0008 | Tenstorrent |
Graphcore | графкор, graphcore ipu, ipu | 0.0008 | Graphcore | graphcore ipu, ipu
Cortex-M | cortex m, кортекс m, cortex-m0, cortex-m4, cortex m4, cortex m0 | 0.004 | Cortex-M | cortex m, cortex-m0, cortex-m4
NVIDIA Tegra | tegra, тегра, nvidia tegra | 0.003 | NVIDIA Tegra | tegra
Intel Core 2 | core 2 duo, core 2, core2duo, core 2 quad, кор 2 дуо, core2 | 0.01 | Intel Core 2 | core 2 duo, core2duo, core 2 quad
AMD Radeon | radeon, радеон, amd radeon, ати, ati, ати радеон | 0.012 | AMD Radeon | radeon, ati
Apple A-series | a15, a16, a17, a14 bionic, a-series apple, apple a15, apple a17, apple a-series chip | 0.004 | Apple A-series | a15, a16, a17, apple a15, apple a17
Intel Arc | arc, интел арк, intel arc gpu, arc a770 | 0.003 | Intel Arc | arc, intel arc gpu
Intel Pentium Pro | pentium pro | 0.0008 | Intel Pentium Pro |
Zen | zen 2, zen 3, zen 4, zen 5, дзен amd, дзен архитектура, амд дзен | 0.004 | Zen | zen 2, zen 3, zen 4, zen 5
Mali | arm mali, мали | 0.002 | Mali | arm mali
Adreno | адрено, qualcomm adreno | 0.002 | Adreno | qualcomm adreno
Cortex-A | cortex a, cortex-a53, cortex-a72, cortex a53, cortex a72, cortex-a76 | 0.003 | Cortex-A | cortex a, cortex-a53, cortex-a72
Unisoc | юнисок, spreadtrum, спредтрам, unisoc tiger | 0.0015 | Unisoc | spreadtrum
Rockchip | рокчип, rockchip rk3588, rk3588 | 0.0015 | Rockchip | rk3588
Allwinner | оллвиннер, олвиннер, аллвиннер | 0.0012 | Allwinner |
Amlogic | амлоджик | 0.0008 | Amlogic |
Нейрокомпьютер | | 0.0003 | |
"""
R6 = "\n".join(l for l in R6.split("\n") if "| 0.0003 | |" not in l)
ROWS6 = (
    [("windows", "это операционная система, а не процессор", "an operating system, not a processor"),
     ("android", "это операционная система, а не процессор", "an operating system, not a processor"),
     ("linux", "это операционная система, а не процессор", "an operating system, not a processor"),
     ("dell", "это производитель компьютеров, а не процессоров", "a computer maker, not a processor maker"),
     ("hp", "это производитель компьютеров, а не процессоров", "a computer maker, not a processor maker"),
     ("lenovo", "это производитель компьютеров, а не процессоров", "a computer maker, not a processor maker"),
     ("asus", "это производитель плат и компьютеров, а не процессоров", "a board and computer maker, not a processor maker"),
     ("tsmc", "это фабрика, производящая чужие чипы, а не разработчик процессоров", "a foundry making other firms' chips, not a processor designer"),
     ("asml", "это производитель оборудования для чипов, а не процессоров", "a chip equipment maker, not a processor maker"),
     ("ddr5", "это память, а не процессор", "memory, not a processor"),
     ("ssd", "это накопитель, а не процессор", "a drive, not a processor"),
     ("процессор", "нужно назвать конкретного производителя или линейку", "processor", "name a specific maker or family"),
     ("cpu", "нужно назвать конкретного производителя или линейку", "name a specific maker or family")]
)

# ---------------- i8r7 mascot of a language, OS or tech product ----------------
# Golden: en.wikipedia.org/wiki/Plan_9_from_Bell_Labs (read 2026-12-31): image caption "Glenda, the Plan 9 mascot in a
# space suit, drawn by Renée French."
R7 = """
Тукс | tux, пингвин, пингвин linux, linux пингвин, пингвин тукс, tux linux, пингвин линукса | 0.25 | Tux | penguin, linux penguin, linux mascot
Гофер | gopher, суслик, голанг суслик, go gopher, сурок go, gopher go, суслик go | 0.12 | Gopher | go gopher, golang gopher
Октокот | octocat, осьминог github, кот github, осьминогокот, github octocat, кот-осьминог | 0.1 | Octocat | github octocat, github mascot
Андроид | android robot, зелёный робот, зеленый робот, bugdroid, андроид робот, робот android, робот андроид, android | 0.1 | Android robot | bugdroid, android, green robot
Beastie | бисти, бестия bsd, чёртик bsd, черт bsd, чертёнок bsd, демон bsd, freebsd daemon, bsd daemon, чертик freebsd, чёртик freebsd | 0.05 | Beastie | bsd daemon, freebsd daemon
Моби Дик | moby dick, moby, кит docker, кит докера, docker whale, кит, докер кит, whale | 0.06 | Moby | moby dick, docker whale, docker whale mascot
Ферис | ferris, краб rust, краб ферис, crab, rust crab, краб | 0.05 | Ferris | rust crab, crab
Слоник | слон postgresql, slonik, слоник postgresql, слон postgres, слон postgresql, слоник postgres | 0.04 | Slonik | postgresql elephant
elePHPant | elephpant, слон php, php слон, слоник php, элефпхант | 0.03 | elePHPant | elephpant, php elephant
Вилбер | wilber, gimp wilber, собака gimp, животное gimp | 0.025 | Wilber | gimp mascot
Конки | konqi, дракон kde, зелёный дракон kde, konqi kde | 0.02 | Konqi | kde dragon, kde mascot
Дюк | duke, duke java, java duke, дюк java, дюк джава | 0.04 | Duke | java duke, java mascot
Пафи | puffy, openbsd puffy, иглобрюх openbsd, рыба-фугу openbsd, рыба openbsd, иглобрюх, fugu openbsd | 0.012 | Puffy | openbsd puffy, openbsd pufferfish
Гекко | geeko, хамелеон suse, ящерица suse, suse chameleon, хамелеон opensuse, opensuse geeko | 0.012 | Geeko | suse chameleon, opensuse chameleon
Снуу | snoo, reddit snoo, инопланетянин reddit, alien reddit, альен reddit, снуу reddit | 0.015 | Snoo | reddit alien, reddit mascot
Тануки | tanuki, gitlab tanuki, енотовидная собака gitlab, енот gitlab, gitlab енот | 0.012 | Tanuki | gitlab tanuki, gitlab raccoon dog
Ларри-корова | larry the cow, ларри корова, larry cow, корова gentoo, gentoo корова, ларри | 0.004 | Larry the Cow | larry cow, gentoo cow
Дживс Дженкинс | jenkins, дворецкий jenkins, jenkins butler, дворецкий дженкинс, дженкинс, дворецкий | 0.025 | Jenkins | jenkins butler, butler
Коди | kodee, kodee kotlin, кодий, коди kotlin | 0.003 | Kodee | kodee kotlin
Скретч-кот | scratch cat, кот scratch, кот скретч, кот из scratch, scratch | 0.02 | Scratch Cat | scratch mascot
Ящерица Mozilla | mozilla lizard, lizard mozilla, mozilla dino, динозавр mozilla, mozilla, ящер mozilla | 0.004 | Mozilla lizard | mozilla dino, mozilla dinosaur
Файрфокс лис | firefox, огненный лис, лис firefox, лис, огненная лиса, лиса firefox, firefox fox, красная панда firefox, firefox panda, фаерфокс | 0.03 | Firefox fox | firefox, firefox mascot, fox
Питон | python snake, змея python, змея питон, python, змея | 0.05 | Python snakes | python snake, python, snake
Глэнда | glenda, глэнда plan 9, зайчик plan 9, кролик plan 9, plan 9 bunny, plan9 bunny, plan 9 mascot, глэнда кролик, glenda bunny | 0.0012 | Glenda | glenda plan 9, plan 9 bunny, plan 9 mascot
Скрепыш | clippy, скрепка office, скрепка word, скрепка, скрепка майкрософт, clippit, скрепка ms office, office assistant, скрепка клиппи, клиппи | 0.1 | Clippy | clippit, office assistant, paperclip, paperclip office
Солнечная система Sun | | 0.0003 | |
Пингвин Mastodon | | 0.0003 | |
Мастодонт | mastodon, слон mastodon, mastodon elephant, слон мастодон, mastodon mascot | 0.006 | Mastodon | mastodon elephant, mastodon mascot
Твиттер птица | twitter bird, larry bird, ларри птица, птица twitter, птичка twitter, синяя птичка, птичка твиттера, twitter, твиттер птичка | 0.04 | Twitter bird | larry bird, twitter, blue bird, twitter blue bird
Золотой Cursor | | 0.0003 | |
Кот Hacktoberfest | | 0.0003 | |
Кролик Rabbit | rabbitmq rabbit, кролик rabbitmq, rabbitmq, кролик | 0.004 | RabbitMQ rabbit | rabbitmq, rabbit
Дельфин MySQL | sakila, сакила, mysql dolphin, дельфин mysql, дельфин, dolphin mysql, dolphin | 0.02 | Sakila | mysql dolphin, dolphin
Тюлень MariaDB | mariadb seal, морской котик mariadb, морской лев mariadb, seal mariadb, тюлень mariadb, mariadb sea lion, морской лев, сивилла, seal | 0.003 | MariaDB seal | mariadb sea lion, mariadb sea otter, seal
Нептун-кальмар | | 0.0003 | |
Ruby Matz Ruby | | 0.0003 | |
Слон Hadoop | hadoop elephant, hadoop слон, слон hadoop, слон хадуп, слоник hadoop, хадуп слон, жёлтый слон, жёлтый слон hadoop, yellow elephant | 0.012 | Hadoop elephant | hadoop, yellow elephant, hadoop yellow elephant
Пчела Spark | | 0.0003 | |
Сова Duolingo | duo, дуо, duolingo owl, сова duolingo, сова дуолинго, сова | 0.02 | Duo | duolingo owl, owl
Лис Wolfram | | 0.0003 | |
Пингвинёнок Hack | | 0.0003 | |
Попугай | | 0.0003 | |
Кот Хаскелл | | 0.0003 | |
Лиса GitLab | | 0.0003 | |
Кролик Arch | | 0.0003 | |
Хамелеон Opera | | 0.0003 | |
Кролик Gentoo | | 0.0003 | |
Зеленый динозавр Chrome | динозавр chrome, chrome dino, t-rex chrome, динозаврик chrome, динозаврик | 0.01 | Chrome dino | t-rex chrome, dino
Кот Ruby | | 0.0003 | |
Панда Rust | | 0.0003 | |
Енот Rust | | 0.0003 | |
Пингвин Linux Mint | | 0.0003 | |
Гепард | | 0.0003 | |
Капибара | | 0.0003 | |
Бобёр | | 0.0003 | |
"""
R7 = "\n".join(l for l in R7.split("\n") if "| 0.0003 | |" not in l and not l.endswith("| 0.0005 | |"))
ROWS7 = (
    [("логотип", "нужно назвать конкретного персонажа", "logo", "name a specific character"),
     ("маскот", "нужно назвать конкретного персонажа", "mascot", "name a specific character"),
     ("талисман", "нужно назвать конкретного персонажа", "name a specific character"),
     ("mascot", "нужно назвать конкретного персонажа", "name a specific character"),
     ("alexa", "это голосовой помощник, а не талисман", "a voice assistant, not a mascot"),
     ("siri", "это голосовой помощник, а не талисман", "a voice assistant, not a mascot"),
     ("mario", "это герой игры, а не талисман технологии", "a game character, not a tech mascot"),
     ("pikachu", "это герой игры, а не талисман технологии", "a game character, not a tech mascot"),
     ("яблоко", "это логотип, а не персонаж", "apple logo", "a logo, not a character"),
     ("windows", "это название ОС, а не талисман", "the name of an OS, not a mascot")]
)

rare = [
    P("i8r1", "Назовите функцию Excel", "Названия на русском тоже подойдут, как ВПР",
      "Name an Excel function", "Russian names count too, like ВПР",
      ["функция", "функция excel", "формула"], ["function", "excel function", "excel", "formula", "the", "a"], R1, ROWS1,
      "Засчитывать функции листа Microsoft Excel, в том числе новые (XLOOKUP, LET, LAMBDA). Название на английском и его русская локализация (VLOOKUP и ВПР) считаются одним ответом. Функции VBA, функции Google Таблиц, которых нет в Excel, возможности программы (сводные таблицы, Power Query, макросы) и общие слова не засчитывать.",
      "Count Microsoft Excel worksheet functions, including new ones (XLOOKUP, LET, LAMBDA). The English name and its Russian localisation (VLOOKUP and ВПР) are one answer. VBA functions, Google Sheets functions absent from Excel, program features (pivot tables, Power Query, macros) and generic words do not count.",
      ("LAMBDA", "после её появления в декабре 2020 года Excel стал полным по Тьюрингу: с ней можно писать собственные рекурсивные функции прямо в ячейках",
       "after it was introduced in December 2020, Excel became Turing complete: it lets you write your own recursive functions right in cells")),
    P("i8r2", "Назовите метрику расстояния или сходства", "Для векторов, строк или распределений, как евклидово расстояние",
      "Name a distance or similarity measure", "For vectors, strings or distributions, like Euclidean distance",
      ["расстояние", "метрика", "мера", "сходство", "коэффициент"], ["distance", "metric", "measure", "similarity", "the", "a"], R2, ROWS2,
      "Засчитывать меры расстояния и сходства для векторов, множеств, строк, распределений и графов (евклидово, косинусное, Левенштейна, Жаккара, KL-дивергенция). Название расстояния и мера сходства того же вида (косинусное расстояние и косинусное сходство) считаются одним ответом. Общие слова («расстояние», «метрика»), метрики качества моделей (accuracy, F1) и алгоритмы (k-means) не засчитывать.",
      "Count distance and similarity measures for vectors, sets, strings, distributions and graphs (Euclidean, cosine, Levenshtein, Jaccard, KL divergence). A distance and the similarity of the same kind (cosine distance and cosine similarity) are one answer. Generic words (distance, metric), model quality metrics (accuracy, F1) and algorithms (k-means) do not count.",
      ("Расстояние Чебышёва", "в шахматах это минимальное число ходов короля между двумя клетками доски, поэтому его ещё называют расстоянием шахматной доски",
       "on a chessboard it is the minimum number of moves a king needs to go between two squares, so it is also called the chessboard distance")),
    P("i8r3", "Назовите ИИ-инструмент, который создаёт картинки, видео или музыку", "Нейросеть или сервис, как Midjourney",
      "Name an AI tool that generates images, video or music", "A neural network or service, like Midjourney",
      ["нейросеть", "ии", "ai", "сервис"], ["ai", "tool", "generator", "the", "a"], R3, ROWS3,
      "Засчитывать нейросети и сервисы, которые создают изображения, видео или музыку по описанию (Midjourney, DALL-E, Sora, Suno). Разные версии одного инструмента (DALL-E 2 и DALL-E 3) считаются одним ответом. Чат-боты, которые только пишут текст, редакторы без генерации (Photoshop без нейросети) и общие слова («нейросеть», «ИИ») не засчитывать.",
      "Count neural networks and services that create images, video or music from a description (Midjourney, DALL-E, Sora, Suno). Different versions of one tool (DALL-E 2 and DALL-E 3) are one answer. Chatbots that only write text, editors without generation (Photoshop without a neural network) and generic words (neural network, AI) do not count.",
      ("Craiyon", "раньше он назывался DALL-E Mini, пока в июне 2022 года OpenAI не потребовала сменить имя",
       "it used to be called DALL-E Mini until OpenAI asked for a name change in June 2022")),
    P("i8r4", "Назовите вид тестирования ПО", "Как модульное тестирование",
      "Name a type of software testing", "Like unit testing",
      ["тестирование", "тест", "вид тестирования"], ["testing", "test", "tests", "the", "a"], R4, ROWS4,
      "Засчитывать виды и техники тестирования программного обеспечения: по уровню (модульное, интеграционное), по цели (нагрузочное, регрессионное, безопасности), по знанию кода (белый и чёрный ящик) и специальные техники (фаззинг, мутационное). Ручное и автоматизированное считаются разными видами. Методологии (TDD, BDD), инструменты (pytest, Selenium) и общие слова («тестирование») не засчитывать.",
      "Count types and techniques of software testing: by level (unit, integration), by goal (load, regression, security), by code knowledge (white and black box) and special techniques (fuzzing, mutation). Manual and automated testing are different types. Methodologies (TDD, BDD), tools (pytest, Selenium) and the bare word testing do not count.",
      ("Мутационное тестирование", "его предложил Ричард Липтон ещё студентом в 1971 году: в код специально вносят мелкие ошибки и смотрят, заметят ли их тесты",
       "Richard Lipton proposed it as a student in 1971: small bugs are inserted into the code on purpose to see whether the tests notice them")),
    P("i8r5", "Назовите IT-конференцию", "Любую, как Google I/O",
      "Name a tech conference", "Any, like Google I/O",
      ["конференция", "it конференция", "событие"], ["conference", "conf", "summit", "the", "a"], R5, ROWS5,
      "Засчитывать IT-конференции, саммиты и выставки, посвящённые технологиям: фирменные (WWDC, Build), отраслевые (HighLoad++, KubeCon), научные (NeurIPS) и хакерские (DEF CON). Разные годы и города одной конференции считаются одним ответом. Хакатоны, митапы, вебинары, общие слова («конференция») и неайтишные события (TED) не засчитывать.",
      "Count tech conferences, summits and expos devoted to technology: company events (WWDC, Build), industry ones (HighLoad++, KubeCon), academic ones (NeurIPS) and hacker ones (DEF CON). Different years and cities of one conference are one answer. Hackathons, meetups, webinars, the bare word conference and non-tech events (TED) do not count.",
      ("Chaos Communication Congress", "его проводит немецкий Chaos Computer Club, и с 1984 года он регулярно проходит в конце года",
       "it is run by the German Chaos Computer Club and has taken place regularly at the end of the year since 1984")),
    P("i8r6", "Назовите производителя процессоров или их семейство", "Телефонные и серверные тоже считаются, как Intel",
      "Name a processor maker or family", "Phones and servers count, like Intel",
      ["процессор", "чип", "производитель", "семейство"], ["processor", "cpu", "chip", "maker", "family", "the", "a"], R6, ROWS6,
      "Засчитывать производителей процессоров и семейства процессоров: настольные, серверные, мобильные и встраиваемые (Intel, Ryzen, Snapdragon, Z80). Видеочипы NVIDIA и AMD Radeon тоже принимаются. Модели одного семейства (Core i5 и Core i7) считаются одним ответом. Операционные системы, производители компьютеров, фабрики (TSMC) и общие слова («процессор») не засчитывать.",
      "Count processor makers and processor families: desktop, server, mobile and embedded (Intel, Ryzen, Snapdragon, Z80). NVIDIA and AMD Radeon graphics chips are accepted too. Models of one family (Core i5 and Core i7) are one answer. Operating systems, computer makers, foundries (TSMC) and the bare word processor do not count.",
      ("Transmeta", "её первый процессор Crusoe вышел в январе 2000 года: внутри был ядро VLIW, а команды x86 на лету переводила программа Code Morphing Software; в компании работал Линус Торвальдс",
       "its first processor Crusoe launched in January 2000: inside was a VLIW core and Code Morphing Software translated x86 instructions on the fly; Linus Torvalds worked at the company")),
    P("i8r7", "Назовите талисман языка, ОС или IT-продукта", "По имени или по описанию, как пингвин Linux",
      "Name the mascot of a language, OS or tech product", "By name or description, like the Linux penguin",
      ["талисман", "маскот", "персонаж"], ["mascot", "character", "the", "a"], R7, ROWS7,
      "Засчитывать талисманы и персонажи, которые представляют язык программирования, ОС или IT-продукт: по имени (Tux) или по описанию (пингвин Linux). Одного персонажа под разными названиями считать одним ответом. Логотипы без персонажа, голосовых помощников, героев игр и общие слова («маскот») не засчитывать.",
      "Count mascots and characters that represent a programming language, OS or tech product: by name (Tux) or by description (Linux penguin). One character under different names is one answer. Logos without a character, voice assistants, game heroes and the bare word mascot do not count.",
      ("Глэнда", "розовый кролик в скафандре, талисман операционной системы Plan 9 от Bell Labs; нарисовала его Рене Френч",
       "a bunny in a space suit, the mascot of the Plan 9 operating system from Bell Labs; drawn by Renée French")),
]

write_day(8, rare, OUT, EN_OUT, "gen_it_day8.py")
