"""Generate content/it/days/day17.json and content/it/en/day17_en.txt (IT Edition day 17 = 2027-01-17).

Usage (from the project folder):
    python scripts/it/gen_it_day17.py content/it/days/day17.json content/it/en/day17_en.txt
    python scripts/add_en.py content/it/days/day17.json content/it/en/day17_en.txt
    python scripts/it/verify_it_day.py content/it/days/day17.json

Prompts: content/it/candidates_days7-30.json, ids i17r1..i17r7. Spec: docs/IT_EDITION_ANSWERS_SPEC.md.
Answer line: Ru | ru aliases | share | En | en aliases (empty En = same as Ru, filled by it_util_d14_17.fill).
Shares are eyeball estimates (unverified). Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402
from it_util_d14_17 import fill  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i17r1 top-level domain ----------------
# Golden: en.wikipedia.org/wiki/.bv (read 2026-12-31): reserved for the uninhabited Norwegian territory of Bouvet
# Island; "Not in use; authorities decided that use of the .no domain is sufficient."
R1 = """
.com | com, ком, точка ком, дот ком, dot com | 0.25
.ru | ru, ру, точка ру, рф ру | 0.2
.org | org, орг | 0.1
.net | net, нет | 0.09
.io | io, ио | 0.04
.edu | edu, эду | 0.035
.gov | gov, гов | 0.03
.uk | uk, co.uk, .co.uk, юк | 0.03
.de | de, де | 0.03
.рф | рф, rf | 0.03
.ua | ua, юа, уа | 0.025
.info | info, инфо | 0.02
.biz | biz, биз | 0.01
.us | us | 0.015
.fr | fr | 0.015
.jp | jp | 0.015
.cn | cn | 0.015
.in | in | 0.012
.br | br | 0.008
.it | it | 0.008
.es | es | 0.008
.nl | nl | 0.006
.ca | ca | 0.008
.au | au | 0.008
.eu | eu | 0.01
.tv | tv | 0.012
.me | me | 0.008
.co | co | 0.01
.ai | ai | 0.02
.app | app | 0.008
.dev | dev | 0.01
.xyz | xyz | 0.008
.online | online | 0.004
.site | site | 0.003
.shop | shop | 0.003
.store | store | 0.003
.tech | tech | 0.004
.cloud | cloud | 0.003
.mil | mil | 0.012
.int | int | 0.006
.mobi | mobi | 0.004
.name | name | 0.002
.pro | pro | 0.003
.aero | aero | 0.003
.coop | coop | 0.003
.museum | museum | 0.004
.travel | travel | 0.003
.jobs | jobs | 0.002
.cat | cat | 0.002
.tel | tel | 0.002
.asia | asia | 0.003
.su | su | 0.02
.by | by | 0.012
.kz | kz | 0.01
.pl | pl | 0.008
.se | se | 0.005
.no | no | 0.005
.fi | fi | 0.004
.ch | ch | 0.006
.at | at | 0.004
.be | be | 0.004
.cz | cz | 0.004
.kr | kr | 0.005
.mx | mx | 0.004
.ar | ar | 0.002
.za | za | 0.004
.tk | tk | 0.006
.ly | ly | 0.004
.fm | fm | 0.005
.gg | gg | 0.004
.sh | sh | 0.002
.cc | cc | 0.003
.ws | ws | 0.002
.to | to | 0.003
.vc | vc | 0.0012
.ac | ac | 0.002
.ag | ag | 0.0012
.am | am | 0.002
.ee | ee | 0.0012
.lv | lv | 0.002
.lt | lt | 0.002
.gr | gr | 0.003
.tr | tr | 0.003
.il | il | 0.003
.ir | ir | 0.003
.sa | sa | 0.002
.pk | pk | 0.0012
.nz | nz | 0.004
.sg | sg | 0.003
.hk | hk | 0.003
.tw | tw | 0.002
.xxx | xxx | 0.012
.arpa | arpa | 0.002
.test | test | 0.001
.localhost | localhost | 0.001
.example | example | 0.0008
.invalid | invalid | 0.0008
.onion | onion | 0.0015
.bv | bv, буве, bouvet island | 0.0015
.sj | sj | 0.0008
.eh | eh | 0.0008
.gb | gb | 0.0008
.yu | yu | 0.001
.dd | dd | 0.0008
.cs | cs | 0.0008
.zr | zr | 0.0006
.tp | tp | 0.0006
.an | an | 0.0006
.vatican | | 0.0001
"""
ROWS1 = [
    ("www", "это часть адреса сайта, а не домен верхнего уровня", "a part of a website address, not a top-level domain"),
    ("http", "это протокол, а не домен", "a protocol, not a domain"),
    ("https", "это протокол, а не домен", "a protocol, not a domain"),
    ("html", "это формат, а не домен", "a format, not a domain"),
    ("google.com", "это домен второго уровня целиком, а не окончание", "a full second-level domain, not the ending"),
    ("домен", "нужно назвать конкретное окончание", "domain", "name a specific ending"),
    (".exe", "это расширение файла, а не домен", "exe", "a file extension, not a domain"),
    (".pdf", "это расширение файла, а не домен", "pdf", "a file extension, not a domain"),
]

# ---------------- i17r2 USSR/Russian computer scientist or engineer ----------------
# Golden: en.wikipedia.org/wiki/Setun (read 2026-12-31): "built under the leadership of Sergei Sobolev and Nikolay
# Brusentsov", "developed in 1958 at Moscow State University", "the first modern ternary computer, using the balanced
# ternary numeral system."
R2 = """
Лебедев | lebedev, сергей лебедев, сергей алексеевич лебедев | 0.22
Ершов | ershov, андрей ершов, андрей петрович ершов | 0.07
Глушков | glushkov, виктор глушков | 0.07
Бабаян | babayan, борис бабаян | 0.05
Брусенцов | brusentsov, николай брусенцов | 0.002
Рамеев | rameev, башир рамеев | 0.008
Каляев | kalyaev, анатолий каляев | 0.003
Мельников | melnikov, всеволод мельников | 0.004
Ляпунов | lyapunov, алексей ляпунов | 0.01
Берг | berg, аксель берг | 0.008
Китов | kitov, анатолий китов | 0.012
Брук | bruk, исаак брук | 0.012
Лукьянов | lukyanov, владимир лукьянов | 0.003
Левин | levin, леонид левин | 0.04
Соболев | sobolev, сергей соболев | 0.012
Пажитнов | pajitnov, pazhitnov, алексей пажитнов | 0.06
Касперский | kaspersky, евгений касперский | 0.06
Дуров | durov, павел дуров | 0.04
Сергей Брин | brin, брин, sergey brin | 0.05
Илья Сутскевер | sutskever, суцкевер, илья суцкевер, ilya sutskever | 0.015
Сегалович | segalovich, илья сегалович | 0.01
Дородницын | dorodnitsyn, анатолий дородницын | 0.002
Семёнихин | semenikhin, семенихин | 0.0006
Прангишвили | prangishvili, игорь прангишвили | 0.002
Малашевич | malashevich, борис малашевич | 0.001
Бусленко | buslenko | 0.0008
Гаврилов | gavrilov | 0.0006
Поспелов | pospelov, дмитрий поспелов | 0.002
Завалишин | zavalishin | 0.0006
Мамиконов | mamikonov | 0.0006
Пиотровский | piotrovsky | 0.0006
Шура-Бура | shura-bura, шура бура, михаил шура-бура | 0.002
Бурцев | burtsev, всеволод бурцев | 0.004
Юсупов | | 0.0006
Хорошевский | khoroshevsky | 0.001

