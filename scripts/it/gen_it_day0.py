"""Generate content/it/days/day0.json and content/it/en/day0_en.txt (IT Edition day 0, 2026-12-31).

Usage (from the project folder):
    python scripts/it/gen_it_day0.py content/it/days/day0.json content/it/en/day0_en.txt
    python scripts/add_en.py content/it/days/day0.json content/it/en/day0_en.txt
    python scripts/it/verify_it_day.py content/it/days/day0.json

Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Prompts: content/it/candidates_days0-6.json (i0r1..i0r7; i0r8x is a spare, skipped).
Answer line: Ru | ru aliases | share | En | en aliases. Shares are eyeball estimates (unverified).
Note: the client normalisation strips + and #, so "C++" and "C#" would collapse to "c"; their canonical forms are the
spoken Russian names and the symbols are not used as aliases.
"""
import sys

from it_lib_d01 import P, write

OUT, EN_OUT = sys.argv[1], sys.argv[2]
RU_HINT = " Названия по-русски и по-английски засчитываются одинаково."
EN_HINT = " Russian and English names count the same."

# ---------------- i0r1 programming language ----------------
# Golden: en.wikipedia.org/wiki/Whitespace_(programming_language) (read 2026-12-30): "only whitespace characters
# (space, tab and newline) have meaning"; "created Whitespace in 2002 at the University of Durham".
R1 = """
Python | питон, пайтон, python3 | 0.2 | Python | python 3
JavaScript | джаваскрипт, js, жс, джава скрипт | 0.12 | JavaScript | js, java script, ecmascript
Java | джава, жаба | 0.09 | Java |
Си плюс плюс | плюсы, cpp, c plus plus, с плюс плюс, cplusplus | 0.07 | C++ | cpp, c plus plus, cplusplus
C | си, язык си, с, c language, язык c | 0.05 | C | c language, plain c
B | би, язык би, б, язык b, b language | 0.0008 | B | b language, b lang
D | ди, язык ди, язык d, dlang, d language | 0.0008 | D | dlang, d language, d lang
J | джей, язык джей, язык j, j language | 0.0004 | J | j language, j lang
K | кей, язык кей, язык k, k language | 0.0004 | K | k language, k lang
Си шарп | c sharp, csharp, си шарп, сишарп, с шарп | 0.05 | C# | c sharp, csharp, c-sharp
SQL | эс кью эл, сиквел, скл, эскюэль | 0.04 | SQL | sequel, structured query language
Go | голанг, golang, го | 0.03 | Go | golang
Rust | раст | 0.03 | Rust |
PHP | пхп, пиэйчпи | 0.025 | PHP |
TypeScript | тайпскрипт, ts, тс, тайп скрипт | 0.02 | TypeScript | ts, type script
Kotlin | котлин | 0.017 | Kotlin |
Swift | свифт | 0.015 | Swift |
Ruby | руби | 0.014 | Ruby |
HTML | хтмл, эйчтиэмэль, html5 | 0.014 | HTML | html5, hypertext markup language
R | р, язык r, r language, язык р | 0.012 | R | r language, r lang
Pascal | паскаль, турбо паскаль | 0.012 | Pascal | turbo pascal
Assembler | ассемблер, асм, assembly, язык ассемблера | 0.011 | Assembly | assembler, asm
Basic | бейсик | 0.008 | BASIC | beginners all-purpose symbolic instruction code
COBOL | кобол | 0.008 | COBOL |
Haskell | хаскель, хаскелл | 0.008 | Haskell |
Perl | перл | 0.008 | Perl |
Bash | баш, shell, шелл, bash script | 0.007 | Bash | shell, sh, shell script
Lisp | лисп, common lisp | 0.007 | Lisp | common lisp
Fortran | фортран | 0.007 | Fortran |
Scala | скала | 0.007 | Scala |
MATLAB | матлаб | 0.006 | MATLAB | matlab
Lua | луа | 0.006 | Lua |
Delphi | делфи, дельфи | 0.006 | Delphi | object pascal
CSS | цсс, каскадные таблицы стилей | 0.006 | CSS | cascading style sheets
Dart | дарт | 0.005 | Dart |
Scratch | скретч | 0.005 | Scratch |
Visual Basic | вижуал бейсик, vb, vba, visual basic for applications | 0.005 | Visual Basic | vb, vba, vb.net
Julia | джулия | 0.005 | Julia |
1С | 1c, 1с, один эс, 1с предприятие, встроенный язык 1с | 0.004 | 1C | 1c enterprise, 1s
Prolog | пролог | 0.004 | Prolog |
Objective-C | обжектив си, objective c, objc, обджектив си | 0.004 | Objective-C | objective c, objc
PowerShell | павершелл, повершелл, пауэршелл | 0.004 | PowerShell | powershell, pwsh
Brainfuck | брейнфак, bf | 0.003 | Brainfuck | bf, brainf
Erlang | эрланг | 0.003 | Erlang |
Elixir | эликсир | 0.003 | Elixir |
Clojure | кложур, клоджур | 0.003 | Clojure |
Markdown | маркдаун, md | 0.003 | Markdown | md
XML | хмл, иксмл | 0.003 | XML | extensible markup language
LaTeX | латех, латекс, tex, тех | 0.003 | LaTeX | tex, latex
Zig | зиг | 0.003 | Zig |
Groovy | груви | 0.003 | Groovy |
VHDL | вхдл | 0.002 | VHDL |
Verilog | верилог | 0.002 | Verilog |
Эф шарп | f sharp, фшарп, fsharp | 0.002 | F# | f sharp, fsharp
OCaml | окамл, окэмл, ocaml | 0.002 | OCaml | ocaml
Ada | ада | 0.002 | Ada |
Forth | форт | 0.002 | Forth |
Smalltalk | смоллток, смолтолк | 0.002 | Smalltalk |
Scheme | схема, scheme | 0.002 | Scheme |
APL | апл | 0.002 | APL |
Logo | лого | 0.002 | Logo |
Solidity | солидити | 0.002 | Solidity |
Tcl | тикль, тисиэль | 0.002 | Tcl | tcl tk
Awk | авк | 0.0015 | AWK | awk
CoffeeScript | кофескрипт, кофе скрипт | 0.0015 | CoffeeScript | coffee script
Nim | ним | 0.0015 | Nim |
Crystal | кристал | 0.0015 | Crystal |
Elm | элм | 0.0015 | Elm |
Racket | рэкет, ракет | 0.0012 | Racket |
Mojo | моджо | 0.0012 | Mojo |
Wolfram Language | вольфрам, mathematica, математика, wolfram, математика вольфрама | 0.0012 | Wolfram Language | mathematica, wolfram
Eiffel | эйфель | 0.001 | Eiffel |
Algol | алгол, algol 60 | 0.001 | ALGOL | algol 60, algol 68
PL/1 | пл1, pl1, пл 1, pl i | 0.001 | PL/I | pl1, pl i
Simula | симула | 0.001 | Simula |
Modula-2 | модула 2, модула2, modula 2 | 0.001 | Modula-2 | modula 2
Oberon | оберон | 0.001 | Oberon |
Befunge | бефандж | 0.001 | Befunge |
Whitespace | вайтспейс, пробелы, язык пробелов | 0.0008 | Whitespace | white space
LOLCODE | лолкод, лол код | 0.0008 | LOLCODE | lol code
Malbolge | мальболье, малболдже | 0.0006 | Malbolge |
Piet | пит | 0.0005 | Piet |
Shakespeare | шекспир | 0.0004 | Shakespeare Programming Language | spl
Chef | шеф | 0.0004 | Chef |
Rockstar | рокстар | 0.0004 | Rockstar |
Intercal | интеркал | 0.0004 | INTERCAL | intercal
Ook! | ук | 0.0003 | Ook! | ook
Apex | апекс | 0.0005 | Apex |
ABAP | абап | 0.0008 | ABAP | abap
Hack | хак | 0.0005 | Hack |
Haxe | хэкс, хакс | 0.0005 | Haxe |
Raku | раку | 0.0005 | Raku | perl 6
Idris | идрис | 0.0005 | Idris |
"""
RJ1 = {
    "json": "это формат данных, а не язык программирования",
    "yaml": "это формат данных, а не язык программирования",
    "excel": "это программа, а не язык",
    "linux": "это операционная система, а не язык",
    "chatgpt": "это продукт, а не язык программирования",
}
EJ1 = {
    "json": "it is a data format, not a programming language",
    "yaml": "it is a data format, not a programming language",
    "excel": "it is a program, not a language",
    "linux": "it is an operating system, not a language",
    "chatgpt": "it is a product, not a programming language",
}


