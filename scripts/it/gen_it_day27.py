"""Generate content/it/days/day27.json and content/it/en/day27_en.txt (IT Edition day 27 = 2027-01-27).

Usage (from the project folder):
    python scripts/it/gen_it_day27.py content/it/days/day27.json content/it/en/day27_en.txt
    python scripts/add_en.py content/it/days/day27.json content/it/en/day27_en.txt
    python scripts/it/verify_it_day.py content/it/days/day27.json

Prompts: content/it/candidates_days7-30.json, ids i27r1..i27r7 (r8x spare not needed).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Shares are eyeball estimates (unverified). Golden facts checked on Wikipedia 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_help_d26_30 import Q, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---- i27r1 programming paradigm. Golden: en.wikipedia.org/wiki/Intentional_programming (read 2026-12-31):
# "Charles Simonyi led a Microsoft Research team in the 1990s" on intentional programming; Intentional Software co-founded 2002.
R1 = """
Object-oriented programming | ооп, объектно ориентированное программирование, объектно-ориентированное, oop, oo, объектно-ориентированное программирование, объектный | 0.27 | Object-oriented programming | oop, oo, object oriented, object-oriented, object orientation
Functional programming | функциональное, функциональное программирование, фп, fp, функциональная | 0.2 | Functional programming | fp, functional
Procedural programming | процедурное, процедурное программирование, процедурная | 0.07 | Procedural programming | procedural
Imperative programming | императивное, императивное программирование, императивная | 0.07 | Imperative programming | imperative
Declarative programming | декларативное, декларативное программирование, декларативная | 0.045 | Declarative programming | declarative
Event-driven programming | событийное, событийно-ориентированное программирование, событийное программирование, событийно ориентированное, event driven | 0.025 | Event-driven programming | event driven, event-driven
Structured programming | структурное, структурное программирование, структурная | 0.035 | Structured programming | structured
Logic programming | логическое, логическое программирование, логическая | 0.015 | Logic programming | logic, logical programming
Reactive programming | реактивное, реактивное программирование, реактивная | 0.015 | Reactive programming | reactive
Aspect-oriented programming | аспектно-ориентированное программирование, аоп, аспектное, aop, aspect oriented | 0.008 | Aspect-oriented programming | aop, aspect oriented
Concurrent programming | конкурентное программирование, конкурентное | 0.006 | Concurrent programming | concurrent
Parallel programming | параллельное программирование, параллельное | 0.007 | Parallel programming | parallel
Generic programming | обобщённое программирование, обобщенное программирование, дженерики, generics | 0.01 | Generic programming | generics, generic
Metaprogramming | метапрограммирование, мета программирование | 0.006
Dataflow programming | потоковое программирование, программирование потоков данных, dataflow | 0.004 | Dataflow programming | dataflow
Prototype-based programming | прототипное программирование, прототипное, прототипно ориентированное, prototype based, prototypal | 0.006 | Prototype-based programming | prototype based, prototypal
Component-based programming | компонентное программирование, компонентно-ориентированное, component based, component-oriented | 0.003 | Component-based programming | component based, component-oriented
Agent-oriented programming | агентно-ориентированное программирование, агентное, agent oriented | 0.0015 | Agent-oriented programming | agent oriented
Array programming | программирование массивов, векторное программирование, array-oriented, array oriented | 0.002 | Array programming | array-oriented, array oriented
Concatenative programming | конкатенативное программирование, конкатенативное | 0.001 | Concatenative programming | concatenative
Constraint programming | программирование в ограничениях, констрейнт программирование, ограничения | 0.0015 | Constraint programming | constraint, constraint-based
Literate programming | грамотное программирование, литературное программирование | 0.0012 | Literate programming | literate
Actor model | модель акторов, акторная модель, акторы, actors, actor | 0.004 | Actor model | actors, actor, actor-based
Stack-oriented programming | стековое программирование, стек-ориентированное, stack oriented, stack based | 0.001 | Stack-oriented programming | stack oriented, stack based
Automata-based programming | автоматное программирование, программирование на автоматах, state machine programming, finite state machine | 0.001 | Automata-based programming | state machine programming, finite state machine
Probabilistic programming | вероятностное программирование | 0.0008 | Probabilistic programming | probabilistic
Differentiable programming | дифференцируемое программирование | 0.0006 | Differentiable programming | differentiable
Quantum programming | квантовое программирование | 0.0008 | Quantum programming | quantum
Domain-specific programming | предметно-ориентированное программирование, dsl, domain specific, domain-specific language | 0.003 | Domain-specific programming | dsl, domain specific, domain-specific language
Data-oriented programming | data oriented, data-oriented design, dod, ориентированное на данные программирование | 0.004 | Data-oriented programming | data oriented, data-oriented design, dod
Design by contract | контрактное программирование, программирование по контракту, dbc, contract programming | 0.002 | Design by contract | dbc, contract programming
Flow-based programming | fbp, программирование на основе потоков, flow based | 0.0012 | Flow-based programming | fbp, flow based
Reflective programming | рефлексивное программирование, рефлексия, reflection | 0.001 | Reflective programming | reflection, reflective
Rule-based programming | продукционное программирование, rule based, программирование на правилах | 0.0015 | Rule-based programming | rule based
Class-based programming | классовое программирование, class based, class-oriented, классовое | 0.003 | Class-based programming | class based, class-oriented
Modular programming | модульное программирование, модульное | 0.005 | Modular programming | modular
Message passing | передача сообщений, message-passing, message oriented | 0.0008 | Message passing | message-passing, message oriented
Tacit programming | point-free, бесточечный стиль, point free, tacit | 0.0008 | Tacit programming | point-free, point free, tacit
Visual programming | визуальное программирование, визуальное | 0.003 | Visual programming | visual
Role-oriented programming | ролевое программирование, role oriented | 0.0005 | Role-oriented programming | role oriented
Context-oriented programming | контекстно-ориентированное программирование, cop, context oriented | 0.0005 | Context-oriented programming | cop, context oriented
Subject-oriented programming | субъектно-ориентированное программирование, subject oriented | 0.0005 | Subject-oriented programming | subject oriented
Symbolic programming | символьное программирование, символическое | 0.0008 | Symbolic programming | symbolic
Template metaprogramming | шаблонное метапрограммирование, шаблонное программирование, templates | 0.001 | Template metaprogramming | templates, template programming
Intentional programming | интенциональное программирование, намеренное программирование, intentional | 0.0012 | Intentional programming | intentional
Monadic programming | монадическое программирование, монады | 0.0004 | Monadic programming | monads, monadic
Object-based programming | объектное программирование, объектно-базированное, object based | 0.002 | Object-based programming | object based
Lazy programming | ленивые вычисления, ленивое программирование, lazy evaluation, lazy | 0.0012 | Lazy programming | lazy evaluation, lazy
Recursive programming | рекурсивное программирование, рекурсия, recursion, recursive | 0.002 | Recursive programming | recursion, recursive
"""
ROWS1 = [
    ("agile", "это методология разработки, а не парадигма программирования", "a development methodology, not a programming paradigm"),
    ("scrum", "это методология управления, а не парадигма программирования", "a management methodology, not a programming paradigm"),
    ("waterfall", "это модель процесса разработки, а не парадигма", "a process model, not a paradigm"),
    ("python", "это язык программирования, а не парадигма", "a programming language, not a paradigm"),
    ("java", "это язык программирования, а не парадигма", "a programming language, not a paradigm"),
    ("devops", "это культура и практики, а не парадигма программирования", "a culture and practice, not a programming paradigm"),
]

# ---- i27r2 character encoding. Golden: en.wikipedia.org/wiki/PETSCII (read 2026-12-31): PETSCII was first used by the
# Commodore PET (1977) and was designed largely by Leonard Tramiel and Chuck Peddle.
R2 = """
UTF-8 | utf8, ютф-8, ютф 8, юникод utf-8, юникод 8 | 0.32 | UTF-8 | utf8
ASCII | аски, аскии, ascii-7, us-ascii, us ascii | 0.14 | ASCII | us-ascii, us ascii, ascii-7
Windows-1251 | cp1251, win1251, win-1251, cp 1251, windows 1251, виндовс 1251, винд 1251 | 0.1 | Windows-1251 | cp1251, win1251, win-1251, cp 1251, windows 1251
KOI8-R | кои-8, кои8, кои 8, кои8-р, koi8, koi-8, koi8r, кои-8р | 0.07 | KOI8-R | koi8, koi-8, koi8r
UTF-16 | utf16, ютф-16, юникод 16 | 0.06 | UTF-16 | utf16
CP866 | dos 866, alt, cp 866, ibm866, альтернативная кодировка, dos-866, 866 | 0.03 | CP866 | dos 866, cp 866, ibm866, 866
ISO-8859-1 | latin-1, latin1, iso 8859 1, латин-1, iso8859-1 | 0.03 | ISO-8859-1 | latin-1, latin1, iso 8859 1, iso8859-1
Windows-1252 | cp1252, win1252, windows 1252 | 0.02 | Windows-1252 | cp1252, win1252, windows 1252
UTF-32 | utf32, ютф-32 | 0.012 | UTF-32 | utf32
EBCDIC | эбцдик, ebcdic-500 | 0.01 | EBCDIC | ebcdic-500
UCS-2 | ucs2, юцс-2, ucs 2 | 0.01 | UCS-2 | ucs2, ucs 2
Shift JIS | sjis, shift-jis, shift_jis, шифт джис | 0.006 | Shift JIS | sjis, shift-jis
CP437 | ibm437, cp 437, dos latin us, code page 437 | 0.006 | CP437 | ibm437, cp 437, code page 437
Big5 | big-5, биг5 | 0.004 | Big5 | big-5
GB2312 | gb 2312, гб2312 | 0.004 | GB2312 | gb 2312
GBK | гбк | 0.003 | GBK |
GB18030 | gb 18030 | 0.003 | GB18030 | gb 18030
MacRoman | mac roman, macintosh, mac os roman | 0.004 | MacRoman | mac roman, mac os roman
KOI8-U | кои8-у, koi8u, кои-8у | 0.004 | KOI8-U | koi8u
Windows-1250 | cp1250, win1250, windows 1250 | 0.004 | Windows-1250 | cp1250, win1250, windows 1250
Baudot code | код бодо, бодо, baudot, ita2, ита2 | 0.004 | Baudot code | baudot, ita2
UTF-7 | utf7, ютф-7 | 0.003 | UTF-7 | utf7
ISO-8859-15 | latin-9, latin9, iso 8859 15, iso8859-15 | 0.003 | ISO-8859-15 | latin-9, latin9, iso 8859 15
ISO-8859-2 | latin-2, latin2, iso 8859 2, iso8859-2 | 0.003 | ISO-8859-2 | latin-2, latin2, iso 8859 2
EUC-JP | euc jp | 0.003 | EUC-JP | euc jp
CP850 | ibm850, cp 850, dos latin 1 | 0.003 | CP850 | ibm850, cp 850
EUC-KR | euc kr | 0.002 | EUC-KR | euc kr
ISO-8859-5 | iso 8859 5, iso8859-5, cyrillic iso | 0.005 | ISO-8859-5 | iso 8859 5, iso8859-5
MacCyrillic | mac cyrillic, макинтош кириллица | 0.001 | MacCyrillic | mac cyrillic
KOI-7 | кои-7, кои7, koi7 | 0.0008 | KOI-7 | koi7
ISO 646 | iso646, iso-646, iso 646 irv | 0.0012 | ISO 646 | iso646, iso-646
ISO-2022-JP | iso 2022 jp, jis, jis x 0208 | 0.001 | ISO-2022-JP | iso 2022 jp
TIS-620 | tis 620, thai tis | 0.0008 | TIS-620 | tis 620
ISCII | индийская кодировка | 0.0005 | ISCII |
PETSCII | петскии, commodore petscii, petscii commodore | 0.0012 | PETSCII | commodore petscii
ATASCII | атаскии | 0.0008 | ATASCII |
FIELDATA | филдата | 0.0006 | FIELDATA |
BCDIC | бцдик | 0.0004 | BCDIC |
Radix-50 | radix 50, rad50, радикс 50 | 0.0006 | Radix-50 | radix 50, rad50
GSM 03.38 | gsm-7, gsm 7, gsm7, gsm 7 bit, gsm 03 38, gsm charset | 0.0012 | GSM 03.38 | gsm-7, gsm 7, gsm7, gsm 7 bit, gsm charset
UCS-4 | ucs4, юцс-4, ucs 4 | 0.001 | UCS-4 | ucs4, ucs 4
CESU-8 | cesu8 | 0.0004 | CESU-8 | cesu8
Modified UTF-8 | m-utf-8, mutf-8, модифицированный utf-8 | 0.0006 | Modified UTF-8 | mutf-8, m-utf-8
UTF-EBCDIC | utf ebcdic | 0.0004 | UTF-EBCDIC | utf ebcdic
HZ | hz-gb-2312, hz gb 2312 | 0.0003 | HZ | hz-gb-2312, hz gb 2312
TSCII | тscii | 0.0003 | TSCII |
VISCII | вискии | 0.0003 | VISCII |
ISO-8859-7 | iso 8859 7, greek iso | 0.0006 | ISO-8859-7 | iso 8859 7
ISO-8859-9 | latin-5, latin5, iso 8859 9 | 0.001 | ISO-8859-9 | latin-5, latin5, iso 8859 9
Windows-1254 | cp1254, win1254 | 0.0008 | Windows-1254 | cp1254, win1254
Windows-1256 | cp1256, win1256 | 0.0008 | Windows-1256 | cp1256, win1256
ArmSCII | armscii-8, armscii 8 | 0.0003 | ArmSCII | armscii-8, armscii 8
Windows-1253 | cp1253, win1253 | 0.0005 | Windows-1253 | cp1253, win1253
Windows-1257 | cp1257, win1257, cp 1257 | 0.0005 | Windows-1257 | cp1257, win1257
CP855 | ibm855, cp 855 | 0.0006 | CP855 | ibm855, cp 855
CP737 | ibm737, cp 737 | 0.0003 | CP737 | ibm737, cp 737
"""
ROWS2 = [
    ("unicode", "Юникод это стандарт набора символов, а не кодировка; нужна конкретная кодировка (UTF-8, UTF-16)", "Unicode is a character set standard, not an encoding; name a specific encoding (UTF-8, UTF-16)"),
    ("base64", "Base64 это способ представить двоичные данные текстом, а не кодировка символов", "Base64 turns binary data into text, it is not a character encoding"),
    ("hex", "шестнадцатеричная запись это система счисления, а не кодировка символов", "hexadecimal is a number notation, not a character encoding"),
    ("морзе", "азбука Морзе это не кодировка компьютерных символов", "morse", "Morse code is not a computer character encoding"),
    ("url encoding", "процентное кодирование URL это не кодировка символов", "percent encoding of URLs is not a character encoding"),
    ("html entities", "HTML-сущности это не кодировка символов", "HTML entities are not a character encoding"),
    ("кириллица", "это алфавит, а не кодировка", "cyrillic", "an alphabet, not an encoding"),
]

# ---- i27r3 reinforcement learning term. Golden: en.wikipedia.org/wiki/State-action-reward-state-action (read 2026-12-31):
# "The alternative name SARSA, proposed by Rich Sutton, was only mentioned as a footnote."
R3 = """
Reward | награда, вознаграждение, reward function, функция награды, функция вознаграждения | 0.26 | Reward | reward function
Q-learning | q learning, ку-обучение, q-обучение, ку обучение, q обучение, q-learning algorithm | 0.14 | Q-learning | q learning, q-learning algorithm
Policy | политика, стратегия, policy function | 0.08 | Policy | policy function
Agent | агент | 0.07 | Agent
Environment | среда, окружение, env | 0.06 | Environment | env
State | состояние, state space, пространство состояний | 0.055 | State | state space
Action | действие, action space, пространство действий | 0.05 | Action | action space
Markov decision process | mdp, марковский процесс принятия решений, мдп, марковский процесс | 0.04 | Markov decision process | mdp
Value function | функция ценности, функция значения, v function, value-function | 0.03 | Value function | v function, value-function
Exploration | исследование, эксплорейшн | 0.02 | Exploration
Exploitation | эксплуатация, эксплуатейшн | 0.015 | Exploitation
Epsilon-greedy | эпсилон жадная, эпсилон-жадная стратегия, e-greedy, ε-greedy, epsilon greedy | 0.02 | Epsilon-greedy | e-greedy, epsilon greedy
Bellman equation | уравнение беллмана, беллман, bellman, bellman optimality | 0.02 | Bellman equation | bellman, bellman optimality
Discount factor | коэффициент дисконтирования, гамма, дисконтирование, discount, gamma | 0.015 | Discount factor | discount, gamma
DQN | deep q network, deep q-network, дкн, deep q learning | 0.02 | DQN | deep q network, deep q-network, deep q learning
Policy gradient | градиент политики, policy gradients, reinforce | 0.015 | Policy gradient | policy gradients, reinforce
PPO | proximal policy optimization, ппо | 0.015 | PPO | proximal policy optimization
Actor-critic | актор критик, актор-критик, actor critic | 0.01 | Actor-critic | actor critic
Episode | эпизод | 0.01 | Episode
Multi-armed bandit | многорукий бандит, бандит, bandit, k-armed bandit | 0.008 | Multi-armed bandit | bandit, k-armed bandit
Temporal difference | td, td learning, td-обучение, временные разности, td обучение | 0.006 | Temporal difference | td, td learning
Experience replay | replay buffer, буфер воспроизведения, повтор опыта, буфер опыта, replay memory | 0.005 | Experience replay | replay buffer, replay memory
Value iteration | итерация по значениям, итерации ценности, итерация ценности | 0.005 | Value iteration
Return | возврат, отдача, суммарная награда, cumulative reward | 0.005 | Return | cumulative reward
Policy iteration | итерация по политикам, итерации политики, итерация политики | 0.004 | Policy iteration
Model-free | model free, безмодельное обучение, безмодельный | 0.004 | Model-free | model free
RLHF | обучение с подкреплением от человеческой обратной связи, рлхф | 0.004 | RLHF
Q-table | q table, ку-таблица, q-таблица, таблица q | 0.004 | Q-table | q table
Trajectory | траектория, rollout | 0.004 | Trajectory | rollout
A3C | asynchronous advantage actor critic, а3с | 0.004 | A3C | asynchronous advantage actor critic
A2C | advantage actor critic | 0.004 | A2C | advantage actor critic
Monte Carlo | монте карло, монте-карло, monte carlo methods, monte carlo control | 0.004 | Monte Carlo | monte carlo methods
Model-based | model based, модельное обучение, основанное на модели | 0.003 | Model-based | model based
Markov property | марковское свойство, марковость | 0.003 | Markov property
On-policy | on policy, внутриполитический | 0.003 | On-policy | on policy
Off-policy | off policy, внеполитический | 0.003 | Off-policy | off policy
Imitation learning | имитационное обучение, имитация, behavioral cloning, behaviour cloning, клонирование поведения | 0.003 | Imitation learning | behavioral cloning, behaviour cloning
Advantage | преимущество, advantage function, функция преимущества | 0.003 | Advantage | advantage function
SARSA | сарса, sarsa алгоритм | 0.002 | SARSA | sarsa algorithm
Inverse reinforcement learning | обратное обучение с подкреплением, irl, inverse rl, inverse reinforcement | 0.002 | Inverse reinforcement learning | irl, inverse rl
Reward shaping | формирование награды, шейпинг награды | 0.002 | Reward shaping
Stochastic policy | стохастическая политика | 0.002 | Stochastic policy
TRPO | trust region policy optimization, трпо | 0.002 | TRPO | trust region policy optimization
DDPG | deep deterministic policy gradient, ддпг | 0.002 | DDPG | deep deterministic policy gradient
SAC | soft actor critic, soft actor-critic, сак | 0.002 | SAC | soft actor critic, soft actor-critic
Curiosity | любопытство, intrinsic motivation, внутренняя мотивация, curiosity-driven | 0.0012 | Curiosity | intrinsic motivation, curiosity-driven
UCB | upper confidence bound, ucb1, верхняя доверительная граница | 0.0012 | UCB | upper confidence bound, ucb1
Thompson sampling | сэмплирование томпсона, выборка томпсона | 0.0012 | Thompson sampling
Deterministic policy | детерминированная политика | 0.0012 | Deterministic policy
Bootstrapping | бутстрэппинг, бутстрап | 0.0015 | Bootstrapping | bootstrap
Terminal state | терминальное состояние, конечное состояние | 0.001 | Terminal state
TD3 | twin delayed ddpg, twin delayed deep deterministic | 0.001 | TD3 | twin delayed ddpg
Rainbow | rainbow dqn | 0.0008 | Rainbow | rainbow dqn
Dueling DQN | dueling network, dueling dqn network | 0.0008 | Dueling DQN | dueling network
Double Q-learning | double q learning, double dqn, ddqn | 0.0008 | Double Q-learning | double q learning, double dqn, ddqn
Eligibility trace | следы приемлемости, eligibility traces, td lambda | 0.0008 | Eligibility trace | eligibility traces, td lambda
Hindsight experience replay | her, ретроспективный повтор опыта | 0.0005 | Hindsight experience replay | her
Entropy regularization | энтропийная регуляризация, entropy bonus | 0.0006 | Entropy regularization | entropy bonus
Generalized advantage estimation | gae, обобщённая оценка преимущества | 0.0006 | Generalized advantage estimation | gae
"""
ROWS3 = [
    ("нейронная сеть", "нужен термин именно обучения с подкреплением", "neural network", "a term of reinforcement learning is needed"),
    ("градиентный спуск", "это общий метод оптимизации, а не термин обучения с подкреплением", "gradient descent", "a general optimization method, not an RL term"),
    ("supervised learning", "это другой вид машинного обучения", "обучение с учителем", "a different kind of machine learning"),
    ("openai gym", "это библиотека, а не термин", "a library, not a term"),
    ("alphago", "это конкретная система, а не термин", "a particular system, not a term"),
]

# ---- i27r4 query language. Golden: en.wikipedia.org/wiki/Query_by_Example (read 2026-12-31): Query by Example was
# developed by Moshe Zloof at IBM Research in the mid-1970s, in parallel to the development of SQL.
R4 = """
SQL | эскюэль, сиквел, эс-кью-эль, структурированный язык запросов, sql язык | 0.42 | SQL | sequel, structured query language
GraphQL | графкуэль, графql, граф кью эль, graph ql | 0.1 | GraphQL | graph ql
T-SQL | tsql, transact-sql, transact sql, т-sql, тсиквел | 0.02 | T-SQL | tsql, transact-sql, transact sql
LINQ | линк, language integrated query | 0.02 | LINQ | language integrated query
XPath | икс-пас, xpath запрос | 0.02 | XPath
Cypher | сайфер, opencypher, open cypher, cypher query language | 0.02 | Cypher | opencypher, open cypher, cypher query language
SPARQL | спаркл | 0.02 | SPARQL
KQL | kusto, kusto query language, kibana query language, квл | 0.012 | KQL | kusto, kusto query language, kibana query language
PromQL | промкл, prometheus query language, prom ql | 0.01 | PromQL | prometheus query language, prom ql
MongoDB Query Language | mql, mongodb query, mongo query, запросы mongodb, mongodb, mongo | 0.01 | MongoDB Query Language | mql, mongodb query, mongo query, mongodb, mongo
PL/SQL | plsql, пл/sql, пл эскюэль, pl sql | 0.01 | PL/SQL | plsql, pl sql
XQuery | иксквери, x query | 0.01 | XQuery | x query
HiveQL | hql hive, hive ql, hive, hive sql | 0.008 | HiveQL | hive ql, hive, hive sql
CQL | cassandra query language, cql cassandra, cassandra | 0.008 | CQL | cassandra query language, cassandra
HQL | hibernate query language, хкл | 0.008 | HQL | hibernate query language
Gremlin | гремлин, tinkerpop, apache tinkerpop | 0.006 | Gremlin | tinkerpop, apache tinkerpop
Elasticsearch Query DSL | query dsl, elasticsearch dsl, elastic dsl, es dsl, elasticsearch, elastic | 0.006 | Elasticsearch Query DSL | query dsl, elasticsearch dsl, elastic dsl, es dsl, elasticsearch, elastic
jq | джейкью, jq query | 0.006
JPQL | java persistence query language, jpa ql | 0.005 | JPQL | java persistence query language
DAX | дакс, data analysis expressions | 0.005 | DAX | data analysis expressions
Spark SQL | sparksql, спарк sql, спарк эскюэль | 0.004 | Spark SQL | sparksql
MDX | multidimensional expressions, мдх | 0.004 | MDX | multidimensional expressions
JSONPath | json path, jsonpath запрос | 0.004 | JSONPath | json path
OData | odata query, о-дата | 0.004 | OData | odata query
JQL | jira query language, jql jira, джейкьюэл | 0.004 | JQL | jira query language
PL/pgSQL | plpgsql, pl pgsql, pl/pg sql | 0.003 | PL/pgSQL | plpgsql, pl pgsql
SPL | search processing language, splunk spl, splunk | 0.003 | SPL | search processing language, splunk spl, splunk
Datalog | датолог | 0.003 | Datalog
Lucene query syntax | lucene, lucene query, lucene syntax, apache lucene, solr query | 0.003 | Lucene query syntax | lucene, lucene query, lucene syntax, apache lucene, solr query
SOQL | salesforce object query language, soql salesforce | 0.002 | SOQL | salesforce object query language
GQL | graph query language, gql standard | 0.002 | GQL | graph query language
AQL | arangodb query language, arangodb aql, arango query language | 0.002 | AQL | arangodb query language, arangodb aql
Flux | influx flux, influxdb flux, flux query | 0.002 | Flux | influx flux, influxdb flux, flux query
InfluxQL | influx ql, influx query language | 0.002 | InfluxQL | influx ql
LogQL | loki ql, loki query language, loki logql | 0.002 | LogQL | loki query language
Query by Example | qbe, запрос по образцу, запросы по образцу | 0.0012 | Query by Example | qbe
N1QL | sqlpp, couchbase n1ql | 0.0012 | N1QL | sqlpp, couchbase n1ql
ReQL | rql, rethinkdb query language, rethinkdb | 0.0012 | ReQL | rql, rethinkdb query language, rethinkdb
Presto SQL | trino sql, presto, trino | 0.0012 | Presto SQL | trino sql, presto, trino
PartiQL | partiql dynamodb, partiql aws | 0.001 | PartiQL | partiql dynamodb, partiql aws
BigQuery SQL | bigquery, googlesql, google sql | 0.001 | BigQuery SQL | bigquery, googlesql, google sql
OQL | object query language, odmg oql | 0.001 | OQL | object query language
GROQ | sanity groq, groq sanity | 0.0008 | GROQ | sanity groq
QUEL | кваел, ingres quel | 0.0006 | QUEL | ingres quel
SOSL | salesforce object search language | 0.0006 | SOSL | salesforce object search language
FQL | facebook query language, fql facebook | 0.0006 | FQL | facebook query language
YQL | yahoo query language, yql yahoo | 0.0006 | YQL | yahoo query language
DQL | dgraph query language, dgraph dql | 0.0005 | DQL | dgraph query language
EdgeQL | edge ql, edgedb query language | 0.0005 | EdgeQL | edge ql, edgedb query language
CAML | collaborative application markup language, caml query | 0.0004 | CAML | collaborative application markup language
PRQL | pipelined relational query language | 0.0004 | PRQL | pipelined relational query language
"""
ROWS4 = [
    ("python", "это язык программирования общего назначения, а не язык запросов", "a general-purpose programming language, not a query language"),
    ("json", "это формат данных, а не язык запросов", "a data format, not a query language"),
    ("nosql", "это класс баз данных, а не язык запросов", "a class of databases, not a query language"),
    ("orm", "это подход к работе с данными, а не язык запросов", "an approach to data access, not a query language"),
    ("mysql", "это СУБД, а не язык запросов (язык называется SQL)", "a database system, not a query language (the language is SQL)"),
    ("postgresql", "это СУБД, а не язык запросов (язык называется SQL)", "a database system, not a query language (the language is SQL)"),
    ("regex", "регулярные выражения это язык шаблонов, а не язык запросов к данным", "regular expressions are a pattern language, not a data query language"),
]

# ---- i27r5 project management system or task tracker. Golden: en.wikipedia.org/wiki/Phabricator (read 2026-12-31):
# "originally developed as an internal tool at Facebook overseen by Evan Priestley"; the community fork Phorge announced
# a stable release on 7 September 2022.
R5 = """
Jira | джира, atlassian jira, жира, jira software | 0.36 | Jira | atlassian jira, jira software
Trello | трелло, трелло доска | 0.2 | Trello
Asana | асана, асана менеджер | 0.06 | Asana
Notion | ноушн, нотион | 0.03 | Notion
ClickUp | кликап, click up, клик ап | 0.03 | ClickUp | click up
Monday.com | monday, мандей, monday com | 0.03 | Monday.com | monday, monday com
Redmine | редмайн, редмин | 0.025 | Redmine
YouTrack | ютрек, ютрэк, jetbrains youtrack, you track | 0.02 | YouTrack | jetbrains youtrack, you track
Azure DevOps | azure boards, ado, tfs, team foundation server | 0.02 | Azure DevOps | azure boards, ado, tfs, team foundation server
Microsoft Project | ms project, майкрософт проджект, мс проджект | 0.02 | Microsoft Project | ms project
GitHub Projects | github issues, гитхаб проекты, github project, github | 0.015 | GitHub Projects | github issues, github project, github
Linear | линеар, linear app | 0.015 | Linear | linear app
Basecamp | бейскамп, базекамп | 0.012 | Basecamp
Bitrix24 | битрикс24, битрикс, bitrix, битрикс 24, bitrix 24 | 0.012 | Bitrix24 | bitrix, bitrix 24
GitLab Issues | gitlab, гитлаб, gitlab boards | 0.01 | GitLab Issues | gitlab, gitlab boards
Wrike | райк, врайк | 0.008 | Wrike
Todoist | тудуист, тудист | 0.008 | Todoist
Bugzilla | багзилла | 0.008 | Bugzilla
Microsoft Planner | planner, ms planner, планнер | 0.006 | Microsoft Planner | planner, ms planner
Smartsheet | смартшит | 0.005 | Smartsheet
Airtable | эйртейбл | 0.005 | Airtable
Zoho Projects | zoho, зохо, zoho project | 0.005 | Zoho Projects | zoho, zoho project
Megaplan | мегаплан | 0.004
Pivotal Tracker | pivotal, пивотал, pivotaltracker | 0.004 | Pivotal Tracker | pivotal, pivotaltracker
Yandex Tracker | яндекс трекер, yandex.tracker, яндекс.трекер, трекер яндекса | 0.004 | Yandex Tracker | yandex.tracker
Teamwork | тимворк, teamwork.com, teamwork projects | 0.004 | Teamwork | teamwork.com, teamwork projects
Mantis | mantisbt, мантис, mantis bug tracker | 0.004 | Mantis | mantisbt, mantis bug tracker
Taiga | тайга, taiga.io | 0.004 | Taiga | taiga.io
OpenProject | open project, опенпроджект | 0.004 | OpenProject | open project
Shortcut | clubhouse, shortcut clubhouse, шорткат | 0.003 | Shortcut | clubhouse
Kanboard | канборд | 0.003 | Kanboard
Pyrus | пайрус, пирус | 0.002 | Pyrus
Kaiten | кайтен | 0.0015 | Kaiten
Planfix | планфикс | 0.0015 | Planfix
Phabricator | фабрикатор, фабрикейтор, phacility | 0.0012 | Phabricator | phacility
Plane | plane.so, плейн | 0.0012 | Plane | plane.so
Rally | rally software, ca agile central, agile central | 0.001 | Rally | rally software, ca agile central, agile central
Targetprocess | таргетпроцесс, target process | 0.0008 | Targetprocess | target process
VersionOne | version one | 0.0008 | VersionOne | version one
Podio | подио | 0.0008 | Podio
Freedcamp | фридкамп | 0.0008 | Freedcamp
Height | height app, height.app | 0.0006 | Height | height app, height.app
Hive | hive.com, hive project | 0.0006 | Hive | hive.com, hive project
ProofHub | пруфхаб | 0.0006 | ProofHub
Worksection | воркселекшн | 0.0006 | Worksection
TeamGantt | team gantt, тимганнт | 0.0006 | TeamGantt | team gantt
Focalboard | фокалборд | 0.0005 | Focalboard
Wekan | векан | 0.0005 | Wekan
Planka | планка | 0.0005 | Planka
Tuleap | тулап | 0.0004 | Tuleap
Productive | productive.io, продуктив | 0.0004 | Productive | productive.io
Paymo | пэймо | 0.0004 | Paymo
Nifty | nifty pm, nifty.pm | 0.0003 | Nifty | nifty pm, nifty.pm
Leantime | лeантайм | 0.0003 | Leantime
Hansoft | хансофт | 0.0003 | Hansoft
Scrumwise | скамвайз | 0.0003 | Scrumwise
"""
ROWS5 = [
    ("slack", "это мессенджер, а не трекер задач", "a messenger, not a task tracker"),
    ("confluence", "это вики для документации, а не трекер задач", "a documentation wiki, not a task tracker"),
    ("excel", "это электронные таблицы, а не система управления проектами", "a spreadsheet, not a project management system"),
    ("google sheets", "это электронные таблицы, а не система управления проектами", "a spreadsheet, not a project management system"),
    ("telegram", "это мессенджер, а не трекер задач", "a messenger, not a task tracker"),
    ("scrum", "это методология, а не система", "a methodology, not a system"),
    ("kanban", "это метод, а не система", "a method, not a system"),
]

# ---- i27r6 kind of cyberattack. Golden: en.wikipedia.org/wiki/Slowloris_(cyber_attack) (read 2026-12-31): "Slowloris is
# a type of denial of service attack tool ... It is the prototypical slow DoS attack tool"; it opens connections and
# sends partial requests, holding them open as long as possible.
R6 = """
Phishing | фишинг, фишинговая атака, phishing attack | 0.26 | Phishing | phishing attack
DDoS | ддос, ddos attack, ddos атака, распределённая атака, ддос атака, ddos-атака | 0.12 | DDoS | ddos attack, distributed denial of service
SQL injection | sql инъекция, sql-инъекция, sqli, sql внедрение, скл инъекция, инъекция sql | 0.07 | SQL injection | sqli, sql injection attack
Ransomware | шифровальщик, вымогатель, рансомваре, программа-вымогатель, вирус вымогатель, вымогатели | 0.055 | Ransomware | ransom, cryptolocker
XSS | межсайтовый скриптинг, cross site scripting, cross-site scripting, икс-эс-эс | 0.05 | XSS | cross site scripting, cross-site scripting
Man-in-the-middle | mitm, человек посередине, атака посредника, человек в середине, mitm атака, man in the middle | 0.04 | Man-in-the-middle | mitm, man in the middle
Brute force | брутфорс, перебор, перебор паролей, грубая сила, brute-force | 0.04 | Brute force | brute-force, bruteforce
Malware | вредоносное по, вредоносная программа, вредонос | 0.03 | Malware
Social engineering | социальная инженерия, социнженерия, соц инженерия | 0.03 | Social engineering
Virus | вирус, компьютерный вирус, computer virus | 0.02 | Virus | computer virus
Spear phishing | спир фишинг, целевой фишинг, spearphishing, таргетированный фишинг | 0.015 | Spear phishing | spearphishing
Zero-day exploit | zero day, уязвимость нулевого дня, 0day, 0-day, эксплойт нулевого дня, zero day attack, zero-day | 0.015 | Zero-day exploit | zero day, 0day, 0-day, zero day attack, zero-day
CSRF | межсайтовая подделка запроса, xsrf, cross site request forgery, подделка межсайтовых запросов | 0.015 | CSRF | xsrf, cross site request forgery, cross-site request forgery
Trojan | троян, троянский конь, троянская программа, trojan horse | 0.015 | Trojan | trojan horse
DoS | дос атака, denial of service, отказ в обслуживании, дос | 0.01 | DoS | dos attack, denial of service
Spyware | шпионское по, шпионская программа, шпион | 0.008 | Spyware
Credential stuffing | подстановка учётных данных, подбор по утечкам, credential stuffing attack | 0.006 | Credential stuffing
Keylogging | кейлоггер, кейлогер, keylogger, клавиатурный шпион | 0.006 | Keylogging | keylogger
Session hijacking | угон сессии, перехват сессии, session hijack, угон cookie, cookie hijacking | 0.006 | Session hijacking | session hijack, cookie hijacking
Supply chain attack | атака на цепочку поставок, supply-chain attack, атака через цепочку поставок | 0.006 | Supply chain attack | supply-chain attack
DNS spoofing | подмена dns, dns poisoning, отравление dns, dns cache poisoning, dns подмена | 0.005 | DNS spoofing | dns poisoning, dns cache poisoning
Buffer overflow | переполнение буфера, переполнение стека | 0.004 | Buffer overflow
Cryptojacking | криптоджекинг, скрытый майнинг, скрытый майнер | 0.004 | Cryptojacking
Worm | червь, компьютерный червь, сетевой червь, computer worm | 0.004 | Worm | computer worm
Dictionary attack | атака по словарю, перебор по словарю, словарная атака | 0.004 | Dictionary attack
Password spraying | распыление паролей, password spray | 0.003 | Password spraying | password spray
ARP spoofing | подмена arp, arp poisoning, arp отравление, arp-спуфинг | 0.003 | ARP spoofing | arp poisoning
IP spoofing | подмена ip, ip подмена, подмена ip-адреса | 0.003 | IP spoofing
Vishing | вишинг, голосовой фишинг | 0.003 | Vishing | voice phishing
Smishing | смишинг, sms фишинг, смс фишинг | 0.003 | Smishing | sms phishing
Rootkit | руткит | 0.003 | Rootkit
SYN flood | syn-флуд, syn flood attack, синфлуд, syn флуд | 0.003 | SYN flood | syn flooding
Prompt injection | промпт инъекция, инъекция промпта, внедрение промпта | 0.003 | Prompt injection
Insider threat | внутренняя угроза, инсайдер, инсайдерская атака, insider attack | 0.003 | Insider threat | insider attack, insider
Business email compromise | bec, компрометация деловой переписки | 0.002 | Business email compromise | bec
SIM swapping | sim swap, подмена sim, подмена сим карты, sim-своппинг, sim swap attack | 0.002 | SIM swapping | sim swap, sim swap attack
Watering hole | атака на водопой, watering hole attack | 0.002 | Watering hole | watering hole attack
Whaling | китобойный фишинг, whaling attack | 0.002 | Whaling | whaling attack
Pharming | фарминг | 0.002 | Pharming
Clickjacking | кликджекинг, ui redressing | 0.002 | Clickjacking | ui redressing
Command injection | инъекция команд, os command injection, внедрение команд | 0.002 | Command injection | os command injection
Directory traversal | обход каталогов, path traversal, обход путей | 0.002 | Directory traversal | path traversal
Replay attack | атака повторного воспроизведения, повторная атака, replay | 0.002 | Replay attack | replay
Side-channel attack | атака по сторонним каналам, spectre, meltdown, спектр, мелтдаун, side channel | 0.002 | Side-channel attack | spectre, meltdown, side channel
Rainbow table | радужные таблицы, rainbow tables, радужная таблица | 0.0015 | Rainbow table | rainbow tables
Logic bomb | логическая бомба | 0.0012 | Logic bomb
Ping of death | пинг смерти | 0.0012 | Ping of death
Evil twin | злой двойник, rogue access point, rogue ap | 0.0012 | Evil twin | rogue access point, rogue ap
Malvertising | вредоносная реклама, malicious advertising | 0.0012 | Malvertising | malicious advertising
Drive-by download | drive by download, загрузка при посещении | 0.0012 | Drive-by download | drive by download
Data poisoning | отравление данных, отравление обучающих данных, training data poisoning | 0.0012 | Data poisoning | training data poisoning
Typosquatting | тайпосквоттинг, тайпсквоттинг, url hijacking | 0.001 | Typosquatting | url hijacking
Tailgating | пигибэкинг, piggybacking | 0.001 | Tailgating | piggybacking
Slowloris | слоуарис, слоулорис, slow loris, slowloris attack | 0.0008 | Slowloris | slow loris, slowloris attack
Smurf attack | smurf, атака смурфов, смурф атака, смурф | 0.0008 | Smurf attack | smurf
Juice jacking | juice-jacking, джусджекинг | 0.0008 | Juice jacking | juice-jacking
Rowhammer | row hammer, роухаммер | 0.0008 | Rowhammer | row hammer
Cache poisoning | отравление кэша, web cache poisoning, отравление кеша | 0.0008 | Cache poisoning | web cache poisoning
Pass-the-hash | pass the hash, передача хеша, pth | 0.0008 | Pass-the-hash | pass the hash, pth
Teardrop attack | teardrop, атака teardrop | 0.0006 | Teardrop attack | teardrop
Bluejacking | блюджекинг | 0.0006 | Bluejacking
Evil maid attack | evil maid, злая горничная | 0.0006 | Evil maid attack | evil maid
Kerberoasting | керберостинг | 0.0006 | Kerberoasting
Dumpster diving | копание в мусоре, дампстер дайвинг | 0.0006 | Dumpster diving
Bluesnarfing | блюснарфинг | 0.0005 | Bluesnarfing
Cold boot attack | атака холодной перезагрузки, cold boot | 0.0005 | Cold boot attack | cold boot
DNS tunneling | dns туннелирование, туннелирование dns, dns tunnelling | 0.0005 | DNS tunneling | dns tunnelling
Magecart | магекарт | 0.0005 | Magecart
Golden ticket attack | golden ticket, золотой билет | 0.0004 | Golden ticket attack | golden ticket
"""
ROWS6 = [
    ("hacking", "нужен конкретный вид атаки, а не общее слово «взлом»", "name a specific type of attack, not the general word hacking"),
    ("взлом", "нужен конкретный вид атаки, а не общее слово «взлом»", "hack", "name a specific type of attack, not the general word hacking"),
    ("equifax", "это конкретный случай, а не вид атаки", "a particular case, not a type of attack"),
    ("wannacry", "это конкретная вредоносная программа, а не вид атаки", "a particular program, not a type of attack"),
    ("антивирус", "это защита, а не атака", "antivirus", "a defence, not an attack"),
    ("firewall", "это защита, а не атака", "брандмауэр", "a defence, not an attack"),
]

# ---- i27r7 video game studio or publisher. Golden: en.wikipedia.org/wiki/Looking_Glass_Studios (read 2026-12-31):
# founded by Paul Neurath with Ned Lerner as Blue Sky Productions in 1990, merged in 1992 into LookingGlass Technologies.
R7 = """
Ubisoft | юбисофт, убисофт, ubi soft | 0.25 | Ubisoft | ubi soft
Electronic Arts | ea, электроник артс, еа, ea games, ea sports | 0.1 | Electronic Arts | ea, ea games, ea sports
Blizzard | близзард, blizzard entertainment, близард | 0.085 | Blizzard | blizzard entertainment
Valve | вальв, валв, valve corporation | 0.06 | Valve | valve corporation
Rockstar Games | rockstar, рокстар, рокстар геймс, rockstar north | 0.06 | Rockstar Games | rockstar, rockstar north
CD Projekt Red | cd projekt, cdpr, сд проект, сд проект ред, cd project, cd project red | 0.045 | CD Projekt Red | cd projekt, cdpr, cd project, cd project red
Bethesda | бетезда, bethesda softworks, bethesda game studios | 0.04 | Bethesda | bethesda softworks, bethesda game studios
Activision | активижн, activision blizzard, активижен | 0.03 | Activision | activision blizzard
Nintendo | нинтендо | 0.03 | Nintendo
Epic Games | эпик геймс, epic, эпик | 0.02 | Epic Games | epic
Square Enix | сквер эникс, squaresoft, square, сквейр эникс | 0.02 | Square Enix | squaresoft, square
Capcom | капком | 0.02 | Capcom
FromSoftware | фромсофтвер, from software, фромсофт | 0.02 | FromSoftware | from software
Sega | сега | 0.02 | Sega
Wargaming | варгейминг, wargaming.net | 0.02 | Wargaming | wargaming.net
GSC Game World | gsc, гсц, гсс геймворлд, gsc gameworld, гсц геймворлд | 0.02 | GSC Game World | gsc, gsc gameworld
Sony Interactive Entertainment | sony, сони, playstation studios, sie, sony computer entertainment | 0.015 | Sony Interactive Entertainment | sony, playstation studios, sie, sony computer entertainment
Konami | конами | 0.015 | Konami
BioWare | байовэр, биовар | 0.015 | BioWare
Riot Games | риот геймс, riot, риот | 0.015 | Riot Games | riot
id Software | айди софтвер, ид софтвер | 0.015 | id Software
Naughty Dog | нотти дог, ноти дог | 0.01 | Naughty Dog
Bandai Namco | бандай намко, namco, намко, bandai | 0.01 | Bandai Namco | namco, bandai
Paradox Interactive | парадокс, paradox, парадокс интерактив | 0.01 | Paradox Interactive | paradox
Crytek | крайтек | 0.01 | Crytek
Supercell | суперселл | 0.01 | Supercell
Mojang | моджанг, mojang studios | 0.01 | Mojang | mojang studios
Larian Studios | ларианстудиос, larian, ларианы | 0.01 | Larian Studios | larian
Obsidian Entertainment | обсидиан, obsidian | 0.01 | Obsidian Entertainment | obsidian
Rovio | ровио, rovio entertainment | 0.01 | Rovio | rovio entertainment
Atari | атари | 0.01 | Atari
Westwood Studios | вествуд, westwood | 0.008 | Westwood Studios | westwood
LucasArts | лукасартс, lucasfilm games | 0.008 | LucasArts | lucasfilm games
Playrix | плейрикс | 0.008 | Playrix
Zynga | зинга | 0.008 | Zynga
King | кинг, king digital | 0.008 | King | king digital
Remedy Entertainment | ремеди, remedy | 0.006 | Remedy Entertainment | remedy
miHoYo | михойо, hoyoverse, хойоверс | 0.006 | miHoYo | hoyoverse
Sierra Entertainment | sierra, сьерра, sierra on-line, sierra online | 0.006 | Sierra Entertainment | sierra, sierra on-line, sierra online
Niantic | ниантик | 0.006 | Niantic
4A Games | 4а геймс, 4a, 4а | 0.005 | 4A Games | 4a
Maxis | максис | 0.005 | Maxis
Interplay | интерплей, interplay entertainment | 0.005 | Interplay | interplay entertainment
Double Fine | дабл файн, double fine productions | 0.005 | Double Fine | double fine productions
Telltale Games | теллтейл, telltale | 0.005 | Telltale Games | telltale
Gearbox | геабокс, gearbox software | 0.005 | Gearbox | gearbox software
Respawn Entertainment | респаун, respawn | 0.005 | Respawn Entertainment | respawn
1C | 1с, 1c company, 1с компани, 1с интерес | 0.005 | 1C | 1c company
Rare | рэр, rare ltd | 0.004 | Rare | rare ltd
Bullfrog | буллфрог, bullfrog productions | 0.004 | Bullfrog | bullfrog productions
Infocom | инфоком | 0.004 | Infocom
Ice-Pick Lodge | айс пик лодж, ice pick lodge | 0.004 | Ice-Pick Lodge | ice pick lodge
Nival | нивал, nival interactive | 0.004 | Nival | nival interactive
Midway | мидвей, midway games | 0.004 | Midway | midway games
Tencent | тенсент | 0.004 | Tencent
NetEase | нетизи, нетис | 0.004 | NetEase
Team17 | тим17, team 17 | 0.003 | Team17 | team 17
Core Design | кор дизайн | 0.003 | Core Design
Black Isle Studios | black isle, блэк айл | 0.003 | Black Isle Studios | black isle
Ion Storm | айон сторм | 0.003 | Ion Storm
Ensemble Studios | ансамбль, ensemble | 0.003 | Ensemble Studios | ensemble
Frogwares | фроггвейрс, фрогварес | 0.003 | Frogwares
Daedalic Entertainment | дедалик, daedalic | 0.003 | Daedalic Entertainment | daedalic
Frictional Games | фрикшнл, frictional | 0.003 | Frictional Games | frictional
Cyan Worlds | сайан, cyan, cyan inc | 0.002 | Cyan Worlds | cyan, cyan inc
Zachtronics | зачтроникс | 0.002 | Zachtronics
Acclaim Entertainment | эклейм, acclaim | 0.002 | Acclaim Entertainment | acclaim
Akella | акелла | 0.002 | Akella
Spiders | спайдерс | 0.002 | Spiders
Psygnosis | сигнозис, психоз | 0.002 | Psygnosis
Looking Glass Studios | looking glass, lookingglass technologies, looking glass technologies, лукинг гласс | 0.001 | Looking Glass Studios | looking glass, lookingglass technologies, looking glass technologies
Introversion Software | introversion, интроверсия | 0.001 | Introversion Software | introversion
Buka Entertainment | бука, buka | 0.0015 | Buka Entertainment | buka
Cinemaware | синемавер | 0.0008 | Cinemaware
Haemimont Games | haemimont, хаймонт | 0.0006 | Haemimont Games | haemimont
"""
ROWS7 = [
    ("steam", "Steam это магазин, а не студия или издатель", "a store, not a studio or publisher"),
    ("unity", "Unity это движок, а не студия-разработчик игр", "an engine, not a game studio"),
    ("unreal engine", "это движок, а не студия", "an engine, not a studio"),
    ("playstation", "это консоль, а не студия", "a console, not a studio"),
    ("xbox", "это консоль и бренд платформы, а не студия", "a console and platform brand, not a studio"),
    ("minecraft", "это игра, а не студия", "a game, not a studio"),
]

rare = [
    Q("i27r1", ["парадигма", "программирование", "парадигма программирования"], ["paradigm", "programming", "programming paradigm", "the"], R1, ROWS1,
      "Засчитывать парадигмы и стили программирования (объектно-ориентированное, функциональное, процедурное, декларативное, событийное, логическое, реактивное и более редкие, вроде конкатенативного или аспектно-ориентированного). Название с «программирование» и без него считается одним ответом. Языки (Python, Java), методологии (Agile, Scrum) и модели процесса (Waterfall) не засчитывать.",
      "Count programming paradigms and styles (object-oriented, functional, procedural, declarative, event-driven, logic, reactive and rarer ones such as concatenative or aspect-oriented). With or without the word programming it is one answer. Languages (Python, Java), methodologies (Agile, Scrum) and process models (Waterfall) do not count.",
      ("Intentional programming", "интенциональное программирование разрабатывала в 1990-х команда Microsoft Research под руководством Чарльза Симони; позже, в 2002 году, он основал Intentional Software",
       "intentional programming was developed in the 1990s by a Microsoft Research team led by Charles Simonyi, who later co-founded Intentional Software in 2002")),
    Q("i27r2", ["кодировка", "кодировка символов", "кодировка текста"], ["encoding", "character encoding", "charset", "the"], R2, ROWS2,
      "Засчитывать кодировки символов и кодовые страницы: UTF-8, ASCII, Windows-1251, КОИ-8, ISO-8859-x, CP866, UTF-16, EBCDIC, восточные (Shift JIS, GBK, Big5) и исторические (Baudot, PETSCII). Написание с дефисом, пробелом или без (UTF-8, utf8) считается одним ответом. Юникод как набор символов, Base64, шестнадцатеричная запись и азбука Морзе не засчитываются.",
      "Count character encodings and code pages: UTF-8, ASCII, Windows-1251, KOI8, ISO-8859-x, CP866, UTF-16, EBCDIC, East Asian (Shift JIS, GBK, Big5) and historic ones (Baudot, PETSCII). With a hyphen, a space or neither (UTF-8, utf8) it is one answer. Unicode as a character set, Base64, hexadecimal and Morse code do not count.",
      ("PETSCII", "кодировку PETSCII применяли компьютеры Commodore начиная с PET в 1977 году, и её в основном разработали Леонард Трамиэл и Чак Педдл",
       "PETSCII was used by Commodore computers starting with the PET in 1977, and was designed largely by Leonard Tramiel and Chuck Peddle")),
    Q("i27r3", ["термин", "обучение с подкреплением", "rl"], ["term", "reinforcement learning", "rl", "the"], R3, ROWS3,
      "Засчитывать термины, понятия и алгоритмы обучения с подкреплением: награда, политика, агент, среда, состояние, Q-learning, DQN, PPO, SARSA, функции ценности и другие. Одно понятие под разными названиями (Replay buffer и Experience replay) считается одним ответом. Общие понятия машинного обучения (нейронная сеть, градиентный спуск), другие виды обучения и конкретные системы (AlphaGo) не засчитывать.",
      "Count terms, concepts and algorithms of reinforcement learning: reward, policy, agent, environment, state, Q-learning, DQN, PPO, SARSA, value functions and others. One concept under several names (Replay buffer and Experience replay) is one answer. General machine learning notions (neural network, gradient descent), other kinds of learning and particular systems (AlphaGo) do not count.",
      ("SARSA", "название SARSA предложил Рич Саттон, и в первой публикации оно было лишь упомянуто в сноске; алгоритм обновляет оценку по цепочке состояние, действие, награда, состояние, действие",
       "the name SARSA, proposed by Rich Sutton, was only mentioned as a footnote in the original paper; the algorithm updates its estimate along the chain state, action, reward, state, action")),
    Q("i27r4", ["язык", "язык запросов", "запросы"], ["language", "query language", "queries", "the"], R4, ROWS4,
      "Засчитывать языки запросов к базам и инструментам данных: SQL и его диалекты (T-SQL, PL/SQL), GraphQL, SPARQL, Cypher, XPath, MongoDB Query Language, PromQL, KQL, LINQ и редкие (QBE, QUEL, N1QL). KQL засчитывается и как Kusto, и как Kibana Query Language. Языки программирования общего назначения, форматы (JSON), СУБД (MySQL) и ORM не засчитывать.",
      "Count query languages for databases and data tools: SQL and its dialects (T-SQL, PL/SQL), GraphQL, SPARQL, Cypher, XPath, MongoDB Query Language, PromQL, KQL, LINQ and rare ones (QBE, QUEL, N1QL). KQL counts both as Kusto and as Kibana Query Language. General-purpose programming languages, formats (JSON), database systems (MySQL) and ORMs do not count.",
      ("Query by Example", "язык Query by Example (QBE) разработал Моше Злуф в IBM Research в середине 1970-х, параллельно с SQL",
       "Query by Example (QBE) was developed by Moshe Zloof at IBM Research in the mid-1970s, in parallel to SQL")),
    Q("i27r5", ["система", "трекер", "таск трекер", "сервис", "программа"], ["system", "tracker", "task tracker", "service", "app", "the"], R5, ROWS5,
      "Засчитывать системы управления проектами, таск-трекеры и баг-трекеры: Jira, Trello, Asana, Notion, ClickUp, Redmine, YouTrack, Linear, Bitrix24, Azure DevOps, Phabricator и подобные. Модули хостингов кода (GitHub Projects, GitLab Issues) засчитываются; мессенджеры (Slack, Telegram), вики (Confluence), таблицы (Excel) и методологии (Scrum, Kanban) нет.",
      "Count project management systems, task trackers and bug trackers: Jira, Trello, Asana, Notion, ClickUp, Redmine, YouTrack, Linear, Bitrix24, Azure DevOps, Phabricator and the like. Code hosting modules (GitHub Projects, GitLab Issues) count; messengers (Slack, Telegram), wikis (Confluence), spreadsheets (Excel) and methodologies (Scrum, Kanban) do not.",
      ("Phabricator", "Phabricator сначала был внутренним инструментом Facebook под руководством Эвана Пристли; позже сообщество выпустило форк Phorge, стабильная версия которого вышла 7 сентября 2022 года",
       "Phabricator began as an internal tool at Facebook overseen by Evan Priestley; the community later forked it as Phorge, which announced a stable release on 7 September 2022")),
    Q("i27r6", ["атака", "вид атаки", "кибератака", "угроза"], ["attack", "type of attack", "cyberattack", "threat", "the"], R6, ROWS6,
      "Засчитывать виды кибератак и угроз: фишинг, DDoS, SQL-инъекция, XSS, программа-вымогатель, «человек посередине», брутфорс, социальная инженерия, троян, а также редкие (Slowloris, Smurf, Rowhammer). Вид атаки с аббревиатурой и без (DDoS, распределённая атака) считается одним ответом; DoS и DDoS разные ответы. Конкретные случаи (WannaCry, Equifax), защитные средства и общее слово «взлом» не засчитывать.",
      "Count types of cyberattacks and threats: phishing, DDoS, SQL injection, XSS, ransomware, man-in-the-middle, brute force, social engineering, trojan, and rare ones (Slowloris, Smurf, Rowhammer). An attack under its abbreviation and its full name (DDoS, distributed attack) is one answer; DoS and DDoS are different answers. Particular incidents (WannaCry, Equifax), defences and the general word hacking do not count.",
      ("Slowloris", "Slowloris это прототип инструментов медленного DoS: он открывает много соединений с веб-сервером, шлёт неполные запросы и держит соединения как можно дольше",
       "Slowloris is the prototypical slow DoS tool: it opens many connections to a web server, sends partial requests and holds the connections open as long as possible")),
    Q("i27r7", ["студия", "компания", "разработчик", "издатель"], ["studio", "company", "developer", "publisher", "the"], R7, ROWS7,
      "Засчитывать студии-разработчиков и издателей видеоигр любой страны, действующие и закрытые: Ubisoft, EA, Blizzard, Valve, Rockstar, CD Projekt Red, GSC Game World, Looking Glass Studios и другие. Студия и её подразделение (Rockstar и Rockstar North) считаются одним ответом. Платформы и магазины (Steam), движки (Unity), консоли и сами игры не засчитывать.",
      "Count video game studios and publishers of any country, active or closed: Ubisoft, EA, Blizzard, Valve, Rockstar, CD Projekt Red, GSC Game World, Looking Glass Studios and others. A studio and its division (Rockstar and Rockstar North) are one answer. Platforms and stores (Steam), engines (Unity), consoles and the games themselves do not count.",
      ("Looking Glass Studios", "Looking Glass основал Пол Нейрат вместе с Недом Лернером как Blue Sky Productions в 1990 году, а в 1992 году студия слилась с LookingGlass Technologies",
       "Looking Glass was founded by Paul Neurath with Ned Lerner as Blue Sky Productions in 1990, and merged in 1992 into LookingGlass Technologies")),
]

write_day(27, rare, OUT, EN_OUT, "gen_it_day27.py")
