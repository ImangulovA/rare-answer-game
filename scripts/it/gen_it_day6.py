"""Generate content/it/days/day6.json and content/it/en/day6_en.txt (IT Edition day 6 = 2027-01-06).

Usage (from the project folder):
    python scripts/it/gen_it_day6.py content/it/days/day6.json content/it/en/day6_en.txt
    python scripts/add_en.py content/it/days/day6.json content/it/en/day6_en.txt
    python scripts/it/verify_it_day.py content/it/days/day6.json

Prompts: content/it/candidates_days0-6.json, ids i6r1..i6r7 (i6r8x, i6r9x are spares, skipped).
Spec: docs/IT_EDITION_ANSWERS_SPEC.md. Answer line: Ru | ru aliases | share | En | en aliases.
Shares are eyeball estimates (unverified). Golden facts were checked on Wikipedia on 2026-12-30.
"""
import sys

sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from it_gen_lib import P, write_day  # noqa: E402

OUT, EN_OUT = sys.argv[1], sys.argv[2]

# ---------------- i6r1 file extension ----------------
# Golden: en.wikipedia.org/wiki/Matroska (read 2026-12-30): "Matroska is derived from matryoshka ... In actuality,
# it reads as matroska, the Russian word for sailor suit" (page wording: the Russian "матроска").
R1 = """
.pdf | пдф | 0.3 | .pdf |
.jpg | джипег, жпег, jpeg, джпег, жпг | 0.1 | .jpg | jpeg
.exe | экзе, экзешник, ехе | 0.1 | .exe |
.txt | тхт, текстовый файл | 0.08 | .txt |
.docx | докс, ворд, doc x | 0.06 | .docx |
.png | пнг | 0.05 | .png |
.mp3 | мп3, мп 3 | 0.05 | .mp3 |
.zip | зип | 0.04 | .zip |
.xlsx | иксель, xls x | 0.03 | .xlsx |
.py | пай, питон, пи уай | 0.03 | .py |
.html | хтмл, htm | 0.03 | .html | htm
.csv | цсв, сиэсви | 0.025 | .csv |
.json | джейсон, жсон, джсон | 0.025 | .json |
.mp4 | мп4, мп 4 | 0.025 | .mp4 |
.gif | гиф, джиф | 0.02 | .gif |
.doc | док | 0.02 | .doc |
.xls | икселс | 0.012 | .xls |
.pptx | пптх, пауэрпоинт | 0.012 | .pptx |
.rar | рар | 0.01 | .rar |
.iso | исо, изо | 0.01 | .iso |
.dll | длл, дллка | 0.01 | .dll |
.bat | бат, батник | 0.01 | .bat |
.js | джс, жс, джаваскрипт | 0.01 | .js |
.css | цсс, сиэсэс | 0.01 | .css |
.xml | хмл, иксемель | 0.01 | .xml |
.sql | эскуэль, сиквел, скл | 0.01 | .sql |
.svg | свг | 0.008 | .svg |
.avi | ави | 0.008 | .avi |
.mov | мов | 0.006 | .mov |
.wav | вав | 0.006 | .wav |
.flac | флак | 0.006 | .flac |
.apk | апк | 0.006 | .apk |
.dmg | дмг | 0.005 | .dmg |
.msi | мси | 0.005 | .msi |
.tar | тар | 0.004 | .tar |
.gz | гз, gzip | 0.004 | .gz | gzip
.7z | 7zip, 7 zip, сем зип | 0.005 | .7z | 7zip
.md | маркдаун, markdown, мд | 0.005 | .md | markdown
.log | лог | 0.005 | .log |
.ini | ини | 0.004 | .ini |
.yaml | yml, ямл, ямль | 0.004 | .yaml | yml
.ipynb | айпинб, юпитер ноутбук | 0.004 | .ipynb |
.java | джава | 0.004 | .java |
.cpp | спп, си плюс плюс | 0.004 | .cpp |
.php | пхп | 0.004 | .php |
.sh | баш, шелл | 0.004 | .sh |
.bmp | бмп | 0.004 | .bmp |
.tiff | tif, тиф | 0.003 | .tiff | tif
.webp | вебп | 0.003 | .webp |
.heic | хейк, хеик | 0.003 | .heic |
.psd | псд, фотошоп | 0.003 | .psd |
.rtf | ртф | 0.003 | .rtf |
.epub | епаб, эпаб | 0.003 | .epub |
.fb2 | фб2, фб 2 | 0.003 | .fb2 |
.djvu | джвю, дежавю, джаву | 0.003 | .djvu |
.ttf | ттф | 0.002 | .ttf |
.torrent | торрент | 0.003 | .torrent |
.lnk | лнк, ярлык | 0.002 | .lnk |
.sys | сис | 0.002 | .sys |
.bak | бак | 0.002 | .bak |
.tmp | тмп | 0.002 | .tmp |
.pkl | pickle, пикл, пикль | 0.002 | .pkl | pickle
.parquet | паркет | 0.002 | .parquet |
.ts | тайпскрипт, typescript | 0.003 | .ts | typescript
.rs | раст | 0.002 | .rs |
.go | го | 0.002 | .go |
.cs | сишарп | 0.002 | .cs |
.swf | свф, флэш | 0.002 | .swf |
.mkv | мкв, матрёшка, матрешка, матроска, matroska | 0.0015 | .mkv | matroska
.webm | вебм | 0.002 | .webm |
.m4a | м4а | 0.002 | .m4a |
.ogg | огг | 0.002 | .ogg |
.wmv | вмв | 0.002 | .wmv |
.flv | флв | 0.002 | .flv |
.3gp | 3гп | 0.0015 | .3gp |
.vmdk | вмдк | 0.0008 | .vmdk |
.jar | джар | 0.002 | .jar |
.class | класс | 0.0015 | .class |
.pyc | пайси | 0.0015 | .pyc |
.db | дб | 0.0015 | .db |
.sqlite | сиквелайт, эскюлайт | 0.0015 | .sqlite |
.h5 | hdf5, h5py | 0.001 | .h5 | hdf5
.onnx | онникс, онкс | 0.001 | .onnx |
.pt | pth, пайторч | 0.001 | .pt | pth
.npy | нампай, ныпай | 0.001 | .npy |
.tsv | тсв | 0.001 | .tsv |
.dwg | двг, автокад | 0.0015 | .dwg |
.stl | стл | 0.0015 | .stl |
.blend | блендер | 0.001 | .blend |
.odt | одт | 0.0015 | .odt |
.ods | одс | 0.001 | .ods |
.mobi | моби | 0.001 | .mobi |
.eml | емл | 0.001 | .eml |
.ics | икс | 0.001 | .ics |
.pem | пем | 0.001 | .pem |
.deb | деб | 0.001 | .deb |
.rpm | рпм | 0.001 | .rpm |
.cab | каб | 0.0008 | .cab |
.toml | томл | 0.0015 | .toml |
.cfg | конфиг | 0.0015 | .cfg |
.mpg | mpeg, мпег, мпг | 0.0015 | .mpg | mpeg
.aac | ааск | 0.001 | .aac |
.wma | вма | 0.001 | .wma |
.hex | хекс | 0.0008 | .hex |
.bin | бин | 0.002 | .bin |
.img | имг | 0.0015 | .img |
.xps | хпс | 0.0005 | .xps |
.ai | эй ай, иллюстратор, illustrator | 0.0015 | .ai | illustrator
.key | кей | 0.0005 | .key |
.pages | пейджес | 0.0005 | .pages |
.numbers | намберс | 0.0005 | .numbers |
.vcf | вцф, визитка | 0.0008 | .vcf |
.obj | обж | 0.0008 | .obj |
.fbx | фбх | 0.0005 | .fbx |
.lock | лок | 0.0005 | .lock |
.war | вар | 0.0004 | .war |
.otf | отф | 0.0008 | .otf |
.crt | крт | 0.0005 | .crt |
.pub | паб | 0.0004 | .pub |
.msg | мсг | 0.0004 | .msg |
.ps | постскрипт, postscript, пс | 0.0005 | .ps | postscript
.dat | дат | 0.002 | .dat |
"""
ROWS1 = [
    ("word", "это программа, а не расширение файла", "a program, not a file extension"),
    ("excel", "это программа, а не расширение файла", "a program, not a file extension"),
    ("python", "это язык программирования, а не расширение файла", "a programming language, not a file extension"),
    ("photoshop", "это программа, а не расширение файла", "a program, not a file extension"),
    ("www", "это часть адреса сайта, а не расширение файла", "part of a web address, not a file extension"),
    ("ru", "это домен, а не расширение файла", "a domain, not a file extension"),
    ("org", "это домен, а не расширение файла", "a domain, not a file extension"),
    ("com", "это домен, а не расширение файла", "a domain, not a file extension"),
    ("точка", "нужны сами буквы после точки", "dot", "the letters after the dot are needed"),
]