# ---------------- i0r2 AI from a film, book or game ----------------
# Golden: en.wikipedia.org/wiki/Multivac (read 2026-12-30): "a fictional powerful computer" in more than a dozen
# Asimov stories from 1955 to 1983; Asimov "unwittingly assumed the name 'Univac' denoted a computer with a single
# vacuum tube".
R2 = """
HAL 9000 | хал, хал 9000, хэл 9000, хэл, hal | 0.17 | HAL 9000 | hal
Skynet | скайнет, скайнэт, скай нет | 0.15 | Skynet | sky net
JARVIS | джарвис, j.a.r.v.i.s. | 0.07 | J.A.R.V.I.S. | jarvis
GLaDOS | глэдос, главдос | 0.05 | GLaDOS | glados
Т-800 | терминатор, t-800, т800, t800, терминатор т-800 | 0.04 | T-800 | terminator, t800
ВАЛЛ-И | валли, wall-e, wall e | 0.03 | WALL-E | wall e, walle
Cortana | кортана | 0.03 | Cortana |
Ультрон | ultron | 0.025 | Ultron | ultron
Агент Смит | agent smith, смит, мистер смит | 0.02 | Agent Smith | smith
R2-D2 | р2д2, р2-д2, r2d2, артуу детуу, арту | 0.02 | R2-D2 | r2d2
Саманта | samantha, саманта из фильма она | 0.02 | Samantha | samantha her
Ава | ava, эва | 0.02 | Ava | ava ex machina
Deep Thought | дип сот, дип тот, глубокомысленный | 0.02 | Deep Thought | deep thought
TARS | тарс | 0.02 | TARS | tars
SHODAN | шодан | 0.015 | SHODAN | shodan
Бендер | bender, бендер родригес | 0.012 | Bender | bender rodriguez
KITT | китт, кит, k.i.t.t. | 0.012 | KITT | k.i.t.t., kit
Марвин | marvin, марвин параноид | 0.012 | Marvin | marvin the paranoid android
Дейта | data, лейтенант дата, коммандер дата, дата | 0.015 | Data | lieutenant commander data
C-3PO | с3по, c3po, с-3по | 0.01 | C-3PO | c3po
Вижн | vision, вижен | 0.01 | Vision | vision marvel
Красная Королева | red queen | 0.008 | Red Queen | red queen resident evil
Мать | mother, мазер, mu/th/ur, мать чужой | 0.008 | MU/TH/UR 6000 | mother, muthur, mu th ur
EDI | эди | 0.008 | EDI | edi
Легион | legion | 0.008 | Legion | legion mass effect
Бэймакс | baymax, беймакс | 0.008 | Baymax | baymax
Чаппи | chappie | 0.007 | Chappie | chappie
Санни | sonny, сонни | 0.007 | Sonny | sonny
VIKI | вики, v.i.k.i. | 0.007 | VIKI | v.i.k.i., viki
Wintermute | винтермьют, уинтермьют | 0.006 | Wintermute | wintermute
Пятница | friday, f.r.i.d.a.y. | 0.006 | F.R.I.D.A.Y. | friday
Джой | joi, джои | 0.006 | Joi | joi blade runner
Герти | gerty | 0.006 | GERTY | gerty 3000
Тron | | 0.0 | Tron |
Джонни 5 | johnny 5, джонни пять, номер 5, короткое замыкание | 0.005 | Johnny 5 | number 5, johnny five
Master Control Program | mcp, главная управляющая программа | 0.004 | Master Control Program | mcp
CASE | кейс | 0.004 | CASE | case
Давид 8 | david 8, дэвид 8, дэвид, давид | 0.004 | David 8 | david, david8
ЕВА | eve, ева | 0.004 | EVE | eve
АМ | am, allied mastercomputer, эй эм | 0.003 | AM | allied mastercomputer
Холли | holly | 0.003 | Holly | holly red dwarf
AUTO | авто, автопилот | 0.003 | AUTO | auto
Колосс | colossus | 0.0025 | Colossus | colossus forbin
CLU | клу | 0.002 | CLU | clu
Кринтен | kryten, крайтен | 0.002 | Kryten | kryten
Эндрю Мартин | andrew martin, двухсотлетний человек | 0.002 | Andrew Martin | bicentennial man
Мультивак | multivac | 0.0015 | Multivac | multivac
Макс Хедрум | max headroom, макс хэдрум | 0.001 | Max Headroom | max headroom
V'Ger | вджер, ви джер | 0.001 | V'Ger | vger
Майк | mike, mycroft, майкрофт, майкрофт холмс, mycroft holmes | 0.001 | Mike | mycroft, mycroft holmes
Rehoboam | рехобоам, реобоам | 0.0008 | Rehoboam | rehoboam
Оракул | orac, орак | 0.0006 | Orac | orac blake's 7
Голем XIV | golem xiv, голем 14, голем | 0.0005 | Golem XIV | golem 14, golem
Номад | nomad | 0.0006 | Nomad | nomad star trek
Ландру | landru | 0.0005 | Landru | landru
Дюрандаль | durandal | 0.0004 | Durandal | durandal marathon
Протей IV | proteus iv, протей, proteus | 0.0004 | Proteus IV | proteus
Альфа 60 | alpha 60, альфавиль | 0.0003 | Alpha 60 | alphaville
"""
R2 = "\n".join(l for l in R2.splitlines() if not l.startswith("Тron"))
RJ2 = {
    "робот": "нужно назвать конкретного героя с именем",
    "chatgpt": "это настоящий продукт, а не вымышленный ИИ",
    "siri": "это настоящий ассистент, а не вымышленный ИИ",
    "алиса": "это настоящий ассистент, а не вымышленный ИИ",
    "нейросеть": "нужно назвать конкретного героя с именем",
}
EJ2 = {
    "robot": "name a specific character",
    "chatgpt": "it is a real product, not a fictional AI",
    "siri": "it is a real assistant, not a fictional AI",
    "alexa": "it is a real assistant, not a fictional AI",
    "neural network": "name a specific character",
}

