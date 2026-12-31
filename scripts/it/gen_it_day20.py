"""Generate content/it/days/day20.json and content/it/en/day20_en.txt (IT Edition day 20 = 2027-01-20).

Usage (from the project folder):
    python scripts/it/gen_it_day20.py content/it/days/day20.json content/it/en/day20_en.txt
    python scripts/add_en.py content/it/days/day20.json content/it/en/day20_en.txt
    python scripts/it/verify_it_day.py content/it/days/day20.json

Prompts: content/it/candidates_days7-30.json, ids i20r1..i20r7 (r8x spares skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases.
Shares are eyeball estimates (unverified), as in the main game. Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402
from it_util_d18_21 import tune  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i20r1 spreadsheet program ----------------
# Golden: en.wikipedia.org/wiki/Lotus_Improv (read 2026-12-31): "Lotus Improv is a discontinued spreadsheet program
# from Lotus Development", released 1991 for NeXTSTEP (later Windows 3.1); it kept formulas outside the cells.
R1 = """
Microsoft Excel | excel, эксель, эксэль, ексель, мс эксель, ms excel, excel online | 0.55 | Microsoft Excel | excel, ms excel, excel online
Google Sheets | гугл таблицы, google таблицы, гугл шитс, google spreadsheets, гугл таблица, google sheet | 0.2 | Google Sheets | google spreadsheets, google sheet
LibreOffice Calc | либреофис калк, calc, либре офис, libreoffice, либреофис | 0.06 | LibreOffice Calc | libreoffice, calc
Apple Numbers | numbers, намберс, нумберс, эппл намберс | 0.035 | Apple Numbers | numbers
Lotus 1-2-3 | lotus 123, лотус 123, лотус 1-2-3, lotus, лотус | 0.03 | Lotus 1-2-3 | lotus 123, lotus
VisiCalc | визикалк, визи калк, visi calc | 0.025 | VisiCalc | visi calc
Quattro Pro | кватро про, quattro, борланд кватро, кватро | 0.008 | Quattro Pro | quattro, borland quattro pro
OpenOffice Calc | openoffice calc, openoffice, опенофис, опен офис, open office | 0.025 | OpenOffice Calc | openoffice, open office
Microsoft Works | майкрософт воркс, ms works, works | 0.004 | Microsoft Works | ms works
Gnumeric | гнумерик | 0.007 | Gnumeric |
Zoho Sheet | зохо шит, zoho таблицы, zoho sheets, зохо | 0.006 | Zoho Sheet | zoho sheets, zoho
Airtable | эйртейбл, эйртабл | 0.012 | Airtable |
Smartsheet | смартшит, smart sheet | 0.004 | Smartsheet | smart sheet
WPS Spreadsheets | wps office, wps таблицы, wps | 0.012 | WPS Spreadsheets | wps office, wps
МойОфис Таблица | мой офис таблица, мойофис, myoffice, мой офис | 0.012 | MyOffice Spreadsheet | myoffice, my office
Р7-Офис | р7 офис, r7 office, р7, r7 | 0.006 | R7-Office | r7 office, r7
OnlyOffice | онлиофис, only office, онли офис | 0.012 | OnlyOffice | only office
SuperCalc | суперкалк, super calc | 0.003 | SuperCalc | super calc
Multiplan | мультиплан, microsoft multiplan | 0.0035 | Multiplan | microsoft multiplan
AppleWorks | эпплворкс, apple works, клариворкс, clarisworks | 0.002 | AppleWorks | apple works, clarisworks
Lotus Symphony | симфони, лотус симфони, ibm lotus symphony | 0.0035 | Lotus Symphony | ibm lotus symphony
Lotus Improv | лотус импров, импров, improv | 0.0022 | Lotus Improv | improv
Framework | ashton-tate framework, framework iii | 0.0008 | Framework (Ashton-Tate) | framework iii, ashton-tate framework
Resolver One | резолвер уан, resolver | 0.0006 | Resolver One | resolver
EtherCalc | этеркалк, ether calc | 0.0015 | EtherCalc | ether calc
Grist | грист, grist spreadsheet | 0.0012 | Grist | grist spreadsheet
Quip | квип, salesforce quip | 0.001 | Quip | salesforce quip
Calligra Sheets | kspread, кспред, калигра шитс, calligra | 0.0012 | Calligra Sheets | kspread, calligra
Pyspread | пайспред | 0.0004 | Pyspread |
StarOffice Calc | starcalc, стар офис, staroffice | 0.0025 | StarOffice Calc | staroffice, starcalc
SoftMaker PlanMaker | planmaker, планмейкер, softmaker office, softmaker | 0.0025 | SoftMaker PlanMaker | planmaker, softmaker
TK Solver | tk!solver, тк солвер, tksolver | 0.0006 | TK Solver | tk!solver, tksolver
Notion Database | notion, ноушен, ноушн, notion table | 0.01 | Notion Database | notion, notion table
Coda | кода, coda.io | 0.003 | Coda | coda.io
Collabora Online Calc | collabora, коллабора | 0.0008 | Collabora Online Calc | collabora
Яндекс Таблицы | яндекс.таблицы, yandex таблицы, yandex tables | 0.006 | Yandex Tables | yandex spreadsheet
Rows | роус, rows.com | 0.0012 | Rows | rows.com
Excel Mobile | эксель мобайл, microsoft excel mobile | 0.002 | Excel Mobile | microsoft excel mobile
"""
ROWS1 = [
    ("word", "это текстовый редактор, а не программа для таблиц", "word", "a word processor, not a spreadsheet program"),
    ("access", "это база данных, а не электронная таблица", "access", "a database, not a spreadsheet"),
    ("powerpoint", "это программа для презентаций, а не для таблиц", "powerpoint", "a presentation program, not a spreadsheet"),
    ("1с", "это система учёта, а не программа для таблиц", "1c", "an accounting system, not a spreadsheet program"),
    ("sql", "это язык запросов, а не программа для таблиц", "sql", "a query language, not a spreadsheet program"),
    ("таблица", "нужно назвать конкретную программу", "table", "name a specific program"),
    ("офис", "нужно назвать конкретную программу для таблиц", "office", "name a specific spreadsheet program"),
]

# ---------------- i20r2 time series term ----------------
# Golden: en.wikipedia.org/wiki/Hurst_exponent (read 2026-12-31): named after Harold Edwin Hurst (1880-1978), the
# British hydrologist who studied the Nile and reservoir storage; measures long-term memory of a time series.
R2 = """
ARIMA | арима, arima модель, arima(p,d,q) | 0.22 | ARIMA | arima model, arima(p,d,q)
Seasonality | сезонность, сезонные колебания, сезонная составляющая, seasonal component | 0.18 | Seasonality | seasonal component, seasonal
Trend | тренд, трендовая составляющая, trend component | 0.12 | Trend | trend component
Stationarity | стационарность, стационарный ряд, стационарный процесс, stationary, stationary series | 0.08 | Stationarity | stationary, stationary series
Autocorrelation | автокорреляция, acf, автокорреляционная функция | 0.06 | Autocorrelation | acf, autocorrelation function
Moving average | скользящее среднее, ma модель, sma | 0.05 | Moving average | ma model, sma
Exponential smoothing | экспоненциальное сглаживание, ets, ema, exponential moving average | 0.05 | Exponential smoothing | ets, ema, exponential moving average
SARIMA | сарима, sarimax, sarima модель | 0.025 | SARIMA | sarimax, sarima model
Prophet | пророк, facebook prophet, фейсбук пророк, meta prophet | 0.03 | Prophet | facebook prophet, meta prophet
LSTM | лстм, lstm сеть, lstm нейросеть, long short-term memory | 0.025 | LSTM | long short-term memory, lstm network
Holt-Winters | хольт винтерс, хольта винтерса, holt winters, метод хольта винтерса | 0.02 | Holt-Winters | holt winters
Lag | лаг, запаздывание, лаги | 0.025 | Lag | lags
Differencing | дифференцирование, разность ряда, разностный оператор | 0.02 | Differencing | difference, first difference
Autoregression | авторегрессия, ar, ar модель, авторегрессионная модель, autoregressive model | 0.03 | Autoregression | ar, ar model, autoregressive model, autoregressive
White noise | белый шум | 0.02 | White noise |
Random walk | случайное блуждание, random walk with drift, блуждание | 0.015 | Random walk | random walk with drift
PACF | пакф, частная автокорреляция, partial autocorrelation, partial autocorrelation function | 0.012 | PACF | partial autocorrelation, partial autocorrelation function
GARCH | гарч, arch, арч, arch/garch, garch модель | 0.012 | GARCH | arch, arch/garch, garch model
Kalman filter | фильтр калмана, калман, kalman, фильтр кальмана | 0.015 | Kalman filter | kalman, kalman filtering
Decomposition | декомпозиция, декомпозиция ряда, stl, stl декомпозиция, seasonal decomposition | 0.015 | Decomposition | stl, stl decomposition, seasonal decomposition, time series decomposition
VAR | var модель, векторная авторегрессия, вар, vector autoregression | 0.01 | VAR | var model, vector autoregression
Dickey-Fuller test | тест дики фуллера, критерий дики фуллера, adf, adf test, тест дикки фуллера, dickey fuller, augmented dickey-fuller | 0.012 | Dickey-Fuller test | dickey fuller, adf, adf test, augmented dickey-fuller
Cointegration | коинтеграция, тест йохансена, johansen test | 0.008 | Cointegration | johansen test
Granger causality | причинность по грейнджеру, тест грейнджера, granger, грейнджер, granger test | 0.007 | Granger causality | granger, granger test
Box-Jenkins | бокс дженкинс, метод бокса дженкинса, box jenkins | 0.012 | Box-Jenkins | box jenkins, box-jenkins method
ARMA | арма, arma модель | 0.012 | ARMA | arma model
Residuals | остатки, остатки модели | 0.01 | Residuals | residual
Forecast | прогноз, прогнозирование, forecasting | 0.03 | Forecast | forecasting, prediction
Rolling window | скользящее окно, rolling | 0.012 | Rolling window | rolling
Fourier transform | преобразование фурье, фурье, fft, фурье анализ, быстрое преобразование фурье | 0.012 | Fourier transform | fourier, fft, fast fourier transform
Wavelet transform | вейвлет, вейвлеты, вейвлет преобразование, wavelet | 0.006 | Wavelet transform | wavelet, wavelets
Ljung-Box test | тест льюнга бокса, льюнг бокс, ljung box, q тест | 0.006 | Ljung-Box test | ljung box, q-test
State space model | модель пространства состояний, state space | 0.005 | State space model | state space
Cross-correlation | кросс корреляция, взаимная корреляция, кросс-корреляция | 0.005 | Cross-correlation | cross correlation
ARIMAX | арима с экзогенными переменными, arimax модель | 0.005 | ARIMAX | arimax model
Heteroscedasticity | гетероскедастичность, heteroskedasticity | 0.006 | Heteroscedasticity | heteroskedasticity
Change point | точка изменения, change point detection, changepoint | 0.004 | Change point | change point detection, changepoint
Dynamic time warping | dtw, динамическое выравнивание, динамическая трансформация времени | 0.004 | Dynamic time warping | dtw
Anomaly detection | обнаружение аномалий, детекция аномалий, аномалия, выбросы | 0.015 | Anomaly detection | anomalies, outlier detection
TBATS | тбатс | 0.002 | TBATS |
Theta method | тета метод, метод тета | 0.001 | Theta method | theta
Croston's method | метод кростона, кростон, croston | 0.001 | Croston's method | croston, croston method
Hodrick-Prescott filter | фильтр ходрика прескотта, hp filter, hp фильтр, ходрик прескотт, hodrick prescott | 0.002 | Hodrick-Prescott filter | hp filter, hodrick prescott
Periodogram | периодограмма | 0.002 | Periodogram |
Spectral density | спектральная плотность, power spectrum | 0.002 | Spectral density | power spectrum
Hidden Markov model | скрытая марковская модель, hmm, скрытые марковские модели | 0.004 | Hidden Markov model | hmm
N-BEATS | н-битс, nbeats, n beats | 0.0012 | N-BEATS | nbeats, n beats
Temporal Fusion Transformer | tft, темпорал фьюжн трансформер | 0.0012 | Temporal Fusion Transformer | tft
Fractional differencing | дробное дифференцирование, fractional integration, arfima | 0.0008 | Fractional differencing | fractional integration, arfima
Long memory | долгая память, длинная память, long range dependence | 0.002 | Long memory | long range dependence
Hurst exponent | показатель херста, экспонента херста, херст, hurst, коэффициент херста | 0.0022 | Hurst exponent | hurst, hurst coefficient
Naive forecast | наивный прогноз, наивный метод, naive, сезонный наивный | 0.006 | Naive forecast | naive, seasonal naive
MAPE | мапе, средняя абсолютная процентная ошибка | 0.004 | MAPE | mean absolute percentage error
Volatility clustering | кластеризация волатильности | 0.002 | Volatility clustering |
Walk-forward validation | кросс валидация временных рядов, walk forward | 0.0012 | Walk-forward validation | walk forward, time series cross-validation
Singular spectrum analysis | ssa, анализ сингулярного спектра, гусеница, метод гусеница | 0.0008 | Singular spectrum analysis | ssa
Empirical mode decomposition | emd, эмпирическая модовая декомпозиция | 0.0006 | Empirical mode decomposition | emd
Resampling | ресемплинг, ресэмплинг, resample | 0.004 | Resampling | resample
Interpolation | интерполяция, заполнение пропусков, imputation | 0.006 | Interpolation | imputation
"""
ROWS2 = [
    ("временной ряд", "это сам объект анализа, а не термин или модель", "time series", "the subject itself, not a term or a model"),
    ("pandas", "это библиотека, а не термин или модель", "pandas", "a library, not a term or a model"),
    ("линейная регрессия", "это не термин и не модель анализа временных рядов", "linear regression", "not a time series term or model"),
    ("кластеризация", "это не термин анализа временных рядов", "clustering", "not a time series term"),
    ("анализ", "нужно назвать конкретный термин или модель", "analysis", "name a specific term or model"),
    ("модель", "нужно назвать конкретный термин или модель", "model", "name a specific term or model"),
]

# ---------------- i20r3 self-driving company or project ----------------
# Golden: en.wikipedia.org/wiki/Stanley_(vehicle) (read 2026-12-31): "It won the 2005 DARPA Grand Challenge, earning
# the Stanford Racing Team a $2 million prize." (a modified Volkswagen Touareg, team led by Sebastian Thrun).
R3 = """
Waymo | вэймо, веймо, google self-driving car, google car, гугл кар | 0.35 | Waymo | google self-driving car, google car
Tesla Autopilot | тесла, tesla, автопилот, автопилот тесла, tesla fsd, fsd, full self-driving, тесла автопилот | 0.3 | Tesla Autopilot | tesla, autopilot, tesla fsd, fsd, full self-driving
Cruise | круиз, gm cruise, cruise automation | 0.06 | Cruise | gm cruise, cruise automation
Uber ATG | uber, убер, uber advanced technologies group, uber self-driving | 0.035 | Uber ATG | uber, uber self-driving, uber advanced technologies group
Яндекс Беспилотники | яндекс беспилотник, yandex self-driving, yandex sdc, яндекс, yandex, яндекс.беспилотник, яндекс робокар | 0.05 | Yandex Self-Driving | yandex, yandex sdc, yandex robotaxi
Baidu Apollo | apollo, аполлон, baidu, байду, apollo go | 0.035 | Baidu Apollo | apollo, baidu, apollo go
Mobileye | мобильай, mobil eye, intel mobileye | 0.015 | Mobileye | intel mobileye
Zoox | зокс, зукс, amazon zoox | 0.012 | Zoox | amazon zoox
Aurora | аврора, aurora innovation | 0.012 | Aurora | aurora innovation
Pony.ai | пони аи, pony ai, pony | 0.012 | Pony.ai | pony ai, pony
WeRide | вирайд, we ride | 0.008 | WeRide | we ride
Argo AI | арго, арго аи, argo | 0.01 | Argo AI | argo, ford argo
Nuro | нуро | 0.006 | Nuro |
Comma.ai | openpilot, комма, комма аи, comma ai, comma | 0.012 | Comma.ai | openpilot, comma ai, comma
Motional | моушнал, hyundai motional | 0.005 | Motional | hyundai motional
NVIDIA Drive | nvidia drive, нвидиа драйв, drive px, nvidia | 0.012 | NVIDIA Drive | nvidia, drive px, nvidia drive px
Aptiv | аптив, delphi, nutonomy, нутономи | 0.006 | Aptiv | delphi, nutonomy
May Mobility | мэй мобилити | 0.0035 | May Mobility |
TuSimple | тусимпл, tu simple | 0.006 | TuSimple | tu simple
Embark Trucks | embark, эмбарк | 0.003 | Embark Trucks | embark
Waabi | вааби | 0.002 | Waabi |
Wayve | вейв, wayve ai | 0.005 | Wayve | wayve ai
Kodiak Robotics | kodiak, кодиак | 0.003 | Kodiak Robotics | kodiak
Plus.ai | plus, плюс аи, plusai | 0.002 | Plus.ai | plusai
Einride | эйнрайд | 0.0015 | Einride |
Starsky Robotics | старски роботикс, starsky | 0.002 | Starsky Robotics | starsky
Otto | отто, otto trucks | 0.0035 | Otto | otto trucks
Drive.ai | драйв аи, drive ai | 0.003 | Drive.ai | drive ai
Lyft Level 5 | lyft, лифт, lyft level five | 0.004 | Lyft Level 5 | lyft, lyft level five
Apple Project Titan | project titan, titan, apple car, эппл кар, apple titan, проект титан | 0.012 | Apple Project Titan | project titan, titan, apple car
Mercedes Drive Pilot | drive pilot, мерседес драйв пилот | 0.006 | Mercedes Drive Pilot | drive pilot
GM Super Cruise | super cruise, супер круиз | 0.006 | GM Super Cruise | super cruise
Ford BlueCruise | bluecruise, блюкруиз, blue cruise | 0.004 | Ford BlueCruise | bluecruise, blue cruise
Volvo Pilot Assist | pilot assist | 0.003 | Volvo Pilot Assist | pilot assist
Huawei ADS | huawei, хуавей, huawei adsc | 0.006 | Huawei ADS | huawei, huawei adsc
XPeng XNGP | xpeng, экспенг, xpilot, xngp | 0.005 | XPeng XNGP | xpeng, xpilot
NIO Pilot | nio, нио, navigate on pilot | 0.004 | NIO Pilot | nio, navigate on pilot
Momenta | momenta ai | 0.002 | Momenta | momenta ai
AutoX | аутоикс, auto x | 0.002 | AutoX | auto x
DeepRoute.ai | deeproute, дипрут | 0.001 | DeepRoute.ai | deeproute
Oxbotica | оксботика | 0.001 | Oxbotica |
Cognitive Pilot | когнитив пилот, cognitive technologies, когнитив | 0.008 | Cognitive Pilot | cognitive technologies, cognitive
SberAutoTech | сбер беспилотник, сберавтотех, sber self driving, sber autotech, sber | 0.004 | SberAutoTech | sber autotech, sber self driving, sber
KAMAZ autonomous | камаз беспилотный, kamaz autonomous truck | 0.004 | KAMAZ autonomous | kamaz autonomous truck
Stanley | стэнли, стенли, stanford stanley, stanford racing team | 0.0022 | Stanley | stanford stanley, stanford racing team
Boss | босс, carnegie mellon boss, tartan racing, tartan | 0.0012 | Boss (Tartan Racing) | carnegie mellon boss, tartan racing, tartan
Navlab | навлаб, carnegie mellon navlab | 0.0008 | Navlab | carnegie mellon navlab
VaMP | вамп, vamors, mercedes vamp | 0.0006 | VaMP | vamors, mercedes vamp
Prometheus Project | eureka prometheus, проект прометей | 0.0004 | Prometheus (EUREKA) | eureka prometheus
Junior | юниор, stanford junior | 0.0006 | Junior (Stanford) | stanford junior
Zenseact | зенсекст | 0.0004 | Zenseact |
Bosch | бош, bosch autonomous | 0.002 | Bosch | bosch autonomous
"""
ROWS3 = [
    ("автомобиль", "нужно назвать конкретную компанию или проект", "car", "name a specific company or project"),
    ("беспилотник", "нужно назвать конкретную компанию или проект", "drone", "name a specific company or project"),
    ("lidar", "это датчик, а не компания беспилотных автомобилей", "lidar", "a sensor, not a self-driving company"),
    ("радар", "это датчик, а не компания беспилотных автомобилей", "radar", "a sensor, not a self-driving company"),
]

# ---------------- i20r4 creator of a programming language ----------------
# Golden: en.wikipedia.org/wiki/Jean_Ichbiah (read 2026-12-31): "From 1977 to 1983, he was the chief designer of Ada";
# the design was first called "Green" and was renamed Ada after being selected in 1978.
R4 = """
Гвидо ван Россум | ван россум, van rossum, guido van rossum, гвидо, guido | 0.3 | Guido van Rossum | van rossum, guido
Деннис Ритчи | ритчи, ritchie, dennis ritchie, ричи, деннис ричи | 0.15 | Dennis Ritchie | ritchie
Бьёрн Страуструп | страуструп, stroustrup, bjarne stroustrup, бьерн страуструп, бьярн страуструп, бьярне страуструп | 0.12 | Bjarne Stroustrup | stroustrup
Брендан Эйх | эйх, eich, brendan eich, брэндан эйх | 0.06 | Brendan Eich | eich
Джеймс Гослинг | гослинг, gosling, james gosling | 0.045 | James Gosling | gosling
Андерс Хейлсберг | хейлсберг, hejlsberg, anders hejlsberg, андерс хейльсберг | 0.04 | Anders Hejlsberg | hejlsberg
Ларри Уолл | уолл, larry wall, ларри вол | 0.035 | Larry Wall | wall
Юкихиро Мацумото | мацумото, matz, matsumoto, yukihiro matsumoto, мац | 0.035 | Yukihiro Matsumoto | matz, matsumoto
Никлаус Вирт | вирт, wirth, niklaus wirth | 0.03 | Niklaus Wirth | wirth
Кен Томпсон | томпсон, thompson, ken thompson | 0.015 | Ken Thompson | thompson
Роб Пайк | пайк, rob pike, pike | 0.01 | Rob Pike | pike
Расмус Лердорф | лердорф, lerdorf, rasmus lerdorf | 0.02 | Rasmus Lerdorf | lerdorf
Грейдон Хоар | хоар, graydon hoare, hoare, грэйдон хоар | 0.012 | Graydon Hoare | hoare
Джон Бэкус | бэкус, backus, john backus, бекус | 0.015 | John Backus | backus
Грейс Хоппер | хоппер, hopper, grace hopper | 0.012 | Grace Hopper | hopper
Алан Кэй | кэй, alan kay, кей | 0.012 | Alan Kay | kay
Крис Латтнер | латтнер, lattner, chris lattner | 0.012 | Chris Lattner | lattner
Мартин Одерски | одерски, odersky, martin odersky | 0.012 | Martin Odersky | odersky
Рич Хикки | хикки, rich hickey, hickey | 0.007 | Rich Hickey | hickey
Джо Армстронг | армстронг, joe armstrong, armstrong | 0.007 | Joe Armstrong | armstrong
Хосе Валим | валим, jose valim, valim, жозе валим | 0.006 | José Valim | jose valim, valim
Джон Маккарти | маккарти, mccarthy, john mccarthy | 0.02 | John McCarthy | mccarthy
Кеннет Айверсон | айверсон, iverson, kenneth iverson | 0.004 | Kenneth Iverson | iverson
Брайан Керниган | керниган, kernighan, brian kernighan | 0.015 | Brian Kernighan | kernighan
Жан Ишбиа | ишбиа, ichbiah, jean ichbiah, жан ичбиа, ишбия | 0.0022 | Jean Ichbiah | ichbiah
Чарльз Мур | мур, charles moore, chuck moore, чак мур | 0.003 | Charles Moore | chuck moore, moore
Ален Колмероэ | колмероэ, colmerauer, alain colmerauer | 0.004 | Alain Colmerauer | colmerauer
Сеймур Пейперт | пейперт, papert, seymour papert | 0.002 | Seymour Papert | papert
Кристен Нюгор | нюгор, nygaard, kristen nygaard | 0.0035 | Kristen Nygaard | nygaard
Оле-Юхан Даль | даль, dahl, ole-johan dahl, ole johan dahl | 0.0035 | Ole-Johan Dahl | dahl
Бертран Мейер | мейер, meyer, bertrand meyer | 0.0035 | Bertrand Meyer | meyer
Робин Милнер | милнер, milner, robin milner | 0.0025 | Robin Milner | milner
Джереми Ашкенас | ашкенас, ashkenas, jeremy ashkenas | 0.002 | Jeremy Ashkenas | ashkenas
Андрей Ершов | ершов, ershov, andrey ershov | 0.006 | Andrey Ershov | ershov
Андрей Бреслав | бреслав, breslav, andrey breslav | 0.008 | Andrey Breslav | breslav
Джин Саммет | саммет, sammet, jean sammet | 0.004 | Jean Sammet | sammet
Питер Наур | наур, naur, peter naur | 0.0035 | Peter Naur | naur
Дональд Чемберлин | чемберлин, chamberlin, donald chamberlin | 0.0025 | Donald Chamberlin | chamberlin
Роберто Иерусалимски | иерусалимски, ierusalimschy, roberto ierusalimschy | 0.006 | Roberto Ierusalimschy | ierusalimschy
Росс Ихака | ихака, ihaka, ross ihaka | 0.0035 | Ross Ihaka | ihaka
Роберт Джентльмен | джентльмен, gentleman, robert gentleman | 0.0015 | Robert Gentleman | gentleman
Эндрю Келли | andrew kelley, келли | 0.003 | Andrew Kelley | kelley
Эван Чаплицки | чаплицки, czaplicki, evan czaplicki | 0.002 | Evan Czaplicki | czaplicki
Джефф Безансон | безансон, bezanson, jeff bezanson | 0.003 | Jeff Bezanson | bezanson
Андреас Румпф | румпф, rumpf, andreas rumpf | 0.0015 | Andreas Rumpf | rumpf
Урбан Мюллер | мюллер, urban muller, urban müller | 0.002 | Urban Müller | urban muller
Брайан Фокс | brian fox | 0.0015 | Brian Fox | fox
Гэвин Вуд | gavin wood | 0.0035 | Gavin Wood | wood
Ларс Бак | lars bak | 0.002 | Lars Bak | bak
Саймон Пейтон Джонс | пейтон джонс, peyton jones, simon peyton jones | 0.004 | Simon Peyton Jones | peyton jones
Джон Кемени | кемени, kemeny, john kemeny | 0.0035 | John Kemeny | kemeny
Томас Куртц | куртц, kurtz, thomas kurtz | 0.003 | Thomas Kurtz | kurtz
Роберт Гриземер | гризмер, griesemer, robert griesemer | 0.002 | Robert Griesemer | griesemer
Альфред Ахо | ахо, aho, alfred aho | 0.002 | Alfred Aho | aho
"""
ROWS4 = [
    ("создатель", "нужно назвать конкретного человека", "creator", "name a specific person"),
    ("разработчик", "нужно назвать конкретного человека", "developer", "name a specific person"),
    ("гугл", "это компания, а не создатель языка", "google", "a company, not a language creator"),
    ("microsoft", "это компания, а не создатель языка", "microsoft", "a company, not a language creator"),
    ("python", "это язык, а не его создатель", "python", "a language, not its creator"),
    ("java", "это язык, а не его создатель", "java", "a language, not its creator"),
]

# ---------------- i20r5 Japanese tech or electronics company ----------------
# Golden: en.wikipedia.org/wiki/Taito (read 2026-12-31): established in Japan in 1953 (Taito Trading Company) by
# Michael Kogan; the name 太東 combines the Pacific (太平洋) and the Far East (極東); maker of Space Invaders (1978).
R5 = """
Sony | сони, sony corporation | 0.3 | Sony | sony corporation
Nintendo | нинтендо, нинтэндо | 0.12 | Nintendo |
Toshiba | тошиба | 0.07 | Toshiba |
Panasonic | панасоник, matsushita, мацусита | 0.05 | Panasonic | matsushita
Hitachi | хитачи, хитати | 0.045 | Hitachi |
Fujitsu | фудзицу, фуджицу | 0.04 | Fujitsu |
NEC | нек, nippon electric company | 0.03 | NEC | nippon electric company
Sharp | шарп | 0.03 | Sharp |
Canon | кэнон, канон | 0.03 | Canon |
Nikon | никон | 0.012 | Nikon |
Sega | сега | 0.035 | Sega |
Capcom | капком | 0.012 | Capcom |
Konami | конами | 0.015 | Konami |
Bandai Namco | namco, намко, bandai, бандай, бандай намко | 0.015 | Bandai Namco | namco, bandai
Square Enix | сквер эникс, squaresoft, square | 0.015 | Square Enix | squaresoft, square
Rakuten | ракутен | 0.012 | Rakuten |
SoftBank | софтбанк, софт банк | 0.015 | SoftBank | soft bank
NTT | нтт, nippon telegraph and telephone | 0.01 | NTT | nippon telegraph and telephone
Casio | касио | 0.015 | Casio |
Seiko | сейко | 0.006 | Seiko |
Epson | эпсон, seiko epson | 0.01 | Epson | seiko epson
Ricoh | рико | 0.006 | Ricoh |
Kyocera | киосера | 0.006 | Kyocera |
Murata | мурата | 0.004 | Murata |
Denso | денсо | 0.004 | Denso |
Olympus | олимпус | 0.008 | Olympus |
Fujifilm | фуджифильм, фуджи, fuji, fuji film | 0.01 | Fujifilm | fuji, fuji film
Pioneer | пионер | 0.006 | Pioneer |
Yamaha | ямаха | 0.01 | Yamaha |
Roland | роланд | 0.005 | Roland |
Korg | корг | 0.003 | Korg |
JVC | джейвиси, jvc kenwood | 0.006 | JVC | jvc kenwood
Kenwood | кенвуд | 0.003 | Kenwood |
Mitsubishi Electric | mitsubishi, мицубиси, мицубиши | 0.012 | Mitsubishi Electric | mitsubishi
Renesas | ренесас, renesas electronics | 0.003 | Renesas | renesas electronics
Kioxia | киоксия, toshiba memory | 0.002 | Kioxia | toshiba memory
Tokyo Electron | токио электрон | 0.0012 | Tokyo Electron |
Omron | омрон | 0.003 | Omron |
Brother | бразер, brother industries | 0.005 | Brother | brother industries
Hudson Soft | хадсон софт, хадсон, hudson | 0.002 | Hudson Soft | hudson
SNK | снк | 0.005 | SNK |
Taito | таито, taito corporation | 0.0022 | Taito | taito corporation
Cygames | сайгеймс | 0.0015 | Cygames |
LINE | лайн, line corporation | 0.012 | LINE | line corporation
Mercari | меркари | 0.002 | Mercari |
Preferred Networks | pfn, префд нетворкс | 0.0012 | Preferred Networks | pfn
DeNA | дена | 0.002 | DeNA |
Yahoo Japan | yahoo! japan, яху япония | 0.006 | Yahoo Japan | yahoo! japan
Fanuc | фанук | 0.005 | Fanuc |
Yaskawa | яскава | 0.0012 | Yaskawa |
Keyence | кейенс | 0.0025 | Keyence |
TDK | тдк | 0.003 | TDK |
Rohm | ром | 0.0012 | Rohm |
Elpida | эльпида, elpida memory | 0.0008 | Elpida | elpida memory
Enix | эникс | 0.0012 | Enix |
Irem | айрем | 0.0008 | Irem |
Data East | дата ист | 0.0008 | Data East |
Jaleco | джалеко | 0.0006 | Jaleco |
Tomy | томи, takara tomy, такара томи, takara | 0.003 | Tomy | takara tomy, takara
Game Freak | гейм фрик | 0.003 | Game Freak |
FromSoftware | фромсофтвер, from software, фром софтвер | 0.01 | FromSoftware | from software
PlatinumGames | platinum games, платинум геймс | 0.002 | PlatinumGames | platinum games
Atlus | атлус | 0.003 | Atlus |
Koei Tecmo | tecmo, текмо, koei, коэй | 0.005 | Koei Tecmo | tecmo, koei
Sanyo | санио, санйо | 0.01 | Sanyo |
Kawai | кавай | 0.001 | Kawai |
Alps Alpine | alps, альпс | 0.0008 | Alps Alpine | alps
Sumitomo Electric | sumitomo, сумитомо | 0.0006 | Sumitomo Electric | sumitomo
Mitsumi | мицуми | 0.0003 | Mitsumi |
"""
ROWS5 = [
    ("samsung", "это корейская компания, а не японская", "samsung", "a Korean company, not a Japanese one"),
    ("lg", "это корейская компания, а не японская", "lg", "a Korean company, not a Japanese one"),
    ("huawei", "это китайская компания, а не японская", "huawei", "a Chinese company, not a Japanese one"),
    ("xiaomi", "это китайская компания, а не японская", "xiaomi", "a Chinese company, not a Japanese one"),
    ("apple", "это американская компания, а не японская", "apple", "an American company, not a Japanese one"),
    ("japan", "нужно назвать конкретную компанию", "japan", "name a specific company"),
    ("компания", "нужно назвать конкретную компанию", "company", "name a specific company"),
]

# ---------------- i20r6 gadget smartphones mostly replaced ----------------
# Golden: en.wikipedia.org/wiki/Flip_Video (read 2026-12-31): "On May 21, 2009, Cisco Systems acquired Pure Digital
# Technologies for US$ 590 million in stock"; Cisco ended the line on April 12, 2011.
R6 = """
Пейджер | pager, beeper, бипер, пейджинговая связь | 0.18 | Pager | beeper, pagers
MP3-плеер | mp3 player, mp3, плеер, mp3 плеер, ipod, айпод, аудиоплеер | 0.15 | MP3 player | mp3, mp3 players, portable media player
КПК | pda, наладонник, карманный компьютер, palm, палм, pocket pc, personal digital assistant | 0.1 | PDA | personal digital assistant, palm pilot, pocket pc
Цифровой фотоаппарат | фотоаппарат, мыльница, цифровая камера, digital camera, компактная камера, point and shoot, фотик | 0.1 | Digital camera | point-and-shoot, point and shoot, compact camera, camera
Видеокамера | camcorder, кассетная видеокамера, кинокамера, handycam | 0.05 | Camcorder | video camera, handycam
GPS-навигатор | gps, навигатор, gps навигатор, garmin, гармин, автонавигатор, tomtom | 0.08 | GPS navigator | gps, satnav, garmin, tomtom, gps device
Калькулятор | calculator, карманный калькулятор | 0.05 | Calculator | pocket calculator
Будильник | alarm clock, часы будильник | 0.04 | Alarm clock | alarm
Фонарик | flashlight, карманный фонарик, torch, фонарь | 0.025 | Flashlight | torch
Диктофон | voice recorder, dictaphone, voice memo | 0.04 | Voice recorder | dictaphone
Портативная консоль | psp, game boy, геймбой, nintendo ds, портативная игровая консоль, handheld console, gameboy | 0.025 | Handheld game console | psp, game boy, nintendo ds, handheld console
Walkman | вокмен, кассетный плеер, cassette player, кассетник | 0.04 | Walkman | cassette player, portable cassette player
CD-плеер | cd player, дискмен, discman, cd плеер | 0.04 | CD player | discman, portable cd player
Компас | compass, магнитный компас | 0.012 | Compass |
Наручные часы | часы, wristwatch, watch, ручные часы | 0.02 | Wristwatch | watch, watches
Радиоприёмник | радио, radio, транзисторный приёмник, радиоприемник | 0.02 | Radio | portable radio, transistor radio
Стационарный телефон | городской телефон, домашний телефон, landline, проводной телефон | 0.012 | Landline phone | landline, home phone
Кнопочный телефон | dumb phone, раскладушка, flip phone, нокиа, nokia, кнопочник | 0.012 | Feature phone | dumb phone, flip phone, nokia, button phone
Сканер | scanner, портативный сканер | 0.008 | Scanner | portable scanner
Факс | fax, факсимильный аппарат, fax machine | 0.012 | Fax machine | fax
Автоответчик | answering machine, телефонный автоответчик | 0.006 | Answering machine |
Тамагочи | tamagotchi, тамагоч, электронный питомец | 0.012 | Tamagotchi | digital pet, virtual pet
BlackBerry | блэкберри, блекберри, black berry | 0.012 | BlackBerry | black berry
Нетбук | netbook, мини ноутбук | 0.012 | Netbook |
Портативный DVD-плеер | portable dvd player, dvd плеер, dvd player, двд плеер | 0.01 | Portable DVD player | dvd player
MiniDisc | минидиск, mini disc, minidisc player, md плеер | 0.008 | MiniDisc | mini disc, minidisc player
Polaroid | полароид, моментальная камера, instant camera, поляроид | 0.012 | Polaroid | instant camera
Электронный переводчик | электронный словарь, electronic dictionary, разговорник | 0.006 | Electronic translator | electronic dictionary
Электронная книга | e-reader, kindle, ридер, e-book reader, электронная читалка, читалка | 0.01 | E-reader | kindle, ereader, e-book reader
Электронный органайзер | органайзер, personal organizer, filofax | 0.008 | Electronic organizer | organizer, personal organizer, filofax
Zune | зун, microsoft zune | 0.003 | Zune | microsoft zune
Flip Video | flip, флип, flip mino, flip video camera, flip камера, flip camcorder, pure digital | 0.0022 | Flip Video | flip, flip mino, flip camera, flip camcorder, pure digital
Карманное ТВ | pocket tv, портативный телевизор, карманный телевизор | 0.004 | Pocket TV | portable tv, handheld tv
Радар-детектор | radar detector, антирадар, радар детектор | 0.004 | Radar detector | speed trap detector, anti-radar
Bluetooth-гарнитура | bluetooth headset, гарнитура, блютуз гарнитура | 0.006 | Bluetooth headset | headset
Пульт ДУ | пульт, remote control, универсальный пульт | 0.006 | Remote control | universal remote
Бумажная карта | карта, road atlas, atlas, атлас дорог, атлас | 0.01 | Paper map | road atlas, map
Записная книжка | блокнот, записная книга, notepad, телефонная книга | 0.006 | Address book | notepad, phone book
Видеомагнитофон | vcr, видик, видеоплеер, vhs плеер | 0.006 | VCR | video cassette recorder, videocassette recorder, vhs player
Шагомер | pedometer | 0.004 | Pedometer |
Таймер | timer, секундомер, stopwatch | 0.004 | Timer | stopwatch
Таксофон | phone card, payphone, телефонная будка, телефонная карта | 0.006 | Payphone | phone card, pay phone, phone booth
Портативная рация | рация, walkie talkie, воки токи | 0.005 | Walkie-talkie | walkie talkie, two-way radio
Лазерная указка | laser pointer, указка | 0.0012 | Laser pointer | pointer
Дальномер | rangefinder, лазерный дальномер | 0.0008 | Rangefinder | range finder
Светомер | light meter, экспонометр, exposure meter | 0.0008 | Light meter | exposure meter
Цифровые часы | casio watch, касио часы, электронные часы | 0.002 | Digital watch | casio watch
Калькулятор-часы | calculator watch, часы калькулятор | 0.0006 | Calculator watch |
"""
ROWS6 = [
    ("телефон", "смартфон сам и есть эта замена, нужен вытесненный гаджет", "phone", "the smartphone is the replacement itself; name the displaced gadget"),
    ("смартфон", "смартфон сам и есть эта замена, нужен вытесненный гаджет", "smartphone", "the smartphone is the replacement itself; name the displaced gadget"),
    ("iphone", "смартфон сам и есть эта замена, нужен вытесненный гаджет", "iphone", "the smartphone is the replacement itself; name the displaced gadget"),
    ("планшет", "планшеты не вытеснены смартфонами", "tablet", "tablets are not displaced by smartphones"),
    ("гаджет", "нужно назвать конкретный тип устройства", "gadget", "name a specific type of device"),
    ("устройство", "нужно назвать конкретный тип устройства", "device", "name a specific type of device"),
]

# ---------------- i20r7 video game cheat code ----------------
# Golden: en.wikipedia.org/wiki/Konami_Code (read 2026-12-31): in The Incredibles (2004 game), typing "UUDDLRLRBAS"
# at the cheats keyboard restores 25% health, unlimited uses; the Konami Code itself was created by Kazuhisa Hashimoto
# for the Gradius NES port (1986).
R7 = """
IDDQD | иддкд, iddqd doom, doom god mode | 0.18 | IDDQD | iddqd doom, doom god mode
Konami Code | konami, конами код, код конами, up up down down left right left right b a, konami code, вверх вверх вниз вниз влево вправо влево вправо b a, 30 жизней | 0.16 | Konami Code | konami, up up down down, 30 lives, contra code
HESOYAM | хесоям, hesoyam gta, gta sa hesoyam | 0.07 | HESOYAM | hesoyam gta, gta sa hesoyam
IDKFA | идкфа, idkfa doom | 0.05 | IDKFA | idkfa doom
Motherlode | мазерлод, motherlode sims, mother lode | 0.04 | Motherlode | motherlode sims, mother lode
Rosebud | розбад, rosebud sims | 0.03 | Rosebud | rosebud sims
Power Overwhelming | power overwhelming starcraft, повер оверволминг | 0.025 | Power Overwhelming | power overwhelming starcraft
Show Me the Money | show me the money starcraft, шоу ми зе мани | 0.025 | Show Me the Money | show me the money starcraft
Black Sheep Wall | black sheep wall starcraft, блэк шип вол | 0.015 | Black Sheep Wall | black sheep wall starcraft
Operation CWAL | operation cwal, оперейшн квал, cwal | 0.012 | Operation CWAL | cwal
Whosyourdaddy | who's your daddy, whos your daddy, whosyourdaddy warcraft | 0.02 | Whosyourdaddy | whos your daddy, who's your daddy
Iseedeadpeople | i see dead people, iseedeadpeople warcraft | 0.012 | Iseedeadpeople | i see dead people
There is no cow level | no cow level, cow level, нет коровьего уровня | 0.012 | There is no cow level | no cow level, cow level
Greedisgood | greed is good, greedisgood warcraft | 0.012 | Greedisgood | greed is good
Noclip | ноклип, no clip, idclip, идклип | 0.04 | noclip | no clip, idclip
God mode | год, годмод, godmode, бессмертие, режим бога | 0.03 | God mode | god, godmode
Impulse 101 | импульс 101, half-life impulse 101 | 0.012 | Impulse 101 | half-life impulse 101
sv_cheats 1 | sv_cheats, sv cheats, sv cheats 1 | 0.012 | sv_cheats 1 | sv_cheats, sv cheats
tgm | tgm skyrim, тгм, toggle god mode, tgm fallout | 0.012 | tgm | tgm skyrim, toggle god mode
tcl | toggle collision, tcl skyrim, tcl fallout | 0.004 | tcl | toggle collision
player.additem | additem, player additem, additem 0000000f | 0.008 | player.additem | additem, player additem
Rock On | rock on aoe | 0.003 | Rock On | rock on aoe
Coinage | коиндж, coinage aoe | 0.003 | Coinage | coinage aoe
Big Daddy | биг дэдди, big daddy aoe | 0.003 | Big Daddy | big daddy aoe
Aegis | aegis aoe, aegis age of empires | 0.0008 | Aegis | aegis aoe
ABACABB | abacabb mortal kombat, мортал комбат код | 0.01 | ABACABB | abacabb mortal kombat, mortal kombat blood code
Level Select | выбор уровня, sonic level select | 0.006 | Level Select | sonic level select
ASPIRINE | аспирин, aspirine gta, aspirine | 0.003 | ASPIRINE | aspirine gta
PANZER | панцер, gta panzer | 0.004 | PANZER | gta panzer
PRECIOUSPROTECTION | precious protection, preciousprotection | 0.0008 | PRECIOUSPROTECTION | precious protection
BIGBANG | big bang gta, bigbang | 0.0006 | BIGBANG | big bang gta
THUGSTOOLS | thugs tools, тугс тулс | 0.003 | THUGSTOOLS | thugs tools
PROFESSIONALTOOLS | professional tools, профешнл тулс | 0.004 | PROFESSIONALTOOLS | professional tools
NUTTERTOOLS | nutter tools | 0.0008 | NUTTERTOOLS | nutter tools
LEAVEMEALONE | leave me alone, ливми элон | 0.0012 | LEAVEMEALONE | leave me alone
UUDDLRLRBAS | uuddlrlrbas, uudd lrlr bas, incredibles cheat, the incredibles cheat | 0.0022 | UUDDLRLRBAS | incredibles cheat, the incredibles cheat, uudd lrlr bas
IDSPISPOPD | идсписпопд, idspispopd doom | 0.002 | IDSPISPOPD | idspispopd doom, noclip doom
IDDT | иддт, doom map cheat | 0.002 | IDDT | doom map cheat
IDCLEV | идклев, doom level warp | 0.002 | IDCLEV | idclev doom, level warp doom
"""
ROWS7 = [
    ("читы", "нужен конкретный код", "cheats", "a specific code is needed"),
    ("чит", "нужен конкретный код", "cheat", "a specific code is needed"),
    ("код", "нужен конкретный код", "code", "a specific code is needed"),
    ("aimbot", "это чит-программа, а не чит-код из игры", "aimbot", "a cheating program, not an in-game cheat code"),
    ("wallhack", "это чит-программа, а не чит-код из игры", "wallhack", "a cheating program, not an in-game cheat code"),
    ("cheat engine", "это внешняя программа, а не чит-код из игры", "cheat engine", "an external tool, not an in-game cheat code"),
]

R1 = tune(R1, 0.55, 0.62)
R2 = tune(R2, 0.22, 0.75)
R3 = tune(R3, 0.35, 0.7)
R4 = tune(R4, 0.3, 0.6)
R5 = tune(R5, 0.3, 0.55)
R6 = tune(R6, 0.18, 0.6)
R7 = tune(R7, 0.18, 0.5)

rare = [
    P("i20r1", "Назовите программу для электронных таблиц", "Любой эпохи, как Excel",
      "Name a spreadsheet program", "Any era, like Excel",
      ["программа", "таблицы", "электронные таблицы", "электронная таблица", "табличный процессор"], ["program", "spreadsheet", "spreadsheets", "software", "the", "a"], R1, ROWS1,
      "Засчитывать программы и сервисы для электронных таблиц любой эпохи: Excel, Google Таблицы, LibreOffice Calc, Numbers, Lotus 1-2-3, VisiCalc, Quattro Pro, а также российские аналоги (МойОфис, Р7-Офис). Название набора офисных программ (LibreOffice, OpenOffice, WPS) считается ответом про их табличный редактор. Текстовые редакторы, презентации, базы данных (Access) и языки запросов не засчитывать.",
      "Count spreadsheet programs and services of any era: Excel, Google Sheets, LibreOffice Calc, Numbers, Lotus 1-2-3, VisiCalc, Quattro Pro, and Russian alternatives (MyOffice, R7-Office). The name of an office suite (LibreOffice, OpenOffice, WPS) counts as its spreadsheet editor. Word processors, presentation tools, databases (Access) and query languages do not count.",
      ("Lotus Improv", "эту программу для электронных таблиц Lotus Development выпустила в 1991 году сначала для NeXTSTEP, позже для Windows 3.1, и формулы в ней хранились отдельно от ячеек; продукт давно снят с производства",
       "Lotus Development released this spreadsheet in 1991, first for NeXTSTEP and later for Windows 3.1, and it kept formulas outside the cells; the product is long discontinued")),
    P("i20r2", "Назовите термин или модель из анализа временных рядов", "Как ARIMA или сезонность",
      "Name a term or model from time series analysis", "Like ARIMA or seasonality",
      ["термин", "модель", "анализ временных рядов", "временные ряды"], ["term", "time series analysis", "the", "a"], R2, ROWS2,
      "Засчитывать термины, модели, тесты, метрики и методы анализа и прогнозирования временных рядов: ARIMA, сезонность, тренд, стационарность, Prophet, LSTM, тест Дики-Фуллера, показатель Херста. Название метода и его сокращение (STL и декомпозиция STL) считаются одним ответом. Общие слова («модель», «анализ»), сам «временной ряд» и методы без связи с временными рядами (линейная регрессия, кластеризация) не засчитывать.",
      "Count terms, models, tests, metrics and methods of time series analysis and forecasting: ARIMA, seasonality, trend, stationarity, Prophet, LSTM, the Dickey-Fuller test, the Hurst exponent. A method and its abbreviation (STL and STL decomposition) are one answer. General words (model, analysis), the phrase time series itself and methods with no time series link (linear regression, clustering) do not count.",
      ("Hurst exponent", "показатель назван в честь британского гидролога Гарольда Эдвина Херста (1880-1978), который изучал Нил и ёмкость водохранилищ, и измеряет долгую память временного ряда",
       "the exponent is named after the British hydrologist Harold Edwin Hurst (1880-1978), who studied the Nile and reservoir capacity, and it measures the long-term memory of a time series")),
    P("i20r3", "Назовите компанию или проект беспилотных автомобилей", "Роботакси, грузовики или автопилот, как Waymo",
      "Name a self-driving car company or project", "Robotaxis, trucks or driver assistance, like Waymo",
      ["компания", "проект", "беспилотные автомобили", "беспилотный автомобиль"], ["company", "project", "self driving", "self-driving", "autonomous", "the", "a"], R3, ROWS3,
      "Засчитывать компании и проекты беспилотных автомобилей: роботакси (Waymo, Cruise, Яндекс), грузовики (Aurora, TuSimple), системы помощи водителю (Tesla Autopilot, Super Cruise), исследовательские машины (Stanley, Boss, Navlab) и поставщиков автономных систем (Mobileye, NVIDIA Drive). Компания и её главный продукт считаются одним ответом. Автопроизводителей без отдельного названия самоуправляемой системы и датчики (лидар) не засчитывать.",
      "Count self-driving car companies and projects: robotaxis (Waymo, Cruise, Yandex), trucks (Aurora, TuSimple), driver-assistance systems (Tesla Autopilot, Super Cruise), research vehicles (Stanley, Boss, Navlab) and suppliers of autonomous systems (Mobileye, NVIDIA Drive). A company and its main product are one answer. Automakers without a separately named self-driving system and sensors (lidar) do not count.",
      ("Stanley", "это модифицированный Volkswagen Touareg Стэнфордской гоночной команды под руководством Себастьяна Труна: в 2005 году он выиграл DARPA Grand Challenge и получил приз в 2 миллиона долларов",
       "a modified Volkswagen Touareg of the Stanford Racing Team led by Sebastian Thrun; in 2005 it won the DARPA Grand Challenge and the 2 million dollar prize")),
    P("i20r4", "Назовите создателя языка программирования", "Хватит фамилии, как ван Россум",
      "Name the creator of a programming language", "Surname is enough, like van Rossum",
      ["создатель", "создатель языка", "автор языка", "автор", "разработчик языка"], ["creator", "author", "inventor", "language creator", "the", "a"], R4, ROWS4,
      "Засчитывать людей, которые создали или возглавили разработку языка программирования; хватит фамилии. Создателя засчитывать и по русской, и по английской записи имени (ван Россум, van Rossum). Соавторов (Томпсон и Пайк для Go, Ахо и Керниган для AWK) засчитывать каждого отдельным ответом. Компании, названия языков и авторов только операционных систем или библиотек не засчитывать.",
      "Count people who created or led the design of a programming language; a surname is enough. Both the Russian and English spelling of a name count (ван Россум, van Rossum). Co-creators (Thompson and Pike for Go, Aho and Kernighan for AWK) are separate answers. Companies, language names and authors of only operating systems or libraries do not count.",
      ("Жан Ишбиа", "французский информатик возглавлял проектирование Ada с 1977 по 1983 год: проект сначала назывался Green и стал Ada после того, как его выбрали в 1978 году",
       "the French computer scientist led the design of Ada from 1977 to 1983; the design was first called Green and became Ada after it was selected in 1978")),
    P("i20r5", "Назовите японскую IT- или электронную компанию", "Игровые тоже, как Sony",
      "Name a Japanese tech or electronics company", "Game companies count too, like Sony",
      ["компания", "японская компания", "японская it компания", "японская электроника"], ["company", "japanese company", "japanese", "the", "a"], R5, ROWS5,
      "Засчитывать японские компании, занятые электроникой, IT, играми, оборудованием и интернет-сервисами: Sony, Nintendo, Toshiba, Hitachi, Fujitsu, Sega, Rakuten, Canon. Компании, которые сменили имя (Matsushita и Panasonic), считаются одним ответом. Корейские, китайские и американские компании не засчитывать, даже если у них есть японское подразделение.",
      "Count Japanese companies in electronics, IT, games, hardware and internet services: Sony, Nintendo, Toshiba, Hitachi, Fujitsu, Sega, Rakuten, Canon. Companies that changed their name (Matsushita and Panasonic) are one answer. Korean, Chinese and American companies do not count, even with a Japanese subsidiary.",
      ("Taito", "компания основана в Японии в 1953 году Майклом Коганом, её название 太東 складывается из слов «Тихий океан» и «Дальний Восток», а в 1978 году она выпустила Space Invaders",
       "the company was founded in Japan in 1953 by Michael Kogan, its name 太東 combines the words for the Pacific Ocean and the Far East, and in 1978 it released Space Invaders")),
    P("i20r6", "Назовите гаджет, который смартфоны почти вытеснили", "Тип устройства, как пейджер",
      "Name a gadget that smartphones have mostly replaced", "A kind of device, like a pager",
      ["гаджет", "устройство", "вытеснил смартфон", "вытесненный гаджет"], ["gadget", "device", "replaced by smartphone", "the", "a"], R6, ROWS6,
      "Засчитывать тип устройства, функцию которого смартфон взял на себя: пейджер, MP3-плеер, КПК, цифровой фотоаппарат, GPS-навигатор, калькулятор, будильник, диктофон. Конкретная марка и тип устройства (iPod и MP3-плеер, Kindle и электронная книга) считаются одним ответом. Сам смартфон, планшет и устройства, которые смартфон не вытеснил, не засчитывать.",
      "Count a kind of device whose function the smartphone took over: pager, MP3 player, PDA, digital camera, GPS navigator, calculator, alarm clock, voice recorder. A brand and its device type (iPod and MP3 player, Kindle and e-reader) are one answer. The smartphone itself, tablets and devices that smartphones have not replaced do not count.",
      ("Flip Video", "карманная видеокамера Pure Digital Technologies: 21 мая 2009 года Cisco купила компанию за 590 миллионов долларов акциями, а 12 апреля 2011 года закрыла линейку",
       "the pocket camcorder line of Pure Digital Technologies: Cisco bought the company on 21 May 2009 for 590 million dollars in stock and closed the line on 12 April 2011")),
    P("i20r7", "Назовите чит-код из видеоигры", "Настоящий код, как IDDQD",
      "Name a video game cheat code", "A real code, like IDDQD",
      ["чит", "чит код", "чит-код", "читы", "код из игры"], ["cheat", "cheat code", "code", "cheats", "the", "a"], R7, ROWS7,
      "Засчитывать настоящие чит-коды, консольные команды и последовательности нажатий, которые существуют в играх: IDDQD, Konami Code, HESOYAM, Motherlode, Power Overwhelming. Код и его запись на русском («конами код») или в виде нажатий считаются одним ответом. Общие слова («чит», «код»), внешние программы-читы (Cheat Engine, aimbot) и выдуманные комбинации не засчитывать.",
      "Count real cheat codes, console commands and button sequences that exist in games: IDDQD, Konami Code, HESOYAM, Motherlode, Power Overwhelming. A code and its Russian spelling or its button sequence count as one answer. General words (cheat, code), external cheat tools (Cheat Engine, aimbot) and invented combinations do not count.",
      ("UUDDLRLRBAS", "в игре The Incredibles, если ввести эту последовательность на клавиатуре читов, восстанавливается 25 процентов здоровья без ограничения числа использований; это вариант Konami Code, созданного Кадзухисой Хасимото для NES-версии Gradius",
       "in the game The Incredibles, typing this sequence on the cheats keyboard restores 25 percent health with unlimited uses; it is a variant of the Konami Code, created by Kazuhisa Hashimoto for the NES port of Gradius")),
]

write_day(20, rare, OUT, EN_OUT, "gen_it_day20.py")