# ---------------- i6r2 company training its own large AI models ----------------
# Golden: en.wikipedia.org/wiki/Aidan_Gomez (read 2026-12-30): Gomez is co-founder and CEO of Cohere; "as a 20
# year-old intern at Google Brain, Gomez was one of eight authors of the paper 'Attention Is All You Need'".
R2 = """
OpenAI | опенаи, оупенэйай, опен ай, open ai | 0.27 | OpenAI | open ai
Google | гугл, google deepmind, deepmind, дипмайнд, гугл дипмайнд, google ai, гугл брейн, google brain | 0.15 | Google | google deepmind, deepmind, google brain
Anthropic | антропик | 0.1 | Anthropic |
Meta | мета, фейсбук, facebook, meta ai, мета ай | 0.09 | Meta | facebook, meta ai
xAI | икс эй ай, иксаи, x ai | 0.04 | xAI | x ai
Microsoft | майкрософт, микрософт | 0.04 | Microsoft |
DeepSeek | дипсик, дип сик, deep seek | 0.03 | DeepSeek | deep seek
Mistral AI | мистраль, mistral, мистраль аи | 0.025 | Mistral AI | mistral
Alibaba | алибаба, alibaba cloud, qwen, квен, alibaba qwen | 0.015 | Alibaba | alibaba cloud, qwen
Baidu | байду, ernie, baidu ernie | 0.012 | Baidu | ernie
NVIDIA | нвидиа, энвидиа, нвидия | 0.015 | NVIDIA |
Yandex | яндекс, yandexgpt, яндексгпт | 0.02 | Yandex | yandexgpt
Сбер | sber, сбербанк, gigachat, гигачат, sberbank | 0.02 | Sber | sberbank, gigachat
Amazon | амазон, aws, amazon web services, амазон нова, amazon nova | 0.012 | Amazon | aws, amazon web services, amazon nova
Apple | эппл, эпл | 0.01 | Apple |
IBM | айбиэм, ибм, ibm watson, watson, ватсон | 0.01 | IBM | ibm watson, watson
Tencent | тенсент, тэнсэнт | 0.008 | Tencent |
ByteDance | байтданс, tiktok, тикток, doubao, дубао | 0.008 | ByteDance | tiktok, doubao
Stability AI | стабилити, stability, стабилити ай | 0.008 | Stability AI | stability
Midjourney | миджорни, мидджорни, миджорней | 0.008 | Midjourney |
Hugging Face | хаггинг фейс, huggingface, хагинг фейс | 0.008 | Hugging Face | huggingface
Samsung | самсунг, samsung gauss | 0.007 | Samsung | samsung gauss
Huawei | хуавэй, хуавей, pangu | 0.006 | Huawei | pangu
Moonshot AI | moonshot, муншот, kimi, кими | 0.005 | Moonshot AI | moonshot, kimi
Zhipu AI | zhipu, жипу, glm | 0.004 | Zhipu AI | zhipu, glm
MiniMax | минимакс, mini max | 0.004 | MiniMax | mini max
Databricks | датабрикс, dbrx | 0.005 | Databricks | dbrx
Salesforce | сейлсфорс, salesforce ai research | 0.005 | Salesforce | salesforce ai research
Runway | рэнвей, ранвей, runway ml, runwayml | 0.004 | Runway | runway ml, runwayml
ElevenLabs | элевенлабс, eleven labs | 0.004 | ElevenLabs | eleven labs
Character.AI | character ai, characterai, кэрактер ай | 0.003 | Character.AI | character ai, characterai
Inflection AI | inflection, инфлекшн | 0.003 | Inflection AI | inflection
AI21 Labs | ai21, ай21 | 0.003 | AI21 Labs | ai21
Suno | суно, suno ai | 0.003 | Suno | suno ai
Tesla | тесла | 0.003 | Tesla |
Black Forest Labs | bfl, блэк форест лабс, flux, флюкс | 0.003 | Black Forest Labs | bfl, flux
Allen Institute for AI | ai2, allen ai, олмо, olmo, allen institute | 0.003 | Allen Institute for AI | ai2, allen ai, olmo
EleutherAI | элеутер, eleuther, элеутерай | 0.003 | EleutherAI | eleuther
Т-Банк | тинькофф, tinkoff, t-bank, t bank, т банк | 0.003 | T-Bank | tinkoff, t bank
Kuaishou | куайшоу, kling, клинг, kling ai | 0.003 | Kuaishou | kling, kling ai
Sakana AI | sakana, сакана | 0.002 | Sakana AI | sakana
Naver | навер, hyperclova, naver hyperclova | 0.002 | Naver | hyperclova
LG | элджи, lg ai research, exaone, эксаон | 0.002 | LG | lg ai research, exaone
Technology Innovation Institute | tii, falcon, фалкон, tii abu dhabi | 0.002 | Technology Innovation Institute | tii, falcon
iFlytek | айфлайтек, ifly tek, xunfei | 0.002 | iFlytek | xunfei
SenseTime | сенстайм, sense time, sensenova | 0.002 | SenseTime | sense time
01.AI | 01 ai, zero one ai, 01 аи | 0.002 | 01.AI | 01 ai, zero one ai
Xiaomi | сяоми, xiaomi mimo, mimo | 0.002 | Xiaomi | xiaomi mimo
Cerebras | церебрас, cerebras systems | 0.002 | Cerebras | cerebras systems
Cohere | кохир, кохер, коэр, коуэр, cohere ai | 0.0015 | Cohere | cohere ai
Luma AI | luma, лума | 0.002 | Luma AI | luma
Pika | пика, pika labs | 0.0015 | Pika | pika labs
Lightricks | лайтрикс, ltx, ltx video | 0.0015 | Lightricks | ltx, ltx video
Nous Research | nous, ноус | 0.0015 | Nous Research | nous
MosaicML | мозаик мл, mosaic, mosaic ml | 0.0015 | MosaicML | mosaic ml, mosaic
Reka AI | reka, рэка | 0.001 | Reka AI | reka
Adept | adept ai, адепт | 0.001 | Adept | adept ai
Liquid AI | liquid, ликвид ай | 0.001 | Liquid AI | liquid
Preferred Networks | pfn, preferred | 0.001 | Preferred Networks | pfn
Kakao | какао, kakaobrain, kakao brain | 0.001 | Kakao | kakaobrain, kakao brain
StepFun | step fun, степфан | 0.001 | StepFun | step fun
Baichuan | байчуань, baichuan ai, baichuan intelligence | 0.001 | Baichuan | baichuan ai
Poolside | пулсайд, poolside ai | 0.0008 | Poolside | poolside ai
Zyphra | зайфра | 0.0008 | Zyphra |
Together AI | together, тугезер | 0.001 | Together AI | together
G42 | g42, джи42, jais | 0.001 | G42 | jais
Synthesia | синтезия, синтезиа | 0.001 | Synthesia |
Arcee AI | arcee, арси | 0.0005 | Arcee AI | arcee
"""
ROWS2 = [
    ("chatgpt", "это продукт, а не компания", "a product, not a company"),
    ("claude", "это модель, а не компания", "a model, not a company"),
    ("gemini", "это модель, а не компания", "a model, not a company"),
    ("llama", "это модель, а не компания", "a model, not a company"),
    ("gpt", "это модель, а не компания", "a model, not a company"),
    ("grok", "это модель, а не компания", "a model, not a company"),
    ("copilot", "это продукт, а не компания", "a product, not a company"),
    ("sora", "это модель, а не компания", "a model, not a company"),
    ("dall-e", "это модель, а не компания", "a model, not a company"),
    ("ии", "нужно назвать конкретную компанию", "ai", "name a specific company"),
    ("нейросеть", "нужно назвать конкретную компанию", "neural network", "name a specific company"),
]