# ---------------- i0r3 Python library ----------------
# Golden: en.wikipedia.org/wiki/Zen_of_Python (read 2026-12-30): "It is also included as an Easter egg in the
# Python interpreter, where it can be displayed by entering `import this`"; Tim Peters wrote 19 principles in 1999
# and left open "a 20th principle 'for Guido to fill in'".
R3 = """
pandas | пандас, панда | 0.2 | pandas | pandas library
NumPy | нампай, намлай, numpy, нампи | 0.18 | NumPy | numpy, num py
Matplotlib | матплотлиб, маплотлиб, mpl, pyplot | 0.08 | Matplotlib | pyplot
PyTorch | торч, пайторч, torch, пайторч | 0.06 | PyTorch | torch
scikit-learn | sklearn, склерн, сайкит лёрн, сайкит лерн, скейкит лерн, sci-kit learn | 0.06 | scikit-learn | sklearn, sci kit learn
TensorFlow | тензорфлоу, тензорфлов, tf, тензор флоу | 0.05 | TensorFlow | tf, tensor flow
requests | реквестс, реквесты | 0.05 | requests |
Flask | фласк | 0.04 | Flask |
Django | джанго, дженго | 0.03 | Django |
SciPy | сайпай, сципи, скайпай | 0.03 | SciPy | scipy
seaborn | сиборн, сибон | 0.02 | seaborn | sns
OpenCV | cv2, опенсиви, опен си ви | 0.02 | OpenCV | cv2, open cv
Keras | керас | 0.02 | Keras |
BeautifulSoup | bs4, бьютифул суп, красивый суп, beautiful soup | 0.02 | Beautiful Soup | bs4, beautifulsoup
FastAPI | фастапи, фаст апи | 0.02 | FastAPI | fast api
Pygame | пигейм, пайгейм | 0.015 | Pygame | pygame
Hugging Face Transformers | transformers, трансформерс, трансформеры, hugging face, хаггинг фейс | 0.012 | Hugging Face Transformers | transformers, hugging face
Selenium | селениум, селен | 0.012 | Selenium |
Tkinter | ткинтер, тикинтер | 0.01 | Tkinter | tk
LangChain | лангчейн | 0.01 | LangChain | lang chain
SQLAlchemy | сквалхеми, эскьюэль алхимия, алхимия | 0.01 | SQLAlchemy | sql alchemy
pytest | пайтест, питест | 0.01 | pytest | py test
Pillow | pil, пиллоу, подушка | 0.01 | Pillow | pil
Plotly | плотли | 0.008 | Plotly |
Scrapy | скрапи | 0.008 | Scrapy |
XGBoost | иксджибуст, xgb | 0.008 | XGBoost | xgb
NLTK | нлтк | 0.008 | NLTK |
Pydantic | пидантик, пайдантик | 0.007 | Pydantic |
spaCy | спейси, спейси | 0.006 | spaCy | spacy
CatBoost | кэтбуст, катбуст | 0.006 | CatBoost | cat boost
Polars | полярс | 0.006 | Polars |
PySpark | пайспарк, spark | 0.006 | PySpark | spark
Turtle | тартл, черепашка | 0.006 | turtle |
os | ос | 0.006 | os |
sys | сис | 0.005 | sys |
json | джейсон | 0.006 | json |
datetime | дейттайм, датавремя | 0.005 | datetime |
random | рандом | 0.006 | random |
math | мат, матх | 0.005 | math |
re | регэксп, регулярки | 0.004 | re | regex
asyncio | асинкио | 0.005 | asyncio |
aiogram | аиограм, айограм | 0.004 | aiogram |
Jupyter | юпитер, джупитер, jupyter notebook | 0.004 | Jupyter | jupyter notebook, ipython
JAX | джакс | 0.004 | JAX |
networkx | нетворкикс | 0.004 | NetworkX | networkx
boto3 | бото | 0.004 | boto3 | boto
openpyxl | опенпиэксель | 0.004 | openpyxl |
PyQt | пайкьют, пикью т, pyqt5, pyside | 0.005 | PyQt | pyqt5, pyside
LightGBM | лайтджибиэм, lgbm | 0.004 | LightGBM | lgbm, light gbm
SymPy | симпай, сим пай | 0.004 | SymPy | sympy
Streamlit | стримлит | 0.004 | Streamlit |
statsmodels | статсмоделс | 0.004 | statsmodels |
Dask | даск | 0.004 | Dask |
aiohttp | аиохттп | 0.004 | aiohttp |
collections | коллекшнс | 0.004 | collections |
itertools | итертулс | 0.004 | itertools |
Bokeh | боке | 0.003 | Bokeh |
Numba | нумба | 0.003 | Numba |
Celery | селери | 0.003 | Celery |
Airflow | эйрфлоу | 0.003 | Airflow | apache airflow
gensim | генсим | 0.003 | gensim |
httpx | | 0.003 | httpx |
Jinja2 | джинджа, jinja | 0.003 | Jinja2 | jinja
lxml | | 0.003 | lxml |
psycopg2 | псикопг, psycopg | 0.003 | psycopg2 | psycopg
logging | логгинг | 0.003 | logging |
subprocess | сабпроцесс | 0.003 | subprocess |
pathlib | патлиб | 0.003 | pathlib |
argparse | аргпарс | 0.003 | argparse |
functools | фанктулс | 0.003 | functools |
tqdm | тикьюди | 0.005 | tqdm |
Prophet | профет | 0.002 | Prophet | fbprophet
MLflow | эмэлфлоу | 0.002 | MLflow |
Altair | альтаир | 0.002 | Altair |
Kivy | киви | 0.002 | Kivy |
Dash | даш | 0.002 | Dash |
Gradio | градио | 0.002 | Gradio |
Tornado | торнадо | 0.002 | Tornado |
Click | клик | 0.002 | Click |
Typer | тайпер | 0.002 | Typer |
Rich | рич | 0.002 | Rich |
loguru | логуру | 0.002 | loguru |
PyYAML | пайямл, yaml | 0.002 | PyYAML | yaml
PyAutoGUI | пайавтогуи | 0.002 | PyAutoGUI | pyautogui
pymongo | пимонго | 0.002 | pymongo |
Theano | теано | 0.002 | Theano |
uvicorn | ювикорн | 0.002 | uvicorn |
this | import this, дзен питона, дзен пайтона | 0.0024 | this | import this, zen of python
geopandas | геопандас | 0.001 | geopandas |
Manim | мэним, манним | 0.0008 | Manim |
Ray | рэй | 0.001 | Ray |
paramiko | парамико | 0.001 | paramiko |
cryptography | криптография | 0.001 | cryptography |
Faker | фейкер | 0.001 | Faker |
moviepy | мувипай | 0.001 | MoviePy | moviepy
librosa | либроза | 0.001 | librosa |
Bottle | боттл | 0.001 | Bottle |
Pyramid | пирамид | 0.001 | Pyramid |
antigravity | антигравитация, import antigravity | 0.0006 | antigravity | import antigravity
pdb | | 0.0006 | pdb |
uuid | | 0.0006 | uuid |
pprint | | 0.0006 | pprint |
Folium | фолиум | 0.0006 | Folium |
Optuna | оптуна | 0.0008 | Optuna |
webbrowser | | 0.0004 | webbrowser |
curses | | 0.0004 | curses |
Pwntools | | 0.0005 | pwntools |
Arcade | аркейд | 0.0005 | Arcade |
Ursina | урсина | 0.0004 | Ursina |
colorsys | | 0.0003 | colorsys |
textwrap | | 0.0003 | textwrap |
shelve | | 0.0003 | shelve |
secrets | | 0.0003 | secrets |
"""
RJ3 = {
    "python": "это сам язык, а не библиотека",
    "pip": "это установщик пакетов, а не библиотека",
    "anaconda": "это дистрибутив, а не библиотека",
    "conda": "это менеджер пакетов, а не библиотека",
    "java": "это другой язык",
}
EJ3 = {
    "python": "it is the language itself, not a library",
    "pip": "it is the package installer, not a library",
    "anaconda": "it is a distribution, not a library",
    "conda": "it is a package manager, not a library",
    "java": "it is a different language",
}

