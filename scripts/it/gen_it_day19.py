"""Generate content/it/days/day19.json and content/it/en/day19_en.txt (IT Edition day 19 = 2027-01-19).

Usage (from the project folder):
    python scripts/it/gen_it_day19.py content/it/days/day19.json content/it/en/day19_en.txt
    python scripts/add_en.py content/it/days/day19.json content/it/en/day19_en.txt
    python scripts/it/verify_it_day.py content/it/days/day19.json

Prompts: content/it/candidates_days7-30.json, ids i19r1..i19r7 (r8x spares skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases.
Shares are eyeball estimates (unverified), as in the main game. Golden facts were checked on 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402
from it_util_d18_21 import tune  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i19r1 AI coding assistant ----------------
# Golden: en.wikipedia.org/wiki/Tabnine (read 2026-12-31): "Tabnine was established as Codota in 2013 by Dror Weiss
# and Eran Yahav" (Tel Aviv); renamed Tabnine in May 2021; "a code completion tool which uses generative artificial
# intelligence". NOTE: its share here (0.0022) is a rarity choice for the golden slot, not a measured number.
R1 = """
GitHub Copilot | copilot, копилот, github copilot, гитхаб копилот, copilot chat | 0.25 | GitHub Copilot | copilot, copilot chat
Cursor | курсор, cursor ide, cursor ai | 0.17 | Cursor | cursor ide, cursor ai
ChatGPT | чатгпт, чат гпт, chat gpt, gpt, openai, гпт | 0.14 | ChatGPT | chat gpt, gpt, openai
Claude Code | клод код, claude, клод, claude ai, anthropic | 0.1 | Claude Code | claude, claude ai, anthropic
Gemini | джемини, gemini ai, google gemini, bard, бард | 0.03 | Gemini | gemini ai, google gemini, bard
Codex | кодекс, openai codex, codex cli | 0.03 | Codex | openai codex, codex cli
Windsurf | виндсёрф, виндсерф, windsurf ide | 0.025 | Windsurf | windsurf ide
Codeium | кодиум, кодеиум | 0.012 | Codeium |
JetBrains AI Assistant | ai assistant, jetbrains ai, джетбрейнс ai, ai assistant jetbrains | 0.015 | JetBrains AI Assistant | ai assistant, jetbrains ai
Junie | джуни, jetbrains junie | 0.006 | Junie | jetbrains junie
Amazon Q Developer | amazon q, q developer, амазон q, amazon codewhisperer, codewhisperer, кодвисперер | 0.02 | Amazon Q Developer | amazon q, q developer, amazon codewhisperer, codewhisperer
Gemini Code Assist | code assist, duet ai, google code assist | 0.006 | Gemini Code Assist | code assist, duet ai
Gemini CLI | gemini cli, джемини cli | 0.006 | Gemini CLI |
Replit Agent | replit, реплит, replit ghostwriter, ghostwriter, реплит агент | 0.012 | Replit Agent | replit, replit ghostwriter, ghostwriter
Sourcegraph Cody | cody, коди, sourcegraph | 0.005 | Sourcegraph Cody | cody, sourcegraph
Aider | эйдер, aider chat | 0.007 | Aider | aider chat
Cline | клайн | 0.006 | Cline |
Roo Code | roo, ру код, roocode, roo cline | 0.004 | Roo Code | roo, roocode
Continue | континью, continue dev, continue.dev | 0.005 | Continue | continue dev, continue.dev
Devin | девин, cognition devin | 0.012 | Devin | cognition devin
Bolt | bolt.new, болт, bolt new | 0.006 | Bolt | bolt.new, bolt new
v0 | в0, v0 vercel, v0.dev, vercel v0 | 0.007 | v0 | v0 vercel, v0.dev, vercel v0
Lovable | лавабл, ловабл, gpt engineer | 0.006 | Lovable | gpt engineer
Kiro | киро, amazon kiro | 0.003 | Kiro | amazon kiro
Trae | трэ, trae ide, tree ai | 0.004 | Trae | trae ide
Zed | зед, zed ai, zed editor | 0.004 | Zed AI | zed, zed editor
Supermaven | супермавен | 0.002 | Supermaven | super maven
Qodo | кодо, codiumai, codium, qodo gen, quodo | 0.003 | Qodo | codiumai, codium, qodo gen
DeepSeek | дипсик, deepseek coder, дипсик кодер, deep seek | 0.025 | DeepSeek | deepseek coder, deep seek
Grok | грок, xai grok | 0.008 | Grok | xai grok
Tabnine | табнайн, табнин, tab nine, codota, кодота | 0.0022 | Tabnine | tab nine, codota
Blackbox AI | blackbox, блэкбокс | 0.004 | Blackbox AI | blackbox
Phind | финд | 0.003 | Phind |
GigaCode | гигакод, sber gigacode, сбер гигакод | 0.008 | GigaCode | sber gigacode, gigacode sber
GigaChat | гигачат, giga chat | 0.01 | GigaChat | giga chat
YandexGPT | яндекс gpt, яндексгпт, яндекс гпт, алиса, yandex gpt | 0.006 | YandexGPT | yandex gpt
Yandex Code Assistant | яндекс код ассистент, yandex ai code assist, sourcecraft, yandex sourcecraft, яндекс sourcecraft | 0.003 | Yandex Code Assistant | yandex sourcecraft, sourcecraft
GitLab Duo | duo, гитлаб дуо, gitlab duo chat | 0.004 | GitLab Duo | duo, gitlab duo chat
Kite | кайт, kite ai, kite autocomplete | 0.002 | Kite | kite ai
AlphaCode | альфакод, alpha code, deepmind alphacode | 0.003 | AlphaCode | alpha code
Code Llama | кодлама, codellama, code lama | 0.005 | Code Llama | codellama
StarCoder | старкодер, star coder, starcoder2, bigcode | 0.003 | StarCoder | star coder, starcoder2, bigcode
Qwen Coder | qwen, квен, qwen code, квен кодер, qwen2.5 coder | 0.006 | Qwen Coder | qwen, qwen code, qwen2.5 coder
Codestral | кодстрал, mistral codestral | 0.004 | Codestral | mistral codestral
Jules | жюль, google jules, джулс | 0.003 | Jules | google jules
Google Antigravity | antigravity, антигравити | 0.002 | Google Antigravity | antigravity
Firebase Studio | firebase studio, project idx, idx | 0.0012 | Firebase Studio | project idx, idx
OpenHands | open hands, openhands, opendevin, open devin | 0.002 | OpenHands | open hands, opendevin
Goose | гус, block goose, goose ai | 0.001 | Goose | block goose
Amp | амп, sourcegraph amp | 0.0015 | Amp | sourcegraph amp
OpenCode | опенкод, open code, opencode ai | 0.002 | OpenCode | open code, opencode ai
Warp | варп, warp terminal, warp ai | 0.003 | Warp | warp terminal, warp ai
Augment Code | augment, аугмент | 0.002 | Augment Code | augment
Copilot Workspace | copilot workspace | 0.001 | Copilot Workspace |
IntelliCode | интелликод, visual studio intellicode, intellicode | 0.003 | IntelliCode | visual studio intellicode
Sourcery | сорсери | 0.0008 | Sourcery |
Bito | бито, bito ai | 0.0012 | Bito | bito ai
Pieces | пис, pieces for developers | 0.0008 | Pieces | pieces for developers
CodeGPT | кодгпт, code gpt | 0.0012 | CodeGPT | code gpt
Sweep | свип, sweep ai | 0.0008 | Sweep | sweep ai
Mutable AI | mutable, мьютабл | 0.0004 | Mutable AI | mutable
Perplexity | перплексити, perplexity ai | 0.005 | Perplexity | perplexity ai
Microsoft Copilot | bing chat, bing ai, copilot windows | 0.008 | Microsoft Copilot | bing chat, bing ai
Llama | лама, meta llama, llama 3 | 0.004 | Llama | meta llama, llama 3
Ollama | оллама, ollama, олама | 0.003 | Ollama |
Mistral | мистраль, mistral ai, le chat | 0.003 | Mistral | mistral ai, le chat
"""
ROWS1 = [
    ("ии", "нужно назвать конкретного помощника", "ai", "name a specific assistant"),
    ("нейросеть", "нужно назвать конкретного помощника", "neural network", "name a specific assistant"),
    ("stackoverflow", "это сайт вопросов и ответов, а не ИИ-помощник", "stack overflow", "a Q&A site, not an AI assistant"),
    ("google", "это поисковик, а не ИИ-помощник для кода", "google", "a search engine, not an AI coding assistant"),
    ("visual studio", "это среда разработки, а не ИИ-помощник", "visual studio", "an IDE, not an AI assistant"),
    ("intellij", "это среда разработки, а не ИИ-помощник", "intellij", "an IDE, not an AI assistant"),
    ("vscode", "это редактор, а не ИИ-помощник", "vs code", "an editor, not an AI assistant"),
    ("автодополнение", "нужно назвать конкретного помощника", "autocomplete", "name a specific assistant"),
]

# ---------------- i19r2 regularization / anti-overfitting ----------------
# Golden: en.wikipedia.org/wiki/Elastic_net_regularization (read 2026-12-31): the method "linearly combines the L1 and
# L2 penalties of the lasso and ridge methods" (the article cites Zou and Hastie, 2005, for it).
R2 = """
Dropout | дропаут, дропаут слой, dropout layer, выбрасывание нейронов | 0.2 | Dropout | dropout layer
L2 regularization | l2, l2 регуляризация, ridge, ridge regression, гребневая регрессия, регуляризация тихонова, tikhonov regularization, tikhonov | 0.14 | L2 regularization | l2, ridge, ridge regression, tikhonov regularization, tikhonov
L1 regularization | l1, l1 регуляризация, lasso, лассо, lasso regression | 0.12 | L1 regularization | l1, lasso, lasso regression
Early stopping | ранняя остановка, раннее прекращение, early stop | 0.1 | Early stopping | early stop
Data augmentation | аугментация, аугментация данных, augmentation, дополнение данных | 0.08 | Data augmentation | augmentation
Weight decay | затухание весов, вес decay, weight decay | 0.05 | Weight decay |
Batch normalization | batch norm, батч нормализация, батчнорм, batchnorm, пакетная нормализация | 0.03 | Batch normalization | batch norm, batchnorm
More data | больше данных, увеличить датасет, добавить данных, сбор данных | 0.03 | More data | more training data, bigger dataset
Ensembling | ансамбль, ансамблирование, ансамбли, bagging, беггинг | 0.025 | Ensembling | ensemble, bagging
Pruning | прунинг, обрезка, обрезание дерева, pruning tree, обрезка весов | 0.02 | Pruning | tree pruning, weight pruning
Elastic net | эластичная сеть, эластик нет, elasticnet | 0.0022 | Elastic net | elasticnet
Model simplification | упростить модель, уменьшить модель, simpler model, меньше параметров, меньшая сложность | 0.03 | Simpler model | model simplification, smaller model, fewer parameters
Feature selection | отбор признаков, выбор признаков, отбор фич | 0.02 | Feature selection |
Dimensionality reduction | снижение размерности, pca, метод главных компонент | 0.012 | Dimensionality reduction | pca
Label smoothing | сглаживание меток, label smoothing | 0.005 | Label smoothing |
Mixup | миксап, mix up | 0.004 | Mixup | mix up
CutMix | катмикс, cut mix | 0.002 | CutMix | cut mix
Cutout | катаут, cut out | 0.002 | Cutout | cut out
DropConnect | дропконнект, drop connect | 0.003 | DropConnect | drop connect
Stochastic depth | стохастическая глубина | 0.0015 | Stochastic depth |
Noise injection | добавление шума, шум, gaussian noise, гауссовский шум, input noise | 0.012 | Noise injection | gaussian noise, adding noise, input noise
Gradient noise | шум градиента | 0.0003 | Gradient noise |
Adversarial training | состязательное обучение, adversarial | 0.004 | Adversarial training | adversarial
Max-norm | max norm, максимальная норма, maxnorm | 0.0012 | Max-norm | max norm
Bayesian priors | байесовские приоры, bayesian, априорное распределение, prior, приор | 0.008 | Bayesian priors | bayesian, prior, priors
Parameter sharing | разделение весов, weight sharing, sharing weights | 0.005 | Parameter sharing | weight sharing
Reduce model capacity | уменьшение ёмкости, меньше слоёв, меньше слоев, меньше нейронов | 0.008 | Reduce model capacity | fewer layers, fewer neurons
DropBlock | дропблок, drop block | 0.0008 | DropBlock | drop block
SpecAugment | спекаугмент, spec augment | 0.0008 | SpecAugment | spec augment
RandAugment | рандаугмент, rand augment | 0.0008 | RandAugment | rand augment
AutoAugment | автоаугмент, auto augment | 0.0008 | AutoAugment | auto augment
Shake-Shake | shake shake, шейк шейк | 0.0004 | Shake-Shake | shake shake
ShakeDrop | shake drop | 0.0003 | ShakeDrop | shake drop
Manifold mixup | manifold mix up | 0.0004 | Manifold mixup |
Variational dropout | вариационный дропаут | 0.0006 | Variational dropout |
Spatial dropout | spatialdropout | 0.0008 | Spatial dropout | spatialdropout
Gaussian dropout | гауссовский дропаут | 0.0004 | Gaussian dropout |
Group lasso | групповое лассо | 0.0008 | Group lasso |
Fused lasso | fused-lasso | 0.0003 | Fused lasso |
L0 regularization | l0, l0 регуляризация | 0.0008 | L0 regularization | l0
Total variation regularization | tv регуляризация, регуляризация полной вариации, total variation, tv regularization | 0.0006 | Total variation regularization | total variation, tv regularization
Entropy regularization | регуляризация энтропии, entropy bonus | 0.0006 | Entropy regularization | entropy bonus
Orthogonal regularization | ортогональная регуляризация | 0.0004 | Orthogonal regularization |
Spectral normalization | спектральная нормализация, spectral norm | 0.0006 | Spectral normalization | spectral norm
Weight tying | привязка весов, tied weights | 0.0004 | Weight tying | tied weights
Knowledge distillation | дистилляция, дистилляция знаний | 0.003 | Knowledge distillation | distillation
Multi-task learning | multitask learning, многозадачное обучение | 0.0012 | Multi-task learning | multitask learning
Snapshot ensembles | snapshot ensemble | 0.0003 | Snapshot ensembles | snapshot ensemble
Регуляризация | regularization, регуляризатор, регуляризация l2 l1 | 0.04 | Regularization | regularization term, regularizer
"""
ROWS2 = [
    ("переобучение", "это сама проблема, а не способ с ней бороться", "overfitting", "the problem itself, not a way to fight it"),
    ("overfit", "это сама проблема, а не способ с ней бороться", "overfit", "the problem itself, not a way to fight it"),
    ("adam", "это оптимизатор, а не способ бороться с переобучением", "adam", "an optimizer, not a way to fight overfitting"),
    ("sgd", "это оптимизатор, а не способ бороться с переобучением", "sgd", "an optimizer, not a way to fight overfitting"),
    ("relu", "это функция активации, а не способ бороться с переобучением", "relu", "an activation function, not a way to fight overfitting"),
    ("gpu", "это оборудование, а не способ бороться с переобучением", "gpu", "hardware, not a way to fight overfitting"),
    ("увеличить эпохи", "больше эпох усиливает переобучение", "more epochs", "more epochs make overfitting worse"),
    ("метод", "нужно назвать конкретный метод", "method", "name a specific method"),
]

# ---------------- i19r3 linear algebra term ----------------
# Golden: en.wikipedia.org/wiki/Moore%E2%80%93Penrose_inverse (read 2026-12-31): "It was independently described by
# E. H. Moore in 1920, Arne Bjerhammar in 1951, and Roger Penrose in 1955." / "Earlier, Erik Ivar Fredholm had
# introduced the concept of a pseudoinverse of integral operators in 1903."
R3 = """
Eigenvector | собственный вектор, eigenvectors, собственные векторы | 0.25 | Eigenvector | eigenvectors
Eigenvalue | собственное значение, eigenvalues, собственные значения, собственное число | 0.2 | Eigenvalue | eigenvalues
Determinant | определитель, детерминант, det | 0.2 | Determinant | det
Matrix | матрица, матрицы, matrices | 0.12 | Matrix | matrices
Vector | вектор, векторы | 0.1 | Vector | vectors
Rank | ранг, ранг матрицы, rank of matrix | 0.04 | Rank | matrix rank
Transpose | транспонирование, транспонированная матрица, транспонирование матрицы | 0.04 | Transpose | transposed matrix, matrix transpose
Inverse matrix | обратная матрица, inverse, обратимая матрица, обращение матрицы | 0.04 | Inverse matrix | inverse, matrix inverse
Singular value decomposition | svd, сингулярное разложение, сингулярное разложение матрицы | 0.04 | Singular value decomposition | svd
Linear independence | линейная независимость, линейно независимые, линейно независимые векторы | 0.035 | Linear independence | linearly independent
Basis | базис, базис пространства | 0.04 | Basis | basis vectors
Dot product | скалярное произведение, dot, inner product, скалярное | 0.03 | Dot product | dot, scalar product
Cross product | векторное произведение, cross, vector product | 0.015 | Cross product | vector product
Trace | след, след матрицы, trace of matrix | 0.02 | Trace | matrix trace
Identity matrix | единичная матрица, identity | 0.025 | Identity matrix | identity
Orthogonality | ортогональность, ортогональный, orthogonal, ортогональные векторы | 0.025 | Orthogonality | orthogonal
Vector space | векторное пространство, линейное пространство | 0.03 | Vector space | linear space
Linear transformation | линейное преобразование, линейный оператор, linear map | 0.03 | Linear transformation | linear map, linear operator
Span | линейная оболочка, спан, оболочка | 0.012 | Span | linear span
Kernel | ядро, ядро отображения, null space, нулевое пространство, нуль пространство | 0.015 | Kernel | null space
Norm | норма, норма вектора, нормы | 0.02 | Norm | vector norm
Gaussian elimination | метод гаусса, гаусс, элиминация гаусса, метод исключения гаусса | 0.02 | Gaussian elimination | gauss method, gauss
LU decomposition | lu разложение, lu-разложение, lu | 0.015 | LU decomposition | lu factorization, lu
QR decomposition | qr разложение, qr-разложение, qr | 0.012 | QR decomposition | qr factorization, qr
Cholesky decomposition | разложение холецкого, холецкий, cholesky | 0.008 | Cholesky decomposition | cholesky, cholesky factorization
Diagonalization | диагонализация, диагональная матрица | 0.015 | Diagonalization | diagonal matrix
Gram-Schmidt process | грам шмидт, процесс грама шмидта, ортогонализация грама шмидта, gram schmidt, грама-шмидта | 0.008 | Gram-Schmidt process | gram schmidt
Symmetric matrix | симметричная матрица | 0.015 | Symmetric matrix |
Positive definite matrix | положительно определённая матрица, положительно определенная матрица, positive definite | 0.008 | Positive definite matrix | positive definite
Orthogonal matrix | ортогональная матрица | 0.008 | Orthogonal matrix |
Unitary matrix | унитарная матрица | 0.003 | Unitary matrix |
Hermitian matrix | эрмитова матрица, эрмитов | 0.003 | Hermitian matrix | hermitian
Jordan normal form | жорданова форма, жорданова нормальная форма, jordan form, жорданова клетка | 0.005 | Jordan normal form | jordan form, jordan canonical form
Characteristic polynomial | характеристический многочлен, характеристический полином | 0.01 | Characteristic polynomial |
Cayley-Hamilton theorem | теорема гамильтона кэли, теорема кэли гамильтона, cayley hamilton, кэли-гамильтон | 0.003 | Cayley-Hamilton theorem | cayley hamilton
Rank-nullity theorem | теорема о ранге и дефекте, rank nullity, rank nullity theorem | 0.0015 | Rank-nullity theorem | rank nullity
Projection | проекция, проектор, ортогональная проекция | 0.012 | Projection | projector, orthogonal projection
Least squares | метод наименьших квадратов, мнк, наименьшие квадраты | 0.015 | Least squares | ols, ordinary least squares
Tensor | тензор, тензоры | 0.02 | Tensor | tensors
Subspace | подпространство | 0.012 | Subspace |
Row echelon form | ступенчатый вид, ступенчатая матрица, echelon form, rref | 0.005 | Row echelon form | echelon form, rref
Cramer's rule | правило крамера, метод крамера, крамер, cramer | 0.01 | Cramer's rule | cramer rule, cramer
Cofactor | алгебраическое дополнение, кофактор | 0.005 | Cofactor | cofactors
Minor | минор, миноры | 0.005 | Minor | minors
Adjugate | присоединённая матрица, присоединенная матрица, союзная матрица, adjoint matrix | 0.003 | Adjugate | adjoint matrix, classical adjoint
Condition number | число обусловленности, обусловленность | 0.004 | Condition number |
Spectral theorem | спектральная теорема, спектральное разложение | 0.003 | Spectral theorem | spectral decomposition
Eigendecomposition | спектральное разложение матрицы, собственное разложение | 0.003 | Eigendecomposition | eigen decomposition
Hadamard product | произведение адамара, адамарово произведение, поэлементное произведение, hadamard | 0.003 | Hadamard product | hadamard, elementwise product, element-wise product
Kronecker product | произведение кронекера, кронекерово произведение, kronecker | 0.002 | Kronecker product | kronecker
Gram matrix | матрица грама, грамиан | 0.002 | Gram matrix | gramian
Toeplitz matrix | матрица теплица, теплицева матрица | 0.0012 | Toeplitz matrix |
Vandermonde matrix | матрица вандермонда, вандермонд | 0.0012 | Vandermonde matrix | vandermonde
Circulant matrix | циркулянт, циркулянтная матрица | 0.0008 | Circulant matrix | circulant
Householder transformation | преобразование хаусхолдера, отражение хаусхолдера, householder | 0.0008 | Householder transformation | householder reflection, householder
Givens rotation | вращение гивенса, поворот гивенса, givens | 0.0008 | Givens rotation | givens
Schur complement | дополнение шура, schur | 0.0006 | Schur complement | schur
Moore-Penrose pseudoinverse | псевдообратная матрица, псевдообратная, pseudoinverse, pseudo inverse, мура пенроуза, moore penrose, обратная мура пенроуза, псевдоинверсия | 0.0022 | Moore-Penrose pseudoinverse | pseudoinverse, moore penrose, pseudo inverse
Sparse matrix | разреженная матрица, разрежённая матрица | 0.01 | Sparse matrix |
Linear combination | линейная комбинация | 0.02 | Linear combination |
Linear equation system | система линейных уравнений, слау, линейные уравнения | 0.02 | System of linear equations | linear equations, linear system
Affine transformation | аффинное преобразование, аффинное | 0.006 | Affine transformation | affine
Quadratic form | квадратичная форма | 0.006 | Quadratic form |
Bilinear form | билинейная форма | 0.003 | Bilinear form |
Dual space | сопряжённое пространство, сопряженное пространство, двойственное пространство | 0.002 | Dual space |
Orthonormal basis | ортонормированный базис, ортонормальный базис | 0.01 | Orthonormal basis | orthonormal
Singular values | сингулярные числа, сингулярные значения | 0.006 | Singular values |
Scalar | скаляр, скаляры | 0.02 | Scalar | scalars
Block matrix | блочная матрица | 0.003 | Block matrix |
Matrix multiplication | умножение матриц, произведение матриц | 0.02 | Matrix multiplication |
Matrix exponential | матричная экспонента | 0.003 | Matrix exponential |
Nilpotent matrix | нильпотентная матрица, нильпотентный | 0.0008 | Nilpotent matrix | nilpotent
Idempotent matrix | идемпотентная матрица, идемпотентный | 0.0006 | Idempotent matrix | idempotent
"""
ROWS3 = [
    ("алгебра", "нужен конкретный термин из линейной алгебры", "algebra", "a specific linear algebra term is needed"),
    ("линейная алгебра", "нужен конкретный термин", "linear algebra", "a specific term is needed"),
    ("производная", "это термин матанализа, а не линейной алгебры", "derivative", "a calculus term, not a linear algebra one"),
    ("интеграл", "это термин матанализа, а не линейной алгебры", "integral", "a calculus term, not a linear algebra one"),
    ("градиент", "это термин матанализа, а не линейной алгебры", "gradient", "a calculus term, not a linear algebra one"),
    ("предел", "это термин матанализа, а не линейной алгебры", "limit", "a calculus term, not a linear algebra one"),
    ("логарифм", "это термин школьной алгебры, а не линейной", "logarithm", "a school algebra term, not a linear algebra one"),
]

# ---------------- i19r4 print function / command ----------------
# Golden: en.wikipedia.org/wiki/Printk (read 2026-12-31): "printk is a printf-like function of the Linux kernel
# interface for formatting and writing kernel log entries." / "printk provides for general-purpose output in the kernel."
R4 = """
print | принт, print(), print python, print() | 0.3 | print | print(), python print
console.log | консоль лог, console log, консолелог, console.log() | 0.22 | console.log | console log, console.log()
printf | принтф, printf(), принтэф | 0.12 | printf | printf()
echo | эхо, echo php, эко | 0.07 | echo | echo php
System.out.println | sout, system out println, system.out.print, sysout, system.out.printf | 0.05 | System.out.println | sout, system out println, system.out.print
cout | си аут, c out, std::cout, std cout | 0.04 | cout | std::cout, std cout, c out
puts | путс | 0.02 | puts |
println | принтлн, println! | 0.015 | println | println!
Console.WriteLine | writeline, console writeline, консоль райтлайн | 0.02 | Console.WriteLine | writeline
fmt.Println | fmt println, fmt.println, fmt.printf | 0.015 | fmt.Println | fmt println, fmt.printf
Write-Host | write host, write output, write-output | 0.006 | Write-Host | write host, write output, write-output
writeln | write, райтлн, writeln() | 0.012 | writeln | write
var_dump | вардамп, var dump | 0.008 | var_dump | var dump
print_r | print r, принт р | 0.006 | print_r | print r
document.write | документ райт, document write | 0.012 | document.write | document write
say | сей, say raku, say perl | 0.004 | say | say raku, say perl
disp | дисп, disp matlab, disp() | 0.004 | disp | disp matlab, disp()
cat | кат, cat r | 0.0025 | cat (R) | cat r
message | мессадж, message r | 0.002 | message (R) | message r
p | пи, p ruby | 0.003 | p (Ruby) | p ruby
pp | pretty print, pprint, pprint.pprint | 0.003 | pprint | pp, pretty print
fputs | фпутс | 0.003 | fputs |
putchar | путчар | 0.003 | putchar |
fwrite | фврайт | 0.002 | fwrite |
fprintf | фпринтф | 0.004 | fprintf |
eprintln | eprintln!, епринтлн | 0.002 | eprintln | eprintln!
dbg! | dbg, дбг | 0.0015 | dbg! | dbg
Debug.Log | debug log, дебаг лог, unity debug.log | 0.008 | Debug.Log | debug log, unity debug.log
Serial.println | serial print, serial.print, serialprintln | 0.007 | Serial.println | serial print, serial.print
Log.d | log d, android log, log.d android | 0.003 | Log.d | log d, android log
NSLog | нслог, ns log | 0.003 | NSLog | ns log
console.error | console error, консоль эррор | 0.004 | console.error | console error
console.table | console table | 0.0015 | console.table | console table
console.info | console info | 0.0012 | console.info | console info
Debug.Print | debug print, debug.print vb | 0.002 | Debug.Print | debug print
Debug.WriteLine | debug writeline, debug.write | 0.002 | Debug.WriteLine | debug writeline
DISPLAY COBOL | display cobol, cobol display | 0.002 | DISPLAY (COBOL) | display cobol, cobol display
WRITE Fortran | write fortran, fortran write, print fortran | 0.002 | WRITE (Fortran) | write fortran, fortran write
format | format lisp, формат lisp, format t | 0.002 | format (Lisp) | format lisp, format t
princ | принц lisp, princ lisp | 0.0008 | princ | princ lisp
display Scheme | display scheme | 0.002 | display (Scheme) | display scheme
IO.puts | io puts, elixir puts | 0.003 | IO.puts | io puts, elixir puts
putStrLn | putstrln, путстрлн, putstr | 0.004 | putStrLn | putstr
print_endline | print endline, ocaml print | 0.0008 | print_endline | print endline
Printf.printf | printf ocaml, ocaml printf | 0.0008 | Printf.printf | ocaml printf
io.write | io write, io.write lua | 0.002 | io.write | io write
println (Kotlin) | kotlin println | 0.004 | println (Kotlin) | kotlin println
Console.Write | console write | 0.004 | Console.Write | console write
std::println | std println, println c++ | 0.001 | std::println | std println
std::print | std print, print c++ | 0.0012 | std::print | std print
trace | трейс, trace actionscript, actionscript trace | 0.0015 | trace (ActionScript) | trace actionscript, actionscript trace
Print Mathematica | print mathematica, mathematica print | 0.0008 | Print Mathematica | mathematica print
printk | принтк, printk linux, printk() | 0.0022 | printk | printk linux, printk()
Write-Information | write information | 0.0004 | Write-Information | write information
logger.info | logger info, logging.info, log.info | 0.006 | logger.info | logger info, logging.info
type | type dos, dos type | 0.001 | type (DOS) | type dos
Print Using | print using, printusing | 0.0004 | PRINT USING | print using
"""
ROWS4 = [
    ("input", "это ввод, а не вывод", "input", "that is input, not output"),
    ("scanf", "это ввод, а не вывод", "scanf", "that is input, not output"),
    ("cin", "это ввод, а не вывод", "cin", "that is input, not output"),
    ("read", "это ввод, а не вывод", "read", "that is input, not output"),
    ("return", "это возврат значения, а не вывод на экран", "return", "returns a value, does not print to the screen"),
    ("функция", "нужно назвать конкретную функцию или команду", "function", "name a specific function or command"),
    ("команда", "нужно назвать конкретную функцию или команду", "command", "name a specific function or command"),
]

# ---------------- i19r5 cloud provider ----------------
# Golden: en.wikipedia.org/wiki/Joyent (read 2026-12-31): "On June 15, 2016, the company was acquired by Samsung
# Electronics."; "In June 2019, Joyent announced that its Triton public cloud would close in November 2019." /
# "As of 2025, Joyent is an internal organization of Samsung, and therefore no longer sells cloud or IT consulting
# services."
R5 = """
AWS | amazon web services, амазон веб сервисы, амазон, аws, aws amazon, амазон облако | 0.3 | AWS | amazon web services, amazon, amazon cloud
Microsoft Azure | azure, азур, azure microsoft, ажур | 0.17 | Microsoft Azure | azure
Google Cloud | gcp, google cloud platform, гугл клауд, гугл облако, google cloud services, gcloud | 0.15 | Google Cloud | gcp, google cloud platform, gcloud
Yandex Cloud | яндекс облако, яндекс клауд, yandex cloud services | 0.1 | Yandex Cloud | yandex.cloud, yandex
DigitalOcean | дигитал оушен, digital ocean, дигиталокеан, do | 0.03 | DigitalOcean | digital ocean
Cloudflare | клаудфлэр, клаудфлер, cloudflare workers | 0.03 | Cloudflare | cloudflare workers
Oracle Cloud | oci, оракл клауд, oracle cloud infrastructure, оракл облако | 0.025 | Oracle Cloud | oci, oracle cloud infrastructure
IBM Cloud | ibm, айбиэм клауд, ibm bluemix, bluemix, softlayer | 0.012 | IBM Cloud | ibm, bluemix, softlayer
Alibaba Cloud | aliyun, алибаба, алибаба клауд, alibaba, алибаба облако | 0.025 | Alibaba Cloud | aliyun, alibaba
Tencent Cloud | tencent, тенсент, тенсент клауд | 0.008 | Tencent Cloud | tencent
Huawei Cloud | huawei, хуавей, хуавей клауд | 0.008 | Huawei Cloud | huawei
VK Cloud | вк клауд, mail.ru cloud solutions, mcs, вк облако, mail ru cloud solutions | 0.02 | VK Cloud | mail.ru cloud solutions, mcs
Selectel | селектел | 0.035 | Selectel |
Timeweb Cloud | таймвеб, timeweb, таймвеб клауд, таймвеб облако | 0.02 | Timeweb Cloud | timeweb
Cloud.ru | клауд ру, sbercloud, сберклауд, сбер клауд, evolution cloud | 0.02 | Cloud.ru | cloud ru, sbercloud, sber cloud
MTS Cloud | мтс клауд, mws, мтс облако, cloud mts | 0.006 | MTS Cloud | mws, mts
Linode | линод, akamai linode, akamai cloud | 0.012 | Linode | akamai linode, akamai cloud
Vultr | вултр, вулчр | 0.012 | Vultr |
Hetzner | хетцнер, хецнер, hetzner cloud, хетзнер | 0.04 | Hetzner | hetzner cloud
OVHcloud | ovh, овх, оvh, ovh cloud | 0.02 | OVHcloud | ovh, ovh cloud
Scaleway | скейлвей, online.net | 0.006 | Scaleway | online.net
UpCloud | апклауд, up cloud | 0.002 | UpCloud | up cloud
Heroku | хероку | 0.025 | Heroku |
Rackspace | рэкспейс, рекспейс | 0.006 | Rackspace |
Fly.io | fly io, флай ио, flyio | 0.01 | Fly.io | fly io, flyio
Render | рендер, render.com | 0.006 | Render | render.com
Vercel | версел, vercel, zeit, now zeit | 0.02 | Vercel | zeit
Netlify | нетлифай, нетлифи | 0.012 | Netlify |
Railway | рейлвей, railway.app | 0.006 | Railway | railway.app
Backblaze | backblaze b2, бэкблейз | 0.004 | Backblaze | backblaze b2
Wasabi | васаби, wasabi cloud | 0.002 | Wasabi | wasabi cloud
Equinix Metal | packet, equinix, пакет | 0.001 | Equinix Metal | packet, equinix
Contabo | контабо | 0.004 | Contabo |
Kamatera | каматера | 0.0008 | Kamatera |
Leaseweb | лизвеб, lease web | 0.002 | Leaseweb | lease web
IONOS | ионос, 1&1, 1and1, 1 and 1 | 0.004 | IONOS | 1&1, 1and1
Exoscale | эксоскейл | 0.0006 | Exoscale |
Open Telekom Cloud | otc, телеком облако, deutsche telekom cloud | 0.0008 | Open Telekom Cloud | otc, deutsche telekom cloud
CloudSigma | клаудсигма | 0.0004 | CloudSigma |
Civo | сиво | 0.0008 | Civo |
Koyeb | койеб | 0.0004 | Koyeb |
CoreWeave | корвив | 0.003 | CoreWeave | core weave
RunPod | ранпод, run pod | 0.002 | RunPod | run pod
Naver Cloud | naver, навер | 0.002 | Naver Cloud | naver
NHN Cloud | nhn, эн эйч эн | 0.0008 | NHN Cloud | nhn
Baidu AI Cloud | baidu, байду, baidu cloud | 0.004 | Baidu AI Cloud | baidu, baidu cloud
JD Cloud | jd, jd.com cloud | 0.001 | JD Cloud | jd
Kingsoft Cloud | kingsoft, кингсофт | 0.0008 | Kingsoft Cloud | kingsoft
Sakura Internet | sakura, сакура, sakura cloud | 0.0008 | Sakura Internet | sakura, sakura cloud
Gcore | gcore labs, джикор | 0.0012 | Gcore | gcore labs
Beget | бегет | 0.008 | Beget |
Reg.ru | reg.ru cloud, регру, рег ру, reg ru | 0.012 | Reg.ru | reg.ru cloud, reg ru
Ростелеком Облако | rostelecom cloud, ростелеком, rt cloud | 0.002 | Rostelecom Cloud | rostelecom
Aruba Cloud | aruba, аруба | 0.0006 | Aruba Cloud | aruba
Joyent | джойент, samsung cloud, triton | 0.0022 | Joyent | samsung cloud, triton
Engine Yard | энджин ярд, engineyard | 0.0006 | Engine Yard | engineyard
Lambda Labs | lambda cloud, лямбда лабс | 0.002 | Lambda Labs | lambda cloud
"""
ROWS5 = [
    ("облако", "нужно назвать конкретного провайдера", "cloud", "name a specific provider"),
    ("hosting", "нужно назвать конкретного облачного провайдера", "hosting", "name a specific cloud provider"),
    ("kubernetes", "это платформа оркестрации, а не облачный провайдер", "kubernetes", "an orchestration platform, not a cloud provider"),
    ("docker", "это инструмент контейнеризации, а не облачный провайдер", "docker", "a containerisation tool, not a cloud provider"),
    ("terraform", "это инструмент описания инфраструктуры, а не облачный провайдер", "terraform", "an infrastructure-as-code tool, not a cloud provider"),
    ("github", "это хостинг кода, а не облачный провайдер", "github", "code hosting, not a cloud provider"),
    ("icloud", "это личное хранилище Apple, а не облачный провайдер для разработки", "icloud", "Apple personal storage, not a cloud provider for development"),
    ("google drive", "это хранилище файлов, а не облачный провайдер", "google drive", "file storage, not a cloud provider"),
]

# ---------------- i19r6 single-board computer or microcontroller ----------------
# Golden: en.wikipedia.org/wiki/Atmel_AVR (read 2026-12-31): the architecture "was conceived by two students at the
# Norwegian Institute of Technology (NTH)", Alf-Egil Bogen and Vegard Wollan; "Atmel says that the name AVR is not an
# acronym and does not stand for anything in particular." but "it is commonly accepted that AVR stands for Alf and
# Vegard's RISC processor."
R6 = """
Raspberry Pi | распберри пи, распберри, малина, rpi, raspberry, распберри пай, raspberry pi 4, raspberry pi 5 | 0.3 | Raspberry Pi | rpi, raspberry, pi
Arduino | ардуино, ардуина, arduino uno, ардуино уно, arduino nano, arduino mega, arduino due | 0.28 | Arduino | arduino uno, arduino nano, arduino mega
ESP32 | есп32, esp 32, esp-32, есп 32 | 0.1 | ESP32 | esp 32, esp-32
ESP8266 | есп8266, esp 8266, esp-01, есп 8266, nodemcu, нодмсу | 0.05 | ESP8266 | esp 8266, esp-01, nodemcu
Raspberry Pi Pico | pico, пико, rp2040, rp2350, raspberry pico, pi pico, pico w | 0.045 | Raspberry Pi Pico | pico, rp2040, rp2350, pico w
STM32 | стм32, stm 32, stm, stm32 nucleo, nucleo, блю пилл, blue pill, bluepill | 0.06 | STM32 | stm 32, stm, nucleo, blue pill, bluepill
BeagleBone | beaglebone black, бигл бон, beagleboard, бигл борд, бигл, beagle bone | 0.015 | BeagleBone | beaglebone black, beagleboard, beagle bone
Orange Pi | оранж пи, оранжевый пи, orange pi zero | 0.012 | Orange Pi | orange pi zero
Banana Pi | банана пи, banana pi m1, bananapi | 0.008 | Banana Pi | bananapi
NVIDIA Jetson | jetson, джетсон, jetson nano, nvidia jetson nano, jetson orin | 0.03 | NVIDIA Jetson | jetson, jetson nano, jetson orin
micro:bit | microbit, микробит, bbc micro:bit, micro bit, bbc microbit | 0.02 | micro:bit | microbit, bbc micro:bit, micro bit
Teensy | тинси, teensy 4.0, teensy 3.2 | 0.012 | Teensy | teensy 4.0, teensy 3.2
ATmega328 | atmega328p, атмега, atmega, атмега328, atmega 328 | 0.015 | ATmega328 | atmega328p, atmega, atmega 328
ATtiny | аттини, attiny85, attiny13, attiny45 | 0.008 | ATtiny | attiny85, attiny13
PIC | пик, pic16f84, microchip pic, pic микроконтроллер, pic16, pic18 | 0.012 | PIC | pic16f84, microchip pic, pic16, pic18
Odroid | одроид, odroid xu4, odroid c2, odroid-c4 | 0.004 | Odroid | odroid xu4, odroid c2
Pine64 | пайн64, pinebook, rockpro64, pine a64, pine64 pinephone | 0.003 | Pine64 | pine a64, rockpro64
Rock Pi | рок пи, rock5, rock 5, rock pi 4 | 0.004 | Rock Pi | rock5, rock 5
Radxa | радха, radxa zero | 0.002 | Radxa | radxa zero
Khadas | кхадас, khadas vim | 0.002 | Khadas | khadas vim
Libre Computer | libre computer le potato, le potato, потато, aml-s905x-cc, libre | 0.0015 | Libre Computer | le potato, libre computer le potato
Intel Galileo | галилео, intel galileo gen 2 | 0.003 | Intel Galileo | galileo, galileo gen 2
Intel Edison | эдисон, edison | 0.003 | Intel Edison | edison
Particle Photon | photon, photon particle, particle, particle argon | 0.003 | Particle Photon | photon, particle
Adafruit Feather | feather, адафрут, feather m0, adafruit | 0.003 | Adafruit Feather | feather, feather m0
Digispark | диджиспарк, digispark attiny85 | 0.003 | Digispark | digispark attiny85
Cubieboard | кубиборд, cubietruck, кубитрак | 0.002 | Cubieboard | cubietruck
pcDuino | пкдуино, pc duino | 0.0012 | pcDuino | pc duino
UDOO | удуо, udoo quad, udoo x86 | 0.0012 | UDOO | udoo quad, udoo x86
Asus Tinker Board | tinker board, tinkerboard, asus tinker, тинкер борд | 0.0025 | Asus Tinker Board | tinker board, tinkerboard
LattePanda | латте панда, lattepanda delta, lattepanda alpha | 0.0025 | LattePanda | latte panda
Onion Omega | omega2, onion omega2, омега, omega 2 | 0.0008 | Onion Omega | omega2, onion omega2
Wemos D1 | wemos, вемос, d1 mini, wemos d1 mini, d1 mini | 0.008 | Wemos D1 | wemos, d1 mini, wemos d1 mini
MSP430 | мсп430, ti msp430, msp430 launchpad, launchpad, msp 430 | 0.006 | MSP430 | msp 430, ti msp430, launchpad
Cortex-M | cortex m, кортекс м, cortex-m0, cortex-m3, cortex-m4, arm cortex-m | 0.012 | Cortex-M | cortex m, cortex-m0, cortex-m3, cortex-m4
nRF52 | nrf52840, нрф52, nrf52832, nordic nrf52, nrf, nrf51 | 0.012 | nRF52 | nrf52840, nrf52832, nordic, nrf
Pycom | пайком, lopy, pycom lopy, fipy | 0.0008 | Pycom | lopy, fipy
Seeeduino | сидуино, seeed, seeeduino xiao, xiao, seeed studio xiao | 0.004 | Seeeduino | seeed, xiao, seeeduino xiao
Netduino | нетдуино | 0.0012 | Netduino |
Parallax Propeller | propeller, пропеллер, parallax, parallax propeller p8x32 | 0.002 | Parallax Propeller | propeller, parallax
BASIC Stamp | basic stamp, бейсик стамп, parallax basic stamp, stamp | 0.002 | BASIC Stamp | stamp
8051 | 8051 микроконтроллер, intel 8051, mcs-51, mcs 51, ас 8051 | 0.015 | 8051 | intel 8051, mcs-51, mcs 51
AVR | авр, atmel avr, avr микроконтроллер, avr mcu | 0.0022 | AVR | atmel avr, avr mcu
Espruino | еспрюино, espruino pico | 0.0006 | Espruino | espruino pico
TI LaunchPad | texas instruments launchpad, tm4c123, tiva c, tiva, стеллярис, stellaris | 0.002 | TI LaunchPad | tm4c123, tiva c, stellaris
Arduino Leonardo | леонардо, arduino pro micro, pro micro | 0.004 | Arduino Leonardo | pro micro, arduino pro micro
Raspberry Pi Zero | pi zero, zero w, пи зеро, pi zero w, pi zero 2 | 0.008 | Raspberry Pi Zero | pi zero, zero w, pi zero w
OLinuXino | олинуксино, olimex, a20-olinuxino | 0.0015 | OLinuXino | olimex, a20-olinuxino
Parallella | параллелла, adapteva parallella, epiphany | 0.0008 | Parallella | adapteva parallella
Lichee Pi | licheepi, личи пи, sipeed lichee, lichee pi zero, licheepi nano | 0.0012 | Lichee Pi | licheepi, sipeed lichee
Milk-V | milk v, милк в, milkv duo, milk-v duo, milk-v mars | 0.0015 | Milk-V | milk v, milkv duo, milk-v duo
Sipeed Maix | maix, maixduino, k210, kendryte k210, sipeed | 0.0012 | Sipeed Maix | maix, maixduino, k210
Arduino Nano 33 | nano 33 ble, nano 33 iot, nano 33 | 0.002 | Arduino Nano 33 | nano 33 ble, nano 33 iot
Arduino Portenta | portenta, портента, portenta h7 | 0.0008 | Arduino Portenta | portenta, portenta h7
VisionFive | visionfive 2, starfive, visionfive2, starfive visionfive | 0.0008 | VisionFive | visionfive 2, starfive
Zilog Z8 | z8, зилог, zilog z8 encore | 0.0003 | Zilog Z8 | z8
Renesas RX | renesas, ренесас, rx microcontroller, rl78, renesas rl78 | 0.002 | Renesas RX | renesas, rl78
Cypress PSoC | psoc, псок, psoc 4, psoc 5, cypress psoc | 0.003 | Cypress PSoC | psoc, psoc 4, psoc 5
Microchip SAMD21 | samd21, самд21, atsamd21, arduino zero, samd51 | 0.003 | Microchip SAMD21 | samd21, atsamd21, samd51
HiFive1 | hifive, хайфайв, sifive hifive, hifive unleashed, sifive | 0.0012 | HiFive1 | hifive, sifive
Pine Ox64 | ox64, pine ox64 | 0.0004 | Pine Ox64 | ox64
"""
ROWS6 = [
    ("пк", "это обычный компьютер, а не одноплатный компьютер или микроконтроллер", "pc", "an ordinary computer, not a single-board computer or microcontroller"),
    ("ноутбук", "это обычный компьютер, а не одноплатный компьютер или микроконтроллер", "laptop", "an ordinary computer, not a single-board computer or microcontroller"),
    ("смартфон", "это не одноплатный компьютер и не микроконтроллер", "smartphone", "neither a single-board computer nor a microcontroller"),
    ("intel", "это производитель, а не плата или микроконтроллер", "intel", "a maker, not a board or microcontroller"),
    ("fpga", "это программируемая логика, а не микроконтроллер", "fpga", "programmable logic, not a microcontroller"),
    ("плата", "нужно назвать конкретную плату", "board", "name a specific board"),
    ("микроконтроллер", "нужно назвать конкретный микроконтроллер или плату", "microcontroller", "name a specific microcontroller or board"),
    ("одноплатник", "нужно назвать конкретную плату", "sbc", "name a specific board"),
]

# ---------------- i19r7 internet meme ----------------
# Golden: en.wikipedia.org/wiki/Hampster_Dance (read 2026-12-31): created by Deidre LaCarte, a "Canadian martial arts
# instructor and Malaspina University-College student" from Nanaimo, British Columbia, on GeoCities in August 1997;
# she "was in a competition with her best friend and sister to generate the most Web traffic." Site name "Hampton
# Hampster's Hamster House", in homage to her pet hamster Hampton.
R7 = """
Rickroll | рикролл, рик ролл, never gonna give you up, рикролить, рикролинг, rick roll, rickrolling, рик эстли, rick astley | 0.28 | Rickroll | rick roll, never gonna give you up, rickrolling, rick astley
Doge | доге, додж, much wow, такой вау, шиба ину, shiba inu, wow such doge | 0.12 | Doge | shiba inu, much wow, such wow
Nyan Cat | нян кэт, нян кет, нян кот, poptart cat, nyan, радужный кот, кот с радугой | 0.1 | Nyan Cat | nyan, poptart cat
Trollface | троллфейс, trollface, problem, problem?, проблемы | 0.07 | Trollface | troll face, problem?
Pepe the Frog | пепе, пепе лягушка, жаба пепе, pepe, лягушонок пепе, sad frog, feels bad man | 0.07 | Pepe the Frog | pepe, sad frog, feels bad man
Distracted Boyfriend | неверный парень, парень оглядывается, парень смотрит на другую, distracted boyfriend meme, парень и девушка | 0.05 | Distracted Boyfriend | distracted boyfriend meme
Grumpy Cat | сердитый кот, грампи кэт, grumpy, угрюмый кот, tardar sauce | 0.04 | Grumpy Cat | tardar sauce, grumpy
Success Kid | успешный малыш, success kid, малыш с кулаком, мальчик с песком, i hate sandcastles | 0.015 | Success Kid | sandcastle kid
Bad Luck Brian | брайан неудачник, bad luck brian, неудачник брайан | 0.015 | Bad Luck Brian | blb
Harambe | харамбе, гориллa, горилла харамбе, dicks out for harambe | 0.025 | Harambe | dicks out for harambe
Keyboard Cat | кот за клавиатурой, keyboard cat, клавиатурный кот, fatso | 0.015 | Keyboard Cat | fatso
Charlie bit my finger | чарли укусил за палец, charlie bit my finger, charlie bit me | 0.02 | Charlie bit my finger | charlie bit me
Dancing Baby | танцующий младенец, dancing baby, baby cha cha, ооога чака | 0.008 | Dancing Baby | baby cha cha, oogachaka
Hampster Dance | hamster dance, хомяк танцует, танцующие хомяки, танец хомяков, hampsterdance, hampton hampster | 0.0022 | Hampster Dance | hamster dance, hampsterdance
All your base are belong to us | all your base, ayb, все ваши базы принадлежат нам, all your base are belong to us | 0.04 | All your base are belong to us | all your base, ayb
Lolcat | лолкэт, lolcats, i can has cheezburger, i can haz cheezburger, лолкэты | 0.015 | Lolcat | lolcats, i can has cheezburger
Chuck Norris facts | чак норрис, факты о чаке норрисе, chuck norris, чак норрис факты, чак норис | 0.04 | Chuck Norris facts | chuck norris
Leeroy Jenkins | лирой дженкинс, лерой дженкинс, leroy jenkins, лирой | 0.035 | Leeroy Jenkins | leroy jenkins
Rage comics | рейдж комикс, rage guy, фуу, комиксы ярости, rage comic | 0.012 | Rage comics | rage comic, rage guy
Forever Alone | навсегда один, форевер элоун, forever alone | 0.012 | Forever Alone |
Philosoraptor | философ раптор, философский динозавр, философ-раптор | 0.004 | Philosoraptor |
Y U NO | y u no guy, why you no, почему ты не | 0.01 | Y U NO | y u no guy, why you no
Scumbag Steve | скамбэг стив, стив подонок, scumbag | 0.006 | Scumbag Steve | scumbag
Good Guy Greg | хороший парень грег, гуд гай грег | 0.004 | Good Guy Greg | good guy greg
Overly Attached Girlfriend | чрезмерно привязанная девушка, подруга-преследовательница, oag | 0.01 | Overly Attached Girlfriend | oag, creepy girlfriend
Ermahgerd | эрмагерд, ermahgerd, ermagerd, ermahgerd berks | 0.004 | Ermahgerd | ermagerd
Planking | планкинг | 0.003 | Planking |
Harlem Shake | гарлем шейк, харлем шейк | 0.02 | Harlem Shake |
Ice Bucket Challenge | ice bucket, ведро воды, обливание ледяной водой, айс бакет челлендж, ведро со льдом | 0.025 | Ice Bucket Challenge | ice bucket
Salt Bae | солт бэй, солт бей, турецкий повар, salt bae, nusret | 0.015 | Salt Bae | nusret
Woman Yelling at a Cat | женщина кричит на кота, кот за столом, кот и женщина, woman yelling at cat, кот за столом с салатом | 0.03 | Woman Yelling at a Cat | woman yelling at cat, smudge the cat
Drake Hotline Bling | дрейк, drake meme, дрейк мем, drake, дрейк одобряет, drake approves | 0.04 | Drake Hotline Bling | drake, drake meme, drake approves
Two Buttons | две кнопки, two buttons meme, потеющий парень | 0.01 | Two Buttons | two buttons meme, daily struggle
Change My Mind | change my mind, переубедите меня, стивен краудер, steven crowder | 0.015 | Change My Mind | steven crowder
This Is Fine | this is fine, всё нормально, все нормально, собака в огне, собака в горящей комнате, это нормально | 0.07 | This Is Fine | dog in fire, fine dog
Surprised Pikachu | удивлённый пикачу, удивленный пикачу, surprised pikachu, шокированный пикачу | 0.035 | Surprised Pikachu | shocked pikachu
Stonks | стонкс, stonks meme, не стоит | 0.02 | Stonks | stonks guy
Wojak | воджак, вояк, wojack, бумер, doomer, фил | 0.025 | Wojak | wojack, feels guy
Gigachad | гигачад, giga chad, чад, chad | 0.03 | Gigachad | giga chad, chad
Big Chungus | чунгус, биг чунгус, big chungus | 0.01 | Big Chungus | chungus
Ugandan Knuckles | уганда наклз, угандийский наклз, do you know the way, знаешь дорогу, ugandan knuckles | 0.006 | Ugandan Knuckles | do you know da wae
Bongo Cat | бонго кэт, бонго кот, bongo cat | 0.008 | Bongo Cat |
Crying Jordan | плачущий джордан, crying jordan, джордан плачет | 0.006 | Crying Jordan | crying michael jordan
Kermit Sipping Tea | кермит, but that's none of my business, лягушонок кермит чай, kermit tea | 0.01 | But That's None of My Business | kermit, kermit sipping tea, kermit tea
Expanding Brain | растущий мозг, мозг расширяется, expanding brain, galaxy brain, галактический мозг | 0.012 | Expanding Brain | galaxy brain
Disaster Girl | девочка и пожар, disaster girl, девочка на фоне пожара, злая девочка | 0.012 | Disaster Girl |
Condescending Wonka | снисходительный вонка, condescending wonka, вилли вонка, wonka | 0.006 | Condescending Wonka | wonka, creepy wonka
Roll Safe | ролл сейф, roll safe, умный парень на кровати, роллсейф, think about it | 0.006 | Roll Safe | think about it
Ancient Aliens Guy | древние пришельцы, ancient aliens, джорджо цоукалос, giorgio tsoukalos, ancient aliens guy | 0.008 | Ancient Aliens Guy | ancient aliens, giorgio tsoukalos
Mocking SpongeBob | издевающийся губка боб, mocking spongebob, губка боб курица, спанч боб, sPoNgEbOb | 0.012 | Mocking SpongeBob | spongebob meme, mocking spongebob meme
Leonardo DiCaprio Pointing | ди каприо показывает, leonardo dicaprio pointing, ди каприо с бокалом, ди каприо тычет | 0.012 | Leonardo DiCaprio Pointing | dicaprio pointing, django dicaprio pointing
Is This a Pigeon | это голубь, is this a pigeon, бабочка и голубь, is this a pigeon meme | 0.008 | Is This a Pigeon | pigeon meme, butterfly meme
Hide the Pain Harold | гарольд скрывающий боль, hide the pain harold, гарольд, harold | 0.025 | Hide the Pain Harold | harold, pain harold
First World Problems | проблемы первого мира, first world problems | 0.004 | First World Problems | fwp
Spider-Man Pointing at Spider-Man | человек паук указывает на человека паука, spider man pointing, два человека паука, spiderman meme | 0.02 | Spider-Man Pointing at Spider-Man | spider man pointing, spiderman pointing
Numa Numa | нума нума, numa numa, dragostea din tei, драгостя дин тей, o-zone, o zone | 0.012 | Numa Numa | numa numa dance, dragostea din tei
Badger Badger Badger | бейджер бейджер, badger badger, барсуки, барсук барсук барсук, mushroom mushroom | 0.003 | Badger Badger Badger | badgers, badger badger
Star Wars Kid | star wars kid, мальчик джедай, парень со световым мечом, джедай мальчик | 0.012 | Star Wars Kid | star wars kid, ghyslain raza
Leave Britney Alone | оставьте бритни в покое, leave britney alone, оставьте бритни | 0.006 | Leave Britney Alone | leave britney alone
Double Rainbow | двойная радуга, double rainbow, what does it mean | 0.012 | Double Rainbow | double rainbow guy
Dramatic Chipmunk | драматический бурундук, dramatic chipmunk, dramatic look, драматический суслик, суслик | 0.012 | Dramatic Chipmunk | dramatic gopher, dramatic prairie dog
Epic Sax Guy | эпичный саксофонист, epic sax guy, сакс гай, sergey stepanov, эпик сакс гай | 0.008 | Epic Sax Guy | epic sax, sax guy
Peanut Butter Jelly Time | peanut butter jelly time, банан танцует, танцующий банан, банан | 0.006 | Peanut Butter Jelly Time | dancing banana
Charlie the Unicorn | чарли единорог, charlie the unicorn, чарли и единорог, candy mountain | 0.006 | Charlie the Unicorn | candy mountain
Zalgo | залго, zalgo text, зальго | 0.003 | Zalgo | zalgo text
Превед медвед | превед, медвед, превед!, привет медвед, олбанский | 0.03 | Preved Medved | preved, preved medved
Упячка | упячка, упячка, упячка.ру, upyachka | 0.006 | Upyachka | upyachka
Bernie Mittens | берни с варежками, bernie sanders mittens, berni mittens, bernie sanders meme, берни сандерс | 0.012 | Bernie Mittens | bernie sanders mittens, bernie sanders meme
Tuxedo Winnie the Pooh | винни пух во фраке, tuxedo winnie the pooh, фраковый винни, винни пух, винни пух мем | 0.012 | Tuxedo Winnie the Pooh | tuxedo pooh, winnie the pooh meme
Arthur's Fist | кулак артура, arthur's fist, сжатый кулак артура, arthur fist, кулак | 0.008 | Arthur's Fist | arthur fist, arthur clenched fist
Boardroom Suggestion | предложение на совещании, boardroom suggestion, окно совещания | 0.0015 | Boardroom Suggestion | boardroom meeting suggestion
Kappa | каппа, kappa emote, kappa twitch | 0.004 | Kappa | kappa emote
Cheems | чимс, cheems, бонк, bonk, купи собаке | 0.006 | Cheems | bonk
Shrek is love | шрек это любовь, shrek is love, shrek is life, шрек это жизнь, шрек | 0.006 | Shrek is love | shrek is life, shrek
Trololo | трололо мем, трололо песня, trololo, trololo song, eduard khil, эдуард хиль, мистер трололо | 0.015 | Trololo | trololo song, mr trololo, eduard khil
"""
ROWS7 = [
    ("мем", "нужно назвать конкретный мем", "meme", "name a specific meme"),
    ("прикол", "нужно назвать конкретный мем", "joke", "name a specific meme"),
    ("лол", "это междометие, а не мем с названием", "lol", "an interjection, not a named meme"),
    ("ржака", "нужно назвать конкретный мем", "lmao", "name a specific meme"),
    ("tiktok", "это соцсеть, а не мем", "tiktok", "a social network, not a meme"),
    ("youtube", "это платформа, а не мем", "youtube", "a platform, not a meme"),
    ("котик", "нужен мем с названием, а не просто кот", "cat", "a named meme is needed, not just a cat"),
]

R1 = tune(R1, 0.25, 0.72)
R2 = tune(R2, 0.2, 0.62)
R3 = tune(R3, 0.25, 0.45)
R4 = tune(R4, 0.3, 0.6)
R5 = tune(R5, 0.3, 0.55)
R6 = tune(R6, 0.3, 0.5)
R7 = tune(R7, 0.28, 0.42)

rare = [
    P("i19r1", "Назовите ИИ-помощника для программирования", "Как GitHub Copilot",
      "Name an AI coding assistant", "Like GitHub Copilot",
      ["помощник", "ии помощник", "ии-помощник", "ассистент", "для программирования", "ии", "нейросеть"], ["assistant", "ai assistant", "coding assistant", "ai", "the", "a"], R1, ROWS1,
      "Засчитывать ИИ-помощников для программирования: плагины и редакторы со встроенным ИИ (Copilot, Cursor, Windsurf), консольные и автономные агенты (Claude Code, Codex, Aider, Devin), универсальные чат-боты, которыми пишут код (ChatGPT, Gemini, DeepSeek), и закрытые продукты (Kite, CodeWhisperer). Сам продукт и его старое название (CodeWhisperer и Amazon Q Developer, Codota и Tabnine) считаются одним ответом. Среды разработки без ИИ, поисковики и сайты вопросов и ответов не засчитывать. Названия компаний (OpenAI, Anthropic) засчитываются как их главный продукт для кода.",
      "Count AI coding assistants: plugins and editors with built-in AI (Copilot, Cursor, Windsurf), command-line and autonomous agents (Claude Code, Codex, Aider, Devin), general chatbots people use to write code (ChatGPT, Gemini, DeepSeek) and discontinued products (Kite, CodeWhisperer). A product and its older name (CodeWhisperer and Amazon Q Developer, Codota and Tabnine) are one answer. IDEs without AI, search engines and Q&A sites do not count. Company names (OpenAI, Anthropic) count as their main coding product.",
      ("Tabnine", "инструмент автодополнения кода на генеративном ИИ основали в 2013 году в Тель-Авиве Дрор Вайс и Эран Яхав под названием Codota, а Tabnine он стал только в мае 2021 года",
       "this generative-AI code completion tool was founded in Tel Aviv in 2013 by Dror Weiss and Eran Yahav under the name Codota, and became Tabnine only in May 2021")),
    P("i19r2", "Назовите метод регуляризации или другой способ бороться с переобучением", "Как dropout",
      "Name a regularization technique or another way to fight overfitting", "Like dropout",
      ["метод", "регуляризация", "способ", "способ бороться", "техника", "метод регуляризации"], ["technique", "method", "regularization", "way", "the", "a"], R2, ROWS2,
      "Засчитывать методы регуляризации и другие способы бороться с переобучением: штрафы на веса (L1, L2, Elastic Net), dropout и его варианты, ранняя остановка, аугментация данных, ансамбли, прунинг, упрощение модели, больше данных, нормализацию (batch norm, как регуляризирующий приём), отбор признаков, шум и сглаживание меток. Слово «регуляризация» само по себе засчитывать как общий ответ. Оптимизаторы, функции активации, оборудование, проблему переобучения и приёмы, которые его усиливают (больше эпох), не засчитывать.",
      "Count regularization techniques and other ways to fight overfitting: weight penalties (L1, L2, Elastic Net), dropout and its variants, early stopping, data augmentation, ensembles, pruning, model simplification, more data, normalisation (batch norm, as a regularising trick), feature selection, noise and label smoothing. The word regularization alone counts as the general answer. Optimizers, activation functions, hardware, the overfitting problem itself and things that make it worse (more epochs) do not count.",
      ("Elastic net", "метод линейно объединяет штрафы L1 и L2 из лассо и гребневой регрессии, а предложили его в 2005 году Хуэй Цзоу и Тревор Хасти",
       "the method linearly combines the L1 and L2 penalties of lasso and ridge regression, and it was proposed in 2005 by Hui Zou and Trevor Hastie")),
    P("i19r3", "Назовите термин из линейной алгебры", "Как собственный вектор или определитель",
      "Name a term from linear algebra", "Like eigenvector or determinant",
      ["термин", "линейная алгебра", "из линейной алгебры", "понятие"], ["term", "linear algebra", "concept", "the", "a"], R3, ROWS3,
      "Засчитывать термины, теоремы, операции и разложения из линейной алгебры (собственный вектор, определитель, ранг, SVD, метод Гаусса, теорема Кэли-Гамильтона, матрица Теплица). Единственное и множественное число считаются одним ответом. Термины матанализа (производная, градиент, интеграл), общие слова («алгебра») и школьную алгебру не засчитывать.",
      "Count terms, theorems, operations and decompositions from linear algebra (eigenvector, determinant, rank, SVD, Gaussian elimination, Cayley-Hamilton theorem, Toeplitz matrix). Singular and plural are one answer. Calculus terms (derivative, gradient, integral), general words (algebra) and school algebra do not count.",
      ("Moore-Penrose pseudoinverse", "псевдообратную матрицу независимо описали Э. Г. Мур в 1920 году, Арне Бьерхаммар в 1951 и Роджер Пенроуз в 1955, а ещё раньше, в 1903 году, Эрик Ивар Фредгольм ввёл псевдообратный оператор для интегральных операторов",
       "the pseudoinverse was independently described by E. H. Moore in 1920, Arne Bjerhammar in 1951 and Roger Penrose in 1955, and even earlier, in 1903, Erik Ivar Fredholm introduced a pseudoinverse for integral operators")),
    P("i19r4", "Назовите функцию или команду, которая выводит текст на экран", "Любой язык, как print или console.log",
      "Name a function or command that prints text to the screen", "Any language, like print or console.log",
      ["функция", "команда", "вывод", "функция вывода", "команда вывода"], ["function", "command", "output", "print function", "the", "a"], R4, ROWS4,
      "Засчитывать функции, макросы, операторы и команды любого языка или оболочки, которые выводят текст на экран или в консоль: print, printf, cout, echo, System.out.println, console.log, puts, Write-Host. Варианты одного языка (print и println в Kotlin, Write-Host и Write-Output) считаются разными ответами, если названия разные. Функции с «()» и без считаются одним ответом. Ввод (scanf, cin), возврат значения и логирование в файл без вывода на экран не засчитывать.",
      "Count functions, macros, statements and commands of any language or shell that print text to the screen or console: print, printf, cout, echo, System.out.println, console.log, puts, Write-Host. Variants with different names (print and println in Kotlin, Write-Host and Write-Output) are different answers. A name with and without () is one answer. Input (scanf, cin), returning a value and logging to a file without screen output do not count.",
      ("printk", "это printf-подобная функция ядра Linux для форматирования и записи сообщений в журнал ядра: обычный printf в ядре недоступен, поэтому ядро получило собственный вывод",
       "this printf-like function of the Linux kernel formats and writes kernel log entries; the usual printf is not available inside the kernel, which is why the kernel has its own output function")),
    P("i19r5", "Назовите облачного провайдера", "Как AWS; любой страны",
      "Name a cloud provider", "Like AWS; any country",
      ["провайдер", "облачный провайдер", "облако", "облачный"], ["provider", "cloud provider", "cloud", "the", "a"], R5, ROWS5,
      "Засчитывать компании, которые сдают в аренду облачную инфраструктуру или платформу: AWS, Azure, Google Cloud, Yandex Cloud, DigitalOcean, Hetzner, облака из России, Китая и других стран, а также PaaS-хостинги (Heroku, Vercel) и бывшие провайдеры (Joyent, Rackspace). Название компании и название её облака считаются одним ответом. Инструменты (Kubernetes, Docker, Terraform), личные хранилища файлов (Google Drive, iCloud) и хостинг кода (GitHub) не засчитывать.",
      "Count companies that rent out cloud infrastructure or a platform: AWS, Azure, Google Cloud, Yandex Cloud, DigitalOcean, Hetzner, clouds from Russia, China and other countries, as well as PaaS hosts (Heroku, Vercel) and former providers (Joyent, Rackspace). A company name and the name of its cloud are one answer. Tools (Kubernetes, Docker, Terraform), personal file storage (Google Drive, iCloud) and code hosting (GitHub) do not count.",
      ("Joyent", "Samsung купила её 15 июня 2016 года, публичное облако Triton закрыли в ноябре 2019 года, а сейчас Joyent внутреннее подразделение Samsung и облачных услуг больше не продаёт",
       "Samsung acquired it on 15 June 2016, its Triton public cloud closed in November 2019, and today Joyent is an internal organisation of Samsung that no longer sells cloud services")),
    P("i19r6", "Назовите одноплатный компьютер или микроконтроллер", "Как Raspberry Pi или Arduino",
      "Name a single-board computer or microcontroller", "Like Raspberry Pi or Arduino",
      ["плата", "одноплатный компьютер", "микроконтроллер", "одноплатник", "мк", "компьютер"], ["board", "single board computer", "microcontroller", "sbc", "mcu", "the", "a"], R6, ROWS6,
      "Засчитывать одноплатные компьютеры и микроконтроллеры (чипы и платы на них): Raspberry Pi, Arduino, ESP32, STM32, BeagleBone, Jetson, ATmega, PIC, 8051. Конкретные модели платы (Arduino Uno, Raspberry Pi 4) считаются тем же ответом, что и семейство, если для них нет отдельного названия в списке. Названия производителей, FPGA, обычные ПК и смартфоны не засчитывать.",
      "Count single-board computers and microcontrollers (chips and boards built on them): Raspberry Pi, Arduino, ESP32, STM32, BeagleBone, Jetson, ATmega, PIC, 8051. Specific models (Arduino Uno, Raspberry Pi 4) count as the same answer as their family unless the list gives them a separate name. Manufacturer names, FPGAs, ordinary PCs and smartphones do not count.",
      ("AVR", "архитектуру придумали два студента Норвежского института технологии, Альф-Эгиль Боген и Вегард Воллан; Atmel говорит, что AVR ничего не означает, но принято считать, что это Alf and Vegard's RISC processor",
       "the architecture was conceived by two students of the Norwegian Institute of Technology, Alf-Egil Bogen and Vegard Wollan; Atmel says AVR stands for nothing in particular, but it is commonly accepted to mean Alf and Vegard's RISC processor")),
    P("i19r7", "Назовите известный интернет-мем", "Мем с названием, как рикролл",
      "Name a famous internet meme", "A named meme, like Rickroll",
      ["мем", "интернет мем", "интернет-мем", "известный мем"], ["meme", "internet meme", "famous meme", "the", "a"], R7, ROWS7,
      "Засчитывать мемы с устоявшимся названием: изображения, видео, фразы, танцы и челленджи (рикролл, Doge, Nyan Cat, Distracted Boyfriend, Harlem Shake, Превед медвед). Название мема и имя героя мема (Pepe и Pepe the Frog, Harold и Hide the Pain Harold) считаются одним ответом. Общие слова («мем», «прикол»), платформы (TikTok), интернет-слова без мема («лол») и просто «кот» не засчитывать.",
      "Count memes with an established name: images, videos, phrases, dances and challenges (Rickroll, Doge, Nyan Cat, Distracted Boyfriend, Harlem Shake, Preved Medved). A meme name and the name of its hero (Pepe and Pepe the Frog, Harold and Hide the Pain Harold) are one answer. General words (meme, joke), platforms (TikTok), internet words without a meme (lol) and just cat do not count.",
      ("Hampster Dance", "страницу сделала в августе 1997 года на GeoCities канадская студентка Дейдра Лакарт: она поспорила с сестрой и лучшей подругой, у кого на сайте будет больше посетителей, а название отсылало к её хомяку Хэмптону",
       "a Canadian student, Deidre LaCarte, made the page on GeoCities in August 1997 after a bet with her sister and best friend over who could get the most web traffic; the name nodded to her pet hamster, Hampton")),
]

write_day(19, rare, OUT, EN_OUT, "gen_it_day19.py")
