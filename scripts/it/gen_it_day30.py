"""Generate content/it/days/day30.json and content/it/en/day30_en.txt (IT Edition day 30 = 2027-01-30).

Usage (from the project folder):
    python scripts/it/gen_it_day30.py content/it/days/day30.json content/it/en/day30_en.txt
    python scripts/add_en.py content/it/days/day30.json content/it/en/day30_en.txt
    python scripts/it/verify_it_day.py content/it/days/day30.json

Prompts: content/it/candidates_days7-30.json, ids i30r1..i30r7 (r8x spare not needed).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Shares are eyeball estimates (unverified). Golden facts checked on Wikipedia 2026-12-31.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_help_d26_30 import Q, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---- i30r1 programmer holy war. Golden: en.wikipedia.org/wiki/Endianness (read 2026-12-31): the terms big-endian and
# little-endian were "introduced by Danny Cohen in an Internet Experiment Note published in 1980", borrowed from
# Gulliver's Travels by Jonathan Swift.
R1 = """
Tabs vs spaces | табы против пробелов, табы или пробелы, tabs or spaces, пробелы против табов, табуляция против пробелов, tabs versus spaces | 0.3 | Tabs vs spaces | tabs or spaces, tabs versus spaces
Vim vs Emacs | vim против emacs, vim или emacs, emacs против vim, вим против эмакс, emacs vs vim, vi vs emacs | 0.22 | Vim vs Emacs | vim or emacs, emacs vs vim, vi vs emacs
Windows vs Linux | windows против linux, винда против линукса, linux vs windows, линукс против винды, windows или linux | 0.08 | Windows vs Linux | linux vs windows, windows or linux
iOS vs Android | ios против android, айфон против андроида, android vs ios, андроид против айфона, iphone vs android | 0.07 | iOS vs Android | android vs ios, iphone vs android
Mac vs PC | mac против pc, мак против пк, apple против windows, pc vs mac, макбук против виндовс | 0.05 | Mac vs PC | pc vs mac
Static vs dynamic typing | статическая против динамической типизации, статика против динамики, static vs dynamic, dynamic vs static typing | 0.025 | Static vs dynamic typing | static vs dynamic, dynamic vs static typing
Python vs JavaScript | python против javascript, python vs js, питон против джаваскрипта | 0.015 | Python vs JavaScript | python vs js
Java vs C# | java против c#, джава против шарпа, c# vs java | 0.012 | Java vs C# | c# vs java
Intel vs AMD | intel против amd, интел против амд, amd vs intel | 0.02 | Intel vs AMD | amd vs intel
Nvidia vs AMD | nvidia против amd, нвидиа против амд, amd vs nvidia, nvidia или amd | 0.015 | Nvidia vs AMD | amd vs nvidia
Light vs dark theme | светлая против тёмной темы, светлая тема против тёмной, light or dark theme, dark vs light | 0.02 | Light vs dark theme | light or dark theme, dark vs light
Camel case vs snake case | camelcase против snake_case, camelcase vs snakecase, кэмел против снейк, camel vs snake | 0.015 | Camel case vs snake case | camelcase vs snakecase, camel vs snake
Python 2 vs 3 | python 2 против python 3, питон 2 против питон 3, python2 vs python3 | 0.012 | Python 2 vs 3 | python2 vs python3, python 2 vs python 3
Git vs SVN | git против svn, гит против свн, svn vs git | 0.01 | Git vs SVN | svn vs git
Merge vs rebase | merge против rebase, мёрж против ребейза, rebase vs merge | 0.01 | Merge vs rebase | rebase vs merge
Monolith vs microservices | монолит против микросервисов, микросервисы против монолита, microservices vs monolith | 0.015 | Monolith vs microservices | microservices vs monolith
SQL vs NoSQL | sql против nosql, nosql против sql, nosql vs sql | 0.015 | SQL vs NoSQL | nosql vs sql
React vs Angular | react против angular, реакт против ангуляра, angular vs react | 0.012 | React vs Angular | angular vs react
Chrome vs Firefox | chrome против firefox, хром против файрфокса, firefox vs chrome | 0.01 | Chrome vs Firefox | firefox vs chrome
PlayStation vs Xbox | playstation против xbox, плейстейшн против иксбокс, xbox vs playstation, ps против xbox | 0.012 | PlayStation vs Xbox | xbox vs playstation, ps vs xbox
Open source vs proprietary | open source против проприетарного, опенсорс против проприетарного ПО, free vs proprietary software | 0.008 | Open source vs proprietary | free vs proprietary software
Mouse vs keyboard | мышь против клавиатуры, мышка против клавиатуры, keyboard vs mouse | 0.008 | Mouse vs keyboard | keyboard vs mouse
IDE vs text editor | ide против текстового редактора, ide или редактор, ide vs editor | 0.01 | IDE vs text editor | ide vs editor
OOP vs functional programming | ооп против функционального программирования, oop vs fp, функциональное против ооп | 0.012 | OOP vs functional programming | oop vs fp
Semicolons in JavaScript | точка с запятой в javascript, точки с запятой в js, semicolons or no semicolons | 0.008 | Semicolons in JavaScript | semicolons in js, semicolons or no semicolons
Brace style | расстановка скобок, фигурные скобки на новой строке, k&r vs allman, allman vs k&r, brace placement | 0.008 | Brace style | brace placement, k&r vs allman, allman vs k&r
GNOME vs KDE | gnome против kde, гном против кде, kde vs gnome | 0.008 | GNOME vs KDE | kde vs gnome
systemd vs init | systemd против init, systemd vs sysvinit, systemd против sysvinit | 0.006 | systemd vs init | systemd vs sysvinit
Arch vs Ubuntu | arch против ubuntu, арч против убунту, ubuntu vs arch | 0.006 | Arch vs Ubuntu | ubuntu vs arch
Debian vs Ubuntu | debian против ubuntu, дебиан против убунту, ubuntu vs debian | 0.005 | Debian vs Ubuntu | ubuntu vs debian
Linux vs BSD | linux против bsd, линукс против bsd, bsd vs linux | 0.005 | Linux vs BSD | bsd vs linux
x86 vs ARM | x86 против arm, arm vs x86, x86 или arm | 0.006 | x86 vs ARM | arm vs x86
RISC vs CISC | risc против cisc, cisc vs risc | 0.006 | RISC vs CISC | cisc vs risc
Rust vs C++ | rust против c++, раст против плюсов, c++ vs rust | 0.008 | Rust vs C++ | c++ vs rust
Go vs Rust | go против rust, golang против rust, rust vs go | 0.006 | Go vs Rust | rust vs go
Zero-based vs one-based indexing | индексация с нуля или с единицы, 0 vs 1 indexing, индексация с 0 против 1, 0-based vs 1-based | 0.008 | Zero-based vs one-based indexing | 0 vs 1 indexing, 0-based vs 1-based
Mono repo vs poly repo | монорепо против полирепо, monorepo vs polyrepo, монорепозиторий против нескольких репозиториев | 0.006 | Monorepo vs polyrepo | mono repo vs poly repo
REST vs GraphQL | rest против graphql, graphql vs rest | 0.006 | REST vs GraphQL | graphql vs rest
Vim vs Nano | vim против nano, nano vs vim, вим против нано | 0.004 | Vim vs Nano | nano vs vim
Vim vs VS Code | vim против vs code, vscode vs vim | 0.004 | Vim vs VS Code | vscode vs vim
CRLF vs LF | crlf против lf, windows line endings, концы строк, lf vs crlf, окончания строк | 0.005 | CRLF vs LF | lf vs crlf, line endings
Spaces: 2 vs 4 | 2 пробела против 4, 2 или 4 пробела, 2 vs 4 spaces | 0.005 | 2 vs 4 spaces | 2 or 4 spaces
Trunk-based development vs Git Flow | trunk based vs gitflow, trunk vs gitflow | 0.002 | Trunk-based development vs Git Flow | trunk based vs gitflow
Goto considered harmful | goto вреден, goto считается вредным, использование goto | 0.004 | Goto considered harmful | goto harmful, use of goto
Null vs Option | null против option, null или option | 0.002 | Null vs Option | null or option
Exceptions vs error codes | исключения против кодов ошибок, exceptions or error codes | 0.003 | Exceptions vs error codes | exceptions or error codes
Comma-first style | запятая в начале строки, comma first | 0.0015 | Comma-first style | comma first
Big endian vs little endian | big endian против little endian, порядок байтов, big-endian vs little-endian, little endian vs big endian, endianness, порядок байт, с какого конца разбивать яйца, big endian | 0.0012 | Big endian vs little endian | big-endian vs little-endian, little endian vs big endian, endianness, big endian
Hungarian notation | венгерская нотация, hungarian notation vs no | 0.0015 | Hungarian notation
Emacs vs Sublime | emacs против sublime | 0.0008 | Emacs vs Sublime
Vi vs Vim | vi против vim, vi vs vim | 0.001 | Vi vs Vim | vi vs vim
Tcsh vs bash | tcsh против bash, csh vs bash | 0.001 | Tcsh vs bash | csh vs bash
Fortran vs C | fortran против c, фортран против си | 0.0008 | Fortran vs C
Pascal vs C | pascal против c, паскаль против си | 0.001 | Pascal vs C
"""
ROWS1 = [
    ("cats vs dogs", "это спор не про программирование", "this is not a programming debate"),
    ("coke vs pepsi", "это спор не про программирование", "this is not a programming debate"),
    ("coffee vs tea", "это спор не про программирование", "this is not a programming debate"),
    ("жареное против вареного", "это спор не про программирование", "pizza with pineapple", "this is not a programming debate"),
    ("windows 10 vs windows 11", "это сравнение версий, а не холивар", "windows 10 vs windows 11", "a version comparison, not a holy war"),
    ("agile", "это методология, а не спор", "agile", "a methodology, not a holy war"),
]

# ---- i30r2 closed website/service (not Google). Golden: en.wikipedia.org/wiki/Stage6 (read 2026-12-31): Stage6 was a
# video-sharing site of DivX, Inc. that was shut down on 29 February 2008.
R2 = """
Vine | вайн | 0.18 | Vine
MySpace | майспейс, my space | 0.1 | MySpace | my space
GeoCities | геосити, геоситис, geocities yahoo | 0.1 | GeoCities
Napster | нэпстер, напстер | 0.06 | Napster
ICQ | аська, icq messenger, ася | 0.07 | ICQ | icq messenger
Yahoo Answers | яху ответы, yahoo ответы | 0.04 | Yahoo Answers
AOL Instant Messenger | aim, аим, aol messenger, aol im, aol | 0.04 | AOL Instant Messenger | aim, aol messenger, aol im
MSN Messenger | windows live messenger, msn, мсн мессенджер, msn мессенджер, live messenger | 0.04 | MSN Messenger | windows live messenger, msn, live messenger
Skype | скайп | 0.04 | Skype
Friendster | френдстер | 0.03 | Friendster
Digg | дигг | 0.025 | Digg
Periscope | перископ | 0.025 | Periscope
Megaupload | мегаапплоад, megaupload com | 0.025 | Megaupload
Kazaa | казаа | 0.012 | Kazaa
LimeWire | лаймвайр, лайм вайр | 0.015 | LimeWire
Bebo | бибо, бебо | 0.012 | Bebo
Grooveshark | грувшарк | 0.012 | Grooveshark
Yahoo Messenger | yahoo mess, яху мессенджер | 0.015 | Yahoo Messenger | yahoo mess
Yahoo Groups | yahoo group, яху группы | 0.01 | Yahoo Groups | yahoo group
Altavista | альтависта, alta vista | 0.015 | AltaVista | alta vista
Ask Jeeves | аск дживс, jeeves | 0.008 | Ask Jeeves | jeeves
Excite | эксайт | 0.005 | Excite
Quibi | куиби | 0.012 | Quibi
Mixer | миксер microsoft, mixer microsoft | 0.01 | Mixer | mixer microsoft
Meerkat | миркат | 0.008 | Meerkat
Path | path social, патх | 0.004 | Path | path social
Posterous | постерус | 0.003 | Posterous
Pownce | паунс | 0.002 | Pownce
Hi5 | хай5, hi 5 | 0.008 | Hi5
Xanga | занга | 0.005 | Xanga
Fotolog | фотолог | 0.005 | Fotolog
Friends Reunited | френдс реюнайтед | 0.003 | Friends Reunited
Webshots | вебшотс | 0.003 | Webshots
Rdio | рдио | 0.004 | Rdio
Zune | зун, zune marketplace | 0.008 | Zune
Houseparty | хаус пати, хаусбати | 0.008 | Houseparty
Yik Yak | йик як | 0.005 | Yik Yak
Lycos Europe | lycos, лайкос | 0.003 | Lycos Europe | lycos
Netscape | нетскейп, netscape navigator | 0.012 | Netscape | netscape navigator
RealPlayer | риал плеер | 0.002 | RealPlayer
Windows Live Spaces | live spaces, windows live | 0.003 | Windows Live Spaces | live spaces
Encarta | microsoft encarta, энкарта | 0.01 | Encarta | microsoft encarta
Mail.ru Agent | мейл ру агент, агент mail.ru, @mail.ru agent, mail.ru агент | 0.008 | Mail.ru Agent | mail.ru agent, agent mail.ru
Мой Мир | moi mir, мой мир mail.ru, мой мир@mail.ru, my world mail.ru | 0.008 | Moi Mir | my world mail.ru
Яндекс Народ | narod.ru, народ.ру, народ ру, яндекс.народ | 0.006 | Yandex Narod | narod.ru, narod
LiveInternet | лайвинтернет, liveinternet.ru | 0.003 | LiveInternet | liveinternet.ru
Рамблер Топ100 | rambler top100, рамблер топ 100, топ100 | 0.004 | Rambler Top100 | rambler top 100, top100
Delicious | дели, delicious bookmarks | 0.004 | Delicious | del.icio.us, delicious bookmarks
Magnolia | ma.gnolia | 0.0015 | Ma.gnolia | magnolia
Jaiku | жайку | 0.002 | Jaiku
Stage6 | стейдж6, stage 6, divx stage6, stage six, divx stage 6 | 0.0012 | Stage6 | stage 6, divx stage6, divx stage 6, stage six
Seesmic | сисмик | 0.0012 | Seesmic
Joost | джуст, joost tv | 0.0015 | Joost | joost tv
Veoh | веох | 0.002 | Veoh
MobileMe | mobile me, мобайлми | 0.006 | MobileMe | mobile me
Ping | apple ping, пинг apple | 0.004 | Ping | apple ping
Songbird | сонгбёрд | 0.0012 | Songbird
"""
ROWS2 = [
    ("google reader", "это продукт Google, а по условию они не засчитываются", "google reader", "this is a Google product, which the prompt excludes"),
    ("google plus", "это продукт Google, а по условию они не засчитываются", "google+", "this is a Google product, which the prompt excludes"),
    ("stadia", "это продукт Google, а по условию они не засчитываются", "stadia", "this is a Google product, which the prompt excludes"),
    ("youtube", "сервис работает, не закрыт", "youtube", "the service is running, not closed"),
    ("facebook", "сервис работает, не закрыт", "facebook", "the service is running, not closed"),
    ("netflix", "сервис работает, не закрыт", "netflix", "the service is running, not closed"),
]

# ---- i30r3 LLM tool or library. Golden: en.wikipedia.org/wiki/Llama.cpp (read 2026-12-31): llama.cpp "co-developed
# alongside the GGML project, a general-purpose tensor library".
R3 = """
LangChain | ленгчейн, лэнгчейн, лангчейн, lang chain | 0.28 | LangChain | lang chain
Hugging Face Transformers | transformers, трансформерс, hugging face, huggingface transformers, хаггинг фейс, huggingface | 0.14 | Hugging Face Transformers | transformers, hugging face, huggingface transformers, huggingface
LlamaIndex | ламаиндекс, llama index, ллама индекс, gpt index | 0.1 | LlamaIndex | llama index, gpt index
Ollama | олама, оллама | 0.09 | Ollama
llama.cpp | ллама cpp, llamacpp, llama cpp, ллама.cpp | 0.06 | llama.cpp | llamacpp, llama cpp
vLLM | влллм, vllm, ви ллм | 0.05 | vLLM
OpenAI API | openai sdk, openai python, openai, api openai | 0.05 | OpenAI API | openai sdk, openai python, openai
FAISS | фаисс, faiss facebook | 0.03 | FAISS | faiss facebook
Pinecone | пайнкон, пинекон | 0.025 | Pinecone
Chroma | chromadb, хрома, chroma db | 0.025 | Chroma | chromadb, chroma db
LM Studio | lm studio, лм студио, lmstudio | 0.02 | LM Studio | lmstudio
Haystack | хейстэк, haystack deepset, хэйстек | 0.012 | Haystack | haystack deepset
DSPy | дспай, dspy stanford | 0.012 | DSPy
AutoGPT | автогпт, auto-gpt, auto gpt | 0.02 | AutoGPT | auto-gpt, auto gpt
LangGraph | ленгграф, lang graph | 0.012 | LangGraph | lang graph
CrewAI | крюай, crew ai | 0.012 | CrewAI | crew ai
AutoGen | автоген, microsoft autogen | 0.01 | AutoGen | microsoft autogen
Semantic Kernel | семантик кернел, sk microsoft | 0.01 | Semantic Kernel
Weaviate | виавейт | 0.01 | Weaviate
Qdrant | кьюдрант, квадрант | 0.01 | Qdrant
Milvus | милвус | 0.008 | Milvus
pgvector | пгвектор, pg vector | 0.01 | pgvector | pg vector
Gradio | градио | 0.01 | Gradio
LiteLLM | лайтллм, lite llm | 0.008 | LiteLLM | lite llm
GPT4All | gpt4all, gpt 4 all | 0.01 | GPT4All | gpt 4 all
Text Generation Inference | tgi, тги | 0.006 | Text Generation Inference | tgi
text-generation-webui | oobabooga, оообабуга, webui oobabooga | 0.006 | text-generation-webui | oobabooga
Flowise | флоуайз | 0.005 | Flowise
Dify | дифай | 0.006 | Dify
Langfuse | лангфьюз | 0.004 | Langfuse
LangSmith | лангсмит | 0.006 | LangSmith
Unsloth | ансслот | 0.004 | Unsloth
PEFT | peft huggingface | 0.006 | PEFT
TRL | trl huggingface, transformer reinforcement learning | 0.004 | TRL | transformer reinforcement learning
Axolotl | аксолотль | 0.003 | Axolotl
DeepSpeed | дипспид, deep speed | 0.006 | DeepSpeed | deep speed
Guidance | guidance microsoft | 0.003 | Guidance | guidance microsoft
Outlines | аутлайнс | 0.003 | Outlines
Instructor | instructor python, инструктор | 0.004 | Instructor | instructor python
Ragas | рагас | 0.003 | Ragas
TensorRT-LLM | tensorrt llm, тензорррт ллм | 0.004 | TensorRT-LLM | tensorrt llm
SGLang | sg lang, сглэнг | 0.003 | SGLang | sg lang
MLC LLM | mlc-llm, mlcllm | 0.002 | MLC LLM | mlc-llm
ExLlama | экслама, exllamav2 | 0.002 | ExLlama | exllamav2
Mirascope | мираскоп | 0.001 | Mirascope
Marvin | marvin ai | 0.001 | Marvin | marvin ai
Lance | lancedb, лансдб | 0.0015 | LanceDB | lance
Vespa | веспа | 0.002 | Vespa
Rasa | раса | 0.003 | Rasa
spaCy | спейси, spacy llm | 0.003 | spaCy | spacy llm
Cohere API | cohere, когере | 0.004 | Cohere API | cohere
Anthropic SDK | anthropic api, anthropic, антропик апи | 0.012 | Anthropic SDK | anthropic api, anthropic
GGML | ggml tensor library, гггмл, джи джи эм эл | 0.0012 | GGML | ggml tensor library
Candle | candle huggingface | 0.0012 | Candle | candle huggingface
Llamafile | ламафайл, llama file | 0.0012 | Llamafile | llama file
Jan | jan ai, jan.ai | 0.002 | Jan | jan ai, jan.ai
KoboldCpp | кобольд, koboldcpp, kobold cpp | 0.0012 | KoboldCpp | kobold cpp, kobold
Open WebUI | open webui, openwebui, ollama webui | 0.003 | Open WebUI | openwebui, ollama webui
"""
ROWS3 = [
    ("chatgpt", "ChatGPT это готовый чат-продукт, а не инструмент или библиотека для работы с LLM", "chatgpt", "ChatGPT is a finished chat product, not a tool or library for working with LLMs"),
    ("claude", "Claude это модель, а не библиотека", "claude", "Claude is a model, not a library"),
    ("pytorch", "PyTorch это общий фреймворк глубокого обучения, а не инструмент именно для LLM", "pytorch", "PyTorch is a general deep learning framework, not an LLM-specific tool"),
    ("excel", "Excel это не инструмент для LLM", "excel", "Excel is not an LLM tool"),
    ("gpt 4", "GPT-4 это модель, а не инструмент или библиотека", "gpt 4", "GPT-4 is a model, not a tool or library"),
    ("midjourney", "Midjourney это генератор картинок, а не инструмент для LLM", "midjourney", "Midjourney is an image generator, not an LLM tool"),
]

# ---- i30r4 clustering algorithm. Golden: en.wikipedia.org/wiki/Chinese_whispers_(clustering_method) (read
# 2026-12-31): a clustering algorithm "designed by Chris Biemann and Sven Teresniak in 2005".
R4 = """
K-means | k means, кмеанс, к-средних, k-средних, метод k-средних, kmeans, k-means++, kmeans++, к средних | 0.34 | K-means | k means, kmeans, k-means++, kmeans++
DBSCAN | дбскан, ди-би-скан, db scan | 0.15 | DBSCAN | db scan
Hierarchical clustering | иерархическая кластеризация, агломеративная кластеризация, agglomerative clustering, hierarchical, дендрограмма, agglomerative | 0.1 | Hierarchical clustering | agglomerative clustering, hierarchical, agglomerative
Gaussian mixture model | gmm, гауссовские смеси, смесь гауссианов, em алгоритм, em, expectation maximization, смеси гауссовских распределений, гауссова смесь | 0.08 | Gaussian mixture model | gmm, em, expectation maximization, expectation-maximization
Mean shift | мин шифт, сдвиг среднего, mean-shift, meanshift | 0.04 | Mean shift | mean-shift, meanshift
OPTICS | оптикс | 0.03 | OPTICS
Spectral clustering | спектральная кластеризация | 0.03 | Spectral clustering
Affinity propagation | распространение близости, affinity | 0.02 | Affinity propagation
HDBSCAN | хдбскан | 0.02 | HDBSCAN
BIRCH | бирч | 0.02 | BIRCH
K-medoids | k medoids, k-медоидов, медоиды, pam, partitioning around medoids | 0.015 | K-medoids | k medoids, pam, partitioning around medoids
Fuzzy c-means | fcm, нечёткие c-средних, c-means, c means, нечёткая кластеризация | 0.012 | Fuzzy c-means | fcm, c-means, fuzzy c means
Mini-batch k-means | minibatch kmeans, мини-батч k-means | 0.008 | Mini-batch k-means | minibatch kmeans
Ward's method | ward, метод варда, ward linkage, ward method | 0.008 | Ward's method | ward, ward linkage, ward method
Divisive clustering | дивизимная кластеризация, diana | 0.006 | Divisive clustering | diana
Bisecting k-means | bisecting kmeans, бисекционный k-means | 0.004 | Bisecting k-means | bisecting kmeans
K-modes | k modes, k-мод | 0.005 | K-modes | k modes
K-prototypes | k prototypes | 0.003 | K-prototypes | k prototypes
CLARA | clara clustering | 0.003 | CLARA
CLARANS | кларанс | 0.0025 | CLARANS
CURE | cure clustering | 0.004 | CURE
ROCK | rock clustering | 0.002 | ROCK
CHAMELEON | chameleon, хамелеон | 0.003 | CHAMELEON | chameleon
STING | sting clustering | 0.0025 | STING
CLIQUE | clique clustering | 0.003 | CLIQUE
DENCLUE | denclue clustering | 0.002 | DENCLUE
Self-organizing map | som, карта кохонена, самоорганизующаяся карта, сеть кохонена | 0.006 | Self-organizing map | som, kohonen map
Louvain method | louvain, метод лувена, лувен | 0.006 | Louvain method | louvain
Leiden algorithm | leiden, алгоритм лейдена | 0.004 | Leiden algorithm | leiden
Markov clustering | mcl, марковская кластеризация | 0.003 | Markov clustering | mcl
X-means | x means | 0.003 | X-means | x means
G-means | g means | 0.0015 | G-means | g means
Canopy clustering | canopy, кэнопи | 0.002 | Canopy clustering | canopy
COBWEB | кобвеб | 0.0015 | COBWEB
Subspace clustering | подпространственная кластеризация | 0.002 | Subspace clustering
Single linkage | одиночная связь, single-linkage, nearest neighbor linkage | 0.006 | Single linkage | single-linkage
Complete linkage | полная связь, complete-linkage, farthest neighbor linkage | 0.005 | Complete linkage | complete-linkage
Average linkage | средняя связь, upgma | 0.004 | Average linkage | upgma
Consensus clustering | консенсусная кластеризация, ensemble clustering | 0.002 | Consensus clustering | ensemble clustering
Kernel k-means | ядерный k-means, kernel kmeans | 0.002 | Kernel k-means | kernel kmeans
Agglomerative nesting | agnes, агнес | 0.0012 | Agglomerative nesting | agnes
Chinese whispers | китайский шёпот, chinese whispers algorithm, китайские шепталки | 0.0012 | Chinese whispers | chinese whispers algorithm
Nearest-neighbor chain algorithm | nn chain, nearest neighbor chain | 0.001 | Nearest-neighbor chain algorithm | nn chain, nearest neighbor chain
SLINK | слинк | 0.0008 | SLINK
Minimum spanning tree clustering | кластеризация на основе остовного дерева, mst clustering | 0.002 | Minimum spanning tree clustering | mst clustering
Correlation clustering | корреляционная кластеризация | 0.0012 | Correlation clustering
Information bottleneck | information bottleneck method | 0.0008 | Information bottleneck | information bottleneck method
Biclustering | бикластеризация, co-clustering, двойная кластеризация | 0.002 | Biclustering | co-clustering
Dirichlet process mixture | dp mixture, dpmm | 0.0012 | Dirichlet process mixture | dp mixture, dpmm
"""
ROWS4 = [
    ("pca", "PCA это снижение размерности, а не кластеризация", "PCA is dimensionality reduction, not clustering"),
    ("knn", "kNN это классификатор, а не алгоритм кластеризации", "kNN is a classifier, not a clustering algorithm"),
    ("svm", "SVM это классификатор, а не алгоритм кластеризации", "SVM is a classifier, not a clustering algorithm"),
    ("linear regression", "регрессия это не кластеризация", "regression is not clustering"),
    ("random forest", "случайный лес это классификатор, а не алгоритм кластеризации", "random forest is a classifier, not a clustering algorithm"),
    ("t sne", "t-SNE это визуализация и снижение размерности, а не кластеризация", "t-SNE is visualization and dimensionality reduction, not clustering"),
]

# ---- i30r5 Vim command. Golden: en.wikipedia.org/wiki/Vim_(text_editor) (read 2026-12-31): Vim license "includes some
# charityware clauses that encourage users who enjoy the software to consider donating to children in Uganda";
# the :help uganda command shows the text.
R5 = """
:wq | wq, :wq!, wq!, сохранить и выйти, write quit, сохранить и выйти vim | 0.25 | :wq | wq, :wq!, write quit, save and quit
:q | q, :q!, q!, выйти, выход, выйти без сохранения, quit, :quit, :qa!, qa | 0.2 | :q | q, :q!, quit, :quit, :qa!, qa, quit without saving
:w | write, сохранить, :write, :w!, write file, save | 0.08 | :w | write, :write, :w!, save
i | insert, режим вставки, вставка, режим ввода, insert mode, ай | 0.08 | i | insert, insert mode
dd | удалить строку, delete line, дд, delete a line | 0.07 | dd | delete line, delete a line
yy | копировать строку, yank line, yank, ий, скопировать строку | 0.04 | yy | yank line, yank
p | paste, вставить, put, вставка из буфера | 0.04 | p | paste, put
u | undo, отмена, отменить, откат | 0.04 | u | undo
Esc | escape, выйти из режима вставки, эскейп, normal mode | 0.04 | Esc | escape, normal mode
x | удалить символ, delete char, delete character, х | 0.025 | x | delete char, delete character
o | open line, новая строка ниже, открыть строку | 0.025 | o | open line
gg | в начало файла, go to top, начало файла, gg в начало | 0.025 | gg | go to top, top of file
G | в конец файла, конец файла, go to bottom, end of file | 0.025 | G | go to bottom, end of file
/pattern | поиск, search, найти, /поиск, slash | 0.03 | /pattern | search, find, slash
v | visual, визуальный режим, visual mode, выделение | 0.02 | v | visual, visual mode
:set number | set number, :set nu, set nu, номера строк, показать номера строк, nu | 0.025 | :set number | set number, :set nu, set nu, line numbers
:%s | замена, substitute, :s, :%s/old/new/g, search and replace, заменить, sed в vim, :substitute | 0.025 | :%s/old/new/g | :%s, :s, substitute, search and replace
ZZ | save and exit, сохранить и выйти зз | 0.01 | ZZ | save and exit
dw | delete word, удалить слово | 0.012 | dw | delete word
cw | change word, изменить слово | 0.008 | cw | change word
ciw | change inner word | 0.006 | ciw | change inner word
yiw | yank inner word | 0.003 | yiw | yank inner word
diw | delete inner word | 0.004 | diw | delete inner word
ci" | change inside quotes, ci quotes | 0.004 | ci" | change inside quotes, ci quotes
dap | delete a paragraph, delete paragraph | 0.002 | dap | delete a paragraph, delete paragraph
:help | help, справка, помощь | 0.02 | :help | help
:e | edit, открыть файл, :edit, e, открыть | 0.012 | :e | edit, :edit, e
:sp | split, горизонтальное разделение, :split | 0.008 | :sp | split, :split
:vsp | vsplit, :vsplit, вертикальное разделение | 0.008 | :vsp | vsplit, :vsplit
Ctrl+w | ctrl w, переключение окон, ctrl-w, window commands | 0.008 | Ctrl+w | ctrl w, ctrl-w, window commands
Ctrl+r | ctrl r, redo, повторить | 0.015 | Ctrl+r | ctrl r, redo
Ctrl+v | ctrl v, блочное выделение, visual block, visual block mode | 0.01 | Ctrl+v | ctrl v, visual block
Ctrl+f | ctrl f, page down, страница вниз | 0.004 | Ctrl+f | ctrl f, page down
Ctrl+b | ctrl b, page up, страница вверх | 0.003 | Ctrl+b | ctrl b, page up
a | append, добавить после курсора, append mode | 0.012 | a | append
. (dot command) | повтор, повторить последнюю команду, repeat, точка | 0.012 | . (dot command) | repeat
0 | начало строки, beginning of line, нуль | 0.008 | 0 | beginning of line
b | back word, слово назад | 0.004 | b | back word, previous word
h | влево, left | 0.004 | h | left
j | вниз, down | 0.004 | j | down
k | вверх, up | 0.004 | k | up
l | вправо, right | 0.004 | l | right
:!cmd | shell command, команда оболочки, bang | 0.004 | :!cmd | shell command
:r | read, :read, вставить файл | 0.002 | :r | read, :read
:set paste | set paste, paste mode | 0.004 | :set paste | set paste, paste mode
:noh | nohlsearch, :nohlsearch, убрать подсветку | 0.004 | :noh | nohlsearch, :nohlsearch
:set hlsearch | set hlsearch, hlsearch | 0.002 | :set hlsearch | set hlsearch
:tabnew | tabnew, новая вкладка, новый таб | 0.004 | :tabnew | tabnew
:ls | ls, list buffers, buffers, список буферов, :buffers | 0.004 | :ls | list buffers, :buffers, buffers
:bn | bnext, :bnext, next buffer | 0.0015 | :bn | bnext, :bnext
:cq | cq, quit with error | 0.0012 | :cq | cq, quit with error
:help uganda | help uganda, uganda, :h uganda, h uganda, :help iccf, iccf, help iccf | 0.0012 | :help uganda | help uganda, uganda, :h uganda, iccf, :help iccf
:help 42 | help 42, :h 42, ответ на главный вопрос, 42 | 0.0008 | :help 42 | help 42, :h 42
:smile | smile | 0.0008 | :smile | smile
:help holy-grail | holy grail, holy-grail, help holy-grail | 0.0006 | :help holy-grail | holy grail, help holy-grail
ga | show ascii, print ascii value | 0.0012 | ga | show ascii
gUU | uppercase line, upper line | 0.001 | gUU | uppercase line
"""
ROWS5 = [
    ("ctrl+c", "это команда копирования в обычных редакторах, а не Vim", "ctrl+c", "a copy command in ordinary editors, not Vim"),
    ("ctrl+s", "в Vim Ctrl+S замораживает терминал, а не сохраняет", "ctrl+s", "in Vim Ctrl+S freezes the terminal, it does not save"),
    ("nano", "nano это другой редактор, а не команда Vim", "nano", "nano is another editor, not a Vim command"),
    ("sudo", "sudo это команда оболочки, а не Vim", "sudo", "sudo is a shell command, not a Vim command"),
    ("alt+f4", "это закрытие окна в Windows, а не команда Vim", "alt+f4", "a Windows window close, not a Vim command"),
    ("emacs", "это другой редактор, а не команда Vim", "emacs", "another editor, not a Vim command"),
]

# ---- i30r6 game store or launcher. Golden: en.wikipedia.org/wiki/Impulse_(software) (read 2026-12-31): digital
# distribution platform by Stardock, bought by GameStop in March 2011, client discontinued in April 2014.
R6 = """
Steam | стим, steam valve, valve steam | 0.38 | Steam | valve steam
Epic Games Store | epic games, эпик геймс, эпик, egs, epic store, epic launcher, эпик геймс стор | 0.14 | Epic Games Store | epic games, epic, egs, epic store, epic launcher
GOG | gog.com, good old games, гог, gog galaxy, gog com | 0.08 | GOG | gog.com, good old games, gog galaxy
Origin | ориджин, ea origin | 0.05 | Origin | ea origin
EA app | ea app, ea desktop, ea play | 0.04 | EA app | ea desktop
Ubisoft Connect | uplay, юплей, ubisoft uplay, ubisoft launcher, юбисофт коннект, юбисофт | 0.04 | Ubisoft Connect | uplay, ubisoft uplay, ubisoft launcher, ubisoft
Battle.net | battlenet, батлнет, battle net, блицзард лаунчер | 0.04 | Battle.net | battlenet, battle net
Xbox app | xbox store, microsoft store, xbox game pass, xbox pc, microsoft store games, xbox | 0.03 | Xbox app | xbox store, microsoft store, xbox game pass, xbox pc, xbox
PlayStation Store | ps store, плейстейшн стор, psn store, playstation network, psn | 0.03 | PlayStation Store | ps store, psn store, playstation network, psn
Nintendo eShop | eshop, нинтендо ешоп, нинтендо eshop | 0.02 | Nintendo eShop | eshop
itch.io | itch, итч, itchio | 0.03 | itch.io | itch, itchio
Humble Store | humble bundle, хамбл бандл, humble, хамбл | 0.025 | Humble Store | humble bundle, humble
App Store | апп стор, apple app store, app store games | 0.015 | App Store | apple app store
Google Play | гугл плей, play market, плей маркет, google play games, google play store | 0.015 | Google Play | play market, google play games, google play store
Amazon Games | amazon luna, amazon gaming | 0.005 | Amazon Games | amazon gaming
Rockstar Games Launcher | rockstar launcher, рокстар лаунчер | 0.01 | Rockstar Games Launcher | rockstar launcher
Bethesda Launcher | bethesda.net, бетесда лаунчер, bethesda net | 0.01 | Bethesda Launcher | bethesda.net
Green Man Gaming | gmg, грин мен гейминг | 0.01 | Green Man Gaming | gmg
Fanatical | bundle stars, фанатикал | 0.008 | Fanatical | bundle stars
GamersGate | геймерсгейт | 0.006 | GamersGate
Desura | десура | 0.004 | Desura
Games for Windows Live | gfwl, games for windows - live | 0.006 | Games for Windows Live | gfwl
GameJolt | game jolt, гейм джолт | 0.005 | Game Jolt | gamejolt
VK Play | вк плей, vkplay, vk play games | 0.01 | VK Play | vkplay
Wargaming Game Center | wargaming game center, wgc, вг геймцентр, game center | 0.006 | Wargaming Game Center | wgc
Playkey | плейки, плей кей | 0.002 | Playkey
Lutris | лютрис | 0.004 | Lutris
Heroic Games Launcher | heroic, героик | 0.004 | Heroic Games Launcher | heroic
Playnite | плейнайт | 0.004 | Playnite
Discord Store | discord game store, дискорд стор | 0.004 | Discord Store | discord game store
Kartridge | картридж, kartridge kongregate | 0.002 | Kartridge
Zoom Platform | zoom-platform.com, zoom platform games | 0.0015 | Zoom Platform
Direct2Drive | d2d, директ ту драйв | 0.003 | Direct2Drive | d2d
GameFly | гейм флай | 0.0015 | GameFly
GamesPlanet | геймс планет | 0.002 | GamesPlanet
Stardock Central | stardock | 0.002 | Stardock Central | stardock
Impulse | impulse stardock, импульс, stardock impulse, gamestop impulse | 0.0012 | Impulse | impulse stardock, stardock impulse, gamestop impulse
Nuuvem | нувем | 0.001 | Nuuvem
Sega Channel | сега канал | 0.0008 | Sega Channel
Meta Quest Store | oculus store, quest store, oculus, meta store | 0.006 | Meta Quest Store | oculus store, quest store, oculus
Indiegala | индигала, indie gala | 0.004 | IndieGala | indie gala
Nvidia GeForce Now | geforce now, джифорс нау, gfn | 0.01 | Nvidia GeForce Now | geforce now, gfn
Newegg Games | newegg, ньюэгг | 0.0008 | Newegg Games | newegg
"""
ROWS6 = [
    ("twitch", "Twitch это стриминговый сервис, а не магазин игр", "twitch", "Twitch is a streaming service, not a game store"),
    ("youtube", "YouTube это видеохостинг, а не магазин игр", "youtube", "YouTube is a video platform, not a game store"),
    ("amazon", "Amazon это общий магазин, а не магазин видеоигр или лаунчер", "amazon", "Amazon is a general store, not a video game store or launcher"),
    ("minecraft", "Minecraft это игра, а не магазин или лаунчер", "minecraft", "Minecraft is a game, not a store or launcher"),
    ("pirate bay", "это торрент-трекер, а не магазин или лаунчер", "pirate bay", "a torrent tracker, not a store or launcher"),
    ("ebay", "eBay это общий маркетплейс, а не магазин видеоигр", "ebay", "eBay is a general marketplace, not a video game store"),
]

# ---- i30r7 emulator or VM program. Golden: en.wikipedia.org/wiki/Hercules_(emulator) (read 2026-12-31): an IBM
# mainframe emulator whose development started in 1999 by Roger Bowler.
R7 = """
VirtualBox | вируалбокс, виртуалбокс, virtual box, oracle virtualbox, vbox | 0.27 | VirtualBox | virtual box, oracle virtualbox, vbox
VMware | вмвар, vmware workstation, vmware player, vmware fusion, вмваре, воркстейшн, vmware esxi, esxi | 0.2 | VMware | vmware workstation, vmware player, vmware fusion, esxi
QEMU | кему, кьюему, qemu kvm | 0.07 | QEMU | qemu kvm
Hyper-V | хайпер-в, hyper v, гипер-в, хайпер ви, microsoft hyper-v | 0.06 | Hyper-V | hyper v, microsoft hyper-v
DOSBox | досбокс, dos box, dosbox-x, dosbox staging | 0.07 | DOSBox | dos box, dosbox-x, dosbox staging
BlueStacks | блюстакс, блю стакс | 0.035 | BlueStacks | blue stacks
Parallels | параллелс, parallels desktop | 0.03 | Parallels | parallels desktop
KVM | квм | 0.025 | KVM
MAME | маме | 0.02 | MAME
Dolphin | долфин, dolphin emulator | 0.02 | Dolphin | dolphin emulator
PCSX2 | пкскс2, pcsx 2, пиксиэсикс2 | 0.015 | PCSX2 | pcsx 2
RetroArch | ретроарч | 0.015 | RetroArch
Proxmox | проксмокс, proxmox ve | 0.015 | Proxmox | proxmox ve
Xen | ксен | 0.012 | Xen
Bochs | бокс, bochs ip | 0.012 | Bochs
PPSSPP | пппсспп | 0.012 | PPSSPP
RPCS3 | рпкс3 | 0.01 | RPCS3
Yuzu | юзу | 0.012 | Yuzu
Citra | цитра, ситра | 0.008 | Citra
Ryujinx | рюдзинкс | 0.006 | Ryujinx
Cemu | семю | 0.006 | Cemu
Genymotion | дженимоушн | 0.01 | Genymotion
Android Emulator | android studio emulator, android avd, avd, эмулятор android studio, эмулятор андроид, android virtual device | 0.015 | Android Emulator | android studio emulator, avd, android virtual device
Nox Player | nox, нокс, nox app player | 0.008 | Nox Player | nox, nox app player
LDPlayer | лдплеер | 0.004 | LDPlayer
UTM | утм | 0.006 | UTM
ZSNES | зснес | 0.008 | ZSNES
Snes9x | снес9х | 0.008 | Snes9x
Nestopia | нестопиа | 0.005 | Nestopia
FCEUX | fceux | 0.006 | FCEUX
Mesen | мезен | 0.004 | Mesen
Project64 | project 64, п64 | 0.008 | Project64 | project 64
DeSmuME | десмуме | 0.006 | DeSmuME
melonDS | мелон | 0.004 | melonDS
Kega Fusion | kega, fusion sega | 0.004 | Kega Fusion | kega
Gens | gens sega | 0.003 | Gens
Stella | стелла | 0.003 | Stella
Mednafen | меднафен | 0.004 | Mednafen
higan | хиган, bsnes | 0.003 | higan | bsnes
VICE | вайс, vice c64, vice emulator | 0.006 | VICE | vice c64, vice emulator
Xenia | ксения, xenia xbox | 0.004 | Xenia
OpenEmu | опенему | 0.003 | OpenEmu
Basilisk II | basilisk, базилиск | 0.002 | Basilisk II | basilisk
Mini vMac | mini vmac, миниvmac | 0.0015 | Mini vMac | mini vmac
SIMH | симх | 0.0015 | SIMH
Fuse | fuse zx spectrum | 0.0015 | Fuse | fuse zx spectrum
Hercules | hercules emulator, геркулес, hercules s/390, hercules ibm | 0.0012 | Hercules | hercules emulator, hercules s/390
PCem | пцем | 0.0012 | PCem
86Box | 86 box | 0.0015 | 86Box | 86 box
Hatari | хатари | 0.001 | Hatari
WinUAE | винюае, winuae amiga, uae, fs-uae | 0.004 | WinUAE | winuae amiga, uae, fs-uae
Windows Virtual PC | virtual pc, виртуал пк, microsoft virtual pc | 0.01 | Windows Virtual PC | virtual pc, microsoft virtual pc
Bhyve | бхайв | 0.002 | bhyve
Firecracker | файркрекер | 0.003 | Firecracker
Multipass | мультипасс | 0.002 | Multipass
Lima | лима | 0.0012 | Lima
Ares | арес | 0.0012 | ares
"""
ROWS7 = [
    ("docker", "Docker это контейнеры, а не виртуальные машины или эмуляторы", "docker", "Docker is containers, not virtual machines or emulators"),
    ("wine", "Wine это слой совместимости, а не эмулятор (Wine Is Not an Emulator)", "wine", "Wine is a compatibility layer, not an emulator (Wine Is Not an Emulator)"),
    ("jvm", "JVM это виртуальная машина языка, а не программа для виртуализации или эмуляции систем", "jvm", "the JVM is a language virtual machine, not a system virtualization or emulation program"),
    ("kubernetes", "Kubernetes это оркестратор контейнеров, а не виртуальные машины", "kubernetes", "Kubernetes is a container orchestrator, not virtual machines"),
    ("steam", "Steam это магазин игр, а не эмулятор", "steam", "Steam is a game store, not an emulator"),
    ("photoshop", "Photoshop это не эмулятор", "photoshop", "Photoshop is not an emulator"),
]

rare = [
    Q("i30r1", ["холивар", "спор", "против", "vs"], ["holy war", "debate", "flame war", "versus", "vs", "the"], R1, ROWS1,
      "Засчитывать вечные споры программистов и айтишников вида «А против Б»: табы против пробелов, Vim против Emacs, Windows против Linux, iOS против Android, статическая против динамической типизации, а также редкие (big endian против little endian, CRLF против LF). Спор в любом порядке (Vim против Emacs и Emacs против Vim) считается одним ответом. Сравнения версий, методологии и споры вне IT не засчитывать.",
      "Count eternal programmer and IT debates of the form A versus B: tabs vs spaces, Vim vs Emacs, Windows vs Linux, iOS vs Android, static vs dynamic typing and rare ones (big endian vs little endian, CRLF vs LF). A debate in either order (Vim vs Emacs and Emacs vs Vim) is one answer. Version comparisons, methodologies and debates outside IT do not count.",
      ("Big endian vs little endian", "термины big-endian и little-endian ввёл Дэнни Коэн в Internet Experiment Note 1980 года, заимствовав их из «Путешествий Гулливера» Джонатана Свифта",
       "the terms big-endian and little-endian were introduced by Danny Cohen in a 1980 Internet Experiment Note, borrowed from Jonathan Swift's Gulliver's Travels")),
    Q("i30r2", ["сайт", "сервис", "закрылся", "закрытый сервис"], ["site", "website", "service", "closed", "shut down", "the"], R2, ROWS2,
      "Засчитывать закрывшиеся сайты и онлайн-сервисы любой страны, кроме продуктов Google: Vine, MySpace, GeoCities, Napster, ICQ, Yahoo Answers, Skype, а также редкие (Stage6, Joost, Seesmic). Сервис под полным и коротким названием (AOL Instant Messenger и AIM) считается одним ответом. Работающие сервисы и продукты Google (Google Reader, Google+, Stadia) не засчитывать.",
      "Count closed websites and online services of any country, except Google products: Vine, MySpace, GeoCities, Napster, ICQ, Yahoo Answers, Skype and rare ones (Stage6, Joost, Seesmic). A service under its full and short name (AOL Instant Messenger and AIM) is one answer. Services still running and Google products (Google Reader, Google+, Stadia) do not count.",
      ("Stage6", "Stage6 был сайтом для обмена видео от DivX, Inc.; закрыт 29 февраля 2008 года",
       "Stage6 was a video-sharing site by DivX, Inc.; it was shut down on 29 February 2008")),
    Q("i30r3", ["инструмент", "библиотека", "llm", "фреймворк"], ["tool", "library", "llm", "framework", "the"], R3, ROWS3,
      "Засчитывать инструменты и библиотеки для работы с LLM: фреймворки (LangChain, LlamaIndex), движки инференса (Ollama, llama.cpp, vLLM), векторные базы (FAISS, Pinecone, Chroma), инструменты дообучения (PEFT, Unsloth) и редкие (GGML, Outlines, SGLang). Инструмент под полным и коротким названием (Hugging Face Transformers и Transformers) считается одним ответом. Сами модели (GPT-4, Claude), готовые чат-продукты (ChatGPT) и общие фреймворки (PyTorch) не засчитывать.",
      "Count tools and libraries for working with LLMs: frameworks (LangChain, LlamaIndex), inference engines (Ollama, llama.cpp, vLLM), vector databases (FAISS, Pinecone, Chroma), fine-tuning tools (PEFT, Unsloth) and rare ones (GGML, Outlines, SGLang). A tool under its full and short name (Hugging Face Transformers and Transformers) is one answer. The models themselves (GPT-4, Claude), finished chat products (ChatGPT) and general frameworks (PyTorch) do not count.",
      ("GGML", "GGML это универсальная тензорная библиотека, вместе с которой разрабатывался llama.cpp",
       "GGML is a general-purpose tensor library alongside which llama.cpp was co-developed")),
    Q("i30r4", ["алгоритм", "кластеризация", "метод"], ["algorithm", "clustering", "method", "the"], R4, ROWS4,
      "Засчитывать алгоритмы кластеризации: k-means, DBSCAN, иерархическая, смесь гауссиан, Mean shift, OPTICS, спектральная, HDBSCAN, а также редкие (Chinese whispers, CLARANS, SLINK). Алгоритм под полным и коротким названием (Gaussian mixture model и GMM) считается одним ответом. Классификаторы (kNN, SVM), снижение размерности (PCA, t-SNE) и регрессию не засчитывать.",
      "Count clustering algorithms: k-means, DBSCAN, hierarchical, Gaussian mixture, Mean shift, OPTICS, spectral, HDBSCAN and rare ones (Chinese whispers, CLARANS, SLINK). An algorithm under its full and short name (Gaussian mixture model and GMM) is one answer. Classifiers (kNN, SVM), dimensionality reduction (PCA, t-SNE) and regression do not count.",
      ("Chinese whispers", "Chinese whispers это алгоритм кластеризации, разработанный Крисом Бийманном и Свеном Терезняком в 2005 году",
       "Chinese whispers is a clustering algorithm designed by Chris Biemann and Sven Teresniak in 2005")),
    Q("i30r5", ["команда", "vim", "клавиша"], ["command", "vim", "key", "the"], R5, ROWS5,
      "Засчитывать команды Vim: команды двоеточия (:wq, :q, :w, :set number, :help) и клавиши обычного режима (i, dd, yy, p, u, x, gg, G, /), а также редкие (:help uganda, ga, gUU). Команда с двоеточием и без (:wq и wq) считается одним ответом. Команды других редакторов (nano, Emacs) и оболочки (sudo) не засчитывать.",
      "Count Vim commands: colon commands (:wq, :q, :w, :set number, :help) and normal-mode keys (i, dd, yy, p, u, x, gg, G, /) and rare ones (:help uganda, ga, gUU). A command with and without the colon (:wq and wq) is one answer. Commands of other editors (nano, Emacs) and the shell (sudo) do not count.",
      (":help uganda", "лицензия Vim содержит благотворительные условия (charityware): пользователям, которым нравится Vim, предлагается помогать детям в Уганде; текст открывает команда :help uganda",
       "the Vim license includes charityware clauses encouraging users who enjoy Vim to donate to children in Uganda; the :help uganda command shows that text")),
    Q("i30r6", ["магазин", "лаунчер", "платформа"], ["store", "launcher", "platform", "shop", "the"], R6, ROWS6,
      "Засчитывать магазины и лаунчеры видеоигр на любой платформе: Steam, Epic Games Store, GOG, Origin, Ubisoft Connect, Battle.net, itch.io, Humble Store, PlayStation Store, а также закрытые и редкие (Impulse, Desura, Direct2Drive). Магазин под старым и новым названием (Uplay и Ubisoft Connect) считается одним ответом; Origin и EA app считаются разными ответами. Общие магазины (Amazon), стриминг (Twitch) и игры не засчитывать.",
      "Count video game stores and launchers on any platform: Steam, Epic Games Store, GOG, Origin, Ubisoft Connect, Battle.net, itch.io, Humble Store, PlayStation Store and closed or rare ones (Impulse, Desura, Direct2Drive). A store under its old and new name (Uplay and Ubisoft Connect are one answer; Origin and EA app are separate answers). General stores (Amazon), streaming (Twitch) and games do not count.",
      ("Impulse", "Impulse это платформа цифровой дистрибуции от Stardock, купленная GameStop в марте 2011 года; клиент закрыт в апреле 2014 года",
       "Impulse was a digital distribution platform by Stardock, bought by GameStop in March 2011; the client was discontinued in April 2014")),
    Q("i30r7", ["эмулятор", "виртуальная машина", "программа"], ["emulator", "virtual machine", "program", "the"], R7, ROWS7,
      "Засчитывать эмуляторы и программы виртуализации: VirtualBox, VMware, QEMU, Hyper-V, DOSBox, BlueStacks, MAME, Dolphin, PCSX2, RetroArch, а также редкие (Hercules, SIMH, PCem). Программа под полным и коротким названием (VMware Workstation и VMware) считается одним ответом. Контейнеры (Docker), слои совместимости (Wine) и виртуальные машины языков (JVM) не засчитывать.",
      "Count emulators and virtualization programs: VirtualBox, VMware, QEMU, Hyper-V, DOSBox, BlueStacks, MAME, Dolphin, PCSX2, RetroArch and rare ones (Hercules, SIMH, PCem). A program under its full and short name (VMware Workstation and VMware) is one answer. Containers (Docker), compatibility layers (Wine) and language virtual machines (JVM) do not count.",
      ("Hercules", "Hercules это эмулятор мейнфреймов IBM, разработка которого началась в 1999 году под руководством Роджера Боулера",
       "Hercules is an IBM mainframe emulator whose development started in 1999 by Roger Bowler")),
]

write_day(30, rare, OUT, EN_OUT, "gen_it_day30.py")
