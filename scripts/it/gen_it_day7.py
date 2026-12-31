"""Generate content/it/days/day7.json and content/it/en/day7_en.txt (IT Edition day 7 = 2027-01-07).

Usage (from the project folder):
    python scripts/it/gen_it_day7.py content/it/days/day7.json content/it/en/day7_en.txt
    python scripts/add_en.py content/it/days/day7.json content/it/en/day7_en.txt
    python scripts/it/verify_it_day.py content/it/days/day7.json

Prompts: content/it/candidates_days7-30.json, ids i7r1..i7r7. Spec: docs/IT_EDITION_ANSWERS_SPEC.md.
Answer line: Ru | ru aliases | share | En | en aliases. Shares are eyeball estimates (unverified).
Golden facts were checked on Wikipedia on 2026-12-31 (quotes in the comment above each block).
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]


def RJ(keys, ru, en):
    return [(k, ru, en) for k in keys]


# ---------------- i7r1 real robot ----------------
# Golden: en.wikipedia.org/wiki/Shakey_the_robot (read 2026-12-31): Charles Rosen recalled: "Hey, it shakes like hell
# and moves around, let's just call it Shakey."; the project produced the A* search algorithm, "widely used in
# pathfinding and graph traversal".
R1 = """
Roomba | румба, ирообот румба, irobot roomba, робот-пылесос roomba | 0.22 | Roomba | irobot roomba
Spot | спот, boston dynamics spot, робопёс boston dynamics, робот-собака boston dynamics, робот собака | 0.12 | Spot | boston dynamics spot, robot dog
Atlas | атлас, boston dynamics atlas, atlas boston dynamics, робот atlas | 0.1 | Atlas | boston dynamics atlas
ASIMO | асимо, honda asimo, хонда асимо | 0.08 | ASIMO | honda asimo
Sophia | софия, sophia robot, робот софия, hanson robotics sophia | 0.05 | Sophia | sophia robot, hanson robotics sophia
Optimus | tesla optimus, оптимус, tesla bot, тесла бот, оптимус тесла | 0.05 | Optimus | tesla optimus, tesla bot
AIBO | айбо, sony aibo, робособака sony, сони айбо | 0.035 | AIBO | sony aibo
Curiosity | кьюриосити, марсоход curiosity, любопытство | 0.03 | Curiosity | curiosity rover, mars curiosity
Pepper | пеппер, softbank pepper, робот pepper | 0.02 | Pepper | softbank pepper
Perseverance | персеверанс, марсоход perseverance | 0.015 | Perseverance | perseverance rover
Unimate | юнимейт, юниметт | 0.012 | Unimate |
NAO | нао, робот nao, softbank nao | 0.012 | NAO | nao robot, softbank nao
Луноход | lunokhod, лунаход, луноход 1, луноход-1 | 0.01 | Lunokhod | lunokhod 1
Opportunity | оппортьюнити, оппортьюнити марсоход, oppy | 0.008 | Opportunity | opportunity rover, oppy
Spirit | спирит, марсоход spirit | 0.006 | Spirit | spirit rover
Sojourner | соджорнер, соджорнер марсоход | 0.006 | Sojourner | sojourner rover
Ingenuity | индженьюити, инджунити, марсианский вертолёт | 0.006 | Ingenuity | mars helicopter
Da Vinci | да винчи, da vinci surgical system, хирургический робот да винчи, davinci | 0.006 | Da Vinci | da vinci surgical system, davinci
Figure 01 | figure, фигур, figure ai, figure 02 | 0.005 | Figure 01 | figure, figure ai, figure 02
Cozmo | козмо, anki cozmo | 0.004 | Cozmo | anki cozmo
Unitree | юнитри, unitree go1, unitree go2, unitree h1, unitree g1, юнитри го | 0.004 | Unitree | unitree go1, unitree go2, unitree h1, unitree g1
FEDOR | федор, фёдор, skybot f-850, skybot f850, робот фёдор, федор робот | 0.004 | FEDOR | skybot f-850, skybot f850
Digit | дигит, agility robotics digit, digit agility | 0.003 | Digit | agility robotics digit
BigDog | бигдог, биг дог, big dog | 0.003 | BigDog | big dog
Kismet | кисмет | 0.003 | Kismet |
Robonaut | робонавт, робонавт 2, robonaut 2, r2 nasa | 0.003 | Robonaut | robonaut 2, r2 nasa
QRIO | кью рио, кюрио, sony qrio | 0.003 | QRIO | sony qrio
Vector | вектор, anki vector, робот vector | 0.003 | Vector | anki vector
Jibo | джибо | 0.002 | Jibo |
Ameca | амека, engineered arts ameca | 0.002 | Ameca | engineered arts ameca
Paro | паро, робот-тюлень, тюлень паро | 0.002 | Paro | paro seal, therapeutic robot seal
Валькирия | valkyrie, nasa valkyrie, r5, валькирия nasa, робот валькирия | 0.002 | Valkyrie | nasa valkyrie, r5
Stretch | boston dynamics stretch, стретч | 0.002 | Stretch | boston dynamics stretch
Handle | boston dynamics handle, хэндл | 0.002 | Handle | boston dynamics handle
Cheetah | mit cheetah, читах, чита | 0.002 | Cheetah | mit cheetah
Moxie | мокси, embodied moxie | 0.002 | Moxie | embodied moxie
Kuri | кури | 0.0015 | Kuri |
Elektro | электро, westinghouse elektro, электро westinghouse | 0.0015 | Elektro | westinghouse elektro
Zhurong | чжужун, чжуронг, чжужун марсоход | 0.0015 | Zhurong | zhurong rover
Yutu | юйту, нефритовый заяц, yutu 2, юйту-2 | 0.0015 | Yutu | yutu 2, jade rabbit
Cog | cog mit, ког | 0.0015 | Cog | cog mit
Cassie | кэсси, кассе, cassie agility | 0.0015 | Cassie | cassie agility
Vision 60 | вижн 60, ghost robotics vision 60, ghost vision 60, ghost robotics, гост роботикс | 0.001 | Vision 60 | ghost robotics, ghost robotics vision 60
Promobot | промобот | 0.0015 | Promobot |
Braava | брава, irobot braava | 0.0015 | Braava | irobot braava
Scooba | скуба, irobot scooba | 0.001 | Scooba | irobot scooba
Pleo | плео | 0.001 | Pleo |
Husqvarna Automower | automower, газонокосилка husqvarna, робот-газонокосилка husqvarna, хускварна automower | 0.001 | Husqvarna Automower | automower
hitchBOT | хитчбот, hitchbot, hitch bot | 0.001 | hitchBOT | hitchbot, hitch bot
Aeolus | эолус, aeolus robotics | 0.0008 | Aeolus | aeolus robotics
Pioneer | пионер, pioneer 3-dx, pioneer 3dx, mobilerobots pioneer | 0.0008 | Pioneer | pioneer 3-dx, pioneer 3dx
Элмер и Элси | elmer and elsie, элмер, элси, черепахи грея уолтера, tortoise grey walter, grey walter tortoise | 0.0008 | Elmer and Elsie | grey walter tortoise, tortoise grey walter
Eric | эрик, eric robot, робот эрик | 0.0006 | Eric | eric robot
NEO | 1x neo, нео 1x, neo gamma, 1x technologies neo | 0.0006 | 1X NEO | neo, neo gamma, 1x technologies neo
Apollo | аполло, apptronik apollo | 0.0006 | Apollo | apptronik apollo
Phoenix | феникс, sanctuary phoenix, phoenix sanctuary | 0.0006 | Phoenix | sanctuary phoenix
Shakey | шейки, шэйки, шейки робот | 0.001 | Shakey | shakey the robot
TurtleBot | туртлбот, тертлбот, turtle bot | 0.003 | TurtleBot | turtle bot
Baxter | бакстер, rethink baxter, baxter rethink robotics | 0.002 | Baxter | rethink baxter
Sawyer | сойер, rethink sawyer | 0.0012 | Sawyer | rethink sawyer
PR2 | пр2, willow garage pr2, pr 2 | 0.0012 | PR2 | willow garage pr2
iCub | айкаб, ай каб | 0.0015 | iCub |
Sphero | сферо, sphero bolt | 0.002 | Sphero | sphero bolt
UR5 | ur10, ur3, universal robots ur5, ur5e, universal robots | 0.002 | UR5 | ur10, ur3, universal robots ur5, ur5e
Kiva | кива, amazon kiva, kiva systems | 0.0015 | Kiva | amazon kiva, kiva systems
Astro | астро amazon, amazon astro, астро, робот astro | 0.002 | Astro | amazon astro
Starship | старшип, starship technologies, робот-курьер starship, starship delivery robot | 0.002 | Starship | starship technologies, starship delivery robot
Ozobot | озобот | 0.001 | Ozobot |
Walker | walker ubtech, ubtech walker, уокер | 0.001 | Walker | ubtech walker
Roboy | робой | 0.0005 | Roboy |
Mindstorms | lego mindstorms, майндстормс, лего майндстормс, lego nxt, nxt | 0.004 | Mindstorms | lego mindstorms, lego nxt
Dyson 360 Eye | dyson 360, дайсон 360, дайсон робот-пылесос | 0.0008 | Dyson 360 Eye | dyson 360
"""
ROWS1 = (
    RJ(["r2d2", "c3po", "wall e", "terminator", "bender", "robocop", "t 800", "hal 9000", "johnny 5", "baymax", "tars", "marvin", "optimus prime"],
       "это вымышленный робот, а не настоящий", "a fictional robot, not a real one")
    + [("тесла", "это компания, а не робот", "tesla", "a company, not a robot"),
       ("boston dynamics", "это компания, а не робот", "a company, not a robot"),
       ("honda", "это компания, а не робот", "a company, not a robot"),
       ("робот", "нужно назвать конкретного робота", "robot", "name a specific robot"),
       ("робот пылесос", "нужно назвать конкретную модель", "robot vacuum", "name a specific model"),
       ("kuka", "это компания, а не конкретный робот", "a company, not a specific robot"),
       ("chatgpt", "это не робот", "not a robot"),
       ("алиса", "это голосовой помощник, а не робот", "alice", "a voice assistant, not a robot"),
       ("siri", "это голосовой помощник, а не робот", "a voice assistant, not a robot")]
)

# ---------------- i7r2 loss function ----------------
# Golden: en.wikipedia.org/wiki/Huber_loss (read 2026-12-31): "Huber (1964) defines the loss function piecewise by";
# "This function is quadratic for small values of a, and linear for large values".
R2 = """
Cross-entropy | кросс-энтропия, кросс энтропия, перекрёстная энтропия, кроссэнтропия, cross entropy, log loss, логлосс, logloss, ce, bce, binary cross entropy, бинарная кросс-энтропия, categorical cross entropy, категориальная кросс-энтропия, sigmoid cross entropy, softmax cross entropy, логистическая потеря, logistic loss | 0.3 | Cross-entropy | cross entropy, log loss, logloss, ce, bce, binary cross entropy, categorical cross entropy, logistic loss
MSE | среднеквадратичная ошибка, среднеквадратическая ошибка, mean squared error, mean square error, l2 loss, l2, квадратичная потеря, квадратичная функция потерь, квадратичная ошибка, мсэ | 0.25 | MSE | mean squared error, mean square error, l2 loss, squared error, quadratic loss
MAE | средняя абсолютная ошибка, mean absolute error, l1 loss, l1, абсолютная ошибка, мае | 0.07 | MAE | mean absolute error, l1 loss, absolute error
Hinge loss | hinge, шарнирная потеря, функция потерь hinge, хинж лосс, шарнирная функция потерь, svm loss | 0.04 | Hinge loss | hinge, svm loss
Huber loss | huber, хьюбер, функция потерь хубера, потеря хубера, smooth l1, smooth l1 loss, функция хубера, huber loss function | 0.002 | Huber loss | huber, smooth l1, smooth l1 loss, pseudo huber
KL-дивергенция | kl divergence, kl, дивергенция кульбака лейблера, дивергенция кульбака-лейблера, kullback leibler, расстояние кульбака лейблера, относительная энтропия, kl-divergence, кл дивергенция, relative entropy | 0.03 | KL divergence | kl, kullback leibler, relative entropy, kl-divergence
Focal loss | фокальная потеря, фокал лосс, фокальная функция потерь | 0.012 | Focal loss | focal
Triplet loss | триплетная потеря, триплет лосс, триплетная функция потерь, triplet | 0.012 | Triplet loss | triplet
RMSE | среднеквадратичное отклонение ошибки, root mean squared error, root mean square error, корень из mse, корень из среднеквадратичной ошибки | 0.012 | RMSE | root mean squared error, root mean square error
Dice loss | дайс лосс, потеря dice, коэффициент дайса, dice | 0.01 | Dice loss | dice, dice coefficient loss
Contrastive loss | контрастивная потеря, контрастная потеря, контрастивный лосс, contrastive | 0.01 | Contrastive loss | contrastive
Negative log-likelihood | nll, отрицательное логарифмическое правдоподобие, nll loss, отрицательный логарифм правдоподобия, negative log likelihood, лог правдоподобие, log likelihood | 0.01 | Negative log-likelihood | nll, nll loss, negative log likelihood, log likelihood
Log-cosh | logcosh, log cosh, лог-косинус гиперболический, log cosh loss | 0.004 | Log-cosh | logcosh, log cosh, log cosh loss
InfoNCE | инфонс, info nce, nt xent, nt-xent, ntxent, simclr loss | 0.005 | InfoNCE | info nce, nt xent, nt-xent, simclr loss
Quantile loss | квантильная потеря, pinball loss, пинбол лосс, квантильная функция потерь, quantile | 0.004 | Quantile loss | pinball loss, quantile
Wasserstein loss | потеря васерстейна, wgan loss, earth mover's distance, earth mover loss, расстояние васерштейна, wasserstein | 0.004 | Wasserstein loss | wgan loss, earth mover's distance, wasserstein
IoU loss | jaccard loss, потеря жаккара, iou, jaccard, потеря iou | 0.004 | IoU loss | jaccard loss, iou, jaccard
CTC loss | ctc, ctc лосс, connectionist temporal classification | 0.004 | CTC loss | ctc, connectionist temporal classification
MAPE | средняя абсолютная процентная ошибка, mean absolute percentage error | 0.004 | MAPE | mean absolute percentage error
Exponential loss | экспоненциальная потеря, экспоненциальная функция потерь, adaboost loss | 0.003 | Exponential loss | adaboost loss
Squared hinge loss | squared hinge, квадратичная шарнирная потеря | 0.002 | Squared hinge loss | squared hinge
Poisson loss | пуассоновская потеря, poisson nll, poisson nll loss, потеря пуассона | 0.003 | Poisson loss | poisson nll, poisson nll loss
MSLE | mean squared logarithmic error, mean squared log error, среднеквадратичная логарифмическая ошибка | 0.003 | MSLE | mean squared logarithmic error, mean squared log error
Adversarial loss | gan loss, состязательная потеря, потеря генератора и дискриминатора, minimax loss, gan | 0.003 | Adversarial loss | gan loss, minimax loss
Perceptual loss | перцептивная потеря, перцептивный лосс, perceptual | 0.003 | Perceptual loss | perceptual
Cosine embedding loss | cosine similarity loss, косинусная потеря, косинусная близость как потеря, cosine proximity, cosine loss | 0.003 | Cosine embedding loss | cosine similarity loss, cosine proximity, cosine loss
ELBO | evidence lower bound, нижняя граница правдоподобия, vae loss, elbo loss, вариационная нижняя оценка | 0.0025 | ELBO | evidence lower bound, vae loss, elbo loss
Margin ranking loss | ranking loss, потеря ранжирования, pairwise ranking loss, ranknet loss | 0.002 | Margin ranking loss | ranking loss, pairwise ranking loss, ranknet loss
Tversky loss | потеря тверски, tversky | 0.0015 | Tversky loss | tversky
Lovász loss | lovasz loss, lovasz softmax, lovász-softmax, ловас лосс | 0.0012 | Lovász loss | lovasz loss, lovasz softmax, lovász-softmax
GIoU loss | giou, generalized iou, ciou, diou, ciou loss, diou loss | 0.0015 | GIoU loss | giou, generalized iou, ciou, diou
Zero-one loss | 0-1 loss, 0 1 loss, 0-1 потеря, ноль-один потеря, нулевая-единичная потеря, ноль один | 0.002 | Zero-one loss | 0-1 loss, 0 1 loss
Center loss | центр лосс, потеря центра | 0.001 | Center loss |
ArcFace loss | arcface, аркфейс, additive angular margin loss, aam softmax | 0.0012 | ArcFace loss | arcface, additive angular margin loss, aam softmax
CosFace loss | cosface, косфейс, large margin cosine loss | 0.0008 | CosFace loss | cosface, large margin cosine loss
SphereFace loss | sphereface, сферфейс | 0.0005 | SphereFace loss | sphereface
Chamfer distance | chamfer loss, расстояние шамфера, chamfer | 0.0008 | Chamfer distance | chamfer loss, chamfer
Total variation loss | tv loss, потеря полной вариации, total variation | 0.001 | Total variation loss | tv loss, total variation
SSIM loss | ssim, потеря ssim, structural similarity loss | 0.001 | SSIM loss | ssim, structural similarity loss
Barlow Twins loss | barlow twins, барлоу твинс | 0.0005 | Barlow Twins loss | barlow twins
VICReg loss | vicreg, vic reg | 0.0004 | VICReg loss | vicreg
BPR loss | bpr, bayesian personalized ranking, байесовское персонализированное ранжирование | 0.0008 | BPR loss | bpr, bayesian personalized ranking
ListNet loss | listnet, list net | 0.0004 | ListNet loss | listnet
Itakura-Saito divergence | itakura saito, дивергенция итакуры сайто, расстояние итакуры сайто | 0.0003 | Itakura-Saito divergence | itakura saito
Tweedie loss | tweedie, твиди, tweedie deviance | 0.0006 | Tweedie loss | tweedie, tweedie deviance
Gamma deviance | gamma loss, gamma регрессия потеря, gamma | 0.0004 | Gamma deviance | gamma loss
Mean bias error | mbe, средняя смещённая ошибка, mean bias deviation | 0.0005 | Mean bias error | mbe
Content loss | style loss, потеря стиля, потеря содержания, content style loss, gram matrix loss | 0.0008 | Content loss | style loss, gram matrix loss
Noise-contrastive estimation | nce, nce loss, оценка шумоконтрастная, noise contrastive estimation | 0.0006 | Noise-contrastive estimation | nce, nce loss, noise contrastive estimation
Reconstruction loss | потеря реконструкции, ошибка реконструкции, reconstruction error, autoencoder loss | 0.002 | Reconstruction loss | reconstruction error, autoencoder loss
Binary focal loss | bfl, бинарная фокальная потеря | 0.0004 | Binary focal loss | bfl
DiceBCE loss | dice bce, dice bce loss, дайс бце | 0.0003 | DiceBCE loss | dice bce, dice bce loss
Smoothed hinge loss | smooth hinge, гладкая шарнирная потеря | 0.0003 | Smoothed hinge loss | smooth hinge
SMAPE | symmetric mean absolute percentage error, симметричная средняя абсолютная процентная ошибка | 0.0006 | SMAPE | symmetric mean absolute percentage error
Cross-entropy with label smoothing | label smoothing loss, сглаживание меток потеря | 0.0003 | Label smoothing loss | label smoothing cross entropy
Epsilon-insensitive loss | epsilon insensitive loss, эпсилон-нечувствительная потеря, потеря svr, svr loss, ε-insensitive loss | 0.0008 | Epsilon-insensitive loss | svr loss, ε-insensitive loss
Multi-margin loss | multi margin loss, multimargin loss, мультимаржин лосс | 0.0004 | Multi-margin loss | multi margin loss, multimargin loss
Soft margin loss | softmargin loss, soft margin, мягкая маржинальная потеря | 0.0004 | Soft margin loss | softmargin loss
Hinge embedding loss | hinge embedding, hingeembeddingloss | 0.0003 | Hinge embedding loss | hinge embedding
Gaussian NLL loss | gaussian nll, gaussiannllloss, гауссовская nll, гауссово правдоподобие потеря | 0.0006 | Gaussian NLL loss | gaussian nll, gaussiannllloss
Sigmoid loss for language image pre-training | siglip loss, siglip, сигмоидная потеря siglip, sigmoid loss | 0.0003 | SigLIP loss | siglip, sigmoid loss
Wing loss | винг лосс, wing loss landmarks | 0.0003 | Wing loss | wing
MMD loss | maximum mean discrepancy, mmd, максимальное среднее расхождение | 0.0006 | MMD loss | maximum mean discrepancy, mmd
Jensen-Shannon divergence | js divergence, js дивергенция, дивергенция йенсена шеннона, дивергенция дженсена шеннона, jsd, jensen shannon | 0.002 | Jensen-Shannon divergence | js divergence, jsd, jensen shannon
CRPS | continuous ranked probability score, crps loss | 0.0004 | CRPS | continuous ranked probability score
Brier score | бриер, оценка брайера, brier loss, brier, шкала брайера | 0.0015 | Brier score | brier loss, brier
Cycle-consistency loss | cycle consistency loss, cycle loss, циклическая согласованность, cyclegan loss, cycle gan loss | 0.0008 | Cycle-consistency loss | cycle consistency loss, cyclegan loss
Distillation loss | knowledge distillation loss, дистилляционная потеря, потеря дистилляции, distillation, дистилляция знаний | 0.002 | Distillation loss | knowledge distillation loss, distillation
Generalized Dice loss | generalised dice loss, обобщённая dice, generalized dice | 0.0005 | Generalized Dice loss | generalised dice loss, generalized dice
Focal Tversky loss | focal tversky, фокальная потеря тверски | 0.0004 | Focal Tversky loss | focal tversky
Boundary loss | граничная потеря, boundary loss segmentation | 0.0005 | Boundary loss | boundary loss segmentation
MASE | mean absolute scaled error, средняя абсолютная масштабированная ошибка | 0.0006 | MASE | mean absolute scaled error
"""
ROWS2 = (
    RJ(["adam", "sgd", "rmsprop", "adagrad", "momentum"], "это оптимизатор, а не функция потерь", "an optimizer, not a loss function")
    + RJ(["relu", "sigmoid", "softmax", "tanh", "gelu"], "это функция активации, а не функция потерь", "an activation function, not a loss function")
    + [("accuracy", "это метрика качества, а не функция потерь", "a metric, not a loss function"),
       ("f1", "это метрика качества, а не функция потерь", "a metric, not a loss function"),
       ("auc", "это метрика качества, а не функция потерь", "a metric, not a loss function"),
       ("градиентный спуск", "это метод обучения, а не функция потерь", "gradient descent", "a training method, not a loss function"),
       ("l1 регуляризация", "это регуляризация, а не функция потерь", "l1 regularization", "a regulariser, not a loss function"),
       ("dropout", "это приём регуляризации, а не функция потерь", "a regularisation technique, not a loss function"),
       ("функция потерь", "нужно назвать конкретную функцию", "loss function", "name a specific function")]
)

# ---------------- i7r3 statistical bias, paradox or fallacy ----------------
# Golden: en.wikipedia.org/wiki/Will_Rogers_phenomenon (read 2026-12-31): "is when moving an observation from one group
# to another increases the average of both groups."; the joke: "When the Okies left Oklahoma and moved to California,
# they raised the average intelligence level in both states."
R3 = """
Ошибка выжившего | survivorship bias, смещение выживших, survivor bias, ошибка выживания, самолёты вальда, смещение выживания, ошибка выжившего вальд | 0.2 | Survivorship bias | survivor bias, survivorship fallacy
Парадокс Симпсона | simpson's paradox, simpsons paradox, симпсон, эффект симпсона, simpson paradox | 0.15 | Simpson's paradox | simpsons paradox, simpson paradox, yule simpson effect
Корреляция не означает причинность | correlation is not causation, correlation vs causation, корреляция не причинность, корреляция и причинность, ложная корреляция, spurious correlation, ложная связь | 0.08 | Correlation does not imply causation | correlation is not causation, spurious correlation, cum hoc ergo propter hoc
Систематическая ошибка отбора | selection bias, смещение отбора, ошибка отбора, смещение выборки, sampling bias, ошибка выборки, смещённая выборка | 0.07 | Selection bias | sampling bias
Подтверждающее смещение | confirmation bias, склонность к подтверждению, предвзятость подтверждения, когнитивное искажение подтверждения, ошибка подтверждения | 0.06 | Confirmation bias | confirmation fallacy
Ошибка игрока | gambler's fallacy, gamblers fallacy, ошибка азартного игрока, ошибка монте-карло, monte carlo fallacy, ошибка игрока в рулетку | 0.04 | Gambler's fallacy | gamblers fallacy, monte carlo fallacy
Парадокс Монти Холла | monty hall, монти холл, задача монти холла, monty hall problem, парадокс монти-холла, три двери | 0.04 | Monty Hall problem | monty hall, monty hall paradox
Ошибка базовой частоты | base rate fallacy, base rate neglect, пренебрежение базовой частотой, ошибка базовой вероятности, base rate | 0.02 | Base rate fallacy | base rate neglect
Регрессия к среднему | regression to the mean, regression toward the mean, возврат к среднему | 0.02 | Regression to the mean | regression toward the mean
Ошибка прокурора | prosecutor's fallacy, prosecutors fallacy, ошибка обвинителя | 0.015 | Prosecutor's fallacy | prosecutors fallacy
P-hacking | p hacking, п-хакинг, p-хакинг, подгонка p-значений, data dredging, data snooping, data fishing, p хакинг | 0.02 | P-hacking | p hacking, data dredging, data snooping
Ошибка техасского стрелка | texas sharpshooter fallacy, техасский стрелок, ошибка техасского снайпера, texas sharpshooter | 0.015 | Texas sharpshooter fallacy | texas sharpshooter
Парадокс Берксона | berkson's paradox, berksons paradox, берксон, ошибка берксона | 0.01 | Berkson's paradox | berksons paradox, berkson bias
Эффект Даннинга-Крюгера | dunning kruger, dunning kruger effect, эффект данинга крюгера, данинг крюгер, даннинг крюгер | 0.01 | Dunning-Kruger effect | dunning kruger, dunning kruger effect
Смещение публикаций | publication bias, ошибка публикации, file drawer problem, проблема ящика стола, file drawer effect | 0.01 | Publication bias | file drawer problem, file drawer effect
Ошибка экологического вывода | ecological fallacy, экологическая ошибка, экологическая ошибка вывода | 0.008 | Ecological fallacy | ecological inference fallacy
Закон Гудхарта | goodhart's law, goodharts law, гудхарт, закон гудхарда | 0.01 | Goodhart's law | goodharts law, goodhart
Ошибка якорения | anchoring, anchoring bias, эффект якоря, якорение, эффект привязки | 0.008 | Anchoring bias | anchoring, anchoring effect
Эффект Хоторна | hawthorne effect, хоторнский эффект, эффект хоторна наблюдателя | 0.006 | Hawthorne effect | observer effect hawthorne
Парадокс дня рождения | birthday paradox, birthday problem, задача о днях рождения, парадокс дней рождения | 0.008 | Birthday paradox | birthday problem
Ошибка смешения | confounding, confounding variable, скрытая переменная, конфаундер, смешивающая переменная, confounder, смещение из-за смешения, omitted variable bias, пропущенная переменная | 0.01 | Confounding | confounder, confounding variable, omitted variable bias
Ошибка первого рода | type i error, type 1 error, ложное срабатывание, ложноположительный результат, false positive, ошибка 1 рода, ошибка i рода | 0.008 | Type I error | type 1 error, false positive
Ошибка второго рода | type ii error, type 2 error, ложноотрицательный результат, false negative, пропуск цели, ошибка 2 рода, ошибка ii рода | 0.008 | Type II error | type 2 error, false negative
Смещение наблюдателя | observer bias, observer-expectancy effect, experimenter bias, эффект экспериментатора, ошибка наблюдателя | 0.004 | Observer bias | observer expectancy effect, experimenter bias
Смещение добровольцев | volunteer bias, self-selection bias, самоотбор, смещение самоотбора, ошибка самоотбора, response bias | 0.006 | Self-selection bias | volunteer bias
Парадокс Лорда | lord's paradox, lords paradox | 0.001 | Lord's paradox | lords paradox
Эффект Уилла Роджерса | will rogers phenomenon, феномен уилла роджерса, эффект роджерса, миграция стадий, stage migration | 0.001 | Will Rogers phenomenon | stage migration, will rogers effect
Смещение времени опережения | lead time bias, lead-time bias, смещение упреждения, ошибка упреждения | 0.002 | Lead time bias | lead-time bias
Смещение длительности | length time bias, length-time bias, length bias | 0.001 | Length-time bias | length bias
Смещение наблюдения вперёд | look-ahead bias, lookahead bias, заглядывание в будущее, подглядывание в будущее | 0.003 | Look-ahead bias | lookahead bias
Утечка данных | data leakage, target leakage, leakage, утечка целевой переменной, утечка признаков | 0.01 | Data leakage | target leakage, leakage
Парадокс Линдли | lindley's paradox, lindleys paradox, парадокс линдли, парадокс линдли джеффриса, jeffreys lindley paradox | 0.0015 | Lindley's paradox | lindleys paradox, jeffreys-lindley paradox
Парадокс Штейна | stein's paradox, steins paradox, парадокс стейна, james stein, james-stein estimator | 0.0008 | Stein's paradox | steins paradox, james stein estimator
Парадокс Бертрана | bertrand's paradox, bertrands paradox, парадокс бертрана вероятность | 0.001 | Bertrand's paradox | bertrands paradox
Парадокс двух конвертов | two envelopes problem, two envelope paradox, задача о двух конвертах, парадокс конвертов | 0.002 | Two envelopes problem | two envelope paradox
Парадокс спящей красавицы | sleeping beauty problem, sleeping beauty paradox, задача спящей красавицы | 0.0015 | Sleeping Beauty problem | sleeping beauty paradox
Парадокс Санкт-Петербурга | st petersburg paradox, petersburg paradox, петербургский парадокс, санкт петербургский парадокс, парадокс петербурга | 0.003 | St. Petersburg paradox | petersburg paradox, saint petersburg paradox
Парадокс Эллсберга | ellsberg paradox, эллсберг | 0.0012 | Ellsberg paradox | ellsberg
Парадокс Аллэ | allais paradox, парадокс алле, allais | 0.0012 | Allais paradox | allais
Закон малых чисел | law of small numbers, ошибка малых выборок, small sample fallacy, ошибка малой выборки, hasty generalization, поспешное обобщение | 0.004 | Law of small numbers | small sample fallacy, hasty generalization
Эффект ореола | halo effect, гало эффект, эффект гало | 0.004 | Halo effect | halo bias
Ошибка планирования | planning fallacy, ошибка прогнозирования времени | 0.003 | Planning fallacy |
Ошибка невозвратных затрат | sunk cost fallacy, sunk cost, ловушка невозвратных затрат, ошибка невозвратных издержек, эффект невозвратных затрат | 0.015 | Sunk cost fallacy | sunk cost, sunk cost effect
Ошибка доступности | availability heuristic, availability bias, эвристика доступности | 0.005 | Availability heuristic | availability bias
Ошибка ретроспективы | hindsight bias, ретроспективное искажение, ошибка постфактум, эффект знания задним числом, я так и знал | 0.005 | Hindsight bias | hindsight fallacy
Смещение недооценки риска | optimism bias, оптимистичное смещение, ошибка оптимизма, излишний оптимизм | 0.002 | Optimism bias |
Ошибка условной вероятности | conditional probability fallacy, ошибка транспонирования условия, inverse fallacy, ошибка обратной вероятности, transposed conditional | 0.002 | Conditional probability fallacy | inverse fallacy, transposed conditional
Ошибка конъюнкции | conjunction fallacy, линда задача, linda problem, проблема линды, задача про линду | 0.004 | Conjunction fallacy | linda problem
Ошибка рамки | framing effect, эффект фрейминга, фрейминг | 0.003 | Framing effect | framing bias
Эффект Лейк-Вобегон | lake wobegon effect, лейк вобегон, эффект озера вобегон, illusory superiority, иллюзорное превосходство | 0.003 | Lake Wobegon effect | illusory superiority
Парадокс воронов | raven paradox, парадокс гемпеля, hempel's paradox, hempels paradox, парадокс чёрных воронов | 0.0015 | Raven paradox | hempel's paradox, hempels paradox
Парадокс точности | accuracy paradox, парадокс accuracy | 0.002 | Accuracy paradox |
Парадокс дружбы | friendship paradox, парадокс друзей | 0.0015 | Friendship paradox |
Парадокс инспекции | inspection paradox, парадокс осмотра, парадокс ожидания автобуса, waiting time paradox, парадокс времени ожидания | 0.001 | Inspection paradox | waiting time paradox
Смещение отсутствия ответов | non-response bias, nonresponse bias, смещение неответов, ошибка неответов, смещение из-за отказов | 0.003 | Non-response bias | nonresponse bias
Смещение воспоминаний | recall bias, ошибка припоминания, смещение припоминания | 0.002 | Recall bias |
Смещение бессмертного времени | immortal time bias, immortal time | 0.0006 | Immortal time bias | immortal time
Смещение коллайдера | collider bias, collider, коллайдер, смещение по коллайдеру, explaining away | 0.0012 | Collider bias | collider, explaining away
Выборочный отбор фактов | cherry picking, cherry-picking, черри пикинг, подгонка фактов, выбор удобных данных, выбирание удобных фактов | 0.015 | Cherry picking | cherry-picking
Проблема множественных сравнений | multiple comparisons problem, multiple comparisons, множественное сравнение, множественные сравнения, multiple testing | 0.005 | Multiple comparisons problem | multiple comparisons, multiple testing
Ошибка средних | flaw of averages, ошибка среднего, fallacy of averages, заблуждение о среднем | 0.001 | Flaw of averages | fallacy of averages
Фундаментальная ошибка атрибуции | fundamental attribution error, ошибка атрибуции, correspondence bias | 0.003 | Fundamental attribution error | attribution error, correspondence bias
Смещение из-за выбывания | attrition bias, смещение отсева, смещение из-за потерь участников | 0.0012 | Attrition bias |
Смещение обнаружения | detection bias, surveillance bias, смещение наблюдения | 0.001 | Detection bias | surveillance bias
"""
ROWS3 = (
    RJ(["ноль гипотеза", "null hypothesis", "p value", "p-значение", "доверительный интервал", "confidence interval", "нормальное распределение", "central limit theorem", "закон больших чисел", "law of large numbers", "bayes theorem", "теорема байеса"],
       "это понятие статистики, а не смещение, парадокс или ошибка рассуждения", "a statistical concept, not a bias, paradox or fallacy")
    + [("bias", "нужно назвать конкретное смещение", "bias", "name a specific bias"),
       ("смещение", "нужно назвать конкретное смещение", "bias", "name a specific bias"),
       ("парадокс", "нужно назвать конкретный парадокс", "paradox", "name a specific paradox"),
       ("overfitting", "это проблема модели, а не статистическое смещение", "a modelling issue, not a statistical bias"),
       ("переобучение", "это проблема модели, а не статистическое смещение", "overfitting", "a modelling issue, not a statistical bias")]
)

# ---------------- i7r4 package manager ----------------
# Golden: en.wikipedia.org/wiki/Nix_(package_manager) (read 2026-12-31): "Nix was developed in 2003 by Eelco Dolstra.";
# infobox: a "purely functional package manager"; his thesis: "The Purely Functional Software Deployment Model" (Utrecht, 2006).
R4 = """
pip | пип, pip3, pip install, питон пип, pypi pip | 0.2 | pip | pip3
npm | нпм, node package manager, энпиэм, npm install | 0.2 | npm | node package manager
apt | апт, apt-get, apt get, aptitude, аптитьюд, апт гет, dpkg apt | 0.12 | apt | apt-get, apt get, aptitude
Homebrew | brew, хомбрю, хомбрю брю, брю | 0.06 | Homebrew | brew
yarn | ярн, yarn classic, yarn berry | 0.035 | yarn | yarn classic, yarn berry
pnpm | пнпм, пэнпм, p npm | 0.025 | pnpm |
Maven | мавен, апач мавен, apache maven, мейвен | 0.02 | Maven | apache maven
Cargo | карго, rust cargo | 0.02 | Cargo | rust cargo
conda | конда, anaconda, анаконда, miniconda, миниконда | 0.02 | conda | anaconda, miniconda
Gradle | грейдл, градл, gradle build | 0.015 | Gradle |
NuGet | нугет, нью гет, nuget | 0.015 | NuGet |
Composer | композер, php composer | 0.012 | Composer | php composer
yum | ям, yellowdog updater modified | 0.01 | yum |
dnf | днф, dandified yum | 0.01 | dnf | dandified yum
pacman | пакман, пэкмэн, арч пакман | 0.01 | pacman |
Chocolatey | чоколати, шоколати, choco, чоко, шоколатей | 0.01 | Chocolatey | choco
winget | виндовс пакетный менеджер, windows package manager, винджет, винджит | 0.008 | winget | windows package manager
snap | снап, snapcraft, snapd | 0.008 | snap | snapcraft, snapd
Flatpak | флэтпак, флатпак | 0.006 | Flatpak |
Poetry | поэтри, пётри, python poetry | 0.008 | Poetry | python poetry
uv | юви, астральный uv, astral uv | 0.006 | uv | astral uv
pipenv | пайпенв, пипенв | 0.004 | pipenv |
RubyGems | gem, джем, гем, руби гемс, rubygems, gem install | 0.008 | RubyGems | gem, gem install
Bundler | бандлер, ruby bundler | 0.004 | Bundler | ruby bundler
rpm | рпм, red hat package manager | 0.006 | rpm | red hat package manager
dpkg | дпкг, debian package | 0.005 | dpkg |
zypper | зиппер, зиппер opensuse | 0.003 | zypper |
apk | апк, alpine apk, apk add | 0.004 | apk | alpine package keeper, apk add
Scoop | скуп, scoop installer | 0.003 | Scoop | scoop installer
MacPorts | макпортс, mac ports, port | 0.003 | MacPorts | mac ports
CocoaPods | кокоа подс, какао подс, cocoapods, pods, pod | 0.004 | CocoaPods | pods, pod
Swift Package Manager | spm, swift pm, свифт пакет менеджер, свифт пэкэдж менеджер | 0.004 | Swift Package Manager | spm, swift pm
Carthage | картаж, картэйдж | 0.002 | Carthage |
Helm | хелм, helm charts, helm chart, кубернетес helm | 0.004 | Helm | helm charts, kubernetes helm
vcpkg | вcpkg, ви си пи кей джи, вкпкг | 0.003 | vcpkg |
Conan | конан | 0.003 | Conan | conan c++
Nix | никс, nixpkgs, nix package manager, nix-env, nixos package manager | 0.0015 | Nix | nixpkgs, nix package manager, nix env
Guix | гикс, gnu guix, гуикс | 0.0012 | Guix | gnu guix
Portage | emerge, эмердж, портаж, gentoo portage | 0.002 | Portage | emerge, gentoo portage
pkg | пкг, freebsd pkg, pkg-ng | 0.003 | pkg | freebsd pkg, pkgng
pkgsrc | пкгсрц, netbsd pkgsrc | 0.0006 | pkgsrc | netbsd pkgsrc
Bower | бауэр, баоэр, бовер | 0.002 | Bower |
CPAN | сипан, cpan, perl cpan | 0.0015 | CPAN | perl cpan
LuaRocks | луарокс, lua rocks | 0.0015 | LuaRocks | lua rocks
Cabal | кабал, haskell cabal | 0.0015 | Cabal | haskell cabal
Stack | haskell stack, стек haskell | 0.0006 | Haskell Stack | stack, haskell stack
opam | опам, ocaml opam | 0.0008 | opam | ocaml opam
Hex | hex pm, хекс, mix hex, elixir hex | 0.0008 | Hex | hex pm, elixir hex
Mix | микс, elixir mix | 0.0008 | Mix | elixir mix
pub | pub dev, паб, dart pub, flutter pub | 0.002 | pub | pub dev, dart pub, flutter pub
Leiningen | лейнинген, lein, clojure leiningen | 0.0008 | Leiningen | lein
mamba | мамба, micromamba, мицромамба | 0.0015 | mamba | micromamba
Spack | спэк, спак | 0.0006 | Spack |
pipx | пайпикс, пипикс | 0.0015 | pipx |
easy_install | easy install, изи инсталл, easyinstall, setuptools easy_install | 0.001 | easy_install | easy install, easyinstall
Paket | пакет, паккет, f# paket | 0.0006 | Paket | f# paket
Nimble | нимбл, nim nimble | 0.0006 | Nimble | nim nimble
DUB | дуб, d dub, dlang dub | 0.0005 | DUB | dub package manager, d dub
Julia Pkg | pkg julia, julia package manager, джулия pkg, пакетный менеджер julia | 0.0008 | Julia Pkg | julia pkg, pkg julia, julia package manager
Go modules | go mod, гомод, go get, го модули, gomod | 0.006 | Go modules | go mod, go get, gomod
Bun | бан, bun install, bun pm | 0.0015 | Bun | bun install
Deno | дено, deno install | 0.0008 | Deno |
XBPS | xbps install, void xbps | 0.0004 | XBPS | xbps install
slackpkg | слакпкг, slackware pkgtool, pkgtool | 0.0004 | slackpkg | pkgtool
opkg | опкг, openwrt opkg | 0.0004 | opkg | openwrt opkg
Pamac | памак, manjaro pamac | 0.0004 | Pamac | manjaro pamac
Ivy | апач айви, apache ivy, айви | 0.0004 | Ivy | apache ivy
"""
ROWS4 = (
    [("pypi", "это репозиторий пакетов, а не менеджер", "a package repository, not a manager"),
     ("npmjs", "это репозиторий пакетов, а не менеджер", "a package repository, not a manager"),
     ("docker", "это платформа контейнеров, а не менеджер пакетов", "a container platform, not a package manager"),
     ("git", "это система контроля версий, а не менеджер пакетов", "a version control system, not a package manager"),
     ("github", "это хостинг кода, а не менеджер пакетов", "a code hosting site, not a package manager"),
     ("webpack", "это сборщик, а не менеджер пакетов", "a bundler, not a package manager"),
     ("nodejs", "это среда выполнения, а не менеджер пакетов", "a runtime, not a package manager"),
     ("node", "это среда выполнения, а не менеджер пакетов", "a runtime, not a package manager"),
     ("make", "это система сборки, а не менеджер пакетов", "a build tool, not a package manager"),
     ("cmake", "это система сборки, а не менеджер пакетов", "a build tool, not a package manager"),
     ("apt store", "нужно назвать менеджер, а не магазин", "a store, not a manager"),
     ("app store", "это магазин приложений, а не менеджер пакетов", "an app store, not a package manager"),
     ("google play", "это магазин приложений, а не менеджер пакетов", "an app store, not a package manager"),
     ("rustup", "это установщик набора инструментов, а не менеджер пакетов", "a toolchain installer, not a package manager"),
     ("nvm", "это менеджер версий Node, а не менеджер пакетов", "a Node version manager, not a package manager"),
     ("pyenv", "это менеджер версий Python, а не менеджер пакетов", "a Python version manager, not a package manager"),
     ("менеджер пакетов", "нужно назвать конкретный менеджер", "package manager", "name a specific manager")]
)

# ---------------- i7r5 search engine ----------------
# Golden: en.wikipedia.org/wiki/Archie_(search_engine) (read 2026-12-31): "written in 1990 by Alan Emtage" at McGill;
# "a tool for indexing FTP archives"; the name "derives from the word "archive" without the 'v'".
R5 = """
Google | гугл, гугль, google search, гугл поиск | 0.28 | Google | google search
Яндекс | yandex, яндекс поиск, яндекс.поиск, яндех | 0.15 | Yandex | yandex search
Bing | бинг, microsoft bing, майкрософт бинг, msn search | 0.07 | Bing | microsoft bing, msn search
DuckDuckGo | дакдакго, дак дак го, ddg, duck duck go, утка | 0.05 | DuckDuckGo | ddg, duck duck go
Yahoo | яху, yahoo search, yahoo! | 0.05 | Yahoo | yahoo search
Baidu | байду, baidu search | 0.025 | Baidu | baidu search
Mail.ru | майл ру, поиск mail.ru, mail ru, поиск майл ру, майл.ру | 0.02 | Mail.ru | mail ru, mailru
Rambler | рамблер, rambler.ru, рамблер поиск | 0.02 | Rambler | rambler.ru
AltaVista | альтависта, alta vista, альта виста | 0.015 | AltaVista | alta vista
Ask Jeeves | ask.com, джевс, jeeves, ask, аск, аск джівс, ask джинс | 0.012 | Ask Jeeves | ask.com, ask, jeeves
Ecosia | экозия, экосия | 0.012 | Ecosia |
Brave Search | brave, брейв, бравый поиск | 0.008 | Brave Search | brave
Lycos | лайкос, лукос | 0.008 | Lycos |
Aport | апорт, апорт.ру, aport.ru | 0.008 | Aport | aport.ru
Gigablast | гигабласт | 0.001 | Gigablast |
Naver | навер | 0.006 | Naver |
Seznam | сезнам, seznam.cz | 0.004 | Seznam | seznam.cz
Sogou | согоу | 0.004 | Sogou |
Startpage | старт пейдж, стартпейдж, ixquick, иксквик | 0.004 | Startpage | ixquick
Qwant | квант, куонт, qwant search | 0.004 | Qwant | qwant search
Kagi | каги | 0.002 | Kagi |
Searx | searxng, сеарх, сеаркс | 0.0015 | SearX | searxng
Excite | эксайт | 0.004 | Excite |
Infoseek | инфосик, инфосик | 0.003 | Infoseek |
HotBot | хотбот, хот бот | 0.004 | HotBot | hot bot
WebCrawler | вебкроулер, веб кроулер, web crawler, веб краулер | 0.004 | WebCrawler | web crawler
Dogpile | догпайл, дог пайл | 0.003 | Dogpile |
Archie | арчи, archie search, archie fpt | 0.001 | Archie | archie search
Veronica | вероника, veronica search | 0.0015 | Veronica | veronica gopher
Jughead | джагхед, джагхэд | 0.0008 | Jughead |
Magellan | магеллан, magellan search | 0.0008 | Magellan | magellan search
Northern Light | northernlight, нозерн лайт, северное сияние | 0.001 | Northern Light | northernlight
Inktomi | инктоми | 0.0012 | Inktomi |
AlltheWeb | all the web, альтвеб, all the web.com | 0.001 | AlltheWeb | all the web
Yippy | иппи, yippy.com | 0.0006 | Yippy | yippy.com
Metacrawler | метакроулер, meta crawler | 0.0008 | MetaCrawler | meta crawler
Perplexity | перплексити, perplexity ai, перплексия | 0.015 | Perplexity | perplexity ai
Neeva | нива, нева | 0.0015 | Neeva |
You.com | you com, ю ком, you.com search | 0.002 | You.com | you com
Mojeek | моджик, моджик | 0.001 | Mojeek |
Yacy | яси, ясы, yacy.net | 0.001 | YaCy | yacy.net
Swisscows | свисскаус, свиcc коус | 0.0008 | Swisscows |
Google Scholar | гугл академия, google академия, гугл скуляр | 0.003 | Google Scholar | google academia
Nigma | нигма, нигма.рус, nigma.ru | 0.002 | Nigma | nigma.ru
Gogo.ru | гого, гого.ру, gogo | 0.0015 | Gogo.ru | gogo
Спутник | sputnik, спутник поиск, поиск спутник | 0.002 | Sputnik | sputnik search
Meta.ua | мета, мета юа, meta ua | 0.0008 | Meta.ua | meta
Sapo | сапо, sapo.pt | 0.0004 | SAPO | sapo.pt
Daum | дам, даум | 0.0006 | Daum |
Coc Coc | кок кок, коккок, coccoc, c c | 0.0008 | Cốc Cốc | coc coc, coccoc
Yahoo Japan | ядзу, yahoo! japan | 0.0004 | Yahoo Japan | yahoo! japan
Goo | гу | 0.0004 | Goo |
Walla | валла | 0.0003 | Walla |
Cuil | куил, cuil search | 0.0012 | Cuil | cuil search
Powerset | пауэрсет | 0.0004 | Powerset |
Blekko | блекко | 0.0006 | Blekko |
Lilo | лило | 0.0004 | Lilo |
Teoma | теома | 0.001 | Teoma |
GoTo.com | goto, гоуту, overture, овертюр | 0.0008 | GoTo.com | goto, overture
LookSmart | лукс март, лукссмарт | 0.0008 | LookSmart |
AOL Search | aol, аол, ауэл | 0.003 | AOL Search | aol
Mamma | mamma.com, мамма | 0.0006 | Mamma | mamma.com
Phind | финд | 0.0008 | Phind |
Marginalia | marginalia search, маргиналия | 0.0004 | Marginalia | marginalia search
Wiby | уиби, вайби | 0.0003 | Wiby |
Presearch | пресерч | 0.0005 | Presearch |
MetaGer | метагер | 0.0008 | MetaGer |
Gibiru | гибиру | 0.0003 | Gibiru |
360 Search | haosou, хаосоу, 360 поиск | 0.0006 | 360 Search | haosou
Shenma | шэньма, шенма | 0.0004 | Shenma |
Info.com | инфо ком, info com | 0.0004 | Info.com | info com
"""
ROWS5 = (
    [("chatgpt", "это чат-бот, а не поисковая система", "a chatbot, not a search engine"),
     ("gemini", "это чат-бот, а не поисковая система", "a chatbot, not a search engine"),
     ("wikipedia", "это энциклопедия, а не поисковая система", "an encyclopedia, not a search engine"),
     ("википедия", "это энциклопедия, а не поисковая система", "wikipedia", "an encyclopedia, not a search engine"),
     ("youtube", "это видеохостинг, а не поисковая система", "a video site, not a search engine"),
     ("ютуб", "это видеохостинг, а не поисковая система", "youtube", "a video site, not a search engine"),
     ("chrome", "это браузер, а не поисковая система", "a browser, not a search engine"),
     ("гугл хром", "это браузер, а не поисковая система", "google chrome", "a browser, not a search engine"),
     ("firefox", "это браузер, а не поисковая система", "a browser, not a search engine"),
     ("safari", "это браузер, а не поисковая система", "a browser, not a search engine"),
     ("opera", "это браузер, а не поисковая система", "a browser, not a search engine"),
     ("яндекс браузер", "это браузер, а не поисковая система", "yandex browser", "a browser, not a search engine"),
     ("gmail", "это почта, а не поисковая система", "a mail service, not a search engine"),
     ("elasticsearch", "это движок для поиска внутри своих данных, а не поисковая система для сети", "an engine for searching your own data, not a web search engine"),
     ("lucene", "это библиотека полнотекстового поиска, а не поисковая система", "a full-text search library, not a search engine"),
     ("поисковик", "нужно назвать конкретную систему", "search engine", "name a specific engine"),
     ("амазон", "это магазин, а не поисковая система", "amazon", "a shop, not a search engine"),
     ("алиса", "это голосовой помощник, а не поисковая система", "alice", "a voice assistant, not a search engine")]
)

# ---------------- i7r6 network port ----------------
# Golden: en.wikipedia.org/wiki/List_of_TCP_and_UDP_port_numbers (read 2026-12-31): port 666: "Doom, the first online
# first-person shooter"; also 17: "Quote of the Day (QOTD)", 7 "Echo Protocol", 19 "Character Generator Protocol (CHARGEN)".
R6 = """
80 | http, 80 tcp, 80/tcp, порт 80, 80 порт, веб порт | 0.28 | 80 | http, 80 tcp, 80/tcp
443 | https, 443 tcp, 443/tcp, порт 443, ssl, tls | 0.2 | 443 | https, 443 tcp, ssl, tls
22 | ssh, sftp, scp, порт 22, 22 tcp, 22/tcp | 0.12 | 22 | ssh, sftp, scp
21 | ftp, ftp control, порт 21, 21 tcp | 0.05 | 21 | ftp
25 | smtp, почта, порт 25, 25 tcp | 0.04 | 25 | smtp
53 | dns, днс, порт 53, 53 udp | 0.04 | 53 | dns
3306 | mysql, мускул, mariadb | 0.03 | 3306 | mysql, mariadb
5432 | postgres, postgresql, постгрес, постгрескуэль | 0.025 | 5432 | postgres, postgresql
8080 | http alt, http-alt, http proxy, альтернативный http, tomcat | 0.03 | 8080 | http alt, http-alt, http proxy, tomcat
23 | telnet, телнет | 0.02 | 23 | telnet
3389 | rdp, удалённый рабочий стол, remote desktop | 0.02 | 3389 | rdp, remote desktop
110 | pop3, pop, поп3 | 0.015 | 110 | pop3, pop
143 | imap | 0.012 | 143 | imap
445 | smb, cifs, microsoft ds, microsoft-ds, самба | 0.01 | 445 | smb, cifs, microsoft ds
27017 | mongodb, mongo, монго, монгодб | 0.01 | 27017 | mongodb, mongo
6379 | redis, редис | 0.01 | 6379 | redis
1433 | sql server, mssql, ms sql, microsoft sql server | 0.008 | 1433 | sql server, mssql, ms sql
8443 | https alt, https-alt | 0.006 | 8443 | https alt, https-alt
67 | dhcp, дхцп, bootp, bootps | 0.008 | 67 | dhcp, bootp, bootps
123 | ntp, network time protocol | 0.008 | 123 | ntp, network time protocol
161 | snmp | 0.006 | 161 | snmp
389 | ldap, лдап | 0.006 | 389 | ldap
993 | imaps, imap ssl, imap over ssl | 0.005 | 993 | imaps, imap ssl
995 | pop3s, pop3 ssl | 0.004 | 995 | pop3s, pop3 ssl
465 | smtps, smtp ssl | 0.004 | 465 | smtps, smtp ssl
587 | submission, smtp submission, smtp tls | 0.004 | 587 | submission, smtp submission
636 | ldaps, ldap ssl | 0.003 | 636 | ldaps, ldap ssl
1521 | oracle, oracle db, oracle listener | 0.005 | 1521 | oracle, oracle db, oracle listener
9200 | elasticsearch, эластик, elastic | 0.004 | 9200 | elasticsearch, elastic
5672 | amqp, rabbitmq, рэббит, кролик | 0.004 | 5672 | amqp, rabbitmq
9092 | kafka, кафка | 0.004 | 9092 | kafka
2181 | zookeeper, зукипер | 0.003 | 2181 | zookeeper
5900 | vnc | 0.004 | 5900 | vnc
69 | tftp | 0.004 | 69 | tftp
111 | rpcbind, sunrpc, portmapper, nfs portmapper | 0.002 | 111 | rpcbind, sunrpc, portmapper
2049 | nfs, нфс | 0.003 | 2049 | nfs
135 | rpc, msrpc, dcom, ms rpc | 0.003 | 135 | rpc, msrpc, dcom
139 | netbios, netbios session, netbios ssn | 0.003 | 139 | netbios, netbios ssn
137 | netbios name, netbios ns | 0.0012 | 137 | netbios name, netbios ns
514 | syslog, сислог | 0.003 | 514 | syslog
88 | kerberos, керберос | 0.003 | 88 | kerberos
119 | nntp, usenet, юзнет | 0.002 | 119 | nntp, usenet
6667 | irc, ирц | 0.003 | 6667 | irc
873 | rsync, рсинк | 0.002 | 873 | rsync
3128 | squid, сквид, squid proxy | 0.002 | 3128 | squid, squid proxy
1080 | socks, socks5, socks proxy | 0.002 | 1080 | socks, socks5, socks proxy
5060 | sip, session initiation protocol | 0.002 | 5060 | sip, session initiation protocol
1194 | openvpn, опенвпн | 0.002 | 1194 | openvpn
51820 | wireguard, вайргард, вайрегард | 0.002 | 51820 | wireguard
500 | ike, isakmp, ipsec ike | 0.0015 | 500 | ike, isakmp
25565 | minecraft, майнкрафт, minecraft server | 0.003 | 25565 | minecraft, minecraft server
27015 | steam, source engine, srcds, counter strike | 0.0015 | 27015 | steam, source engine, srcds
5222 | xmpp, jabber, джаббер | 0.0015 | 5222 | xmpp, jabber
5353 | mdns, multicast dns, bonjour | 0.0012 | 5353 | mdns, multicast dns, bonjour
11211 | memcached, мемкеш, memcache | 0.002 | 11211 | memcached, memcache
8086 | influxdb, influx, инфлюкс | 0.0012 | 8086 | influxdb, influx
8000 | django, django runserver, http 8000 | 0.002 | 8000 | django, django runserver
3000 | node, express, react, rails | 0.003 | 3000 | node, express, react, rails
5000 | flask, фласк, flask dev | 0.002 | 5000 | flask, flask dev
9000 | php fpm, php-fpm, sonarqube | 0.0008 | 9000 | php fpm, php-fpm, sonarqube
5173 | vite, вайт | 0.001 | 5173 | vite
7 | echo, эхо, echo protocol | 0.002 | 7 | echo, echo protocol
9 | discard, discard protocol, wake on lan, wol | 0.0015 | 9 | discard, discard protocol, wake on lan, wol
13 | daytime, daytime protocol | 0.001 | 13 | daytime, daytime protocol
17 | qotd, quote of the day, цитата дня | 0.0008 | 17 | qotd, quote of the day
19 | chargen, character generator, character generator protocol | 0.001 | 19 | chargen, character generator
37 | time protocol, time | 0.0006 | 37 | time protocol
43 | whois, ху из | 0.002 | 43 | whois
70 | gopher, гофер | 0.0008 | 70 | gopher
79 | finger, фингер | 0.001 | 79 | finger
666 | doom, дум, порт зверя, число зверя | 0.0015 | 666 | doom, number of the beast
1337 | leet, элит, hacker port, лит | 0.0008 | 1337 | leet, elite
"""
ROWS6 = (
    [("порт", "нужно назвать конкретный номер порта", "port", "name a specific port number"),
     ("1", "порт 1 не относится к известным стандартным портам", "1", "port 1 is not a well-known standard port"),
     ("0", "порт 0 зарезервирован и не используется для служб", "port 0 is reserved and not used for services"),
     ("65535", "это просто верхняя граница номеров портов, не стандартная служба", "just the upper limit of port numbers, not a standard service"),
     ("65536", "такого порта не существует: максимум 65535", "no such port: the maximum is 65535"),
     ("100", "это не стандартный порт известной службы", "not a standard port of a known service"),
     ("1000", "это не стандартный порт известной службы", "not a standard port of a known service"),
     ("ip", "это протокол, а не номер порта", "a protocol, not a port number"),
     ("tcp", "это протокол, а не номер порта", "a protocol, not a port number"),
     ("udp", "это протокол, а не номер порта", "a protocol, not a port number")]
)

# ---------------- i7r7 Easter egg ----------------
# Golden: en.wikipedia.org/wiki/Easter_egg_(media) (read 2026-12-31): "The secret room in Adventure with Warren Robinett's
# credit."; Robinett "secretly programmed the message 'Created by Warren Robinett' to appear only if a player moves their
# avatar" over a hidden pixel. Also read: Excel 97 flight simulator (en.wikipedia.org/wiki/Microsoft_Excel: "This version
# of Excel includes a flight simulator as an Easter egg.").
R7 = """
Динозаврик в Chrome | chrome dino, dino game, chrome dinosaur, динозавр chrome, динозаврик chrome, динозаврик, динозаврик в хроме, динозавр в хроме, t-rex runner, dino chrome, chrome://dino, игра без интернета, динозаврик гугл | 0.2 | Chrome dinosaur game | chrome dino, dino game, t-rex runner, chrome://dino
Konami Code | код konami, код конами, конами код, konami, конами, up up down down, ↑↑↓↓←→←→ba | 0.12 | Konami Code | konami, up up down down left right left right b a
Do a barrel roll | barrel roll, бочка, google barrel roll, сделай бочку, сделать бочку, бочка гугл, переворот гугл | 0.08 | Do a barrel roll | barrel roll, google barrel roll
Flight simulator в Excel 97 | excel flight simulator, симулятор полёта в excel, самолёт в excel, flight simulator excel, excel 97 flight simulator, симулятор полёта excel | 0.04 | Excel 97 flight simulator | excel flight simulator, flight simulator in excel
Zerg Rush | zerg rush google, зерг раш, зергрыш, зерги в гугле, zerg rush гугл | 0.02 | Zerg Rush | zerg rush google
Atari Breakout | google breakout, atari breakout google, арканоид в гугл картинках, арканоид гугл, breakout, брейкаут | 0.02 | Atari Breakout (Google Images) | google breakout, breakout
Секретная комната в Adventure | adventure atari, atari adventure, warren robinett, уоррен робинетт, adventure 1979, комната робинетта, секретная комната atari, created by warren robinett, первая пасхалка, adventure secret room, секретная комната в adventure | 0.002 | Secret room in Adventure | adventure atari, atari adventure, warren robinett, robinett, secret room in atari adventure
Python import this | import this, дзен питона, zen of python, the zen of python, этот дзен, питон дзен, питон import this | 0.04 | Python import this | import this, zen of python, the zen of python
import antigravity | antigravity, антигравитация, питон антигравитация, python antigravity, антигравити | 0.025 | import antigravity | antigravity, python antigravity
apt moo | apt-get moo, aptitude moo, муу, корова в apt, корова apt, super cow powers, super cow powers apt | 0.015 | apt moo | apt-get moo, aptitude moo, super cow powers
Google Recursion | recursion google, рекурсия в гугле, did you mean recursion, вы имели в виду рекурсия, рекурсия гугл, гугл рекурсия, recursion | 0.02 | Google recursion | recursion google, did you mean recursion
God Mode в Windows | god mode, режим бога, режим бога windows, godmode, режим бога в windows | 0.015 | Windows God Mode | god mode, godmode
Pinball в Word 97 | word 97 pinball, пинбол word, пинбол в ворде, пинбол word 97, word pinball | 0.003 | Word 97 pinball | word pinball, pinball in word
Hall of Tortured Souls | зал замученных душ, excel hall of tortured souls, hall of tortured souls excel | 0.0008 | Hall of Tortured Souls | excel hall of tortured souls
Emacs M-x doctor | m-x doctor, emacs doctor, доктор emacs, emacs eliza, эмакс доктор, m x doctor, doctor emacs | 0.004 | Emacs M-x doctor | m-x doctor, emacs doctor, emacs eliza
Emacs Tetris | m-x tetris, тетрис в emacs, emacs tetris, emacs snake, m-x snake, змейка emacs | 0.003 | Emacs tetris | m-x tetris, tetris in emacs
Colossal Cave xyzzy | xyzzy, плугх, plugh, колоссальная пещера, colossal cave adventure xyzzy, adventure xyzzy | 0.004 | xyzzy | plugh, colossal cave xyzzy
about:mozilla | книга мозиллы, book of mozilla, about mozilla, книга mozilla, about:mozilla firefox | 0.004 | about:mozilla | book of mozilla, about mozilla
Surf в Microsoft Edge | edge surf, edge://surf, игра surf edge, серфинг в edge, edge surf game, surf edge | 0.004 | Edge Surf | edge://surf, edge surf game
Dogcow | догкау, clarus, кларус, clarus the dogcow, собако-корова, собакокорова, собако корова | 0.003 | Dogcow | clarus, clarus the dogcow
Askew | google askew, гугл askew, наклон гугл, наклонить гугл, гугл наклоняется, перекосить гугл | 0.008 | Askew (Google) | google askew
Google Earth Flight Simulator | flight simulator google earth, симулятор полёта в google earth, google earth симулятор, симулятор google earth, google earth flight sim | 0.004 | Google Earth flight simulator | google earth flight sim, flight simulator google earth
Beatbox в Google Translate | google translate beatbox, битбокс в переводчике, битбокс гугл переводчик, beatbox google translate, битбокс переводчик, pv zk | 0.003 | Google Translate beatbox | beatbox google translate
Ответ на всё 42 в Google | 42 google, google 42, answer to life the universe and everything, гугл 42, ответ на главный вопрос, ответ на главный вопрос жизни, 42, the answer to life the universe and everything, ответ 42 гугл | 0.012 | Google 42 calculator | 42 google, answer to life the universe and everything, 42
Android Flappy Bird | flappy bird android, android lollipop flappy, android версия пасхалка, пасхалка андроид, android egg, android версия, android easter egg, android lollipop easter egg | 0.01 | Android version Easter egg | android easter egg, android egg, flappy bird android, android lollipop easter egg
Cow Level | secret cow level, коровий уровень, секретный коровий уровень, diablo cow level, diablo 2 cow level, коровий уровень diablo, cow level diablo | 0.01 | Secret Cow Level (Diablo II) | diablo cow level, secret cow level, diablo 2 cow level
Голова Ромеро в Doom II | john romero's head, голова джона ромеро, голова ромеро, doom 2 romero, romero head doom, boss doom 2 romero, голова ромеро в doom 2, ромеро doom ii, головы ромеро | 0.004 | John Romero's head in Doom II | john romero head, romero head doom ii, romero in doom 2
Hot Coffee | горячий кофе gta, gta hot coffee, кофе gta, gta san andreas hot coffee | 0.004 | GTA Hot Coffee | gta hot coffee, gta san andreas hot coffee
Йоши на крыше замка | yoshi castle roof, yoshi super mario 64, yoshi mario 64, йоши mario 64, йоши на крыше замка марио, yoshi on the castle roof | 0.003 | Yoshi on the castle roof (Super Mario 64) | yoshi castle roof, yoshi super mario 64
Gnome Chompski | гном чомпски, гном chompski, half life 2 gnome, гном из half-life 2, гном half life 2, gnome half life 2, chompski | 0.002 | Gnome Chompski | gnome chompski half life 2, half life 2 gnome, chompski
Tesla Romance Mode | romance mode, режим романтики tesla, камин tesla, tesla камин, tesla fireplace, камин в tesla, tesla emissions testing mode, пердеж tesla, tesla fart | 0.003 | Tesla Romance Mode | romance mode, tesla fireplace, tesla easter egg
Siri пасхалки | siri easter egg, пасхалки siri, siri jokes, шутки siri, спроси siri | 0.003 | Siri Easter eggs | siri easter egg, siri jokes
Vim help 42 | vim :help 42, help 42, :help 42, vim 42, vim help 42, vim помощь 42, vim 42 ответ, vim ответ на всё | 0.001 | Vim :help 42 | :help 42, help 42, vim 42
Python braces | from __future__ import braces, not a chance, импорт скобок python, python фигурные скобки, питон фигурные скобки, from future import braces | 0.003 | from __future__ import braces | not a chance, python braces
Firefox about:robots | about:robots, about robots, роботы firefox, роботы в firefox, about robots firefox | 0.001 | about:robots | about robots, firefox about:robots
Emacs M-x butterfly | m-x butterfly, butterfly emacs, бабочка emacs, emacs butterfly, xkcd butterfly | 0.001 | Emacs M-x butterfly | m-x butterfly, emacs butterfly
Emacs M-x zone | m-x zone, zone emacs, emacs zone | 0.0006 | Emacs M-x zone | m-x zone, emacs zone
Android Neko | neko android, нэко, неко android, кошки android, android кот, android nougat neko, neko atsume | 0.002 | Android Neko | neko android, android nougat neko
Mortal Kombat Toasty | toasty, тости, mortal kombat toasty, мортал комбат тости, dan forden toasty | 0.002 | Mortal Kombat Toasty | toasty, dan forden
Секретные уровни Wolfenstein в Doom II | doom 2 wolfenstein levels, secret levels doom 2, wolfenstein в doom 2, секретные уровни doom 2, wolfenstein levels in doom ii, secret wolfenstein levels | 0.002 | Wolfenstein levels in Doom II | doom 2 wolfenstein levels, secret levels doom 2
sudo insults | sudo оскорбления, оскорбления sudo, sudo insult, insults sudo | 0.0008 | sudo insults | sudo insult
"""
ROWS7 = (
    [("баг", "это ошибка, а не спрятанная шутка", "bug", "a bug, not a hidden joke"),
     ("feature", "это общий термин, а не конкретная пасхалка", "a general term, not a specific Easter egg"),
     ("читы", "это читы, а не пасхалка: нужна спрятанная шутка или функция", "cheats", "cheat codes are not hidden jokes; name a hidden joke or feature"),
     ("cheat code", "нужна спрятанная шутка или функция, а не чит-код вообще", "cheat code", "name a hidden joke or feature, not cheat codes in general"),
     ("пасхалка", "нужно назвать конкретную пасхалку", "easter egg", "name a specific Easter egg"),
     ("пасха", "это праздник, а не пасхалка", "easter", "a holiday, not an Easter egg"),
     ("doodle", "это тематический логотип дня, а не спрятанная шутка", "a daily themed logo, not a hidden joke"),
     ("гугл дудл", "это тематический логотип дня, а не спрятанная шутка", "google doodle", "a daily themed logo, not a hidden joke"),
     ("мем", "это интернет-шутка, а не спрятанная в программе", "meme", "an internet joke, not one hidden in software"),
     ("rickroll", "это интернет-розыгрыш, а не пасхалка в программе", "an internet prank, not an Easter egg in software"),
     ("рикролл", "это интернет-розыгрыш, а не пасхалка в программе", "rickroll", "an internet prank, not an Easter egg in software")]
)

rare = [
    P("i7r1", "Назовите настоящего робота", "Робот или модель робота, которые существуют на самом деле, как Roomba; не из фантастики",
      "Name a real robot", "A named robot or robot model that exists, like Roomba; not from fiction",
      ["робот", "модель робота"], ["robot", "the", "a"], R1, ROWS1,
      "Засчитывать роботов и модели роботов, которые существуют на самом деле: бытовые, промышленные, гуманоидные, шагающие, космические (марсоходы, луноходы), учебные и игрушечные. Модели одной линейки (Roomba 980 и Roomba s9) считаются одним ответом. Вымышленные роботы из книг и фильмов, голосовые помощники, чат-боты, компании-производители и общее слово «робот» не засчитывать.",
      "Count robots and robot models that actually exist: household, industrial, humanoid, walking, space (Mars and Moon rovers), educational and toy ones. Models of one line (Roomba 980 and Roomba s9) are one answer. Fictional robots from books and films, voice assistants, chatbots, manufacturers and the bare word robot do not count.",
      ("Shakey", "название придумали, потому что робот сильно трясся при движении; на проекте Shakey появился алгоритм поиска A*, которым до сих пор пользуются в поиске пути",
       "it was named because it shook badly while moving; the Shakey project produced the A* search algorithm, still widely used in pathfinding")),
    P("i7r2", "Назовите функцию потерь в машинном обучении", "Как кросс-энтропия или MSE",
      "Name a loss function used in machine learning", "Like cross-entropy or MSE",
      ["функция потерь", "функция ошибки", "лосс", "потеря"], ["loss function", "loss", "function", "the", "a"], R2, ROWS2,
      "Засчитывать функции потерь (ошибки) и близкие им целевые функции, применяемые в машинном обучении: для регрессии, классификации, сегментации, ранжирования, обучения представлений и порождающих моделей. Бинарная и категориальная кросс-энтропия, логистическая потеря и log loss считаются одним ответом; Smooth L1 считается тем же, что потеря Хьюбера; MSE и RMSE считаются разными. Метрики качества (accuracy, F1, AUC), оптимизаторы, функции активации и приёмы регуляризации не засчитывать.",
      "Count loss (error) functions and close objective functions used in machine learning: for regression, classification, segmentation, ranking, representation learning and generative models. Binary and categorical cross-entropy, logistic loss and log loss are one answer; Smooth L1 counts as the Huber loss; MSE and RMSE count as different. Quality metrics (accuracy, F1, AUC), optimizers, activation functions and regularisation techniques do not count.",
      ("Huber loss", "её предложил Питер Хьюбер в 1964 году: для малых ошибок она квадратичная, как MSE, а для больших линейная, как MAE, поэтому меньше боится выбросов",
       "Peter Huber defined it in 1964: it is quadratic for small errors, like MSE, and linear for large ones, like MAE, so it is less afraid of outliers")),
    P("i7r3", "Назовите статистическое смещение, парадокс или ошибку рассуждения", "Как ошибка выжившего",
      "Name a statistical bias, paradox or fallacy", "Like survivorship bias",
      ["смещение", "парадокс", "ошибка", "эффект"], ["bias", "paradox", "fallacy", "effect", "the", "a"], R3, ROWS3,
      "Засчитывать названные статистические смещения, парадоксы и ошибки рассуждения, в том числе когнитивные искажения, которые касаются данных и вероятностей (ошибка выжившего, парадокс Симпсона, ошибка игрока). Одно явление под разными названиями считается одним ответом. Общие слова («смещение», «парадокс»), обычные понятия статистики (p-значение, доверительный интервал) и проблемы моделей (переобучение) не засчитывать.",
      "Count named statistical biases, paradoxes and fallacies, including cognitive biases that concern data and probability (survivorship bias, Simpson's paradox, gambler's fallacy). One phenomenon under different names is one answer. The bare words bias and paradox, ordinary statistics concepts (p-value, confidence interval) and modelling issues (overfitting) do not count.",
      ("Эффект Уилла Роджерса", "перенос одного элемента из одной группы в другую поднимает среднее в обеих группах; название пошло от шутки, что когда переселенцы из Оклахомы уехали в Калифорнию, они подняли средний уровень интеллекта в обоих штатах",
       "moving an observation from one group to another raises the average of both groups; it is named after the joke that when the Okies left Oklahoma for California, they raised the average intelligence of both states")),
    P("i7r4", "Назовите менеджер пакетов", "Для языка или ОС, как pip или apt",
      "Name a package manager", "For a language or an OS, like pip or apt",
      ["менеджер пакетов", "менеджер", "пакетный менеджер"], ["package manager", "manager", "the", "a"], R4, ROWS4,
      "Засчитывать менеджеры пакетов и зависимостей для языков (pip, npm, Cargo), операционных систем (apt, dnf, pacman, Homebrew) и платформ (Helm); Maven и Gradle тоже, как менеджеры зависимостей Java. Вариации одного инструмента (apt и apt-get; conda и miniconda) считаются одним ответом. Репозитории (PyPI), магазины приложений, менеджеры версий (nvm, pyenv), контейнеры (Docker), системы сборки (CMake) и системы контроля версий не засчитывать.",
      "Count package and dependency managers for languages (pip, npm, Cargo), operating systems (apt, dnf, pacman, Homebrew) and platforms (Helm); Maven and Gradle count too, as Java dependency managers. Variants of one tool (apt and apt-get; conda and miniconda) are one answer. Repositories (PyPI), app stores, version managers (nvm, pyenv), containers (Docker), build systems (CMake) and version control systems do not count.",
      ("Nix", "его в 2003 году создал Эльсо Долстра, а его диссертация называлась «Чисто функциональная модель развёртывания ПО»; Nix называют чисто функциональным менеджером пакетов",
       "Eelco Dolstra developed it in 2003, and his thesis was titled The Purely Functional Software Deployment Model; Nix is called a purely functional package manager")),
    P("i7r5", "Назовите поисковую систему", "Любой страны, живую или закрытую",
      "Name a search engine", "Any country, alive or shut down",
      ["поисковая система", "поисковик", "поиск"], ["search engine", "search", "the", "a"], R5, ROWS5,
      "Засчитывать веб-поисковые системы любой страны и любой эпохи, действующие и закрытые, включая ИИ-поисковики (Perplexity) и ранние системы для FTP и Gopher (Archie, Veronica). Мета-поисковики (Dogpile) засчитываются. Браузеры, чат-боты, энциклопедии, видеосайты, магазины и движки для поиска по своим данным (Elasticsearch, Lucene) не засчитывать.",
      "Count web search engines of any country and era, working and shut down, including AI search engines (Perplexity) and early systems for FTP and Gopher (Archie, Veronica). Meta-search engines (Dogpile) count. Browsers, chatbots, encyclopedias, video sites, shops and engines for searching your own data (Elasticsearch, Lucene) do not count.",
      ("Archie", "в 1990 году его написал Алан Эмтейдж, студент Университета Макгилла, чтобы индексировать файлы на FTP-серверах; название получилось из слова archive без буквы v и не связано с комиксами про Арчи",
       "Alan Emtage, a McGill University student, wrote it in 1990 to index files on FTP servers; the name comes from the word archive without the v and has nothing to do with Archie Comics")),
    P("i7r6", "Назовите известный номер сетевого порта", "Стандартный порт TCP или UDP, как 80 для HTTP",
      "Name a well-known network port number", "A standard TCP or UDP port, like 80 for HTTP",
      ["порт", "номер порта", "номер"], ["port", "port number", "number", "the", "a"], R6, ROWS6,
      "Засчитывать номер порта, по которому работает известная служба или протокол: стандартные порты (80, 443, 22), порты баз данных (5432, 3306) и общепринятые порты по умолчанию популярных программ (3000, 5000, 5173, 25565). Название службы без цифр (HTTP, SSH) засчитывается как её порт, но только если у неё один общепринятый порт. Случайные числа, 0, номера выше 65535 и названия протоколов без порта не засчитывать.",
      "Count a port number on which a well-known service or protocol runs: standard ports (80, 443, 22), database ports (5432, 3306) and widely used default ports of popular tools (3000, 5000, 5173, 25565). A service name without digits (HTTP, SSH) counts as its port, but only when it has one generally used port. Random numbers, 0, numbers above 65535 and protocol names with no port do not count.",
      ("666", "его использовала Doom, первая сетевая стрелялка от первого лица; а на портах 7, 17 и 19 до сих пор числятся древние протоколы Echo, «Цитата дня» и генератор символов",
       "Doom, the first online first-person shooter, used it; and ports 7, 17 and 19 are still listed for the ancient Echo, Quote of the Day and Character Generator protocols")),
    P("i7r7", "Назовите пасхалку в программе, игре или на сайте", "Настоящая спрятанная шутка или функция, как динозаврик в Chrome",
      "Name an Easter egg hidden in software, a game or a website", "A real hidden joke or feature, like the Chrome dinosaur game",
      ["пасхалка", "секрет", "скрытая функция"], ["easter egg", "egg", "hidden", "the", "a"], R7, ROWS7,
      "Засчитывать настоящие пасхалки: спрятанные шутки, игры и функции в программах, играх и на сайтах, о которых разработчики не объявляли (динозаврик в Chrome, бочка в Google, симулятор полёта в Excel 97). Коды, открывающие скрытые возможности (код Konami), засчитываются. Обычные читы, баги, тематические логотипы (Google Doodle), интернет-мемы и розыгрыши не засчитывать.",
      "Count real Easter eggs: hidden jokes, games and features in software, games and websites that the developers did not announce (the Chrome dinosaur, barrel roll in Google, the flight simulator in Excel 97). Codes that unlock hidden things (Konami Code) count. Plain cheats, bugs, themed logos (Google Doodle), internet memes and pranks do not count.",
      ("Секретная комната в Adventure", "в игре Adventure для Atari 1979 года программист Уоррен Робинетт спрятал сообщение «Created by Warren Robinett», и она появляется, только если игрок принесёт в нужное место спрятанную точку размером в один пиксель",
       "in Atari's Adventure (1979) programmer Warren Robinett hid a message Created by Warren Robinett, and it appears only if the player carries a hidden one-pixel dot to the right place")),
]

write_day(7, rare, OUT, EN_OUT, "gen_it_day7.py")
