"""Generate content/it/days/day29.json and content/it/en/day29_en.txt (IT Edition day 29 = 2027-01-29).

Usage (from the project folder):
    python scripts/it/gen_it_day29.py content/it/days/day29.json content/it/en/day29_en.txt
    python scripts/add_en.py content/it/days/day29.json content/it/en/day29_en.txt
    python scripts/it/verify_it_day.py content/it/days/day29.json

Prompts: content/it/candidates_days7-30.json, ids i29r1..i29r7 (r8x spare not needed).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Shares are eyeball estimates (unverified). Golden facts checked on Wikipedia 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_help_d26_30 import Q, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---- i29r1 keyboard layout. Golden: en.wikipedia.org/wiki/Maltron (read 2026-12-31): Maltron, ergonomic keyboards,
# "founded by South African-born inventor Lillian Malt and manufacturer Stephen Hobday".
R1 = """
QWERTY | кверти, qwerty us, us qwerty | 0.32 | QWERTY | qwerty us, us qwerty
ЙЦУКЕН | йцукен, русская раскладка, русская qwerty, ycuken, jcuken | 0.2 | JCUKEN | ycuken, russian layout, russian keyboard layout
Dvorak | дворак, раскладка дворака, simplified keyboard | 0.08 | Dvorak | dvorak simplified keyboard, simplified keyboard
Colemak | колемак, коулмак | 0.06 | Colemak
AZERTY | азерти, французская раскладка | 0.06 | AZERTY | french layout
QWERTZ | кверц, немецкая раскладка | 0.045 | QWERTZ | german layout
Workman | воркман | 0.012 | Workman
Colemak-DH | colemak dh, колемак dh | 0.01 | Colemak-DH | colemak dh
Neo | neo layout, нео | 0.008 | Neo | neo layout
BEPO | бепо | 0.006 | BEPO
Programmer Dvorak | программерский дворак | 0.005 | Programmer Dvorak
Norman | норман | 0.004 | Norman
Asset | ассет | 0.003 | Asset
ЙЦУКЕН Украина | украинская раскладка, украинская йцукен, ukrainian layout | 0.01 | Ukrainian layout | ukrainian keyboard layout, ukrainian jcuken
Фонетическая раскладка | русская фонетическая, яверти, phonetic layout, yawerty, russian phonetic | 0.008 | Phonetic layout | yawerty, russian phonetic, russian phonetic layout
Турецкая Q | turkish q, turkish layout | 0.004 | Turkish Q | turkish layout
Турецкая F | turkish f, f klavye | 0.002 | Turkish F | f klavye
Hangul | корейская раскладка, 2-beolsik, dubeolsik | 0.003 | Korean layout | hangul layout, dubeolsik
JIS | японская раскладка, jis keyboard, jis layout | 0.003 | JIS | jis keyboard, jis layout, japanese layout
Kana | канa, японская кана | 0.002 | Kana layout | kana
Pinyin | пиньинь, китайская раскладка, chinese layout | 0.003 | Pinyin layout | chinese layout
Wubi | уби, wubi xing | 0.002 | Wubi
Arabic | арабская раскладка, arabic layout | 0.003 | Arabic layout | arabic keyboard
Hebrew | ивритская раскладка, hebrew layout | 0.003 | Hebrew layout | hebrew keyboard
Greek | греческая раскладка, greek layout | 0.003 | Greek layout | greek keyboard
Devanagari InScript | inscript, деванагари | 0.0015 | InScript | devanagari inscript
Dvorak left-handed | дворак для левши | 0.0015 | Dvorak left-handed | left handed dvorak
Dvorak right-handed | дворак для правши | 0.0012 | Dvorak right-handed | right handed dvorak
Capewell-Dvorak | capewell, кейпвелл | 0.001 | Capewell-Dvorak | capewell dvorak, capewell
Minimak | минимак | 0.001 | Minimak
Halmak | халмак | 0.001 | Halmak
MTGAP | mtgap 2.0, мтгап | 0.0012 | MTGAP | mtgap 2.0
Engram | энграм | 0.0012 | Engram
Carpalx | карпалкс, qgmlwb | 0.001 | Carpalx | qgmlwb
Maltron | мальтрон, maltron layout | 0.0012 | Maltron | maltron layout
Arensito | аренсито | 0.0008 | Arensito
Hands Down | hands down layout, хендс даун | 0.0008 | Hands Down | hands down layout
Sturdy | стёрди, стерди | 0.0006 | Sturdy
Canary | кэнэри | 0.0006 | Canary
Dvorak Svorak | svorak, сворак | 0.0006 | Svorak
Bone | bone layout | 0.0006 | Bone
Stenotype | стенотип, steno, стенография, plover | 0.001 | Stenotype | steno, plover
Chorded keyboard | аккордная клавиатура, аккорд, chording | 0.0008 | Chorded keyboard | chording
Alphabetical layout | алфавитная раскладка, abcdef, abcde | 0.002 | Alphabetical layout | abcde, abc layout
Typewriter layout | раскладка печатной машинки, sholes, шоулз | 0.001 | Sholes layout | sholes, typewriter layout
"""
ROWS1 = [
    ("windows", "Windows это ОС, а не раскладка", "Windows is an OS, not a layout"),
    ("ergodox", "ErgoDox это клавиатура (устройство), а не раскладка", "ErgoDox is a keyboard device, not a layout"),
    ("mechanical", "механическая клавиатура это тип устройства, а не раскладка", "a mechanical keyboard is a device type, not a layout"),
    ("cherry mx", "это тип переключателей, а не раскладка", "a switch type, not a layout"),
    ("t9", "T9 это система ввода на телефоне, а не раскладка клавиатуры", "T9 is a phone input system, not a keyboard layout"),
    ("emoji", "эмодзи-клавиатура это набор символов, а не раскладка", "an emoji keyboard is a symbol set, not a layout"),
]

# ---- i29r2 assembly instruction. Golden: en.wikipedia.org/wiki/Halt_and_Catch_Fire_(computing) (read 2026-12-31): HCF
# mnemonic, "an idiom referring to a computer machine code instruction" (fictitious IBM System/360 instruction, 1964).
R2 = """
MOV | мов, move | 0.3 | MOV | move
ADD | адд, сложение | 0.1 | ADD
JMP | джамп, jump | 0.09 | JMP | jump
PUSH | пуш | 0.07 | PUSH
POP | поп | 0.06 | POP
CALL | колл | 0.05 | CALL
RET | рет, return | 0.05 | RET | return
CMP | компар, compare | 0.04 | CMP | compare
SUB | саб, вычитание | 0.04 | SUB | subtract
NOP | нооп, ноп, no operation | 0.035 | NOP | no operation, noop
INT | интеррапт, прерывание | 0.025 | INT | interrupt
LEA | леа, load effective address | 0.02 | LEA | load effective address
XOR | ксор | 0.02 | XOR
AND | энд | 0.015 | AND
OR | ор | 0.012 | OR
NOT | нот | 0.01 | NOT
MUL | мул, умножение | 0.015 | MUL | multiply
DIV | див, деление | 0.012 | DIV | divide
INC | инк | 0.012 | INC | increment
DEC | дек | 0.012 | DEC | decrement
JE | jump if equal | 0.01 | JE | jump if equal
JNE | jnz, jump if not equal | 0.01 | JNE | jnz, jump if not equal
JZ | jump if zero | 0.006 | JZ | jump if zero
SHL | сдвиг влево, shift left | 0.008 | SHL | shift left
SHR | сдвиг вправо, shift right | 0.008 | SHR | shift right
TEST | тест | 0.008 | TEST
LDA | load accumulator, lda 6502 | 0.012 | LDA | load accumulator
STA | store accumulator | 0.008 | STA | store accumulator
LDR | load register | 0.008 | LDR | load register
STR | store register | 0.006 | STR | store register
HLT | halt, хлт | 0.01 | HLT | halt
XCHG | обмен, exchange | 0.006 | XCHG | exchange
LOOP | луп | 0.006 | LOOP
NEG | negate | 0.004 | NEG | negate
ROL | rotate left | 0.004 | ROL | rotate left
ROR | rotate right | 0.004 | ROR | rotate right
ADC | add with carry | 0.004 | ADC | add with carry
SBB | subtract with borrow | 0.003 | SBB | subtract with borrow
IRET | interrupt return | 0.003 | IRET | interrupt return
CLI | clear interrupt | 0.003 | CLI | clear interrupt
STI | set interrupt | 0.003 | STI | set interrupt
SYSCALL | сисколл | 0.004 | SYSCALL
CPUID | cpu id | 0.003 | CPUID
BNE | branch if not equal | 0.004 | BNE | branch if not equal
BEQ | branch if equal | 0.004 | BEQ | branch if equal
BL | branch with link | 0.003 | BL | branch with link
MOVZX | movzx extend | 0.002 | MOVZX
CDQ | convert doubleword to quadword | 0.0015 | CDQ
RDTSC | read time stamp counter | 0.002 | RDTSC
BRK | break 6502 | 0.0015 | BRK
LDX | load x register | 0.002 | LDX
PUSHAD | pushad | 0.0015 | PUSHAD
XLAT | xlat translate | 0.0012 | XLAT
Halt and Catch Fire | hcf, halt and catch fire | 0.0012 | HCF | halt and catch fire
LOCK | lock prefix | 0.002 | LOCK
REP | rep prefix | 0.002 | REP
AAA | ascii adjust after addition | 0.0012 | AAA
DAA | decimal adjust after addition | 0.001 | DAA
SALC | setalc | 0.0006 | SALC
UD2 | ud 2 | 0.0006 | UD2
"""
ROWS2 = [
    ("printf", "printf это функция C, а не инструкция ассемблера", "printf is a C function, not an assembler instruction"),
    ("if", "if это оператор языка высокого уровня, а не инструкция ассемблера", "if is a high-level language statement, not an assembler instruction"),
    ("for", "for это оператор языка высокого уровня, а не инструкция ассемблера", "for is a high-level language statement, not an assembler instruction"),
    ("while", "while это оператор языка высокого уровня, а не инструкция ассемблера", "while is a high-level language statement, not an assembler instruction"),
    ("section", "section это директива ассемблера, а не инструкция процессора", "section is an assembler directive, not a processor instruction"),
    ("db", "DB это директива данных, а не инструкция процессора", "DB is a data directive, not a processor instruction"),
]

# ---- i29r3 dimensionality reduction. Golden: en.wikipedia.org/wiki/Sammon_mapping (read 2026-12-31): "proposed by
# John W. Sammon in 1969".
R3 = """
PCA | метод главных компонент, principal component analysis, пса, главные компоненты, мгк, ка | 0.34 | PCA | principal component analysis
t-SNE | tsne, т-сне, тсне, t sne | 0.2 | t-SNE | tsne, t sne
UMAP | умап | 0.12 | UMAP
LDA | линейный дискриминантный анализ, linear discriminant analysis, лда, дискриминантный анализ | 0.06 | LDA | linear discriminant analysis, discriminant analysis
SVD | сингулярное разложение, singular value decomposition, truncated svd, свд | 0.04 | SVD | singular value decomposition, truncated svd
Autoencoder | автоэнкодер, автокодировщик, автоенкодер | 0.04 | Autoencoder | auto-encoder
ICA | метод независимых компонент, independent component analysis, анализ независимых компонент, ица | 0.015 | ICA | independent component analysis
MDS | многомерное шкалирование, multidimensional scaling, мдс | 0.015 | MDS | multidimensional scaling
Isomap | изомап | 0.012 | Isomap
LLE | locally linear embedding, лле | 0.01 | LLE | locally linear embedding
NMF | неотрицательная матричная факторизация, non-negative matrix factorization, нмф | 0.01 | NMF | non-negative matrix factorization, nonnegative matrix factorization
Kernel PCA | kpca, ядерный pca, ядерный метод главных компонент | 0.008 | Kernel PCA | kpca
Random projection | случайные проекции, случайная проекция, johnson-lindenstrauss | 0.006 | Random projection | johnson lindenstrauss
Feature selection | отбор признаков, выбор признаков | 0.006 | Feature selection
Factor analysis | факторный анализ | 0.008 | Factor analysis
Variational autoencoder | vae, вариационный автоэнкодер | 0.008 | Variational autoencoder | vae
Spectral embedding | laplacian eigenmaps, лапласовские собственные отображения | 0.004 | Spectral embedding | laplacian eigenmaps
Sparse PCA | разреженный pca | 0.003 | Sparse PCA
Incremental PCA | инкрементальный pca | 0.003 | Incremental PCA
Hashing trick | feature hashing, хэширование признаков | 0.003 | Feature hashing | hashing trick
Word2Vec | word2vec embeddings | 0.002 | Word2Vec
PaCMAP | пакмап | 0.002 | PaCMAP
TriMap | тримап | 0.0015 | TriMap
LargeVis | ларджвис | 0.0015 | LargeVis
Diffusion maps | диффузионные карты | 0.002 | Diffusion maps
Hessian LLE | hlle | 0.0012 | Hessian LLE | hlle
Modified LLE | mlle | 0.001 | Modified LLE | mlle
LTSA | local tangent space alignment | 0.0012 | LTSA | local tangent space alignment
Sammon mapping | sammon projection, проекция саммона, отображение саммона, саммон | 0.0012 | Sammon mapping | sammon projection, sammon
Self-organizing map | som, карта кохонена, сеть кохонена, самоорганизующаяся карта, карты кохонена | 0.006 | Self-organizing map | som, kohonen map, kohonen
CUR decomposition | cur разложение | 0.0008 | CUR decomposition
Curvilinear component analysis | cca | 0.0006 | Curvilinear component analysis
Principal curves | главные кривые | 0.0006 | Principal curves
Maximum variance unfolding | mvu | 0.0006 | Maximum variance unfolding | mvu
Canonical correlation analysis | cca анализ, каноническая корреляция | 0.0012 | Canonical correlation analysis
Partial least squares | pls, метод частных наименьших квадратов | 0.002 | Partial least squares | pls
Locality preserving projections | lpp | 0.0008 | Locality preserving projections | lpp
Neighborhood components analysis | nca | 0.0008 | Neighborhood components analysis | nca
Multiple correspondence analysis | mca, анализ соответствий | 0.001 | Multiple correspondence analysis | mca, correspondence analysis
Probabilistic PCA | ppca | 0.0008 | Probabilistic PCA | ppca
Low variance filter | фильтр низкой дисперсии, variance threshold | 0.002 | Low variance filter | variance threshold
Backward feature elimination | обратное исключение признаков, rfe | 0.0015 | Backward feature elimination | rfe
"""
ROWS3 = [
    ("k means", "k-means это кластеризация, а не снижение размерности", "k-means is clustering, not dimensionality reduction"),
    ("random forest", "случайный лес это классификатор, а не метод снижения размерности", "random forest is a classifier, not a dimensionality reduction method"),
    ("knn", "kNN это классификатор, а не метод снижения размерности", "kNN is a classifier, not a dimensionality reduction method"),
    ("pandas", "pandas это библиотека, а не метод", "pandas is a library, not a method"),
    ("standard scaler", "масштабирование не снижает размерность", "scaling does not reduce dimensionality"),
    ("dbscan", "DBSCAN это кластеризация, а не снижение размерности", "DBSCAN is clustering, not dimensionality reduction"),
]

# ---- i29r4 map/geodata tool or format. Golden: en.wikipedia.org/wiki/Well-known_text_representation_of_geometry (read
# 2026-12-31): WKT is a text markup language for vector geometry objects, defined by the Open Geospatial Consortium
# (ISO/IEC 13249-3:2016).
R4 = """
Google Maps | гугл карты, гугл мапс, google карты | 0.2 | Google Maps | gmaps
QGIS | кьюгис, ку гис, qgis desktop | 0.12 | QGIS
GeoJSON | геоджейсон, geo json | 0.1 | GeoJSON | geo json
OpenStreetMap | osm, опенстритмап, опен стрит мап, open street map | 0.08 | OpenStreetMap | osm, open street map
ArcGIS | арксгис, аркгис, arc gis, esri arcgis | 0.07 | ArcGIS | arc gis
Yandex Maps | яндекс карты, яндекс мапс | 0.05 | Yandex Maps
2GIS | 2гис, дубльгис, два гис | 0.04 | 2GIS
Shapefile | шейпфайл, shp, esri shapefile | 0.04 | Shapefile | shp, esri shapefile
KML | кмл, keyhole markup language | 0.035 | KML | keyhole markup language
Leaflet | литфлет, leaflet js, leafletjs | 0.03 | Leaflet | leaflet js, leafletjs
Mapbox | мапбокс, мэпбокс | 0.03 | Mapbox
PostGIS | постгис | 0.025 | PostGIS
GPX | гпх, gps exchange format | 0.02 | GPX | gps exchange format
GDAL | гдал | 0.02 | GDAL
Google Earth | гугл земля, гугл планета земля | 0.02 | Google Earth
GeoTIFF | геотифф, geotif | 0.012 | GeoTIFF | geotif
OpenLayers | опенлеерс, open layers | 0.012 | OpenLayers | open layers
Apple Maps | эппл карты, карты apple, яблочные карты | 0.012 | Apple Maps
Waze | вейз, вэйз | 0.012 | Waze
Here WeGo | here maps, хере, here, nokia here | 0.008 | HERE WeGo | here maps, here, nokia here
H3 | h3 uber, uber h3, гексагональная сетка uber | 0.006 | H3 | uber h3
Geohash | геохэш, геохеш | 0.008 | Geohash
GeoPandas | геопандас | 0.008 | GeoPandas
Folium | фолиум | 0.008 | Folium
Cesium | цезиум, cesiumjs | 0.006 | Cesium | cesiumjs
TopoJSON | топоджейсон | 0.005 | TopoJSON
GeoPackage | gpkg, геопэкэдж | 0.006 | GeoPackage | gpkg
WMS | web map service | 0.005 | WMS | web map service
WFS | web feature service | 0.004 | WFS | web feature service
GRASS GIS | grass, грасс гис, грасс | 0.005 | GRASS GIS | grass
MapInfo | мапинфо | 0.005 | MapInfo
Carto | cartodb, карто | 0.004 | Carto | cartodb
Kepler.gl | kepler, кеплер | 0.004 | Kepler.gl | kepler, keplergl
D3 | d3 geo, d3.js maps, d3js | 0.004 | D3 | d3 geo, d3.js maps, d3js
Tableau Maps | tableau, табло карты | 0.003 | Tableau Maps | tableau
Turf.js | turf, turfjs | 0.003 | Turf.js | turf, turfjs
Overpass API | overpass, оверпасс | 0.003 | Overpass API | overpass
OSRM | open source routing machine | 0.003 | OSRM | open source routing machine
GraphHopper | графхоппер | 0.003 | GraphHopper
Valhalla | валгалла | 0.002 | Valhalla
MapLibre | мапибре, maplibre gl | 0.004 | MapLibre | maplibre gl
Vector tiles | векторные тайлы, mvt, mapbox vector tiles | 0.003 | Vector tiles | mvt, mapbox vector tiles
MBTiles | мбтайлс | 0.0015 | MBTiles
PMTiles | пмтайлс | 0.001 | PMTiles
Cloud Optimized GeoTIFF | cog, облачный geotiff | 0.001 | Cloud Optimized GeoTIFF | cog
GeoParquet | геопаркет | 0.001 | GeoParquet
FlatGeobuf | флэтджиобаф | 0.0008 | FlatGeobuf
Well-known text | wkt, wkb, well known text, вкт | 0.0012 | Well-known text | wkt, well known text
SpatiaLite | спатиалайт | 0.0012 | SpatiaLite
Proj | proj4, proj.4, pyproj | 0.002 | PROJ | proj4, proj.4, pyproj
Shapely | шейпли | 0.003 | Shapely
Rasterio | растерио | 0.0015 | Rasterio
ENVI | энви | 0.001 | ENVI
GeoServer | геосервер | 0.004 | GeoServer
MapServer | мапсервер | 0.003 | MapServer
Mapillary | мапиллари | 0.001 | Mapillary
"""
ROWS4 = [
    ("excel", "Excel это табличный редактор, а не инструмент для карт и геоданных", "Excel is a spreadsheet, not a maps or geodata tool"),
    ("photoshop", "Photoshop это растровый редактор, а не инструмент для геоданных", "Photoshop is an image editor, not a geodata tool"),
    ("csv", "CSV это общий табличный формат, а не формат геоданных", "CSV is a general tabular format, not a geodata format"),
    ("json", "JSON это общий формат данных, а не формат геоданных", "JSON is a general data format, not a geodata format"),
    ("gps", "GPS это спутниковая система навигации, а не инструмент или формат", "GPS is a satellite navigation system, not a tool or format"),
    ("python", "Python это язык программирования, а не инструмент для карт", "Python is a programming language, not a maps tool"),
]

# ---- i29r5 code smell / antipattern. Golden: en.wikipedia.org/wiki/Lava_flow_(programming) (read 2026-12-31): an
# anti-pattern where "code that is deployed in a sub-optimal state" is expanded and becomes hard to refactor.
R5 = """
Spaghetti code | спагетти-код, спагетти код, спагетти | 0.3 | Spaghetti code | spaghetti
God object | божественный объект, бог-объект, god class, класс бог, божественный класс, объект бог, объект-бог | 0.12 | God object | god class
Copy-paste | копипаста, copy paste, copypaste, copy and paste programming, копипаст | 0.1 | Copy-paste | copy paste, copypaste, copy and paste programming
Magic numbers | магические числа, магическое число, magic number | 0.08 | Magic numbers | magic number
Long method | длинный метод, длинная функция, long function | 0.05 | Long method | long function
Duplicated code | дублирование кода, дубли кода, дублированный код, code duplication | 0.05 | Duplicated code | code duplication
Big ball of mud | большой комок грязи, ком грязи | 0.025 | Big ball of mud
Golden hammer | золотой молоток | 0.025 | Golden hammer
Feature envy | зависть к функциональности, завидующие функции, зависть к данным | 0.02 | Feature envy
Shotgun surgery | хирургия дробовиком, операция дробовиком, shotgun | 0.015 | Shotgun surgery
Dead code | мёртвый код, мертвый код | 0.02 | Dead code
Large class | большой класс, bloater, раздутый класс, blob | 0.015 | Large class | blob
Long parameter list | длинный список параметров, много параметров | 0.015 | Long parameter list
Poltergeist | полтергейст | 0.008 | Poltergeist
Boat anchor | якорь | 0.004 | Boat anchor
Lava flow | поток лавы, застывшая лава, лавовый поток | 0.0012 | Lava flow
Premature optimization | преждевременная оптимизация | 0.012 | Premature optimization
Hard coding | хардкод, hardcode, hard-coding, hardcoding | 0.03 | Hard coding | hardcode, hardcoding
Global variables | глобальные переменные | 0.015 | Global variables | global state
Callback hell | ад колбэков, callback ад, ад обратных вызовов, пирамида судьбы, pyramid of doom | 0.012 | Callback hell | pyramid of doom
Primitive obsession | одержимость примитивами, одержимость элементарными типами | 0.012 | Primitive obsession
Data clumps | группы данных, комки данных | 0.006 | Data clumps
Divergent change | расходящиеся изменения | 0.006 | Divergent change
Lazy class | ленивый класс, lazy | 0.006 | Lazy class
Message chains | цепочки вызовов, цепочка сообщений, train wreck | 0.008 | Message chains | train wreck
Middle man | посредник | 0.008 | Middle man
Refused bequest | отказ от наследства, отказанное наследство | 0.005 | Refused bequest
Speculative generality | вымышленная общность, умозрительная общность | 0.006 | Speculative generality
Temporary field | временное поле | 0.004 | Temporary field
Switch statements | switch, множественные switch, свитч | 0.006 | Switch statements
Comments smell | лишние комментарии, комментарии | 0.006 | Comments smell
Inappropriate intimacy | неуместная близость, неподобающая близость | 0.005 | Inappropriate intimacy
Parallel inheritance hierarchies | параллельные иерархии наследования | 0.002 | Parallel inheritance hierarchies
Alternative classes with different interfaces | альтернативные классы с разными интерфейсами | 0.0015 | Alternative classes with different interfaces
Anemic domain model | анемичная модель | 0.003 | Anemic domain model
Singleton overuse | злоупотребление синглтонами, singleton | 0.01 | Singleton overuse | singleton
Cargo cult programming | карго-культ, программирование карго-культа, карго культ | 0.01 | Cargo cult programming | cargo cult
Cut-and-paste programming | cut and paste programming | 0.002 | Cut-and-paste programming | cut and paste programming
Yo-yo problem | йо-йо | 0.002 | Yo-yo problem | yo yo problem
Sequential coupling | последовательная связность | 0.0015 | Sequential coupling
Magic strings | магические строки, магическая строка | 0.012 | Magic strings | magic string
Input kludge | костыль ввода | 0.001 | Input kludge
Gold plating | золочение, gold-plating | 0.002 | Gold plating | gold-plating
Vendor lock-in | vendor lock in, привязка к вендору | 0.003 | Vendor lock-in | vendor lock in
Error hiding | скрытие ошибок, проглоченное исключение, swallowed exception, пустой catch | 0.008 | Error hiding | swallowed exception, empty catch
Object cesspool | болото объектов | 0.0008 | Object cesspool
BaseBean | базовый бин | 0.0006 | BaseBean
Busy spin | занятое ожидание, busy waiting | 0.001 | Busy spin | busy waiting
Interface bloat | раздутый интерфейс | 0.001 | Interface bloat
Soft coding | софткодинг, soft-coding | 0.001 | Soft coding | soft-coding
Ravioli code | равиоли-код, равиоли | 0.001 | Ravioli code | ravioli
Lasagna code | лазанья-код, лазанья | 0.001 | Lasagna code | lasagna
"""
ROWS5 = [
    ("singleton pattern", "Singleton как паттерн не является запахом сам по себе", "the Singleton pattern by itself is not a smell"),
    ("clean code", "чистый код это противоположность запаха кода", "clean code is the opposite of a code smell"),
    ("refactoring", "рефакторинг это лечение запаха, а не сам запах", "refactoring is the cure for a smell, not a smell"),
    ("bug", "баг это ошибка, а не запах кода или антипаттерн", "a bug is an error, not a code smell or antipattern"),
    ("solid", "SOLID это принципы хорошего дизайна, а не запах", "SOLID is a set of good design principles, not a smell"),
    ("unit test", "юнит-тест это практика, а не запах", "a unit test is a practice, not a smell"),
]

# ---- i29r6 IT company founded by USSR-born people. Golden: en.wikipedia.org/wiki/Evernote (read 2026-12-31):
# "founded in 2007 by Russian entrepreneur Stepan Pachikov"; first public version 24 June 2008.
R6 = """
Google | гугл | 0.28 | Google
Yandex | яндекс | 0.1 | Yandex
Kaspersky | касперский, лаборатория касперского, kaspersky lab | 0.1 | Kaspersky | kaspersky lab
JetBrains | джетбрейнс, jet brains | 0.08 | JetBrains | jet brains
Telegram | телеграм, телега | 0.07 | Telegram
Parallels | параллелс | 0.04 | Parallels
Acronis | акронис | 0.035 | Acronis
WhatsApp | вотсап, ватсап, вацап | 0.035 | WhatsApp
VK | вк, вконтакте, vkontakte | 0.03 | VK | vkontakte
Wargaming | варгейминг, ворганизинг, wargaming net | 0.025 | Wargaming
PayPal | пейпал | 0.02 | PayPal
Revolut | револют | 0.02 | Revolut
OpenAI | опенэйай, опенаи | 0.02 | OpenAI
Grammarly | грамарли, граммарли | 0.015 | Grammarly
Skype | скайп | 0.015 | Skype
Wise | transferwise, трансфервайз, вайз | 0.012 | Wise | transferwise
Veeam | вим | 0.01 | Veeam
ABBYY | эбби, аббю | 0.01 | ABBYY
Nginx | нгинкс, энджинкс | 0.01 | Nginx
1C | 1с | 0.01 | 1C
EPAM | эпам | 0.01 | EPAM
Miro | миро, realtimeboard | 0.01 | Miro | realtimeboard
Mirantis | мирантис | 0.004 | Mirantis
Viber | вайбер | 0.01 | Viber
Odnoklassniki | одноклассники, ок | 0.008 | Odnoklassniki
Mail.ru | мейл ру, майл ру, mailru, мэйл.ру | 0.008 | Mail.ru | mailru
Ozon | озон | 0.006 | Ozon
Avito | авито | 0.004 | Avito
Readdle | ридл | 0.006 | Readdle
Playrix | плейрикс | 0.005 | Playrix
Flo Health | flo, фло | 0.004 | Flo Health | flo
Wrike | райк | 0.004 | Wrike
Rambler | рамблер | 0.004 | Rambler
Dr.Web | доктор веб, drweb | 0.005 | Dr.Web | drweb, doctor web
Kontur | контур | 0.003 | Kontur
Hola | хола | 0.002 | Hola
Playtika | плейтика | 0.002 | Playtika
Qiwi | киви | 0.003 | Qiwi
Cognitive Technologies | когнитив технолоджис | 0.002 | Cognitive Technologies
Intento | интенто | 0.001 | Intento
Lyft | лифт | 0.001 | Lyft
Tinkoff | тинькофф, т-банк | 0.005 | Tinkoff | t-bank, tbank
Evernote | эвернот, evernote corporation | 0.0015 | Evernote
Jooble | джубл | 0.0012 | Jooble
Petcube | петкьюб | 0.0012 | Petcube
Preply | прэпли | 0.001 | Preply
Ajax Systems | ajax, аякс систем | 0.0012 | Ajax Systems | ajax
Genesis | дженезис | 0.0008 | Genesis
Depositphotos | депозитфотос | 0.0008 | Depositphotos
Terrasoft | террасофт | 0.0006 | Terrasoft
PandaDoc | пандадок | 0.0008 | PandaDoc
"""
ROWS6 = [
    ("microsoft", "основатели Microsoft родом из США", "Microsoft's founders are from the USA"),
    ("apple", "основатели Apple родом из США", "Apple's founders are from the USA"),
    ("facebook", "основатели Facebook родом из США", "Facebook's founders are from the USA"),
    ("amazon", "основатель Amazon родом из США", "Amazon's founder is from the USA"),
    ("nokia", "основатели Nokia родом из Финляндии, не из СССР", "Nokia's founders are from Finland, not the USSR"),
    ("spotify", "основатели Spotify родом из Швеции", "Spotify's founders are from Sweden"),
]

# ---- i29r7 novel about computers, hackers or AI. Golden: en.wikipedia.org/wiki/The_Adolescence_of_P-1 (read
# 2026-12-31): 1977 novel by Thomas Joseph Ryan about a hacker-written AI program P-1; adapted 1984 as TV film "Hide and Seek".
R7 = """
Neuromancer | нейромант | 0.28 | Neuromancer
Snow Crash | лавина, снежный десант, сноу краш | 0.1 | Snow Crash | snowcrash
Do Androids Dream of Electric Sheep? | мечтают ли андроиды об электроовцах, электроовцы, мечтают ли андроиды, blade runner, бегущий по лезвию | 0.1 | Do Androids Dream of Electric Sheep? | do androids dream of electric sheep, blade runner
Ready Player One | первому игроку приготовиться, игрок номер один, ready player 1 | 0.08 | Ready Player One | ready player 1
2001: A Space Odyssey | космическая одиссея 2001, 2001 космическая одиссея, 2001 a space odyssey, одиссея 2001, хал 9000 | 0.05 | 2001: A Space Odyssey | 2001 a space odyssey, 2001 space odyssey
I, Robot | я робот, я, робот, i robot | 0.07 | I, Robot | i robot
Daemon | демон суарез, daniel suarez daemon | 0.02 | Daemon | daemon suarez
Cryptonomicon | криптономикон | 0.025 | Cryptonomicon
The Moon Is a Harsh Mistress | луна суровая хозяйка, луна жёсткая хозяйка, луна - суровая хозяйка | 0.03 | The Moon Is a Harsh Mistress | moon is a harsh mistress
Count Zero | граф ноль, каунт зеро | 0.012 | Count Zero
Mona Lisa Overdrive | мона лиза овердрайв | 0.012 | Mona Lisa Overdrive
Digital Fortress | цифровая крепость | 0.02 | Digital Fortress
The Circle | круг эггерс, сфера, the circle eggers | 0.02 | The Circle | the circle eggers
Little Brother | little brother doctorow, младший брат | 0.015 | Little Brother | little brother doctorow
Microserfs | микросерфы | 0.006 | Microserfs
Accelerando | акселерандо | 0.006 | Accelerando
Permutation City | город перестановок | 0.004 | Permutation City
Machines Like Me | машины как я | 0.008 | Machines Like Me
Klara and the Sun | клара и солнце | 0.008 | Klara and the Sun
Colossus | колосс форбин, colossus the forbin project, colossus d f jones | 0.006 | Colossus | colossus the forbin project
When HARLIE Was One | когда харли был одним, harlie | 0.004 | When HARLIE Was One | harlie
The Shockwave Rider | всадник на ударной волне, наездник ударной волны | 0.004 | The Shockwave Rider
Software | software rucker, софтвер | 0.003 | Software | software rucker
Wetware | wetware rucker | 0.003 | Wetware | wetware rucker
Halting State | halting state stross, остановка | 0.003 | Halting State
Rainbows End | rainbows end vinge, конец радуги | 0.003 | Rainbows End | rainbow's end
A Fire Upon the Deep | пламя над бездной | 0.004 | A Fire Upon the Deep
WWW: Wake | www пробуждение, www wake, www: пробуждение | 0.003 | WWW: Wake | www wake
Idoru | идору | 0.006 | Idoru
Virtual Light | виртуальный свет | 0.002 | Virtual Light
Pattern Recognition | распознавание образов, pattern recognition gibson | 0.004 | Pattern Recognition
Лабиринт отражений | labyrinth of reflections, лабиринт отражений лукьяненко | 0.015 | Labyrinth of Reflections | labyrinth of reflections lukyanenko
Generation П | generation p, поколение п | 0.004 | Generation P | generation p pelevin
R.U.R. | рур, россумские универсальные роботы, r.u.r | 0.01 | R.U.R. | rur, rossums universal robots
Robopocalypse | робопокалипсис | 0.005 | Robopocalypse
Autonomous | автономный | 0.003 | Autonomous
Demon Seed | семя демона, demon seed koontz | 0.003 | Demon Seed
The Terminal Man | человек-терминал, the terminal man crichton | 0.003 | The Terminal Man
Freedom TM | freedom tm, freedom | 0.003 | Freedom TM
Zero Day | зеро дей | 0.002 | Zero Day
The Adolescence of P-1 | adolescence of p-1, отрочество p-1, юность p-1, p-1 | 0.0012 | The Adolescence of P-1 | adolescence of p 1, the adolescence of p1
The Cuckoo's Egg | яйцо кукушки, the cuckoos egg | 0.006 | The Cuckoo's Egg | the cuckoos egg
True Names | настоящие имена | 0.003 | True Names
The Lifecycle of Software Objects | жизненный цикл программных объектов | 0.0012 | The Lifecycle of Software Objects
Ghost in the Wires | призрак в проводах | 0.002 | Ghost in the Wires
The Machine Stops | машина останавливается | 0.003 | The Machine Stops
The Two Faces of Tomorrow | два лица завтрашнего дня | 0.0012 | The Two Faces of Tomorrow
Destination: Void | destination void, пункт назначения пустота | 0.0012 | Destination: Void | destination void
The Metamorphosis of Prime Intellect | metamorphosis of prime intellect, метаморфоза праймэ интеллект | 0.0012 | The Metamorphosis of Prime Intellect | metamorphosis of prime intellect
Cyberiad | киберияда, the cyberiad | 0.004 | The Cyberiad | cyberiad
Golem XIV | голем xiv, голем 14 | 0.003 | Golem XIV | golem 14
"""
ROWS7 = [
    ("1984", "1984 Оруэлла о тоталитаризме, а не о компьютерах, хакерах или ИИ", "Orwell's 1984 is about totalitarianism, not computers, hackers or AI"),
    ("dune", "Дюна не о компьютерах или ИИ (машины там запрещены)", "Dune is not about computers or AI (machines are banned there)"),
    ("solaris", "Солярис о контакте с океаном-разумом, а не о компьютерах или ИИ", "Solaris is about contact with a sentient ocean, not computers or AI"),
    ("the hobbit", "это фэнтези, не о компьютерах", "this is fantasy, not about computers"),
    ("harry potter", "это фэнтези, не о компьютерах", "this is fantasy, not about computers"),
    ("clean code", "это техническая книга, а не роман", "this is a technical book, not a novel"),
]

rare = [
    Q("i29r1", ["раскладка", "раскладка клавиатуры", "клавиатура"], ["layout", "keyboard layout", "keyboard", "the"], R1, ROWS1,
      "Засчитывать раскладки клавиатуры: QWERTY, ЙЦУКЕН, Dvorak, Colemak, AZERTY, QWERTZ, а также редкие (Workman, Neo, Maltron, Halmak). Раскладки для разных языков (украинская, турецкая, корейская) засчитываются отдельно. Название раскладки целиком и сокращённо (Colemak-DH и Colemak DH) считается одним ответом. Типы клавиатур и переключателей (механическая, Cherry MX) не засчитывать.",
      "Count keyboard layouts: QWERTY, JCUKEN, Dvorak, Colemak, AZERTY, QWERTZ and rare ones (Workman, Neo, Maltron, Halmak). Layouts for different languages (Ukrainian, Turkish, Korean) count separately. A layout under its full and short name (Colemak-DH and Colemak DH) is one answer. Keyboard devices and switch types (mechanical, Cherry MX) do not count.",
      ("Maltron", "Maltron делает эргономичные клавиатуры и одноимённую раскладку; компанию основали изобретательница Лилиан Молт и производитель Стивен Хобдэй",
       "Maltron makes ergonomic keyboards and a layout of the same name; the company was founded by inventor Lillian Malt and manufacturer Stephen Hobday")),
    Q("i29r2", ["инструкция", "команда", "ассемблер", "мнемоника"], ["instruction", "command", "assembly", "mnemonic", "the"], R2, ROWS2,
      "Засчитывать мнемоники инструкций языка ассемблера любого процессора: MOV, ADD, JMP, PUSH, POP, CALL, RET, LDA, BNE, а также редкие (HCF, XLAT, SALC). Одна инструкция с расшифровкой и без (HLT и halt) считается одним ответом. Директивы ассемблера (db, section) и операторы языков высокого уровня (if, printf) не засчитывать.",
      "Count assembly language instruction mnemonics of any processor: MOV, ADD, JMP, PUSH, POP, CALL, RET, LDA, BNE and rare ones (HCF, XLAT, SALC). One instruction with and without its spelled-out name (HLT and halt) is one answer. Assembler directives (db, section) and high-level language statements (if, printf) do not count.",
      ("Halt and Catch Fire", "HCF (Halt and Catch Fire) это вымышленная инструкция машинного кода, пошедшая от шутки про IBM System/360 в 1964 году; позже так называли реальные сбои процессоров, например MC6800",
       "HCF (Halt and Catch Fire) is a fictitious machine code instruction that came from a 1964 joke about the IBM System/360; the name was later used for real processor failures such as the MC6800")),
    Q("i29r3", ["метод", "алгоритм", "снижение размерности"], ["method", "algorithm", "dimensionality reduction", "the"], R3, ROWS3,
      "Засчитывать методы снижения размерности данных: PCA, t-SNE, UMAP, LDA, SVD, автоэнкодер, MDS, Isomap, NMF, а также редкие (Sammon mapping, PaCMAP, LTSA). Метод под полным и коротким названием (PCA и метод главных компонент) считается одним ответом. Кластеризацию (k-means), классификаторы и масштабирование не засчитывать.",
      "Count dimensionality reduction methods: PCA, t-SNE, UMAP, LDA, SVD, autoencoder, MDS, Isomap, NMF and rare ones (Sammon mapping, PaCMAP, LTSA). A method under its full and short name (PCA and principal component analysis) is one answer. Clustering (k-means), classifiers and scaling do not count.",
      ("Sammon mapping", "отображение Саммона предложил Джон У. Саммон в 1969 году для проекции многомерных данных на плоскость",
       "Sammon mapping was proposed by John W. Sammon in 1969 to project high-dimensional data onto a plane")),
    Q("i29r4", ["инструмент", "формат", "карта", "геоданные"], ["tool", "format", "map", "geodata", "geospatial", "the"], R4, ROWS4,
      "Засчитывать инструменты, сервисы и форматы для карт и геоданных: Google Maps, QGIS, GeoJSON, OpenStreetMap, ArcGIS, Яндекс Карты, Shapefile, KML, Leaflet, PostGIS, а также редкие (WKT, FlatGeobuf, PMTiles). Один инструмент под полным и коротким названием (Well-known text и WKT) считается одним ответом. Общие инструменты (Excel, Python) и общие форматы (CSV, JSON) не засчитывать.",
      "Count tools, services and formats for maps and geodata: Google Maps, QGIS, GeoJSON, OpenStreetMap, ArcGIS, Yandex Maps, Shapefile, KML, Leaflet, PostGIS and rare ones (WKT, FlatGeobuf, PMTiles). One tool under its full and short name (Well-known text and WKT) is one answer. General tools (Excel, Python) and general formats (CSV, JSON) do not count.",
      ("Well-known text", "WKT (Well-known text) это текстовый формат записи векторной геометрии, описанный Open Geospatial Consortium и стандартом ISO/IEC 13249-3:2016",
       "WKT (Well-known text) is a text markup format for vector geometry, defined by the Open Geospatial Consortium and ISO/IEC 13249-3:2016")),
    Q("i29r5", ["запах кода", "антипаттерн", "запах", "плохая практика"], ["code smell", "antipattern", "anti-pattern", "smell", "bad practice", "the"], R5, ROWS5,
      "Засчитывать запахи кода и антипаттерны: спагетти-код, God object, копипаста, магические числа, длинный метод, Big ball of mud, Golden hammer, Feature envy, а также редкие (Lava flow, Boat anchor, Object cesspool). Название на русском и английском считается одним ответом. Паттерны проектирования, принципы (SOLID) и практики (рефакторинг, юнит-тесты) не засчитывать.",
      "Count code smells and antipatterns: spaghetti code, God object, copy-paste, magic numbers, long method, Big ball of mud, Golden hammer, Feature envy and rare ones (Lava flow, Boat anchor, Object cesspool). A name in Russian and in English is one answer. Design patterns, principles (SOLID) and practices (refactoring, unit tests) do not count.",
      ("Lava flow", "Lava flow это антипаттерн: код, выпущенный в неоптимальном виде, обрастает дополнительным кодом и застывает, как лава, так что его трудно рефакторить",
       "Lava flow is an anti-pattern where code deployed in a sub-optimal state is expanded and hardens like lava, so it becomes hard to refactor")),
    Q("i29r6", ["компания", "it компания", "основатель"], ["company", "it company", "founder", "the"], R6, ROWS6,
      "Засчитывать IT-компании, у которых хотя бы один основатель родом из СССР или бывших республик (Россия, Украина, Беларусь, Эстония и другие): Google (Сергей Брин), Яндекс, Касперский, JetBrains, Telegram, WhatsApp, Evernote и другие. Компания под полным и коротким названием (Kaspersky и Kaspersky Lab) считается одним ответом. Компании, чьи основатели родом не из СССР (Microsoft, Apple), не засчитывать.",
      "Count IT companies where at least one founder was born in the USSR or its former republics (Russia, Ukraine, Belarus, Estonia and others): Google (Sergey Brin), Yandex, Kaspersky, JetBrains, Telegram, WhatsApp, Evernote and others. A company under its full and short name (Kaspersky and Kaspersky Lab) is one answer. Companies whose founders were not born in the USSR (Microsoft, Apple) do not count.",
      ("Evernote", "Evernote основал в 2007 году российский предприниматель Степан Пачиков; первая публичная версия вышла 24 июня 2008 года",
       "Evernote was founded in 2007 by Russian entrepreneur Stepan Pachikov; the first public version came out on 24 June 2008")),
    Q("i29r7", ["роман", "книга", "произведение"], ["novel", "book", "the"], R7, ROWS7,
      "Засчитывать романы, где главная тема компьютеры, хакеры, сети или ИИ: «Нейромант», «Лавина», «Мечтают ли андроиды об электроовцах?», «Первому игроку приготовиться», «Лабиринт отражений», а также редкие (The Adolescence of P-1, The Shockwave Rider). Название на русском и английском считается одним ответом. Повести и сборники рассказов, книги нон-фикшн и романы без этой темы не засчитывать.",
      "Count novels where the main theme is computers, hackers, networks or AI: Neuromancer, Snow Crash, Do Androids Dream of Electric Sheep?, Ready Player One, Labyrinth of Reflections and rare ones (The Adolescence of P-1, The Shockwave Rider). A title in Russian and in English is one answer. Short story collections, non-fiction and novels without this theme do not count.",
      ("The Adolescence of P-1", "роман Томаса Джозефа Райана 1977 года о хакере, написавшем ИИ-программу P-1; в 1984 году экранизирован как телефильм «Hide and Seek»",
       "a 1977 novel by Thomas Joseph Ryan about a hacker who creates the AI program P-1; adapted in 1984 as the TV film Hide and Seek")),
]

write_day(29, rare, OUT, EN_OUT, "gen_it_day29.py")
