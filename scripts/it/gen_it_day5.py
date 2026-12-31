"""Generate content/it/days/day5.json and content/it/en/day5_en.txt (IT Edition day 5 = 2027-01-05).

Usage (from the project folder):
    python scripts/it/gen_it_day5.py content/it/days/day5.json content/it/en/day5_en.txt
    python scripts/add_en.py content/it/days/day5.json content/it/en/day5_en.txt
    python scripts/it/verify_it_day.py content/it/days/day5.json

Prompts: content/it/candidates_days0-6.json, ids i5r1..i5r7 (i5r8x is a spare, skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases.
Shares are eyeball estimates (unverified), as in the main game. Golden facts were checked on 2026-12-30.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i5r1 operating system ----------------
# Golden: en.wikipedia.org/wiki/TempleOS (read 2026-12-30): "Davis proclaimed that the system's features, such as its
# 640x480 resolution, 16-color display, and single-voice audio, were designed according to explicit instructions
# from God." Also "It features no kernel-user separation, so all tasks must run in ring-0-only."
R1 = """
Windows | виндовс, винда, винды, windows 3.1, windows 3.11, windows 95, windows 98, windows me, windows 2000, windows xp, windows vista, windows 7, windows 8, windows 8.1, windows 10, windows 11, microsoft windows, ms windows | 0.2 | | win, win10, win11, win7, win xp
Linux | линукс, линух, gnu linux, гну линукс, ядро linux, linux kernel | 0.15 | | gnu linux
macOS | мак ос, макос, mac os, mac os x, os x, osx, макинтош ос, мак | 0.1 | macOS | mac os, mac os x, os x, osx, mac
Android | андроид | 0.08 | Android |
iOS | айос, айфон ос, iphone os | 0.07 | iOS | iphone os
Ubuntu | убунту, убунта, ubuntu linux | 0.06 | Ubuntu |
Debian | дебиан, дебьян | 0.02 | Debian |
Unix | юникс | 0.02 | Unix |
MS-DOS | dos, дос, мс дос, мсдос, ms dos | 0.02 | MS-DOS | dos, ms dos, msdos
Arch Linux | арч, арч линукс, арчлинукс, arch | 0.012 | Arch Linux | arch
Fedora | федора | 0.01 | Fedora |
Chrome OS | chromeos, хром ос, хромос | 0.008 | Chrome OS | chromeos, chromium os
Red Hat Enterprise Linux | rhel, red hat, redhat, ред хат, редхат | 0.006 | Red Hat Enterprise Linux | rhel, red hat, redhat
CentOS | центос, сентос | 0.006 | CentOS |
Kali Linux | кали, кали линукс, kali | 0.006 | Kali Linux | kali
FreeBSD | фрибсд, free bsd | 0.006 | FreeBSD | free bsd
Linux Mint | минт, линукс минт, mint | 0.005 | Linux Mint | mint
Solaris | соларис, oracle solaris, sun solaris | 0.005 | Solaris | oracle solaris, sun solaris
OpenBSD | опенбсд, open bsd | 0.004 | OpenBSD | open bsd
Windows Phone | виндовс фон, windows mobile, виндовс мобайл | 0.004 | Windows Phone | windows mobile
HarmonyOS | хармони, хармони ос, harmony os, openharmony, harmonyos next | 0.004 | HarmonyOS | harmony os, openharmony
Symbian | симбиан, symbian os | 0.003 | Symbian | symbian os
Gentoo | генту, gentoo linux | 0.003 | Gentoo | gentoo linux
Alpine Linux | alpine, альпайн | 0.003 | Alpine Linux | alpine
OS/2 | os2, ос 2, os 2 | 0.003 | OS/2 | os 2
BSD | бсд | 0.003 | BSD |
Astra Linux | астра, астра линукс | 0.003 | Astra Linux | astra
Windows Server | виндовс сервер, windows server 2019, windows server 2022 | 0.003 | Windows Server | windows server 2019, windows server 2022
Tizen | тайзен | 0.002 | Tizen |
Fuchsia | фуксия, google fuchsia | 0.002 | Fuchsia | google fuchsia
openSUSE | опенсьюзе, suse, сусе, suse linux, opensuse leap, tumbleweed | 0.002 | openSUSE | suse, suse linux, opensuse leap, tumbleweed
Manjaro | манжаро | 0.002 | Manjaro |
NixOS | никс ос, nix os | 0.002 | NixOS | nix os
Palm OS | палм ос, palmos | 0.002 | Palm OS | palmos
AmigaOS | амига, amiga, амигаос, amiga os | 0.002 | AmigaOS | amiga, amiga os
QNX | кьюэнэкс | 0.002 | QNX |
FreeRTOS | free rtos, фри ртос | 0.002 | FreeRTOS | free rtos
CP/M | cpm, cp m, цп м | 0.002 | CP/M | cpm, cp m
Raspberry Pi OS | raspbian, распбиан, распберри пай ос, raspberry os | 0.002 | Raspberry Pi OS | raspbian, raspberry os
iPadOS | айпадос, ipad os | 0.002 | iPadOS | ipad os
ReactOS | реакт ос, реактос | 0.001 | ReactOS |
watchOS | watch os | 0.001 | watchOS | watch os
tvOS | tv os | 0.001 | tvOS | tv os
BlackBerry OS | blackberry, блэкберри, blackberry 10 | 0.0015 | BlackBerry OS | blackberry, blackberry 10
AIX | айикс, ibm aix | 0.0015 | AIX | ibm aix
Minix | минникс, минукс, minix 3 | 0.0015 | Minix | minix 3
Slackware | слаквер, слакварь | 0.0015 | Slackware |
NetBSD | нетбсд, net bsd | 0.0015 | NetBSD | net bsd
TempleOS | templeos, темпл ос | 0.0015 | TempleOS | templeos
Plan 9 | plan 9 from bell labs, план 9, план девять | 0.001 | Plan 9 | plan 9 from bell labs
Multics | мультикс | 0.001 | Multics |
BeOS | бе ос, беос | 0.001 | BeOS |
Classic Mac OS | mac os 9, mac os classic, system 7, system 6, классическая mac os | 0.001 | Classic Mac OS | mac os 9, mac os classic, system 7
KaiOS | кай ос | 0.001 | KaiOS |
Sailfish OS | sailfish, сэйлфиш, сейлфиш | 0.001 | Sailfish OS | sailfish
webOS | web os, lg webos, palm webos | 0.001 | webOS | web os, lg webos
Windows NT | виндовс нт | 0.001 | Windows NT |
VxWorks | vx works, вксворкс | 0.001 | VxWorks | vx works
HP-UX | hpux, hp ux | 0.001 | HP-UX | hpux, hp ux
Pop!_OS | pop os, поп ос | 0.001 | Pop!_OS | pop os
Haiku | хайку | 0.0008 | Haiku |
Windows CE | виндовс се, windows embedded | 0.0008 | Windows CE | windows embedded
Aurora OS | аврора, ос аврора, аврора ос | 0.0008 | Aurora OS | aurora
ALT Linux | альт линукс, альт, alt | 0.0008 | ALT Linux | alt
Rocky Linux | rocky, роки линукс | 0.0008 | Rocky Linux | rocky
Darwin | дарвин | 0.0008 | Darwin |
Wear OS | wearos, android wear | 0.0007 | Wear OS | wearos, android wear
Zephyr | zephyr rtos, zephyr os | 0.0007 | Zephyr | zephyr rtos
elementary OS | elementary, элементари | 0.0007 | elementary OS | elementary
AlmaLinux | alma linux, алма линукс | 0.0006 | AlmaLinux | alma linux
KolibriOS | колибри, колибри ос, колибриос, kolibri | 0.0006 | KolibriOS | kolibri
Tails | tails os | 0.0005 | Tails | tails os
Qubes OS | qubes, кубс | 0.0005 | Qubes OS | qubes
OpenWrt | open wrt | 0.0005 | OpenWrt | open wrt
SerenityOS | serenity os, serenity | 0.0005 | SerenityOS | serenity
visionOS | vision os | 0.0005 | visionOS | vision os
ROSA Linux | роса, rosa | 0.0005 | ROSA Linux | rosa
Void Linux | void | 0.0004 | Void Linux | void
Redox OS | redox | 0.0004 | Redox OS | redox
Ubuntu Touch | убунту тач | 0.0004 | Ubuntu Touch |
Deepin | дипин | 0.0004 | Deepin |
Zorin OS | zorin, зорин | 0.0004 | Zorin OS | zorin
MenuetOS | menuet os, менуэт | 0.0003 | MenuetOS | menuet os
Inferno | inferno os | 0.0003 | Inferno | inferno os
Oberon | oberon os, оберон | 0.0003 | Oberon | oberon os
RTEMS | | 0.0003 | RTEMS |
Contiki | contiki os | 0.0003 | Contiki | contiki os
Lisa OS | lisa os, apple lisa os | 0.0003 | Lisa OS | apple lisa os
"""
ROWS1 = [
    ("bios", "это микропрограмма на плате, а не операционная система", "firmware on the board, not an operating system"),
    ("uefi", "это микропрограмма на плате, а не операционная система", "firmware on the board, not an operating system"),
    ("chrome", "это браузер, а не операционная система", "a browser, not an operating system"),
    ("microsoft", "это компания, а не операционная система", "a company, not an operating system"),
    ("apple", "это компания, а не операционная система", "a company, not an operating system"),
    ("google", "это компания, а не операционная система", "a company, not an operating system"),
    ("bash", "это оболочка командной строки, а не операционная система", "a command shell, not an operating system"),
    ("docker", "это платформа контейнеров, а не операционная система", "a container platform, not an operating system"),
    ("ос", "нужно назвать конкретную систему", "os", "name a specific system"),
    ("операционная система", "нужно назвать конкретную систему", "operating system", "name a specific system"),
]

# ---------------- i5r2 ML dataset or benchmark ----------------
# Golden: en.wikipedia.org/wiki/Fashion-MNIST (read 2026-12-30): "Fashion-MNIST was intended to serve as a replacement
# for the original MNIST database for benchmarking machine learning algorithms, as it shares the same image size, data
# format and the structure of training and testing splits"; "60,000 28x28 grayscale images of fashion products from
# 10 categories from a dataset of Zalando article images".
R2 = """
MNIST | мнист, эмнист цифры, mnist digits, рукописные цифры | 0.2 | MNIST | mnist digits
ImageNet | имиджнет, имеджнет, image net, imagenet 1k, ilsvrc, imagenet 21k | 0.15 | ImageNet | image net, imagenet 1k, ilsvrc
Титаник | titanic, титаник кэггл, kaggle titanic | 0.1 | Titanic | titanic, kaggle titanic
Ирисы Фишера | iris, ирисы, iris dataset, fisher iris, fisher's iris, ирис | 0.09 | Iris dataset | iris, fisher iris, fisher's iris
CIFAR-10 | cifar, cifar10, сифар, сифар 10, cifar 10 | 0.06 | CIFAR-10 | cifar, cifar10, cifar 10
COCO | microsoft coco, ms coco, коко, common objects in context, мс коко | 0.04 | COCO | microsoft coco, ms coco, common objects in context
MMLU | ммлу, massive multitask language understanding | 0.02 | MMLU | massive multitask language understanding
Boston Housing | boston, бостон, бостонские цены, boston house prices, boston dataset | 0.02 | Boston Housing | boston, boston house prices, boston dataset
GLUE | глю | 0.015 | GLUE |
SQuAD | сквад, squad 2.0, squad2, stanford question answering dataset | 0.015 | SQuAD | squad 2.0, squad2, stanford question answering dataset
HumanEval | хьюман эвал, human eval | 0.01 | HumanEval | human eval
GSM8K | gsm 8k, гсм8к, gsm8 | 0.01 | GSM8K | gsm 8k
CIFAR-100 | cifar100, сифар 100, cifar 100 | 0.01 | CIFAR-100 | cifar100, cifar 100
Common Crawl | commoncrawl, коммон кроул | 0.008 | Common Crawl | commoncrawl
IMDb Reviews | imdb, имдб, imdb reviews, aclimdb, large movie review dataset, отзывы imdb | 0.006 | IMDb Reviews | imdb, aclimdb, large movie review dataset
HellaSwag | хелласвэг, hella swag | 0.005 | HellaSwag | hella swag
The Pile | pile, пайл | 0.004 | The Pile | pile
LAION-5B | laion, лайон, laion 5b, laion 400m | 0.004 | LAION-5B | laion, laion 5b, laion 400m
SuperGLUE | супергллю, super glue | 0.004 | SuperGLUE | super glue
ARC-AGI | arc agi, arc prize, arc | 0.004 | ARC-AGI | arc agi, arc prize
Chatbot Arena | lmsys arena, lmarena, lmsys chatbot arena, арена чатботов | 0.004 | Chatbot Arena | lmsys arena, lmarena
MovieLens | мовилэнс, мовиленс, movie lens | 0.004 | MovieLens | movie lens
LibriSpeech | либриспич, libri speech | 0.003 | LibriSpeech | libri speech
Pascal VOC | voc, pascal, паскаль voc, pascal voc 2012 | 0.003 | Pascal VOC | voc, pascal
Open Images | open images dataset, опен имиджес | 0.003 | Open Images | open images dataset
CelebA | celeb a, celeba hq, celebfaces | 0.003 | CelebA | celeb a, celeba hq, celebfaces
20 Newsgroups | 20newsgroups, 20 news groups, twenty newsgroups | 0.003 | 20 Newsgroups | 20newsgroups, 20 news groups
TruthfulQA | truthful qa | 0.003 | TruthfulQA | truthful qa
SWE-bench | swe bench, свебенч | 0.003 | SWE-bench | swe bench
Humanity's Last Exam | hle, последний экзамен человечества, humanitys last exam | 0.003 | Humanity's Last Exam | hle
MATH | math dataset, math benchmark, математический датасет | 0.003 | MATH | math dataset, math benchmark
Cora | cora dataset, кора | 0.002 | Cora | cora dataset
WikiText-103 | wikitext, wikitext 103, wikitext2, wikitext 2 | 0.002 | WikiText | wikitext, wikitext 103
Penn Treebank | ptb, penn tree bank, пенн трибанк | 0.002 | Penn Treebank | ptb
Fashion-MNIST | fashion mnist, фэшн мнист, фешн мнист | 0.002 | Fashion-MNIST | fashion mnist
BIG-bench | bigbench, big bench, beyond the imitation game | 0.002 | BIG-bench | bigbench, big bench
MT-Bench | mt bench | 0.002 | MT-Bench | mt bench
GPQA | gpqa diamond | 0.002 | GPQA | gpqa diamond
FFHQ | ффхк, flickr faces hq | 0.002 | FFHQ | flickr faces hq
LFW | labeled faces in the wild, lfw dataset | 0.002 | LFW | labeled faces in the wild
KITTI | китти | 0.002 | KITTI |
Cityscapes | ситискейпс, city scapes | 0.002 | Cityscapes | city scapes
SVHN | street view house numbers | 0.002 | SVHN | street view house numbers
Adult Census Income | adult, adult dataset, census income, uci adult | 0.002 | Adult Census Income | adult, adult dataset, census income
Wine Quality | wine dataset, качество вина, wine | 0.002 | Wine Quality | wine dataset, wine
Breast Cancer Wisconsin | wisconsin breast cancer, wdbc, рак груди висконсин | 0.002 | Breast Cancer Wisconsin | wisconsin breast cancer, wdbc
California Housing | california houses, жильё калифорнии, калифорнийское жильё | 0.002 | California Housing | california houses
MS MARCO | ms марко, msmarco | 0.002 | MS MARCO | msmarco
MTEB | massive text embedding benchmark | 0.002 | MTEB | massive text embedding benchmark
Common Voice | mozilla common voice, коммон войс | 0.002 | Common Voice | mozilla common voice
Netflix Prize | netflix prize dataset, приз нетфликса | 0.002 | Netflix Prize | netflix prize dataset
Pima Indians Diabetes | pima, pima indians, diabetes dataset, диабет пима | 0.0015 | Pima Indians Diabetes | pima, pima indians
CoNLL-2003 | conll, conll 2003, конлл | 0.0015 | CoNLL-2003 | conll, conll 2003
SNLI | stanford natural language inference | 0.0015 | SNLI | stanford natural language inference
WMT | wmt14, wmt 14, вмт | 0.0015 | WMT | wmt14, wmt 14
C4 | colossal clean crawled corpus, c4 dataset | 0.0015 | C4 | colossal clean crawled corpus
BookCorpus | book corpus | 0.0015 | BookCorpus | book corpus
Natural Questions | nq, natural questions dataset | 0.0015 | Natural Questions | nq
Winograd Schema Challenge | winograd, wsc | 0.001 | Winograd Schema Challenge | winograd, wsc
WinoGrande | wino grande | 0.001 | WinoGrande | wino grande
MultiNLI | mnli, multi nli | 0.001 | MultiNLI | mnli
Visual Genome | visual genome dataset | 0.001 | Visual Genome |
Kinetics | kinetics 400, kinetics 700, kinetics-400, kinetics-700 | 0.001 | Kinetics | kinetics 400, kinetics 700
ShapeNet | shape net | 0.001 | ShapeNet | shape net
CNN/DailyMail | cnn dailymail, cnn daily mail | 0.001 | CNN/DailyMail | cnn dailymail
Reuters-21578 | reuters, reuters21578, рейтерс | 0.001 | Reuters-21578 | reuters, reuters21578
OpenWebText | open web text | 0.001 | OpenWebText | open web text
RedPajama | red pajama | 0.001 | RedPajama | red pajama
FineWeb | fine web | 0.001 | FineWeb | fine web
TriviaQA | trivia qa | 0.001 | TriviaQA | trivia qa
HotpotQA | hotpot qa | 0.001 | HotpotQA | hotpot qa
HELM | helm benchmark | 0.001 | HELM | helm benchmark
Yelp Reviews | yelp, yelp dataset, отзывы yelp | 0.001 | Yelp Reviews | yelp, yelp dataset
Amazon Reviews | amazon reviews dataset, отзывы amazon | 0.001 | Amazon Reviews | amazon reviews dataset
Sentiment140 | sentiment 140 | 0.001 | Sentiment140 | sentiment 140
MBPP | mostly basic python problems | 0.001 | MBPP | mostly basic python problems
Caltech-101 | caltech 101, caltech101 | 0.0008 | Caltech-101 | caltech 101, caltech101
Omniglot | омниглот | 0.0008 | Omniglot |
UCF101 | ucf 101 | 0.0008 | UCF101 | ucf 101
Waymo Open Dataset | waymo open, waymo dataset | 0.0008 | Waymo Open Dataset | waymo open, waymo dataset
nuScenes | nu scenes, нускинс | 0.0008 | nuScenes | nu scenes
Tiny ImageNet | tiny image net | 0.0008 | Tiny ImageNet | tiny image net
ADE20K | ade 20k | 0.0008 | ADE20K | ade 20k
AG News | ag news dataset | 0.0008 | AG News | ag news dataset
The Stack | the stack dataset | 0.0008 | The Stack | the stack dataset
Open Graph Benchmark | ogb | 0.0007 | Open Graph Benchmark | ogb
BIG-Bench Hard | bbh, big bench hard | 0.0007 | BIG-Bench Hard | bbh, big bench hard
LAMBADA | ламбада | 0.0007 | LAMBADA |
Quick, Draw! | quickdraw, quick draw, quick draw dataset | 0.0007 | Quick, Draw! | quickdraw, quick draw
BEIR | беир | 0.0007 | BEIR |
RuSuperGLUE | russian superglue, русский superglue, русуперглю | 0.0007 | Russian SuperGLUE | rusuperglue, russuperglue
IFEval | if eval | 0.0006 | IFEval | if eval
LiveCodeBench | live code bench | 0.0006 | LiveCodeBench | live code bench
Food-101 | food 101, food101 | 0.0005 | Food-101 | food 101, food101
EMNIST | эмнист | 0.0005 | EMNIST |
STL-10 | stl 10, stl10 | 0.0005 | STL-10 | stl 10, stl10
APPS | apps benchmark | 0.0005 | APPS | apps benchmark
PIQA | пика | 0.0005 | PIQA |
XSum | x sum | 0.0005 | XSum | x sum
DROP | drop benchmark | 0.0005 | DROP | drop benchmark
Stanford Alpaca | alpaca dataset, alpaca, альпака | 0.0005 | Stanford Alpaca | alpaca, alpaca dataset
SberQuAD | сберквад, sber quad | 0.0005 | SberQuAD | sber quad
MERA | мера | 0.0004 | MERA |
BoolQ | bool q | 0.0004 | BoolQ | bool q
KMNIST | kuzushiji mnist, kuzushiji-mnist | 0.0003 | KMNIST | kuzushiji mnist
"""
ROWS2 = [
    ("bert", "это модель, а не набор данных", "a model, not a dataset"),
    ("gpt", "это модель, а не набор данных", "a model, not a dataset"),
    ("chatgpt", "это продукт, а не набор данных", "a product, not a dataset"),
    ("resnet", "это модель, а не набор данных", "a model, not a dataset"),
    ("kaggle", "это платформа с соревнованиями, а не набор данных", "a platform, not a dataset"),
    ("hugging face", "это платформа, а не набор данных", "a platform, not a dataset"),
    ("tensorflow", "это фреймворк, а не набор данных", "a framework, not a dataset"),
    ("pytorch", "это фреймворк, а не набор данных", "a framework, not a dataset"),
    ("sklearn", "это библиотека, а не набор данных", "a library, not a dataset"),
    ("csv", "это формат файла, а не набор данных", "a file format, not a dataset"),
    ("датасет", "нужно назвать набор данных по имени", "dataset", "name a dataset by its name"),
]

# ---------------- i5r3 code editor or IDE ----------------
# Golden: en.wikipedia.org/wiki/Atom_(text_editor) (read 2026-12-30): "It is based on the Electron framework, which was
# developed for that purpose, and hence was formerly called Atom Shell"; "Atom is a discontinued free and open-source
# text and source-code editor".
R3 = """
VS Code | vscode, visual studio code, вс код, вскод, код, vs code | 0.25 | VS Code | vscode, visual studio code, vs code, code
Visual Studio | визуал студио, vs, microsoft visual studio, студия, вижуал студио | 0.08 | Visual Studio | vs, microsoft visual studio
PyCharm | пайчарм, пучарм, pycharm community, pycharm professional | 0.1 | PyCharm | pycharm community, pycharm professional
IntelliJ IDEA | idea, интеллиджи, интеллиджей, интеллиджи идея, intellij, идея, jetbrains idea | 0.06 | IntelliJ IDEA | idea, intellij, jetbrains idea
Vim | вим, vi, ви, вим редактор | 0.05 | Vim | vi
Notepad++ | notepad plus plus, нотепад++, нотепад плюс плюс, notepadpp | 0.04 | Notepad++ | notepad plus plus, notepadpp
Jupyter Notebook | jupyter, юпитер, юпитер ноутбук, jupyterlab, jupyter lab, юпитер лаб, ноутбук jupyter | 0.04 | Jupyter Notebook | jupyter, jupyterlab, jupyter lab
Emacs | емакс, имакс, эмакс | 0.03 | Emacs | gnu emacs
Sublime Text | сублайм, саблайм, sublime, сублайм текст | 0.03 | Sublime Text | sublime
Eclipse | эклипс, eclipse ide | 0.03 | Eclipse | eclipse ide
Neovim | нвим, неовим, nvim, нео вим | 0.02 | Neovim | nvim
Android Studio | андроид студио, android studio ide | 0.02 | Android Studio |
Xcode | иксод, икскод, экскод | 0.02 | Xcode |
Блокнот | windows notepad, виндовс блокнот | 0.015 | Windows Notepad | notepad exe
WebStorm | вебшторм, веб шторм | 0.015 | WebStorm | web storm
Cursor | курсор, cursor ai, cursor ide | 0.012 | Cursor | cursor ai, cursor ide
RStudio | r studio, ар студио, рстудио | 0.012 | RStudio | r studio
CLion | клион, си лайон | 0.01 | CLion | c lion
Nano | нано, gnu nano | 0.01 | Nano | gnu nano
Google Colab | colab, колаб, google colaboratory, коллаб, колаборатори | 0.01 | Google Colab | colab, google colaboratory
Spyder | спайдер | 0.008 | Spyder |
PhpStorm | пхпшторм, php storm | 0.007 | PhpStorm | php storm
Rider | райдер, jetbrains rider | 0.006 | Rider | jetbrains rider
GoLand | голанд, го ленд | 0.006 | GoLand |
NetBeans | нетбинс, netbeans ide, apache netbeans | 0.006 | NetBeans | netbeans ide, apache netbeans
Delphi | делфи, embarcadero delphi, borland delphi | 0.006 | Delphi | embarcadero delphi, borland delphi
IDLE | айдл, python idle | 0.006 | IDLE | python idle
DataGrip | датагрип, дата грип | 0.005 | DataGrip | data grip
Windsurf | виндсерф, виндсёрф, codeium windsurf | 0.004 | Windsurf | codeium windsurf
RubyMine | рубимайн, руби майн | 0.004 | RubyMine | ruby mine
Code::Blocks | codeblocks, code blocks, кодблокс, код блокс | 0.004 | Code::Blocks | codeblocks, code blocks
Qt Creator | qtcreator, кьют креатор | 0.004 | Qt Creator | qtcreator
Arduino IDE | arduino, ардуино, ардуино иде, ардуино ide | 0.004 | Arduino IDE | arduino
Dev-C++ | dev c++, devcpp, dev cpp, дев си плюс плюс | 0.003 | Dev-C++ | dev c++, devcpp
Turbo Pascal | турбо паскаль, turbo pascal ide | 0.003 | Turbo Pascal | turbo pascal ide
PascalABC.NET | pascalabc, паскаль абс, pascal abc, pascalabc net | 0.003 | PascalABC.NET | pascalabc, pascal abc
Zed | зед, zed editor | 0.003 | Zed | zed editor
Replit | реплит, repl it | 0.003 | Replit | repl it
Atom | атом, atom editor, атом редактор | 0.0025 | Atom | atom editor
Brackets | брекетс, adobe brackets | 0.002 | Brackets | adobe brackets
Helix | хеликс, helix editor | 0.002 | Helix | helix editor
gedit | гедит, g edit | 0.002 | gedit | g edit
Geany | гиани, джиани | 0.002 | Geany |
Lazarus | лазарус, lazarus ide | 0.002 | Lazarus | lazarus ide
Thonny | тонни | 0.002 | Thonny |
GitHub Codespaces | codespaces, коудспейсес, github codespace | 0.002 | GitHub Codespaces | codespaces, github codespace
Kate | кейт | 0.0015 | Kate |
TextMate | текстмейт, text mate | 0.0015 | TextMate | text mate
BBEdit | би би эдит, bb edit | 0.0015 | BBEdit | bb edit
CodeSandbox | code sandbox, кодсэндбокс | 0.0015 | CodeSandbox | code sandbox
BlueJ | блюджей, blue j | 0.001 | BlueJ | blue j
UltraEdit | ультраэдит, ultra edit | 0.001 | UltraEdit | ultra edit
AppCode | аппкод, app code | 0.001 | AppCode | app code
MonoDevelop | моно девелоп, mono develop | 0.001 | MonoDevelop | mono develop
Fleet | флит, jetbrains fleet | 0.001 | Fleet | jetbrains fleet
StackBlitz | stack blitz, стекблиц | 0.001 | StackBlitz | stack blitz
PyDev | пай дев, py dev | 0.001 | PyDev | py dev
AWS Cloud9 | cloud9, клауд9, cloud 9 | 0.001 | AWS Cloud9 | cloud9, cloud 9
Turbo C | турбо си, turbo c++ | 0.001 | Turbo C | turbo c++
Komodo | komodo edit, komodo ide, комодо | 0.0008 | Komodo | komodo edit, komodo ide
Gitpod | гитпод, git pod | 0.0008 | Gitpod | git pod
ed | ед, ed editor | 0.0007 | ed | ed editor
Bluefish | блуфиш, блюфиш | 0.0005 | Bluefish |
EditPlus | эдитплюс, edit plus | 0.0005 | EditPlus | edit plus
Pico | пико, pico editor | 0.0005 | Pico | pico editor
KDevelop | k develop, кдевелоп | 0.0005 | KDevelop | k develop
Kakoune | какун, какуне | 0.0005 | Kakoune |
Acme | акме, plan 9 acme | 0.0004 | Acme | plan 9 acme
mcedit | midnight commander editor, мцедит | 0.0004 | mcedit | midnight commander editor
Light Table | lighttable, лайт тейбл | 0.0003 | Light Table | lighttable
Edlin | эдлин | 0.0003 | Edlin |
TECO | теко | 0.0003 | TECO |
Anjuta | анджута | 0.0003 | Anjuta |
"""
ROWS3 = [
    ("copilot", "это помощник-расширение, а не редактор", "an assistant plugin, not an editor"),
    ("github copilot", "это помощник-расширение, а не редактор", "an assistant plugin, not an editor"),
    ("chatgpt", "это чат-бот, а не редактор кода", "a chatbot, not a code editor"),
    ("word", "это текстовый процессор, не для кода", "a word processor, not for code"),
    ("microsoft word", "это текстовый процессор, не для кода", "a word processor, not for code"),
    ("excel", "это электронные таблицы, а не редактор кода", "a spreadsheet, not a code editor"),
    ("git", "это система контроля версий, а не редактор", "version control, not an editor"),
    ("github", "это сервис хостинга кода, а не редактор", "a code hosting service, not an editor"),
    ("терминал", "это окно командной строки, а не редактор", "terminal", "a command line window, not an editor"),
    ("docker", "это платформа контейнеров, а не редактор", "a container platform, not an editor"),
]

# ---------------- i5r4 Apple product ----------------
# Golden: en.wikipedia.org/wiki/Apple_Lisa (read 2026-12-30): "In 1989, with the help of Sun Remarketing, Apple disposed
# of approximately 2,700 unsold Lisa units in a guarded landfill in Logan, Utah, to receive a tax write-off on the
# unsold inventory." Also: "Apple officially stated that the name was an acronym for 'Local Integrated Software
# Architecture'", while Steve Jobs's first daughter was named Lisa (born 1978).
R4 = """
iPhone | айфон, айфон 15, iphone 15, iphone 16, iphone se, айфон про, iphone pro | 0.3 | iPhone | iphone pro, iphone se
MacBook | макбук, макбук про, макбук эйр, macbook pro, macbook air, macbook m1 | 0.12 | MacBook | macbook pro, macbook air
iPad | айпад, ipad pro, ipad air, ipad mini, айпад про | 0.1 | iPad | ipad pro, ipad air, ipad mini
Mac | мак, mac computer | 0.08 | Mac | mac computer
Apple Watch | эпл вотч, эппл вотч, apple watch ultra, часы apple, часы эппл, вотч | 0.06 | Apple Watch | apple watch ultra, watch
AirPods | аирподс, эйрподс, airpods pro, airpods max, наушники apple, наушники эппл | 0.06 | AirPods | airpods pro, airpods max
iMac | имак, аймак | 0.04 | iMac |
iPod | айпод, ipod classic, ipod nano, ipod touch, ipod shuffle, ipod mini | 0.04 | iPod | ipod classic, ipod nano, ipod touch, ipod shuffle
macOS | мак ос, макос, mac os x, os x | 0.02 | macOS | mac os x, os x
iOS | айос | 0.02 | iOS |
Apple TV | эпл тв, эппл тв, appletv, apple tv plus | 0.02 | Apple TV | appletv, apple tv plus
Safari | сафари | 0.02 | Safari |
iTunes | айтюнс | 0.02 | iTunes |
Mac mini | мак мини, macmini | 0.015 | Mac mini | macmini
Mac Pro | мак про, macpro | 0.01 | Mac Pro | macpro
Apple Vision Pro | vision pro, вижн про, apple vision, виженпро | 0.01 | Apple Vision Pro | vision pro, apple vision
iCloud | айклауд | 0.01 | iCloud |
Siri | сири | 0.01 | Siri |
Apple Silicon | m1, m2, m3, m4, м1, м2, м3, apple m1, apple m2, эппл силикон, эпл силикон, чип m1 | 0.008 | Apple Silicon | m1, m2, m3, m4, apple m1, apple m2
HomePod | хоумпод, homepod mini | 0.008 | HomePod | homepod mini
AirTag | аиртэг, эйртэг, airtags | 0.008 | AirTag | airtags
Apple Pencil | эпл пенсил, пенсил, эппл пенсил | 0.008 | Apple Pencil | pencil
Apple Pay | эпл пей, эппл пей, apple wallet | 0.008 | Apple Pay | apple wallet
App Store | апп стор, аппстор, эпп стор | 0.008 | App Store | appstore
FaceTime | фейстайм, фэйстайм, face time | 0.008 | FaceTime | face time
Apple Music | эпл мьюзик, эппл мьюзик | 0.008 | Apple Music |
Swift | свифт, swift language, swiftui | 0.006 | Swift | swift language, swiftui
Apple II | apple 2, эппл 2, эппл ii, apple ii plus, apple iie, apple iigs | 0.006 | Apple II | apple 2, apple ii plus, apple iie, apple iigs
Mac Studio | мак студио | 0.006 | Mac Studio |
iMessage | айменcедж, имеседж, imessage | 0.006 | iMessage |
Macintosh | макинтош, macintosh 128k, original mac, mac 128k | 0.006 | Macintosh | macintosh 128k, mac 128k
Apple Maps | карты apple, эппл карты, apple карты | 0.004 | Apple Maps |
Final Cut Pro | final cut, файнал кат, финал кат | 0.004 | Final Cut Pro | final cut
GarageBand | гаражбэнд, гараж бэнд, garage band | 0.004 | GarageBand | garage band
Xcode | иксод, икскод | 0.004 | Xcode |
Keynote | кейнот | 0.004 | Keynote |
Newton | ньютон, apple newton, messagepad, меседжпад | 0.004 | Newton | apple newton, messagepad
PowerBook | пауэрбук, powerbook g4, powerbook g3 | 0.004 | PowerBook | powerbook g4, powerbook g3
CarPlay | карплей, car play, apple carplay | 0.004 | CarPlay | car play, apple carplay
AirDrop | аирдроп, эйрдроп, air drop | 0.004 | AirDrop | air drop
Apple Intelligence | эпл интеллидженс, эппл интеллиджент, apple ai | 0.004 | Apple Intelligence | apple ai
Apple I | apple 1, эппл 1, apple one | 0.003 | Apple I | apple 1
Pages | пейджес | 0.003 | Pages |
Magic Mouse | мэджик маус, мэджик мышь, magic mouse 2 | 0.003 | Magic Mouse | magic mouse 2
Magic Keyboard | мэджик кейборд, magic keyboard | 0.003 | Magic Keyboard |
Apple Card | эпл кард, эппл кард | 0.003 | Apple Card |
MagSafe | магсейф, mag safe | 0.003 | MagSafe | mag safe
Lisa | лиза, apple lisa, эппл лиза, lisa apple | 0.0025 | Apple Lisa | lisa, apple lisa
Numbers | намберс | 0.002 | Numbers |
Logic Pro | логик, logic, логик про | 0.002 | Logic Pro | logic
iBook | айбук, ibook g4 | 0.002 | iBook | ibook g4
Time Machine | тайм машин, тайм машина | 0.002 | Time Machine |
AirPort | airport extreme, airport express, аирпорт | 0.002 | AirPort | airport extreme, airport express
Lightning | lightning cable, лайтнинг, кабель lightning | 0.002 | Lightning | lightning cable
Apple Arcade | эпл аркейд, эппл аркейд | 0.002 | Apple Arcade |
iWork | айворк, i work | 0.002 | iWork | i work
Apple Mail | mail app, apple почта, почта apple | 0.002 | Apple Mail | mail app
Finder | файндер | 0.002 | Finder |
Magic Trackpad | magic trackpad, мэджик трекпад, трекпад apple | 0.0015 | Magic Trackpad |
Time Capsule | тайм капсула, apple time capsule | 0.0015 | Time Capsule | apple time capsule
Spotlight | спотлайт | 0.0015 | Spotlight |
Apple III | apple 3, эппл 3, apple iii | 0.001 | Apple III | apple 3
Pippin | apple pippin, пиппин, эппл пиппин, bandai pippin | 0.001 | Pippin | apple pippin, bandai pippin
Find My | найти iphone, find my iphone, find my mac | 0.001 | Find My | find my iphone, find my mac
Power Mac G4 Cube | g4 cube, power mac g4 cube, куб g4, g4 куб | 0.001 | Power Mac G4 Cube | g4 cube
Macintosh Classic | mac classic, макинтош классик | 0.001 | Macintosh Classic | mac classic
Apple Podcasts | эпл подкастс, podcasts | 0.001 | Apple Podcasts | podcasts
Apple Books | ibooks, apple ibooks, эпл букс | 0.001 | Apple Books | ibooks, apple ibooks
Apple News | эпл ньюс | 0.001 | Apple News |
HomeKit | хоумкит, home kit | 0.001 | HomeKit | home kit
Pro Display XDR | pro display, xdr дисплей | 0.0008 | Pro Display XDR | pro display
Studio Display | студио дисплей | 0.0008 | Studio Display |
Rosetta | rosetta 2, розетта | 0.0008 | Rosetta | rosetta 2
TestFlight | тестфлайт, test flight | 0.0008 | TestFlight | test flight
QuickTake | quick take, квиктейк | 0.0008 | QuickTake | quick take
iLife | айлайф, i life | 0.0008 | iLife | i life
Macintosh Plus | mac plus, макинтош плюс | 0.0008 | Macintosh Plus | mac plus
AirPower | эйрпауэр, air power | 0.0006 | AirPower | air power
Shortcuts | команды apple, apple shortcuts, быстрые команды | 0.0006 | Shortcuts | apple shortcuts
iSight | айсайт, i sight | 0.0005 | iSight | i sight
Apple Remote | apple remote control, пульт apple | 0.0005 | Apple Remote | apple remote control
ARKit | арикит, ar kit | 0.0005 | ARKit | ar kit
Core ML | coreml, кор мл | 0.0005 | Core ML | coreml
eMate | emate 300, емейт | 0.0004 | eMate | emate 300
iPod Hi-Fi | ipod hifi, айпод хай-фай | 0.0003 | iPod Hi-Fi | ipod hifi
"""
ROWS4 = [
    ("android", "это система Google, а не Apple", "Google's system, not Apple's"),
    ("windows", "это система Microsoft, а не Apple", "Microsoft's system, not Apple's"),
    ("samsung", "это другая компания", "a different company"),
    ("steve jobs", "это человек, а не продукт", "a person, not a product"),
    ("стив джобс", "это человек, а не продукт", "steve jobs", "a person, not a product"),
    ("apple", "это название самой компании", "the name of the company itself"),
    ("эпл", "это название самой компании", "the name of the company itself"),
    ("яблоко", "это название компании или фрукт, а не продукт", "apple fruit", "a company or a fruit, not a product"),
    ("foxconn", "это производитель, а не продукт Apple", "a manufacturer, not an Apple product"),
]

# ---------------- i5r5 big data tool ----------------
# Golden: en.wikipedia.org/wiki/Presto_(SQL_query_engine) (read 2026-12-30): "Presto was originally designed and
# developed at Facebook, Inc. Before Presto, the data analysts at Facebook relied on Apache Hive for running SQL
# analytics on their multi-petabyte data warehouse"; "PrestoSQL which was re-branded to Trino".
R5 = """
Apache Spark | спарк, pyspark, пайспарк, spark, apache спарк, spark sql, spark streaming | 0.22 | Apache Spark | spark, pyspark, spark sql, spark streaming
Hadoop | хадуп, хадупп, apache hadoop | 0.15 | Hadoop | apache hadoop
Apache Kafka | кафка, kafka, apache кафка, kafka streams, kafka connect | 0.14 | Apache Kafka | kafka, kafka streams, kafka connect
Apache Airflow | airflow, эйрфлоу, афлоу, apache эйрфлоу | 0.08 | Apache Airflow | airflow
Apache Hive | hive, хайв, apache хайв | 0.04 | Apache Hive | hive
ClickHouse | кликхаус, клик хаус, click house | 0.035 | ClickHouse | click house
Apache Flink | flink, флинк | 0.03 | Apache Flink | flink
Snowflake | сноуфлейк, сноуфлэйк | 0.025 | Snowflake |
HDFS | хдфс, hadoop distributed file system | 0.02 | HDFS | hadoop distributed file system
MapReduce | мапредьюс, мап редьюс, map reduce, мапреду | 0.02 | MapReduce | map reduce
Databricks | датабрикс, датабрикс lakehouse | 0.02 | Databricks | databricks lakehouse
Google BigQuery | bigquery, big query, бигквери, бигкьюери, google big query | 0.02 | Google BigQuery | bigquery, big query
Apache Cassandra | cassandra, кассандра | 0.012 | Apache Cassandra | cassandra
Elasticsearch | elastic, эластик, эластиксерч, elk, elastic search, elk stack | 0.012 | Elasticsearch | elastic, elk, elastic search
dbt | дбт, data build tool | 0.01 | dbt | data build tool
Apache HBase | hbase, хбейс, эйчбейс | 0.01 | Apache HBase | hbase
Parquet | паркет, apache parquet | 0.01 | Parquet | apache parquet
Amazon S3 | s3, с3, aws s3, amazon s3 storage | 0.01 | Amazon S3 | s3, aws s3
Amazon Redshift | redshift, редшифт, aws redshift | 0.008 | Amazon Redshift | redshift, aws redshift
Delta Lake | delta, дельта лейк, дельта, delta lake format | 0.006 | Delta Lake | delta
Apache Iceberg | iceberg, айсберг | 0.005 | Apache Iceberg | iceberg
Dask | даск | 0.004 | Dask |
Apache Beam | beam, бим | 0.004 | Apache Beam | beam
Apache Storm | storm, шторм | 0.004 | Apache Storm | storm
Apache Impala | impala, импала | 0.004 | Apache Impala | impala
Apache Pig | pig, пиг | 0.004 | Apache Pig | pig
Amazon Kinesis | kinesis, кинезис, aws kinesis | 0.004 | Amazon Kinesis | kinesis, aws kinesis
Avro | авро, apache avro | 0.004 | Avro | apache avro
RabbitMQ | рэббит, раббит, кролик, rabbit mq, rabbit | 0.004 | RabbitMQ | rabbit mq, rabbit
Greenplum | гринплам | 0.004 | Greenplum |
Vertica | вертика | 0.004 | Vertica |
Teradata | терадата | 0.004 | Teradata |
Dagster | дагстер | 0.004 | Dagster |
Amazon EMR | emr, elastic mapreduce, aws emr | 0.004 | Amazon EMR | emr, aws emr
Ray | рей, ray core | 0.003 | Ray | ray core
Apache Pulsar | pulsar, пульсар | 0.003 | Apache Pulsar | pulsar
Apache NiFi | nifi, нифи | 0.003 | Apache NiFi | nifi
Apache Druid | druid, друид | 0.003 | Apache Druid | druid
Apache ZooKeeper | zookeeper, зукипер, зукипэр, apache zookeeper | 0.003 | Apache ZooKeeper | zookeeper
Prefect | префект | 0.003 | Prefect |
Splunk | сплунк | 0.003 | Splunk |
Cloudera | клаудера | 0.003 | Cloudera |
Amazon Athena | athena, афина, aws athena | 0.003 | Amazon Athena | athena, aws athena
Azure Data Factory | adf, data factory, азур дата фактори | 0.003 | Azure Data Factory | adf, data factory
Debezium | дебезиум | 0.003 | Debezium |
Airbyte | эйрбайт | 0.003 | Airbyte |
Presto | prestodb, prestosql, presto sql, престо, trino, трино | 0.0025 | Presto | prestodb, prestosql, trino
Apache Zeppelin | zeppelin, зеппелин | 0.002 | Apache Zeppelin | zeppelin
Luigi | луиджи | 0.002 | Luigi |
Google Pub/Sub | pubsub, pub sub, google pubsub, паб саб | 0.002 | Google Pub/Sub | pubsub, pub sub, google pubsub
AWS Glue | glue, глю | 0.002 | AWS Glue | glue
Google Dataflow | dataflow, датафлоу | 0.002 | Google Dataflow | dataflow
Google Dataproc | dataproc, датапрок | 0.002 | Google Dataproc | dataproc
Fivetran | файвтран, five tran | 0.002 | Fivetran | five tran
Informatica | информатика, informatica powercenter | 0.002 | Informatica | informatica powercenter
MinIO | миньо, мини-о | 0.002 | MinIO | min io
OpenSearch | опенсерч, open search | 0.002 | OpenSearch | open search
ORC | apache orc, орк | 0.002 | ORC | apache orc
Apache Hudi | hudi, худи | 0.0015 | Apache Hudi | hudi
Apache Samza | samza, самза | 0.0015 | Apache Samza | samza
Azure Synapse | synapse, синапс, азур синапс | 0.0015 | Azure Synapse | synapse
Apache Pinot | pinot, пино | 0.001 | Apache Pinot | pinot
Apache Sqoop | sqoop, скуп | 0.001 | Apache Sqoop | sqoop
Apache Flume | flume, флюм | 0.001 | Apache Flume | flume
Dremio | дремио | 0.001 | Dremio |
YTsaurus | ytsaurus, yt, ютзавр, ит завр, ытзавр | 0.001 | YTsaurus | yt
Arenadata | арена дата, arenadata hadoop, арена-дата | 0.001 | Arenadata | arenadata hadoop
Argo Workflows | argo, арго, argo workflow | 0.001 | Argo Workflows | argo, argo workflow
Talend | талэнд | 0.001 | Talend |
Apache Oozie | oozie, узи, оози | 0.0008 | Apache Oozie | oozie
Apache Kudu | kudu, куду | 0.0008 | Apache Kudu | kudu
SSIS | sql server integration services, ссис | 0.0008 | SSIS | sql server integration services
ksqlDB | ksql, ксклдб | 0.0007 | ksqlDB | ksql
Apache Tez | tez, тез | 0.0005 | Apache Tez | tez
Apache Drill | drill, дрилл | 0.0005 | Apache Drill | drill
Apache Mahout | mahout, махаут | 0.0005 | Apache Mahout | mahout
Apache Kylin | kylin, килин | 0.0004 | Apache Kylin | kylin
Alluxio | аллюксио | 0.0004 | Alluxio |
Apache Phoenix | phoenix, феникс apache | 0.0003 | Apache Phoenix | phoenix
Apache Heron | heron, херон | 0.0003 | Apache Heron | heron
"""
ROWS5 = [
    ("pandas", "работает на одной машине в её памяти", "runs on one machine, in its memory"),
    ("polars", "работает на одной машине в её памяти", "runs on one machine, in its memory"),
    ("duckdb", "работает на одной машине, не распределённая система", "runs on one machine, not a distributed system"),
    ("excel", "это электронные таблицы, а не инструмент больших данных", "a spreadsheet, not a big data tool"),
    ("mongodb", "это универсальная база данных, а не специальный инструмент для больших данных", "a general-purpose database, not a dedicated big data tool"),
    ("postgresql", "это универсальная база данных, а не специальный инструмент для больших данных", "a general-purpose database, not a dedicated big data tool"),
    ("mysql", "это универсальная база данных, а не специальный инструмент для больших данных", "a general-purpose database, not a dedicated big data tool"),
    ("redis", "это хранилище в памяти для кэша, а не инструмент больших данных", "an in-memory cache store, not a big data tool"),
    ("tableau", "это система отчётов, а не инструмент хранения или обработки", "a reporting tool, not a storage or processing tool"),
    ("power bi", "это система отчётов, а не инструмент хранения или обработки", "a reporting tool, not a storage or processing tool"),
    ("sql", "это язык запросов, а не инструмент", "a query language, not a tool"),
    ("python", "это язык программирования, а не инструмент больших данных", "a programming language, not a big data tool"),
    ("data lake", "это идея, а не конкретный инструмент", "озеро данных", "a concept, not a specific tool"),
]

# ---------------- i5r6 woman in computing ----------------
# Golden: en.wikipedia.org/wiki/Kateryna_Yushchenko_(scientist) (read 2026-12-30): "She developed one of the world's
# first high-level languages with indirect address in programming (Pointers are analogous to this addressing), called
# the Address programming language"; "Yushchenko was the first woman in the USSR to become a Doctor of Physical and
# Mathematical Sciences in programming."
R6 = """
Ада Лавлейс | лавлейс, ada lovelace, lovelace, ада, ada, августа ада кинг, ада байрон, ada byron | 0.28 | Ada Lovelace | lovelace, ada, ada byron
Грейс Хоппер | хоппер, grace hopper, hopper, грейс мюррей хоппер, grace murray hopper | 0.15 | Grace Hopper | hopper, grace murray hopper
Маргарет Гамильтон | гамильтон, margaret hamilton, hamilton | 0.06 | Margaret Hamilton | hamilton
Кэтрин Джонсон | джонсон, katherine johnson, johnson, кэтрин джонсон, катерина джонсон | 0.04 | Katherine Johnson | johnson
Хеди Ламарр | ламарр, hedy lamarr, lamarr, хеди ламарр | 0.03 | Hedy Lamarr | lamarr
Фэй-Фэй Ли | фей фей ли, ли фэй фэй, fei-fei li, fei fei li, ли фей фей | 0.01 | Fei-Fei Li | fei fei li, li fei fei
Радиа Перлман | перлман, radia perlman, perlman | 0.01 | Radia Perlman | perlman
Дороти Воэн | воэн, воон, dorothy vaughan, vaughan | 0.01 | Dorothy Vaughan | vaughan
Лиза Су | су, lisa su | 0.008 | Lisa Su | su
Барбара Лисков | лисков, barbara liskov, liskov | 0.008 | Barbara Liskov | liskov
Сьюзен Каре | каре, susan kare, kare, сьюзан каре | 0.005 | Susan Kare | kare
Софи Уилсон | уилсон, sophie wilson, wilson | 0.005 | Sophie Wilson | wilson
Джин Бартик | бартик, jean bartik, bartik | 0.004 | Jean Bartik | bartik
Фрэнсис Аллен | френсис аллен, аллен, frances allen, allen, фрэнсис эллен | 0.003 | Frances Allen | allen
Адель Голдберг | голдберг, adele goldberg, goldberg | 0.003 | Adele Goldberg | goldberg
Линн Конвей | конвей, lynn conway, conway | 0.003 | Lynn Conway | conway
Тимнит Гебру | гебру, timnit gebru, gebru | 0.003 | Timnit Gebru | gebru
Дафна Коллер | коллер, daphne koller, koller | 0.003 | Daphne Koller | koller
Бетти Холбертон | холбертон, betty holberton, holberton | 0.002 | Betty Holberton | holberton
Анита Борг | борг, anita borg, borg | 0.002 | Anita Borg | borg
Карен Спарк Джонс | спарк джонс, karen sparck jones, sparck jones, karen spärck jones, spärck jones | 0.002 | Karen Spärck Jones | sparck jones, spärck jones, karen sparck jones
Шафи Голдвассер | голдвассер, shafi goldwasser, goldwasser | 0.002 | Shafi Goldwasser | goldwasser
Джой Буоламвини | буоламвини, joy buolamwini, buolamwini | 0.002 | Joy Buolamwini | buolamwini
Роберта Уильямс | роберта вильямс, roberta williams, williams | 0.002 | Roberta Williams | williams
Джин Саммет | саммет, jean sammet, sammet | 0.002 | Jean Sammet | sammet
Екатерина Ющенко | ющенко, катерина ющенко, kateryna yushchenko, yushchenko, katerina yushchenko, катерина ющенко | 0.0015 | Kateryna Yushchenko | yushchenko, katerina yushchenko
Кей Макналти | макналти, kay mcnulty, mcnulty, кэй макналти | 0.001 | Kay McNulty | mcnulty
Синтия Бризил | бризил, cynthia breazeal, breazeal | 0.001 | Cynthia Breazeal | breazeal
Стефани Ширли | ширли, stephanie shirley, steve shirley, dame stephanie shirley | 0.0015 | Stephanie Shirley | shirley, steve shirley
Мэри Аллен Уилкс | уилкс, mary allen wilkes, wilkes | 0.0008 | Mary Allen Wilkes | wilkes
Фрэнсис Спенс | спенс, frances spence, spence | 0.0006 | Frances Spence | spence
Мэри Кеннет Келлер | келлер, mary kenneth keller, keller | 0.0008 | Mary Kenneth Keller | keller
Клара Дан фон Нейман | клари фон нейман, клара фон нейман, klara dan, klara von neumann, klári von neumann, клари дан | 0.0008 | Klára Dán von Neumann | klara dan, klara von neumann, klari von neumann
Кэтлин Бут | бут, kathleen booth, booth, кэтлин бут | 0.0008 | Kathleen Booth | booth
Эвелин Берецин | берецин, evelyn berezin, berezin | 0.0008 | Evelyn Berezin | berezin
Кэрол Шоу | шоу, carol shaw, shaw | 0.0006 | Carol Shaw | shaw
Сэнди Лернер | лернер, sandy lerner, lerner | 0.0006 | Sandy Lerner | lerner
Митчелл Бейкер | бейкер, mitchell baker, baker | 0.0006 | Mitchell Baker | baker
Лимор Фрид | фрид, limor fried, ladyada, fried | 0.0006 | Limor Fried | fried, ladyada
Марлин Весткофф | весткофф, marlyn wescoff, wescoff, марлин мельцер, marlyn meltzer | 0.0005 | Marlyn Wescoff | wescoff, marlyn meltzer
Рут Тейтельбаум | тейтельбаум, ruth teitelbaum, teitelbaum | 0.0005 | Ruth Teitelbaum | teitelbaum
Элизабет Файнлер | файнлер, elizabeth feinler, feinler | 0.0005 | Elizabeth Feinler | feinler
Эрна Гувер | гувер, erna hoover, hoover | 0.0005 | Erna Hoover | hoover
Лоис Хайбт | хайбт, lois haibt, haibt | 0.0003 | Lois Haibt | haibt
Дина Сент-Джонстон | сент джонстон, dina st johnston, st johnston | 0.0004 | Dina St Johnston | st johnston
Эльси Шатт | шатт, elsie shutt, shutt | 0.0003 | Elsie Shutt | shutt
Мира Мурати | мурати, mira murati, murati | 0.002 | Mira Murati | murati
Сьюзан Войжицки | войжицки, susan wojcicki, wojcicki, сьюзен вожицки | 0.002 | Susan Wojcicki | wojcicki
Марисса Майер | майер, marissa mayer, mayer | 0.002 | Marissa Mayer | mayer
Джинни Рометти | рометти, ginni rometty, rometty | 0.0015 | Ginni Rometty | rometty
Сафра Кац | кац, safra catz, catz | 0.0008 | Safra Catz | catz
Синтия Соломон | соломон, cynthia solomon, solomon | 0.0008 | Cynthia Solomon | solomon
Барбара Грош | грош, barbara grosz, grosz | 0.0008 | Barbara Grosz | grosz
Жаннет Уинг | уинг, jeannette wing, wing | 0.0008 | Jeannette Wing | wing
Эллен Уллман | уллман, ellen ullman, ullman | 0.0006 | Ellen Ullman | ullman
Даниэла Амодеи | амодеи, daniela amodei, amodei | 0.0005 | Daniela Amodei | amodei
Решма Саджани | саджани, reshma saujani, saujani | 0.0005 | Reshma Saujani | saujani
Наталья Касперская | касперская, natalya kaspersky, natalya kasperskaya, kasperskaya | 0.0008 | Natalya Kasperskaya | kasperskaya, natalya kaspersky
Энни Исли | исли, annie easley, easley | 0.0005 | Annie Easley | easley
Эвелин Бойд Гренвилл | гренвилл, evelyn boyd granville, granville | 0.0004 | Evelyn Boyd Granville | granville
"""
ROWS6 = [
    ("стив джобс", "это мужчина", "steve jobs", "a man"),
    ("билл гейтс", "это мужчина", "bill gates", "a man"),
    ("алан тьюринг", "это мужчина", "alan turing", "a man"),
    ("сири", "это голосовой помощник, а не человек", "siri", "a voice assistant, not a person"),
    ("алиса", "это голосовой помощник, а не человек", "alice", "a voice assistant, not a person"),
    ("alexa", "это голосовой помощник, а не человек", "a voice assistant, not a person"),
    ("лара крофт", "это вымышленный персонаж", "lara croft", "a fictional character"),
    ("элизабет холмс", "основательница Theranos, а не компьютерной науки", "elizabeth holmes", "founder of Theranos, not of computing"),
]

# ---------------- i5r7 activation function ----------------
# Golden: en.wikipedia.org/wiki/Swish_function (read 2026-12-30): "In 2017, after performing analysis on ImageNet data,
# researchers from Google indicated that using this function as an activation function in artificial neural networks
# improves the performance, compared to ReLU and sigmoid functions."
R7 = """
ReLU | релу, rectified linear unit, rectifier, ректифаер, ramp function, функция рампы, relu | 0.28 | ReLU | rectified linear unit, rectifier, ramp function
Sigmoid | сигмоида, сигмоид, сигмоидальная, логистическая функция, logistic, logistic function, sigmoid function, логистическая | 0.22 | Sigmoid | logistic, logistic function, sigmoid function
Tanh | гиперболический тангенс, тангенс гиперболический, тан-аш, танх, tangent hyperbolic, hyperbolic tangent, тангенс | 0.12 | Tanh | hyperbolic tangent, tangent hyperbolic
Softmax | софтмакс, софт макс, soft max, нормированная экспонента | 0.08 | Softmax | soft max
Leaky ReLU | лики релу, leakyrelu, leaky relu, лики relu | 0.04 | Leaky ReLU | leakyrelu
GELU | гелу, gaussian error linear unit | 0.015 | GELU | gaussian error linear unit
ELU | элю, exponential linear unit | 0.01 | ELU | exponential linear unit
Ступенчатая функция | step, функция хевисайда, heaviside, хевисайд, пороговая функция, threshold, binary step, функция ступенька, step function | 0.01 | Step function | step, heaviside, threshold, binary step
Линейная функция | linear, identity, тождественная, тождественная функция, линейная, без активации, identity function | 0.01 | Linear function | linear, identity, identity function
Softplus | софтплюс, софт плюс, soft plus | 0.008 | Softplus | soft plus
SELU | селу, scaled exponential linear unit, scaled elu | 0.006 | SELU | scaled exponential linear unit
PReLU | прелу, parametric relu, parametric rectified linear unit | 0.005 | PReLU | parametric relu
ReLU6 | relu6, релу6, релу 6, relu 6 | 0.003 | ReLU6 | relu6, relu 6
Арктангенс | atan, arctan, арктан, arctangent, inverse tangent, обратный тангенс | 0.003 | Arctan | atan, arctangent, inverse tangent
Swish | свиш, silu, силу, sigmoid linear unit, sigmoid weighted linear unit, swish-1 | 0.0025 | Swish | silu, sigmoid linear unit
Maxout | максаут, макс аут, max out | 0.002 | Maxout | max out
Mish | миш | 0.002 | Mish |
Hard sigmoid | hardsigmoid, hard-sigmoid, жёсткая сигмоида, жесткая сигмоида, линейная аппроксимация сигмоиды | 0.002 | Hard sigmoid | hardsigmoid
Sign | функция знака, сигнум, signum, sgn, sign function, знак | 0.002 | Sign function | signum, sgn, sign
Softsign | софтсайн, soft sign | 0.0015 | Softsign | soft sign
Hard tanh | hardtanh, хард тан, жёсткий тангенс | 0.0008 | Hard tanh | hardtanh
Hardswish | hard swish, h-swish, hswish, хардсвиш | 0.0008 | Hardswish | hard swish, h swish
Гауссова функция | gaussian, гаусс, гауссиана, гауссов | 0.0008 | Gaussian | gaussian function
Радиально-базисная функция | rbf, радиальная базисная функция, радиальная функция, radial basis function | 0.001 | Radial basis function | rbf
Синус | sine, sin, sine activation, синусоида | 0.001 | Sine | sin, sine activation
SwiGLU | свиглу, swi glu | 0.0008 | SwiGLU | swi glu
Экспонента | exponential, exp, exponent, экспоненциальная | 0.0008 | Exponential | exp, exponent
GLU | gated linear unit, глу | 0.0005 | GLU | gated linear unit
LogSoftmax | log softmax, логсофтмакс, log-softmax | 0.0005 | LogSoftmax | log softmax, log-softmax
SIREN | сирена, siren network | 0.0005 | SIREN | siren network
Log-sigmoid | logsigmoid, log sigmoid, логсигмоид | 0.0004 | Log-sigmoid | logsigmoid, log sigmoid
CELU | селу continuously, continuously differentiable elu | 0.0004 | CELU | continuously differentiable elu
RReLU | randomized leaky relu, рандомизированный лики релу, rrelu | 0.0004 | RReLU | randomized leaky relu
Thresholded ReLU | thresholded relu, trelu, пороговый релу | 0.0004 | Thresholded ReLU | trelu
Squared ReLU | relu squared, relu в квадрате, squared relu | 0.0004 | Squared ReLU | relu squared
Sparsemax | спарсмакс, sparse max | 0.0004 | Sparsemax | sparse max
Erf | функция ошибок, error function, erf function | 0.0004 | Erf | error function
GeGLU | геглу, ge glu | 0.0003 | GeGLU | ge glu
CReLU | concatenated relu, concatenated rectified linear unit, crelu | 0.0003 | CReLU | concatenated relu
Snake | snake activation, змейка | 0.0003 | Snake | snake activation
Bent identity | bent identity function, изогнутая тождественная | 0.0003 | Bent identity | bent identity function
Softshrink | soft shrink, softshrinkage | 0.0003 | Softshrink | soft shrink
Hardshrink | hard shrink, hardshrinkage | 0.0003 | Hardshrink | hard shrink
Tanhshrink | tanh shrink | 0.0003 | Tanhshrink | tanh shrink
SoftExponential | soft exponential, софтэкспоненциальная | 0.0003 | SoftExponential | soft exponential
Probit | пробит | 0.0003 | Probit |
Dynamic ReLU | dynamic relu, динамический релу | 0.0003 | Dynamic ReLU | dynamic relu
Кусочно-линейная функция | piecewise linear, piecewise linear function, кусочно линейная | 0.001 | Piecewise linear function | piecewise linear
Sinc | синк, sinc function, функция sinc | 0.0004 | Sinc | sinc function
Squareplus | сквэрплюс, square plus | 0.0003 | Squareplus | square plus
Smish | смиш | 0.0003 | Smish |
GCU | growing cosine unit, растущий косинус | 0.0003 | GCU | growing cosine unit
ISRU | inverse square root unit | 0.0003 | ISRU | inverse square root unit
ISRLU | inverse square root linear unit | 0.0003 | ISRLU | inverse square root linear unit
Softmin | софтмин, soft min | 0.0004 | Softmin | soft min
Модуль | abs, absolute value, абсолютное значение, абс | 0.0006 | Absolute value | abs, absolute
LiSHT | лишт, linearly scaled hyperbolic tangent | 0.0003 | LiSHT | linearly scaled hyperbolic tangent
Serf | серф | 0.0003 | Serf |
TanhExp | tanh exp, танэксп | 0.0003 | TanhExp | tanh exp
Noisy ReLU | зашумлённый релу, noisy relu | 0.0003 | Noisy ReLU |
"""
ROWS7 = [
    ("adam", "это оптимизатор, а не функция активации", "an optimizer, not an activation function"),
    ("sgd", "это оптимизатор, а не функция активации", "an optimizer, not an activation function"),
    ("dropout", "это приём регуляризации, а не функция активации", "a regularisation technique, not an activation function"),
    ("batchnorm", "это слой нормализации, а не функция активации", "a normalisation layer, not an activation function"),
    ("batch normalization", "это слой нормализации, а не функция активации", "a normalisation layer, not an activation function"),
    ("cross entropy", "это функция потерь, а не функция активации", "a loss function, not an activation function"),
    ("mse", "это функция потерь, а не функция активации", "a loss function, not an activation function"),
    ("perceptron", "это модель нейрона, а не функция активации", "a neuron model, not an activation function"),
    ("персептрон", "это модель нейрона, а не функция активации", "perceptron", "a neuron model, not an activation function"),
    ("backpropagation", "это алгоритм обучения, а не функция активации", "a training algorithm, not an activation function"),
    ("градиентный спуск", "это метод обучения, а не функция активации", "gradient descent", "a training method, not an activation function"),
    ("l2", "это регуляризация, а не функция активации", "a regulariser, not an activation function"),
]

rare = [
    P("i5r1", "Назовите операционную систему", "Для любого устройства, любой эпохи",
      "Name an operating system", "For any device, any era",
      ["операционная система", "оперативная система"], ["operating system", "the", "a"], R1, ROWS1,
      "Засчитывать операционные системы любой эпохи и любого устройства: настольные, мобильные, серверные, встроенные, учебные и любительские. Отдельные дистрибутивы Linux (Ubuntu, Arch) засчитываются каждый как отдельная система, само семейство Linux тоже; версии одной системы (Windows 10, Windows 11) считаются одним ответом. Оболочки (bash), BIOS и UEFI, браузеры, виртуальные машины, контейнеры и компании не засчитывать.",
      "Count operating systems of any era and any device: desktop, mobile, server, embedded, teaching and hobby ones. Individual Linux distributions (Ubuntu, Arch) each count as a separate system, and the Linux family itself counts too; versions of one system (Windows 10, Windows 11) are one answer. Shells (bash), BIOS and UEFI, browsers, virtual machines, containers and companies do not count.",
      ("TempleOS", "её написал один человек, Терри Дэвис, и считал, что требования к ней продиктовал Бог: разрешение 640 на 480, 16 цветов и один голос звука; в ней нет разделения ядра и пользователя, всё работает в кольце 0",
       "one man, Terry Davis, wrote it alone and said God dictated its requirements: 640 by 480 resolution, 16 colours and a single voice of audio; it has no kernel-user separation, everything runs in ring 0")),
    P("i5r2", "Назовите датасет или бенчмарк для машинного обучения", "С названием, как MNIST",
      "Name a dataset or benchmark used in machine learning", "A named one, like MNIST",
      ["датасет", "бенчмарк", "набор данных", "корпус"], ["dataset", "benchmark", "data set", "the", "a"], R2, ROWS2,
      "Засчитывать именованные наборы данных и бенчмарки для машинного обучения любой области (изображения, текст, звук, табличные данные, код, рекомендации). Версии одного набора (ImageNet-1k, ImageNet-21k) считаются одним ответом, а CIFAR-10 и CIFAR-100, GLUE и SuperGLUE, MMLU и MMLU-Pro считаются разными. Модели, платформы (Kaggle, Hugging Face), фреймворки и форматы файлов не засчитывать; общее слово «датасет» тоже.",
      "Count named datasets and benchmarks for machine learning in any field (images, text, audio, tabular data, code, recommendation). Versions of one set (ImageNet-1k, ImageNet-21k) are one answer, while CIFAR-10 and CIFAR-100, GLUE and SuperGLUE count as different. Models, platforms (Kaggle, Hugging Face), frameworks and file formats do not count, nor does the bare word dataset.",
      ("Fashion-MNIST", "его выпустили как замену MNIST: тот же размер картинок, тот же формат и то же деление на обучение и тест, но вместо цифр 60 тысяч обучающих снимков одежды из каталога Zalando в 10 классах",
       "it was released as a drop-in replacement for MNIST: the same image size, format and train/test split, but instead of digits it holds 60,000 training photos of clothing from the Zalando catalogue in 10 classes")),
    P("i5r3", "Назовите редактор кода или среду разработки", "Текстовые редакторы тоже, если в них пишут код",
      "Name a code editor or IDE", "Text editors count if people write code in them",
      ["редактор", "ide", "иде", "среда разработки"], ["editor", "code editor", "ide", "the", "a"], R3, ROWS3,
      "Засчитывать редакторы кода и среды разработки любой эпохи и платформы, в том числе консольные (Vim, Nano) и онлайн (Replit, Colab). Блокнот и Jupyter засчитываются, так как в них пишут код. Расширения и помощники (GitHub Copilot), чат-боты, текстовые процессоры (Word), терминалы и системы контроля версий не засчитывать. Отдельные редакции одного продукта (PyCharm Community и Professional) считаются одним ответом.",
      "Count code editors and IDEs of any era and platform, including console (Vim, Nano) and online (Replit, Colab) ones. Notepad and Jupyter count, since people write code in them. Plugins and assistants (GitHub Copilot), chatbots, word processors (Word), terminals and version control systems do not count. Editions of one product (PyCharm Community and Professional) are one answer.",
      ("Atom", "каркас Electron, на котором потом писали и другие настольные приложения, создали именно для этого редактора и сначала назвали Atom Shell; сам редактор давно закрыт",
       "the Electron framework, later used for other desktop apps too, was built for this very editor and first called Atom Shell; the editor itself has since been discontinued")),
    P("i5r4", "Назовите продукт Apple", "Устройство или программу, нынешнюю или снятую с производства",
      "Name an Apple product", "A device or software, current or discontinued",
      ["продукт", "apple", "эпл", "эппл", "от apple"], ["product", "apple", "the", "a", "by apple"], R4, ROWS4,
      "Засчитывать устройства, программы, сервисы и аксессуары Apple, нынешние и снятые с производства, а также чипы Apple Silicon и язык Swift. Модели одной линейки (iPhone 15, iPhone 16; MacBook Air и Pro) считаются одним ответом. Название компании, людей (Стив Джобс), чужие устройства и продукты других компаний не засчитывать.",
      "Count Apple devices, software, services and accessories, current and discontinued, as well as Apple Silicon chips and the Swift language. Models of one line (iPhone 15, iPhone 16; MacBook Air and Pro) are one answer. The company name, people (Steve Jobs), other makers' devices and other companies' products do not count.",
      ("Lisa", "в 1989 году Apple закопала на охраняемой свалке в штате Юта около 2700 нераспроданных компьютеров Lisa ради списания налога; а название официально расшифровывали как Local Integrated Software Architecture, хотя дочь Стива Джобса звали Лиза",
       "in 1989 Apple buried about 2,700 unsold Lisa computers in a guarded landfill in Utah as a tax write-off; the name was officially an acronym for Local Integrated Software Architecture, though Steve Jobs's daughter was called Lisa")),
    P("i5r5", "Назовите инструмент для больших данных", "Хранение, обработка, стриминг или оркестрация",
      "Name a big data tool", "Storage, processing, streaming or orchestration",
      ["инструмент", "apache", "апач"], ["tool", "apache", "the", "a"], R5, ROWS5,
      "Засчитывать конкретные инструменты и сервисы для данных, не помещающихся на одной машине, или для потоков данных: хранение (HDFS, S3, Parquet), обработка (Spark, Flink, Dask), потоки и очереди (Kafka, Pulsar), оркестрация (Airflow, Dagster), хранилища и облачные платформы (ClickHouse, Snowflake, BigQuery). Версии и форки одного продукта (Presto и Trino) считаются одним ответом. Универсальные базы данных (PostgreSQL, MongoDB), инструменты на одной машине (pandas, Polars, DuckDB, Excel), отчётные системы, языки и общие понятия («озеро данных») не засчитывать.",
      "Count specific tools and services for data too big for one machine or for data streams: storage (HDFS, S3, Parquet), processing (Spark, Flink, Dask), streams and queues (Kafka, Pulsar), orchestration (Airflow, Dagster), warehouses and cloud platforms (ClickHouse, Snowflake, BigQuery). Versions and forks of one product (Presto and Trino) are one answer. General-purpose databases (PostgreSQL, MongoDB), single-machine tools (pandas, Polars, DuckDB, Excel), reporting tools, languages and general concepts (data lake) do not count.",
      ("Presto", "его создали в Facebook, чтобы заменить Hive для SQL-запросов к хранилищу в много петабайт; позже одну из веток переименовали в Trino",
       "it was built at Facebook to replace Hive for SQL queries over a multi-petabyte warehouse; one of its branches was later renamed Trino")),
    P("i5r6", "Назовите женщину, вошедшую в историю компьютеров и программирования",
      "Учёного, инженера, программистку или основательницу; хватит фамилии",
      "Name a woman who made history in computing", "Scientist, engineer, programmer or founder; surname is enough",
      ["женщина", "программистка", "учёная", "ученая"], ["woman", "programmer", "scientist", "the", "a"], R6, ROWS6,
      "Засчитывать реальных женщин, внёсших вклад в историю вычислительной техники, программирования и ИИ: учёных, инженеров, программисток, основательниц компаний. Фамилию без имени засчитывать, если она однозначно указывает на такую женщину (Хоппер, Лавлейс). Мужчин, вымышленных персонажей и голосовых помощников не засчитывать.",
      "Count real women who contributed to the history of computing, programming and AI: scientists, engineers, programmers, company founders. A surname alone counts when it clearly points to such a woman (Hopper, Lovelace). Men, fictional characters and voice assistants do not count.",
      ("Екатерина Ющенко", "в 1955 году создала Адресный язык программирования, один из первых в мире языков высокого уровня с косвенной адресацией, а затем стала первой в СССР женщиной, получившей степень доктора физико-математических наук по программированию",
       "she created the Address programming language, one of the world's first high-level languages with indirect addressing, and became the first woman in the USSR to earn a doctorate in physical and mathematical sciences in programming")),
    P("i5r7", "Назовите функцию активации нейросетей", "Как ReLU",
      "Name an activation function used in neural networks", "Like ReLU",
      ["функция активации", "функция", "активация"], ["activation function", "activation", "function", "the", "a"], R7, ROWS7,
      "Засчитывать функции активации, которые применяются в нейронных сетях, включая классические (сигмоида, tanh, ступенчатая), семейство ReLU, гладкие варианты (GELU, Swish, Mish), выходные (softmax) и редкие. Одна функция под разными названиями (Swish и SiLU, сигмоида и логистическая функция) считается одним ответом. Оптимизаторы, функции потерь, слои нормализации и сами модели не засчитывать.",
      "Count activation functions used in neural networks: classic (sigmoid, tanh, step), the ReLU family, smooth variants (GELU, Swish, Mish), output ones (softmax) and rare ones. One function under different names (Swish and SiLU, sigmoid and the logistic function) is one answer. Optimizers, loss functions, normalisation layers and models do not count.",
      ("Swish", "в 2017 году исследователи Google проверили её на данных ImageNet и показали, что она работает лучше, чем ReLU и сигмоида; её же называют SiLU",
       "in 2017 Google researchers tested it on ImageNet data and showed that it performs better than ReLU and sigmoid; it is also called SiLU")),
]

write_day(5, rare, OUT, EN_OUT, "gen_it_day5.py")
