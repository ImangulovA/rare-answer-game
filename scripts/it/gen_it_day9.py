"""Generate content/it/days/day9.json and content/it/en/day9_en.txt (IT Edition day 9 = 2027-01-09).

Usage (from the project folder):
    python scripts/it/gen_it_day9.py content/it/days/day9.json content/it/en/day9_en.txt
    python scripts/add_en.py content/it/days/day9.json content/it/en/day9_en.txt
    python scripts/it/verify_it_day.py content/it/days/day9.json

Prompts: content/it/candidates_days7-30.json, ids i9r1..i9r7. Spec: docs/IT_EDITION_ANSWERS_SPEC.md.
Answer line: Ru | ru aliases | share | En | En aliases. Shares are eyeball estimates (unverified).
Golden facts were checked on Wikipedia on 2026-12-31 (quotes in the comment above each block).
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]


def RJ(keys, ru, en):
    return [(k, ru, en) for k in keys]


# ---------------- i9r1 HTML tag ----------------
# Golden: en.wikipedia.org/wiki/Blink_element (read 2026-12-31): Lou Montulli is "often credited as the inventor of the
# blink element" but claims he only suggested the idea; after a joke at a bar about blinking text, "one of the engineers
# liked my idea so much that he left the bar sometime past midnight, returned to the office and implemented the blink tag
# overnight."
R1 = """
div | тег div, дивы, див, блок div | 0.22 | div | div tag, divs
span | тег span, спан | 0.09 | span | span tag
a | тег a, ссылка, anchor, якорь, анкор | 0.08 | a | anchor, a tag, anchor tag
p | тег p, абзац, параграф | 0.07 | p | paragraph, p tag
img | тег img, картинка, изображение, image | 0.06 | img | image, img tag
h1 | h2, h3, h4, h5, h6, заголовок, заголовки, тег h1 | 0.05 | h1 | h2, h3, h4, h5, h6, heading, headings
ul | список, маркированный список, неупорядоченный список, тег ul | 0.035 | ul | unordered list, list
li | элемент списка, тег li, list item | 0.035 | li | list item
ol | нумерованный список, упорядоченный список, тег ol | 0.02 | ol | ordered list
table | таблица, тег table | 0.04 | table | table tag
tr | строка таблицы, тег tr | 0.015 | tr | table row
td | ячейка таблицы, тег td, ячейка | 0.015 | td | table cell, table data
th | заголовок таблицы, тег th | 0.006 | th | table header
form | форма, тег form | 0.035 | form | form tag
input | инпут, тег input, поле ввода | 0.04 | input | input tag, input field
button | кнопка, тег button, баттон | 0.03 | button | button tag
select | выпадающий список, тег select, селект | 0.01 | select | dropdown, select tag
option | опция, тег option | 0.006 | option | option tag
textarea | текстареа, тег textarea, текстовое поле | 0.012 | textarea | text area
label | лейбл, тег label, метка | 0.012 | label | label tag
br | перенос строки, тег br, бр | 0.03 | br | line break, br tag
hr | горизонтальная линия, тег hr, линия | 0.012 | hr | horizontal rule, hr tag
html | тег html, хтмл | 0.03 | html | html tag
head | тег head, шапка документа | 0.025 | head | head tag
body | тег body, тело документа, боди | 0.035 | body | body tag
title | тег title, заголовок страницы | 0.012 | title | title tag
meta | мета, тег meta | 0.012 | meta | meta tag
link | тег link, линк | 0.012 | link | link tag
script | скрипт, тег script | 0.025 | script | script tag
style | стиль, тег style | 0.015 | style | style tag
nav | навигация, тег nav | 0.012 | nav | navigation, nav tag
header | хедер, шапка, тег header | 0.02 | header | header tag
footer | футер, подвал, тег footer | 0.02 | footer | footer tag
section | секция, раздел, тег section | 0.015 | section | section tag
article | статья, тег article | 0.012 | article | article tag
aside | сайдбар, тег aside, боковая панель | 0.006 | aside | aside tag, sidebar
main | тег main, основное содержимое | 0.006 | main | main tag
iframe | айфрейм, тег iframe, фрейм встроенный | 0.012 | iframe | iframe tag, inline frame
canvas | канвас, тег canvas, холст | 0.012 | canvas | canvas tag
video | видео, тег video | 0.012 | video | video tag
audio | аудио, тег audio | 0.008 | audio | audio tag
source | тег source, источник | 0.002 | source | source tag
svg | тег svg, эсвиджи | 0.008 | svg | svg tag
strong | тег strong, стронг, жирный | 0.012 | strong | strong tag, bold strong
b | тег b, bold, жирный шрифт, болд | 0.012 | b | bold, b tag
em | тег em, эм, акцент | 0.006 | em | em tag, emphasis
i | тег i, italic, курсив, италик | 0.01 | i | italic, i tag
u | тег u, underline, подчёркнутый, подчеркивание | 0.005 | u | underline, u tag
pre | тег pre, преформатированный текст | 0.008 | pre | preformatted text, pre tag
code | тег code, код | 0.008 | code | code tag
blockquote | цитата, тег blockquote, блок цитаты | 0.006 | blockquote | block quote, blockquote tag
center | центр, тег center, центрирование | 0.016 | center | center tag, centre
font | фонт, тег font, шрифт | 0.016 | font | font tag
marquee | бегущая строка, тег marquee, маркви | 0.03 | marquee | scrolling text, marquee tag
blink | мигание, мигающий текст, тег blink, блинк | 0.0015 | blink | blinking text, blink tag
frame | фрейм, тег frame | 0.005 | frame | frame tag
frameset | фреймсет, тег frameset, набор фреймов | 0.005 | frameset | frameset tag
big | тег big, увеличенный шрифт | 0.002 | big | big tag
strike | зачёркнутый, тег strike, зачеркнутый текст | 0.005 | strike | strikethrough, strike tag
tt | телетайп, тег tt, моноширинный | 0.0015 | tt | teletype, tt tag
acronym | акроним, тег acronym | 0.002 | acronym | acronym tag
applet | апплет, тег applet | 0.004 | applet | applet tag
basefont | тег basefont, базовый шрифт | 0.0012 | basefont | basefont tag
dir | тег dir, каталог | 0.001 | dir | dir tag, directory list
isindex | тег isindex | 0.0006 | isindex | isindex tag
noframes | тег noframes, нофреймы | 0.0012 | noframes | noframes tag
bgsound | фоновый звук, тег bgsound | 0.0012 | bgsound | background sound, bgsound tag
nobr | тег nobr, запрет переноса | 0.0008 | nobr | nobr tag, no break
plaintext | тег plaintext | 0.0005 | plaintext | plaintext tag
xmp | тег xmp | 0.0005 | xmp | xmp tag
listing | тег listing | 0.0004 | listing | listing tag
details | детали, тег details | 0.005 | details | details tag
summary | саммари, тег summary | 0.003 | summary | summary tag
dialog | диалог, тег dialog | 0.004 | dialog | dialog tag
template | шаблон, тег template | 0.004 | template | template tag
slot | слот, тег slot | 0.0015 | slot | slot tag
figure | фигура, тег figure | 0.004 | figure | figure tag
figcaption | подпись к рисунку, тег figcaption | 0.003 | figcaption | figure caption
picture | тег picture, пикча | 0.005 | picture | picture tag
progress | прогресс, тег progress, индикатор выполнения | 0.004 | progress | progress bar, progress tag
meter | метр, тег meter, шкала | 0.002 | meter | meter tag
mark | выделение, тег mark, маркер | 0.003 | mark | highlight, mark tag
time | время, тег time | 0.003 | time | time tag
abbr | аббревиатура, тег abbr | 0.004 | abbr | abbreviation, abbr tag
address | адрес, тег address | 0.003 | address | address tag
cite | цитирование, тег cite | 0.003 | cite | cite tag
dl | список определений, тег dl | 0.004 | dl | description list, definition list
dt | термин, тег dt | 0.002 | dt | description term
dd | описание термина, тег dd | 0.002 | dd | description details
fieldset | филдсет, тег fieldset, группа полей | 0.003 | fieldset | fieldset tag
legend | легенда, тег legend | 0.002 | legend | legend tag
map | карта изображения, тег map | 0.002 | map | image map
area | тег area, область карты | 0.0015 | area | area tag
object | объект, тег object | 0.004 | object | object tag
embed | эмбед, тег embed, встраивание | 0.004 | embed | embed tag
param | тег param, параметр | 0.0012 | param | param tag
noscript | ноускрипт, тег noscript | 0.004 | noscript | noscript tag
base | тег base, база | 0.002 | base | base tag
sub | нижний индекс, тег sub | 0.003 | sub | subscript
sup | верхний индекс, тег sup | 0.003 | sup | superscript
small | мелкий шрифт, тег small | 0.004 | small | small tag
del | удалённый текст, тег del | 0.002 | del | deleted text, del tag
ins | вставленный текст, тег ins | 0.0015 | ins | inserted text, ins tag
kbd | клавиша, тег kbd | 0.002 | kbd | keyboard input
datalist | датализт, тег datalist | 0.0015 | datalist | datalist tag
output | тег output, вывод | 0.0012 | output | output tag
colgroup | тег colgroup, группа колонок | 0.0008 | colgroup | column group
col | тег col, колонка | 0.001 | col | column
caption | подпись таблицы, тег caption | 0.002 | caption | table caption
thead | тег thead, шапка таблицы | 0.003 | thead | table head
tbody | тег tbody, тело таблицы | 0.003 | tbody | table body
tfoot | тег tfoot, подвал таблицы | 0.0012 | tfoot | table foot
menu | меню, тег menu | 0.0025 | menu | menu tag
hgroup | тег hgroup, группа заголовков | 0.0005 | hgroup | heading group
keygen | тег keygen | 0.0005 | keygen | keygen tag
spacer | тег spacer, спейсер | 0.0004 | spacer | spacer tag
layer | тег layer, слой | 0.0006 | layer | layer tag
"""
def _scale(block):
    out = []
    for l in block.split("\n"):
        f = [x.strip() for x in l.split("|")]
        if len(f) >= 5 and f[2]:
            v = float(f[2])
            if f[0] == "div":
                v = 0.3
            elif v >= 0.005:
                v = round(v * 0.7, 5)
            f[2] = str(v)
            l = " | ".join(f)
        out.append(l)
    return "\n".join(out)


R1 = _scale(R1)
ROWS1 = (
    [("css", "это язык стилей, а не тег HTML", "a style language, not an HTML tag"),
     ("javascript", "это язык программирования, а не тег HTML", "a programming language, not an HTML tag"),
     ("php", "это язык программирования, а не тег HTML", "a programming language, not an HTML tag"),
     ("class", "это атрибут, а не тег", "an attribute, not a tag"),
     ("id", "это атрибут, а не тег", "an attribute, not a tag"),
     ("href", "это атрибут, а не тег", "an attribute, not a tag"),
     ("src", "это атрибут, а не тег", "an attribute, not a tag"),
     ("doctype", "это объявление типа документа, а не тег", "a document type declaration, not a tag"),
     ("grid", "это возможность CSS, а не тег HTML", "a CSS feature, not an HTML tag"),
     ("flex", "это возможность CSS, а не тег HTML", "a CSS feature, not an HTML tag"),
     ("react", "это библиотека, а не тег HTML", "a library, not an HTML tag"),
     ("тег", "нужно назвать конкретный тег", "tag", "name a specific tag")]
)

# ---------------- i9r2 esoteric programming language ----------------
# Golden: en.wikipedia.org/wiki/Malbolge (read 2026-12-31): "named after the eighth circle of hell in Dante's Inferno, the
# Malebolge"; "invented by Ben Olmstead in 1998"; the first program was "generated by a beam search algorithm designed by
# Andrew Cooke", "taking two years for the first Malbolge program to appear."
R2 = """
Brainfuck | брейнфак, брейнфук, бф, bf, brainf*ck, мозгошлёп, мозгоед | 0.3 | Brainfuck | bf, brainf*ck
Whitespace | вайтспейс, уайтспейс, пробельный язык, язык пробелов | 0.12 | Whitespace | whitespace language
Malbolge | мальболже, малболж, мальболдж, малбольге | 0.002 | Malbolge | malbolge language
LOLCODE | лолкод, лол код, lol code | 0.1 | LOLCODE | lol code
Piet | пит, пиет, piet mondrian | 0.06 | Piet | piet language
Befunge | бефандж, бефандж 93, befunge 93, befunge-98 | 0.05 | Befunge | befunge 93, befunge-98
INTERCAL | интеркал, intercal-72, intercal 72 | 0.045 | INTERCAL | intercal-72
Shakespeare | шекспир, shakespeare programming language, spl, язык шекспира | 0.04 | Shakespeare | shakespeare programming language, spl
Chef | шеф, шеф-повар, язык chef, chef programming language | 0.04 | Chef | chef programming language
ArnoldC | арнольдси, арнольд си, arnold c, arnoldc language | 0.04 | ArnoldC | arnold c
Rockstar | рокстар, rockstar language | 0.03 | Rockstar | rockstar language
Brainfuck++ | | 0.0003 |
JSFuck | джейэсфак, js fuck, jsfuck | 0.03 | JSFuck | js fuck
Ook! | ук, оок | 0.02 | Ook! |
Malboge | | 0.0003 |
Unlambda | анлямбда, unlambda language | 0.012 | Unlambda | unlambda language
Thue | тью, thue language | 0.003 | Thue | thue language
FALSE | фолс, false language | 0.003 | FALSE | false language
Cow | коу, cow language | 0.006 | COW | cow language
Var'aq | вараак, var aq, varaq | 0.0008 | Var'aq | varaq
Velato | велато | 0.0008 | Velato |
Beatnik | битник, beatnik language | 0.006 | Beatnik | beatnik language
Befunge++ | | 0.0003 |
Malbolge Unshackled | | 0.0003 |
Hodor | ходор, hodor language | 0.004 | Hodor | hodor language
Emojicode | эмодзикод, эмоджикод, emoji code | 0.012 | Emojicode | emoji code
Folders | фолдерс, folders language | 0.0004 | Folders | folders language
Deadfish | дедфиш, deadfish language, мёртвая рыба | 0.006 | Deadfish | deadfish language
Befunge-93 | | 0.0003 |
Aheui | ахи, aheui language, ахеуи | 0.005 | Aheui | aheui language
Chicken | цыплёнок, chicken language, курица | 0.003 | Chicken | chicken language
Fractran | фрактран, fractran language | 0.005 | FRACTRAN | fractran language
Lazy K | лэйзи к, lazy k language, лейзи к | 0.002 | Lazy K | lazy k language
Iota | йота, iota language, iota и jot, jot | 0.003 | Iota and Jot | iota, jot
Glypho | глифо, glypho language | 0.0006 | Glypho | glypho language
Underload | андерлоад, underload language | 0.001 | Underload | underload language
Wierd | | 0.0003 |
Gibberish | | 0.0003 |
Befreak | | 0.0003 |
BlooP | блуп, bloop и floop, floop | 0.0012 | BlooP | bloop, floop
Binary Lambda Calculus | бинарное лямбда-исчисление, blc, binary lambda calculus language | 0.0006 | Binary Lambda Calculus | blc
Shakespeare Programming Language | | 0.0003 |
Homespring | хомспринг, homespring language | 0.0012 | Homespring | homespring language
Dreamberd | дримберд, dreamberd language | 0.0012 | Dreamberd | dreamberd language
Brainloller | брейнлоллер, brainloller language | 0.0004 | Brainloller | brainloller language
Malbolge-like | | 0.0003 |
Trefunge | трифандж, trefunge language | 0.0004 | Trefunge | trefunge language
TRAC | | 0.0003 |
Ruby on Rails | | 0.0003 |
GolfScript | гольфскрипт, golfscript language, голфскрипт | 0.0025 | GolfScript | golfscript language
Jelly | джелли, jelly language | 0.0012 | Jelly | jelly language
05AB1E | 05ab1e language, оу пять эй би один е | 0.001 | 05AB1E | 05ab1e language
Vyxal | викссал, vyxal language | 0.0006 | Vyxal | vyxal language
Befunge-98 | | 0.0003 |
Pikachu | пикачу язык, pikalang, pikachu language | 0.0012 | Pikalang | pikachu, pikachu language
Grass | grass language, грасс | 0.0012 | Grass | grass language
SNUSP | снусп, snusp language | 0.0012 | SNUSP | snusp language
Wierd | вирд, wierd language | 0.0008 | Wierd | wierd language
Befreak | бифрик, befreak language | 0.0006 | Befreak | befreak language
Orthogonal | ортогонал, orthogonal language | 0.0005 | Orthogonal | orthogonal language
Hexagony | гексагони, hexagony language | 0.0015 | Hexagony | hexagony language
Labyrinth | лабиринт язык, labyrinth language | 0.0012 | Labyrinth | labyrinth language
Cubix | кубикс, cubix language | 0.0008 | Cubix | cubix language
Fish | рыба, fish language, рыбка | 0.002 | Fish | fish language, ><>
Pyth | пайс, pyth language, пайт | 0.001 | Pyth | pyth language
CJam | сиджем, cjam language | 0.001 | CJam | cjam language
Mornington Crescent | морнингтон крезент, mornington crescent language | 0.0008 | Mornington Crescent | mornington crescent language
Lenguage | ленгвейдж, lenguage language | 0.0006 | Lenguage | lenguage language
Rail | рейл, rail language | 0.0006 | Rail | rail language
Whirl | вирл, whirl language | 0.0008 | Whirl | whirl language
ShapeScript | шейпскрипт, shapescript language | 0.0005 | ShapeScript | shapescript language
Cubically | кубикалли, cubically language | 0.0008 | Cubically | cubically language
Retina | ретина, retina language | 0.0005 | Retina | retina language
Whenever | вэнэвер, whenever language | 0.0006 | Whenever | whenever language
Cmd.exe | | 0.0003 |
"""
R2 = "\n".join(l for l in R2.split("\n") if l.count("|") >= 4)
ROWS2 = (
    [("python", "это обычный язык программирования, а не эзотерический", "an ordinary programming language, not an esoteric one"),
     ("javascript", "это обычный язык программирования, а не эзотерический", "an ordinary programming language, not an esoteric one"),
     ("perl", "это обычный язык программирования, а не эзотерический", "an ordinary programming language, not an esoteric one"),
     ("perl6", "это обычный язык программирования, а не эзотерический", "an ordinary programming language, not an esoteric one")]
)

# ---------------- i9r3 NLP task ----------------
# Golden: en.wikipedia.org/wiki/Word-sense_disambiguation (read 2026-12-31): "Warren Weaver first introduced the problem in
# a computational context in his 1949 memorandum on translation."
R3 = """
Анализ тональности | sentiment analysis, сентимент анализ, сентимент-анализ, определение тональности, анализ сентимента, sentiment, тональность, классификация тональности, opinion mining | 0.25 | Sentiment analysis | sentiment, opinion mining, sentiment classification
Машинный перевод | machine translation, перевод, mt, автоматический перевод, нейронный машинный перевод, nmt | 0.18 | Machine translation | translation, mt, neural machine translation
Распознавание именованных сущностей | ner, named entity recognition, извлечение именованных сущностей, выделение сущностей, распознавание сущностей, named entity extraction | 0.1 | Named entity recognition | ner, named entity extraction, entity recognition
Классификация текстов | text classification, классификация текста, классификация документов, категоризация текстов, document classification, text categorization | 0.08 | Text classification | document classification, text categorization
Суммаризация | summarization, text summarization, автореферирование, резюмирование, суммаризация текста, реферирование, автоматическое реферирование | 0.06 | Summarization | text summarization, summarisation
Вопросно-ответные системы | question answering, qa, ответы на вопросы, вопрос ответ, вопросно ответные системы, qa системы | 0.05 | Question answering | qa, question-answering
Генерация текста | text generation, генерация текстов, language generation, nlg, генерация естественного языка | 0.04 | Text generation | language generation, nlg, natural language generation
Частеречная разметка | pos tagging, pos-tagging, part of speech tagging, определение частей речи, разметка частей речи, пос-теггинг, part-of-speech tagging | 0.04 | Part-of-speech tagging | pos tagging, pos tagger
Токенизация | tokenization, tokenisation, разбиение на токены, токенизатор | 0.04 | Tokenization | tokenisation
Лемматизация | lemmatization, lemmatisation, приведение к лемме | 0.03 | Lemmatization | lemmatisation
Стемминг | stemming, выделение основы, стемминг слов | 0.025 | Stemming | stemmer
Распознавание речи | speech recognition, asr, автоматическое распознавание речи, speech to text, stt, речь в текст | 0.03 | Speech recognition | asr, speech to text, stt
Синтез речи | speech synthesis, tts, text to speech, текст в речь | 0.02 | Speech synthesis | tts, text to speech
Синтаксический разбор | parsing, syntactic parsing, dependency parsing, парсинг предложений, синтаксический анализ, разбор зависимостей, constituency parsing | 0.03 | Syntactic parsing | parsing, dependency parsing, constituency parsing
Разрешение кореференции | coreference resolution, кореференция, разрешение анафоры, anaphora resolution, поиск кореференций | 0.015 | Coreference resolution | coreference, anaphora resolution
Тематическое моделирование | topic modeling, topic modelling, lda, тематическое моделирование текстов, выделение тем | 0.02 | Topic modeling | topic modelling, lda
Языковое моделирование | language modeling, language modelling, языковая модель, предсказание следующего слова, моделирование языка | 0.02 | Language modeling | language modelling, next word prediction
Извлечение отношений | relation extraction, извлечение связей, relation classification | 0.012 | Relation extraction | relation classification
Извлечение информации | information extraction, ie, извлечение фактов | 0.02 | Information extraction | ie
Обнаружение спама | spam detection, spam filtering, фильтрация спама, определение спама, спам-фильтр, спам фильтрация | 0.02 | Spam detection | spam filtering
Определение языка | language identification, language detection, определение языка текста, langid, language id | 0.012 | Language identification | language detection, langid
Определение перефразирования | paraphrase detection, поиск парафраз, paraphrase identification, определение парафраз | 0.005 | Paraphrase detection | paraphrase identification
Логический вывод в тексте | natural language inference, nli, textual entailment, текстовая импликация, вывод по тексту, распознавание текстовой импликации, rte | 0.01 | Natural language inference | nli, textual entailment, rte
Семантическое сходство | semantic similarity, сходство текстов, семантическая близость, sts, semantic textual similarity | 0.012 | Semantic similarity | sts, semantic textual similarity
Извлечение ключевых слов | keyword extraction, выделение ключевых слов, ключевые слова, keyphrase extraction, поиск ключевых слов | 0.012 | Keyword extraction | keyphrase extraction, keyword
Машинное чтение | machine reading comprehension, mrc, понимание прочитанного, reading comprehension, чтение с пониманием | 0.008 | Machine reading comprehension | mrc, reading comprehension
Диалоговые системы | dialogue systems, dialog systems, чат-боты, чат боты, диалоговые агенты, dialogue system, conversational ai, чатботы, диалог | 0.025 | Dialogue systems | dialog systems, chatbots, conversational ai
Классификация намерений | intent classification, intent detection, определение намерения, распознавание намерений, intent recognition | 0.008 | Intent classification | intent detection, intent recognition
Заполнение слотов | slot filling, извлечение слотов, slot extraction | 0.005 | Slot filling | slot extraction
Разметка семантических ролей | semantic role labeling, srl, семантическая разметка ролей, семантические роли, разметка ролей | 0.005 | Semantic role labeling | srl, semantic role labelling
Связывание сущностей | entity linking, нормализация сущностей, entity disambiguation, wikification, линковка сущностей | 0.006 | Entity linking | entity disambiguation, wikification
Упрощение текста | text simplification, simplification, упрощение текстов | 0.004 | Text simplification | simplification
Исправление грамматических ошибок | grammatical error correction, gec, grammar correction, исправление ошибок, коррекция грамматики, проверка грамматики, grammar checking | 0.012 | Grammatical error correction | gec, grammar correction, grammar checking
Исправление опечаток | spelling correction, spell checking, spell check, проверка орфографии, коррекция орфографии, автокоррекция, автозамена, исправление орфографии | 0.015 | Spelling correction | spell checking, spell check, autocorrect
Сегментация предложений | sentence segmentation, sentence boundary detection, разбиение на предложения, сегментация на предложения, sentence splitting | 0.006 | Sentence segmentation | sentence boundary detection, sentence splitting
Удаление стоп-слов | stop word removal, stopword removal, удаление стоп слов, фильтрация стоп-слов, stop words removal | 0.008 | Stop word removal | stopword removal, stop words removal
Кластеризация текстов | text clustering, кластеризация документов, document clustering, кластеризация текста | 0.008 | Text clustering | document clustering
Определение авторства | authorship attribution, атрибуция авторства, авторство текста, authorship identification, стилометрия, stylometry | 0.006 | Authorship attribution | authorship identification, stylometry
Обнаружение фейковых новостей | fake news detection, определение фейков, fake news, поиск фейков, фейк ньюс | 0.008 | Fake news detection | fake news
Обнаружение языка вражды | hate speech detection, hate speech, определение токсичности, toxic comment classification, toxicity detection, определение оскорблений, детекция токсичности | 0.01 | Hate speech detection | hate speech, toxicity detection
Обнаружение сарказма | sarcasm detection, определение сарказма, детекция сарказма, irony detection, определение иронии | 0.005 | Sarcasm detection | irony detection
Распознавание эмоций | emotion detection, emotion recognition, определение эмоций, emotion classification, эмоциональный анализ, распознавание эмоций в тексте | 0.01 | Emotion detection | emotion recognition, emotion classification
Анализ аргументации | argument mining, argumentation mining, извлечение аргументов, argument extraction | 0.002 | Argument mining | argumentation mining
Генерация кода | code generation, text to code, программный синтез из текста, автодополнение кода, code completion | 0.012 | Code generation | text to code, code completion
Text-to-SQL | text to sql, текст в sql, nl2sql, text2sql, nl to sql | 0.004 | Text-to-SQL | nl2sql, text2sql
Морфологический анализ | morphological analysis, морфологический разбор, морфоанализ, morphological tagging, морфология | 0.012 | Morphological analysis | morphological tagging, morphology
Сегментация слов | word segmentation, разбиение на слова, chinese word segmentation, сегментация китайского | 0.003 | Word segmentation | chinese word segmentation
Транслитерация | transliteration, транслит, translit | 0.006 | Transliteration | translit
Рассуждение на здравом смысле | commonsense reasoning, common sense reasoning, здравый смысл, commonsense qa | 0.003 | Commonsense reasoning | common sense reasoning
Многошаговые вопросы | multi-hop qa, multihop qa, multi hop question answering, многоходовые вопросы | 0.0015 | Multi-hop question answering | multi-hop qa, multihop qa
Предсказание маскированных слов | masked language modeling, mlm, masked language modelling, маскированное языковое моделирование, заполнение пропусков, cloze task, cloze | 0.006 | Masked language modeling | mlm, cloze task, masked language modelling
Семантический поиск | semantic search, поиск по смыслу, dense retrieval, векторный поиск, information retrieval, поиск информации | 0.015 | Semantic search | dense retrieval, vector search, information retrieval
Обнаружение плагиата | plagiarism detection, антиплагиат, поиск плагиата, определение плагиата | 0.008 | Plagiarism detection | plagiarism checking
Оценка читаемости | readability assessment, readability, оценка сложности текста, readability scoring | 0.002 | Readability assessment | readability, readability scoring
Извлечение событий | event extraction, извлечение событий из текста, event detection | 0.003 | Event extraction | event detection
Нормализация текста | text normalization, text normalisation, нормализация, предобработка текста, text preprocessing, очистка текста | 0.012 | Text normalization | text normalisation, text preprocessing
Генерация текста по данным | data to text, data-to-text, data to text generation, генерация по таблице | 0.002 | Data-to-text generation | data to text, data-to-text
Определение смысла слова | word sense disambiguation, wsd, разрешение лексической неоднозначности, снятие омонимии, снятие лексической неоднозначности, определение значения слова, разрешение многозначности | 0.0012 | Word-sense disambiguation | word sense disambiguation, wsd
Классификация по темам | topic classification, topic categorization, тематическая классификация, определение темы | 0.008 | Topic classification | topic categorization
Перефразирование | paraphrase generation, paraphrasing, парафраз, генерация парафраз, перефразировка | 0.008 | Paraphrase generation | paraphrasing
Исправление ошибок распознавания | | 0.0003 |
Анализ тональности по аспектам | aspect based sentiment analysis, absa, аспектный анализ тональности, аспектный сентимент анализ, aspect-based sentiment analysis, аспектный анализ | 0.008 | Aspect-based sentiment analysis | absa, aspect based sentiment analysis
Вопросы по таблицам | table question answering, tableqa, qa по таблицам | 0.0008 | Table question answering | tableqa
Вопросы по изображениям | visual question answering, vqa, визуальные вопросы-ответы, vqa визуальный | 0.004 | Visual question answering | vqa
Подпись к изображению | image captioning, captioning, генерация описаний изображений, описание картинок | 0.006 | Image captioning | captioning
Восстановление диакритики | diacritics restoration, restoration of diacritics, диакритика | 0.0006 | Diacritics restoration |
Выравнивание текстов | text alignment, sentence alignment, выравнивание предложений, bitext alignment, word alignment | 0.0012 | Sentence alignment | text alignment, word alignment, bitext alignment
Извлечение терминов | terminology extraction, term extraction, извлечение терминологии, автоматическое извлечение терминов | 0.0015 | Terminology extraction | term extraction
Генерация вопросов | question generation, qg, генерация вопросов по тексту | 0.002 | Question generation | qg
Определение возраста автора | author profiling, профилирование автора, определение пола автора, author profile | 0.0008 | Author profiling | author profile
Выбор ответа из вариантов | multiple choice qa, multiple-choice question answering, multiple choice question answering, тесты с выбором ответа | 0.0008 | Multiple-choice question answering | multiple choice qa
"""
R3 = "\n".join(l for l in R3.split("\n") if l.count("|") >= 4)
ROWS3 = (
    [("nlp", "это название области, а не отдельная задача", "the name of the field, not a single task"),
     ("обработка естественного языка", "это название области, а не отдельная задача", "natural language processing", "the name of the field, not a single task"),
     ("bert", "это модель, а не задача", "a model, not a task"),
     ("gpt", "это модель, а не задача", "a model, not a task"),
     ("transformer", "это архитектура, а не задача", "an architecture, not a task"),
     ("word2vec", "это метод векторных представлений, а не задача", "an embedding method, not a task"),
     ("embedding", "это представление, а не задача", "a representation, not a task"),
     ("задача", "нужно назвать конкретную задачу", "task", "name a specific task"),
     ("nltk", "это библиотека, а не задача", "a library, not a task"),
     ("spacy", "это библиотека, а не задача", "a library, not a task")]
)

# ---------------- i9r4 file format for storing data ----------------
# Golden: en.wikipedia.org/wiki/Apache_Avro (read 2026-12-31): Avro was "developed within Apache's Hadoop project"; "The
# original Apache Avro logo was from the defunct British aircraft manufacturer Avro." (the article does not explain the name).
R4 = """
CSV | csv файл, сиэсви, цсв, comma separated values, значения через запятую, csv формат | 0.28 | CSV | comma separated values, csv file
JSON | джейсон, json файл, жсон, джсон, json формат | 0.2 | JSON | json file
Excel | xlsx, xls, эксель, excel файл, таблица excel, microsoft excel, xlsm, эксель файл | 0.1 | Excel | xlsx, xls, excel file, microsoft excel
XML | хмл, икс эм эл, xml файл, xml формат | 0.06 | XML | xml file
Parquet | паркет, parquet файл, apache parquet, паркет файл | 0.06 | Parquet | apache parquet, parquet file
SQL | sql дамп, sql файл, sql dump, дамп sql, sql база, sql скрипт | 0.025 | SQL dump | sql, sql file, sql script
YAML | ямл, yml, yaml файл, яма | 0.02 | YAML | yml, yaml file
SQLite | эскьюлайт, sqlite файл, sqlite3, db файл, sqlite база, sqlite db | 0.02 | SQLite | sqlite3, sqlite file, sqlite db
TSV | tsv файл, значения через табуляцию, tab separated values, тсв | 0.018 | TSV | tab separated values, tsv file
Текстовый файл | txt, text file, plain text, .txt, текстовый, обычный текст, текст | 0.025 | Plain text | txt, text file, text
Лог-файл | log, .log, логи, лог, log file, логфайл, файл лога | 0.02 | Log file | log, logs, .log
HDF5 | hdf, h5, hdf5 файл, hierarchical data format, хдф5 | 0.012 | HDF5 | hdf, h5, hierarchical data format
ORC | orc файл, apache orc, optimized row columnar | 0.012 | ORC | apache orc, orc file, optimized row columnar
Avro | авро, apache avro, avro файл | 0.0012 | Avro | apache avro, avro file
Feather | фезер, arrow feather, feather файл, перо | 0.005 | Feather | arrow feather, feather file
Arrow | apache arrow, arrow ipc, ipc, стрелка | 0.006 | Arrow | apache arrow, arrow ipc
Pickle | pkl, пикл, pickle файл, питоновский pickle, пикль, .pkl | 0.02 | Pickle | pkl, pickle file
TOML | томл, toml файл | 0.008 | TOML | toml file
INI | ini файл, ини, .ini, конфиг ini | 0.01 | INI | ini file, .ini
NDJSON | jsonl, json lines, ndjson файл, newline delimited json, построчный json, json lines формат | 0.012 | JSON Lines | jsonl, ndjson, newline delimited json
MessagePack | msgpack, мессадж пак, message pack, мсгпак | 0.004 | MessagePack | msgpack, message pack
BSON | бсон, binary json, bson файл | 0.006 | BSON | binary json
Protobuf | protocol buffers, протобуф, protocol buffer, proto, протокол буферс | 0.015 | Protocol Buffers | protobuf, protocol buffer, proto
ODS | ods файл, opendocument spreadsheet, таблица libreoffice | 0.004 | ODS | opendocument spreadsheet, ods file
DBF | dbf файл, dbase, dbase файл, дбф, dbf формат | 0.004 | DBF | dbase, dbf file
MATLAB MAT | mat, mat файл, .mat, matlab файл, матлаб файл | 0.004 | MAT-file | mat, mat file, matlab file
RData | rdata, rds, .rdata, r data, rds файл | 0.004 | RData | rds, r data
SAS7BDAT | sas, sas файл, sas7bdat файл, sas dataset, sas датасет | 0.003 | SAS7BDAT | sas, sas dataset
Stata DTA | dta, stata, .dta, stata файл | 0.003 | Stata DTA | dta, stata
SPSS SAV | sav, spss, spss файл, .sav | 0.003 | SPSS SAV | sav, spss
NetCDF | netcdf файл, nc, netcdf4, нетсиди | 0.004 | NetCDF | netcdf4, nc
Zarr | зарр, zarr хранилище, zarr store | 0.002 | Zarr | zarr store
LMDB | lmdb файл, lightning memory mapped database | 0.001 | LMDB | lightning memory mapped database
TFRecord | tfrecord файл, tf record, tfrecords, тфрекорд | 0.004 | TFRecord | tf record, tfrecords
Delta Lake | delta, дельта, delta table, delta lake таблица | 0.01 | Delta Lake | delta, delta table
Apache Iceberg | iceberg, айсберг, iceberg table | 0.008 | Apache Iceberg | iceberg, iceberg table
Apache Hudi | hudi, худи | 0.002 | Apache Hudi | hudi
GeoJSON | geo json, гео json, геоджейсон | 0.005 | GeoJSON | geo json
Shapefile | shp, шейпфайл, шейп файл, shape file, esri shapefile | 0.006 | Shapefile | shp, shape file, esri shapefile
KML | kml файл, кмл, keyhole markup language | 0.002 | KML | keyhole markup language, kml file
GeoPackage | gpkg, geopackage файл, гео пакет | 0.002 | GeoPackage | gpkg
ARFF | arff файл, weka arff, аррф | 0.0015 | ARFF | arff file, weka arff
LIBSVM | libsvm формат, svmlight, svm light, libsvm file | 0.0012 | LIBSVM | svmlight, svm light
Common Log Format | clf, common log, apache log, лог apache, apache access log, лог nginx, nginx log, access log | 0.004 | Common Log Format | clf, apache log, access log, nginx log
Syslog | сислог, syslog файл, системный лог | 0.005 | Syslog | syslog file
PCAP | pcap файл, pcapng, wireshark capture, дамп трафика, pcap-ng, пкап | 0.004 | PCAP | pcapng, pcap file, wireshark capture
EVTX | evtx файл, журнал событий windows, windows event log, event log | 0.002 | EVTX | evtx file, windows event log
Thrift | apache thrift, трифт, thrift файл | 0.004 | Apache Thrift | thrift
FlatBuffers | флэтбуферс, flatbuffers файл, flat buffers, флатбуферс | 0.003 | FlatBuffers | flat buffers
Cap'n Proto | capnp, капн прото, cap n proto, capn proto, captain proto | 0.0012 | Cap'n Proto | capnp, capn proto
CBOR | цбор, cbor файл, concise binary object representation | 0.002 | CBOR | concise binary object representation
Excel XLSB | xlsb, двоичная книга excel | 0.0008 | XLSB | excel binary workbook
Apple Numbers | numbers, намберс, numbers файл, таблица numbers | 0.003 | Apple Numbers | numbers, numbers file
Access | ms access, mdb, accdb, access база, ексес, аксесс, microsoft access, база access | 0.008 | Microsoft Access | ms access, mdb, accdb
RDF | rdf файл, turtle, ttl, rdf turtle, n-triples, json-ld, jsonld | 0.002 | RDF | turtle, ttl, n-triples, json-ld
Lance | lance файл, lance format, lancedb | 0.0006 | Lance | lance format, lancedb
Excel XLS | | 0.0003 |
WebDataset | webdataset файл, web dataset, wds | 0.0008 | WebDataset | web dataset, wds
Safetensors | safetensors файл, сейфтензорс, .safetensors | 0.0015 | Safetensors | safetensors file
ONNX | onnx файл, онникс, onnx модель | 0.002 | ONNX | onnx file, onnx model
HDF | | 0.0003 |
Berkeley DB | bdb, berkeley db файл, беркли db, беркли | 0.0008 | Berkeley DB | bdb
Redis RDB | rdb, rdb файл, redis dump, дамп redis | 0.0008 | Redis RDB | rdb, redis dump
Excel CSV | | 0.0003 |
Parquet Delta | | 0.0003 |
"""
R4 = "\n".join(l for l in R4.split("\n") if l.count("|") >= 4)
ROWS4 = (
    [("база данных", "это тип хранилища, а не формат файла", "database", "a kind of store, not a file format"),
     ("postgresql", "это СУБД, а не формат файла", "a database server, not a file format"),
     ("mysql", "это СУБД, а не формат файла", "a database server, not a file format"),
     ("mongodb", "это СУБД, а не формат файла", "a database server, not a file format"),
     ("файл", "нужно назвать конкретный формат", "file", "name a specific format"),
     ("формат", "нужно назвать конкретный формат", "format", "name a specific format"),
     ("jpg", "это формат изображений, а не данных", "an image format, not a data format"),
     ("mp3", "это формат звука, а не данных", "an audio format, not a data format"),
     ("pdf", "это формат документов, а не данных", "a document format, not a data format"),
     ("docx", "это формат документов, а не данных", "a document format, not a data format")]
)

# ---------------- i9r5 smartphone brand ----------------
# Golden: en.wikipedia.org/wiki/YotaPhone (read 2026-12-31): a Russian company's phone; the prototype had "a 4.3-inch, HD
# LCD on the front and an e-ink display on the back"; first announced in December 2012.
R5 = """
Apple | айфон, iphone, эппл, эпл, apple iphone, яблоко | 0.3 | Apple | iphone, apple iphone
Samsung | самсунг, galaxy, самсунг галакси, samsung galaxy, гэлакси, галакси | 0.22 | Samsung | galaxy, samsung galaxy
Xiaomi | сяоми, ксиаоми, ксяоми, redmi, редми, mi, ми, xiaomi mi, сяоми редми | 0.1 | Xiaomi | redmi, mi, xiaomi mi
Huawei | хуавей, хуавэй, хуавэй хуавей, huawei p, хуавей p | 0.06 | Huawei | huawei p
Honor | хонор, хонер, honor huawei | 0.03 | Honor |
Oppo | оппо, oppo reno | 0.025 | Oppo | oppo reno
Vivo | виво | 0.02 | Vivo |
OnePlus | ванплас, ван плас, one plus, 1+, oneplus one | 0.02 | OnePlus | one plus, 1+
Realme | реалми, реалме, real me | 0.015 | Realme | real me
Google Pixel | pixel, пиксель, пиксел, google, гугл пиксель, гугл пиксел, nexus, нексус, google nexus | 0.05 | Google Pixel | pixel, google, nexus, google nexus
Sony Xperia | xperia, иксперия, сони иксперия, sony, сони, эксперия | 0.04 | Sony Xperia | xperia, sony
Nokia | нокиа, нокия, nokia lumia, lumia, люмия, nokia 3310, 3310 | 0.1 | Nokia | nokia lumia, lumia, nokia 3310
Motorola | моторола, motorola razr, razr, моторола раз, моторола razr, moto, мото, moto g | 0.04 | Motorola | motorola razr, razr, moto, moto g
LG | элджи, эл джи, lg mobile, lg electronics, lg g | 0.03 | LG | lg mobile, lg electronics
HTC | эйчтиси, ахтиси, htc one, htc desire, htc dream | 0.03 | HTC | htc one, htc desire
BlackBerry | блэкберри, блекберри, black berry, ежевика | 0.04 | BlackBerry | black berry
Asus | асус, zenfone, зенфон, asus zenfone, asus rog phone, rog phone | 0.015 | Asus | zenfone, asus zenfone, rog phone
Lenovo | леново, motorola lenovo, lenovo phab | 0.012 | Lenovo | lenovo phab
ZTE | зэт тэ э, зте, zte axon, нубия, nubia, zte nubia | 0.012 | ZTE | zte axon, nubia, zte nubia
Nothing | nothing phone, ноутинг, nothing phone 1, наткинг, ничто | 0.008 | Nothing | nothing phone
Fairphone | фэйрфон, фейрфон, fair phone | 0.004 | Fairphone | fair phone
Meizu | мейзу, мейзу phone, meizu mx | 0.012 | Meizu | meizu mx
Tecno | текно, tecno mobile, techno | 0.006 | Tecno | tecno mobile
Infinix | инфиникс, infinix mobile | 0.006 | Infinix | infinix mobile
itel | ител, itel mobile, айтел | 0.003 | itel | itel mobile
Poco | поко, pocophone, покофон | 0.008 | Poco | pocophone
Alcatel | алкатель, alcatel one touch, alcatel onetouch, one touch | 0.01 | Alcatel | alcatel one touch
Sharp | шарп, sharp aquos, aquos, аквос | 0.005 | Sharp | sharp aquos, aquos
Panasonic | панасоник, panasonic eluga, eluga | 0.004 | Panasonic | panasonic eluga
Fujitsu | фуджитсу, фудзицу, fujitsu arrows, arrows | 0.002 | Fujitsu | fujitsu arrows
Kyocera | киосера, кёсера, kyocera dura, кьосера, kyocera torque | 0.003 | Kyocera | kyocera dura
Micromax | микромакс, micromax mobile | 0.004 | Micromax | micromax mobile
Lava | лава, lava mobile, lava international | 0.002 | Lava | lava mobile
Gionee | джионе, gionee elife, гионе | 0.002 | Gionee | gionee elife
Coolpad | кулпад, coolpad mobile | 0.002 | Coolpad | coolpad mobile
TCL | тиси эл, tcl mobile, tcl phone, tcl 10 | 0.004 | TCL | tcl mobile, tcl phone
Wiko | вико, wiko mobile | 0.002 | Wiko | wiko mobile
Archos | аркос, archos phone | 0.001 | Archos | archos phone
Palm | палм, palm pre, palm treo, treo, трео, palm pixi, pre | 0.012 | Palm | palm pre, treo, palm treo, palm pixi
Siemens | сименс, siemens mobile, siemens s65, siemens a35, benq-siemens, benq siemens, сименс мобайл | 0.02 | Siemens | siemens mobile, benq-siemens
Sagem | саджем, сагем, sagem mobile | 0.002 | Sagem | sagem mobile
Sony Ericsson | сони эрикссон, сони эриксон, sony ericsson walkman, sonyericsson, sony ericsson k750, эрикссон, ericsson, k750 | 0.03 | Sony Ericsson | sonyericsson, sony ericsson walkman, ericsson
Philips | филипс, philips mobile, philips xenium, xenium, ксениум | 0.006 | Philips | philips mobile, philips xenium, xenium
Sendo | сендо, sendo mobile | 0.0008 | Sendo | sendo mobile
Vertu | верту, vertu constellation, vertu luxury phone | 0.008 | Vertu | vertu constellation
Nextbit | некстбит, nextbit robin, robin | 0.0008 | Nextbit | nextbit robin
Essential | essential phone, эссеншиал, essential products, essential ph-1 | 0.0012 | Essential Phone | essential, essential products
Razer Phone | razer, рейзер, рейзер фон, razer phone 2 | 0.0015 | Razer Phone | razer, razer phone 2
Caterpillar | cat phones, cat s60, cat s62, cat, кэт, кат, caterpillar phones, bullitt, cat s | 0.004 | Cat | caterpillar, cat phones, cat s60
Doogee | дуги, дуджи, doogee mobile | 0.002 | Doogee | doogee mobile
Ulefone | улефон, ulefone mobile | 0.0015 | Ulefone | ulefone mobile
Blackview | блэквью, блэк вью, blackview mobile | 0.0015 | Blackview | blackview mobile
Oukitel | укитель, oukitel mobile | 0.001 | Oukitel | oukitel mobile
Umidigi | умидиджи, umidigi mobile | 0.001 | Umidigi | umidigi mobile
Cubot | кубот, cubot mobile | 0.0012 | Cubot | cubot mobile
Elephone | элефон, elephone mobile | 0.0008 | Elephone | elephone mobile
Leagoo | лигу, leagoo mobile | 0.0006 | Leagoo | leagoo mobile
Highscreen | хайскрин, highscreen mobile, high screen | 0.004 | Highscreen | highscreen mobile, high screen
Explay | эксплей, explay mobile | 0.002 | Explay | explay mobile
Fly | флай, fly mobile, fly phone | 0.006 | Fly | fly mobile, fly phone
teXet | текст, texet, texet mobile, тексет | 0.004 | teXet | texet mobile
BQ | бикью, bq mobile, bq aquaris | 0.004 | BQ | bq mobile, bq aquaris
DEXP | дексп, dexp mobile, декс п | 0.004 | DEXP | dexp mobile
YotaPhone | yota, йота, йотафон, yota phone, йота фон, yotaphone, ёта, ётафон | 0.0012 | YotaPhone | yota, yota phone, yotaphone
Jolla | джолла, jolla phone, sailfish phone | 0.002 | Jolla | jolla phone
Amazon Fire Phone | fire phone, фаер фон, фаерфон, amazon phone, amazon fire | 0.006 | Amazon Fire Phone | fire phone, amazon phone
Danger Sidekick | sidekick, сайдкик, hiptop, t-mobile sidekick, danger hiptop, danger | 0.003 | Danger Sidekick | sidekick, hiptop, t-mobile sidekick
Neonode | неонод, neonode n2, neonode phone | 0.0008 | Neonode | neonode n2
Openmoko | опенмоко, openmoko freerunner, freerunner | 0.0008 | Openmoko | openmoko freerunner, freerunner
Pantech | пантех, pantech mobile | 0.001 | Pantech | pantech mobile
Sanyo | санио, sanyo mobile, sanyo phone | 0.0015 | Sanyo | sanyo mobile
Casio G'zOne | casio, касио, g'zone, gzone, casio gzone | 0.0015 | Casio G'zOne | casio, gzone
NEC | нек, nec mobile, nec phone | 0.0015 | NEC | nec mobile
Hisense | хайсенс, hisense mobile, hisense phone | 0.003 | Hisense | hisense mobile
Gigaset | гигасет, gigaset mobile | 0.0006 | Gigaset | gigaset mobile
Light Phone | лайт фон, light phone ii, light phone 2 | 0.0006 | Light Phone | light phone ii
Punkt | панкт, punkt mp02, punkt phone | 0.0005 | Punkt | punkt mp02
Librem | librem 5, purism, пуризм, либрем | 0.0012 | Librem 5 | librem, purism
PinePhone | pine phone, пайнфон, pine64, pinephone pro | 0.0012 | PinePhone | pine phone, pine64
Volla | воля, volla phone, volla phone x | 0.0004 | Volla | volla phone
Ericsson | | 0.0003 |
Siemens Mobile | | 0.0003 |
"""
R5 = "\n".join(l for l in R5.split("\n") if l.count("|") >= 4)
ROWS5 = (
    [("android", "это операционная система, а не бренд телефонов", "an operating system, not a phone brand"),
     ("ios", "это операционная система, а не бренд телефонов", "an operating system, not a phone brand"),
     ("windows phone", "это операционная система, а не бренд телефонов", "an operating system, not a phone brand"),
     ("qualcomm", "это производитель чипов, а не телефонов", "a chip maker, not a phone maker"),
     ("mediatek", "это производитель чипов, а не телефонов", "a chip maker, not a phone maker"),
     ("мтс", "это оператор связи, а не производитель телефонов", "mts", "a carrier, not a phone maker"),
     ("билайн", "это оператор связи, а не производитель телефонов", "beeline", "a carrier, not a phone maker"),
     ("телефон", "нужно назвать конкретный бренд", "phone", "name a specific brand"),
     ("смартфон", "нужно назвать конкретный бренд", "smartphone", "name a specific brand")]
)

# ---------------- i9r6 computer, processor or calculator made in the USSR or Russia ----------------
# Golden: en.wikipedia.org/wiki/Setun (read 2026-12-31): "the first modern ternary computer"; developed at Moscow State
# University in 1958 by Nikolay Brusentsov and Sergei Sobolev; manufactured at the Kazan Mathematical plant 1959-1965;
# "Only 50 Setun computers have been manufactured."
R6 = """
БЭСМ-6 | бэсм 6, бэсм, besm, besm-6, besm 6, бэсм-1, бэсм-2, бэсм-4, бэсм6 | 0.26 | BESM-6 | besm, besm 6, besm-1, besm-2
Эльбрус | elbrus, эльбрус-1, эльбрус-2, эльбрус-3, эльбрус-8с, эльбрус-2000, эльбрус-4с, эльбрус 8с, эльбрус-8св, мцст-r500, мцст, mcst, elbrus-8s, мвк эльбрус, эльбрус 2 | 0.2 | Elbrus | elbrus-1, elbrus-2, elbrus-8s, mcst, elbrus-2000
Электроника МК-61 | мк-61, мк 61, mk-61, mk 61, электроника мк 61, мк61 | 0.07 | Elektronika MK-61 | mk-61, mk 61
Электроника Б3-34 | б3-34, б3 34, b3-34, электроника б3 34, б3-21, электроника б3-21, b3-21 | 0.04 | Elektronika B3-34 | b3-34, b3 34, b3-21
Электроника МК-52 | мк-52, мк 52, mk-52, mk 52 | 0.015 | Elektronika MK-52 | mk-52, mk 52
Электроника МК-54 | мк-54, мк 54, mk-54, mk 54, мк-56, электроника мк-56 | 0.008 | Elektronika MK-54 | mk-54, mk 54, mk-56
Электроника МК-85 | мк-85, мк 85, mk-85, mk 85 | 0.006 | Elektronika MK-85 | mk-85, mk 85
Электроника МК-90 | мк-90, мк 90, mk-90, mk 90 | 0.002 | Elektronika MK-90 | mk-90, mk 90
БК-0010 | бк 0010, бк-0010, электроника бк-0010, bk-0010, bk 0010, бк0010, бк-0011, бк 0011, bk-0011, электроника бк-0011, бк | 0.05 | BK-0010 | bk-0010, bk 0010, bk-0011, электроника бк
Электроника 60 | elektronika 60, э-60, мс 1201, мс-1201, мс1201, электроника мс 1201, электроника нц | 0.02 | Elektronika 60 | ms-1201
Искра | iskra, искра-1030, iskra 1030, искра 1030, искра 226, iskra 226, искра-226, искра 1256, iskra 1256 | 0.025 | Iskra | iskra 1030, iskra 226
Агат | agat, агат-7, агат-9, агат 7, агат 9, agat-7, agat-9 | 0.02 | Agat | agat-7, agat-9
Корвет | korvet, корвет пк 8020, пк 8020, пк-8020, korvet pk 8020 | 0.015 | Korvet | korvet pk 8020
Радио-86РК | радио 86рк, радио-86 рк, радио 86 рк, радио-86, радио86рк, radio-86rk, radio 86rk, радио-86рк, радио 86, радио-86рк радиолюбитель | 0.02 | Radio-86RK | radio 86rk, radio-86rk
Микроша | microsha, микроша пк, микроша микро-80 | 0.004 | Mikrosha | microsha
Микро-80 | микро 80, micro-80, micro 80, микро80 | 0.003 | Micro-80 | micro 80
Орион-128 | орион 128, orion-128, orion 128, орион128, орион | 0.012 | Orion-128 | orion 128, orion-128
Специалист | spetsialist, specialist, радиолюбительский специалист | 0.01 | Specialist | spetsialist
Вектор-06Ц | вектор 06ц, vector-06c, vector 06c, вектор-06, вектор 06, vector-06 | 0.012 | Vector-06C | vector-06c, vector 06c, vector-06
Партнёр 01.01 | партнер 01.01, партнёр, партнер, partner 01.01, partner | 0.003 | Partner 01.01 | partner
Апогей БК-01 | апогей бк-01, апогей, апогей бк 01, apogee bk-01, apogee, апогей-бк-01 | 0.003 | Apogee BK-01 | apogee, apogee bk 01
Поиск | poisk, электроника поиск, поиск пк, поиск-1, poisk-1 | 0.004 | Poisk | poisk-1
ДВК | dvk, электроника двк, двк-1, двк-2, двк-3, двк 2, двк 3, dvk-2, dvk-3, электроника двк-2 | 0.02 | DVK | dvk-1, dvk-2, dvk-3, elektronika dvk
УКНЦ | ukntz, ukncs, электроника мс 0511, мс 0511, мс-0511, электроника ук-нц, ук-нц, укнц | 0.008 | UKNC | ukncs, ukntz, elektronika ms 0511
Урал | ural, урал-1, урал-2, урал-4, урал-11, урал-16, ural-1, ural-2, урал эвм | 0.04 | Ural | ural-1, ural-2, ural-11
Минск | minsk, минск-1, минск-2, минск-22, минск-32, minsk-1, minsk-22, minsk-32, минск 32 | 0.05 | Minsk | minsk-1, minsk-22, minsk-32
Мир | mir, мир-1, мир-2, мир-3, mir-1, mir-2, мир эвм, вычислительная машина мир | 0.012 | MIR | mir-1, mir-2, mir-3
Наири | nairi, наири-2, наири-3, nairi-2, наири эвм | 0.012 | Nairi | nairi-2, nairi-3
Днепр | dnepr, днепр-2, днепр-1, dnepr-2, dnepr-1, днепр эвм | 0.015 | Dnepr | dnepr-1, dnepr-2
МЭСМ | mesm, малая электронная счетная машина, малая электронная счётная машина, мэсм-1 | 0.04 | MESM | mesm-1, small electronic calculating machine
Стрела | strela, эвм стрела, стрела эвм, strela computer | 0.02 | Strela | strela computer
М-20 | m-20, м 20, m 20, м20 | 0.008 | M-20 | m-20, m 20
М-1 | m-1, м 1, m 1, м1 | 0.002 | M-1 | m-1, m 1
Киев | kiev, эвм киев, киев эвм, kiev computer | 0.008 | Kiev | kiev computer
Проминь | promin, промінь, проминь-м, promin-m, промiнь | 0.006 | Promin | promin-m
Сетунь | setun, сетунь-70, setun-70, троичная эвм сетунь, троичный компьютер сетунь | 0.0012 | Setun | setun-70, setun ternary computer
ЕС ЭВМ | ес эвм, ес-1020, ес-1022, ес-1035, ес-1045, ес-1060, ес 1020, ес 1045, ес-1840, ес 1840, ес-1841, ес эвм единая система, unified system, ес-1066, es evm, es computers, ес-1061 | 0.07 | ES EVM | es computers, unified system, es-1020, es-1840
СМ ЭВМ | см эвм, см-1, см-2, см-3, см-4, см-1420, см 1420, см-1210, sm evm, см 4, см-1600, малая эвм, сэм эвм | 0.025 | SM EVM | sm evm, sm-4, sm-1420
Байкал | baikal, baikal-t1, байкал-т1, байкал-м, baikal-m, байкал-s, baikal-s, baikal electronics, байкал электроникс | 0.06 | Baikal | baikal-t1, baikal-m, baikal electronics
НейроМатрикс | neuromatrix, nm6403, nm6407, nm6408, нм6403, нейроматрикс nm, нейрочип | 0.003 | NeuroMatrix | nm6403, nm6407
Комдив | komdiv, комдив-64, komdiv-64, комдив 64, ниииси комдив, 1890вм, ниииси, niisi | 0.008 | Komdiv | komdiv-64, 1890vm
Скиф | skif, скиф-к, скиф к, скиф-гридин, skif-k, skif k, суперкомпьютер скиф | 0.006 | SKIF | skif-k, skif k
Ломоносов | lomonosov, суперкомпьютер ломоносов, ломоносов-2, lomonosov-2, мгу ломоносов | 0.012 | Lomonosov | lomonosov-2, lomonosov supercomputer
КР580ВМ80А | кр580, кр580вм80, 580вм80, кр 580, кр580ик80, к580ик80, 580ик80, kr580, kr580vm80a, 580 vm80 | 0.012 | KR580VM80A | kr580, kr580ik80, 580ik80
К1810ВМ86 | к1810, кр1810вм86, 1810вм86, к1810 вм86, k1810vm86, 1810vm86, кр1810 | 0.003 | K1810VM86 | k1810, 1810vm86
К1801ВМ1 | к1801, 1801вм1, к1801вм2, к1801 вм1, 1801вм2, k1801vm1, k1801vm2, 1801 | 0.004 | K1801VM1 | k1801, k1801vm2
М-10 | м 10, m-10, m 10, м10 | 0.0008 | M-10 | m 10
Эльбрус Б | | 0.0003 |
"""
R6 = "\n".join(l for l in R6.split("\n") if l.count("|") >= 4)
ROWS6 = (
    [("зенит", "это бренд камер, а не компьютер", "zenit", "a camera brand, not a computer"),
     ("ibm", "это американская компания, а не советская или российская", "an American company, not a Soviet or Russian one"),
     ("sinclair", "это британский компьютер, а не советский", "a British computer, not a Soviet one"),
     ("zx spectrum", "это британский компьютер, а не советский", "a British computer, not a Soviet one"),
     ("commodore", "это американский компьютер, а не советский", "an American computer, not a Soviet one"),
     ("тетрис", "это игра, а не компьютер", "tetris", "a game, not a computer"),
     ("компьютер", "нужно назвать конкретную модель", "computer", "name a specific model"),
     ("калькулятор", "нужно назвать конкретную модель", "calculator", "name a specific model"),
     ("эвм", "нужно назвать конкретную модель", "evm", "name a specific model")]
)

# ---------------- i9r7 programmer slang ----------------
# Golden: en.wikipedia.org/wiki/Heisenbug (read 2026-12-31): "a software bug that seems to disappear or alter its behavior
# when one attempts to study it"; a pun on the Heisenberg uncertainty principle; earliest known appearance in a 1983 ACM
# proceedings; Jim Gray used the term in 1985.
R7 = """
Костыль | kludge, kluge, костыли, костылить, костылик, workaround, hack, хак, колхоз, колхозить | 0.4 | Kludge | kluge, hack, workaround, crutch
Велосипед | изобретать велосипед, изобретение велосипеда, reinventing the wheel, reinvent the wheel, велик, велосипедить, свой велосипед | 0.1 | Reinventing the wheel | reinvent the wheel, wheel reinvention
Легаси | legacy, легаси код, legacy code, унаследованный код, легасишный | 0.07 | Legacy code | legacy
Говнокод | быдлокод, shitcode, shit code, плохой код, говнокодить, говнокодер | 0.07 | Shitcode | bad code, crap code
Спагетти-код | spaghetti code, макароны, макаронный код, лапша, лапшакод, spaghetti, спагетти | 0.06 | Spaghetti code | spaghetti
Фича | feature, фиче, фичи, фичер, это не баг это фича, not a bug but a feature, it's not a bug it's a feature | 0.05 | Feature | its not a bug its a feature
Баг | bug, баги, багфикс, бага, багованный, глюк, глюки, глючить | 0.07 | Bug | bugs, glitch
Деплой | deploy, деплоить, задеплоить, задеплоил, деплоим, раскатить, выкатить, раскатка, выкатка | 0.05 | Deploy | deploy to prod, ship it, roll out
Прод | prod, production, продакшн, продакшен, на проде, в проде | 0.04 | Prod | production
Копипаст | copy paste, copypaste, копипаста, copy-paste, копипастить, копипастер, стековерфлоу копипаста, copy paste programming | 0.045 | Copy paste | copypaste, copy-paste programming
Джун | junior, джуниор, джуны, junior developer | 0.035 | Junior | jun, junior developer
Мидл | middle, мидл разработчик, middle developer, миддл | 0.025 | Middle | mid, mid-level, middle developer
Сеньор | senior, синьор, сеньор-помидор, сеньор помидор, senior developer | 0.035 | Senior | senior developer, sr
Тимлид | team lead, тим лид, tech lead, тимлидер, лид | 0.02 | Team lead | tech lead, tl
Хотфикс | hotfix, hot fix, хот фикс, срочный фикс | 0.02 | Hotfix | hot fix
Мёрж | merge, мерж, мержить, смержить, мёржить, мержи, смерджить, мердж | 0.025 | Merge | merging
Пушить | push, пуш, запушить, пушнуть, git push, пушить в мастер, force push, форс пуш, пушим | 0.03 | Push | git push, force push
Коммитить | commit, коммит, закоммитить, комитить, комитим, коммитим, закоммитил | 0.02 | Commit | git commit
Форкнуть | fork, форк, форкать, форкнул | 0.01 | Fork | forking
Хардкод | hardcode, hard code, хардкодить, захардкодить, магические числа, magic numbers, magic number, магическое число | 0.025 | Hardcode | hard code, magic number
Юзер | user, пользователь, юзеры, лузер, luser, l-user, users | 0.025 | User | luser, end user
Ламер | lamer, нуб, noob, n00b, newbie, ньюби, чайник | 0.02 | Noob | lamer, newbie, n00b
Прогер | погромист, программист, програмист, кодер, coder, кодер программист, кодить, кодим, кодинг | 0.02 | Coder | programmer
Кодовая обезьяна | code monkey, кодомакака, кодер обезьяна, кодомартышка, обезьяна кода | 0.01 | Code monkey | codemonkey
Фрилансер | freelancer, фриланс, фрилансер разработчик | 0.0005 | Freelancer |
Вкатун | вкатываться, вкат, вкатиться, вкатунчик | 0.003 | Vkatun | vkatyvatsya
Рубберданк | | 0.0003 |
Утёнок | rubber duck, резиновая уточка, rubber duck debugging, утка, уточка, отладка уточкой, рубберданкинг, резиновый утёнок, резиновая утка | 0.02 | Rubber duck debugging | rubber duck, rubber ducking, rubber duck method
Yak shaving | бритьё яка, брить яка, бритьё яков, yak shave, yak, як, ячье бритьё | 0.008 | Yak shaving | yak shave, yak
Bikeshedding | байкшединг, bike shedding, bikeshed, закон тривиальности, закон тривиальности паркинсона, парадокс велосипедного сарая, велосипедный сарай | 0.008 | Bikeshedding | bike shedding, bikeshed
Bit rot | битрот, гниение кода, гниение битов, software rot, bitrot, код гниёт, software decay | 0.006 | Bit rot | bitrot, software rot
Code smell | запах кода, запахи кода, code smells, кодсмелл, кодовый запах | 0.015 | Code smell | code smells
Bus factor | автобусный фактор, bus factor фактор, truck factor, фактор автобуса, фактор грузовика, lottery factor | 0.01 | Bus factor | truck factor, lottery factor
Технический долг | technical debt, tech debt, техдолг, технодолг, тех долг, тех. долг | 0.03 | Technical debt | tech debt
Бойлерплейт | boilerplate, шаблонный код, boilerplate code, бойлерплэйт, бойлерплэйт код | 0.01 | Boilerplate | boilerplate code
Карго-культ | cargo cult, cargo cult programming, карго культ, карго-культ программирование, карго культ программирование | 0.008 | Cargo cult | cargo cult programming
Works on my machine | у меня работает, у меня на машине работает, у меня всё работает, works on my machine, на моей машине работает, work on my machine, wfm, у меня работает ппц | 0.06 | Works on my machine | it works on my machine, wfm
Foobar | foo, bar, фубар, фу, foo bar, foo-bar, fubar, фу бар | 0.04 | Foobar | foo, bar, fubar, foo bar
RTFM | rtfm, читай мануал, rtfm читай, прочти инструкцию, read the f manual, read the manual, rtfm мануал, рфтм, ртфм | 0.025 | RTFM | read the manual, read the f manual
LGTM | лгтм, looks good to me, лгтм выглядит хорошо, выглядит хорошо, lgtm апрув | 0.015 | LGTM | looks good to me
WONTFIX | wontfix, не буду чинить, wont fix, wont-fix, wontfix статус, won't fix | 0.006 | WONTFIX | wont fix, won't fix
Cruft | крафт, cruft код, кратф, устаревший код, мусорный код | 0.002 | Cruft | cruft code
Zombie process | зомби, зомби процесс, зомби-процесс, процесс-зомби, процесс зомби, zombie, зомби процессы | 0.012 | Zombie process | zombie, zombies
Dogfooding | догфудинг, eat your own dog food, есть свой собачий корм, питаться своим кормом, dog fooding, едим собственный корм | 0.005 | Dogfooding | dog fooding, eat your own dog food
Scope creep | скоуп крип, расползание требований, расползание скоупа, feature creep, фичекрип, разрастание требований, scope creeping | 0.008 | Scope creep | feature creep
Vaporware | вейпорвейр, воздушное ПО, vapourware, вапорвейр, ненаписанное по | 0.004 | Vaporware | vapourware
Bloatware | блоатвейр, раздутое по, bloatware по, блоат, bloat, бловатвар | 0.006 | Bloatware | bloat
Greenfield | гринфилд, зелёное поле, greenfield проект, проект с нуля, greenfield project | 0.003 | Greenfield | greenfield project
Brownfield | браунфилд, brownfield проект, brownfield project, коричневое поле | 0.002 | Brownfield | brownfield project
Монкипатч | monkey patch, monkeypatch, monkey patching, манки патч, манкипатч, обезьяний патч, monkey-patch | 0.01 | Monkey patch | monkeypatch, monkey patching
Ninja | ниндзя, rockstar, рокстар, гуру, guru, мастер, ninja developer, rockstar developer | 0.01 | Ninja | rockstar, guru, ninja developer
10x developer | 10x разработчик, 10x dev, 10х разработчик, десять иксов, 10x программист, 10х разработчик | 0.012 | 10x developer | 10x engineer, 10x dev
Heisenbug | гейзенбаг, хайзенбаг, гейзенбуг, гейзенберг баг, heisenberg bug, баг гейзенберга | 0.0012 | Heisenbug | heisenberg bug
Bohrbug | борбаг, bor bug, бор баг, борбуг, bohr bug | 0.0006 | Bohrbug | bohr bug
Mandelbug | мандельбаг, mandel bug, мандельбуг | 0.0005 | Mandelbug | mandel bug
Schrödinbug | шрёдинбаг, шредингбаг, schrodinbug, шрёдингербаг, schroedinbug, шредингер баг, шрёдингер баг | 0.0005 | Schrödinbug | schrodinbug, schroedinbug
Hello World | хелло ворлд, привет мир, hello world программа, hello, world, хеллоуворлд, хелловорлд, хелло, хелоуворлд | 0.03 | Hello World | hello, hello world program
Пуллреквест | pull request, pr, пулл реквест, пулреквест, пиар, пр, пулл-реквест, пул реквест, мердж реквест, merge request, mr | 0.025 | Pull request | pr, merge request, mr
Лаги | lag, лагать, лагает, лагнуло, лаг, подлагивать, лагали | 0.02 | Lag | lags, laggy
Упало | упал, падает, лежит, всё лежит, лёг, лег, лёг сервер, лежит прод, упал прод, прод лёг, упал сервер, отвалилось, отвалился | 0.04 | Down | it's down, went down, crashed, is down
Фиксить | fix, фикс, пофиксить, исправить, зафиксить, починить, пофикшено, фиксим | 0.02 | Fix | fix it, patch
Дебажить | debug, дебаг, отладка, дебаггинг, дебажим, дебагить, отладить, дебагер, дебаггер | 0.03 | Debug | debugging, debugger
Тестить | тестировать, тест, потестить, оттестить, тестируем, тестим | 0.01 | Test | testing, test it
Рефакторить | refactor, рефакторинг, зарефакторить, отрефакторить, рефакторим, рефактор | 0.02 | Refactor | refactoring
Хакер | hacker, хацкер, хакир, хакеры, хацкеры, xakep | 0.015 | Hacker | hackers, haxor
Сисадмин | sysadmin, админ, sysadm, сисадмины, системный администратор, системщик, админ сервера, сис админ | 0.02 | Sysadmin | admin, sys admin
Васян | васян-кодер, васян кодер, васянство, васянить, васянский код, васянский | 0.006 | Vasyan | vasyan coder
"""
R7 = "\n".join(l for l in R7.split("\n") if l.count("|") >= 4)
ROWS7 = (
    [("программирование", "это название занятия, а не жаргонное слово", "programming", "the name of an activity, not a slang word"),
     ("алгоритм", "это обычный термин, а не жаргон", "algorithm", "an ordinary term, not slang"),
     ("функция", "это обычный термин, а не жаргон", "function", "an ordinary term, not slang"),
     ("переменная", "это обычный термин, а не жаргон", "variable", "an ordinary term, not slang"),
     ("жаргон", "нужно назвать конкретное слово", "slang", "name a specific word"),
     ("сленг", "нужно назвать конкретное слово", "name a specific word"),
     ("слово", "нужно назвать конкретное слово", "word", "name a specific word")]
)

rare = [
    P("i9r1", "Назовите HTML-тег", "Любой версии, в том числе устаревший, как div",
      "Name an HTML tag", "Any version, obsolete ones too, like div",
      ["тег", "html тег", "элемент"], ["tag", "html tag", "element", "the"], R1, ROWS1,
      "Засчитывать теги (элементы) HTML любой версии, в том числе устаревшие (center, font, marquee). Теги h1-h6 считаются одним ответом. Атрибуты (class, href), CSS-свойства, названия языков и библиотек и общее слово «тег» не засчитывать.",
      "Count HTML tags (elements) of any version, including obsolete ones (center, font, marquee). The tags h1-h6 are one answer. Attributes (class, href), CSS properties, names of languages and libraries and the bare word tag do not count.",
      ("blink", "мигающий текст придумал не стандарт: по рассказу Лу Монтулли, после шутки в баре о мигающем тексте один из инженеров ушёл за полночь в офис и за ночь реализовал тег blink",
       "blinking text was not planned by a standard: by Lou Montulli's account, after a joke at a bar about blinking text, one of the engineers went to the office past midnight and implemented the blink tag overnight")),
    P("i9r2", "Назовите эзотерический язык программирования", "Сделанный в шутку или ради вызова, как Brainfuck",
      "Name an esoteric programming language", "Made as a joke or a challenge, like Brainfuck",
      ["язык", "язык программирования", "эзотерический язык"], ["language", "programming language", "esoteric", "the", "a"], R2, ROWS2,
      "Засчитывать эзотерические языки программирования, придуманные в шутку, для головоломки или ради минимализма (Brainfuck, Whitespace, LOLCODE, Piet, Malbolge). Языки для игры в гольф по коду (GolfScript, Jelly) тоже принимаются. Обычные языки (Python, Perl) и диалекты одного языка считаются одним ответом.",
      "Count esoteric programming languages made as a joke, a puzzle or for minimalism (Brainfuck, Whitespace, LOLCODE, Piet, Malbolge). Code golf languages (GolfScript, Jelly) are accepted too. Ordinary languages (Python, Perl) do not count, and dialects of one language are one answer.",
      ("Malbolge", "её назвали по восьмому кругу ада из «Ада» Данте и придумали в 1998 году, чтобы на ней было почти невозможно писать; первую программу удалось получить лишь через два года",
       "it is named after the eighth circle of hell in Dante's Inferno and was invented in 1998 to be almost impossible to program in; the first program took two years to appear")),
    P("i9r3", "Назовите задачу обработки естественного языка", "Как анализ тональности",
      "Name a natural language processing task", "Like sentiment analysis",
      ["задача", "nlp задача", "задача nlp"], ["task", "nlp task", "the", "a"], R3, ROWS3,
      "Засчитывать задачи обработки естественного языка (NLP) и родственные задачи по речи: анализ тональности, перевод, поиск именованных сущностей, классификация, суммаризация, вопросы-ответы. Одна задача под разными названиями (NER и поиск именованных сущностей) считается одним ответом. Названия моделей (BERT, GPT), библиотек (spaCy), архитектур и общие слова («задача», «NLP») не засчитывать.",
      "Count natural language processing (NLP) tasks and related speech tasks: sentiment analysis, translation, named entity recognition, classification, summarization, question answering. One task under different names (NER and named entity recognition) is one answer. Names of models (BERT, GPT), libraries (spaCy), architectures and generic words (task, NLP) do not count.",
      ("Определение смысла слова", "Уоррен Уивер впервые поставил эту задачу в вычислительном виде в записке 1949 года о машинном переводе: как понять, какое из значений слова имеется в виду",
       "Warren Weaver first posed it in a computational form in his 1949 memorandum on translation: how to tell which meaning of a word is meant")),
    P("i9r4", "Назовите формат файла для хранения данных", "Таблиц, логов или датасетов, как CSV",
      "Name a file format for storing data", "Tables, logs or datasets, like CSV",
      ["формат", "формат файла", "файл"], ["format", "file format", "file", "the", "a"], R4, ROWS4,
      "Засчитывать форматы файлов и хранилищ, в которых лежат данные: таблицы, логи, датасеты и сериализованные объекты (CSV, JSON, Parquet, HDF5, Pickle). Версии одного формата (XLS и XLSX; HDF и HDF5) считаются одним ответом. Форматы изображений, звука и документов, СУБД как программы и общее слово «формат» не засчитывать.",
      "Count file formats and storage formats that hold data: tables, logs, datasets and serialized objects (CSV, JSON, Parquet, HDF5, Pickle). Versions of one format (XLS and XLSX; HDF and HDF5) are one answer. Image, audio and document formats, databases as programs and the bare word format do not count.",
      ("Avro", "он появился в проекте Hadoop фонда Apache, а на первом логотипе был самолёт британской фирмы Avro",
       "it was developed within Apache's Hadoop project, and its original logo was an aircraft of the British firm Avro")),
    P("i9r5", "Назовите бренд смартфонов", "Живой или закрытый, как Nokia",
      "Name a smartphone brand", "Alive or gone, like Nokia",
      ["бренд", "бренд смартфонов", "телефон"], ["brand", "phone", "smartphone", "the", "a"], R5, ROWS5,
      "Засчитывать бренды смартфонов и телефонов, действующие и закрытые (Samsung, Nokia, BlackBerry). Серии и модели одного бренда (Galaxy, iPhone, Redmi) считаются одним ответом с производителем. Операционные системы, производители чипов, операторы связи и общие слова («телефон») не засчитывать.",
      "Count smartphone and phone brands, alive and gone (Samsung, Nokia, BlackBerry). Series and models of one brand (Galaxy, iPhone, Redmi) are one answer with the maker. Operating systems, chip makers, carriers and generic words (phone) do not count.",
      ("YotaPhone", "российский смартфон с двумя экранами: обычным спереди и электронными чернилами на задней панели; впервые его показали в декабре 2012 года",
       "a Russian smartphone with two screens: a regular one on the front and an e-ink one on the back; it was first shown in December 2012")),
    P("i9r6", "Назовите компьютер, процессор или калькулятор советского или российского производства", "Как БЭСМ или Эльбрус",
      "Name a computer, processor or calculator made in the USSR or Russia", "Like BESM or Elbrus",
      ["компьютер", "процессор", "калькулятор", "эвм"], ["computer", "processor", "calculator", "the", "a"], R6, ROWS6,
      "Засчитывать компьютеры (ЭВМ), процессоры и калькуляторы, разработанные в СССР или России: БЭСМ, Эльбрус, МК-61, БК-0010. Семейства и модели одной линейки (БЭСМ-2 и БЭСМ-6) считаются одним ответом. Иностранные компьютеры, клоны зарубежных компьютеров без собственного названия и общие слова («компьютер») не засчитывать.",
      "Count computers (EVM), processors and calculators designed in the USSR or Russia: BESM, Elbrus, MK-61, BK-0010. Families and models of one line (BESM-2 and BESM-6) are one answer. Foreign computers, clones of foreign computers without a name of their own and generic words (computer) do not count.",
      ("Сетунь", "первый современный троичный компьютер: его в 1958 году создали в МГУ, а выпущено было всего 50 машин",
       "the first modern ternary computer: it was built at Moscow State University in 1958, and only 50 machines were made")),
    P("i9r7", "Назовите слово из программистского жаргона", "На русском или английском, как костыль",
      "Name a piece of programmer slang", "English or Russian, like kludge",
      ["жаргон", "сленг", "слово"], ["slang", "word", "term", "the", "a"], R7, ROWS7,
      "Засчитывать жаргонные слова и выражения программистов на русском и английском: костыль, баг, legacy, spaghetti code, rubber duck debugging. Одно слово в разных формах и языках (костыль и kludge; мерж и merge) считается одним ответом. Обычные термины (функция, алгоритм) и общие слова («жаргон») не засчитывать.",
      "Count programmer slang words and expressions in Russian and English: kludge, bug, legacy, spaghetti code, rubber duck debugging. One word in different forms and languages (костыль and kludge; мерж and merge) is one answer. Ordinary terms (function, algorithm) and generic words (slang) do not count.",
      ("Heisenbug", "так называют ошибку, которая исчезает или меняет поведение, стоит начать её изучать; название играет на принципе неопределённости Гейзенберга",
       "a bug that disappears or changes behaviour when you try to study it; the name is a pun on Heisenberg's uncertainty principle")),
]

write_day(9, rare, OUT, EN_OUT, "gen_it_day9.py")