Карцев | kartsev, михаил карцев | 0.001
Матюхин | matyukhin, николай матюхин | 0.0008
Евреинов | evreinov, эдуард евреинов | 0.0006
Базилевский | bazilevsky, юрий базилевский | 0.0006
Пухов | pukhov, георгий пухов | 0.0006
"""
ROWS2 = [
    ("тьюринг", "это британский учёный, а не из СССР или России", "turing", "a British scientist, not from the USSR or Russia"),
    ("гейтс", "это американец, а не из СССР или России", "gates", "an American, not from the USSR or Russia"),
    ("джобс", "это американец, а не из СССР или России", "jobs", "an American, not from the USSR or Russia"),
    ("маск", "это не учёный из СССР или России", "musk", "not a scientist from the USSR or Russia"),
    ("торвальдс", "это финский программист, а не из СССР или России", "torvalds", "a Finnish programmer, not from the USSR or Russia"),
    ("ученый", "нужна конкретная фамилия", "scientist", "a specific surname is needed"),
    ("инженер", "нужна конкретная фамилия", "engineer", "a specific surname is needed"),
]

# ---------------- i17r3 AI/ML researcher ----------------
# Golden: en.wikipedia.org/wiki/Seppo_Linnainmaa (read 2026-12-31): backpropagation "was first described in
# Linnainmaa's 1970 master's thesis"; "he introduced the reverse mode of automatic differentiation (AD)".
R3 = """
Хинтон | hinton, джеффри хинтон, geoffrey hinton | 0.24
Лекун | lecun, ян лекун, yann lecun, лекан, ле кун | 0.12
Бенджио | bengio, йошуа бенжио, yoshua bengio, бенжио | 0.1
Ын | ng, andrew ng, эндрю ын, эндрю нг, нг | 0.07
Хассабис | hassabis, демис хассабис, demis hassabis | 0.04
Суцкевер | sutskever, илья суцкевер, ilya sutskever, сутскевер | 0.045
Карпатый | karpathy, андрей карпати, andrej karpathy, карпати | 0.035
Шмидхубер | schmidhuber, юрген шмидхубер, jurgen schmidhuber | 0.03
Тьюринг | turing, алан тьюринг, alan turing | 0.04
Маккарти | mccarthy, джон маккарти, john mccarthy | 0.025
Мински | minsky, марвин мински, marvin minsky | 0.03
Розенблатт | rosenblatt, фрэнк розенблатт, frank rosenblatt | 0.012
Вапник | vapnik, владимир вапник, vladimir vapnik | 0.012
Гудфеллоу | goodfellow, ян гудфеллоу, ian goodfellow | 0.02
Крижевский | krizhevsky, алекс крижевски, alex krizhevsky, крижевски | 0.015
Ли Фэйфэй | fei-fei li, feifei li, fei fei li, фей-фей ли | 0.015
Рассел | russell, стюарт рассел, stuart russell | 0.008
Норвиг | norvig, питер норвиг, peter norvig | 0.008
Сильвер | silver, дэвид сильвер, david silver | 0.006
Саттон | sutton, ричард саттон, richard sutton | 0.006
Хохрайтер | hochreiter, зепп хохрайтер, sepp hochreiter | 0.008
Вашвани | vaswani, ашиш васвани, ashish vaswani, васвани | 0.008
Каплан | kaplan, джаред каплан, jared kaplan | 0.0015
Амодеи | amodei, дарио амодеи, dario amodei | 0.012
Альтман | altman, сэм альтман, sam altman | 0.02
Мурати | murati, мира мурати | 0.002
Брокман | brockman, грег брокман | 0.002
Миколов | mikolov, томаш миколов, tomas mikolov | 0.004
Кингма | kingma, дидерик кингма | 0.004
Бахданау | bahdanau, дмитрий бахданау | 0.003
Чо | cho, кёнхён чо, kyunghyun cho | 0.003
Фукусима | fukushima, кунихико фукусима | 0.002
Линнаинмаа | linnainmaa, сеппо линнаинмаа, seppo linnainmaa, линнайнмаа | 0.0015
Румельхарт | rumelhart, дэвид румельхарт, david rumelhart | 0.008
Уильямс | williams, рональд уильямс, ronald williams | 0.002
Хопфилд | hopfield, джон хопфилд, john hopfield | 0.015
Хебб | hebb, дональд хебб, donald hebb | 0.006
Маккалок | mcculloch, уоррен маккалок, warren mcculloch | 0.006
Питтс | pitts, уолтер питтс, walter pitts | 0.006
Заде | zadeh, лотфи заде, lotfi zadeh | 0.004
Перл | pearl, джуда перл, judea pearl | 0.008
Вайценбаум | weizenbaum, джозеф вайценбаум, joseph weizenbaum | 0.006
Шеннон | shannon, клод шеннон, claude shannon | 0.012
Ньюэлл | newell, аллен ньюэлл, allen newell | 0.003
Саймон | simon, герберт саймон, herbert simon | 0.004
Бостром | bostrom, ник бостром, nick bostrom | 0.012
Юдковский | yudkowsky, элиезер юдковский, eliezer yudkowsky | 0.012
Курцвейл | kurzweil, рэй курцвейл, ray kurzweil | 0.015
Брукс | brooks, родни брукс, rodney brooks | 0.005
Бишоп | bishop, кристофер бишоп, christopher bishop | 0.004
Мерфи | murphy, кевин мерфи, kevin murphy | 0.002
Хасти | hastie, тревор хасти, trevor hastie | 0.003
Тибширани | tibshirani, роберт тибширани, robert tibshirani | 0.003
Брейман | breiman, лео брейман, leo breiman | 0.004
Фридман | friedman, джером фридман, jerome friedman | 0.003
Кортес | cortes, корина кортес, corinna cortes | 0.002
Шапир | schapire, роберт шапир, robert schapire | 0.002
Фройнд | freund, йоав фройнд, yoav freund | 0.001
Валиант | valiant, лесли валиант, leslie valiant | 0.003
Радфорд | radford, алек рэдфорд, alec radford | 0.004
Шульман | schulman, джон шульман, john schulman | 0.003
Левин Сергей | sergey levine, сергей левин | 0.002
Аббель | abbeel, питер аббель, pieter abbeel | 0.003
Финн | finn, челси финн, chelsea finn | 0.002
Гебру | gebru, тимнит гебру, timnit gebru | 0.004
Бендер | bender, эмили бендер, emily bender | 0.0015
Бьюоламвини | buolamwini, джой буоламвини, joy buolamwini | 0.002
Дин | dean, джефф дин, jeff dean | 0.006
Колмогоров | kolmogorov, андрей колмогоров, andrey kolmogorov | 0.004
"""
ROWS3 = [
    ("chatgpt", "это продукт, а не исследователь", "a product, not a researcher"),
    ("gpt", "это модель, а не исследователь", "a model, not a researcher"),
    ("openai", "это компания, а не исследователь", "a company, not a researcher"),
    ("deepmind", "это компания, а не исследователь", "a company, not a researcher"),
    ("skynet", "это вымышленная система, а не исследователь", "a fictional system, not a researcher"),
    ("исследователь", "нужна конкретная фамилия", "researcher", "a specific surname is needed"),
    ("учёный", "нужна конкретная фамилия", "scientist", "a specific surname is needed"),
]

# ---------------- i17r4 pandas method or function ----------------
# Golden: pandas.pydata.org/docs/reference/api/pandas.read_clipboard.html (read 2026-12-31): "Read text from
# clipboard and pass to read_csv()."
R4 = """
read_csv | readcsv, read csv, pd.read_csv | 0.22
groupby | group by, group_by, groupby(), pd.groupby, группировка | 0.12
merge | pd.merge, мердж, merge() | 0.08
head | head(), хед | 0.06
DataFrame | dataframe, pd.dataframe, датафрейм, data frame | 0.06
concat | pd.concat, concatenate, concat() | 0.05
apply | apply(), эпплай | 0.05
fillna | fill_na, fill na, fillna() | 0.04
dropna | drop_na, drop na, dropna() | 0.04
describe | describe(), дескрайб | 0.035
info | info() | 0.03
loc | .loc, loc[] | 0.03
iloc | .iloc, iloc[] | 0.03
sort_values | sort values, sort_values() | 0.03
value_counts | value counts, value_counts() | 0.03
pivot_table | pivot table, pivot_table() | 0.025
tail | tail() | 0.02
isnull | isna, is_null, is null, isnull() | 0.025
drop | drop() | 0.025
rename | rename() | 0.015
astype | as type, astype() | 0.02
unique | unique() | 0.015
nunique | nunique() | 0.012
to_csv | to csv, to_csv() | 0.03
read_excel | read excel, read_excel() | 0.02
read_json | read json | 0.01
read_sql | read sql, read_sql_query | 0.01
to_excel | to excel | 0.008
to_json | to json | 0.005
to_sql | to sql | 0.005
to_dict | to dict | 0.006
to_numpy | to numpy | 0.004
Series | series, pd.series | 0.03
map | map() | 0.012
applymap | | 0.004
agg | aggregate, agg() | 0.015
transform | | 0.006
join | join() | 0.02
melt | melt() | 0.012
pivot | pivot() | 0.01
stack | | 0.004
unstack | | 0.004
reset_index | reset index | 0.02
set_index | set index | 0.012
sample | | 0.01
shape | .shape | 0.012
columns | .columns | 0.01
dtypes | .dtypes | 0.01
cumsum | | 0.008
cumprod | | 0.002
rolling | | 0.01
expanding | | 0.002
ewm | | 0.002
shift | | 0.006
diff | | 0.004
pct_change | pct change | 0.004
rank | | 0.004
corr | | 0.01
cov | | 0.004
mean | | 0.015
median | | 0.008
std | | 0.006
sum | | 0.012
count | | 0.008
min | | 0.004
max | | 0.004
nlargest | | 0.004
nsmallest | | 0.003
query | | 0.006
eval | | 0.002
where | | 0.004
mask | | 0.002
isin | | 0.008
between | | 0.003
clip | | 0.002
round | | 0.003
duplicated | | 0.006
drop_duplicates | drop duplicates | 0.025
replace | | 0.012
interpolate | | 0.004
ffill | | 0.004
bfill | | 0.003
get_dummies | get dummies | 0.012
cut | | 0.004
qcut | | 0.003
factorize | | 0.001
crosstab | | 0.004
to_datetime | to datetime | 0.015
date_range | date range | 0.006
resample | | 0.008
to_period | | 0.001
tz_localize | | 0.0008
read_parquet | read parquet | 0.006
to_parquet | to parquet | 0.004
read_html | read html | 0.004
read_xml | | 0.0008
read_pickle | | 0.0015
to_pickle | | 0.001
read_sql_table | | 0.0008
read_feather | | 0.0008
read_hdf | | 0.0008
read_orc | | 0.0006
read_stata | | 0.0006
read_sas | | 0.0006
read_spss | | 0.0004
read_fwf | | 0.001
read_table | | 0.003
read_clipboard | read clipboard, read_clipboard() | 0.0015
to_clipboard | to clipboard | 0.0008
to_latex | | 0.0012
to_markdown | | 0.002
to_html | | 0.003
to_string | | 0.0012
memory_usage | | 0.002
sample_weight | | 0.0004
squeeze | | 0.0008
explode | | 0.002
assign | | 0.004
pipe | | 0.003
insert | | 0.002
pop | | 0.001
items | | 0.0008
iterrows | | 0.012
itertuples | | 0.003
swaplevel | | 0.0004
combine_first | | 0.0008
update | | 0.002
align | | 0.0006
reindex | | 0.003
sort_index | | 0.004
nlevels | | 0.0004
"""
ROWS4 = [
    ("numpy.array", "это функция NumPy, а не pandas", "np.array", "a NumPy function, not pandas"),
    ("plt.show", "это функция matplotlib, а не pandas", "matplotlib show", "a matplotlib function, not pandas"),
    ("train_test_split", "это функция scikit-learn, а не pandas", "a scikit-learn function, not pandas"),
    ("fit", "это метод моделей, а не pandas", "a model method, not pandas"),
    ("print", "это функция Python, а не pandas", "a Python function, not pandas"),
    ("метод", "нужно назвать конкретный метод", "method", "name a specific method"),
    ("функция", "нужно назвать конкретную функцию", "function", "name a specific function"),
]

# ---------------- i17r5 data type ----------------
# Golden: en.wikipedia.org/wiki/Nibble (read 2026-12-31): "a nibble, also spelled nybble to match byte, is a unit of
# information consisting of four bits"; "originates from its representing half a byte, with byte a homophone of the
# English word bite"; Joel B. Snyder used it in a 1965 letter to Datamation; David B. Benson may have coined it as a
# joke in 1958.
R5 = """
Integer | int, целое число, целое, integer, интеджер, целочисленный, целочисленный тип | 0.22
String | str, строка, строковый, текст, string | 0.18
Boolean | bool, булево, булев, логический, логический тип, булевый, boolean | 0.12
Float | float, число с плавающей точкой, вещественное число, вещественный, дробное, флоат | 0.1
Array | массив, array, список массив | 0.07
List | список, list | 0.06
Char | character, символ, char, символьный | 0.05
Double | double, двойной, дабл | 0.035
Dictionary | dict, словарь, map, hashmap, хэш-таблица, ассоциативный массив | 0.04
Tuple | кортеж, tuple | 0.03
Set | множество, set | 0.03
Object | объект, object | 0.025
Null | null, none, нулл, nil, ничего | 0.012
Byte | байт, byte | 0.015
Long | long, лонг, длинное целое | 0.012
Short | short, шорт, короткое целое | 0.01
Decimal | decimal, десятичное число, десятичный | 0.008
Enum | enum, перечисление, энам | 0.01
Struct | struct, структура, structure | 0.012
Pointer | указатель, pointer, ptr | 0.012
Date | дата, date | 0.006
DateTime | datetime, date time, дата и время | 0.004
Timestamp | таймстемп, timestamp | 0.004
Void | void, войд | 0.008
Complex | complex number, комплексное число, complex | 0.01
Rational | rational number, рациональное число | 0.002
Fraction | дробь, fraction | 0.003
Symbol | символ ruby, symbol | 0.003
Function | функция, function | 0.004
Class | класс, class | 0.006
Interface | интерфейс, interface | 0.004
Union | union, объединение | 0.003
Variant | variant, вариант | 0.002
Any | any | 0.002
Tensor | тензор, tensor | 0.004
Matrix | матрица, matrix | 0.006
Vector | вектор, vector | 0.006
Queue | очередь, queue | 0.005
Stack | стек, stack | 0.006
Linked list | связный список, linked list | 0.006
Tree | дерево, tree | 0.004
Graph | граф, graph | 0.003
Hash | хэш, hash | 0.002
Bit | бит, bit | 0.012
Nibble | нибл, nibble, nybble, полубайт | 0.0015
Word | слово, word, машинное слово | 0.004
Octet | октет, octet | 0.001
BigInt | bigint, big integer, большое целое, big int | 0.006
Unsigned integer | uint, unsigned, беззнаковое целое, беззнаковый | 0.006
Signed integer | signed, знаковое целое | 0.002
Number | number, число | 0.012
Undefined | undefined, андефайнд, неопределённое | 0.004
NaN | nan, не число | 0.002
Infinity | infinity, бесконечность | 0.001
Float32 | float32, f32 | 0.003
Float64 | float64, f64 | 0.003
Int32 | int32, i32 | 0.004
Int64 | int64, i64 | 0.004
Int8 | int8, i8 | 0.002
Int16 | int16, i16 | 0.002
UInt8 | uint8, u8 | 0.002
UInt64 | uint64, u64 | 0.0012
Half | half precision, float16, half float | 0.0012
Rune | рун, rune | 0.0008
Slice | слайс, slice | 0.003
Channel | канал, channel | 0.0012
Option | option, optional, опционал | 0.003
Result | result | 0.001
Maybe | maybe | 0.001
Either | either | 0.0008
Unit | unit, юнит | 0.0008
Never | never | 0.0006
Bytes | bytes, байты | 0.003
Bytearray | byte array, массив байтов, bytearray | 0.0012
Range | range, диапазон | 0.002
Frozenset | frozen set, frozenset | 0.0008
Counter | counter | 0.0004
Deque | deque, дек | 0.002
Lambda | lambda, лямбда, лямбда-функция | 0.001
Monad | монада, monad | 0.0006
Bignum | bignum | 0.0006
Money | money, деньги | 0.0004
UUID | uuid, guid | 0.003
JSON | json | 0.003
Blob | blob, блоб | 0.003
Text | text | 0.003
Varchar | varchar, vachar | 0.003
Binary | binary, бинарный | 0.002
Memoryview | memory view | 0.0004
"""
ROWS5 = [
    ("python", "это язык программирования, а не тип данных", "a programming language, not a data type"),
    ("javascript", "это язык программирования, а не тип данных", "a programming language, not a data type"),
    ("sql", "это язык запросов, а не тип данных", "a query language, not a data type"),
    ("excel", "это программа, а не тип данных", "a program, not a data type"),
    ("тип данных", "нужно назвать конкретный тип", "data type", "name a specific type"),
    ("данные", "нужно назвать конкретный тип", "data", "name a specific type"),
]

# ---------------- i17r6 flop tech product ----------------
# Golden: en.wikipedia.org/wiki/Virtual_Boy (read 2026-12-31): "released in Japan on July 21, 1995, and in North
# America on August 14, 1995"; "discontinued on December 22, 1995, in Japan and August 1996 in North America";
# "just 770,000 units sold".
R6 = """
Google Glass | гугл гласс, google glasses, glass, гугл очки | 0.17
Segway | сегвей | 0.08
Windows Vista | vista, виста, висте | 0.07
Zune | зун, microsoft zune | 0.05
Apple Newton | newton, ньютон, messagepad | 0.04
Windows Phone | виндовс фон, windows mobile 10, windows 10 mobile | 0.04
Google+ | google plus, гугл плюс, гугл+ | 0.05
Juicero | джусеро | 0.03
Fire Phone | amazon fire phone, фаер фон | 0.03
Nokia N-Gage | ngage, n-gage, н-гейдж | 0.02
Virtual Boy | вертуал бой, nintendo virtual boy | 0.002
Apple Lisa | lisa, лиза | 0.015
Apple Pippin | pippin, пиппин | 0.005
Sega Saturn | сега сатурн, saturn | 0.012
Sega Dreamcast | dreamcast, дримкаст | 0.012
Atari Jaguar | jaguar, ягуар | 0.008
3DO | 3do interactive multiplayer, 3do console | 0.008
Wii U | wiiu, вии ю | 0.02
Ouya | ouya console, ууя | 0.012
Stadia | google stadia, стадия | 0.03
Quibi | куиби | 0.02
Clippy | clippy, скрепыш, скрепка, office assistant | 0.008
Microsoft Bob | bob, боб | 0.008
Microsoft Kin | kin | 0.01
Surface RT | surface rt | 0.012
Windows ME | windows millennium, windows me, виндовс ме | 0.03
Windows 8 | виндовс 8, виндовс восемь | 0.04
Internet Explorer | ie, интернет эксплорер | 0.015
Facebook Phone | htc first, facebook home, htc first facebook phone | 0.008
Google Wave | гугл вейв | 0.012
Google Buzz | гугл базз | 0.006
Google Allo | allo, алло | 0.006
Google Daydream | daydream | 0.003
Google Nexus Q | nexus q | 0.003
Orkut | оркут | 0.004
Friendster | | 0.002
MySpace | myspace, майспейс | 0.02
Vine | вайн | 0.01
Digg | дигг | 0.006
Yik Yak | yikyak | 0.003
BlackBerry Storm | storm, блэкберри шторм | 0.004
BlackBerry PlayBook | playbook, плейбук | 0.008
HP TouchPad | touchpad, тачпад | 0.01
Amazon Dash Button | dash button, dash | 0.002
Samsung Galaxy Note 7 | note 7, galaxy note 7, нот 7 | 0.04
Samsung Galaxy Fold | galaxy fold | 0.008
Tesla Cybertruck | cybertruck, кибертрак | 0.01
Humane AI Pin | ai pin, humane pin, humane | 0.03
Rabbit R1 | r1, rabbit r1, rabbit | 0.025
Apple Vision Pro | vision pro, вижн про | 0.012
Apple Butterfly Keyboard | butterfly keyboard | 0.004
Apple Power Mac G4 Cube | g4 cube, power mac g4 cube | 0.003
Apple iPod Hi-Fi | ipod hi-fi, ipod hifi | 0.001
Apple Ping | ping | 0.002
Microsoft Band | band | 0.0015
Windows Mixed Reality | mixed reality | 0.0015
Magic Leap | magic leap one | 0.012
Theranos Edison | edison, theranos | 0.01
Betamax | бетамакс, sony betamax | 0.012
HD DVD | hd-dvd | 0.012
Minidisc | minidisc, мини-диск | 0.004
Laserdisc | laserdisc, лазердиск | 0.003
DIVX | divx disc | 0.0008
Pets.com | pets com, petscom | 0.006
Webvan | вебван | 0.004
eToys | etoys | 0.002
Kozmo.com | kozmo | 0.0008
WebTV | web tv | 0.003
Jawbone UP | jawbone | 0.002
"""
ROWS6 = [
    ("iphone", "это самый успешный продукт, а не провал", "a hugely successful product, not a flop"),
    ("windows 11", "это не принято считать провалом", "not widely considered a flop"),
    ("tesla model 3", "это не принято считать провалом", "not widely considered a flop"),
    ("airpods", "это успешный продукт, а не провал", "a successful product, not a flop"),
    ("провал", "нужно назвать конкретный продукт", "flop", "name a specific product"),
    ("продукт", "нужно назвать конкретный продукт", "product", "name a specific product"),
]

# ---------------- i17r7 tech product/company named after an animal ----------------
# Golden: en.wikipedia.org/wiki/Gopher_(protocol) (read 2026-12-31): "The University of Minnesota mascot is the
# gopher," (origin of the protocol name).
R7 = """
Firefox | файрфокс, огненная лиса, мозилла файрфокс, mozilla firefox | 0.22
Python | питон, пайтон | 0.14
Linux | линукс, tux, тукс | 0.04
Tomcat | томкэт, апач томкэт, apache tomcat, томкат | 0.07
Jaguar | ягуар, mac os x jaguar, os x jaguar | 0.03
Puma | пума, mac os x puma | 0.015
Cheetah | гепард, mac os x cheetah | 0.006
Panther | пантера, mac os x panther | 0.01
Tiger | тигр, mac os x tiger | 0.012
Leopard | леопард, mac os x leopard | 0.012
Snow Leopard | снежный барс, mac os x snow leopard | 0.025
Lion | лев, mac os x lion | 0.015
Mountain Lion | горный лев, os x mountain lion | 0.015
Twitter | твиттер, x, твитер | 0.08
Gopher | гофер, gopher protocol, golang gopher, го | 0.0012
Go | golang, гоу, го язык | 0.0012
Puffin | паффин, puffin browser | 0.003
Duolingo | дуолинго, duo | 0.03
Mailchimp | мейлчимп, mail chimp, мейлчимп | 0.012
Octocat | github, гитхаб, github octocat | 0.03
Pidgin | пиджин | 0.01
Thunderbird | thunderbird, тандербёрд, громовая птица | 0.02
Seamonkey | sea monkey, симанки | 0.003
Kiwi | киви | 0.008
Dolphin | долфин | 0.01
Gecko | геко | 0.004
Pandas | пандас, pandas | 0.04
Panda | панда, google panda | 0.012
Penguin | пингвин, google penguin | 0.01
Hummingbird | колибри, google hummingbird | 0.006
Mongoose | монгус | 0.002
MongoDB | монго, mongodb | 0.0004
Hadoop | хадуп | 0.015
Hive | | 0.003
Pig | | 0.003
Zookeeper | зукипер | 0.01
Impala | импала | 0.006
Kudu | куду | 0.0008
Flink | | 0.002
Squid | сквид | 0.004
Anaconda | анаконда | 0.015
Mamba | мамба, mamba architecture | 0.003
Falcon | фалкон, spacex falcon, falcon 9 | 0.02
Phoenix | феникс | 0.003
Swift | свифт | 0.03
Evernote | эверноут | 0.012
Hootsuite | хутсьют | 0.003
Octopus | осьминог, octopus deploy | 0.003
Cockroach | cockroachdb, кокроч, cockroach db | 0.003
Honeybadger | honey badger, honeybadger.io | 0.0008
Zebra | зебра, zebra technologies | 0.003
Rhino | rhinoceros, носорог | 0.002
Barracuda | баракуда, barracuda networks | 0.003
"""
ROWS7 = [
    ("apple", "это фрукт, а не животное", "a fruit, not an animal"),
    ("windows", "это не название животного", "not the name of an animal"),
    ("google", "это не название животного", "not the name of an animal"),
    ("amazon", "это река и регион, а не животное", "a river and a region, not an animal"),
    ("животное", "нужно назвать конкретный продукт или компанию", "animal", "name a specific product or company"),
    ("продукт", "нужно назвать конкретный продукт или компанию", "product", "name a specific product or company"),
]

rare = [
    P("i17r1", "Назовите домен верхнего уровня", "Окончание адреса, как .com или .ru",
      "Name an internet top-level domain", "The ending, like .com or .ru",
      ["домен", "домен верхнего уровня", "зона"], ["domain", "top-level domain", "tld", "the", "a"], fill(R1), ROWS1,
      "Засчитывать домены верхнего уровня: страновые (.ru, .de), общие (.com, .org), спонсируемые (.edu, .museum), новые (.app, .dev) и неиспользуемые или служебные (.bv, .arpa). Точка в начале необязательна: ru и .ru один ответ. Протоколы, расширения файлов, целые адреса сайтов и общие слова не засчитывать.",
      "Count top-level domains: country ones (.ru, .de), generic (.com, .org), sponsored (.edu, .museum), new ones (.app, .dev) and unused or technical ones (.bv, .arpa). The leading dot is optional: ru and .ru are one answer. Protocols, file extensions, full website addresses and general words do not count.",
      (".bv", "этот домен зарезервирован для необитаемого норвежского острова Буве, но не используется: власти Норвегии решили, что хватает домена .no",
       "this domain is reserved for the uninhabited Norwegian territory of Bouvet Island but is not in use, because the authorities decided that .no is sufficient")),
    P("i17r2", "Назовите учёного или инженера в области компьютеров из СССР или России", "Родился или работал там; хватит фамилии, как Лебедев",
      "Name a computer scientist or engineer from the USSR or Russia", "Born or worked there; surname is enough, like Lebedev",
      ["учёный", "ученый", "инженер", "фамилия"], ["scientist", "engineer", "computer scientist", "surname", "the", "a"], fill(R2), ROWS2,
      "Засчитывать учёных и инженеров в области компьютеров, программирования и ИИ, которые родились или работали в СССР или России, в том числе эмигрировавших (Брин, Сутскевер, Левин). Достаточно фамилии. Однофамильцев не различать, если названа только фамилия. Иностранцев, которые не работали в СССР или России, и общие слова не засчитывать.",
      "Count scientists and engineers in computing, programming and AI who were born or worked in the USSR or Russia, including emigrants (Brin, Sutskever, Levin). A surname is enough. Namesakes are not distinguished when only a surname is given. Foreigners who did not work in the USSR or Russia and general words do not count.",
      ("Брусенцов", "под руководством Николая Брусенцова и Сергея Соболева в МГУ в 1958 году построили «Сетунь», первый современный троичный компьютер, работавший в уравновешенной троичной системе",
       "under Nikolay Brusentsov and Sergei Sobolev, Moscow State University built Setun in 1958, the first modern ternary computer, using the balanced ternary numeral system")),
    P("i17r3", "Назовите исследователя, известного работами по ИИ или машинному обучению", "Хватит фамилии, как Хинтон",
      "Name a researcher famous for work in AI or machine learning", "Surname is enough, like Hinton",
      ["исследователь", "учёный", "ученый", "фамилия"], ["researcher", "scientist", "surname", "the", "a"], fill(R3), ROWS3,
      "Засчитывать исследователей и учёных, известных работами по ИИ и машинному обучению, в том числе основателей области (Тьюринг, Маккарти) и руководителей лабораторий (Альтман, Амодеи). Достаточно фамилии. Продукты, модели, компании и общие слова не засчитывать.",
      "Count researchers and scientists famous for work in AI and machine learning, including founders of the field (Turing, McCarthy) and lab heads (Altman, Amodei). A surname is enough. Products, models, companies and general words do not count.",
      ("Линнаинмаа", "в магистерской диссертации 1970 года финский учёный Сеппо Линнаинмаа первым описал обратный режим автоматического дифференцирования, на котором держится метод обратного распространения ошибки",
       "in his 1970 master's thesis the Finnish researcher Seppo Linnainmaa first described the reverse mode of automatic differentiation, which underlies backpropagation")),
    P("i17r4", "Назовите метод или функцию pandas", "Как read_csv или groupby",
      "Name a pandas method or function", "Like read_csv or groupby",
      ["метод", "функция", "pandas"], ["method", "function", "pandas", "the", "a"], fill(R4), ROWS4,
      "Засчитывать методы и функции библиотеки pandas, в том числе чтения и записи (read_csv, to_csv), объекты DataFrame и Series. Написание с префиксом pd. и со скобками считается тем же ответом (pd.merge и merge). Функции NumPy, scikit-learn и matplotlib, встроенные функции Python и общие слова не засчитывать.",
      "Count methods and functions of the pandas library, including readers and writers (read_csv, to_csv) and the DataFrame and Series objects. Spelling with the pd. prefix and with parentheses is the same answer (pd.merge and merge). Functions of NumPy, scikit-learn and matplotlib, built-in Python functions and general words do not count.",
      ("read_clipboard", "эта функция читает текст из буфера обмена и передаёт его в read_csv, поэтому таблицу из Excel можно скопировать и сразу получить DataFrame",
       "this function reads text from the clipboard and passes it to read_csv, so you can copy a table from a spreadsheet and get a DataFrame at once")),
    P("i17r5", "Назовите тип данных", "Из любого языка программирования, как integer или string",
      "Name a data type", "From any programming language, like integer or string",
      ["тип", "тип данных"], ["type", "data type", "the", "a"], fill(R5), ROWS5,
      "Засчитывать типы данных из любых языков программирования, баз данных и компьютерной науки (integer, string, boolean, array, nibble, varchar, UUID). Разные названия одного типа (int и integer, bool и boolean) считаются одним ответом, а float и double считаются разными. Языки, программы и общие слова не засчитывать.",
      "Count data types from any programming language, database or computer science (integer, string, boolean, array, nibble, varchar, UUID). Different names of one type (int and integer, bool and boolean) are one answer, while float and double are separate. Languages, programs and general words do not count.",
      ("Nibble", "это единица из четырёх бит, то есть половина байта; название игра слов от слова byte, звучащего как английское bite, «укус»",
       "a unit of four bits, half a byte; the name is a pun on byte, which sounds like the English word bite")),
    P("i17r6", "Назовите IT-продукт, который принято считать провалом", "Настоящий провалившийся продукт, как Segway",
      "Name a tech product widely considered a flop", "A real product that failed, like Segway",
      ["продукт", "провал", "провалившийся продукт"], ["product", "flop", "failed product", "the", "a"], fill(R6), ROWS6,
      "Засчитывать реальные IT-продукты, которые принято считать провальными: устройства, программы, сервисы, консоли и соцсети (Google Glass, Windows Vista, Zune, Google+). Достаточно названия продукта. Успешные продукты, компании целиком и общие слова не засчитывать.",
      "Count real tech products that are widely considered failures: devices, software, services, consoles and social networks (Google Glass, Windows Vista, Zune, Google+). The product name is enough. Successful products, whole companies and general words do not count.",
      ("Virtual Boy", "эта консоль Nintendo вышла в июле 1995 года в Японии и в августе в Северной Америке, а уже в декабре 1995-го её сняли с производства в Японии; продали всего около 770 тысяч штук",
       "this Nintendo console launched in July 1995 in Japan and in August in North America, was discontinued in Japan in December 1995, and sold only about 770,000 units")),
    P("i17r7", "Назовите IT-продукт, инструмент или компанию, названные в честь животного", "Как Firefox или Tomcat",
      "Name a tech product, tool or company named after an animal", "Like Firefox or Tomcat",
      ["продукт", "инструмент", "компания", "животное"], ["product", "tool", "company", "animal", "the", "a"], fill(R7), ROWS7,
      "Засчитывать IT-продукты, инструменты, языки, версии систем и компании, названные в честь животного или с животным на эмблеме (Firefox, Python, Tomcat, Mailchimp, Docker). Достаточно названия. Названия без животного и общие слова не засчитывать.",
      "Count tech products, tools, languages, system versions and companies named after an animal or with an animal as their logo (Firefox, Python, Tomcat, Mailchimp, Docker). The name is enough. Names without an animal and general words do not count.",
      ("Gopher", "название протокола Gopher связано с талисманом Миннесотского университета, где его создали; этим грызуном называют суслика-гофера",
       "the Gopher protocol takes its name from the mascot of the University of Minnesota, where it was created: the gopher")),
]

write_day(17, rare, OUT, EN_OUT, "gen_it_day17.py")