# ---------------- i0r4 company worth more than $1 trillion ----------------
# Source for the whole list: en.wikipedia.org/wiki/List_of_public_corporations_by_market_capitalization, table of
# companies that have ever reached $1 trillion (read 2026-12-30; dates first passing $1T: Apple 2018-08-02,
# Amazon 2018-09-04, Aramco 2018-12-12, Microsoft 2019-04-25, Alphabet 2020-01-16, Meta 2021-06-28, Tesla 2021-10-25,
# Nvidia 2023-05-30, TSMC 2024-10-17, Berkshire 2024-08-28, Broadcom 2024-12-13, Eli Lilly 2025-11-21,
# Walmart 2026-02-03, Micron 2026-05-26, SK Hynix 2026-05-27, AMD 2026-09-21, PetroChina 2007-11-05).
# Left out on purpose (unchecked): Samsung ("citation needed" on the page), SpaceX, Anthropic (private companies).
# Golden: PetroChina peak 1,200 billion nominal on 5 Nov 2007, the same date it first passed $1T (same page).
R4 = """
Apple | эппл, яблоко, эпл | 0.22 | Apple | apple inc
Microsoft | майкрософт, майкрософт, мелкомягкие, мс | 0.17 | Microsoft | msft
Nvidia | нвидиа, энвидиа, нвидия, энвидия | 0.15 | Nvidia | nvda
Alphabet | гугл, google, альфабет | 0.12 | Alphabet | google
Amazon | амазон | 0.1 | Amazon | amzn
Meta | мета, фейсбук, facebook | 0.04 | Meta | facebook, meta platforms
Tesla | тесла | 0.04 | Tesla | tsla
Saudi Aramco | арамко, сауди арамко, саудовская арамко | 0.02 | Saudi Aramco | aramco
TSMC | тсмс, тайваньская полупроводниковая | 0.015 | TSMC | taiwan semiconductor, tsm
Berkshire Hathaway | беркшир хатауэй, беркшир, berkshire | 0.012 | Berkshire Hathaway | berkshire
Broadcom | бродком | 0.01 | Broadcom | avgo
Eli Lilly | эли лилли, лилли, ли лили | 0.004 | Eli Lilly | lilly
Walmart | уолмарт, вальмарт, уолмат | 0.003 | Walmart | wal-mart
AMD | амд, advanced micro devices | 0.002 | AMD | advanced micro devices
Micron | микрон, micron technology | 0.0012 | Micron Technology | micron
SK Hynix | хайникс, sk hynix, ск хайникс | 0.001 | SK Hynix | hynix
PetroChina | петрочайна, петро чайна | 0.0015 | PetroChina | petro china
"""
RJ4 = {
    "samsung": "в списке компаний, достигавших триллиона, эта отметка не подтверждена источником",
    "oracle": "её нет в списке компаний, достигавших триллиона",
    "alibaba": "её нет в списке компаний, достигавших триллиона",
    "jpmorgan": "его нет в списке компаний, достигавших триллиона",
    "intel": "её нет в списке компаний, достигавших триллиона",
}
EJ4 = {
    "samsung": "that mark is not backed by a source in the list of trillion-dollar companies",
    "oracle": "it is not in the list of trillion-dollar companies",
    "alibaba": "it is not in the list of trillion-dollar companies",
    "jpmorgan": "it is not in the list of trillion-dollar companies",
    "intel": "it is not in the list of trillion-dollar companies",
}

