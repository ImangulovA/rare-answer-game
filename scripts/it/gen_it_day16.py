"""Generate content/it/days/day16.json and content/it/en/day16_en.txt (IT Edition day 16 = 2027-01-16).

Usage (from the project folder):
    python scripts/it/gen_it_day16.py content/it/days/day16.json content/it/en/day16_en.txt
    python scripts/add_en.py content/it/days/day16.json content/it/en/day16_en.txt
    python scripts/it/verify_it_day.py content/it/days/day16.json

Prompts: content/it/candidates_days7-30.json, ids i16r1..i16r7. Spec: docs/IT_EDITION_ANSWERS_SPEC.md.
Answer line: Ru | ru aliases | share | En | en aliases (empty En = same as Ru, filled by it_util_d14_17.fill).
Shares are eyeball estimates (unverified). Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402
from it_util_d14_17 import fill  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i16r1 ride-hailing or food delivery app ----------------
# Golden: en.wikipedia.org/wiki/Careem (read 2026-12-31): "In January 2020, the company was acquired by Uber for
# $3.1 billion".
R1 = """
Uber | убер | 0.25
Яндекс Go | yandex go, яндекс такси, yandex taxi, такси яндекс, яндекс го, яндекс.такси | 0.14
Bolt | болт, taxify, такси болт | 0.1
Яндекс Еда | yandex eats, yandex food, яндекс.еда | 0.1
Delivery Club | деливери клаб, деливери, деливери клуб | 0.07
Uber Eats | убер итс, убер еда, ubereats | 0.05
DoorDash | дордэш, дорддэш | 0.035
Glovo | глово | 0.025
Wolt | волт | 0.03
Lyft | лифт | 0.03
inDrive | indriver, индрайв, индрайвер | 0.03
Maxim | максим, такси максим | 0.025
Grubhub | грабхаб | 0.02
Deliveroo | деливеру | 0.02
Just Eat | justeat, джаст ит | 0.012
Самокат | samokat | 0.02
Яндекс Лавка | yandex lavka, лавка | 0.008
Didi | диди, didi chuxing | 0.015
Grab | граб | 0.012
Gojek | годжек | 0.005
Ola | ола | 0.006
Foodpanda | фудпанда | 0.008
Zomato | зомато | 0.008
Swiggy | свигги | 0.006
Cabify | кабифай | 0.004
FREE NOW | free now, mytaxi, фри нау, майтакси | 0.005
Gett | гетт | 0.015
Ситимобил | citymobil, ситимобайл | 0.01
Везёт | vezet, везет | 0.004
Таксовичкоф | taxovichkof | 0.003
Wheely | вили | 0.003
Postmates | постмейтс | 0.003
Instacart | инстакарт | 0.003
Seamless | | 0.002
Caviar | | 0.0008
Menulog | | 0.001
Talabat | | 0.001
Rappi | рапи | 0.002
iFood | | 0.002
PedidosYa | pedidos ya | 0.001
Uklon | уклон | 0.008
Bolt Food | болт фуд | 0.006
Careem | карим | 0.002
Beat | | 0.0008
Heetch | | 0.0006
Hailo | | 0.0006
Sidecar | | 0.0006
Via | | 0.0005
Kapten | | 0.0005
Jumia Food | | 0.0008
Addison Lee | | 0.0006
Chowdeck | | 0.0005
Swvl | | 0.0008
"""
ROWS1 = [
    ("airbnb", "это сервис жилья, а не такси или доставка", "a lodging service, not a ride or delivery app"),
    ("blablacar", "это сервис попутчиков, а не такси или доставка", "a carpooling service, not a ride or delivery app"),
    ("kfc", "это сеть ресторанов, а не приложение такси или доставки", "a restaurant chain, not a ride or delivery app"),
    ("mcdonalds", "это сеть ресторанов, а не приложение такси или доставки", "a restaurant chain, not a ride or delivery app"),
    ("google maps", "это карты, а не такси или доставка", "maps, not a ride or delivery app"),
    ("такси", "нужно назвать конкретное приложение", "taxi", "name a specific app"),
    ("доставка", "нужно назвать конкретное приложение", "delivery", "name a specific app"),
]

# ---------------- i16r2 AWS service ----------------
# Golden: en.wikipedia.org/wiki/Amazon_Mechanical_Turk (read 2026-12-31): "The name Mechanical Turk was inspired by an
# 18th-century chess-playing automaton of the same name"; "MTurk was launched in 2005."
R2 = """
S3 | simple storage service, amazon s3, aws s3, с3 | 0.25
EC2 | elastic compute cloud, amazon ec2, aws ec2, ec 2 | 0.2
Lambda | aws lambda, ламбда, лямбда | 0.12
RDS | relational database service, amazon rds | 0.07
DynamoDB | dynamo db, dynamo, динамо | 0.07
CloudFront | cloud front, клаудфронт | 0.03
CloudWatch | cloud watch, клаудвотч | 0.03
IAM | identity and access management | 0.04
VPC | virtual private cloud | 0.03
Route 53 | route53, роут 53 | 0.025
SQS | simple queue service, amazon sqs | 0.03
SNS | simple notification service, amazon sns | 0.025
EKS | elastic kubernetes service | 0.02
ECS | elastic container service | 0.025
Fargate | фаргейт | 0.012
Redshift | редшифт | 0.03
Athena | афина, атена | 0.02
Glue | | 0.02
Kinesis | кинезис | 0.015
EMR | elastic mapreduce | 0.012
SageMaker | sage maker, сейджмейкер | 0.03
Bedrock | | 0.015
CloudFormation | cloud formation | 0.02
Elastic Beanstalk | beanstalk | 0.01
API Gateway | api gw | 0.015
Cognito | | 0.01
ElastiCache | elasti cache | 0.012
Aurora | аврора | 0.02
Step Functions | stepfunctions | 0.01
EventBridge | event bridge, cloudwatch events | 0.008
CloudTrail | cloud trail | 0.008
KMS | key management service | 0.006
Secrets Manager | secretsmanager | 0.005
Systems Manager | ssm | 0.004
CodeBuild | code build | 0.004
CodePipeline | code pipeline | 0.004
CodeDeploy | code deploy | 0.003
CodeCommit | code commit | 0.003
Amplify | | 0.006
AppSync | app sync | 0.003
Lightsail | | 0.006
Glacier | глейшер | 0.01
EBS | elastic block store | 0.012
EFS | elastic file system | 0.008
FSx | | 0.002
Snowball | | 0.003
Snowmobile | | 0.002
Storage Gateway | | 0.002
Direct Connect | | 0.004
Transit Gateway | | 0.002
ELB | elastic load balancing, load balancer, alb, nlb | 0.01
Auto Scaling | autoscaling | 0.006
WAF | web application firewall | 0.006
Shield | | 0.003
GuardDuty | guard duty | 0.004
Inspector | | 0.002
Macie | | 0.001
AWS Config | config | 0.002
Organizations | | 0.002
Trusted Advisor | | 0.002
Rekognition | рекогниш | 0.01
Textract | | 0.004
Comprehend | | 0.004
Polly | полли | 0.004
Transcribe | | 0.004
Translate | | 0.003
Lex | | 0.003
Kendra | | 0.001
Personalize | | 0.002
Forecast | | 0.001
DeepRacer | deep racer | 0.002
Mechanical Turk | mturk, amazon mechanical turk, механический турок | 0.002
SimpleDB | simple db | 0.0008
QLDB | quantum ledger database | 0.0008
Neptune | нептун | 0.002
DocumentDB | document db | 0.002
Timestream | | 0.001
Keyspaces | | 0.0008
MemoryDB | memory db | 0.0008
QuickSight | quick sight | 0.004
Data Pipeline | | 0.001
Lake Formation | | 0.001
AWS Batch | batch | 0.004
Outposts | | 0.002
Ground Station | | 0.0008
RoboMaker | | 0.0008
IoT Core | aws iot | 0.006
Greengrass | | 0.002
Amazon Connect | connect | 0.003
Chime | | 0.002
WorkSpaces | | 0.003
AppStream | app stream | 0.0012
WorkDocs | | 0.0008
SES | simple email service | 0.012
Pinpoint | | 0.001
Amazon MQ | mq | 0.002
MSK | managed streaming for kafka | 0.003
X-Ray | xray | 0.002
Elastic Transcoder | | 0.001
MediaConvert | | 0.001
Cloud9 | cloud 9 | 0.002
CDK | cloud development kit | 0.004
SAM | serverless application model | 0.002
Braket | | 0.0008
GameLift | game lift | 0.001
Panorama | | 0.0005
"""
ROWS2 = [
    ("azure", "это облако Microsoft, а не сервис AWS", "a Microsoft cloud, not an AWS service"),
    ("gcp", "это облако Google, а не сервис AWS", "google cloud", "a Google cloud, not an AWS service"),
    ("firebase", "это сервис Google, а не AWS", "a Google service, not AWS"),
    ("heroku", "это другая платформа, а не сервис AWS", "another platform, not an AWS service"),
    ("docker", "это не сервис AWS", "not an AWS service"),
    ("kubernetes", "это проект, а не сервис AWS; сервис AWS называется EKS", "a project, not an AWS service; the AWS service is called EKS"),
    ("terraform", "это не сервис AWS", "not an AWS service"),
    ("cloudflare", "это другая компания, а не сервис AWS", "another company, not an AWS service"),
    ("aws", "нужен конкретный сервис", "amazon web services", "a specific service is needed"),
    ("сервис", "нужен конкретный сервис", "service", "a specific service is needed"),
]

# ---------------- i16r3 hyperparameter ----------------
# Golden: en.wikipedia.org/wiki/T-distributed_stochastic_neighbor_embedding (read 2026-12-31): perplexity is "a
# hand-chosen parameter of t-SNE", "can be interpreted as a smooth measure of the effective number of neighbors";
# "typical values are between 5 and 50"; "Laurens van der Maaten and Hinton proposed the t-distributed variant" (2008).
R3 = """
Learning rate | lr, скорость обучения, шаг обучения, eta, learning rate decay, коэффициент обучения | 0.25
Batch size | размер батча, размер пакета, batch, батч | 0.17
Epochs | number of epochs, количество эпох, число эпох, эпохи, epoch | 0.12
Dropout rate | dropout, дропаут, дропаут рейт, вероятность дропаута | 0.05
Number of layers | depth, глубина сети, количество слоёв, количество слоев, слои, layers | 0.045
Number of neurons | hidden units, hidden size, число нейронов, количество нейронов, нейроны, ширина слоя | 0.04
Regularization strength | regularization, регуляризация, lambda, alpha, l2, l1, коэффициент регуляризации | 0.04
Weight decay | затухание весов | 0.03
Momentum | момент, импульс | 0.02
Activation function | функция активации | 0.012
Optimizer | оптимизатор | 0.012
Kernel | ядро, svm kernel, тип ядра | 0.006
C | c параметр, параметр c, svm c, c parameter | 0.01
Gamma | гамма | 0.008
Number of trees | n_estimators, n estimators, число деревьев, количество деревьев | 0.02
Max depth | max_depth, максимальная глубина | 0.025
Min samples split | min_samples_split | 0.004
Min samples leaf | min_samples_leaf | 0.004
Max features | max_features | 0.004
Number of neighbors | k, k in knn, число соседей, количество соседей, n_neighbors | 0.03
Number of clusters | n_clusters, число кластеров, количество кластеров | 0.02
Learning rate schedule | lr schedule, scheduler, планировщик скорости обучения | 0.006
Warmup steps | warmup, learning rate warmup, прогрев | 0.003
Beta | beta1, beta2, адам бета | 0.004
Epsilon | adam epsilon | 0.004
Temperature | температура | 0.015
Top-k | top k, топ-k | 0.004
Top-p | top p, nucleus | 0.004
Context length | context window, context size, длина контекста | 0.003
Embedding dimension | embedding size, размерность эмбеддингов, размерность эмбеддинга | 0.006
Number of heads | attention heads, число голов, количество голов | 0.004
Kernel size | размер ядра, filter size | 0.006
Stride | шаг свёртки, страйд | 0.006
Padding | паддинг | 0.004
Pooling size | pool size | 0.002
Number of filters | filters, количество фильтров | 0.003
Gradient clipping | clip norm, клиппинг градиента | 0.004
Label smoothing | | 0.002
Patience | early stopping patience, early stopping | 0.004
Random seed | seed, random state, сид | 0.01
Loss function | функция потерь | 0.01
Weight initialization | initialization, инициализация весов, init | 0.005
Perplexity | перплексия, t-sne perplexity | 0.0015
Number of components | n_components, количество компонент | 0.004
Min child weight | min_child_weight | 0.002
Subsample | subsampling | 0.004
Colsample bytree | colsample_bytree | 0.002
Discount factor | discount, gamma rl | 0.004
Exploration rate | epsilon greedy, exploration | 0.003
Replay buffer size | | 0.001
Target update frequency | | 0.0008
Entropy coefficient | | 0.0008
Clip range | ppo clip | 0.0008
GAE lambda | gae | 0.0006
Number of iterations | max_iter, max iter, iterations | 0.01
Tolerance | tol | 0.003
Batch norm momentum | | 0.001
Beam width | beam size, beam search width | 0.003
Length penalty | | 0.0008
Repetition penalty | | 0.002
Max tokens | max length, max new tokens | 0.004
Bandwidth | | 0.002
Contamination | | 0.0008
Eps | dbscan eps, radius | 0.002
Min samples | min_samples | 0.003
Dimension reduction components | | 0.0005
"""
ROWS3 = [
    ("weights", "это параметры модели, которые обучаются, а не гиперпараметр", "weight", "learned model parameters, not a hyperparameter"),
    ("bias", "это обучаемый параметр, а не гиперпараметр", "a learned parameter, not a hyperparameter"),
    ("accuracy", "это метрика, а не гиперпараметр", "a metric, not a hyperparameter"),
    ("loss", "это значение потерь, а не гиперпараметр", "a loss value, not a hyperparameter"),
    ("gradient", "это вычисляемая величина, а не гиперпараметр", "a computed value, not a hyperparameter"),
    ("гиперпараметр", "нужно назвать конкретный", "hyperparameter", "name a specific one"),
    ("параметр", "нужно назвать конкретный гиперпараметр", "parameter", "name a specific hyperparameter"),
]

# ---------------- i16r4 A/B testing or hypothesis testing term ----------------
# Golden: en.wikipedia.org/wiki/Simpson%27s_paradox (read 2026-12-31): "Edward H. Simpson first described this
# phenomenon in a technical paper in 1951; the statisticians Karl Pearson (in 1899) and Udny Yule (in 1903) had
# mentioned similar effects earlier."
R4 = """
p-value | p value, pvalue, п-значение, пи-значение, p-значение, p значение, пи value | 0.25
Statistical significance | significance, значимость, статистическая значимость, статзначимость | 0.12
Confidence interval | ci, доверительный интервал | 0.1
Null hypothesis | h0, нулевая гипотеза, h_0 | 0.08
Alternative hypothesis | h1, альтернативная гипотеза, h_1 | 0.04
Type I error | type 1 error, ошибка первого рода, false positive, ложноположительный | 0.04
Type II error | type 2 error, ошибка второго рода, false negative, ложноотрицательный | 0.035
Statistical power | power, мощность, статистическая мощность, мощность теста | 0.05
Sample size | размер выборки, объем выборки, объём выборки | 0.05
Effect size | размер эффекта, cohen's d | 0.03
Minimum detectable effect | mde, минимальный детектируемый эффект, минимально детектируемый эффект | 0.03
Control group | контрольная группа, control | 0.04
Treatment group | тестовая группа, test group, treatment, variant group | 0.03
Conversion rate | cr, конверсия, conversion | 0.04
Significance level | alpha, альфа, уровень значимости | 0.04
Confidence level | уровень доверия | 0.012
Standard deviation | std, стандартное отклонение | 0.02
Variance | дисперсия | 0.015
Standard error | se, стандартная ошибка | 0.02
Randomization | рандомизация | 0.015
Bonferroni correction | bonferroni, поправка бонферрони, бонферрони | 0.012
Multiple comparisons problem | multiple testing, multiple comparisons, множественные сравнения, множественная проверка гипотез | 0.012
False discovery rate | fdr | 0.006
Peeking | peeking problem, подглядывание | 0.004
Novelty effect | эффект новизны | 0.005
Sample ratio mismatch | srm | 0.004
A/A test | aa test, a a test, аа тест, аа-тест | 0.01
Lift | аплифт | 0.01
CUPED | купед | 0.006
Uplift | uplift modeling | 0.004
Stratification | стратификация | 0.004
Bootstrap | бутстрэп, бутстрап | 0.006
Z-score | z score, z-значение, z значение | 0.006
Degrees of freedom | df, степени свободы | 0.004
One-tailed test | one-sided, односторонний | 0.004
Two-tailed test | two-sided, двусторонний | 0.004
Prior | априорное распределение, prior distribution | 0.002
Posterior | апостериорное распределение, posterior distribution | 0.002
Credible interval | | 0.002
Bayes factor | | 0.001
Expected loss | | 0.0008
Sequential testing | | 0.004
Multi-armed bandit | multi armed bandit, mab, бандит, многорукий бандит | 0.004
Holdout group | holdout, hold-out | 0.003
Guardrail metric | guardrail, guardrail metrics | 0.003
North star metric | north star | 0.002
Primary metric | основная метрика | 0.004
Hypothesis | гипотеза | 0.03
Variant | вариант | 0.02
Baseline | | 0.012
Test duration | длительность теста | 0.005
Traffic split | split, сплит | 0.004
Interaction effect | | 0.001
Simpson's paradox | simpson paradox, парадокс симпсона | 0.002
Winner's curse | | 0.001
Regression to the mean | регрессия к среднему | 0.002
Heterogeneous treatment effect | hte | 0.0012
Delta method | дельта-метод, delta-метод | 0.001
Pooled variance | | 0.0008
Critical value | критическое значение | 0.006
Rejection region | critical region, критическая область | 0.002
Test statistic | статистика критерия | 0.005
P-hacking | p hacking, p-хакинг | 0.01
HARKing | | 0.0008
Family-wise error rate | fwer | 0.003
Holm-Bonferroni | holm | 0.0012
Benjamini-Hochberg | benjamini hochberg, бенджамини-хохберг | 0.003
Sidak correction | šidák correction | 0.0006
Intention to treat | itt | 0.0008
Randomization unit | | 0.001
SUTVA | | 0.0006
Network effects | interference | 0.001
Cannibalization | каннибализация | 0.0008
Ramp-up | ramp up | 0.0008
"""
ROWS4 = [
    ("t-test", "это название критерия, а не термин", "t test", "the name of a test, not a term"),
    ("chi-square", "это название критерия, а не термин", "chi square", "the name of a test, not a term"),
    ("anova", "это название метода, а не термин", "the name of a method, not a term"),
    ("mann-whitney", "это название критерия, а не термин", "mann whitney", "the name of a test, not a term"),
    ("z-test", "это название критерия, а не термин", "z test", "the name of a test, not a term"),
    ("kolmogorov-smirnov", "это название критерия, а не термин", "kolmogorov smirnov", "the name of a test, not a term"),
    ("a/b test", "это сам метод, а не термин из него", "ab test", "the method itself, not a term from it"),
    ("термин", "нужно назвать конкретный термин", "term", "name a specific term"),
]

# ---------------- i16r5 CSS property ----------------
# Golden: developer.mozilla.org/en-US/docs/Web/CSS/zoom (read 2026-12-31): "The zoom CSS property can be used to
# control the magnification level of an element. transform: scale() can be used as an alternative to this property."
# / "In contrast, an element scaled using scale() will not cause layout recalculation or move other elements on the
# page."
R5 = """
color | цвет | 0.2
margin | маржин, внешний отступ, внешние отступы | 0.17
padding | паддинг, внутренний отступ, внутренние отступы | 0.14
display | дисплей | 0.1
background | фон, бэкграунд | 0.08
width | ширина | 0.07
height | высота | 0.06
font-size | font size, размер шрифта | 0.06
border | бордер, рамка | 0.06
position | позиция | 0.05
flex | флекс | 0.04
float | флоат | 0.04
font-family | font family, шрифт | 0.03
text-align | text align, выравнивание текста | 0.04
z-index | z index, зэд индекс | 0.03
opacity | прозрачность, опасити | 0.025
overflow | оверфлоу | 0.025
grid | грид | 0.025
transform | трансформ | 0.02
transition | транзишн, переход | 0.02
cursor | курсор | 0.015
background-color | background color, цвет фона | 0.04
font-weight | font weight | 0.02
line-height | line height, межстрочный интервал | 0.015
box-shadow | box shadow, тень | 0.02
border-radius | border radius, скругление | 0.025
animation | анимация | 0.012
content | | 0.006
visibility | | 0.01
justify-content | justify content | 0.012
align-items | align items | 0.012
flex-direction | flex direction | 0.01
gap | | 0.008
top | | 0.008
left | | 0.008
right | | 0.006
bottom | | 0.006
max-width | max width | 0.01
min-height | min height | 0.008
box-sizing | box sizing | 0.01
text-decoration | text decoration | 0.01
letter-spacing | letter spacing | 0.006
white-space | white space | 0.005
word-break | word break | 0.004
text-transform | text transform | 0.006
list-style | list style | 0.006
outline | | 0.005
filter | | 0.006
backdrop-filter | backdrop filter | 0.004
clip-path | clip path | 0.004
mix-blend-mode | mix blend mode | 0.003
object-fit | object fit | 0.005
aspect-ratio | aspect ratio | 0.004
pointer-events | pointer events | 0.004
user-select | user select | 0.003
resize | | 0.002
appearance | | 0.002
will-change | will change | 0.002
scroll-behavior | scroll behavior | 0.003
scroll-snap-type | scroll snap type | 0.0012
grid-template-columns | grid template columns | 0.008
grid-area | grid area | 0.003
order | | 0.003
flex-wrap | flex wrap | 0.004
flex-grow | flex grow | 0.004
flex-shrink | flex shrink | 0.0015
flex-basis | flex basis | 0.002
align-self | align self | 0.002
place-items | place items | 0.0015
writing-mode | writing mode | 0.0012
direction | | 0.002
unicode-bidi | unicode bidi | 0.0006
text-shadow | text shadow | 0.008
text-overflow | text overflow | 0.005
text-indent | text indent | 0.002
vertical-align | vertical align | 0.008
border-collapse | border collapse | 0.002
caption-side | caption side | 0.0005
table-layout | table layout | 0.001
empty-cells | empty cells | 0.0005
quotes | | 0.0008
counter-increment | counter increment | 0.001
counter-reset | counter reset | 0.001
orphans | | 0.0006
widows | | 0.0006
page-break-after | page break after | 0.0008
azimuth | | 0.0004
speak | | 0.0004
zoom | зум | 0.002
font-variant | font variant | 0.0012
font-style | font style | 0.01
font-stretch | font stretch | 0.0012
caret-color | caret color | 0.002
accent-color | accent color | 0.0015
tab-size | tab size | 0.0008
hyphens | | 0.0012
all | | 0.0012
isolation | | 0.0008
contain | | 0.0008
perspective | | 0.003
backface-visibility | backface visibility | 0.001
inset | | 0.002
margin-block | margin block | 0.001
overscroll-behavior | overscroll behavior | 0.001
touch-action | touch action | 0.001
clear | | 0.005
"""
ROWS5 = [
    ("hover", "это псевдокласс, а не свойство", "a pseudo-class, not a property"),
    ("flexbox", "это модуль раскладки, а не отдельное свойство", "a layout module, not a single property"),
    ("@media", "это правило, а не свойство", "media", "a rule, not a property"),
    ("class", "это атрибут HTML, а не свойство CSS", "an HTML attribute, not a CSS property"),
    ("href", "это атрибут HTML, а не свойство CSS", "an HTML attribute, not a CSS property"),
    ("свойство", "нужно назвать конкретное свойство", "property", "name a specific property"),
]

# ---------------- i16r6 mobile phone model before 2010 ----------------
# Golden: en.wikipedia.org/wiki/IBM_Simon (read 2026-12-31): "it has retrospectively been referred to as the first
# true smartphone"; "IBM debuted a prototype device, code named "Sweetspot", on November 16, 1992"; distributed in the
# US "between August 1994 and February 1995"; "initially offered ... for US$899".
R6 = """
Nokia 3310 | 3310, нокиа 3310, нокия 3310 | 0.25
iPhone 2G | iphone, iphone 1, iphone first generation, original iphone, первый айфон, айфон, iphone 2007 | 0.1
Nokia 1100 | 1100, нокиа 1100, нокия 1100 | 0.09
Motorola RAZR V3 | razr, v3, motorola razr, моторола razr, моторола рейзр, motorola v3, рейзр | 0.07
Nokia N95 | n95, нокиа n95 | 0.05
Nokia 3210 | 3210 | 0.03
Nokia 8210 | 8210 | 0.025
Nokia 5110 | 5110 | 0.02
Nokia 6310 | 6310, nokia 6310i, 6310i | 0.02
Nokia 6600 | 6600 | 0.015
Nokia N73 | n73 | 0.01
Nokia N70 | n70 | 0.008
Nokia N-Gage | ngage, n gage, nokia ngage | 0.012
Nokia 7110 | 7110 | 0.003
Nokia 8110 | 8110, banana phone, банан | 0.012
Nokia 9000 Communicator | 9000, nokia communicator, nokia 9000 | 0.006
Nokia 2110 | 2110 | 0.002
Nokia 1600 | 1600 | 0.005
Nokia 6230 | 6230, nokia 6230i | 0.008
Nokia E71 | e71 | 0.008
Nokia 5800 XpressMusic | 5800, nokia 5800 | 0.01
Nokia N900 | n900 | 0.006
Nokia 6100 | 6100 | 0.006
Nokia 7650 | 7650 | 0.002
Nokia 3510i | 3510i, 3510 | 0.004
Nokia 3410 | 3410 | 0.004
Nokia 1110 | 1110 | 0.006
Nokia 6110 | 6110 | 0.004
Nokia 2600 | 2600 | 0.003
Nokia 1011 | 1011 | 0.001
Nokia 6300 | 6300 | 0.006
Nokia 8800 | 8800 | 0.003
Nokia 6500 Classic | 6500 | 0.003
Nokia N97 | n97 | 0.004
Nokia N96 | n96 | 0.003
Nokia 5310 XpressMusic | 5310 | 0.004
Nokia 6280 | 6280 | 0.002
Nokia 7210 | 7210 | 0.002
Nokia 9210 Communicator | 9210 | 0.002
iPhone 3G | iphone 3 | 0.04
iPhone 3GS | 3gs, iphone 3 gs | 0.03
Siemens S65 | s65 | 0.01
Siemens C35 | c35 | 0.003
Siemens A52 | a52 | 0.003
Siemens ME45 | me45 | 0.002
Siemens S10 | s10 | 0.0008
Siemens SL45 | sl45 | 0.001
Sony Ericsson K750i | k750i, k750 | 0.02
Sony Ericsson W800i | w800i, w800 | 0.015
Sony Ericsson T610 | t610 | 0.004
Sony Ericsson T68i | t68i, t68 | 0.004
Sony Ericsson K800i | k800i, k800 | 0.01
Sony Ericsson W810i | w810i, w810 | 0.005
Sony Ericsson P990i | p990i, p990 | 0.003
Sony Ericsson P910i | p910i, p910 | 0.003
Sony Ericsson T630 | t630 | 0.0015
Sony Ericsson T39 | t39 | 0.0008
Sony Ericsson Xperia X1 | xperia x1 | 0.003
Motorola DynaTAC 8000X | dynatac, motorola dynatac, dynatac 8000x, кирпич | 0.02
Motorola StarTAC | startac, стартак | 0.015
Motorola MicroTAC | microtac | 0.003
Motorola PEBL | pebl | 0.002
Motorola ROKR E1 | rokr, rokr e1 | 0.0015
Motorola Droid | droid, моторола дроид | 0.004
BlackBerry 850 | blackberry 850 | 0.002
BlackBerry Pearl | pearl, blackberry pearl 8100, 8100 | 0.004
BlackBerry Bold 9000 | bold 9000, blackberry bold | 0.005
BlackBerry Curve 8300 | curve 8300, blackberry curve | 0.004
BlackBerry Storm | storm | 0.002
Palm Treo 650 | treo 650, palm treo, treo | 0.003
Palm Pre | pre | 0.004
Palm Centro | centro | 0.001
HTC Dream | t-mobile g1, g1, htc g1 | 0.01
HTC Hero | | 0.003
HTC Magic | | 0.001
HTC Touch Diamond | touch diamond | 0.003
HTC Touch | | 0.002
Samsung SGH-D800 | d800, sgh d800 | 0.002
Samsung SGH-E250 | e250, sgh e250 | 0.004
Samsung Galaxy i7500 | galaxy i7500, i7500, первый galaxy | 0.002
Samsung Omnia | omnia | 0.003
Samsung Star | | 0.002
LG Chocolate | lg vx8500, chocolate | 0.002
LG Prada | prada phone, lg ke850 | 0.004
LG KG800 | kg800 | 0.0012
LG Shine | lg ke970 | 0.0008
IBM Simon | ibm simon personal communicator, simon, ibm simon personal communicator | 0.0015
Ericsson R380 | r380 | 0.001
Ericsson T28 | t28 | 0.0015
T-Mobile Sidekick | sidekick, danger hiptop, hiptop | 0.004
Philips Xenium | xenium | 0.002
Vertu Signature | vertu | 0.002
Benefon Esc | benefon | 0.0006
Alcatel One Touch Easy | one touch easy | 0.002
Sagem MY X-5 | my x5 | 0.0008
Sendo X | | 0.0008
"""
ROWS6 = [
    ("iphone 4", "эта модель вышла в 2010 году, не раньше", "this model came out in 2010, not before"),
    ("iphone 5", "эта модель вышла после 2010 года", "this model came out after 2010"),
    ("galaxy s", "эта модель вышла в 2010 году", "this model came out in 2010"),
    ("nokia lumia", "эта линейка вышла после 2010 года", "this line came out after 2010"),
    ("htc desire", "эта модель вышла в 2010 году", "this model came out in 2010"),
    ("nokia n8", "эта модель вышла в 2010 году", "this model came out in 2010"),
    ("pixel", "эта линейка вышла после 2010 года", "this line came out after 2010"),
    ("nokia", "нужна конкретная модель", "a specific model is needed"),
    ("телефон", "нужна конкретная модель", "phone", "a specific model is needed"),
]

# ---------------- i16r7 famous hacker or hacker group ----------------
# Golden: en.wikipedia.org/wiki/Kevin_Poulsen (read 2026-12-31): on June 1, 1990 "Poulsen took over all of the
# telephone lines for Los Angeles radio station KIIS-FM"; the scheme made him the 102nd caller and won a Porsche
# 944 S2 (from the rest of the sentence as returned by the page summary).
R7 = """
Kevin Mitnick | митник, кевин митник, mitnick | 0.25
Anonymous | анонимус, анонимы, анонимусы | 0.15
LulzSec | lulz security, лулзсек | 0.025
Lazarus Group | lazarus, лазарус, лазарь | 0.03
Fancy Bear | apt28, фэнси беар, фанси беар, sofacy | 0.025
Cozy Bear | apt29, кози беар, the dukes | 0.015
Julian Assange | ассанж, джулиан ассанж, assange | 0.02
Lizard Squad | лизард сквад | 0.012
Sandworm | сэндворм, sandworm team | 0.012
Shadow Brokers | the shadow brokers, шэдоу брокерс | 0.01
Aaron Swartz | аарон шварц, шварц | 0.01
Adrian Lamo | адриан ламо, ламо | 0.01
Gary McKinnon | гари маккиннон, маккиннон, solo | 0.012
Kevin Poulsen | кевин поулсен, поулсен, dark dante | 0.002
Albert Gonzalez | альберт гонсалес | 0.003
Jonathan James | c0mrade, джонатан джеймс | 0.003
Robert Tappan Morris | морис, роберт моррис, robert morris, моррис | 0.012
Vladimir Levin | владимир левин, левин | 0.008
Kim Dotcom | ким дотком, дотком | 0.006
George Hotz | geohot, джордж хотц, хотц, джорджхотц | 0.012
Mudge | peiter zatko, мадж | 0.002
Dan Kaminsky | дэн камински | 0.004
Charlie Miller | чарли миллер | 0.002
Tsutomu Shimomura | симомура | 0.004
Marcus Hutchins | malwaretech, маркус хатчинс | 0.006
Mafiaboy | michael calce, майкл калс, мафиабой | 0.006
John Draper | captain crunch, капитан кранч, джон дрейпер | 0.008
Chaos Computer Club | ccc, клуб хаос | 0.01
Cult of the Dead Cow | cdc, cult of dead cow | 0.004
Legion of Doom | lod, легион судьбы | 0.004
Masters of Deception | mod | 0.003
L0pht | lopht, l0pht heavy industries | 0.002
Lapsus$ | lapsus, лапсус | 0.005
REvil | sodinokibi, ревил | 0.004
Conti | конти | 0.004
DarkSide | дарксайд | 0.004
LockBit | локбит | 0.005
Killnet | киллнет | 0.01
Syrian Electronic Army | sea, сирийская электронная армия | 0.004
Guccifer 2.0 | guccifer2, гуччифер 2.0, гуччифер | 0.004
Guccifer | marcel lazar | 0.003
Cyber Berkut | киберберкут, кибер беркут | 0.001
Hacking Team | | 0.002
APT1 | comment crew, apt 1 | 0.002
Turla | снейк, venomous bear | 0.0015
Carbanak | карбанак, anunak | 0.002
FIN7 | fin 7 | 0.002
Evil Corp | ивил корп | 0.003
Wizard Spider | | 0.0008
Scattered Spider | | 0.004
ShinyHunters | shiny hunters | 0.002
Anonymous Sudan | | 0.001
Evgeniy Bogachev | богачев, евгений богачев, lucky12345 | 0.004
Alexey Belan | белан, алексей белан | 0.0015
Maksim Yakubets | якубец, максим якубец | 0.002
Phineas Fisher | | 0.002
The Mentor | loyd blankenship, ллойд бланкеншип | 0.002
Emmanuel Goldstein | eric corley, эммануэль голдстайн | 0.001
Dark Tangent | jeff moss, джефф мосс | 0.001
Curador | raphael gray | 0.0006
Lauri Love | | 0.0008
Kayla | ryan ackroyd | 0.0006
Sabu | hector monsegur, гектор монсегюр | 0.004
Jeremy Hammond | | 0.003
Topiary | jake davis | 0.0008
Barrett Brown | | 0.0008
weev | andrew auernheimer, ауэрнхаймер | 0.0015
Joanna Rutkowska | жоанна рутковска | 0.001
Samy Kamkar | сами камкар, samy | 0.003
Phiber Optik | mark abene | 0.001
Captain Zap | ian murphy | 0.0008
Cult of the Dead Cow Ninja | | 0.0004
"""
ROWS7 = [
    ("edward snowden", "это разоблачитель, а не хакер", "snowden", "a whistleblower, not a hacker"),
    ("neo", "это вымышленный персонаж, а не реальный человек", "a fictional character, not a real person"),
    ("elliot alderson", "это вымышленный персонаж, а не реальный человек", "a fictional character, not a real person"),
    ("bill gates", "это не хакер", "not a hacker"),
    ("mark zuckerberg", "это не хакер", "not a hacker"),
    ("хакер", "нужен конкретный человек или группа", "hacker", "a specific person or group is needed"),
    ("группировка", "нужна конкретная группа", "group", "a specific group is needed"),
]

rare = [
    P("i16r1", "Назовите приложение такси или доставки еды", "Любой страны, как Uber",
      "Name a ride-hailing or food delivery app", "Any country, like Uber",
      ["приложение", "сервис", "такси", "доставка", "доставка еды"], ["app", "service", "taxi", "delivery", "food delivery", "ride-hailing", "the", "a"], fill(R1), ROWS1,
      "Засчитывать приложения и сервисы вызова такси и доставки еды любой страны, в том числе закрытые и объединённые (Beat, Seamless). Uber и Uber Eats считаются разными ответами, Яндекс Go и Яндекс Такси считаются одним. Сервисы жилья, попутчиков, сети ресторанов и общие слова не засчитывать.",
      "Count apps and services for ordering a taxi or food delivery from any country, including closed and merged ones (Beat, Seamless). Uber and Uber Eats are different answers, Yandex Go and Yandex Taxi are one. Lodging services, carpooling, restaurant chains and general words do not count.",
      ("Careem", "этот сервис вызова такси из Дубая в январе 2020 года купил Uber за 3,1 миллиарда долларов",
       "this ride-hailing service from Dubai was acquired by Uber in January 2020 for 3.1 billion dollars")),
    P("i16r2", "Назовите сервис Amazon Web Services (AWS)", "Как S3 или Lambda",
      "Name an Amazon Web Services (AWS) service", "Like S3 or Lambda",
      ["сервис", "сервис aws", "aws", "amazon"], ["service", "aws service", "aws", "amazon", "the", "a"], fill(R2), ROWS2,
      "Засчитывать сервисы AWS: вычисления, хранение, базы данных, сети, безопасность, аналитику, машинное обучение и инструменты разработки. Полное и короткое названия (Elastic Compute Cloud и EC2) считаются одним ответом, а Aurora и RDS считаются разными. Сервисы других облаков (Azure, Google Cloud), сторонние продукты и общие слова не засчитывать.",
      "Count AWS services: compute, storage, databases, networking, security, analytics, machine learning and developer tools. A full and a short name (Elastic Compute Cloud and EC2) are one answer, while Aurora and RDS are different. Services of other clouds (Azure, Google Cloud), third-party products and general words do not count.",
      ("Mechanical Turk", "платформа микрозадач для людей запущена в 2005 году, а название взято у шахматного автомата XVIII века «Механический турок»",
       "this marketplace of human micro-tasks launched in 2005 and is named after the 18th-century chess-playing automaton known as the Mechanical Turk")),
    P("i16r3", "Назовите гиперпараметр модели машинного обучения", "Как скорость обучения (learning rate)",
      "Name a hyperparameter of a machine learning model", "Like learning rate",
      ["гиперпараметр", "параметр", "параметр модели"], ["hyperparameter", "parameter", "the", "a"], fill(R3), ROWS3,
      "Засчитывать гиперпараметры, которые задают до обучения: скорость обучения, размер батча, число эпох, глубина и ширина сети, регуляризация, параметры деревьев, ядер, генерации текста и обучения с подкреплением. Один гиперпараметр под разными названиями (lr и learning rate) считается одним ответом. Обучаемые параметры (веса, смещение), метрики и общие слова не засчитывать.",
      "Count hyperparameters that are set before training: learning rate, batch size, number of epochs, network depth and width, regularization, parameters of trees, kernels, text generation and reinforcement learning. One hyperparameter under several names (lr and learning rate) is one answer. Learned parameters (weights, bias), metrics and general words do not count.",
      ("Perplexity", "эту настройку задают вручную в алгоритме t-SNE, она показывает эффективное число соседей у точки, а типичные значения лежат между 5 и 50",
       "this setting is chosen by hand in the t-SNE algorithm, it reflects the effective number of neighbours of a point, and typical values lie between 5 and 50")),
    P("i16r4", "Назовите термин из A/B-тестирования или проверки гипотез", "Как p-value; не название критерия",
      "Name a term from A/B testing or hypothesis testing", "Like p-value; not a test name",
      ["термин", "понятие"], ["term", "concept", "the", "a"], fill(R4), ROWS4,
      "Засчитывать термины из A/B-тестирования и статистической проверки гипотез (p-value, доверительный интервал, мощность, MDE, CUPED, поправка Бонферрони). Названия самих критериев (t-тест, хи-квадрат, ANOVA), сам A/B-тест и общие слова не засчитывать. Термины на русском и английском засчитываются одинаково.",
      "Count terms from A/B testing and statistical hypothesis testing (p-value, confidence interval, power, MDE, CUPED, Bonferroni correction). Names of the tests themselves (t-test, chi-square, ANOVA), the A/B test itself and general words do not count. Terms in Russian and English count the same.",
      ("Simpson's paradox", "эффект впервые описал Эдвард Симпсон в 1951 году, но похожее замечали ещё Карл Пирсон в 1899-м и Юдни Юл в 1903-м: тренд в группах может исчезнуть или развернуться в сумме",
       "Edward Simpson first described the effect in 1951, but Karl Pearson in 1899 and Udny Yule in 1903 had noticed similar effects: a trend inside groups can vanish or reverse in the total")),
    P("i16r5", "Назовите свойство CSS", "Как color или margin",
      "Name a CSS property", "Like color or margin",
      ["свойство", "css", "свойство css"], ["property", "css property", "css", "the", "a"], fill(R5), ROWS5,
      "Засчитывать свойства CSS, в том числе устаревшие и нестандартные (zoom, azimuth). Написание через дефис и через пробел считается одинаковым (font-size и font size). Псевдоклассы, правила (@media), атрибуты HTML, названия модулей (Flexbox) и общие слова не засчитывать.",
      "Count CSS properties, including obsolete and non-standard ones (zoom, azimuth). Spelling with a hyphen or with a space is the same (font-size and font size). Pseudo-classes, rules (@media), HTML attributes, module names (Flexbox) and general words do not count.",
      ("zoom", "это свойство масштабирует элемент и при этом влияет на раскладку страницы, тогда как transform: scale() не сдвигает соседние элементы",
       "this property scales an element and affects the page layout, whereas transform: scale() does not move other elements")),
    P("i16r6", "Назовите модель мобильного телефона, вышедшую до 2010 года", "Конкретная модель, как Nokia 3310",
      "Name a mobile phone model released before 2010", "A specific model, like Nokia 3310",
      ["телефон", "модель", "мобильный телефон"], ["phone", "model", "mobile phone", "the", "a"], fill(R6), ROWS6,
      "Засчитывать конкретные модели мобильных телефонов и смартфонов, выпущенные до 2010 года (Nokia 3310, первый iPhone, Motorola RAZR V3, BlackBerry Bold). Достаточно номера модели (3310). Просто «iPhone» засчитывается как первый iPhone, а iPhone 3G и 3GS считаются отдельными моделями. Модели 2010 года и позже, бренд без модели и общие слова не засчитывать.",
      "Count specific mobile phone and smartphone models released before 2010 (Nokia 3310, the first iPhone, Motorola RAZR V3, BlackBerry Bold). The model number alone (3310) is enough. Plain iPhone counts as the first iPhone, while iPhone 3G and 3GS are separate models. Models from 2010 or later, a brand without a model and general words do not count.",
      ("IBM Simon", "этот аппарат с сенсорным экраном показали в 1992 году, а продавали с августа 1994 года по цене 899 долларов; его задним числом называют первым настоящим смартфоном",
       "this touchscreen device was shown in 1992 and sold from August 1994 at 899 dollars; it is retrospectively called the first true smartphone")),
    P("i16r7", "Назовите известного хакера или хакерскую группировку", "Настоящих людей или группы, по любую сторону закона",
      "Name a famous hacker or hacker group", "Real people or groups, any side of the law",
      ["хакер", "хакерская группировка", "группировка", "группа"], ["hacker", "hacker group", "group", "the", "a"], fill(R7), ROWS7,
      "Засчитывать реальных хакеров и хакерские группы по любую сторону закона: исследователей безопасности, хактивистов, преступников и государственные группы (Kevin Mitnick, Anonymous, Lazarus Group). Достаточно фамилии или известного ника. Вымышленных персонажей, разоблачителей и общие слова не засчитывать.",
      "Count real hackers and hacker groups on any side of the law: security researchers, hacktivists, criminals and state-linked groups (Kevin Mitnick, Anonymous, Lazarus Group). A surname or well-known handle is enough. Fictional characters, whistleblowers and general words do not count.",
      ("Kevin Poulsen", "1 июня 1990 года он захватил все телефонные линии лос-анджелесской радиостанции KIIS-FM, чтобы стать 102-м звонившим, и выиграл Porsche 944 S2",
       "on 1 June 1990 he took over all the phone lines of the Los Angeles radio station KIIS-FM to be the 102nd caller, and won a Porsche 944 S2")),
]

write_day(16, rare, OUT, EN_OUT, "gen_it_day16.py")
