"""Generate content/it/days/day13.json and content/it/en/day13_en.txt (IT Edition day 13 = 2027-01-13).

Usage (from the project folder):
    python scripts/it/gen_it_day13.py content/it/days/day13.json content/it/en/day13_en.txt
    python scripts/add_en.py content/it/days/day13.json content/it/en/day13_en.txt
    python scripts/it/verify_it_day.py content/it/days/day13.json

Prompts: content/it/candidates_days7-30.json, ids i13r1..i13r7. Spec: docs/IT_EDITION_ANSWERS_SPEC.md.
Answer line: Ru | ru aliases | share | En | en aliases (En / En aliases may be omitted: it_fill_d12_13.fill).
Shares are eyeball estimates (unverified). Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402
from it_fill_d12_13 import fill  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i13r1 LLM term ----------------
# Golden: en.wikipedia.org/wiki/Stochastic_parrot (read 2026-12-31): the term comes from the 2021 paper "On the
# Dangers of Stochastic Parrots: Can Language Models Be Too Big?" by Timnit Gebru, Emily M. Bender, Angelina
# McMillan-Major and Margaret Mitchell, presented at the 2021 ACM FAccT conference; "the word 'parrot' refers to the
# ability of parrots to mimic human speech."
R1 = fill("""
Токен | token, токены, tokens | 0.2 | Token | tokens
Галлюцинация | hallucination, галлюцинации, галюцинация | 0.17 | Hallucination | hallucinations
Промпт | prompt, запрос, промт | 0.1 | Prompt | prompts
Контекстное окно | context window, окно контекста, контекст, context | 0.07 | Context window | context, context length
Трансформер | transformer, трансформеры | 0.06 | Transformer | transformers
Дообучение | fine-tuning, fine tuning, файнтюнинг, файн тюнинг, файнтьюнинг, finetuning | 0.05 | Fine-tuning | finetuning, fine tuning
Эмбеддинг | embedding, embeddings, эмбединг, векторное представление | 0.04 | Embedding | embeddings
Внимание | attention, механизм внимания, self-attention, self attention, аттеншн, самовнимание | 0.04 | Attention | self-attention, self attention
Температура | temperature | 0.03 | Temperature |
RAG | рэг, рег, retrieval augmented generation, генерация с дополнением поиском | 0.03 | RAG | retrieval augmented generation
Параметры | parameters, число параметров, миллиарды параметров | 0.025 | Parameters | parameter count
Веса | weights, весы модели | 0.02 | Weights | model weights
LoRA | лора, low rank adaptation | 0.015 | LoRA | low rank adaptation
RLHF | рлхф, reinforcement learning from human feedback, обучение с подкреплением от обратной связи людей | 0.015 | RLHF | reinforcement learning from human feedback
Инференс | inference, вывод, выполнение модели | 0.015 | Inference |
Предобучение | pretraining, pre-training, pre training | 0.01 | Pretraining | pre-training, pre training
Промпт-инжиниринг | prompt engineering, инженерия промптов, промпт инжиниринг | 0.015 | Prompt engineering | prompt engineer
Цепочка рассуждений | chain of thought, cot, chain-of-thought, цепочка мыслей | 0.012 | Chain of thought | cot, chain-of-thought
Zero-shot | зеро шот, zero shot, без примеров | 0.01 | Zero-shot | zero shot
Few-shot | фью шот, few shot, несколько примеров | 0.01 | Few-shot | few shot
Обучение в контексте | in-context learning, in context learning, icl | 0.006 | In-context learning | in context learning, icl
Выравнивание | alignment, алайнмент | 0.012 | Alignment |
Джейлбрейк | jailbreak, взлом промптом, jail break | 0.012 | Jailbreak | jail break
Токенизатор | tokenizer, токенизация, tokenization | 0.012 | Tokenizer | tokenization
BPE | бпе, byte pair encoding, byte-pair encoding | 0.004 | BPE | byte pair encoding
Квантизация | quantization, квантование, quantisation | 0.01 | Quantization | quantisation
Дистилляция | distillation, knowledge distillation, дистиляция | 0.008 | Distillation | knowledge distillation
Mixture of Experts | moe, смесь экспертов, мое | 0.008 | Mixture of Experts | moe
Законы масштабирования | scaling laws, scaling law, закон масштабирования | 0.006 | Scaling laws | scaling law
Эмерджентные способности | emergent abilities, эмерджентность, emergence, эмерджентные свойства | 0.004 | Emergent abilities | emergence
Top-p | top p, топ п, nucleus sampling, ядерная выборка | 0.005 | Top-p | top p, nucleus sampling
Top-k | top k, топ к | 0.005 | Top-k | top k
Beam search | лучевой поиск, бим сёрч, beam | 0.003 | Beam search | beam
Softmax | софтмакс | 0.004 | Softmax |
Логиты | logits, логит | 0.003 | Logits | logit
Перплексия | perplexity, перплексити | 0.004 | Perplexity |
Агент | agent, ai agent, агентность, agentic, ии агент | 0.012 | Agent | ai agent, agentic
Вызов функций | function calling, tool use, tool calling, использование инструментов | 0.006 | Function calling | tool use, tool calling
MCP | model context protocol, эмси пи, протокол контекста модели | 0.004 | MCP | model context protocol
Системный промпт | system prompt, системный запрос, system message | 0.008 | System prompt | system message
Ограничители | guardrails, гардрейлы, защитные барьеры | 0.003 | Guardrails |
Угодничество | sycophancy, сикофантство, подхалимство | 0.002 | Sycophancy |
Стохастический попугай | stochastic parrot, стохастические попугаи, stochastic parrots | 0.0012 | Stochastic parrot | stochastic parrots
Грокинг | grokking, grok | 0.0015 | Grokking | grok
KV-кэш | kv cache, kv-cache, кэш ключей и значений, kv кэш | 0.003 | KV cache | kv-cache
Flash Attention | flashattention, флеш аттеншн, flash attn | 0.002 | Flash Attention | flashattention
Позиционное кодирование | positional encoding, rope, позиционные эмбеддинги, позиционные кодировки | 0.004 | Positional encoding | rope, positional embeddings
GPT | джипити, жпт, gpt-4, gpt4, чат gpt, гпт | 0.025 | GPT | gpt-4, gpt4
LLM | ллм, large language model, большая языковая модель | 0.02 | LLM | large language model
Базовая модель | foundation model, foundation models, фундаментальная модель | 0.005 | Foundation model | foundation models
Инструктивная настройка | instruction tuning, instruction-tuning, обучение инструкциям | 0.003 | Instruction tuning | instruction-tuning
SFT | сфт, supervised fine-tuning, supervised fine tuning, sft | 0.003 | SFT | supervised fine-tuning
DPO | дпо, direct preference optimization | 0.002 | DPO | direct preference optimization
Модель вознаграждения | reward model, награда модель, reward | 0.003 | Reward model | reward
Конституционный ИИ | constitutional ai, конституциональный ии | 0.0015 | Constitutional AI |
Red teaming | ред тиминг, красная команда, редтиминг | 0.003 | Red teaming | red team
Бенчмарк | benchmark, бенчмарки | 0.01 | Benchmark | benchmarks
Open weights | открытые веса, openweights, опен вейтс | 0.004 | Open weights | openweights
Рассуждающая модель | reasoning model, reasoning, модель рассуждения, ризонинг | 0.006 | Reasoning model | reasoning
Test-time compute | тест тайм компьют, вычисления при выводе, inference-time compute | 0.0012 | Test-time compute | inference-time compute
Длинный контекст | long context, длинный контекст, long-context | 0.002 | Long context | long-context
Needle in a haystack | иголка в стоге сена, нидл ин э хейстек, иголка в стоге | 0.0012 | Needle in a haystack |
Спекулятивное декодирование | speculative decoding, спекулятивная расшифровка | 0.0008 | Speculative decoding |
Векторная база данных | vector database, vector db, векторная бд, векторная база | 0.004 | Vector database | vector db
Чанкинг | chunking, чанки, чанк, chunk | 0.003 | Chunking | chunk, chunks
Промпт-инъекция | prompt injection, инъекция промпта, промпт инъекция | 0.006 | Prompt injection |
Коллапс модели | model collapse, коллапс | 0.0008 | Model collapse |
Катастрофическое забывание | catastrophic forgetting, забывание | 0.0015 | Catastrophic forgetting |
Переобучение | overfitting, оверфиттинг, over fitting | 0.006 | Overfitting | over fitting
Функция потерь | loss, loss function, лосс, потери | 0.005 | Loss | loss function
Эпоха | epoch, эпохи | 0.002 | Epoch |
Размер батча | batch size, батч, batch | 0.002 | Batch size | batch
Скорость обучения | learning rate, лёрнинг рейт, lr | 0.002 | Learning rate | lr
Градиент | gradient, gradients, градиенты | 0.002 | Gradient | gradients
Мультимодальность | multimodal, multimodality, мультимодальная модель | 0.008 | Multimodal | multimodality
Жадное декодирование | greedy decoding, greedy, жадный поиск | 0.0012 | Greedy decoding | greedy
Атака на промпт | prompt leaking, утечка промпта, prompt leak | 0.0008 | Prompt leaking | prompt leak
Мир-модель | world model, модель мира, world models | 0.0012 | World model | world models
Chinchilla | чинчилла, закон чинчиллы, chinchilla scaling | 0.0012 | Chinchilla | chinchilla scaling
""")
ROWS1 = [
    ("нейросеть", "это общее слово про нейронные сети, а не термин именно о больших языковых моделях", "neural network", "a general word for neural networks, not a term specific to large language models"),
    ("искусственный интеллект", "это общее название области, а не термин о больших языковых моделях", "artificial intelligence", "a name of the whole field, not a term about large language models"),
    ("ии", "это общее название области, а не термин о больших языковых моделях", "ai", "a name of the whole field, not a term about large language models"),
    ("бот", "это общее слово, а не термин о больших языковых моделях", "bot", "a general word, not a term about large language models"),
    ("chatgpt", "это название конкретного продукта, а не термин", "a product name, not a term"),
    ("openai", "это название компании, а не термин", "a company name, not a term"),
    ("алгоритм", "это слишком общее слово", "algorithm", "too general a word"),
    ("python", "это язык программирования, а не термин о больших языковых моделях", "a programming language, not a term about large language models"),
    ("data science", "это название области, а не термин о больших языковых моделях", "a name of a field, not a term about large language models"),
]

# ---------------- i13r2 DeepMind AI system ----------------
# Golden: en.wikipedia.org/wiki/AlphaTensor (read 2026-12-31): AlphaTensor found a 4x4 matrix multiplication method
# "using 47 multiplication operations" over GF(2), fewer than the 49 of recursive Strassen; the research was "described
# in a paper published in Nature in October 2022."
R2 = fill("""
AlphaGo | альфаго, альфа го, alpha go, alphago zero, alphago master | 0.3 | AlphaGo | alpha go, alphago zero, alphago master
AlphaFold | альфафолд, альфа фолд, alpha fold, alphafold 2, alphafold2, alphafold 3 | 0.2 | AlphaFold | alpha fold, alphafold 2, alphafold 3
AlphaZero | альфазеро, альфа зеро, alpha zero | 0.1 | AlphaZero | alpha zero
Gemini | джемини, гемини, google gemini, gemini ultra, gemini pro, gemini 2.5 | 0.05 | Gemini | google gemini, gemini ultra, gemini pro
AlphaStar | альфастар, альфа стар, alpha star | 0.04 | AlphaStar | alpha star
AlphaCode | альфакод, альфа код, alpha code, alphacode 2 | 0.02 | AlphaCode | alpha code, alphacode 2
MuZero | мюзеро, му зеро, mu zero | 0.02 | MuZero | mu zero
AlphaGeometry | альфагеометри, альфа геометри, alpha geometry | 0.015 | AlphaGeometry | alpha geometry
AlphaProof | альфапруф, альфа пруф, alpha proof | 0.01 | AlphaProof | alpha proof
AlphaEvolve | альфаэволв, альфа эволв, alpha evolve | 0.008 | AlphaEvolve | alpha evolve
Gato | гато | 0.006 | Gato |
Chinchilla | чинчилла | 0.005 | Chinchilla |
Gopher | гофер | 0.005 | Gopher |
WaveNet | вейвнет, вэйвнет, wave net | 0.01 | WaveNet | wave net
DQN | dqn, deep q network, deep q-network, дикьюэн, глубокая q сеть | 0.012 | DQN | deep q network, deep q-network
Flamingo | фламинго | 0.004 | Flamingo |
Perceiver | персивер, перцептрон персивер | 0.002 | Perceiver |
Genie | джини | 0.004 | Genie |
Veo | вео | 0.01 | Veo |
Gemma | джемма, гемма | 0.01 | Gemma |
GraphCast | график каст, графкаст, graph cast | 0.004 | GraphCast | graph cast
GNoME | гном, gnome | 0.0025 | GNoME | gnome
AlphaDev | альфадев, альфа дев, alpha dev | 0.0025 | AlphaDev | alpha dev
AlphaMissense | альфамиссенс, альфа миссенс, alpha missense | 0.0025 | AlphaMissense | alpha missense
AlphaTensor | альфатензор, альфа тензор, alpha tensor | 0.0006 | AlphaTensor | alpha tensor
AlphaProteo | альфапротео, альфа протео, alpha proteo | 0.0008 | AlphaProteo | alpha proteo
AlphaChip | альфачип, альфа чип, alpha chip | 0.0012 | AlphaChip | alpha chip
AlphaQubit | альфакубит, альфа кубит, alpha qubit | 0.0006 | AlphaQubit | alpha qubit
Agent57 | agent 57, агент 57 | 0.0012 | Agent57 | agent 57
Differentiable Neural Computer | dnc, дифференцируемый нейронный компьютер, дифференцируемый нейрокомпьютер | 0.0015 | Differentiable Neural Computer | dnc
Neural Turing Machine | нейронная машина тьюринга, ntm, нейронная тьюринг машина | 0.0012 | Neural Turing Machine | ntm
SIMA | сима, sima agent | 0.0008 | SIMA | sima agent
RT-2 | rt2, рт 2, robotic transformer 2 | 0.0008 | RT-2 | rt2, robotic transformer 2
Sparrow | спарроу, воробей | 0.0015 | Sparrow |
SynthID | синтид, synth id | 0.0015 | SynthID | synth id
Ithaca | итака | 0.0012 | Ithaca |
DeepNash | дипнэш, дип нэш, deep nash | 0.0006 | DeepNash | deep nash
Lyria | лирия, лириа | 0.002 | Lyria |
FunSearch | фанcерч, fun search, фан серч | 0.0012 | FunSearch | fun search
TacticAI | тактикай, tactic ai | 0.0006 | TacticAI | tactic ai
GenCast | генкаст, gen cast | 0.0006 | GenCast | gen cast
IMPALA | импала | 0.0008 | IMPALA |
Rainbow | рэйнбоу, радуга | 0.0006 | Rainbow |
PonderNet | пондернет, ponder net | 0.0003 | PonderNet | ponder net
Project Astra | astra, астра, проект астра | 0.004 | Project Astra | astra
Gemini Robotics | gemini robotics, джемини роботикс | 0.001 | Gemini Robotics |
RETRO | ретро | 0.0006 | RETRO |
DeepMind Health Streams | streams, стримс, streams app | 0.0003 | Streams | streams app
Gemini Diffusion | gemini diffusion | 0.0003 | Gemini Diffusion |
AlphaGo Zero | alphago zero | 0.0
Ape-X | ape x, эйп икс | 0.0003 | Ape-X | ape x
R2D2 | r2d2, р2д2 | 0.0003 | R2D2 | r2d2
""")
R2 = "\n".join(l for l in R2.splitlines() if not l.startswith(("AlphaGo Zero", "Gemini Diffusion")))
ROWS2 = [
    ("chatgpt", "это продукт OpenAI, а не DeepMind", "a product of OpenAI, not of DeepMind"),
    ("gpt", "это модели OpenAI, а не DeepMind", "models of OpenAI, not of DeepMind"),
    ("deep blue", "это шахматный компьютер IBM, а не DeepMind", "дип блю", "an IBM chess computer, not DeepMind"),
    ("watson", "это система IBM, а не DeepMind", "ватсон", "an IBM system, not DeepMind"),
    ("bard", "это чат-бот Google, а не DeepMind", "a Google chatbot, not a DeepMind system"),
    ("llama", "это модель Meta, а не DeepMind", "a Meta model, not a DeepMind one"),
    ("claude", "это модель Anthropic, а не DeepMind", "an Anthropic model, not a DeepMind one"),
    ("bert", "это модель Google AI, а не DeepMind", "a Google AI model, not a DeepMind one"),
    ("palm", "это модель Google Research, а не DeepMind", "a Google Research model, not a DeepMind one"),
    ("tensorflow", "это библиотека, а не ИИ-система", "a library, not an AI system"),
]

# ---------------- i13r3 term from probability theory ----------------
# Golden: en.wikipedia.org/wiki/Martingale_(probability_theory) (read 2026-12-31): the word originally "referred to a
# class of betting strategies that was popular in 18th-century France"; the concept was "introduced by Paul Levy in
# 1934, though he did not formally name it"; "The term 'martingale' was introduced later by Ville (1939)."
R3 = fill("""
Математическое ожидание | expected value, мат ожидание, матожидание, мат. ожидание, ожидание, expectation, среднее значение, mean | 0.2 | Expected value | expectation, mean, expected
Дисперсия | variance, разброс | 0.15 | Variance | var
Условная вероятность | conditional probability, вероятность при условии | 0.08 | Conditional probability |
Теорема Байеса | формула байеса, байес, bayes theorem, bayes rule, правило байеса, bayes' theorem | 0.08 | Bayes' theorem | bayes theorem, bayes rule, bayes
Вероятность | probability, шанс | 0.07 | Probability | chance
Независимость | independence, независимые события, независимые величины, independent events | 0.05 | Independence | independent events
Закон больших чисел | law of large numbers, збч, lln | 0.06 | Law of large numbers | lln
Центральная предельная теорема | цпт, central limit theorem, clt, предельная теорема | 0.06 | Central limit theorem | clt
Случайная величина | random variable, св, случайная переменная | 0.05 | Random variable | rv
Стандартное отклонение | standard deviation, сигма, std, среднеквадратичное отклонение, ско | 0.03 | Standard deviation | std, sigma
Событие | event, случайное событие | 0.03 | Event | random event
Ковариация | covariance, ковариационная матрица | 0.02 | Covariance |
Корреляция | correlation, коэффициент корреляции | 0.02 | Correlation |
Функция распределения | cdf, cumulative distribution function, функция распределения вероятностей, накопленная вероятность | 0.02 | Cumulative distribution function | cdf, distribution function
Плотность вероятности | pdf, density, плотность распределения, probability density, probability density function | 0.02 | Probability density function | pdf, density
Марковская цепь | цепь маркова, markov chain, марковский процесс, markov process | 0.02 | Markov chain | markov process
Квантиль | quantile, процентиль, percentile | 0.012 | Quantile | percentile
Пространство элементарных исходов | sample space, элементарные исходы, пространство исходов, пространство событий | 0.015 | Sample space | outcome space
Сигма-алгебра | sigma algebra, σ-алгебра, сигма алгебра | 0.008 | Sigma-algebra | sigma algebra
Формула полной вероятности | law of total probability, полная вероятность, total probability | 0.012 | Law of total probability | total probability
Неравенство Чебышёва | неравенство чебышева, chebyshev inequality, чебышёв, чебышев, chebyshev's inequality | 0.01 | Chebyshev's inequality | chebyshev inequality, chebyshev
Неравенство Маркова | markov inequality, markov's inequality | 0.006 | Markov's inequality | markov inequality
Неравенство Йенсена | jensen inequality, йенсен, jensen's inequality | 0.005 | Jensen's inequality | jensen inequality, jensen
Мартингал | martingale | 0.002 | Martingale |
Энтропия | entropy, информационная энтропия | 0.01 | Entropy |
Момент | moment, начальный момент, центральный момент, моменты | 0.008 | Moment | moments
Асимметрия | skewness, коэффициент асимметрии | 0.008 | Skewness |
Эксцесс | kurtosis, куртозис | 0.008 | Kurtosis |
Характеристическая функция | characteristic function | 0.004 | Characteristic function |
Производящая функция | generating function, probability generating function, moment generating function, mgf | 0.004 | Generating function | probability generating function, moment generating function, mgf
Схема Бернулли | bernoulli trials, испытания бернулли, испытание бернулли, bernoulli process, bernoulli scheme | 0.01 | Bernoulli trials | bernoulli process, bernoulli scheme
Урновая схема | urn model, урна, urn problem, схема урн | 0.004 | Urn model | urn problem
Парадокс дней рождения | birthday paradox, birthday problem, задача о днях рождения | 0.008 | Birthday paradox | birthday problem
Парадокс Монти Холла | monty hall problem, монти холл, monty hall, задача монти холла | 0.01 | Monty Hall problem | monty hall
Задача о разорении игрока | gambler's ruin, gamblers ruin, разорение игрока | 0.002 | Gambler's ruin | gamblers ruin
Лемма Бореля-Кантелли | borel cantelli lemma, борель кантелли, лемма бореля кантелли, borel-cantelli lemma | 0.0015 | Borel-Cantelli lemma | borel cantelli lemma, borel cantelli
Закон нуля и единицы Колмогорова | kolmogorov zero one law, закон 0 1, zero-one law | 0.0008 | Kolmogorov's zero-one law | kolmogorov zero one law, zero-one law
Сходимость по вероятности | convergence in probability, сходимость вероятностей | 0.004 | Convergence in probability |
Сходимость почти наверное | almost sure convergence, почти наверное, almost surely | 0.003 | Almost sure convergence | almost surely
Слабая сходимость | weak convergence, сходимость по распределению, convergence in distribution | 0.003 | Convergence in distribution | weak convergence
Эргодичность | ergodicity, эргодическая теорема, ergodic | 0.0015 | Ergodicity | ergodic
Стационарное распределение | stationary distribution, стационарный режим, invariant distribution | 0.003 | Stationary distribution | invariant distribution
Правдоподобие | likelihood, функция правдоподобия, likelihood function | 0.012 | Likelihood | likelihood function
Априорная вероятность | prior, prior probability, априори, априорное распределение, prior distribution | 0.012 | Prior probability | prior, prior distribution
Апостериорная вероятность | posterior, posterior probability, апостериори, апостериорное распределение, posterior distribution | 0.01 | Posterior probability | posterior, posterior distribution
Совместное распределение | joint distribution, joint probability, совместная вероятность | 0.008 | Joint distribution | joint probability
Маргинальное распределение | marginal distribution, marginal probability, маргинальная вероятность, маргинализация | 0.006 | Marginal distribution | marginal probability
Несовместные события | mutually exclusive, disjoint events, взаимоисключающие события, несовместность | 0.004 | Mutually exclusive events | disjoint events
Полная группа событий | exhaustive events, partition, разбиение пространства | 0.002 | Exhaustive events | partition
Вероятностная мера | probability measure, мера вероятности | 0.003 | Probability measure |
Аксиомы Колмогорова | kolmogorov axioms, аксиоматика колмогорова | 0.006 | Kolmogorov axioms |
Теорема Муавра-Лапласа | de moivre laplace theorem, муавр лаплас, теорема муавра лапласа, moivre-laplace | 0.003 | De Moivre-Laplace theorem | de moivre laplace theorem
Неравенство Хёфдинга | hoeffding inequality, хёфдинг, hoeffding's inequality, хеффдинг | 0.0015 | Hoeffding's inequality | hoeffding inequality
Закон повторного логарифма | law of the iterated logarithm, lil | 0.0008 | Law of the iterated logarithm | lil
Броуновское движение | brownian motion, винеровский процесс, wiener process | 0.008 | Brownian motion | wiener process
Случайное блуждание | random walk, блуждание | 0.012 | Random walk |
Процесс Пуассона | poisson process, пуассоновский процесс | 0.006 | Poisson process |
Мода | mode | 0.006 | Mode |
Медиана | median | 0.012 | Median |
Размах | range | 0.002 | Range |
Доверительный интервал | confidence interval, ди | 0.008 | Confidence interval |
Гипотеза | hypothesis, нулевая гипотеза, null hypothesis | 0.006 | Null hypothesis | hypothesis
P-значение | p value, p-value, пи значение, p value | 0.006 | P-value | p value
Выборочное среднее | sample mean, выборка | 0.004 | Sample mean |
Равновозможные исходы | equally likely outcomes, классическое определение вероятности | 0.006 | Equally likely outcomes | classical probability
Геометрическая вероятность | geometric probability, задача о встрече | 0.0015 | Geometric probability |
Формула включений-исключений | inclusion exclusion, inclusion-exclusion, включения исключения | 0.002 | Inclusion-exclusion principle | inclusion exclusion
Информация по Шеннону | shannon information, self-information, собственная информация, информация | 0.0012 | Self-information | shannon information
Взаимная информация | mutual information, мутуальная информация | 0.003 | Mutual information |
Расхождение Кульбака-Лейблера | kl divergence, дивергенция кульбака лейблера, кл дивергенция, kullback leibler, kullback-leibler divergence | 0.004 | Kullback-Leibler divergence | kl divergence, kullback leibler
Ожидаемая полезность | expected utility, петербургский парадокс | 0.0015 | Expected utility |
Санкт-Петербургский парадокс | st petersburg paradox, petersburg paradox, петербургский парадокс | 0.0012 | St. Petersburg paradox | petersburg paradox
Парадокс Бертрана | bertrand paradox, bertrand's paradox | 0.0008 | Bertrand paradox | bertrand's paradox
Игра Пенни | penney's game | 0.0003 | Penney's game |
""")
R3 = "\n".join(l for l in R3.splitlines() if not l.startswith(("Игра Пенни", "Ожидаемая полезность")))
ROWS3 = [
    ("нормальное распределение", "это название распределения, а условие просит не распределения", "normal distribution", "a distribution name, which the prompt excludes"),
    ("распределение пуассона", "это название распределения, а условие просит не распределения", "poisson distribution", "a distribution name, which the prompt excludes"),
    ("биномиальное распределение", "это название распределения, а условие просит не распределения", "binomial distribution", "a distribution name, which the prompt excludes"),
    ("гауссиана", "это название распределения, а условие просит не распределения", "gaussian", "a distribution name, which the prompt excludes"),
    ("равномерное распределение", "это название распределения, а условие просит не распределения", "uniform distribution", "a distribution name, which the prompt excludes"),
    ("статистика", "это название раздела, а не термин теории вероятностей", "statistics", "the name of a field, not a term of probability theory"),
    ("матстат", "это название раздела, а не термин теории вероятностей", "mathematical statistics", "the name of a field, not a term of probability theory"),
    ("интеграл", "это термин математического анализа, а не теории вероятностей", "integral", "a calculus term, not probability theory"),
    ("производная", "это термин математического анализа, а не теории вероятностей", "derivative", "a calculus term, not probability theory"),
    ("комбинаторика", "это название раздела, а не термин теории вероятностей", "combinatorics", "the name of a field, not a term of probability theory"),
]

# ---------------- i13r4 network protocol ----------------
# Golden: en.wikipedia.org/wiki/IP_over_Avian_Carriers (read 2026-12-31): RFC 1149 was released on 1 April 1990 by
# David Waitzman as an April Fools' Day proposal; on 28 April 2001 the Bergen Linux User Group sent nine ping packets,
# each on its own pigeon, over about 3 km; four replies came back: "packet loss ratio of 55% (due to operator error)".
R4 = fill("""
HTTP | эйчтитипи, http/1.1, http 1.1, http/2, http2, http/3, http3, протокол http | 0.2 | HTTP | http/1.1, http/2, http2, http/3, http3
TCP | тсп, тисипи, tcp/ip, tcp ip | 0.15 | TCP | tcp/ip, tcp ip
IP | ип, ай пи, ipv4, ipv6, internet protocol | 0.1 | IP | ipv4, ipv6, internet protocol
HTTPS | хттпс, эйчтитипиэс | 0.08 | HTTPS |
UDP | юдп, юдипи | 0.06 | UDP |
DNS | днс, ди эн эс, domain name system | 0.05 | DNS | domain name system
FTP | фтп, эфтипи | 0.04 | FTP |
SSH | ссш, эсэсэйч, secure shell | 0.04 | SSH | secure shell
SMTP | смтп | 0.03 | SMTP |
TLS | тлс, ssl, ссл, ssl/tls, tls/ssl | 0.03 | TLS | ssl, ssl/tls
DHCP | дхцп, дхсп | 0.03 | DHCP |
ICMP | айсиэмпи, ицмп | 0.015 | ICMP |
ARP | арп | 0.015 | ARP |
POP3 | пop3, pop, поп3 | 0.012 | POP3 | pop
IMAP | имап | 0.012 | IMAP |
WebSocket | вебсокет, websockets, вебсокеты, ws, веб сокет | 0.015 | WebSocket | websockets, ws, web socket
MQTT | мктт, эмкьютити | 0.012 | MQTT |
BGP | бгп | 0.01 | BGP |
OSPF | оспф | 0.008 | OSPF |
RIP | рип, routing information protocol | 0.006 | RIP | routing information protocol
SNMP | снмп | 0.008 | SNMP |
NTP | нтп | 0.008 | NTP |
Telnet | телнет, телнэт | 0.012 | Telnet |
TFTP | тфтп | 0.004 | TFTP |
SFTP | сфтп | 0.006 | SFTP |
LDAP | лдап | 0.006 | LDAP |
Kerberos | керберос | 0.004 | Kerberos |
QUIC | квик, куик | 0.006 | QUIC |
gRPC | грпц, джи ар пи си, grpc | 0.008 | gRPC |
AMQP | амкп | 0.003 | AMQP |
CoAP | коап | 0.003 | CoAP |
RTP | ртп | 0.003 | RTP |
RTSP | ртсп | 0.003 | RTSP |
SIP | сип | 0.004 | SIP |
BitTorrent | битторрент, торрент, bittorrent protocol | 0.006 | BitTorrent | torrent
WireGuard | вайргард, вирегард | 0.004 | WireGuard |
OpenVPN | опенвпн, open vpn | 0.004 | OpenVPN | open vpn
IPsec | ipsec, айпи сек, ипсек | 0.004 | IPsec | ip sec
L2TP | л2тп | 0.002 | L2TP |
PPTP | пптп | 0.003 | PPTP |
PPP | ппп, point to point protocol | 0.003 | PPP | point to point protocol
Ethernet | эзернет, этернет, ethernet протокол | 0.012 | Ethernet |
Modbus | модбас | 0.003 | Modbus |
NFS | нфс | 0.004 | NFS |
SMB | смб, samba, самба, cifs | 0.006 | SMB | samba, cifs
RDP | рдп, remote desktop protocol | 0.006 | RDP | remote desktop protocol
VNC | внц | 0.004 | VNC |
XMPP | хмпп, jabber, джаббер | 0.003 | XMPP | jabber
IRC | ирк, internet relay chat | 0.004 | IRC | internet relay chat
Gopher | гофер | 0.002 | Gopher |
NNTP | ннтп, usenet | 0.002 | NNTP | usenet
UUCP | уукп | 0.0008 | UUCP |
X.25 | x25, х25 | 0.0012 | X.25 | x25
Frame Relay | фрейм релей | 0.0008 | Frame Relay |
ATM | атм, asynchronous transfer mode | 0.0015 | ATM | asynchronous transfer mode
MPLS | мпls, млпс | 0.002 | MPLS |
STP | спанинг три, spanning tree, spanning tree protocol, стп | 0.003 | STP | spanning tree, spanning tree protocol
LACP | лакп | 0.001 | LACP |
HSRP | хсрп | 0.0008 | HSRP |
VRRP | врррп | 0.0008 | VRRP |
IGMP | игмп | 0.0012 | IGMP |
SCTP | сктп | 0.001 | SCTP |
DCCP | дсспп | 0.0004 | DCCP |
RADIUS | радиус | 0.0015 | RADIUS |
TACACS+ | tacacs, такакс | 0.0006 | TACACS+ | tacacs
SOAP | соап | 0.004 | SOAP |
WebRTC | вебртц, web rtc, веб ртс | 0.006 | WebRTC | web rtc
Matrix | матрикс | 0.0015 | Matrix protocol | matrix
Signal Protocol | сигнал протокол, signal, протокол signal | 0.0012 | Signal Protocol | signal
Zigbee | зигби | 0.003 | Zigbee |
LoRaWAN | лора ван, lora, лора | 0.002 | LoRaWAN | lora
Z-Wave | z wave, зи вэйв | 0.0015 | Z-Wave | z wave
BACnet | бакнет | 0.0006 | BACnet |
OPC UA | opc ua, опс уа, опц уа | 0.001 | OPC UA |
NetBIOS | нетбиос | 0.001 | NetBIOS |
AppleTalk | эпплток | 0.0015 | AppleTalk |
IPX/SPX | ipx, ipx spx, ипикс | 0.001 | IPX/SPX | ipx, ipx spx
DECnet | декнет | 0.0004 | DECnet |
IP over Avian Carriers | ipoac, rfc 1149, голубиная почта, ip через голубей | 0.0006 | IP over Avian Carriers | ipoac, rfc 1149, avian carriers
Gemini | gemini protocol, джемини протокол | 0.0003 | Gemini protocol | gemini
""")
ROWS4 = [
    ("ethernet cable", "это кабель, а не протокол", "кабель", "a cable, not a protocol"),
    ("wifi", "это название технологии, а не протокол", "wi-fi", "a technology name, not a protocol"),
    ("bluetooth", "это технология, а не сетевой протокол", "блютуз", "a technology, not a network protocol"),
    ("rest", "это архитектурный стиль, а не протокол", "an architectural style, not a protocol"),
    ("graphql", "это язык запросов, а не сетевой протокол", "a query language, not a network protocol"),
    ("json", "это формат данных, а не протокол", "a data format, not a protocol"),
    ("api", "это общее понятие, а не протокол", "a general concept, not a protocol"),
    ("osi", "это модель, а не протокол", "a model, not a protocol"),
    ("vpn", "это способ соединения, а не конкретный протокол", "a way of connecting, not a specific protocol"),
    ("протокол", "нужно назвать конкретный протокол", "protocol", "name a specific protocol"),
]

# ---------------- i13r5 email service / app ----------------
# Golden: en.wikipedia.org/wiki/Eudora_(email_client) (read 2026-12-31): "developed in 1988 by Steve Dorner" at the
# University of Illinois; "named after American author Eudora Welty", inspired by her short story "Why I Live at the
# P.O."; Dorner turned the title into the slogan "Bringing the P.O. to Where You Live".
R5 = fill("""
Gmail | джимейл, гмейл, гугл почта, google mail, gmail.com, гмаил, жмейл | 0.3 | Gmail | google mail, gmail com
Outlook | аутлук, outlook.com, outlook express, ms outlook, microsoft outlook, аутлук экспресс | 0.2 | Outlook | outlook com, microsoft outlook, ms outlook
Яндекс Почта | яндекс почта, yandex mail, яндекс.почта, яндекс мейл, yandex.mail, ya.ru | 0.1 | Yandex Mail | yandex.mail, yandex mail
Mail.ru | мейл ру, майл ру, почта мейл, mail ru, mailru, мейл.ру, майл.ру | 0.1 | Mail.ru | mail ru, mailru
Yahoo Mail | яху, yahoo, ямайл, яху почта, yahoo почта | 0.05 | Yahoo Mail | yahoo
Thunderbird | тандербёрд, тандерберд, mozilla thunderbird, тундерберд | 0.04 | Thunderbird | mozilla thunderbird
Hotmail | хотмейл, hotmail.com | 0.03 | Hotmail | hotmail com
ProtonMail | протонмейл, proton mail, протон, proton, протон почта | 0.03 | Proton Mail | protonmail, proton
iCloud Mail | айклауд, icloud, айклауд почта, me.com, icloud.com | 0.02 | iCloud Mail | icloud
Apple Mail | эппл мейл, apple, почта apple, mail.app, mail app | 0.02 | Apple Mail | mail.app, mail app
Rambler | рамблер, рамблер почта, rambler.ru | 0.01 | Rambler | rambler mail
Microsoft Exchange | exchange, эксчендж, обмен, exchange server | 0.01 | Microsoft Exchange | exchange, exchange server
Lotus Notes | lotus, лотус нотс, лотус, ibm notes, ibm lotus notes | 0.008 | Lotus Notes | lotus, ibm notes
The Bat! | the bat, бэт, bat, зе бэт, летучая мышь | 0.012 | The Bat! | the bat, bat
Eudora | юдора, эудора | 0.0015 | Eudora |
Pegasus Mail | pegasus, пегас, pegasus mail | 0.002 | Pegasus Mail | pegasus
Mutt | мутт | 0.003 | Mutt |
Pine | пайн | 0.003 | Pine |
Alpine | альпин | 0.0025 | Alpine |
Elm | элм | 0.0012 | Elm |
Evolution | эволюшн, gnome evolution | 0.003 | Evolution | gnome evolution
KMail | кмейл, kde mail | 0.003 | KMail | kde mail
Mailspring | мейлспринг | 0.003 | Mailspring |
Spark | спарк, spark mail | 0.006 | Spark | spark mail
Superhuman | супергьюман, супер хьюман | 0.004 | Superhuman |
HEY | хей, hey.com, hey com, hey email | 0.004 | HEY | hey com, hey email
Fastmail | фастмейл, fast mail | 0.004 | Fastmail | fast mail
Tuta | tutanota, тутанота, тута | 0.004 | Tuta | tutanota
Mailbox | мейлбокс | 0.0012 | Mailbox |
Sparrow | спарроу | 0.0012 | Sparrow |
Airmail | эйрмейл | 0.002 | Airmail |
Postbox | постбокс | 0.0015 | Postbox |
Opera Mail | опера мейл, m2, opera m2 | 0.002 | Opera Mail | m2, opera m2
Windows Live Mail | live mail, лайв мейл, windows mail | 0.003 | Windows Live Mail | live mail, windows mail
Mailfence | мейлфенс | 0.0008 | Mailfence |
GMX | гмх, gmx.de, gmx mail | 0.004 | GMX | gmx mail, gmx de
Zoho Mail | зохо, зохо мейл, zoho | 0.003 | Zoho Mail | zoho
AOL Mail | aol, аол, аол мейл, aol.com | 0.012 | AOL Mail | aol
Mail.com | mail com, мейл ком | 0.002 | Mail.com | mail com
Inbox by Gmail | inbox, инбокс, инбокс от гугл | 0.004 | Inbox by Gmail | inbox
Runbox | ранбокс | 0.0004 | Runbox |
Posteo | постео | 0.0006 | Posteo |
Mailbird | мейлберд | 0.002 | Mailbird |
eM Client | эм клиент, em client, емклиент | 0.003 | eM Client | em client
Claws Mail | клаус мейл, claws, клоус | 0.0008 | Claws Mail | claws
Sylpheed | сильфид | 0.0006 | Sylpheed |
Geary | гири | 0.0008 | Geary |
Mulberry | малберри | 0.0003 | Mulberry |
Netscape Mail | нетскейп мейл, netscape, нетскейп | 0.003 | Netscape Mail | netscape
Hushmail | хашмейл | 0.0008 | Hushmail |
Ukr.net | укр нет, укрнет, ukr net | 0.003 | Ukr.net | ukr net
SquirrelMail | сквиррелмейл, squirrel mail | 0.0012 | SquirrelMail | squirrel mail
Roundcube | раундкьюб, round cube | 0.002 | Roundcube | round cube
Horde | хорд, horde webmail | 0.0008 | Horde | horde webmail
K-9 Mail | k9 mail, к9 мейл, k9 | 0.0015 | K-9 Mail | k9 mail, k9
FairEmail | фейр имейл, fair email | 0.0008 | FairEmail | fair email
BlueMail | блю мейл, blue mail | 0.002 | BlueMail | blue mail
Newton Mail | ньютон мейл, newton, cloudmagic | 0.0012 | Newton Mail | newton, cloudmagic
Edison Mail | эдисон мейл, edison | 0.0015 | Edison Mail | edison
Shortwave | шортвейв | 0.0008 | Shortwave |
Missive | мисив | 0.0004 | Missive |
Zimbra | зимбра | 0.004 | Zimbra |
Seznam | seznam email, сезнам | 0.0012 | Seznam | seznam email
Tuta Mail | | 0.0
""")
R5 = "\n".join(l for l in R5.splitlines() if not l.startswith("Tuta Mail"))
ROWS5 = [
    ("telegram", "это мессенджер, а не почтовый сервис", "a messenger, not an email service"),
    ("телеграм", "это мессенджер, а не почтовый сервис", "telegram", "a messenger, not an email service"),
    ("whatsapp", "это мессенджер, а не почтовый сервис", "a messenger, not an email service"),
    ("slack", "это корпоративный мессенджер, а не почтовый сервис", "a workplace messenger, not an email service"),
    ("mailchimp", "это сервис рассылок, а не почтовый ящик", "a newsletter service, not a mailbox"),
    ("sendgrid", "это сервис отправки писем из программ, а не почтовый ящик", "a sending API, not a mailbox"),
    ("sms", "это не электронная почта", "not email"),
    ("почта россии", "это бумажная почта, а не электронная", "russian post", "paper mail, not email"),
    ("почта", "нужно назвать конкретный сервис", "mail", "name a specific service"),
]

# ---------------- i13r6 encryption / hashing algorithm ----------------
# Golden: en.wikipedia.org/wiki/Tiny_Encryption_Algorithm (read 2026-12-31): TEA was "designed by David Wheeler and
# Roger Needham", "first presented at the Fast Software Encryption workshop in Leuven in 1994", "notable for its
# simplicity of description and implementation", and "suffers from equivalent keys" (each key has three equivalent
# keys, so the effective key size is 126 bits instead of 128).
R6 = fill("""
AES | аес, rijndael, риндаль, advanced encryption standard, aes-256, aes 256, aes-128 | 0.22 | AES | rijndael, advanced encryption standard, aes-256, aes 256
MD5 | мд5, md 5, эм ди 5, эмдэ5, md5 hash | 0.2 | MD5 | md 5
SHA-256 | sha256, ша 256, ша256, sha 256, sha2, sha-2, ша-256, sha-224, sha-384, sha-512 | 0.12 | SHA-256 | sha256, sha 256, sha2, sha-2, sha-512
RSA | рса, эрэса, rsa-2048, rsa 2048 | 0.1 | RSA | rsa-2048, rsa 2048
SHA-1 | sha1, ша 1, ша1, sha 1, ша-1 | 0.06 | SHA-1 | sha1, sha 1
DES | дес, data encryption standard | 0.03 | DES | data encryption standard
Triple DES | 3des, 3 des, tdes, тройной des, тройной дес, des-ede | 0.015 | Triple DES | 3des, tdes
bcrypt | бикрипт, би крипт, бикрипт хеш | 0.03 | bcrypt |
Blowfish | блоуфиш, блофиш | 0.015 | Blowfish |
Twofish | твофиш | 0.008 | Twofish |
ChaCha20 | chacha, чача20, чача 20, чача, chacha20-poly1305 | 0.01 | ChaCha20 | chacha, chacha20-poly1305
Argon2 | аргон2, аргон 2, argon | 0.01 | Argon2 | argon
scrypt | скрипт, эскрипт | 0.006 | scrypt |
PBKDF2 | пбкдф2, pbkdf | 0.008 | PBKDF2 | pbkdf
SHA-3 | sha3, ша 3, ша3, keccak, кекчак, кеккак | 0.012 | SHA-3 | sha3, keccak
Шифр Цезаря | caesar cipher, цезарь, caesar, шифр цезарь, caesar shift | 0.06 | Caesar cipher | caesar, caesar shift
ROT13 | рот13, rot 13, рот 13 | 0.015 | ROT13 | rot 13
Шифр Виженера | vigenere cipher, виженер, vigenere, vigenère, шифр вижинера | 0.012 | Vigenère cipher | vigenere cipher, vigenere
Энигма | enigma, шифровальная машина энигма | 0.015 | Enigma | enigma machine
Одноразовый блокнот | one-time pad, otp, one time pad, шифр вернама, вернам | 0.008 | One-time pad | otp, one time pad
Шифр Атбаш | atbash, атбаш | 0.002 | Atbash |
Шифр Плейфера | playfair, плейфер, playfair cipher | 0.002 | Playfair cipher | playfair
Кузнечик | kuznyechik, kuznechik, гост р 34.12-2015, гост 34.12 | 0.015 | Kuznyechik | kuznechik, grasshopper
Магма | magma, гост 28147-89, гост 28147 | 0.008 | Magma | gost 28147-89
Стрибог | streebog, stribog, гост 34.11, гост р 34.11-2012, streebog hash | 0.01 | Streebog | stribog
RC4 | рц4, arcfour, arc4, rc 4 | 0.012 | RC4 | arcfour, arc4
RC5 | рц5 | 0.002 | RC5 |
RC6 | рц6 | 0.0012 | RC6 |
IDEA | идея, international data encryption algorithm | 0.004 | IDEA | international data encryption algorithm
CAST-5 | cast5, cast 5, cast-128, cast128 | 0.001 | CAST-5 | cast5, cast-128
Serpent | серпент | 0.003 | Serpent |
Camellia | камелия | 0.003 | Camellia |
SEED | сид | 0.0008 | SEED |
ARIA | ария | 0.0006 | ARIA |
Salsa20 | сальса20, сальса 20, salsa | 0.003 | Salsa20 | salsa
BLAKE2 | блейк2, blake, блейк, blake3, блейк3 | 0.004 | BLAKE2 | blake, blake3
RIPEMD-160 | ripemd, рипемд, ripemd160 | 0.003 | RIPEMD-160 | ripemd, ripemd160
Whirlpool | вирпул, вёрлпул | 0.002 | Whirlpool |
Tiger | тайгер, tiger hash | 0.0012 | Tiger | tiger hash
SHA-224 | sha224, sha 224 | 0.0
MD4 | мд4, md 4 | 0.002 | MD4 | md 4
MD2 | мд2, md 2 | 0.001 | MD2 | md 2
Tiny Encryption Algorithm | tea, теа, xtea, xxtea, хтеа, ксtea | 0.0022 | Tiny Encryption Algorithm | tea, xtea, xxtea
Skipjack | скипджек | 0.001 | Skipjack |
Lucifer | люцифер | 0.001 | Lucifer |
FEAL | физ, feal-4, feal-8 | 0.0006 | FEAL | feal-4, feal-8
ElGamal | эль-гамаль, эль гамаль, элгамаль, elgamal | 0.003 | ElGamal | el gamal
Rabin | рабин, rabin cryptosystem | 0.0006 | Rabin | rabin cryptosystem
Paillier | пайе, paillier cryptosystem | 0.0004 | Paillier | paillier cryptosystem
NTRU | нтру | 0.0008 | NTRU |
Kyber | кайбер, ml-kem, mlkem, ml kem | 0.002 | Kyber | ml-kem, mlkem
McEliece | мак-элис, макэлис, mceliece cryptosystem | 0.0006 | McEliece | mceliece cryptosystem
Diffie-Hellman | диффи-хеллман, диффи хеллман, dh, diffie hellman | 0.0
""")
R6 = "\n".join(l for l in R6.splitlines() if not l.startswith(("SHA-224", "Diffie-Hellman")))
ROWS6 = [
    ("base64", "это кодирование, а не шифрование и не хеширование", "an encoding, not encryption or hashing"),
    ("crc32", "это контрольная сумма, а не криптографический алгоритм", "crc", "a checksum, not a cryptographic algorithm"),
    ("jwt", "это формат токена, а не алгоритм шифрования", "a token format, not an encryption algorithm"),
    ("ssl", "это протокол, а не алгоритм", "a protocol, not an algorithm"),
    ("https", "это протокол, а не алгоритм", "a protocol, not an algorithm"),
    ("vpn", "это способ соединения, а не алгоритм", "a way of connecting, not an algorithm"),
    ("pgp", "это программа и стандарт, а не один алгоритм", "a program and standard, not a single algorithm"),
    ("gzip", "это сжатие, а не шифрование", "compression, not encryption"),
    ("zip", "это сжатие, а не шифрование", "compression, not encryption"),
    ("blockchain", "это технология, а не алгоритм шифрования", "блокчейн", "a technology, not an encryption algorithm"),
    ("шифрование", "нужно назвать конкретный алгоритм", "encryption", "name a specific algorithm"),
    ("хеш", "нужно назвать конкретный алгоритм", "hash", "name a specific algorithm"),
]

# ---------------- i13r7 Agile / Scrum term ----------------
# Golden: en.wikipedia.org/wiki/Planning_poker (read 2026-12-31): the method was "first defined and named by James
# Grenning in 2002" and later popularized by Mike Cohn in "Agile Estimating and Planning"; a typical deck uses "the
# Fibonacci sequence including a zero": 0, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89.
R7 = fill("""
Спринт | sprint, спринты, итерация, iteration | 0.2 | Sprint | sprints, iteration
Стендап | stand-up, standup, daily, дейли, стэндап, daily scrum, стенд ап, ежедневная встреча, daily standup | 0.2 | Stand-up | standup, daily, daily scrum, daily standup
Бэклог | backlog, бэклоги, product backlog, бэклог продукта, беклог | 0.12 | Backlog | product backlog
Скрам | scrum | 0.1 | Scrum |
Ретроспектива | retrospective, ретро, retro, sprint retrospective, ретроспективы | 0.08 | Retrospective | retro, sprint retrospective
Пользовательская история | user story, юзер стори, user stories, история пользователя | 0.06 | User story | user stories
Story points | сторипоинты, стори пойнты, story point, стори поинты, сторипоинт, оценка в очках | 0.04 | Story points | story point
Scrum Master | скрам мастер, скрам-мастер, скрам мастер | 0.05 | Scrum Master | scrum-master
Product Owner | продакт оунер, владелец продукта, po, продакт овнер, по | 0.04 | Product Owner | po
Kanban | канбан, канбан доска, kanban board | 0.05 | Kanban | kanban board
Планирование спринта | sprint planning, планинг, планирование, спринт планнинг, planning | 0.03 | Sprint planning | planning
Демо | sprint review, ревью спринта, review, демонстрация, sprint demo, ревью | 0.03 | Sprint review | review, sprint demo, demo
Burndown chart | бёрндаун, бернаун, диаграмма сгорания, burndown, берндаун | 0.015 | Burndown chart | burndown
Velocity | скорость команды, велосити | 0.02 | Velocity | team velocity
Эпик | epic, эпики | 0.02 | Epic | epics
Definition of Done | dod, критерии готовности, definition of done, определение готовности, готово | 0.015 | Definition of Done | dod
MVP | мвп, минимально жизнеспособный продукт, minimum viable product | 0.012 | MVP | minimum viable product
WIP-лимит | wip limit, wip, лимит wip, вип лимит | 0.006 | WIP limit | wip
Груминг | backlog refinement, grooming, refinement, рефайнмент, бэклог груминг, backlog grooming | 0.02 | Backlog refinement | grooming, refinement, backlog grooming
Инкремент | increment, продуктовый инкремент | 0.006 | Increment |
Таймбокс | timebox, time box, time-box | 0.004 | Timebox | time box, time-box
Технический долг | technical debt, tech debt, техдолг | 0.012 | Technical debt | tech debt
Экстремальное программирование | xp, extreme programming, икс пи | 0.01 | Extreme programming | xp
Парное программирование | pair programming, pair, пэр программинг | 0.012 | Pair programming | pairing
TDD | тдд, test driven development, разработка через тестирование | 0.008 | TDD | test driven development
Spike | спайк | 0.004 | Spike |
Критерии приёмки | acceptance criteria, ac, критерии приемки | 0.012 | Acceptance criteria | ac
Агильный манифест | agile manifesto, манифест agile, манифест гибкой разработки, манифест | 0.008 | Agile manifesto | manifesto
Lean | лин, бережливое производство | 0.006 | Lean | lean software development
SAFe | сейф, scaled agile framework | 0.008 | SAFe | scaled agile framework
LeSS | лесс, large scale scrum | 0.002 | LeSS | large scale scrum
Nexus | нексус | 0.0012 | Nexus |
Crystal | кристал | 0.0008 | Crystal |
DSDM | дсдм | 0.0006 | DSDM |
FDD | фдд, feature driven development | 0.001 | FDD | feature driven development
Scrumban | скрамбан | 0.0015 | Scrumban |
Cycle time | цикл тайм, время цикла | 0.004 | Cycle time |
Lead time | лид тайм | 0.004 | Lead time |
Cumulative flow diagram | cfd, диаграмма кумулятивного потока | 0.0008 | Cumulative flow diagram | cfd
Swarming | сворминг, роение | 0.0008 | Swarming |
Mob programming | моб программинг, мобинг, mobbing, групповое программирование | 0.0015 | Mob programming | mobbing
Препятствие | impediment, блокер, blocker, impediments | 0.004 | Impediment | blocker
Цель спринта | sprint goal, спринт гол | 0.008 | Sprint goal |
Нулевой спринт | sprint 0, sprint zero, спринт 0 | 0.0012 | Sprint zero | sprint 0
Release train | agile release train, art, релизный поезд | 0.0015 | Release train | agile release train
PI Planning | pi планирование, пи планинг, program increment planning | 0.0015 | PI Planning | program increment planning
T-shirt sizing | футболки, размеры футболок, оценка футболками, tshirt sizing, t shirt sizing | 0.002 | T-shirt sizing | tshirt sizing
Последовательность Фибоначчи | fibonacci, фибоначчи, fibonacci sequence | 0.004 | Fibonacci sequence | fibonacci
MoSCoW | москоу, moscow method, метод москоу | 0.003 | MoSCoW | moscow method
INVEST | инвест | 0.001 | INVEST |
Scrum of Scrums | скрам скрамов, скрам оф скрамс | 0.0008 | Scrum of Scrums |
Информационный радиатор | information radiator, инфо радиатор | 0.0012 | Information radiator |
Planning poker | покер планирования, планнинг покер, scrum poker, покер планинг, скрам покер | 0.0022 | Planning poker | scrum poker
Definition of Ready | dor, критерии готовности к работе, готовность к работе | 0.002 | Definition of Ready | dor
Велосипед спринта | | 0.0
Непрерывная интеграция | ci, continuous integration, сиай | 0.006 | Continuous integration | ci
Кросс-функциональная команда | cross-functional team, кросс функциональная команда, кросс-функциональность | 0.004 | Cross-functional team | cross functional team
Самоорганизующаяся команда | self-organizing team, self organizing team, самоорганизация, самоорганизующиеся команды | 0.004 | Self-organizing team | self organizing team
Daily Scrum | | 0.0
Дорожная карта | roadmap, роадмап, product roadmap | 0.008 | Roadmap | product roadmap
Персона | persona, user persona | 0.002 | Persona | user persona
""")
R7 = "\n".join(l for l in R7.splitlines() if not l.startswith(("Велосипед спринта", "Daily Scrum")))
ROWS7 = [
    ("waterfall", "это каскадная модель, противоположность Agile", "водопад", "the waterfall model, the opposite of Agile"),
    ("каскадная модель", "это противоположность Agile", "waterfall model", "the opposite of Agile"),
    ("jira", "это инструмент, а не термин Agile", "a tool, not an Agile term"),
    ("trello", "это инструмент, а не термин Agile", "a tool, not an Agile term"),
    ("agile", "это название самой методологии, а не её термин", "аджайл", "the name of the methodology itself, not a term from it"),
    ("devops", "это отдельная практика, а не термин Agile или Scrum", "a separate practice, not an Agile or Scrum term"),
    ("ci/cd", "это инженерная практика, а не термин Agile или Scrum", "an engineering practice, not an Agile or Scrum term"),
    ("встреча", "это слишком общее слово", "meeting", "too general a word"),
    ("митинг", "это слишком общее слово", "too general a word"),
]


def scale(block, factor, thr=0.004):
    """Scale non-leader shares >= thr so the total stays under 0.93 (keeps the leader above 0.158 after rescale)."""
    out = []
    for i, l in enumerate(block.splitlines()):
        f = l.split("|")
        if i > 0 and len(f) > 2:
            v = float(f[2])
            if v >= thr:
                f[2] = " %.5f " % (v * factor)
                l = "|".join(f)
        out.append(l)
    return "\n".join(out)


R1 = scale(R1, 0.62)
R3 = scale(R3, 0.55)
R4 = scale(R4, 0.8)
R7 = scale(R7, 0.55)

rare = [
    P("i13r1", "Назовите слово или термин, которым говорят о больших языковых моделях", "Как токен или галлюцинация",
      "Name a word or term used when talking about large language models", "Like token or hallucination",
      ["термин", "слово", "понятие"], ["term", "word", "concept", "the", "a"], R1, ROWS1,
      "Засчитывать термины, которыми описывают устройство, обучение, использование и проблемы больших языковых моделей: токен, контекстное окно, промпт, дообучение, эмбеддинг, температура, RAG, галлюцинация и так далее. Названия методов (LoRA, RLHF) и частей (трансформер, внимание) засчитывать. Названия продуктов и компаний (ChatGPT, OpenAI), общие слова об ИИ и нейросетях не засчитывать. Русская форма и английская (дообучение и fine-tuning) считаются одним ответом.",
      "Count terms used to describe how large language models are built, trained, used and fail: token, context window, prompt, fine-tuning, embedding, temperature, RAG, hallucination and so on. Names of methods (LoRA, RLHF) and of parts (transformer, attention) count. Product and company names (ChatGPT, OpenAI) and general words about AI and neural networks do not count. The Russian and English forms (дообучение and fine-tuning) are one answer.",
      ("Стохастический попугай", "это выражение пришло из статьи 2021 года «On the Dangers of Stochastic Parrots» Тимнит Гебру, Эмили Бендер, Анджелины Макмиллан-Мейджор и Маргарет Митчелл; слово «попугай» говорит о способности повторять человеческую речь без понимания",
       "the phrase comes from the 2021 paper \"On the Dangers of Stochastic Parrots\" by Timnit Gebru, Emily Bender, Angelina McMillan-Major and Margaret Mitchell; the word parrot points to mimicking human speech without understanding")),
    P("i13r2", "Назовите ИИ-систему, созданную DeepMind", "Как AlphaGo",
      "Name an AI system made by DeepMind", "Like AlphaGo",
      ["система", "модель", "ии", "deepmind", "дипмайнд"], ["system", "model", "ai", "deepmind", "the", "a"], R2, ROWS2,
      "Засчитывать ИИ-системы, модели и агентов, созданные DeepMind (в том числе Google DeepMind): AlphaGo, AlphaFold, AlphaZero, Gemini, WaveNet, DQN и другие. Версии одной системы (AlphaFold 2 и 3, AlphaGo Zero и AlphaGo) считаются одним ответом, а AlphaGo и AlphaZero разными. Системы других компаний (ChatGPT, Watson, BERT), библиотеки и общие слова не засчитывать.",
      "Count AI systems, models and agents made by DeepMind (including Google DeepMind): AlphaGo, AlphaFold, AlphaZero, Gemini, WaveNet, DQN and others. Versions of one system (AlphaFold 2 and 3, AlphaGo Zero and AlphaGo) are one answer, while AlphaGo and AlphaZero differ. Systems of other companies (ChatGPT, Watson, BERT), libraries and general words do not count.",
      ("AlphaTensor", "эта система нашла способ умножить две матрицы 4 на 4 над полем из двух элементов за 47 умножений, тогда как рекурсивный алгоритм Штрассена требует 49; статья вышла в Nature в октябре 2022 года",
       "this system found a way to multiply two 4 by 4 matrices over a two-element field with 47 multiplications, where recursive Strassen needs 49; the paper appeared in Nature in October 2022")),
    P("i13r3", "Назовите термин из теории вероятностей", "Как математическое ожидание; не название распределения",
      "Name a term from probability theory", "Like expected value; not a distribution name",
      ["термин", "понятие"], ["term", "concept", "the", "a"], R3, ROWS3,
      "Засчитывать понятия, теоремы, неравенства, парадоксы и величины теории вероятностей и близкой к ней математической статистики (математическое ожидание, дисперсия, закон больших чисел, теорема Байеса, мартингал, p-значение). Названия распределений (нормальное, Пуассона, биномиальное) не засчитывать; общие названия областей (статистика, комбинаторика) и термины других разделов математики тоже. Русская и английская формы считаются одним ответом.",
      "Count concepts, theorems, inequalities, paradoxes and quantities of probability theory and its close neighbour mathematical statistics (expected value, variance, law of large numbers, Bayes' theorem, martingale, p-value). Distribution names (normal, Poisson, binomial) do not count; general names of fields (statistics, combinatorics) and terms of other branches of mathematics do not either. The Russian and English forms are one answer.",
      ("Мартингал", "слово первоначально означало семейство стратегий ставок, популярных во Франции в XVIII веке; идею в 1934 году предложил Поль Леви, не дав ей названия, а имя ей в 1939 году дал Жан Вилль",
       "the word originally meant a family of betting strategies popular in 18th-century France; Paul Levy introduced the idea in 1934 without naming it, and Jean Ville gave it the name in 1939")),
    P("i13r4", "Назовите сетевой протокол", "Любого уровня, как HTTP или TCP",
      "Name a network protocol", "Any layer, like HTTP or TCP",
      ["протокол", "сетевой протокол"], ["protocol", "network protocol", "the", "a"], R4, ROWS4,
      "Засчитывать сетевые протоколы любого уровня: прикладные (HTTP, DNS, SMTP), транспортные (TCP, UDP, QUIC), сетевые (IP, ICMP, BGP), канальные (Ethernet, ARP), а также протоколы для устройств (MQTT, Zigbee) и VPN (WireGuard, IPsec). Версии одного протокола (HTTP/1.1, HTTP/2, HTTP/3; IPv4, IPv6) считаются одним ответом, а HTTP и HTTPS разными. Модели (OSI), форматы (JSON), стили (REST), технологии (Wi-Fi, Bluetooth) и общее слово «протокол» не засчитывать.",
      "Count network protocols of any layer: application (HTTP, DNS, SMTP), transport (TCP, UDP, QUIC), network (IP, ICMP, BGP), link (Ethernet, ARP), as well as device protocols (MQTT, Zigbee) and VPN ones (WireGuard, IPsec). Versions of one protocol (HTTP/1.1, HTTP/2, HTTP/3; IPv4, IPv6) are one answer, while HTTP and HTTPS differ. Models (OSI), formats (JSON), styles (REST), technologies (Wi-Fi, Bluetooth) and the bare word protocol do not count.",
      ("IP over Avian Carriers", "это шуточный стандарт RFC 1149 от 1 апреля 1990 года про передачу пакетов с голубями; в 2001 году норвежская группа пользователей Linux в Бергене проверила его на девяти голубях, и четыре ответа вернулись, потери 55 процентов",
       "a joke standard, RFC 1149 of 1 April 1990, about carrying packets by pigeon; in 2001 the Linux user group in Bergen, Norway tested it with nine pigeons, four replies came back, 55 percent packet loss")),
    P("i13r5", "Назовите почтовый сервис или почтовую программу", "Как Gmail или Outlook; любой эпохи",
      "Name an email service or email app", "Like Gmail or Outlook; any era",
      ["почтовый сервис", "почтовая программа", "почтовый клиент", "сервис", "программа"], ["email service", "email app", "email client", "mail", "service", "app", "the", "a"], R5, ROWS5,
      "Засчитывать сервисы электронной почты и почтовые программы любой эпохи: веб-почту (Gmail, Яндекс Почта, Mail.ru, Yahoo), клиенты (Outlook, Thunderbird, The Bat!, Apple Mail, Mutt), почтовые серверы и платформы (Exchange, Zimbra, Lotus Notes). Версии одного продукта (Outlook и Outlook Express считаются одним ответом; Looker и подобные не относятся). Мессенджеры, сервисы рассылок, SMS и бумажная почта не засчитывать.",
      "Count email services and mail programs of any era: webmail (Gmail, Yandex Mail, Mail.ru, Yahoo), clients (Outlook, Thunderbird, The Bat!, Apple Mail, Mutt), mail servers and platforms (Exchange, Zimbra, Lotus Notes). Versions of one product (Outlook and Outlook Express are one answer). Messengers, newsletter services, SMS and paper mail do not count.",
      ("Eudora", "её написал Стив Дорнер в 1988 году в Университете Иллинойса и назвал в честь писательницы Юдоры Уэлти по мотивам её рассказа «Why I Live at the P.O.»; девиз Дорнер сделал из названия рассказа: «Bringing the P.O. to Where You Live»",
       "Steve Dorner wrote it in 1988 at the University of Illinois and named it after the author Eudora Welty, after her short story \"Why I Live at the P.O.\"; he turned the story's title into the slogan \"Bringing the P.O. to Where You Live\"")),
    P("i13r6", "Назовите алгоритм шифрования или хеширования", "Как AES или MD5",
      "Name an encryption or hashing algorithm", "Like AES or MD5",
      ["алгоритм", "шифр", "хеш", "хэш"], ["algorithm", "cipher", "hash", "the", "a"], R6, ROWS6,
      "Засчитывать алгоритмы шифрования (AES, RSA, ChaCha20), классические шифры (Цезаря, Виженера, Энигма), хеш-функции (MD5, SHA-256, Стрибог) и функции хеширования паролей (bcrypt, Argon2). Версии одного семейства (SHA-2: SHA-256, SHA-512) считаются одним ответом, а SHA-1, SHA-2 и SHA-3 разными. Кодирования (Base64), контрольные суммы (CRC32), протоколы (SSL, HTTPS), форматы (JWT) и сжатие не засчитывать.",
      "Count encryption algorithms (AES, RSA, ChaCha20), classical ciphers (Caesar, Vigenere, Enigma), hash functions (MD5, SHA-256, Streebog) and password hashing functions (bcrypt, Argon2). Versions of one family (SHA-2: SHA-256, SHA-512) are one answer, while SHA-1, SHA-2 and SHA-3 differ. Encodings (Base64), checksums (CRC32), protocols (SSL, HTTPS), formats (JWT) and compression do not count.",
      ("Tiny Encryption Algorithm", "его придумали Дэвид Уилер и Роджер Нидем, представили в 1994 году в Лёвене, и он знаменит простотой записи и реализации, но у каждого ключа есть три эквивалентных, так что реальная длина ключа 126 бит вместо 128",
       "David Wheeler and Roger Needham designed it, it was presented in Leuven in 1994 and is famous for its simple description and implementation, but every key has three equivalent keys, so the real key size is 126 bits instead of 128")),
    P("i13r7", "Назовите термин из Agile или Scrum", "Как спринт или стендап",
      "Name a term from Agile or Scrum", "Like sprint or stand-up",
      ["термин", "понятие", "agile", "scrum", "скрам"], ["term", "concept", "agile", "scrum", "the", "a"], R7, ROWS7,
      "Засчитывать термины, роли, события, артефакты и практики Agile, Scrum, Kanban и близких подходов: спринт, стендап, бэклог, ретроспектива, пользовательская история, Scrum Master, Product Owner, story points, Planning poker, SAFe. Русская и английская формы считаются одним ответом (стендап и stand-up). Названия инструментов (Jira), общие слова (встреча), противоположные подходы (waterfall) и само слово Agile не засчитывать.",
      "Count terms, roles, events, artifacts and practices of Agile, Scrum, Kanban and related approaches: sprint, stand-up, backlog, retrospective, user story, Scrum Master, Product Owner, story points, planning poker, SAFe. The Russian and English forms are one answer (стендап and stand-up). Tool names (Jira), general words (meeting), opposite approaches (waterfall) and the word Agile itself do not count.",
      ("Planning poker", "метод оценки задач картами придумал и назвал Джеймс Греннинг в 2002 году, а позже его популяризировал Майк Кон; в типичной колоде числа Фибоначчи: 0, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89",
       "James Grenning first defined and named this card-based estimation method in 2002, and Mike Cohn later popularised it; a typical deck uses Fibonacci numbers: 0, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89")),
]

write_day(13, rare, OUT, EN_OUT, "gen_it_day13.py")
