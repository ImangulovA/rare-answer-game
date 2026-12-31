"""Generate content/it/days/day22.json and content/it/en/day22_en.txt (IT Edition day 22 = 2027-01-22).

Usage (from the project folder):
    python scripts/it/gen_it_day22.py content/it/days/day22.json content/it/en/day22_en.txt
    python scripts/add_en.py content/it/days/day22.json content/it/en/day22_en.txt
    python scripts/it/verify_it_day.py content/it/days/day22.json

Prompts: content/it/candidates_days7-30.json, ids i22r1..i22r7 (r8x spares skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases.
Shares are eyeball estimates (unverified), as in the main game. Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i22r1 cloud storage or file sharing ----------------
# Golden: en.wikipedia.org/wiki/Ubuntu_One (read 2026-12-31): "In April 2014, Canonical announced that the cloud storage
# and synchronization features would be shut down" (end of July 2014); infobox: first release May 13, 2009.
GOLDEN_R1 = ("Ubuntu One", "облачное хранилище Canonical запустили в мае 2009 года, а в апреле 2014 года компания объявила, что хранилище и синхронизацию закроют, и от сервиса остался только единый вход", "Canonical launched this cloud storage in May 2009, and in April 2014 announced that storage and sync would be shut down, leaving only the single sign-on")
R1 = """
Google Drive | гугл диск, гугл драйв, google диск, gdrive, g drive, диск гугл | 0.24 | Google Drive | gdrive, google disk
Dropbox | дропбокс, дропбох | 0.17 | Dropbox | drop box
Яндекс Диск | yandex disk, яндекс.диск, ya disk, яндекс диск | 0.12 | Yandex Disk | yandex.disk, ya disk
OneDrive | вандрайв, one drive, ван драйв, onedrive microsoft, skydrive | 0.08 | OneDrive | one drive, microsoft onedrive
iCloud | айклауд, icloud drive, айклаут, i cloud | 0.06 | iCloud | icloud drive
Mega | mega.nz, мега, mega nz | 0.035 | Mega | mega.nz, mega nz
Облако Mail.ru | mail.ru cloud, облако mail.ru, облако майл ру, облако мейл, cloud mail.ru | 0.03 | Mail.ru Cloud | cloud mail.ru, mail ru cloud
Amazon S3 | s3, амазон с3, aws s3, simple storage service | 0.025 | Amazon S3 | s3, aws s3
WeTransfer | вутрансфер, we transfer, вэтрансфер | 0.02 | WeTransfer | we transfer
Box | бокс, box.com | 0.015 | Box | box.com
Mediafire | медиафайр, media fire | 0.012 | MediaFire | media fire
Rapidshare | рапидшара, rapid share | 0.012 | RapidShare | rapid share
Megaupload | мегааплоад, мега аплоад, mega upload | 0.012 | Megaupload | mega upload
Torrent | торрент, торренты, bittorrent, битторрент | 0.012 | BitTorrent | torrent, torrents
Яндекс Облако | yandex cloud, yandex object storage, яндекс cloud | 0.008 | Yandex Cloud | yandex object storage
pCloud | пклауд, пи клауд, p cloud | 0.008 | pCloud | p cloud
Sync.com | синк, sync, sync com | 0.006 | Sync.com | sync, sync com
Nextcloud | некстклауд, некст клауд, next cloud | 0.01 | Nextcloud | next cloud
ownCloud | оунклауд, овнклауд, own cloud | 0.006 | ownCloud | own cloud
Google Cloud Storage | gcs, гугл клауд сторадж, google cloud storage bucket | 0.008 | Google Cloud Storage | gcs
Azure Blob Storage | azure blob, блоб storage, azure storage, азур блоб | 0.006 | Azure Blob Storage | azure blob, azure storage
Backblaze | бэкблейз, backblaze b2, b2 | 0.006 | Backblaze | backblaze b2
Tresorit | трезорит | 0.003 | Tresorit |
SpiderOak | спайдеролк, spider oak | 0.003 | SpiderOak | spider oak
Syncthing | синкзинг, синкзин | 0.005 | Syncthing |
Resilio Sync | resilio, btsync, bittorrent sync, ресилио | 0.003 | Resilio Sync | resilio, btsync, bittorrent sync
Seafile | сифайл | 0.002 | Seafile |
Filen | филен | 0.0008 | Filen |
Proton Drive | протон драйв, protondrive, proton | 0.006 | Proton Drive | protondrive
MEGAsync | мегасинк, mega sync | 0.0012 | MEGAsync | mega sync
Файлы Mail.ru | files.mail.ru, файлообменник mail.ru | 0.0015 | Files.mail.ru | files mail ru
Turbobit | турбобит, turbo bit | 0.005 | Turbobit | turbo bit
Depositfiles | депозитфайлс, deposit files, депозит | 0.006 | DepositFiles | deposit files
Letitbit | летитбит, let it bit | 0.003 | Letitbit | let it bit
Narod.ru | народ.ру, народ ру, narod, народ | 0.005 | Narod.ru | narod, narod ru
Ifolder | ифолдер, ifolder.ru, i folder | 0.004 | iFolder | ifolder.ru, i folder
Zalil.ru | залил.ру, залил ру, zalil | 0.0015 | Zalil.ru | zalil, zalil ru
Uploaded | аплоадед, uploaded.to, uploaded.net | 0.004 | Uploaded | uploaded.to, uploaded.net
4shared | 4 шаред, фор шаред, 4 shared | 0.006 | 4shared | 4 shared
Hotfile | хотфайл, hot file | 0.003 | Hotfile | hot file
Fileserve | файлсервер, file serve | 0.0015 | FileServe | file serve
Filesonic | филсоник, file sonic | 0.0012 | FileSonic | file sonic
Sendspace | сендспейс, send space | 0.003 | SendSpace | send space
Dropmefiles | дропмифайлс, dropmefiles.com | 0.0015 | DropMeFiles | drop me files
Файлы.рф | filesharing rf, файловый обмен | 0.0006 | files.rf |
Transfer.sh | transfersh, трансфер ш | 0.0015 | transfer.sh | transfersh
Firefox Send | ff send, firefox send service | 0.0015 | Firefox Send | ff send
Smash | smash.com, смэш | 0.0006 | Smash | fromsmash
Hightail | yousendit, юсендит, you send it | 0.002 | Hightail | yousendit, you send it
Sugarsync | шугарсинк, sugar sync | 0.002 | SugarSync | sugar sync
Carbonite | карбонайт | 0.0015 | Carbonite |
Idrive | айдрайв, i drive, idrive cloud | 0.002 | IDrive | i drive
Livedrive | лайвдрайв, live drive | 0.0008 | Livedrive | live drive
Egnyte | эгнайт | 0.0012 | Egnyte |
Citrix ShareFile | sharefile, шарфайл | 0.0012 | Citrix ShareFile | sharefile
Wuala | вуала | 0.0008 | Wuala |
Ubuntu One | убунту уан, ubuntu 1, убунту one | 0.0012 | Ubuntu One | ubuntu 1
Amazon Drive | amazon cloud drive, амазон драйв, amazon photos | 0.002 | Amazon Drive | amazon cloud drive
Samsung Cloud | самсунг клауд | 0.003 | Samsung Cloud |
Huawei Cloud | huawei drive, хуавей клауд | 0.002 | Huawei Cloud | huawei drive
Baidu Netdisk | baidu pan, baidu cloud, байду диск | 0.002 | Baidu Netdisk | baidu pan, baidu cloud
Aliyun Drive | alipan, aliyundrive, алиюнь | 0.0006 | Aliyun Drive | alipan
MS SharePoint | sharepoint, шарпоинт, share point | 0.012 | SharePoint | share point
GitHub | гитхаб | 0.003 | GitHub |
Cloudflare R2 | r2, клаудфлер r2 | 0.001 | Cloudflare R2 | r2
Wasabi | васаби | 0.001 | Wasabi |
DigitalOcean Spaces | digitalocean space, do spaces | 0.0012 | DigitalOcean Spaces | do spaces
Storj | сторж, storj dcs | 0.0006 | Storj | storj dcs
"""
ROWS1 = [
    ("ftp", "это протокол передачи файлов, а не сервис", "a file transfer protocol, not a service"),
    ("флешка", "это физический накопитель, а не облако", "usb stick", "a physical drive, not a cloud service"),
    ("telegram", "это мессенджер, а не хранилище", "a messenger, not a storage service"),
    ("whatsapp", "это мессенджер, а не хранилище", "a messenger, not a storage service"),
    ("email", "это почта, а не хранилище", "e-mail, not a storage service"),
    ("github pages", "это хостинг сайтов, а не файловое хранилище", "website hosting, not file storage"),
    ("облако", "нужно назвать конкретный сервис", "cloud", "name a specific service"),
    ("хранилище", "нужно назвать конкретный сервис", "storage", "name a specific service"),
]

# ---------------- i22r2 venture capital firm or accelerator ----------------
# Golden: en.wikipedia.org/wiki/Plug_and_Play_Tech_Center (read 2026-12-31): the founders "invested in some of the
# tenants in 165 University Avenue during their early stages. These included Google, PayPal, Logitech and Danger."
GOLDEN_R2 = ("Plug and Play", "фонд начинался с офисного здания в Пало-Алто, а в числе его первых жильцов, в которых он вложился, были Google и PayPal", "it began as an office building in Palo Alto, and among the early tenants it invested in were Google and PayPal")
R2 = """
Y Combinator | ycombinator, yc, ай комбинатор, уай комбинатор, ю комбинатор, комбинатор, y-combinator | 0.3 | Y Combinator | ycombinator, yc
Sequoia Capital | sequoia, секвойя, сикуойя, секвойя капитал, sequoia capital | 0.09 | Sequoia Capital | sequoia
Andreessen Horowitz | a16z, андрессен горовиц, andreessen, a 16 z, a16, горовиц, андриссен | 0.08 | Andreessen Horowitz | a16z, andreessen, a and h
Techstars | текстарс, тех старс, techstars accelerator | 0.06 | Techstars | tech stars
500 Startups | 500 global, 500 стартапс, 500 startup, 500 | 0.04 | 500 Startups | 500 global, 500 startup
Accel | акцел, accel partners | 0.025 | Accel | accel partners
Index Ventures | индекс венчурс, index | 0.015 | Index Ventures | index
Kleiner Perkins | клайнер перкинс, kleiner, kpcb, клейнер перкинс | 0.03 | Kleiner Perkins | kleiner, kpcb
Benchmark | бенчмарк, benchmark capital | 0.02 | Benchmark | benchmark capital
Greylock | грейлок, greylock partners | 0.012 | Greylock | greylock partners
Lightspeed | лайтспид, lightspeed venture partners, lightspeed ventures | 0.012 | Lightspeed | lightspeed venture partners
Founders Fund | фаундерс фонд, founders | 0.025 | Founders Fund | founders
SoftBank Vision Fund | softbank, софтбанк, vision fund, софтбанк вижн фонд | 0.03 | SoftBank Vision Fund | softbank, vision fund
Tiger Global | тайгер глобал, tiger | 0.02 | Tiger Global | tiger
General Catalyst | дженерал каталист, general catalyst partners | 0.01 | General Catalyst | general catalyst partners
Insight Partners | инсайт партнерс, insight | 0.008 | Insight Partners | insight
NEA | new enterprise associates, нэа | 0.006 | NEA | new enterprise associates
Bessemer Venture Partners | bessemer, бессемер, bvp | 0.01 | Bessemer Venture Partners | bessemer, bvp
Khosla Ventures | khosla, хосла, косла | 0.01 | Khosla Ventures | khosla
Union Square Ventures | usv, юнион сквер | 0.01 | Union Square Ventures | usv
First Round Capital | first round, ферст раунд | 0.008 | First Round Capital | first round
Coatue | коэтью, коату | 0.008 | Coatue |
Battery Ventures | battery, бэтери | 0.005 | Battery Ventures | battery
IVP | institutional venture partners | 0.003 | IVP | institutional venture partners
Lux Capital | lux, люкс капитал | 0.004 | Lux Capital | lux
Thrive Capital | thrive, трайв | 0.01 | Thrive Capital | thrive
Redpoint | редпойнт, redpoint ventures | 0.006 | Redpoint | redpoint ventures
Balderton | болдертон, balderton capital | 0.004 | Balderton | balderton capital
Atomico | атомико | 0.006 | Atomico |
Northzone | нортзон | 0.002 | Northzone |
Creandum | креандум | 0.002 | Creandum |
Antler | антлер | 0.01 | Antler |
Entrepreneur First | ef, ентрепренер ферст | 0.006 | Entrepreneur First | ef
Seedcamp | сидкемп, seed camp | 0.006 | Seedcamp | seed camp
Station F | стейшн ф, station f | 0.008 | Station F |
Startupbootcamp | стартапбутемп, startup bootcamp | 0.003 | Startupbootcamp | startup bootcamp
Alchemist Accelerator | alchemist, алхимик | 0.004 | Alchemist Accelerator | alchemist
Plug and Play | plug and play tech center, pnp, плаг энд плей, plug & play | 0.002 | Plug and Play | plug and play tech center, pnp
Dreamit | дримит | 0.001 | Dreamit |
Capital Factory | капитал фактори | 0.001 | Capital Factory |
Rocket Internet | рокет интернет | 0.008 | Rocket Internet | rocket
Betaworks | бетаворкс, beta works | 0.003 | Betaworks | beta works
Imagine K12 | imagine k 12, имэджин k12 | 0.0006 | Imagine K12 | imagine k 12
AngelPad | энджелпэд, angel pad | 0.002 | AngelPad | angel pad
Mucker | макер | 0.0008 | Mucker |
SOSV | сосв | 0.002 | SOSV |
HAX | хакс | 0.003 | HAX |
Surge | сардж, surge sequoia | 0.0015 | Surge | sequoia surge
Sequoia Capital India | peak xv, peak xv partners, пик xv | 0.0012 | Peak XV Partners | peak xv, sequoia india
Matrix Partners | матрикс партнерс, matrix | 0.003 | Matrix Partners | matrix
Mayfield | мейфилд, mayfield fund | 0.0015 | Mayfield | mayfield fund
Draper Fisher Jurvetson | dfj, драпер, дрейпер | 0.003 | Draper Fisher Jurvetson | dfj, draper
Draper University | драпер юниверсити | 0.0012 | Draper University |
Bain Capital Ventures | bain capital, бэйн | 0.003 | Bain Capital Ventures | bain capital
Jungle Ventures | джангл венчурс, jungle | 0.0006 | Jungle Ventures | jungle
Fidelity | фиделити | 0.002 | Fidelity |
Венчурный фонд Фонд развития интернет-инициатив | ФРИИ, frii, фонд развития интернет инициатив | 0.012 | Internet Initiatives Development Fund | frii, iidf
Фонд Бортника | фонд содействия инновациям, бортника, fasie, фсии | 0.006 | Bortnik Fund | fasie, foundation for assistance to small innovative enterprises
Сколково | skolkovo, сколково фонд, фонд сколково, инновационный центр сколково | 0.012 | Skolkovo | skolkovo foundation
Starta Ventures | старта венчурс, starta | 0.0012 | Starta Ventures | starta
Runa Capital | рuna, руна капитал, runa | 0.003 | Runa Capital | runa
Almaz Capital | алмаз капитал, almaz, алмаз | 0.002 | Almaz Capital | almaz
Digital Future | диджитал фьюче, digital future ventures | 0.0006 | Digital Future | digital future ventures
Target Global | таргет глобал, target | 0.002 | Target Global | target
Sistema VC | система вс, система венчур, sistema | 0.002 | Sistema VC | sistema
Mail.ru Group Ventures | ру венчурс, vk ventures | 0.0008 | VK Ventures | mail.ru ventures
Flint Capital | флинт капитал, flint | 0.0006 | Flint Capital | flint
Phystech Ventures | физтех венчурс, phystech | 0.0008 | Phystech Ventures | phystech
Венчурные инвестиции МТС | mts startup hub, мтс стартап хаб, mts venture | 0.0006 | MTS Startup Hub | mts venture
Sberbank Ventures | sber ventures, сбер венчурс | 0.0008 | Sber Ventures | sberbank ventures
"""
ROWS2 = [
    ("shark tank", "это телешоу, а не фонд", "a TV show, not a fund"),
    ("dragons den", "это телешоу, а не фонд", "dragon's den", "a TV show, not a fund"),
    ("kickstarter", "это краудфандинг, а не фонд или акселератор", "crowdfunding, not a fund or an accelerator"),
    ("patreon", "это платформа для донатов, а не фонд", "a donation platform, not a fund"),
    ("crunchbase", "это база данных о компаниях, а не фонд", "a company database, not a fund"),
    ("angellist", "это платформа для инвесторов, а не фонд", "an investor platform, not a fund"),
    ("венчур", "нужно назвать конкретный фонд или акселератор", "venture", "name a specific fund or accelerator"),
    ("фонд", "нужно назвать конкретный фонд или акселератор", "fund", "name a specific fund or accelerator"),
]

# ---------------- i22r3 ML problem ----------------
# Golden: en.wikipedia.org/wiki/Catastrophic_interference (read 2026-12-31): "Catastrophic interference, also known as
# catastrophic forgetting, is the tendency of an artificial neural network to abruptly and drastically forget previously
# learned information upon learning new information"; the term was "originally coined by McCloskey and Cohen (1989)".
GOLDEN_R3 = ("Catastrophic forgetting", "сеть резко и почти полностью забывает прежние знания, когда учится новому; на эту проблему в 1989 году обратили внимание Макклоски и Коэн", "the network abruptly forgets what it learned before when it learns something new; McCloskey and Cohen brought attention to it in 1989")
R3 = """
Overfitting | переобучение, оверфиттинг, оверфитинг, переобучение модели, переобучился | 0.3 | Overfitting | over fitting, overfit
Underfitting | недообучение, андерфиттинг, андерфитинг, недообучение модели | 0.1 | Underfitting | under fitting, underfit
Vanishing gradient | затухающий градиент, исчезающий градиент, затухание градиента, затухающие градиенты, vanishing gradients | 0.07 | Vanishing gradient | vanishing gradients
Exploding gradient | взрывающийся градиент, взрыв градиента, взрывной градиент, exploding gradients, взрывающиеся градиенты | 0.04 | Exploding gradient | exploding gradients
Data leakage | утечка данных, лик данных, target leakage, утечка таргета, data leak | 0.06 | Data leakage | data leak, target leakage, leakage
Class imbalance | дисбаланс классов, несбалансированные классы, imbalanced data, несбалансированность, дисбаланс | 0.04 | Class imbalance | imbalanced data, imbalance
Bias | смещение, байас, предвзятость, предвзятость модели, bias in data | 0.04 | Bias | model bias, algorithmic bias
Hallucination | галлюцинации, галлюцинация, hallucinations, галлюцинирование | 0.06 | Hallucination | hallucinations
Concept drift | дрейф концепции, дрифт, концептуальный дрейф | 0.015 | Concept drift | drift
Data drift | дрейф данных, дрифт данных, data shift | 0.02 | Data drift | data shift
Distribution shift | сдвиг распределения, covariate shift, ковариатный сдвиг, domain shift | 0.012 | Distribution shift | covariate shift, domain shift
Catastrophic forgetting | катастрофическое забывание, забывание, catastrophic interference | 0.002 | Catastrophic forgetting | catastrophic interference, forgetting
Mode collapse | коллапс мод, схлопывание мод, коллапс режимов, mode collapse gan | 0.01 | Mode collapse | collapse
Dying ReLU | умирающий relu, умирающая relu, мёртвый relu, dead relu, мертвые нейроны | 0.006 | Dying ReLU | dead relu, dead neurons
Curse of dimensionality | проклятие размерности, проклятье размерности | 0.02 | Curse of dimensionality | dimensionality curse
Adversarial examples | состязательные примеры, adversarial атаки, adversarial attack, враждебные примеры, adversarial | 0.012 | Adversarial examples | adversarial attack, adversarial attacks
Prompt injection | промпт инъекция, инъекция промпта, prompt injections | 0.012 | Prompt injection | prompt injections
Jailbreak | джейлбрейк, jailbreaking, взлом модели | 0.006 | Jailbreak | jailbreaking
Training-serving skew | training serving skew, перекос обучения и применения, train serve skew | 0.002 | Training-serving skew | training serving skew, train serve skew
Label noise | шум в разметке, зашумлённые метки, шум меток, noisy labels, шумные метки | 0.01 | Label noise | noisy labels
Sampling bias | смещение выборки, selection bias, смещённая выборка | 0.01 | Sampling bias | selection bias
Survivorship bias | ошибка выжившего, систематическая ошибка выжившего | 0.004 | Survivorship bias |
Simpson's paradox | парадокс симпсона, simpsons paradox | 0.004 | Simpson's paradox | simpsons paradox
Multicollinearity | мультиколлинеарность, коллинеарность, мультиколлинеарность признаков | 0.01 | Multicollinearity | collinearity
Outliers | выбросы, аномальные значения, outlier | 0.015 | Outliers | outlier
Missing values | пропуски, пропущенные значения, пропуски в данных, nan, missing data | 0.015 | Missing values | missing data, nans
Local minima | локальные минимумы, локальный минимум, застревание в локальном минимуме, local minimum | 0.02 | Local minima | local minimum
Saddle point | седловая точка, седловые точки, saddle points | 0.003 | Saddle point | saddle points
Posterior collapse | коллапс апостериорного распределения, posterior collapse vae | 0.0012 | Posterior collapse |
Reward hacking | взлом награды, reward hack, специфицирование награды, specification gaming | 0.006 | Reward hacking | reward hack, specification gaming
Sycophancy | подхалимство, угодничество, сикофантия | 0.003 | Sycophancy |
Context window overflow | переполнение контекста, превышение контекстного окна, context overflow | 0.004 | Context window overflow | context overflow
Lost in the middle | потеря в середине контекста, lost in middle | 0.001 | Lost in the middle | lost in middle
Model collapse | коллапс модели, деградация на синтетических данных, model autophagy | 0.003 | Model collapse |
Data poisoning | отравление данных, poisoning, data poison | 0.004 | Data poisoning | data poison, poisoning
Backdoor attack | бэкдор, backdoor, бэкдор в модели | 0.002 | Backdoor attack | backdoor
Membership inference | атака на членство, membership inference attack | 0.0008 | Membership inference | membership inference attack
Model inversion | инверсия модели, model inversion attack | 0.0008 | Model inversion | model inversion attack
Training instability | нестабильность обучения, нестабильное обучение, расходимость обучения, divergence | 0.008 | Training instability | divergence
Loss spikes | всплески loss, скачки лосса, loss spike | 0.0012 | Loss spikes | loss spike
NaN loss | nan в loss, лосс nan, nan loss, loss nan | 0.006 | NaN loss | loss nan, nan in loss
Slow convergence | медленная сходимость, долгая сходимость | 0.01 | Slow convergence | convergence
Non-convergence | несходимость, не сходится, модель не сходится | 0.008 | Non-convergence | does not converge, nonconvergence
Memory leak | утечка памяти, out of memory, oom, нехватка памяти, cuda out of memory | 0.012 | Out of memory | oom, cuda out of memory, memory leak
Shortcut learning | обучение на шорткатах, shortcut, shortcuts | 0.002 | Shortcut learning | shortcuts
Clever Hans effect | эффект умного ганса, clever hans, умный ганс | 0.0008 | Clever Hans effect | clever hans
Spurious correlation | ложная корреляция, ложные корреляции, spurious correlations | 0.012 | Spurious correlation | spurious correlations
Goodhart's law | закон гудхарта, гудхарт, goodhart | 0.002 | Goodhart's law | goodhart
Cold start | холодный старт, cold start problem, проблема холодного старта | 0.01 | Cold start | cold start problem
Feedback loop | петля обратной связи, feedback loops, обратная связь | 0.008 | Feedback loop | feedback loops
Fairness | несправедливость модели, fairness, дискриминация, дискриминация моделью | 0.012 | Unfairness | fairness, discrimination
Interpretability | неинтерпретируемость, чёрный ящик, black box, интерпретируемость | 0.015 | Black box | interpretability, uninterpretability
Data scarcity | нехватка данных, мало данных, недостаток данных | 0.015 | Data scarcity | lack of data, not enough data
Noisy data | шумные данные, шум в данных, шум, noise | 0.012 | Noisy data | noise, data noise
Gradient noise | шум градиента, gradient noise | 0.0006 | Gradient noise |
Ill-conditioning | плохая обусловленность, плохо обусловленная матрица | 0.0012 | Ill-conditioning | ill conditioned
Numerical instability | численная нестабильность, численная неустойчивость, переполнение, overflow | 0.004 | Numerical instability | overflow, underflow
Quantization error | ошибка квантования, потеря точности при квантовании | 0.0012 | Quantization error |
Latency | задержка, высокая задержка, латентность, latency | 0.015 | Latency | high latency
Hardware failure | сбой gpu, сбой железа | 0.0008 | GPU failure |
Stale model | устаревание модели, устаревшая модель, model decay, model staleness | 0.004 | Model decay | model staleness, stale model
Sparse rewards | разреженные награды, sparse reward, разреженная награда | 0.001 | Sparse rewards | sparse reward
Exploration-exploitation dilemma | исследование и эксплуатация, exploration exploitation, дилемма исследование-эксплуатация | 0.0012 | Exploration-exploitation dilemma | exploration exploitation tradeoff
Bias-variance tradeoff | компромисс смещения и дисперсии, bias variance tradeoff, bias-variance, смещение и разброс, bias variance dilemma | 0.015 | Bias-variance tradeoff | bias variance, bias variance dilemma
Tokenization errors | ошибки токенизации, проблемы токенизации | 0.0008 | Tokenization errors | tokenization issues
"""
ROWS3 = [
    ("backpropagation", "это метод обучения, а не проблема", "a training method, not a problem"),
    ("ошибка", "нужно назвать конкретную проблему", "error", "name a specific problem"),
    ("баг", "нужно назвать конкретную проблему", "bug", "name a specific problem"),
    ("accuracy", "это метрика, а не проблема", "a metric, not a problem"),
    ("точность", "это метрика, а не проблема", "precision", "a metric, not a problem"),
    ("regularization", "это способ борьбы с проблемой, а не проблема", "a remedy, not a problem"),
    ("dropout", "это способ борьбы с проблемой, а не проблема", "a remedy, not a problem"),
    ("early stopping", "это способ борьбы с проблемой, а не проблема", "a remedy, not a problem"),
    ("проблема", "нужно назвать конкретную проблему", "problem", "name a specific problem"),
]

# ---------------- i22r4 feature engineering technique ----------------
# Golden: en.wikipedia.org/wiki/Power_transform (read 2026-12-31): "Box and Cox (1964) introduced the geometric mean into
# this transformation"; the transformation is by George E. P. Box and David R. Cox.
GOLDEN_R4 = ("Box-Cox transformation", "преобразование предложили статистики Джордж Бокс и Дэвид Кокс в 1964 году, а называется оно по их фамилиям", "it was proposed by the statisticians George Box and David Cox in 1964 and is named after them")
R4 = """
One-hot encoding | one hot, ван хот, ванхот, one-hot, ohe, one hot encoding, ван хот энкодинг, дамми, dummy variables, get_dummies | 0.25 | One-hot encoding | one hot, ohe, dummy variables, dummy encoding
Label encoding | лейбл энкодинг, label encoder, кодирование меток, лейбл кодирование, порядковое кодирование | 0.1 | Label encoding | label encoder
Normalization | нормализация, нормирование, min max scaling, minmax, min-max, минмакс, mимакс скейлер | 0.08 | Normalization | min max scaling, minmax, min-max scaling
Standardization | стандартизация, standard scaler, z-score, z score, zscore, стандартное масштабирование | 0.08 | Standardization | standard scaler, z score, z-score
Target encoding | таргет энкодинг, mean encoding, кодирование по таргету, кодирование средним, target mean encoding | 0.04 | Target encoding | mean encoding, target mean encoding
Binning | биннинг, бинирование, дискретизация, квантование, bucketing, discretization | 0.04 | Binning | bucketing, discretization
Polynomial features | полиномиальные признаки, полиномы, polynomial, полиномиальные | 0.04 | Polynomial features | polynomial, polynomial expansion
Log transform | логарифмирование, логарифм, log transformation, логарифмическое преобразование, log | 0.04 | Log transform | log transformation, logarithm
Feature scaling | масштабирование признаков, скейлинг, scaling, масштабирование | 0.03 | Feature scaling | scaling
PCA | метод главных компонент, главные компоненты, pca, пса | 0.03 | PCA | principal component analysis
TF-IDF | tf idf, тф идф, tfidf, тф-идф | 0.03 | TF-IDF | tf idf, tfidf
Bag of words | мешок слов, bow, bag-of-words | 0.02 | Bag of words | bow, bag-of-words
Word embeddings | эмбеддинги, embeddings, word2vec, эмбеддинг, embedding | 0.03 | Embeddings | word embeddings, embedding, word2vec
Frequency encoding | частотное кодирование, count encoding, кодирование частотой | 0.012 | Frequency encoding | count encoding
Interaction features | признаки взаимодействия, взаимодействия признаков, feature crossing, feature cross, кросс признаки, перемножение признаков | 0.015 | Interaction features | feature cross, feature crossing
Lag features | лаговые признаки, лаги, lags, lag, лаг | 0.02 | Lag features | lags, lag
Rolling statistics | скользящее среднее, rolling mean, rolling window, скользящее окно, moving average | 0.015 | Rolling statistics | rolling mean, rolling window, moving average
Date feature extraction | признаки из даты, день недели, выделение признаков из даты, datetime features, date features | 0.012 | Date feature extraction | datetime features, date features
Cyclical encoding | циклическое кодирование, sin cos encoding, синус косинус, sin/cos, cyclic encoding | 0.006 | Cyclical encoding | sin cos encoding, cyclic encoding
Imputation | импутация, заполнение пропусков, заполнение средним, mean imputation, impute | 0.03 | Imputation | impute, mean imputation
Feature selection | отбор признаков, выбор признаков, селекция признаков | 0.015 | Feature selection | selection
Outlier removal | удаление выбросов, обрезка выбросов, clipping, клиппинг, winsorization | 0.01 | Outlier clipping | outlier removal, clipping, winsorization
Robust scaling | robust scaler, робастное масштабирование | 0.006 | Robust scaling | robust scaler
Box-Cox transformation | бокс кокс, box cox, преобразование бокса кокса, бокса-кокса, boxcox | 0.002 | Box-Cox transformation | box cox, boxcox
Yeo-Johnson transformation | йео джонсон, yeo johnson, преобразование йео-джонсона | 0.0015 | Yeo-Johnson transformation | yeo johnson
Quantile transformation | квантильное преобразование, quantile transformer | 0.003 | Quantile transformation | quantile transformer
Feature hashing | hashing trick, хэширование признаков, хеширование признаков, hash trick, hashing vectorizer | 0.004 | Feature hashing | hashing trick, hash trick
Weight of evidence | woe, вес доказательства, weight of evidence woe | 0.0012 | Weight of evidence | woe
Ordinal encoding | порядковое кодирование признаков, ordinal encoder, ординальное кодирование | 0.015 | Ordinal encoding | ordinal encoder
Binary encoding | бинарное кодирование, binary encoder | 0.008 | Binary encoding | binary encoder
Leave-one-out encoding | loo encoding, leave one out | 0.0012 | Leave-one-out encoding | leave one out, loo encoding
Helmert coding | кодирование хелмерта, helmert encoding | 0.0006 | Helmert coding | helmert encoding
Feature extraction | извлечение признаков, выделение признаков, экстракция признаков | 0.015 | Feature extraction | extraction
Dimensionality reduction | снижение размерности, уменьшение размерности | 0.015 | Dimensionality reduction | reduction
t-SNE | tsne, т-сне, тсне | 0.006 | t-SNE | tsne
UMAP | юмап, умап | 0.004 | UMAP |
Autoencoder | автоэнкодер, автокодировщик, auto encoder | 0.006 | Autoencoder | auto encoder
Clustering features | кластеризация, кластерные признаки, kmeans признаки, cluster labels | 0.006 | Cluster features | clustering, cluster labels
Aggregation | агрегация, агрегированные признаки, groupby, group by, агрегаты | 0.02 | Aggregation | aggregate features, groupby, group by
Ratios | отношения признаков, доли, ratio, отношение, ratio features | 0.01 | Ratio features | ratio, ratios
Differencing | разности, дифференцирование, diff, разностные признаки, differences | 0.006 | Differencing | diff, differences
Fourier transform | преобразование фурье, фурье, fft, бпф | 0.006 | Fourier transform | fourier, fft
Wavelet transform | вейвлеты, вейвлет преобразование, wavelet | 0.003 | Wavelet transform | wavelet, wavelets
N-grams | n-граммы, нграммы, n граммы, ngram, ngrams | 0.012 | N-grams | ngram, ngrams
Stemming | стемминг, стемминг слов | 0.012 | Stemming | stemmer
Lemmatization | лемматизация, лемматизатор | 0.015 | Lemmatization | lemmatizer
Tokenization | токенизация, токенизатор | 0.02 | Tokenization | tokenizer
Stop words removal | удаление стоп-слов, стоп слова, стоп-слова, stopwords | 0.012 | Stop words removal | stopwords, stop words
Part-of-speech tags | pos tagging, разметка частей речи, pos теги, pos | 0.003 | Part-of-speech tags | pos tagging, pos
Image augmentation | аугментация, аугментации, augmentation, аугментация данных, data augmentation | 0.02 | Data augmentation | augmentation, image augmentation
Histogram of oriented gradients | hog, хог, гистограмма градиентов | 0.0012 | Histogram of oriented gradients | hog
SIFT | сифт, scale invariant feature transform | 0.0015 | SIFT | scale invariant feature transform
Mel-frequency cepstral coefficients | mfcc, мфкк, мел кепстральные коэффициенты, мел-кепстральные коэффициенты | 0.0012 | MFCC | mel frequency cepstral coefficients
Spectrogram | спектрограмма, спектрограммы | 0.004 | Spectrogram |
Geohash | геохэш, геохеш, geo hash | 0.0008 | Geohash | geo hash
Haversine distance | расстояние хаверсина, haversine, хаверсин | 0.0012 | Haversine distance | haversine
Zero-variance removal | удаление константных признаков, constant features removal, variance threshold | 0.002 | Variance threshold | zero variance removal
Rank transformation | ранговое преобразование, ранги, rank, ранжирование | 0.004 | Rank transformation | rank, ranking
Power transform | степенное преобразование, power transformer | 0.003 | Power transform | power transformer
Square root transform | корень, квадратный корень, sqrt | 0.004 | Square root transform | sqrt, square root
Reciprocal transform | обратное значение, reciprocal | 0.0008 | Reciprocal transform | reciprocal
Missing indicator | признак пропуска, индикатор пропуска, missing flag, флаг пропуска | 0.006 | Missing indicator | missing flag
SMOTE | смот, синтетическая передискретизация | 0.004 | SMOTE |
Text length features | длина текста, text length, количество слов | 0.003 | Text length | word count
"""
ROWS4 = [
    ("feature engineering", "это название самой области, а не приём", "the name of the field itself, not a technique"),
    ("конструирование признаков", "это название самой области, а не приём", "feature engineering", "the name of the field itself, not a technique"),
    ("gradient descent", "это оптимизация, а не работа с признаками", "optimization, not feature work"),
    ("relu", "это функция активации, а не работа с признаками", "an activation function, not feature work"),
    ("overfitting", "это проблема, а не приём", "a problem, not a technique"),
    ("random forest", "это модель, а не работа с признаками", "a model, not feature work"),
    ("приём", "нужно назвать конкретный приём", "technique", "name a specific technique"),
    ("кодирование", "нужно назвать конкретный вид кодирования", "encoding", "name a specific kind of encoding"),
]

# ---------------- i22r5 book about programming / CS / data science ----------------
# Golden: en.wikipedia.org/wiki/Perceptrons_(book) (read 2026-12-31): "written by Marvin Minsky and Seymour Papert and
# published in 1969"; it "is often thought to have caused a decline in neural net research in the 1970s and early 1980s".
GOLDEN_R5 = ("Perceptrons", "книгу Марвина Минского и Сеймура Пейперта 1969 года часто считают причиной того, что в 1970-х и начале 1980-х исследования нейросетей пошли на спад", "this 1969 book by Marvin Minsky and Seymour Papert is often thought to have caused a decline in neural net research in the 1970s and early 1980s")
R5 = """
Clean Code | чистый код, клин код, clean code роберт мартин, чистый код мартин | 0.35 | Clean Code | clean code martin
The Pragmatic Programmer | pragmatic programmer, программист-прагматик, программист прагматик, прагматичный программист | 0.1 | The Pragmatic Programmer | pragmatic programmer
Design Patterns | паттерны проектирования, банда четырёх, gang of four, gof, приёмы объектно-ориентированного проектирования, design patterns gof | 0.1 | Design Patterns | gang of four, gof, design patterns elements of reusable object-oriented software
Code Complete | совершенный код, код комплит, code complete макконнелл | 0.07 | Code Complete | code complete 2
Introduction to Algorithms | кормен, алгоритмы построение и анализ, clrs, введение в алгоритмы, cormen, алгоритмы кормен | 0.07 | Introduction to Algorithms | clrs, cormen
The Art of Computer Programming | искусство программирования, кнут, taocp, the art of computer programming knuth, кнут искусство программирования | 0.06 | The Art of Computer Programming | taocp, knuth
Structure and Interpretation of Computer Programs | sicp, структура и интерпретация компьютерных программ, сикп, wizard book, книга волшебника | 0.035 | Structure and Interpretation of Computer Programs | sicp, wizard book
The Mythical Man-Month | мифический человеко-месяц, мифический человеко месяц, mythical man month, человеко-месяц | 0.04 | The Mythical Man-Month | mythical man month
Refactoring | рефакторинг, рефакторинг фаулер, refactoring fowler | 0.03 | Refactoring | refactoring fowler
Head First Design Patterns | head first, хэд фёрст, хед фёрст паттерны, head first паттерны | 0.02 | Head First Design Patterns | head first
Python Crash Course | питон ускоренный курс | 0.01 | Python Crash Course | python crash course matthes
Fluent Python | fluent python, питон fluent, python fluent, python. к вершинам мастерства | 0.025 | Fluent Python | python to the heights of mastery
Automate the Boring Stuff with Python | automate the boring stuff, автоматизация рутины, automate boring stuff, автоматизация рутинных задач | 0.025 | Automate the Boring Stuff with Python | automate the boring stuff
The C Programming Language | k&r, kr, язык программирования c, язык си, кернигана и ритчи, керниган ритчи, книга кернигана и ритчи, k and r | 0.04 | The C Programming Language | k&r, k and r, kernighan and ritchie
Effective Java | эффективная java, эффективное программирование на java, effective java блох, блох | 0.02 | Effective Java | effective java bloch
Eloquent JavaScript | красноречивый javascript, eloquent js | 0.012 | Eloquent JavaScript | eloquent js
You Don't Know JS | ydkjs, you dont know js, вы не знаете js | 0.012 | You Don't Know JS | ydkjs, you dont know js
JavaScript: The Good Parts | javascript хорошие части, good parts, javascript the good parts, javascript сильные стороны | 0.012 | JavaScript: The Good Parts | the good parts, good parts
Hands-On Machine Learning | hands on machine learning, геррон, scikit-learn keras tensorflow, hands-on ml | 0.025 | Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow | hands on machine learning, hands-on ml, geron
The Elements of Statistical Learning | esl, elements of statistical learning, основы статистического обучения, хасти | 0.02 | The Elements of Statistical Learning | esl
Pattern Recognition and Machine Learning | prml, бишоп, bishop | 0.012 | Pattern Recognition and Machine Learning | prml, bishop
Deep Learning | глубокое обучение гудфеллоу, deep learning goodfellow, гудфеллоу, deep learning book | 0.03 | Deep Learning | deep learning book, goodfellow
Python for Data Analysis | python для анализа данных, маккинни, mckinney, питон для анализа данных | 0.025 | Python for Data Analysis | mckinney
Designing Data-Intensive Applications | ddia, высоконагруженные приложения, kleppmann, клеппман, designing data intensive applications | 0.035 | Designing Data-Intensive Applications | ddia, kleppmann
Grokking Algorithms | грокаем алгоритмы, grokking algorithms бхаргава | 0.045 | Grokking Algorithms | grokking
Cracking the Coding Interview | cracking the coding interview, ctci, cracking coding interview | 0.02 | Cracking the Coding Interview | ctci
Algorithms | алгоритмы седжвик, седжвик, sedgewick | 0.01 | Algorithms (Sedgewick) | algorithms sedgewick, sedgewick
Algorithm Design Manual | the algorithm design manual, скиена, skiena | 0.008 | The Algorithm Design Manual | skiena
Compilers: Principles, Techniques, and Tools | книга дракона, dragon book, драконья книга, компиляторы принципы технологии инструментарий | 0.025 | Compilers: Principles, Techniques, and Tools | dragon book
Modern Operating Systems | современные операционные системы, таненбаум, tanenbaum, modern operating systems tanenbaum | 0.02 | Modern Operating Systems | tanenbaum
Computer Networks | компьютерные сети, таненбаум сети, computer networks tanenbaum | 0.01 | Computer Networks | tanenbaum networks
Computer Systems: A Programmer's Perspective | csapp, computer systems a programmers perspective, системы программиста | 0.008 | Computer Systems: A Programmer's Perspective | csapp
Code: The Hidden Language of Computer Hardware and Software | code petzold, петцольд, код тайный язык информатики, код. тайный язык информатики | 0.015 | Code: The Hidden Language of Computer Hardware and Software | petzold, code petzold
Gödel, Escher, Bach | гёдель эшер бах, гедель эшер бах, geb, godel escher bach, эшер бах | 0.02 | Gödel, Escher, Bach | godel escher bach, geb
Domain-Driven Design | предметно-ориентированное проектирование, ddd, эванс, domain driven design, дди | 0.02 | Domain-Driven Design | ddd, domain driven design, evans
Patterns of Enterprise Application Architecture | peaa, архитектура корпоративных программных приложений, фаулер паттерны | 0.006 | Patterns of Enterprise Application Architecture | peaa
Clean Architecture | чистая архитектура, clean architecture мартин | 0.04 | Clean Architecture | clean architecture martin
The Clean Coder | чистый программист, clean coder | 0.008 | The Clean Coder | clean coder
Working Effectively with Legacy Code | legacy code, работа с унаследованным кодом, эффективная работа с унаследованным кодом, фезерс | 0.01 | Working Effectively with Legacy Code | legacy code
Test Driven Development: By Example | tdd бек, разработка через тестирование, tdd by example, kent beck tdd, tdd | 0.012 | Test-Driven Development: By Example | tdd by example, tdd
The Phoenix Project | проект феникс, феникс проект, phoenix project | 0.012 | The Phoenix Project | phoenix project
Site Reliability Engineering | sre book, sre, книга sre, google sre | 0.012 | Site Reliability Engineering | sre book, sre
The DevOps Handbook | devops handbook, руководство по devops | 0.006 | The DevOps Handbook | devops handbook
Release It! | release it, выпускайте это | 0.004 | Release It! | release it
Peopleware | пиплвер, человеческий фактор, peopleware демарко | 0.012 | Peopleware | demarco
Hackers & Painters | хакеры и художники, hackers and painters, грэм | 0.01 | Hackers & Painters | hackers and painters
The Soul of a New Machine | душа новой машины, soul of a new machine | 0.002 | The Soul of a New Machine | soul of new machine
Hacker's Delight | hackers delight, восторг хакера, delight, хакерс делайт | 0.004 | Hacker's Delight | hackers delight
Programming Pearls | жемчужины программирования, programming pearls bentley, бентли | 0.01 | Programming Pearls | bentley
The Unix Programming Environment | unix programming environment, программирование среда unix, среда программирования unix | 0.004 | The Unix Programming Environment | unix programming environment
The Practice of Programming | practice of programming, практика программирования | 0.004 | The Practice of Programming | practice of programming
The Art of Unix Programming | искусство программирования для unix, art of unix programming, рэймонд, raymond | 0.006 | The Art of Unix Programming | art of unix programming
The Cathedral and the Bazaar | собор и базар, cathedral and bazaar, кафедральный собор и базар | 0.012 | The Cathedral and the Bazaar | cathedral and bazaar
Learn You a Haskell for Great Good! | learn you a haskell, изучай haskell во имя добра, haskell во имя добра, lyah | 0.004 | Learn You a Haskell for Great Good! | learn you a haskell, lyah
Real World Haskell | real world haskell | 0.001 | Real World Haskell |
Land of Lisp | земля lisp, land of lisp | 0.0015 | Land of Lisp |
The Little Schemer | little schemer, маленький интриган | 0.003 | The Little Schemer | little schemer
Programming in Lua | программирование на lua, pil | 0.0015 | Programming in Lua | pil
Programming Rust | программирование на rust, programming rust blandy | 0.004 | Programming Rust |
The Rust Programming Language | rust book, the book, книга rust, язык программирования rust | 0.01 | The Rust Programming Language | rust book, the book
The Go Programming Language | язык программирования go, gopl, книга go, donovan kernighan | 0.006 | The Go Programming Language | gopl
Learn Python the Hard Way | learn python the hard way, изучай python сложным путём, lpthw | 0.01 | Learn Python the Hard Way | lpthw
Think Python | think python, думай как python, как думать как компьютерщик, how to think like a computer scientist | 0.006 | Think Python | how to think like a computer scientist
Introduction to Statistical Learning | islr, isl, введение в статистическое обучение, statistical learning | 0.015 | An Introduction to Statistical Learning | islr, isl
R for Data Science | r for data science, r4ds, r для data science | 0.008 | R for Data Science | r4ds
Storytelling with Data | storytelling with data, сторителлинг с данными, рассказывай историю с данными | 0.004 | Storytelling with Data |
The Visual Display of Quantitative Information | visual display of quantitative information, тафти, tufte, визуальное представление количественной информации | 0.004 | The Visual Display of Quantitative Information | tufte
How to Lie with Statistics | как лгать при помощи статистики, how to lie with statistics, хафф, как лгать статистикой | 0.012 | How to Lie with Statistics | huff
The Data Warehouse Toolkit | data warehouse toolkit, кимбалл, kimball | 0.006 | The Data Warehouse Toolkit | kimball
Fundamentals of Data Engineering | основы data engineering, fundamentals of data engineering reis | 0.008 | Fundamentals of Data Engineering | reis housley
Database System Concepts | концепции систем баз данных, silberschatz | 0.004 | Database System Concepts | silberschatz
SQL Antipatterns | sql antipatterns, антипаттерны sql, sql антипаттерны | 0.003 | SQL Antipatterns | sql anti patterns
High Performance MySQL | high performance mysql, высокопроизводительный mysql | 0.0025 | High Performance MySQL |
Artificial Intelligence: A Modern Approach | aima, искусственный интеллект современный подход, russell norvig, рассел норвиг, расселл норвиг | 0.03 | Artificial Intelligence: A Modern Approach | aima, russell and norvig
Reinforcement Learning: An Introduction | sutton barto, саттон барто, обучение с подкреплением, rl introduction | 0.008 | Reinforcement Learning: An Introduction | sutton and barto
Machine Learning Yearning | machine learning yearning, ng yearning | 0.0012 | Machine Learning Yearning | yearning
Bayesian Methods for Hackers | bayesian methods for hackers, байесовские методы для хакеров | 0.002 | Bayesian Methods for Hackers |
Perceptrons | персептроны, perceptrons minsky, минский папер | 0.0012 | Perceptrons | minsky papert
The Master Algorithm | мастер-алгоритм, master algorithm, доминго | 0.0015 | The Master Algorithm | master algorithm
Superintelligence | суперинтеллект, superintelligence bostrom | 0.0008 | Superintelligence |
"""
ROWS5 = [
    ("harry potter", "это не книга о программировании, информатике или данных", "not a book about programming, computer science or data", ),
    ("документация", "нужна книга с названием", "documentation", "a titled book is needed"),
    ("stack overflow", "это сайт вопросов и ответов, а не книга", "a Q&A site, not a book"),
    ("w3schools", "это сайт, а не книга", "a website, not a book"),
    ("книга", "нужно назвать конкретную книгу", "book", "name a specific book"),
    ("учебник", "нужно назвать конкретную книгу", "textbook", "name a specific book"),
    ("the lean startup", "это книга о бизнесе, а не о программировании", "a business book, not about programming"),
    ("sapiens", "это книга по истории, а не о программировании", "a history book, not about programming"),
]

# ---------------- i22r6 laptop brand or line ----------------
# Golden: en.wikipedia.org/wiki/GRiD_Compass (read 2026-12-31): "NASA used it on the Space Shuttle during the early
# 1980s, as it was powerful, lightweight, and compact."; introduced 1982 with a clamshell design, "the first in a portable computer".
GOLDEN_R6 = ("GRiD Compass", "ноутбук 1982 года с раскладным корпусом, первым среди портативных компьютеров, использовали на борту космических шаттлов NASA в начале 1980-х", "this 1982 laptop with the first clamshell design in a portable computer was used by NASA on the Space Shuttle in the early 1980s")
R6 = """
MacBook | макбук, макбук про, macbook pro, macbook air, макбук эйр, apple macbook, mac book, макбук air | 0.25 | MacBook | macbook pro, macbook air, mac book, apple macbook
ThinkPad | thinkpad lenovo, синкпад, тинкпад, синк пад, think pad, lenovo thinkpad, ibm thinkpad | 0.14 | ThinkPad | think pad, lenovo thinkpad, ibm thinkpad
Dell XPS | xps, дэл xps, делл xps, xps 13, dell xps 13 | 0.06 | Dell XPS | xps, xps 13
Asus ROG | rog, асус рог, republic of gamers, rog strix, asus rog strix, асус rog | 0.05 | ASUS ROG | rog, republic of gamers, asus rog strix
Lenovo Legion | legion, леново легион, легион | 0.04 | Lenovo Legion | legion
HP Pavilion | pavilion, павилион, hp павильон, hp pavilion | 0.025 | HP Pavilion | pavilion
HP Spectre | spectre, спектр, hp spectre x360, spectre x360 | 0.012 | HP Spectre | spectre, spectre x360
HP EliteBook | elitebook, элитбук, элит бук, hp elitebook | 0.02 | HP EliteBook | elitebook
HP ProBook | probook, пробук, hp probook | 0.012 | HP ProBook | probook
Dell Latitude | latitude, латитьюд, латитюд, dell latitude | 0.03 | Dell Latitude | latitude
Dell Inspiron | inspiron, инспирон, dell inspiron | 0.025 | Dell Inspiron | inspiron
Dell Alienware | alienware, элиенвэар, алиенвар, элиен вар | 0.025 | Alienware | dell alienware
Acer Aspire | aspire, аспайр, асер аспайр, acer aspire | 0.025 | Acer Aspire | aspire
Acer Predator | predator, предатор, acer predator | 0.015 | Acer Predator | predator
Acer Swift | swift, свифт, acer swift | 0.006 | Acer Swift | swift
Acer Nitro | nitro, нитро, acer nitro | 0.008 | Acer Nitro | nitro
Asus ZenBook | zenbook, дзенбук, зенбук, zen book, asus zenbook | 0.03 | ASUS ZenBook | zenbook, zen book
Asus VivoBook | vivobook, вивобук, виво бук, vivo book | 0.025 | ASUS VivoBook | vivobook, vivo book
Asus TUF | tuf gaming, tuf, туф, asus tuf gaming | 0.025 | ASUS TUF Gaming | tuf, tuf gaming
Lenovo IdeaPad | ideapad, айдиапад, идеапад, айдеапад, lenovo ideapad | 0.04 | Lenovo IdeaPad | ideapad
Lenovo Yoga | yoga, йога, леново йога, lenovo yoga | 0.03 | Lenovo Yoga | yoga
Lenovo ThinkBook | thinkbook, синкбук, тинкбук, think book | 0.006 | Lenovo ThinkBook | thinkbook, think book
Lenovo V15 | lenovo v15, v15 | 0.0015 | Lenovo V15 | v15
Microsoft Surface | surface, сёрфейс, серфейс, surface laptop, surface book, microsoft surface laptop | 0.03 | Microsoft Surface | surface, surface laptop, surface book
MSI | эмэсай, мси, msi gaming, msi stealth, msi katana, msi titan | 0.04 | MSI | msi gaming, msi stealth, msi katana
Razer Blade | razer, блейд, рейзер блейд, razer blade 15 | 0.025 | Razer Blade | razer
Huawei MateBook | matebook, матебук, хуавей матебук, mate book | 0.02 | Huawei MateBook | matebook, mate book
Honor MagicBook | magicbook, мэджикбук, honor magicbook | 0.015 | Honor MagicBook | magicbook
Xiaomi Mi Notebook | redmibook, mi notebook, сяоми ноутбук, xiaomi notebook, redmi book, xiaomi redmibook | 0.015 | Xiaomi Mi Notebook | redmibook, redmi book, xiaomi notebook
Samsung Galaxy Book | galaxy book, галакси бук, самсунг галакси бук | 0.012 | Samsung Galaxy Book | galaxy book
Samsung Notebook | samsung notebook, самсунг ноутбук, samsung np | 0.006 | Samsung Notebook |
LG Gram | gram, грам, lg грам | 0.012 | LG Gram | gram
Toshiba Satellite | satellite, сателлит, тошиба сателлит, toshiba | 0.02 | Toshiba Satellite | satellite, toshiba
Sony VAIO | vaio, вайо, сони вайо, sony vaio | 0.025 | Sony VAIO | vaio
Fujitsu Lifebook | lifebook, лайфбук, fujitsu | 0.006 | Fujitsu Lifebook | lifebook, fujitsu
Panasonic Toughbook | toughbook, тафбук, panasonic | 0.006 | Panasonic Toughbook | toughbook, panasonic
Dell Precision | precision, прецижн, dell precision | 0.004 | Dell Precision | precision
HP ZBook | zbook, збук, hp zbook | 0.008 | HP ZBook | zbook
HP Omen | omen, омен, hp omen | 0.015 | HP Omen | omen
HP Victus | victus, виктус, hp victus | 0.004 | HP Victus | victus
HP Envy | envy, энви, hp envy | 0.008 | HP Envy | envy
HP Stream | hp stream, стрим | 0.001 | HP Stream | stream
Chromebook | хромбук, chrome book, google chromebook, chromebook pixel | 0.05 | Chromebook | chrome book, google chromebook
Pixelbook | пиксельбук, pixel book, google pixelbook | 0.004 | Pixelbook | pixel book
Framework Laptop | framework, фреймворк, framework 13 | 0.008 | Framework Laptop | framework
System76 | system 76, сис76, lemur pro, oryx pro | 0.003 | System76 | system 76
Purism Librem | librem, ибрем, purism, librem 14 | 0.001 | Purism Librem | librem, purism
Tuxedo | tuxedo computers, туксидо, tuxedo infinitybook | 0.001 | Tuxedo Computers | tuxedo
Slimbook | слимбук | 0.0006 | Slimbook |
Gigabyte Aorus | aorus, аорус, gigabyte aero, aero, gigabyte | 0.012 | Gigabyte Aorus | aorus, gigabyte aero, gigabyte
Machenike | маченик | 0.002 | Machenike |
Hasee | хасе | 0.0006 | Hasee |
Thunderobot | тандерробот, thunder robot | 0.0008 | Thunderobot | thunder robot
Tecno Megabook | megabook, мегабук, tecno | 0.003 | Tecno Megabook | megabook
Infinix Inbook | inbook, инбук, infinix | 0.003 | Infinix Inbook | inbook, infinix
Chuwi | чуви, chuwi herobook, herobook | 0.004 | Chuwi | herobook
Prestigio SmartBook | smartbook, смартбук, prestigio | 0.004 | Prestigio SmartBook | smartbook, prestigio
DEXP | дексп | 0.006 | DEXP |
Digma | дигма, digma citi | 0.004 | Digma |
Irbis | ирбис | 0.002 | Irbis |
Aquarius | аквариус, aquarius cmp | 0.004 | Aquarius |
iRU | ири, айру | 0.003 | iRU |
Гравитон | graviton, гравитон н15 | 0.001 | Graviton |
Realme Book | realme book, риалми бук, реалми бук | 0.002 | Realme Book | realme
Gateway | гейтвей, gateway laptop | 0.004 | Gateway |
Packard Bell | паккард белл, пакард белл | 0.003 | Packard Bell |
eMachines | имашинс, e machines | 0.0015 | eMachines | e machines
Medion | медион | 0.003 | Medion |
Compaq Presario | presario, компак презарио, compaq, компак | 0.008 | Compaq Presario | presario, compaq
Apple PowerBook | powerbook, пауэрбук, павербук, power book | 0.012 | Apple PowerBook | powerbook, power book
Apple iBook | ibook, айбук, i book | 0.008 | Apple iBook | ibook, i book
Toshiba Portege | portege, портеж, портеже | 0.002 | Toshiba Portege | portege
Toshiba Tecra | tecra, текра | 0.0015 | Toshiba Tecra | tecra
Osborne 1 | osborne, осборн, osborne 1 portable | 0.0012 | Osborne 1 | osborne
GRiD Compass | grid compass, грид компас, gridcase, grid | 0.0008 | GRiD Compass | grid compass, grid
Psion | псион, psion netbook | 0.0012 | Psion | psion netbook
Asus Eee PC | eee pc, eeepc, ии пс, эй пи | 0.015 | ASUS Eee PC | eee pc, eeepc
Netbook | нетбук, нетбуки | 0.006 | Netbook | netbooks
"""
ROWS6 = [
    ("iphone", "это телефон, а не ноутбук", "a phone, not a laptop"),
    ("ipad", "это планшет, а не ноутбук", "a tablet, not a laptop"),
    ("pc", "это общее слово, нужен бренд или линейка", "name a brand or a line"),
    ("ноутбук", "нужно назвать бренд или линейку", "laptop", "name a brand or a line"),
    ("компьютер", "нужно назвать бренд или линейку", "computer", "name a brand or a line"),
    ("imac", "это моноблок, а не ноутбук", "an all-in-one desktop, not a laptop"),
    ("mac mini", "это настольный компьютер, а не ноутбук", "a desktop, not a laptop"),
    ("steam deck", "это портативная консоль, а не ноутбук", "a handheld console, not a laptop"),
]

# ---------------- i22r7 lowercase i product ----------------
# Golden: en.wikipedia.org/wiki/IAPX_432 (read 2026-12-31): "It was Intel's first 32-bit processor design." "introduced
# in 1981"; "It is considered a commercial failure for Intel, and was discontinued in 1986."
GOLDEN_R7 = ("iAPX 432", "это первый 32-разрядный процессор Intel, представленный в 1981 году; он оказался коммерческим провалом, и его сняли с производства в 1986 году", "Intel's first 32-bit processor design, introduced in 1981; it was a commercial failure and was discontinued in 1986")
R7 = """
iPhone | айфон, iphone, i phone, айфоны | 0.4 | iPhone | i phone
iPad | айпад, i pad, айпэд | 0.12 | iPad | i pad
iPod | айпод, i pod | 0.1 | iPod | i pod
iMac | имак, аймак, i mac, imac apple | 0.07 | iMac | i mac
iTunes | айтюнс, итюнс, айтюнз, i tunes | 0.06 | iTunes | i tunes
iCloud | айклауд, i cloud | 0.05 | iCloud | i cloud
iOS | айос, ios, i os | 0.04 | iOS | i os
iBook | айбук, ibooks, ibook | 0.012 | iBook | ibooks
iMessage | айместдж, имесседж, i message, айсообщение | 0.025 | iMessage | i message
iWork | айворк, i work | 0.006 | iWork | i work
iLife | айлайф, i life | 0.004 | iLife | i life
iMovie | аймуви, i movie | 0.012 | iMovie | i movie
iPhoto | айфото, i photo | 0.008 | iPhoto | i photo
iTerm | айтерм, итерм, iterm2, i term | 0.008 | iTerm | iterm2
iRobot | айробот, роомба, roomba, i robot | 0.02 | iRobot | i robot, roomba
iWatch | айвотч, i watch | 0.008 | iWatch | i watch
iHerb | айхерб, i herb | 0.006 | iHerb | i herb
iFixit | айфиксит, i fixit | 0.004 | iFixit | i fixit
iHeartRadio | айхартрадио, i heart radio | 0.002 | iHeartRadio | i heart radio
iQOO | айкью, iqoo | 0.002 | iQOO |
iRiver | айривер | 0.002 | iRiver |
iPaq | айпак, ipaq | 0.003 | iPAQ | ipaq
iBuyPower | айбайпауэр | 0.0012 | iBuyPower |
iAPX 432 | iapx, iapx432, айапикс | 0.0008 | iAPX 432 | iapx
iPlayer | bbc iplayer, айплеер | 0.0015 | iPlayer | bbc iplayer
iMode | i-mode, имод, ай-мод, i mode | 0.0012 | i-mode | imode
iSight | айсайт, i sight | 0.002 | iSight | i sight
iTunes Store | itunes store, айтюнс стор | 0.006 | iTunes Store | itunes store
iAd | айэд, iad | 0.0008 | iAd |
iBeacon | айбикон, ibeacon | 0.0012 | iBeacon |
iPadOS | айпадос, ipados | 0.004 | iPadOS | ipados
iDVD | айдивиди, idvd | 0.0008 | iDVD |
iWeb | айвеб, iweb | 0.0008 | iWeb |
iChat | айчат, ichat | 0.0025 | iChat |
iSync | айсинк, isync | 0.0006 | iSync |
iCal | айкал, ical, i cal | 0.0015 | iCal |
iDisk | айдиск, idisk | 0.0008 | iDisk |
iTools | айтулс, itools | 0.0012 | iTools |
iA Writer | ia writer, ай эй райтер | 0.0006 | iA Writer | ia writer
iCarly | айкарли, icarly | 0.0015 | iCarly |
iZotope | айзотоп | 0.0006 | iZotope |
iStock | истокс, айсток, istock photo | 0.0012 | iStock | istock photo
iFunny | айфанни, ifunny | 0.0015 | iFunny |
iPay | айпэй, ipay | 0.0008 | iPay |
iFood | айфуд, ifood | 0.0006 | iFood |
iQiyi | айцыи, iqiyi | 0.0008 | iQiyi |
iFlytek | айфлайтек, iflytek | 0.0006 | iFlytek |
iDrive | айдрайв bmw, bmw idrive, idrive bmw | 0.004 | iDrive | bmw idrive
iGoogle | игугл, айгугл, i google | 0.003 | iGoogle | i google
iPlanet | айпланет, i planet | 0.0012 | iPlanet | i planet
iRacing | айрейсинг, i racing | 0.002 | iRacing | i racing
iNaturalist | айнатуралист | 0.0008 | iNaturalist |
iMesh | аймеш, i mesh | 0.0008 | iMesh | i mesh
iQOS | айкос, айкьюос | 0.0012 | IQOS | iqos
iCab | айкаб | 0.0006 | iCab |
iHome | айхоум, i home | 0.0012 | iHome | i home
iFit | айфит | 0.0006 | iFit |
iStat Menus | istat, истат, айстат | 0.0006 | iStat Menus | istat
iPage | айпейдж | 0.0006 | iPage |
iDEAL | айдил, ideal | 0.0008 | iDEAL |
iZettle | айзеттл, izettle | 0.0008 | iZettle |
iBall | айбол, i ball | 0.0006 | iBall | i ball
iPod Hi-Fi | ipod hifi, айпод хайфай | 0.0006 | iPod Hi-Fi | ipod hifi
iHealth | айхелс, ihealth | 0.0008 | iHealth |
iAnywhere | айэниуэр | 0.0006 | iAnywhere |
"""
ROWS7 = [
    ("apple", "нужно название продукта с буквой i, а не компания", "name a product that starts with i, not the company"),
    ("macbook", "название начинается не с i", "the name does not start with i"),
    ("android", "название не начинается с i", "the name does not start with i"),
    ("windows", "название не начинается с i", "the name does not start with i"),
    ("продукт", "нужно назвать конкретный продукт", "product", "name a specific product"),
]

rare = [
    P("i22r1", "Назовите облачное хранилище или файлообменник", "Как Dropbox; любой эпохи",
      "Name a cloud storage or file sharing service", "Like Dropbox; any era",
      ["сервис", "облако", "облачное хранилище", "хранилище", "файлообменник", "файлообменный сервис"], ["service", "cloud", "cloud storage", "storage", "file sharing", "file sharing service", "the", "a"], R1, ROWS1,
      "Засчитывать облачные хранилища и файлообменники любой эпохи и страны: личные (Google Drive, Dropbox, Яндекс Диск), корпоративные и объектные (Amazon S3, Azure Blob Storage), бесплатные файлообменники прошлого (RapidShare, Megaupload, Narod.ru) и закрытые сервисы. Один сервис под разными названиями (SkyDrive и OneDrive) считается одним ответом. Протоколы (FTP), мессенджеры, почта и физические носители не засчитывать.",
      "Count cloud storage and file sharing services of any era and country: personal (Google Drive, Dropbox, Yandex Disk), corporate and object storage (Amazon S3, Azure Blob Storage), free file hosts of the past (RapidShare, Megaupload, Narod.ru) and closed services. One service under several names (SkyDrive and OneDrive) is one answer. Protocols (FTP), messengers, e-mail and physical media do not count.",
      GOLDEN_R1),
    P("i22r2", "Назовите венчурный фонд или стартап-акселератор", "Как Y Combinator",
      "Name a venture capital firm or startup accelerator", "Like Y Combinator",
      ["фонд", "венчурный фонд", "акселератор", "стартап-акселератор", "венчурный", "инвестор"], ["fund", "firm", "venture capital", "venture capital firm", "accelerator", "startup accelerator", "the", "a"], R2, ROWS2,
      "Засчитывать венчурные фонды и акселераторы любой страны, нынешние и прошлые, в том числе корпоративные (SoftBank Vision Fund, Сбер, МТС) и государственные (Сколково, Фонд Бортника). Разные фонды одной управляющей компании (Sequoia Capital и Peak XV) считаются разными, если у них разные названия. Телешоу, краудфандинг, базы данных и платформы для инвесторов не засчитывать.",
      "Count venture capital firms and accelerators of any country, current and past, including corporate (SoftBank Vision Fund, Sber, MTS) and state ones (Skolkovo, Bortnik Fund). Different funds of one management firm (Sequoia Capital and Peak XV) count separately if they have different names. TV shows, crowdfunding, databases and investor platforms do not count.",
      GOLDEN_R2),
    P("i22r3", "Назовите проблему, которая бывает при обучении или использовании ML-модели", "Как переобучение",
      "Name a problem that can go wrong when training or using an ML model", "Like overfitting",
      ["проблема", "проблема модели", "проблема ml", "проблема обучения"], ["problem", "issue", "ml problem", "the", "a"], R3, ROWS3,
      "Засчитывать проблемы, которые возникают при обучении, оценке и применении ML-моделей: переобучение и недообучение, проблемы градиентов, утечки и смещения данных, дрейф, атаки на модели, проблемы больших языковых моделей (галлюцинации), нехватку ресурсов. Названия способов лечения (dropout, регуляризация), метрик (accuracy) и методов (backpropagation) не засчитывать. Одна проблема под разными названиями (data leak и утечка данных) считается одним ответом.",
      "Count problems that arise when training, evaluating and using ML models: overfitting and underfitting, gradient problems, data leaks and biases, drift, attacks on models, problems of large language models (hallucination), lack of resources. Names of remedies (dropout, regularisation), metrics (accuracy) and methods (backpropagation) do not count. One problem under several names (data leak and leakage) is one answer.",
      GOLDEN_R3),
    P("i22r4", "Назовите приём конструирования признаков (feature engineering)", "Как one-hot encoding",
      "Name a feature engineering technique", "Like one-hot encoding",
      ["приём", "прием", "метод", "техника", "кодирование признаков", "конструирование признаков", "feature engineering"], ["technique", "method", "feature engineering", "feature", "features", "the", "a"], R4, ROWS4,
      "Засчитывать приёмы подготовки и создания признаков для моделей: кодирование категорий, масштабирование, преобразования (логарифм, Box-Cox), агрегации, лаговые и оконные признаки, снижение размерности, приёмы для текста, изображений и звука. Метод считается тем же, если отличается только название (one-hot и дамми-переменные). Названия моделей, функций активации, проблем и общие слова не засчитывать.",
      "Count techniques of preparing and creating features for models: category encoding, scaling, transformations (log, Box-Cox), aggregations, lag and window features, dimensionality reduction, techniques for text, images and audio. The same method under a different name (one-hot and dummy variables) is one answer. Names of models, activation functions, problems and general words do not count.",
      GOLDEN_R4),
    P("i22r5", "Назовите книгу о программировании, информатике или анализе данных", "Название или привычное прозвище, как «Чистый код»",
      "Name a book about programming, computer science or data science", "Title or common nickname, like Clean Code",
      ["книга", "книга о программировании", "учебник", "книга по программированию"], ["book", "textbook", "book about programming", "the", "a"], R5, ROWS5,
      "Засчитывать книги о программировании, информатике, инженерии ПО, базах данных, машинном обучении и анализе данных, по названию или по общепринятому прозвищу (Книга дракона, K&R, SICP, Банда четырёх). Русское и оригинальное название одной книги считаются одним ответом. Книги других тем (бизнес, история, фантастика) и общие слова не засчитывать. Книги разных авторов с одинаковым названием не различаются.",
      "Count books about programming, computer science, software engineering, databases, machine learning and data analysis, by title or by common nickname (Dragon Book, K&R, SICP, Gang of Four). The Russian and the original title of one book are one answer. Books on other topics (business, history, fiction) and general words do not count. Books by different authors with the same title are not told apart.",
      GOLDEN_R5),
    P("i22r6", "Назовите бренд или линейку ноутбуков", "Как ThinkPad",
      "Name a laptop brand or model line", "Like ThinkPad",
      ["ноутбук", "бренд", "линейка", "линейка ноутбуков", "серия"], ["laptop", "brand", "line", "model line", "series", "the", "a"], R6, ROWS6,
      "Засчитывать бренды и линейки ноутбуков любой эпохи (MacBook, ThinkPad, Toshiba Satellite, GRiD Compass), в том числе игровые, школьные и нетбуки. Бренд производителя (MSI, Toshiba, Razer) засчитывается, если компания известна ноутбуками. Конкретные варианты линейки (MacBook Air и MacBook Pro) засчитываются как MacBook. Телефоны, планшеты, моноблоки и настольные компьютеры не засчитывать.",
      "Count laptop brands and model lines of any era (MacBook, ThinkPad, Toshiba Satellite, GRiD Compass), including gaming, school and netbooks. A manufacturer brand (MSI, Toshiba, Razer) counts if the company is known for laptops. Specific variants of a line (MacBook Air and MacBook Pro) count as MacBook. Phones, tablets, all-in-one and desktop computers do not count.",
      GOLDEN_R6),
    P("i22r7", "Назовите продукт или бренд, название которого начинается со строчной i", "Как iPhone",
      "Name a product or brand whose name starts with a lowercase i", "Like iPhone",
      ["продукт", "бренд", "название", "продукт apple", "от apple"], ["product", "brand", "name", "apple product", "the", "a"], R7, ROWS7,
      "Засчитывать продукты, сервисы и бренды, официальное название которых пишется со строчной i в начале (iPhone, iRobot, iTunes, iFixit), в том числе не от Apple и закрытые. Разные модели одной линейки (iPhone 4, iPhone X, iPad Mini) засчитываются как основной продукт линейки (iPhone, iPad), а iPhone, iPad и iPod считаются разными ответами. Названия без строчной i (Instagram, IBM, IKEA) и общие слова не засчитывать.",
      "Count products, services and brands whose official name is written with a lowercase i at the start (iPhone, iRobot, iTunes, iFixit), including non-Apple and discontinued ones. Different models of one line (iPhone 4, iPhone X, iPad Mini) count as the main product of the line (iPhone, iPad), while iPhone, iPad and iPod are different answers. Names without a lowercase i (Instagram, IBM, IKEA) and general words do not count.",
      GOLDEN_R7),
]

write_day(22, rare, OUT, EN_OUT, "gen_it_day22.py")