# ---------------- i6r3 part of a computer ----------------
# Golden: en.wikipedia.org/wiki/Turbo_button (read 2026-12-30): "The turbo button selects one of two run states: the
# default 'turbo' clock speed or a reduced speed closer to the Intel 8086"; "Disengaging turbo mode slows the system
# down to a state compatible with original 8086/8088 chips".
R3 = """
Процессор | cpu, цпу, центральный процессор, проц, камень, central processing unit | 0.22 | CPU | processor, central processing unit
Видеокарта | gpu, гпу, графический процессор, видеоадаптер, графическая карта, video card, graphics card | 0.14 | GPU | graphics card, video card
Оперативная память | ram, рам, озу, оперативка, dram, планка памяти, ddr | 0.13 | RAM | memory stick, dram
Материнская плата | motherboard, мать, мамка, материнка, мейнборд, mainboard | 0.12 | Motherboard | mainboard
Жёсткий диск | hdd, хдд, винчестер, винт, hard drive, hard disk, hard disk drive | 0.07 | Hard disk drive | hdd, hard drive, hard disk
SSD | ссд, твердотельный накопитель, твердотельный диск, solid state drive, nvme, м2 | 0.07 | SSD | solid state drive, nvme, m2
Блок питания | psu, бп, power supply, пауэр саплай | 0.05 | Power supply | psu
Кулер | cooler, вентилятор, fan, система охлаждения, охлаждение, cpu cooler | 0.04 | Cooler | fan, cpu cooler
Корпус | case, системный блок, tower, системник | 0.03 | Case | pc case, tower
Монитор | дисплей, экран, display, monitor, screen | 0.03 | Monitor | display, screen
Клавиатура | keyboard, клава | 0.03 | Keyboard |
Мышь | мышка, mouse, компьютерная мышь | 0.03 | Mouse | computer mouse
Звуковая карта | sound card, саунд карта, звуковуха, аудиокарта | 0.01 | Sound card | audio card
Сетевая карта | network card, nic, сетевуха, сетевой адаптер, lan card, ethernet card | 0.01 | Network card | nic, network adapter
Дисковод | cd rom, оптический привод, dvd привод, оптический дисковод, cd drive, optical drive | 0.01 | Optical drive | cd rom, dvd drive
Колонки | speakers, динамики, акустика | 0.008 | Speakers | speaker
Веб-камера | webcam, вебка, веб камера, камера | 0.008 | Webcam | web camera
Микрофон | microphone, mic | 0.008 | Microphone | mic
Наушники | headphones, headset, гарнитура | 0.007 | Headphones | headset
Принтер | printer | 0.007 | Printer |
Сканер | scanner | 0.005 | Scanner |
Чипсет | chipset, северный мост, южный мост, northbridge, southbridge | 0.006 | Chipset | northbridge, southbridge
Термопаста | thermal paste, термоинтерфейс, thermal compound | 0.006 | Thermal paste | thermal compound
Радиатор | heatsink, heat sink, теплоотвод | 0.006 | Heatsink | heat sink
Разъём USB | usb, юсб, usb порт, порт usb, usb port | 0.006 | USB port | usb
Слот PCIe | pci, pci express, pcie, слот pci, pci e | 0.005 | PCIe slot | pci express, pcie, pci
Кабель SATA | sata, сата | 0.004 | SATA cable | sata
Шлейф | ribbon cable, ide кабель, ide, flat cable | 0.004 | Ribbon cable | ide cable
Кнопка питания | power button, кнопка включения, кнопка power | 0.004 | Power button |
Джойстик | joystick, геймпад, gamepad | 0.004 | Joystick | gamepad
Тачпад | touchpad, трекпад, сенсорная панель | 0.004 | Touchpad | trackpad
Батарея | аккумулятор, battery, акб | 0.004 | Battery |
Кэш | cache, кеш, кэш память, кеш память, cache memory | 0.003 | Cache | cache memory
Конденсатор | capacitor, кондёр | 0.003 | Capacitor |
Жидкостное охлаждение | водянка, сво, liquid cooling, aio, water cooling, водяное охлаждение | 0.003 | Liquid cooling | aio, water cooling
Модем | modem | 0.003 | Modem |
Роутер | router, маршрутизатор | 0.003 | Router |
Wi-Fi адаптер | wifi адаптер, wi fi адаптер, wifi, вайфай, wifi card, wireless adapter | 0.003 | Wi-Fi adapter | wifi adapter, wireless adapter
Картридер | card reader, кардридер | 0.003 | Card reader |
Трекбол | trackball | 0.002 | Trackball |
Графический планшет | graphics tablet, wacom, вакомм, digitizer | 0.002 | Graphics tablet | wacom
Нейропроцессор | npu, нпу, нейроускоритель, tpu, тпу | 0.002 | NPU | tpu
Батарейка CMOS | cmos battery, cmos, батарейка на материнке, батарейка bios, cr2032 | 0.002 | CMOS battery | cmos, cr2032
Джампер | jumper, перемычка | 0.0025 | Jumper | jumper block
Порт HDMI | hdmi, хдми | 0.002 | HDMI port | hdmi
Порт VGA | vga, вга | 0.002 | VGA port | vga
Звуковой разъём | audio jack, jack, джек, разъём 3.5, аудиовыход | 0.002 | Audio jack | jack
Порт Ethernet | ethernet, эзернет, lan port, rj45, rj 45, порт lan | 0.002 | Ethernet port | ethernet, rj45, lan port
Флоппи-дисковод | floppy drive, флоппи, дисковод для дискет, флоппи дисковод, floppy disk drive | 0.003 | Floppy drive | floppy disk drive
Сопроцессор | coprocessor, математический сопроцессор, fpu, фпу, math coprocessor | 0.0015 | Math coprocessor | coprocessor, fpu
Пищалка | pc speaker, спикер, системный динамик, buzzer | 0.0015 | PC speaker | system speaker, buzzer
Слот ISA | isa, иса, isa slot | 0.0012 | ISA slot | isa
Слот AGP | агп, agp slot, agp | 0.0012 | AGP slot | agp
Блок VRM | vrm, врм, питание процессора, фазы питания | 0.0012 | VRM | voltage regulator module
Тепловая трубка | heat pipe, тепловые трубки, heatpipe | 0.0012 | Heat pipe | heatpipe
TPM | tpm модуль, доверенный платформенный модуль, трм | 0.001 | TPM | tpm module
Турбо-кнопка | turbo button, кнопка турбо, турбо кнопка, турбо | 0.0015 | Turbo button | turbo
Сканер отпечатков | fingerprint reader, сканер отпечатка пальца, fingerprint scanner | 0.001 | Fingerprint reader | fingerprint scanner
Райзер | riser, riser card, райзер pcie | 0.0008 | Riser | riser card
DIP-переключатель | dip switch, dip switches, дип переключатель | 0.0006 | DIP switch | dip switches
Шина | bus, системная шина, data bus, front side bus, fsb | 0.002 | Bus | system bus, data bus, fsb
Стилус | stylus | 0.0015 | Stylus |
Проектор | projector | 0.0015 | Projector |
ИБП | ups, упс, бесперебойник, источник бесперебойного питания | 0.0015 | UPS | uninterruptible power supply
Светодиодный индикатор | drive led, hdd led, индикатор диска, led индикатор, светодиод | 0.0008 | Drive LED | hdd led
Теплораспределитель | ihs, heat spreader, крышка процессора | 0.0008 | Heat spreader | ihs
Разъём PS/2 | ps2, ps 2, пс2 | 0.0008 | PS/2 port | ps2
Пылевой фильтр | dust filter, фильтр от пыли | 0.0004 | Dust filter |
"""
ROWS3 = [
    ("bios", "это программа на плате, а не деталь", "firmware, not a physical part"),
    ("uefi", "это программа на плате, а не деталь", "firmware, not a physical part"),
    ("windows", "это программа, а не деталь", "software, not a part"),
    ("операционная система", "это программа, а не деталь", "operating system", "software, not a part"),
    ("драйвер", "это программа, а не деталь", "driver", "software, not a part"),
    ("компьютер", "это сам компьютер, а не его деталь", "computer", "the whole machine, not a part of it"),
    ("ноутбук", "это целое устройство, а не деталь", "laptop", "a whole device, not a part"),
    ("диск", "нужен конкретный тип диска", "disk", "a specific kind of drive is needed"),
    ("память", "нужен конкретный вид памяти", "memory", "a specific kind of memory is needed"),
    ("интернет", "это сеть, а не деталь", "internet", "a network, not a part"),
    ("облако", "это сервис, а не деталь", "cloud", "a service, not a part"),
]