# ---------------- i0r5 keyboard key ----------------
# Golden: en.wikipedia.org/wiki/Scroll_Lock (read 2026-12-30): "In a 1983 PC Magazine interview, a Key Tronic
# executive could not explain the key's purpose: 'I don't know, but we put it on ours, too.'"
R5 = """
Enter | ввод, интер, энтер, return, ентер | 0.2 | Enter | return
Пробел | space, spacebar, space bar, пробельная | 0.12 | Space | spacebar, space bar
Shift | шифт, шифт, шифт клавиша | 0.1 | Shift | shift key
Ctrl | контрол, контрл, control, ктрл, цтрл | 0.1 | Ctrl | control
Alt | альт, олт | 0.07 | Alt | alt key
Esc | эскейп, эск, escape, экейп | 0.07 | Esc | escape
Tab | таб, табуляция | 0.06 | Tab | tabulator
Backspace | бэкспейс, бекспейс, бэкспис, стирание | 0.05 | Backspace | back space
Caps Lock | капс, капслок, caps, кэпс лок, капс лок | 0.04 | Caps Lock | caps, capslock
Delete | дел, delete, del, удалить | 0.04 | Delete | del
Windows | win, виндовс, винда, клавиша windows, клавиша виндовс | 0.03 | Windows key | win, win key, windows
Fn | эф эн, функциональная, fn key | 0.025 | Fn | function
Стрелка вверх | up, стрелки, стрелка, стрелка вниз, стрелка влево, стрелка вправо | 0.02 | Arrow keys | arrow, up arrow, down arrow, arrow key
Home | хоум | 0.02 | Home |
End | энд | 0.02 | End |
Page Up | пейдж ап, pgup, page up | 0.015 | Page Up | pgup
Page Down | пейдж даун, pgdn, page down | 0.015 | Page Down | pgdn, pgdown
Insert | инсерт, инс, ins | 0.02 | Insert | ins
Print Screen | принтскрин, принт скрин, prtsc, prtscn, пртскр, print screen | 0.03 | Print Screen | prtsc, prtscn, prt sc, printscreen
F5 | ф5, f5 | 0.01 | F5 |
F12 | ф12, f12 | 0.01 | F12 |
F1 | ф1, f1 | 0.008 | F1 |
F11 | ф11, f11 | 0.008 | F11 |
F2 | ф2, f2 | 0.005 | F2 |
F4 | ф4, f4 | 0.003 | F4 |
Num Lock | намлок, нум лок, numlock, num | 0.02 | Num Lock | numlock
Pause Break | пауза, брейк, pause, break, пауза брейк | 0.015 | Pause/Break | pause, break, pause break
Scroll Lock | скролл лок, скролллок, scrolllock, scroll lock, скрол лок | 0.0024 | Scroll Lock | scrolllock
Menu | меню, контекстное меню, клавиша меню, application | 0.012 | Menu key | menu, context menu, application key
Command | cmd, команд, кмд | 0.012 | Command | cmd
Option | опшн, опция, option | 0.008 | Option | opt
Alt Gr | altgr, альт гр | 0.005 | AltGr | alt gr, alt graph
Power | питание, кнопка питания, пауэр | 0.004 | Power | power button
Sleep | спящий режим, слип | 0.002 | Sleep |
Тильда | tilde | 0.008 | Tilde | grave, backtick
Обратный слэш | backslash, бэкслэш, бэкслеш | 0.004 | Backslash | back slash
Точка с запятой | semicolon | 0.001 | Semicolon |
Numpad Enter | num enter | 0.001 | Numpad Enter | num enter
SysRq | sysrq, сисрек, сис рек, sys rq | 0.0015 | SysRq | sys rq, system request
Compose | компоуз | 0.0005 | Compose | compose key
Super | супер | 0.0008 | Super | super key
Meta | мета | 0.0006 | Meta | meta key
Hyper | хайпер | 0.0004 | Hyper | hyper key
Help | хелп, помощь | 0.0006 | Help | help key
Clear | клир | 0.0005 | Clear |
Hangul | хангыль | 0.0003 | Hangul |
Hanja | ханча | 0.0003 | Hanja |
Zenkaku Hankaku | дзенкаку | 0.0003 | Zenkaku/Hankaku | hankaku, zenkaku
Henkan | хэнкан | 0.0003 | Henkan |
Muhenkan | мухэнкан | 0.0003 | Muhenkan |
Kana | кана | 0.0003 | Kana | kana key
Brightness | яркость | 0.0003 | Brightness | brightness key
Volume Up | громкость | 0.0003 | Volume Up | volume up key, volume
Mute | мьют, без звука | 0.0004 | Mute | mute key
Wake | вейк | 0.0003 | Wake | wake up
Break | | 0.0 | Break |
"""
R5 = "\n".join(l for l in R5.splitlines() if not l.startswith("Break |"))
RJ5 = {
    "клавиатура": "нужно назвать конкретную клавишу",
    "мышь": "это не клавиша клавиатуры",
    "кнопка": "нужно назвать конкретную клавишу",
}
EJ5 = {
    "keyboard": "name a specific key",
    "mouse": "it is not a keyboard key",
    "button": "name a specific key",
}

