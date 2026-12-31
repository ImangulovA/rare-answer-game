"""Generate content/it/days/day26.json and content/it/en/day26_en.txt (IT Edition day 26 = 2027-01-26).

Usage (from the project folder):
    python scripts/it/gen_it_day26.py content/it/days/day26.json content/it/en/day26_en.txt
    python scripts/add_en.py content/it/days/day26.json content/it/en/day26_en.txt
    python scripts/it/verify_it_day.py content/it/days/day26.json

Prompts: content/it/candidates_days7-30.json, ids i26r1..i26r7 (r8x spare skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases (short form, see it_help_d26_30.py).
Shares are eyeball estimates (unverified), as in the main game. Golden facts were checked on Wikipedia on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_help_d26_30 import Q, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i26r1 NumPy function ----------------
# Golden: en.wikipedia.org/wiki/Hann_function (read 2026-12-31): "The Hann function is named after the Austrian
# meteorologist Julius von Hann." numpy.hanning is the NumPy window function built on it.
R1 = """
array | массив, создать массив | 0.3
mean | среднее | 0.1
zeros | нули, зерос | 0.07
arange | аранж, а-ранж, a range | 0.065
reshape | решейп, ресейп | 0.05
sum | сумма, сум | 0.045
dot | точка, скалярное произведение | 0.035
linspace | линспейс, лин спейс | 0.035
ones | единицы | 0.03
random | random.rand, np.random.rand, rand, рандом | 0.04
matmul | мэтмул, матмул | 0.02
max | максимум, макс | 0.02
min | минимум, мин | 0.012
std | стандартное отклонение | 0.018
sqrt | корень | 0.018
exp | экспонента | 0.012
log | логарифм | 0.012
where | где | 0.02
unique | уникальные | 0.015
concatenate | конкатенейт, конкат | 0.02
transpose | транспонировать, транспоз | 0.015
argmax | арг макс, аргмакс | 0.018
argmin | арг мин, аргмин | 0.01
sort | сортировка, сорт | 0.012
argsort | арг сорт, аргсорт | 0.008
eye | ай, единичная матрица | 0.01
identity | идентити | 0.004
full | фулл | 0.006
empty | эмпти | 0.006
copy | копи | 0.006
flatten | флэттен | 0.008
ravel | рэвел | 0.005
squeeze | сквиз | 0.006
expand_dims | expand dims, expanddims | 0.007
stack | стек | 0.008
vstack | v stack, вистек | 0.008
hstack | h stack, хистек | 0.008
median | медиана | 0.01
var | variance, дисперсия | 0.008
cumsum | cum sum, кумсум | 0.006
cumprod | cum prod | 0.002
prod | произведение | 0.004
diff | дифф | 0.005
clip | клип | 0.006
abs | абс, absolute | 0.006
round | раунд | 0.005
floor | флор | 0.003
ceil | ceiling | 0.003
sin | синус | 0.006
cos | косинус | 0.005
tan | тангенс | 0.002
arctan2 | arctan 2 | 0.0015
pi | пи | 0.003
isnan | is nan | 0.006
nan_to_num | nan to num | 0.002
allclose | all close | 0.003
isclose | is close | 0.002
array_equal | array equal | 0.003
any | эни | 0.003
all | олл | 0.003
meshgrid | mesh grid | 0.008
tile | тайл | 0.004
repeat | репит | 0.004
split | сплит | 0.004
array_split | array split | 0.0012
percentile | перцентиль | 0.005
quantile | квантиль | 0.003
histogram | гистограмма | 0.005
bincount | bin count | 0.003
corrcoef | corr coef, корреляция | 0.004
cov | ковариация | 0.003
convolve | свёртка, конволв | 0.003
einsum | эйнсум, ейнсум | 0.006
tensordot | tensor dot | 0.002
outer | аутер | 0.002
cross | кросс | 0.002
trace | трейс | 0.003
diag | диаг | 0.004
tril | | 0.001
triu | | 0.001
take | | 0.002
nonzero | non zero | 0.003
argwhere | arg where | 0.002
searchsorted | search sorted | 0.002
polyfit | poly fit | 0.004
polyval | poly val | 0.0015
interp | интерп | 0.002
trapz | trapezoid | 0.002
gradient | градиент | 0.003
logspace | log space | 0.002
zeros_like | zeros like | 0.007
ones_like | ones like | 0.004
full_like | full like | 0.0015
empty_like | empty like | 0.0012
loadtxt | load txt | 0.004
genfromtxt | gen from txt | 0.0015
savetxt | save txt | 0.002
load | | 0.003
save | | 0.003
vectorize | векторизация | 0.004
apply_along_axis | apply along axis | 0.0015
bitwise_and | bitwise and | 0.0008
left_shift | left shift | 0.0008
packbits | pack bits | 0.0005
unpackbits | unpack bits | 0.0004
fromfunction | from function | 0.0006
frombuffer | from buffer | 0.0008
nditer | nd iter | 0.0006
ndenumerate | nd enumerate | 0.0004
lexsort | lex sort | 0.0006
partition | | 0.001
ptp | peak to peak | 0.0008
nanmean | nan mean | 0.002
nansum | nan sum | 0.0015
nanmax | nan max | 0.001
average | среднее взвешенное | 0.006
hypot | hypotenuse | 0.0008
deg2rad | deg 2 rad, radians | 0.0015
rad2deg | rad 2 deg, degrees | 0.0012
sinc | | 0.0006
i0 | bessel | 0.0003
kaiser | | 0.0004
hamming | | 0.0008
blackman | | 0.0006
bartlett | | 0.0004
hanning | ханнинг | 0.0008
linalg.inv | inv, inverse, обратная матрица | 0.01
linalg.det | det, determinant, определитель | 0.008
linalg.eig | eig, собственные значения | 0.006
linalg.norm | norm, норма | 0.01
linalg.solve | solve | 0.005
linalg.svd | svd | 0.005
fft.fft | fft, фурье | 0.005
random.seed | seed, сид | 0.012
random.randint | randint, ранд инт | 0.01
random.randn | randn, ранд н | 0.012
random.choice | choice, чойс | 0.008
random.shuffle | shuffle, шафл | 0.005
random.normal | normal, нормальное | 0.006
random.uniform | uniform | 0.004
random.permutation | permutation | 0.003
"""
ROWS1 = [
    ("pandas", "это отдельная библиотека, а не функция NumPy", "a separate library, not a NumPy function"),
    ("scipy", "это отдельная библиотека, а не функция NumPy", "a separate library, not a NumPy function"),
    ("matplotlib", "это отдельная библиотека, а не функция NumPy", "a separate library, not a NumPy function"),
    ("ndarray", "это класс массива, а не функция", "the array class, not a function"),
    ("tensor", "это понятие из других библиотек, а не функция NumPy", "a concept from other libraries, not a NumPy function"),
    ("list", "это встроенный тип Python, а не функция NumPy", "a built-in Python type, not a NumPy function"),
    ("len", "это встроенная функция Python, а не NumPy", "a built-in Python function, not NumPy"),
    ("range", "это встроенная функция Python, а не NumPy", "a built-in Python function, not NumPy"),
    ("numpy", "нужна конкретная функция, а не название библиотеки", "a specific function is needed, not the library name"),
    ("функция", "нужно назвать конкретную функцию", "function", "name a specific function"),
]

# ---------------- i26r2 data warehouse modeling term ----------------
# Golden: en.wikipedia.org/wiki/Anchor_modeling (read 2026-12-31): "The earliest installations using anchor modeling
# were made 2004 in Sweden when a data warehouse for an insurance company was built using the technique." / "the
# tables in the relational database will mostly be in the sixth normal form." / creators Olle Regardt and Lars Ronnback.
R2 = """
Fact table | таблица фактов, факты, fact, facts, фактовая таблица | 0.3 | Fact table | fact, facts
Dimension table | таблица измерений, измерения, dimension, dimensions, dim, dim table, измерение, справочник измерений | 0.15 | Dimension table | dimension, dimensions, dim, dim table
Star schema | схема звезда, звезда, звёздная схема, звездная схема, star | 0.12 | Star schema | star
Snowflake schema | схема снежинка, снежинка, снежинки, snowflake | 0.06 | Snowflake schema | snowflake
ETL | extract transform load, этл, загрузка данных | 0.06
Slowly Changing Dimension | scd, медленно меняющиеся измерения, медленно меняющееся измерение, мми | 0.04 | Slowly changing dimension | scd
SCD Type 2 | scd2, scd 2, scd type 2, scd тип 2, scd2 тип 2 | 0.02 | SCD Type 2 | scd2, scd 2
Data mart | витрина, витрина данных, витрины данных, дата март, datamart | 0.035 | Data mart | datamart
Data warehouse | хранилище данных, dwh, dw, edw, хранилище | 0.03 | Data warehouse | dwh, dw, edw
Data vault | дата волт, data vault 2.0, dv | 0.025 | Data vault | data vault 2.0
Surrogate key | суррогатный ключ, суррогат | 0.03 | Surrogate key | surrogate
Natural key | натуральный ключ | 0.008 | Natural key |
Business key | бизнес ключ, бизнес-ключ | 0.006 | Business key |
Grain | гранулярность, зерно, зернистость, granularity | 0.025 | Grain | granularity
ELT | элт | 0.02
OLAP | олап, оперативная аналитическая обработка | 0.025
OLTP | олтп | 0.012
Cube | куб, olap cube, olap куб, кубы | 0.02 | Cube | olap cube
Measure | мера, меры, метрика, measures | 0.015 | Measure | measures
Metric | метрики | 0.006 | Metric | metrics
Attribute | атрибут, атрибуты | 0.01 | Attribute | attributes
Hierarchy | иерархия | 0.008 | Hierarchy |
Drill down | drill-down, детализация, дрилл даун, drilldown | 0.01 | Drill down | drilldown
Roll up | roll-up, rollup, агрегация, свёртка | 0.006 | Roll up | rollup
Slice and dice | slice, dice, срез, срезы, slice dice | 0.008 | Slice and dice | slice, dice
Pivot | сводная таблица, пивот | 0.005 | Pivot | pivot table
Kimball | кимбалл, ральф кимбалл, ralph kimball, kimball methodology | 0.015 | Kimball | ralph kimball
Inmon | инмон, билл инмон, bill inmon | 0.01 | Inmon | bill inmon
Staging area | staging, стейджинг, стейджинг-область, область подготовки, staging layer, stage | 0.02 | Staging area | staging, staging layer, stage
Operational data store | ods, оперативное хранилище, ods слой | 0.015 | Operational data store | ods
Conformed dimension | согласованное измерение, conformed dimensions, общее измерение | 0.01 | Conformed dimension | conformed dimensions
Degenerate dimension | вырожденное измерение, degenerate | 0.008 | Degenerate dimension | degenerate
Junk dimension | мусорное измерение, junk | 0.006 | Junk dimension | junk
Role-playing dimension | role playing dimension, ролевое измерение, role-playing | 0.004 | Role-playing dimension | role playing dimension
Factless fact table | таблица фактов без фактов, factless table, factless fact | 0.003 | Factless fact table | factless table, factless fact
Transaction fact table | транзакционная таблица фактов, transactional fact table | 0.005 | Transaction fact table | transactional fact table
Periodic snapshot fact table | periodic snapshot, снимок, периодический снимок | 0.003 | Periodic snapshot fact table | periodic snapshot
Accumulating snapshot fact table | accumulating snapshot | 0.002 | Accumulating snapshot fact table | accumulating snapshot
Bridge table | мост, таблица-мост, bridge, many to many bridge | 0.008 | Bridge table | bridge
Outrigger dimension | outrigger, аутригер | 0.002 | Outrigger dimension | outrigger
Mini-dimension | mini dimension, минидименшн, мини-измерение | 0.0015 | Mini-dimension | mini dimension
Bus matrix | шина данных, enterprise bus matrix, bus architecture, шина измерений | 0.004 | Bus matrix | enterprise bus matrix, bus architecture
Fact constellation | galaxy schema, созвездие фактов, схема галактика, схема созвездие | 0.004 | Fact constellation | galaxy schema
Hub | хаб, hubs | 0.008 | Hub |
Satellite | сателлит, sat, satellites | 0.008 | Satellite | sat
Link | линк, ссылка, link table | 0.005 | Link | link table
PIT table | pit, point in time table, point-in-time table | 0.0015 | PIT table | pit, point in time table
Anchor modeling | якорное моделирование, anchor model, anchor | 0.0012 | Anchor modeling | anchor model, anchor
Data lake | озеро данных, дата лейк, datalake | 0.02 | Data lake | datalake
Lakehouse | дата лейкхаус, lake house, data lakehouse | 0.008 | Lakehouse | lake house, data lakehouse
Medallion architecture | medallion, bronze silver gold, бронза серебро золото, медальон, multi hop | 0.008 | Medallion architecture | medallion, bronze silver gold
Lookup table | справочник, lookup, справочная таблица, reference table | 0.008 | Lookup table | lookup, reference table
Late-arriving dimension | late arriving dimension, late arriving facts, late arriving data, опоздавшие данные | 0.002 | Late-arriving dimension | late arriving dimension, late arriving facts
Inferred member | inferred dimension member, early arriving fact | 0.001 | Inferred member | inferred dimension member
Aggregate table | aggregate, агрегат, агрегированная таблица, aggregates | 0.006 | Aggregate table | aggregate, aggregates
Materialized view | матвью, материализованное представление, mview, mat view | 0.01 | Materialized view | mview, mat view
Denormalization | денормализация | 0.012
Normalization | нормализация | 0.005
Third normal form | 3nf, 3нф, третья нормальная форма | 0.008 | Third normal form | 3nf
Data lineage | линидж, lineage, происхождение данных | 0.008 | Data lineage | lineage
Metadata | метаданные | 0.006
Change data capture | cdc, захват изменений | 0.01 | Change data capture | cdc
Partitioning | партиционирование, секционирование, partition | 0.008 | Partitioning | partition
Columnar storage | колоночное хранение, колоночная база, column store, columnstore, columnar | 0.005 | Columnar storage | column store, columnstore, columnar
Dimensional modeling | dimensional model, многомерное моделирование, размерностное моделирование | 0.012 | Dimensional modeling | dimensional model
Dimension hierarchy | иерархия измерения | 0.002 | Dimension hierarchy |
Conformed fact | conformed facts | 0.0012 | Conformed fact | conformed facts
Additive measure | additive fact, аддитивная мера, additivity, additive | 0.003 | Additive measure | additive fact, additivity, additive
Semi-additive measure | semi additive, полуаддитивная мера, semi-additive fact | 0.002 | Semi-additive measure | semi additive, semi-additive fact
Non-additive measure | non additive, неаддитивная мера | 0.0012 | Non-additive measure | non additive
Rapidly changing dimension | rcd, быстро меняющееся измерение | 0.0012 | Rapidly changing dimension | rcd
Slowly changing dimension type 1 | scd1, scd 1, scd type 1, scd тип 1 | 0.006 | Slowly changing dimension type 1 | scd1, scd 1
Slowly changing dimension type 3 | scd3, scd 3, scd type 3 | 0.003 | Slowly changing dimension type 3 | scd3, scd 3
SCD Type 6 | scd6, scd 6, hybrid scd | 0.001 | SCD Type 6 | scd6, scd 6
Snowflaking | снежинкование | 0.0008 | Snowflaking |
Tombstone record | tombstone, надгробие | 0.0005 | Tombstone record | tombstone
Effective dating | effective date, valid from valid to, valid from, scd dates | 0.003 | Effective dating | effective date, valid from valid to
Flag column | is current, current flag, флаг актуальности, is_current | 0.003 | Flag column | is current, current flag
Hash key | hashkey, хэш ключ, hash diff, hashdiff | 0.003 | Hash key | hashkey, hash diff, hashdiff
Business vault | бизнес волт, business data vault | 0.0012 | Business vault | business data vault
Raw vault | raw data vault, сырой волт | 0.0015 | Raw vault | raw data vault
Information mart | information marts, инфо март | 0.0006 | Information mart | information marts
Reference data | референсные данные, нси | 0.004 | Reference data |
Master data | мастер-данные, mdm, master data management | 0.006 | Master data | mdm, master data management
Calendar dimension | date dimension, dim date, измерение даты, измерение времени, time dimension | 0.01 | Calendar dimension | date dimension, dim date, time dimension
"""
ROWS2 = [
    ("sql", "это язык запросов, а не термин моделирования хранилищ", "a query language, not a warehouse modeling term"),
    ("database", "это слишком общее понятие, а не термин моделирования хранилищ", "database", "too general, not a warehouse modeling term"),
    ("база данных", "это слишком общее понятие, а не термин моделирования хранилищ", "a database", "too general, not a warehouse modeling term"),
    ("snowflake db", "это продукт, а не термин моделирования", "a product, not a modeling term"),
    ("redshift", "это продукт, а не термин моделирования", "a product, not a modeling term"),
    ("bigquery", "это продукт, а не термин моделирования", "a product, not a modeling term"),
    ("clickhouse", "это продукт, а не термин моделирования", "a product, not a modeling term"),
    ("airflow", "это инструмент, а не термин моделирования", "a tool, not a modeling term"),
    ("dbt", "это инструмент, а не термин моделирования", "a tool, not a modeling term"),
    ("термин", "нужно назвать конкретный термин", "term", "name a specific term"),
]

# ---------------- i26r3 neural network layer ----------------
# Golden: en.wikipedia.org/wiki/Capsule_neural_network (read 2026-12-31): "The idea is to add structures called \"capsules\" to a convolutional
# neural network (CNN), and to reuse output from several of those capsules to form more stable ... representations for higher capsules."
R3 = """
Convolutional layer | свёрточный слой, convolution, conv, conv2d, сверточный слой, свертка, свёртка, conv layer, cnn layer, convolutional | 0.2 | Convolutional layer | convolution, conv, conv2d, conv layer, cnn layer, convolutional
Dense layer | полносвязный слой, fully connected, fully connected layer, fc, fc layer, linear, linear layer, dense, плотный слой, полносвязный, линейный слой | 0.22 | Dense layer | fully connected, fully connected layer, fc, fc layer, linear, linear layer, dense
Pooling layer | пулинг, слой пулинга, max pooling, maxpool, maxpooling, pooling, пулинг слой, average pooling, avg pool | 0.09 | Pooling layer | max pooling, maxpool, maxpooling, pooling, average pooling, avg pool
Dropout | dropout layer, дропаут, дропаут слой | 0.06 | Dropout | dropout layer
Batch normalization | batchnorm, batch norm, нормализация по батчу, батчнорм, bn, batch normalisation | 0.05 | Batch normalization | batchnorm, batch norm, bn, batch normalisation
LSTM | lstm layer, лстм, long short term memory | 0.045 | LSTM | lstm layer, long short term memory
GRU | gru layer, гру, gated recurrent unit | 0.025 | GRU | gru layer, gated recurrent unit
Recurrent layer | rnn, rnn layer, рекуррентный слой, рекуррентный, simple rnn, ренн | 0.035 | Recurrent layer | rnn, rnn layer, simple rnn
Embedding layer | embedding, эмбеддинг, слой эмбеддингов, embeddings, эмбеддинги | 0.035 | Embedding layer | embedding, embeddings
Attention layer | attention, внимание, слой внимания, self attention, self-attention, слой самовнимания, самовнимание, attention head | 0.05 | Attention layer | attention, self attention, attention head
Multi-head attention | multi head attention, mha, мультихед аттеншн, многоголовое внимание, multihead attention | 0.015 | Multi-head attention | multi head attention, mha, multihead attention
Transformer layer | transformer block, transformer encoder, transformer decoder, трансформер, блок трансформера, encoder layer, decoder layer | 0.02 | Transformer layer | transformer block, transformer encoder, transformer decoder, encoder layer, decoder layer
Flatten layer | flatten, флэттен, слой flatten | 0.025 | Flatten layer | flatten
Input layer | входной слой, input, вход | 0.04 | Input layer | input
Output layer | выходной слой, output, выход | 0.035 | Output layer | output
Hidden layer | скрытый слой, hidden, скрытый | 0.04 | Hidden layer | hidden
Softmax layer | softmax, софтмакс, слой softmax | 0.02 | Softmax layer | softmax
Activation layer | activation, слой активации, activation function | 0.015 | Activation layer | activation, activation function
Layer normalization | layernorm, layer norm, нормализация слоя, лэйернорм, ln | 0.015 | Layer normalization | layernorm, layer norm, ln
Group normalization | groupnorm, group norm, gn | 0.003 | Group normalization | groupnorm, group norm
Instance normalization | instancenorm, instance norm | 0.002 | Instance normalization | instancenorm, instance norm
RMSNorm | rms norm, rmsnorm layer | 0.002 | RMSNorm | rms norm
Residual block | residual layer, resnet block, остаточный блок, residual connection, skip connection, резидуальный блок, res block | 0.02 | Residual block | residual layer, resnet block, residual connection, skip connection, res block
Transposed convolution | deconvolution, деконволюция, транспонированная свёртка, транспонированная свертка, conv transpose, convtranspose2d, convtranspose | 0.012 | Transposed convolution | deconvolution, conv transpose, convtranspose2d, convtranspose
Depthwise separable convolution | depthwise convolution, separable convolution, depthwise conv, separable conv, depthwise, pointwise convolution, 1x1 convolution | 0.006 | Depthwise separable convolution | depthwise convolution, separable convolution, depthwise conv, separable conv, depthwise, pointwise convolution, 1x1 convolution
Dilated convolution | atrous convolution, dilated conv, расширенная свёртка, atrous | 0.004 | Dilated convolution | atrous convolution, dilated conv, atrous
Upsampling layer | upsampling, upsample, апсэмплинг, повышающая дискретизация | 0.008 | Upsampling layer | upsampling, upsample
Padding layer | padding, паддинг, zero padding | 0.006 | Padding layer | padding, zero padding
Reshape layer | reshape, решейп | 0.006 | Reshape layer | reshape
Concatenate layer | concatenate, concat, конкатенация | 0.006 | Concatenate layer | concatenate, concat
Bidirectional layer | bidirectional, bidirectional lstm, bilstm, двунаправленный слой, bi lstm | 0.008 | Bidirectional layer | bidirectional, bidirectional lstm, bilstm, bi lstm
Positional encoding | positional embedding, позиционное кодирование, позиционные эмбеддинги, position encoding | 0.008 | Positional encoding | positional embedding, position encoding
Cross-attention | cross attention, перекрёстное внимание, кросс аттеншн | 0.004 | Cross-attention | cross attention
Graph convolution | gcn, graph convolutional layer, graph conv, графовая свёртка, gcn layer | 0.006 | Graph convolution | gcn, graph convolutional layer, graph conv, gcn layer
Graph attention layer | gat, gat layer, graph attention | 0.003 | Graph attention layer | gat, gat layer, graph attention
Capsule layer | capsule, капсульный слой, capsnet, капсула, capsule network | 0.003 | Capsule layer | capsule, capsnet, capsule network
Highway layer | highway, highway network | 0.0015 | Highway layer | highway, highway network
Maxout | maxout layer, максаут | 0.002 | Maxout | maxout layer
Local response normalization | lrn, local response norm | 0.0012 | Local response normalization | lrn, local response norm
Bottleneck layer | bottleneck, бутылочное горлышко, узкое место, латентный слой | 0.006 | Bottleneck layer | bottleneck
Squeeze-and-excitation block | squeeze and excitation, se block, se layer, squeeze excitation, se net | 0.003 | Squeeze-and-excitation block | squeeze and excitation, se block, se layer, squeeze excitation
Gated linear unit | glu, swiglu, geglu | 0.002 | Gated linear unit | glu, swiglu, geglu
Mixture of experts layer | moe, moe layer, mixture of experts, смесь экспертов, sparse moe | 0.008 | Mixture of experts layer | moe, moe layer, mixture of experts, sparse moe
Mamba layer | mamba, ssm layer, state space layer, s4, s4 layer, state space model | 0.004 | Mamba layer | mamba, ssm layer, state space layer, s4, s4 layer, state space model
Kolmogorov-Arnold layer | kan, kan layer, kolmogorov arnold network, kolmogorov arnold | 0.002 | Kolmogorov-Arnold layer | kan, kan layer, kolmogorov arnold network
ConvLSTM | conv lstm, convlstm2d | 0.0015 | ConvLSTM | conv lstm, convlstm2d
Time-distributed layer | time distributed, timedistributed | 0.0015 | Time-distributed layer | time distributed, timedistributed
Lambda layer | lambda, лямбда слой | 0.0015 | Lambda layer | lambda
Identity layer | identity, nn.identity | 0.001 | Identity layer | identity
Bilinear layer | bilinear, nn.bilinear | 0.0008 | Bilinear layer | bilinear
Pixel shuffle | pixelshuffle, sub pixel convolution, subpixel convolution | 0.0008 | Pixel shuffle | pixelshuffle, sub pixel convolution, subpixel convolution
RBF layer | radial basis function layer, rbf, rbf network layer, радиально базисный слой | 0.0012 | RBF layer | radial basis function layer, rbf, rbf network layer
Spatial dropout | spatialdropout, dropout2d | 0.0008 | Spatial dropout | spatialdropout, dropout2d
Gaussian noise layer | gaussian noise, gaussiannoise, шумовой слой | 0.0008 | Gaussian noise layer | gaussian noise, gaussiannoise
Global average pooling | gap, global avg pool, global pooling, глобальный пулинг | 0.01 | Global average pooling | gap, global avg pool, global pooling
Adaptive pooling | adaptive avg pool, adaptiveavgpool2d, adaptive average pooling | 0.002 | Adaptive pooling | adaptive avg pool, adaptiveavgpool2d, adaptive average pooling
ROI pooling | roi align, roipool, roi pool, region of interest pooling | 0.0008 | ROI pooling | roi align, roipool, roi pool, region of interest pooling
Cropping layer | cropping, crop, кроп | 0.0008 | Cropping layer | cropping, crop
Add layer | add, сложение, sum layer | 0.002 | Add layer | add, sum layer
Multiply layer | multiply, умножение | 0.0008 | Multiply layer | multiply
Self-organizing map layer | som, som layer, карта кохонена, самоорганизующаяся карта, kohonen layer, kohonen | 0.0015 | Self-organizing map layer | som, som layer, kohonen layer, kohonen
Hopfield layer | hopfield, слой хопфилда, hopfield network, modern hopfield | 0.001 | Hopfield layer | hopfield, hopfield network, modern hopfield
Autoencoder layer | autoencoder, автоэнкодер | 0.01 | Autoencoder layer | autoencoder, encoder, decoder
Sampling layer | latent sampling, vae sampling layer, reparameterization layer | 0.0008 | Sampling layer | latent sampling, vae sampling layer, reparameterization layer
Rotary embedding | rope, rotary positional embedding, rotary position embedding | 0.0015 | Rotary embedding | rope, rotary positional embedding, rotary position embedding
Alpha dropout | alphadropout | 0.0004 | Alpha dropout | alphadropout
"""
ROWS3 = [
    ("relu", "это функция активации, а не слой с весами", "an activation function, not a layer with weights"),
    ("adam", "это оптимизатор, а не слой", "an optimizer, not a layer"),
    ("mse", "это функция потерь, а не слой", "a loss function, not a layer"),
    ("cross entropy", "это функция потерь, а не слой", "a loss function, not a layer"),
    ("cnn", "это тип сети, а не тип слоя", "a type of network, not a type of layer"),
    ("transformer model", "это целая архитектура, а не тип слоя", "a whole architecture, not a type of layer"),
    ("resnet", "это целая архитектура, а не тип слоя", "a whole architecture, not a type of layer"),
    ("gpt", "это модель, а не тип слоя", "a model, not a type of layer"),
    ("bert", "это модель, а не тип слоя", "a model, not a type of layer"),
    ("слой", "нужно назвать конкретный тип слоя", "layer", "name a specific type of layer"),
    ("нейрон", "это элемент слоя, а не тип слоя", "neuron", "an element of a layer, not a type of layer"),
]

# ---------------- i26r4 back-end web framework (not JavaScript) ----------------
# Golden: en.wikipedia.org/wiki/Zope (read 2026-12-31): "Zope stands for 'Z Object Publishing Environment', and was
# the first system using the now common object publishing methodology for the Web."; "The Zope Corporation was formed
# in 1995 in Fredericksburg, Virginia under the name Digital Creations"; PythonLabs (creators of Python) joined in 2000.
R4 = """
Django | джанго, django rest framework, drf, джанго рест | 0.22
Flask | фласк, flask python | 0.1
Spring | spring boot, спринг, спринг бут, spring framework, spring mvc, springboot | 0.14 | Spring | spring boot, spring framework, spring mvc, springboot
Ruby on Rails | rails, рельсы, ror, ruby rails, руби он рейлс, рейлс | 0.09 | Ruby on Rails | rails, ror, ruby rails
Laravel | ларавель, ларавел | 0.07
FastAPI | fast api, фастапи, фаст апи | 0.07 | FastAPI | fast api
ASP.NET | asp net, aspnet, asp.net core, asp net core, .net core, dotnet, асп нет, asp.net mvc | 0.04 | ASP.NET | asp net, aspnet, asp.net core, asp net core, dotnet, asp.net mvc
Symfony | симфони | 0.03
Gin | джин, gin gonic | 0.02 | Gin | gin gonic
Echo | эхо, labstack echo | 0.008 | Echo | labstack echo
Fiber | файбер, gofiber | 0.006 | Fiber | gofiber
Phoenix | феникс, phoenix framework, phoenix elixir | 0.012 | Phoenix | phoenix framework, phoenix elixir
Actix | actix web, актикс, actix-web | 0.007 | Actix | actix web
Axum | аксум | 0.005
Rocket | рокет, rocket rs | 0.004 | Rocket | rocket rs
Play Framework | play, плей | 0.012 | Play Framework | play
Ktor | ктор | 0.01
Micronaut | микронавт | 0.005
Quarkus | кваркус | 0.008
Grails | грейлс | 0.003
Sinatra | синатра | 0.01
CakePHP | cake php, кейк, cake | 0.005 | CakePHP | cake php, cake
CodeIgniter | code igniter, кодигнайтер, ci | 0.01 | CodeIgniter | code igniter, ci
Yii | yii2, йии, yii framework | 0.012 | Yii | yii2, yii framework
Slim | slim framework, слим | 0.004 | Slim | slim framework
Zend Framework | zend, laminas, зенд, ларминас | 0.005 | Zend Framework | zend, laminas
Pyramid | пирамид | 0.004
Tornado | торнадо | 0.012
Bottle | боттл | 0.004
Falcon | фалкон | 0.003
aiohttp | aio http, айохттп | 0.006 | aiohttp | aio http
Sanic | саник | 0.004
Starlette | старлетт | 0.003
Litestar | lite star | 0.0015 | Litestar | lite star
Masonite | масонит | 0.001
web2py | web 2 py, веб2пай | 0.003 | web2py | web 2 py
CherryPy | cherry py, черрипай | 0.003 | CherryPy | cherry py
Zope | зоуп, зоп, plone | 0.0008 | Zope | plone
Vapor | вапор | 0.003
Hanami | ханами | 0.001
Padrino | | 0.0006
Roda | | 0.0006
Javalin | | 0.002
Dropwizard | дропвизард | 0.0025
Vert.x | vertx, vert x, вертекс | 0.004 | Vert.x | vertx, vert x
Helidon | | 0.0008
Struts | apache struts, страттс | 0.004 | Struts | apache struts
JSF | javaserver faces, java server faces | 0.003 | JSF | javaserver faces, java server faces
Wicket | apache wicket | 0.0015 | Wicket | apache wicket
Vaadin | ваадин | 0.003
Lift | lift framework | 0.0008 | Lift | lift framework
Scalatra | | 0.0006
Akka HTTP | akka | 0.002 | Akka HTTP | akka
Yesod | | 0.0006
Servant | | 0.0004
Compojure | | 0.0004
Dancer | dancer perl | 0.0006 | Dancer | dancer perl
Mojolicious | mojo | 0.0008 | Mojolicious | mojo
Catalyst | catalyst perl | 0.0006 | Catalyst | catalyst perl
Kemal | | 0.0005
Genie | genie jl | 0.0004 | Genie | genie jl
Beego | | 0.001
Buffalo | | 0.0008
Revel | | 0.0006
Lumen | lumen laravel | 0.003 | Lumen | lumen laravel
Phalcon | фалкон php | 0.001 | Phalcon | phalcon php
Fat-Free Framework | fat free framework, f3 | 0.0006 | Fat-Free Framework | fat free framework, f3
Bitrix Framework | bitrix, битрикс, 1с-битрикс | 0.003 | Bitrix Framework | bitrix
"""
ROWS4 = [
    ("express", "это фреймворк для JavaScript, а в вопросе JavaScript исключён", "a JavaScript framework, and JavaScript is excluded here"),
    ("nestjs", "это фреймворк для JavaScript, а в вопросе JavaScript исключён", "a JavaScript framework, and JavaScript is excluded here"),
    ("nodejs", "это среда JavaScript, а в вопросе JavaScript исключён", "node js", "a JavaScript runtime, and JavaScript is excluded here"),
    ("koa", "это фреймворк для JavaScript, а в вопросе JavaScript исключён", "a JavaScript framework, and JavaScript is excluded here"),
    ("react", "это фронтенд-библиотека, а не бэкенд-фреймворк", "a front-end library, not a back-end framework"),
    ("angular", "это фронтенд-фреймворк, а не бэкенд", "a front-end framework, not a back-end one"),
    ("vue", "это фронтенд-фреймворк, а не бэкенд", "a front-end framework, not a back-end one"),
    ("bootstrap", "это набор стилей для фронтенда, а не бэкенд-фреймворк", "a front-end style kit, not a back-end framework"),
    ("python", "это язык, а не фреймворк", "a language, not a framework"),
    ("java", "это язык, а не фреймворк", "a language, not a framework"),
    ("фреймворк", "нужно назвать конкретный фреймворк", "framework", "name a specific framework"),
]

# ---------------- i26r5 Amazon product or service (not AWS) ----------------
# Golden: en.wikipedia.org/wiki/Quidsi (read 2026-12-31): "Amazon.com acquired Quidsi, Inc. for $545 million on
# November 8, 2010." (Quidsi = parent of Diapers.com.)
R5 = """
Alexa | алекса, amazon alexa, голосовой помощник amazon, alexa+, alexa plus | 0.2
Kindle | киндл, amazon kindle, kindle paperwhite, kindle oasis, kindle scribe | 0.15
Amazon Prime | prime, прайм, амазон прайм, prime membership | 0.09 | Amazon Prime | prime, prime membership
Echo | amazon echo, эхо, echo dot, эхо дот, echo show, echo studio, колонка amazon | 0.07 | Echo | amazon echo, echo dot, echo show, echo studio
Prime Video | прайм видео, amazon prime video, праймвидео, amazon video, amazon video on demand | 0.06 | Prime Video | amazon prime video, amazon video, amazon video on demand
Twitch | твич | 0.06
Audible | аудибл, audible audiobooks | 0.035
Ring | ринг, ring doorbell, ring video doorbell | 0.03 | Ring | ring doorbell, ring video doorbell
Whole Foods | whole foods market, холл фудс, whole foods amazon | 0.03 | Whole Foods | whole foods market
Fire TV | fire tv stick, fire stick, firestick, fire tv cube, файр тв, файрстик, amazon fire tv | 0.03 | Fire TV | fire tv stick, fire stick, firestick, fire tv cube, amazon fire tv
Fire Tablet | amazon fire, kindle fire, fire hd, fire hd 8, fire hd 10, планшет fire, амазон файр | 0.025 | Fire Tablet | amazon fire, kindle fire, fire hd, fire hd 8, fire hd 10
IMDb | imdb pro, имдб, imdb tv, internet movie database, imdbpro | 0.03 | IMDb | imdb pro, imdbpro, imdb tv, internet movie database
Zoox | зокс | 0.012
Goodreads | гудридс | 0.012
Zappos | заппос | 0.012
Amazon Go | amazon go store, amazon go магазин, go store | 0.012 | Amazon Go | amazon go store, go store
Amazon Music | амазон мьюзик, amazon music unlimited, prime music | 0.012 | Amazon Music | amazon music unlimited, prime music
Amazon Pay | амазон пей | 0.01
Amazon Fresh | fresh, амазон фреш, amazon fresh grocery | 0.008 | Amazon Fresh | fresh, amazon fresh grocery
Amazon Prime Air | prime air, дроны amazon, amazon drone delivery, amazon drones | 0.005 | Amazon Prime Air | prime air, amazon drone delivery, amazon drones
Project Kuiper | kuiper, куйпер, amazon kuiper, amazon leo, leo, проект койпер, койпер | 0.01 | Project Kuiper | kuiper, amazon kuiper, amazon leo, leo
Blink | blink camera, blink cameras, блинк | 0.006 | Blink | blink camera, blink cameras
eero | eero wifi, ееро, eero router | 0.006 | eero | eero wifi, eero router
MGM | metro goldwyn mayer, metro-goldwyn-mayer, mgm studios, мгм, amazon mgm studios | 0.008 | MGM | metro goldwyn mayer, mgm studios, amazon mgm studios
Amazon Studios | amazon original, amazon originals, amazon mgm | 0.006 | Amazon Studios | amazon original, amazon originals
Amazon Luna | luna, амазон луна, luna cloud gaming | 0.005 | Amazon Luna | luna
Amazon Appstore | appstore amazon, amazon app store, амазон аппстор | 0.006 | Amazon Appstore | amazon app store
Amazon Photos | amazon cloud drive, cloud drive, prime photos | 0.004 | Amazon Photos | amazon cloud drive, cloud drive, prime photos
Amazon Business | amazon for business | 0.003 | Amazon Business | amazon for business
Amazon Handmade | handmade | 0.002 | Amazon Handmade | handmade
Amazon Dash | dash button, dash, amazon dash button, кнопка dash, dash wand | 0.006 | Amazon Dash | dash button, dash, amazon dash button, dash wand
Fire Phone | amazon fire phone, фаер фон, файр фон | 0.008 | Fire Phone | amazon fire phone
Amazon Halo | halo, halo band, halo view | 0.003 | Amazon Halo | halo, halo band, halo view
Astro | amazon astro, astro robot, робот astro, амазон астро | 0.004 | Astro | amazon astro, astro robot
AmazonBasics | amazon basics, амазон бейсикс, basics | 0.012 | AmazonBasics | amazon basics, basics
Amazon Locker | amazon lockers, locker, постамат amazon, hub locker | 0.006 | Amazon Locker | amazon lockers, locker, hub locker
Amazon Flex | flex, amazon flex driver | 0.003 | Amazon Flex | flex, amazon flex driver
Amazon Key | key in-home, in-home delivery | 0.002 | Amazon Key | key in home, in home delivery
One Medical | 1life healthcare, onemedical, amazon one medical | 0.004 | One Medical | 1life healthcare, onemedical, amazon one medical
PillPack | pill pack, пиллпак, amazon pharmacy, амазон фармаси | 0.006 | PillPack | pill pack, amazon pharmacy
Souq | souq.com, сук, souq com | 0.003 | Souq | souq.com, souq com
Book Depository | букдепозитори | 0.006 | Book Depository |
ComiXology | comixology, комиксология | 0.004 | ComiXology | comixology
Shopbop | shop bop | 0.001 | Shopbop | shop bop
Diapers.com | diapers, quidsi, diapers com | 0.0012 | Diapers.com | diapers, quidsi, diapers com
Woot | woot.com, вут | 0.003 | Woot | woot.com
Brilliance Audio | brilliance, брильянс аудио | 0.0006 | Brilliance Audio | brilliance
Freevee | amazon freevee, imdb tv freevee, фривии | 0.004 | Freevee | amazon freevee
LoveFilm | love film, лавфильм, lovefilm | 0.002 | LoveFilm | love film
Lab126 | lab 126, лаб126 | 0.0008 | Lab126 | lab 126
Annapurna Labs | annapurna, аннапурна | 0.001 | Annapurna Labs | annapurna
Wondery | вондери | 0.001
Amazon Games | amazon game studios, amazon games studios | 0.004 | Amazon Games | amazon game studios, amazon games studios
New World | нью ворлд, new world mmo, new world aeternum | 0.005 | New World | new world mmo, new world aeternum
Kindle Unlimited | киндл анлимитед, ku | 0.008 | Kindle Unlimited | ku
Kindle Direct Publishing | kdp, amazon kdp, createspace, самиздат amazon, amazon publishing | 0.008 | Kindle Direct Publishing | kdp, amazon kdp, createspace, amazon publishing
Amazon Smile | amazonsmile, smile, амазон смайл | 0.003 | Amazon Smile | amazonsmile, smile
Amazon Warehouse | warehouse deals, amazon warehouse deals, amazon renewed, renewed | 0.002 | Amazon Warehouse | warehouse deals, amazon warehouse deals, amazon renewed, renewed
Amazon Sidewalk | sidewalk, сайдуок | 0.0015 | Amazon Sidewalk | sidewalk
Amazon Robotics | kiva, kiva systems, киву, киба | 0.003 | Amazon Robotics | kiva, kiva systems
Amazon Echo Buds | echo buds, наушники echo | 0.001 | Amazon Echo Buds | echo buds
Amazon Cloud Cam | cloud cam | 0.0006 | Amazon Cloud Cam | cloud cam
Echo Look | эхо лук | 0.0006 | Echo Look |
Amazon Tap | tap | 0.0004 | Amazon Tap | tap
Alexa Internet | alexa.com, alexa rank, alexa traffic rank, alexa com | 0.001 | Alexa Internet | alexa.com, alexa rank, alexa traffic rank, alexa com
A9.com | a9, a9 com | 0.0006 | A9.com | a9, a9 com
Amazon Care | amazon clinic | 0.0006 | Amazon Care | amazon clinic
Amazon Prime Gaming | prime gaming, twitch prime, amazon gaming | 0.005 | Amazon Prime Gaming | prime gaming, twitch prime, amazon gaming
Amazon Dash Cart | dash cart | 0.0008 | Amazon Dash Cart | dash cart
Amazon Scout | scout, amazon scout robot, scout robot | 0.0008 | Amazon Scout | scout, amazon scout robot, scout robot
Amazon Fire Stick Lite | fire stick lite | 0.0004 | Amazon Fire Stick Lite | fire stick lite
Amazon Hub | hub counter, amazon hub counter | 0.0008 | Amazon Hub | hub counter, amazon hub counter
"""
ROWS5 = [
    ("aws", "это облачные сервисы Amazon Web Services, а в вопросе AWS не считается", "Amazon Web Services cloud, which is excluded here"),
    ("amazon web services", "это облачные сервисы AWS, а в вопросе AWS не считается", "AWS cloud, which is excluded here"),
    ("ec2", "это сервис AWS, а в вопросе AWS не считается", "an AWS service, which is excluded here"),
    ("s3", "это сервис AWS, а в вопросе AWS не считается", "an AWS service, which is excluded here"),
    ("lambda", "это сервис AWS, а в вопросе AWS не считается", "an AWS service, which is excluded here"),
    ("dynamodb", "это сервис AWS, а в вопросе AWS не считается", "an AWS service, which is excluded here"),
    ("sagemaker", "это сервис AWS, а в вопросе AWS не считается", "an AWS service, which is excluded here"),
    ("mechanical turk", "это сервис в составе AWS, а в вопросе AWS не считается", "a service inside AWS, which is excluded here"),
    ("amazon", "нужно назвать конкретный продукт или сервис", "amazon", "name a specific product or service"),
    ("walmart", "это другая компания, а не Amazon", "another company, not Amazon"),
    ("alibaba", "это другая компания, а не Amazon", "another company, not Amazon"),
    ("продукт", "нужно назвать конкретный продукт", "product", "name a specific product"),
]

# ---------------- i26r6 display technology ----------------
# Golden: en.wikipedia.org/wiki/Nixie_tube (read 2026-12-31): "The early Nixie displays were made by a small vacuum tube
# manufacturer called Haydu Brothers Laboratories, and were introduced in 1955 by Burroughs Corporation" / "The name
# Nixie was derived by Burroughs from 'NIX I', an abbreviation of 'Numeric Indicator eXperimental No. 1'."
R6 = """
LCD | жк, жидкокристаллический дисплей, жк дисплей, liquid crystal display, liquid crystal, жидкие кристаллы, lcd screen | 0.22
OLED | органический светодиод, олед, organic led, органические светодиоды | 0.2
LED | светодиодный дисплей, светодиод, led display, led backlight, диодный | 0.07
CRT | электронно лучевая трубка, элт, кинескоп, cathode ray tube, электронно-лучевая трубка, ламповый монитор | 0.07
Plasma | плазма, плазменный дисплей, plasma display, plasma panel, pdp, плазменная панель | 0.06
AMOLED | амолед, active matrix oled, super amoled, супер амолед | 0.05
IPS | ips матрица, ипс, in plane switching, ips lcd, super ips | 0.05
E-Ink | e ink, eink, e-paper, epaper, e paper, электронные чернила, электронная бумага, электронные чернила e ink, electronic paper, эл чернила | 0.04
QLED | кьюлед, quantum dot led, qled tv | 0.025
TN | tn матрица, тн, twisted nematic, tn lcd | 0.025
VA | va матрица, ва, vertical alignment, mva, pva | 0.02
TFT | тфт, thin film transistor, tft lcd, tft дисплей | 0.025
Mini-LED | mini led, миниled, мини лед, мини светодиоды, miniled | 0.02 | Mini-LED | mini led, miniled
MicroLED | micro led, микро лед, микросветодиоды, microled | 0.015 | MicroLED | micro led, microled
Quantum dot | квантовые точки, квантовые точки дисплей, quantum dots, qd, qd display | 0.02 | Quantum dot | quantum dots, qd, qd display
QD-OLED | qd oled, qdoled, квантовый oled | 0.006 | QD-OLED | qd oled, qdoled
LTPO | ltpo oled, low temperature polycrystalline oxide | 0.003 | LTPO | ltpo oled, low temperature polycrystalline oxide
LTPS | ltps lcd, low temperature polysilicon | 0.002 | LTPS | ltps lcd, low temperature polysilicon
PMOLED | pm oled, passive matrix oled, passive matrix | 0.0015 | PMOLED | pm oled, passive matrix oled, passive matrix
WOLED | w oled, white oled, woled tv | 0.0015 | WOLED | w oled, white oled
Flexible OLED | гибкий oled, flexible display, гибкий дисплей, foldable display, folded oled | 0.006 | Flexible OLED | flexible display, foldable display
Transparent OLED | transparent display, прозрачный дисплей, прозрачный oled | 0.004 | Transparent OLED | transparent display
VFD | vacuum fluorescent display, вакуумный люминесцентный дисплей, вфд, vacuum fluorescent | 0.007 | VFD | vacuum fluorescent display, vacuum fluorescent
Nixie tube | nixie, никси, лампа никси, газоразрядный индикатор, nixie display, nixie tubes | 0.001 | Nixie tube | nixie, nixie display, nixie tubes
Seven-segment display | seven segment display, семисегментный индикатор, семисегментный дисплей, 7 segment, 7 segment display, 7 сегментов, seven segment | 0.006 | Seven-segment display | seven segment display, 7 segment, 7 segment display, seven segment
Fourteen-segment display | 14 segment display, 14 segment, sixteen segment display, 16 segment display, alphanumeric segment display | 0.001 | Fourteen-segment display | 14 segment display, 14 segment, sixteen segment display, 16 segment display
Dot-matrix display | dot matrix, точечный дисплей, точечная матрица, dot matrix display, матричный дисплей | 0.005 | Dot-matrix display | dot matrix, dot matrix display
LED matrix | светодиодная матрица, led matrix display, светодиодный экран, matrix led | 0.005 | LED matrix | led matrix display
DLP | digital light processing, dlp projector, dlp проектор, длп | 0.008 | DLP | digital light processing, dlp projector
LCoS | liquid crystal on silicon, lcos projector | 0.002 | LCoS | liquid crystal on silicon, lcos projector
Laser projection | лазерный проектор, лазерный дисплей, laser display, laser projector, laser tv | 0.003 | Laser projection | laser display, laser projector, laser tv
Holographic display | голографический дисплей, голограмма, hologram display, holographic | 0.004 | Holographic display | hologram display, holographic
Light field display | световое поле, lightfield display, light-field display | 0.0015 | Light field display | lightfield display
Volumetric display | объёмный дисплей, объемный дисплей, 3d volumetric | 0.0015 | Volumetric display | 3d volumetric
Stereoscopic 3D display | 3d дисплей, 3d display, стереоскопический дисплей, stereoscopic display, 3d, анаглиф, shutter glasses, active shutter | 0.004 | Stereoscopic 3D display | 3d display, stereoscopic display, 3d, active shutter
Autostereoscopic display | автостереоскопический дисплей, glasses free 3d, 3d без очков, lenticular display, lenticular | 0.0015 | Autostereoscopic display | glasses free 3d, lenticular display, lenticular
Electrowetting display | электросмачивание, electrowetting, electro wetting | 0.0006 | Electrowetting display | electrowetting, electro wetting
Interferometric modulator display | imod, mirasol, миразол, interferometric modulator | 0.0006 | Interferometric modulator display | imod, mirasol, interferometric modulator
Electrochromic display | электрохромный дисплей, electrochromic | 0.0006 | Electrochromic display | electrochromic
Gyricon | gyricon display, electronic paper gyricon | 0.0003 | Gyricon | gyricon display
Electroluminescent display | eld, электролюминесцентный дисплей, el display, elд, electroluminescent | 0.0015 | Electroluminescent display | eld, el display, electroluminescent
Field emission display | fed, эмиссионный дисплей, дисплей с полевой эмиссией | 0.001 | Field emission display | fed
SED | surface conduction electron emitter display, sed tv | 0.0008 | SED | surface conduction electron emitter display, sed tv
Vector display | векторный дисплей, vector monitor, vector scan, векторный монитор | 0.0025 | Vector display | vector monitor, vector scan
Storage tube | storage tube display, запоминающая электронно лучевая трубка, tektronix storage tube, direct view storage tube, dvst | 0.0008 | Storage tube | storage tube display, tektronix storage tube, direct view storage tube, dvst
Williams tube | williams kilburn tube, трубка вильямса | 0.0005 | Williams tube | williams kilburn tube
Trinitron | тринитрон, aperture grille, апертурная решётка | 0.003 | Trinitron | aperture grille
Shadow mask | теневая маска, shadow mask crt | 0.0008 | Shadow mask | shadow mask crt
Rear-projection TV | rear projection, проекционный телевизор, rear projection tv, rptv, проекционное телевидение | 0.002 | Rear-projection TV | rear projection, rear projection tv, rptv
LCD projector | жк проектор, lcd проектор, lcd projection | 0.002 | LCD projector | lcd projection
CRT projector | электронно лучевой проектор, crt projection, трубочный проектор | 0.001 | CRT projector | crt projection
STN | super twisted nematic, stn lcd, dstn, double super twisted nematic | 0.0012 | STN | super twisted nematic, stn lcd, dstn, double super twisted nematic
FFS | fringe field switching, ffs lcd | 0.0005 | FFS | fringe field switching, ffs lcd
PLS | plane to line switching, plane line switching | 0.0004 | PLS | plane to line switching
Transflective LCD | transflective, трансфлективный дисплей | 0.0006 | Transflective LCD | transflective
Reflective LCD | reflective display, отражающий дисплей, reflective | 0.0008 | Reflective LCD | reflective display, reflective
Memory LCD | memory in pixel, mip display, sharp memory lcd, mip | 0.0006 | Memory LCD | memory in pixel, mip display, sharp memory lcd, mip
Cholesteric LCD | cholesteric, холестерический дисплей, ch lcd | 0.0004 | Cholesteric LCD | cholesteric, ch lcd
Ferroelectric LCD | ferroelectric display, fld, ferroelectric | 0.0003 | Ferroelectric LCD | ferroelectric display, ferroelectric
Crystal LED | crystal led sony, sony crystal led | 0.0004 | Crystal LED | crystal led sony, sony crystal led
QDLED | qd led, electroluminescent quantum dot, quantum dot led display, qled electroluminescent, eqled, qd-led | 0.0012 | QDLED | qd led, electroluminescent quantum dot, quantum dot led display, eqled
Local dimming | full array local dimming, fald, локальная подсветка, локальное затемнение | 0.002 | Local dimming | full array local dimming, fald
Virtual retinal display | vrd, retinal projection, виртуальный ретинальный дисплей, retinal display | 0.0006 | Virtual retinal display | vrd, retinal projection, retinal display
Microdisplay | oled on silicon, oled microdisplay, micro display, микродисплей, oledos | 0.002 | Microdisplay | oled on silicon, oled microdisplay, micro display
Head-up display | hud, head up display, проекционный дисплей, лобовое стекло дисплей | 0.0025 | Head-up display | hud, head up display
Eidophor | эйдофор | 0.0003 | Eidophor |
Panaplex | panaplex display, burroughs panaplex | 0.0003 | Panaplex | panaplex display, burroughs panaplex
Blue phase LCD | blue phase, bpm lcd | 0.0003 | Blue phase LCD | blue phase
"""
ROWS6 = [
    ("retina", "это маркетинговое название Apple, а не технология дисплея", "Apple's marketing name, not a display technology"),
    ("hdr", "это формат динамического диапазона, а не технология дисплея", "a dynamic-range format, not a display technology"),
    ("4k", "это разрешение, а не технология дисплея", "a resolution, not a display technology"),
    ("full hd", "это разрешение, а не технология дисплея", "a resolution, not a display technology"),
    ("hdmi", "это интерфейс подключения, а не технология дисплея", "a connection interface, not a display technology"),
    ("gorilla glass", "это защитное стекло, а не технология дисплея", "protective glass, not a display technology"),
    ("touchscreen", "это способ ввода, а не технология отображения", "an input method, not a display technology"),
    ("сенсорный экран", "это способ ввода, а не технология отображения", "touch screen", "an input method, not a display technology"),
    ("монитор", "нужно назвать технологию, а не устройство", "monitor", "name a technology, not a device"),
    ("экран", "нужно назвать конкретную технологию", "screen", "name a specific technology"),
    ("дисплей", "нужно назвать конкретную технологию", "display", "name a specific technology"),
]

# ---------------- i26r7 term that starts with e- ----------------
# Golden: en.wikipedia.org/wiki/E-gold (read 2026-12-31): "E-gold or eGold was a digital gold currency operated by
# Gold & Silver Reserve Inc. E-gold was launched in 1996 and grew to five million accounts by 2009, when transfers were
# suspended due to legal issues."
R7 = """
e-mail | email, e mail, электронная почта, имейл, емейл, имэйл, эл почта | 0.3 | e-mail | email, e mail
eBay | ebay, ибей, иби, e bay, e-bay | 0.15 | eBay | ebay, e bay
e-commerce | ecommerce, e commerce, электронная коммерция, интернет торговля, ecom, e-com | 0.13 | e-commerce | ecommerce, e commerce, ecom
e-book | ebook, e book, электронная книга, ebooks, е-бук, ibook | 0.06 | e-book | ebook, e book, ebooks
e-sports | esports, e sports, киберспорт, e-sport, esport, e sport | 0.04 | e-sports | esports, e sports, e-sport, esport
e-learning | elearning, e learning, электронное обучение, дистанционное обучение | 0.02 | e-learning | elearning, e learning
e-government | egovernment, e government, электронное правительство, e-gov, egov | 0.015 | e-government | egovernment, e government, e-gov, egov
e-reader | ereader, e reader, электронная книга ридер, ридер, электронный ридер | 0.015 | e-reader | ereader, e reader
e-ink | eink, e ink, электронные чернила | 0.012 | e-ink | eink, e ink
e-wallet | ewallet, e wallet, электронный кошелёк, электронный кошелек | 0.012 | e-wallet | ewallet, e wallet
e-signature | esignature, e signature, электронная подпись, электронная цифровая подпись, эцп, esign, e-sign, e sign, электронная подпись эп, digital signature | 0.012 | e-signature | esignature, e signature, esign, e-sign
e-paper | epaper, e paper, электронная бумага | 0.006 | e-paper | epaper, e paper
e-banking | ebanking, e banking, электронный банкинг, интернет банкинг, e-bank | 0.006 | e-banking | ebanking, e banking, e-bank
e-business | ebusiness, e business, электронный бизнес | 0.006 | e-business | ebusiness, e business
e-ticket | eticket, e ticket, электронный билет, e-tickets | 0.01 | e-ticket | eticket, e ticket, e-tickets
e-invoice | einvoice, e invoice, электронный счёт, электронный счет, электронная накладная, e-invoicing | 0.004 | e-invoice | einvoice, e invoice, e-invoicing
e-voting | evoting, e voting, электронное голосование, i-voting | 0.004 | e-voting | evoting, e voting
e-health | ehealth, e health, электронное здравоохранение, цифровая медицина | 0.003 | e-health | ehealth, e health
e-waste | ewaste, e waste, электронные отходы, электронный мусор | 0.006 | e-waste | ewaste, e waste
e-bike | ebike, e bike, электровелосипед, электробайк, электрический велосипед | 0.008 | e-bike | ebike, e bike
e-scooter | escooter, e scooter, электросамокат, электрический самокат | 0.006 | e-scooter | escooter, e scooter
e-zine | ezine, e zine, электронный журнал | 0.003 | e-zine | ezine, e zine
e-tailer | etailer, e tailer, e-tail, etail | 0.0015 | e-tailer | etailer, e tailer, e-tail, etail
e-cash | ecash, e cash, электронные деньги, digicash | 0.003 | e-cash | ecash, e cash
e-money | emoney, e money | 0.003 | e-money | emoney, e money
e-gold | egold, e gold, э-голд | 0.001 | e-gold | egold, e gold
e-prescription | eprescription, e prescription, электронный рецепт, erx, e-rx | 0.002 | e-prescription | eprescription, e prescription, erx, e-rx
e-visa | evisa, e visa, электронная виза | 0.003 | e-visa | evisa, e visa
e-passport | epassport, e passport, электронный паспорт, биометрический паспорт | 0.003 | e-passport | epassport, e passport
e-residency | eresidency, e residency, электронное резидентство, e-estonia, e estonia | 0.003 | e-residency | eresidency, e residency
e-fax | efax, e fax, интернет факс | 0.002 | e-fax | efax, e fax
e-discovery | ediscovery, e discovery | 0.0015 | e-discovery | ediscovery, e discovery
e-procurement | eprocurement, e procurement, электронные закупки, электронные торги | 0.003 | e-procurement | eprocurement, e procurement
e-marketing | emarketing, e marketing, интернет маркетинг | 0.003 | e-marketing | emarketing, e marketing
e-publishing | epublishing, e publishing, электронное издание | 0.0015 | e-publishing | epublishing, e publishing
e-toll | etoll, e toll, электронная оплата проезда | 0.0012 | e-toll | etoll, e toll
e-card | ecard, e card, электронная открытка, e-cards, открытка | 0.003 | e-card | ecard, e card, e-cards
e-cigarette | ecigarette, e cigarette, электронная сигарета, e-cig, ecig | 0.006 | e-cigarette | ecigarette, e cigarette, e-cig, ecig, vape
e-marketplace | emarketplace, e marketplace, электронная торговая площадка, e-market | 0.0012 | e-marketplace | emarketplace, e marketplace, e-market
e-tutor | etutor, e tutor, e-tutoring, электронный репетитор | 0.0008 | e-tutor | etutor, e tutor, e-tutoring
e-library | elibrary, e library, электронная библиотека | 0.003 | e-library | elibrary, e library
e-journal | ejournal, e journal | 0.0008 | e-journal | ejournal, e journal
e-portfolio | eportfolio, e portfolio, электронное портфолио | 0.001 | e-portfolio | eportfolio, e portfolio
e-conference | econference, e conference | 0.0005 | e-conference | econference, e conference
e-democracy | edemocracy, e democracy, электронная демократия | 0.0012 | e-democracy | edemocracy, e democracy
e-participation | eparticipation, e participation | 0.0006 | e-participation | eparticipation, e participation
e-service | eservice, e service, электронная услуга, электронные услуги, e-services | 0.003 | e-service | eservice, e service, e-services
e-payment | epayment, e payment, электронный платёж, электронный платеж, e-payments | 0.003 | e-payment | epayment, e payment, e-payments
eSIM | e-sim, e sim, есим, электронная сим, электронная сим-карта | 0.04 | eSIM | e-sim, e sim
ePub | epub, e-pub, e pub, епаб | 0.012 | ePub | epub, e-pub, e pub
eMule | emule, е-мюль, имуль, эмуль, e mule | 0.004 | eMule | emule, e mule
eDonkey | edonkey, e donkey, eDonkey2000, edonkey2000, едонки | 0.003 | eDonkey | edonkey, e donkey, edonkey2000
eMachines | emachines, e machines | 0.002 | eMachines | emachines, e machines
eToro | etoro | 0.002 | eToro | etoro
eHarmony | eharmony | 0.002 | eHarmony | eharmony
E-Trade | etrade, e trade, e*trade | 0.002 | E-Trade | etrade, e trade
eMMC | emmc, e mmc | 0.006 | eMMC | emmc, e mmc
eSATA | esata, e sata | 0.003 | eSATA | esata, e sata
eFuse | efuse, e fuse | 0.0008 | eFuse | efuse, e fuse
eGPU | egpu, e gpu, внешняя видеокарта | 0.002 | eGPU | egpu, e gpu
eVTOL | evtol, e vtol | 0.0008 | eVTOL | evtol, e vtol
eDP | edp, embedded displayport | 0.0006 | eDP | edp, embedded displayport
eBPF | ebpf, e bpf | 0.004 | eBPF | ebpf, e bpf
eMarketer | emarketer | 0.0005 | eMarketer | emarketer
eDirectory | edirectory | 0.0003 | eDirectory | edirectory
eTax | etax, e tax, электронная декларация | 0.0008 | eTax | etax, e tax
eCall | ecall, e call | 0.0006 | eCall | ecall, e call
eID | eid, e id, электронное удостоверение | 0.0015 | eID | eid, e id
eKYC | ekyc, e kyc | 0.0006 | eKYC | ekyc, e kyc
"""
ROWS7 = [
    ("email", "здесь нужны термины с приставкой e-, а не сам e-mail в другой записи", "plain email is accepted as e-mail, so this entry is unused"),
]
ROWS7 = [
    ("ebay.com", "это адрес сайта, а не термин", "a web address, not a term"),
    ("ebay store", "это не отдельный термин с приставкой e-", "not a separate e- term"),
    ("e", "нужно назвать целое слово, а не одну букву", "a whole term is needed, not one letter"),
    ("e-", "нужно назвать целое слово, а не приставку", "a whole term is needed, not the prefix"),
    ("электронный", "нужно назвать конкретный термин", "electronic", "name a specific term"),
    ("amazon", "в названии нет приставки e-", "there is no e- prefix in the name"),
    ("google", "в названии нет приставки e-", "there is no e- prefix in the name"),
    ("i-phone", "приставка здесь i, а не e", "the prefix is i, not e"),
    ("iphone", "приставка здесь i, а не e", "the prefix is i, not e"),
    ("m-commerce", "приставка здесь m, а не e", "the prefix is m, not e"),
]

rare = [
    Q("i26r1", ["функция", "numpy", "np", "функция numpy"], ["function", "numpy", "np", "the"], R1, ROWS1,
      "Засчитывать функции NumPy: создания массивов (array, zeros, arange), математические (sqrt, exp, sin), статистические (mean, std, median), линейная алгебра (linalg.inv, dot, matmul), случайные числа (random.rand, random.seed), сортировка, форма и склейка, ввод-вывод. Запись с префиксом np. или numpy. и без него считается одним ответом. Функции из подмодулей (np.linalg.inv, np.random.seed) тоже засчитываются, а сам модуль (linalg, random) без функции считается ответом random. Другие библиотеки (pandas, SciPy), встроенные функции Python (len, range) и класс ndarray не засчитывать.",
      "Count NumPy functions: array creation (array, zeros, arange), math (sqrt, exp, sin), statistics (mean, std, median), linear algebra (linalg.inv, dot, matmul), random numbers (random.rand, random.seed), sorting, shape and joining, input and output. With or without the np. or numpy. prefix it is one answer. Functions of submodules (np.linalg.inv, np.random.seed) count too; the bare module random counts as the answer random. Other libraries (pandas, SciPy), built-in Python functions (len, range) and the ndarray class do not count.",
      ("hanning", "оконная функция Ханна названа в честь австрийского метеоролога Юлиуса фон Ханна",
       "the Hann window function is named after the Austrian meteorologist Julius von Hann"),
      pre=("np.", "numpy."), call=True),
    Q("i26r2", ["термин", "моделирование"], ["term", "modeling", "modelling", "the"], R2, ROWS2,
      "Засчитывать термины моделирования и проектирования хранилищ данных: таблицы фактов и измерений, схемы (звезда, снежинка), медленно меняющиеся измерения (SCD всех типов), подходы (Кимбалл, Инмон, Data Vault, якорное моделирование), элементы Data Vault (Hub, Link, Satellite), слои и понятия (staging, ODS, витрина, гранулярность, суррогатный ключ), OLAP-термины (куб, мера, drill down). SCD Type 1, 2, 3 и 6 считаются разными ответами, просто SCD и «медленно меняющиеся измерения» считаются одним ответом. Названия продуктов (Snowflake, Redshift, BigQuery), инструменты (dbt, Airflow) и общие слова («база данных») не засчитывать.",
      "Count terms from data warehouse modeling and design: fact and dimension tables, schemas (star, snowflake), slowly changing dimensions (SCD of every type), approaches (Kimball, Inmon, Data Vault, anchor modeling), Data Vault parts (Hub, Link, Satellite), layers and concepts (staging, ODS, data mart, grain, surrogate key), OLAP terms (cube, measure, drill down). SCD Type 1, 2, 3 and 6 are different answers; plain SCD and slowly changing dimension are one answer. Product names (Snowflake, Redshift, BigQuery), tools (dbt, Airflow) and general words (database) do not count.",
      ("Anchor modeling", "якорное моделирование придумали Олле Регардт и Ларс Рённбэк в Швеции: первое хранилище по этой технике построили в 2004 году для страховой компании, а таблицы получаются почти в шестой нормальной форме",
       "anchor modeling was created by Olle Regardt and Lars Ronnback in Sweden: the first data warehouse built with it was made in 2004 for an insurance company, and its tables end up mostly in sixth normal form")),
    Q("i26r3", ["слой", "тип слоя", "нейросеть", "нейронная сеть"], ["layer", "type of layer", "neural network", "the", "a"], R3, ROWS3,
      "Засчитывать типы слоёв нейронных сетей: полносвязные, свёрточные, рекуррентные (RNN, LSTM, GRU), пулинг, нормализации (BatchNorm, LayerNorm), внимание и трансформерные блоки, эмбеддинги, Dropout, остаточные блоки, графовые и специальные слои. Слои с похожим смыслом под разными именами (Dense, Linear, Fully connected) считаются одним ответом; разные виды свёртки (транспонированная, расширенная, depthwise) считаются отдельными. Функции активации (ReLU), потери, оптимизаторы, целые архитектуры (ResNet, BERT) и модели не засчитывать.",
      "Count types of neural network layers: dense, convolutional, recurrent (RNN, LSTM, GRU), pooling, normalisation (BatchNorm, LayerNorm), attention and transformer blocks, embeddings, Dropout, residual blocks, graph and special layers. Layers with the same meaning under different names (Dense, Linear, Fully connected) are one answer; different kinds of convolution (transposed, dilated, depthwise) are separate. Activation functions (ReLU), losses, optimizers, whole architectures (ResNet, BERT) and models do not count.",
      ("Capsule layer", "капсульный слой добавляет в свёрточную сеть структуры-капсулы, выход которых это вектор с вероятностью объекта и его позой; такой подход решает «проблему Пикассо» с неверным взаимным расположением частей", "a capsule layer adds structures called capsules to a convolutional network; its output is a vector of the probability and pose of an observation, which addresses the Picasso problem of parts in the wrong spatial arrangement")),
    Q("i26r4", ["фреймворк", "бэкенд", "бэкенд фреймворк", "бекенд", "веб фреймворк", "framework"], ["framework", "back end", "backend", "web framework", "the", "a"], R4, ROWS4,
      "Засчитывать бэкенд-веб-фреймворки на любых языках, кроме JavaScript и TypeScript: Python (Django, Flask, FastAPI), Java и Kotlin (Spring, Quarkus, Ktor), Ruby (Rails, Sinatra), PHP (Laravel, Symfony), Go (Gin, Echo, Fiber), Rust (Actix, Axum), C# (ASP.NET), Elixir (Phoenix) и другие. Spring и Spring Boot считаются одним ответом, Django и Django REST Framework тоже. Фронтенд-фреймворки (React, Angular, Vue), JavaScript и TypeScript-фреймворки (Express, NestJS), языки и CMS (WordPress) не засчитывать.",
      "Count back-end web frameworks in any language except JavaScript and TypeScript: Python (Django, Flask, FastAPI), Java and Kotlin (Spring, Quarkus, Ktor), Ruby (Rails, Sinatra), PHP (Laravel, Symfony), Go (Gin, Echo, Fiber), Rust (Actix, Axum), C# (ASP.NET), Elixir (Phoenix) and others. Spring and Spring Boot are one answer, and so are Django and Django REST Framework. Front-end frameworks (React, Angular, Vue), JavaScript and TypeScript frameworks (Express, NestJS), languages and CMSs (WordPress) do not count.",
      ("Zope", "название Zope расшифровывается как Z Object Publishing Environment, и это была первая система, применившая подход публикации объектов в вебе; компанию основали в 1995 году, а в 2000 году к ней присоединились создатели Python",
       "Zope stands for Z Object Publishing Environment and was the first system to use object publishing for the web; the company was formed in 1995 and the creators of Python joined it in 2000")),
    Q("i26r5", ["продукт", "сервис", "amazon", "амазон"], ["product", "service", "amazon", "the", "a"], R5, ROWS5,
      "Засчитывать продукты, сервисы, устройства, приложения и компании, которыми владеет Amazon, кроме сервисов AWS: Alexa, Kindle, Prime, Echo, Fire TV, Prime Video, Twitch, Audible, Ring, Whole Foods, Zoox, IMDb, Goodreads, Zappos, MGM, а также закрытые и купленные (Fire Phone, Diapers.com, LoveFilm). Одно и то же под разными названиями (Alexa и Amazon Alexa) считается одним ответом. Облачные сервисы AWS (EC2, S3, Lambda), другие компании и общие слова не засчитывать.",
      "Count products, services, devices, apps and companies that Amazon owns, except AWS services: Alexa, Kindle, Prime, Echo, Fire TV, Prime Video, Twitch, Audible, Ring, Whole Foods, Zoox, IMDb, Goodreads, Zappos, MGM, and closed or acquired ones too (Fire Phone, Diapers.com, LoveFilm). One thing under different names (Alexa and Amazon Alexa) is one answer. AWS cloud services (EC2, S3, Lambda), other companies and general words do not count.",
      ("Diapers.com", "сайт подгузников Diapers.com принадлежал компании Quidsi, которую Amazon купил 8 ноября 2010 года за 545 миллионов долларов",
       "the diaper site Diapers.com belonged to Quidsi, which Amazon bought on 8 November 2010 for 545 million dollars")),
    Q("i26r6", ["технология", "дисплей", "экран", "технология дисплея", "матрица"], ["technology", "display", "screen", "display technology", "panel", "the", "a"], R6, ROWS6,
      "Засчитывать технологии дисплеев и экранов любой эпохи: жидкокристаллические (LCD, TN, IPS, VA), светодиодные и органические (LED, OLED, AMOLED, MicroLED), электронно-лучевые (CRT), плазма, электронная бумага, проекционные (DLP, LCoS), газоразрядные (Nixie), сегментные и точечные индикаторы, голографические и объёмные. Одна технология под разными названиями (E-Ink и электронная бумага) считается одним ответом; LCD и его виды (IPS, TN) считаются разными ответами. Разрешения (4K), форматы (HDR), торговые названия без технологии (Retina), интерфейсы и общие слова не засчитывать.",
      "Count display and screen technologies of any era: liquid crystal (LCD, TN, IPS, VA), LED and organic (LED, OLED, AMOLED, MicroLED), cathode-ray (CRT), plasma, electronic paper, projection (DLP, LCoS), gas-discharge (Nixie), segment and dot-matrix indicators, holographic and volumetric. One technology under several names (E-Ink and electronic paper) is one answer; LCD and its kinds (IPS, TN) are different answers. Resolutions (4K), formats (HDR), marketing names without a technology (Retina), interfaces and general words do not count.",
      ("Nixie tube", "лампы Nixie для цифр выпустила в 1955 году фирма Burroughs, а название сокращает NIX I, то есть Numeric Indicator eXperimental No. 1",
       "Nixie tubes for digits were introduced by Burroughs in 1955, and the name comes from NIX I, short for Numeric Indicator eXperimental No. 1")),
    Q("i26r7", ["термин", "слово"], ["term", "word", "the"], R7, ROWS7,
      "Засчитывать термины, названия и сервисы на английском, которые начинаются с приставки e- или буквы e (e-mail, eBay, e-commerce, e-book, e-sports, eSIM, eMMC). Запись с дефисом, пробелом и без них (e-mail, email, e mail) считается одним ответом. Термины на другие буквы-приставки (iPhone, m-commerce) и названия без этой приставки не засчитывать. e-ink и e-paper считаются разными ответами.",
      "Count English terms, names and services that start with the prefix e- or the letter e (e-mail, eBay, e-commerce, e-book, e-sports, eSIM, eMMC). With a hyphen, a space or neither (e-mail, email, e mail) it is one answer. Terms with other prefix letters (iPhone, m-commerce) and names without this prefix do not count. e-ink and e-paper are different answers.",
      ("e-gold", "цифровая золотая валюта e-gold запущена в 1996 году и к 2009 году выросла до пяти миллионов счетов, когда переводы остановили из-за судебных проблем",
       "the digital gold currency e-gold launched in 1996 and grew to five million accounts by 2009, when transfers were suspended because of legal trouble")),
]

write_day(26, rare, OUT, EN_OUT, "gen_it_day26.py")