# ---------------- i6r4 person a statistical method, law or distribution is named after ----------------
# Golden: en.wikipedia.org/wiki/Emil_Julius_Gumbel (read 2026-12-30): the Gumbel distribution is named in his honour;
# he wrote on the "Feme murders" of the Weimar period, lost his Heidelberg post, and was stripped of German
# citizenship in August 1933 (first list of denaturalisations).
R4 = """
Байес | bayes, thomas bayes, томас байес, байеса, теорема байеса | 0.24 | Bayes | thomas bayes
Гаусс | gauss, карл гаусс, carl friedrich gauss, gaussian | 0.17 | Gauss | carl friedrich gauss, gaussian
Пуассон | poisson, симеон пуассон, simeon poisson | 0.1 | Poisson | simeon denis poisson
Фишер | fisher, рональд фишер, ronald fisher, r a fisher | 0.1 | Fisher | ronald fisher, r a fisher
Пирсон | pearson, карл пирсон, karl pearson | 0.08 | Pearson | karl pearson
Стьюдент | student, госсет, gosset, william gosset, уильям госсет | 0.05 | Student | gosset, william sealy gosset
Колмогоров | kolmogorov, андрей колмогоров, колмогоров смирнов, kolmogorov smirnov | 0.03 | Kolmogorov | andrey kolmogorov, kolmogorov smirnov
Спирмен | spearman, чарльз спирмен, charles spearman | 0.025 | Spearman | charles spearman
Бернулли | bernoulli, якоб бернулли, jacob bernoulli | 0.025 | Bernoulli | jacob bernoulli
Лаплас | laplace, пьер симон лаплас, pierre simon laplace | 0.02 | Laplace | pierre simon laplace
Марков | markov, андрей марков, andrey markov, цепи маркова | 0.025 | Markov | andrey markov
Уилкоксон | wilcoxon, фрэнк уилкоксон, frank wilcoxon | 0.012 | Wilcoxon | frank wilcoxon
Манн | mann, генри манн, henry mann | 0.008 | Mann | henry mann
Уитни | whitney, дональд уитни, donald whitney, ransom whitney | 0.008 | Whitney | donald whitney, ransom whitney
Чебышёв | чебышев, chebyshev, чебышева, пафнутий чебышёв | 0.01 | Chebyshev | pafnuty chebyshev
Коши | cauchy, огюстен коши, augustin cauchy | 0.01 | Cauchy | augustin cauchy
Вейбулл | weibull, валодди вейбулл, waloddi weibull | 0.01 | Weibull | waloddi weibull
Тьюки | tukey, джон тьюки, john tukey | 0.008 | Tukey | john tukey
Шапиро | shapiro, сэмюэл шапиро, samuel shapiro | 0.006 | Shapiro | samuel shapiro
Уилк | wilk, мартин уилк, martin wilk | 0.004 | Wilk | martin wilk
Бонферрони | bonferroni, карло бонферрони, carlo bonferroni | 0.006 | Bonferroni | carlo bonferroni
Кокс | cox, дэвид кокс, david cox | 0.006 | Cox | david cox
Каплан | kaplan, эдвард каплан, edward kaplan | 0.003 | Kaplan | edward kaplan
Мейер | meier, пол мейер, paul meier | 0.003 | Meier | paul meier
Смирнов | smirnov, николай смирнов, nikolai smirnov | 0.006 | Smirnov | nikolai smirnov
Дирихле | dirichlet, густав дирихле, gustav dirichlet | 0.006 | Dirichlet | gustav dirichlet
Кендалл | kendall, морис кендалл, maurice kendall, тау кендалла | 0.005 | Kendall | maurice kendall
Махаланобис | mahalanobis, прасанта махаланобис, prasanta mahalanobis | 0.005 | Mahalanobis | prasanta chandra mahalanobis
Парето | pareto, вильфредо парето, vilfredo pareto | 0.01 | Pareto | vilfredo pareto
Зипф | zipf, джордж зипф, george zipf | 0.006 | Zipf | george zipf
Бенфорд | benford, фрэнк бенфорд, frank benford | 0.006 | Benford | frank benford
Джини | gini, коррадо джини, corrado gini | 0.008 | Gini | corrado gini
Лоренц | lorenz, макс лоренц, max lorenz | 0.003 | Lorenz | max lorenz
Эрланг | erlang, агнер эрланг, agner erlang | 0.004 | Erlang | agner krarup erlang
Релей | rayleigh, рэлей, лорд рэлей, lord rayleigh | 0.004 | Rayleigh | lord rayleigh
Гальтон | galton, фрэнсис гальтон, francis galton | 0.005 | Galton | francis galton
Дарбин | durbin, джеймс дарбин, james durbin | 0.003 | Durbin | james durbin
Уотсон | watson, джефри уотсон, geoffrey watson | 0.003 | Watson | geoffrey watson
Бокс | box, джордж бокс, george box | 0.004 | Box | george box
Дженкинс | jenkins, гвилим дженкинс, gwilym jenkins | 0.003 | Jenkins | gwilym jenkins
Холт | holt, чарльз холт, charles holt | 0.002 | Holt | charles holt
Винтерс | winters, питер винтерс, peter winters | 0.002 | Winters | peter winters
Калман | kalman, рудольф калман, rudolf kalman | 0.006 | Kalman | rudolf kalman
Вальд | wald, абрахам вальд, abraham wald | 0.004 | Wald | abraham wald
Нейман | neyman, ежи нейман, jerzy neyman | 0.006 | Neyman | jerzy neyman
Хьюбер | huber, питер хьюбер, peter huber | 0.003 | Huber | peter huber
Хотеллинг | hotelling, гарольд хотеллинг, harold hotelling | 0.004 | Hotelling | harold hotelling
Краскел | kruskal, уильям краскел, william kruskal | 0.004 | Kruskal | william kruskal
Уоллис | wallis, аллен уоллис, w allen wallis | 0.003 | Wallis | allen wallis
Андерсон | anderson, теодор андерсон, theodore anderson | 0.003 | Anderson | theodore anderson
Дарлинг | darling, дональд дарлинг, donald darling | 0.002 | Darling | donald darling
Левен | levene, говард левен, howard levene | 0.003 | Levene | howard levene
Бартлетт | bartlett, морис бартлетт, maurice bartlett | 0.003 | Bartlett | maurice bartlett
Кук | cook, деннис кук, dennis cook | 0.002 | Cook | dennis cook
Брейш | breusch, трев брейш, trevor breusch | 0.0015 | Breusch | trevor breusch
Паган | pagan, адриан паган, adrian pagan | 0.0015 | Pagan | adrian pagan
Дикки | dickey, дэвид дикки, david dickey | 0.002 | Dickey | david dickey
Фуллер | fuller, уэйн фуллер, wayne fuller | 0.002 | Fuller | wayne fuller
Метрополис | metropolis, николас метрополис, nicholas metropolis | 0.004 | Metropolis | nicholas metropolis
Гастингс | hastings, кит гастингс, w k hastings | 0.003 | Hastings | w k hastings
Гиббс | gibbs, джозайя гиббс, josiah willard gibbs, willard gibbs | 0.004 | Gibbs | josiah willard gibbs, willard gibbs
Мак-Немар | mcnemar, куинн макнемар, quinn mcnemar, макнемар | 0.002 | McNemar | quinn mcnemar
Крамер | cramer, харальд крамер, harald cramer, cramér | 0.004 | Cramér | harald cramer, cramer
Фреше | frechet, морис фреше, maurice frechet, fréchet | 0.002 | Fréchet | frechet, maurice frechet
Накагами | nakagami, минору накагами, minoru nakagami | 0.0015 | Nakagami | minoru nakagami
Гомпертц | gompertz, бенджамин гомпертц, benjamin gompertz | 0.002 | Gompertz | benjamin gompertz
Вишарт | wishart, джон вишарт, john wishart | 0.002 | Wishart | john wishart
Гумбель | gumbel, эмиль гумбель, emil gumbel, emil julius gumbel, эмиль юлиус гумбель | 0.0015 | Gumbel | emil gumbel, emil julius gumbel
"""
ROWS4 = [
    ("тьюринг", "известен не статистическим методом", "turing", "not known for a statistical method"),
    ("эйнштейн", "известен не статистическим методом", "einstein", "not known for a statistical method"),
    ("ньютон", "известен не статистическим методом", "newton", "not known for a statistical method"),
    ("монте карло", "это место, а не человек", "monte carlo", "a place, not a person"),
    ("хи квадрат", "это название буквы и величины, а не человека", "chi square", "a letter and a quantity, not a person"),
    ("бутстрап", "это метод без человека в названии", "bootstrap", "a method with no person in its name"),
    ("лассо", "это метод без человека в названии", "lasso", "a method with no person in its name"),
    ("p-value", "это метод без человека в названии", "p value", "a method with no person in its name"),
]