# ---------------- i0r6 machine learning algorithm ----------------
# Golden: en.wikipedia.org/wiki/AdaBoost (read 2026-12-30): "formulated by Yoav Freund and Robert Schapire in 1995,
# who won the 2003 Gödel Prize for their work."
R6 = """
Линейная регрессия | linear regression, регрессия линейная | 0.18 | Linear regression | linear regression
Логистическая регрессия | logistic regression, логрегрессия, логрег | 0.09 | Logistic regression | logreg
k-means | кмеанс, к-средних, k means, метод k-средних, к средних, кмиинс | 0.09 | k-means | kmeans, k means
Случайный лес | random forest, рандом форест, рандомный лес | 0.08 | Random forest | rf
Дерево решений | decision tree, дерево принятия решений, решающее дерево | 0.07 | Decision tree | dt
k ближайших соседей | knn, k-nn, кнн, ближайших соседей, k nearest neighbors, метод ближайших соседей | 0.06 | k-nearest neighbors | knn, k nn, nearest neighbors
Метод опорных векторов | svm, свм, support vector machine, опорных векторов | 0.06 | Support vector machine | svm
Градиентный бустинг | gradient boosting, бустинг, gbm, gbdt | 0.05 | Gradient boosting | boosting, gbm
Наивный Байес | naive bayes, наивный байесовский классификатор, байес | 0.045 | Naive Bayes | bayes, naive bayes classifier
Градиентный спуск | gradient descent | 0.04 | Gradient descent | gd
Метод главных компонент | pca, пса, пка, principal component analysis | 0.04 | PCA | principal component analysis
Сверточная нейронная сеть | cnn, свёрточная сеть, сверточная сеть, cnn сеть, convolutional neural network | 0.03 | CNN | convolutional neural network, convnet
XGBoost | иксджибуст, xgb | 0.03 | XGBoost | xgb
Трансформер | transformer, трансформеры | 0.025 | Transformer | transformers
Перцептрон | perceptron, персептрон | 0.02 | Perceptron | perceptron
Обратное распространение ошибки | backpropagation, бэкпроп, бекпроп, backprop | 0.02 | Backpropagation | backprop
LSTM | лстм | 0.02 | LSTM | long short term memory
RNN | рнн, рекуррентная нейронная сеть | 0.018 | RNN | recurrent neural network
GAN | ган, генеративно-состязательная сеть, generative adversarial network | 0.015 | GAN | generative adversarial network
LightGBM | лайтджибиэм, lgbm | 0.012 | LightGBM | lgbm
CatBoost | катбуст, кэтбуст | 0.012 | CatBoost | cat boost
DBSCAN | дбскан | 0.012 | DBSCAN | dbscan
Автоэнкодер | autoencoder, автоэнкодер | 0.01 | Autoencoder | auto encoder
TF-IDF | tfidf, тф-идф, тфидф | 0.01 | TF-IDF | tfidf
Стохастический градиентный спуск | sgd, сгд, stochastic gradient descent | 0.01 | Stochastic gradient descent | sgd
Q-learning | q learning, кью-обучение, кьюлёрнинг | 0.008 | Q-learning | q learning
t-SNE | тсне, t sne | 0.008 | t-SNE | tsne
Word2Vec | ворд ту век, word to vec, ворд2век | 0.007 | Word2Vec | word to vec
Генетический алгоритм | genetic algorithm | 0.007 | Genetic algorithm | ga
Иерархическая кластеризация | hierarchical clustering | 0.006 | Hierarchical clustering | agglomerative clustering
ARIMA | арима | 0.006 | ARIMA | arima
Adam | адам | 0.006 | Adam | adam optimizer
Лассо | lasso | 0.005 | Lasso |
Ридж регрессия | ridge, ridge regression, гребневая регрессия | 0.005 | Ridge regression | ridge
Бэггинг | bagging | 0.005 | Bagging | bootstrap aggregating
Скрытая марковская модель | hmm, hidden markov model, скрытая модель маркова, хмм | 0.005 | Hidden Markov model | hmm
Линейный дискриминантный анализ | lda, linear discriminant analysis | 0.004 | Linear discriminant analysis | lda
UMAP | юмап | 0.004 | UMAP |
Смесь гауссиан | gmm, gaussian mixture, gaussian mixture model, em алгоритм, em | 0.004 | Gaussian mixture model | gmm, em algorithm, expectation maximization
Коллаборативная фильтрация | collaborative filtering | 0.004 | Collaborative filtering |
PPO | ппо, proximal policy optimization | 0.003 | PPO | proximal policy optimization
DQN | дкн, deep q network | 0.003 | DQN | deep q network
Apriori | априори | 0.003 | Apriori |
Латентное размещение Дирихле | latent dirichlet allocation, лда | 0.003 | Latent Dirichlet allocation | lda topic model
Метод Монте-Карло по дереву | mcts, monte carlo tree search, мкто | 0.003 | Monte Carlo tree search | mcts
Вариационный автоэнкодер | vae, вае, variational autoencoder | 0.003 | Variational autoencoder | vae
Диффузионная модель | diffusion, diffusion model, диффузия | 0.003 | Diffusion model | diffusion
Isolation Forest | изоляционный лес, изолирующий лес, isolation forest | 0.002 | Isolation forest | iforest
AdaBoost | адабуст, ада буст, adaptive boosting | 0.002 | AdaBoost | ada boost, adaptive boosting
Метод Парзена | parzen window | 0.0005 | Parzen window |
Матричная факторизация | matrix factorization, als | 0.001 | Matrix factorization | als
Многорукий бандит | multi-armed bandit, bandit, бандит | 0.001 | Multi-armed bandit | bandit
Сеть Хопфилда | hopfield network, хопфилд | 0.001 | Hopfield network | hopfield
Машина Больцмана | boltzmann machine, больцман | 0.001 | Boltzmann machine | boltzmann
Самоорганизующаяся карта Кохонена | som, карта кохонена, kohonen map, сеть кохонена | 0.001 | Self-organizing map | som, kohonen
ID3 | | 0.001 | ID3 |
C4.5 | с4.5, c45 | 0.0008 | C4.5 | c45
CART | | 0.001 | CART |
Extra Trees | экстра деревья, extremely randomized trees | 0.0008 | Extra Trees | extremely randomized trees
Mean shift | | 0.0008 | Mean shift | meanshift
Спектральная кластеризация | spectral clustering | 0.0008 | Spectral clustering |
Метод независимых компонент | ica, independent component analysis | 0.0008 | Independent component analysis | ica
One-class SVM | | 0.0006 | One-class SVM | one class svm
Thompson sampling | семплирование томпсона | 0.0006 | Thompson sampling |
GloVe | глав, глоув | 0.0006 | GloVe | glove
NMF | | 0.0005 | NMF | non-negative matrix factorization
k-medoids | k медоидов | 0.0004 | k-medoids | kmedoids
Isomap | изомап | 0.0003 | Isomap |
OPTICS | | 0.0003 | OPTICS |
BIRCH | | 0.0003 | BIRCH |
Affinity propagation | | 0.0003 | Affinity propagation |
Learning vector quantization | lvq | 0.0003 | Learning vector quantization | lvq
SARSA | | 0.001 | SARSA |
"""
RJ6 = {
    "нейронная сеть": "это общее название, нужен конкретный вид сети или метод",
    "нейросеть": "это общее название, нужен конкретный вид сети или метод",
    "машинное обучение": "это название всей области, а не отдельный метод",
    "глубокое обучение": "это название области, а не отдельный метод",
    "chatgpt": "это продукт, а не алгоритм",
    "gpt": "это семейство моделей-продуктов, а не отдельный метод",
    "tensorflow": "это библиотека, а не алгоритм",
    "scikit-learn": "это библиотека, а не алгоритм",
    "регрессия": "это тип задачи, нужен конкретный метод",
    "кластеризация": "это тип задачи, нужен конкретный метод",
    "классификация": "это тип задачи, нужен конкретный метод",
}
EJ6 = {
    "neural network": "that is a general name, name a specific kind or method",
    "machine learning": "that is the whole field, not one method",
    "deep learning": "that is a field, not one method",
    "chatgpt": "it is a product, not an algorithm",
    "gpt": "it is a family of products, not one method",
    "tensorflow": "it is a library, not an algorithm",
    "scikit-learn": "it is a library, not an algorithm",
    "regression": "that is a type of task, name a specific method",
    "clustering": "that is a type of task, name a specific method",
    "classification": "that is a type of task, name a specific method",
}

