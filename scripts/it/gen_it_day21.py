"""Generate content/it/days/day21.json and content/it/en/day21_en.txt (IT Edition day 21 = 2027-01-21).

Usage (from the project folder):
    python scripts/it/gen_it_day21.py content/it/days/day21.json content/it/en/day21_en.txt
    python scripts/add_en.py content/it/days/day21.json content/it/en/day21_en.txt
    python scripts/it/verify_it_day.py content/it/days/day21.json

Prompts: content/it/candidates_days7-30.json, ids i21r1..i21r7 (r8x spares skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases.
Shares are eyeball estimates (unverified), as in the main game. Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402
from it_util_d18_21 import tune  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i21r1 JavaScript framework or library ----------------
# Golden: en.wikipedia.org/wiki/Backbone.js (read 2026-12-31): "created by Jeremy Ashkenas"; "first released on
# October 13, 2010"; Ashkenas "is also known for developing CoffeeScript and Underscore.js".
R1 = """
React | реакт, react.js, reactjs, реакт js | 0.3 | React | react.js, reactjs
Vue.js | vue, вью, вью js, vuejs, vue js | 0.14 | Vue.js | vue, vuejs, vue js
Angular | ангуляр, angular 2, angular2, ангулар | 0.1 | Angular | angular 2, angular2
jQuery | жквери, джейквери, джи квери, jquery ui | 0.1 | jQuery | jquery ui
Node.js | node, нода, нод js, nodejs, node js, нод | 0.07 | Node.js | node, nodejs, node js
Express | express.js, экспресс, expressjs, экспресс js | 0.05 | Express | express.js, expressjs
Next.js | next, нект, nextjs, некст, некст js | 0.04 | Next.js | next, nextjs
Svelte | свелт, sveltekit, свелт кит | 0.025 | Svelte | sveltekit
Nuxt | nuxt.js, накст, nuxtjs | 0.012 | Nuxt | nuxt.js, nuxtjs
Redux | редакс, redux toolkit | 0.02 | Redux | redux toolkit
Lodash | лодаш, lo-dash | 0.02 | Lodash | lo-dash
Axios | аксиос | 0.012 | Axios |
AngularJS | angular.js, ангулярjs, angular 1, angularjs | 0.025 | AngularJS | angular.js, angular 1
Ember.js | ember, эмбер, emberjs | 0.008 | Ember.js | ember, emberjs
Meteor | meteor.js, метеор, метеор js | 0.008 | Meteor | meteor.js
Preact | препакт | 0.006 | Preact |
Solid.js | solid, солид, solidjs | 0.006 | Solid.js | solid, solidjs
Alpine.js | alpine, альпайн, alpinejs | 0.004 | Alpine.js | alpine, alpinejs
Lit | лит, lit-element, lit element, lithtml, lit-html | 0.003 | Lit | lit-element, lit element, lit-html
Astro | астро | 0.007 | Astro |
Remix | ремикс | 0.007 | Remix |
Gatsby | гэтсби, гатсби | 0.007 | Gatsby |
NestJS | nest.js, нест, nestjs, нест js | 0.015 | NestJS | nest.js, nest
Koa | коа, koa.js | 0.003 | Koa | koa.js
Fastify | фастифай | 0.004 | Fastify |
Hapi | хапи, hapi.js | 0.002 | Hapi | hapi.js
Mithril | митрил, mithril.js | 0.0015 | Mithril | mithril.js
Knockout | knockout.js, нокаут, knockoutjs | 0.004 | Knockout | knockout.js, knockoutjs
D3.js | d3, д3, d3js | 0.015 | D3.js | d3, d3js
Three.js | three, трии js, threejs, три js | 0.012 | Three.js | three, threejs
Moment.js | moment, момент, momentjs | 0.012 | Moment.js | moment, momentjs
Underscore.js | underscore, андерскор, underscorejs | 0.006 | Underscore.js | underscore, underscorejs
Backbone.js | backbone, бэкбон, бекбон, backbonejs | 0.0022 | Backbone.js | backbone, backbonejs
Electron | электрон | 0.012 | Electron |
React Native | реакт нейтив, react-native, рн | 0.02 | React Native | react-native
Ionic | айоник, ionic framework | 0.004 | Ionic | ionic framework
Zepto | зепто, zepto.js | 0.0012 | Zepto | zepto.js
Dojo | дожо, dojo toolkit | 0.0015 | Dojo | dojo toolkit
MooTools | мутулс, moo tools | 0.0025 | MooTools | moo tools
Prototype.js | prototype, прототип, prototypejs | 0.004 | Prototype.js | prototype, prototypejs
YUI | юи, yahoo user interface, yui library | 0.0012 | YUI | yahoo user interface
Ext JS | extjs, ext js, экст js, sencha ext js | 0.0035 | Ext JS | extjs, sencha ext js
Polymer | полимер, polymer.js | 0.003 | Polymer | polymer.js
Stencil | стенсил, stencil.js | 0.0012 | Stencil | stencil.js
Qwik | квик | 0.001 | Qwik |
htmx | эйчтиэмикс, hx | 0.005 | htmx |
Quasar | квазар | 0.0025 | Quasar |
RxJS | rxjs, рх js, reactive extensions | 0.01 | RxJS | rx.js, reactive extensions
MobX | мобикс, mobx | 0.005 | MobX |
Zustand | зустанд | 0.003 | Zustand |
Socket.IO | socket.io, сокет ио, socketio | 0.012 | Socket.IO | socket io, socketio
Chart.js | chart, чарт js, chartjs | 0.01 | Chart.js | chartjs
Cheerio | чирио | 0.002 | Cheerio |
Puppeteer | паппетир | 0.006 | Puppeteer |
Sails.js | sails, сейлс | 0.0015 | Sails.js | sails
AdonisJS | adonis, адонис | 0.0008 | AdonisJS | adonis
Feathers | feathers.js, фезерс | 0.0008 | Feathers | feathers.js
Strapi | страпи | 0.003 | Strapi |
Apollo Client | apollo, аполло | 0.004 | Apollo Client | apollo
Day.js | dayjs, дэйджс | 0.004 | Day.js | dayjs
date-fns | дейт фнс, date fns | 0.004 | date-fns | date fns
Ramda | рамда | 0.002 | Ramda |
Immer | имер | 0.0012 | Immer |
Marko | марко | 0.0003 | Marko |
Inferno | инферно | 0.0008 | Inferno |
Hyperapp | хайперапп | 0.0003 | Hyperapp |
"""
ROWS1 = [
    ("javascript", "это сам язык, а не фреймворк или библиотека", "javascript", "the language itself, not a framework or library"),
    ("typescript", "это язык, а не фреймворк или библиотека", "typescript", "a language, not a framework or library"),
    ("webpack", "это сборщик, а не фреймворк или библиотека", "webpack", "a bundler, not a framework or library"),
    ("npm", "это менеджер пакетов, а не фреймворк", "npm", "a package manager, not a framework"),
    ("bootstrap", "это CSS-фреймворк, а не фреймворк для JavaScript", "bootstrap", "a CSS framework, not a JavaScript one"),
    ("tailwind", "это CSS-фреймворк, а не фреймворк для JavaScript", "tailwind", "a CSS framework, not a JavaScript one"),
    ("django", "это фреймворк для Python, а не для JavaScript", "django", "a Python framework, not a JavaScript one"),
    ("фреймворк", "нужно назвать конкретный фреймворк или библиотеку", "framework", "name a specific framework or library"),
]

# ---------------- i21r2 HTTP request method ----------------
# Golden: en.wikipedia.org/wiki/Hyper_Text_Coffee_Pot_Control_Protocol (read 2026-12-31): RFC 2324 "published on
# 1 April 1998 as an April Fools' Day RFC"; BREW "causes the HTCPCP server to brew coffee"; 418 means teapot.
R2 = """
GET | гет | 0.3 | GET |
POST | пост | 0.25 | POST |
PUT | пут | 0.12 | PUT |
DELETE | делит, делет | 0.1 | DELETE |
PATCH | патч | 0.08 | PATCH |
HEAD | хед | 0.04 | HEAD |
OPTIONS | оптионс | 0.03 | OPTIONS |
CONNECT | коннект | 0.012 | CONNECT |
TRACE | трейс | 0.012 | TRACE |
PROPFIND | профайнд, prop find | 0.01 | PROPFIND | prop find
PROPPATCH | проппатч, prop patch | 0.006 | PROPPATCH | prop patch
MKCOL | мкcol, мкколь, mk col | 0.006 | MKCOL | mk col
COPY | копи | 0.008 | COPY |
MOVE | мув | 0.006 | MOVE |
LOCK | лок | 0.005 | LOCK |
UNLOCK | анлок | 0.004 | UNLOCK |
REPORT | репорт | 0.002 | REPORT |
SEARCH | серч | 0.004 | SEARCH |
QUERY | квери | 0.003 | QUERY |
PURGE | пердж | 0.003 | PURGE |
LINK | линк | 0.003 | LINK |
UNLINK | анлинк | 0.002 | UNLINK |
MKCALENDAR | mk calendar, мкcalendar | 0.0012 | MKCALENDAR | mk calendar
MKACTIVITY | mk activity | 0.0008 | MKACTIVITY | mk activity
CHECKOUT | чекаут | 0.0012 | CHECKOUT |
CHECKIN | чекин | 0.0008 | CHECKIN |
UNCHECKOUT | анчекаут | 0.0004 | UNCHECKOUT |
MERGE | мерж | 0.0015 | MERGE |
VERSION-CONTROL | version control | 0.0008 | VERSION-CONTROL | version control
BASELINE-CONTROL | baseline control | 0.0004 | BASELINE-CONTROL | baseline control
ORDERPATCH | order patch | 0.0004 | ORDERPATCH | order patch
ACL | акл | 0.0012 | ACL |
BIND | бинд | 0.0008 | BIND |
UNBIND | анбинд | 0.0004 | UNBIND |
REBIND | ребинд | 0.0004 | REBIND |
LABEL | лейбл | 0.0004 | LABEL |
UPDATE | апдейт | 0.0012 | UPDATE |
MKWORKSPACE | mk workspace | 0.0003 | MKWORKSPACE | mk workspace
SUBSCRIBE | сабскрайб | 0.0015 | SUBSCRIBE |
NOTIFY | нотифай | 0.0012 | NOTIFY |
M-SEARCH | m search, msearch | 0.0004 | M-SEARCH | m search, msearch
BREW | брю, brew coffee | 0.0022 | BREW | brew coffee
WHEN | вен | 0.0012 | WHEN |
"""
ROWS2 = [
    ("rest", "это архитектурный стиль, а не метод запроса", "rest", "an architectural style, not a request method"),
    ("api", "это интерфейс, а не метод запроса", "api", "an interface, not a request method"),
    ("http", "это протокол, а не метод запроса", "http", "a protocol, not a request method"),
    ("json", "это формат, а не метод запроса", "json", "a format, not a request method"),
    ("ajax", "это технология, а не метод запроса", "ajax", "a technology, not a request method"),
    ("метод", "нужно назвать конкретный метод", "method", "name a specific method"),
    ("fetch", "это функция браузера, а не метод HTTP", "fetch", "a browser function, not an HTTP method"),
]

# ---------------- i21r3 text to numbers for machine learning ----------------
# Golden: en.wikipedia.org/wiki/ELMo (read 2026-12-31): "created by researchers at the Allen Institute for Artificial
# Intelligence", "first released in February 2018", "embeddings from language model" (the article does not
# explain the name itself, and the Russian why avoids guessing it).
R3 = """
word2vec | ворд ту век, ворд2век, word to vec, w2v, вордтувек, word 2 vec | 0.2 | word2vec | word to vec, w2v, word 2 vec
TF-IDF | tf idf, тф идф, тфидф, tfidf, term frequency inverse document frequency | 0.13 | TF-IDF | tf idf, tfidf, term frequency inverse document frequency
Bag of words | мешок слов, bow, bag-of-words, мешок слов bow | 0.1 | Bag of words | bow, bag-of-words
One-hot encoding | one hot, ван хот, one-hot, унитарное кодирование, one hot encoding, ohe, onehot | 0.1 | One-hot encoding | one hot, one-hot, ohe, onehot
BERT | берт, bert embeddings, bert эмбеддинги | 0.07 | BERT | bert embeddings
Tokenization | токенизация, токенизатор, токенайзер, tokenizer, токенайзинг | 0.08 | Tokenization | tokenizer, tokenizing
GloVe | глав, glove embeddings | 0.04 | GloVe | glove embeddings
fastText | фасттекст, fast text, fasttext | 0.03 | fastText | fast text, fasttext
Embeddings | эмбеддинги, эмбеддинг, embedding, векторные представления, векторизация слов, word embeddings | 0.05 | Embeddings | embedding, word embeddings, vector embeddings
BPE | byte pair encoding, бпе, bpe токенизатор, байтпарное кодирование | 0.02 | BPE | byte pair encoding, byte-pair encoding
WordPiece | вордпис, word piece | 0.008 | WordPiece | word piece
SentencePiece | сентенспис, sentence piece | 0.01 | SentencePiece | sentence piece
Label encoding | label encoder, кодирование меток, лейбл энкодинг | 0.02 | Label encoding | label encoder
Ordinal encoding | ordinal encoder, порядковое кодирование | 0.006 | Ordinal encoding | ordinal encoder
ELMo | элмо, elmo embeddings, elmo эмбеддинги | 0.0022 | ELMo | elmo embeddings
doc2vec | док ту век, paragraph vector, paragraph vectors, doc2vec | 0.01 | doc2vec | doc to vec, paragraph vector, paragraph vectors
LSA | латентно-семантический анализ, lsi, lsa латентный | 0.008 | LSA | latent semantic analysis, lsi, latent semantic indexing
Hashing trick | hashing vectorizer, hash vectorizer, хэширование признаков, hashing, feature hashing | 0.006 | Hashing trick | hashing vectorizer, feature hashing
N-grams | n-граммы, ngrams, n граммы, нграммы, биграммы | 0.02 | N-grams | ngrams, bigrams
Count Vectorizer | countvectorizer, count vectorizer, счетный векторайзер | 0.01 | CountVectorizer | count vectorizer
Sentence-BERT | sbert, sentence bert, сбёрт | 0.012 | Sentence-BERT | sbert, sentence bert
OpenAI Embeddings | openai embeddings, text-embedding-ada-002, ada embeddings, text embedding ada | 0.015 | OpenAI Embeddings | openai embedding, text-embedding-ada-002
Universal Sentence Encoder | use, universal sentence encoder, юниверсал сентенс энкодер | 0.004 | Universal Sentence Encoder | use
tiktoken | тиктокен, tik token | 0.007 | tiktoken | tik token
Skip-gram | скипграм, skip gram, skipgram | 0.012 | Skip-gram | skip gram, skipgram
CBOW | cbow модель, continuous bag of words, цбоу | 0.008 | CBOW | continuous bag of words
GPT | gpt эмбеддинги, gpt embeddings, гпт | 0.015 | GPT | gpt embeddings
Unicode | юникод, utf-8, utf8, utf | 0.012 | Unicode | utf-8, utf8, utf
ASCII | аски, аскии | 0.015 | ASCII |
Target encoding | mean encoding, таргет энкодинг, кодирование по среднему, target encoder | 0.004 | Target encoding | mean encoding, target encoder
PPMI | ppmi, positive pointwise mutual information | 0.0012 | PPMI | positive pointwise mutual information
StarSpace | старспейс, star space | 0.0008 | StarSpace | star space
Flair embeddings | flair, флейр | 0.0015 | Flair embeddings | flair
InferSent | инферсент, infer sent | 0.0012 | InferSent | infer sent
SimCSE | симсиэсе, sim cse | 0.0015 | SimCSE | sim cse
E5 | e5 embeddings, e5 эмбеддинги | 0.003 | E5 | e5 embeddings
BGE | bge embeddings, bge m3, bge-m3 | 0.003 | BGE | bge embeddings, bge m3, bge-m3
Cohere Embed | cohere, коhere | 0.003 | Cohere Embed | cohere
RuBERT | рубер, rubert, ru bert, rubert от deeppavlov | 0.008 | RuBERT | ru bert
Navec | навек, natasha navec | 0.0012 | Navec | natasha navec
CoVe | cove, contextualized word vectors | 0.0003 | CoVe | contextualized word vectors
Byte-level BPE | byte level bpe, bbpe, байтовый bpe | 0.002 | Byte-level BPE | byte level bpe, bbpe
Unigram tokenizer | unigram lm, унииграм, unigram language model | 0.002 | Unigram tokenizer | unigram lm, unigram language model
Character embeddings | char embeddings, символьные эмбеддинги, char-level embeddings | 0.003 | Character embeddings | char embeddings, char-level embeddings
Binary encoding | бинарное кодирование, binary encoder | 0.004 | Binary encoding | binary encoder
Random indexing | случайное индексирование | 0.0003 | Random indexing |
Latent Dirichlet allocation | lda, латентное размещение дирихле, лда | 0.008 | Latent Dirichlet allocation | lda
NMF | неотрицательное матричное разложение, nmf, нмф | 0.002 | NMF | non-negative matrix factorization, nonnegative matrix factorization
"""
ROWS3 = [
    ("перевод", "нужно назвать способ превращения текста в числа", "translation", "name a way to turn text into numbers"),
    ("нейросеть", "это общий термин, а не способ кодирования текста", "neural network", "a general term, not a text encoding method"),
    ("шифрование", "это защита данных, а не подготовка текста для обучения", "encryption", "data protection, not text preparation for ML"),
    ("base64", "это кодирование для передачи данных, а не для машинного обучения", "base64", "an encoding for transfer, not for machine learning"),
    ("способ", "нужно назвать конкретный способ", "method", "name a specific way"),
]

# ---------------- i21r4 product or business metric ----------------
# Golden: en.wikipedia.org/wiki/Dave_McClure (read 2026-12-31): in 2007 McClure gave a talk at Ignite Seattle,
# "Startup Metrics for Pirates", that "laid out a framework for measuring startup growth using five metrics
# abbreviated as AARRR" (acquisition, activation, retention, referral, revenue).
R4 = """
DAU | дау, daily active users, ежедневные пользователи, ежедневная аудитория | 0.18 | DAU | daily active users
Retention | ретеншн, удержание, retention rate, коэффициент удержания, ретеншен | 0.14 | Retention | retention rate
MAU | мау, monthly active users, месячная аудитория | 0.1 | MAU | monthly active users
Churn rate | churn, чёрн, отток, отток клиентов, чурн | 0.08 | Churn rate | churn, customer churn
Conversion rate | конверсия, cr, conversion, коэффициент конверсии | 0.09 | Conversion rate | conversion, cr
LTV | ltv, лтв, lifetime value, клиентская ценность, customer lifetime value, clv | 0.07 | LTV | lifetime value, customer lifetime value, clv
ARPU | арпу, average revenue per user | 0.05 | ARPU | average revenue per user
CAC | кац, customer acquisition cost, стоимость привлечения клиента, cac | 0.04 | CAC | customer acquisition cost
NPS | нпс, net promoter score, индекс лояльности | 0.05 | NPS | net promoter score
MRR | мрр, monthly recurring revenue | 0.03 | MRR | monthly recurring revenue
ARR | арр, annual recurring revenue | 0.03 | ARR | annual recurring revenue
CTR | ctr, кликабельность, click through rate, click-through rate | 0.03 | CTR | click through rate, click-through rate
Bounce rate | bounce, показатель отказов, отказы, отскок | 0.025 | Bounce rate | bounce
GMV | гмв, gross merchandise value | 0.012 | GMV | gross merchandise value
ROI | roi, ром, окупаемость инвестиций, возврат инвестиций, return on investment | 0.03 | ROI | return on investment
ARPPU | арппу, average revenue per paying user | 0.01 | ARPPU | average revenue per paying user
CSAT | csat, удовлетворённость клиентов, customer satisfaction | 0.012 | CSAT | customer satisfaction
WAU | wau, weekly active users, вау | 0.015 | WAU | weekly active users
Average order value | aov, средний чек | 0.02 | Average order value | aov, average check
Revenue | выручка, доход, revenue | 0.03 | Revenue | income
Profit | прибыль, margin, маржа, чистая прибыль | 0.015 | Profit | net profit, margin
EBITDA | ebitda, эбитда | 0.01 | EBITDA |
Payback period | срок окупаемости, окупаемость | 0.006 | Payback period |
Burn rate | burn, сжигание денег, бёрнрейт | 0.005 | Burn rate | burn
Runway | ранвей, runway | 0.003 | Runway |
Stickiness | липкость, dau/mau, dau mau | 0.006 | Stickiness | dau/mau, dau mau
Activation rate | активация, activation | 0.01 | Activation rate | activation
Time to value | ttv, время до ценности | 0.0012 | Time to value | ttv
K-factor | к-фактор, к фактор, viral coefficient, виральность, вирусный коэффициент | 0.006 | K-factor | viral coefficient, virality
Cohort retention | когортный анализ, когорты, cohort analysis | 0.008 | Cohort retention | cohort analysis
CPA | cpa, cost per action, цена за действие | 0.006 | CPA | cost per action
CPC | cpc, cost per click, цена за клик | 0.006 | CPC | cost per click
CPM | cpm, cost per mille, цена за тысячу | 0.006 | CPM | cost per mille
ROAS | roas, ройас, return on ad spend | 0.004 | ROAS | return on ad spend
CPI | cpi, cost per install, цена за установку | 0.004 | CPI | cost per install
ACV | acv, annual contract value | 0.0015 | ACV | annual contract value
NRR | nrr, net revenue retention | 0.003 | NRR | net revenue retention
GRR | grr, gross revenue retention | 0.0012 | GRR | gross revenue retention
ARPA | arpa, average revenue per account | 0.0015 | ARPA | average revenue per account
Rule of 40 | правило 40, rule of forty | 0.0012 | Rule of 40 | rule of forty
North Star Metric | north star, метрика северной звезды, полярная звезда | 0.008 | North Star Metric | north star
AARRR | aarrr, пиратские метрики, pirate metrics, ааррр, pirate funnel, ааrrr | 0.0022 | AARRR | aarrr, pirate metrics, pirate funnel
HEART framework | heart, хёрт, google heart | 0.0012 | HEART framework | heart, google heart
Sean Ellis test | тест шона эллиса, product market fit score, шон эллис | 0.0008 | Sean Ellis test | product market fit score
MQL | mql, marketing qualified lead | 0.004 | MQL | marketing qualified lead
SQL (sales) | sales qualified lead, sql lead | 0.0006 | SQL (sales) | sales qualified lead
Session length | длина сессии, время сессии, average session duration, session duration | 0.008 | Session length | average session duration, session duration
Page views | просмотры страниц, pageviews, pv | 0.006 | Page views | pageviews, pv
Customer effort score | ces, customer effort score | 0.0012 | Customer effort score | ces
Uptime | аптайм | 0.003 | Uptime |
MTTR | mttr, среднее время восстановления | 0.0015 | MTTR | mean time to repair, mean time to recovery
Cycle time | cycle time, время цикла, lead time, лид тайм | 0.003 | Cycle time | lead time
Velocity | велосити, скорость команды | 0.003 | Velocity | team velocity
LTV/CAC | ltv/cac, ltv cac | 0.005 | LTV/CAC | ltv cac
"""
ROWS4 = [
    ("метрика", "нужно назвать конкретную метрику", "metric", "name a specific metric"),
    ("kpi", "это общий термин для метрик, а не конкретная метрика", "kpi", "a general term for metrics, not a specific metric"),
    ("okr", "это система целей, а не метрика", "okr", "a goals framework, not a metric"),
    ("ab тест", "это метод эксперимента, а не метрика", "ab test", "an experiment method, not a metric"),
    ("sql", "это язык запросов, а не метрика", "sql", "a query language, not a metric"),
]

# ---------------- i21r5 payment or fintech service ----------------
# Golden: en.wikipedia.org/wiki/DigiCash (read 2026-12-31): "founded by David Chaum in 1989"; "DigiCash declared
# bankruptcy in 1998" (its eCash was an early digital currency).
R5 = """
PayPal | пейпал, пэйпал, пейпл, paypal | 0.28 | PayPal | pay pal
Stripe | страйп, стрип | 0.1 | Stripe |
Revolut | револют, ревoлют | 0.1 | Revolut |
Apple Pay | эппл пэй, apple pay, эпл пей, apple wallet | 0.06 | Apple Pay | apple wallet
Google Pay | гугл пей, google pay, gpay, g pay, google wallet | 0.06 | Google Pay | gpay, google wallet
Visa | виза | 0.03 | Visa |
Mastercard | мастеркард, master card | 0.03 | Mastercard | master card
Сбербанк | сбер, sber, sberbank, сбербанк онлайн, sberpay, сберпэй | 0.08 | Sber | sberbank, sberpay
Тинькофф | tinkoff, т-банк, тинькофф банк, t-bank, т банк, tinkoff bank | 0.07 | Tinkoff | t-bank, tinkoff bank
ЮMoney | юмани, яндекс деньги, яндекс.деньги, yoomoney, yandex money, юмoney | 0.03 | YooMoney | yandex money, yandex.money
QIWI | киви, киви кошелёк, qiwi wallet, киви кошелек | 0.035 | QIWI | qiwi wallet
WebMoney | вебмани, webmoney | 0.03 | WebMoney | web money
Wise | вайз, transferwise, трансфервайз | 0.04 | Wise | transferwise
Monzo | монзо | 0.025 | Monzo |
Payoneer | пайонир | 0.012 | Payoneer |
Square | сквер, block, cash app, кэш апп, блок | 0.012 | Square | block, cash app
Venmo | вэнмо, венмо | 0.015 | Venmo |
Zelle | зелле | 0.01 | Zelle |
Alipay | алипей, ali pay, alipay | 0.02 | Alipay | ali pay
WeChat Pay | wechat, вичат пей, вичат, weixin pay | 0.015 | WeChat Pay | wechat, weixin pay
Paytm | пейтм | 0.007 | Paytm |
Klarna | кларна | 0.015 | Klarna |
Affirm | аффирм | 0.004 | Affirm |
N26 | н26, n 26 | 0.012 | N26 | n 26
Starling | старлинг, starling bank | 0.006 | Starling | starling bank
Chime | чайм | 0.004 | Chime |
SoFi | софи | 0.003 | SoFi |
Adyen | адьен, адиен | 0.008 | Adyen |
Checkout.com | checkout, чекаут ком | 0.003 | Checkout.com | checkout
Skrill | скрил | 0.012 | Skrill |
Neteller | нетеллер | 0.006 | Neteller |
Payeer | пайер | 0.01 | Payeer |
Perfect Money | перфект мани, perfect money | 0.006 | Perfect Money |
Samsung Pay | самсунг пей | 0.015 | Samsung Pay |
Amazon Pay | амазон пей | 0.008 | Amazon Pay |
Razorpay | рэзорпей | 0.004 | Razorpay |
PhonePe | фонпе, phone pe | 0.005 | PhonePe | phone pe
M-Pesa | мпеса, m pesa, мпесa | 0.006 | M-Pesa | m pesa
Paysafecard | пейсейфкард, paysafe, paysafe card | 0.004 | Paysafecard | paysafe, paysafe card
Sofort | софорт | 0.002 | Sofort |
iDEAL | айдил, ideal payment | 0.003 | iDEAL | ideal payment
Bizum | бизум | 0.0012 | Bizum |
BLIK | блик | 0.003 | BLIK |
Мир Пэй | mir pay, мир pay, мир пей, мир | 0.012 | Mir Pay | mir
СБП | sbp, система быстрых платежей, fast payment system | 0.03 | Faster Payments System SBP | sbp, fast payment system
ЮKassa | юкасса, yookassa, яндекс касса, yandex kassa | 0.012 | YooKassa | yandex kassa
CloudPayments | клаудпейментс, cloud payments | 0.006 | CloudPayments | cloud payments
Robokassa | робокасса | 0.007 | Robokassa |
Kaspi | каспи, kaspi.kz, каспи банк, kaspi bank | 0.008 | Kaspi | kaspi.kz, kaspi bank
Райффайзен | raiffeisen, райффайзенбанк, райф | 0.008 | Raiffeisen | raiffeisenbank
Альфа-Банк | alfa-bank, альфа банк, alfa bank, альфа | 0.03 | Alfa-Bank | alfa bank
ВТБ | vtb, втб банк | 0.02 | VTB | vtb bank
Точка | tochka, точка банк | 0.006 | Tochka | tochka bank
Ozon Bank | озон банк, ozon pay | 0.006 | Ozon Bank | ozon pay
Coinbase | коинбейс | 0.01 | Coinbase |
Binance Pay | binance, бинанс | 0.01 | Binance Pay | binance
DigiCash | диджикэш, диджикеш, ecash, digicash ecash, dig cash, digi cash | 0.0022 | DigiCash | ecash, digi cash
Dwolla | дволла | 0.0008 | Dwolla |
Braintree | брейнтри | 0.004 | Braintree |
Authorize.net | authorize net, авторайз нет | 0.002 | Authorize.net | authorize net
Worldpay | ворлдпей, world pay | 0.002 | Worldpay | world pay
Mollie | молли | 0.002 | Mollie |
Bunq | бунк | 0.002 | Bunq |
Nubank | нубанк | 0.004 | Nubank |
Mercado Pago | меркадо паго, mercado libre pay | 0.002 | Mercado Pago |
Pix | пикс | 0.003 | Pix |
Paysera | пейсера | 0.0012 | Paysera |
Payza | пейза | 0.0004 | Payza |
CCBill | сисибилл | 0.0004 | CCBill |
"""
ROWS5 = [
    ("банк", "нужно назвать конкретный сервис", "bank", "name a specific service"),
    ("биткоин", "это криптовалюта, а не платёжный сервис", "bitcoin", "a cryptocurrency, not a payment service"),
    ("bitcoin", "это криптовалюта, а не платёжный сервис", "btc", "a cryptocurrency, not a payment service"),
    ("наличные", "это способ оплаты, а не сервис", "cash", "a way to pay, not a service"),
    ("kassa", "нужно назвать конкретный сервис", "kassa", "name a specific service"),
    ("платёжка", "нужно назвать конкретный сервис", "payment", "name a specific service"),
]

# ---------------- i21r6 antivirus or cybersecurity product ----------------
# Golden: en.wikipedia.org/wiki/Clam_AntiVirus (read 2026-12-31): "initially released with version 0.10 on 8 May 2002,
# by Polish university student Tomasz Kojm"; "Sourcefire acquired the project in 2007, and Cisco acquired Sourcefire
# in 2013"; licensed GPLv2.
R6 = """
Kaspersky | касперский, kaspersky antivirus, лаборатория касперского, kav, kaspersky lab, антивирус касперского | 0.3 | Kaspersky | kaspersky antivirus, kaspersky lab
Norton | нортон, norton antivirus, norton 360, нортон антивирус | 0.08 | Norton | norton antivirus, norton 360
McAfee | макафи, макафи антивирус, mcafee antivirus, мак афи | 0.06 | McAfee | mcafee antivirus
Avast | аваст, avast antivirus | 0.07 | Avast | avast antivirus
AVG | авг, avg antivirus | 0.025 | AVG | avg antivirus
Bitdefender | битдефендер, bit defender | 0.04 | Bitdefender | bit defender
ESET NOD32 | нод32, eset, нод 32, nod32, есет, эсет | 0.1 | ESET NOD32 | eset, nod32
Dr.Web | доктор веб, drweb, dr web, доктор веб антивирус, dr.web antivirus | 0.07 | Dr.Web | drweb, dr web
Windows Defender | microsoft defender, защитник windows, defender, дефендер, microsoft defender antivirus, windows security | 0.05 | Windows Defender | microsoft defender, defender
Malwarebytes | малваребайтс, мальваребайтс, malwarebytes anti-malware | 0.03 | Malwarebytes | malwarebytes anti-malware
Avira | авира, avira antivirus | 0.025 | Avira | avira antivirus
Sophos | софос | 0.008 | Sophos |
Trend Micro | тренд микро, trendmicro | 0.008 | Trend Micro | trendmicro
Panda | панда, panda antivirus, panda security, панда секьюрити | 0.015 | Panda Security | panda, panda antivirus
F-Secure | f secure, эф секьюр, fsecure | 0.008 | F-Secure | f secure, fsecure
Comodo | комодо, comodo antivirus, comodo firewall | 0.008 | Comodo | comodo antivirus, comodo firewall
Symantec | симантек, symantec endpoint protection | 0.015 | Symantec | symantec endpoint protection
CrowdStrike | краудстрайк, crowd strike, falcon, crowdstrike falcon | 0.02 | CrowdStrike | crowd strike, falcon, crowdstrike falcon
Palo Alto Networks | palo alto, пало альто, palo alto networks | 0.015 | Palo Alto Networks | palo alto
Fortinet | фортинет, fortigate, фортигейт | 0.012 | Fortinet | fortigate
Check Point | чекпоинт, check point, checkpoint | 0.008 | Check Point | checkpoint
Wireshark | вайршарк, вайршарк | 0.03 | Wireshark |
Nmap | нмап, н-мап, nmap | 0.025 | Nmap |
Metasploit | метасплойт | 0.02 | Metasploit |
Burp Suite | burp, бурп, burpsuite | 0.015 | Burp Suite | burp, burpsuite
Kali Linux | кали, кали линукс, kali | 0.02 | Kali Linux | kali
Nessus | нессус | 0.006 | Nessus |
Snort | снорт | 0.005 | Snort |
Suricata | сурикат, сурикатa | 0.003 | Suricata |
Splunk | сплунк | 0.008 | Splunk |
Wazuh | вазух | 0.002 | Wazuh |
ClamAV | кламав, clamav, clam av, clam antivirus, clamwin | 0.0022 | ClamAV | clam av, clam antivirus, clamwin
Positive Technologies | позитив текнолоджис, positive technologies, ptsecurity, max patrol, maxpatrol | 0.012 | Positive Technologies | ptsecurity, maxpatrol
Group-IB | group ib, груп иб, груп-иб | 0.008 | Group-IB | group ib
Acronis | акронис | 0.012 | Acronis |
Cylance | сайленс, cylance protect | 0.002 | Cylance | cylance protect
SentinelOne | сентинел ван, sentinel one | 0.004 | SentinelOne | sentinel one
Carbon Black | карбон блэк | 0.002 | Carbon Black |
Webroot | вебрут | 0.003 | Webroot |
ZoneAlarm | зон аларм, zone alarm | 0.008 | ZoneAlarm | zone alarm
Outpost Firewall | outpost, аутпост, outpost security suite | 0.006 | Outpost Firewall | outpost
Emsisoft | эмсисофт | 0.002 | Emsisoft |
Quick Heal | квик хил | 0.0012 | Quick Heal |
360 Total Security | 360 safe, 360 total security, qihoo 360, 360 | 0.006 | 360 Total Security | 360 safe, qihoo 360
Ad-Aware | adaware, эдавэр | 0.0035 | Ad-Aware | adaware
G Data | g data, джи дата, gdata | 0.003 | G Data | gdata
Rapid7 | рапид7, rapid 7 | 0.003 | Rapid7 | rapid 7
Qualys | куолис | 0.002 | Qualys |
Cisco Talos | talos, талос | 0.003 | Cisco Talos | talos
Zscaler | зискалер | 0.003 | Zscaler |
Cloudflare | клаудфлэр | 0.012 | Cloudflare |
Sandboxie | сэндбокси | 0.0012 | Sandboxie |
Ghidra | гидра, гидра nsa | 0.003 | Ghidra |
Hashcat | хэшкэт | 0.003 | Hashcat |
John the Ripper | john, джон, джон потрошитель, jtr | 0.003 | John the Ripper | john, jtr
Hydra | гидра thc, thc hydra | 0.0012 | THC Hydra | hydra
Aircrack-ng | aircrack, эйркрэк | 0.003 | Aircrack-ng | aircrack
OpenVAS | опенвас | 0.0012 | OpenVAS |
Immunet | иммунет | 0.0003 | Immunet |
Vba32 | вба32 | 0.0004 | Vba32 |
Agnitum Outpost | agnitum | 0.0004 | Agnitum | agnitum outpost
"""
ROWS6 = [
    ("антивирус", "нужно назвать конкретный продукт", "antivirus", "name a specific product"),
    ("vpn", "это тип сервиса, а не конкретный продукт", "vpn", "a service type, not a specific product"),
    ("firewall", "это тип защиты, а не конкретный продукт", "firewall", "a protection type, not a specific product"),
    ("брандмауэр", "это тип защиты, а не конкретный продукт", "brandmauer", "a protection type, not a specific product"),
    ("пароль", "это не продукт кибербезопасности", "password", "not a cybersecurity product"),
]

# ---------------- i21r7 tech-genius superhero or villain ----------------
# Golden: en.wikipedia.org/wiki/Hank_Pym (read 2026-12-31): "Pym debuted in Tales to Astonish #27 (January 1962)";
# a founding Avenger; "the creator of the robotic villain Ultron".
R7 = """
Тони Старк | tony stark, железный человек, iron man, старк, айронмен, тони старк железный человек | 0.35 | Tony Stark | iron man, stark, ironman
Рид Ричардс | mr fantastic, reed richards, мистер фантастик, ричардс | 0.04 | Reed Richards | mr fantastic, mister fantastic
Брюс Бэннер | bruce banner, халк, hulk, беннер, брюс беннер, брюс бэннер | 0.04 | Bruce Banner | hulk, banner
Бэтмен | batman, брюс уэйн, bruce wayne, бетмен | 0.12 | Batman | bruce wayne
Лекс Лютор | lex luthor, лютор, лекс лутор | 0.07 | Lex Luthor | luthor
Доктор Дум | doctor doom, victor von doom, виктор фон дум, dr doom, дум | 0.04 | Doctor Doom | dr doom, victor von doom, doom
Шури | shuri, шури чёрная пантера, шури wakanda | 0.025 | Shuri | shuri black panther
Хэнк Пим | hank pym, пим, человек-муравей, ant-man, ant man, хэнк пим, ант-мэн | 0.0022 | Hank Pym | pym, ant-man, ant man
Кью | q bond, q из бонда, q джеймс бонд, майор бутройд, major boothroyd | 0.05 | Q (Bond) | q bond, major boothroyd
Док Браун | doc brown, эммет браун, emmett brown, доктор браун, док | 0.1 | Doc Brown | emmett brown, dr brown, doc
Декстер | dexter, декстер лаборатория, dexter's laboratory, лаборатория декстера | 0.04 | Dexter | dexter's laboratory, dexter laboratory
Феликс Смоак | felicity smoak, фелисити смоук, фелисити, felicity | 0.015 | Felicity Smoak | felicity
Киборг | cyborg, кибернетик, victor stone, виктор стоун, киборг dc | 0.02 | Cyborg | victor stone
Мистер Террифик | mr terrific, michael holt, майкл холт | 0.002 | Mister Terrific | mr terrific, michael holt
Зверь | beast, hank mccoy, хэнк маккой, зверь x-men, хэнк маккой зверь | 0.012 | Beast | hank mccoy
Форж | forge, форж x-men | 0.003 | Forge | forge x-men
Циско Рамон | cisco ramon, циско, cisco, вайб, vibe | 0.01 | Cisco Ramon | cisco, vibe
Доктор Осьминог | doctor octopus, otto octavius, отто октавиус, док ок, doc ock, доктор октавиус | 0.03 | Doctor Octopus | otto octavius, doc ock
Доктор Эггман | eggman, dr eggman, robotnik, роботник, доктор роботник, эггман | 0.04 | Doctor Eggman | eggman, dr eggman, robotnik
Рик Санчез | rick sanchez, рик, рик и морти, rick | 0.1 | Rick Sanchez | rick, rick and morty
Гаджет Хакренч | gadget hackwrench, гаджет, гаджет чип и дейл, гаджет хакврэнч | 0.02 | Gadget Hackwrench | gadget
Профессор Фарнсворт | professor farnsworth, farnsworth, фарнсворт, профессор хьюберт фарнсворт | 0.02 | Professor Farnsworth | farnsworth, hubert farnsworth
Питер Паркер | peter parker, человек-паук, spider-man, spiderman, человек паук, питер | 0.04 | Peter Parker | spider-man, spiderman
Барбара Гордон | oracle, оракул, barbara gordon, барбара гордон оракул | 0.006 | Barbara Gordon | oracle, batgirl
Рэй Палмер | atom, атом, ray palmer, рэй палмер атом | 0.003 | Ray Palmer | atom, the atom
Тед Корд | blue beetle, синий жук, ted kord, тед корд синий жук | 0.003 | Ted Kord | blue beetle
Люциус Фокс | lucius fox, фокс | 0.006 | Lucius Fox | fox
Рири Уильямс | ironheart, железное сердце, riri williams, рири, ирон харт | 0.003 | Riri Williams | ironheart, riri
Синдром | syndrome, бадди пайн, buddy pine, incredibles syndrome | 0.025 | Syndrome | buddy pine, buddy pine syndrome
Доктор Нефарио | dr nefario, doctor nefario, нефарио, профессор нефарио | 0.006 | Doctor Nefario | dr nefario, nefario
Хайнц Дуфеншмирц | doofenshmirtz, дуфеншмирц, dr doofenshmirtz, доктор дуфеншмирц, дуфенширц | 0.012 | Heinz Doofenshmirtz | doofenshmirtz, dr doofenshmirtz
Джимми Нейтрон | jimmy neutron, нейтрон, джимми | 0.015 | Jimmy Neutron | neutron
Профессор Юуглет | professor utonium, utonium, юутоний, профессор ютоний, ютоний | 0.006 | Professor Utonium | utonium
Доктор Венчер | dr venture, venture, доктор венчур, венчур | 0.002 | Doctor Venture | dr venture, rusty venture
Доктор Вайли | dr wily, wily, доктор вили, вили | 0.012 | Doctor Wily | dr wily, wily
Доктор Лайт | dr light, thomas light, доктор лайт | 0.004 | Doctor Light | dr light, dr thomas light
Гайро Шестерёнкин | gyro gearloose, умник, изобретатель умник, гиро | 0.01 | Gyro Gearloose | gearloose
Брэйниак | brainiac, брейниак, брэйниак | 0.01 | Brainiac | brainiac dc
Игрушечник | toyman, тоймен, игрушечник | 0.001 | Toyman | toy man
Эдна Мод | edna mode, эдна, эдна мода | 0.012 | Edna Mode | edna
"""
ROWS7 = [
    ("супергерой", "нужно назвать конкретного персонажа", "superhero", "name a specific character"),
    ("злодей", "нужно назвать конкретного персонажа", "villain", "name a specific character"),
    ("гений", "нужно назвать конкретного персонажа", "genius", "name a specific character"),
    ("супермен", "это не гений техники, а персонаж с суперсилой", "superman", "a super-strong hero, not a tech genius"),
    ("тор", "это не гений техники", "thor", "not a tech genius"),
    ("илон маск", "это реальный человек, а не персонаж", "elon musk", "a real person, not a character"),
]

R1 = tune(R1, 0.3, 0.7)
R2 = tune(R2, 0.3, 0.7)
R3 = tune(R3, 0.2, 0.6)
R4 = tune(R4, 0.18, 0.55)
R5 = tune(R5, 0.28, 0.55)
R6 = tune(R6, 0.3, 0.5)
R7 = tune(R7, 0.35, 0.6)

rare = [
    P("i21r1", "Назовите фреймворк или библиотеку для JavaScript", "Для фронтенда или бэкенда",
      "Name a JavaScript framework or library", "Front end or back end",
      ["фреймворк", "библиотека", "фреймворк js", "библиотека js", "для javascript"], ["framework", "library", "javascript framework", "js framework", "the", "a"], R1, ROWS1,
      "Засчитывать фреймворки и библиотеки для JavaScript, и для фронтенда, и для бэкенда: React, Vue, Angular, jQuery, Express, Next.js, Svelte, Lodash, D3, Backbone. Название с «.js» и без него (React и React.js) считается одним ответом. Сам язык (JavaScript, TypeScript), сборщики (Webpack), менеджеры пакетов, CSS-фреймворки и фреймворки для других языков не засчитывать.",
      "Count JavaScript frameworks and libraries, both front end and back end: React, Vue, Angular, jQuery, Express, Next.js, Svelte, Lodash, D3, Backbone. A name with and without .js (React and React.js) is one answer. The language itself (JavaScript, TypeScript), bundlers (Webpack), package managers, CSS frameworks and frameworks for other languages do not count.",
      ("Backbone.js", "библиотеку создал Джереми Ашкенас, первый выпуск вышел 13 октября 2010 года, и он же известен как автор CoffeeScript и Underscore.js",
       "Jeremy Ashkenas created the library, the first release came out on 13 October 2010, and he is also known as the author of CoffeeScript and Underscore.js")),
    P("i21r2", "Назовите метод HTTP-запроса", "Как GET; расширения вроде WebDAV тоже",
      "Name an HTTP request method", "Like GET; extensions like WebDAV count",
      ["метод", "http метод", "метод запроса", "http-метод"], ["method", "http method", "request method", "verb", "the", "a"], R2, ROWS2,
      "Засчитывать методы HTTP-запросов, в том числе из расширений: GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS, а также WebDAV (PROPFIND, MKCOL, LOCK), DeltaV (CHECKOUT, MERGE), CalDAV (MKCALENDAR) и шуточный BREW из HTCPCP. Регистр не важен. Архитектурные стили (REST), форматы (JSON), протоколы и функции браузера (fetch) не засчитывать.",
      "Count HTTP request methods, including those from extensions: GET, POST, PUT, DELETE, PATCH, HEAD, OPTIONS, and also WebDAV (PROPFIND, MKCOL, LOCK), DeltaV (CHECKOUT, MERGE), CalDAV (MKCALENDAR) and the joke BREW from HTCPCP. Case does not matter. Architectural styles (REST), formats (JSON), protocols and browser functions (fetch) do not count.",
      ("BREW", "метод из шуточного протокола управления кофеварками HTCPCP (RFC 2324, опубликован 1 апреля 1998 года): он заставляет сервер заварить кофе",
       "a method from the joke Hyper Text Coffee Pot Control Protocol (RFC 2324, published on 1 April 1998): it makes the server brew coffee")),
    P("i21r3", "Назовите способ превратить текст в числа для машинного обучения", "Эмбеддинги, токенизаторы или кодировки, как word2vec",
      "Name a way to turn text into numbers for machine learning", "Embeddings, tokenizers or encodings, like word2vec",
      ["способ", "метод", "превратить текст в числа", "векторизация", "кодирование текста"], ["way", "method", "text to numbers", "vectorization", "text encoding", "the", "a"], R3, ROWS3,
      "Засчитывать способы превратить текст в числа или векторы для машинного обучения: эмбеддинги (word2vec, GloVe, BERT), частотные признаки (TF-IDF, bag of words), кодирование (one-hot, label encoding), токенизаторы (BPE, SentencePiece) и кодировки символов (Unicode, ASCII). Модель и её эмбеддинги (BERT и BERT-эмбеддинги) считаются одним ответом. Шифрование, сжатие и перевод между языками не засчитывать.",
      "Count ways to turn text into numbers or vectors for machine learning: embeddings (word2vec, GloVe, BERT), frequency features (TF-IDF, bag of words), encodings (one-hot, label encoding), tokenizers (BPE, SentencePiece) and character encodings (Unicode, ASCII). A model and its embeddings (BERT and BERT embeddings) are one answer. Encryption, compression and translation between languages do not count.",
      ("ELMo", "модель контекстных эмбеддингов (embeddings from language model) создали исследователи Института искусственного интеллекта Аллена, первый выпуск вышел в феврале 2018 года",
       "this contextual embedding model (embeddings from language model) was created by researchers at the Allen Institute for Artificial Intelligence and first released in February 2018")),
    P("i21r4", "Назовите продуктовую или бизнес-метрику", "Как DAU или retention",
      "Name a product or business metric", "Like DAU or retention",
      ["метрика", "продуктовая метрика", "бизнес метрика", "бизнес-метрика", "показатель"], ["metric", "product metric", "business metric", "kpi", "the", "a"], R4, ROWS4,
      "Засчитывать продуктовые и бизнес-метрики: DAU, MAU, retention, churn, конверсию, LTV, ARPU, CAC, NPS, MRR, выручку, прибыль, а также фреймворки метрик (AARRR, HEART). Название метрики и её расшифровка (LTV и lifetime value) считаются одним ответом. Общие слова («метрика», KPI), системы целей (OKR) и методы экспериментов (A/B-тест) не засчитывать.",
      "Count product and business metrics: DAU, MAU, retention, churn, conversion, LTV, ARPU, CAC, NPS, MRR, revenue, profit, and metric frameworks (AARRR, HEART). A metric and its spelled-out name (LTV and lifetime value) are one answer. General words (metric, KPI), goal systems (OKR) and experiment methods (A/B test) do not count.",
      ("AARRR", "в 2007 году Дэйв Макклюр на Ignite Seattle в докладе «Startup Metrics for Pirates» описал рамку из пяти метрик роста: привлечение, активация, удержание, рекомендации, доход, а сокращение AARRR звучит как пиратское «арр»",
       "in 2007 Dave McClure, in his Ignite Seattle talk Startup Metrics for Pirates, laid out a framework of five growth metrics: acquisition, activation, retention, referral and revenue, abbreviated AARRR, which sounds like a pirate's arr")),
    P("i21r5", "Назовите платёжный или финтех-сервис", "Как PayPal или Revolut; любой страны",
      "Name a payment or fintech service", "Like PayPal or Revolut; any country",
      ["сервис", "платёжный сервис", "финтех", "платежка", "платёжная система"], ["service", "payment service", "fintech", "payment", "the", "a"], R5, ROWS5,
      "Засчитывать платёжные и финтех-сервисы любой страны: PayPal, Stripe, Revolut, Wise, Apple Pay, Visa, Mastercard, Сбер, Тинькофф, ЮMoney, Alipay, а также закрытые сервисы (DigiCash). Банк и его платёжный сервис (Сбер и SberPay) считаются одним ответом. Общие слова («банк», «платёжка»), криптовалюты и наличные не засчитывать.",
      "Count payment and fintech services of any country: PayPal, Stripe, Revolut, Wise, Apple Pay, Visa, Mastercard, Sber, Tinkoff, YooMoney, Alipay, and discontinued services (DigiCash). A bank and its payment service (Sber and SberPay) are one answer. General words (bank, payment), cryptocurrencies and cash do not count.",
      ("DigiCash", "компанию основал в 1989 году Дэвид Чом для электронных наличных eCash, а в 1998 году она обанкротилась",
       "David Chaum founded the company in 1989 to build the eCash electronic cash system, and it declared bankruptcy in 1998")),
    P("i21r6", "Назовите антивирус или продукт для кибербезопасности", "Как Касперский",
      "Name an antivirus or cybersecurity product", "Like Kaspersky",
      ["продукт", "антивирус", "кибербезопасность", "защита", "продукт безопасности"], ["product", "antivirus", "cybersecurity", "security", "the", "a"], R6, ROWS6,
      "Засчитывать антивирусы и продукты для кибербезопасности: Kaspersky, Norton, Avast, ESET, Dr.Web, Windows Defender, а также сетевые и пентест-инструменты (Wireshark, Nmap, Metasploit), платформы защиты конечных точек (CrowdStrike) и бесплатные сканеры (ClamAV). Компания и её главный продукт считаются одним ответом. Общие слова («антивирус», VPN, firewall без названия) не засчитывать.",
      "Count antivirus and cybersecurity products: Kaspersky, Norton, Avast, ESET, Dr.Web, Windows Defender, as well as network and pentest tools (Wireshark, Nmap, Metasploit), endpoint protection platforms (CrowdStrike) and free scanners (ClamAV). A company and its main product are one answer. General words (antivirus, VPN, firewall without a name) do not count.",
      ("ClamAV", "бесплатный антивирус с открытым кодом под GPLv2: первую версию 0.10 выпустил 8 мая 2002 года польский студент Томаш Койм, в 2007 году проект купила Sourcefire, а в 2013 году Cisco купила Sourcefire",
       "a free open-source GPLv2 antivirus: Polish university student Tomasz Kojm released version 0.10 on 8 May 2002, Sourcefire acquired the project in 2007, and Cisco acquired Sourcefire in 2013")),
    P("i21r7", "Назовите супергероя или злодея, который гений техники", "Из комиксов, фильмов или мультфильмов, как Тони Старк",
      "Name a superhero or villain who is a tech genius", "Comics, films or cartoons, like Tony Stark",
      ["супергерой", "злодей", "гений", "гений техники", "персонаж"], ["superhero", "villain", "genius", "tech genius", "character", "the", "a"], R7, ROWS7,
      "Засчитывать вымышленных персонажей, чей главный талант изобретательство или техника: Тони Старк, Рид Ричардс, Брюс Бэннер, Лекс Лютор, Шури, Q, Док Браун. Имя героя и его псевдоним (Тони Старк и Железный человек) считаются одним ответом. Персонажей с суперсилой без технического таланта (Супермен, Тор) и реальных людей не засчитывать.",
      "Count fictional characters whose main talent is invention or technology: Tony Stark, Reed Richards, Bruce Banner, Lex Luthor, Shuri, Q, Doc Brown. A character's name and alias (Tony Stark and Iron Man) are one answer. Characters with superpowers and no technical talent (Superman, Thor) and real people do not count.",
      ("Хэнк Пим", "впервые появился в Tales to Astonish #27 в январе 1962 года, стал одним из основателей Мстителей и создал злодея-робота Альтрона",
       "debuted in Tales to Astonish #27 in January 1962, became a founding Avenger and created the robotic villain Ultron")),
]

write_day(21, rare, OUT, EN_OUT, "gen_it_day21.py")