# ---------------- i6r5 software design pattern ----------------
# Golden: en.wikipedia.org/wiki/Flyweight_pattern (read 2026-12-30): "The concept was coined and first extensively
# explored by Paul Calder and Mark Linton in 1990 to efficiently handle glyph information in a WYSIWYG document editor."
R5 = """
Одиночка | singleton, синглтон, сингл тон | 0.22 | Singleton | singleton pattern
Наблюдатель | observer, обсервер, publish subscribe, pub sub, pubsub, издатель подписчик, подписчик | 0.12 | Observer | publish subscribe, pubsub, pub sub
Фабричный метод | factory method, фабрика, factory, фабричный, фабрика объектов, factory pattern | 0.09 | Factory Method | factory, factory pattern
Стратегия | strategy, стратегия поведения | 0.07 | Strategy |
MVC | model view controller, модель вид контроллер, мвц, эмвиси | 0.08 | MVC | model view controller
Декоратор | decorator, обёртка, wrapper | 0.05 | Decorator | wrapper
Адаптер | adapter | 0.04 | Adapter |
Строитель | builder, билдер | 0.04 | Builder | builder pattern
Фасад | facade, фасад паттерн | 0.03 | Facade | facade pattern
Итератор | iterator | 0.02 | Iterator |
Прототип | prototype | 0.02 | Prototype | prototype pattern
Заместитель | proxy, прокси | 0.02 | Proxy | proxy pattern
Команда | command, команда паттерн | 0.02 | Command | command pattern
Состояние | state, стейт | 0.015 | State | state pattern
Абстрактная фабрика | abstract factory | 0.03 | Abstract Factory |
Шаблонный метод | template method, темплейт метод | 0.015 | Template Method |
Цепочка обязанностей | chain of responsibility, цепочка ответственности, chain | 0.012 | Chain of Responsibility | chain
Посредник | mediator, медиатор | 0.012 | Mediator | mediator pattern
Компоновщик | composite, композит | 0.012 | Composite | composite pattern
Мост | bridge, бридж | 0.01 | Bridge | bridge pattern
Посетитель | visitor, визитор | 0.01 | Visitor | visitor pattern
Хранитель | memento, мементо, снимок | 0.008 | Memento |
Интерпретатор | interpreter | 0.006 | Interpreter | interpreter pattern
Внедрение зависимостей | dependency injection, di, инъекция зависимостей, ди | 0.02 | Dependency Injection | di
Репозиторий | repository, репозиторий паттерн | 0.015 | Repository | repository pattern
MVVM | model view viewmodel, мввм | 0.01 | MVVM | model view viewmodel
MVP | model view presenter, мвп | 0.008 | MVP | model view presenter
Пул объектов | object pool, объектный пул | 0.004 | Object Pool | pool
Нулевой объект | null object, null object pattern | 0.004 | Null Object | null object pattern
Unit of Work | единица работы, юнит оф ворк | 0.003 | Unit of Work | uow
Service Locator | сервис локатор, локатор служб | 0.003 | Service Locator |
Active Record | актив рекорд, активная запись | 0.004 | Active Record |
Data Mapper | датамаппер, дата маппер | 0.003 | Data Mapper | datamapper
Спецификация | specification, specification pattern | 0.003 | Specification | specification pattern
CQRS | сикьюарэс, command query responsibility segregation | 0.003 | CQRS | command query responsibility segregation
Event Sourcing | ивент сорсинг, источник событий, событийный сорсинг | 0.002 | Event Sourcing |
Circuit Breaker | предохранитель, автоматический выключатель | 0.003 | Circuit Breaker |
Saga | сага | 0.002 | Saga | saga pattern
Ленивая загрузка | lazy loading, lazy initialization, ленивая инициализация, lazy load | 0.003 | Lazy Loading | lazy initialization, lazy load
Приспособленец | flyweight, легковес, флайвейт, легковесный | 0.0015 | Flyweight | flyweight pattern
Пул потоков | thread pool, тредпул | 0.002 | Thread Pool | threadpool
Double-Checked Locking | двойная проверка блокировки, dcl | 0.001 | Double-Checked Locking | dcl
Monostate | моностейт | 0.0008 | Monostate |
Extension Object | объект расширения | 0.0005 | Extension Object |
Front Controller | фронт контроллер, единая точка входа | 0.002 | Front Controller |
Page Object | пейдж обджект, page object model, pom | 0.002 | Page Object | page object model, pom
Реестр | registry, реджистри | 0.0015 | Registry |
Multiton | мультитон | 0.0008 | Multiton |
Marker Interface | маркерный интерфейс, интерфейс маркер | 0.001 | Marker Interface | tag interface
Data Transfer Object | dto, дто, объект передачи данных | 0.004 | Data Transfer Object | dto
Value Object | объект значение, value object pattern | 0.002 | Value Object |
Производитель-потребитель | producer consumer, продюсер консьюмер, производитель потребитель | 0.003 | Producer-Consumer | producer consumer
Reactor | реактор, reactor pattern | 0.0015 | Reactor | reactor pattern
Proactor | проактор | 0.0005 | Proactor |
Interceptor | перехватчик, интерсептор | 0.0015 | Interceptor |
Strangler Fig | душащая смоковница, strangler | 0.0008 | Strangler Fig | strangler
Sidecar | сайдкар, коляска | 0.0008 | Sidecar |
Bulkhead | переборка, балкхед | 0.0006 | Bulkhead |
Pipes and Filters | трубы и фильтры, конвейер, pipeline | 0.003 | Pipes and Filters | pipeline
Hexagonal Architecture | гексагональная архитектура, ports and adapters, порты и адаптеры | 0.003 | Hexagonal Architecture | ports and adapters
Blackboard | доска объявлений, блэкборд | 0.0008 | Blackboard |
Microkernel | микроядро, микрокернел | 0.0008 | Microkernel |
Retry | повтор, ретрай, повторная попытка | 0.0015 | Retry |
Delegation | делегирование | 0.0015 | Delegation |
Transactional Outbox | outbox, аутбокс | 0.0005 | Transactional Outbox | outbox
Leader Election | выбор лидера | 0.0005 | Leader Election |
"""
ROWS5 = [
    ("solid", "это набор принципов, а не один паттерн", "a set of principles, not one pattern"),
    ("dry", "это принцип, а не паттерн", "a principle, not a pattern"),
    ("kiss", "это принцип, а не паттерн", "a principle, not a pattern"),
    ("ооп", "это парадигма, а не паттерн", "oop", "a paradigm, not a pattern"),
    ("микросервисы", "это архитектурный стиль, а не паттерн проектирования", "microservices", "an architectural style, not a design pattern"),
    ("паттерн", "нужно назвать конкретный паттерн", "pattern", "name a specific pattern"),
    ("наследование", "это механизм языка, а не паттерн", "inheritance", "a language mechanism, not a pattern"),
    ("полиморфизм", "это механизм языка, а не паттерн", "polymorphism", "a language mechanism, not a pattern"),
]

