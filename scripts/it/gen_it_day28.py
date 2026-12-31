"""Generate content/it/days/day28.json and content/it/en/day28_en.txt (IT Edition day 28 = 2027-01-28).

Usage (from the project folder):
    python scripts/it/gen_it_day28.py content/it/days/day28.json content/it/en/day28_en.txt
    python scripts/add_en.py content/it/days/day28.json content/it/en/day28_en.txt
    python scripts/it/verify_it_day.py content/it/days/day28.json

Prompts: content/it/candidates_days7-30.json, ids i28r1..i28r7 (r8x spare not needed).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Shares are eyeball estimates (unverified). Golden facts checked on Wikipedia 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_help_d26_30 import Q, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---- i28r1 European IT company. Golden: en.wikipedia.org/wiki/Opera_(web_browser) (read 2026-12-31): "In 1994, Jon
# Stephenson von Tetzchner and Geir Ivarsoy started developing the Opera web browser while working at Telenor ... In 1995,
# they founded Opera Software AS."
R1 = """
SAP | сап, sap se | 0.22 | SAP | sap se
Spotify | спотифай, спотик | 0.16 | Spotify
Nokia | нокиа | 0.06 | Nokia
JetBrains | джетбрейнс, джет брейнс, jet brains | 0.05 | JetBrains | jet brains
Kaspersky | касперский, лаборатория касперского, kaspersky lab | 0.05 | Kaspersky | kaspersky lab
Ericsson | эрикссон, эриксон | 0.04 | Ericsson
ASML | асмл | 0.04 | ASML
Yandex | яндекс | 0.04 | Yandex
Siemens | сименс | 0.03 | Siemens
Arm | arm holdings, арм | 0.03 | Arm | arm holdings
Philips | филипс | 0.02 | Philips
Revolut | револют, ревoлют | 0.02 | Revolut
Booking.com | букинг, booking, букинг ком | 0.02 | Booking.com | booking
Ubisoft | юбисофт, убисофт | 0.02 | Ubisoft
Avast | аваст | 0.02 | Avast
VK | вк, вконтакте, mail.ru group, vk company, мейл ру, mail.ru | 0.02 | VK | vkontakte, mail.ru group, vk company, mail.ru
Klarna | кларна | 0.015 | Klarna
Proton | proton ag, protonmail, proton mail, протон | 0.015 | Proton | proton ag, protonmail, proton mail
CD Projekt | cd projekt red, сд проект, сд проект ред | 0.015 | CD Projekt | cd projekt red
Mistral AI | mistral, мистраль | 0.012 | Mistral AI | mistral
DeepMind | дипмайнд, дип майнд, google deepmind | 0.01 | DeepMind | google deepmind
Infineon | инфинеон | 0.01 | Infineon
Dassault Systemes | dassault systèmes, дассо системс, дассо | 0.01 | Dassault Systemes | dassault systèmes, dassault
Capgemini | капджемини | 0.01 | Capgemini
Adyen | адьен, адиен | 0.01 | Adyen
1C | 1с | 0.01 | 1C
ESET | эсет | 0.01 | ESET
Vodafone | водафон | 0.008 | Vodafone
Deutsche Telekom | дойче телеком, t-mobile germany | 0.008 | Deutsche Telekom
Wise | transferwise, трансфер вайз, вайз | 0.008 | Wise | transferwise
Zalando | заландо | 0.008 | Zalando
Bolt | болт | 0.008 | Bolt
Hetzner | хетцнер, хецнер | 0.008 | Hetzner
Bitdefender | битдефендер | 0.008 | Bitdefender
Orange | оранж | 0.006 | Orange
OVHcloud | ovh, овх | 0.006 | OVHcloud | ovh
Atos | атос | 0.006 | Atos
NXP | nxp semiconductors | 0.006 | NXP | nxp semiconductors
Rovio | ровио | 0.006 | Rovio
Supercell | суперселл | 0.005 | Supercell
STMicroelectronics | stmicro, st micro, ст микроэлектроникс | 0.005 | STMicroelectronics | stmicro, st micro
Sage | sage group | 0.004 | Sage | sage group
DeepL | дипл, дип эл | 0.004 | DeepL
N26 | н26 | 0.004 | N26
Deezer | дизер | 0.004 | Deezer
Criteo | критео | 0.004 | Criteo
Elastic | elasticsearch company, elastic nv | 0.004 | Elastic | elastic nv
Acronis | акронис | 0.004 | Acronis
Raspberry Pi | raspberry pi ltd, распберри пай, малина | 0.003 | Raspberry Pi | raspberry pi ltd
Allegro | аллегро | 0.003 | Allegro
Playtech | плейтек | 0.003 | Playtech
Telia | телия | 0.003 | Telia
Vinted | винтед | 0.003 | Vinted
Glovo | глово | 0.003 | Glovo
Sophos | софос | 0.003 | Sophos
Delivery Hero | делливери хиро | 0.003 | Delivery Hero
Olivetti | оливетти | 0.003 | Olivetti
Mojang | моджанг | 0.003 | Mojang
Graphcore | графкор | 0.002 | Graphcore
Celonis | целонис | 0.002 | Celonis
Arduino | ардуино | 0.002 | Arduino
Acorn Computers | acorn, акорн | 0.002 | Acorn Computers | acorn
Software AG | софтвер аг | 0.002 | Software AG
Mollie | молли | 0.002 | Mollie
Scaleway | скейлвей | 0.002 | Scaleway
Just Eat | джаст ит | 0.002 | Just Eat
Opera | opera software, опера, браузер опера | 0.0012 | Opera | opera software
Nordic Semiconductor | nordic, нордик семикондактор | 0.001 | Nordic Semiconductor | nordic
Qt Company | trolltech, троллтек, qt group | 0.001 | Qt Company | trolltech, qt group
Psion | псион | 0.001 | Psion
Nixdorf | никсдорф, nixdorf computer | 0.001 | Nixdorf | nixdorf computer
Temenos | теменос | 0.001 | Temenos
Typeform | тайпформ | 0.001 | Typeform
Darktrace | даркtrace, даркtрейс | 0.001 | Darktrace
Mullvad | муллвад | 0.001 | Mullvad
"""
ROWS1 = [
    ("google", "штаб-квартира Google в США, а не в Европе", "Google is headquartered in the USA, not in Europe"),
    ("microsoft", "штаб-квартира Microsoft в США, а не в Европе", "Microsoft is headquartered in the USA, not in Europe"),
    ("apple", "штаб-квартира Apple в США, а не в Европе", "Apple is headquartered in the USA, not in Europe"),
    ("samsung", "штаб-квартира Samsung в Южной Корее, а не в Европе", "Samsung is headquartered in South Korea, not in Europe"),
    ("amazon", "штаб-квартира Amazon в США, а не в Европе", "Amazon is headquartered in the USA, not in Europe"),
    ("ibm", "штаб-квартира IBM в США, а не в Европе", "IBM is headquartered in the USA, not in Europe"),
]

# ---- i28r2 IT company named after a person. Golden: en.wikipedia.org/wiki/Fairchild_Semiconductor (read 2026-12-31):
# Sherman Fairchild's Fairchild Camera and Instrument created the semiconductor division for the "traitorous eight".
R2 = """
Dell | делл, dell technologies, dell computer | 0.28 | Dell | dell technologies, dell computer
Tesla | тесла, tesla motors | 0.24 | Tesla | tesla motors
HP | hp inc, hewlett-packard, hewlett packard, хьюлетт паккард, хьюлетт-паккард, эйчпи, hewlett packard enterprise, hpe | 0.12 | HP | hp inc, hewlett-packard, hewlett packard, hewlett packard enterprise, hpe
Siemens | сименс | 0.03 | Siemens
Ericsson | эрикссон, эриксон | 0.02 | Ericsson
Kaspersky | касперский, лаборатория касперского, kaspersky lab | 0.06 | Kaspersky | kaspersky lab
Philips | филипс | 0.01 | Philips
Bosch | бош | 0.01 | Bosch
Bell Labs | bell laboratories, белл лабс, лаборатории белла, bell | 0.01 | Bell Labs | bell laboratories, bell
Dolby | долби, dolby laboratories | 0.008 | Dolby | dolby laboratories
Bose | боз, боуз | 0.008 | Bose
Bloomberg | блумберг | 0.006 | Bloomberg
Casio | касио | 0.006 | Casio
Garmin | гармин | 0.005 | Garmin
Yamaha | ямаха | 0.004 | Yamaha
Zeiss | цейс, carl zeiss, карл цейс | 0.004 | Zeiss | carl zeiss
Wang Laboratories | wang, ванг | 0.004 | Wang Laboratories | wang
Wolfram Research | wolfram, вольфрам, wolfram alpha | 0.004 | Wolfram Research | wolfram, wolfram alpha
Cray | крей, cray research | 0.004 | Cray | cray research
Marconi | маркони | 0.004 | Marconi
Edison | эдисон, edison electric | 0.003 | Edison | edison electric
Sennheiser | зенхайзер | 0.003 | Sennheiser
Westinghouse | вестингауз | 0.003 | Westinghouse
Harman Kardon | harman, харман кардон | 0.003 | Harman Kardon | harman
Honeywell | хонивелл | 0.003 | Honeywell
Dassault | dassault systemes, dassault systèmes, дассо | 0.003 | Dassault | dassault systemes
Sinclair Research | sinclair, синклер, sinclair radionics | 0.003 | Sinclair Research | sinclair, sinclair radionics
Tandy | тэнди | 0.002 | Tandy
Olivetti | оливетти | 0.002 | Olivetti
Burroughs | берроуз, burroughs corporation | 0.002 | Burroughs | burroughs corporation
Amdahl | амдал | 0.002 | Amdahl
Moog | муг | 0.002 | Moog
Remington | ремингтон, remington rand | 0.002 | Remington | remington rand
Schneider Electric | schneider, шнайдер электрик, шнайдер | 0.002 | Schneider Electric | schneider
Rockwell | рокуэлл, rockwell automation | 0.002 | Rockwell | rockwell automation
Fairchild Semiconductor | fairchild, фэйрчайлд, фейрчайлд | 0.0012 | Fairchild Semiconductor | fairchild
Osborne Computer | osborne, осборн | 0.001 | Osborne Computer | osborne
Bull | groupe bull, bull sas, компани бюль | 0.001 | Bull | groupe bull, bull sas
Zuse KG | zuse, цузе | 0.001 | Zuse KG | zuse
Nixdorf | никсдорф | 0.001 | Nixdorf
Hasselblad | хассельблад | 0.001 | Hasselblad
Hollerith | tabulating machine company, холлерит | 0.0005 | Hollerith | tabulating machine company
Underwood | андервуд | 0.0005 | Underwood
Leica | лейка, leitz | 0.002 | Leica | leitz
Dyson | дайсон | 0.004 | Dyson
"""
ROWS2 = [
    ("microsoft", "название не от имени человека", "the name is not from a person"),
    ("apple", "название не от имени человека", "the name is not from a person"),
    ("google", "название не от имени человека (это искажённое googol)", "the name is not from a person (it is a variation of googol)"),
    ("amazon", "название не от имени человека", "the name is not from a person"),
    ("sony", "название не от имени человека", "the name is not from a person"),
    ("oracle", "название не от имени человека", "the name is not from a person"),
]

# ---- i28r3 way to make an AI model smaller or faster. Golden: en.wikipedia.org/wiki/Pruning_(artificial_neural_network)
# (read 2026-12-31): "Introduced in the 1980s, Optimal Brain Damage prunes neural networks using the diagonal of the
# Hessian matrix of the loss function as a scoring mechanism for the saliency or importance of a weight".
R3 = """
Quantization | квантизация, квантование, int8, int4, int8 квантизация, quantisation, квантизация модели, квантование модели | 0.34 | Quantization | quantisation, int8, int4, int8 quantization
Pruning | прунинг, прореживание, обрезка, отсечение, обрезка весов, прунинг модели, пруннинг | 0.17 | Pruning
Knowledge distillation | дистилляция, дистилляция знаний, distillation, model distillation, дистилляция модели, дистиллирование | 0.16 | Knowledge distillation | distillation, model distillation
Mixed precision | смешанная точность, fp16, fp16 обучение, half precision, bf16, bfloat16, половинная точность | 0.02 | Mixed precision | fp16, half precision, bf16, bfloat16
Flash Attention | flashattention, фласт аттеншн, флеш аттеншн, flash-attention | 0.015 | Flash Attention | flashattention, flash-attention
KV cache | kv кэш, кэш ключей и значений, kv-cache, kv кеш, key value cache | 0.012 | KV cache | kv-cache, key value cache
Mixture of experts | moe, смесь экспертов, миксчер оф экспертс | 0.012 | Mixture of experts | moe
ONNX | onnx runtime, onnx конвертация, onnxruntime | 0.01 | ONNX | onnx runtime, onnxruntime
TensorRT | тензор рт, tensor rt | 0.01 | TensorRT | tensor rt
Post-training quantization | ptq, посттренировочное квантование, post training quantization | 0.01 | Post-training quantization | ptq, post training quantization
Sparsity | разреженность, sparse model, разреженные модели, разреживание | 0.01 | Sparsity | sparse model
Speculative decoding | спекулятивное декодирование, speculative sampling | 0.008 | Speculative decoding | speculative sampling
Low-rank factorization | low rank, низкоранговое разложение, low-rank decomposition, matrix factorization, факторизация матриц, разложение по рангу, low rank factorization | 0.008 | Low-rank factorization | low rank, low-rank decomposition, matrix factorization, low rank factorization
Batching | батчинг, пакетная обработка, батчевая обработка | 0.008 | Batching
Caching | кэширование, кеширование, кэш | 0.006 | Caching | cache
GPTQ | gptq квантизация | 0.006 | GPTQ
Quantization-aware training | qat, обучение с учётом квантования, quantization aware training | 0.006 | Quantization-aware training | qat, quantization aware training
Weight sharing | разделение весов, shared weights, parameter sharing | 0.006 | Weight sharing | shared weights, parameter sharing
Operator fusion | kernel fusion, слияние операторов, layer fusion, fused kernels, fusion, слияние слоёв | 0.005 | Operator fusion | kernel fusion, layer fusion, fused kernels, fusion
AWQ | activation-aware weight quantization, awq квантизация | 0.004 | AWQ | activation-aware weight quantization
GGUF | gguf формат, gguf квантизация, ggml | 0.004 | GGUF | gguf format, ggml
Neural architecture search | nas, поиск архитектуры, поиск нейросетевых архитектур | 0.004 | Neural architecture search | nas
Lottery ticket hypothesis | гипотеза лотерейного билета, lottery ticket | 0.004 | Lottery ticket hypothesis | lottery ticket
Structured pruning | структурированный прунинг, структурная обрезка | 0.004 | Structured pruning
Tensor decomposition | тензорное разложение, tensor factorization, tucker decomposition, cp decomposition | 0.004 | Tensor decomposition | tensor factorization, tucker decomposition, cp decomposition
Dynamic quantization | динамическое квантование | 0.004 | Dynamic quantization
Sparse attention | разреженное внимание, sparse attention mechanism | 0.004 | Sparse attention
Unstructured pruning | неструктурированный прунинг | 0.003 | Unstructured pruning
Continuous batching | непрерывный батчинг, in-flight batching, continuous batch | 0.002 | Continuous batching | in-flight batching, continuous batch
Gradient checkpointing | чекпоинтинг градиентов, activation checkpointing, чекпоинтинг активаций | 0.002 | Gradient checkpointing | activation checkpointing
Early exit | ранний выход, early exiting | 0.002 | Early exit | early exiting
Offloading | выгрузка на cpu, cpu offload, offload | 0.002 | Offloading | cpu offload, offload
Prompt caching | кэширование промптов, prefix caching, кэширование префикса | 0.002 | Prompt caching | prefix caching
Binarization | бинаризация, binary neural network, бинарные сети, binary weights | 0.002 | Binarization | binary neural network, binary weights
Magnitude pruning | прунинг по величине, обрезка по величине | 0.002 | Magnitude pruning
PagedAttention | paged attention, vllm paged attention | 0.0015 | PagedAttention | paged attention
Grouped-query attention | gqa, grouped query attention, групповое внимание запросов | 0.0012 | Grouped-query attention | gqa, grouped query attention
Optimal Brain Damage | obd, оптимальное повреждение мозга | 0.0012 | Optimal Brain Damage | obd
Huffman coding of weights | huffman, deep compression, кодирование хаффмана | 0.0012 | Huffman coding of weights | huffman, deep compression
Ternary weights | тернарные веса, ternary quantization, троичные веса | 0.0012 | Ternary weights | ternary quantization
SmoothQuant | smooth quant | 0.0012 | SmoothQuant | smooth quant
Multi-query attention | mqa, multi query attention | 0.001 | Multi-query attention | mqa, multi query attention
Weight clustering | кластеризация весов, weight sharing clustering | 0.001 | Weight clustering
Sliding window attention | оконное внимание, window attention | 0.0008 | Sliding window attention | window attention
Linear attention | линейное внимание | 0.0008 | Linear attention
Hashing trick | hashednets, hashing weights | 0.0008 | Hashing trick | hashednets
Optimal Brain Surgeon | obs, оптимальный хирург мозга | 0.0006 | Optimal Brain Surgeon | obs
"""
ROWS3 = [
    ("lora", "LoRA это способ дообучения, а не способ сделать готовую модель меньше или быстрее", "LoRA is a fine-tuning method, not a way to make a finished model smaller or faster"),
    ("fine tuning", "дообучение не делает модель меньше или быстрее", "fine-tuning does not make a model smaller or faster"),
    ("дообучение", "дообучение не делает модель меньше или быстрее", "fine-tuning", "fine-tuning does not make a model smaller or faster"),
    ("больше gpu", "это покупка железа, а не метод для самой модели", "more gpus", "buying hardware, not a method for the model itself"),
    ("transfer learning", "перенос обучения не делает модель меньше или быстрее", "transfer learning does not make a model smaller or faster"),
    ("prompt engineering", "это работа с запросами, а не со скоростью модели", "it works on prompts, not on model speed"),
]

# ---- i28r4 MLOps tool. Golden: en.wikipedia.org/wiki/Data_Version_Control (read 2026-12-31): "DVC is a free and
# open-source, platform-agnostic version system for data, machine learning models, and experiments ... The first (beta)
# version of DVC 0.6 was launched in May 2017."
R4 = """
MLflow | ml flow, млфлоу, эмэлфлоу | 0.3 | MLflow | ml flow
Kubeflow | кубфлоу, kubeflow pipelines, kfp | 0.12 | Kubeflow | kubeflow pipelines, kfp
Weights & Biases | wandb, w&b, weights and biases, вандб, веитс энд байасес, wb | 0.08 | Weights & Biases | wandb, w&b, weights and biases, wb
SageMaker | amazon sagemaker, aws sagemaker, сагемейкер | 0.04 | SageMaker | amazon sagemaker, aws sagemaker
Airflow | apache airflow, эйрфлоу, эирфлоу | 0.04 | Airflow | apache airflow
TensorBoard | тензорборд, tensor board | 0.03 | TensorBoard | tensor board
Vertex AI | vertex, вертекс ai, google vertex | 0.02 | Vertex AI | vertex, google vertex
Neptune | neptune.ai, нептун | 0.015 | Neptune | neptune.ai
Azure ML | azure machine learning, azure ml studio, azureml | 0.015 | Azure ML | azure machine learning, azureml
Triton | nvidia triton, triton inference server | 0.012 | Triton | nvidia triton, triton inference server
BentoML | bento ml, бенто | 0.01 | BentoML | bento ml
Comet | comet ml, cometml | 0.01 | Comet | comet ml, cometml
Prefect | префект | 0.008 | Prefect
Dagster | дагстер | 0.006 | Dagster
Seldon | seldon core, селдон | 0.006 | Seldon | seldon core
Evidently | evidently ai, эвидентли | 0.006 | Evidently | evidently ai
TorchServe | torch serve | 0.006 | TorchServe | torch serve
TensorFlow Serving | tf serving, tensorflow serve | 0.006 | TensorFlow Serving | tf serving
TFX | tensorflow extended | 0.006 | TFX | tensorflow extended
Ray | ray serve, ray cluster | 0.006 | Ray | ray serve, ray cluster
Optuna | оптуна | 0.006 | Optuna
Metaflow | метафлоу | 0.004 | Metaflow
ClearML | clear ml, клирмл | 0.004 | ClearML | clear ml
Feast | feast feature store | 0.004 | Feast | feast feature store
Great Expectations | gx, great expectation | 0.004 | Great Expectations | gx
KServe | kfserving | 0.004 | KServe | kfserving
ZenML | зенмл | 0.003 | ZenML
Kedro | кедро | 0.003 | Kedro
Argo Workflows | argo, арго | 0.003 | Argo Workflows | argo
Arize | arize ai, arize phoenix | 0.002 | Arize | arize ai, arize phoenix
DVC | data version control, dvc iterative, дивиси, ди-ви-си | 0.002 | DVC | data version control, dvc iterative
Pachyderm | пачидерм | 0.0012 | Pachyderm
Flyte | флайт | 0.0012 | Flyte
Hopsworks | хопсворкс | 0.0012 | Hopsworks
Polyaxon | полиаксон | 0.0012 | Polyaxon
Tecton | тектон | 0.0012 | Tecton
Fiddler | fiddler ai | 0.0008 | Fiddler | fiddler ai
WhyLabs | whylabs ai | 0.0008 | WhyLabs | whylabs ai
Determined AI | determined, детерминед | 0.0008 | Determined AI | determined
MLRun | ml run | 0.0008 | MLRun | ml run
Sacred | sacred ml | 0.0008 | Sacred | sacred ml
Algorithmia | алгоритмия | 0.0008 | Algorithmia
Valohai | валохай | 0.0008 | Valohai
Cortex | cortex labs | 0.0008 | Cortex | cortex labs
whylogs | why logs | 0.0006 | whylogs | why logs
Guild AI | guild | 0.0004 | Guild AI | guild
Nuclio | нуклио | 0.0004 | Nuclio
"""
ROWS4 = [
    ("kubernetes", "это оркестратор контейнеров общего назначения, а не специальный MLOps-инструмент", "a general container orchestrator, not a dedicated MLOps tool"),
    ("docker", "это контейнеры общего назначения, а не специальный MLOps-инструмент", "general containers, not a dedicated MLOps tool"),
    ("streamlit", "это инструмент для интерфейсов, а не для трекинга, деплоя или мониторинга моделей", "a UI tool, not for tracking, deploying or monitoring models"),
    ("git", "это общая система контроля версий, а не MLOps-инструмент", "a general version control system, not an MLOps tool"),
    ("jenkins", "это общий инструмент CI, а не специальный MLOps-инструмент", "a general CI tool, not a dedicated MLOps tool"),
    ("jupyter", "это среда для ноутбуков, а не MLOps-инструмент", "a notebook environment, not an MLOps tool"),
]

# ---- i28r5 software design principle. Golden: en.wikipedia.org/wiki/Robustness_principle (read 2026-12-31): "the
# robustness principle is a design guideline for software that states: 'be conservative in what you do, be liberal in
# what you accept from others' ... also known as Postel's law, after Jon Postel, who used the wording in an early
# specification of TCP."
R5 = """
DRY | dont repeat yourself, don't repeat yourself, не повторяйся, драй, don t repeat yourself | 0.25 | DRY | dont repeat yourself, don't repeat yourself
KISS | keep it simple stupid, keep it simple, кисс, будь проще, принцип простоты, keep it short and simple | 0.25 | KISS | keep it simple stupid, keep it simple
SOLID | солид, принципы solid | 0.12 | SOLID
YAGNI | you aren't gonna need it, you arent gonna need it, яgни, ягни, вам это не понадобится, you ain't gonna need it | 0.08 | YAGNI | you aren't gonna need it, you arent gonna need it, you ain't gonna need it
Single responsibility principle | srp, принцип единственной ответственности, единственная ответственность, single responsibility, s в solid | 0.03 | Single responsibility principle | srp, single responsibility
Open-closed principle | ocp, принцип открытости закрытости, открыт закрыт, open closed principle, open/closed, openclosed | 0.02 | Open-closed principle | ocp, open closed principle, open/closed
Liskov substitution principle | lsp, принцип подстановки лисков, подстановка барбары лисков, liskov, принцип лисков | 0.02 | Liskov substitution principle | lsp, liskov
Dependency inversion principle | dip, инверсия зависимостей, принцип инверсии зависимостей, dependency inversion | 0.02 | Dependency inversion principle | dip, dependency inversion
Interface segregation principle | isp, принцип разделения интерфейсов, разделение интерфейсов, interface segregation | 0.015 | Interface segregation principle | isp, interface segregation
Separation of concerns | soc, разделение ответственности, разделение обязанностей | 0.015 | Separation of concerns | soc
Composition over inheritance | композиция вместо наследования, предпочитай композицию | 0.012 | Composition over inheritance | favor composition over inheritance, prefer composition over inheritance
Law of Demeter | закон деметры, принцип наименьшего знания, principle of least knowledge, закон деметера | 0.01 | Law of Demeter | principle of least knowledge
Inversion of control | ioc, инверсия управления | 0.008 | Inversion of control | ioc
Principle of least astonishment | pola, принцип наименьшего удивления, принцип наименьшей неожиданности, least surprise, principle of least surprise | 0.006 | Principle of least astonishment | pola, least surprise, principle of least surprise
Low coupling | слабая связанность, loose coupling, низкая связанность | 0.005 | Low coupling | loose coupling
High cohesion | высокая связность, сильная связность | 0.005 | High cohesion
Convention over configuration | соглашение вместо конфигурации, coc | 0.005 | Convention over configuration | coc
Fail fast | отказывай быстро, падай быстро, fail-fast | 0.004 | Fail fast | fail-fast
Unix philosophy | философия unix, делай одно дело хорошо, do one thing well, философия юникс | 0.004 | Unix philosophy | do one thing well
Conway's law | закон конвея, conways law | 0.004 | Conway's law | conways law
Information hiding | сокрытие информации | 0.003 | Information hiding
Rule of three | правило трёх, правило трех | 0.003 | Rule of three
Boy Scout rule | правило бойскаута, оставь код чище | 0.003 | Boy Scout rule | boy scout principle
Tell, don't ask | tell dont ask, не спрашивай говори | 0.003 | Tell, don't ask | tell dont ask
Principle of least privilege | polp, принцип наименьших привилегий, наименьших привилегий, least privilege | 0.003 | Principle of least privilege | polp, least privilege
Premature optimization | преждевременная оптимизация | 0.003 | Premature optimization
Program to an interface | программируй на уровне интерфейсов, programming to interface | 0.003 | Program to an interface | programming to interface
GRASP | грасп | 0.003 | GRASP
Abstraction | абстракция | 0.003 | Abstraction
Design by contract | dbc, проектирование по контракту | 0.002 | Design by contract | dbc
Single source of truth | ssot, единый источник истины | 0.002 | Single source of truth | ssot
Secure by default | безопасность по умолчанию | 0.002 | Secure by default
Defense in depth | глубокая защита, многоуровневая защита | 0.002 | Defense in depth
Worse is better | чем хуже тем лучше | 0.0015 | Worse is better
Robustness principle | postel's law, postels law, закон постела, принцип устойчивости, принцип робастности, принцип надёжности постела, be liberal in what you accept | 0.0012 | Robustness principle | postel's law, postels law, be liberal in what you accept
Command-query separation | cqs, разделение команд и запросов, command query separation | 0.0012 | Command-query separation | cqs, command query separation
Orthogonality | ортогональность | 0.001 | Orthogonality
Hyrum's law | закон хайрама, hyrums law | 0.0008 | Hyrum's law | hyrums law
Rule of least power | принцип наименьшей мощности, least power | 0.0006 | Rule of least power | least power
Make illegal states unrepresentable | сделай невозможные состояния непредставимыми | 0.0006 | Make illegal states unrepresentable
Parse, don't validate | parse dont validate | 0.0006 | Parse, don't validate | parse dont validate
Pit of success | яма успеха | 0.0004 | Pit of success
Stable dependencies principle | sdp | 0.0004 | Stable dependencies principle | sdp
Acyclic dependencies principle | adp | 0.0004 | Acyclic dependencies principle | adp
"""
ROWS5 = [
    ("singleton", "Singleton это паттерн проектирования, а не принцип", "Singleton is a design pattern, not a principle"),
    ("factory", "Factory это паттерн проектирования, а не принцип", "Factory is a design pattern, not a principle"),
    ("mvc", "MVC это архитектурный паттерн, а не принцип", "MVC is an architectural pattern, not a principle"),
    ("observer", "Observer это паттерн проектирования, а не принцип", "Observer is a design pattern, not a principle"),
    ("agile", "Agile это методология, а не принцип проектирования ПО", "Agile is a methodology, not a software design principle"),
    ("tdd", "TDD это практика разработки, а не принцип проектирования", "TDD is a development practice, not a design principle"),
]

# ---- i28r6 known data breach. Golden: en.wikipedia.org/wiki/RockYou (read 2026-12-31): the December 2009 breach exposed
# over 32 million user accounts with passwords stored in plain text.
R6 = """
Equifax | эквифакс, equifax 2017, утечка equifax | 0.22 | Equifax | equifax 2017
Yahoo | яху, yahoo 2013, yahoo 2014, утечка yahoo | 0.15 | Yahoo | yahoo 2013, yahoo 2014
LinkedIn | линкедин, linkedin 2012 | 0.06 | LinkedIn | linkedin 2012
Facebook | фейсбук, cambridge analytica, кембридж аналитика, facebook 2019, cambridge | 0.06 | Facebook | cambridge analytica, facebook 2019
Target | таргет, target 2013 | 0.04 | Target | target 2013
Sony PlayStation Network | sony, psn, playstation network, сони, sony psn, sony 2011 | 0.04 | Sony PlayStation Network | sony, psn, playstation network, sony psn, sony 2011
Marriott | мариотт, marriott starwood, starwood | 0.03 | Marriott | marriott starwood, starwood
Capital One | кэпитал уан, capital one 2019 | 0.03 | Capital One | capital one 2019
Ashley Madison | эшли мэдисон, эшли мадисон | 0.03 | Ashley Madison
Sony Pictures | sony pictures 2014, sony pictures entertainment | 0.02 | Sony Pictures | sony pictures 2014
Adobe | адоби, adobe 2013 | 0.02 | Adobe | adobe 2013
eBay | ebay, ибей, ebay 2014 | 0.02 | eBay | ebay 2014
T-Mobile | t mobile, тмобайл, т-мобайл | 0.02 | T-Mobile | t mobile
SolarWinds | солар виндс, соларвиндс, sunburst | 0.02 | SolarWinds | sunburst
Panama Papers | панамское досье, панамагейт, панамские документы | 0.02 | Panama Papers
Uber | убер, uber 2016 | 0.015 | Uber | uber 2016
Dropbox | дропбокс, dropbox 2012 | 0.015 | Dropbox | dropbox 2012
Twitter | твиттер, twitter 2022 | 0.015 | Twitter | twitter 2022
LastPass | ластпасс, last pass | 0.015 | LastPass | last pass
Home Depot | хоум депо | 0.01 | Home Depot
OPM | office of personnel management, opm 2015, управление кадров сша | 0.01 | OPM | office of personnel management, opm 2015
AT&T | att, эй ти энд ти | 0.01 | AT&T | att
JPMorgan Chase | jpmorgan, jp morgan, джей пи морган | 0.01 | JPMorgan Chase | jpmorgan, jp morgan
Twitch | твич, twitch leak | 0.01 | Twitch | twitch leak
Yandex | яндекс, утечка яндекса, yandex source code leak, yandex 2022 | 0.01 | Yandex | yandex source code leak, yandex 2022
Sberbank | сбербанк, сбер | 0.01 | Sberbank | sber
Anthem | антем, anthem 2015 | 0.008 | Anthem | anthem 2015
Ticketmaster | тикетмастер | 0.008 | Ticketmaster
MOVEit | moveit transfer, moveit 2023 | 0.008 | MOVEit | moveit transfer, moveit 2023
Okta | окта, okta 2022 | 0.006 | Okta | okta 2022
Snowflake | сноуфлейк, snowflake 2024 | 0.006 | Snowflake | snowflake 2024
Experian | экспириан | 0.006 | Experian
TJX | tj maxx, tjx companies | 0.006 | TJX | tj maxx, tjx companies
MySpace | майспейс, my space | 0.006 | MySpace | my space
Delivery Club | деливери клаб, delivery club 2022 | 0.005 | Delivery Club | delivery club 2022
Heartland Payment Systems | heartland, heartland payment | 0.005 | Heartland Payment Systems | heartland, heartland payment
Collection #1 | collection 1, collection one, коллекция 1 | 0.005 | Collection #1 | collection 1, collection one
Tumblr | тумблр | 0.004 | Tumblr
Nvidia | нвидиа, nvidia 2022 | 0.004 | Nvidia | nvidia 2022
Samsung | самсунг, samsung 2022 | 0.004 | Samsung | samsung 2022
British Airways | бритиш эйрвейс, british airways 2018 | 0.004 | British Airways | british airways 2018
Canva | канва, canva 2019 | 0.003 | Canva | canva 2019
Zynga | зинга, zynga 2019 | 0.003 | Zynga | zynga 2019
Optus | оптус | 0.003 | Optus
Medibank | медибанк | 0.003 | Medibank
Quora | квора | 0.003 | Quora
Friend Finder Networks | adultfriendfinder, adult friend finder, friendfinder | 0.003 | Friend Finder Networks | adultfriendfinder, adult friend finder, friendfinder
Stratfor | стратфор | 0.003 | Stratfor
Hacking Team | хакинг тим | 0.003 | Hacking Team
Cloudbleed | клаудблид, cloudflare leak | 0.003 | Cloudbleed | cloudflare leak
Verizon | верайзон | 0.003 | Verizon
Rockstar Games | rockstar, gta 6 leak, утечка gta 6, gta vi leak, рокстар | 0.003 | Rockstar Games | rockstar, gta 6 leak, gta vi leak
VK | вк, вконтакте, vkontakte | 0.003 | VK | vkontakte
Gawker | гокер | 0.002 | Gawker
SDEK | cdek, сдэк, сдек | 0.002 | SDEK | cdek
Robinhood | робингуд | 0.002 | Robinhood
Zoom | зум | 0.002 | Zoom
RockYou | рокъю, рок ю, rockyou 2009 | 0.0012 | RockYou | rockyou 2009
Neiman Marcus | неймен маркус | 0.0012 | Neiman Marcus
Staples | стейплс | 0.0012 | Staples
VTech | втек | 0.0012 | VTech
Evernote | эвернот | 0.001 | Evernote
Ledger | леджер, ledger 2020 | 0.001 | Ledger | ledger 2020
Badoo | бадоо | 0.001 | Badoo
Deezer | дизер | 0.001 | Deezer
Dailymotion | дейлимоушн | 0.0008 | Dailymotion
Cathay Pacific | катай пасифик | 0.0008 | Cathay Pacific
Imgur | имгур | 0.0006 | Imgur
Disqus | дисквс | 0.0006 | Disqus
Last.fm | lastfm, last fm | 0.0006 | Last.fm | lastfm, last fm
Bitly | битли | 0.0006 | Bitly
Michaels | майклс | 0.0006 | Michaels
"""
ROWS6 = [
    ("heartbleed", "Heartbleed это уязвимость в OpenSSL, а не утечка в конкретной компании", "Heartbleed is a vulnerability in OpenSSL, not a breach at a particular company"),
    ("wikileaks", "WikiLeaks это публикатор, а не утечка в компании или сервисе", "WikiLeaks is a publisher, not a breach at a company or service"),
    ("snowden", "это разоблачение, а не утечка в компании или сервисе", "a whistleblower disclosure, not a breach at a company or service"),
    ("wannacry", "это вирус-вымогатель, а не утечка данных", "a ransomware outbreak, not a data breach"),
    ("phishing", "это вид атаки, а не утечка в конкретной компании", "a type of attack, not a breach at a particular company"),
    ("haveibeenpwned", "это сервис проверки утечек, а не сама утечка", "haveibeenpwned", "a breach-checking service, not a breach itself"),
]

# ---- i28r7 tech company slogan or motto. Golden: en.wikipedia.org/wiki/Sega (read 2026-12-31): Sega's marketing
# campaign for the Genesis used "slogans including 'Genesis does what Nintendon't'".
R7 = """
Think Different | думай иначе, think different apple, apple think different, думай по-другому | 0.28 | Think Different | think different apple, apple think different
Don't be evil | dont be evil, не будь злом, не делай зла, do no evil, don t be evil, не будь злым, не причиняй зла | 0.2 | Don't be evil | dont be evil, do no evil, don t be evil
Intel Inside | интел внутри, intel inside intel | 0.06 | Intel Inside
Move fast and break things | двигайся быстро и ломай вещи, move fast break things, двигайся быстро и ломай все, быстро двигайся и ломай | 0.06 | Move fast and break things | move fast break things
Connecting People | connecting people nokia, соединяя людей, объединяя людей, nokia connecting people | 0.04 | Connecting People | connecting people nokia, nokia connecting people
IBM THINK | think, думай, think ibm | 0.06 | THINK | think, think ibm
Yandex finds everything | найдётся всё, найдется все, яндекс найдётся всё, найдётся все, найдется всё | 0.04 | Yandex finds everything | yandex finds everything
A computer on every desk | компьютер на каждом столе, a computer on every desk and in every home, компьютер на каждом столе и в каждом доме | 0.035 | A computer on every desk | a computer on every desk and in every home
It just works | оно просто работает, it just works apple | 0.03 | It just works
Write once, run anywhere | write once run anywhere, wora, напиши один раз запускай везде, java write once | 0.03 | Write once, run anywhere | write once run anywhere, wora
Where do you want to go today | куда вы хотите отправиться сегодня, куда ты хочешь пойти сегодня, where do you want to go today microsoft | 0.02 | Where do you want to go today
There's an app for that | there is an app for that, для этого есть приложение, есть приложение для этого, theres an app for that | 0.02 | There's an app for that | there is an app for that, theres an app for that
Organize the world's information | организовать всю информацию мира, организовать мировую информацию, organize the worlds information | 0.02 | Organize the world's information | organize the worlds information
Do you Yahoo | do you yahoo, ты яху, yahoo slogan | 0.02 | Do you Yahoo
The free encyclopedia | свободная энциклопедия, свободная энциклопедия википедия, wikipedia the free encyclopedia | 0.02 | The free encyclopedia | wikipedia the free encyclopedia
Life's Good | lifes good, жизнь прекрасна, lg life's good, life is good | 0.01 | Life's Good | lifes good, lg life's good, life is good
Live in Your World. Play in Ours | live in your world play in ours, playstation live in your world | 0.01 | Live in Your World. Play in Ours | live in your world play in ours
The network is the computer | сеть это компьютер, сеть - это компьютер, the network is the computer sun | 0.01 | The network is the computer | the network is the computer sun
1,000 songs in your pocket | 1000 songs in your pocket, 1000 песен в твоём кармане, тысяча песен в кармане, 1000 песен в кармане | 0.01 | 1,000 songs in your pocket | 1000 songs in your pocket
Designed by Apple in California | designed by apple in california, разработано apple в калифорнии, разработано в калифорнии | 0.01 | Designed by Apple in California | designed by apple in california
What's happening | whats happening, что происходит, whats happening twitter | 0.01 | What's happening | whats happening
Music for everyone | музыка для всех, spotify music for everyone | 0.01 | Music for everyone | spotify music for everyone
Facebook is free | it's free and always will be, бесплатно и всегда будет, its free and always will be, it is free and always will be | 0.008 | It's free and always will be | its free and always will be, it is free and always will be, facebook is free
The way it's meant to be played | the way its meant to be played, tw imtbp, nvidia the way its meant to be played | 0.008 | The way it's meant to be played | the way its meant to be played
Work hard. Have fun. Make history | work hard have fun make history, работай усердно веселись твори историю, работай упорно веселись твори историю | 0.008 | Work hard. Have fun. Make history | work hard have fun make history
Empower every person on the planet to achieve more | empower every person and organization on the planet to achieve more, дать каждому человеку возможность достичь большего, миссия microsoft, achieve more | 0.012 | Empower every person on the planet to achieve more | empower every person and organization on the planet to achieve more, achieve more
Belong anywhere | belong anywhere airbnb, будь как дома где угодно, чувствуй себя как дома | 0.005 | Belong anywhere
Python: batteries included | batteries included, батарейки включены, батарейки в комплекте | 0.005 | Batteries included | python batteries included
Hello, I'm a Mac | hello im a mac, i'm a mac, привет я mac, im a mac | 0.005 | Hello, I'm a Mac | hello im a mac, i'm a mac, im a mac
Day 1 | day one, день первый, день 1 | 0.005 | Day 1 | day one
Hewlett-Packard Invent | hp invent, invent | 0.006 | HP Invent | hp invent, invent, hewlett packard invent
Dude, you're getting a Dell | dude youre getting a dell, чувак у тебя будет dell, dude youre getting a dell, чувак тебе достанется dell | 0.006 | Dude, you're getting a Dell | dude youre getting a dell
There's more than one way to do it | there is more than one way to do it, tmtowtdi, существует более одного способа, theres more than one way to do it | 0.004 | There's more than one way to do it | there is more than one way to do it, tmtowtdi, theres more than one way to do it
Remember everything | помни всё, evernote remember everything, помни все | 0.004 | Remember everything | evernote remember everything
Bing it | bing it microsoft, бингуй | 0.004 | Bing it
Linux for human beings | linux для людей, linux for human beings ubuntu, ubuntu linux for human beings | 0.004 | Linux for human beings | ubuntu linux for human beings
The computer for the rest of us | компьютер для остальных, the computer for the rest of us macintosh | 0.004 | The computer for the rest of us
Now you're playing with power | now youre playing with power, теперь ты играешь с силой | 0.003 | Now you're playing with power | now youre playing with power
Blast processing | бласт процессинг | 0.003 | Blast processing
It Only Does Everything | it only does everything playstation 2, он умеет всё | 0.003 | It Only Does Everything
Oracle Software. Hardware. Complete | software hardware complete, software. hardware. complete | 0.004 | Software. Hardware. Complete | software hardware complete
The Human Network | welcome to the human network, human network cisco | 0.003 | The Human Network | welcome to the human network
Fearless concurrency | rust fearless concurrency, бесстрашная конкурентность | 0.002 | Fearless concurrency | rust fearless concurrency
Do What You Can't | do what you cant, samsung do what you cant | 0.002 | Do What You Can't | do what you cant
Jump In | jump in xbox, xbox jump in | 0.002 | Jump In | xbox jump in
Take back the web | take back the web firefox, верни веб | 0.002 | Take back the web | take back the web firefox
Simplify your life | dropbox simplify your life | 0.002 | Simplify your life | dropbox simplify your life
Free as in freedom | free as in speech, свободный как свобода | 0.002 | Free as in freedom | free as in speech
The future is Fusion | amd the future is fusion | 0.0012 | The future is Fusion | amd the future is fusion
Genesis does what Nintendon't | sega does what nintendon't, sega does what nintendont, genesis does what nintendont, genesis does what nintendon t, нинтендонт | 0.0012 | Genesis does what Nintendon't | sega does what nintendon't, sega does what nintendont, genesis does what nintendont, genesis does what nintendon t
Be together. Not the same | be together not the same, samsung be together | 0.001 | Be together. Not the same | be together not the same
Ruby: A programmer's best friend | a programmers best friend, лучший друг программиста | 0.0012 | A programmer's best friend | a programmers best friend
"""
ROWS7 = [
    ("just do it", "это слоган Nike, а не IT-компании", "this is Nike's slogan, not an IT company's"),
    ("i'm lovin' it", "это слоган McDonald's, а не IT-компании", "this is McDonald's slogan, not an IT company's"),
    ("big blue", "это прозвище IBM, а не слоган", "a nickname of IBM, not a slogan"),
    ("google", "название компании, а не слоган", "a company name, not a slogan"),
    ("apple", "название компании, а не слоган", "a company name, not a slogan"),
    ("just google it", "это не слоган компании", "not an official company slogan"),
]

rare = [
    Q("i28r1", ["компания", "европейская компания", "it компания", "европа"], ["company", "european company", "it company", "europe", "the"], R1, ROWS1,
      "Засчитывать IT-компании со штаб-квартирой в Европе (включая Россию, Украину и Турцию, но не США и Азию): SAP, Spotify, Nokia, JetBrains, Kaspersky, Yandex, Revolut, Mistral AI, Opera и другие. Компания под полным и коротким названием (Dassault Systemes и Dassault) считается одним ответом. Компании со штаб-квартирой в США (Google, Microsoft) и Азии (Samsung) не засчитывать.",
      "Count IT companies headquartered in Europe (including Russia, Ukraine and Turkey, but not the USA or Asia): SAP, Spotify, Nokia, JetBrains, Kaspersky, Yandex, Revolut, Mistral AI, Opera and others. A company under its full and short name (Dassault Systemes and Dassault) is one answer. Companies headquartered in the USA (Google, Microsoft) or Asia (Samsung) do not count.",
      ("Opera", "над браузером Opera Йон фон Тетцхнер и Гейр Иварсёй начали работать в 1994 году в Telenor, а в 1995 году основали Opera Software AS",
       "Jon Stephenson von Tetzchner and Geir Ivarsoy started developing the Opera browser at Telenor in 1994, and founded Opera Software AS in 1995")),
    Q("i28r2", ["компания", "it компания", "фамилия", "человек"], ["company", "it company", "surname", "person", "the"], R2, ROWS2,
      "Засчитывать IT- и технологические компании, названные в честь человека: Dell (Майкл Делл), Tesla (Никола Тесла), HP (Хьюлетт и Паккард), Siemens, Ericsson, Kaspersky, Fairchild и другие. Название компании с и без добавки (Dell и Dell Technologies, HP и Hewlett-Packard) считается одним ответом. Компании, названные не в честь человека (Apple, Google, Microsoft), не засчитывать.",
      "Count IT and technology companies named after a person: Dell (Michael Dell), Tesla (Nikola Tesla), HP (Hewlett and Packard), Siemens, Ericsson, Kaspersky, Fairchild and others. A company name with or without a suffix (Dell and Dell Technologies, HP and Hewlett-Packard) is one answer. Companies not named after a person (Apple, Google, Microsoft) do not count.",
      ("Fairchild Semiconductor", "Fairchild Semiconductor создала компания Fairchild Camera and Instrument Шермана Фэйрчайлда как полупроводниковое подразделение для «предательской восьмёрки»",
       "Fairchild Semiconductor was created by Sherman Fairchild's Fairchild Camera and Instrument as a semiconductor division for the traitorous eight")),
    Q("i28r3", ["способ", "метод", "техника", "оптимизация", "сжатие модели"], ["way", "method", "technique", "optimization", "optimisation", "model compression", "the"], R3, ROWS3,
      "Засчитывать способы сделать готовую ИИ-модель меньше, быстрее или экономнее при работе: квантизация, прунинг, дистилляция, смешанная точность, KV-кэш, Flash Attention, спекулятивное декодирование, смесь экспертов и редкие (Optimal Brain Damage, GPTQ, AWQ). Одно и то же под разными названиями (прунинг и обрезка, квантизация и int8) считается одним ответом. Дообучение (LoRA, fine-tuning), перенос обучения, покупка железа и работа с промптами не засчитываются.",
      "Count ways to make a finished AI model smaller, faster or cheaper to run: quantization, pruning, distillation, mixed precision, KV cache, Flash Attention, speculative decoding, mixture of experts and rare ones (Optimal Brain Damage, GPTQ, AWQ). The same method under different names (pruning and trimming, quantization and int8) is one answer. Fine-tuning (LoRA), transfer learning, buying hardware and prompt work do not count.",
      ("Optimal Brain Damage", "метод Optimal Brain Damage появился в 1980-х и прореживает нейросеть, оценивая важность каждого веса по диагонали матрицы Гессе функции потерь",
       "Optimal Brain Damage, introduced in the 1980s, prunes a neural network by scoring the importance of each weight with the diagonal of the Hessian matrix of the loss function")),
    Q("i28r4", ["инструмент", "mlops", "платформа", "сервис"], ["tool", "mlops", "platform", "service", "the"], R4, ROWS4,
      "Засчитывать MLOps-инструменты для трекинга экспериментов, версионирования данных и моделей, деплоя, оркестрации и мониторинга моделей: MLflow, Kubeflow, Weights & Biases, SageMaker, Airflow, DVC, BentoML, Prefect, Dagster, Seldon и другие. Название с версией и без (Kubeflow и Kubeflow Pipelines) считается одним ответом. Общие инструменты (Kubernetes, Docker, Git, Jenkins, Streamlit, Jupyter) не засчитывать.",
      "Count MLOps tools for experiment tracking, data and model versioning, deployment, orchestration and monitoring: MLflow, Kubeflow, Weights & Biases, SageMaker, Airflow, DVC, BentoML, Prefect, Dagster, Seldon and others. A name with and without a part (Kubeflow and Kubeflow Pipelines) is one answer. General tools (Kubernetes, Docker, Git, Jenkins, Streamlit, Jupyter) do not count.",
      ("DVC", "DVC это свободная система версий для данных, моделей и экспериментов; первая бета-версия DVC 0.6 вышла в мае 2017 года",
       "DVC is a free and open-source version system for data, machine learning models and experiments; the first beta, DVC 0.6, was launched in May 2017")),
    Q("i28r5", ["принцип", "принцип проектирования", "принцип разработки", "правило"], ["principle", "design principle", "rule", "law", "the"], R5, ROWS5,
      "Засчитывать принципы проектирования и разработки ПО: DRY, KISS, YAGNI, SOLID и его пять принципов по отдельности, закон Деметры, композиция вместо наследования, принцип устойчивости (закон Постела) и редкие (Hyrum's law, Rule of least power). SOLID и каждая буква SOLID (например, Single responsibility) считаются разными ответами. Паттерны проектирования (Singleton, MVC), методологии (Agile) и практики (TDD) не засчитывать.",
      "Count software design and development principles: DRY, KISS, YAGNI, SOLID and its five principles separately, Law of Demeter, composition over inheritance, the robustness principle (Postel's law) and rare ones (Hyrum's law, Rule of least power). SOLID and each SOLID letter (for example Single responsibility) are different answers. Design patterns (Singleton, MVC), methodologies (Agile) and practices (TDD) do not count.",
      ("Robustness principle", "принцип устойчивости, или закон Постела, гласит: «будь консервативен в том, что делаешь, и либерален в том, что принимаешь от других»; формулировку Джон Постел использовал в ранней спецификации TCP",
       "the robustness principle, also known as Postel's law, says: be conservative in what you do, be liberal in what you accept from others; Jon Postel used the wording in an early TCP specification")),
    Q("i28r6", ["утечка", "утечка данных", "компания", "взлом"], ["breach", "data breach", "leak", "company", "hack", "the"], R6, ROWS6,
      "Засчитывать известные утечки данных, названные по компании или сервису, где они случились: Equifax, Yahoo, LinkedIn, Target, Marriott, Adobe, Яндекс, а также RockYou и другие. Утечка называется по компании (Equifax 2017 и Equifax считаются одним ответом). Уязвимости (Heartbleed), вирусы-вымогатели (WannaCry), виды атак и публикаторы (WikiLeaks) не засчитывать.",
      "Count well-known data breaches named after the company or service where they happened: Equifax, Yahoo, LinkedIn, Target, Marriott, Adobe, Yandex, and also RockYou and others. A breach is named by its company (Equifax 2017 and Equifax are one answer). Vulnerabilities (Heartbleed), ransomware outbreaks (WannaCry), types of attack and publishers (WikiLeaks) do not count.",
      ("RockYou", "в декабре 2009 года у RockYou утекли данные более чем 32 миллионов пользователей, а пароли хранились открытым текстом",
       "in December 2009 RockYou lost the data of over 32 million users, with passwords stored in plain text")),
    Q("i28r7", ["слоган", "девиз", "лозунг", "фраза"], ["slogan", "motto", "tagline", "phrase", "the"], R7, ROWS7,
      "Засчитывать слоганы и девизы IT-компаний и их продуктов на английском или русском: Think Different, Don't be evil, Intel Inside, Move fast and break things, Connecting People, «Найдётся всё», Sega «Genesis does what Nintendon't» и другие. Слоган с названием компании и без него (Think Different и Apple Think Different) считается одним ответом; перевод на русский засчитывается. Названия компаний и слоганы нетехнологических компаний (Just Do It) не засчитывать.",
      "Count slogans and mottos of IT companies and their products in English or Russian: Think Different, Don't be evil, Intel Inside, Move fast and break things, Connecting People, Yandex's Find everything, Sega's Genesis does what Nintendon't and others. A slogan with and without the company name (Think Different and Apple Think Different) is one answer; the Russian translation counts. Company names and slogans of non-tech companies (Just Do It) do not count.",
      ("Genesis does what Nintendon't", "в рекламной кампании против Nintendo Sega использовала слоган «Genesis does what Nintendon't»",
       "in its campaign against Nintendo, Sega used slogans including Genesis does what Nintendon't")),
]

write_day(28, rare, OUT, EN_OUT, "gen_it_day28.py")