# ---------------- i0r7 word that means something else in IT ----------------
# Golden: en.wikipedia.org/wiki/Gopher_(protocol) (read 2026-12-30): "The name was coined by Anklesaria as a play
# on several meanings of the word 'gopher'": the University of Minnesota mascot, a "gofer" who runs errands, and
# the burrowing animal; "invented by a team led by Mark P. McCahill at the University of Minnesota".
R7 = """
Баг | bug, жук, жучок, баги | 0.18 | Bug | bugs
Окно | window, windows, окна, окошко | 0.09 | Window | windows
Облако | cloud, облака | 0.09 | Cloud | the cloud
Cookie | куки, печенье, кукис, печенька | 0.08 | Cookie | cookies
Вирус | virus, вирусы | 0.045 | Virus | viruses
Дерево | tree, деревья | 0.035 | Tree | trees
Костыль | crutch, костыли | 0.03 | Crutch | workaround, kludge
Python | питон, пайтон, змея | 0.03 | Python | snake
Спам | spam | 0.03 | Spam |
Поток | thread, thread, нить, потоки | 0.03 | Thread | threads
Велосипед | bicycle, bike, изобретать велосипед | 0.02 | Bicycle | bike
Железо | hardware, хардвер | 0.02 | Hardware | iron
Корзина | recycle bin, мусорка | 0.02 | Recycle bin | trash can, bin
Папка | folder, directory, директория | 0.02 | Folder | directory
Ядро | kernel, кернел | 0.02 | Kernel | core
Брандмауэр | firewall, файрвол, файервол, огненная стена, фаервол | 0.02 | Firewall | fire wall
Стек | stack | 0.02 | Stack | stack of
Форк | fork, вилка | 0.02 | Fork | forks
Ветка | branch, ветвь | 0.02 | Branch | branches
Java | джава, кофе | 0.02 | Java | coffee
Класс | class | 0.015 | Class | classes
Червь | worm, червяк | 0.015 | Worm | computer worm
Троян | trojan, троянский конь, trojan horse | 0.015 | Trojan | trojan horse
Рабочий стол | desktop, десктоп | 0.015 | Desktop |
Спринт | sprint | 0.015 | Sprint |
Корень | root, рут | 0.015 | Root | roots
Порт | port | 0.015 | Port |
Патч | patch, заплатка, заплатка патч | 0.015 | Patch | patches
Оболочка | shell, шелл, раковина | 0.015 | Shell | seashell
Тролль | troll, троллинг | 0.01 | Troll | trolling
Меню | menu | 0.01 | Menu |
Ссылка | link, линк | 0.01 | Link | links
Паутина | web, веб, вэб, паутина интернета | 0.01 | Web | spider web
Песочница | sandbox, сэндбокс | 0.012 | Sandbox | sand box
Токен | token, жетон | 0.012 | Token | tokens
Контейнер | container | 0.01 | Container | containers
Шина | bus, баc, автобус | 0.012 | Bus | the bus
Указатель | pointer, поинтер | 0.01 | Pointer | pointers
Объект | object | 0.01 | Object | objects
Краш | crash, сбой, падение | 0.01 | Crash |
Хеш | hash, хэш, хэш браун | 0.01 | Hash | hash brown
Бит | bit | 0.01 | Bit | bits
Демон | daemon, демон, даймон | 0.01 | Daemon | demon
Зомби | zombie, зомби процесс | 0.008 | Zombie | zombie process
Загрузка | boot, бут, ботинок | 0.008 | Boot | boot up
Паук | spider, спайдер | 0.008 | Spider |
Чип | chip, фишка | 0.008 | Chip | chips
Спагетти-код | spaghetti code, спагетти код, лапша, макароны | 0.008 | Spaghetti code | spaghetti
Куча | heap, кучка | 0.008 | Heap |
Зеркало | mirror | 0.008 | Mirror |
Ключ | key | 0.008 | Key | keys
Bluetooth | блютус, блютуз, синий зуб | 0.006 | Bluetooth | blue tooth
Прошивка | firmware, фирмвер | 0.005 | Firmware | flashing
Вкладка | tab, таб | 0.006 | Tab | tabs
Лямбда | lambda | 0.006 | Lambda |
Крючок | hook, хук, зацепка | 0.006 | Hook | hooks
Rust | раст, ржавчина | 0.006 | Rust | rust corrosion
Гибкий | agile, аджайл | 0.006 | Agile |
Байт | byte | 0.006 | Byte | bite
Очередь | queue | 0.01 | Queue | line
Билет | ticket, тикет | 0.005 | Ticket | tickets
Сокет | socket | 0.005 | Socket | wall socket
Труба | pipe | 0.005 | Pipe | pipeline
Сборка | build, билд | 0.004 | Build |
Баннер | banner | 0.004 | Banner |
Мост | bridge | 0.004 | Bridge |
Кэш | cache | 0.004 | Cache | cash
Соль | salt | 0.004 | Salt |
Рукоятка | handle, хэндл, хендл | 0.004 | Handle |
Скрам | scrum | 0.004 | Scrum |
Кластер | cluster | 0.006 | Cluster |
Фича | feature, фича, особенность | 0.004 | Feature |
Коммит | commit | 0.004 | Commit | commitment
Панда | pandas, панда | 0.004 | Panda | pandas
Флаг | flag | 0.004 | Flag |
Замок | lock, блокировка | 0.004 | Lock |
Android | андроид | 0.008 | Android | droid
Релиз | release | 0.003 | Release |
Огонь | flame, флейм, пламя | 0.003 | Flame | flaming
Призрак | ghost, гост | 0.003 | Ghost |
Подключение | mount, монтирование, маунт | 0.003 | Mount |
Искра | spark, спарк | 0.003 | Spark |
Дедлок | deadlock, взаимная блокировка | 0.002 | Deadlock |
Backlog | бэклог, бэклог задач | 0.002 | Backlog |
Нибл | nibble | 0.002 | Nibble | nybble
Пират | pirate | 0.0001 | Pirate |
Gopher | гофер, суслик, го-фер | 0.0012 | Gopher | go fer, gofer
Перемычка | jumper, джампер | 0.0015 | Jumper |
Монада | monad | 0.0015 | Monad |
Сирота | orphan, процесс сирота | 0.001 | Orphan |
Лист | leaf, листок | 0.001 | Leaf |
Семафор | semaphore | 0.0015 | Semaphore |
Хвост | tail | 0.001 | Tail |
Причал | dock, док | 0.0015 | Dock |
Плитка | tile | 0.001 | Tile |
Раздувание | bloat, раздутость | 0.0008 | Bloat |
Наблюдатель | lurker, лёрки | 0.0005 | Lurker |
Подкова | | 0.0 | |
"""
R7 = "\n".join(l for l in R7.splitlines() if not l.startswith(("Пират", "Подкова")))
RJ7 = {
    "мышь": "эта мышь уже дана в примере задания",
    "компьютер": "нужно слово со вторым, не компьютерным значением",
    "программа": "нужно слово со вторым, не компьютерным значением",
}
EJ7 = {
    "mouse": "the example in the prompt does not count",
    "computer": "name a word with a second, non-computer meaning",
    "program": "name a word with a second, non-computer meaning",
}