# ---------------- i6r6 law or principle of computing named after a person ----------------
# Golden: en.wikipedia.org/wiki/Cunningham%27s_Law (read 2026-12-30): "The best way to get the right answer on the
# Internet is not to ask a question; it's to post the wrong answer." Credited to Ward Cunningham (developer of the
# first wiki); named by Steven McGeady; Cunningham himself calls it a misquote.
R6 = """
Закон Мура | moore, moores law, moore's law, мур, мура, гордон мур, gordon moore | 0.28 | Moore's law | moore, moores law, gordon moore
Закон Амдала | amdahl, amdahls law, amdahl's law, амдал, амдала, джин амдал | 0.08 | Amdahl's law | amdahl, amdahls law
Закон Конвея | conway, conways law, conway's law, конвей, конвея, мелвин конвей | 0.07 | Conway's law | conway, conways law
Закон Брукса | brooks, brooks law, brooks's law, брукс, брукса, фред брукс | 0.06 | Brooks's law | brooks, brooks law
Закон Меткалфа | metcalfe, metcalfes law, metcalfe's law, меткалф, меткалфа, роберт меткалф | 0.06 | Metcalfe's law | metcalfe, metcalfes law
Закон Годвина | godwin, godwins law, godwin's law, годвин, годвина | 0.04 | Godwin's law | godwin, godwins law
Закон Вирта | wirth, wirths law, wirth's law, вирт, вирта, никлаус вирт | 0.02 | Wirth's law | wirth, wirths law
Закон Гудхарта | goodhart, goodharts law, goodhart's law, гудхарт, гудхарта | 0.025 | Goodhart's law | goodhart, goodharts law
Закон Линуса | linus, linus's law, linus law, линус, линуса | 0.015 | Linus's law | linus, linus law
Принцип Керкгоффса | kerckhoffs, kerckhoffs principle, kerckhoffs's principle, керкгоффс, керкгоффса, керкхофф | 0.015 | Kerckhoffs's principle | kerckhoffs, kerckhoffs principle
Закон Хофштадтера | hofstadter, hofstadter's law, hofstadters law, хофштадтер, хофштадтера | 0.015 | Hofstadter's law | hofstadter, hofstadters law
Закон Постела | postel, postel's law, postels law, постел, постела, принцип устойчивости, robustness principle | 0.012 | Postel's law | postel, postels law, robustness principle
Закон Галла | gall, gall's law, galls law, галл, галла | 0.008 | Gall's law | gall, galls law
Закон Хайрама | hyrum, hyrum's law, hyrums law, хайрам, хайрама | 0.008 | Hyrum's law | hyrum, hyrums law
Принцип подстановки Лисков | liskov, liskov substitution, liskov substitution principle, лисков, барбара лисков, lsp | 0.02 | Liskov substitution principle | liskov, lsp
Закон Кернигана | kernighan, kernighan's law, kernighans law, керниган, кернигана, брайан керниган | 0.008 | Kernighan's law | kernighan, kernighans law
Закон Кнута | knuth, knuth's law, knuths law, кнут, кнута, дональд кнут, premature optimization | 0.015 | Knuth's law | knuth, premature optimization
Закон Гроша | grosch, grosch's law, groschs law, грош, гроша | 0.003 | Grosch's law | grosch, groschs law
Закон Белла | bell, bell's law, bells law, белл, белла, гордон белл | 0.004 | Bell's law | bell, bells law
Закон Рока | rock, rock's law, rocks law, артур рок | 0.003 | Rock's law | rock, rocks law
Закон Деннарда | dennard, dennard scaling, dennard's law, деннард, деннарда, роберт деннард | 0.006 | Dennard scaling | dennard, dennards law
Закон Густафсона | gustafson, gustafson's law, gustafsons law, густафсон, густафсона | 0.006 | Gustafson's law | gustafson, gustafsons law
Закон Литтла | little, little's law, littles law, литтл, литтла | 0.004 | Little's law | little, littles law
Закон Куми | koomey, koomey's law, koomeys law, кумми, куми, джонатан куми | 0.003 | Koomey's law | koomey, koomeys law
Закон Крайдера | kryder, kryder's law, kryders law, крайдер, крайдера, марк крайдер | 0.003 | Kryder's law | kryder, kryders law
Закон Рида | reed, reed's law, reeds law, рид, рида, дэвид рид | 0.003 | Reed's law | reed, reeds law
Закон Сарнова | sarnoff, sarnoff's law, сарнов, сарнова | 0.002 | Sarnoff's law | sarnoff, sarnoffs law
Закон Фиттса | fitts, fitts's law, fitts law, фиттс, фиттса, пол фиттс | 0.006 | Fitts's law | fitts, fitts law
Закон Хика | hick, hick's law, hicks law, хик, хика, hick hyman law, закон хика хаймана | 0.006 | Hick's law | hick, hicks law, hick hyman law
Закон Миллера | miller, miller's law, millers law, миллер, миллера, магическое число семь | 0.006 | Miller's law | miller, millers law
Закон Теслера | tesler, tesler's law, teslers law, теслер, теслера, ларри теслер, conservation of complexity | 0.003 | Tesler's law | tesler, teslers law
Закон Якоба | jakob, jakob's law, jakobs law, якоб нильсен, jakob nielsen | 0.003 | Jakob's law | jakob, jakobs law
Закон Нильсена | nielsen, nielsen's law, nielsens law, нильсен, нильсена | 0.003 | Nielsen's law | nielsen, nielsens law
Закон Шнайера | schneier, schneier's law, schneiers law, шнайер, шнайера, брюс шнайер | 0.002 | Schneier's law | schneier, schneiers law
Закон Этвуда | atwood, atwood's law, atwoods law, этвуд, этвуда, джефф этвуд | 0.004 | Atwood's law | atwood, atwoods law
Закон Поу | poe, poe's law, poes law, закон эдгара по | 0.002 | Poe's law | poe, poes law
Десятое правило Гринспена | greenspun, greenspun's tenth rule, greenspuns tenth rule, гринспен, гринспена, правило гринспена | 0.002 | Greenspun's tenth rule | greenspun, greenspuns tenth rule
Законы Лемана | lehman, lehman's laws, lehmans laws, леман, лемана, закон лемана | 0.002 | Lehman's laws | lehman, lehmans laws
Закон Завински | zawinski, zawinski's law, zawinskis law, завински, цавински, джейми завински | 0.002 | Zawinski's law | zawinski, zawinskis law
Закон Гейтса | gates, gates's law, gates law, гейтс, гейтса | 0.003 | Gates's law | gates, gates law
Закон Джоя | joy, joy's law, joys law, джой, джоя, билл джой | 0.002 | Joy's law | joy, joys law
Закон Каннингема | cunningham, cunningham's law, cunninghams law, каннингем, каннингема, уорд каннингем, правило каннингема | 0.0008 | Cunningham's law | cunningham, cunninghams law
Закон Вадлера | wadler, wadler's law, wadlers law, вадлер, вадлера, филип вадлер | 0.0008 | Wadler's law | wadler, wadlers law
Принцип Парнаса | parnas, parnas's principle, parnas principle, парнас, дэвид парнас, information hiding | 0.0015 | Parnas's principle | parnas, parnas principle
Закон Эшби | ashby, ashby's law, ashbys law, эшби, requisite variety | 0.0005 | Ashby's law | ashby, requisite variety
Теорема Шеннона | shannon, shannon's law, шеннон, шеннона, клод шеннон, shannon limit, предел шеннона | 0.004 | Shannon's limit | shannon, shannon limit
Тезис Чёрча-Тьюринга | church, church's thesis, church turing thesis, тезис чёрча, church turing | 0.003 | Church-Turing thesis | church, church turing
Закон Гилдера | gilder, gilder's law, gilders law, гилдер, гилдера, джордж гилдер | 0.0015 | Gilder's law | gilder, gilders law
Закон Пейджа | page, page's law, pages law, ларри пейдж, larry page | 0.0015 | Page's law | page, pages law
Закон Амары | amara, amara's law, amaras law, амара, рой амара | 0.0015 | Amara's law | amara, amaras law
Законы Кранцберга | kranzberg, kranzberg's laws, kranzbergs laws, кранцберг | 0.0008 | Kranzberg's laws | kranzberg, kranzbergs laws
Теорема Брюера | brewer, cap theorem, cap, теорема cap, кап теорема, эрик брюер, eric brewer | 0.008 | CAP theorem | brewer, cap, brewer's theorem
Теорема Котельникова | nyquist, найквист, nyquist shannon, теорема найквиста шеннона, sampling theorem, теорема отсчётов, котельников | 0.004 | Nyquist-Shannon sampling theorem | nyquist, nyquist shannon, sampling theorem
Парадокс Моравека | moravec, moravec's paradox, moravecs paradox, моравек, ханс моравек | 0.004 | Moravec's paradox | moravec, moravecs paradox
Правило Хебба | hebb, hebb's rule, hebbs rule, хебб, хебба, hebbian learning, обучение хебба | 0.004 | Hebb's rule | hebb, hebbian learning
Закон Сегала | segal, segal's law, segals law, сегал | 0.0008 | Segal's law | segal, segals law
Модель Белла-Лападулы | bell lapadula, bell-lapadula, белл лападула, лападула | 0.0008 | Bell-LaPadula model | bell lapadula
Закон Хипса | heaps, heaps' law, heaps law, хипс, хипса | 0.0008 | Heaps' law | heaps, heaps law
Правило Поллака | pollack, pollack's rule, pollacks rule, поллак, поллака, фред поллак | 0.0008 | Pollack's rule | pollack, pollacks rule
Закон Бекстрома | beckstrom, beckstrom's law, beckstroms law, бекстром | 0.0005 | Beckstrom's law | beckstrom, beckstroms law
Закон Купера | cooper, cooper's law, coopers law, купер, мартин купер | 0.0008 | Cooper's law | cooper, coopers law
Закон Эдхолма | edholm, edholm's law, edholms law, эдхолм | 0.0005 | Edholm's law | edholm, edholms law
Закон Баттерса | butters, butters' law, butters law, баттерс | 0.0004 | Butters' law | butters, butters law
Закон Хуанга | huang, huang's law, huangs law, хуанг, дженсен хуанг, jensen huang | 0.003 | Huang's law | huang, huangs law
Закон Хайца | haitz, haitz's law, haitzs law, хайц | 0.0004 | Haitz's law | haitz, haitzs law
Закон Мурса | mooers, mooers' law, mooers law, мурс | 0.0004 | Mooers' law | mooers, mooers law
"""
ROWS6 = [
    ("мёрфи", "это общий закон, а не закон мира IT", "murphy", "a general law, not an IT law"),
    ("паркинсон", "это общий закон, а не закон мира IT", "parkinson", "a general law, not an IT law"),
    ("парето", "это общий принцип, а не закон мира IT", "pareto", "a general principle, not an IT law"),
    ("оккам", "это общий принцип, а не закон мира IT", "occam", "a general principle, not an IT law"),
    ("дарвин", "это закон биологии, а не мира IT", "darwin", "a law of biology, not of IT"),
    ("ом", "это закон физики, а не мира IT", "ohm", "a law of physics, not of IT"),
    ("азимов", "это законы из фантастики, а не мира IT", "asimov", "laws from fiction, not from IT"),
    ("питер", "это общий принцип, а не закон мира IT", "peter", "a general principle, not an IT law"),
    ("даннинг крюгер", "это общий эффект, а не закон мира IT", "dunning kruger", "a general effect, not an IT law"),
    ("закон", "нужно назвать конкретный закон", "law", "name a specific law"),
]

