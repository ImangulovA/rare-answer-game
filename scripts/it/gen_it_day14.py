"""Generate content/it/days/day14.json and content/it/en/day14_en.txt (IT Edition day 14 = 2027-01-14).

Usage (from the project folder):
    python scripts/it/gen_it_day14.py content/it/days/day14.json content/it/en/day14_en.txt
    python scripts/add_en.py content/it/days/day14.json content/it/en/day14_en.txt
    python scripts/it/verify_it_day.py content/it/days/day14.json

Prompts: content/it/candidates_days7-30.json, ids i14r1..i14r7. Spec: docs/IT_EDITION_ANSWERS_SPEC.md.
Answer line: Ru | ru aliases | share | En | en aliases (empty En = same as Ru, filled by it_util_d14_17.fill).
Shares are eyeball estimates (unverified). Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402
from it_util_d14_17 import fill  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i14r1 term starting with "data" ----------------
# Golden: en.wikipedia.org/wiki/Data_smog (read 2026-12-31): "Shenk's original term "data smog" was added to the
# Oxford English Dictionary." (2004); the article calls it "a 1997 book by journalist David Shenk".
R1 = """
Data science | дата сайенс, наука о данных, датасайенс, data sciences | 0.2
Database | data base, база данных, бд, датабаза, дата база | 0.12
Data structure | data structures, структура данных, структуры данных, дата структура | 0.1
Data warehouse | datawarehouse, хранилище данных, dwh, дата варехаус, дата хаус, дата склад | 0.07
Data lake | datalake, озеро данных, дата лейк | 0.06
Data mining | datamining, майнинг данных, интеллектуальный анализ данных, добыча данных, дата майнинг | 0.045
Data frame | dataframe, датафрейм, дата фрейм | 0.05
Dataset | data set, датасет, набор данных, дата сет | 0.06
Data center | data centre, datacenter, дата-центр, центр обработки данных, цод, датацентр, дата центр | 0.035
Data type | data types, datatype, тип данных, типы данных | 0.035
Data analysis | data analytics, анализ данных, дата аналитика, аналитика данных | 0.04
Data scientist | дата сайентист, датасайентист, ученый по данным | 0.025
Data engineer | инженер данных, дата инженер, дата-инженер | 0.02
Data analyst | аналитик данных, дата аналитик | 0.02
Data engineering | инженерия данных, дата инжиниринг | 0.025
Data pipeline | data pipelines, пайплайн данных, дата пайплайн | 0.025
Data model | data models, модель данных | 0.02
Data modeling | data modelling, моделирование данных | 0.008
Data mart | datamart, витрина данных, дата март, витрина | 0.012
Data governance | управление данными, дата гавернанс | 0.008
Data quality | качество данных | 0.01
Data leakage | data leak, утечка данных, утечка | 0.012
Data visualization | data visualisation, data viz, dataviz, визуализация данных | 0.01
Data cleaning | data cleansing, data scrubbing, очистка данных, чистка данных | 0.008
Data wrangling | data munging, data preparation, обработка данных вручную | 0.004
Data augmentation | аугментация данных, аугментация | 0.01
Data drift | data shift, дрейф данных | 0.004
Data lineage | линидж данных, происхождение данных | 0.003
Data catalog | data catalogue, каталог данных | 0.004
Data mesh | дата меш | 0.004
Data fabric | дата фабрик | 0.002
Data lakehouse | lakehouse, дата лейкхаус | 0.004
Data vault | дата волт | 0.002
Data integrity | целостность данных | 0.006
Data security | безопасность данных | 0.004
Data privacy | приватность данных, конфиденциальность данных | 0.004
Data protection | защита данных | 0.004
Data migration | миграция данных | 0.005
Data normalization | data normalisation, нормализация данных | 0.005
Data architect | архитектор данных | 0.003
Data steward | дата стюард | 0.0008
Data dictionary | словарь данных | 0.003
Data definition language | ddl, язык определения данных | 0.004
Data manipulation language | dml, язык манипуляции данными | 0.004
Data link layer | канальный уровень, уровень передачи данных | 0.005
Data segment | сегмент данных | 0.002
Data bus | шина данных | 0.004
Data race | гонка данных | 0.003
Data URI | data url, data uri scheme | 0.002
Data class | dataclass, датакласс, дата класс | 0.012
Data matrix | datamatrix, дата матрикс | 0.002
Data loader | dataloader, дата лоадер | 0.004
Data compression | сжатие данных | 0.006
Data encryption | шифрование данных | 0.005
Data Encryption Standard | des, стандарт шифрования данных | 0.008
Data Execution Prevention | dep | 0.001
Data General | дата дженерал | 0.0008
Data diode | дата диод | 0.0005
Data remanence | остаточные данные | 0.0006
Data dredging | data fishing, data snooping, p-hacking, p hacking | 0.0012
Data smog | дата смог | 0.001
Data deduplication | dedup, дедупликация данных, дедупликация | 0.002
Data sharding | шардирование данных, шардирование | 0.003
Data replication | репликация данных | 0.002
Data sovereignty | суверенитет данных | 0.001
Data residency | | 0.0006
Data contract | дата контракт | 0.003
Data observability | | 0.002
Data product | дата продукт | 0.002
Data literacy | | 0.0006
Data storytelling | | 0.0015
Data journalism | дата-журналистика, дата журналистика | 0.0012
Data broker | брокер данных | 0.001
Data portability | | 0.0005
Data transfer object | dto | 0.003
Data access object | dao | 0.0015
Data mapper | | 0.0006
Data hub | | 0.001
Data fusion | | 0.0006
Data point | точка данных | 0.003
Data stream | data streaming, поток данных | 0.003
Data processing | обработка данных | 0.008
Data collection | сбор данных | 0.006
Data labeling | data annotation, data labelling, разметка данных | 0.006
Data imputation | импутация данных | 0.0015
Data ingestion | | 0.004
Data transformation | преобразование данных | 0.003
Data profiling | профилирование данных | 0.0015
"""
ROWS1 = [
    ("big data", "первое слово здесь big, а не data", "bigdata", "the first word here is big, not data"),
    ("metadata", "слово начинается с meta, а не с data", "meta data", "the word starts with meta, not data"),
    ("datum", "это единственное число от data, а не термин", "the singular of data, not a term"),
    ("data", "нужен термин из двух слов, а не одно слово data", "a term of two words is needed, not the word data alone"),
    ("термин", "нужно назвать конкретный термин", "term", "name a specific term"),
]

# ---------------- i14r2 sampling method ----------------
# Golden: en.wikipedia.org/wiki/Thompson_sampling (read 2026-12-31): "Thompson sampling was originally described by
# Thompson in 1933."
R2 = """
Simple random sampling | random sampling, srs, простая случайная выборка, случайная выборка, случайный отбор, random sample | 0.2
Stratified sampling | stratified random sampling, stratified, стратифицированная выборка, стратификация | 0.15
Cluster sampling | кластерная выборка | 0.04
Systematic sampling | систематическая выборка | 0.04
Convenience sampling | удобная выборка | 0.025
Snowball sampling | метод снежного кома, снежный ком | 0.025
Quota sampling | квотная выборка | 0.02
Bootstrap | бутстрэп, бутстрап, bootstrapping, bootstrap sampling | 0.05
Monte Carlo sampling | монте-карло, метод монте-карло, monte carlo, mc sampling | 0.035
Importance sampling | выборка по значимости | 0.02
Gibbs sampling | сэмплирование по гиббсу, гиббс, семплирование гиббса | 0.02
Metropolis-Hastings | метрополис-гастингс, mcmc, metropolis hastings, марковская цепь монте карло | 0.02
Rejection sampling | выборка с отклонением | 0.01
Reservoir sampling | резервуарная выборка | 0.004
Thompson sampling | сэмплирование томпсона, томпсон, выборка томпсона | 0.0015
Oversampling | передискретизация, оверсэмплинг, upsampling | 0.03
Undersampling | андерсэмплинг, downsampling | 0.03
SMOTE | смоут | 0.02
Latin hypercube sampling | lhs, латинский гиперкуб | 0.005
Sobol sequence | sobol, соболь, последовательность соболя | 0.003
Halton sequence | halton | 0.001
Purposive sampling | judgmental sampling, целевая выборка | 0.008
Probability sampling | вероятностная выборка | 0.008
Non-probability sampling | nonprobability sampling | 0.005
Multistage sampling | multi-stage sampling, многоступенчатая выборка | 0.008
Two-stage sampling | двухступенчатая выборка | 0.002
Weighted sampling | взвешенная выборка | 0.006
Sampling with replacement | выборка с возвращением | 0.008
Sampling without replacement | выборка без возвращения | 0.006
Probability proportional to size | pps, пропорциональная размеру выборка | 0.002
Adaptive sampling | адаптивная выборка | 0.003
Self-selection sampling | voluntary response sampling, самоотбор | 0.003
Respondent-driven sampling | rds | 0.0008
Top-k sampling | top k, топ-k | 0.008
Top-p sampling | nucleus sampling, top p, ядерная выборка | 0.008
Temperature sampling | сэмплирование с температурой | 0.004
Slice sampling | | 0.0012
Hamiltonian Monte Carlo | hmc, nuts | 0.003
Sequential Monte Carlo | particle filter, smc, фильтр частиц | 0.0015
Ancestral sampling | | 0.0008
Inverse transform sampling | метод обратной функции, inverse transform | 0.003
Box-Muller transform | box muller, бокс-мюллер | 0.002
Poisson disk sampling | poisson disc | 0.0006
Negative sampling | отрицательное сэмплирование | 0.004
Subsampling | подвыборка, сабсэмплинг | 0.006
Jackknife | джекнайф, складной нож | 0.005
Proportional sampling | пропорциональная выборка | 0.003
Panel sampling | | 0.0006
Mini-batch sampling | minibatch sampling | 0.002
Stratified k-fold | stratified kfold | 0.0015
Block sampling | блочная выборка | 0.001
Spatial sampling | пространственная выборка | 0.001
Random walk sampling | | 0.0006
Antithetic sampling | antithetic variates | 0.0006
Quasi-Monte Carlo | qmc, квази-монте-карло | 0.002
Systematic random sampling | | 0.002
Uniform sampling | равномерная выборка | 0.008
"""
ROWS2 = [
    ("cross validation", "это способ оценки модели, а не метод выборки", "a way to evaluate a model, not a sampling method"),
    ("опрос", "это способ сбора данных, а не метод выборки", "survey", "a way to collect data, not a sampling method"),
    ("выборка", "нужно назвать конкретный метод", "sample", "name a specific method"),
    ("sampling", "нужно назвать конкретный метод", "name a specific method"),
    ("a/b тест", "это эксперимент, а не метод выборки", "ab test", "an experiment, not a sampling method"),
]

# ---------------- i14r3 neural network architecture ----------------
# Golden: en.wikipedia.org/wiki/Neocognitron (read 2026-12-31): "The neocognitron is a hierarchical, multilayered
# artificial neural network proposed by Kunihiko Fukushima in 1979." / it "served as the inspiration for convolutional
# neural networks."
R3 = """
Transformer | трансформер, трансформеры, transformers | 0.2
CNN | convnet, сверточная нейронная сеть, свёрточная нейросеть, convolutional neural network, сверточная сеть, свёрточная сеть, свертка | 0.1
ResNet | резнет, resnet50, resnet-50, residual network | 0.08
LSTM | лстм, long short-term memory | 0.07
RNN | рекуррентная нейронная сеть, рекуррентная сеть, recurrent neural network | 0.07
BERT | берт | 0.06
GPT | gpt-3, gpt-4, gpt2, gpt 3, гпт | 0.07
GAN | генеративно-состязательная сеть, ган, generative adversarial network, gans | 0.04
Autoencoder | автоэнкодер, автокодировщик, ae | 0.035
U-Net | unet, юнет | 0.035
VGG | vgg16, vgg19, вгг | 0.03
AlexNet | алекснет | 0.04
LeNet | ленет, lenet-5, lenet 5 | 0.03
GoogLeNet | inception, inception v3, гуглнет, инсепшн | 0.025
YOLO | йоло | 0.035
Perceptron | персептрон | 0.03
Multilayer perceptron | mlp, многослойный персептрон | 0.035
GRU | гру, gated recurrent unit | 0.025
Variational autoencoder | vae, вариационный автоэнкодер | 0.025
Diffusion model | диффузионная модель, ddpm, stable diffusion, диффузия | 0.02
Vision Transformer | vit, вит | 0.02
EfficientNet | эффективнет | 0.012
MobileNet | мобайлнет | 0.012
DenseNet | | 0.006
Xception | | 0.002
SqueezeNet | | 0.003
ShuffleNet | | 0.0015
Faster R-CNN | rcnn, r-cnn, fast r-cnn, faster rcnn | 0.01
Mask R-CNN | mask rcnn | 0.005
SSD | single shot detector | 0.005
RetinaNet | | 0.004
DETR | detection transformer | 0.004
SegNet | | 0.002
DeepLab | диплаб | 0.004
FCN | fully convolutional network | 0.004
Seq2Seq | sequence to sequence, seq 2 seq | 0.012
T5 | | 0.01
BART | | 0.004
RoBERTa | роберта | 0.006
DistilBERT | | 0.004
ALBERT | | 0.002
XLNet | | 0.003
ELECTRA | | 0.002
Llama | ллама, лама, llama 2 | 0.03
Mistral | мистраль | 0.006
Gemini | джемини | 0.008
Claude | клод | 0.008
PaLM | | 0.003
Mixture of Experts | moe, mixtral | 0.008
Word2Vec | word2vec, ворд ту век, w2v | 0.015
FastText | fast text | 0.004
Mamba | мамба | 0.006
S4 | structured state space | 0.001
Hopfield network | сеть хопфилда, хопфилд | 0.006
Boltzmann machine | машина больцмана, rbm, restricted boltzmann machine | 0.006
Deep belief network | dbn, сеть глубокого доверия | 0.004
Self-organizing map | som, карта кохонена, сеть кохонена, кохонен | 0.006
Radial basis function network | rbf сеть, rbf network | 0.002
Capsule network | капсульная сеть, capsnet | 0.004
Neural ODE | neural ode | 0.002
Graph neural network | gnn, графовая нейросеть, gcn, graph convolutional network | 0.02
Graph attention network | gat | 0.003
GraphSAGE | graph sage | 0.0015
Siamese network | сиамская сеть | 0.005
Neural Turing machine | ntm | 0.0015
Memory network | | 0.0008
Pointer network | | 0.0008
Highway network | | 0.0008
WaveNet | вейвнет | 0.004
Tacotron | | 0.0015
Whisper | виспер | 0.004
CLIP | клип | 0.008
NeRF | nerf, neural radiance field | 0.004
Neocognitron | неокогнитрон | 0.0012
Echo state network | esn | 0.001
Elman network | | 0.0008
ELMo | | 0.002
Longformer | | 0.002
Swin Transformer | swin | 0.004
ConvNeXt | | 0.002
RegNet | | 0.0008
NASNet | | 0.001
AlphaFold | альфафолд | 0.004
Reformer | | 0.0008
Performer | | 0.0006
"""
ROWS3 = [
    ("нейросеть", "нужно назвать конкретную архитектуру", "neural network", "name a specific architecture"),
    ("deep learning", "это область, а не архитектура", "a field, not an architecture"),
    ("pytorch", "это фреймворк, а не архитектура", "a framework, not an architecture"),
    ("tensorflow", "это фреймворк, а не архитектура", "a framework, not an architecture"),
    ("keras", "это фреймворк, а не архитектура", "a framework, not an architecture"),
    ("relu", "это функция активации, а не архитектура", "an activation function, not an architecture"),
    ("adam", "это оптимизатор, а не архитектура", "an optimizer, not an architecture"),
    ("chatgpt", "это продукт, а не архитектура; архитектура здесь GPT", "a product, not an architecture; the architecture here is GPT"),
    ("random forest", "это не нейронная сеть", "not a neural network"),
]

# ---------------- i14r4 algorithm named after a person ----------------
# Golden: en.wikipedia.org/wiki/Luhn_algorithm (read 2026-12-31): "IBM scientist Hans Peter Luhn" devised it
# ("had been devised back in 1954"); "Most credit card numbers and many government identification numbers use the
# algorithm." Patent "Computer for Verifying Numbers" granted 23 August 1960.
R4 = """
Dijkstra | дейкстра, алгоритм дейкстры, dijkstra algorithm, dijkstras algorithm | 0.2
Euclid | евклид, алгоритм евклида, euclidean algorithm | 0.1
Huffman | хаффман, кодирование хаффмана, алгоритм хаффмана, huffman coding, коды хаффмана | 0.07
Kruskal | краскал, алгоритм краскала | 0.06
Prim | прим, алгоритм прима | 0.055
Floyd-Warshall | флойд-уоршелл, флойд, флойда-уоршелла, floyd warshall, floyd, warshall, уоршелл | 0.05
Bellman-Ford | беллман-форд, беллмана-форда, bellman ford | 0.035
Levenshtein | левенштейн, расстояние левенштейна, levenshtein distance | 0.06
Karatsuba | карацуба, алгоритм карацубы | 0.04
Eratosthenes | эратосфен, решето эратосфена, sieve of eratosthenes | 0.045
Knuth-Morris-Pratt | kmp, кнут-моррис-пратт, kmp algorithm, knuth morris pratt | 0.025
Boyer-Moore | бойер-мур, бойера-мура, boyer moore | 0.018
Rabin-Karp | рабин-карп, рабина-карпа, rabin karp | 0.02
Aho-Corasick | ахо-корасик, aho corasick | 0.012
Ford-Fulkerson | форд-фалкерсон, ford fulkerson | 0.02
Edmonds-Karp | эдмондс-карп, edmonds karp | 0.01
Dinic | диниц, алгоритм диница | 0.01
Tarjan | тарьян, тарджан, tarjan algorithm | 0.018
Kosaraju | косараджу | 0.006
Kahn | кан, алгоритм кана | 0.005
Hamming | хэмминг, код хэмминга, hamming code | 0.018
Fisher-Yates | фишер-йетс, fisher yates, fisher yates shuffle, knuth shuffle, тасование фишера-йетса | 0.015
Gauss | гаусс, метод гаусса, gaussian elimination, гауссово исключение | 0.04
Newton | ньютон, метод ньютона, newton-raphson, newton raphson | 0.03
Euler | эйлер, метод эйлера | 0.015
Horner | горнер, схема горнера | 0.008
Strassen | штрассен, алгоритм штрассена | 0.025
Cooley-Tukey | кули-тьюки, cooley tukey | 0.012
Miller-Rabin | миллер-рабин, miller rabin | 0.01
Diffie-Hellman | диффи-хеллман, diffie hellman | 0.03
RSA | ривест шамир адлеман, rivest shamir adleman, рса | 0.04
Bresenham | брезенхэм, брезенхем, алгоритм брезенхэма | 0.015
Lempel-Ziv | lz77, lzw, лемпель-зив, lempel ziv, lz78 | 0.02
Viterbi | витерби | 0.02
Kalman | калман, фильтр калмана, kalman filter | 0.02
Bayes | байес, наивный байес, naive bayes, теорема байеса | 0.025
Lloyd | ллойд, lloyd algorithm | 0.003
Voronoi | вороной, диаграмма вороного | 0.003
Delaunay | делоне, триангуляция делоне | 0.005
Graham scan | грэхем, сканирование грэхема, graham | 0.008
Jarvis march | джарвис | 0.003
Kadane | кадане, алгоритм кадане | 0.012
Manacher | манакер | 0.004
Luhn | лун, алгоритм луна, luhn algorithm | 0.002
Damm | damm algorithm | 0.0005
Verhoeff | | 0.0006
Kahan summation | кахан | 0.002
Schonhage-Strassen | schonhage strassen, шёнхаге-штрассен | 0.0008
Toom-Cook | toom cook | 0.001
Lamport | лэмпорт, bakery algorithm | 0.002
Peterson | питерсон | 0.002
Dekker | деккер | 0.0012
Needleman-Wunsch | нидлман-вунш, needleman wunsch | 0.004
Smith-Waterman | смит-уотерман, smith waterman | 0.004
Hirschberg | | 0.0008
Gale-Shapley | гейл-шепли, gale shapley | 0.003
Kuhn-Munkres | венгерский алгоритм, hungarian algorithm, kuhn munkres | 0.004
Hopcroft-Karp | hopcroft karp | 0.003
Johnson | джонсон, алгоритм джонсона | 0.003
Held-Karp | held karp | 0.0008
Christofides | | 0.001
Lin-Kernighan | lin kernighan | 0.001
Quine-McCluskey | quine mccluskey | 0.001
Buchberger | | 0.0006
Gram-Schmidt | грам-шмидт, gram schmidt | 0.004
Householder | | 0.0008
Cholesky | холецкий, разложение холецкого | 0.004
Jacobi | якоби, метод якоби | 0.003
Gauss-Seidel | gauss seidel, гаусс-зейдель | 0.002
Runge-Kutta | рунге-кутта, runge kutta | 0.008
Simpson | симпсон, метод симпсона | 0.003
Nelder-Mead | nelder mead, нелдер-мид | 0.002
Metropolis-Hastings | метрополис-гастингс, metropolis hastings | 0.004
Bloom | фильтр блума, блум, bloom filter | 0.007
Merkle | меркл, дерево меркла, merkle tree | 0.004
Fibonacci | фибоначчи | 0.015
Floyd cycle detection | floyd cycle, tortoise and hare, черепаха и заяц | 0.006
Lehmer | | 0.0006
Zobrist | | 0.0005
Chandy-Lamport | chandy lamport | 0.0006
Bentley-Ottmann | bentley ottmann | 0.001
Booth | | 0.001
"""
ROWS4 = [
    ("a*", "это название не по человеку", "the name is not after a person"),
    ("quicksort", "название не по человеку", "the name is not after a person"),
    ("bubble sort", "название не по человеку", "the name is not after a person"),
    ("sha-256", "название не по человеку", "sha256", "the name is not after a person"),
    ("алгоритм", "нужно назвать конкретное имя", "algorithm", "name a specific one"),
    ("google", "это компания, а не человек", "a company, not a person"),
]

# ---------------- i14r5 marketplace or shopping site ----------------
# Golden: en.wikipedia.org/wiki/Boo.com (read 2026-12-31): "launched in the autumn of 1999"; "spent $135 million of
# venture capital in just 18 months" (another passage on the page says "£125 million in just six months", so the
# figures differ); "placed into receivership on 18 May 2000".
R5 = """
Amazon | амазон, amazon.com | 0.22
Wildberries | вайлдберриз, вб, wb, вайлдберис, вайлберис | 0.1
Ozon | озон | 0.1
AliExpress | алиэкспресс, али, алик, aliexpress, али экспресс | 0.09
eBay | ибей, ебей, ебэй | 0.08
Яндекс Маркет | yandex market, яндекс.маркет, маркет | 0.03
Avito | авито | 0.04
Alibaba | алибаба | 0.025
Etsy | этси | 0.015
Walmart | уолмарт, вальмарт | 0.015
Taobao | таобао | 0.015
Temu | тему | 0.02
Shein | шейн | 0.015
Tmall | тмолл | 0.005
JD.com | jd, цзиндун, jd com | 0.007
Wish | виш | 0.005
Rakuten | ракутен | 0.006
Mercado Libre | mercadolibre, меркадо либре | 0.004
Flipkart | флипкарт | 0.005
Shopee | шопи | 0.004
Lazada | лазада | 0.003
Zalando | заландо | 0.005
OLX | олх | 0.01
Craigslist | крейглист | 0.005
Best Buy | бест бай, bestbuy | 0.005
Target | таргет | 0.002
Costco | костко | 0.002
Newegg | ньюэгг | 0.003
Allegro | аллегро | 0.004
Otto | | 0.0012
Bol.com | bol, bol com | 0.0015
Coupang | | 0.002
Gmarket | | 0.0006
Kaspi | каспи | 0.003
Lamoda | ламода | 0.02
KazanExpress | казань экспресс, казанэкспресс | 0.0015
Мегамаркет | megamarket, сбермегамаркет | 0.015
DNS | днс | 0.008
Citilink | ситилинк | 0.008
М.Видео | mvideo, м видео, мвидео | 0.01
Эльдорадо | eldorado | 0.004
Joom | джум | 0.008
Vinted | винтед | 0.004
Depop | | 0.0015
Poshmark | | 0.002
Mercari | | 0.002
Grailed | | 0.0008
StockX | стокс икс | 0.0015
Gumtree | | 0.0012
Trade Me | trademe | 0.0008
Overstock | оверсток | 0.002
Wayfair | вейфейр | 0.003
Home Depot | | 0.0015
IKEA | икеа | 0.008
Groupon | | 0.0015
Trendyol | трендиол | 0.003
Hepsiburada | | 0.0012
Jumia | джумия | 0.002
Konga | | 0.0006
Takealot | | 0.001
Noon | нун | 0.001
Souq | сук | 0.0015
Daraz | | 0.0008
Tokopedia | токопедия | 0.002
Bukalapak | | 0.0005
Tiki | | 0.0005
Pinduoduo | pdd, пиндуодуо | 0.005
Xianyu | | 0.0008
Meesho | | 0.0008
Snapdeal | | 0.001
Myntra | | 0.001
Boo.com | boo com, boocom | 0.0008
Pets.com | pets com, petscom | 0.0008
Zappos | заппос | 0.002
Chewy | | 0.0008
Sears | | 0.001
Rozetka | розетка | 0.006
Prom.ua | prom, пром | 0.0015
Kasta | | 0.0005
Kupivip | купивип | 0.0008
Aliexpress Russia | | 0.0004
"""
ROWS5 = [
    ("google play", "это магазин приложений, а не маркетплейс", "an app store, not a marketplace"),
    ("app store", "это магазин приложений, а не маркетплейс", "an app store, not a marketplace"),
    ("steam", "это магазин игр, а не маркетплейс", "a game store, not a marketplace"),
    ("paypal", "это платёжная система, а не магазин", "a payment system, not a shop"),
    ("магазин", "нужно назвать конкретный сайт", "shop", "name a specific site"),
    ("маркетплейс", "нужно назвать конкретный сайт", "marketplace", "name a specific site"),
    ("instagram", "это соцсеть, а не маркетплейс", "a social network, not a marketplace"),
]

# ---------------- i14r6 famous software bug or IT outage ----------------
# Golden: en.wikipedia.org/wiki/Zune (read 2026-12-31): "At midnight on December 31, 2008, many first generation Zune
# 30 models froze." Microsoft blamed "the way the device handles a leap year" (clock driver by Freescale).
R6 = """
Y2K | проблема 2000, millennium bug, баг 2000, проблема 2000 года, y2k bug | 0.25
CrowdStrike outage | crowdstrike, краудстрайк, crowdstrike 2024, синий экран crowdstrike | 0.1
Heartbleed | хартблид | 0.08
Log4Shell | log4j, log4shell, лог4шелл, log4j vulnerability | 0.06
Ariane 5 | ариан 5, ариан-5, ariane 5 flight 501 | 0.06
Therac-25 | терак-25, therac 25 | 0.05
Pentium FDIV bug | fdiv, pentium bug, ошибка pentium, pentium fdiv | 0.055
Mars Climate Orbiter | mars orbiter, марсианский орбитальный аппарат | 0.04
Facebook outage 2021 | facebook outage, сбой facebook, падение фейсбука, facebook down, meta outage | 0.04
AWS outage | aws s3 outage, s3 outage, сбой aws, падение aws, amazon s3 outage, aws us-east-1, us-east-1 | 0.035
Knight Capital | найт капитал | 0.025
Spectre and Meltdown | meltdown, spectre, мельтдаун | 0.035
Cloudflare outage | cloudflare | 0.01
Shellshock | шеллшок, bashbug | 0.012
Dirty COW | dirty cow, грязная корова | 0.004
EternalBlue | этернал блю | 0.005
Cloudbleed | клаудблид | 0.004
Toyota unintended acceleration | toyota bug | 0.006
Boeing 737 MAX MCAS | mcas, boeing 737 max, 737 max | 0.02
Patriot missile failure | patriot missile, ракета патриот, dhahran | 0.01
Apollo 11 1202 alarm | 1202 alarm, ошибка 1202 | 0.004
Northeast blackout 2003 | blackout 2003, отключение электричества 2003 | 0.003
Windows 95 49.7 days bug | win95 49 days, windows 95 49.7 days | 0.002
Y2038 | y2k38, проблема 2038, year 2038 problem, 2038 | 0.01
Intel F00F bug | f00f | 0.002
GitLab database outage 2017 | gitlab outage, gitlab incident, gitlab удалил базу, gitlab | 0.004
Toy Story 2 deletion | toy story 2 rm -rf, toy story 2 | 0.002
Google Cloud outage | gcp outage, сбой google cloud, google cloud outage 2025 | 0.006
Starliner clock error | boeing starliner, starliner | 0.002
Hawaii false missile alert | hawaii missile alert, ложная тревога на гавайях | 0.002
Mariner 1 | маринер-1, mariner 1 | 0.012
Post Office Horizon scandal | horizon, post office horizon, хорайзон | 0.006
Healthcare.gov launch | healthcare.gov, healthcare gov | 0.004
Skype outage 2007 | skype outage | 0.002
BlackBerry outage 2011 | blackberry outage | 0.003
Azure leap day outage | azure leap day, azure 2012 | 0.001
Fail whale | twitter fail whale, падающий кит | 0.003
Steam Linux rm -rf bug | steam rm -rf | 0.002
Excel row limit COVID bug | public health england excel | 0.002
goto fail | гото фейл, apple goto fail | 0.005
Leap second bug | leap second, високосная секунда | 0.006
Zune leap year bug | zune bug, zune 30, zune leap year, баг zune, zune | 0.0015
"""
ROWS6 = [
    ("wannacry", "это вредоносная атака, а не баг или сбой", "wanna cry", "a malware attack, not a bug or outage"),
    ("stuxnet", "это вредоносная программа, а не баг или сбой", "malware, not a bug or outage"),
    ("notpetya", "это вредоносная атака, а не баг или сбой", "a malware attack, not a bug or outage"),
    ("solarwinds", "это атака на цепочку поставок, а не баг или сбой", "a supply-chain attack, not a bug or outage"),
    ("morris worm", "это вредоносный червь, а не баг или сбой", "a malicious worm, not a bug or outage"),
    ("баг", "нужен конкретный случай", "bug", "a specific incident is needed"),
    ("сбой", "нужен конкретный случай", "outage", "a specific incident is needed"),
]

# ---------------- i14r7 hacker or programmer character ----------------
# Golden: en.wikipedia.org/wiki/Hackers_(film) (read 2026-12-31): in 1988 an 11-year-old Dade "Zero Cool" Murphy was
# barred from using computers and phones until age 18, after he caused "crashing of 1,507 computer systems".
R7 = """
Neo | нео, томас андерсон, thomas anderson, mr anderson | 0.25
Elliot Alderson | эллиот олдерсон, эллиот, elliot, mr robot, мистер робот | 0.12
Lisbeth Salander | лисбет саландер, лисбет, salander | 0.05
Richard Hendricks | ричард хендрикс, ричард | 0.03
Gilfoyle | гилфойл, бертрам гилфойл | 0.03
Trinity | тринити | 0.025
Kevin Flynn | кевин флинн, флинн | 0.035
Dennis Nedry | деннис недри, недри | 0.035
Moss | мосс, максвелл мосс, maxwell moss | 0.02
Roy | рой, roy trenneman, рой тренеман | 0.01
Harold Finch | гарольд финч, финч | 0.015
Dinesh | динеш, dinesh chugtai | 0.012
Erlich Bachman | эрлих бахман, erlich | 0.01
Penelope Garcia | пенелопа гарсия, гарсия | 0.012
David Lightman | дэвид лайтман, лайтман | 0.012
Lex Murphy | лекс мерфи, лекс, alexis murphy | 0.012
Felicity Smoak | фелисити смок, фелисити | 0.01
Acid Burn | кейт либби, kate libby | 0.008
Aiden Pearce | эйден пирс, айден пирс | 0.01
Lain Iwakura | лэйн, лайн, лейн, serial experiments lain, lain | 0.008
Tyrell Wellick | тайрелл веллик | 0.006
Marcus Holloway | маркус холлоуэй | 0.006
Angela Moss | анджела мосс | 0.005
Darlene Alderson | дарлин олдерсон, дарлин | 0.005
Chuck Bartowski | чак бартовски, чак | 0.008
Walter O'Brien | уолтер о'брайен, scorpion | 0.004
Johnny Mnemonic | джонни мнемоник | 0.005
Case | кейс | 0.004
Cypher | сайфер | 0.003
Tank | танк | 0.0015
Mouse | | 0.0012
Hiro Protagonist | хиро протагонист, хиро | 0.004
Alan Bradley | алан брэдли | 0.005
Sam Flynn | сэм флинн | 0.003
Stanley Jobson | стэнли джобсон | 0.004
Angela Bennett | анджела беннет | 0.005
Milo Hoffman | майло хоффман | 0.003
Matt Farrell | мэтт фарелл | 0.005
Thomas Gabriel | томас габриэль | 0.0015
Gavin Orsay | гэвин орсей | 0.002
Cameron Howe | кэмерон хоу | 0.006
Joe MacMillan | джо макмиллан | 0.004
Gordon Clark | гордон кларк | 0.003
Big Head | большая голова, нельсон бэг, nelson bighetti | 0.004
Hackerman | хакерман | 0.004
Cereal Killer | | 0.003
Lord Nikon | | 0.0012
Phantom Phreak | | 0.0012
The Plague | plague, чума, eugene belford | 0.002
Radical Edward | радикал эдвард, эд, ed | 0.004
Puppet Master | кукловод | 0.003
Root | рут, саманта грув, samantha groves | 0.005
Wrench | | 0.002
T-Bone | t bone | 0.001
Marcus Yallow | marcus, m1k3y | 0.002
Martin Bishop | мартин бишоп | 0.002
Zero Cool | dade murphy, дейд мерфи, crash override, dade | 0.002
"""
ROWS7 = [
    ("kevin mitnick", "это реальный человек, а не персонаж", "a real person, not a character"),
    ("tony stark", "это инженер, а не хакер или программист", "iron man", "an engineer, not a hacker or programmer"),
    ("tron", "это программа внутри фильма, а не человек", "a program inside the film, not a person"),
    ("skynet", "это ИИ, а не хакер или программист", "an AI, not a hacker or programmer"),
    ("mark zuckerberg", "это реальный человек, а не вымышленный персонаж", "a real person, not a fictional character"),
    ("хакер", "нужно назвать конкретного персонажа", "hacker", "name a specific character"),
]

rare = [
    P("i14r1", "Назовите термин, который начинается со слова «data»", "Как data lake; настоящий английский термин",
      "Name a term that starts with the word \"data\"", "Like data lake; a real term in English",
      ["термин", "понятие"], ["term", "the", "a"], fill(R1), ROWS1,
      "Засчитывать настоящие английские термины, первое слово которых data (Data lake, Data science, Data frame). Слитные формы (Database, Dataset, DataFrame) засчитываются как Data base, Data set, Data frame. Роли (Data engineer, Data scientist) и области (Data engineering, Data science) считаются разными ответами. Термины с big или meta в начале (Big data, Metadata) и одно слово data не засчитывать.",
      "Count real English terms whose first word is data (Data lake, Data science, Data frame). Single-word forms (Database, Dataset, DataFrame) count as Data base, Data set, Data frame. Roles (Data engineer, Data scientist) and fields (Data engineering, Data science) are different answers. Terms starting with big or meta (Big data, Metadata) and the word data alone do not count.",
      ("Data smog", "термин придумал журналист Дэвид Шенк для своей книги 1997 года, а в 2004 году его добавили в Оксфордский словарь английского языка: так называют информационный перегруз",
       "the journalist David Shenk coined it for his 1997 book, and it was added to the Oxford English Dictionary in 2004: it means information overload")),
    P("i14r2", "Назовите метод выборки (сэмплирования)", "В статистике или ML, как стратифицированная выборка",
      "Name a sampling method", "In statistics or ML, like stratified sampling",
      ["метод", "выборка", "сэмплирование", "семплирование"], ["method", "sampling", "sample", "the", "a"], fill(R2), ROWS2,
      "Засчитывать методы выборки и сэмплирования из статистики и машинного обучения: простая случайная, стратифицированная, кластерная, бутстрэп, методы Монте-Карло и MCMC, сэмплирование токенов (top-k, top-p), балансировка классов (оверсэмплинг, SMOTE). Методы оценки модели (кросс-валидация), опросы и общие слова не засчитывать.",
      "Count sampling methods from statistics and machine learning: simple random, stratified, cluster, bootstrap, Monte Carlo and MCMC methods, token sampling (top-k, top-p), class balancing (oversampling, SMOTE). Model evaluation methods (cross-validation), surveys and general words do not count.",
      ("Thompson sampling", "метод описал Уильям Томпсон ещё в 1933 году, задолго до машинного обучения; сегодня им выбирают, какой вариант показывать в рекламе и тестах",
       "William Thompson described it back in 1933, long before machine learning; today it is used to choose which option to show in ads and tests")),
    P("i14r3", "Назовите архитектуру нейронной сети", "Конкретная архитектура или семейство, как ResNet или трансформер",
      "Name a neural network architecture", "A named design or model family, like ResNet or Transformer",
      ["архитектура", "нейросеть", "нейронная сеть", "модель"], ["architecture", "neural network", "network", "model", "the", "a"], fill(R3), ROWS3,
      "Засчитывать названные архитектуры и семейства моделей нейросетей: свёрточные (ResNet, U-Net), рекуррентные (LSTM, GRU), трансформеры (Transformer, BERT, GPT, Llama), генеративные (GAN, VAE, диффузионные), графовые, старые (Perceptron, Hopfield). Семейство моделей (GPT, Llama) засчитывается одним ответом, версии (GPT-4) считаются тем же ответом. Фреймворки, оптимизаторы, функции активации и классические методы вроде случайного леса не засчитывать.",
      "Count named neural network architectures and model families: convolutional (ResNet, U-Net), recurrent (LSTM, GRU), transformers (Transformer, BERT, GPT, Llama), generative (GAN, VAE, diffusion), graph and older ones (Perceptron, Hopfield). A model family (GPT, Llama) is one answer, its versions (GPT-4) are the same answer. Frameworks, optimizers, activation functions and classic methods such as random forest do not count.",
      ("Neocognitron", "в 1979 году Кунихико Фукусима предложил эту иерархическую сеть, и она стала прообразом свёрточных нейросетей",
       "Kunihiko Fukushima proposed this hierarchical network in 1979, and it inspired convolutional neural networks")),
    P("i14r4", "Назовите алгоритм, названный в честь человека", "Хватит фамилии, как Дейкстра",
      "Name an algorithm named after a person", "Surname is enough, like Dijkstra",
      ["алгоритм", "метод"], ["algorithm", "method", "the", "a"], fill(R4), ROWS4,
      "Засчитывать алгоритмы, чьё название содержит фамилию или имя человека (Дейкстра, Хаффман, Левенштейн, Флойд-Уоршелл). Достаточно фамилии, у двойных названий хватит любой из фамилий, если она однозначна. Названия не по человеку (A*, quicksort, SHA-256) не засчитывать.",
      "Count algorithms whose name contains the surname or name of a person (Dijkstra, Huffman, Levenshtein, Floyd-Warshall). A surname is enough; for double names either surname is enough if it is unambiguous. Names not after a person (A*, quicksort, SHA-256) do not count.",
      ("Luhn", "Ганс Петер Лун из IBM придумал контрольную сумму в 1954 году, и сегодня по ней проверяют номера большинства банковских карт",
       "Hans Peter Luhn of IBM devised this checksum in 1954, and today it validates the numbers of most credit cards")),
    P("i14r5", "Назовите маркетплейс или интернет-магазин", "Любой страны, как eBay",
      "Name an online marketplace or shopping site", "Any country, like eBay",
      ["магазин", "маркетплейс", "интернет-магазин", "сайт"], ["shop", "store", "marketplace", "site", "the", "a"], fill(R5), ROWS5,
      "Засчитывать маркетплейсы и интернет-магазины любой страны, в том числе закрывшиеся (Boo.com, Pets.com) и сайты объявлений (Avito, OLX). Магазины приложений и игр (Google Play, Steam), платёжные системы, соцсети и общие слова не засчитывать.",
      "Count online marketplaces and shopping sites of any country, including closed ones (Boo.com, Pets.com) and classified sites (Avito, OLX). App and game stores (Google Play, Steam), payment systems, social networks and general words do not count.",
      ("Boo.com", "британский магазин одежды запустился осенью 1999 года и потратил около 135 миллионов долларов венчурных денег за 18 месяцев, а 18 мая 2000 года перешёл под внешнее управление: одна из громких неудач эпохи доткомов",
       "this British fashion shop launched in autumn 1999 and spent about 135 million dollars of venture money in 18 months, then went into receivership on 18 May 2000: a famous dot-com failure")),
    P("i14r6", "Назовите знаменитый баг или IT-сбой", "Реальный случай, как проблема 2000 года",
      "Name a famous software bug or IT outage", "A real incident, like Y2K",
      ["баг", "сбой", "ошибка", "авария"], ["bug", "outage", "incident", "the", "a"], fill(R6), ROWS6,
      "Засчитывать реальные известные случаи: программные баги (Y2K, Pentium FDIV, Therac-25), уязвимости как ошибки в коде (Heartbleed, Log4Shell, Spectre) и крупные IT-сбои (CrowdStrike, падение AWS). Один случай под разными названиями считается одним ответом. Вредоносные атаки и вирусы (WannaCry, Stuxnet) и общие слова не засчитывать.",
      "Count real famous incidents: software bugs (Y2K, Pentium FDIV, Therac-25), vulnerabilities that are code bugs (Heartbleed, Log4Shell, Spectre) and big IT outages (CrowdStrike, an AWS outage). One incident under several names is one answer. Malware attacks and viruses (WannaCry, Stuxnet) and general words do not count.",
      ("Zune leap year bug", "в полночь 31 декабря 2008 года зависли многие плееры Zune первого поколения: Microsoft объяснила это тем, как устройство обрабатывает високосный год",
       "at midnight on 31 December 2008 many first-generation Zune players froze: Microsoft blamed the way the device handles a leap year")),
    P("i14r7", "Назовите хакера или программиста, персонажа фильма или сериала", "Вымышленный персонаж, как Нео",
      "Name a hacker or programmer character from a film or TV series", "A fictional character, like Neo",
      ["персонаж", "герой", "хакер", "программист"], ["character", "hacker", "programmer", "the", "a"], fill(R7), ROWS7,
      "Засчитывать вымышленных хакеров и программистов из фильмов и сериалов (Нео, Эллиот Алдерсон, Гилфойл), в том числе из аниме и игровых экранизаций. Достаточно имени или фамилии, если оно однозначно (Недри, Гилфойл). Реальных людей, ИИ и программы (Skynet, Tron), инженеров без программирования (Тони Старк) и общие слова не засчитывать.",
      "Count fictional hackers and programmers from films and TV series (Neo, Elliot Alderson, Gilfoyle), including anime and game-based series. A first name or surname is enough if it is unambiguous (Nedry, Gilfoyle). Real people, AIs and programs (Skynet, Tron), engineers who do not program (Tony Stark) and general words do not count.",
      ("Zero Cool", "в фильме «Хакеры» (1995) одиннадцатилетний Дейд Мерфи под ником Zero Cool обрушил 1507 компьютерных систем, и ему запретили пользоваться компьютерами и телефонами до 18 лет",
       "in the film Hackers (1995) eleven-year-old Dade Murphy, known as Zero Cool, crashed 1,507 computer systems and was barred from computers and phones until age 18")),
]

write_day(14, rare, OUT, EN_OUT, "gen_it_day14.py")