HINTS = {
 "i0r1": ("Засчитывать языки программирования любой эпохи, включая эзотерические, а также языки разметки и запросов (HTML, SQL). Форматы данных (JSON, YAML), программы и операционные системы не засчитывать." + RU_HINT,
          "Count programming languages of any era, including esoteric ones, and markup and query languages (HTML, SQL). Data formats (JSON, YAML), programs and operating systems do not count." + EN_HINT,
          "language, programming language, the, язык, язык программирования"),
 "i0r2": ("Засчитывать вымышленные искусственные интеллекты и машинные разумы с именем из фильмов, книг, сериалов и игр, в том числе роботов с собственным характером (ВАЛЛ-И, R2-D2). Безымянное слово («робот», «нейросеть») и настоящие продукты (ChatGPT, Siri) не засчитывать." + RU_HINT,
          "Count named fictional artificial intelligences and machine minds from films, books, series and games, including robots with a personality of their own (WALL-E, R2-D2). A nameless word (\"robot\", \"neural network\") and real products (ChatGPT, Siri) do not count." + EN_HINT,
          "ai, ии, искусственный интеллект, artificial intelligence, the"),
 "i0r3": ("Засчитывать всё, что ставится через pip, и модули стандартной библиотеки Python (os, json, collections). Сам язык, установщик и дистрибутивы (Anaconda) не засчитывать." + RU_HINT,
          "Count anything you can install with pip and modules of the Python standard library (os, json, collections). The language itself, the installer and distributions (Anaconda) do not count." + EN_HINT,
          "библиотека, модуль, пакет, python, питон, library, module, package, the"),
 "i0r4": ("Засчитывать компании, чья рыночная капитализация хоть раз превышала $1 трлн (по списку в Википедии, проверено 30.12.2026). Компании, которые не подтверждены в списке, не засчитывать." + RU_HINT,
          "Count companies whose market capitalisation has ever been above $1 trillion (per the Wikipedia list, checked 30 Dec 2026). Companies not confirmed in the list do not count." + EN_HINT,
          "компания, corporation, company, inc, corp, the"),
 "i0r5": ("Засчитывать клавиши обычной и мак-клавиатуры, у которых есть своё название: служебные, функциональные (F1-F12), стрелки, клавиши национальных раскладок. Буквы и цифры не засчитывать." + RU_HINT,
          "Count keys of a normal or Mac keyboard that have their own name: modifier, function (F1-F12), arrow and navigation keys, keys of national layouts. Letters and digits do not count." + EN_HINT,
          "клавиша, кнопка, key, button, the"),
 "i0r6": ("Засчитывать конкретные методы и архитектуры машинного обучения и оптимизации (линейная регрессия, k-means, LSTM, градиентный бустинг, XGBoost). Общие названия («нейросеть», «машинное обучение»), типы задач, библиотеки и продукты не засчитывать." + RU_HINT,
          "Count specific machine learning and optimisation methods and architectures (linear regression, k-means, LSTM, gradient boosting, XGBoost). General names (\"neural network\", \"machine learning\"), types of tasks, libraries and products do not count." + EN_HINT,
          "алгоритм, метод, algorithm, method, the"),
 "i0r7": ("Засчитывать слова, у которых есть и обычное значение, и особое значение в IT (облако, окно, баг, cookie). Чисто компьютерные термины без второго значения не засчитывать. Русский слэнг (костыль, железо) засчитывать." + RU_HINT,
          "Count words that have an everyday meaning and a different meaning in IT (cloud, window, bug, cookie). Purely computer terms with no second meaning do not count. Russian slang (kostyl, zhelezo) counts. " + EN_HINT.strip(),
          "слово, word, the, a"),
}

def mk(pid, block, rj, ej, golden):
    h, eh, strip = HINTS[pid]
    return P(pid, [x.strip() for x in strip.split(",")], block, rj, golden, h, eh,
             "language, the" if False else ", ".join(x for x in strip.split(",") if x.strip().isascii()).strip(), ej)

rare = [
    mk("i0r1", R1, RJ1, EJ1, {"c": "Whitespace",
       "why": "в нём значение имеют только пробел, табуляция и перевод строки; его создали в 2002 году в Даремском университете Эдвин Брэйди и Крис Моррис",
       "en": "only space, tab and newline have meaning in it; Edwin Brady and Chris Morris created it in 2002 at the University of Durham"}),
    mk("i0r2", R2, RJ2, EJ2, {"c": "Мультивак",
       "why": "её имя родилось из ошибки: Азимов считал, что в названии UNIVAC скрыт компьютер с единственной электронной лампой; в его рассказах она живёт с 1955 по 1983 год",
       "en": "its name came from a mistake: Asimov assumed UNIVAC meant a computer with a single vacuum tube; it appears in his stories from 1955 to 1983"}),
    mk("i0r3", R3, RJ3, EJ3, {"c": "this",
       "why": "команда import this показывает Дзен Питона: 19 принципов Тима Питерса 1999 года, а двадцатый он оставил свободным «для Гвидо»",
       "en": "import this prints the Zen of Python: 19 principles by Tim Peters from 1999, and he left a 20th open \"for Guido to fill in\""}),
    mk("i0r4", R4, RJ4, EJ4, {"c": "PetroChina",
       "why": "первый раз перешла отметку в триллион долларов 5 ноября 2007 года, и в тот же день был её рекорд в 1,2 триллиона",
       "en": "it first passed $1 trillion on 5 November 2007, and its all-time peak of 1.2 trillion came on that very date"}),
    mk("i0r5", R5, RJ5, EJ5, {"c": "Scroll Lock",
       "why": "в 1983 году на вопрос журнала PC Magazine, зачем нужна эта клавиша, представитель Key Tronic ответил: «Не знаю, но мы тоже её поставили»",
       "en": "in a 1983 PC Magazine interview a Key Tronic executive asked about this key said: \"I don't know, but we put it on ours, too\""}),
    mk("i0r6", R6, RJ6, EJ6, {"c": "AdaBoost",
       "why": "его авторы Йоав Фройнд и Роберт Шапир получили за него премию Гёделя 2003 года",
       "en": "its authors Yoav Freund and Robert Schapire won the 2003 Gödel Prize for it"}),
    mk("i0r7", R7, RJ7, EJ7, {"c": "Gopher",
       "why": "протокол Gopher назвали игрой слов: так зовут талисман Университета Миннесоты, посыльного («go for») и зверька, который роет норы",
       "en": "the Gopher protocol was named as a pun: the University of Minnesota mascot, an errand-runner (\"go for\") and a burrowing animal"}),
]
write(0, rare, OUT, EN_OUT)