# ---------------- i6r7 data storage medium ----------------
# Golden: en.wikipedia.org/wiki/Williams_tube (read 2026-12-30): "the first random-access digital storage device";
# the Manchester Baby, the first electronic stored-program computer, ran its first program on 21 June 1948 using it.
R7 = """
Дискета | floppy, floppy disk, флоппи диск, floppy disc, гибкий диск | 0.2 | Floppy disk | floppy, floppy disc
Флешка | flash drive, usb flash, usb флешка, usb накопитель, флеш накопитель, флэшка, флэш, usb stick, thumb drive | 0.15 | USB flash drive | flash drive, usb stick, thumb drive, usb flash
CD | компакт диск, compact disc, cd rom, сидишка, сиди, cd диск, cd r, cd rw | 0.12 | CD | compact disc, cd rom, cd r, cd rw
Жёсткий диск | hdd, хдд, винчестер, винт, hard drive, hard disk, hard disk drive | 0.1 | Hard disk drive | hdd, hard drive, hard disk
DVD | двд, dvd диск, дивиди, dvd rom, dvd r, dvd rw | 0.08 | DVD | dvd rom, dvd r
SSD | ссд, твердотельный накопитель, solid state drive, nvme, твердотельный диск | 0.06 | SSD | solid state drive, nvme
Карта памяти | sd card, sd карта, microsd, микро sd, memory card, sd, secure digital, sdhc, карта sd | 0.05 | SD card | memory card, microsd, sdhc
Магнитная лента | tape, магнитофонная лента, лента, magnetic tape, ленточный накопитель, streamer, стример | 0.03 | Magnetic tape | tape, tape drive
Перфокарта | punch card, punched card, перфокарты, ibm card, ibm punch card | 0.03 | Punched card | punch card
Blu-ray | блю рей, блюрей, bd, bluray, blu ray | 0.02 | Blu-ray | bluray, bd
Бумага | paper, лист бумаги, бумажный носитель | 0.015 | Paper |
Аудиокассета | cassette, кассета, compact cassette, магнитофонная кассета, компакт кассета, tape cassette | 0.02 | Compact cassette | cassette, audio cassette
Перфолента | punched tape, paper tape, perforated tape, перфорированная лента, бумажная лента | 0.012 | Punched tape | paper tape
Грампластинка | vinyl, винил, пластинка, vinyl record, виниловая пластинка, gramophone record | 0.012 | Vinyl record | vinyl, gramophone record
Видеокассета | vhs, вхс, видеокассеты, videotape, video cassette | 0.012 | VHS | videotape, video cassette
ROM-картридж | cartridge, картридж, game cartridge, игровой картридж, rom cartridge, картридж для приставки | 0.008 | ROM cartridge | game cartridge, cartridge
Zip-дискета | zip disk, zip drive, iomega zip, zip диск, zip драйв | 0.005 | Zip disk | zip drive, iomega zip
MiniDisc | минидиск, мини диск, md | 0.005 | MiniDisc | md
LaserDisc | лазердиск, лазерный диск, laser disc, ld | 0.004 | LaserDisc | laser disc
Memory Stick | мемори стик, sony memory stick | 0.004 | Memory Stick | sony memory stick
CompactFlash | cf card, compact flash, cf карта, cf | 0.004 | CompactFlash | compact flash, cf card
Глиняная табличка | clay tablet, глина, глиняные таблички, clay | 0.004 | Clay tablet | clay
Папирус | papyrus, папирусный свиток | 0.005 | Papyrus |
Пергамент | parchment, vellum | 0.003 | Parchment | vellum
Каменная плита | stone, stone tablet, камень, наскальная живопись, клинопись | 0.003 | Stone tablet | stone
Береста | birch bark, берестяная грамота, берестяные грамоты | 0.003 | Birch bark | birch bark letter
ROM | ром, постоянная память, rom chip, пзу | 0.004 | ROM | read only memory, rom chip
RAM | рам, озу, оперативная память, оперативка, dram | 0.01 | RAM | dram, random access memory
EEPROM | еепром, eeprom chip | 0.002 | EEPROM | eeprom chip
Ферритовая память | core memory, магнитный сердечник, ферритовые кольца, ферритовые сердечники, magnetic core memory | 0.003 | Magnetic-core memory | core memory
Магнитный барабан | drum memory, magnetic drum, барабанная память, барабан | 0.002 | Drum memory | magnetic drum
Магнитный диск | magnetic disk, магнитные диски | 0.003 | Magnetic disk | magnetic disc
Оптический диск | optical disc, optical disk, оптические диски | 0.003 | Optical disc | optical disk
Пузырьковая память | bubble memory, магнитно-доменная память, магнитно доменная память, цилиндрические магнитные домены | 0.0015 | Bubble memory | magnetic bubble memory
Jaz | jaz drive, iomega jaz, джаз диск | 0.0015 | Jaz drive | iomega jaz
SyQuest | сайквест, syquest cartridge | 0.001 | SyQuest cartridge | syquest
Optane | интел оптейн, intel optane, 3d xpoint, оптан | 0.002 | Optane | intel optane, 3d xpoint
eMMC | еммс, emmc flash | 0.002 | eMMC | emmc flash
Ленточный картридж LTO | lto, лто, tape cartridge, ленточный картридж, lto tape | 0.003 | LTO tape | lto, tape cartridge
ДНК | dna, днк хранилище, dna storage, днк-хранилище, молекула днк | 0.002 | DNA storage | dna
Голографическая память | holographic storage, голографический диск, holographic memory, голографическое хранилище | 0.0015 | Holographic storage | holographic memory
Микрофильм | microfilm, микрофиша, microfiche | 0.002 | Microfilm | microfiche
Восковой цилиндр | wax cylinder, фонографический цилиндр, phonograph cylinder, цилиндр эдисона | 0.0015 | Wax cylinder | phonograph cylinder
Магнитная проволока | wire recording, стальная проволока, wire recorder | 0.0008 | Wire recording | wire recorder
Восьмидорожечная кассета | eight track, 8 track, 8-track, восьмидорожечная лента, eight-track tape | 0.0008 | Eight-track tape | 8 track, 8-track
DAT | дат, цифровая аудиолента, digital audio tape | 0.0008 | DAT | digital audio tape
Видео CD | video cd, vcd, видео сиди, вцд | 0.0015 | Video CD | vcd
Super Audio CD | sacd, сакд, супер аудио сд | 0.0008 | Super Audio CD | sacd
HD DVD | hd dvd, эйчди двд, hddvd | 0.0015 | HD DVD | hddvd
UMD | юмд, universal media disc, sony umd | 0.0015 | UMD | universal media disc
SmartMedia | смартмедиа, smart media | 0.001 | SmartMedia | smart media
xD-карта | xd picture card, xd card, xd карта, хд карта | 0.001 | xD-Picture Card | xd card
MultiMediaCard | mmc, ммс, multi media card, мультимедиа карта | 0.0015 | MultiMediaCard | mmc, multi media card
Стримерная кассета | qic, qic кассета, quarter inch cartridge | 0.0005 | QIC tape | quarter inch cartridge
Датасетте | датасетт, commodore datasette, datasette | 0.0008 | Datasette | commodore datasette
Floptical | флоптикал | 0.0005 | Floptical |
Twiggy | твигги, twiggy drive | 0.0004 | Twiggy disk | twiggy drive
Трубка Уильямса | williams tube, williams-kilburn tube, трубка вильямса, трубка уильямса килберна, williams kilburn tube, вильямса трубка, электронно лучевая трубка памяти | 0.0015 | Williams tube | williams-kilburn tube, williams kilburn tube
Селектрон | selectron, трубка селектрон, selectron tube | 0.0008 | Selectron tube | selectron
Ртутная линия задержки | delay line memory, mercury delay line, линия задержки, акустическая линия задержки | 0.0012 | Delay-line memory | mercury delay line
Магнитострикционная линия задержки | magnetostrictive delay line | 0.0003 | Magnetostrictive delay line |
Восьмидюймовая дискета | 8 inch floppy, 8-дюймовая дискета | 0.0005 | 8-inch floppy disk | 8 inch floppy
Оптическое хранение 5D | 5d crystal, 5d storage, сверхдолговечное стекло, superman memory crystal | 0.0004 | 5D optical storage | 5d crystal
Project Silica | silica, силика, стекло silica | 0.0003 | Project Silica | silica
Книга | book, книги | 0.003 | Book | books
Стела | stele, stela | 0.0003 | Stele | stela
Узелковое письмо | quipu, кипу | 0.0003 | Quipu | khipu
"""
ROWS7 = [
    ("облако", "это сервис, а не носитель", "cloud", "a service, not a medium"),
    ("google drive", "это сервис, а не носитель", "a service, not a medium"),
    ("dropbox", "это сервис, а не носитель", "a service, not a medium"),
    ("яндекс диск", "это сервис, а не носитель", "yandex disk", "a service, not a medium"),
    ("nas", "это сетевое устройство, а не вид носителя", "a network device, not a kind of medium"),
    ("raid", "это способ объединять диски, а не вид носителя", "a way of combining drives, not a kind of medium"),
    ("сервер", "это компьютер, а не носитель", "server", "a computer, not a medium"),
    ("диск", "нужен конкретный вид диска", "disk", "a specific kind of disk is needed"),
    ("память", "нужен конкретный вид памяти", "memory", "a specific kind of memory is needed"),
    ("носитель", "нужно назвать конкретный носитель", "medium", "name a specific medium"),
    ("интернет", "это сеть, а не носитель", "internet", "a network, not a medium"),
]

