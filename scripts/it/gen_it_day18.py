"""Generate content/it/days/day18.json and content/it/en/day18_en.txt (IT Edition day 18 = 2027-01-18).

Usage (from the project folder):
    python scripts/it/gen_it_day18.py content/it/days/day18.json content/it/en/day18_en.txt
    python scripts/add_en.py content/it/days/day18.json content/it/en/day18_en.txt
    python scripts/it/verify_it_day.py content/it/days/day18.json

Prompts: content/it/candidates_days7-30.json, ids i18r1..i18r7 (r8x spares skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases.
Shares are eyeball estimates (unverified), as in the main game. Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402
from it_util_d18_21 import tune  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i18r1 gamer slang ----------------
# Golden: en.wikipedia.org/wiki/Zerg_rush (read 2026-12-31): "In April 2012, Google added an interactive Easter egg
# triggered by searching for 'Zerg rush'": letter O characters attack the search results and can be clicked away.
# The tactic is named after the Zerg faction of StarCraft (1998).
R1 = """
Нуб | noob, нубас, ноуб, newbie, n00b, нубик | 0.19 | Noob | newbie, n00b
Нерф | nerf, нерфить, нерфнули | 0.09 | Nerf | nerfed
Бафф | buff, баф | 0.04 | Buff | buffed
GG | гг, good game, гэгэ | 0.04 | GG | good game
AFK | афк, away from keyboard | 0.025 | AFK | away from keyboard
Лаг | lag, лагать, лагает | 0.035 | Lag | laggy
Имба | imba, имбалансный, imbalanced | 0.04 | Imba | op, overpowered
Фраг | frag, фрагать | 0.015 | Frag |
Лут | loot, лутать | 0.02 | Loot | looting
Гринд | grind, гриндить | 0.02 | Grind | grinding
Ганк | gank, ганкать | 0.012 | Gank | ganking
Рашить | rush, раш | 0.012 | Rush |
Кемпер | camper, кемперить, camping, кемп | 0.012 | Camper | camping, camp
Смурф | smurf, смурфить | 0.007 | Smurf |
Фид | feed, фидить, feeder, фидер | 0.01 | Feed | feeder, feeding
Керри | carry, кэрри | 0.007 | Carry |
Танк | tank | 0.006 | Tank |
Хилер | healer, хил, heal, хиллер | 0.006 | Healer | heal
ДПС | dps, дамаг, damage per second | 0.004 | DPS | damage per second
Агро | aggro, агрить | 0.007 | Aggro | agro
Моб | mob, мобы | 0.007 | Mob |
Респаун | respawn, респ, респаун, респавн | 0.01 | Respawn |
Спаун | spawn, спавн | 0.004 | Spawn |
Овнить | pwn, pwned, пвн, пвнить | 0.006 | Pwn | pwned, owned
Рейджквит | rage quit, ragequit, рейдж квит | 0.005 | Rage quit | ragequit
Токсик | toxic, токсичный | 0.008 | Toxic |
Тролль | troll, троллить, троллинг | 0.006 | Troll | trolling
Мета | meta, метагейм, metagame | 0.012 | Meta | metagame
Клатч | clutch, клач | 0.006 | Clutch |
Хедшот | headshot, хэдшот, хед шот | 0.012 | Headshot | head shot
Валлхак | wallhack, wh, вх | 0.006 | Wallhack | wh
Аимбот | aimbot, аим, aim bot, аимбот | 0.008 | Aimbot | aim bot
Хитбокс | hitbox, хит бокс | 0.003 | Hitbox | hit box
Пинг | ping | 0.01 | Ping |
Скилл | skill, скиллы | 0.004 | Skill |
Фарм | farm, фармить, фарминг, farming | 0.02 | Farm | farming
Крит | crit, critical, критовать | 0.006 | Crit | critical hit
Дроп | drop, дропнуть | 0.006 | Drop |
Рейд | raid, рэйд | 0.006 | Raid |
НПС | npc, нпц, non player character | 0.005 | NPC | non player character
РНГ | rng, рандом, random number generator | 0.006 | RNG | random number generator
Pay to win | p2w, пэйтувин, плати чтобы побеждать | 0.004 | Pay to win | p2w
Спидран | speedrun, спидраннинг, speedrunning | 0.006 | Speedrun | speedrunning
Глитч | glitch, глич | 0.005 | Glitch |
Эксплойт | exploit, эксплоит | 0.003 | Exploit |
Комбо | combo | 0.003 | Combo |
Билд | build | 0.004 | Build |
Скин | skin | 0.004 | Skin |
Лутбокс | lootbox, loot box, лут бокс | 0.003 | Lootbox | loot box
Стрейф | strafe, стрейфиться | 0.002 | Strafe | strafing
Саппорт | support, сап | 0.004 | Support |
Лайн | lane, лайнинг | 0.002 | Lane |
Крип | creep, крипы | 0.003 | Creep |
Ласт хит | last hit, ластхит, ластхитить | 0.002 | Last hit | lasthit
Ульт | ult, ультимейт, ultimate, ультанул | 0.005 | Ult | ultimate
Кулдаун | cooldown, кд, cd | 0.004 | Cooldown | cd
Баннихоп | bunny hop, bhop, бхоп, банихоп | 0.002 | Bunny hop | bhop, bunnyhop
Тиббэг | teabag, ти бэг, tbag, тибег | 0.0015 | Teabag | tbag, t-bag
Тильт | tilt, затильтовать | 0.004 | Tilt | tilted
Кайтинг | kiting, кайт, kite, кайтить | 0.003 | Kiting | kite
Чизить | cheese, чиз | 0.002 | Cheese | cheesing
Рубербендинг | rubber banding, rubberbanding, резиновая лента | 0.0008 | Rubber banding | rubberbanding
Каппа | kappa, kappa twitch | 0.002 | Kappa |
Поггерс | pog, poggers, пог, pogchamp | 0.003 | Poggers | pog, pogchamp
Скрабы | scrub, скраб | 0.0015 | Scrub |
Новичок | newb | 0.0006 | Newb |
Хардкор | hardcore, хардкорный | 0.003 | Hardcore |
Казуал | casual, казуальный | 0.003 | Casual |
Донатер | donator, донат, донатить | 0.002 | Donator |
Босс | boss | 0.003 | Boss |
Квест | quest | 0.003 | Quest |
Лвл | lvl, level up, левел ап, левелап | 0.004 | Lvl | level up, levelling
Zerg rush | зерг раш, зерг-раш, зерграш, zerg, зергов | 0.0015 | Zerg rush | zergling rush
"""
ROWS1 = [
    ("игра", "это не сленг, а само название занятия", "game", "not slang, just the name of the activity"),
    ("геймер", "это название игрока, а не слово из его сленга", "gamer", "a name for the player, not a slang word"),
    ("стрим", "это общее слово про трансляции, а не геймерский сленг", "stream", "a general word for broadcasts, not gamer slang"),
    ("играть", "это обычный глагол, а не сленг", "play", "an ordinary verb, not slang"),
    ("слово", "нужно назвать конкретное слово", "word", "name a specific word"),
    ("сленг", "нужно назвать конкретное слово", "slang", "name a specific word"),
]

# ---------------- i18r2 -ware ----------------
# Golden: en.wikipedia.org/wiki/Beerware (read 2026-12-31): "Beerware is a tongue-in-cheek software license with
# permissive terms"; written by Poul-Henning Kamp: "If we meet some day, and you think this stuff is worth it, you can
# buy me a beer in return."
R2 = """
Malware | малварь, малвер, вредоносное по, вредоносная программа | 0.2 | Malware | malicious software
Software | софт, софтвер, по, программное обеспечение | 0.17 | Software | soft
Hardware | хардвер, железо, хард, аппаратное обеспечение | 0.12 | Hardware | hard
Firmware | фирмварь, прошивка, фирмвер | 0.07 | Firmware |
Shareware | шареварь, шаруварь, условно бесплатное по | 0.04 | Shareware |
Freeware | фриварь, бесплатное по | 0.04 | Freeware |
Spyware | шпионское по, спайвер, шпионская программа | 0.035 | Spyware |
Ransomware | рэнсомварь, вымогатель, вымогатель шифровальщик, ransom ware | 0.03 | Ransomware | ransom
Adware | рекламное по, эдвер, adware ad | 0.025 | Adware |
Middleware | миддлвар, мидлвар, промежуточное по | 0.025 | Middleware | middle ware
Vaporware | вейпорвар, воздушное по | 0.012 | Vaporware | vapourware
Abandonware | заброшенное по, эбандонвар, abandoned ware | 0.012 | Abandonware | abandoned ware
Wetware | ветвар, мокрое по | 0.01 | Wetware |
Groupware | групвар, групповое по | 0.007 | Groupware |
Scareware | скейрвар, пугающее по | 0.007 | Scareware |
Crimeware | краймвар | 0.004 | Crimeware |
Stalkerware | сталкервар, сталкер ware | 0.004 | Stalkerware |
Nagware | нагвар, надоедливое по | 0.004 | Nagware |
Bloatware | блоатвар, раздутое по | 0.007 | Bloatware | bloat ware
Crapware | крэпвар | 0.003 | Crapware |
Shovelware | шовелвар | 0.002 | Shovelware |
Trialware | триалвар, пробное по | 0.004 | Trialware | trial ware
Donationware | донатвар, donation ware | 0.002 | Donationware |
Careware | кэйрвар | 0.0012 | Careware | charityware
Postcardware | кардвар, cardware, открыточное по | 0.0008 | Postcardware | cardware
Beerware | бирвар, пивное по, beer ware | 0.0015 | Beerware | beer ware
Liveware | лайвварь, liveware human | 0.0015 | Liveware |
Courseware | курсвар | 0.002 | Courseware |
Cloudware | клаудвар | 0.0008 | Cloudware |
Rogueware | рогвар | 0.0006 | Rogueware | rogue ware
Netware | нетвар, novell netware, нетвер | 0.004 | Netware | novell netware
Slackware | слакварь, slackware linux, слакваре | 0.006 | Slackware | slackware linux
Warez | варез, вареза | 0.003 | Warez |
Tupperware | таппервер, тапперваре | 0.004 | Tupperware |
Silverware | сильверваре, столовое серебро | 0.0008 | Silverware |
Glassware | глассвар, стеклянная посуда | 0.0008 | Glassware |
Aware | эвер | 0.002 | Aware |
Beware | бивер, берегись | 0.002 | Beware |
Cyberware | киберварь, кибервар, cyber ware | 0.003 | Cyberware | cyber ware
Cookware | кукварь, кухонная посуда | 0.001 | Cookware |
Kitchenware | китченвар | 0.0008 | Kitchenware |
Homeware | хомвар | 0.0006 | Homeware |
Dinnerware | диннервар | 0.0005 | Dinnerware |
Drinkware | дринквар | 0.0005 | Drinkware |
Giftware | гифтвар | 0.0004 | Giftware |
Stoneware | стоунвар | 0.0004 | Stoneware |
Earthenware | сёрсенвар | 0.0004 | Earthenware |
Chinaware | чайнавар | 0.0003 | Chinaware |
Flatware | флэтвар | 0.0004 | Flatware |
Hollowware | холловвар | 0.0003 | Hollowware |
Ovenware | овенвар | 0.0004 | Ovenware |
Tableware | тейблвар | 0.0006 | Tableware |
"""
ROWS2 = [
    ("wear", "это слово оканчивается на -wear, а не на -ware", "wear", "this word ends in -wear, not -ware"),
    ("swear", "это слово оканчивается на -wear, а не на -ware", "swear", "this word ends in -wear, not -ware"),
    ("where", "это другое слово, оно не оканчивается на -ware", "where", "a different word, it does not end in -ware"),
    ("virus", "это не слово на -ware", "virus", "not a word ending in -ware"),
    ("слово", "нужно назвать конкретное слово", "word", "name a specific word"),
]

# ---------------- i18r3 kind of learning ----------------
# Golden: en.wikipedia.org/wiki/Curriculum_learning (read 2026-12-31): "The term was introduced by Yoshua Bengio
# et al in 2009"; a model is "trained on examples of increasing difficulty". Elman's 1993 paper "Learning and
# development in neural networks: the importance of starting small" is cited as an early precursor.
R3 = """
Supervised learning | обучение с учителем, supervised, с учителем, контролируемое обучение | 0.28 | Supervised learning | supervised
Unsupervised learning | обучение без учителя, unsupervised, без учителя, неконтролируемое обучение | 0.2 | Unsupervised learning | unsupervised
Reinforcement learning | обучение с подкреплением, rl, подкрепление | 0.17 | Reinforcement learning | rl
Deep learning | глубокое обучение, dl, глубинное обучение | 0.07 | Deep learning | dl
Transfer learning | трансферное обучение, перенос обучения, перенос знаний | 0.03 | Transfer learning |
Semi-supervised learning | обучение с частичным привлечением учителя, semi supervised, полуконтролируемое обучение, semisupervised | 0.03 | Semi-supervised learning | semi supervised, semisupervised
Self-supervised learning | самообучение, self supervised, самоконтролируемое обучение, self-supervised, ssl | 0.02 | Self-supervised learning | self supervised, ssl
Online learning | онлайн-обучение, онлайн обучение, online | 0.012 | Online learning |
Federated learning | федеративное обучение, федеративное, federated | 0.012 | Federated learning | federated
Active learning | активное обучение | 0.012 | Active learning |
Meta-learning | метаобучение, meta learning, мета-обучение, learning to learn | 0.012 | Meta-learning | meta learning, learning to learn
Zero-shot learning | zero shot, обучение без примеров, zero-shot | 0.01 | Zero-shot learning | zero shot, zero-shot
Few-shot learning | few shot, обучение по нескольким примерам, few-shot | 0.012 | Few-shot learning | few shot, few-shot
One-shot learning | one shot, one-shot | 0.004 | One-shot learning | one shot, one-shot
Ensemble learning | ансамблевое обучение, ансамбли, ensembling | 0.008 | Ensemble learning | ensembling, ensemble
Multi-task learning | multitask learning, многозадачное обучение, мультизадачное обучение | 0.005 | Multi-task learning | multitask learning, multitask
Contrastive learning | контрастивное обучение, контрастное обучение | 0.005 | Contrastive learning | contrastive
Imitation learning | обучение с подражанием, имитационное обучение, behavioral cloning | 0.004 | Imitation learning | behavioral cloning
Inverse reinforcement learning | обратное обучение с подкреплением, irl | 0.0015 | Inverse reinforcement learning | irl
Curriculum learning | обучение по плану, curriculum, обучение по расписанию | 0.0015 | Curriculum learning | curriculum
Continual learning | непрерывное обучение, lifelong learning, обучение на протяжении жизни, continual | 0.003 | Continual learning | lifelong learning, continual
Incremental learning | инкрементальное обучение, инкрементное обучение | 0.003 | Incremental learning | incremental
Representation learning | обучение представлений, репрезентативное обучение, feature learning | 0.004 | Representation learning | feature learning
Metric learning | метрическое обучение, deep metric learning | 0.002 | Metric learning |
Distillation | дистилляция, knowledge distillation, дистилляция знаний | 0.006 | Knowledge distillation | distillation
Adversarial learning | состязательное обучение, adversarial training, adversarial | 0.003 | Adversarial learning | adversarial training
Q-learning | кью обучение, q learning, кью-обучение | 0.006 | Q-learning | q learning
Multi-agent reinforcement learning | marl, мультиагентное обучение с подкреплением, multi agent rl | 0.001 | Multi-agent reinforcement learning | marl
Offline reinforcement learning | офлайн rl, offline rl, обучение с подкреплением офлайн | 0.0008 | Offline reinforcement learning | offline rl
Instance-based learning | обучение на примерах, lazy learning, ленивое обучение | 0.0012 | Instance-based learning | lazy learning, memory-based learning
Learning to rank | ранжирование, обучение ранжированию, ltr | 0.002 | Learning to rank | ltr
Statistical learning | статистическое обучение | 0.002 | Statistical learning |
Inductive learning | индуктивное обучение | 0.0015 | Inductive learning |
Transductive learning | трансдуктивное обучение, transduction | 0.0012 | Transductive learning | transduction
Weakly supervised learning | слабо контролируемое обучение, weak supervision, обучение со слабым учителем | 0.0015 | Weakly supervised learning | weak supervision
Positive-unlabeled learning | pu learning, pu-learning | 0.0004 | Positive-unlabeled learning | pu learning
Learning from demonstration | обучение по демонстрации | 0.0005 | Learning from demonstration | lfd
Reinforcement learning from human feedback | rlhf, обучение с подкреплением на основе обратной связи от людей | 0.012 | Reinforcement learning from human feedback | rlhf
Supervised fine-tuning | sft, файнтюнинг, fine tuning, дообучение, fine-tuning | 0.012 | Fine-tuning | sft, fine tuning, finetuning, supervised fine-tuning
In-context learning | обучение в контексте, icl | 0.005 | In-context learning | icl, in context learning
Self-training | самообучение с псевдометками, pseudo-labeling, pseudo labeling | 0.001 | Self-training | pseudo-labeling, pseudo labeling
Co-training | совместное обучение, cotraining | 0.0008 | Co-training | cotraining
Rote learning | зубрёжка, зубрежка | 0.0005 | Rote learning |
Hebbian learning | обучение хебба, правило хебба, hebbian, хеббовское обучение | 0.0012 | Hebbian learning | hebbian, hebb's rule
Competitive learning | соревновательное обучение | 0.0004 | Competitive learning |
Quantum machine learning | квантовое машинное обучение, qml | 0.001 | Quantum machine learning | qml
Automated machine learning | automl, автоматическое машинное обучение, автоМЛ | 0.003 | Automated machine learning | automl
"""
ROWS3 = [
    ("нейросеть", "это модель, а не вид обучения", "neural network", "a model, not a kind of learning"),
    ("обучение", "нужно назвать конкретный вид обучения", "learning", "name a specific kind of learning"),
    ("ml", "это само машинное обучение, а не его вид", "ml", "machine learning itself, not a kind of it"),
    ("gradient descent", "это алгоритм оптимизации, а не вид обучения", "gradient descent", "an optimization algorithm, not a kind of learning"),
    ("backpropagation", "это способ вычисления градиентов, а не вид обучения", "backprop", "a way of computing gradients, not a kind of learning"),
]

# ---------------- i18r4 Apache Software Foundation project ----------------
# Golden: en.wikipedia.org/wiki/Apache_Ant (read 2026-12-31): "Ant ('Another Neat Tool') was conceived by James
# Duncan Davidson" while he was working on Sun's JSP and Servlet reference engine; version 1.1 became a standalone
# release on July 19, 2000.
R4 = """
Apache Spark | spark, спарк, apache спарк | 0.18 | Apache Spark | spark
Apache Kafka | kafka, кафка | 0.15 | Apache Kafka | kafka
Apache Hadoop | hadoop, хадуп, хадоп | 0.09 | Apache Hadoop | hadoop
Apache Airflow | airflow, эйрфлоу, аирфлоу, эйрфлоу | 0.07 | Apache Airflow | airflow
Apache HTTP Server | apache, httpd, apache http, апач, апаче, apache web server | 0.06 | Apache HTTP Server | apache, httpd, apache web server
Apache Tomcat | tomcat, томкат | 0.04 | Apache Tomcat | tomcat
Apache Flink | flink, флинк | 0.04 | Apache Flink | flink
Apache Cassandra | cassandra, кассандра | 0.03 | Apache Cassandra | cassandra
Apache Hive | hive, хайв | 0.025 | Apache Hive | hive
Apache HBase | hbase, хбейс, эйчбейс | 0.02 | Apache HBase | hbase
Apache Maven | maven, мавен | 0.025 | Apache Maven | maven
Apache NiFi | nifi, нифи, найфай | 0.012 | Apache NiFi | nifi
Apache Beam | beam, бим | 0.01 | Apache Beam | beam
Apache Zookeeper | zookeeper, зукипер, зукипер | 0.012 | Apache ZooKeeper | zookeeper
Apache Lucene | lucene, люсин, лусин | 0.01 | Apache Lucene | lucene
Apache Solr | solr, солр | 0.01 | Apache Solr | solr
Apache Superset | superset, суперсет | 0.012 | Apache Superset | superset
Apache Parquet | parquet, паркет | 0.012 | Apache Parquet | parquet
Apache Arrow | arrow, эрроу | 0.008 | Apache Arrow | arrow
Apache Iceberg | iceberg, айсберг | 0.01 | Apache Iceberg | iceberg
Apache Hudi | hudi, худи | 0.004 | Apache Hudi | hudi
Apache Avro | avro, авро | 0.006 | Apache Avro | avro
Apache Pulsar | pulsar, пульсар | 0.006 | Apache Pulsar | pulsar
Apache Druid | druid, друид | 0.004 | Apache Druid | druid
Apache Kylin | kylin, килин | 0.0015 | Apache Kylin | kylin
Apache Camel | camel, кэмел | 0.006 | Apache Camel | camel
Apache Ant | ant, энт | 0.0015 | Apache Ant | ant
Apache Ignite | ignite, игнайт | 0.004 | Apache Ignite | ignite
Apache Impala | impala, импала | 0.004 | Apache Impala | impala
Apache Storm | storm, сторм | 0.004 | Apache Storm | storm
Apache Mesos | mesos, месос | 0.003 | Apache Mesos | mesos
Apache Struts | struts, струтс | 0.004 | Apache Struts | struts
Apache Cordova | cordova, кордова, phonegap | 0.004 | Apache Cordova | cordova, phonegap
Apache OpenOffice | openoffice, open office, опен офис, openoffice.org | 0.012 | Apache OpenOffice | openoffice, open office
Apache Subversion | subversion, svn, сабверсион | 0.012 | Apache Subversion | subversion, svn
Apache Groovy | groovy, груви | 0.004 | Apache Groovy | groovy
Apache Velocity | velocity, велосити | 0.0015 | Apache Velocity | velocity
Apache CouchDB | couchdb, кауч, couch db, каучдб | 0.008 | Apache CouchDB | couchdb, couch db
Apache Wicket | wicket, виккет | 0.0012 | Apache Wicket | wicket
Apache Kudu | kudu, куду | 0.002 | Apache Kudu | kudu
Apache Drill | drill, дрилл | 0.002 | Apache Drill | drill
Apache Zeppelin | zeppelin, зеппелин | 0.003 | Apache Zeppelin | zeppelin
Apache Oozie | oozie, узи | 0.0015 | Apache Oozie | oozie
Apache Pig | pig, пиг | 0.004 | Apache Pig | pig
Apache Sqoop | sqoop, скуп | 0.002 | Apache Sqoop | sqoop
Apache Flume | flume, флюм | 0.002 | Apache Flume | flume
Apache Ranger | ranger, рейнджер | 0.0012 | Apache Ranger | ranger
Apache Atlas | atlas, атлас | 0.0012 | Apache Atlas | atlas
Apache Mahout | mahout, махаут | 0.0015 | Apache Mahout | mahout
Apache Thrift | thrift, трифт | 0.004 | Apache Thrift | thrift
Apache Commons | commons, коммонс | 0.004 | Apache Commons | commons
Apache POI | poi, пой | 0.003 | Apache POI | poi
Apache Log4j | log4j, лог4дж, log4j2 | 0.012 | Apache Log4j | log4j, log4j2
Apache Shiro | shiro, широ | 0.0008 | Apache Shiro | shiro
Apache Karaf | karaf, караф | 0.0006 | Apache Karaf | karaf
Apache ActiveMQ | activemq, active mq, эктив мк | 0.006 | Apache ActiveMQ | activemq, active mq
Apache Qpid | qpid, квид | 0.0006 | Apache Qpid | qpid
Apache Nutch | nutch, нач | 0.0015 | Apache Nutch | nutch
Apache Tika | tika, тика | 0.002 | Apache Tika | tika
Apache James | james, джеймс | 0.0006 | Apache James | james
Apache Cocoon | cocoon, коккон | 0.0008 | Apache Cocoon | cocoon
Apache Harmony | harmony, гармони | 0.0006 | Apache Harmony | harmony
Apache Gora | gora, гора | 0.0003 | Apache Gora | gora
Apache Giraph | giraph, жираф | 0.0006 | Apache Giraph | giraph
Apache Airavata | airavata, айравата | 0.0003 | Apache Airavata | airavata
Apache OpenWhisk | openwhisk, open whisk | 0.0008 | Apache OpenWhisk | openwhisk
Apache SkyWalking | skywalking, скайвокинг | 0.0015 | Apache SkyWalking | skywalking
Apache Dubbo | dubbo, дуббо | 0.0012 | Apache Dubbo | dubbo
Apache ShardingSphere | shardingsphere | 0.0006 | Apache ShardingSphere | shardingsphere
Apache Doris | doris, дорис | 0.001 | Apache Doris | doris
Apache Pinot | pinot, пино | 0.001 | Apache Pinot | pinot
Apache Hop | hop, хоп | 0.0004 | Apache Hop | hop
Apache Ozone | ozone, озон | 0.0006 | Apache Ozone | ozone
Apache Livy | livy, ливи | 0.0006 | Apache Livy | livy
Apache Samza | samza, самза | 0.0012 | Apache Samza | samza
Apache Gobblin | gobblin, гоббл | 0.0004 | Apache Gobblin | gobblin
Apache Calcite | calcite, кальцит | 0.002 | Apache Calcite | calcite
Apache Trafodion | trafodion | 0.0003 | Apache Trafodion | trafodion
Apache MXNet | mxnet, мхнет | 0.002 | Apache MXNet | mxnet
"""
ROWS4 = [
    ("nginx", "это не проект Apache Software Foundation", "nginx", "not an Apache Software Foundation project"),
    ("elasticsearch", "это не проект Apache Software Foundation", "elasticsearch", "not an Apache Software Foundation project"),
    ("kubernetes", "это проект CNCF, а не Apache Software Foundation", "kubernetes", "a CNCF project, not an Apache Software Foundation one"),
    ("docker", "это не проект Apache Software Foundation", "docker", "not an Apache Software Foundation project"),
    ("redis", "это не проект Apache Software Foundation", "redis", "not an Apache Software Foundation project"),
    ("mongodb", "это не проект Apache Software Foundation", "mongodb", "not an Apache Software Foundation project"),
    ("проект", "нужно назвать конкретный проект", "project", "name a specific project"),
]

# ---------------- i18r5 Kubernetes or Docker term ----------------
# Golden: en.wikipedia.org/wiki/Etcd (read 2026-12-31): "The name 'etcd' is derived from the Unix convention of
# storing system configuration files in the /etc directory"; /etc serves a single system, etcd stores configuration
# for distributed systems, so the "d" stands for distributed.
R5 = """
Pod | под, поды, pods | 0.17 | Pod | pods
Container | контейнер, контейнеры, containers | 0.16 | Container | containers
Docker image | образ, image, docker образ, образ docker, образ контейнера | 0.1 | Image | docker image, images, container image
Dockerfile | докерфайл, докер файл, docker file | 0.06 | Dockerfile | docker file
Deployment | деплоймент, деплой, deployments | 0.06 | Deployment | deployments
Service | сервис, services, k8s service | 0.04 | Service | services
Node | нода, нод, узел, nodes | 0.04 | Node | nodes
Cluster | кластер | 0.05 | Cluster | clusters
Namespace | нэймспейс, пространство имён, пространство имен, неймспейс, namespaces | 0.03 | Namespace | namespaces
Ingress | ингресс, ingress controller, ингресс контроллер | 0.03 | Ingress | ingress controller
Volume | том, волюм, volumes | 0.03 | Volume | volumes
ConfigMap | конфигмап, config map, конфиг мап | 0.02 | ConfigMap | config map
Secret | секрет, secrets | 0.015 | Secret | secrets
Helm | хелм, helm chart, чарт, chart | 0.03 | Helm | helm chart, chart
kubectl | кубкетл, кубктл, kube control, kubectl apply | 0.03 | kubectl | kube control, kubecuddle
Kubelet | кубелет | 0.012 | Kubelet |
ReplicaSet | реплика сет, replica set, replicaset, реплика | 0.015 | ReplicaSet | replica set, replica
StatefulSet | statefulset, stateful set, стейтфулсет | 0.012 | StatefulSet | stateful set
DaemonSet | daemonset, daemon set, демонсет | 0.01 | DaemonSet | daemon set
Job | джоб, jobs | 0.006 | Job | jobs
CronJob | кронджоб, cron job | 0.008 | CronJob | cron job
Docker Compose | docker-compose, композ, compose, докер композ | 0.04 | Docker Compose | docker-compose, compose
Docker Swarm | swarm, свёрм, сворм, докер сварм, docker swarm mode | 0.02 | Docker Swarm | swarm
Docker Hub | dockerhub, докер хаб, hub | 0.025 | Docker Hub | dockerhub
Registry | реестр, registry, container registry | 0.008 | Registry | container registry
Sidecar | сайдкар, sidecar container | 0.008 | Sidecar | sidecar container
Init container | инит контейнер, init-container, initcontainer | 0.005 | Init container | init-container
Taint | тейнт, taints | 0.003 | Taint | taints
Toleration | толерейшен, tolerations | 0.0025 | Toleration | tolerations
Affinity | аффинити, node affinity, pod affinity | 0.004 | Affinity | node affinity, pod affinity
Label | лейбл, метка, labels | 0.005 | Label | labels
Selector | селектор, label selector | 0.004 | Selector | label selector
Annotation | аннотация, annotations | 0.003 | Annotation | annotations
Control plane | контрол плейн, control-plane, управляющий слой, мастер, master node | 0.012 | Control plane | control-plane, master node
API server | апи сервер, kube-apiserver, kube apiserver | 0.008 | API server | kube-apiserver
etcd | етсд, etcd, итси-ди, итсид | 0.002 | etcd | etc d
Scheduler | планировщик, kube-scheduler, шедулер | 0.006 | Scheduler | kube-scheduler
Controller manager | kube-controller-manager, контроллер менеджер | 0.002 | Controller manager | kube-controller-manager
kube-proxy | кубпрокси, kube proxy | 0.005 | kube-proxy | kube proxy
CNI | сни, container network interface | 0.004 | CNI | container network interface
CRI | cri, container runtime interface | 0.002 | CRI | container runtime interface
containerd | контейнерд, containerd runtime | 0.006 | containerd |
runc | ранси, ран си | 0.0012 | runc |
CRD | custom resource definition, крд, кастомный ресурс | 0.004 | CRD | custom resource definition, custom resource
Operator | оператор, k8s operator, operators | 0.008 | Operator | k8s operator, kubernetes operator
HPA | horizontal pod autoscaler, хпа, автоскейлер | 0.006 | HPA | horizontal pod autoscaler
PersistentVolume | pv, persistent volume, персистент волюм | 0.006 | PersistentVolume | pv, persistent volume
PersistentVolumeClaim | pvc, persistent volume claim | 0.006 | PersistentVolumeClaim | pvc, persistent volume claim
StorageClass | storage class, сторейдж класс | 0.002 | StorageClass | storage class
RBAC | рбак, role based access control | 0.004 | RBAC | role based access control
ServiceAccount | service account, сервис аккаунт | 0.003 | ServiceAccount | service account
Readiness probe | readinessprobe, readiness | 0.006 | Readiness probe | readiness
Liveness probe | livenessprobe, liveness | 0.006 | Liveness probe | liveness
Rolling update | роллинг апдейт, rolling-update, rollout | 0.006 | Rolling update | rolling-update, rollout
Minikube | миникуб, мини куб | 0.008 | Minikube |
Kind | кинд, kubernetes in docker | 0.002 | kind | kubernetes in docker
k3s | к3с, k3s rancher | 0.004 | k3s |
Kustomize | кастомайз, kustomization | 0.004 | Kustomize | kustomization
Multi-stage build | мультистейдж, multistage build, мультистейдж билд | 0.004 | Multi-stage build | multistage build, multi stage build
Layer | слой, layers | 0.006 | Layer | layers
Docker daemon | dockerd, докер демон | 0.004 | Docker daemon | dockerd
Docker network | сеть docker, bridge network, bridge | 0.003 | Docker network | bridge network, bridge
Entrypoint | энтрипоинт, entry point, docker entrypoint | 0.004 | ENTRYPOINT | entry point, docker entrypoint
CMD | команда cmd, цмд | 0.003 | CMD |
.dockerignore | dockerignore, докеригнор | 0.002 | .dockerignore | dockerignore
Pause container | pause, pause контейнер, паузный контейнер | 0.0008 | Pause container | pause
Ephemeral container | ephemeral, эфемерный контейнер | 0.0008 | Ephemeral container | ephemeral
Pod disruption budget | pdb | 0.0008 | Pod disruption budget | pdb
Admission controller | admission webhook, admission | 0.0012 | Admission controller | admission webhook
Network policy | networkpolicy, сетевая политика | 0.003 | NetworkPolicy | network policy
Istio | истио | 0.005 | Istio |
Kubeadm | кубадм, kube adm | 0.002 | kubeadm | kube adm
Podman | подман | 0.004 | Podman |
Buildah | билдах | 0.0008 | Buildah |
"""
R5 = tune(R5, 0.2, 0.6)
ROWS5 = [
    ("kubernetes", "это сама платформа, а не её термин", "kubernetes", "the platform itself, not a term from it"),
    ("k8s", "это сокращение самой платформы, а не её термин", "k8s", "an abbreviation of the platform itself, not a term from it"),
    ("docker", "это сам инструмент, а не его термин", "docker", "the tool itself, not a term from it"),
    ("devops", "это подход, а не термин Kubernetes или Docker", "devops", "an approach, not a Kubernetes or Docker term"),
    ("vm", "виртуальная машина не термин Kubernetes или Docker", "virtual machine", "a virtual machine is not a Kubernetes or Docker term"),
    ("терминал", "нужно назвать конкретный термин", "term", "name a specific term"),
]

# ---------------- i18r6 Microsoft product ----------------
# Golden: en.wikipedia.org/wiki/Microsoft_Kin (read 2026-12-31): "After only 48 days on the market, Microsoft
# discontinued the Kin line on June 30, 2010." ("The Kin ONE and TWO went on the market on May 14, 2010.")
R6 = """
Windows | виндовс, винда, windows os, венда | 0.2 | Windows | windows os
Office | офис, ms office, microsoft office, мс офис | 0.12 | Microsoft Office | office, ms office
Word | ворд, microsoft word, ms word | 0.07 | Word | microsoft word, ms word
Excel | эксель, эксел | 0.07 | Excel | microsoft excel, ms excel
Azure | азур, азюр, microsoft azure | 0.07 | Azure | microsoft azure
Xbox | иксбокс, хбокс, икс бокс | 0.06 | Xbox | x box
Teams | тимс, microsoft teams, тимз | 0.05 | Teams | microsoft teams
Outlook | аутлук, ms outlook | 0.04 | Outlook | ms outlook
PowerPoint | повер поинт, поверпоинт, пауэрпоинт, powerpoint | 0.04 | PowerPoint | power point
Visual Studio | вижуал студио, вижуал студия, vs, visual studio ide | 0.04 | Visual Studio | vs, vs ide
Visual Studio Code | vs code, vscode, вс код | 0.05 | Visual Studio Code | vs code, vscode
Internet Explorer | ie, эксплорер, интернет эксплорер, осёл, internet explorer 6 | 0.04 | Internet Explorer | ie
Edge | эдж, microsoft edge | 0.03 | Edge | microsoft edge
Surface | сюрфейс, microsoft surface, серфейс | 0.02 | Surface | microsoft surface
Bing | бинг | 0.03 | Bing |
SQL Server | эскуэль сервер, mssql, ms sql, sql сервер | 0.03 | SQL Server | mssql, ms sql
GitHub | гитхаб, гитхаб microsoft | 0.04 | GitHub |
LinkedIn | линкедин, линкедин microsoft | 0.03 | LinkedIn |
Skype | скайп | 0.04 | Skype |
OneDrive | ванадрайв, ван драйв, one drive | 0.02 | OneDrive | one drive
OneNote | ванноут, one note | 0.015 | OneNote | one note
SharePoint | шерпоинт, шарепоинт, share point | 0.012 | SharePoint | share point
Copilot | копилот, microsoft copilot, windows copilot | 0.03 | Copilot | microsoft copilot
Paint | пэинт, ms paint, паинт, mspaint | 0.02 | Paint | ms paint, mspaint
Notepad | блокнот, нотпад | 0.015 | Notepad |
Minecraft | майнкрафт, майн, майнкрафт mojang | 0.02 | Minecraft |
Clippy | клиппи, скрепка, скрепыш, office assistant, помощник скрепка | 0.015 | Clippy | office assistant
Internet Information Services | iis, ай ай эс | 0.006 | IIS | internet information services
.NET | дотнет, dotnet, нэт, net, .net framework | 0.03 | .NET | dotnet, net, .net framework
C# | си шарп, сишарп, c sharp | 0.03 | C# | c sharp, csharp
TypeScript | тайпскрипт, typescript, тс, ts | 0.03 | TypeScript | ts
PowerShell | пауэршелл, повершелл, powershell | 0.025 | PowerShell | power shell
Power BI | пауэр би ай, повер би ай, powerbi, power bi, пауэр би | 0.02 | Power BI | powerbi
Power Apps | power app, пауэр апс | 0.004 | Power Apps | power app
Power Automate | flow, microsoft flow, power automate | 0.004 | Power Automate | microsoft flow
Dynamics 365 | dynamics, динамикс, dynamics crm, dynamics ax | 0.008 | Dynamics 365 | dynamics, dynamics crm
Hotmail | хотмейл, hotmail | 0.012 | Hotmail |
MSN Messenger | msn, мсн, windows live messenger, мсн мессенджер | 0.012 | MSN Messenger | msn, windows live messenger
Windows Phone | виндовс фон, windows mobile, виндоуз фон | 0.012 | Windows Phone | windows mobile
Zune | зьюн, зун | 0.008 | Zune |
Kinect | кинект, кинэкт | 0.01 | Kinect |
HoloLens | хололенс, хололенс, holo lens | 0.008 | HoloLens | holo lens
Cortana | кортана | 0.012 | Cortana |
Windows Media Player | wmp, виндовс медиа плеер, медиа плеер | 0.008 | Windows Media Player | wmp
Silverlight | сильверлайт | 0.006 | Silverlight |
Access | аксесс, ms access, microsoft access | 0.01 | Access | microsoft access, ms access
Publisher | паблишер, ms publisher | 0.003 | Publisher | ms publisher
Visio | визио, microsoft visio | 0.006 | Visio | microsoft visio
Project | microsoft project, ms project, проект, мс проджект | 0.005 | Project | microsoft project, ms project
FrontPage | фронтпейдж, front page | 0.004 | FrontPage | front page
Encarta | энкарта, microsoft encarta | 0.005 | Encarta |
Windows Vista | виста, vista, висту | 0.015 | Windows Vista | vista
Windows XP | хр, виндовс хр, win xp, windows хр, winxp | 0.02 | Windows XP | xp, win xp, winxp
Windows 11 | винда 11, win 11, виндовс 11 | 0.015 | Windows 11 | win 11
Windows 95 | win 95, виндовс 95 | 0.008 | Windows 95 | win 95, win95
Windows ME | millennium, windows millennium, ме | 0.004 | Windows ME | millennium, windows millennium edition
MS-DOS | dos, мс дос, дос, ms dos | 0.02 | MS-DOS | dos, ms dos
Windows Server | виндовс сервер, windows server 2019 | 0.006 | Windows Server | server
Hyper-V | хайпервизор, hyper v, хайпер ви, hyperv | 0.01 | Hyper-V | hyper v, hyperv
Active Directory | ad, ацтив директори, активная директория, актив директори | 0.008 | Active Directory | ad
Exchange | exchange server, эксчейндж, мс эксчейндж | 0.005 | Exchange | exchange server
Windows Defender | defender, дефендер, защитник windows, microsoft defender | 0.01 | Windows Defender | defender, microsoft defender
Microsoft Bob | боб, microsoft bob, мс боб | 0.003 | Microsoft Bob | bob
Microsoft Kin | kin, кин, microsoft kin | 0.0008 | Microsoft Kin | kin
Windows RT | рт, windows rt tablet | 0.001 | Windows RT |
Microsoft Band | band, браслет microsoft | 0.001 | Microsoft Band | band
Microsoft Tay | tay, тэй, tay chatbot | 0.003 | Microsoft Tay | tay
Xbox Live | xbox live gold, live, иксбокс лайв | 0.004 | Xbox Live | xbox live gold
Game Pass | xbox game pass, гейм пасс | 0.008 | Game Pass | xbox game pass
Age of Empires | aoe, эйдж оф эмпайрс, эпоха империй | 0.006 | Age of Empires | aoe
Flight Simulator | microsoft flight simulator, msfs, флайт симулятор | 0.006 | Flight Simulator | microsoft flight simulator, msfs
Halo | хало | 0.008 | Halo |
Solitaire | солитёр, косынка, пасьянс, пасьянс косынка | 0.01 | Solitaire | klondike
Minesweeper | сапёр, сапер | 0.01 | Minesweeper |
Windows Terminal | терминал windows, windows терминал | 0.004 | Windows Terminal |
WSL | вср, windows subsystem for linux, wsl2 | 0.01 | WSL | windows subsystem for linux, wsl2
Playwright | плейрайт, плейврайт | 0.002 | Playwright |
Entra ID | entra, azure ad, энтра | 0.003 | Entra ID | entra, azure ad
Fabric | microsoft fabric, фабрик | 0.002 | Microsoft Fabric | fabric
Windows 10 Mobile | windows 10 mobile phone | 0.0005 | Windows 10 Mobile |
"""
R6 = tune(R6, 0.2, 0.42)
ROWS6 = [
    ("iphone", "это продукт Apple, а не Microsoft", "iphone", "an Apple product, not a Microsoft one"),
    ("google", "это другая компания, а не продукт Microsoft", "google", "a different company, not a Microsoft product"),
    ("linux", "это не продукт Microsoft", "linux", "not a Microsoft product"),
    ("macos", "это продукт Apple, а не Microsoft", "macos", "an Apple product, not a Microsoft one"),
    ("microsoft", "нужен конкретный продукт, а не название компании", "microsoft", "a specific product is needed, not the company name"),
    ("продукт", "нужно назвать конкретный продукт", "product", "name a specific product"),
]

# ---------------- i18r7 wireless communication technology ----------------
# Golden: en.wikipedia.org/wiki/Wibree (read 2026-12-31): "The original specification was developed by Nokia in 2006
# under the name Wibree", which was "integrated into Bluetooth 4.0 in December 2009 as Bluetooth Low Energy".
R7 = """
Wi-Fi | wifi, вайфай, вай фай, вай-фай, wlan, 802.11 | 0.28 | Wi-Fi | wifi, wlan, 802.11
Bluetooth | блютус, блютуз, блюту, bt, блутуз | 0.2 | Bluetooth | bt
NFC | нфс, near field communication, бесконтактная оплата, нфц | 0.07 | NFC | near field communication
5G | 5g сеть, пятое поколение | 0.04 | 5G |
4G | lte, 4g lte, лте | 0.04 | 4G | lte, 4g lte
3G | umts, 3g сеть | 0.015 | 3G | umts
2G | gsm, гсм, edge, gprs | 0.015 | 2G | gsm, gprs
LoRa | лора, lorawan, lora wan, лорван | 0.025 | LoRa | lorawan, lora wan
Zigbee | зигби, зигбии, zigbee | 0.03 | Zigbee | zig bee
Z-Wave | z wave, зед вейв, зетвейв | 0.012 | Z-Wave | z wave, zwave
RFID | рфид, радиочастотная идентификация | 0.04 | RFID | rf id
Infrared | инфракрасный, ик, ик порт, инфракрасная связь, irda, ик-порт | 0.03 | Infrared | irda, ir
Radio | радио, радиосвязь, радиоволны | 0.02 | Radio | radio waves
GPS | гпс, глонасс, gnss | 0.012 | GPS | gnss
Satellite communication | спутниковая связь, спутник, starlink, спутниковый интернет | 0.015 | Satellite communication | satellite, satellite internet
LTE-M | lte m, ltem, cat-m1 | 0.0015 | LTE-M | lte m, cat-m1
NB-IoT | nbiot, nb iot, нб иот | 0.003 | NB-IoT | nbiot, nb iot
Sigfox | сигфокс | 0.004 | Sigfox |
Thread | тред, thread protocol | 0.003 | Thread | thread protocol
Matter | мэттер, матер | 0.002 | Matter |
UWB | ultra wideband, увб, ультраширокополосная связь | 0.006 | UWB | ultra wideband
WiMAX | вимакс, wimax | 0.012 | WiMAX | wi max
Li-Fi | лайфай, li fi, lifi, лай-фай | 0.008 | Li-Fi | li fi, lifi
HSPA | hspa+, хспа | 0.002 | HSPA | hspa+
CDMA | cdma, цдма | 0.003 | CDMA |
TDMA | тдма | 0.0008 | TDMA |
WiGig | вигиг, wi gig, 802.11ad | 0.0012 | WiGig | wi gig, 802.11ad
Wi-Fi Direct | wifi direct, вайфай директ | 0.003 | Wi-Fi Direct | wifi direct
AirDrop | эирдроп, эйрдроп | 0.005 | AirDrop | air drop
Miracast | миракаст | 0.004 | Miracast |
AirPlay | эйрплей, эирплей | 0.004 | AirPlay | air play
Chromecast | хромкаст, google cast, cast | 0.003 | Chromecast | google cast
Bluetooth Low Energy | ble, bluetooth le, bluetooth 4.0, блютус лоу энерджи | 0.012 | Bluetooth Low Energy | ble, bluetooth le
Wibree | вибри, вибрее | 0.0005 | Wibree |
ANT+ | ant plus, ант плюс, ant | 0.002 | ANT+ | ant plus, ant
DECT | дект, dect телефон | 0.004 | DECT | dect phone
Wireless USB | wusb, беспроводной usb | 0.002 | Wireless USB | wusb
HomeRF | хоумрф, home rf | 0.0008 | HomeRF | home rf
Радиорелейная связь | радиорелейка, рррл | 0.002 | Microwave link | microwave relay, radio relay
Tetra | tetra, тетра | 0.002 | TETRA | tetra radio
GSM-R | gsm r, гсм р | 0.0006 | GSM-R | gsm r
Ham radio | радиолюбительская связь, любительское радио, радиолюбители, ham | 0.003 | Amateur radio | ham radio, ham
CB radio | си-би, cb, citizens band | 0.004 | CB radio | citizens band, cb
Walkie-talkie | рация, уоки токи, walkie talkie | 0.004 | Walkie-talkie | walkie talkie
LoRa Mesh | meshtastic, мештастик | 0.0015 | Meshtastic | lora mesh
Wireless HART | wirelesshart, wireless hart | 0.0006 | WirelessHART | wireless hart
6LoWPAN | 6lowpan, 6 lowpan | 0.0008 | 6LoWPAN | 6lowpan
Wi-SUN | wisun, wi sun | 0.0003 | Wi-SUN | wisun
Wi-Fi HaLow | halow, 802.11ah | 0.0006 | Wi-Fi HaLow | halow, 802.11ah
Wi-Fi 6 | wifi 6, wi fi 6, 802.11ax, вайфай 6 | 0.008 | Wi-Fi 6 | wifi 6, 802.11ax
Wi-Fi 7 | wifi 7, wi fi 7, 802.11be | 0.003 | Wi-Fi 7 | wifi 7, 802.11be
6G | 6g сеть | 0.002 | 6G |
Qi | ци, qi зарядка, беспроводная зарядка, wireless charging | 0.01 | Qi | wireless charging
MagSafe | магсейф, mag safe | 0.002 | MagSafe |
Visible light communication | vlc, оптическая связь | 0.0008 | Visible light communication | vlc
Mobile phone network | сотовая связь, сотовая, мобильная связь, мобильная сеть, cellular | 0.04 | Cellular network | cellular, mobile network
Pager network | пейджинговая связь, пейджер, pocsag | 0.001 | Paging | pager, pocsag
iBeacon | айбикон, ibeacon, beacon, eddystone, маяк | 0.003 | iBeacon | beacon, eddystone
DVB-T | эфирное тв, dvb t, цифровое тв | 0.003 | DVB-T | dvb t, digital tv
"""
ROWS7 = [
    ("ethernet", "это проводная сеть, а не беспроводная связь", "ethernet", "a wired network, not wireless"),
    ("usb", "это проводной интерфейс, а не беспроводная связь", "usb", "a wired interface, not wireless"),
    ("hdmi", "это проводной интерфейс, а не беспроводная связь", "hdmi", "a wired interface, not wireless"),
    ("оптоволокно", "это проводная связь, а не беспроводная", "fiber", "a wired link, not wireless"),
    ("интернет", "это сеть, а не технология беспроводной связи", "internet", "a network, not a wireless technology"),
    ("связь", "нужно назвать конкретную технологию", "wireless", "name a specific technology"),
]

rare = [
    P("i18r1", "Назовите слово из геймерского сленга", "Русское или английское, как нуб или нерф",
      "Name a word from gamer slang", "English or Russian, like noob or nerf",
      ["слово", "сленг", "геймерский сленг", "термин", "из"], ["word", "slang", "gamer slang", "term", "the", "a"], R1, ROWS1,
      "Засчитывать слова и выражения из геймерского сленга, русские и английские, включая кальки и транслит (нуб, нерф, бафф, гринд, имба, GG, AFK). Заглавные буквы и написание через дефис роли не играют. Название жанра, игры или платформы не засчитывать. Общие слова без игрового смысла («игра», «играть») не засчитывать.",
      "Count words and phrases from gamer slang, English and Russian, including loan words and transliterations (noob, nerf, buff, grind, GG, AFK). Capitalisation and hyphens do not matter. Names of genres, games or platforms do not count. General words without a gaming sense (game, play) do not count.",
      ("Zerg rush", "тактику назвали по расе зергов из StarCraft (1998), а в апреле 2012 года Google спрятал в поиске пасхалку: по запросу «Zerg rush» буквы «О» нападают на результаты и их можно уничтожать щелчком",
       "the tactic is named after the Zerg faction of StarCraft (1998), and in April 2012 Google hid an Easter egg in its search: for the query 'Zerg rush', letter Os attack the results and can be destroyed by clicking")),
    P("i18r2", "Назовите настоящее слово, оканчивающееся на -ware", "Как malware",
      "Name a real word ending in -ware", "Like malware",
      ["слово", "на ware", "ware", "оканчивающееся"], ["word", "ending in ware", "ware", "the", "a"], R2, ROWS2,
      "Засчитывать существующие английские слова, оканчивающиеся на -ware: в IT (malware, firmware, shareware) и вне IT (cookware, tableware, silverware). Придуманные слова и шутки вроде «dogware» не засчитывать, если их нет в словарях или в заметном употреблении. Слова на -wear (nightwear) и слова с другим окончанием не засчитывать. Транслит («малварь», «софт») засчитывается как то же слово.",
      "Count existing English words ending in -ware: IT ones (malware, firmware, shareware) and non-IT ones (cookware, tableware, silverware). Invented words and jokes such as dogware do not count unless they are in dictionaries or in notable use. Words ending in -wear (nightwear) and words with another ending do not count. Transliteration counts as the same word.",
      ("Beerware", "это шуточная свободная лицензия на программы: её автор Пол-Хеннинг Камп написал, что при встрече, если программа вам пригодилась, можно угостить его пивом",
       "this is a tongue-in-cheek permissive software licence: its author Poul-Henning Kamp wrote that if you ever meet and think the software is worth it, you can buy him a beer")),
    P("i18r3", "Назовите вид обучения в машинном обучении", "Какое-то обучение, как обучение с учителем",
      "Name a kind of learning in machine learning", "Something learning, like supervised learning",
      ["обучение", "вид обучения", "learning", "обучения", "метод обучения"], ["learning", "kind of learning", "type of learning", "the", "a", "machine"], R3, ROWS3,
      "Засчитывать виды и парадигмы обучения в машинном обучении (с учителем, без учителя, с подкреплением, transfer, федеративное, few-shot, curriculum и другие), в том числе новые. Fine-tuning, RLHF и in-context learning засчитываются как виды обучения. Алгоритмы (градиентный спуск), модели (нейросеть) и сами слова «обучение» и «машинное обучение» не засчитывать. Deep learning засчитывается как вид обучения.",
      "Count kinds and paradigms of learning in machine learning (supervised, unsupervised, reinforcement, transfer, federated, few-shot, curriculum and others), including recent ones. Fine-tuning, RLHF and in-context learning count as kinds of learning. Algorithms (gradient descent), models (neural network) and the words learning or machine learning alone do not count. Deep learning counts as a kind of learning.",
      ("Curriculum learning", "термин ввёл Йошуа Бенжио с соавторами в 2009 году: модель учат на примерах возрастающей сложности, как школьника; ранним предшественником называют статью Джеффри Элмана 1993 года «Важность начинать с малого»",
       "the term was introduced by Yoshua Bengio and colleagues in 2009: the model is trained on examples of increasing difficulty, like a pupil; an early precursor is Jeffrey Elman's 1993 paper on the importance of starting small")),
    P("i18r4", "Назовите проект Apache Software Foundation", "Как Apache Spark; действующий или в архиве",
      "Name an Apache Software Foundation project", "Like Apache Spark; current or retired",
      ["проект", "apache", "апач", "апаче", "проект apache"], ["project", "apache", "the", "a"], R4, ROWS4,
      "Засчитывать проекты Apache Software Foundation, действующие и перенесённые в архив (Attic): Spark, Kafka, Hadoop, Airflow, Tomcat, Ant и другие. Название с приставкой «Apache» и без неё считается одним ответом. Слово «Apache» само по себе засчитывать как Apache HTTP Server. Проекты других организаций (Kubernetes, Elasticsearch, Redis) и продукты, которые просто используют лицензию Apache 2.0, не засчитывать.",
      "Count Apache Software Foundation projects, current and retired to the Attic: Spark, Kafka, Hadoop, Airflow, Tomcat, Ant and others. The name with and without the word Apache is one answer. The word Apache alone counts as Apache HTTP Server. Projects of other organisations (Kubernetes, Elasticsearch, Redis) and products that merely use the Apache 2.0 licence do not count.",
      ("Apache Ant", "название расшифровывается как Another Neat Tool («ещё один славный инструмент»): систему сборки придумал Джеймс Дункан Дэвидсон, когда работал над эталонным движком JSP и сервлетов Sun, а как отдельный релиз она вышла 19 июля 2000 года",
       "the name stands for Another Neat Tool: the build tool was conceived by James Duncan Davidson while working on Sun's JSP and Servlet reference engine, and it became a standalone release on 19 July 2000")),
    P("i18r5", "Назовите термин из Kubernetes или Docker", "Как под или контейнер",
      "Name a Kubernetes or Docker term", "Like pod or container",
      ["термин", "kubernetes", "docker", "докер", "кубернетес", "из"], ["term", "kubernetes", "docker", "k8s", "the", "a"], R5, ROWS5,
      "Засчитывать термины, объекты и команды Kubernetes и Docker: pod, deployment, ingress, namespace, kubectl, Dockerfile, image, volume, compose, swarm и другие. Названия компонентов (kubelet, etcd, containerd) тоже засчитываются. Сами слова «Kubernetes», «k8s», «Docker» и общие понятия вне этих систем («виртуальная машина», «DevOps») не засчитывать.",
      "Count terms, objects and commands of Kubernetes and Docker: pod, deployment, ingress, namespace, kubectl, Dockerfile, image, volume, compose, swarm and others. Component names (kubelet, etcd, containerd) count too. The words Kubernetes, k8s and Docker themselves and general concepts outside these systems (virtual machine, DevOps) do not count.",
      ("etcd", "название образовано от каталога /etc, где в Unix лежат конфигурационные файлы, и буквы d: /etc служит одной системе, а etcd хранит конфигурацию распределённых систем, и именно в нём Kubernetes держит своё состояние",
       "the name comes from the /etc directory where Unix keeps configuration files plus the letter d: /etc serves a single system, while etcd stores configuration for distributed systems, and it is where Kubernetes keeps its state")),
    P("i18r6", "Назовите продукт Microsoft", "Программу, сервис или устройство, нынешние или закрытые",
      "Name a Microsoft product", "Software, service or device, current or discontinued",
      ["продукт", "microsoft", "майкрософт", "от microsoft", "продукт microsoft"], ["product", "microsoft", "from microsoft", "the", "a"], R6, ROWS6,
      "Засчитывать программы, сервисы, игры, языки, устройства и операционные системы Microsoft, нынешние и закрытые (Windows, Office, Azure, Xbox, Zune, Kin). Версии Windows считаются отдельными ответами (Windows XP и Windows 11 это разные ответы), а «Windows» без версии засчитывается как отдельный ответ. Продукты купленных компаний засчитываются (GitHub, LinkedIn, Skype, Minecraft). Названия самой компании и продукты других фирм не засчитывать.",
      "Count Microsoft programs, services, games, languages, devices and operating systems, current and discontinued (Windows, Office, Azure, Xbox, Zune, Kin). Windows versions are separate answers (Windows XP and Windows 11 differ) and plain Windows is its own answer. Products of acquired companies count (GitHub, LinkedIn, Skype, Minecraft). The company name itself and products of other firms do not count.",
      ("Microsoft Kin", "линейку телефонов для соцсетей Microsoft сняла с продаж через 48 дней после выхода: Kin ONE и Kin TWO появились в магазинах 14 мая 2010 года, а 30 июня 2010 года проект закрыли",
       "Microsoft pulled this line of social-network phones after 48 days: Kin ONE and Kin TWO went on sale on 14 May 2010 and the line was discontinued on 30 June 2010")),
    P("i18r7", "Назовите технологию беспроводной связи", "Как Wi-Fi или Bluetooth",
      "Name a wireless communication technology", "Like Wi-Fi or Bluetooth",
      ["технология", "беспроводная связь", "связь", "беспроводная", "беспроводной"], ["technology", "wireless", "wireless technology", "communication", "the", "a"], R7, ROWS7,
      "Засчитывать технологии и стандарты беспроводной связи любого масштаба: Wi-Fi, Bluetooth, NFC, Zigbee, LoRa, сотовые поколения (4G, 5G), RFID, инфракрасная связь, радиосвязь, спутниковая связь. Версии стандарта (Wi-Fi 6) считаются отдельными ответами, Bluetooth Low Energy тоже. Проводные интерфейсы, интернет как сеть и общее слово «беспроводная связь» не засчитывать.",
      "Count wireless communication technologies and standards of any scale: Wi-Fi, Bluetooth, NFC, Zigbee, LoRa, cellular generations (4G, 5G), RFID, infrared, radio, satellite links. Versions of a standard (Wi-Fi 6) are separate answers, and so is Bluetooth Low Energy. Wired interfaces, the internet as a network and the general phrase wireless communication do not count.",
      ("Wibree", "радиотехнологию с малым потреблением энергии разработала Nokia в 2006 году под названием Wibree, а в декабре 2009 года её включили в Bluetooth 4.0 под именем Bluetooth Low Energy",
       "Nokia developed this low-power radio technology in 2006 under the name Wibree, and in December 2009 it was integrated into Bluetooth 4.0 as Bluetooth Low Energy")),
]

write_day(18, rare, OUT, EN_OUT, "gen_it_day18.py")
