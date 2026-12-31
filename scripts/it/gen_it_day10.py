"""Generate content/it/days/day10.json and content/it/en/day10_en.txt (IT Edition day 10 = 2027-01-10).

Usage (from the project folder):
    python scripts/it/gen_it_day10.py content/it/days/day10.json content/it/en/day10_en.txt
    python scripts/add_en.py content/it/days/day10.json content/it/en/day10_en.txt
    python scripts/it/verify_it_day.py content/it/days/day10.json

Prompts: content/it/candidates_days7-30.json, ids i10r1..i10r7 (r8x spares skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases.
Shares are eyeball estimates (unverified), as in the main game. Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i10r1 streaming service ----------------
# Golden: en.wikipedia.org/wiki/Quibi (read 2026-12-31): "Quibi launched on April 6, 2020." / "The service raised
# $1.75 billion from investors." / closure announced 21-22 October 2020, to close "on or around" December 1, 2020.
R1 = """
Netflix | нетфликс | 0.22 | Netflix |
Spotify | спотифай, спотифи | 0.14 | Spotify |
YouTube | ютуб, ютьюб, youtube video | 0.07 | YouTube | you tube, yt
Amazon Prime Video | prime video, праймвидео, прайм видео, амазон прайм, amazon prime | 0.05 | Amazon Prime Video | prime video, amazon prime
Disney+ | disney plus, дисней плюс, дисней+, disney | 0.05 | Disney+ | disney plus, disney
Twitch | твич | 0.035 | Twitch |
HBO Max | max, хбо макс, хбо, hbo, макс | 0.03 | HBO Max | max, hbo
Apple TV+ | apple tv plus, apple tv, эппл тв, эпл тв плюс | 0.02 | Apple TV+ | apple tv plus, apple tv
Apple Music | эппл мьюзик, эпл музыка | 0.02 | Apple Music |
Hulu | хулу | 0.02 | Hulu |
Кинопоиск | kinopoisk, кинопоиск hd | 0.025 | Kinopoisk | kinopoisk hd
Яндекс Музыка | yandex music, яндекс.музыка, ya music | 0.02 | Yandex Music | ya music
ivi | иви | 0.018 | ivi | ivi.ru
Okko | окко | 0.015 | Okko |
Wink | винк, wink ростелеком | 0.012 | Wink |
YouTube Music | ютуб мьюзик, ютуб музыка | 0.012 | YouTube Music |
Paramount+ | paramount plus, парамаунт плюс, парамаунт, paramount | 0.01 | Paramount+ | paramount plus, paramount
Peacock | пикок | 0.008 | Peacock |
Crunchyroll | крантчироул, кранчиролл | 0.008 | Crunchyroll |
SoundCloud | саундклауд, саунд клауд | 0.008 | SoundCloud | sound cloud
Tidal | тайдал | 0.006 | Tidal |
Deezer | дизер | 0.007 | Deezer |
VK Видео | вк видео, vk video, vkvideo | 0.008 | VK Video | vk video, vkvideo
VK Музыка | вк музыка, boom, бум, vk music | 0.007 | VK Music | vk music, boom
Rutube | рутуб | 0.008 | Rutube |
Premier | премьер, premier one, премьер.one | 0.006 | Premier | premier one
START | старт, start.ru, старт ру | 0.006 | START | start.ru
KION | кион, мтс кион, мтс tv, kion mts | 0.007 | KION | mts kion
GeForce Now | nvidia geforce now, джифорс нау | 0.008 | GeForce Now | nvidia geforce now
Xbox Cloud Gaming | xcloud, xbox game pass, game pass, икс клауд | 0.007 | Xbox Cloud Gaming | xcloud, xbox game pass, game pass
PlayStation Now | ps now, playstation plus, ps plus, playstation plus premium | 0.005 | PlayStation Now | ps now, playstation plus, ps plus
Google Stadia | stadia, стадиа, стэдия | 0.007 | Google Stadia | stadia
Amazon Luna | luna, амазон луна, luna cloud gaming | 0.003 | Amazon Luna | luna
Amazon Music | амазон мьюзик, amazon music unlimited | 0.005 | Amazon Music |
Pandora | пандора | 0.004 | Pandora |
Звук | zvuk, сбер звук, sberzvuk, звук сбер, сберзвук | 0.005 | Zvuk | sber zvuk, sberzvuk
Bilibili | билибили, bili bili | 0.003 | Bilibili | bili bili
iQIYI | айцыи, aiqiyi, iqiyi | 0.003 | iQIYI | aiqiyi
Tencent Video | wetv, тенсент видео | 0.002 | Tencent Video | wetv
Youku | юку | 0.002 | Youku |
Niconico | nico nico, нико нико, никонико | 0.002 | Niconico | nico nico
DAZN | дазн | 0.004 | DAZN |
BBC iPlayer | iplayer, айплеер | 0.004 | BBC iPlayer | iplayer
ITVX | itv hub, itv player | 0.0015 | ITVX | itv hub, itv player
Showtime | шоутайм, showtime anytime | 0.003 | Showtime | showtime anytime
Starz | старз | 0.002 | Starz |
Discovery+ | discovery plus, дискавери плюс, дискавери | 0.003 | Discovery+ | discovery plus, discovery
Plex | плекс | 0.003 | Plex |
Pluto TV | плуто тв, pluto | 0.003 | Pluto TV | pluto
Tubi | туби | 0.003 | Tubi |
Roku Channel | roku, року | 0.002 | Roku Channel | roku
fuboTV | fubo, фубо | 0.002 | fuboTV | fubo
Sling TV | sling, слинг | 0.002 | Sling TV | sling
Vimeo | вимео | 0.004 | Vimeo |
Dailymotion | дейлимоушн | 0.003 | Dailymotion |
Rumble | рамбл | 0.002 | Rumble |
Kick | кик | 0.003 | Kick |
Trovo | трово | 0.0006 | Trovo |
Mixer | миксер, microsoft mixer | 0.002 | Mixer | microsoft mixer
MUBI | муби | 0.0025 | MUBI |
Criterion Channel | criterion, критерион | 0.0015 | Criterion Channel | criterion
Kanopy | канопи | 0.0008 | Kanopy |
Viki | rakuten viki | 0.0015 | Viki | rakuten viki
Crave | крейв | 0.0012 | Crave |
Stan | стэн | 0.0008 | Stan |
BritBox | бритбокс | 0.0012 | BritBox |
Disney+ Hotstar | hotstar, хотстар, jiohotstar | 0.003 | Disney+ Hotstar | hotstar, jiohotstar
JioCinema | jio cinema, джио синема | 0.001 | JioCinema | jio cinema
Funimation | фуниметион, фанимейшн | 0.003 | Funimation |
HIDIVE | хайдайв | 0.0008 | HIDIVE |
Qobuz | кобуз | 0.0015 | Qobuz |
Napster | напстер | 0.003 | Napster |
Last.fm | lastfm, ластфм, last fm | 0.002 | Last.fm | lastfm, last fm
Anghami | ангами | 0.0008 | Anghami |
JioSaavn | saavn, саавн | 0.0008 | JioSaavn | saavn
NetEase Cloud Music | netease music, нетис | 0.001 | NetEase Cloud Music | netease music
QQ Music | кью кью музыка | 0.001 | QQ Music |
Melon | мелон | 0.0008 | Melon |
Boomplay | бумплей | 0.0006 | Boomplay |
more.tv | more tv, море тв | 0.002 | more.tv | more tv
Quibi | куиби, квиби | 0.0015 | Quibi |
"""
ROWS1 = [
    ("steam", "это магазин и клиент игр, а не стриминговый сервис", "a game store and client, not a streaming service"),
    ("tiktok", "это соцсеть с короткими видео, а не стриминговый сервис", "a social network for short videos, not a streaming service"),
    ("instagram", "это соцсеть, а не стриминговый сервис", "a social network, not a streaming service"),
    ("telegram", "это мессенджер, а не стриминговый сервис", "a messenger, not a streaming service"),
    ("torrent", "это способ скачивания файлов, а не стриминговый сервис", "a way to download files, not a streaming service"),
    ("кино", "нужно назвать конкретный сервис", "cinema", "name a specific service"),
    ("стриминг", "нужно назвать конкретный сервис", "streaming", "name a specific service"),
]

# ---------------- i10r2 stock ticker of a tech company ----------------
# Golden: en.wikipedia.org/wiki/Cisco (read 2026-12-31): the name "Cisco" was derived from the city name San
# Francisco; "Cisco stock (CSCO), trading on Nasdaq since 1990."
R2 = """
AAPL | аапл | 0.2 | AAPL |
MSFT | мсфт | 0.12 | MSFT |
GOOGL | googl | 0.07 | GOOGL | googl
GOOG | | 0.02 | GOOG |
NVDA | нвда | 0.08 | NVDA |
AMZN | амзн | 0.06 | AMZN |
TSLA | тсла | 0.05 | TSLA |
META | | 0.04 | META |
FB | фб | 0.03 | FB |
NFLX | нфлкс | 0.02 | NFLX |
INTC | интц | 0.02 | INTC |
AMD | амд | 0.025 | AMD |
IBM | ибм | 0.025 | IBM |
ORCL | | 0.012 | ORCL |
ADBE | | 0.008 | ADBE |
CRM | | 0.008 | CRM |
QCOM | | 0.007 | QCOM |
AVGO | | 0.007 | AVGO |
TSM | | 0.008 | TSM |
ASML | | 0.005 | ASML |
SAP | | 0.006 | SAP |
UBER | | 0.006 | UBER |
PYPL | | 0.006 | PYPL |
PLTR | | 0.006 | PLTR |
SNAP | | 0.005 | SNAP |
SHOP | | 0.004 | SHOP |
SPOT | | 0.005 | SPOT |
TWTR | твтр | 0.008 | TWTR |
YNDX | yandex ticker, яндекс тикер | 0.01 | YNDX |
YDEX | | 0.004 | YDEX |
VKCO | | 0.003 | VKCO |
POSI | | 0.001 | POSI |
NBIS | | 0.002 | NBIS |
BABA | | 0.008 | BABA |
BIDU | | 0.004 | BIDU |
JD | | 0.003 | JD |
PDD | | 0.002 | PDD |
NTES | | 0.001 | NTES |
SONY | | 0.003 | SONY |
HPQ | | 0.004 | HPQ |
DELL | | 0.004 | DELL |
MU | | 0.004 | MU |
TXN | | 0.003 | TXN |
ARM | | 0.004 | ARM |
SMCI | | 0.002 | SMCI |
SNOW | | 0.003 | SNOW |
DDOG | | 0.002 | DDOG |
NET | | 0.002 | NET |
CRWD | | 0.002 | CRWD |
PANW | | 0.001 | PANW |
ZM | | 0.004 | ZM |
DOCU | | 0.001 | DOCU |
ROKU | | 0.002 | ROKU |
COIN | | 0.003 | COIN |
RBLX | | 0.003 | RBLX |
U | | 0.001 | U |
TTD | | 0.001 | TTD |
EA | | 0.002 | EA |
ATVI | | 0.002 | ATVI |
TTWO | | 0.001 | TTWO |
NOK | | 0.003 | NOK |
ERIC | | 0.001 | ERIC |
BB | | 0.004 | BB |
RIMM | | 0.0015 | RIMM |
BBRY | | 0.001 | BBRY |
YHOO | | 0.004 | YHOO |
SUNW | | 0.002 | SUNW |
AOL | | 0.0008 | AOL |
MOT | | 0.001 | MOT |
MSI | | 0.0008 | MSI |
CPQ | | 0.0006 | CPQ |
NOVL | | 0.0006 | NOVL |
CRAY | | 0.0008 | CRAY |
LU | | 0.0006 | LU |
VMW | | 0.002 | VMW |
NOW | | 0.002 | NOW |
WDAY | | 0.001 | WDAY |
INTU | | 0.001 | INTU |
ADSK | | 0.001 | ADSK |
TEAM | | 0.001 | TEAM |
OKTA | | 0.001 | OKTA |
TWLO | | 0.001 | TWLO |
MDB | | 0.001 | MDB |
PINS | | 0.001 | PINS |
LYFT | | 0.002 | LYFT |
EBAY | | 0.003 | EBAY |
ETSY | | 0.001 | ETSY |
CSCO | цсцо | 0.0015 | CSCO |
"""
ROWS2 = [
    ("apple", "нужны буквы тикера, а не название компании", "the ticker letters are needed, not the company name"),
    ("microsoft", "нужны буквы тикера, а не название компании", "the ticker letters are needed, not the company name"),
    ("google", "нужны буквы тикера, а не название компании", "the ticker letters are needed, not the company name"),
    ("nasdaq", "это биржа, а не тикер компании", "an exchange, not a company ticker"),
    ("nyse", "это биржа, а не тикер компании", "an exchange, not a company ticker"),
    ("sp500", "это индекс, а не тикер компании", "an index, not a company ticker"),
    ("spy", "это биржевой фонд, а не IT-компания", "an exchange-traded fund, not a tech company"),
    ("qqq", "это биржевой фонд, а не IT-компания", "an exchange-traded fund, not a tech company"),
    ("ticker", "нужно назвать конкретный тикер", "ticker", "name a specific ticker"),
    ("тикер", "нужно назвать конкретный тикер", "stock ticker", "name a specific ticker"),
]

# ---------------- i10r3 optimizer ----------------
# Golden: en.wikipedia.org/wiki/Rprop (read 2026-12-31): "This algorithm was created by Martin Riedmiller and
# Heinrich Braun in 1992." It "takes into account only the sign of the partial derivative over all patterns".
R3 = """
Adam | адам, adam optimizer, adaptive moment estimation | 0.27 | Adam |
SGD | стохастический градиентный спуск, стохастический спуск, stochastic gradient descent, эсджиди | 0.2 | SGD | stochastic gradient descent
AdamW | adam w, адамв, adamw optimizer | 0.07 | AdamW | adam w
RMSprop | rms prop, армэспроп, рмспроп, rmsprop optimizer | 0.06 | RMSprop | rms prop
Adagrad | адаград, ada grad | 0.035 | Adagrad | ada grad
Gradient Descent | градиентный спуск, gd, batch gradient descent, mini batch gradient descent, minibatch gradient descent | 0.03 | Gradient descent | gd, batch gradient descent, mini batch gradient descent
Momentum | момент, sgd with momentum, sgd momentum, метод момента, импульс, сгд с моментом | 0.025 | Momentum | sgd with momentum, sgd momentum
Adadelta | ададельта, ada delta | 0.02 | Adadelta | ada delta
Nesterov Accelerated Gradient | nag, nesterov, нестеров, ускоренный градиент нестерова, nesterov momentum | 0.015 | Nesterov accelerated gradient | nag, nesterov, nesterov momentum
L-BFGS | lbfgs, bfgs, л-бфгс, лбфгс | 0.012 | L-BFGS | lbfgs, bfgs
Nadam | надам | 0.008 | Nadam |
Adamax | адамакс | 0.008 | Adamax |
AMSGrad | ams grad, амсград | 0.006 | AMSGrad | ams grad
RAdam | rectified adam, радам | 0.006 | RAdam | rectified adam
LAMB | ламб, lamb optimizer | 0.004 | LAMB | lamb optimizer
LARS | ларс, lars optimizer | 0.003 | LARS | lars optimizer
Lion | лион, lion optimizer, evolved sign momentum | 0.004 | Lion | lion optimizer, evolved sign momentum
Adafactor | адафактор | 0.004 | Adafactor |
Lookahead | lookahead optimizer, лукахед | 0.003 | Lookahead | lookahead optimizer
Ranger | рейнджер, ranger optimizer | 0.003 | Ranger | ranger optimizer
AdaBelief | адабилиф | 0.003 | AdaBelief |
Shampoo | шампунь, shampoo optimizer | 0.003 | Shampoo | shampoo optimizer
Sophia | софия, sophia optimizer | 0.0025 | Sophia | sophia optimizer
Muon | мюон, muon optimizer | 0.003 | Muon | muon optimizer
Yogi | yogi optimizer | 0.0012 | Yogi | yogi optimizer
NovoGrad | novo grad, новоград | 0.0012 | NovoGrad | novo grad
AdaHessian | ada hessian | 0.001 | AdaHessian | ada hessian
Rprop | resilient backpropagation, resilient propagation, рпроп | 0.0015 | Rprop | resilient backpropagation, resilient propagation
Adan | adan optimizer | 0.001 | Adan |
Prodigy | prodigy optimizer, продиджи | 0.001 | Prodigy | prodigy optimizer
AdaBound | ada bound | 0.001 | AdaBound | ada bound
QHAdam | qh adam, quasi hyperbolic adam | 0.0006 | QHAdam | qh adam
DiffGrad | diff grad | 0.0006 | DiffGrad | diff grad
AdaMod | ada mod | 0.0005 | AdaMod | ada mod
signSGD | sign sgd | 0.001 | signSGD | sign sgd
Schedule-Free | schedule free, schedulefree, schedule free adamw | 0.0006 | Schedule-Free | schedule free, schedule free adamw
SOAP | soap optimizer | 0.0006 | SOAP | soap optimizer
MADGRAD | mad grad, мэдград | 0.0006 | MADGRAD | mad grad
SM3 | sm3 optimizer | 0.0005 | SM3 | sm3 optimizer
FTRL | follow the regularized leader, ftrl proximal, ftrl optimizer | 0.0025 | FTRL | follow the regularized leader, ftrl proximal
ASGD | averaged sgd, averaged stochastic gradient descent, асгд | 0.0012 | ASGD | averaged sgd
SparseAdam | sparse adam | 0.0008 | SparseAdam | sparse adam
Conjugate Gradient | cg, метод сопряжённых градиентов, метод сопряженных градиентов, сопряженные градиенты | 0.003 | Conjugate gradient | cg, conjugate gradient method
Levenberg-Marquardt | левенберг-марквардт, левенберг марквардт, lm, levenberg marquardt, lm algorithm | 0.003 | Levenberg-Marquardt | levenberg marquardt, lm
Newton's Method | метод ньютона, ньютон, newton, newton method, newtons method | 0.004 | Newton's method | newton, newton method
Gauss-Newton | гаусс ньютон, гаусса ньютона, gauss newton | 0.001 | Gauss-Newton | gauss newton
K-FAC | kfac, k fac, kronecker factored approximate curvature | 0.0012 | K-FAC | kfac, k fac
Natural Gradient | натуральный градиент, естественный градиент, natural gradient descent | 0.0015 | Natural gradient | natural gradient descent
Hessian-Free | hessian free, hessian free optimization, гессиан фри | 0.0008 | Hessian-free | hessian free, hessian free optimization
Evolution Strategies | es, эволюционные стратегии, openai es, evolution strategy | 0.001 | Evolution strategies | es, evolution strategy
Genetic Algorithm | генетический алгоритм, ga, neuroevolution, нейроэволюция | 0.002 | Genetic algorithm | ga, neuroevolution
Simulated Annealing | имитация отжига, метод отжига, отжиг | 0.0012 | Simulated annealing | annealing
Particle Swarm Optimization | pso, роевой алгоритм, метод роя частиц | 0.001 | Particle swarm optimization | pso
Fromage | фромаж | 0.0004 | Fromage |
Apollo | apollo optimizer, аполло | 0.0005 | Apollo | apollo optimizer
Adai | adai optimizer | 0.0004 | Adai | adai optimizer
Adam-mini | adam mini, адам мини | 0.0006 | Adam-mini | adam mini
Padam | partially adaptive momentum, падам | 0.0005 | Padam | partially adaptive momentum
AMSBound | ams bound | 0.0005 | AMSBound | ams bound
Ranger21 | ranger 21 | 0.0005 | Ranger21 | ranger 21
SWATS | swats optimizer | 0.0004 | SWATS | swats optimizer
Quickprop | quick prop, квикпроп | 0.0006 | Quickprop | quick prop
Tiger | tiger optimizer | 0.0004 | Tiger | tiger optimizer
Delta-Bar-Delta | delta bar delta | 0.0003 | Delta-Bar-Delta | delta bar delta
"""
ROWS3 = [
    ("backpropagation", "это способ вычисления градиентов, а не оптимизатор", "a way of computing gradients, not an optimizer"),
    ("обратное распространение ошибки", "это способ вычисления градиентов, а не оптимизатор", "backprop", "a way of computing gradients, not an optimizer"),
    ("mse", "это функция потерь, а не оптимизатор", "a loss function, not an optimizer"),
    ("cross entropy", "это функция потерь, а не оптимизатор", "a loss function, not an optimizer"),
    ("relu", "это функция активации, а не оптимизатор", "an activation function, not an optimizer"),
    ("dropout", "это регуляризация, а не оптимизатор", "a regulariser, not an optimizer"),
    ("batch norm", "это слой нормализации, а не оптимизатор", "a normalisation layer, not an optimizer"),
    ("learning rate", "это гиперпараметр, а не оптимизатор", "a hyperparameter, not an optimizer"),
    ("оптимизатор", "нужно назвать конкретный алгоритм", "optimizer", "name a specific algorithm"),
]

# ---------------- i10r4 SQL function ----------------
# Golden: en.wikipedia.org/wiki/Soundex (read 2026-12-31): "Soundex was developed by Robert C. Russell and Margaret
# King Odell and patented in 1918 and 1922."
R4 = """
COUNT | каунт, count(), count(*), count distinct | 0.24 | COUNT |
SUM | сумм, сум, sum(), сумма | 0.12 | SUM |
AVG | эйвиджи, avg(), среднее | 0.07 | AVG | average
MAX | макс, max(), максимум | 0.05 | MAX |
MIN | мин, min(), минимум | 0.04 | MIN |
COALESCE | коалеск, коалес, coalesce(), койлеск | 0.045 | COALESCE |
CONCAT | конкат, concat(), concat ws | 0.025 | CONCAT |
SUBSTRING | substr, субстринг, substring(), substr() | 0.025 | SUBSTRING | substr
LENGTH | len, length(), char length, character length, длина | 0.02 | LENGTH | len, char length
UPPER | upper(), аппер | 0.012 | UPPER |
LOWER | lower(), лоуэр | 0.012 | LOWER |
TRIM | trim(), трим | 0.012 | TRIM |
ROUND | round(), раунд, округление | 0.015 | ROUND |
NOW | now(), нау | 0.012 | NOW |
CAST | cast(), каст | 0.015 | CAST |
CONVERT | convert(), конверт | 0.006 | CONVERT |
ROW_NUMBER | row number, rownumber, row_number(), ровнамбер | 0.03 | ROW_NUMBER | row number, rownumber
RANK | rank(), ранк | 0.012 | RANK |
DENSE_RANK | dense rank, denserank, дэнс ранк | 0.01 | DENSE_RANK | dense rank, denserank
LAG | лаг, lag() | 0.012 | LAG |
LEAD | лид, lead() | 0.01 | LEAD |
NTILE | n tile, нтайл | 0.003 | NTILE | n tile
FIRST_VALUE | first value, firstvalue | 0.003 | FIRST_VALUE | first value, firstvalue
LAST_VALUE | last value, lastvalue | 0.003 | LAST_VALUE | last value, lastvalue
NTH_VALUE | nth value | 0.001 | NTH_VALUE | nth value
NULLIF | нуллиф, nullif() | 0.012 | NULLIF |
IFNULL | if null, ifnull() | 0.01 | IFNULL | if null
ISNULL | is null, isnull() | 0.008 | ISNULL | is null
NVL | нвл, nvl() | 0.008 | NVL |
NVL2 | nvl 2 | 0.002 | NVL2 | nvl 2
IF | if(), иф | 0.006 | IF |
IIF | iif(), ииф | 0.004 | IIF |
DECODE | decode(), декод | 0.003 | DECODE |
DATEDIFF | date diff, date_diff, datediff() | 0.012 | DATEDIFF | date diff, date_diff
DATEADD | date add, date_add, dateadd() | 0.008 | DATEADD | date add, date_add
DATE_TRUNC | date trunc, datetrunc, date_trunc() | 0.01 | DATE_TRUNC | date trunc, datetrunc
EXTRACT | extract(), экстракт | 0.008 | EXTRACT |
DATEPART | date part, date_part, datepart() | 0.006 | DATEPART | date part, date_part
DATENAME | date name | 0.0015 | DATENAME | date name
DATE_FORMAT | date format, dateformat | 0.004 | DATE_FORMAT | date format, dateformat
STR_TO_DATE | str to date | 0.001 | STR_TO_DATE | str to date
TO_CHAR | to char, tochar | 0.006 | TO_CHAR | to char, tochar
TO_DATE | to date, todate | 0.006 | TO_DATE | to date, todate
TO_NUMBER | to number | 0.002 | TO_NUMBER | to number
TO_TIMESTAMP | to timestamp | 0.002 | TO_TIMESTAMP | to timestamp
GETDATE | get date, getdate() | 0.008 | GETDATE | get date
SYSDATE | sys date, sysdate() | 0.003 | SYSDATE | sys date
CURRENT_DATE | current date, currentdate | 0.006 | CURRENT_DATE | current date
CURRENT_TIMESTAMP | current timestamp, currenttimestamp | 0.006 | CURRENT_TIMESTAMP | current timestamp
EOMONTH | eo month, end of month | 0.002 | EOMONTH | eo month
ADD_MONTHS | add months, addmonths | 0.002 | ADD_MONTHS | add months
MONTHS_BETWEEN | months between | 0.0015 | MONTHS_BETWEEN | months between
YEAR | year(), год | 0.005 | YEAR |
MONTH | month(), месяц | 0.004 | MONTH |
DAY | day(), день | 0.003 | DAY |
AGE | age(), возраст | 0.0015 | AGE |
REPLACE | replace(), реплейс | 0.015 | REPLACE |
LEFT | left(), лефт | 0.006 | LEFT |
RIGHT | right(), райт | 0.005 | RIGHT |
LTRIM | ltrim(), л трим | 0.003 | LTRIM |
RTRIM | rtrim(), р трим | 0.003 | RTRIM |
CHARINDEX | char index, charindex() | 0.004 | CHARINDEX | char index
POSITION | position(), позиция | 0.003 | POSITION |
INSTR | instr(), инстр | 0.004 | INSTR |
LOCATE | locate() | 0.0015 | LOCATE |
STRING_AGG | string agg, stringagg | 0.01 | STRING_AGG | string agg, stringagg
GROUP_CONCAT | group concat, groupconcat | 0.008 | GROUP_CONCAT | group concat, groupconcat
LISTAGG | list agg, листагг | 0.005 | LISTAGG | list agg
ARRAY_AGG | array agg, arrayagg | 0.007 | ARRAY_AGG | array agg, arrayagg
JSON_EXTRACT | json extract | 0.003 | JSON_EXTRACT | json extract
JSON_VALUE | json value | 0.002 | JSON_VALUE | json value
ABS | abs(), абс | 0.008 | ABS |
CEIL | ceiling, ceil(), ceiling() | 0.005 | CEIL | ceiling
FLOOR | floor(), флор | 0.005 | FLOOR |
POWER | pow, power(), pow() | 0.003 | POWER | pow
SQRT | sqrt(), корень | 0.003 | SQRT |
MOD | mod(), остаток | 0.003 | MOD |
RAND | random, rand(), random() | 0.004 | RAND | random
GREATEST | greatest() | 0.004 | GREATEST |
LEAST | least() | 0.004 | LEAST |
SIGN | sign() | 0.0015 | SIGN |
TRUNC | trunc(), truncate | 0.003 | TRUNC | truncate
EXP | exp() | 0.001 | EXP |
LN | ln() | 0.001 | LN |
LOG | log() | 0.002 | LOG |
PI | pi() | 0.001 | PI |
STDDEV | std, stddev(), stdev, stddev_pop, stddev_samp | 0.005 | STDDEV | std, stdev
VARIANCE | var, variance(), var_pop, var_samp | 0.003 | VARIANCE | var
MEDIAN | median(), медиана | 0.004 | MEDIAN |
PERCENTILE_CONT | percentile cont, percentile_disc, percentile disc | 0.004 | PERCENTILE_CONT | percentile cont
PERCENT_RANK | percent rank | 0.002 | PERCENT_RANK | percent rank
CUME_DIST | cume dist | 0.0015 | CUME_DIST | cume dist
CORR | corr() | 0.0012 | CORR |
LPAD | lpad() | 0.002 | LPAD |
RPAD | rpad() | 0.002 | RPAD |
INITCAP | init cap | 0.001 | INITCAP | init cap
TRANSLATE | translate() | 0.0012 | TRANSLATE |
REVERSE | reverse() | 0.002 | REVERSE |
REPEAT | repeat() | 0.0012 | REPEAT |
ASCII | ascii() | 0.001 | ASCII |
REGEXP_REPLACE | regexp replace | 0.003 | REGEXP_REPLACE | regexp replace
REGEXP_LIKE | regexp like | 0.0015 | REGEXP_LIKE | regexp like
STRING_SPLIT | string split | 0.002 | STRING_SPLIT | string split
UNNEST | unnest() | 0.003 | UNNEST |
GENERATE_SERIES | generate series | 0.002 | GENERATE_SERIES | generate series
FORMAT | format() | 0.002 | FORMAT |
TRY_CAST | try cast | 0.001 | TRY_CAST | try cast
TRY_CONVERT | try convert | 0.001 | TRY_CONVERT | try convert
NEWID | new id, newid() | 0.0015 | NEWID | new id
HASHBYTES | hash bytes | 0.0008 | HASHBYTES | hash bytes
MD5 | md5() | 0.0015 | MD5 |
LAST_INSERT_ID | last insert id | 0.0015 | LAST_INSERT_ID | last insert id
SCOPE_IDENTITY | scope identity | 0.0008 | SCOPE_IDENTITY | scope identity
ROW_COUNT | row count | 0.0006 | ROW_COUNT | row count
BIT_AND | bit and | 0.0004 | BIT_AND | bit and
BOOL_AND | bool and | 0.0004 | BOOL_AND | bool and
CHECKSUM | check sum | 0.0005 | CHECKSUM | check sum
REGR_SLOPE | regr slope | 0.0003 | REGR_SLOPE | regr slope
DIFFERENCE | difference() | 0.0008 | DIFFERENCE |
SOUNDEX | саундекс, soundex(), soundex function | 0.0015 | SOUNDEX | soundex function
"""
ROWS4 = [
    ("select", "это оператор, а не функция", "a statement, not a function"),
    ("where", "это условие запроса, а не функция", "a clause, not a function"),
    ("join", "это оператор объединения, а не функция", "a join clause, not a function"),
    ("group by", "это конструкция запроса, а не функция", "a query clause, not a function"),
    ("case", "это выражение, а не функция", "an expression, not a function"),
    ("distinct", "это модификатор запроса, а не функция", "a query modifier, not a function"),
    ("having", "это конструкция запроса, а не функция", "a query clause, not a function"),
    ("over", "это часть оконной функции, а не отдельная функция", "part of a window function, not a function of its own"),
    ("функция", "нужно назвать конкретную функцию", "function", "name a specific function"),
]

# ---------------- i10r5 error or exception ----------------
# Golden: en.wikipedia.org/wiki/Guru_Meditation (read 2026-12-31): "Guru Meditation is an error notice originally
# displayed by the Amiga computer when it crashes." / "The term 'Guru Meditation Error' originated as an in-house
# joke in Amiga's early days": developers invented a relaxation game, sitting cross-legged on the Joyboard (an Atari
# 2600 controller); "If the player moved too much, a 'guru meditation' error occurred."
R5 = """
Segmentation fault | segfault, сегфолт, ошибка сегментации, segmentation fault core dumped, sigsegv, сегментация, segmentation violation | 0.15 | Segmentation fault | segfault, sigsegv
NullPointerException | npe, null pointer exception, null pointer, нулл поинтер, нулевой указатель | 0.22 | NullPointerException | npe, null pointer exception, null pointer
404 Not Found | 404, 404 error, ошибка 404, not found, страница не найдена | 0.09 | 404 Not Found | 404, 404 error, not found
Blue Screen of Death | bsod, синий экран, синий экран смерти, blue screen, экран смерти, stop error | 0.05 | Blue Screen of Death | bsod, blue screen, stop error
Stack overflow | stackoverflowerror, stack overflow error, переполнение стека, stackoverflow | 0.035 | Stack overflow | stackoverflowerror, stack overflow error
Kernel panic | паника ядра, кернел паник | 0.03 | Kernel panic |
OutOfMemoryError | out of memory, oom, outofmemoryerror, нехватка памяти, java heap space, memoryerror | 0.025 | OutOfMemoryError | out of memory, oom, memoryerror
TypeError | type error, тайп эррор, ошибка типа | 0.025 | TypeError | type error
IndexError | index error, индекс эррор, list index out of range | 0.02 | IndexError | index error, list index out of range
KeyError | key error, кей эррор | 0.015 | KeyError | key error
ValueError | value error, валью эррор | 0.015 | ValueError | value error
AttributeError | attribute error | 0.015 | AttributeError | attribute error
ZeroDivisionError | zero division error, деление на ноль, division by zero, zerodivisionerror, arithmeticexception | 0.02 | ZeroDivisionError | zero division error, division by zero
SyntaxError | syntax error, синтаксическая ошибка, синтакс эррор | 0.02 | SyntaxError | syntax error
IndentationError | indentation error | 0.01 | IndentationError | indentation error
NameError | name error | 0.01 | NameError | name error
ImportError | import error | 0.008 | ImportError | import error
ModuleNotFoundError | module not found error, modulenotfounderror, no module named | 0.012 | ModuleNotFoundError | module not found error, no module named
FileNotFoundError | file not found error, file not found, filenotfoundexception, файл не найден | 0.01 | FileNotFoundError | file not found error, file not found, filenotfoundexception
RecursionError | recursion error, maximum recursion depth exceeded | 0.006 | RecursionError | recursion error, maximum recursion depth exceeded
KeyboardInterrupt | keyboard interrupt | 0.003 | KeyboardInterrupt | keyboard interrupt
StopIteration | stop iteration | 0.003 | StopIteration | stop iteration
AssertionError | assertion error | 0.005 | AssertionError | assertion error
RuntimeError | runtime error, ошибка времени выполнения, рантайм эррор | 0.01 | RuntimeError | runtime error
NotImplementedError | not implemented error, notimplementedexception | 0.003 | NotImplementedError | not implemented error, notimplementedexception
UnboundLocalError | unbound local error | 0.002 | UnboundLocalError | unbound local error
OverflowError | overflow error, integer overflow, переполнение | 0.005 | OverflowError | overflow error, integer overflow
PermissionError | permission error | 0.003 | PermissionError | permission error
TimeoutError | timeout error, timeout, таймаут | 0.005 | TimeoutError | timeout error, timeout
UnicodeDecodeError | unicode decode error, unicodeencodeerror, кракозябры | 0.006 | UnicodeDecodeError | unicode decode error, unicodeencodeerror
ArrayIndexOutOfBoundsException | array index out of bounds, indexoutofboundsexception, выход за границы массива, out of bounds, arrayindexoutofbounds | 0.012 | ArrayIndexOutOfBoundsException | array index out of bounds, out of bounds
ClassCastException | class cast exception | 0.005 | ClassCastException | class cast exception
NumberFormatException | number format exception | 0.003 | NumberFormatException | number format exception
IllegalArgumentException | illegal argument exception | 0.004 | IllegalArgumentException | illegal argument exception
IllegalStateException | illegal state exception | 0.002 | IllegalStateException | illegal state exception
ConcurrentModificationException | concurrent modification exception | 0.004 | ConcurrentModificationException | concurrent modification exception
NoSuchElementException | no such element exception | 0.0015 | NoSuchElementException | no such element exception
IOException | io exception | 0.003 | IOException | io exception
ClassNotFoundException | class not found exception | 0.004 | ClassNotFoundException | class not found exception
NoClassDefFoundError | no class def found error | 0.002 | NoClassDefFoundError | no class def found error
InterruptedException | interrupted exception | 0.0015 | InterruptedException | interrupted exception
UnsupportedOperationException | unsupported operation exception | 0.0015 | UnsupportedOperationException | unsupported operation exception
NullReferenceException | null reference exception, object reference not set to an instance of an object | 0.025 | NullReferenceException | null reference exception, object reference not set to an instance of an object
InvalidCastException | invalid cast exception | 0.002 | InvalidCastException | invalid cast exception
IndexOutOfRangeException | index out of range exception, index out of range | 0.004 | IndexOutOfRangeException | index out of range exception, index out of range
StackOverflowException | stack overflow exception | 0.0015 | StackOverflowException | stack overflow exception
DivideByZeroException | divide by zero exception, divide by zero | 0.003 | DivideByZeroException | divide by zero exception, divide by zero
KeyNotFoundException | key not found exception | 0.0015 | KeyNotFoundException | key not found exception
ArgumentNullException | argument null exception | 0.002 | ArgumentNullException | argument null exception
InvalidOperationException | invalid operation exception | 0.002 | InvalidOperationException | invalid operation exception
FormatException | format exception | 0.0015 | FormatException | format exception
SQLException | sql exception | 0.002 | SQLException | sql exception
undefined is not a function | is not a function, x is not a function | 0.01 | undefined is not a function | is not a function
Cannot read properties of undefined | cannot read property of undefined, cannot read property, undefined is not an object | 0.012 | Cannot read properties of undefined | cannot read property of undefined, cannot read property
ReferenceError | reference error, is not defined, x is not defined | 0.005 | ReferenceError | reference error, is not defined
RangeError | range error, maximum call stack size exceeded, call stack size exceeded | 0.002 | RangeError | range error, maximum call stack size exceeded
Bus error | sigbus, ошибка шины | 0.003 | Bus error | sigbus
General protection fault | gpf, gp fault | 0.003 | General protection fault | gpf, gp fault
Page fault | страничная ошибка, page fault in nonpaged area | 0.003 | Page fault | page fault in nonpaged area
Access violation | 0xc0000005, нарушение доступа | 0.005 | Access violation | 0xc0000005
Stack smashing detected | stack smashing | 0.0012 | Stack smashing detected | stack smashing
Double free | double free or corruption | 0.0015 | Double free | double free or corruption
Buffer overflow | переполнение буфера | 0.012 | Buffer overflow |
Illegal instruction | sigill, illegal instruction core dumped | 0.0015 | Illegal instruction | sigill
Floating point exception | sigfpe, floating point exception core dumped | 0.0015 | Floating point exception | sigfpe
Broken pipe | epipe, sigpipe, broken pipe error, сломанная труба | 0.003 | Broken pipe | epipe, sigpipe
Permission denied | access denied, eacces, отказано в доступе, доступ запрещён, доступ запрещен | 0.01 | Permission denied | access denied, eacces
No such file or directory | enoent, нет такого файла или каталога, нет такого файла | 0.005 | No such file or directory | enoent
Connection refused | econnrefused, connection refused error, соединение отклонено | 0.006 | Connection refused | econnrefused
Connection reset by peer | econnreset, connection reset | 0.003 | Connection reset by peer | econnreset, connection reset
Connection timed out | etimedout, connection timeout, ошибка таймаута соединения | 0.004 | Connection timed out | etimedout, connection timeout
Address already in use | eaddrinuse, port already in use, порт занят | 0.003 | Address already in use | eaddrinuse, port already in use
Too many open files | emfile, too many open files error | 0.0015 | Too many open files | emfile
500 Internal Server Error | 500, 500 error, ошибка 500, internal server error | 0.03 | 500 Internal Server Error | 500, 500 error, internal server error
502 Bad Gateway | 502, bad gateway | 0.008 | 502 Bad Gateway | 502, bad gateway
503 Service Unavailable | 503, service unavailable | 0.008 | 503 Service Unavailable | 503, service unavailable
504 Gateway Timeout | 504, gateway timeout | 0.005 | 504 Gateway Timeout | 504, gateway timeout
403 Forbidden | 403, forbidden | 0.015 | 403 Forbidden | 403, forbidden
401 Unauthorized | 401, unauthorized | 0.006 | 401 Unauthorized | 401, unauthorized
418 I'm a teapot | 418, im a teapot, i'm a teapot, я чайник, 418 teapot | 0.005 | 418 I'm a teapot | 418, i'm a teapot, im a teapot
Deadlock | deadlock detected, взаимная блокировка, дедлок, мёртвая блокировка | 0.008 | Deadlock | deadlock detected
Race condition | гонка, состояние гонки, гонка данных, data race | 0.006 | Race condition | data race
Kernel oops | oops, linux oops | 0.0012 | Kernel oops | oops, linux oops
Sad Mac | грустный мак | 0.001 | Sad Mac |
Red Screen of Death | rsod, красный экран смерти, красный экран | 0.0015 | Red Screen of Death | rsod
Abort, Retry, Fail? | abort retry ignore | 0.001 | Abort, Retry, Fail? | abort retry ignore
Aw, Snap! | aw snap chrome, ой всё сломалось | 0.0015 | Aw, Snap! | aw snap chrome
ERR_NAME_NOT_RESOLVED | err name not resolved, name not resolved, dns error | 0.0015 | ERR_NAME_NOT_RESOLVED | err name not resolved
ORA-00942 | ora 00942, table or view does not exist | 0.0012 | ORA-00942 | ora 00942, table or view does not exist
ERROR 1064 | error 1064, 1064, mysql 1064 | 0.0008 | ERROR 1064 | 1064, mysql 1064
ERROR 1045 | error 1045, 1045, access denied for user | 0.0008 | ERROR 1045 | 1045, access denied for user
nil pointer dereference | nil pointer, go nil pointer, panic nil pointer dereference | 0.003 | nil pointer dereference | nil pointer, go nil pointer
Go panic | panic, паника, runtime panic, panic go, goroutine panic | 0.003 | Go panic | panic, runtime panic
Core dumped | core dump, дамп памяти | 0.006 | Core dumped | core dump
Heap corruption | повреждение кучи | 0.0012 | Heap corruption |
Guru Meditation | guru meditation error, гуру медитейшн, медитация гуру | 0.0008 | Guru Meditation | guru meditation error
"""
ROWS5 = [
    ("баг", "это общее название дефекта, а не ошибка с названием", "bug", "a general word for a defect, not a named error"),
    ("ошибка", "нужна ошибка с конкретным названием", "error", "a specific named error is needed"),
    ("исключение", "нужна ошибка с конкретным названием", "exception", "a specific named error is needed"),
    ("heisenbug", "это класс багов, а не ошибка с названием", "a class of bugs, not a named error"),
    ("вирус", "это вредоносная программа, а не ошибка", "virus", "malware, not an error"),
]

# ---------------- i10r6 cable or connector ----------------
# Golden: en.wikipedia.org/wiki/TOSLINK (read 2026-12-31): "Toshiba originally created TOSLINK to connect their CD
# players to the receivers they manufactured, for PCM audio streams." The name is "derived from TOShiba-LINK".
R6 = """
USB-C | usb c, usbc, type c, type-c, usb type c, usb type-c, тайп си, юсб си | 0.19 | USB-C | usb c, type c, usb type c
HDMI | эйчдиэмай, хдми | 0.17 | HDMI | hdmi cable
USB-A | usb, usb a, usb type a, type a, type-a, юсб, usb 2.0, usb 3.0, usb 3.1, usb3 | 0.07 | USB-A | usb, type a, usb 2.0, usb 3.0
Ethernet | ethernet cable, эзернет, витая пара, патч корд, patch cord, patch cable, lan кабель, lan cable, utp | 0.05 | Ethernet | ethernet cable, twisted pair, patch cord, patch cable, lan cable
RJ45 | rj 45, 8p8c, rj45 connector | 0.04 | RJ45 | rj 45, 8p8c
VGA | вга, d-sub, d sub, dsub, vga cable, db15 | 0.045 | VGA | d sub, dsub, db15
DVI | дви, dvi-d, dvi d, dvi-i, dvi i | 0.025 | DVI | dvi d, dvi i
DisplayPort | display port, дисплейпорт, dp | 0.035 | DisplayPort | display port, dp
Lightning | лайтнинг, apple lightning | 0.03 | Lightning |
Micro USB | micro-usb, microusb, микро юсб, micro usb b, micro-b | 0.03 | Micro USB | micro-usb, microusb, micro b
Mini USB | mini-usb, miniusb, мини юсб | 0.012 | Mini USB | mini-usb, miniusb
USB-B | usb b, usb type b, type b, type-b | 0.01 | USB-B | usb b, type b
Thunderbolt | тандерболт, thunderbolt 3, thunderbolt 4 | 0.02 | Thunderbolt | thunderbolt 3, thunderbolt 4
FireWire | файрвайр, ieee 1394, i.link, ilink | 0.012 | FireWire | ieee 1394, i link, ilink
SATA | сата, serial ata | 0.025 | SATA | serial ata
eSATA | esata, есата | 0.004 | eSATA |
IDE | pata, parallel ata, ide cable, ide шлейф | 0.008 | IDE | pata, parallel ata
SCSI | скази, scsi cable | 0.007 | SCSI | scsi cable
PS/2 | ps2, ps 2, пс2, пс/2 | 0.012 | PS/2 | ps2, ps 2
RS-232 | rs232, rs 232, com port, com порт, serial port, serial, последовательный порт, com | 0.012 | RS-232 | rs232, rs 232, serial port, serial, com port
DB-9 | db9, db 9, d-sub 9 | 0.01 | DB-9 | db9, db 9
DB-25 | db25, db 25 | 0.004 | DB-25 | db25, db 25
Parallel port | lpt, lpt порт, параллельный порт, lpt1 | 0.005 | Parallel port | lpt, lpt1
Centronics | центроникс, centronics 36 | 0.0015 | Centronics |
3.5 mm jack | jack, 3.5 jack, jack 3.5, mini jack, мини джек, джек, minijack, aux, 3.5 мм, trs, aux кабель, 3.5mm | 0.04 | 3.5 mm jack | jack, 3.5 jack, mini jack, minijack, aux, trs, 3.5mm
6.35 mm jack | 6.35 jack, 6.35, 1/4 inch jack, quarter inch jack, большой джек, 6.3 mm jack | 0.004 | 6.35 mm jack | 6.35 jack, quarter inch jack
XLR | xlr cable, икс эл ар, canon connector | 0.006 | XLR | xlr cable
RCA | rca cable, тюльпан, тюльпаны, rca connector | 0.025 | RCA | rca cable, rca connector
S-Video | s video, svideo, с-видео | 0.006 | S-Video | s video, svideo
Composite video | composite, композитный, композитный кабель | 0.004 | Composite video | composite
Component video | component, компонентный, ypbpr | 0.003 | Component video | component, ypbpr
SCART | скарт, euroconnector | 0.004 | SCART | euroconnector
TOSLINK | тослинк, optical audio, оптический аудио, оптика, optical cable, s/pdif optical | 0.0015 | TOSLINK | optical audio, optical cable
Coaxial cable | coax, коаксиал, коаксиальный кабель, coaxial | 0.02 | Coaxial cable | coax, coaxial
BNC | бнц, bnc connector | 0.006 | BNC | bnc connector
F connector | f-connector, f коннектор, f-разъём, f разъем | 0.003 | F connector | f-connector
RJ11 | rj 11, 6p2c, 6p4c, телефонный разъём, телефонный разъем | 0.008 | RJ11 | rj 11, 6p2c
Optical fiber | fiber optic, оптоволокно, оптический кабель, fibre optic cable, fiber optic cable | 0.02 | Optical fiber | fiber optic, fiber optic cable
LC connector | lc, lc разъём, lc разъем | 0.003 | LC connector | lc
SC connector | sc, sc разъём, sc разъем | 0.003 | SC connector | sc
ST connector | st connector | 0.0012 | ST connector | st
MPO | mpo connector, mtp | 0.0008 | MPO | mpo connector, mtp
Molex | молекс, molex connector | 0.008 | Molex | molex connector
ATX 24-pin | atx, atx 24 pin, 24 pin | 0.003 | ATX 24-pin | atx, 24 pin
PCIe power | pcie power, pci e power, 6+2, 6 pin, 8 pin, pcie 8 pin, 12vhpwr, 12v 2x6, 12v-2x6 | 0.004 | PCIe power | pci e power, 8 pin, 12vhpwr
EPS12V | eps, eps 8 pin, cpu power, cpu 4+4 | 0.0012 | EPS12V | eps, cpu power
SFP | sfp+, сфп, sfp module, qsfp, qsfp+, sfp28 | 0.006 | SFP | sfp+, qsfp
Cat5e | cat 5e, cat5, cat 5, категория 5e, cat5e кабель | 0.012 | Cat5e | cat 5e, cat5, cat 5
Cat6 | cat 6, cat6a, cat 6a, cat7, cat 7, cat8, cat 8 | 0.01 | Cat6 | cat 6, cat6a, cat7, cat8
Twinax | twinaxial, твинакс | 0.001 | Twinax | twinaxial
AUI | aui cable, attachment unit interface | 0.0012 | AUI | aui cable
Thinnet | 10base2, 10 base 2, thin ethernet, тонкий коаксиал, 10base-2 | 0.0015 | Thinnet | 10base2, thin ethernet
Thicknet | 10base5, 10 base 5, thick ethernet, толстый коаксиал | 0.0008 | Thicknet | 10base5, thick ethernet
Apple 30-pin | 30 pin, 30-pin, apple 30 pin, dock connector, 30-pin dock connector | 0.008 | Apple 30-pin | 30 pin, dock connector
MagSafe | магсейф, mag safe, magsafe 2 | 0.006 | MagSafe | mag safe
ADB | apple desktop bus, adb apple, apple adb | 0.0012 | ADB | apple desktop bus
Mini-DIN | mini din, мини дин | 0.002 | Mini-DIN | mini din
DIN connector | din, din 5, din-5, midi, midi din, миди | 0.003 | DIN connector | din, din 5, midi din, midi
Micro HDMI | micro-hdmi, микро hdmi | 0.0035 | Micro HDMI | micro-hdmi
Mini HDMI | mini-hdmi, мини hdmi | 0.0035 | Mini HDMI | mini-hdmi
Mini DisplayPort | mini displayport, minidp, mini dp, мини дисплейпорт | 0.004 | Mini DisplayPort | mini dp, minidp
OCuLink | окулинк | 0.0006 | OCuLink |
Barrel jack | dc jack, dc connector, круглый разъём питания, разъём питания, dc plug, barrel plug | 0.008 | Barrel jack | dc jack, dc connector, barrel plug
IEC C13 | c13, iec 60320, kettle lead, iec c14, c14 | 0.003 | IEC C13 | c13, iec 60320, kettle lead
Banana plug | banana, банан, banana connector | 0.0004 | Banana plug | banana, banana connector
Token Ring | токен ринг, ibm token ring | 0.0008 | Token Ring | ibm token ring
"""
ROWS6 = [
    ("wifi", "это беспроводная связь, а не кабель или разъём", "wireless, not a cable or a connector"),
    ("wi-fi", "это беспроводная связь, а не кабель или разъём", "wi fi", "wireless, not a cable or a connector"),
    ("bluetooth", "это беспроводная связь, а не кабель или разъём", "wireless, not a cable or a connector"),
    ("кабель", "нужно назвать конкретный тип", "cable", "name a specific type"),
    ("провод", "нужно назвать конкретный тип", "wire", "name a specific type"),
    ("разъём", "нужно назвать конкретный тип", "connector", "name a specific type"),
    ("usb flash", "это накопитель, а не кабель или разъём", "usb stick", "a storage stick, not a cable or a connector"),
    ("pcie", "это шина, а не кабель или разъём", "a bus, not a cable or a connector"),
]

# ---------------- i10r7 fictional tech company ----------------
# Golden: en.wikipedia.org/wiki/Mr._Robot (read 2026-12-31): "...the group aims to destroy all debt records by
# encrypting the financial data of E Corp, the largest conglomerate in the world." and "E Corp (which Elliot
# perceives as Evil Corp), which also happens to be Allsafe's biggest client."
R7 = """
Cyberdyne Systems | cyberdyne, кибердайн, кибердайн системс, cyberdyne systems corporation | 0.18 | Cyberdyne Systems | cyberdyne
Umbrella Corporation | umbrella, амбрелла, умбрелла, umbrella corp | 0.08 | Umbrella Corporation | umbrella, umbrella corp
Aperture Science | aperture, апертура, aperture laboratories, апертюр | 0.08 | Aperture Science | aperture, aperture laboratories
Weyland-Yutani | weyland yutani, вейланд-ютани, вейланд ютани, weyland corp, weyland | 0.07 | Weyland-Yutani | weyland yutani, weyland corp
Hooli | хули | 0.06 | Hooli |
Pied Piper | пайд пайпер, пэйд пайпер, пайдпайпер | 0.05 | Pied Piper | piedpiper
Stark Industries | старк индастриз, stark, старк | 0.05 | Stark Industries | stark
Initech | инитех | 0.04 | Initech |
Tyrell Corporation | tyrell, тайрелл, тирелл, tyrell corp | 0.04 | Tyrell Corporation | tyrell, tyrell corp
Black Mesa | блэк меса, black mesa research facility, black mesa labs | 0.03 | Black Mesa | black mesa research facility
Wayne Enterprises | wayne tech, уэйн энтерпрайзес, wayne industries | 0.03 | Wayne Enterprises | wayne tech
Arasaka | арасака, arasaka corporation | 0.03 | Arasaka | arasaka corporation
Buy n Large | bnl, buy and large, бай н ларж | 0.02 | Buy n Large | bnl, buy and large
Abstergo Industries | abstergo, абстерго | 0.02 | Abstergo Industries | abstergo
Vault-Tec | vault tec, волт-тек, волт тек | 0.015 | Vault-Tec | vault tec
OsCorp | озкорп, oscorp industries | 0.015 | OsCorp | oscorp industries
Omni Consumer Products | ocp, омни консьюмер продактс, omnicorp | 0.015 | Omni Consumer Products | ocp
LexCorp | lex corp, лекскорп, luthorcorp, lex luthor corp | 0.01 | LexCorp | lex corp, luthorcorp
ENCOM | энком, encom corporation, encom international | 0.01 | ENCOM | encom corporation
InGen | ин-джен, international genetic technologies | 0.01 | InGen | international genetic technologies
Shinra Electric Power Company | shinra, шинра, shinra inc, shinra electric power | 0.004 | Shinra Electric Power Company | shinra, shinra inc
Hyperion Corporation | hyperion, хайперион, hyperion corp | 0.008 | Hyperion Corporation | hyperion, hyperion corp
Militech | милитек, militech international | 0.005 | Militech | militech international
Massive Dynamic | массив динамик, massive dynamics | 0.006 | Massive Dynamic | massive dynamics
Delos Incorporated | delos, делос, delos inc | 0.006 | Delos Incorporated | delos, delos inc
RobCo Industries | robco, робко | 0.005 | RobCo Industries | robco
Sirius Cybernetics Corporation | sirius cybernetics, сириус кибернетикс, sirius cybernetics corp | 0.004 | Sirius Cybernetics Corporation | sirius cybernetics
MomCorp | mom corp, mom's friendly robot company, мамкорп, мамина корпорация, mom's friendly robot | 0.004 | MomCorp | mom corp, mom's friendly robot company
Wallace Corporation | wallace corp, уоллес корпорейшн, wallace | 0.004 | Wallace Corporation | wallace corp
Metacortex | метакортекс, meta cortex | 0.003 | Metacortex | meta cortex
Bluebook | blue book, блубук, блю бук | 0.002 | Bluebook | blue book
Innovative Online Industries | ioi, ай-о-ай, ioi corporation | 0.004 | Innovative Online Industries | ioi, ioi corporation
Rekall | рекол, rekall incorporated | 0.003 | Rekall | rekall incorporated
Pym Technologies | pym tech, пим технолоджис, pym | 0.003 | Pym Technologies | pym tech, pym
Veridian Dynamics | веридиан динамикс | 0.003 | Veridian Dynamics |
Zorg Industries | zorg, зорг индастриз | 0.002 | Zorg Industries | zorg
Tessier-Ashpool | tessier ashpool, тессье-эшпул, тессье эшпул | 0.002 | Tessier-Ashpool | tessier ashpool
Cardiff Electric | кардифф электрик, cardiff | 0.002 | Cardiff Electric | cardiff
Rossum Corporation | rossum, россум, rossums universal robots, r.u.r., rur, россумские универсальные роботы | 0.002 | Rossum Corporation | rossum, rossum's universal robots
Fontaine Futuristics | fontaine, фонтейн футуристикс | 0.001 | Fontaine Futuristics | fontaine
TriOptimum | trioptimum corporation, триоптимум | 0.001 | TriOptimum | trioptimum corporation
Versalife | версалайф, versalife corporation | 0.001 | Versalife |
Sarif Industries | sarif, сариф | 0.001 | Sarif Industries | sarif
Smithereen | смизерин, смизерен | 0.0015 | Smithereen |
E Corp | e-corp, ecorp, evil corp, ивил корп, е корп, э корп, эвил корп | 0.001 | E Corp | evil corp, ecorp, e-corp
Allsafe | allsafe cybersecurity, олсейф | 0.0004 | Allsafe | allsafe cybersecurity
Raviga | равига, raviga capital | 0.0006 | Raviga | raviga capital
Mutiny | мьютини | 0.0008 | Mutiny |
Callister Inc | callister, каллистер, callister incorporated | 0.0005 | Callister Inc | callister
Hosaka | хосака, hosaka corporation | 0.001 | Hosaka | hosaka corporation
Ono-Sendai | ono sendai, оно-сендай | 0.001 | Ono-Sendai | ono sendai
Biotechnica | биотехника | 0.0015 | Biotechnica |
Kang Tao | канг тао | 0.001 | Kang Tao |
Tricell | трайселл, tricell inc | 0.001 | Tricell | tricell inc
Ellingson Mineral Corporation | ellingson mineral, ellingson, эллингсон | 0.0008 | Ellingson Mineral Corporation | ellingson, ellingson mineral
Pharmakom | фармаком | 0.0005 | Pharmakom |
Protovision | протовижн | 0.0005 | Protovision |
Element Software | element, элемент софтвер | 0.0008 | Element Software | element
Armadyne | армадайн, armadyne corporation | 0.001 | Armadyne | armadyne corporation
Cybertronics | cybertronics manufacturing, кибертроникс | 0.001 | Cybertronics | cybertronics manufacturing
Tetravaal | тетравааль, тетравал | 0.001 | Tetravaal |
Nova Robotics | nova, нова роботикс | 0.001 | Nova Robotics | nova
Yoyodyne Propulsion Systems | yoyodyne, йойодайн | 0.0008 | Yoyodyne Propulsion Systems | yoyodyne
Gregarious Games | gregarious, грегариус геймс | 0.0008 | Gregarious Games | gregarious
Jupiter Mining Corporation | jmc, jupiter mining, юпитер майнинг | 0.0008 | Jupiter Mining Corporation | jmc, jupiter mining
Eurocorp | euro corp, еврокорп | 0.0005 | Eurocorp | euro corp
Ryan Industries | райан индастриз | 0.0005 | Ryan Industries |
"""
ROWS7 = [
    ("skynet", "это ИИ-система, а не компания", "an AI system, not a company"),
    ("hal 9000", "это компьютер, а не компания", "a computer, not a company"),
    ("contoso", "это учебная компания из примеров Microsoft, а не из фильма, сериала, книги или игры", "a sample company from Microsoft docs, not from a film, series, book or game"),
    ("acme", "это вымышленная компания, но не IT", "a fictional company, but not a tech one"),
    ("google", "это настоящая компания", "a real company"),
    ("компания", "нужно назвать конкретную компанию", "company", "name a specific company"),
]

rare = [
    P("i10r1", "Назовите стриминговый сервис", "Видео, музыка или игры, любой страны",
      "Name a streaming service", "Video, music or games, any country",
      ["сервис", "стриминговый сервис", "стриминг", "платформа"], ["service", "streaming service", "streaming", "platform", "the", "a"], R1, ROWS1,
      "Засчитывать стриминговые сервисы видео, музыки и игр любой страны, в том числе трансляции (Twitch, YouTube) и закрытые сервисы (Quibi, Google Stadia). Один сервис под разными названиями (Max и HBO Max) считается одним ответом, а Netflix и Disney+ считаются разными. Магазины игр (Steam), соцсети, мессенджеры, торренты и общие слова не засчитывать.",
      "Count video, music and game streaming services from any country, including live streaming (Twitch, YouTube) and closed services (Quibi, Google Stadia). One service under several names (Max and HBO Max) is one answer, while Netflix and Disney+ count as different. Game stores (Steam), social networks, messengers, torrents and general words do not count.",
      ("Quibi", "сервис запустили 6 апреля 2020 года, он привлёк 1,75 миллиарда долларов инвестиций, а закрылся меньше чем через восемь месяцев: о закрытии объявили в октябре 2020 года, остановили его около 1 декабря",
       "it launched on 6 April 2020 and raised 1.75 billion dollars from investors, then closed in under eight months: the closure was announced in October 2020 and the service shut down around 1 December")),
    P("i10r2", "Назовите биржевой тикер IT-компании", "Буквы, как AAPL; любая биржа, нынешние или прошлые",
      "Name the stock ticker of a tech company", "The letters, like AAPL; any exchange, past or present",
      ["тикер", "биржевой тикер", "компания", "акции"], ["ticker", "stock ticker", "symbol", "stock symbol", "the", "a"], R2, ROWS2,
      "Засчитывать биржевые тикеры IT-компаний любой биржи (Nasdaq, NYSE, Мосбиржа и другие), нынешние и прошлые, в том числе сменённые (FB и META, TWTR). Тикеры из одной буквы тоже засчитываются. Названия компаний вместо букв, биржи, индексы, фонды и тикеры не-IT компаний не засчитывать. Разные тикеры одной компании (GOOG и GOOGL) считаются разными ответами.",
      "Count stock tickers of tech companies on any exchange (Nasdaq, NYSE, Moscow Exchange and others), current and past, including changed ones (FB and META, TWTR). One-letter tickers count too. Company names instead of letters, exchanges, indexes, funds and tickers of non-tech companies do not count. Different tickers of one company (GOOG and GOOGL) are different answers.",
      ("CSCO", "название Cisco произошло от слова San Francisco, то есть от города, где основали компанию; акции с тикером CSCO торгуются на Nasdaq с 1990 года",
       "the name Cisco comes from San Francisco, the city where the company was founded; shares with the ticker CSCO have traded on Nasdaq since 1990")),
    P("i10r3", "Назовите оптимизатор для обучения нейросетей", "Как Adam или SGD",
      "Name an optimizer used to train neural networks", "Like Adam or SGD",
      ["оптимизатор", "алгоритм", "оптимизация"], ["optimizer", "algorithm", "optimization", "the", "a"], R3, ROWS3,
      "Засчитывать алгоритмы оптимизации, которыми обучают нейросети: семейство градиентного спуска (SGD, Momentum, Nesterov), адаптивные (Adagrad, RMSprop, Adam, AdamW и их потомки), методы второго порядка (L-BFGS, K-FAC, Shampoo) и эволюционные. Общий градиентный спуск засчитывается отдельным ответом, SGD с моментом и Momentum считаются одним ответом. Функции потерь, функции активации, регуляризацию, планировщики скорости обучения и метод обратного распространения ошибки не засчитывать.",
      "Count optimization algorithms used to train neural networks: the gradient descent family (SGD, Momentum, Nesterov), adaptive ones (Adagrad, RMSprop, Adam, AdamW and their descendants), second-order methods (L-BFGS, K-FAC, Shampoo) and evolutionary ones. Plain gradient descent counts as a separate answer, SGD with momentum and Momentum are one answer. Loss functions, activation functions, regularisation, learning-rate schedulers and backpropagation do not count.",
      ("Rprop", "алгоритм придумали Мартин Ридмиллер и Хайнрих Браун в 1992 году; он учитывает только знак частной производной, а не её величину",
       "it was created by Martin Riedmiller and Heinrich Braun in 1992 and uses only the sign of the partial derivative, not its size")),
    P("i10r4", "Назовите функцию SQL", "То, что вызывают со скобками, как COUNT(); любой диалект",
      "Name an SQL function", "Something you call with brackets, like COUNT(); any dialect",
      ["функция", "функция sql", "sql", "оператор"], ["function", "sql function", "sql", "the", "a"], R4, ROWS4,
      "Засчитывать функции SQL любого диалекта (PostgreSQL, MySQL, SQL Server, Oracle, BigQuery и других): агрегатные (COUNT, SUM), оконные (ROW_NUMBER, LAG), строковые, числовые, даты и времени, условные (COALESCE, NULLIF). Функции с разными именами в разных диалектах (IFNULL, ISNULL, NVL) засчитываются каждая как отдельный ответ. Ключевые слова и операторы (SELECT, JOIN, WHERE, CASE, GROUP BY) не засчитывать.",
      "Count SQL functions of any dialect (PostgreSQL, MySQL, SQL Server, Oracle, BigQuery and others): aggregate (COUNT, SUM), window (ROW_NUMBER, LAG), string, numeric, date and time, conditional (COALESCE, NULLIF). Functions with different names in different dialects (IFNULL, ISNULL, NVL) each count as a separate answer. Keywords and operators (SELECT, JOIN, WHERE, CASE, GROUP BY) do not count.",
      ("SOUNDEX", "функцию сравнения слов по звучанию запатентовали ещё в 1918 и 1922 годах Роберт Рассел и Маргарет Одел, задолго до появления SQL",
       "this function for comparing words by sound was patented in 1918 and 1922 by Robert Russell and Margaret Odell, long before SQL existed")),
    P("i10r5", "Назовите ошибку или исключение", "Ошибка с названием из любого языка или ОС, как Segmentation fault",
      "Name an error or exception", "A named error from any language or OS, like Segmentation fault",
      ["ошибка", "исключение", "эксепшн", "эррор"], ["error", "exception", "the", "a"], R5, ROWS5,
      "Засчитывать ошибки и исключения с названием из любого языка, ОС, базы данных или протокола (HTTP 404, BSOD, NullPointerException, ORA-00942, Kernel panic). Одна и та же ошибка под разными названиями (segfault и Segmentation fault, BSOD и синий экран) считается одним ответом; похожие ошибки разных языков (IndexError в Python, IndexOutOfRangeException в C#) считаются разными. Общие слова («баг», «ошибка»), вирусы и классы багов не засчитывать.",
      "Count named errors and exceptions from any language, OS, database or protocol (HTTP 404, BSOD, NullPointerException, ORA-00942, Kernel panic). One error under several names (segfault and Segmentation fault, BSOD and blue screen) is one answer; similar errors of different languages (IndexError in Python, IndexOutOfRangeException in C#) are different. General words (bug, error), viruses and bug classes do not count.",
      ("Guru Meditation", "так компьютер Amiga сообщал о критическом сбое; название пошло от внутренней шутки: разработчики сидели в позе гуру на игровой доске Joyboard для Atari 2600 и проигрывали, если слишком двигались",
       "this is what the Amiga showed on a crash; the name comes from an in-house joke: developers sat cross-legged like a guru on the Atari 2600 Joyboard and lost if they moved too much")),
    P("i10r6", "Назовите тип кабеля или разъёма", "Как USB-C или HDMI; любой эпохи",
      "Name a type of cable or connector", "Like USB-C or HDMI; any era",
      ["кабель", "разъём", "разъем", "тип кабеля", "порт", "шнур"], ["cable", "connector", "port", "type of cable", "the", "a"], R6, ROWS6,
      "Засчитывать типы кабелей и разъёмов для данных, видео, звука и питания любой эпохи: USB (A, B, C, Micro, Mini), видео (HDMI, VGA, DVI, DisplayPort), сеть (Ethernet, RJ45, оптоволокно, коаксиал), диски (SATA, IDE, SCSI), старые порты (PS/2, COM, LPT). Просто «USB» засчитывается как USB-A. Категории кабеля (Cat5e, Cat6) засчитываются как отдельные ответы. Беспроводную связь, шины (PCIe) и общие слова («кабель») не засчитывать.",
      "Count types of cables and connectors for data, video, audio and power of any era: USB (A, B, C, Micro, Mini), video (HDMI, VGA, DVI, DisplayPort), network (Ethernet, RJ45, optical fibre, coaxial), disk drives (SATA, IDE, SCSI), old ports (PS/2, COM, LPT). Plain USB counts as USB-A. Cable categories (Cat5e, Cat6) count as their own answers. Wireless links, buses (PCIe) and general words (cable) do not count.",
      ("TOSLINK", "Toshiba создала оптический разъём для подключения своих проигрывателей компакт-дисков к приёмникам, а название произошло от слов Toshiba Link",
       "Toshiba created this optical connector to link its CD players to its receivers, and the name comes from Toshiba Link")),
    P("i10r7", "Назовите вымышленную IT-компанию из фильма, сериала, книги или игры", "Как Cyberdyne Systems из «Терминатора»",
      "Name a fictional tech company from a film, series, book or game", "Like Cyberdyne Systems from Terminator",
      ["компания", "корпорация", "вымышленная компания"], ["company", "corporation", "fictional company", "the", "a"], R7, ROWS7,
      "Засчитывать вымышленные технологические компании, корпорации и лаборатории (роботы, ИИ, софт, электроника, биотех) из фильмов, сериалов, книг и игр. Короткое название без суффикса (Cyberdyne, Weyland) засчитывать. Искусственные интеллекты (Skynet, HAL 9000), настоящие компании, учебные компании из документации (Contoso) и не-IT вымышленные компании не засчитывать.",
      "Count fictional technology companies, corporations and laboratories (robots, AI, software, electronics, biotech) from films, series, books and games. A short name without the suffix (Cyberdyne, Weyland) counts. AI systems (Skynet, HAL 9000), real companies, sample companies from documentation (Contoso) and non-tech fictional companies do not count.",
      ("E Corp", "в сериале «Мистер Робот» это крупнейший конгломерат мира, а главный герой Эллиот читает его название как Evil Corp, то есть «корпорация зла»",
       "in the series Mr. Robot it is the largest conglomerate in the world, and the hero Elliot reads its name as Evil Corp")),
]

write_day(10, rare, OUT, EN_OUT, "gen_it_day10.py")