rare = [
    P("i6r1", "Назовите расширение файла", "Буквы после точки, как .txt",
      "Name a file extension", "The letters after the dot, like .txt",
      ["расширение", "файл", "формат", "расширение файла", "формат файла"], ["extension", "file", "format", "file extension", "the", "a"], R1, ROWS1,
      "Засчитывать расширения файлов, то есть буквы после точки в имени файла (.txt, .pdf, .py), с точкой и без неё. Расширение, которое пишут по-разному (.jpg и .jpeg, .yaml и .yml, .html и .htm), считается одним ответом. Названия программ (Word, Photoshop), языков, доменов (.ru, .com) и слово «точка» не засчитывать.",
      "Count file extensions, that is the letters after the dot in a file name (.txt, .pdf, .py), with or without the dot. An extension spelled in several ways (.jpg and .jpeg, .yaml and .yml, .html and .htm) is one answer. Names of programs (Word, Photoshop), languages, domains (.ru, .com) and the word dot do not count.",
      (".mkv", "название контейнера Matroska происходит от слова «матрёшка» (по-русски это слово читается как «матроска», то есть матросский костюм); в нём можно держать неограниченное число видео, звуковых и субтитровых дорожек",
       "the Matroska container is named after the matryoshka doll, and the word also reads as the Russian for a sailor suit; it can hold an unlimited number of video, audio and subtitle tracks")),
    P("i6r2", "Назовите компанию, которая обучает собственные большие модели ИИ",
      "Собственные базовые модели, а не только приложения поверх чужих",
      "Name a company that trains its own large AI models",
      "Its own foundation models, not only apps on top of others'",
      ["компания", "фирма", "ии", "ai"], ["company", "ai", "the", "a"], R2, ROWS2,
      "Засчитывать компании и лаборатории, которые сами обучают большие модели ИИ (языковые, изображений, видео, звука, мультимодальные), в том числе подразделения крупных компаний (Google DeepMind считается как Google). Названия самих моделей и продуктов (ChatGPT, Claude, Gemini, Llama) не засчитывать.",
      "Count companies and labs that train large AI models themselves (language, image, video, audio, multimodal), including divisions of big companies (Google DeepMind counts as Google). Names of the models and products themselves (ChatGPT, Claude, Gemini, Llama) do not count.",
      ("Cohere", "его сооснователь и глава Эйдан Гомес, когда ему было 20 лет и он был стажёром Google Brain, оказался одним из восьми авторов статьи «Attention Is All You Need», с которой начались трансформеры",
       "its co-founder and CEO Aidan Gomez was a 20-year-old Google Brain intern when he became one of the eight authors of Attention Is All You Need, the paper that introduced transformers")),
    P("i6r3", "Назовите деталь компьютера", "Внутри корпуса или подключённую к нему",
      "Name a part of a computer", "Inside the case or plugged into it",
      ["деталь", "компьютера", "комплектующая", "комплектующие", "компонент", "устройство"], ["part", "component", "computer", "of a computer", "the", "a"], R3, ROWS3,
      "Засчитывать физические детали и устройства компьютера: внутри корпуса (процессор, плата, память), снаружи (монитор, мышь, принтер), разъёмы и кабели, а также исторические (дисковод для дискет, ISA-слот). Модели одной детали (Intel и AMD, DDR4 и DDR5) считаются одним ответом. Программы (BIOS, драйверы, Windows), компьютер целиком, облако и слишком общие слова «диск» и «память» не засчитывать.",
      "Count physical parts and devices of a computer: inside the case (processor, board, memory), outside (monitor, mouse, printer), ports and cables, and historical ones (floppy drive, ISA slot). Models of one part (Intel and AMD, DDR4 and DDR5) are one answer. Software (BIOS, drivers, Windows), the whole computer, the cloud and the too-general words disk and memory do not count.",
      ("Турбо-кнопка", "на компьютерах 1990-х эта кнопка включала высокую тактовую частоту, а выключенная переводила машину на скорость, близкую к Intel 8086, чтобы старые игры не шли слишком быстро",
       "on 1990s PCs this button toggled the fast clock speed, and switching it off dropped the machine to a speed close to the Intel 8086, so old games would not run too fast")),
    P("i6r4", "Назовите человека, в честь которого назван статистический метод, закон или распределение",
      "Хватит фамилии, как Байес",
      "Name a person a statistical method, law or distribution is named after", "Surname is enough, like Bayes",
      ["человек", "учёный", "ученый", "закон", "распределение", "тест", "метод", "критерий"], ["person", "scientist", "law", "distribution", "test", "method", "the", "a"], R4, ROWS4,
      "Засчитывать людей, чьё имя дало название статистическому методу, тесту, закону, распределению, показателю или модели; достаточно фамилии (Байес, Пуассон). Если человек известен несколькими названиями, он считается одним ответом. Не засчитывать людей, известных не статистикой, места (Монте-Карло) и методы без имени человека (бутстрап, лассо).",
      "Count people whose name gave a statistical method, test, law, distribution, measure or model its name; a surname is enough (Bayes, Poisson). A person known for several names is one answer. People not known for statistics, places (Monte Carlo) and methods with no person's name (bootstrap, lasso) do not count.",
      ("Гумбель", "Эмиль Гумбель писал о политических убийствах в Веймарской Германии, в 1933 году потерял работу в Гейдельберге и был лишён немецкого гражданства в первом списке; распределение для экстремальных значений названо в его честь",
       "Emil Gumbel wrote about political murders in Weimar Germany, lost his Heidelberg post in 1933 and was stripped of German citizenship in the first list; the distribution for extreme values is named after him")),
    P("i6r5", "Назовите паттерн проектирования", "Как Одиночка (Singleton)",
      "Name a software design pattern", "Like Singleton",
      ["паттерн", "шаблон", "паттерн проектирования", "шаблон проектирования", "pattern", "design pattern"], ["pattern", "design pattern", "the", "a"], R5, ROWS5,
      "Засчитывать паттерны проектирования: порождающие, структурные и поведенческие из книги «банды четырёх» (Singleton, Observer, Factory), а также известные архитектурные и корпоративные паттерны (MVC, Repository, CQRS, Circuit Breaker). Фабрика без уточнения считается Фабричным методом. Принципы (SOLID, DRY, KISS), парадигмы (ООП) и механизмы языков (наследование) не засчитывать.",
      "Count design patterns: creational, structural and behavioural ones from the Gang of Four book (Singleton, Observer, Factory), as well as well-known architectural and enterprise patterns (MVC, Repository, CQRS, Circuit Breaker). Factory without detail counts as Factory Method. Principles (SOLID, DRY, KISS), paradigms (OOP) and language mechanisms (inheritance) do not count.",
      ("Приспособленец", "термин и идею в 1990 году впервые подробно описали Пол Колдер и Марк Линтон, когда делали редактор документов с экранным видом, совпадающим с печатью, и им нужно было экономно хранить данные о символах",
       "the idea was coined and first explored in depth in 1990 by Paul Calder and Mark Linton, who needed to store glyph data efficiently in a WYSIWYG document editor")),
    P("i6r6", "Назовите закон или принцип из мира IT, названный в честь человека", "Как закон Мура",
      "Name a law or principle of computing named after a person", "Like Moore's law",
      ["закон", "принцип", "правило", "теорема"], ["law", "principle", "rule", "the", "a"], R6, ROWS6,
      "Засчитывать законы, принципы и правила из мира IT, разработки и взаимодействия с компьютером, названные по имени человека (закон Мура, закон Конвея, принцип Лисков). Достаточно фамилии, если она указывает на такой закон. Общие законы (Мёрфи, Паркинсона), законы физики и биологии, законы Азимова и слово «закон» без имени не засчитывать.",
      "Count laws, principles and rules of computing, software development and human-computer interaction named after a person (Moore's law, Conway's law, the Liskov principle). A surname is enough when it points to such a law. General laws (Murphy, Parkinson), laws of physics and biology, Asimov's laws and the bare word law do not count.",
      ("Закон Каннингема", "Уорд Каннингем, создавший первую вики, говорил, что лучший способ получить правильный ответ в интернете состоит не в том, чтобы задать вопрос, а в том, чтобы выложить неправильный ответ; сам он называет это неточной цитатой",
       "Ward Cunningham, who built the first wiki, is credited with the idea that the best way to get the right answer online is not to ask a question but to post the wrong answer; he himself calls it a misquote")),
    P("i6r7", "Назовите носитель информации", "Как дискета; любой эпохи",
      "Name a data storage medium", "Like a floppy disk; any era",
      ["носитель", "носитель информации", "накопитель", "хранилище"], ["medium", "storage", "storage medium", "drive", "the", "a"], R7, ROWS7,
      "Засчитывать носители информации любой эпохи: магнитные, оптические, электронные и исторические (перфокарта, лента, глиняная табличка, папирус, береста, ДНК). Варианты одного носителя (CD-R и CD-RW, SD и microSD) считаются одним ответом. Сервисы (облако, Google Drive), сетевые устройства (NAS), способы объединения дисков (RAID) и слишком общие слова «диск» и «память» не засчитывать.",
      "Count data storage media of any era: magnetic, optical, electronic and historical (punched card, tape, clay tablet, papyrus, birch bark, DNA). Variants of one medium (CD-R and CD-RW, SD and microSD) are one answer. Services (cloud, Google Drive), network devices (NAS), ways of combining drives (RAID) and the too-general words disk and memory do not count.",
      ("Трубка Уильямса", "это первое в мире цифровое запоминающее устройство с произвольным доступом; на ней в 1948 году выполнила первую программу первая электронная машина с хранимой программой, Manchester Baby",
       "it was the world's first random-access digital storage device; in 1948 it held the first program run on the first electronic stored-program computer, the Manchester Baby")),
]

write_day(6, rare, OUT, EN_OUT, "gen_it_day6.py")
